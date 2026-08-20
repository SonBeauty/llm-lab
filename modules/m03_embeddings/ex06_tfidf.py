"""ex06 — TF-IDF: tự vector hoá văn bản để hiểu embedding.

Bạn cài 3 hàm TODO; hàm search() ở cuối đã viết sẵn — nó ghép các hàm của
bạn thành một máy tìm kiếm hoàn chỉnh. Làm xong hãy chạy thử:

    py -c "from modules.m03_embeddings.ex06_tfidf import search; ..."
    py learn.py run ex06
"""

import math
import re

TITLE = "TF-IDF: văn bản thành vector"
HINTS = [
    "tokenize: re.findall(r'\\w+', text.lower()) — \\w trong Python 3 khớp cả "
    "chữ có dấu tiếng Việt.",
    "build_vocab: gom mọi token vào một set, sorted(), rồi enumerate thành dict.",
    "tfidf_vector: tf của từ = số lần xuất hiện / tổng số token trong tài liệu; "
    "giá trị tại vị trí vocab[w] là tf * idf.get(w, 0.0). Token không có trong "
    "vocab thì bỏ qua.",
]


def tokenize(text: str) -> list:
    """Tách từ: viết thường rồi lấy các chuỗi \\w+ (giữ được chữ có dấu).

    tokenize("Xin chào, thế-giới!") -> ["xin", "chào", "thế", "giới"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def build_vocab(docs_tokens: list) -> dict:
    """Từ danh sách tài liệu (mỗi tài liệu là list token) dựng từ điển
    {từ: chỉ_số}, các từ xếp theo thứ tự alphabet.

    build_vocab([["b", "a"], ["a", "c"]]) -> {"a": 0, "b": 1, "c": 2}
    """
    # TODO: cài hàm này
    raise NotImplementedError


def compute_idf(docs_tokens: list) -> dict:
    """idf(w) = ln(N / df(w)) với N = số tài liệu, df(w) = số tài liệu chứa w.

    Từ xuất hiện trong mọi tài liệu -> idf = ln(1) = 0 (vô dụng để phân biệt).
    """
    # TODO: cài hàm này
    raise NotImplementedError


def tfidf_vector(tokens: list, vocab: dict, idf: dict) -> list:
    """Biến một tài liệu (đã tokenize) thành vector độ dài len(vocab).

    Giá trị tại vocab[w] = tf(w) * idf(w), với tf(w) = count(w) / len(tokens).
    tokens rỗng -> vector toàn 0. Từ ngoài vocab -> bỏ qua.
    """
    # TODO: cài hàm này
    raise NotImplementedError


# ------------------------- phần dưới đã viết sẵn -------------------------

def _cosine(a, b):
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return 0.0 if na == 0 or nb == 0 else d / (na * nb)


def search(query: str, docs: list) -> list:
    """Máy tìm kiếm TF-IDF hoàn chỉnh, ghép từ các hàm bạn vừa cài.

    Trả về [(chỉ_số_tài_liệu, điểm)] sắp theo điểm giảm dần.
    """
    docs_tokens = [tokenize(d) for d in docs]
    vocab = build_vocab(docs_tokens)
    idf = compute_idf(docs_tokens)
    doc_vectors = [tfidf_vector(t, vocab, idf) for t in docs_tokens]
    query_vector = tfidf_vector(tokenize(query), vocab, idf)
    scored = [(i, _cosine(query_vector, v)) for i, v in enumerate(doc_vectors)]
    return sorted(scored, key=lambda t: (-t[1], t[0]))
