# Module 03 — Embeddings & Vector search

RAG đứng trên một ý tưởng duy nhất: **biến văn bản thành vector số sao cho
văn bản cùng nghĩa nằm gần nhau**, rồi tìm kiếm bằng khoảng cách giữa các
vector. Module này cho bạn tự xây cả hai nửa: phép đo khoảng cách và phép
biến văn bản thành vector.

## 1. Cosine similarity (bài ex05)

Độ đo chuẩn giữa hai vector văn bản:

```
cos(a, b) = (a · b) / (|a| × |b|)
```

- Bằng 1 khi hai vector cùng hướng (cùng nghĩa), 0 khi vuông góc (không
  liên quan), âm khi ngược hướng.
- Chỉ đo **hướng**, không đo độ dài — nên văn bản dài ngắn khác nhau vẫn
  so được với nhau.

Tìm kiếm ngữ nghĩa = tính cosine giữa vector câu hỏi và vector của TẤT CẢ
tài liệu, lấy top-k điểm cao nhất. (Vector DB thật dùng chỉ mục HNSW để
khỏi phải so với tất cả — nhưng về mặt logic là đúng việc bạn sắp làm.)

## 2. TF-IDF: vector hoá "thủ công" (bài ex06)

Trước khi có embedding từ mạng nơ-ron, người ta vector hoá văn bản bằng
thống kê từ:

- **TF (term frequency)** — từ xuất hiện nhiều trong tài liệu → quan trọng
  với tài liệu đó.
- **IDF (inverse document frequency)** — từ xuất hiện trong MỌI tài liệu
  ("và", "của"...) → không giúp phân biệt, cho trọng số thấp:
  `idf(w) = ln(N / df(w))`.

TF-IDF bắt "chữ" chứ không bắt "nghĩa" ("ô tô" và "xe hơi" là hai chiều
khác nhau) — embedding thần kinh giải quyết đúng điểm yếu này. Nhưng cơ chế
**văn bản → vector → cosine → top-k** thì giống hệt, nên tự xây TF-IDF là
cách rẻ nhất để hiểu embedding. Sang playground bạn sẽ thay nó bằng
embedding thật chỉ với vài dòng.

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex05 | `ex05_cosine.py` | dot, norm, cosine, top-k |
| ex06 | `ex06_tfidf.py` | tokenize, vocab, TF-IDF vector |
