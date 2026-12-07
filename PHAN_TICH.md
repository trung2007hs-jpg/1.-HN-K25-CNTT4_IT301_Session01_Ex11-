# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price: int`, `percent: int` | Giá sau giảm kiểu `int`, làm tròn xuống nghìn đồng và không thấp hơn `1.000đ`. | Nếu `percent` ngoài `[1, 90]`, báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`. |
| `apply_discount_in_place(prices, percent)` | `prices: list[int]`, `percent: int` | Sửa từng phần tử trên chính list `prices`, giữ thứ tự; trả về `None`. | Phần trăm sai thì báo cùng `ValueError` trước khi sửa list. List rỗng vẫn chạy bình thường và trả về `None`. Không gán kết quả hàm lại cho `prices`, vì biến sẽ nhận `None`. |
| `discounted_copy(prices, percent)` | `prices: list[int]`, `percent: int` | Trả về list mới chứa giá đã giảm theo thứ tự cũ; list gốc không đổi. | Phần trăm sai thì báo cùng `ValueError`. Với list rỗng, trả về list rỗng mới `[]`. |
| `total_after_discount(prices, percent)` | `prices: list[int]`, `percent: int` | Tổng giá sau giảm, kiểu `int`; không sửa list gốc. | Phần trăm sai thì báo cùng `ValueError`. Với list rỗng, trả về `0`. |

## 2. Công thức làm tròn xuống đến nghìn đồng

```python
discounted = price * (100 - percent) // 100
rounded_down = discounted // 1000 * 1000
final_price = max(1000, rounded_down)
```

`// 1000 * 1000` bỏ phần dư dưới một nghìn đồng, kể cả khi phần dư lớn hơn `500đ`. `max` đảm bảo giá cuối cùng không thấp hơn `1.000đ`.

| Giá gốc | Giảm 15% trước khi làm tròn | Sau làm tròn |
|---:|---:|---:|
| 259.000 | `259000 * 85 // 100 = 220150` | `220000` |
| 99.000 | `99000 * 85 // 100 = 84150` | `84000` |
| 1.500 | `1500 * 85 // 100 = 1275` | `1000` |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

### `apply_discount_in_place(prices, percent)`

```text
catalog_prices ──┐
                 ├──> List A: [220000, 84000, 1266000, 1000]
prices (tham số) ┘
```

Chỉ có **1 list**. Hàm cập nhật trực tiếp List A và trả về `None`.

### `discounted_copy(prices, percent)`

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]  (giá gốc)
prices (tham số) ┘

preview_prices ─────> List B: [220000, 84000, 1266000, 1000]
```

Có **2 list**: List A giữ nguyên giá gốc; List B là bản xem trước.

### `total_after_discount(prices, percent)`

```text
catalog_prices ──┐
                 ├──> List A: [259000, 99000, 1490000, 1500]
prices (tham số) ┘

total = 1571000
```

Chỉ có **1 list**. `total` là số nguyên, không phải list; hàm không tạo list trung gian.

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `discounted_price` | `O(1)` | `O(1)` |
| `apply_discount_in_place` | `O(n)` | `O(1)` |
| `discounted_copy` | `O(n)` | `O(n)` |
| `total_after_discount` | `O(n)` | `O(1)` |

Màn hình **Áp dụng** không dùng `discounted_copy` rồi gán đè vì cách đó tạo thêm một list gồm `n` giá, tốn `O(n)` bộ nhớ. Sửa trực tiếp list có sẵn chỉ cần `O(1)` bộ nhớ phụ và giữ nguyên list mà các biến khác có thể đang tham chiếu tới.

## 5. Số lần kiểm tra `percent`; list có bị giảm giá dở dang không

`discounted_copy` kiểm tra `percent` một lần ở đầu hàm, sau đó gọi `discounted_price` một lần cho mỗi sản phẩm. Với 200.000 sản phẩm, phần kiểm tra bên trong `discounted_price` chạy **200.000 lần**; tính cả lần kiểm tra ở hàm ngoài là **200.001 lần**. Việc kiểm tra thêm không làm đổi độ phức tạp: hàm vẫn chạy `O(n)`.

`apply_discount_in_place` cũng kiểm tra phần trăm trước khi bắt đầu vòng lặp. Nếu `percent` sai, hàm báo lỗi ngay trước khi sửa phần tử nào, nên list không bị giảm giá dở dang.
