# Module 04 — RAG: cho model "mở sách" tra tài liệu của bạn

LLM không biết dữ liệu riêng của bạn và hay bịa khi bị hỏi ngoài vùng biết.
**RAG (Retrieval-Augmented Generation)**: trước khi model trả lời, hệ thống
TÌM các đoạn tài liệu liên quan và ĐẶT chúng vào prompt, kèm luật "chỉ được
trả lời dựa trên ngữ cảnh này, có trích nguồn".

Pipeline chuẩn, đúng thứ tự 5 bài của module:

```
 OFFLINE (ingest):  tài liệu -> chunking(ex07) -> vector hoá -> lưu index(ex09)
 ONLINE  (query):   câu hỏi  -> BM25(ex08) + vector search(ex09)
                             -> trộn RRF(ex10) -> prompt + trích nguồn(ex11)
```

## ex07 — Chunking

Tài liệu dài phải cắt thành đoạn (chunk) vừa miệng: đủ nhỏ để tìm chính xác,
đủ lớn để giữ ngữ cảnh. Hai kỹ thuật nền: cắt theo ký tự có **overlap**
(chồng mép để không cắt đứt ý giữa 2 chunk), và cắt theo **đoạn văn** (tôn
trọng cấu trúc tài liệu — thường tốt hơn). Chất lượng chunking ảnh hưởng
trực tiếp đến chất lượng RAG, nhiều hơn cả chọn model.

## ex08 — BM25: keyword search làm đúng

Vector search bắt "nghĩa" nhưng dễ trượt từ khoá chính xác (mã sản phẩm,
tên riêng, số điều khoản). **BM25** — chuẩn vàng keyword search — là TF-IDF
được tinh chỉnh: tần suất từ bị **bão hoà** (xuất hiện 10 lần không quan
trọng gấp 10 lần 1 lần) và **chuẩn hoá theo độ dài** tài liệu. Hệ RAG tốt
gần như luôn chạy CẢ HAI loại search.

## ex09 — Vector store

Một vector DB thu nhỏ: add / search (cosine, top-k, lọc metadata) /
save / load. Chroma, Qdrant, pgvector làm đúng việc này ở quy mô lớn hơn.

## ex10 — Hybrid search với RRF

Có 2 bảng xếp hạng (BM25 + vector), trộn thế nào? **Reciprocal Rank Fusion**:
điểm của tài liệu = Σ 1/(k + hạng) qua từng bảng (k≈60). Không cần chuẩn hoá
điểm số giữa hai hệ khác nhau — chỉ dùng thứ hạng. Đơn giản, khó cãi, dùng
khắp nơi trong production.

## ex11 — Ghép thành RAG hoàn chỉnh

Dựng prompt từ các chunk tìm được (đánh số nguồn [1], [2]...), luật chống
bịa ("không tìm thấy thì nói không tìm thấy"), gọi LLM, rồi bóc các trích
dẫn [n] từ câu trả lời để trả về danh sách nguồn đã dùng.

## Xem thêm

- Anthropic — bài blog "Contextual Retrieval"
- DeepLearning.AI — "Building and Evaluating Advanced RAG"
- RAGAS docs — đánh giá RAG (module 06 sẽ chạm vào eval)

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| ex07 | `ex07_chunking.py` | Cắt đoạn có overlap, cắt theo đoạn văn |
| ex08 | `ex08_bm25.py` | Thuật toán BM25 |
| ex09 | `ex09_vector_store.py` | Vector DB thu nhỏ |
| ex10 | `ex10_hybrid.py` | Trộn kết quả bằng RRF |
| ex11 | `ex11_rag_pipeline.py` | Prompt RAG + trích nguồn |
