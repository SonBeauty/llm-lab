"""ex13 — Eval harness: exact match, token F1, và bảng điểm tự động.

    py learn.py run ex13
"""

import re
from collections import Counter

TITLE = "Eval: EM, token F1, bảng điểm"
HINTS = [
    "normalize: text.lower() -> re.sub(r'[^\\w\\s]', ' ', ...) -> "
    "' '.join(....split()).",
    "token_f1: common = Counter(pred_tokens) & Counter(gold_tokens); "
    "num_common = sum(common.values()); precision = num_common / len(pred_tokens); "
    "recall = num_common / len(gold_tokens); f1 = 2pr/(p+r).",
    "evaluate: với từng item gọi predict_fn(item['question']), tính em/f1 so với "
    "item['answer'], rồi lấy trung bình. n = 0 thì em = f1 = 0.0.",
]


def normalize(text: str) -> str:
    """Chuẩn hoá để so sánh: viết thường, thay dấu câu bằng khoảng trắng,
    gọn mọi khoảng trắng về một dấu cách, strip hai đầu.

    normalize("  Xin CHÀO,  thế giới!! ") -> "xin chào thế giới"
    """
    # TODO: cài hàm này
    raise NotImplementedError


def exact_match(pred: str, gold: str) -> bool:
    """Trùng khít sau khi normalize cả hai."""
    # TODO: cài hàm này
    raise NotImplementedError


def token_f1(pred: str, gold: str) -> float:
    """F1 trên token (đã normalize rồi split).

    Cả hai rỗng -> 1.0. Một bên rỗng -> 0.0. Không có token chung -> 0.0.
    Token chung đếm theo multiset (Counter & Counter).
    """
    # TODO: cài hàm này
    raise NotImplementedError


def evaluate(golden: list, predict_fn) -> dict:
    """Chấm predict_fn trên golden set.

    golden: list các dict {"question": ..., "answer": ...}.
    Trả về:
      {
        "n": <số câu>,
        "exact_match": <EM trung bình, 0..1>,
        "f1": <F1 trung bình, 0..1>,
        "items": [ {"question", "expected", "predicted", "em", "f1"}, ... ],
      }
    """
    # TODO: cài hàm này
    raise NotImplementedError
