import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";

let ex, loadError = null;
try { ex = await loadTarget("js01"); } catch (e) { loadError = e; }

await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
  test_myMap() {
    assertEq(ex.myMap([1, 2, 3], (x) => x * 2), [2, 4, 6]);
  },
  test_myMap_index() {
    assertEq(ex.myMap(["a", "b"], (x, i) => x + i), ["a0", "b1"]);
  },
  test_myMap_mang_rong() {
    assertEq(ex.myMap([], (x) => x), []);
  },
  test_myMap_khong_goi_map_co_san() {
    assert(!/\.map\(/.test(ex.myMap.toString()),
      "myMap phải tự cài bằng vòng lặp, không được gọi .map( có sẵn");
  },
  test_myFilter() {
    assertEq(ex.myFilter([1, 2, 3, 4], (x) => x % 2 === 0), [2, 4]);
  },
  test_myFilter_index() {
    assertEq(ex.myFilter(["a", "b", "c"], (_, i) => i !== 1), ["a", "c"]);
  },
  test_myReduce() {
    assertEq(ex.myReduce([1, 2, 3, 4], (a, x) => a + x, 0), 10);
  },
  test_myReduce_khoi_dau_khac() {
    assertEq(ex.myReduce([1, 2], (a, x) => a + x, 100), 103);
    assertEq(ex.myReduce([], (a, x) => a + x, 7), 7);
  },
  test_myReduce_index() {
    assertEq(ex.myReduce(["a", "b"], (a, x, i) => a + x + i, ""), "a0b1");
  },
  test_groupBy() {
    assertEq(ex.groupBy(["an", "bo", "am", "ca"], (w) => w[0]),
      { a: ["an", "am"], b: ["bo"], c: ["ca"] });
  },
  test_groupBy_rong() {
    assertEq(ex.groupBy([], (x) => x), {});
  },
});
