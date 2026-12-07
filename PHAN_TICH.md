# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP — GIẢM GIÁ HÀNG LOẠT

## 1. Dữ liệu đầu vào và quy tắc chung

- `price`: giá của một sản phẩm, là số nguyên không âm tính theo đồng.
- `prices`: list các giá (`list[int]`); thứ tự trong list tương ứng với thứ tự sản phẩm.
- `percent`: phần trăm giảm, hợp lệ khi nằm trong khoảng từ `1` đến `90`.

Hàm `validate_discount` kiểm tra phần trăm. Nếu giá trị nằm ngoài khoảng cho phép, hàm báo `ValueError` với thông báo:

```text
Phần trăm giảm phải từ 1 đến 90.
```

Giá sau giảm được làm tròn **xuống** đến bội số `1.000đ`, nhưng không được thấp hơn `1.000đ`. Cả ba hàm xử lý list đều gọi `discounted_price` để dùng chung một quy tắc tính giá.

## 2. Phân tích từng hàm

### 2.1. `discounted_price(price, percent)`

- **Đầu vào:** `price` là giá gốc; `percent` là phần trăm giảm.
- **Kết quả:** Trả về số nguyên là giá đã giảm và làm tròn xuống nghìn đồng, với giá sàn `1.000đ`.
- **Cách tính trong mã:** Kiểm tra phần trăm, tính giá sau giảm bằng `// 100`, bỏ phần lẻ dưới một nghìn bằng `// 1000 * 1000`, rồi dùng `max(1000, rounded_down)` để áp dụng giá sàn.
- **Phần trăm không hợp lệ:** Ném `ValueError` với đúng thông báo ở trên.
- **Ví dụ:** `discounted_price(259000, 15) == 220000`.
- **List rỗng và giá trị trả về `None`:** Không áp dụng vì hàm chỉ xử lý một giá.

### 2.2. `apply_discount_in_place(prices, percent)`

- **Đầu vào:** `prices` là list cần cập nhật; `percent` là phần trăm giảm.
- **Kết quả:** Thay từng giá trong chính list `prices`, giữ nguyên thứ tự và trả về `None`.
- **Bộ nhớ:** Không tạo list mới; vòng lặp ghi trực tiếp vào từng vị trí của list hiện có.
- **Phần trăm không hợp lệ:** Được kiểm tra trước vòng lặp. Nếu sai, hàm báo lỗi và list vẫn nguyên vẹn, không bị cập nhật dở dang.
- **List rỗng:** Với phần trăm hợp lệ, không có phần tử nào được sửa và hàm trả về `None`. Phần trăm vẫn được kiểm tra trước đó.
- **Lưu ý khi gọi:** Không viết `prices = apply_discount_in_place(prices, 15)`, vì hàm trả về `None` và phép gán sẽ làm mất tham chiếu tới list giá.

### 2.3. `discounted_copy(prices, percent)`

- **Đầu vào:** `prices` là list giá gốc; `percent` là phần trăm giảm.
- **Kết quả:** Trả về list mới có các giá sau giảm, theo đúng thứ tự ban đầu. List gốc không bị thay đổi.
- **Bộ nhớ:** List comprehension tạo list kết quả riêng để màn hình xem trước có thể giữ đồng thời giá cũ và giá mới.
- **Phần trăm không hợp lệ:** Hàm báo lỗi trước khi tạo list kết quả.
- **List rỗng:** Với phần trăm hợp lệ, trả về một list rỗng mới `[]`.

### 2.4. `total_after_discount(prices, percent)`

- **Đầu vào:** `prices` là list giá; `percent` là phần trăm giảm.
- **Kết quả:** Trả về tổng giá sau giảm dưới dạng số nguyên.
- **Bộ nhớ:** Duyệt list, tính từng giá rồi cộng trực tiếp vào biến `total`; không tạo list trung gian và không sửa list gốc.
- **Phần trăm không hợp lệ:** Hàm báo lỗi trước khi tính.
- **List rỗng:** Vòng lặp không chạy, nên trả về `0`.

## 3. Công thức làm tròn xuống bằng số nguyên

Giá sau giảm trước khi làm tròn được tính như sau:

```text
price * (100 - percent) / 100
```

Vì giá không âm, có thể thay phép chia thực bằng chia nguyên và làm tròn xuống đến nghìn đồng:

```python
discounted = price * (100 - percent) // 100
rounded_down = discounted // 1000 * 1000
final_price = max(1000, rounded_down)
```

