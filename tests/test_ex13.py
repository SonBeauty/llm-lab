from llmlab.testing import load_target

ex = load_target("ex13")


def _approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_normalize():
    assert ex.normalize("  Xin CHÀO,  thế giới!! ") == "xin chào thế giới"


def test_exact_match():
    assert ex.exact_match("Hà Nội.", "hà nội") is True
    assert ex.exact_match("Hà Nội", "Sài Gòn") is False


def test_f1_trung_khit():
    assert _approx(ex.token_f1("hà nội", "Hà Nội!"), 1.0)


def test_f1_khong_giao():
    assert _approx(ex.token_f1("mèo", "chó"), 0.0)


def test_f1_mot_phan():
    # pred 4 token, gold 2 token, chung 2 -> p=0.5, r=1.0 -> f1 = 2/3
    assert _approx(ex.token_f1("hà nội việt nam", "hà nội"), 2 / 3, tol=1e-6)


def test_f1_rong():
    assert _approx(ex.token_f1("", ""), 1.0)
    assert _approx(ex.token_f1("gì đó", ""), 0.0)


def test_evaluate():
    golden = [
        {"question": "Thủ đô Việt Nam?", "answer": "Hà Nội"},
        {"question": "1 + 1?", "answer": "2"},
    ]
    dap_an = {"Thủ đô Việt Nam?": "hà nội", "1 + 1?": "3"}
    report = ex.evaluate(golden, lambda q: dap_an[q])
    assert report["n"] == 2
    assert _approx(report["exact_match"], 0.5)
    assert len(report["items"]) == 2
    assert report["items"][0]["em"] is True
    assert report["items"][1]["em"] is False
    assert report["items"][0]["predicted"] == "hà nội"
