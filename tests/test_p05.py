from llmlab.testing import load_target

ex = load_target("p05")


def test_lay_co_khoa():
    assert ex.lay({"a": 1}, "a", 99) == 1


def test_lay_gia_tri_falsy():
    # bẫy quen tay từ JS: d[khoa] or mac_dinh sẽ trả nhầm 99
    assert ex.lay({"a": 0}, "a", 99) == 0, "giá trị 0 là hợp lệ, phải trả 0"
    assert ex.lay({"a": ""}, "a", 99) == "", "chuỗi rỗng là hợp lệ"
    assert ex.lay({"a": None}, "a", 99) is None, "None là giá trị hợp lệ"


def test_lay_thieu_khoa():
    assert ex.lay({}, "a", 99) == 99


def test_chia_an_toan():
    assert ex.chia_an_toan(6, 3) == 2.0


def test_chia_cho_khong():
    assert ex.chia_an_toan(1, 0) is None, "chia cho 0 phải trả None, không được để lỗi thoát ra"


def test_tong_so():
    out = ex.tong_so([1, "hai", 3.5, None])
    assert out == 4.5, f"nhận {out} — bỏ qua phần tử không phải số"


def test_tong_so_bo_bool():
    out = ex.tong_so([True, 1])
    assert out == 1, f"nhận {out} — True là int trong Python nhưng ở đây không tính"


def test_tong_so_rong():
    assert ex.tong_so([]) == 0


def test_can():
    assert ex.can(9) == 3.0


def test_can_so_am_nem_loi():
    try:
        ex.can(-1)
    except ValueError:
        return
    assert False, "can(-1) phải raise ValueError"
