"""al03 — Cửa sổ trượt: biến câu hỏi "mọi đoạn con" O(n²) thành một lần duyệt O(n).

Câu hỏi dạng "đoạn con LIÊN TIẾP tốt nhất" xuất hiện dày đặc: tổng lớn nhất
của k phần tử, chuỗi con không lặp dài nhất... Thay vì xét lại từng đoạn từ
đầu, ta giữ một CỬA SỔ và cập nhật khi trượt: thêm phần tử mới ở mép phải,
bớt phần tử cũ ở mép trái — mỗi phần tử chỉ bị "chạm" số lần không đổi.

    py learn.py run al03
"""

TITLE = "Cửa sổ trượt: tổng k phần tử, chuỗi con không lặp"
HINTS = [
    "max_sum_k: kiểm tra k trước tiên (k <= 0 hoặc k > len(nums) -> raise "
    "ValueError). Tính tổng k phần tử đầu MỘT lần làm cửa sổ xuất phát.",
    "Sau đó trượt: với i từ k đến hết, window += nums[i] - nums[i - k] rồi "
    "cập nhật best. Tuyệt đối không sum(nums[i:i+k]) trong vòng lặp — đó là "
    "O(n·k), test tốc độ sẽ bắt.",
    "longest_unique_len: hai con trỏ + dict last = {ký_tự: chỉ_số gặp gần "
    "nhất}. Duyệt right qua chuỗi: nếu s[right] từng gặp tại vị trí >= left "
    "thì left = last[s[right]] + 1 (con trỏ trái chỉ tiến, không lùi); rồi "
    "cập nhật last[s[right]] = right và best = max(best, right - left + 1).",
]


def max_sum_k(nums, k):
    """Tổng lớn nhất của k phần tử LIÊN TIẾP trong nums. Phải chạy O(n).

    k <= 0 hoặc k > len(nums) -> raise ValueError.
    Có test tốc độ trên 200.000 phần tử với k = 100.000 — cách tính lại tổng
    cho từng cửa sổ sẽ trượt.

    max_sum_k([2, 1, 5, 1, 3, 2], 3)  -> 9     (cửa sổ [5, 1, 3])
    max_sum_k([4, -1, 7, 2], 1)       -> 7
    max_sum_k([-5, -2, -8, -1], 2)    -> -7    (cửa sổ [-5, -2])
    max_sum_k([1, 2, 3], 5)           -> ValueError
    """
    # TODO: cài hàm này
    raise NotImplementedError


def longest_unique_len(s):
    """Độ dài chuỗi con LIÊN TIẾP dài nhất không có ký tự lặp. Phải chạy O(n).

    Có test tốc độ trên chuỗi 100.000 ký tự — cách thử mọi vị trí bắt đầu
    O(n²) sẽ trượt.

    longest_unique_len("abcabcbb")  -> 3    ("abc")
    longest_unique_len("bbbbb")     -> 1
    longest_unique_len("pwwkew")    -> 3    ("wke")
    longest_unique_len("")          -> 0
    """
    # TODO: cài hàm này
    raise NotImplementedError
