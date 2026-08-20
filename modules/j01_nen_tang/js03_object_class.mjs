// js03 — Object và class: tham chiếu, clone sâu, EventEmitter.
//
// Object trong JavaScript được gán theo THAM CHIẾU: b = a rồi sửa b là sửa
// luôn a. deepClone cắt đứt mối liên hệ đó — kỹ năng sống còn khi sang React
// (state phải immutable). Nửa sau là EventEmitter: pattern "phát sự kiện —
// ai đăng ký thì nghe" chạy khắp Node (http server, stream đều là nó).
//
// Quy ước "chưa làm": throw new Error("TODO") — thay bằng code của bạn.
//
//     py learn.py run js03

export const TITLE = "Clone sâu và EventEmitter";
export const HINTS = [
  "deepClone: đệ quy 3 nhánh. Array.isArray(value) -> trả mảng mới, từng phần tử là deepClone(phần tử). Là object (value !== null && typeof value === 'object') -> tạo {} mới, với từng key gán deepClone(value[key]). Còn lại (số, chuỗi, boolean, null...) -> trả nguyên value.",
  "EventEmitter: constructor tạo this.listeners = {} (map event -> mảng hàm). on: chưa có mảng cho event thì tạo mảng rỗng, rồi push fn — cùng một fn push nhiều lần là bình thường.",
  "emit: lấy mảng listener của event (chưa có -> trả 0), gọi từng fn(...args), trả về số hàm đã gọi. off: thay mảng bằng bản .filter() bỏ MỌI phần tử === fn.",
];

/**
 * Clone SÂU: object/array lồng nhau bao nhiêu tầng cũng thành bản sao mới
 * hoàn toàn — sửa bản sao KHÔNG ảnh hưởng bản gốc, ở mọi cấp.
 * Primitive (số, chuỗi, boolean, null...) trả về nguyên giá trị.
 * Không cần xử lý Date/Map/Set/hàm.
 *
 * const a = { user: { name: "An" }, tags: ["x"] };
 * const b = deepClone(a);
 * b.user.name = "Bo";   // a.user.name vẫn là "An"
 * b.tags.push("y");     // a.tags vẫn là ["x"]
 */
export function deepClone(value) {
  // TODO: cài hàm này
  throw new Error("TODO");
}

/**
 * EventEmitter tối giản — pattern lõi của Node.js.
 *
 * const em = new EventEmitter();
 * const chao = (name) => console.log("chào " + name);
 * em.on("hi", chao);
 * em.emit("hi", "An")  -> 1   (1 listener được gọi, in "chào An")
 * em.off("hi", chao);
 * em.emit("hi", "An")  -> 0   (không còn ai nghe)
 */
export class EventEmitter {
  constructor() {
    // TODO: khởi tạo nơi lưu listener (vd: this.listeners = {})
    throw new Error("TODO");
  }

  /** Đăng ký fn nghe event. Cùng một fn đăng ký n lần -> emit gọi n lần. */
  on(event, fn) {
    // TODO: cài method này
    throw new Error("TODO");
  }

  /** Gỡ MỌI lần đăng ký của đúng hàm fn khỏi event; các hàm khác giữ nguyên. */
  off(event, fn) {
    // TODO: cài method này
    throw new Error("TODO");
  }

  /** Gọi lần lượt các listener của event với ...args.
   *  Trả về SỐ listener đã gọi; event không ai nghe -> 0. */
  emit(event, ...args) {
    // TODO: cài method này
    throw new Error("TODO");
  }
}
