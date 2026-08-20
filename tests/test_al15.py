import time

from llmlab.testing import load_target

ex = load_target("al15")


def test_lcs_vi_du():
    out = ex.lcs_length("abcde", "ace")
    assert out == 3, f"nhận {out} — dãy con chung là 'ace'"


def test_lcs_kinh_dien():
    out = ex.lcs_length("aggtab", "gxtxayb")
    assert out == 4, f"nhận {out} — dãy con chung là 'gtab'"


def test_lcs_khong_chung():
    out = ex.lcs_length("abc", "xyz")
    assert out == 0, f"nhận {out}"


def test_lcs_chuoi_rong():
    out = ex.lcs_length("", "abc")
    assert out == 0, f"nhận {out}"
    out = ex.lcs_length("", "")
    assert out == 0, f"nhận {out}"


def test_lcs_chua_nhau():
    out = ex.lcs_length("abc", "aXbXc")
    assert out == 3, f"nhận {out} — 'abc' là dãy con của 'aXbXc'"
    out = ex.lcs_length("aaaa", "aa")
    assert out == 2, f"nhận {out}"


def test_edit_kinh_dien():
    out = ex.edit_distance("kitten", "sitting")
    assert out == 3, f"nhận {out} — thay k->s, thay e->i, thêm g"
    out = ex.edit_distance("horse", "ros")
    assert out == 3, f"nhận {out}"


def test_edit_giong_nhau():
    out = ex.edit_distance("abc", "abc")
    assert out == 0, f"nhận {out}"
    out = ex.edit_distance("", "")
    assert out == 0, f"nhận {out}"


def test_edit_chuoi_rong():
    out = ex.edit_distance("", "abc")
    assert out == 3, f"nhận {out} — 3 lần thêm"
    out = ex.edit_distance("abc", "")
    assert out == 3, f"nhận {out} — 3 lần xoá"


def test_edit_hon_hop():
    out = ex.edit_distance("flaw", "lawn")
    assert out == 2, f"nhận {out} — xoá f đầu, thêm n cuối"
    out = ex.edit_distance("a", "b")
    assert out == 1, f"nhận {out} — một phép thay"


def test_toc_do_bang_dp():
    a = "ab" * 200  # 400 ký tự, deterministic
    b = "ba" * 200
    start = time.perf_counter()
    lcs = ex.lcs_length(a, b)
    dist = ex.edit_distance(a, b)
    elapsed = time.perf_counter() - start
    assert lcs == 399, f"nhận {lcs}"
    assert dist == 2, f"nhận {dist}"
    assert elapsed < 3.0, (
        f"chạy mất {elapsed:.2f}s trên 2 chuỗi 400 ký tự — đệ quy không "
        f"memo là O(2^n); cần bảng DP O(n*m)")
