"""p04 — Vòng lặp có ích: enumerate, zip, set.

    py learn.py run p04
"""

TITLE = "enumerate, zip, set"
HINTS = [
    "tong_don: giữ một biến tong = 0, mỗi vòng cộng thêm rồi append vào kết quả. "
    "Đừng tính lại sum(nums[:i]) mỗi vòng — thành O(n²) không cần thiết.",
    "vi_tri_lon_nhat: for i, x in enumerate(nums) cho cả chỉ số lẫn giá trị "
    "(thay cho forEach((x, i) => ...) bên JS). Nhớ trả -1 khi danh sách rỗng.",
    "ghep: list(zip(a, b)) — zip tự dừng ở danh sách NGẮN hơn, không cần tự cắt.",
    "chung: set(a) & set(b) cho phần giao, rồi sorted(...) để thứ tự xác định. "
    "set bỏ trùng lặp nên kết quả không bao giờ có phần tử lặp.",
]


def tong_don(nums: list) -> list:
    """Tổng tích luỹ: phần tử thứ i là tổng của nums[0..i].

    tong_don([1, 2, 3]) -> [1, 3, 6]
    tong_don([5])       -> [5]
    tong_don([])        -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def vi_tri_lon_nhat(nums: list) -> int:
    """Chỉ số của phần tử lớn nhất; hoà thì lấy chỉ số NHỎ nhất.

    Danh sách rỗng trả về -1.

    vi_tri_lon_nhat([1, 9, 3])    -> 1
    vi_tri_lon_nhat([4, 4, 1])    -> 0
    vi_tri_lon_nhat([])           -> -1
    """
    # TODO: cài hàm này
    raise NotImplementedError


def ghep(a: list, b: list) -> list:
    """Ghép hai danh sách thành danh sách các cặp, cắt theo cái NGẮN hơn.

    ghep([1, 2, 3], ["a", "b"]) -> [(1, "a"), (2, "b")]
    ghep([], [1, 2])            -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def chung(a: list, b: list) -> list:
    """Các phần tử có mặt ở CẢ hai danh sách, không lặp, sắp tăng dần.

    chung([1, 2, 2, 3], [2, 3, 4]) -> [2, 3]
    chung([1], [2])                -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError
