# PHÂN TÍCH VÀ THIẾT KẾ
## Bài tập: Sổ đơn The Coffee House

# 1. Phân tích Input/Output của từng chức năng

## 1.1. Chức năng 1 – Thêm đơn hàng

**Input:**
- `orders`: Danh sách các đơn hàng hiện có.
- `drink_text`: Số thứ tự món được người dùng nhập từ 1 đến 5.
- `cups_text`: Số ly người dùng muốn đặt, từ 1 đến 20.

**Output:**
- Nếu dữ liệu hợp lệ: Tạo đơn hàng mới, thêm vào cuối danh sách `orders` và trả về đơn hàng vừa tạo.
- Nếu dữ liệu không hợp lệ: Phát sinh `ValueError` với thông báo tương ứng.

**Trường hợp bình thường:**

Người dùng nhập món số 2 và số lượng 3 ly.

Kết quả:
`["TCH0007", "Trà đào cam sả", 3]`

**Các trường hợp bẫy:**

| Trường hợp | Input | Kết quả |
|---|---|---|
| Món không phải số | `abc` | Báo lỗi món |
| Món nhỏ hơn 1 | `0` | Báo lỗi món |
| Món lớn hơn 5 | `6` | Báo lỗi món |
| Số ly không phải số | `abc` | Báo lỗi số ly |
| Số ly là số thập phân | `2.5` | Báo lỗi số ly |
| Số ly nhỏ hơn 1 | `0` | Báo lỗi số ly |
| Số ly lớn hơn 20 | `21` | Báo lỗi số ly |

**Lưu ý:** Khi dữ liệu không hợp lệ, danh sách `orders` phải được giữ nguyên, không thêm đơn hàng mới.

**Luồng xử lý:**
1. Hiển thị danh sách đồ uống.
2. Nhận số thứ tự món và số ly.
3. Kiểm tra món có phải số từ 1 đến 5 hay không.
4. Kiểm tra số ly có phải số nguyên từ 1 đến 20 hay không.
5. Nếu hợp lệ, tạo mã đơn mới.
6. Tạo đơn hàng theo cấu trúc `[mã đơn, tên món, số ly]`.
7. Thêm đơn vào cuối danh sách và trả về đơn hàng.

## 1.2. Chức năng 2 – Báo cáo cuối ca

**Input:**
- `orders`: Danh sách đơn hàng.
- `top = 3`: Số lượng mã đơn gần nhất cần lấy.

**Output:**
- Tổng số ly đã bán.
- Số loại đồ uống khác nhau.
- Tên món bán chạy nhất.
- Số ly của món bán chạy nhất.
- Danh sách 3 mã đơn gần nhất, đơn mới nhất đứng trước.

**Trường hợp bình thường:**

Với danh sách đơn:

| Mã đơn | Tên món | Số ly |
|---|---|---:|
| TCH0001 | Cà phê sữa đá | 2 |
| TCH0002 | Trà đào cam sả | 3 |
| TCH0003 | Cà phê sữa đá | 4 |
| TCH0004 | Bạc xỉu | 2 |
| TCH0005 | Trà đào cam sả | 1 |

Kết quả:

- Tổng: 12 ly, 3 món.
- Bán chạy nhất: Cà phê sữa đá (6 ly).
- 3 đơn gần nhất: TCH0005, TCH0004, TCH0003.

**Các trường hợp bẫy:**

| Trường hợp | Kết quả |
|---|---|
| Sổ đơn rỗng | Tổng 0 ly, 0 món, món bán chạy nhất là `None`, danh sách gần nhất rỗng |
| Có nhiều đơn cùng một món | Chỉ tính một loại món, cộng tổng số ly |
| Hai món có số ly bằng nhau | Chọn món xuất hiện trước trong sổ |
| Số đơn ít hơn 3 | Lấy tất cả đơn hiện có |
| `top = 0` | Danh sách mã đơn gần nhất rỗng |

**Luồng xử lý:**
1. Gọi `report_fast(orders, 3)`.
2. Nhận 5 kết quả thống kê.
3. In tổng số ly và số món.
4. In món bán chạy nhất và số ly tương ứng.
5. In 3 mã đơn gần nhất.

## 1.3. Chức năng 3 – Tìm kiếm đơn hàng

**Input:**
- `orders`: Danh sách đơn hàng.
- `code`: Mã đơn người dùng cần tìm.

