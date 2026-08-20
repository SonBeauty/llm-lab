import math

from llmlab.testing import load_target

ex = load_target("ex08")

CORPUS = [
    ["mèo", "ăn", "cá"],
    ["chó", "ăn", "xương"],
    ["mèo", "và", "chó", "chơi", "với", "nhau"],
]


def _approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_idf():
    bm = ex.BM25(CORPUS)
    # df("mèo") = 2, N = 3 -> idf = ln((3 - 2 + 0.5) / (2 + 0.5) + 1) = ln(1.6)
    assert _approx(bm.idf["mèo"], math.log(1.6)), f"nhận {bm.idf['mèo']}"


def test_score_khong_chua_tu():
    bm = ex.BM25(CORPUS)
    assert bm.score(["mèo"], 1) == 0.0, "tài liệu không chứa từ phải được 0 điểm"


def test_tu_la_diem_0():
    bm = ex.BM25(CORPUS)
    assert bm.score(["tôm"], 0) == 0.0, "từ ngoài corpus phải đóng góp 0"


def test_uu_tien_tai_lieu_ngan():
    bm = ex.BM25(CORPUS)
    out = bm.search(["mèo"], 2)
    # cả doc 0 và doc 2 chứa "mèo" 1 lần, nhưng doc 0 ngắn hơn -> điểm cao hơn
    assert [i for i, _ in out] == [0, 2], f"nhận {out}"
    assert out[0][1] > out[1][1]


def test_gia_tri_diem():
    bm = ex.BM25(CORPUS)
    # doc 0: tf=1, |d|=3, avgdl=4 -> denom = 1 + 1.5*(1 - 0.75 + 0.75*3/4)
    idf = math.log(1.6)
    expected = idf * (1 * 2.5) / (1 + 1.5 * (0.25 + 0.75 * 3 / 4))
    assert _approx(bm.score(["mèo"], 0), expected, tol=1e-9), \
        f"nhận {bm.score(['mèo'], 0)}, kỳ vọng {expected}"


def test_query_lap_tu():
    bm = ex.BM25(CORPUS)
    assert _approx(bm.score(["mèo", "mèo"], 0), 2 * bm.score(["mèo"], 0))
