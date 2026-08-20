"""ex02 — Sampling: softmax + temperature và top_p.

Model cho ra logits (điểm số thô) cho từng token. Bài này cài phần biến
logits thành lựa chọn: softmax có temperature, chọn tham lam, và lọc top_p.

    py learn.py run ex02
"""

import math

TITLE = "Sampling: temperature & top_p"
HINTS = [
    "softmax: trừ max(logits) trước khi exp để tránh tràn số — kết quả không đổi.",
    "softmax: exps = [math.exp((x - m) / temperature) for x in logits]; "
    "chia từng phần tử cho sum(exps).",
    "top_p_indices: sắp chỉ số theo xác suất giảm dần "
    "(sorted(range(len(probs)), key=lambda i: -probs[i]) — sort ổn định nên "
    "hoà nhau thì chỉ số nhỏ đứng trước), cộng dồn tới khi >= p - 1e-9.",
]


def softmax(logits: list, temperature: float = 1.0) -> list:
    """Biến logits thành phân bố xác suất, có chia temperature.

    Công thức: p_i = exp((x_i - max_x) / T) / tổng các exp.
    temperature <= 0 -> raise ValueError.

    softmax([0.0, 0.0]) -> [0.5, 0.5]
    T nhỏ -> phân bố nhọn hơn; T lớn -> phẳng hơn.
    """
    # TODO: cài hàm này
    raise NotImplementedError


def greedy(probs: list) -> int:
    """Trả về CHỈ SỐ của xác suất lớn nhất (nếu hoà, lấy chỉ số nhỏ nhất).

    greedy([0.1, 0.5, 0.4]) -> 1
    """
    # TODO: cài hàm này
    raise NotImplementedError


def top_p_indices(probs: list, p: float) -> list:
    """Nucleus sampling: trả về nhóm chỉ số NHỎ NHẤT có tổng xác suất >= p.

    Sắp theo xác suất giảm dần (hoà nhau thì chỉ số nhỏ đứng trước), cộng dồn
    cho tới khi tổng >= p - 1e-9 (trừ 1e-9 để tránh sai số float), trả về danh
    sách chỉ số đã lấy, đúng thứ tự đã duyệt.

    top_p_indices([0.5, 0.3, 0.15, 0.05], 0.8) -> [0, 1]
    top_p_indices([0.5, 0.3, 0.15, 0.05], 0.5) -> [0]
    """
    # TODO: cài hàm này
    raise NotImplementedError
