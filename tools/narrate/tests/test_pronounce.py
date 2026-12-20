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
