"""Join paragraph clips with paragraph/chapter pauses; build timing + subtitles."""

from __future__ import annotations

import re
from dataclasses import dataclass

import numpy as np

from . import audio as A
from .generate import Clip
from .script import Chapter


@dataclass
class Timeline:
    audio: np.ndarray
    sr: int
    chapters: list[dict]
    paragraphs: list[dict]

    @property
    def duration(self) -> float:
        return len(self.audio) / self.sr


def assemble(chapters: list[Chapter], clips: list[Clip], sr: int, pauses: dict) -> Timeline:
    by_index = {c.paragraph.index: c for c in clips}
    pieces: list[np.ndarray] = [A.silence(pauses["lead_in"], sr)]
    t = len(pieces[0]) / sr
    chapter_rows: list[dict] = []
    para_rows: list[dict] = []
    first = True
    for ch in chapters:
        for j, p in enumerate(ch.paragraphs):
            if not first:
                gap = pauses["chapter"] if j == 0 else pauses["paragraph"]
                gap += para_rows[-1]["_extra"]
                if j > 0:
                    # The picture of the finished paragraph holds a little before the next one starts.
                    # Only the paragraph's "end" moves; sentence times and the silence stay the same.
                    held = min(pauses.get("hold", 0.0) + para_rows[-1]["_extra"], gap) if pauses.get("hold") else 0.0
                    para_rows[-1]["end"] += held
                pieces.append(A.silence(gap, sr))
                t += len(pieces[-1]) / sr
            first = False
            clip = by_index[p.index]
            start = t
            pieces.append(clip.audio)
            t += len(clip.audio) / sr
            para_rows.append({
                "index": p.index,
                "chapter": ch.index,
                "scene": p.scene,
                "heading": p.is_heading,
                "text": p.text,
                "start": start,
                "end": t,
                "sentences": [
                    {"index": k, "text": s.text, "start": start + s.start, "end": start + s.end}
                    for k, s in enumerate(clip.sentences)
                ],
                "_extra": p.extra_pause,
            })
        ch_paras = [r for r in para_rows if r["chapter"] == ch.index]
        chapter_rows.append({"index": ch.index, "title": ch.title,
                             "start": ch_paras[0]["start"], "end": ch_paras[-1]["end"]})
    tail = pauses["tail"] + (para_rows[-1]["_extra"] if para_rows else 0.0)
    pieces.append(A.silence(tail, sr))
    for r in para_rows:
        r.pop("_extra")
    return Timeline(np.concatenate(pieces).astype(np.float32), sr, chapter_rows, para_rows)


def timing_json(tl: Timeline, *, script: str, mode: str, sample_rate: int,
                audio_files: dict[str, str]) -> dict:
    def r(x: float) -> float:
        return round(x, 3)

    paragraphs = []
    for p in tl.paragraphs:
        q = dict(p)
        q["start"], q["end"] = r(p["start"]), r(p["end"])
        q["sentences"] = [dict(s, start=r(s["start"]), end=r(s["end"])) for s in p["sentences"]]
        paragraphs.append(q)
    return {
        "version": 1,
        "script": script,
        "mode": mode,
        "time_unit": "seconds",
        "note": "Times are on the final audio timeline (same for every output file).",
        "duration": r(tl.duration),
        "sample_rate": sample_rate,
        "audio": audio_files,
        "chapters": [dict(c, start=r(c["start"]), end=r(c["end"])) for c in tl.chapters],
        "paragraphs": paragraphs,
    }


# ---------------------------------------------------------------- subtitles

MAX_LINE = 42
MAX_LINES = 2


def _wrap(text: str, width: int = MAX_LINE) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def _split_cue(text: str, limit: int = MAX_LINE * MAX_LINES) -> list[str]:
    if len(text) <= limit:
        return [text]
    # Prefer clause breaks, then fall back to word count.
    parts = [p.strip() for p in re.split(r"(?<=[,;:—–])\s+", text) if p.strip()]
    out: list[str] = []
    cur = ""
    for part in parts:
        if cur and len(cur) + 1 + len(part) > limit:
            out.append(cur)
            cur = part
        else:
            cur = f"{cur} {part}".strip()
    if cur:
        out.append(cur)
    final: list[str] = []
    stack = out[::-1]
    while stack:
        chunk = stack.pop()
        if len(chunk) <= limit:
            final.append(chunk)
            continue
        words = chunk.split()
        acc, cut = 0, 1
        for k, w in enumerate(words):
            acc += len(w) + 1
            if acc >= len(chunk) / 2:
                cut = max(1, k)
                break
        stack.append(" ".join(words[cut:]))
        stack.append(" ".join(words[:cut]))
    return final


def _ts(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def srt(tl: Timeline, min_gap: float = 0.05) -> str:
    cues: list[tuple[float, float, str]] = []
    for p in tl.paragraphs:
        if p["heading"]:
            continue
        for s in p["sentences"]:
            chunks = _split_cue(s["text"])
            total = sum(len(c) for c in chunks) or 1
            t = s["start"]
            span = max(0.3, s["end"] - s["start"])
            for c in chunks:
                d = span * len(c) / total
                cues.append((t, t + d, c))
                t += d
    # Hold each cue a little longer (up to the next one) so it is readable.
    out = []
    for i, (a, b, text) in enumerate(cues):
        nxt = cues[i + 1][0] if i + 1 < len(cues) else b + 1.0
        b = max(b, min(max(b + 0.4, a + 1.0), nxt - min_gap))
        out.append(f"{i + 1}\n{_ts(a)} --> {_ts(b)}\n" + "\n".join(_wrap(text)) + "\n")
    return "\n".join(out)
