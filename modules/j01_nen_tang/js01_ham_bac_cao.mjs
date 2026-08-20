// js01 — Hàm bậc cao: tự cài map / filter / reduce / groupBy.
//
// map/filter/reduce là "bảng cửu chương" của JavaScript hiện đại — React,
// Vue hay xử lý dữ liệu đều xoay quanh chúng. Tự cài một lần để không bao
// giờ phải đoán chúng hoạt động thế nào.
//
// Quy ước "chưa làm": throw new Error("TODO") — thay bằng code của bạn.
//
//     py learn.py run js01

export const TITLE = "Tự cài map / filter / reduce";
export const HINTS = [
  "myMap: tạo mảng kết quả rỗng, dùng vòng for (hoặc for...of kèm biến đếm) qua arr, push fn(item, i). Không được gọi .map( bên trong — test có kiểm tra.",
  "myReduce: acc = initial; với từng phần tử: acc = fn(acc, item, i); cuối cùng trả về acc.",
  "groupBy: dùng object thường {}; key = keyFn(item); nếu chưa có key thì gán mảng rỗng trước rồi push.",
];

/**
 * Như Array.prototype.map nhưng tự cài bằng vòng lặp. fn nhận (item, index).
 * KHÔNG dùng .map của mảng bên trong.
 *
 * myMap([1, 2, 3], x => x * 2) -> [2, 4, 6]
 */
export function myMap(arr, fn) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Như Array.prototype.filter: giữ lại phần tử mà fn(item, index) trả truthy.
 *
 * myFilter([1, 2, 3, 4], x => x % 2 === 0) -> [2, 4]
 */
export function myFilter(arr, fn) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Như Array.prototype.reduce với giá trị khởi đầu bắt buộc.
 * fn nhận (acc, item, index), trả về acc mới.
 *
 * myReduce([1, 2, 3, 4], (a, x) => a + x, 0) -> 10
 */
export function myReduce(arr, fn, initial) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * Gom phần tử theo khoá: trả về object {key: [các phần tử có khoá đó]}.
 * Thứ tự phần tử trong từng nhóm giữ nguyên thứ tự xuất hiện.
 *
 * groupBy(["an", "bo", "am"], w => w[0]) -> { a: ["an", "am"], b: ["bo"] }
 */
export function groupBy(arr, keyFn) {
  // TODO: cài hàm này
  throw new Error("TODO");
}
