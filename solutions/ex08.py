"""Lời giải mẫu ex08 — BM25."""

import math


class BM25:
    def __init__(self, docs_tokens, k1=1.5, b=0.75):
        self.docs = docs_tokens
        self.k1 = k1
        self.b = b
        self.doc_lens = [len(d) for d in docs_tokens]
        n = len(docs_tokens)
        self.avgdl = sum(self.doc_lens) / n if n else 0.0
        df = {}
        for doc in docs_tokens:
            for w in set(doc):
                df[w] = df.get(w, 0) + 1
        self.idf = {w: math.log((n - d + 0.5) / (d + 0.5) + 1) for w, d in df.items()}

    def score(self, query_tokens, index):
        doc = self.docs[index]
        dl = self.doc_lens[index]
        total = 0.0
        for w in query_tokens:
            idf = self.idf.get(w, 0.0)
            if idf == 0.0:
                continue
            tf = doc.count(w)
            if tf == 0:
                continue
            total += idf * tf * (self.k1 + 1) / (
                tf + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
        return total

    def search(self, query_tokens, k):
        scored = [(i, self.score(query_tokens, i)) for i in range(len(self.docs))]
        scored.sort(key=lambda t: (-t[1], t[0]))
        return scored[:k]
