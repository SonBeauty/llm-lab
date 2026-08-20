import time

from llmlab.testing import load_target

ex = load_target("al01")


def test_vi_du_co_ban():
    out = ex.two_sum([2, 7, 11, 15], 9)
    assert out == (0, 1), f"nhận {out}"


def test_cap_o_giua():
    out = ex.two_sum([5, 75, 25, 4], 100)
    assert out == (1, 2), f"nhận {out}"


def test_trung_gia_tri():
    out = ex.two_sum([3, 3], 6)
    assert out == (0, 1), f"nhận {out}"


def test_giu_chi_so_dau_tien():
    out = ex.two_sum([1, 3, 3, 4], 7)
    assert out == (1, 3), (
        f"nhận {out} — khi giá trị lặp lại, i phải là chỉ số xuất hiện ĐẦU TIÊN")


def test_so_am():
    out = ex.two_sum([-1, -2, 10, 3], 1)
    assert out == (1, 3), f"nhận {out}"


def test_khong_co_cap():
    assert ex.two_sum([1, 2, 3], 99) is None


def test_dem_cap():
    out = ex.count_pairs_with_sum([1, 1, 1], 2)
    assert out == 3, f"nhận {out}"


def test_dem_cap_hon_hop():
    out = ex.count_pairs_with_sum([1, 5, 3, 3], 6)
    assert out == 2, f"nhận {out}"
    out = ex.count_pairs_with_sum([2, 2, 2, 2], 4)
    assert out == 6, f"nhận {out}"


def test_toc_do_O_n():
    n = 50_000
    nums = list(range(n))
    start = time.perf_counter()
    out = ex.two_sum(nums, 2 * n - 3)  # cặp duy nhất: (n-2, n-1), nằm cuối
    elapsed = time.perf_counter() - start
    assert out == (n - 2, n - 1), f"nhận {out}"
    assert elapsed < 2.0, (
        f"chạy mất {elapsed:.2f}s trên 50.000 phần tử — có vẻ bạn đang duyệt "
        f"mọi cặp O(n²); dùng dict để đạt O(n)")
