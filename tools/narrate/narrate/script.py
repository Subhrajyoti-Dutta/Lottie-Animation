"""Parse a narration script into chapters, paragraphs and sentences.

Supported input (plain text or Markdown):

* Paragraphs are separated by blank lines. Each paragraph becomes one TTS clip.
* A Markdown heading (``#`` to ``######``) starts a new chapter.
* If ``skip_front_matter`` is on and a ``---`` line comes before the first
  ``##`` heading, everything above that line is ignored (title, cast list...).
* Directive lines (on their own line):
    ``[pause 2.5]``   extra silence in seconds, added after the previous paragraph
    ``[scene S03]``   label for the next paragraph (shows up in timing.json)
* ``<!-- comments -->`` are dropped. Light Markdown (bold, italics, links,
  bullets, quotes) is reduced to plain text.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
RULE_RE = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")
PAUSE_RE = re.compile(r"^\s*\[pause\s+([0-9]*\.?[0-9]+)\s*s?\]\s*$", re.I)
SCENE_RE = re.compile(r"^\s*\[scene\s+([^\]]+)\]\s*$", re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)

ABBREVIATIONS = {
    "mr", "mrs", "ms", "dr", "prof", "st", "jr", "sr", "vs", "etc", "e.g", "i.e",
    "approx", "no", "fig", "u.s", "u.k", "a.m", "p.m", "ca", "mt", "inc", "ltd",
}
# A sentence ends at . ! ? or … (plus closing quotes/brackets) followed by space.
_SENT_END_RE = re.compile(r"([.!?…]+[\"'”’)\]]*)\s+")


@dataclass
class Paragraph:
    text: str                      # real spelling, as shown in subtitles
    sentences: list[str]
    chapter: int
    index: int                     # global paragraph index (0-based)
    scene: str | None = None
    extra_pause: float = 0.0       # added after this paragraph
    is_heading: bool = False       # a spoken heading


@dataclass
class Chapter:
    index: int
    title: str | None
    paragraphs: list[Paragraph] = field(default_factory=list)


def clean_markdown(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)            # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)         # links
    text = re.sub(r"(\*\*|__)(.+?)\1", r"\2", text)              # bold
    text = re.sub(r"(?<![\w*])([*_])(?!\s)(.+?)(?<!\s)\1(?![\w*])", r"\2", text)  # italics
    text = re.sub(r"`([^`]*)`", r"\1", text)                     # code
    return text


def strip_line_markup(line: str) -> str:
    line = re.sub(r"^\s*>\s?", "", line)                         # quotes
    line = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", line)         # bullets
    return line


def split_sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    sentences: list[str] = []
    start = 0
    for m in _SENT_END_RE.finditer(text):
        end = m.end(1)
        candidate = text[start:end]
        # Skip abbreviations ("Dr. Smith") and single initials ("J. Smith").
        last_word = re.sub(r"[\"'”’)\]]+$", "", candidate).rstrip(".").split(" ")[-1].lower()
        nxt = text[m.end():m.end() + 1]
        if m.group(1).startswith(".") and (
            last_word in ABBREVIATIONS or (len(last_word) == 1 and last_word.isalpha())
        ):
            continue
        if nxt and nxt.islower():
            continue
        sentences.append(candidate.strip())
        start = m.end()
    rest = text[start:].strip()
    if rest:
        sentences.append(rest)
    return sentences


def apply_strip_patterns(text: str, patterns: list[str]) -> str:
    for p in patterns:
        text = re.sub(p, "", text)
    text = re.sub(r"\(\s*[,;:]?\s*\)", "", text)          # leftover "()" or "(,)"
    text = re.sub(r"[ \t]+([,.;:!?])", r"\1", text)        # no space before punctuation
    return re.sub(r"[ \t]+", " ", text).strip()


def parse_script(raw: str, *, speak_headings: bool = False,
                 skip_front_matter: bool = True,
                 strip_patterns: list[str] | None = None) -> list[Chapter]:
    strip_patterns = strip_patterns or []
    raw = COMMENT_RE.sub("", raw.replace("\r\n", "\n"))
    lines = raw.split("\n")

    if skip_front_matter:
        for i, line in enumerate(lines):
            if re.match(r"^##\s", line):
                break
            if RULE_RE.match(line):
                lines = lines[i + 1:]
                break

    chapters: list[Chapter] = [Chapter(index=0, title=None)]
    para_index = 0
    buf: list[str] = []
    pending_scene: str | None = None

    def last_paragraph() -> Paragraph | None:
        for ch in reversed(chapters):
            if ch.paragraphs:
                return ch.paragraphs[-1]
        return None

    def add_paragraph(text: str, *, heading: bool = False) -> None:
        nonlocal para_index, pending_scene
        text = apply_strip_patterns(clean_markdown(text), strip_patterns)
        sentences = split_sentences(text)
        if not sentences:
            return
        ch = chapters[-1]
        ch.paragraphs.append(Paragraph(
            text=" ".join(sentences), sentences=sentences, chapter=ch.index,
            index=para_index, scene=None if heading else pending_scene,
            is_heading=heading,
        ))
        para_index += 1
        if not heading:
            pending_scene = None

    def flush() -> None:
        if buf:
            add_paragraph(" ".join(buf))
            buf.clear()

    for line in lines:
        if not line.strip():
            flush()
            continue
        if line.lstrip().startswith("|"):          # markdown tables are not narration
            flush()
            continue
        if RULE_RE.match(line):
            flush()
            continue
        m = PAUSE_RE.match(line)
        if m:
            flush()
            p = last_paragraph()
            if p is not None:
                p.extra_pause += float(m.group(1))
            continue
        m = SCENE_RE.match(line)
        if m:
            flush()
            pending_scene = m.group(1).strip()
            continue
        m = HEADING_RE.match(line)
        if m:
            flush()
            title = apply_strip_patterns(clean_markdown(m.group(2)), strip_patterns)
            if chapters[-1].paragraphs or chapters[-1].title is not None:
                chapters.append(Chapter(index=len(chapters), title=title))
            else:
                chapters[-1].title = title
            if speak_headings:
                add_paragraph(title, heading=True)
            continue
        buf.append(strip_line_markup(line).strip())
    flush()

    chapters = [c for c in chapters if c.paragraphs]
    for i, c in enumerate(chapters):
        c.index = i
        for p in c.paragraphs:
            p.chapter = i
    return chapters
