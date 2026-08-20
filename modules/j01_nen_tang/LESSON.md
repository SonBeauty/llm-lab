# Module J01 — Nền tảng JavaScript: ba thứ quyết định mọi thứ còn lại

Track JavaScript có một mục tiêu rõ ràng: **hiểu framework bằng cách tự xây
lõi của nó**. Nhưng trước khi dựng được React thu nhỏ (module j03), bạn cần ba
nền tảng mà mọi framework đứng lên: hàm bậc cao, closure, và mô hình tham
chiếu của object.

Track này chạy bằng Node.js 18+ (gõ `node --version` để kiểm tra). Bài tập là
file `.mjs` — ES modules, cú pháp `import`/`export` giống hệt code React/Vue
bạn sẽ viết sau này. Chỗ "chưa làm" là `throw new Error("TODO")`.

## 1. Hàm bậc cao (bài js01)

`map`, `filter`, `reduce` là bảng cửu chương của JavaScript hiện đại. Tự cài
chúng một lần cho thấy cả ba chỉ là **một vòng lặp cộng một chỗ trống cho hàm
của người gọi**: map biến đổi từng phần tử, filter quyết định giữ hay bỏ,
reduce gấp cả mảng về một giá trị.

Sau bài này, `<ul>{items.map(...)}</ul>` trong React không còn là cú pháp phải
học thuộc, mà là thứ bạn biết chính xác đang chạy gì.

## 2. Closure (bài js02)

Khi một hàm được tạo bên trong hàm khác, nó **mang theo môi trường của hàm
cha** — kể cả khi hàm cha đã chạy xong từ lâu. Đó là closure, và nó là thứ
đứng sau:

- `useState` của React (giá trị được giữ giữa các lần render);
- `useMemo`/`useCallback` (chính là `memoize` bạn tự cài);
- "biến private" trong JavaScript — không ai chạm được vào biến trong closure
  ngoài các hàm bạn cho phép.

Bẫy đáng nhớ nhất của bài: `if (cache[key])` thay vì `if (key in cache)` làm
hỏng cache khi hàm trả về `0`, `""` hay `false` — lỗi âm thầm, chỉ lộ ra khi
gặp giá trị falsy.

## 3. Tham chiếu, clone sâu, EventEmitter (bài js03)

Object trong JavaScript gán theo **tham chiếu**: `b = a` rồi sửa `b` là sửa
luôn `a`. Đây là nguồn gốc của bug số một khi mới học React — sửa state tại
chỗ thì React không thấy thay đổi và không re-render. `deepClone` cắt đứt mối
liên hệ đó; spread `{...obj}` chỉ cắt được **một cấp**, object lồng bên trong
vẫn dùng chung.

Nửa sau là `EventEmitter` — pattern "phát sự kiện, ai đăng ký thì nghe" chạy
khắp Node: `server.on("request", ...)`, `stream.on("data", ...)`. Bạn sẽ gặp
lại chính pattern này dưới tên `subscribe` khi xây store kiểu Redux ở js09.

## Xem thêm

- [javascript.info](https://javascript.info) — sách JS online tốt nhất, miễn phí
- MDN Web Docs — tra cứu chuẩn cho mọi API JavaScript
- *You Don't Know JS Yet* (Kyle Simpson) — đào sâu closure và scope

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| js01 | `js01_ham_bac_cao.mjs` | Tự cài map / filter / reduce / groupBy |
| js02 | `js02_closure.mjs` | makeCounter, once, memoize |
| js03 | `js03_object_class.mjs` | deepClone và EventEmitter |
