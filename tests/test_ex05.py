from llmlab.testing import load_target

ex = load_target("ex05")


def _approx(a, b, tol=1e-9):
    return abs(a - b) <= tol


def test_dot():
    assert ex.dot([1, 2], [3, 4]) == 11


def test_dot_khac_do_dai():
    try:
        ex.dot([1, 2], [1, 2, 3])
    except ValueError:
        return
    raise AssertionError("vector khác độ dài phải raise ValueError")


def test_norm():
    assert _approx(ex.norm([3, 4]), 5.0)


def test_cosine_vuong_goc():
    assert _approx(ex.cosine_similarity([1, 0], [0, 1]), 0.0)


def test_cosine_cung_huong():
    assert _approx(ex.cosine_similarity([1, 1], [2, 2]), 1.0, tol=1e-6)


def test_cosine_vector_khong():
    assert ex.cosine_similarity([0, 0], [1, 2]) == 0.0


def test_top_k():
    vectors = [[1, 0], [0, 1], [0.5, 0.5], [-1, 0]]
    out = ex.top_k([1, 0], vectors, 2)
    assert [i for i, _ in out] == [0, 2], f"nhận {out}"
    assert _approx(out[0][1], 1.0, tol=1e-6)


def test_top_k_lon_hon_so_vector():
    out = ex.top_k([1, 0], [[1, 0], [0, 1]], 10)
    assert len(out) == 2
