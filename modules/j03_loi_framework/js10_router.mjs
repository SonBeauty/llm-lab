// js10 — Router kiểu React Router: từ URL ra đúng handler + params.
//
// SPA không tải lại trang; "chuyển trang" chỉ là đem chuỗi URL so với bảng
// route để chọn component và bóc tham số ("/users/:id" -> { id: "42" }).
// React Router, Vue Router hay Express đều xoay quanh đúng phép so khớp
// từng-segment mà bài này bạn tự cài.
//
// Quy ước "chưa làm": throw new Error("TODO") — thay bằng code của bạn.
//
//     py learn.py run js10

export const TITLE = "Router kiểu React Router";
export const HINTS = [
  "parseQuery: chuỗi rỗng trả {} ngay; ngược lại split theo dấu &, mỗi cặp split theo dấu =, decodeURIComponent cả key lẫn value rồi gán vào object.",
  "match: tách query bằng indexOf dấu ?; so path bằng cách split theo dấu / rồi filter(Boolean) để bỏ chuỗi rỗng — nhờ đó cả pattern lẫn URL của trang chủ đều thành mảng rỗng, và path gốc chỉ khớp đúng chính nó.",
  "So từng segment thứ i của pattern: nếu là dấu sao thì params.wild = phần còn lại của URL join bằng dấu / và khớp luôn; nếu bắt đầu bằng dấu hai chấm thì params[tên] = segment; ngược lại hai bên phải bằng nhau tuyệt đối. Hết pattern thì hai mảng phải CÙNG độ dài. Duyệt routes theo thứ tự khai báo, trả kết quả của route đầu tiên khớp.",
];

/**
 * Phân tích query string (KHÔNG gồm dấu ?) thành object.
 * Giải mã %xx bằng decodeURIComponent. Chuỗi rỗng -> {}.
 *
 * parseQuery("a=1&b=xin%20chao") -> { a: "1", b: "xin chao" }
 * parseQuery("")                 -> {}
 */
export function parseQuery(qs) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Tạo router từ mảng routes = [{ path, handler }]. Trả về { match(url) }.
 *
 * match(url): tách phần query sau dấu "?", rồi so phần path với từng route
 * theo TỪNG SEGMENT (tách bằng "/"):
 *   - segment thường phải trùng khớp tuyệt đối;
 *   - ":ten" khớp mọi segment, bắt params.ten = segment đó;
 *   - "*" ở CUỐI path khớp toàn bộ phần còn lại, bắt vào params.wild;
 *   - path "/" chỉ khớp đúng "/".
 * Trả về { handler, params, query } của route ĐẦU TIÊN khớp (theo thứ tự
 * khai báo); không route nào khớp -> null.
 *
 * const router = createRouter([{ path: "/users/:id", handler: "user" }]);
 * router.match("/users/42?tab=posts")
 *   -> { handler: "user", params: { id: "42" }, query: { tab: "posts" } }
 * router.match("/khac") -> null
 */
export function createRouter(routes) {
  // TODO: cài hàm này
  throw new Error("TODO");
}