**Output:**
- Nếu tìm thấy: Trả về đơn hàng tương ứng.
- Nếu không tìm thấy: Trả về `None`.

**Trường hợp bình thường:**

Người dùng nhập `TCH0001`.

Kết quả: `["TCH0001", "Cà phê sữa đá", 2]`.

**Các trường hợp bẫy:**

| Trường hợp | Input | Kết quả |
|---|---|---|
| Mã đúng | `TCH0001` | Trả về đơn hàng |
| Chữ thường | `tch0001` | Vẫn tìm thấy |
| Chữ hoa và thường kết hợp | `Tch0001` | Vẫn tìm thấy |
| Mã không tồn tại | `TCH9999` | Trả về `None` |
| Sổ đơn rỗng | Bất kỳ mã nào | Trả về `None` |

**Luồng xử lý:**
1. Nhận mã đơn từ người dùng.
2. Duyệt từng đơn trong danh sách.
3. Chuyển mã đơn và mã cần tìm về chữ thường.
4. So sánh hai mã.
5. Nếu trùng, trả về đơn hàng.
6. Nếu duyệt hết mà không tìm thấy, trả về `None`.

## 1.4. Chức năng 4 – Benchmark

**Input:**
- `sizes`: Danh sách kích thước dữ liệu cần kiểm tra, gồm 5.000, 10.000 và 20.000 đơn.
- `number`: Số lần thực hiện đo thời gian, mặc định là 1.

**Output:**
Danh sách các bộ dữ liệu gồm:
- Số lượng đơn hàng.
- Thời gian chạy `report_slow()` tính bằng mili giây.
- Thời gian chạy `report_fast()` tính bằng mili giây.

**Trường hợp bình thường:**
Chương trình tạo dữ liệu thử nghiệm, đo thời gian của hai phiên bản và in bảng so sánh.

**Các trường hợp bẫy:**
- Dữ liệu có kích thước khác nhau.
- Thời gian chạy của bản mới rất nhỏ, cần tránh chia cho 0 khi tính số lần nhanh hơn.
- Kết quả đo có thể thay đổi tùy cấu hình máy và tình trạng hệ thống.

**Luồng xử lý:**
1. Duyệt từng giá trị `n` trong `sizes`.
2. Tạo dữ liệu bằng `make_big_orders(n)`.
3. Đo thời gian chạy của `report_slow()`.
4. Đo thời gian chạy của `report_fast()`.
5. Đổi thời gian từ giây sang mili giây.
6. Lưu kết quả vào danh sách.
7. Trả về danh sách kết quả để hiển thị.

## 1.5. Chức năng 5 – Thoát chương trình

**Input:** Người dùng chọn số 5.

**Output:** In thông báo `Đã chốt ca. Hẹn gặp lại!` và kết thúc chương trình.

**Trường hợp bẫy:** Nếu người dùng nhập lựa chọn không nằm trong khoảng 1 đến 5, chương trình thông báo lựa chọn không hợp lệ và tiếp tục hiển thị menu.

**Luồng xử lý:**
1. Nhận lựa chọn.
2. Nếu lựa chọn bằng 5, in thông báo.
3. Kết thúc vòng lặp và thoát chương trình.

---

# 2. Phân tích thuật toán report_slow()

Hàm `report_slow(orders, top)` là phiên bản cũ dùng để thống kê báo cáo cuối ca.

Trong đó:
- `n`: Tổng số đơn hàng.
- `d`: Số loại đồ uống khác nhau trong danh sách.

## 2.1. Phân tích các đoạn code

### Đoạn 1: Tạo danh sách món khác nhau

```python
drinks = []

for order in orders:
    if order[1] not in drinks:
        drinks = drinks + [order[1]]
```

**Công việc:** Duyệt danh sách đơn hàng, kiểm tra tên món đã xuất hiện chưa. Nếu chưa thì thêm vào danh sách `drinks`.

**Thao tác list:**
- `order[1]`: Truy cập tên món, O(1).
- `in`: Tìm kiếm trong list, tối đa O(d).
- `drinks + [order[1]]`: Tạo list mới và sao chép các phần tử cũ, O(d).

**Số bước:** Tối đa O(n × d).

### Đoạn 2: Tìm món bán chạy nhất

```python
best, best_cups = None, 0

for drink in drinks:
    cups = 0

    for order in orders:
        if order[1] == drink:
            cups += order[2]

    if cups > best_cups:
        best, best_cups = drink, cups
```

