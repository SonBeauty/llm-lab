"""ex11 — Ghép thành RAG hoàn chỉnh: prompt có nguồn + bóc trích dẫn.

Chunk trong bài này là dict: {"id": str, "text": str, "source": str}.
LLM là một callable: llm(prompt: str) -> str (test dùng LLM giả offline;
sang playground/ bạn cắm Claude thật vào đúng chỗ này).

    py learn.py run ex11
"""

import re

TITLE = "Pipeline RAG + trích nguồn"
HINTS = [
    "build_rag_prompt: mỗi chunk thành một khối '[{i}] (nguồn: {source})\\n{text}', "
    "i bắt đầu từ 1; nhớ kèm luật 'chỉ dùng ngữ cảnh' và câu từ chối "
    "'không tìm thấy'.",
    "extract_citations: re.findall(r'\\[(\\d+)\\]', answer) -> các số; lọc số "
    "trong khoảng 1..len(chunks); khử trùng lặp nhưng GIỮ thứ tự xuất hiện.",
    "answer_question: retriever(question, k) -> chunks; build prompt; gọi llm; "
    "trả dict đủ 3 khoá answer / sources / chunks.",
]


def build_rag_prompt(question: str, chunks: list) -> str:
    """Dựng prompt RAG từ câu hỏi + các chunk tìm được.

    Prompt PHẢI có đủ:
      - từng chunk đánh số [1], [2], ... kèm nguồn (chunk["source"]) và
        nguyên văn chunk["text"]
      - luật: chỉ trả lời dựa trên ngữ cảnh, mỗi ý trích dẫn số nguồn [n]
      - luật chống bịa: không có thông tin thì trả lời đúng câu
        "Tôi không tìm thấy thông tin trong tài liệu."
      - câu hỏi (question)
    """
    # TODO: cài hàm này
    raise NotImplementedError


def extract_citations(answer: str, chunks: list) -> list:
    """Bóc các trích dẫn [n] trong câu trả lời, đổi thành danh sách chunk id.

    Số ngoài khoảng 1..len(chunks) thì bỏ qua. Khử trùng lặp, giữ thứ tự
    xuất hiện đầu tiên.

    chunks = [{"id": "a"}, {"id": "b"}, {"id": "c"}]
    extract_citations("Theo [1] và [3], ... [1] [9]", chunks) -> ["a", "c"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def answer_question(question: str, retriever, llm, k: int = 3) -> dict:
    """Chạy trọn pipeline RAG cho một câu hỏi.

    retriever(question, k) -> list chunk; llm(prompt) -> str.
    Trả về {"answer": <trả lời>, "sources": <list id đã trích>, "chunks": <list chunk>}.
    """
    # TODO: cài hàm này (ghép build_rag_prompt + llm + extract_citations)
    raise NotImplementedError
