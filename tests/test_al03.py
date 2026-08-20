import time

from llmlab.testing import load_target

ex = load_target("al03")


def test_max_sum_k():
    out = ex.max_sum_k([2, 1, 5, 1, 3, 2], 3)
    assert out == 9, f"nhận {out} — cửa sổ tốt nhất là [5, 1, 3]"


def test_max_sum_k_bang_1():
    out = ex.max_sum_k([4, -1, 7, 2], 1)
    assert out == 7, f"nhận {out}"


def test_max_sum_k_toan_am():
    out = ex.max_sum_k([-5, -2, -8, -1], 2)
    assert out == -7, f"nhận {out} — cửa sổ [-5, -2]"


def test_max_sum_k_bang_do_dai():
    out = ex.max_sum_k([1, 2, 3], 3)
    assert out == 6, f"nhận {out}"


def test_max_sum_k_khong_hop_le():
    for k in (0, -1, 5):
        try:
            ex.max_sum_k([1, 2, 3], k)
        except ValueError:
            continue
        raise AssertionError(f"k = {k} phải raise ValueError")


def test_longest_unique():
    assert ex.longest_unique_len("abcabcbb") == 3
    assert ex.longest_unique_len("bbbbb") == 1
    assert ex.longest_unique_len("pwwkew") == 3


def test_longest_unique_bien():
    assert ex.longest_unique_len("") == 0
    assert ex.longest_unique_len("abcdef") == 6


def test_longest_unique_con_tro_trai_khong_lui():
    # "tmmzuxt": đáp án 5 ("mzuxt"). Nếu left bị kéo lùi khi gặp 't' cũ -> sai
    out = ex.longest_unique_len("tmmzuxt")
    assert out == 5, f"nhận {out} — con trỏ trái chỉ được tiến, không lùi"


def test_toc_do_max_sum_k():
    nums = list(range(200_000))
    start = time.perf_counter()
    out = ex.max_sum_k(nums, 100_000)
    elapsed = time.perf_counter() - start
    assert out == sum(range(100_000, 200_000)), f"nhận {out}"
    assert elapsed < 2.0, (
        f"chạy mất {elapsed:.2f}s — có vẻ bạn tính lại tổng cho từng cửa sổ "
        f"(O(n·k)); hãy trượt cửa sổ để đạt O(n)")


def test_toc_do_longest_unique():
    s = "".join(chr(97 + i % 26) for i in range(100_000))
    start = time.perf_counter()
    out = ex.longest_unique_len(s)
    elapsed = time.perf_counter() - start
    assert out == 26, f"nhận {out}"
    assert elapsed < 2.0, (
        f"chạy mất {elapsed:.2f}s — có vẻ bạn thử mọi vị trí bắt đầu (O(n²)); "
        f"hãy dùng two-pointer để đạt O(n)")
