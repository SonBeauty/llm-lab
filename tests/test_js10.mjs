import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";

let ex, loadError = null;
try { ex = await loadTarget("js10"); } catch (e) { loadError = e; }

const ROUTES = [
  { path: "/", handler: "home" },
  { path: "/users", handler: "danh-sach" },
  { path: "/users/:id", handler: "user" },
  { path: "/users/:id/posts/:postId", handler: "post" },
  { path: "/files/*", handler: "file" },
];

await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
  test_parseQuery() {
    assertEq(ex.parseQuery("a=1&b=xin%20chao"), { a: "1", b: "xin chao" });
  },
  test_parseQuery_rong() {
    assertEq(ex.parseQuery(""), {});
  },
  test_route_tinh() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/users"), { handler: "danh-sach", params: {}, query: {} });
  },
  test_route_goc() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/"), { handler: "home", params: {}, query: {} });
  },
  test_route_mot_param() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/users/42"),
      { handler: "user", params: { id: "42" }, query: {} });
  },
  test_route_nhieu_param() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/users/7/posts/99"),
      { handler: "post", params: { id: "7", postId: "99" }, query: {} });
  },
  test_route_kem_query() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/users/42?tab=posts"),
      { handler: "user", params: { id: "42" }, query: { tab: "posts" } });
  },
  test_route_wildcard() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/files/anh/2026/a.png"),
      { handler: "file", params: { wild: "anh/2026/a.png" }, query: {} });
  },
  test_khong_khop() {
    const r = ex.createRouter(ROUTES);
    assertEq(r.match("/khac"), null);
    assertEq(r.match("/users/1/xyz"), null,
      "URL dài hơn pattern thì không được coi là khớp");
  },
  test_uu_tien_route_khai_bao_truoc() {
    const r = ex.createRouter([
      { path: "/users/moi", handler: "dac-biet" },
      { path: "/users/:id", handler: "user" },
    ]);
    assertEq(r.match("/users/moi").handler, "dac-biet",
      "route khai báo trước phải được ưu tiên");
  },
  test_route_goc_khong_nuot_url_khac() {
    const r = ex.createRouter([{ path: "/", handler: "home" }]);
    assertEq(r.match("/abc"), null, 'path "/" chỉ được khớp đúng "/"');
  },
});
