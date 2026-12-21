"""Pronunciation helpers: find unusual words, make test clips, and check a
finished narration against the script with Whisper.

  narrate SCRIPT --scan             list words the voice may get wrong
  narrate SCRIPT --test-words [W..] one short clip per word (respelled), to listen to
  narrate SCRIPT --whisper          after a normal run: transcribe and flag mismatches
  narrate SCRIPT --check RUN_DIR    the Whisper check on an earlier run
"""

from __future__ import annotations

import difflib
import json
import re
import shutil
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from .pronounce import Pronouncer
from .script import Chapter

# A word for the scan: letters (any alphabet) with optional digits, apostrophes,
# hyphens or a trailing star ("M87*").
WORD_RE = re.compile(r"[^\W\d_][\w'’-]*\*?|\d+[^\W\d_][\w'’-]*\*?", re.UNICODE)
RARE_ZIPF = 2.0   # lowercase words rarer than this (wordfreq Zipf scale) are flagged
NAME_ZIPF = 3.8   # capitalised words (names) rarer than this are flagged


# ---------------------------------------------------------------- word list
class WordList:
    """How common an English word is. Uses `wordfreq` when installed, else a
    plain word list such as /usr/share/dict/words."""

    def __init__(self) -> None:
        self.kind = "none"
        self._zipf = None
        self._set: set[str] | None = None
        try:
            from wordfreq import zipf_frequency  # type: ignore
            self._zipf = zipf_frequency
            self.kind = "wordfreq"
            return
        except ImportError:
            pass
        for p in (Path("/usr/share/dict/words"), Path("/usr/dict/words")):
            if p.is_file():
                self._set = {w.strip().lower() for w in p.read_text(errors="ignore").split()}
                self.kind = str(p)
                return

    def available(self) -> bool:
        return self.kind != "none"

    def rare(self, word: str, limit: float = RARE_ZIPF) -> bool:
        w = word.lower()
        if self._zipf is not None:
            return self._zipf(w, "en") < limit
        if self._set is not None:
            return w not in self._set
        return False

    def zipf(self, word: str) -> float | None:
        return round(self._zipf(word.lower(), "en"), 2) if self._zipf else None


def _base(word: str) -> str:
    """Drop a possessive or plural-ish tail so "Gödel's" scans as "Gödel"."""
    w = word.strip("-'’")
    for tail in ("'s", "’s"):
        if w.lower().endswith(tail):
            return w[: -len(tail)]
    return w


def _is_ascii(word: str) -> bool:
    return all(ord(c) < 128 for c in word)


@dataclass
class Flag:
    word: str
    count: int = 0
    reasons: set[str] = field(default_factory=set)
    context: str = ""
    zipf: float | None = None


def scan(chapters: list[Chapter], pronounce: Pronouncer, wl: WordList,
         reviewed: set[str] | None = None) -> tuple[list[Flag], list[Flag]]:
    """Return (needs_review, already_in_dictionary). Words in `reviewed` (checked
    earlier and fine as they are) are skipped."""
    reviewed = {w.lower() for w in (reviewed or set())}
    flags: dict[str, Flag] = {}
    covered: dict[str, Flag] = {}
    for ch in chapters:
        for p in ch.paragraphs:
            for s in p.sentences:
                used = {u.lower() for u in pronounce.used_in(s)}
                for i, m in enumerate(WORD_RE.finditer(s)):
                    raw = m.group(0)
                    w = _base(raw)
                    if len(w) < 2:
                        continue
                    key = w.lower()
                    if key in reviewed:
                        continue
                    if w in pronounce or raw in pronounce or key in used:
                        f = covered.setdefault(key, Flag(w, context=s))
                        f.count += 1
                        continue
                    reasons = set()
                    if any(c.isdigit() for c in w):
                        reasons.add("letters and digits")
                    if not _is_ascii(w):
                        reasons.add("non-English letters")
                    parts = [x for x in re.split(r"[-'’]", w) if x]
                    if wl.available() and w[0].isupper() and any(wl.rare(x, NAME_ZIPF) for x in parts if not x.isdigit()):
                        reasons.add("name or rare capitalised word")
                    elif wl.available() and any(wl.rare(x) for x in parts if not x.isdigit()):
                        reasons.add("rare word")
                    if w.isupper() and len(w) > 1 and wl.available() and wl.rare(w):
                        reasons.add("abbreviation")
                    if not reasons:
                        continue
                    f = flags.setdefault(key, Flag(w, context=s, zipf=wl.zipf(w) if wl.available() else None))
                    f.count += 1
                    f.reasons |= reasons
    order = lambda f: (f.zipf if f.zipf is not None else 0, f.word.lower())  # noqa: E731
    return sorted(flags.values(), key=order), sorted(covered.values(), key=lambda f: f.word.lower())


