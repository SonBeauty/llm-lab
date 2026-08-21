"""p03 — dict và tuple: hai kiểu dữ liệu bạn sẽ dùng ở mọi bài sau.

    py learn.py run p03
"""

TITLE = "dict & tuple"
HINTS = [
    "dem_tan_suat: dem[x] = dem.get(x, 0) + 1 — .get(khoa, mac_dinh) trả về "
    "mac_dinh khi chưa có khoa, thay cho `dem[x] = (dem[x] || 0) + 1` bên JS.",
    "top_k: sorted(dem.items(), key=lambda cap: (-cap[1], cap[0])) — dấu trừ đảo "
    "chiều số đếm (giảm dần) trong khi tên vẫn tăng dần. Rồi cắt [:k].",
    "gop: tạo dict mới bằng dict(a) rồi .update(b) — đừng sửa thẳng a, vì dict "
    "truyền vào hàm là THAM CHIẾU, sửa nó là sửa cả biến của người gọi.",
    "tach_ho_ten: phan = full.split(); ho = ' '.join(phan[:-1]); ten = phan[-1]. "
    "Trả về ho, ten (không cần ngoặc) là đã thành tuple.",
]


def dem_tan_suat(items: list) -> dict:
    """Đếm số lần xuất hiện của mỗi phần tử.

    dem_tan_suat(["a", "b", "a"]) -> {"a": 2, "b": 1}
    dem_tan_suat([])              -> {}
    """
    # TODO: cài hàm này
    raise NotImplementedError


def top_k(dem: dict, k: int) -> list:
    """k phần tử có số đếm CAO NHẤT, dạng danh sách cặp (khoa, so_dem).

    Bằng điểm thì khoá nhỏ hơn theo thứ tự từ điển đứng trước — luật này làm
    kết quả xác định, chạy lại luôn ra như nhau.

    top_k({"a": 3, "b": 1, "c": 3}, 2) -> [("a", 3), ("c", 3)]
    top_k({"a": 1}, 5)                 -> [("a", 1)]
    top_k({}, 3)                       -> []
    """
    # TODO: cài hàm này
    raise NotImplementedError


def gop(a: dict, b: dict) -> dict:
    """Gộp hai dict thành dict MỚI; trùng khoá thì giá trị của b thắng.

    Hàm KHÔNG được sửa a hay b.

    gop({"x": 1}, {"y": 2})          -> {"x": 1, "y": 2}
    gop({"x": 1}, {"x": 9, "y": 2})  -> {"x": 9, "y": 2}
    """
    # TODO: cài hàm này
    raise NotImplementedError


def tach_ho_ten(full: str) -> tuple:
    """Tách họ tên thành tuple (ho, ten) — TỪ CUỐI CÙNG là tên.

    Chỉ có một từ thì họ là chuỗi rỗng.

    tach_ho_ten("Nguyen Van An") -> ("Nguyen Van", "An")
    tach_ho_ten("An")            -> ("", "An")
    """
    # TODO: cài hàm này
    raise NotImplementedError
