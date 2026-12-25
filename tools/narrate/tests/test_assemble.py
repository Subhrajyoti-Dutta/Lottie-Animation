import numpy as np

from narrate.assemble import assemble
from narrate.generate import Clip, SentenceTiming
from narrate.script import parse_script

PAUSES = {"sentence": 0.4, "paragraph": 2.0, "chapter": 5.0, "lead_in": 0.5, "tail": 1.5}


def timeline(hold):
    chapters = parse_script("## 1. A\n\nOne.\n\nTwo.\n\n## 2. B\n\nThree.\n")
    paras = [p for c in chapters for p in c.paragraphs if not p.is_heading]
    clips = [Clip(p, np.zeros(1000, np.float32), [SentenceTiming(p.text, 0.0, 1.0)]) for p in paras]
    return assemble(chapters, clips, 1000, dict(PAUSES, hold=hold))


def test_hold_moves_only_the_paragraph_end():
    a, b = timeline(0.0), timeline(0.8)
    assert a.duration == b.duration
    assert [p["start"] for p in a.paragraphs] == [p["start"] for p in b.paragraphs]
    assert [round(y["end"] - x["end"], 3) for x, y in zip(a.paragraphs, b.paragraphs)] == [0.8, 0.0, 0.0]
    assert b.paragraphs[0]["sentences"][-1]["end"] == a.paragraphs[0]["sentences"][-1]["end"]
