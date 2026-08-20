"""Lời giải mẫu ex02 — Sampling."""

import math


def softmax(logits, temperature=1.0):
    if temperature <= 0:
        raise ValueError("temperature phải > 0")
    m = max(logits)
    exps = [math.exp((x - m) / temperature) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]


def greedy(probs):
    return probs.index(max(probs))


def top_p_indices(probs, p):
    order = sorted(range(len(probs)), key=lambda i: -probs[i])
    chosen, cum = [], 0.0
    for i in order:
        chosen.append(i)
        cum += probs[i]
        if cum >= p - 1e-9:
            break
    return chosen
