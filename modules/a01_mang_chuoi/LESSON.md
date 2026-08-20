# Module A01 — Mảng & chuỗi: nền của track Thuật toán

Track này phục vụ hai mục đích cùng lúc: **ôn phỏng vấn** (mảng, chuỗi, hash,
sắp xếp, đồ thị, DP là bộ khung của mọi vòng thi code) và **nền tảng để xử lý
dữ liệu cho AI** — vì mọi pipeline LLM/RAG thực chất là một chuỗi thao tác
trên mảng và chuỗi, chỉ khác quy mô.

Điểm khác biệt của track này so với track LLM: nhiều bài có **test hiệu năng**.
Viết ra đáp án đúng nhưng sai độ phức tạp vẫn trượt — vì đó chính xác là điều
xảy ra ngoài đời khi code chạy ngon trên 100 dòng dữ liệu rồi chết trên 100.000.

## 1. Hash map thay vòng lặp lồng nhau (bài al01)

Phản xạ tối ưu quan trọng nhất khi làm việc với dữ liệu. Câu hỏi "có cặp nào
thoả điều kiện không" mặc định là O(n²) — thử mọi cặp. Nhưng nếu đổi thành
"khi đứng ở phần tử này, tôi đã từng gặp thứ mình cần chưa?", thì dict trả lời
trong O(1) và cả bài rút về một lần duyệt.

Nhận ra "chỗ này đang O(n²) vì tìm kiếm lồng nhau" là kỹ năng bạn dùng lại mỗi
tuần — kể cả khi đối chiếu hai danh sách khách hàng hay dedup một tập tài liệu.

## 2. Chuỗi: tách, lọc, gom nhóm (bài al02)

Ba thao tác nền: chuẩn hoá khoảng trắng, lọc ký tự theo điều kiện, và duyệt
theo cụm liền kề. Đây đúng là những gì bạn làm trong bước tiền xử lý văn bản
trước khi tokenize hay embed — `normalize` ở ex13 và `tokenize` ở ex06 là
cùng họ. Văn bản "bẩn" là kẻ thù thầm lặng của RAG: cùng một câu, khác khoảng
trắng, cho ra embedding khác nhau.

## 3. Cửa sổ trượt và two-pointer (bài al03)

Nguyên tắc: **đừng tính lại từ đầu cái mà bạn chỉ vừa sửa một chút**. Cửa sổ
trượt sang phải chỉ khác cửa sổ cũ hai phần tử — một vào, một ra — nên cập
nhật tốn O(1) thay vì O(k).

Dấu hiệu nhận biết thuật toán two-pointer đạt O(n): mỗi phần tử được "chạm"
đúng số lần không đổi, dù trên giấy trông như hai vòng lặp lồng nhau.

## Xem thêm

- NeetCode roadmap — lộ trình luyện thuật toán theo pattern, có video từng bài
- *Grokking Algorithms* (Aditya Bhargava) — sách nhập môn nhiều hình, dễ vào nhất
- LeetCode — luyện thêm sau khi đã nắm pattern (đừng làm ngẫu nhiên, làm theo chủ đề)

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| al01 | `al01_hai_tong.py` | Two Sum bằng dict, đếm cặp có tổng cho trước |
| al02 | `al02_xu_ly_chuoi.py` | Đảo từ, palindrome sạch, nén run-length |
| al03 | `al03_cua_so_truot.py` | Tổng k phần tử liên tiếp, chuỗi con không lặp |
