"""ex01 — Tokenizer BPE thu nhỏ.

Đọc LESSON.md của module trước. Nhiệm vụ: cài 3 hàm bên dưới, thay
`raise NotImplementedError` bằng code của bạn, rồi chấm bài:

    py learn.py run ex01
"""

TITLE = "Tokenizer BPE thu nhỏ"
HINTS = [
    "count_pairs: duyệt zip(tokens, tokens[1:]) và đếm bằng dict.",
    "merge_pair: duyệt bằng while i < len(tokens); nếu (tokens[i], tokens[i+1]) "
    "đúng bằng pair thì thêm token gộp và i += 2, ngược lại thêm tokens[i] và i += 1.",
    "bpe_train: max_count = max(counts.values()); best = min(p for p in counts "
    "if counts[p] == max_count) — min trên tuple chính là so sánh .",
]


def count_pairs(tokens: list) -> dict:
    """Đếm các cặp token ĐỨNG CẠNH NHAU.

    count_pairs(["a", "b", "a", "b"]) -> {("a", "b"): 2, ("b", "a"): 1}
    count_pairs(["x"]) -> {}
    """
    # TODO: cài hàm này
    raise NotImplementedError


def merge_pair(tokens: list, pair: tuple) -> list:
    """Gộp mọi lần xuất hiện của `pair` thành một token (nối 2 chuỗi lại).

    Quét từ trái sang phải, không gộp chồng lấn:
    merge_pair(["a", "b", "c", "a", "b"], ("a", "b")) -> ["ab", "c", "ab"]
    merge_pair(["a", "a", "a"], ("a", "a"))           -> ["aa", "a"]
    """
    # TODO: cài hàm này
    raise NotImplementedError


def bpe_train(text: str, num_merges: int) -> list:
    """Huấn luyện BPE: bắt đầu từ từng ký tự, gộp `num_merges` lần.

    Mỗi vòng: đếm cặp -> chọn cặp xuất hiện NHIỀU NHẤT (nếu hoà, chọn cặp
    NHỎ HƠN theo thứ tự từ điển để kết quả xác định) -> gộp -> ghi lại cặp đó.
    Hết cặp để gộp thì dừng sớm. Trả về danh sách các cặp đã gộp, theo thứ tự.

    bpe_train("abc", 10) -> [("a", "b"), ("ab", "c")]
    """
    # TODO: cài hàm này (dùng lại count_pairs và merge_pair)
    raise NotImplementedError
