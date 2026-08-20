# Module J03 — Lõi framework: tự xây Redux và React Router thu nhỏ

Framework có vẻ huyền bí cho tới lúc bạn viết lại lõi của nó — thường chỉ vài
chục dòng. Module này lấy hai thứ bạn dùng hằng ngày và bóc ra phần thật sự
làm việc.

Mục đích không phải để thay thế framework thật, mà để khi đọc tài liệu React
Router hay Redux, bạn nhận ra "à, chỗ này chính là cái mình đã viết" thay vì
học thuộc một mớ quy tắc rời rạc.

## 1. Store kiểu Redux (bài js09)

Redux nổi tiếng phức tạp, nhưng lõi chỉ có ba việc: giữ một biến `state`, thay
nó bằng `reducer(state, action)`, rồi báo cho người đăng ký.

Giá trị thật nằm ở **ràng buộc**, không phải ở code:

- state chỉ đổi qua đúng một cửa (`dispatch`) — nên bạn luôn biết tìm nguyên
  nhân ở đâu;
- reducer là **hàm thuần** — cùng input luôn cho cùng output, không side effect.

Hai ràng buộc đó là thứ đẻ ra time-travel debugging, undo/redo, và khả năng
replay lại cả phiên làm việc từ danh sách action. Redux DevTools không có phép
màu nào cả: nó chỉ là một subscriber ghi lại mọi action kèm state.

`combineReducers` cho thấy vì sao "một store duy nhất" không phình thành một
hàm khổng lồ: state chia thành các nhánh độc lập, mọi action chảy qua tất cả
các nhánh, nhánh nào không quan tâm thì trả lại state cũ.

## 2. Router kiểu React Router (bài js10)

SPA không tải lại trang — "chuyển trang" chỉ là đem chuỗi URL so với bảng route
để chọn component và bóc tham số. Toàn bộ nằm ở phép **so khớp từng segment**:
cắt cả pattern lẫn URL bằng `/`, đối chiếu từng vị trí, `:ten` bắt tham số,
`*` nuốt phần còn lại.

Sau bài này, các "quy tắc" của React Router trở thành hệ quả hiển nhiên:
route cụ thể phải đặt trước route tổng quát (vì router trả về cái khớp đầu
tiên), `params` luôn là chuỗi (vì nó là một segment URL cắt ra), và dấu `/`
thừa ở cuối không quan trọng (vì các segment rỗng bị lọc bỏ).

## Học tiếp gì sau module này

Bạn vừa xây lõi state management và routing. Bước tự nhiên tiếp theo:

1. Đọc [react.dev](https://react.dev) — phần "Thinking in React" và
   "State: A Component's Memory" giờ sẽ rất quen thuộc.
2. Làm lại chính hai bài này bằng React thật: một app nhỏ có nhiều trang
   (React Router) và state dùng chung (`useReducer` hoặc Zustand).
3. Đọc source của Zustand (~200 dòng) — bạn sẽ đọc hiểu gần hết.

## Xem thêm

- [react.dev](https://react.dev) — tài liệu React chính chủ, viết rất tốt
- [redux.js.org](https://redux.js.org) — mục "Redux Fundamentals"
- [vuejs.org](https://vuejs.org) — mục Reactivity in Depth, nếu muốn so sánh
  mô hình reactive của Vue với mô hình action/reducer của Redux

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| js09 | `js09_store.mjs` | createStore, subscribe/unsubscribe, combineReducers |
| js10 | `js10_router.mjs` | parseQuery, so khớp route theo segment, params & wildcard |
