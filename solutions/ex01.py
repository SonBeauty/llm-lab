"""Lời giải mẫu ex01 — Tokenizer BPE thu nhỏ."""


def count_pairs(tokens):
    counts = {}
    for pair in zip(tokens, tokens[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def merge_pair(tokens, pair):
    merged = []
    i = 0
    while i < len(tokens):
        if i + 1 < len(tokens) and (tokens[i], tokens[i + 1]) == pair:
            merged.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            merged.append(tokens[i])
            i += 1
    return merged


def bpe_train(text, num_merges):
    tokens = list(text)
    merges = []
    for _ in range(num_merges):
        counts = count_pairs(tokens)
        if not counts:
            break
        top = max(counts.values())
        best = min(p for p in counts if counts[p] == top)
        merges.append(best)
        tokens = merge_pair(tokens, best)
    return merges
