# llm-lab — Học Python, LLM & RAG, Thuật toán và JavaScript bằng bài tập tự chấm

Hệ thống tự học theo kiểu **rustlings / freeCodeCamp**: mỗi khái niệm là một
bài tập có chỗ trống `TODO`, bạn viết code, hệ thống **tự chấm bằng test**,
theo dõi tiến độ, và mỗi bài có một **bài phân tích** riêng (cách tiếp cận,
độ phức tạp, bẫy thường gặp, ứng dụng thật).

Bốn track, học song song hay lần lượt tuỳ bạn:

| Track | Bài | Ngôn ngữ | Nội dung |
|---|---|---|---|
| **Python cơ bản** | 6 bài | Python | Cú pháp nền cho người đã biết lập trình (đối chiếu thẳng với JavaScript): list, dict, tuple, lát cắt, comprehension, ngoại lệ, class |
| **LLM & RAG** | 15 bài | Python | Từ tokenizer BPE đến RAG hoàn chỉnh, agent, eval, và RAG nâng cao (multi-query, ngân sách token) |
| **Thuật toán** | 6 bài | Python | Mảng/chuỗi, cửa sổ trượt, đồ thị & topo sort, quy hoạch động |
| **JavaScript** | 5 bài | JS (Node) | Hàm bậc cao, closure, clone sâu/EventEmitter, rồi tự xây lõi Redux và React Router |

**Không cần cài thư viện. Không cần API key. Không cần GPU.** Chỉ cần
Python 3.10+ (và Node.js 18+ nếu học track JavaScript — có sẵn nếu bạn đã
cài npm). Riêng `playground/` gọi Claude thật thì cần API key.

> **Chưa biết Python?** Bắt đầu ở track **Python cơ bản** (p01–p06) — nó nằm
> ngay đầu danh sách. Sáu bài, dạy đúng phần cú pháp mà ex01–ex15 cần, viết
> theo lối đối chiếu "JS bạn đã biết → Python tương đương". Xong p06 là vào
> thẳng ex01 được. Chưa biết lập trình bao giờ thì nên học một khoá nhập môn
> riêng trước, vì track này giả định bạn đã hiểu biến, hàm và vòng lặp.

## Bắt đầu — chọn một trong hai cách

### Cách 1: Web IDE (dễ nhất)

```
cd D:\Projects\llm-lab
py web.py
```

Trình duyệt tự mở `http://127.0.0.1:5020`. Tất cả gói trong một màn hình:
danh sách bài kèm tiến độ bên trái, trình soạn thảo có tô màu cú pháp ở giữa,
kết quả từng test ngay bên dưới, bài giảng / gợi ý / lời giải ở panel bên phải.

- **Ctrl+Enter** — chấm bài. **Ctrl+S** — lưu. **Tab / Shift+Tab** — thụt lề.
- Code tự lưu vào đúng file trong `modules/`, nên bạn xen kẽ web và editor
  riêng thoải mái.
- Nút **Khôi phục đề bài** đưa một bài về nguyên trạng ban đầu (bản gốc được
  cất trong `.stubs/` ngay lần chạy web đầu tiên).
- Nút **◐** đổi giao diện sáng/tối.
- Server chỉ lắng nghe trên `127.0.0.1`, không ai trong mạng LAN vào được.
  Đổi cổng: `py web.py --port 8080`.

### Cách 2: Terminal (kiểu rustlings)

```
py learn.py          # xem bảng tiến độ + bài tiếp theo
```

Vòng lặp học:

1. Đọc `LESSON.md` của module (lý thuyết ngắn + link học sâu).
2. Mở file bài tập, đọc docstring, viết code thay các `raise NotImplementedError`.
3. Chấm: `py learn.py run ex01` (hoặc `py learn.py next`).
4. Kẹt thì `py learn.py hint ex01`. Bí quá mới mở `solutions/ex01.py`.
5. Làm xong, đọc phân tích: `py learn.py analyze ex01` (trên web là tab
   **Phân tích**) — hiểu vì sao cách giải đúng, độ phức tạp, và nó xuất hiện
   ở đâu trong công việc thật.

Các lệnh khác: `check` (chấm tất cả), `reset` (xoá tiến độ),
`check --solutions` (chấm bộ lời giải mẫu — để kiểm tra hệ thống).
Chạy bài theo id ở cả 4 track: `py learn.py run p02`, `py learn.py run al05`,
`py learn.py run js07`…

Hai cách dùng chung một bộ bài, chung tiến độ (`progress.json`) và chung lõi
chấm bài — chuyển qua lại lúc nào cũng được.

## Chương trình học

### Track 0 — Python cơ bản (6 bài)

Bỏ qua nếu bạn đã viết Python thành thạo.

| Module | Bài | Bạn sẽ học |
|--------|-----|------------|
| **p01_cu_phap** — Python cho người biết JS | p01–p03 | f-string, if/elif; list, lát cắt, comprehension; dict & tuple, sắp xếp có `key=` |
| **p02_python_thuc_chien** — Thực chiến | p04–p06 | enumerate/zip/set; `None`, ngoại lệ, `isinstance`; class, `self`, `__len__` |

