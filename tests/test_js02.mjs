import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";

let ex, loadError = null;
try { ex = await loadTarget("js02"); } catch (e) { loadError = e; }

await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
  test_makeCounter() {
    const c = ex.makeCounter(10);
    assertEq(c.inc(), 11, "inc phải trả giá trị MỚI");
    assertEq(c.inc(), 12);
    assertEq(c.dec(), 11, "dec phải trả giá trị MỚI");
    assertEq(c.get(), 11);
  },
  test_makeCounter_mac_dinh_0() {
    const c = ex.makeCounter();
    assertEq(c.get(), 0);
    assertEq(c.inc(), 1);
  },
  test_makeCounter_doc_lap() {
    const a = ex.makeCounter();
    const b = ex.makeCounter();
    a.inc(); a.inc();
    assertEq(a.get(), 2);
    assertEq(b.get(), 0, "hai counter phải độc lập nhau");
  },
  test_once_tra_ket_qua_cu() {
    const init = ex.once((x) => x * 2);
    assertEq(init(5), 10);
    assertEq(init(100), 10, "lần gọi sau phải trả kết quả cũ");
  },
  test_once_khong_goi_lai_fn() {
    let lan = 0;
    const f = ex.once(() => { lan++; return "xong"; });
    f(); f(); f();
    assertEq(lan, 1, "fn chỉ được chạy đúng 1 lần");
  },
  test_once_ket_qua_undefined() {
    let lan = 0;
    const f = ex.once(() => { lan++; });
    f(); f();
    assertEq(lan, 1, "fn trả undefined vẫn chỉ được chạy 1 lần");
  },
  test_memoize_cache() {
    let lan = 0;
    const sq = ex.memoize((x) => { lan++; return x * x; });
    assertEq(sq(4), 16);
    assertEq(sq(4), 16);
    assertEq(lan, 1, "cùng đối số thì fn không được tính lại");
    assertEq(sq(5), 25);
    assertEq(lan, 2, "đối số mới thì phải tính lại");
  },
  test_memoize_nhieu_doi_so() {
    let lan = 0;
    const cong = ex.memoize((a, b) => { lan++; return a + b; });
    assertEq(cong(1, 2), 3);
    assertEq(cong(1, 2), 3);
    assertEq(cong(2, 1), 3);
    assertEq(lan, 2, "(1,2) và (2,1) là hai key khác nhau");
  },
  test_memoize_ket_qua_falsy() {
    let lan = 0;
    const f = ex.memoize(() => { lan++; return 0; });
    f(); f();
    assertEq(lan, 1,
      "kết quả 0 vẫn phải được cache — dùng (key in cache), không phải if (cache[key])");
  },
});
