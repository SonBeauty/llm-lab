"""al15 — Quy hoạch động trên chuỗi: LCS và khoảng cách Levenshtein.

Đỉnh của track thuật toán: DP 2 chiều. Cả hai bài cùng một khung — bảng
dp[i][j] trả lời câu hỏi cho CẶP TIỀN TỐ a[:i], b[:j], suy từ 3 ô lân cận
phía trên/trái. LCS là lõi của `git diff`; edit distance là lõi của
spell-check và fuzzy match.

    py learn.py run al15
"""

TITLE = "DP trên chuỗi: LCS, edit distance"
HINTS = [
    "lcs_length: bảng (len(a)+1) x (len(b)+1), dp[i][j] = LCS của a[:i] và "
    "b[:j]; hàng 0 và cột 0 toàn 0. Nếu a[i-1] == b[j-1] thì "
    "dp[i-1][j-1] + 1, ngược lại max(dp[i-1][j], dp[i][j-1]).",
    "edit_distance cùng khung bảng nhưng khởi tạo khác: dp[i][0] = i, "
    "dp[0][j] = j (biến chuỗi rỗng bằng i lần xoá / j lần thêm).",
    "edit_distance ô giữa: ký tự cuối bằng nhau -> dp[i-1][j-1] (miễn phí); "
    "khác nhau -> 1 + min(dp[i-1][j] (xoá), dp[i][j-1] (thêm), "
    "dp[i-1][j-1] (thay)). Đáp án ở ô góc phải dưới.",
]


def lcs_length(a, b):
    """Độ dài dãy con chung dài nhất (Longest Common Subsequence) của a và b.

    Dãy con: giữ thứ tự, không cần liền kề. Dùng bảng DP 2 chiều — có test
    hiệu năng trên chuỗi 400 ký tự, đệ quy không memo sẽ không chạy nổi.

    lcs_length("abcde", "ace")       -> 3   ("ace")
    lcs_length("aggtab", "gxtxayb")  -> 4   ("gtab")
    lcs_length("abc", "xyz")         -> 0
    """
    # TODO: cài hàm này
    raise NotImplementedError


def edit_distance(a, b):
    """Khoảng cách Levenshtein: số phép thêm/xoá/thay ký tự ÍT NHẤT để biến a thành b.

    edit_distance("kitten", "sitting")  -> 3   (thay k->s, thay e->i, thêm g)
    edit_distance("horse", "ros")       -> 3
    edit_distance("", "abc")            -> 3
    """
    # TODO: cài hàm này
    raise NotImplementedError