**Công việc:** Với mỗi loại đồ uống, duyệt toàn bộ đơn hàng để tính tổng số ly. Sau đó so sánh để tìm món có tổng số ly lớn nhất.

**Thao tác list:**
- Duyệt danh sách `drinks`: O(d).
- Duyệt danh sách `orders` cho mỗi món: O(n).
- Truy cập phần tử và cộng số ly: O(1).

**Số bước:** O(n × d).

Nếu hai món có số ly bằng nhau, điều kiện `cups > best_cups` giúp giữ lại món xuất hiện trước trong danh sách `drinks`.

### Đoạn 3: Tính tổng số ly

```python
total = 0

for order in orders:
    total += order[2]
```

**Công việc:** Duyệt tất cả đơn hàng và cộng số ly.

**Thao tác list:**
- Duyệt `orders`: O(n).
- Truy cập `order[2]`: O(1).

**Số bước:** O(n).

### Đoạn 4: Lấy các đơn gần nhất

```python
recent = []

for order in orders:
    recent.insert(0, order[0])

while len(recent) > top:
    recent.pop()
```

**Công việc:** Lấy mã đơn và chèn vào đầu danh sách để đơn mới nhất nằm trước.

**Thao tác list:**
- `insert(0, ...)`: O(n) trong trường hợp danh sách có n phần tử vì phải dịch chuyển các phần tử cũ.
- Thực hiện thao tác này n lần: O(n²).
- `pop()` ở cuối list: O(1) mỗi lần.
- Vòng `while` loại bỏ các phần tử thừa: tối đa O(n).

**Số bước:** O(n²).

Đây là đoạn gây chậm nhất khi số lượng đơn hàng tăng lớn vì liên tục chèn phần tử vào đầu list.

## 2.2. Bảng tổng hợp độ phức tạp report_slow

| Đoạn xử lý | Công việc | Thao tác list | Độ phức tạp |
|---|---|---|---|
| Tạo danh sách món | Tìm và thêm món khác nhau | `in`, nối list bằng `+` | O(n × d) |
| Tìm món bán chạy | Tính tổng từng món | Vòng lặp lồng nhau | O(n × d) |
| Tính tổng số ly | Cộng số ly | Duyệt list | O(n) |
| Lấy đơn gần nhất | Chèn mã vào đầu list | `insert(0)`, `pop()` | O(n²) |

**Tổng độ phức tạp:**

O(n × d + n²).

Vì d không lớn hơn n, độ phức tạp tổng quát trong trường hợp xấu nhất là:

**O(n²).**

Đoạn `recent.insert(0, order[0])` là nguyên nhân chính làm phiên bản cũ chậm khi số lượng đơn hàng tăng lên, do mỗi lần chèn vào đầu list đều phải dịch chuyển các phần tử phía sau.

---

# 3. Thiết kế report_fast()

## 3.1. Ý tưởng tối ưu

Phiên bản `report_fast()` được thiết kế để giữ nguyên kết quả của `report_slow()` nhưng giảm số lần duyệt danh sách và tránh các thao tác list tốn thời gian.

Các hướng tối ưu:

1. Tính tổng số ly ngay trong một lần duyệt danh sách.
2. Dùng hai list song song để lưu tên món và tổng số ly tương ứng.
3. Khi gặp món đã có, cập nhật số ly tại vị trí tương ứng thay vì duyệt lại toàn bộ đơn hàng.
4. Khi tìm món bán chạy, duyệt danh sách tổng số ly đã thống kê.
5. Lấy đơn gần nhất bằng cách duyệt chỉ số từ cuối về đầu, tránh `insert(0)`.

## 3.2. Bảng thay thế thuật toán

| Phiên bản cũ | Phiên bản mới | Mục đích |
|---|---|---|
| Duyệt lại orders cho từng món | Thống kê tổng số ly ngay khi duyệt đơn | Hạn chế duyệt lại dữ liệu |
| `drinks = drinks + [drink]` | `drinks.append(drink)` | Tránh tạo list mới |
| Tính tổng riêng một vòng lặp | Cộng tổng ngay trong vòng lặp thống kê | Giảm số lần duyệt |
| `insert(0, ...)` | Duyệt chỉ số từ cuối về đầu và `append()` | Tránh dịch chuyển phần tử |
| `pop()` để loại bỏ phần tử thừa | Chỉ lấy đúng số lượng đơn cần thiết | Không cần xóa phần tử |

