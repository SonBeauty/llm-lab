from llmlab.testing import load_target

ex = load_target("p03")


def test_dem_tan_suat():
    out = ex.dem_tan_suat(["a", "b", "a"])
    assert out == {"a": 2, "b": 1}, f"nhận {out}"


def test_dem_tan_suat_rong():
    assert ex.dem_tan_suat([]) == {}


def test_top_k():
    out = ex.top_k({"a": 3, "b": 1, "c": 3}, 2)
    assert out == [("a", 3), ("c", 3)], f"nhận {out} — hoà thì khoá nhỏ hơn đứng trước"


def test_top_k_it_hon_k():
    assert ex.top_k({"a": 1}, 5) == [("a", 1)]
    assert ex.top_k({}, 3) == []


def test_top_k_sap_giam_dan():
    out = ex.top_k({"x": 1, "y": 5, "z": 3}, 3)
    assert out == [("y", 5), ("z", 3), ("x", 1)], f"nhận {out}"


def test_gop():
    assert ex.gop({"x": 1}, {"y": 2}) == {"x": 1, "y": 2}
    assert ex.gop({"x": 1}, {"x": 9, "y": 2}) == {"x": 9, "y": 2}


def test_gop_khong_sua_dau_vao():
    a, b = {"x": 1}, {"x": 9}
    ex.gop(a, b)
    assert a == {"x": 1}, f"a đã bị sửa thành {a} — hãy tạo dict MỚI"
    assert b == {"x": 9}, f"b đã bị sửa thành {b}"


def test_tach_ho_ten():
    assert ex.tach_ho_ten("Nguyen Van An") == ("Nguyen Van", "An")


def test_tach_ho_ten_mot_tu():
    out = ex.tach_ho_ten("An")
    assert out == ("", "An"), f"nhận {out} — chỉ một từ thì họ là chuỗi rỗng"
