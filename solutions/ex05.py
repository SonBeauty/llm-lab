"""Lời giải mẫu ex05 — Cosine similarity & top-k."""

import math


def dot(a, b):
    if len(a) != len(b):
        raise ValueError("hai vector phải cùng độ dài")
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cosine_similarity(a, b):
    na, nb = norm(a), norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return dot(a, b) / (na * nb)


def top_k(query, vectors, k):
    scored = [(i, cosine_similarity(query, v)) for i, v in enumerate(vectors)]
    scored.sort(key=lambda t: (-t[1], t[0]))
    return scored[:k]
