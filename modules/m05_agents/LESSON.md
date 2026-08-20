# Module 05 — Agents: LLM hành động trong vòng lặp

Chatbot trả lời một phát rồi xong. **Agent** thì khác: model chạy trong một
**vòng lặp**, mỗi vòng nó tự quyết định — gọi công cụ (tool) nào, với tham số
gì — đọc kết quả, rồi quyết định tiếp, cho đến khi đủ thông tin để trả lời.

```
user ──> [ LLM quyết định ] ──> gọi tool ──> kết quả ──┐
              ▲                                        │
              └────────── đưa kết quả vào context ─────┘
              └──> hoặc: trả lời cuối cùng ──> DỪNG
```

Toàn bộ "phép màu agent" nằm trong vòng lặp ~30 dòng mà bạn sắp viết. Các
framework (LangGraph, Claude Agent SDK...) thêm tiện nghi xung quanh, nhưng
lõi là đúng thứ này.

## Những luật an toàn phải có (và bài tập bắt buộc phải cài)

1. **Giới hạn số vòng (`max_steps`)** — model có thể lặp vô hạn; không giới
   hạn là không đưa vào production được.
2. **Tool lỗi không được sập vòng lặp** — gọi tool không tồn tại, hay tool
   ném exception, thì đưa THÔNG BÁO LỖI trở lại cho model như một kết quả,
   để nó tự sửa (chọn tool khác, đổi tham số). Đây là pattern quan trọng
   nhất của agent thực chiến.
3. **Ghi lại từng bước (`steps`)** — không có log thì không debug được agent.

Trong API thật, "quyết định gọi tool" là structured output (tool_use block);
ở bài này ta mô phỏng bằng dict `{"type": "tool_call", ...}` /
`{"type": "final", ...}` cho gọn — cấu trúc vòng lặp thì giống hệt.

## Xem thêm

- Anthropic — "Building Effective Agents" (đọc trước mọi framework)
- modelcontextprotocol.io — chuẩn MCP nối tool vào LLM
- Hugging Face Agents Course

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex12 | `ex12_agent_loop.py` | Vòng lặp agent + tool + xử lý lỗi |
