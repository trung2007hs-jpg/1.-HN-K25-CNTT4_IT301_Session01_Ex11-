# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP — GIẢM GIÁ HÀNG LOẠT

## 1. Dữ liệu đầu vào và quy tắc chung

Trong bài này, `price` là giá của một sản phẩm, được lưu bằng số nguyên không âm (`int`) và tính theo đồng. `prices` là danh sách các giá (`list[int]`); vị trí của mỗi giá tương ứng với một sản phẩm. `percent` là phần trăm giảm, phải nằm trong khoảng từ `1` đến `90`.

Giá sau giảm được làm tròn xuống bội số gần nhất của `1.000đ`, nhưng không bao giờ thấp hơn `1.000đ`. Nếu phần trăm giảm không hợp lệ, kể cả khi danh sách rỗng, hàm phải báo:

```text
ValueError: Phần trăm giảm phải từ 1 đến 90.
```

Ba hàm xử lý danh sách đều dùng `discounted_price` để tính giá, tránh phải viết quy tắc giảm giá ở nhiều nơi. Các hàm cũng kiểm tra phần trăm trước khi bắt đầu xử lý danh sách.

## 2. Phân tích từng hàm

### 2.1. `discounted_price(price, percent)`

- **Đầu vào:** `price: int` là giá gốc; `percent: int` là phần trăm giảm.
- **Kết quả bình thường:** Trả về một số nguyên là giá sau giảm, đã làm tròn xuống nghìn đồng và áp dụng giá sàn `1.000đ`. Chẳng hạn, `discounted_price(259000, 15)` trả về `220000`.
- **Phần trăm không hợp lệ:** Với `0`, `91`, `95`, `-5` hoặc bất kỳ giá trị nào ngoài khoảng `[1, 90]`, hàm ném `ValueError` với thông báo nêu trên.
- **Làm tròn xuống:** `99000` giảm `15%` còn `84150`; kết quả phải là `84000`, không phải kết quả làm tròn gần nhất.
- **Giá sàn:** `1500` giảm `15%` còn `1275`, làm tròn xuống thành `1000`. Nếu kết quả làm tròn thấp hơn `1000` — ví dụ `1000` giảm `90%` — giá cuối cùng vẫn là `1000`.
- Các trường hợp về list và giá trị trả về `None` không áp dụng cho hàm này vì nó chỉ nhận một mức giá.

### 2.2. `apply_discount_in_place(prices, percent)`

- **Đầu vào:** `prices: list[int]` là bảng giá cần cập nhật; `percent: int` là phần trăm giảm.
- **Kết quả bình thường:** Thay từng giá trong chính list `prices` bằng giá sau giảm, giữ nguyên thứ tự, rồi trả về `None`. Hàm không sắp xếp và không tạo list khác.
- **Phần trăm không hợp lệ:** Hàm báo `ValueError` trước khi sửa giá nào, nên bảng giá vẫn nguyên vẹn.
- **Làm tròn và giá sàn:** Mỗi giá được tính qua `discounted_price`, nên dùng đúng cùng một quy tắc.
- **Giá trị trả về:** Hàm trả về `None`, tương tự `list.sort()`. Vì vậy, không viết `prices = apply_discount_in_place(prices, 15)`; cách gán này sẽ khiến biến `prices` nhận giá trị `None`.
- **List rỗng:** `apply_discount_in_place([], 15)` không sửa gì và trả về `None`. Nếu phần trăm sai, hàm vẫn báo lỗi trước khi đi vào vòng lặp.

### 2.3. `discounted_copy(prices, percent)`

- **Đầu vào:** `prices: list[int]` là bảng giá gốc; `percent: int` là phần trăm giảm.
- **Kết quả bình thường:** Trả về một list mới chứa giá sau giảm theo đúng thứ tự ban đầu. List `prices` không thay đổi.
- **Phần trăm không hợp lệ:** Hàm báo `ValueError` và không trả về list kết quả.
- **Làm tròn và giá sàn:** Từng giá được tính qua `discounted_price`.
- **Giữ nguyên list gốc:** Kết quả phải là một list riêng. Nếu viết `result = prices`, cả `result` và `prices` chỉ là hai tên cùng trỏ tới một list; sửa `result` khi đó cũng sẽ làm đổi bảng giá gốc.
- **List rỗng:** Với `prices = []` và phần trăm hợp lệ, hàm trả về list rỗng mới `[]`. Nếu phần trăm sai, hàm vẫn báo lỗi.

### 2.4. `total_after_discount(prices, percent)`

- **Đầu vào:** `prices: list[int]` là bảng giá; `percent: int` là phần trăm giảm.
- **Kết quả bình thường:** Trả về một số nguyên là tổng giá sau giảm của tất cả sản phẩm. Hàm cộng dồn vào một biến, không tạo list trung gian và không sửa bảng giá gốc.
- **Phần trăm không hợp lệ:** Hàm báo `ValueError` trước khi tính tổng.
- **Làm tròn và giá sàn:** Từng giá được tính qua `discounted_price` trước khi cộng vào tổng.
- **List rỗng:** Trả về `0`; list đầu vào vẫn không đổi.

## 3. Cách tính giá sau giảm

### 3.1. Làm tròn xuống bằng phép tính số nguyên

Giá sau giảm, trước khi làm tròn, được tính theo công thức:

