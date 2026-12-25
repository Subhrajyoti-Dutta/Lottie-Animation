"""Step 1: text -> one TTS clip per paragraph, with real pauses and timings."""

from __future__ import annotations

import asyncio
import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import audio as A
from .pronounce import Pronouncer
from .script import Chapter, Paragraph
from .tts import TTSBackend, WordMark

WORK_SR = 24000  # Edge's native rate; everything up to enhance/mix runs at this


@dataclass
class SentenceTiming:
    text: str          # real spelling
    start: float       # seconds, relative to the clip (later: to the timeline)
    end: float


@dataclass
class Clip:
    paragraph: Paragraph
    audio: np.ndarray
    sentences: list[SentenceTiming] = field(default_factory=list)


# ---------------------------------------------------------------- alignment

def _norm(s: str) -> str:
    return "".join(ch.lower() for ch in s if ch.isalnum())


def group_marks_by_sentence(spoken_sentences: list[str],
                            marks: list[WordMark]) -> list[list[WordMark]]:
    """Assign each TTS word mark to the sentence it came from.

    Works on a normalised character stream so that numbers, hyphens and
    respellings that the TTS splits differently still line up.
    """
    stream_chars: list[str] = []
    owner: list[int] = []
    for i, s in enumerate(spoken_sentences):
        n = _norm(s)
        stream_chars.append(n)
        owner.extend([i] * len(n))
    stream = "".join(stream_chars)
    groups: list[list[WordMark]] = [[] for _ in spoken_sentences]
    cursor = 0
    current = 0
    for mark in marks:
        w = _norm(mark.text)
        if w:
            pos = stream.find(w, cursor)
            # Do not jump far ahead on a spurious match.
            if pos != -1 and pos - cursor <= max(40, 4 * len(w)):
                current = owner[pos]
                cursor = pos + len(w)
        groups[current].append(mark)
    return groups


# ---------------------------------------------------------------- synthesis

class ClipCache:
    def __init__(self, root: Path, backend: TTSBackend):
        self.root = root
        self.backend = backend
        root.mkdir(parents=True, exist_ok=True)

    def key(self, text: str) -> str:
        h = hashlib.sha256(f"{self.backend.cache_key()}\n{text}".encode()).hexdigest()
        return h[:24]

    async def get(self, text: str, retries: int) -> tuple[Path, list[WordMark]]:
        k = self.key(text)
        audio_path = self.root / f"{k}{self.backend.extension}"
        marks_path = self.root / f"{k}.json"
        if audio_path.exists() and marks_path.exists():
            data = json.loads(marks_path.read_text())
            return audio_path, [WordMark(**m) for m in data["marks"]]
        last: Exception | None = None
        for attempt in range(retries + 1):
            try:
                # the service sometimes hangs without an error: give up after a while and try again
                marks = await asyncio.wait_for(self.backend.synthesize(text, audio_path), 60)
                break
            except Exception as e:  # network hiccups, throttling
                last = e
                if attempt < retries:
                    await asyncio.sleep(2 ** attempt)
        else:
            raise RuntimeError(f"TTS failed after {retries + 1} tries: {last}") from last
        marks_path.write_text(json.dumps(
            {"text": text, "marks": [m.__dict__ for m in marks]}, ensure_ascii=False))
        return audio_path, marks


def _shift(t: float, inserts: list[tuple[float, float]]) -> float:
    """Map a time in the original clip to the clip after silence was inserted."""
    return t + sum(dur for at, dur in inserts if at <= t)


