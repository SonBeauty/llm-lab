"""Lời giải mẫu ex10 — RRF."""


def reciprocal_rank_fusion(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for pos, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + pos)
    return sorted(scores.items(), key=lambda t: (-t[1], t[0]))


def hybrid_search(vector_ids, bm25_ids, k=60, top_n=None):
    fused = reciprocal_rank_fusion([vector_ids, bm25_ids], k)
    ids = [doc_id for doc_id, _ in fused]
    return ids[:top_n] if top_n is not None else ids
