"""ex05 — Cosine similarity và top-k: trái tim của tìm kiếm vector.

    py learn.py run ex05
"""

import math

TITLE = "Cosine similarity & top-k"
HINTS = [
    "dot: sum(x * y for x, y in zip(a, b)) — nhớ kiểm tra len(a) == len(b) trước.",
    "cosine_similarity: nếu norm(a) hoặc norm(b) bằng 0 thì trả về 0.0 "
    "(vector rỗng nghĩa thì không giống gì cả).",
    "top_k: sorted theo key=lambda t: (-t[1], t[0]) — điểm giảm dần, "
    "hoà điểm thì chỉ số nhỏ trước.",
]


def dot(a: list, b: list) -> float:
    """Tích vô hướng. Hai vector khác độ dài -> raise ValueError."""
    # TODO: cài hàm này
    raise NotImplementedError


def norm(a: list) -> float:
    """Độ dài (chuẩn Euclid) của vector: sqrt(a · a)."""
    # TODO: cài hàm này
    raise NotImplementedError


def cosine_similarity(a: list, b: list) -> float:
    """cos(a, b) = dot / (norm * norm). Một trong hai vector toàn 0 -> 0.0."""
    # TODO: cài hàm này
    raise NotImplementedError


def top_k(query: list, vectors: list, k: int) -> list:
    """Tìm k vector giống query nhất.

    Trả về danh sách (chỉ_số, điểm_cosine) sắp theo điểm GIẢM DẦN;
    hoà điểm thì chỉ số nhỏ đứng trước. k lớn hơn số vector thì trả hết.
    """
    # TODO: cài hàm này
    raise NotImplementedError