def build_paragraph_audio(raw: np.ndarray, sr: int, sentences: list[str],
                          spoken: list[str], marks: list[WordMark],
                          sentence_pause: float) -> tuple[np.ndarray, list[SentenceTiming]]:
    """Trim the clip and stretch the gaps between sentences to ``sentence_pause``."""
    trimmed, removed = A.trim_silence(raw, sr)
    if len(trimmed) == 0:
        return trimmed, [SentenceTiming(s, 0.0, 0.0) for s in sentences]
    offset = removed / sr
    groups = group_marks_by_sentence(spoken, marks)

    spans: list[tuple[float, float] | None] = []
    for g in groups:
        if g:
            spans.append((max(0.0, g[0].start - offset), max(0.0, g[-1].end - offset)))
        else:
            spans.append(None)

    # Fill sentences that got no marks with their neighbour's edges.
    dur = len(trimmed) / sr
    prev_end = 0.0
    for i, sp in enumerate(spans):
        if sp is None:
            nxt = next((s for s in spans[i + 1:] if s), None)
            spans[i] = (prev_end, nxt[0] if nxt else dur)
        prev_end = spans[i][1]  # type: ignore[index]
    spans[0] = (0.0, spans[0][1])  # type: ignore[index]
    spans[-1] = (spans[-1][0], max(spans[-1][1], dur - 0.03))  # type: ignore[index]

    pieces: list[np.ndarray] = []
    inserts: list[tuple[float, float]] = []   # (time in trimmed clip, seconds added)
    last_cut = 0
    for i in range(len(spans) - 1):
        lo = int(spans[i][1] * sr)       # type: ignore[index]
        hi = int(spans[i + 1][0] * sr)   # type: ignore[index]
        if hi <= lo:
            hi = lo + 1
        cut = A.quietest_point(trimmed, sr, lo, hi)
        existing = min(A.silent_span(trimmed, sr, cut), (hi - lo) / sr + 0.2)
        extra = max(0.0, sentence_pause - existing)
        if extra < 0.02:
            continue
        piece = trimmed[last_cut:cut].copy()
        A.fade(piece, sr, 0.003)
        pieces.append(piece)
        pieces.append(A.silence(extra, sr))
        inserts.append((cut / sr, extra))
        last_cut = cut
    tail = trimmed[last_cut:].copy()
    if inserts:
        A.fade(tail, sr, 0.003)
    pieces.append(tail)
    out = np.concatenate(pieces) if len(pieces) > 1 else trimmed

    timings = [
        SentenceTiming(sentences[i], _shift(s, inserts), _shift(e, inserts))
        for i, (s, e) in enumerate(spans)  # type: ignore[misc]
    ]
    # A sentence's end never runs past the next one's start.
    for a, b in zip(timings, timings[1:]):
        a.end = min(a.end, b.start)
    timings[-1].end = min(timings[-1].end, len(out) / sr)
    return out, timings


def sentence_style(sentence: str, tts_cfg: dict, delivery: dict) -> dict:
    """The [tts] settings for one sentence: exclamations and questions get their own
    rate (percent) and pitch (Hz) on top of the base, so the read rises and falls."""
    end = sentence.rstrip().rstrip("\"'\u201d\u2019)")[-1:]
    kind = {"!": "exclaim", "?": "question"}.get(end)
    if kind is None:
        return dict(tts_cfg)
    rate = int(tts_cfg["rate"].rstrip("%")) + int(delivery[f"{kind}_rate"])
    pitch = int(tts_cfg["pitch"].removesuffix("Hz")) + int(delivery[f"{kind}_pitch"])
    return {**tts_cfg, "rate": f"{rate:+d}%", "pitch": f"{pitch:+d}Hz"}


async def synthesize_all(chapters: list[Chapter], backend: TTSBackend,
                         pronounce: Pronouncer, cfg: dict, cache_dir: Path,
                         log=print) -> list[Clip]:
    tts_cfg, pauses = cfg["tts"], cfg["pauses"]
    cache = ClipCache(cache_dir, backend)
    delivery = cfg.get("delivery", {})
    directed = bool(delivery.get("per_sentence"))
    retries = int(tts_cfg.get("retries", 3))

    async def sentence_clip(real: str, spoken: str) -> tuple[Path, list[WordMark]]:
        if not directed:
            return await cache.get(spoken, retries)
        styled = type(backend)(sentence_style(real, tts_cfg, delivery))
        return await ClipCache(cache_dir, styled).get(spoken, retries)

    sem = asyncio.Semaphore(max(1, int(tts_cfg.get("concurrency", 3))))
    paragraphs = [p for ch in chapters for p in ch.paragraphs]
    total = len(paragraphs)
    done = 0

    async def one(p: Paragraph) -> Clip:
        nonlocal done
        spoken = [pronounce(s) for s in p.sentences]
        async with sem:
            by_sentence = directed
            if not directed:
                path, marks = await cache.get(" ".join(spoken), retries)
                by_sentence = not marks and len(spoken) > 1   # backend gave no timings
            if by_sentence:
                # One clip per sentence, joined here.
                parts = [await sentence_clip(r, s) for r, s in zip(p.sentences, spoken)]
        if by_sentence:
            audio_parts, timings, t = [], [], 0.0
            for i, (ppath, _) in enumerate(parts):
                seg, _ = A.trim_silence(A.read_audio(ppath, WORK_SR), WORK_SR)
                timings.append(SentenceTiming(p.sentences[i], t, t + len(seg) / WORK_SR))
                audio_parts.append(seg)
                t += len(seg) / WORK_SR
                if i < len(parts) - 1:
                    audio_parts.append(A.silence(pauses["sentence"], WORK_SR))
                    t += pauses["sentence"]
            clip = Clip(p, np.concatenate(audio_parts), timings)
        else:
            raw = A.read_audio(path, WORK_SR)
            audio, timings = build_paragraph_audio(
                raw, WORK_SR, p.sentences, spoken, marks, float(pauses["sentence"]))
            clip = Clip(p, audio, timings)
        done += 1
        log(f"  [{done}/{total}] paragraph {p.index + 1}: {len(clip.audio) / WORK_SR:.1f} s")
        return clip

    return list(await asyncio.gather(*(one(p) for p in paragraphs)))

