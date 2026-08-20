"""ex07 — Chunking: cắt tài liệu thành đoạn cho RAG.

    py learn.py run ex07
"""

import re

TITLE = "Chunking: cắt tài liệu"
HINTS = [
    "split_paragraphs: re.split(r'\\n\\s*\\n', text), strip từng phần, bỏ phần rỗng.",
    "chunk_text: i = 0; lặp: lấy text[i:i+max_chars]; nếu i + max_chars >= len(text) "
    "thì dừng; ngược lại i += (max_chars - overlap).",
    "chunk_paragraphs: gom đoạn văn vào buffer, nối bằng '\\n\\n'; nếu thêm đoạn mới "
    "làm buffer vượt max_chars thì chốt buffer thành chunk. Đoạn văn đơn lẻ dài hơn "
    "max_chars thì cắt bằng chunk_text(p, max_chars, 0).",
]


def split_paragraphs(text: str) -> list:
    """Tách văn bản thành các đoạn văn (ngăn cách bởi >= 1 dòng trống),
    strip từng đoạn, bỏ đoạn rỗng.

    split_paragraphs("A\\n\\nB\\n\\n\\n\\nC\\n") -> ["A", "B", "C"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def chunk_text(text: str, max_chars: int, overlap: int = 0) -> list:
    """Cắt text thành các chunk dài max_chars, chồng mép `overlap` ký tự.

    Bước nhảy = max_chars - overlap. Chunk cuối được phép ngắn hơn, và dừng
    ngay khi đã chạm cuối văn bản (không sinh chunk thừa nằm gọn trong chunk
    trước). text rỗng -> []. overlap < 0 hoặc >= max_chars -> ValueError.

    chunk_text("abcdefghij", 4, 0) -> ["abcd", "efgh", "ij"]
    chunk_text("abcdefghij", 4, 2) -> ["abcd", "cdef", "efgh", "ghij"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def chunk_paragraphs(text: str, max_chars: int) -> list:
    """Cắt theo đoạn văn: gom các đoạn liên tiếp vào một chunk (nối bằng
    "\\n\\n") sao cho chunk không vượt max_chars.

    Đoạn văn ĐƠN LẺ dài hơn max_chars thì cắt cứng bằng chunk_text(p,
    max_chars, 0) — các mảnh đó đứng riêng, không gom với đoạn khác.
    Mọi chunk trả về đều <= max_chars.
    """
    # TODO: cài hàm này (dùng lại split_paragraphs và chunk_text)
    raise NotImplementedError
