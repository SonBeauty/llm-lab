"""al14 — Quy hoạch động cơ bản: đệ quy + nhớ kết quả bài toán con.

Fibonacci đệ quy trần tính lại fib(3) hàng triệu lần — O(2^n), chết ở
fib(40). Quy hoạch động (DP) chỉ thêm một ý: MỖI BÀI TOÁN CON TÍNH ĐÚNG
MỘT LẦN, nhớ lại kết quả. Ba bài trong file này cùng một khung "kết quả
bước n suy từ bước n-1 và n-2" — nhìn ra khung đó là nhìn ra DP.

    py learn.py run al14
"""

TITLE = "DP cơ bản: Fibonacci, cầu thang, trộm nhà"
HINTS = [
    "fib: đừng đệ quy trần. Hai biến lăn: a, b = 0, 1; lặp n lần "
    "a, b = b, a + b; trả về a. O(n) thời gian, O(1) bộ nhớ.",
    "climb_stairs là Fibonacci trá hình: bước cuối cùng hoặc 1 bậc hoặc 2 "
    "bậc, nên cách(n) = cách(n-1) + cách(n-2), với cách(0) = cách(1) = 1.",
    "house_robber: nuôi 2 trạng thái qua từng nhà — rob (tổng tốt nhất nếu "
    "LẤY nhà này) = skip_cũ + tiền nhà, skip (nếu BỎ QUA nhà này) = "
    "max(rob_cũ, skip_cũ). Đáp án là max(rob, skip) sau nhà cuối.",
]


def fib(n):
    """Số Fibonacci thứ n: fib(0) = 0, fib(1) = 1, fib(n) = fib(n-1) + fib(n-2).

    PHẢI O(n) (lặp hoặc memo) — có test fib(200) và test tốc độ; đệ quy
    trần O(2^n) sẽ không bao giờ chạy xong.

    fib(0)   -> 0
    fib(10)  -> 55
    fib(30)  -> 832040
    """
    # TODO: cài hàm này
    raise NotImplementedError


def climb_stairs(n):
    """Số cách leo hết n bậc thang, mỗi bước leo 1 hoặc 2 bậc.

    Quy ước climb_stairs(0) = 1 (một cách duy nhất: đứng yên).

    climb_stairs(2)  -> 2   (1+1 hoặc 2)
    climb_stairs(3)  -> 3   (1+1+1, 1+2, 2+1)
    climb_stairs(5)  -> 8
    """
    # TODO: cài hàm này
    raise NotImplementedError


def house_robber(nums):
    """Tổng tiền lớn nhất lấy được từ dãy nhà, KHÔNG lấy 2 nhà kề nhau.

    nums là list tiền (không âm) trong từng nhà. Mảng rỗng -> 0.

    house_robber([2, 7, 9, 3, 1])  -> 12  (lấy 2 + 9 + 1)
    house_robber([1, 2, 3, 1])     -> 4   (lấy 1 + 3)
    house_robber([2, 1, 1, 2])     -> 4   (lấy 2 + 2, KHÔNG phải tham lam)
    """
    # TODO: cài hàm này
    raise NotImplementedError
