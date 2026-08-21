from llmlab.testing import load_target

ex = load_target("p01")


def test_chao():
    assert ex.chao("An") == "Xin chào, An!", f"nhận {ex.chao('An')!r}"


def test_chao_rong():
    assert ex.chao("") == "Xin chào, !"


def test_phan_loai_cac_muc():
    assert ex.phan_loai(9) == "gioi"
    assert ex.phan_loai(7) == "kha"
    assert ex.phan_loai(5.5) == "trung binh"
    assert ex.phan_loai(2) == "yeu"


def test_phan_loai_dung_moc():
    # đúng ngay tại mốc vẫn phải thuộc bậc trên
    assert ex.phan_loai(8) == "gioi", "điểm 8 phải là gioi (>= 8)"
    assert ex.phan_loai(6.5) == "kha", "điểm 6.5 phải là kha (>= 6.5)"
    assert ex.phan_loai(5) == "trung binh", "điểm 5 phải là trung binh (>= 5)"


def test_dem_tu():
    assert ex.dem_tu("hoc python that vui") == 4


def test_dem_tu_nhieu_khoang_trang():
    out = ex.dem_tu("  nhieu   khoang  ")
    assert out == 2, f"nhận {out} — dùng .split() không tham số để gộp khoảng trắng"


def test_dem_tu_rong():
    assert ex.dem_tu("") == 0
    assert ex.dem_tu("     ") == 0, "chuỗi toàn khoảng trắng có 0 từ"


def test_rut_gon_cat():
    out = ex.rut_gon("xin chao cac ban", 7)
    assert out == "xin cha…", f"nhận {out!r}"


def test_rut_gon_giu_nguyen():
    assert ex.rut_gon("ngan", 10) == "ngan"
    assert ex.rut_gon("ngan", 4) == "ngan", "dài đúng bằng n thì không cắt"