def scan_report(review: list[Flag], covered: list[Flag], pronounce: Pronouncer, wl: WordList) -> str:
    out = ["# Pronunciation scan", ""]
    if not wl.available():
        out += ["Note: no English word list found, so only words with digits or non-English",
                "letters are flagged. Install one with `pip install wordfreq`.", ""]
    else:
        out += [f"Word list: {wl.kind}. Flagged: names rarer than Zipf {NAME_ZIPF}, other words "
                f"rarer than Zipf {RARE_ZIPF}, words with digits, non-English letters.",
                "Words listed under `reviewed` in pronunciation.toml are skipped.", ""]
    out += [f"## Needs review ({len(review)})", "",
            "Listen with --test-words. If the voice gets one wrong, add a respelling to",
            "pronunciation.toml; if it is fine, add it to `reviewed` so it is not flagged again.", ""]
    for f in review:
        z = f" (Zipf {f.zipf})" if f.zipf is not None else ""
        out.append(f"- **{f.word}** x{f.count}{z}: {', '.join(sorted(f.reasons))}. \"{f.context}\"")
    out += ["", f"## Already respelled ({len(covered)})", ""]
    for f in covered:
        out.append(f"- **{f.word}** x{f.count} -> \"{pronounce(f.word)}\"")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- test clips
def slug(word: str) -> str:
    s = unicodedata.normalize("NFKD", word).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower() or "word"


def first_sentence_with(chapters: list[Chapter], word: str) -> str | None:
    rx = re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", re.IGNORECASE)
    for ch in chapters:
        for p in ch.paragraphs:
            for s in p.sentences:
                if rx.search(s):
                    return s
    return None


async def make_word_tests(words: list[str], chapters: list[Chapter], pronounce: Pronouncer,
                          cache, out_dir: Path, retries: int = 3, log=print) -> list[dict]:
    """One clip per word: the word alone, a short pause, then the first script
    sentence that uses it. The voice reads the respelled text."""
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for w in words:
        sentence = first_sentence_with(chapters, w)
        text = f"{w}. ... {sentence}" if sentence else f"{w}."
        spoken = pronounce(text)
        path, _ = await cache.get(spoken, retries)
        dest = out_dir / f"{slug(w)}{path.suffix}"
        shutil.copyfile(path, dest)
        results.append({"word": w, "respelled": pronounce(w), "said": spoken, "file": dest.name})
        log(f"  {w:<24} -> {pronounce(w):<28} {dest.name}")
    return results


# ---------------------------------------------------------------- whisper
def load_whisper(model_name: str):
    """faster-whisper if installed (fast on CPU), else openai-whisper, else None."""
    try:
        from faster_whisper import WhisperModel  # type: ignore
        m = WhisperModel(model_name, device="cpu", compute_type="int8")

        def run(path: Path) -> list[tuple[float, float, str]]:
            segs, _ = m.transcribe(str(path), language="en", word_timestamps=True,
                                   vad_filter=False, beam_size=5)
            return [(w.start, w.end, w.word) for s in segs for w in (s.words or [])]
        return run, f"faster-whisper {model_name}"
    except ImportError:
        pass
    try:
        import whisper  # type: ignore
        m = whisper.load_model(model_name)

        def run(path: Path) -> list[tuple[float, float, str]]:
            r = m.transcribe(str(path), language="en", word_timestamps=True)
            return [(w["start"], w["end"], w["word"]) for s in r["segments"] for w in s.get("words", [])]
        return run, f"openai-whisper {model_name}"
    except ImportError:
        return None, "none"


