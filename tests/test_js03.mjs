import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";

let ex, loadError = null;
try { ex = await loadTarget("js03"); } catch (e) { loadError = e; }

await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
  test_deepClone_primitive() {
    assertEq(ex.deepClone(5), 5);
    assertEq(ex.deepClone("x"), "x");
    assertEq(ex.deepClone(null), null);
  },
  test_deepClone_bang_gia_tri() {
    const a = { user: { name: "An" }, tags: ["x"] };
    assertEq(ex.deepClone(a), a, "bản sao phải bằng bản gốc về giá trị");
  },
  test_deepClone_cat_tham_chieu_cap_sau() {
    const a = { user: { name: "An" }, tags: ["x"] };
    const b = ex.deepClone(a);
    b.user.name = "Bo";
    b.tags.push("y");
    assertEq(a.user.name, "An", "sửa bản sao không được ảnh hưởng bản gốc");
    assertEq(a.tags, ["x"], "mảng lồng bên trong cũng phải được clone");
  },
  test_deepClone_object_khac_nhau() {
    const a = { x: { y: 1 } };
    const b = ex.deepClone(a);
    assert(a !== b, "phải trả object MỚI");
    assert(a.x !== b.x, "object lồng bên trong cũng phải là object mới");
  },
  test_deepClone_mang_long_nhau() {
    const a = [[1, [2, 3]], { k: [4] }];
    const b = ex.deepClone(a);
    b[0][1].push(99);
    assertEq(a[0][1], [2, 3]);
  },
  test_emitter_on_emit() {
    const em = new ex.EventEmitter();
    const nhan = [];
    em.on("hi", (name) => nhan.push(name));
    assertEq(em.emit("hi", "An"), 1, "emit phải trả số listener đã gọi");
    assertEq(nhan, ["An"]);
  },
  test_emitter_khong_ai_nghe() {
    const em = new ex.EventEmitter();
    assertEq(em.emit("chua-co-ai"), 0);
  },
  test_emitter_nhieu_listener() {
    const em = new ex.EventEmitter();
    const log = [];
    em.on("e", () => log.push(1));
    em.on("e", () => log.push(2));
    assertEq(em.emit("e"), 2);
    assertEq(log, [1, 2], "listener phải chạy đúng thứ tự đăng ký");
  },
  test_emitter_cung_fn_dang_ky_nhieu_lan() {
    const em = new ex.EventEmitter();
    let lan = 0;
    const f = () => lan++;
    em.on("e", f);
    em.on("e", f);
    assertEq(em.emit("e"), 2);
    assertEq(lan, 2, "cùng một fn đăng ký 2 lần thì được gọi 2 lần");
  },
  test_emitter_off() {
    const em = new ex.EventEmitter();
    const log = [];
    const a = () => log.push("a");
    const b = () => log.push("b");
    em.on("e", a);
    em.on("e", b);
    em.off("e", a);
    assertEq(em.emit("e"), 1);
    assertEq(log, ["b"], "off phải gỡ đúng hàm đó, giữ nguyên hàm khác");
  },
  test_emitter_off_nhieu_lan_dang_ky() {
    const em = new ex.EventEmitter();
    const f = () => {};
    em.on("e", f);
    em.on("e", f);
    em.off("e", f);
    assertEq(em.emit("e"), 0, "off phải gỡ MỌI lần đăng ký của hàm đó");
  },
  test_emitter_doc_lap() {
    const a = new ex.EventEmitter();
    const b = new ex.EventEmitter();
    a.on("e", () => {});
    assertEq(b.emit("e"), 0, "hai emitter phải có kho listener riêng");
  },
});
