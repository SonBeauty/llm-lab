"""Lời giải mẫu ex03 — Messages few-shot & cắt lịch sử."""


def build_messages(system, examples, user_input):
    messages = []
    for u, a in examples:
        messages.append({"role": "user", "content": u})
        messages.append({"role": "assistant", "content": a})
    messages.append({"role": "user", "content": user_input})
    return {"system": system, "messages": messages}


def truncate_history(messages, max_chars):
    out = list(messages)
    total = sum(len(m["content"]) for m in out)
    while total > max_chars and len(out) > 1:
        total -= len(out[0]["content"])
        out = out[1:]
    return out
