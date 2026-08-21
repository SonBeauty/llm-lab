"""p02 — Danh sách (list): lát cắt, vòng lặp, comprehension.

    py learn.py run p02
"""

TITLE = "Danh sách: lát cắt & comprehension"
HINTS = [
    "binh_phuong: comprehension [x * x for x in nums] chính là nums.map(x => x * x). "
    "Đọc từ giữa ra: `for x in nums` chạy trước, `x * x` là thứ được thu.",
    "loc_chan: thêm điều kiện vào cuối — [x for x in nums if x % 2 == 0] "
    "chính là nums.filter(...).",
    "n_cuoi: items[-n:] lấy n phần tử cuối, NHƯNG n = 0 thì -0 vẫn là 0 nên "
    "items[-0:] trả về CẢ danh sách. Phải chặn trường hợp n <= 0 trước.",
    "cap_lien_ke: zip(items, items[1:]) ghép mỗi phần tử với phần tử ngay sau nó; "
    "bọc list(...) để ra danh sách các tuple.",
]


def binh_phuong(nums: list) -> list:
    """Bình phương từng số, giữ nguyên thứ tự.

    binh_phuong([1, 2, 3]) -> [1, 4, 9]
    binh_phuong([])        -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def loc_chan(nums: list) -> list:
    """Giữ lại các số chẵn, giữ nguyên thứ tự.

    loc_chan([1, 2, 3, 4]) -> [2, 4]
    loc_chan([1, 3])       -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def n_cuoi(items: list, n: int) -> list:
    """Trả về n phần tử CUỐI của danh sách, giữ nguyên thứ tự.

    n lớn hơn số phần tử thì trả về toàn bộ. n <= 0 thì trả về [].

    n_cuoi([1, 2, 3, 4, 5], 2)  -> [4, 5]
    n_cuoi([1, 2], 10)          -> [1, 2]
    n_cuoi([1, 2, 3], 0)        -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def cap_lien_ke(items: list) -> list:
    """Ghép mỗi phần tử với phần tử ĐỨNG NGAY SAU nó.

    Danh sách n phần tử cho ra n - 1 cặp (dưới 2 phần tử thì cho []).
    Đây đúng là bước đầu của thuật toán BPE ở bài ex01 sau này.

    cap_lien_ke(["a", "b", "c"]) -> [("a", "b"), ("b", "c")]
    cap_lien_ke([1, 2])          -> [(1, 2)]
    cap_lien_ke(["x"])           -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError
