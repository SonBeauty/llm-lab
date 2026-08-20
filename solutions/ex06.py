"""Lời giải mẫu ex06 — TF-IDF."""

import math
import re


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def build_vocab(docs_tokens):
    words = sorted({w for doc in docs_tokens for w in doc})
    return {w: i for i, w in enumerate(words)}


def compute_idf(docs_tokens):
    n = len(docs_tokens)
    df = {}
    for doc in docs_tokens:
        for w in set(doc):
            df[w] = df.get(w, 0) + 1
    return {w: math.log(n / d) for w, d in df.items()}


def tfidf_vector(tokens, vocab, idf):
    vec = [0.0] * len(vocab)
    if not tokens:
        return vec
    counts = {}
    for w in tokens:
        counts[w] = counts.get(w, 0) + 1
    for w, c in counts.items():
        if w in vocab:
            vec[vocab[w]] = (c / len(tokens)) * idf.get(w, 0.0)
    return vec


# ------------------------- phần cho sẵn trong đề -------------------------

def _cosine(a, b):
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return 0.0 if na == 0 or nb == 0 else d / (na * nb)


def search(query, docs):
    docs_tokens = [tokenize(d) for d in docs]
    vocab = build_vocab(docs_tokens)
    idf = compute_idf(docs_tokens)
    doc_vectors = [tfidf_vector(t, vocab, idf) for t in docs_tokens]
    query_vector = tfidf_vector(tokenize(query), vocab, idf)
    scored = [(i, _cosine(query_vector, v)) for i, v in enumerate(doc_vectors)]
    return sorted(scored, key=lambda t: (-t[1], t[0]))