## 3.3. Code report_fast

```python
def report_fast(orders, top):
    total = 0
    drinks = []
    drink_cups = []

    best = None
    best_cups = 0

    # Thống kê tổng số ly của từng món
    for order in orders:
        total += order[2]

        drink = order[1]

        if drink in drinks:
            index = drinks.index(drink)
            drink_cups[index] += order[2]
        else:
            drinks.append(drink)
            drink_cups.append(order[2])

    # Tìm món bán chạy nhất
    for i in range(len(drinks)):
        if drink_cups[i] > best_cups:
            best = drinks[i]
            best_cups = drink_cups[i]

    # Lấy các đơn gần nhất
    recent = []

    for i in range(len(orders) - 1, max(len(orders) - top - 1, -1), -1):
        recent.append(orders[i][0])

    return total, len(drinks), best, best_cups, recent
```

## 3.4. Phân tích độ phức tạp report_fast

Với:
- n là số lượng đơn hàng.
- d là số loại đồ uống khác nhau.
- top là số lượng mã đơn gần nhất cần lấy.

| Đoạn xử lý | Công việc | Độ phức tạp |
|---|---|---|
| Thống kê món | Duyệt đơn, tìm món trong list và cập nhật số ly | O(n × d) |
| Tìm món bán chạy | Duyệt danh sách món đã thống kê | O(d) |
| Lấy đơn gần nhất | Duyệt tối đa top đơn từ cuối về đầu | O(min(n, top)) |

**Tổng độ phức tạp:**

O(n × d + d + min(n, top)).

Do bài toán có 5 loại đồ uống cố định nên d không vượt quá 5. Có thể xem d là hằng số.

Vì vậy, độ phức tạp thời gian của `report_fast()` trong phạm vi bài toán là:

**O(n + top).**

Độ phức tạp bộ nhớ phụ trợ là O(d + min(n, top)).

---

# 4. So sánh hai phiên bản

| Tiêu chí | report_slow | report_fast |
|---|---|---|
| Tính tổng số ly | O(n) | O(n) trong vòng lặp thống kê |
| Thống kê món | O(n × d) | O(n × d) |
| Tìm món bán chạy | O(n × d) | O(d) |
| Lấy đơn gần nhất | O(n²) | O(min(n, top)) |
| Tổng Big-O tổng quát | O(n²) | O(n × d + top) |
| Khi d tối đa bằng 5 | O(n²) | O(n + top) |

**Kết luận:**

`report_fast()` cải thiện hiệu năng chủ yếu bằng cách loại bỏ thao tác chèn liên tục vào đầu list và hạn chế việc duyệt lại danh sách đơn hàng. Với số loại đồ uống cố định, phiên bản mới có độ phức tạp tuyến tính theo số lượng đơn hàng, trong khi phiên bản cũ có độ phức tạp bậc hai do thao tác `insert(0)`.

---

# 5. Kết quả Benchmark

Chương trình sử dụng `timeit` để đo thời gian thực thi của hai phiên bản trên cùng một dữ liệu.

Các kích thước thử nghiệm:
- 5.000 đơn hàng.
- 10.000 đơn hàng.
- 20.000 đơn hàng.

Đơn vị đo: mili giây (ms).

| Số lượng đơn | report_slow (ms) | report_fast (ms) | Số lần nhanh hơn |
|---:|---:|---:|---:|
| 5.000 | ... | ... | ... |
| 10.000 | ... | ... | ... |
| 20.000 | ... | ... | ... |

Công thức tính số lần nhanh hơn:

Số lần nhanh hơn = Thời gian report_slow / Thời gian report_fast.

**Nhận xét kết quả:**

Sau khi chạy Benchmark trên máy tính, điền số liệu đo thực tế vào bảng trên.

Dựa vào kết quả, đánh giá sự thay đổi thời gian thực thi khi số lượng đơn hàng tăng từ 5.000 lên 20.000. So sánh thời gian của hai phiên bản để xác định mức độ cải thiện hiệu năng.

**Lưu ý:** Kết quả Benchmark phụ thuộc vào cấu hình máy tính và môi trường chạy chương trình. Cần sử dụng số liệu thực tế để đánh giá yêu cầu xử lý 200.000 đơn hàng trong vòng 2 giây.