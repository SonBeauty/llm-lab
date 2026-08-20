# Module 07 — RAG nâng cao: từ demo chạy được sang hệ dùng thật

Module 04 cho bạn một hệ RAG hoàn chỉnh. Nhưng khi đem ra dùng thật, bốn vấn
đề xuất hiện gần như ngay lập tức — và bốn bài ở đây là bốn câu trả lời.

## 1. Người dùng hỏi một kiểu, tài liệu viết kiểu khác (bài ex14)

Người dùng gõ "công ty có cho làm ở nhà không", tài liệu viết "chính sách làm
việc từ xa". Cùng ý, khác chữ — và retrieval trượt dù thông tin nằm sẵn đó.

**Multi-query**: nhờ chính LLM viết lại câu hỏi thành vài biến thể, tìm kiếm
với từng biến thể, rồi hợp nhất các bảng kết quả bằng RRF (đã gặp ở ex10).
Nhiều góc soi thì khó trượt hơn. Đây là nâng cấp rẻ nhất cho một hệ RAG có
recall kém: không đổi model, không index lại, chỉ thêm một lần gọi LLM.

## 2. Ngữ cảnh không phải là vô hạn và không miễn phí (bài ex15)

Retrieval trả về một rổ chunk kèm điểm. Nhét hết vào prompt thì tốn tiền, và
tệ hơn — chất lượng thường **giảm**, vì hiện tượng "lost in the middle": model
bỏ sót thông tin nằm giữa một ngữ cảnh quá dài.

**Đóng gói theo ngân sách token** là bài toán xếp ba lô phiên bản thực dụng:
ưu tiên chunk điểm cao, bỏ chunk quá khổ, giữ nguyên thứ tự tài liệu khi đưa
vào prompt. Ngân sách chặt còn buộc bước retrieval phía trước phải làm tốt
việc của nó, thay vì nhét bừa cho chắc.

## 3. Không có đáp án cứng thì chấm điểm kiểu gì? (bài ex16)

Exact match và token F1 ở ex13 chỉ dùng được khi có đáp án chuẩn. Với câu trả
lời dài, nhiều cách diễn đạt đúng, ta cần **LLM-as-judge**: một LLM chấm điểm
output của LLM khác theo thang điểm và tiêu chí bạn định nghĩa.

Điểm cốt tử của kỹ thuật này là **bắt judge trả JSON đúng schema và tự retry
khi hỏng** — vì output không hợp lệ giữa một vòng eval 200 câu sẽ làm hỏng cả
lượt chạy. Đây là chỗ kỹ năng structured output ở ex04 quay lại.

## 4. Hội thoại dài mãi thì context vỡ (bài ex17)

Agent chạy 20 lượt, mỗi lượt thêm kết quả tool. Chatbot hỗ trợ khách hàng nói
chuyện 50 lượt. Cắt phăng phần cũ (như ex03) thì mất thông tin quan trọng.

**Nén lịch sử**: tóm tắt phần cũ thành một message ngắn, giữ nguyên vài lượt
gần nhất — thứ mà người dùng vừa nói thì không được phép tóm tắt. Đây chính là
cơ chế compaction mà API của Claude làm sẵn ở phía server.

## Xem thêm

- Anthropic — bài blog "Contextual Retrieval" (nâng chunk trước khi embed)
- LlamaIndex docs — mục query transformations (multi-query, HyDE)
- RAGAS — faithfulness, context recall: đo tách bạch retrieval và generation
- Anthropic — "Building Effective Agents" (khi nào cần agentic RAG)

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex14 | `ex14_multi_query.py` | Sinh biến thể câu hỏi + hợp nhất bằng RRF |
| ex15 | `ex15_context_budget.py` | Đóng gói ngữ cảnh theo ngân sách token |
| ex16 | `ex16_llm_judge.py` | LLM-as-judge có validate schema và retry |
| ex17 | `ex17_memory_compress.py` | Nén lịch sử hội thoại, giữ lượt gần nhất |