Phép chia `// 100` lấy phần nguyên theo đơn vị đồng. Sau đó, `// 1000 * 1000` bỏ toàn bộ phần dư dưới một nghìn — dù phần dư là `100đ` hay `900đ`. Cuối cùng, `max` đảm bảo giá không thấp hơn `1.000đ`.

| Giá gốc | Tính giá sau giảm 15% | Làm tròn xuống | Giá cuối cùng |
|---:|---:|---:|---:|
| 259.000đ | `259000 * 85 // 100 = 220150` | `220150 // 1000 * 1000` | `220000` |
| 99.000đ | `99000 * 85 // 100 = 84150` | `84150 // 1000 * 1000` | `84000` |
| 1.500đ | `1500 * 85 // 100 = 1275` | `1275 // 1000 * 1000` | `1000` |

Một trường hợp kiểm tra thêm: `4375` giảm `20%` còn `3500`; làm tròn xuống phải là `3000`. Còn `1000` giảm `90%` chỉ còn `100` trước làm tròn, nên kết quả cuối cùng được nâng lên giá sàn `1000`.

## 4. Các list trong bộ nhớ

Trong các sơ đồ, `catalog_prices` là biến của bên gọi. Tham số `prices` trong hàm cùng trỏ tới list đó; hai tên không phải hai list riêng.

### 4.1. Sau `apply_discount_in_place`

```text
catalog_prices ──┐
                 ├──> List A: [220000, 84000, 1266000, 1000]
prices (tham số) ┘
```

Chỉ có **1 list**. List A được cập nhật trực tiếp; hàm trả về `None`.

### 4.2. Sau `discounted_copy`

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]  (giá gốc)
prices (tham số) ┘

preview_prices ─────> List B: [220000, 84000, 1266000, 1000]
```

Có **2 list**: List A giữ giá gốc, List B chứa giá sau giảm. Hai list độc lập và giữ nguyên thứ tự sản phẩm.

### 4.3. Sau `total_after_discount`

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]
prices (tham số) ┘

total = 1571000
```

Chỉ có **1 list**. `total` là số nguyên, không phải list; hàm không tạo list kết quả hay list trung gian.

## 5. Số lần kiểm tra và độ phức tạp

`discounted_price` gọi `validate_discount` một lần ở đầu hàm. Với `n` sản phẩm, `discounted_copy` kiểm tra phần trăm một lần ở đầu hàm, sau đó gọi `discounted_price` `n` lần. Tổng cộng có **n + 1 lần kiểm tra**: với 200.000 sản phẩm là 200.001 lần. Mỗi lần kiểm tra tốn `O(1)`, nên tổng độ phức tạp vẫn là `O(n)`.

`apply_discount_in_place` và `total_after_discount` cũng kiểm tra phần trăm một lần ở đầu, rồi gọi `discounted_price` cho từng sản phẩm. Nếu phần trăm sai, cả hai hàm đều dừng trước vòng lặp; riêng hàm áp dụng tại chỗ vì thế không để lại list bị giảm giá một nửa.

| Hàm | Thời gian | Bộ nhớ phụ | Lý do |
|---|---:|---:|---|
| `discounted_price` | `O(1)` | `O(1)` | Chỉ tính giá của một sản phẩm. |
| `apply_discount_in_place` | `O(n)` | `O(1)` | Duyệt và ghi đè trên list có sẵn. |
| `discounted_copy` | `O(n)` | `O(n)` | Tạo list kết quả mới gồm tối đa `n` giá. |
| `total_after_discount` | `O(n)` | `O(1)` | Duyệt list và cộng vào một biến tổng. |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm list chứa 200.000 phần tử. Màn hình **Xem trước** cần list đó để giữ cả giá cũ lẫn giá mới. Màn hình **Áp dụng** sửa trực tiếp list hiện có, tránh tốn thêm `O(n)` bộ nhớ và giữ cho các biến khác đang tham chiếu tới list ấy cũng thấy giá đã cập nhật.

## 6. Chạy thử

Phần ví dụ nằm ở cuối tệp và chạy ngay khi `giam_gia.py` được thực thi hoặc được import. Khi chạy `python giam_gia.py`, kết quả là:

```text
Giá 259.000đ giảm 15%: 220000
Xem trước: [220000, 84000, 1266000, 1000] | giá gốc: [259000, 99000, 1490000, 1500]
Tổng nếu mua mỗi món một cái: 1571000
Áp dụng tại chỗ trả về: None
Giá sau khi áp dụng: [220000, 84000, 1266000, 1000]
Gian hàng trống: [] 0
```

Đoạn chạy thử hiện không gọi hàm với mức giảm `95%`, nên không in dòng báo lỗi đó.
