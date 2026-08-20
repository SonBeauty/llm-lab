"""ex08 — BM25: chuẩn vàng của keyword search.

Công thức cho một từ q trong tài liệu d:

    score(q, d) = idf(q) * tf * (k1 + 1) / (tf + k1 * (1 - b + b * |d| / avgdl))

    idf(q) = ln( (N - df + 0.5) / (df + 0.5) + 1 )

với tf = số lần q xuất hiện trong d, |d| = số token của d, avgdl = độ dài
trung bình các tài liệu, df = số tài liệu chứa q, N = tổng số tài liệu.
Điểm của cả câu truy vấn = tổng điểm từng token trong truy vấn.

    py learn.py run ex08
"""

import math

TITLE = "BM25: keyword search chuẩn"
HINTS = [
    "__init__: tính sẵn self.doc_lens, self.avgdl, và self.idf (dict) một lần "
    "cho cả corpus — score() chỉ việc tra.",
    "df của từ w = số TÀI LIỆU chứa w (dùng set(doc) khi đếm, không đếm số lần "
    "xuất hiện).",
    "score: từ trong truy vấn không có trong idf thì đóng góp 0 "
    "(self.idf.get(w, 0.0)). Truy vấn có từ lặp thì cộng lặp.",
]


class BM25:
    """BM25 trên corpus đã tokenize sẵn (list các list token)."""

    def __init__(self, docs_tokens: list, k1: float = 1.5, b: float = 0.75):
        self.docs = docs_tokens
        self.k1 = k1
        self.b = b
        # TODO: tính self.doc_lens (list), self.avgdl (float),
        #       self.idf (dict từ -> idf theo công thức trong docstring module)
        raise NotImplementedError

    def score(self, query_tokens: list, index: int) -> float:
        """Điểm BM25 của tài liệu self.docs[index] với câu truy vấn."""
        # TODO: cài hàm này
        raise NotImplementedError

    def search(self, query_tokens: list, k: int) -> list:
        """Top-k tài liệu: [(chỉ_số, điểm)] điểm giảm dần, hoà thì chỉ số nhỏ trước."""
        # TODO: cài hàm này (dùng self.score cho mọi tài liệu rồi sắp xếp)
        raise NotImplementedError
