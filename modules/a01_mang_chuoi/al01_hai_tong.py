"""al01 — Two Sum: bài mở màn kinh điển của mọi vòng phỏng vấn.

Cho danh sách số và một tổng đích, tìm CẶP CHỈ SỐ (i, j) với i < j sao cho
nums[i] + nums[j] == target. Cách ngây thơ duyệt mọi cặp là O(n²); cách chuẩn
dùng dict chỉ O(n): vừa duyệt vừa nhớ "giá trị này nằm ở chỉ số nào".

    py learn.py run al01
"""

TITLE = "Two Sum: tìm cặp có tổng cho trước"
HINTS = [
    "Dùng dict seen = {giá_trị: chỉ_số}. Duyệt từng phần tử x tại j: nếu "
    "target - x đã có trong seen thì trả về (seen[target - x], j).",
    "Thêm x vào seen SAU khi kiểm tra — để không dùng chính nó hai lần, và "
    "tự nhiên xử lý được [3, 3] target 6. Khi giá trị lặp lại, giữ CHỈ SỐ "
    "ĐẦU TIÊN: seen.setdefault(x, j).",
    "count_pairs_with_sum: dict đếm số lần xuất hiện; với mỗi x, cộng thêm "
    "số lần (target - x) đã xuất hiện TRƯỚC đó, rồi mới đếm x vào dict.",
]


def two_sum(nums, target):
    """Trả về tuple (i, j), i < j, sao cho nums[i] + nums[j] == target.

    Không có cặp nào -> None. Nếu nhiều cặp: trả về cặp có j nhỏ nhất; nếu
    giá trị lặp lại thì i là chỉ số xuất hiện ĐẦU TIÊN của giá trị đó.
    Phải chạy O(n) — có test tốc độ trên 50.000 phần tử.

    two_sum([2, 7, 11, 15], 9)  -> (0, 1)
    two_sum([3, 3], 6)          -> (0, 1)
    two_sum([1, 2], 99)         -> None
    """
    # TODO: cài hàm này
    raise NotImplementedError


def count_pairs_with_sum(nums, target):
    """Đếm SỐ CẶP (i, j), i < j, có nums[i] + nums[j] == target. Cũng O(n).

    count_pairs_with_sum([1, 1, 1], 2)     -> 3
    count_pairs_with_sum([1, 5, 3, 3], 6)  -> 2
    """
    # TODO: cài hàm này
    raise NotImplementedError
