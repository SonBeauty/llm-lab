"""Lời giải mẫu ex09 — Vector store."""

import json
import math


def cosine(a, b):
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return 0.0 if na == 0 or nb == 0 else d / (na * nb)


class VectorStore:
    def __init__(self):
        self.records = {}

    def add(self, doc_id, vector, metadata=None):
        if doc_id in self.records:
            raise ValueError(f"doc_id đã tồn tại: {doc_id}")
        self.records[doc_id] = {"vector": list(vector), "metadata": metadata}

    def __len__(self):
        return len(self.records)

    def search(self, query_vector, k=3, filter_fn=None):
        candidates = [
            (doc_id, cosine(query_vector, rec["vector"]), rec["metadata"])
            for doc_id, rec in self.records.items()
            if filter_fn is None or filter_fn(rec["metadata"])
        ]
        candidates.sort(key=lambda t: (-t[1], t[0]))
        return candidates[:k]

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.records, f, ensure_ascii=False)

    @classmethod
    def load(cls, path):
        store = cls()
        with open(path, encoding="utf-8") as f:
            store.records = json.load(f)
        return store
