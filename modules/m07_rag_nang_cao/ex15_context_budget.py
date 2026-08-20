"""ex15 — Đóng gói ngữ cảnh theo ngân sách token.

Context window có hạn và mỗi token đều tính tiền. Retrieval trả về một rổ
chunk kèm điểm liên quan — nhét tất cả vào prompt thì vỡ ngân sách. Bài này
cài kiểu "knapsack greedy" của dân RAG: ưu tiên chunk điểm cao, bỏ chunk
quá khổ, và giữ nguyên thứ tự gốc khi đưa vào prompt.

    py learn.py run ex15
"""

TITLE = "Đóng gói ngữ cảnh theo ngân sách token"
HINTS = [
    "Sắp ứng viên bằng sorted(key=lambda ...: -score) — sorted của Python là "
    "STABLE nên hoà score tự giữ thứ tự xuất hiện. Đừng sort trực tiếp list "
    "gốc (mutate đầu vào!) — sort một bản list(enumerate(chunks)).",
    "Duyệt greedy: cost = count_tokens(chunk['text']); nếu total + cost <= "
    "max_tokens thì nhận chunk và cộng dồn total; quá to thì bỏ qua nhưng "
    "KHÔNG dừng vòng lặp — chunk nhỏ phía sau vẫn có thể vừa.",
    "Nhớ chỉ số gốc của từng chunk đã nhận; cuối cùng trả về "
    "[chunks[i] for i in sorted(các_chỉ_số_đã_nhận)] để giữ thứ tự gốc.",
]


def estimate_tokens(text):
    """Ước lượng thô số token của text: max(1, len(text) // 4).

    Quy tắc ngón tay cái "1 token ≈ 4 ký tự" — đủ dùng khi chưa cần tokenizer
    thật; chuỗi rỗng hay rất ngắn vẫn tính 1 token.

    estimate_tokens("abcdefgh") -> 2
    estimate_tokens("ab")       -> 1
    estimate_tokens("")         -> 1
    """
    # TODO: cài hàm này
    raise NotImplementedError


def pack_context(chunks, max_tokens, count_tokens):
    """Chọn tập chunk giá trị nhất mà tổng token vẫn vừa max_tokens.

    chunks = list dict {"id", "text", "score"}. Duyệt ứng viên theo score
    GIẢM DẦN (hoà score thì chunk xuất hiện trước trong chunks được ưu tiên
    trước). Thêm chunk nếu tổng count_tokens(text) sau khi thêm không vượt
    max_tokens; chunk quá to thì BỎ QUA nhưng vẫn xét tiếp các chunk sau.
    Kết quả trả về sắp theo THỨ TỰ XUẤT HIỆN GỐC trong chunks.
    Không mutate đầu vào.

    chunks = [{"id": "a", "text": "x" * 40, "score": 0.2},
              {"id": "b", "text": "y" * 8,  "score": 0.9}]
    pack_context(chunks, 5, estimate_tokens) -> [chunk "b"]
    (b vào trước vì điểm cao, tốn 2 token; a cần 10 token nữa -> quá ngân sách)
    """
    # TODO: cài hàm này
    raise NotImplementedError
