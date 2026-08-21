"""p05 — None, ngoại lệ, kiểm tra kiểu.

    py learn.py run p05
"""

TITLE = "None, ngoại lệ, kiểm tra kiểu"
HINTS = [
    "lay: dùng `if khoa in d` để hỏi CÓ KHOÁ HAY KHÔNG. Cách quen tay của JS "
    "(d[khoa] or mac_dinh) sai ở đây: giá trị 0, \"\" hay None là khoá CÓ thật "
    "nhưng vẫn bị coi là falsy và trả nhầm mac_dinh.",
    "chia_an_toan: bọc phép chia trong try / except ZeroDivisionError: return None. "
    "Python bắt lỗi bằng loại lỗi, không phải if lồng nhau.",
    "tong_so: isinstance(x, (int, float)) kiểm tra kiểu. Riêng True/False cũng là "
    "int trong Python, nên phải loại bool ra trước bằng isinstance(x, bool).",
    "can: import math ở đầu file rồi math.sqrt(x); với x < 0 thì "
    "raise ValueError(\"...\") — raise chính là throw của JS.",
]


def lay(d: dict, khoa: str, mac_dinh):
    """Lấy d[khoa]; CHỈ khi không có khoá đó mới trả mac_dinh.

    Giá trị 0, "" hay None đều là giá trị hợp lệ và phải được trả về nguyên vẹn.

    lay({"a": 1}, "a", 99)      -> 1
    lay({"a": 0}, "a", 99)      -> 0
    lay({"a": None}, "a", 99)   -> None
    lay({}, "a", 99)            -> 99
    """
    # TODO: cài hàm này
    raise NotImplementedError


def chia_an_toan(a: float, b: float):
    """Trả a / b; chia cho 0 thì trả None thay vì để chương trình chết.

    chia_an_toan(6, 3) -> 2.0
    chia_an_toan(1, 0) -> None
    """
    # TODO: cài hàm này
    raise NotImplementedError


def tong_so(items: list) -> float:
    """Cộng các phần tử là SỐ (int hoặc float), bỏ qua mọi thứ khác.

    True/False tuy là int trong Python nhưng ở đây KHÔNG tính là số.

    tong_so([1, "hai", 3.5, None]) -> 4.5
    tong_so([True, 1])             -> 1
    tong_so([])                    -> 0
    """
    # TODO: cài hàm này
    raise NotImplementedError


def can(x: float) -> float:
    """Căn bậc hai của x. x < 0 thì raise ValueError.

    can(9)   -> 3.0
    can(-1)  -> ném ValueError
    """
    # TODO: cài hàm này
    raise NotImplementedError
