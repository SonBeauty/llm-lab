# Module 01 — LLM hoạt động thế nào

Trước khi gọi API, bạn cần hiểu thứ mình đang gọi. LLM không "hiểu" văn bản —
nó dự đoán **token tiếp theo** dựa trên chuỗi token trước đó. Hai bài tập của
module này cho bạn tự tay xây hai mảnh nhỏ nhưng cốt lõi của quá trình đó.

## 1. Token và BPE (bài ex01)

Model không đọc chữ cái hay từ — nó đọc **token**. Tokenizer phổ biến nhất là
**BPE (Byte Pair Encoding)**, thuật toán rất đơn giản:

1. Bắt đầu: mỗi ký tự là một token.
2. Đếm mọi **cặp token đứng cạnh nhau**, tìm cặp xuất hiện nhiều nhất.
3. **Gộp** cặp đó thành một token mới, trên toàn bộ văn bản.
4. Lặp lại N lần. Mỗi lần gộp, từ vựng thêm một token dài hơn.

Sau vài nghìn lần gộp, các chuỗi phổ biến ("ing", " the", "ание", "ương") tự
trở thành token riêng. Đây là lý do model đếm ký tự kém (nó không nhìn thấy
ký tự!) và tiếng Việt thường tốn nhiều token hơn tiếng Anh.

## 2. Sampling: temperature và top_p (bài ex02)

Ở mỗi bước, model cho ra một **điểm số (logit)** cho từng token trong từ vựng.
Để chọn token tiếp theo:

- **softmax** biến logits thành phân bố xác suất. Chia logits cho
  **temperature** trước khi softmax: T nhỏ → phân bố "nhọn" (an toàn, lặp lại);
  T lớn → phân bố "phẳng" (đa dạng, dễ lạc đề).
- **top_p (nucleus sampling)**: chỉ giữ nhóm token nhỏ nhất có tổng xác suất
  ≥ p, rồi chọn ngẫu nhiên trong nhóm đó — cắt đuôi những token xác suất bé
  nhưng cộng lại vẫn có thể được chọn.

Hiểu hai nút vặn này, bạn sẽ không bao giờ phải "đoán mò" khi chỉnh tham số API.

## Xem thêm (theo lộ trình)

- Karpathy — "Deep Dive into LLMs like ChatGPT" (tổng quan tốt nhất)
- 3Blue1Brown — chuỗi video về Transformer và Attention
- Karpathy — "Let's build the GPT Tokenizer" (đúng bài ex01, làm kỹ hơn nhiều)

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex01 | `ex01_bpe.py` | Tự cài thuật toán BPE thu nhỏ |
| ex02 | `ex02_sampling.py` | softmax + temperature, top_p |
