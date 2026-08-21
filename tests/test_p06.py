from llmlab.testing import load_target

ex = load_target("p06")


def moi_so_tay():
    s = ex.SoTay()
    s.them("Hop dong", "Thoi han hop dong la 12 thang")
    s.them("Nghi phep", "Nhan vien duoc nghi 12 ngay phep mot nam")
    return s


def test_so_tay_moi_rong():
    assert len(ex.SoTay()) == 0, "sổ tay mới phải rỗng — cài __len__ chưa?"


def test_them_tra_ve_id_tang_dan():
    s = ex.SoTay()
    assert s.them("A", "noi dung a") == 0, "ghi chú đầu tiên có id 0"
    assert s.them("B", "noi dung b") == 1


def test_len_sau_khi_them():
    assert len(moi_so_tay()) == 2


def test_lay():
    out = moi_so_tay().lay(0)
    assert out == {"tieu_de": "Hop dong", "noi_dung": "Thoi han hop dong la 12 thang"}, \
        f"nhận {out}"


def test_lay_id_khong_ton_tai():
    s = moi_so_tay()
    assert s.lay(99) is None, "id vượt quá phải trả None"
    assert s.lay(-1) is None, "id âm phải trả None (Python cho phép chỉ số âm!)"


def test_tim():
    out = moi_so_tay().tim("nghi")
    assert out == [1], f"nhận {out}"


def test_tim_khong_phan_biet_hoa_thuong():
    out = moi_so_tay().tim("HOP DONG")
    assert out == [0], f"nhận {out} — so sánh sau khi .lower() cả hai phía"


def test_tim_nhieu_ket_qua_theo_thu_tu():
    s = moi_so_tay()
    out = s.tim("12")
    assert out == [0, 1], f"nhận {out} — kết quả theo id tăng dần"


def test_tim_khong_thay():
    assert moi_so_tay().tim("khong-co-tu-nay") == []
