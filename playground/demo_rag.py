"""Demo 2 — RAG hoàn chỉnh bằng CHÍNH CODE BẠN VIẾT trong các bài tập.

Ghép: chunking (ex07) + BM25 (ex08) + TF-IDF (ex06) + RRF (ex10)
      + prompt RAG & trích nguồn (ex11) + Claude thật để sinh câu trả lời.

Chạy sau khi đã qua module 04 (hoặc thêm cờ --solutions để dùng lời giải mẫu):

    py playground\\demo_rag.py "Nhân viên được nghỉ phép bao nhiêu ngày?"
    py playground\\demo_rag.py --solutions "Lương tháng 13 tính thế nào?"
"""

import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

if "--solutions" in sys.argv:
    sys.argv.remove("--solutions")
    os.environ["LLMLAB_USE_SOLUTIONS"] = "1"

from llmlab.testing import load_target  # noqa: E402
from claude_client import stream_reply  # noqa: E402

ex06 = load_target("ex06")  # tokenize + TF-IDF
ex07 = load_target("ex07")  # chunking
ex08 = load_target("ex08")  # BM25
ex10 = load_target("ex10")  # RRF
ex11 = load_target("ex11")  # prompt RAG + trích nguồn

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def build_index():
    """Ingest: đọc data/*.md, chunk theo đoạn văn, chuẩn bị BM25 + TF-IDF."""
    chunks = []
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "*.md"))):
        source = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for i, chunk in enumerate(ex07.chunk_paragraphs(text, 500)):
            chunks.append({"id": f"{source}#{i}", "text": chunk, "source": source})

    corpus_tokens = [ex06.tokenize(c["text"]) for c in chunks]
    bm25 = ex08.BM25(corpus_tokens)
    return chunks, bm25


def make_retriever(chunks, bm25):
    """Hybrid retriever: BM25 + TF-IDF, trộn bằng RRF, trả về top-k chunk."""
    texts = [c["text"] for c in chunks]

    def retriever(question, k):
        bm25_ranked = bm25.search(ex06.tokenize(question), len(chunks))
        bm25_ids = [chunks[i]["id"] for i, score in bm25_ranked if score > 0]
        tfidf_ranked = ex06.search(question, texts)
        tfidf_ids = [chunks[i]["id"] for i, score in tfidf_ranked if score > 0]
        fused_ids = ex10.hybrid_search(tfidf_ids, bm25_ids, top_n=k)
        by_id = {c["id"]: c for c in chunks}
        return [by_id[i] for i in fused_ids]

    return retriever


def main():
    question = sys.argv[1] if len(sys.argv) > 1 else "Nhân viên được nghỉ phép bao nhiêu ngày mỗi năm?"

    print("Đang index tài liệu trong playground/data/ ...")
    chunks, bm25 = build_index()
    print(f"  -> {len(chunks)} chunk từ {len(set(c['source'] for c in chunks))} tài liệu\n")

    retriever = make_retriever(chunks, bm25)

    print(f"Câu hỏi: {question}\n")
    print("Claude trả lời:\n")
    result = ex11.answer_question(question, retriever, stream_reply, k=3)

    print("\nNguồn đã trích dẫn:")
    for cid in result["sources"]:
        print(f"  - {cid}")
    if not result["sources"]:
        print("  (không trích nguồn nào)")


if __name__ == "__main__":
    main()
