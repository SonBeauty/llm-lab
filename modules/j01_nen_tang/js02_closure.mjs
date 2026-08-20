// js02 — Closure: hàm nhớ được môi trường nơi nó sinh ra.
//
// Khi một hàm được tạo bên trong hàm khác, nó "mang theo" các biến của hàm
// cha — kể cả khi hàm cha đã chạy xong từ lâu. Đó là closure: thứ đứng sau
// counter, once, memoize và cả React hooks. Tự cài ba hàm kinh điển này
// một lần để closure thành phản xạ.
//
// Quy ước "chưa làm": throw new Error("TODO") — thay bằng code của bạn.
//
//     py learn.py run js02

export const TITLE = "Closure: makeCounter / once / memoize";
export const HINTS = [
  "makeCounter: khai báo let value = start bên trong makeCounter, rồi trả về object có 3 method cùng đọc/ghi value đó. Mỗi lần gọi makeCounter tạo một value MỚI — vì thế hai counter độc lập nhau.",
  "once: giữ 2 biến trong closure: called = false và result. Lần gọi đầu: called = true, result = fn(...args). Mọi lần sau chỉ return result — tuyệt đối không gọi fn nữa.",
  "memoize: const cache = {}; trong hàm trả về: key = JSON.stringify(args); nếu key ĐÃ có trong cache (kiểm tra bằng key in cache, đừng dùng if (cache[key]) — hỏng với kết quả 0/false) thì trả cache[key], chưa có thì cache[key] = fn(...args) rồi trả về.",
];

/**
 * Tạo bộ đếm bắt đầu từ start (mặc định 0). Trả về object {inc, dec, get}:
 * inc() cộng 1 và trả giá trị MỚI, dec() trừ 1 và trả giá trị MỚI,
 * get() trả giá trị hiện tại. Hai counter tạo riêng KHÔNG ảnh hưởng nhau.
 *
 * const c = makeCounter(10);
 * c.inc() -> 11;  c.inc() -> 12;  c.dec() -> 11;  c.get() -> 11
 */
export function makeCounter(start = 0) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Bọc fn thành hàm chỉ-chạy-một-lần: lần gọi đầu chạy fn(...args) và nhớ
 * kết quả; mọi lần gọi sau trả lại kết quả cũ, KHÔNG gọi fn nữa —
 * kể cả khi truyền đối số khác.
 *
 * const init = once((x) => x * 2);
 * init(5)   -> 10   (fn chạy)
 * init(100) -> 10   (fn KHÔNG chạy lại, trả kết quả cũ)
 */
export function once(fn) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Bọc fn thành hàm có cache: key là JSON.stringify của mảng đối số.
 * Gọi lại với CÙNG đối số -> trả kết quả đã lưu, KHÔNG tính lại;
 * đối số khác -> tính mới rồi lưu vào cache.
 *
 * const sq = memoize((x) => x * x);
 * sq(4) -> 16  (tính);   sq(4) -> 16  (lấy từ cache, fn không chạy)
 * sq(5) -> 25  (đối số mới, tính lại)
 */
export function memoize(fn) {
  // TODO: cài hàm này
  throw new Error("TODO");
}
