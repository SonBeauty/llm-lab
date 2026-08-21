"""p01 — Biến, hàm, chuỗi, điều kiện.

Đọc LESSON.md của module trước. Nhiệm vụ: cài 4 hàm bên dưới, thay
`raise NotImplementedError` bằng code của bạn, rồi chấm bài:

    py learn.py run p01
"""

TITLE = "Biến, hàm, chuỗi, điều kiện"
HINTS = [
    "chao: f-string là template literal của Python — f\"Xin chào, {ten}!\" "
    "thay cho `Xin chào, ${ten}!` bên JS.",
    "phan_loai: Python không có switch; dùng if / elif / else. Xếp các mốc từ "
    "CAO xuống THẤP, vì elif đầu tiên đúng sẽ thắng.",
    "dem_tu: cau.split() không tham số tự gộp mọi khoảng trắng và bỏ chuỗi rỗng "
    "— khác hẳn cau.split(' '). Chuỗi toàn khoảng trắng cho [] nên len() ra 0.",
    "rut_gon: cắt chuỗi bằng text[:n] (giống text.slice(0, n) của JS), rồi nối "
    "thêm \"…\" bằng dấu +.",
]


def chao(ten: str) -> str:
    """Trả về lời chào.

    chao("An")  -> "Xin chào, An!"
    chao("")    -> "Xin chào, !"
    """
    # TODO: cài hàm này
    raise NotImplementedError


def phan_loai(diem: float) -> str:
    """Xếp loại theo điểm (thang 10).

    >= 8    -> "gioi"
    >= 6.5  -> "kha"
    >= 5    -> "trung binh"
    còn lại -> "yeu"

    phan_loai(9)   -> "gioi"
    phan_loai(6.5) -> "kha"
    phan_loai(2)   -> "yeu"
    """
    # TODO: cài hàm này
    raise NotImplementedError


def dem_tu(cau: str) -> int:
    """Đếm số từ, coi mọi khoảng trắng liên tiếp là một dấu cách.

    dem_tu("hoc python that vui")   -> 4
    dem_tu("  nhieu   khoang  ")    -> 2
    dem_tu("")                      -> 0
    dem_tu("     ")                 -> 0
    """
    # TODO: cài hàm này
    raise NotImplementedError


def rut_gon(text: str, n: int) -> str:
    """Cắt chuỗi còn tối đa n ký tự, phần bị cắt thay bằng dấu "…".

    Chuỗi đã ngắn hơn hoặc bằng n thì giữ nguyên, KHÔNG thêm "…".
    Kết quả khi bị cắt dài đúng n + 1 ký tự (n ký tự + dấu "…").

    rut_gon("xin chao cac ban", 7) -> "xin cha…"
    rut_gon("ngan", 10)            -> "ngan"
    rut_gon("ngan", 4)             -> "ngan"
    """
    # TODO: cài hàm này
    raise NotImplementedError
