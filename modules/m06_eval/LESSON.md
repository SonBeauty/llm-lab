# Module 06 — Evaluation: không đo thì không cải thiện được

Đổi prompt, đổi chunk size, thêm reranking... **làm sao biết hệ tốt lên hay
tệ đi?** Cảm giác "có vẻ ổn hơn" không phải bằng chứng. Khác biệt giữa demo
và sản phẩm nằm ở đây: một **bộ câu hỏi vàng (golden set)** và các **chỉ số
chạy tự động** sau mỗi thay đổi.

## Hai chỉ số nền tảng (bài ex13)

- **Exact match (EM)**: câu trả lời (sau khi chuẩn hoá — viết thường, bỏ dấu
  câu, gọn khoảng trắng) có TRÙNG KHÍT đáp án không. Nghiêm khắc, hợp với
  đáp án ngắn (tên, con số, ngày).
- **Token F1**: đo độ TRÙNG LẶP TỪ giữa trả lời và đáp án —
  precision (phần trả lời đúng bao nhiêu) hoà với recall (phần đáp án được
  phủ bao nhiêu). Mềm hơn EM, hợp với câu trả lời dài.

Đây chính là cặp chỉ số của benchmark SQuAD kinh điển, và là bước đệm để
hiểu các chỉ số RAG hiện đại (faithfulness, answer relevancy trong RAGAS)
và kỹ thuật **LLM-as-judge** — dùng một LLM chấm điểm LLM khác khi không có
đáp án cứng.

## Quy trình eval tối thiểu cho dự án RAG của bạn

1. Soạn 20–30 cặp (câu hỏi, đáp án chuẩn) từ tài liệu thật — golden set.
2. Viết `predict_fn` gọi hệ RAG của bạn.
3. Chạy `evaluate(golden, predict_fn)` -> điểm EM/F1 trung bình.
4. MỌI thay đổi (prompt, chunking, reranking) đều chạy lại và so điểm.

## Xem thêm

- Hamel Husain — "Your AI Product Needs Evals"
- RAGAS docs — chỉ số RAG tự động
- Langfuse — tracing & eval trong production

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex13 | `ex13_eval.py` | normalize, EM, token F1, evaluate |
