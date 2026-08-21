# Module p02 — Python thực chiến: vòng lặp, lỗi, class

Module p01 cho bạn cú pháp. Module này là những thứ bạn sẽ dùng lại ở **mọi
bài LLM & RAG phía sau** — và một cái bẫy quen tay từ JS đủ sức làm sai kết
quả mà không báo lỗi.

## 1. Vòng lặp đúng kiểu Python (bài p04)

Python **không có `for (let i = 0; i < n; i++)`**. Vòng lặp luôn duyệt trên
một thứ có thể duyệt được:

```js
for (let i = 0; i < arr.length; i++) { ... }   // JS
arr.forEach((x, i) => { ... });
```
```python
for x in arr:                    # chỉ cần giá trị
for i in range(len(arr)):        # chỉ cần chỉ số
for i, x in enumerate(arr):      # cần cả hai  ← dùng cái này
```

`enumerate` là bản dịch của `forEach((x, i) => ...)`, chỉ đảo thứ tự: **chỉ số
trước, giá trị sau**.

**`range(n)`** đếm từ 0 đến n − 1 (không bao gồm n) — cùng quy ước "cuối là
mở" như lát cắt `[a:b]`. Nhớ một lần là khỏi lăn tăn mãi.

**Tích luỹ:** giữ một biến ngoài vòng lặp và cộng dồn. Nghe hiển nhiên, nhưng
cái sai hay gặp là tính lại từ đầu mỗi vòng (`sum(nums[:i])`) — đúng kết quả
mà biến O(n) thành O(n²). Track Thuật toán sẽ có test đánh trượt kiểu này.

**`set`** là `Set` của JS, viết bằng `{1, 2, 3}`, và có phép toán tập hợp:

```python
set(a) & set(b)    # giao — phần tử có ở cả hai
set(a) | set(b)    # hợp
set(a) - set(b)    # hiệu
x in tap_hop       # kiểm tra thuộc: O(1), trong khi x in danh_sach là O(n)
```

Vế cuối quan trọng: đổi list sang set để kiểm tra thành viên là mẹo tăng tốc
bạn sẽ dùng thật ở ex08 và ex10. Đổi lại, **set không có thứ tự** — muốn kết
quả xác định thì `sorted(...)` trước khi trả về.

## 2. None, ngoại lệ, kiểu (bài p05)

### Bẫy lớn nhất khi từ JS sang: truthiness

Cách viết quen tay `d[k] || mac_dinh` **sai** khi giá trị hợp lệ là `0`, `""`,
`[]` hay `None` — chúng đều falsy nên bị thay bằng mặc định dù khoá có thật.
Trong RAG chuyện này rất thật: điểm tương đồng `0.0` là điểm hợp lệ, không
phải "không có điểm".

```python
if khoa in d:        # hỏi ĐÚNG câu: có khoá hay không
    return d[khoa]
return mac_dinh
```

Và luôn so sánh `None` bằng **`is None`**, không phải `== None`:

```python
if x is None:        # đúng
if not x:            # SAI nếu 0 hay "" là giá trị hợp lệ
```

Python chỉ có `None` — không có cặp `null` / `undefined` gây rối như JS.

### Ngoại lệ

`raise` = `throw`, `try/except` = `try/catch`, và **bắt theo loại lỗi**:

```python
try:
    return a / b
except ZeroDivisionError:
    return None
```

Đừng viết `except:` trần (bắt tất cả, nuốt luôn cả lỗi lập trình của bạn).
Bắt đúng loại lỗi mình lường trước — `ZeroDivisionError`, `KeyError`,
`ValueError`. Bài tập trong repo này dùng `raise NotImplementedError` làm dấu
"chưa làm", và hệ thống chấm bài nhận ra nó để hiện `[TODO]` thay vì `[SAI!]`.

### Kiểu

`isinstance(x, (int, float))` hỏi "x có phải số không". Một quái chiêu của
Python: **`True` và `False` LÀ số nguyên** (`True == 1` cho kết quả đúng, và
`isinstance(True, int)` cũng đúng). Cần loại bool ra thì phải kiểm tra
`isinstance(x, bool)` trước.

## 3. Class (bài p06)

```js
class Kho {                       // JS
  constructor() { this.items = []; }
  them(x) { this.items.push(x); }
}
```
```python
class Kho:                        # Python
    def __init__(self):
        self.items = []

    def them(self, x):
        self.items.append(x)
```

Ba điều cần nhớ:

- `__init__` là constructor.
- **`self` là `this`, nhưng phải tự viết ra** làm tham số đầu của mọi method.
  Quên `self` là lỗi ngay khi gọi. Bù lại, `self` không bao giờ "mất ngữ cảnh"
  như `this` của JS — không cần `.bind()`.
- Thuộc tính khai báo bằng cách gán `self.x = ...` trong `__init__`, không có
  phần khai báo field riêng.

**Method có tên `__...__`** (đọc là "dunder") móc vào cú pháp sẵn có của
Python: cài `__len__` thì `len(đối_tượng)` chạy được, `__eq__` cho `==`,
`__repr__` cho những gì hiện ra khi in. Đây là "toán tử nạp chồng" mà JS
không có.

**Một bẫy chỉ Python mới có:** chỉ số âm là hợp lệ. `self.items[-1]` là phần
tử CUỐI, không phải lỗi. Nên hàm tra cứu theo id phải chặn cả hai đầu:

```python
if 0 <= ghi_chu_id < len(self.ghi_chu):     # chuỗi so sánh — viết được cả cụm!
```

(Cách viết `a <= x < b` này JS không có, và nó chính là điều bạn muốn.)

## Sau module này

Bạn đã đủ Python để vào **ex01**. Những gì gặp thêm ở track LLM & RAG chỉ là
thư viện chuẩn — `math.log`, `re.findall`, `json.loads`, `collections.Counter`
— và bài nào dùng thì `LESSON.md` của module đó giải thích ngay tại chỗ.

## Xem thêm

- Python Tutor (pythontutor.com) — xem `self` và tham chiếu hoạt động từng bước
- Tài liệu chính thức: Errors and Exceptions; Classes
- "Python for JavaScript Developers" — bài viết đối chiếu, tìm là ra nhiều bản
