from narrate.pronounce import Pronouncer


def test_whole_words_and_possessives():
    p = Pronouncer({"Gödel": "GER-dul", "Riemann": "REE-mahn"}, {"hilbert": "HIL-bert"})
    assert p("Gödel's proof and the Riemann hypothesis.") == \
        "GER-dul's proof and the REE-mahn hypothesis."
    assert p("Riemannian") == "Riemannian"           # not inside other words
    assert p("HILBERT and Hilbert") == "HIL-bert and HIL-bert"
    assert p.used_in("Ask Gödel") == {"Gödel"}


def test_longest_match_first():
    p = Pronouncer({"Karl": "KARL", "Karl Schwarzschild": "karl SHVARTS-shild"})
    assert p("Karl Schwarzschild") == "karl SHVARTS-shild"


def test_case_insensitive_by_default_and_exact_wins():
    p = Pronouncer({"spaghettification": "spa-getti-fih-KAY-shun"}, exact={"Bo": "BOH"})
    assert p("Spaghettification, or SPAGHETTIFICATION.") == \
        "spa-getti-fih-KAY-shun, or spa-getti-fih-KAY-shun."
    assert p("Bo and bo") == "BOH and bo"          # exact entries keep their capitals
    assert "SPAGHETTIFICATION" in p and "Bo" in p and "bo" not in p


def test_longest_phrase_first_across_tables():
    p = Pronouncer({"m87": "M eighty-seven"}, exact={"M87*": "M eighty-seven star"})
    assert p("M87* and M87.") == "M eighty-seven star and M eighty-seven."


def test_shared_and_video_dictionaries_merge(tmp_path):
    from narrate import config as C
    a = tmp_path / "a.toml"
    b = tmp_path / "b.toml"
    a.write_text('reviewed = ["Stella"]\n[words]\n"Gödel" = "GER-dull"\n"Euler" = "OY-ler"\n', encoding="utf-8")
    b.write_text('reviewed = ["Kiki"]\n[words]\n"Gödel" = "GUR-dle"\n', encoding="utf-8")
    p = Pronouncer(*C.load_pronunciations([a, b]))
    assert p("Gödel met Euler") == "GUR-dle met OY-ler"   # the video's file wins
    assert C.load_reviewed([a, b]) == {"Stella", "Kiki"}
