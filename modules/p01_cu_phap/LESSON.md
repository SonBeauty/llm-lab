# Module p01 — Python cho người đã biết JavaScript

Bạn đã biết biến, hàm, mảng, object, vòng lặp. Không cần học lại những thứ đó
— chỉ cần đổi cú pháp. Module này là bản dịch: mỗi thứ bạn làm hằng ngày bằng
JS thì bên Python viết thế nào.

## Ba khác biệt phải nhớ trước khi gõ dòng đầu tiên

**1. Thụt lề THAY cho dấu ngoặc nhọn.** Không có `{}`, không có `;`. Khối lệnh
mở bằng dấu `:` rồi thụt vào 4 dấu cách. Thụt sai = lỗi cú pháp, không phải
chuyện thẩm mỹ.

```js
function chao(ten) {          // JS
  if (ten) {
    return `Chào ${ten}`;
  }
  return "Chào bạn";
}
```
```python
def chao(ten):                # Python
    if ten:
        return f"Chào {ten}"
    return "Chào bạn"
```

**2. Không khai báo `let` / `const`.** Gán thẳng: `x = 5`. Không có `const`
thật sự — quy ước là VIẾT_HOA cho hằng số, còn Python không cấm bạn gán lại.

**3. Không có `this` ẩn.** Trong method, `self` là tham số ĐẦU TIÊN bạn phải
tự viết ra (học ở p06).

## Bảng dịch nhanh

| JavaScript | Python |
|---|---|
| `` `Chào ${ten}` `` | `f"Chào {ten}"` |
| `arr.length` | `len(arr)` |
| `arr.push(x)` | `arr.append(x)` |
| `arr.map(f)` | `[f(x) for x in arr]` |
| `arr.filter(f)` | `[x for x in arr if f(x)]` |
| `arr.slice(0, n)` | `arr[:n]` |
| `arr.includes(x)` / `s.includes(x)` | `x in arr` / `x in s` |
| `Object.keys(o)` | `list(d)` hoặc `d.keys()` |
| `o[k] ?? mac_dinh` | `d.get(k, mac_dinh)` |
| `null` / `undefined` | `None` (chỉ một cái) |
| `true` / `false` | `True` / `False` (viết hoa!) |
| `===` | `==` (Python không có `==` lỏng lẻo) |
| `&&` `\|\|` `!` | `and` `or` `not` |
| `throw new Error(...)` | `raise ValueError(...)` |
| `// ghi chú` | `# ghi chú` |

## 1. Chuỗi và điều kiện (bài p01)

`f"..."` là template literal — đúng thứ bạn quen, chỉ đổi `${}` thành `{}` và
thêm chữ `f` trước dấu nháy.

Python **không có `switch`**. Chuỗi `if / elif / else` là cách duy nhất, và
`elif` ĐẦU TIÊN đúng sẽ thắng — nên khi so các mốc số, xếp từ cao xuống thấp:

```python
if diem >= 8:        # nếu đảo ngược thứ tự, điểm 9 sẽ rơi vào >= 5 trước
    return "gioi"
elif diem >= 6.5:
    return "kha"
```

Một chi tiết nhỏ nhưng hay cắn: `"a b  c".split()` (không tham số) **gộp mọi
khoảng trắng liên tiếp và bỏ chuỗi rỗng** — khác `.split(" ")` vốn cho ra
những chuỗi rỗng ở giữa. Trong JS `"a  b".split(" ")` cho `["a", "", "b"]`;
Python `"a  b".split()` cho `["a", "b"]`. Đếm từ thì luôn dùng bản không
tham số.

## 2. list và lát cắt (bài p02)

`list` chính là mảng của JS. Điều JS **không có** là **lát cắt (slice) bằng cú
pháp `[đầu:cuối]`**, và nó dùng ở khắp nơi trong các bài sau:

```python
items[1:]     # bỏ phần tử đầu
items[:3]     # 3 phần tử đầu
items[-2:]    # 2 phần tử cuối
items[:-1]    # bỏ phần tử cuối
```

**Bẫy `-0`:** `items[-n:]` lấy n phần tử cuối, nhưng `n = 0` thì `-0` vẫn là
`0`, nên `items[-0:]` trả về **cả danh sách** chứ không phải danh sách rỗng.
Luôn chặn `n <= 0` trước.

**Comprehension** là `map`/`filter` gộp làm một, và là cách viết Python tự
nhiên nhất:

```python
[x * x for x in nums]              # nums.map(x => x * x)
[x for x in nums if x % 2 == 0]    # nums.filter(x => x % 2 === 0)
```

Đọc từ giữa ra: `for x in nums` chạy trước, phần đầu là thứ được thu lại.

`zip(a, b)` ghép hai danh sách thành các cặp và **tự dừng ở cái ngắn hơn**.
Mẹo `zip(items, items[1:])` cho ra mọi cặp đứng cạnh nhau — chính là bước đầu
của thuật toán tokenizer BPE ở bài ex01.

## 3. dict và tuple (bài p03)

`dict` là object của JS, nhưng **khoá không tự biến thành chuỗi**: `d[1]` và
`d["1"]` là hai khoá khác nhau.

Cách đếm chuẩn mực trong Python:

```python
dem[x] = dem.get(x, 0) + 1     # thay cho dem[x] = (dem[x] || 0) + 1
```

`.get(khoa, mac_dinh)` không ném lỗi khi thiếu khoá — còn `d[khoa]` thì ném
`KeyError` (JS trả `undefined` im lặng, Python thì báo to).

**`tuple` là thứ JS không có**: một danh sách **không sửa được**, viết bằng
ngoặc tròn `("a", "b")`. Vì bất biến nên nó **dùng làm khoá của dict được**,
còn list thì không:

```python
dem[("a", "b")] = 2      # hợp lệ — đếm theo CẶP
dem[["a", "b"]] = 2      # TypeError: unhashable type: 'list'
```

Đây chính là cách bài ex01 đếm các cặp token. Trả về tuple cũng là cách Python
trả nhiều giá trị một lúc: `return ho, ten` rồi bên nhận viết `ho, ten = f(x)`
(giống destructuring của JS).

**Dict và list truyền vào hàm là THAM CHIẾU** — hệt JS. Sửa nó bên trong hàm
là sửa luôn biến của người gọi. Muốn an toàn thì tạo bản sao: `dict(a)`,
`list(a)`.

## Sắp xếp

`sorted(x)` trả về danh sách MỚI đã sắp; `x.sort()` sắp tại chỗ và trả `None`
(gán `y = x.sort()` là một lỗi kinh điển). Muốn sắp theo tiêu chí thì dùng
`key=`:

```python
sorted(dem.items(), key=lambda cap: (-cap[1], cap[0]))
```

`lambda` là arrow function một dòng. Trả về **tuple** trong `key` nghĩa là
"sắp theo tiêu chí 1, hoà thì theo tiêu chí 2" — và dấu `-` đảo chiều một
tiêu chí số. Mẫu `(-điểm, tên)` = *điểm giảm dần, hoà thì tên tăng dần*, bạn
sẽ gặp lại nó ở mọi bài xếp hạng kết quả tìm kiếm (ex05, ex08, ex10).

## Xem thêm

- "Learn Python in Y Minutes" — toàn bộ cú pháp trong một trang
- Python Tutor (pythontutor.com) — chạy từng dòng, xem biến thay đổi, cực hợp
  cho phần tham chiếu và lát cắt
- Tài liệu chính thức: Built-in Types → `list`, `dict`, `str`
