"""Lời giải mẫu ex14 — Multi-query retrieval."""


def generate_query_variants(question, llm, n=3):
    prompt = (
        "Viết lại câu hỏi sau theo vài cách diễn đạt khác nhau, giữ nguyên ý.\n"
        "Mỗi cách viết trên MỘT dòng, không đánh số, không giải thích.\n\n"
        f"Câu hỏi: {question}"
    )
    text = llm(prompt)

    variants, seen = [], set()
    for candidate in [question] + [line.strip() for line in text.splitlines()]:
        if candidate and candidate not in seen:
            seen.add(candidate)
            variants.append(candidate)
    return variants[:n]


def multi_query_retrieve(question, llm, retriever, k=3, n=3):
    scores, first = {}, {}
    for variant in generate_query_variants(question, llm, n):
        for rank, chunk in enumerate(retriever(variant, k), start=1):
            scores[chunk["id"]] = scores.get(chunk["id"], 0.0) + 1.0 / (60 + rank)
            first.setdefault(chunk["id"], chunk)

    fused = sorted(scores.items(), key=lambda t: (-t[1], t[0]))
    return [first[doc_id] for doc_id, _ in fused[:k]]
