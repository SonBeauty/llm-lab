# Module A05 — Đồ thị & quy hoạch động: phần khó nhất, và đáng nhất

Hai chủ đề ở đây là ranh giới giữa "biết code" và "biết thuật toán". Chúng
cũng là hai thứ xuất hiện nhiều nhất trong vòng phỏng vấn cấp cao — và trong
những đoạn code khiến hệ thống thật chạy nhanh gấp hàng nghìn lần.

## 1. Đồ thị: mọi thứ đều là đồ thị (bài al13)

Bạn bè trên mạng xã hội, package phụ thuộc package, bước này của pipeline chờ
bước kia, shot video này phải render xong trước shot kia — tất cả là đồ thị.

Ba kỹ thuật nền trong bài:

- **Danh sách kề** — cách biểu diễn tiết kiệm cho đồ thị thưa (gần như mọi đồ
  thị thực tế). Ma trận kề tốn O(V²) bộ nhớ, danh sách kề chỉ O(V + E).
- **Loang (DFS/BFS)** để đếm "cụm" — và nhớ dùng stack tường minh, không đệ
  quy, vì Python giới hạn độ sâu đệ quy khoảng 1000.
- **Topo sort (Kahn)** để phát hiện chu trình. Đây chính là thuật toán `npm`,
  `pip`, `cargo` dùng để quyết định thứ tự cài package — và khi chúng báo
  "circular dependency", đó đúng là bài `can_finish` trả về `False`.

## 2. Quy hoạch động: đệ quy + nhớ kết quả (bài al14, al15)

DP nghe đáng sợ nhưng chỉ có một ý duy nhất: **mỗi bài toán con tính đúng một
lần, nhớ lại kết quả**. Fibonacci đệ quy trần tính lại `fib(3)` hàng triệu lần
— O(2ⁿ), chết ở `fib(40)`. Thêm bộ nhớ vào là O(n).

Ba bước để giải một bài DP:

1. **Định nghĩa trạng thái** — `dp[i]` (hoặc `dp[i][j]`) *nghĩa là gì*? Đây là
   bước khó nhất và cũng là bước quyết định.
2. **Viết công thức truy hồi** — trạng thái này suy ra từ những trạng thái nào?
3. **Xác định điều kiện biên** — giá trị khởi đầu, thường là chuỗi/mảng rỗng.

`al14` luyện DP một chiều (mỗi bước nhìn 1–2 bước trước), `al15` lên DP hai
chiều trên cặp chuỗi (mỗi ô nhìn ba ô lân cận). Nắm được al15 là bạn đã có
công cụ giải phần lớn bài DP gặp trong phỏng vấn.

Một mẹo dùng lại được: khi mỗi trạng thái chỉ nhìn vài trạng thái gần nhất,
có thể vứt cả bảng và chỉ giữ vài biến — giảm bộ nhớ từ O(n) xuống O(1).

## Vì sao hai chủ đề này nằm chung một module

Cả hai đều là "chia bài toán lớn thành bài toán con rồi ghép lại". Đồ thị chia
theo cấu trúc liên kết, DP chia theo tiền tố/kích thước. Và trên thực tế chúng
gặp nhau: tìm đường đi ngắn nhất trên đồ thị có hướng không chu trình chính là
một bài DP chạy theo thứ tự topo.

## Xem thêm

- NeetCode — hai playlist Graph và Dynamic Programming
- *Introduction to Algorithms* (CLRS) — tra cứu khi cần chứng minh chặt chẽ
- LeetCode Explore card "Graph" và "Dynamic Programming"

## Bài tập

| Bài | File | Nội dung |
|-----|------|----------|
| al13 | `al13_do_thi.py` | Danh sách kề, đếm thành phần liên thông, topo sort |
| al14 | `al14_dp_co_ban.py` | Fibonacci O(n), leo cầu thang, house robber |
| al15 | `al15_dp_chuoi.py` | LCS và khoảng cách Levenshtein (bảng DP 2 chiều) |
