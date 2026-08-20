"""Lời giải mẫu ex15 — Đóng gói ngữ cảnh theo ngân sách token."""


def estimate_tokens(text):
    return max(1, len(text) // 4)


def pack_context(chunks, max_tokens, count_tokens):
    # sorted của Python là stable -> hoà score tự giữ thứ tự xuất hiện gốc
    candidates = sorted(enumerate(chunks), key=lambda pair: -pair[1]["score"])

    chosen, total = [], 0
    for index, chunk in candidates:
        cost = count_tokens(chunk["text"])
        if total + cost <= max_tokens:
            total += cost
            chosen.append(index)

    return [chunks[i] for i in sorted(chosen)]
