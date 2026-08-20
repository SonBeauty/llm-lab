"""al02 — Xử lý chuỗi: ba bài nhỏ gặp đi gặp lại trong phỏng vấn lẫn xử lý dữ liệu.

Chuỗi là kiểu dữ liệu bạn đụng nhiều nhất khi làm AI: làm sạch văn bản trước
khi tokenize, chuẩn hoá input người dùng, nén log... Ba hàm ở đây luyện đúng
các thao tác nền: tách/ghép từ, lọc ký tự, và duyệt theo nhóm lặp liền kề.

    py learn.py run al02
"""

TITLE = "Xử lý chuỗi: đảo từ, palindrome, nén RLE"
HINTS = [
    "reverse_words: s.split() KHÔNG đối số tự cắt theo mọi khoảng trắng và bỏ "
    "hết phần thừa — việc chuẩn hoá coi như xong. Đảo danh sách từ rồi "
    "\" \".join lại.",
    "is_palindrome_sach: lọc trước, so sau. chars = [c.lower() for c in s if "
    "c.isalnum()] rồi so chars với chars[::-1] — chuỗi rỗng sau lọc tự nhiên "
    "bằng chính nó đảo ngược, ra True.",
    "run_length_encode: hai con trỏ i, j — cho j chạy tới khi gặp ký tự khác "
    "s[i]; số lần = j - i, chỉ ghi số khi > 1, rồi nhảy i = j. Mẹo gọn hơn: "
    "itertools.groupby(s) trả sẵn từng nhóm ký tự liền kề.",
]


def reverse_words(s):
    """Đảo thứ tự các TỪ, chuẩn hoá mọi khoảng trắng về đúng một dấu cách.

    Khoảng trắng thừa ở đầu, ở cuối và giữa các từ đều bị loại bỏ.

    reverse_words("hoc AI moi ngay")  -> "ngay moi AI hoc"
    reverse_words("  hoc  AI  ")      -> "AI hoc"
    reverse_words("mot")              -> "mot"
    reverse_words("   ")              -> ""
    """
    # TODO: cài hàm này
    raise NotImplementedError


def is_palindrome_sach(s):
    """Kiểm tra palindrome "sạch": chỉ xét chữ và số, không phân biệt hoa thường.

    Ký tự không phải chữ/số (khoảng trắng, dấu câu...) bị bỏ qua — dùng
    str.isalnum. Chuỗi rỗng sau khi lọc -> True.

    is_palindrome_sach("Anna")                           -> True
    is_palindrome_sach("A man, a plan, a canal: Panama") -> True
    is_palindrome_sach("race a car")                     -> False
    is_palindrome_sach(".,!?")                           -> True
    """
    # TODO: cài hàm này
    raise NotImplementedError


def run_length_encode(s):
    """Nén run-length: mỗi nhóm ký tự LIỀN KỀ giống nhau thành ký_tự + số_lần.

    Nhóm chỉ có 1 ký tự thì bỏ số (ghi mỗi ký tự).

    run_length_encode("aaabbc")  -> "a3b2c"
    run_length_encode("abc")     -> "abc"
    run_length_encode("aabaa")   -> "a2ba2"
    run_length_encode("")        -> ""
    """
    # TODO: cài hàm này
    raise NotImplementedError
