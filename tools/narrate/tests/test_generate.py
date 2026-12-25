import numpy as np

from narrate.generate import build_paragraph_audio, group_marks_by_sentence
from narrate.tts import WordMark


def test_group_marks_handles_numbers_and_respellings():
    spoken = ["The Sun is 1.4 million km.", "REE-mahn was right."]
    marks = [WordMark(w, i, i + 0.5) for i, w in enumerate(
        ["The", "Sun", "is", "1.4", "million", "km", "REE", "mahn", "was", "right"])]
    groups = group_marks_by_sentence(spoken, marks)
    assert [len(g) for g in groups] == [6, 4]


def _tone(seconds, sr):
    n = int(seconds * sr)
    return 0.3 * np.sin(2 * np.pi * 220 * np.arange(n) / sr).astype(np.float32)


def test_sentence_gaps_are_stretched_and_timings_follow():
    sr = 24000
    z = lambda s: np.zeros(int(s * sr), np.float32)  # noqa: E731
    # 0.2 s lead, word A (1 s), 0.1 s gap, word B (1 s), 0.2 s tail
    raw = np.concatenate([z(0.2), _tone(1, sr), z(0.1), _tone(1, sr), z(0.2)])
    marks = [WordMark("A", 0.2, 1.2), WordMark("B", 1.3, 2.3)]
    out, t = build_paragraph_audio(raw, sr, ["A.", "B."], ["A.", "B."], marks, 0.4)
    # leading/trailing silence trimmed to 30 ms; gap grown from 0.1 to ~0.4 s
    assert abs(len(out) / sr - (0.03 + 1 + 0.4 + 1 + 0.03)) < 0.03
    assert abs(t[0].start - 0.0) < 1e-6
    assert abs(t[1].start - (0.03 + 1 + 0.4)) < 0.03
    # the audio really is silent between the sentences
    gap = out[int((t[0].end + 0.02) * sr): int((t[1].start - 0.02) * sr)]
    assert len(gap) > 0.3 * sr and np.abs(gap).max() < 1e-3


def test_long_natural_gap_is_left_alone():
    sr = 24000
    z = lambda s: np.zeros(int(s * sr), np.float32)  # noqa: E731
    raw = np.concatenate([_tone(1, sr), z(0.6), _tone(1, sr)])
    marks = [WordMark("A", 0, 1), WordMark("B", 1.6, 2.6)]
    out, _ = build_paragraph_audio(raw, sr, ["A.", "B."], ["A.", "B."], marks, 0.4)
    assert abs(len(out) / sr - 2.6) < 0.05


def test_sentence_style_lifts_exclamations_and_questions():
    from narrate.generate import sentence_style
    tts = {"voice": "v", "rate": "+4%", "pitch": "+6Hz"}
    d = {"exclaim_rate": 4, "exclaim_pitch": 10, "question_rate": 2, "question_pitch": 5}
    assert sentence_style("It is a rock.", tts, d) == tts
    assert sentence_style("Past us!", tts, d)["pitch"] == "+16Hz"
    assert sentence_style("Past us!", tts, d)["rate"] == "+8%"
    assert sentence_style("Would you?", tts, {**d, "question_rate": -10})["rate"] == "-6%"
