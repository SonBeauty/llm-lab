import math

from llmlab.testing import load_target

ex = load_target("ex06")


def _approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_tokenize_tieng_viet():
    assert ex.tokenize("Xin chào, thế-giới!") == ["xin", "chào", "thế", "giới"]


def test_tokenize_rong():
    assert ex.tokenize("...!!!") == []


def test_build_vocab():
    assert ex.build_vocab([["b", "a"], ["a", "c"]]) == {"a": 0, "b": 1, "c": 2}


def test_idf():
    idf = ex.compute_idf([["a", "b"], ["a", "c"]])
    assert _approx(idf["a"], 0.0), "từ có mặt trong mọi tài liệu phải có idf = 0"
    assert _approx(idf["b"], math.log(2)), f"nhận {idf['b']}"


def test_tfidf_vector():
    vocab = {"a": 0, "b": 1, "c": 2}
    idf = {"a": 0.0, "b": math.log(2), "c": 1.0}
    vec = ex.tfidf_vector(["a", "b"], vocab, idf)
    assert len(vec) == 3
    assert _approx(vec[0], 0.0)
    assert _approx(vec[1], 0.5 * math.log(2))
    assert _approx(vec[2], 0.0)


def test_tfidf_vector_rong():
    assert ex.tfidf_vector([], {"a": 0}, {"a": 1.0}) == [0.0] or \
        ex.tfidf_vector([], {"a": 0}, {"a": 1.0}) == [0]


def test_search_tim_dung_tai_lieu():
    docs = [
        "hợp đồng lao động và mức lương cơ bản",
        "quy định nghỉ phép năm của nhân viên",
        "món phở bò Hà Nội ngon nổi tiếng",
    ]
    ranked = ex.search("mức lương trong hợp đồng", docs)
    assert ranked[0][0] == 0, f"tài liệu 0 phải đứng đầu, nhận {ranked}"
    assert ranked[0][1] > 0
