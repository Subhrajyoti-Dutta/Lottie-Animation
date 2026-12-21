from narrate.pronounce import Pronouncer
from narrate.script import parse_script
from narrate import words as W


class FakeList(W.WordList):
    def __init__(self, z):
        self.kind = "fake"
        self._set = None
        self._zipf = lambda w, lang: z.get(w, 5.0)


def test_scan_flags_names_rare_words_digits_and_skips_reviewed():
    ch = parse_script("Stella met Kiki near M87 and felt spaghettification. Physics is fine.")
    wl = FakeList({"stella": 3.7, "kiki": 3.0, "spaghettification": 0.0, "m87": 1.5})
    review, covered = W.scan(ch, Pronouncer({"M87": "M eighty-seven"}), wl, reviewed={"Stella"})
    got = {f.word: f.reasons for f in review}
    assert set(got) == {"Kiki", "spaghettification"}
    assert "name or rare capitalised word" in got["Kiki"]
    assert [f.word for f in covered] == ["M87"]


def test_compare_ignores_numbers_and_flags_wrong_words():
    paras = [{"index": 0, "scene": "S01", "heading": False, "start": 0.0, "end": 5.0,
              "text": "In twelve seconds she meets spaghettification."}]
    heard = [(0.1, 0.2, " In"), (0.3, 0.5, " 12"), (0.6, 0.9, " seconds"), (1.0, 1.1, " she"),
             (1.2, 1.4, " meets"), (1.5, 1.9, " spaghetti"), (2.0, 2.4, " fiction.")]
    issues = W.compare(paras, heard)
    assert len(issues) == 1
    assert issues[0]["expected"] == "spaghettification"
    assert issues[0]["heard"] == "spaghetti fiction"
    assert issues[0]["scene"] == "S01"
