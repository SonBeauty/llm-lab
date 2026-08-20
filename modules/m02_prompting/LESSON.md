# Module 02 — Hội thoại, prompt và structured output

API của mọi LLM hiện đại đều xoay quanh một thứ: **danh sách messages**.
Bạn gửi lịch sử hội thoại (system + các lượt user/assistant), model trả về
lượt tiếp theo. API **không có bộ nhớ** — muốn model "nhớ", bạn phải tự gửi
lại toàn bộ lịch sử mỗi lần gọi.

## 1. Cấu trúc hội thoại (bài ex03)

- **system**: chỉ thị nền — vai trò, giọng điệu, luật chơi. Đặt một lần.
- **few-shot examples**: các cặp user/assistant mẫu đặt TRƯỚC câu hỏi thật.
  Cho model xem 2–3 ví dụ tốt thường hiệu quả hơn mô tả dài dòng.
- **Quản lý context**: lịch sử dài ra mãi thì tốn tiền và tràn context window.
  Chiến lược đơn giản nhất: cắt bớt các lượt CŨ nhất, giữ lượt mới nhất.

## 2. Structured output (bài ex04)

Pipeline tự động không dùng được văn xuôi — nó cần **JSON đúng schema**.
Hai kỹ năng sống còn:

1. **Bóc JSON bền bỉ**: model đôi khi bọc JSON trong ```json ... ``` hoặc
   thêm câu dẫn. Code của bạn phải bóc được JSON ra trong mọi trường hợp đó.
2. **Validate trước khi dùng**: không bao giờ tin output của model. Kiểm tra
   từng trường: đúng kiểu, đúng ràng buộc. Sai thì báo lỗi rõ ràng (để retry
   hoặc log), không để dữ liệu bẩn chui vào hệ thống.

(Các API hiện đại có chế độ structured output ép schema từ phía server —
nhưng bạn vẫn phải hiểu và validate ở phía mình. Xem playground/ sau này.)

## Xem thêm

- Anthropic docs — mục Prompt engineering
- github.com/anthropics/courses — tutorial tương tác
- OpenAI Cookbook — pattern structured output

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex03 | `ex03_messages.py` | Dựng messages few-shot, cắt bớt lịch sử |
| ex04 | `ex04_structured.py` | Bóc JSON bền bỉ + validate schema |
