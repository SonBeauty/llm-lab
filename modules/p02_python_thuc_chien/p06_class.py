"""p06 — Class: đóng dữ liệu và hành vi vào một chỗ.

Bài này là bản thu nhỏ của kho vector bạn sẽ tự xây ở ex08 — cùng bộ khung
__init__ / thêm / tìm, chỉ khác là tìm bằng từ khoá thay vì bằng vector.

    py learn.py run p06
"""

TITLE = "Class: sổ tay tra cứu"
HINTS = [
    "__init__ là constructor; self chính là this của JS nhưng phải VIẾT RA làm "
    "tham số đầu của mọi method. Khởi tạo self.ghi_chu = [] trong __init__.",
    "them: id chính là vị trí sắp thêm, tức len(self.ghi_chu) TRƯỚC khi append. "
    "Lấy id ra trước, append sau, rồi return id.",
    "lay: chặn cả id âm lẫn id vượt quá — if 0 <= ghi_chu_id < len(self.ghi_chu). "
    "Không chặn thì ghi_chu[-1] sẽ lặng lẽ trả về phần tử cuối.",
    "tim: so sánh sau khi .lower() cả hai phía để không phân biệt hoa thường; "
    "dùng `tu_khoa in noi_dung` (toán tử in trên chuỗi = .includes() của JS).",
    "__len__ là method đặc biệt: cài nó thì len(so_tay) chạy được.",
]


class SoTay:
    """Sổ tay ghi chú: thêm được, lấy theo id, tìm theo từ khoá."""

    def __init__(self):
        """Khởi tạo sổ tay rỗng."""
        # TODO: cài hàm này
        raise NotImplementedError

    def them(self, tieu_de: str, noi_dung: str) -> int:
        """Thêm một ghi chú, trả về id của nó (đánh số từ 0, tăng dần)."""
        # TODO: cài hàm này
        raise NotImplementedError

    def lay(self, ghi_chu_id: int):
        """Trả về dict {"tieu_de": ..., "noi_dung": ...} theo id.

        id không tồn tại (kể cả số âm) thì trả None.
        """
        # TODO: cài hàm này
        raise NotImplementedError

    def tim(self, tu_khoa: str) -> list:
        """Danh sách id của các ghi chú có tu_khoa trong NỘI DUNG.

        Không phân biệt hoa thường. Kết quả theo thứ tự id tăng dần.
        """
        # TODO: cài hàm này
        raise NotImplementedError

    def __len__(self) -> int:
        """Số ghi chú đang có — cho phép gọi len(so_tay)."""
        # TODO: cài hàm này
        raise NotImplementedError
