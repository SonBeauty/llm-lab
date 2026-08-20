"""ex09 — Vector store: vector DB thu nhỏ (Chroma/Qdrant phiên bản 50 dòng).

Hàm cosine đã cho sẵn — bài này tập trung vào phần "database":
thêm, tìm kiếm có lọc metadata, và lưu/nạp ra file JSON.

    py learn.py run ex09
"""

import json
import math

TITLE = "Vector store thu nhỏ"
HINTS = [
    "Lưu bản ghi dạng dict {id: {'vector': ..., 'metadata': ...}} hoặc list — "
    "tuỳ bạn, miễn các method đúng hợp đồng.",
    "search: lọc filter_fn TRƯỚC, tính điểm sau; sắp bằng "
    "key=lambda t: (-t[1], t[0]).",
    "save/load: json.dump / json.load với encoding='utf-8'. load là "
    "@classmethod, trả về một VectorStore mới.",
]


def cosine(a: list, b: list) -> float:
    """(cho sẵn) Cosine similarity giữa hai vector."""
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return 0.0 if na == 0 or nb == 0 else d / (na * nb)


class VectorStore:
    """Kho vector trong bộ nhớ, tra cứu bằng cosine similarity."""

    def __init__(self):
        # TODO: khởi tạo cấu trúc lưu trữ
        raise NotImplementedError

    def add(self, doc_id: str, vector: list, metadata: dict = None):
        """Thêm một bản ghi. doc_id đã tồn tại -> raise ValueError."""
        # TODO: cài hàm này
        raise NotImplementedError

    def __len__(self):
        # TODO: số bản ghi đang lưu
        raise NotImplementedError

    def search(self, query_vector: list, k: int = 3, filter_fn=None) -> list:
        """Top-k bản ghi giống query nhất: [(doc_id, điểm, metadata)].

        Sắp theo điểm giảm dần, hoà điểm thì doc_id nhỏ hơn (thứ tự chuỗi)
        đứng trước. filter_fn (nếu có) nhận metadata, trả True/False — chỉ
        xét các bản ghi qua được filter.
        """
        # TODO: cài hàm này
        raise NotImplementedError

    def save(self, path: str):
        """Ghi toàn bộ kho ra file JSON (utf-8)."""
        # TODO: cài hàm này
        raise NotImplementedError

    @classmethod
    def load(cls, path: str) -> "VectorStore":
        """Đọc file JSON do save() ghi, trả về VectorStore mới tương đương."""
        # TODO: cài hàm này
        raise NotImplementedError
