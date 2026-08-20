"""ex14 — Multi-query retrieval: một câu hỏi, nhiều cách hỏi.

Người dùng hỏi một kiểu, tài liệu viết kiểu khác — retrieval trượt dù thông
tin có sẵn. Multi-query: nhờ LLM viết lại câu hỏi thành vài biến thể, tìm
kiếm với TỪNG biến thể, rồi trộn các bảng kết quả bằng RRF (đã gặp ở ex10).

    py learn.py run ex14
"""

TITLE = "Multi-query retrieval"
HINTS = [
    "generate_query_variants: dựng prompt chứa question + yêu cầu viết lại "
    "mỗi cách một dòng, gọi llm(prompt) ĐÚNG MỘT LẦN. Tách kết quả bằng "
    "text.splitlines(), strip từng dòng, bỏ dòng rỗng.",
    "Bắt đầu danh sách từ [question]; dùng set đã-thấy để khử trùng lặp mà "
    "vẫn giữ thứ tự xuất hiện; cuối cùng cắt variants[:n].",
    "multi_query_retrieve: với từng biến thể, retriever(variant, k) -> list "
    "chunk; cộng scores[id] += 1/(60 + hạng) (hạng từ 1) và "
    "first.setdefault(id, chunk); sắp sorted(scores.items(), key=lambda t: "
    "(-t[1], t[0])) rồi trả [first[i] for i, _ in fused[:k]].",
]


def generate_query_variants(question, llm, n=3):
    """Nhờ LLM viết lại câu hỏi, trả về danh sách biến thể (câu gốc đứng đầu).

    Gọi llm(prompt) ĐÚNG MỘT LẦN với prompt chứa question và yêu cầu viết
    lại câu hỏi theo nhiều cách, mỗi cách một dòng. Từ text llm trả về:
    strip từng dòng, bỏ dòng rỗng. Kết quả = [question] + các dòng đó,
    khử trùng lặp giữ thứ tự, cắt còn TỐI ĐA n phần tử tổng cộng.

    Giả sử llm trả về hai dòng "Nghỉ phép năm mấy ngày?" và
    "Chính sách ngày phép ra sao?" thì:

    generate_query_variants("Có mấy ngày phép?", llm, n=3)
    -> ["Có mấy ngày phép?", "Nghỉ phép năm mấy ngày?", "Chính sách ngày phép ra sao?"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def multi_query_retrieve(question, llm, retriever, k=3, n=3):
    """Pipeline multi-query: sinh biến thể -> tìm từng biến thể -> trộn RRF.

    retriever(variant, k) -> list chunk dict có khoá "id" (tốt nhất đứng đầu).
    Trộn các bảng xếp hạng id bằng RRF TỰ CÀI ngay trong file này: điểm của
    id = tổng 1/(60 + hạng) qua các bảng nó xuất hiện, hạng bắt đầu từ 1;
    hoà điểm thì id nhỏ hơn đứng trước. Trả về list TỐI ĐA k chunk dict —
    mỗi id lấy dict của LẦN GẶP ĐẦU TIÊN.

    Ví dụ 2 bảng [A, B] và [B, C]: điểm B = 1/62 + 1/61 cao nhất -> B đứng đầu.
    """
    # TODO: cài hàm này
    raise NotImplementedError
