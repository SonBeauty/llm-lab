from llmlab.testing import load_target

ex = load_target("p02")


def test_binh_phuong():
    assert ex.binh_phuong([1, 2, 3]) == [1, 4, 9]
    assert ex.binh_phuong([]) == []


def test_binh_phuong_giu_thu_tu():
    assert ex.binh_phuong([3, 1, 2]) == [9, 1, 4]


def test_loc_chan():
    assert ex.loc_chan([1, 2, 3, 4]) == [2, 4]
    assert ex.loc_chan([1, 3]) == []


def test_loc_chan_co_so_0():
    assert ex.loc_chan([0, 1]) == [0], "0 là số chẵn"


def test_n_cuoi():
    assert ex.n_cuoi([1, 2, 3, 4, 5], 2) == [4, 5]


def test_n_cuoi_n_lon_hon():
    assert ex.n_cuoi([1, 2], 10) == [1, 2]


def test_n_cuoi_bang_0():
    out = ex.n_cuoi([1, 2, 3], 0)
    assert out == [], f"nhận {out} — items[-0:] trả về cả danh sách, phải chặn n <= 0"


def test_cap_lien_ke():
    out = ex.cap_lien_ke(["a", "b", "c"])
    assert out == [("a", "b"), ("b", "c")], f"nhận {out}"


def test_cap_lien_ke_ngan():
    assert ex.cap_lien_ke([1, 2]) == [(1, 2)]
    assert ex.cap_lien_ke(["x"]) == [], "dưới 2 phần tử thì không có cặp nào"
    assert ex.cap_lien_ke([]) == []
