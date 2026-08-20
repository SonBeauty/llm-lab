from llmlab.testing import load_target

ex = load_target("al02")


def test_reverse_words():
    out = ex.reverse_words("hoc AI moi ngay")
    assert out == "ngay moi AI hoc", f"nhận {out!r}"


def test_reverse_words_khoang_trang_thua():
    out = ex.reverse_words("  hoc  AI  ")
    assert out == "AI hoc", f"nhận {out!r} — khoảng trắng thừa phải bị chuẩn hoá"


def test_reverse_words_bien():
    assert ex.reverse_words("mot") == "mot"
    assert ex.reverse_words("   ") == ""
    assert ex.reverse_words("") == ""


def test_palindrome_don_gian():
    assert ex.is_palindrome_sach("Anna") is True
    assert ex.is_palindrome_sach("race a car") is False


def test_palindrome_bo_dau_cau():
    assert ex.is_palindrome_sach("A man, a plan, a canal: Panama") is True


def test_palindrome_rong_sau_loc():
    assert ex.is_palindrome_sach(".,!?") is True, "rỗng sau khi lọc -> True"
    assert ex.is_palindrome_sach("") is True


def test_palindrome_co_so():
    assert ex.is_palindrome_sach("1a2a1") is True
    assert ex.is_palindrome_sach("12321") is True
    assert ex.is_palindrome_sach("12345") is False


def test_rle():
    out = ex.run_length_encode("aaabbc")
    assert out == "a3b2c", f"nhận {out!r}"


def test_rle_khong_lap():
    out = ex.run_length_encode("abc")
    assert out == "abc", f"nhận {out!r} — nhóm 1 ký tự thì không ghi số"


def test_rle_nhom_tach_roi():
    out = ex.run_length_encode("aabaa")
    assert out == "a2ba2", f"nhận {out!r}"


def test_rle_bien():
    assert ex.run_length_encode("") == ""
    assert ex.run_length_encode("z") == "z"
    assert ex.run_length_encode("aaaaaaaaaaaa") == "a12"