Mỗi bài chuẩn bị thẳng cho một bài phía sau: `cap_lien_ke` (p02) là bước đầu của BPE ở ex01, `top_k` (p03) là khuôn xếp hạng của ex05/ex08/ex10, `SoTay` (p06) là bộ khung của vector store ở ex09.

### Track 1 — LLM & RAG (Python, 15 bài)

| Module | Bài | Bạn sẽ tự xây |
|--------|-----|----------------|
| **m01_llm** — LLM hoạt động thế nào | ex01–ex02 | Tokenizer BPE; softmax + temperature, top_p |
| **m02_prompting** — Hội thoại & prompt | ex03–ex04 | Messages few-shot, cắt lịch sử; bóc JSON + validate schema |
| **m03_embeddings** — Vector search | ex05–ex06 | Cosine similarity, top-k; TF-IDF |
| **m04_rag** — RAG (trọng tâm) | ex07–ex11 | Chunking; BM25; vector store; hybrid RRF; pipeline RAG trích nguồn |
| **m05_agents** — Agents | ex12 | Vòng lặp agent + tools + xử lý lỗi |
| **m06_eval** — Đánh giá | ex13 | Exact match, token F1, bảng điểm tự động |
| **m07_rag_nang_cao** — RAG nâng cao | ex14–ex15 | Multi-query + RRF; đóng gói ngữ cảnh theo ngân sách token |

### Track 2 — Thuật toán (Python, 6 bài)

| Module | Bài | Bạn sẽ tự xây |
|--------|-----|----------------|
| **a01_mang_chuoi** — Mảng & chuỗi | al01–al03 | Two Sum bằng dict; xử lý chuỗi; cửa sổ trượt & two-pointer |
| **a05_do_thi_quy_hoach_dong** — Đồ thị & DP | al13–al15 | Danh sách kề, topo sort; DP cơ bản; LCS & edit distance |

Nhiều bài có **test hiệu năng**: viết đúng đáp án nhưng sai độ phức tạp
(O(n²) thay vì O(n)) vẫn trượt, kèm thông điệp giải thích cần dùng kỹ thuật gì.

### Track 3 — JavaScript (Node 18+, 5 bài)

| Module | Bài | Bạn sẽ tự xây |
|--------|-----|----------------|
| **j01_nen_tang** — Nền tảng | js01–js03 | map/filter/reduce tự cài; closure (once, memoize); deepClone + EventEmitter |
| **j03_loi_framework** — Lõi framework | js09–js10 | Store kiểu Redux; router kiểu React Router |

Học framework bằng cách **xây lõi của nó trước** — xong module j03, đọc code
Redux/Zustand/React Router thật sẽ thấy quen thuộc ngay.

> **Vì sao số bài có khoảng trống?** Số hiệu bài gắn với vị trí module trong lộ
> trình đầy đủ, nên các slot còn trống (al04–al12, js04–js08, ex16–ex17) là chỗ
> dành sẵn cho những module sẽ viết sau: tìm kiếm & sắp xếp, cấu trúc dữ liệu,
> đệ quy & cây, async/promise trong JS, server Node. Giữ nguyên số hiệu để khi
> bổ sung không phải đánh số lại từ đầu.

Trong mỗi module, thứ tự bài là thứ tự phụ thuộc kiến thức — học lần lượt.

## Playground — cắm Claude thật vào code của bạn

Sau module 04, code bạn viết đủ để chạy RAG thật:

```
py -m pip install anthropic
setx ANTHROPIC_API_KEY "sk-ant-..."      # mở terminal mới sau khi setx

py playground\demo_chat.py               # chat + system prompt + streaming
py playground\demo_rag.py "Nhân viên được nghỉ phép bao nhiêu ngày?"
```

`demo_rag.py` dùng ĐÚNG các hàm bạn viết trong ex06–ex11 để index tài liệu
nhân sự mẫu trong `playground/data/`, retrieve bằng hybrid search, rồi đưa
cho Claude trả lời có trích nguồn. (Chưa làm xong bài tập? Thêm cờ
`--solutions` để chạy bằng lời giải mẫu.)

## Cấu trúc

```
learn.py            CLI: chấm bài, tiến độ, gợi ý
web.py              web IDE (thư viện chuẩn Python, không cần cài gì)
web/                giao diện web: index.html, style.css, app.js
modules/            bài giảng (LESSON.md) + bài tập (exNN_*.py)
tests/              bộ test tự chấm (test_exNN.py)
solutions/          lời giải mẫu — tự làm ít nhất 30 phút trước khi mở
llmlab/             mã hỗ trợ (nạp bài, LLM giả để test offline)
playground/         demo gọi Claude thật + dữ liệu mẫu
```

## Học tiếp sau llm-lab

Khoá này dạy phần LÕI bằng Python thuần để bạn hiểu tận gốc. Bước kế tiếp
theo lộ trình đầy đủ (xem artifact "Lộ trình LLM → RAG"):

- Thay TF-IDF bằng **embedding thật** (sentence-transformers, Voyage) và
  vector DB thật (Chroma, Qdrant).
- Thêm **reranking** (cross-encoder) sau bước hybrid search.
- Xây **golden set 30 câu** cho tài liệu của bạn và chạy eval (ex13) sau mỗi
  thay đổi — thói quen quan trọng nhất của AI engineer.
- Đọc "Building Effective Agents" (Anthropic) rồi nâng ex12 lên tool use
  thật của API.
