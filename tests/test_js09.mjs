import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";

let ex, loadError = null;
try { ex = await loadTarget("js09"); } catch (e) { loadError = e; }

const dem = (s = 0, a) =>
  a.type === "INC" ? s + 1 : a.type === "DEC" ? s - 1 : s;

await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
  test_getState_ban_dau() {
    const store = ex.createStore(dem, 0);
    assertEq(store.getState(), 0);
  },
  test_dispatch_doi_state() {
    const store = ex.createStore(dem, 0);
    store.dispatch({ type: "INC" });
    store.dispatch({ type: "INC" });
    store.dispatch({ type: "DEC" });
    assertEq(store.getState(), 1);
  },
  test_dispatch_tra_ve_action() {
    const store = ex.createStore(dem, 0);
    const action = { type: "INC" };
    assertEq(store.dispatch(action), action, "dispatch phải trả về chính action");
  },
  test_dispatch_khong_ai_subscribe() {
    const store = ex.createStore(dem, 0);
    store.dispatch({ type: "INC" });
    assertEq(store.getState(), 1, "dispatch vẫn chạy khi chưa ai subscribe");
  },
  test_action_la() {
    const store = ex.createStore(dem, 5);
    store.dispatch({ type: "KHONG_BIET" });
    assertEq(store.getState(), 5, "action lạ thì reducer trả state cũ");
  },
  test_subscribe_duoc_goi() {
    const store = ex.createStore(dem, 0);
    let lan = 0;
    store.subscribe(() => lan++);
    store.dispatch({ type: "INC" });
    store.dispatch({ type: "INC" });
    assertEq(lan, 2, "subscriber phải được gọi sau MỖI dispatch");
  },
  test_subscribe_thay_state_moi() {
    const store = ex.createStore(dem, 0);
    let thay = null;
    store.subscribe(() => { thay = store.getState(); });
    store.dispatch({ type: "INC" });
    assertEq(thay, 1, "subscriber phải chạy SAU khi state đã cập nhật");
  },
  test_unsubscribe() {
    const store = ex.createStore(dem, 0);
    let lan = 0;
    const huy = store.subscribe(() => lan++);
    store.dispatch({ type: "INC" });
    huy();
    store.dispatch({ type: "INC" });
    assertEq(lan, 1, "sau unsubscribe thì không được gọi nữa");
  },
  test_unsubscribe_hai_lan_khong_go_nham() {
    const store = ex.createStore(dem, 0);
    let a = 0, b = 0;
    const huyA = store.subscribe(() => a++);
    store.subscribe(() => b++);
    huyA();
    huyA();                       // gọi lần 2: indexOf trả -1, không được splice(-1, 1)
    store.dispatch({ type: "INC" });
    assertEq(b, 1, "unsubscribe gọi 2 lần không được gỡ nhầm subscriber khác");
  },
  test_combineReducers() {
    const log = (s = [], a) => (a.type === "INC" ? [...s, "inc"] : s);
    const root = ex.combineReducers({ dem, log });
    const store = ex.createStore(root, { dem: 0, log: [] });
    store.dispatch({ type: "INC" });
    assertEq(store.getState(), { dem: 1, log: ["inc"] });
  },
  test_combineReducers_nhanh_doc_lap() {
    const khac = (s = "x", a) => (a.type === "DEC" ? "y" : s);
    const root = ex.combineReducers({ dem, khac });
    const store = ex.createStore(root, { dem: 0, khac: "x" });
    store.dispatch({ type: "INC" });
    assertEq(store.getState(), { dem: 1, khac: "x" },
      "action chỉ ảnh hưởng nhánh liên quan");
  },
});
