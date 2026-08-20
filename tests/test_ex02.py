from llmlab.testing import load_target

ex = load_target("ex02")


def _approx(a, b, tol=1e-6):
    return abs(a - b) <= tol


def test_softmax_deu():
    probs = ex.softmax([0.0, 0.0])
    assert _approx(probs[0], 0.5) and _approx(probs[1], 0.5), f"nhận {probs}"


def test_softmax_gia_tri():
    probs = ex.softmax([1.0, 0.0])
    assert _approx(probs[0], 0.7310585786), f"nhận {probs[0]}"
    assert _approx(sum(probs), 1.0)


def test_softmax_temperature():
    nhon = ex.softmax([2.0, 0.0], temperature=0.5)
    phang = ex.softmax([2.0, 0.0], temperature=2.0)
    assert nhon[0] > phang[0], "T nhỏ phải cho phân bố nhọn hơn T lớn"
    assert _approx(sum(nhon), 1.0) and _approx(sum(phang), 1.0)


def test_softmax_temperature_khong_hop_le():
    try:
        ex.softmax([1.0, 2.0], temperature=0)
    except ValueError:
        return
    raise AssertionError("temperature <= 0 phải raise ValueError")


def test_greedy():
    assert ex.greedy([0.1, 0.5, 0.4]) == 1
    assert ex.greedy([0.5, 0.5]) == 0, "hoà nhau phải lấy chỉ số nhỏ nhất"


def test_top_p():
    assert ex.top_p_indices([0.5, 0.3, 0.15, 0.05], 0.8) == [0, 1]
    assert ex.top_p_indices([0.5, 0.3, 0.15, 0.05], 0.5) == [0]
    assert ex.top_p_indices([0.5, 0.3, 0.15, 0.05], 1.0) == [0, 1, 2, 3]


def test_top_p_hoa_nhau():
    assert ex.top_p_indices([0.25, 0.25, 0.25, 0.25], 0.5) == [0, 1]
