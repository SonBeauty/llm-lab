from llmlab.testing import load_target

ex = load_target("p04")


def test_tong_don():
    assert ex.tong_don([1, 2, 3]) == [1, 3, 6]


def test_tong_don_bien():
    assert ex.tong_don([5]) == [5]
    assert ex.tong_don([]) == []


def test_tong_don_so_am():
    assert ex.tong_don([5, -2, 1]) == [5, 3, 4]


def test_vi_tri_lon_nhat():
    assert ex.vi_tri_lon_nhat([1, 9, 3]) == 1


def test_vi_tri_lon_nhat_hoa():
    out = ex.vi_tri_lon_nhat([4, 4, 1])
    assert out == 0, f"nhận {out} — hoà thì lấy chỉ số NHỎ nhất"


def test_vi_tri_lon_nhat_rong():
    assert ex.vi_tri_lon_nhat([]) == -1, "danh sách rỗng phải trả -1"


def test_ghep():
    out = ex.ghep([1, 2, 3], ["a", "b"])
    assert out == [(1, "a"), (2, "b")], f"nhận {out} — zip cắt theo danh sách ngắn hơn"


def test_ghep_rong():
    assert ex.ghep([], [1, 2]) == []


def test_chung():
    out = ex.chung([1, 2, 2, 3], [2, 3, 4])
    assert out == [2, 3], f"nhận {out}"


def test_chung_khong_giao():
    assert ex.chung([1], [2]) == []
