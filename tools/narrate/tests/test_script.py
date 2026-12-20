from narrate.config import DEFAULTS
from narrate.script import parse_script, split_sentences

PATTERNS = DEFAULTS["script"]["strip_patterns"]

MD = """# 001: Title

Notes for the team, not narration.

---

## 1. Hook (0:00 to 0:40)

Stella has crossed a line [S1]. She didn't
feel a thing (estimate).

[pause 2]

## 2. Next

[scene S03]
It is **six** kilometres wide (estimate, [S8]). Dr. Smith agrees.
<!-- not spoken -->
| table | row |
"""


def test_markdown_chapters_and_cleanup():
    chapters = parse_script(MD, strip_patterns=PATTERNS)
    assert [c.title for c in chapters] == ["1. Hook (0:00 to 0:40)", "2. Next"]
    p1 = chapters[0].paragraphs[0]
    assert p1.sentences == ["Stella has crossed a line.", "She didn't feel a thing."]
    assert p1.extra_pause == 2.0
    p2 = chapters[1].paragraphs[0]
    assert p2.scene == "S03"
    assert p2.sentences == ["It is six kilometres wide.", "Dr. Smith agrees."]
    assert p2.index == 1 and p2.chapter == 1


def test_plain_text_paragraphs():
    chapters = parse_script("One. Two.\n\nThree?\n\n\nFour!", strip_patterns=PATTERNS)
    assert len(chapters) == 1
    assert [p.text for p in chapters[0].paragraphs] == ["One. Two.", "Three?", "Four!"]


def test_rule_after_heading_is_not_front_matter():
    chapters = parse_script("## A\n\nKeep me.\n\n---\n\nAnd me.", strip_patterns=PATTERNS)
    assert [p.text for p in chapters[0].paragraphs] == ["Keep me.", "And me."]


def test_spoken_headings():
    chapters = parse_script("## Intro\n\nHello there.", speak_headings=True)
    assert [p.text for p in chapters[0].paragraphs] == ["Intro", "Hello there."]
    assert chapters[0].paragraphs[0].is_heading


def test_sentence_split():
    assert split_sentences("It is 1.4 million km. J. Smith said so! Really? Yes.") == [
        "It is 1.4 million km.", "J. Smith said so!", "Really?", "Yes."]
    assert split_sentences('He said "stop." Then left.') == ['He said "stop."', "Then left."]
    assert split_sentences("Wait... what? See e.g. this. Yes.") == ["Wait... what?", "See e.g. this.", "Yes."]