```text
price * (100 - percent) / 100
```

Vì giá không âm, có thể dùng phép chia nguyên `//` để làm tròn xuống mà không cần số thực:

```python
discounted = price * (100 - percent) // 100
rounded_down = discounted // 1000 * 1000
final_price = max(1000, rounded_down)
```

Phép chia thứ hai lấy số nghìn nguyên thấp nhất, rồi nhân lại với `1000`. Cuối cùng, `max` bảo đảm giá không thấp hơn `1.000đ`.

### 3.2. Ví dụ với mức giảm 15%

| Giá gốc | Giá sau giảm trước khi làm tròn | Làm tròn xuống nghìn | Giá cuối cùng |
|---:|---:|---:|---:|
| 259.000đ | `259000 * 85 // 100 = 220150` | `220150 // 1000 * 1000` | `220000` |
| 99.000đ | `99000 * 85 // 100 = 84150` | `84150 // 1000 * 1000` | `84000` |
| 1.500đ | `1500 * 85 // 100 = 1275` | `1275 // 1000 * 1000` | `1000` |

Giá sàn được áp dụng sau khi làm tròn. Ví dụ, `1000` giảm `90%` còn `100` đồng; làm tròn xuống sẽ thành `0`, nên giá cuối cùng được nâng lên `1000`.

## 4. Các list trong bộ nhớ

Trong sơ đồ, `catalog_prices` là biến của bên gọi. Tham số `prices` trong hàm cùng trỏ tới list đó; hai tên không có nghĩa là có hai list.

### 4.1. Áp dụng giảm giá tại chỗ

```text
Trước khi gọi:
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]
prices (tham số) ┘

Sau khi gọi:
catalog_prices ──┐
                 ├──> List A: [220000, 84000, 1266000, 1000]
prices (tham số) ┘
```

Chỉ có **1 list**. Hàm sửa các phần tử trong list A và trả về `None`.

### 4.2. Tạo bản xem trước

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]  (giữ nguyên)
prices (tham số) ┘

preview_prices ─────> List B: [220000, 84000, 1266000, 1000]
```

Có **2 list**: list A là giá gốc, list B là kết quả giảm giá. Hai list độc lập và các sản phẩm vẫn giữ nguyên thứ tự.

### 4.3. Tính tổng sau giảm

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]  (giữ nguyên)
prices (tham số) ┘

total = 1571000
```

Chỉ có **1 list**. `total` là một số nguyên, không phải list; hàm không tạo list kết quả hay list trung gian.

## 5. Kiểm tra phần trăm và độ phức tạp

Khi `discounted_copy` xử lý 200.000 sản phẩm, nó gọi `discounted_price` 200.000 lần. Vì `discounted_price` kiểm tra `percent` ở đầu hàm, phép kiểm tra này cũng chạy 200.000 lần. Nếu `discounted_copy` tự kiểm tra phần trăm trước khi duyệt, sẽ có thêm một lần kiểm tra ở hàm ngoài.

Mỗi lần kiểm tra chỉ tốn thời gian hằng số `O(1)`. Do đó, dù kiểm tra một lần hay 200.000 lần, tổng độ phức tạp của `discounted_copy` vẫn là `O(n)`.

`apply_discount_in_place` cần kiểm tra phần trăm trước vòng lặp. Nếu phần trăm sai, hàm dừng trước khi sửa phần tử nào, vì thế list không thể bị giảm giá dở dang do lỗi này. `discounted_price` vẫn có thể tự kiểm tra phần trăm để bảo đảm an toàn khi được gọi riêng.

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---:|---:|---|
| `discounted_price` | `O(1)` | `O(1)` | Chỉ tính một giá bằng các phép toán số nguyên. |
| `apply_discount_in_place` | `O(n)` | `O(1)` | Duyệt list và ghi đè từng phần tử. |
| `discounted_copy` | `O(n)` | `O(n)` | Cần list kết quả mới gồm `n` giá, đồng thời giữ list gốc. |
| `total_after_discount` | `O(n)` | `O(1)` | Duyệt list và cộng dồn vào một biến tổng. |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm một list chứa 200.000 giá. Màn hình **Áp dụng** không nên gọi hàm này rồi thay list cũ bằng list mới: cách đó tốn thêm `O(n)` bộ nhớ, đồng thời các biến khác đang trỏ tới list cũ sẽ không thấy giá mới. Sửa trực tiếp từng phần tử vừa tiết kiệm bộ nhớ, vừa giữ nguyên list mà các phần khác của chương trình đang sử dụng.

## 6. Kết quả chạy thử mong đợi

Với bảng giá `[259000, 99000, 1490000, 1500]` và mức giảm `15%`, chạy `python giam_gia.py` sẽ in:

```text
Giá 259.000đ giảm 15%: 220000
Xem trước: [220000, 84000, 1266000, 1000] | giá gốc: [259000, 99000, 1490000, 1500]
Tổng nếu mua mỗi món một cái: 1571000
Áp dụng tại chỗ trả về: None
Giá sau khi áp dụng: [220000, 84000, 1266000, 1000]
Gian hàng trống: [] 0
Giảm 95%: Phần trăm giảm phải từ 1 đến 90.
```

Bản xem trước giữ nguyên bảng giá gốc; thao tác áp dụng cập nhật chính list ban đầu; còn hàm tính tổng không tạo list trung gian.
