from llmlab.testing import load_target

ex = load_target("ex10")


def _approx(a, b, tol=1e-12):
    return abs(a - b) <= tol


def test_rrf_diem_va_thu_tu():
    out = ex.reciprocal_rank_fusion([["a", "b", "c"], ["b", "a", "d"]], k=60)
    ids = [i for i, _ in out]
    # a và b cùng điểm (1/61 + 1/62) -> hoà, "a" nhỏ hơn đứng trước;
    # c và d cùng điểm (1/63) -> hoà, "c" đứng trước
    assert ids == ["a", "b", "c", "d"], f"nhận {ids}"
    scores = dict(out)
    assert _approx(scores["a"], 1 / 61 + 1 / 62), f"nhận {scores['a']}"
    assert _approx(scores["c"], 1 / 63)
    assert _approx(scores["d"], 1 / 63)


def test_rrf_mot_bang():
    out = ex.reciprocal_rank_fusion([["x", "y"]], k=60)
    assert [i for i, _ in out] == ["x", "y"]


def test_doc_o_ca_hai_bang_thang():
    out = ex.reciprocal_rank_fusion([["a", "b"], ["b", "c"]], k=60)
    assert out[0][0] == "b", "tài liệu có mặt ở cả hai bảng phải đứng đầu"


def test_hybrid_search():
    ids = ex.hybrid_search(["a", "b"], ["b", "c"], top_n=2)
    assert ids == ["b", "a"], f"nhận {ids}"


def test_hybrid_search_khong_cat():
    ids = ex.hybrid_search(["a"], ["b"])
    assert sorted(ids) == ["a", "b"]
