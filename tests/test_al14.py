import time

from llmlab.testing import load_target

ex = load_target("al14")


def test_fib_nho():
    for n, want in [(0, 0), (1, 1), (2, 1), (3, 2), (10, 55)]:
        out = ex.fib(n)
        assert out == want, f"fib({n}) nhận {out}, muốn {want}"


def test_fib_30():
    out = ex.fib(30)
    assert out == 832040, f"nhận {out}"


def test_fib_200():
    # giá trị đúng tính trước bằng lời giải mẫu — int Python không tràn
    out = ex.fib(200)
    assert out == 280571172992510140037611932413038677189525, f"nhận {out}"


def test_fib_toc_do():
    start = time.perf_counter()
    out = ex.fib(40)
    elapsed = time.perf_counter() - start
    assert out == 102334155, f"nhận {out}"
    assert elapsed < 1.0, (
        f"fib(40) chạy mất {elapsed:.2f}s — có vẻ bạn đang đệ quy trần "
        f"O(2^n); cần O(n) bằng vòng lặp hoặc memo")


def test_leo_cau_thang():
    for n, want in [(1, 1), (2, 2), (3, 3), (4, 5), (5, 8)]:
        out = ex.climb_stairs(n)
        assert out == want, f"climb_stairs({n}) nhận {out}, muốn {want}"


def test_leo_cau_thang_0_bac():
    out = ex.climb_stairs(0)
    assert out == 1, f"nhận {out} — quy ước 0 bậc có đúng 1 cách: đứng yên"


def test_leo_cau_thang_lon():
    out = ex.climb_stairs(35)
    assert out == 14930352, f"nhận {out}"


def test_trom_nha_vi_du():
    out = ex.house_robber([2, 7, 9, 3, 1])
    assert out == 12, f"nhận {out} — tối ưu là 2 + 9 + 1"
    out = ex.house_robber([1, 2, 3, 1])
    assert out == 4, f"nhận {out} — tối ưu là 1 + 3"


def test_trom_nha_khong_tham_lam():
    out = ex.house_robber([2, 1, 1, 2])
    assert out == 4, (
        f"nhận {out} — tối ưu là 2 + 2 (nhà đầu và nhà cuối); tham lam "
        f"'cứ cách một nhà lấy một nhà' cho 3 là sai")


def test_trom_nha_bien():
    out = ex.house_robber([])
    assert out == 0, f"nhận {out} — mảng rỗng phải ra 0"
    out = ex.house_robber([5])
    assert out == 5, f"nhận {out}"
    out = ex.house_robber([3, 10])
    assert out == 10, f"nhận {out} — hai nhà kề nhau chỉ lấy được một"
