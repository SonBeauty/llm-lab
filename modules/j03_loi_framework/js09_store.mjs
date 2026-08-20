// js09 — Store kiểu Redux: một nguồn sự thật, thay đổi qua action.
//
// Redux gói toàn bộ state của app vào MỘT object và chỉ cho phép thay đổi
// bằng cách dispatch action qua một hàm thuần reducer(state, action) ->
// state mới. Ai quan tâm thì subscribe để được báo sau mỗi thay đổi.
// Toàn bộ "phép màu" đó chưa đến 30 dòng — bài này bạn tự viết nó.
//
// Quy ước "chưa làm": throw new Error("TODO") — thay bằng code của bạn.
//
//     py learn.py run js09

export const TITLE = "Store kiểu Redux";
export const HINTS = [
  "createStore: giữ state và mảng listeners trong closure. getState trả state hiện tại; dispatch gán state = reducer(state, action), lặp qua listeners gọi từng cái (không tham số), cuối cùng return action.",
  "subscribe(fn): push fn vào listeners rồi trả về hàm unsubscribe — bên trong tìm indexOf(fn), nếu còn thì splice ra. Cẩn thận: gọi unsubscribe hai lần thì indexOf trả -1, mà splice(-1, 1) sẽ gỡ nhầm phần tử CUỐI — phải kiểm tra trước.",
  "combineReducers: trả về hàm (state = {}, action) => { const next = {}; với từng key của reducersMap: next[key] = reducersMap[key](state[key], action); return next; }.",
];

/**
 * Tạo store. reducer(state, action) -> state mới; initialState là state ban đầu.
 * Trả về object gồm 3 hàm:
 *   - getState(): state hiện tại.
 *   - dispatch(action): tính state mới = reducer(state cũ, action), gọi mọi
 *     subscriber (không tham số), rồi trả về chính action đó.
 *   - subscribe(fn): đăng ký fn được gọi sau MỖI dispatch; trả về hàm
 *     unsubscribe() gỡ đúng fn đó (các fn khác giữ nguyên).
 * dispatch khi chưa có ai subscribe vẫn phải chạy bình thường.
 *
 * const store = createStore((s, a) => (a.type === "INC" ? s + 1 : s), 0);
 * store.dispatch({ type: "INC" });
 * store.getState() -> 1
 */
export function createStore(reducer, initialState) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Gộp nhiều reducer con thành một reducer tổng. State tổng có dạng
 * {key: stateCon}; mỗi lần dispatch, reducer tổng gọi TỪNG reducer con với
 * state con tương ứng và ghép kết quả lại thành object mới.
 *
 * const root = combineReducers({ dem: demReducer, log: logReducer });
 * root({ dem: 0, log: [] }, action)
 *   -> { dem: demReducer(0, action), log: logReducer([], action) }
 */
export function combineReducers(reducersMap) {
  // TODO: cài hàm này
  throw new Error("TODO");
}
