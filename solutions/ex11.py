"""Lời giải mẫu ex11 — Pipeline RAG + trích nguồn."""

import re


def build_rag_prompt(question, chunks):
    parts = ["Bạn là trợ lý trả lời câu hỏi dựa trên tài liệu nội bộ.", "", "NGỮ CẢNH:"]
    for i, c in enumerate(chunks, start=1):
        parts.append(f"[{i}] (nguồn: {c['source']})")
        parts.append(c["text"])
        parts.append("")
    parts += [
        "LUẬT:",
        "- Chỉ trả lời dựa trên NGỮ CẢNH ở trên, mỗi ý kèm trích dẫn số nguồn dạng [n].",
        '- Nếu ngữ cảnh không có thông tin, trả lời đúng câu: '
        '"Tôi không tìm thấy thông tin trong tài liệu."',
        "",
        f"CÂU HỎI: {question}",
    ]
    return "\n".join(parts)


def extract_citations(answer, chunks):
    ids, seen = [], set()
    for m in re.findall(r"\[(\d+)\]", answer):
        n = int(m)
        if 1 <= n <= len(chunks):
            cid = chunks[n - 1]["id"]
            if cid not in seen:
                seen.add(cid)
                ids.append(cid)
    return ids


def answer_question(question, retriever, llm, k=3):
    chunks = retriever(question, k)
    prompt = build_rag_prompt(question, chunks)
    answer = llm(prompt)
    return {
        "answer": answer,
        "sources": extract_citations(answer, chunks),
        "chunks": chunks,
    }