NUM = re.compile(r"\d")


def norm_tokens(text: str) -> list[str]:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    t = t.replace("’", "'").replace("-", " ")
    return [w.strip("'") for w in re.findall(r"[a-z0-9']+", t) if w.strip("'")]


def _same(a: str, b: str) -> bool:
    # Numbers and spelled-out numbers ("36" vs "thirty six") are not pronunciation errors.
    return a == b or (bool(NUM.search(a)) or bool(NUM.search(b)))


def compare(paragraphs: list[dict], heard: list[tuple[float, float, str]]) -> list[dict]:
    """Per paragraph, align the script words with what Whisper heard and return
    the spots that differ (with times)."""
    issues = []
    for p in paragraphs:
        if p.get("heading"):
            continue
        exp = norm_tokens(p["text"])
        hw = [(s, e, t) for (s, e, w) in heard if p["start"] - 0.3 <= s <= p["end"] + 0.3
              for t in norm_tokens(w)]
        got = [t for _, _, t in hw]
        sm = difflib.SequenceMatcher(a=exp, b=got, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            e_part, g_part = exp[i1:i2], got[j1:j2]
            if op == "replace" and len(e_part) == len(g_part) and all(_same(a, b) for a, b in zip(e_part, g_part)):
                continue
            if all(NUM.search(x) for x in e_part + g_part) and e_part + g_part:
                continue
            # "spelled-out number" vs digits: e.g. "twelve" vs "12"
            if g_part and all(NUM.search(x) for x in g_part):
                continue
            t = hw[j1][0] if j1 < len(hw) else p["end"]
            issues.append({"time": round(t, 2), "scene": p.get("scene"), "paragraph": p["index"] + 1,
                           "expected": " ".join(e_part), "heard": " ".join(g_part)})
    return issues


def fmt_time(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


def whisper_report(issues: list[dict], engine: str, audio: Path) -> str:
    out = ["# Whisper check", "", f"Audio: {audio}", f"Engine: {engine}", "",
           "Each line is a spot where the transcript differs from the script. Most are",
           "harmless (Whisper mishearing a name it does not know); listen to each one.", ""]
    if not issues:
        out.append("No differences found.")
    for i in issues:
        out.append(f"- {fmt_time(i['time'])} (paragraph {i['paragraph']}"
                   f"{', scene ' + i['scene'] if i.get('scene') else ''}): "
                   f"expected \"{i['expected']}\", heard \"{i['heard']}\"")
    return "\n".join(out) + "\n"


def run_whisper_check(run_dir: Path, model_name: str, log=print) -> tuple[int, Path | None]:
    timing_path = run_dir / "timing.json"
    if not timing_path.is_file():
        log(f"ERROR: {timing_path} not found")
        return 1, None
    timing = json.loads(timing_path.read_text(encoding="utf-8"))
    audio = run_dir / timing.get("audio", {}).get("narration", "narration.wav")
    run, engine = load_whisper(model_name)
    if run is None:
        log("ERROR: Whisper is not installed. Install one of:\n"
            "  pip install faster-whisper     (recommended, fast on CPU)\n"
            "  pip install openai-whisper")
        return 1, None
    log(f"Transcribing {audio.name} with {engine} (a few minutes on a laptop CPU)...")
    heard = run(audio)
    issues = compare(timing["paragraphs"], heard)
    report = run_dir / "whisper-check.md"
    report.write_text(whisper_report(issues, engine, audio), encoding="utf-8")
    (run_dir / "whisper-check.json").write_text(json.dumps(issues, indent=2, ensure_ascii=False),
                                                encoding="utf-8")
    log(f"Whisper check: {len(issues)} spots to listen to -> {report.resolve().as_uri()}")
    return 0, report
