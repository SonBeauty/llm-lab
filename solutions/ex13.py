"""Lời giải mẫu ex13 — Eval harness."""

import re
from collections import Counter


def normalize(text):
    text = re.sub(r"[^\w\s]", " ", text.lower())
    return " ".join(text.split())


def exact_match(pred, gold):
    return normalize(pred) == normalize(gold)


def token_f1(pred, gold):
    p_tokens = normalize(pred).split()
    g_tokens = normalize(gold).split()
    if not p_tokens and not g_tokens:
        return 1.0
    if not p_tokens or not g_tokens:
        return 0.0
    common = Counter(p_tokens) & Counter(g_tokens)
    num_common = sum(common.values())
    if num_common == 0:
        return 0.0
    precision = num_common / len(p_tokens)
    recall = num_common / len(g_tokens)
    return 2 * precision * recall / (precision + recall)


def evaluate(golden, predict_fn):
    items = []
    for item in golden:
        predicted = predict_fn(item["question"])
        items.append({
            "question": item["question"],
            "expected": item["answer"],
            "predicted": predicted,
            "em": exact_match(predicted, item["answer"]),
            "f1": token_f1(predicted, item["answer"]),
        })
    n = len(items)
    return {
        "n": n,
        "exact_match": sum(1 for i in items if i["em"]) / n if n else 0.0,
        "f1": sum(i["f1"] for i in items) / n if n else 0.0,
        "items": items,
    }
