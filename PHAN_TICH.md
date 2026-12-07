## 1. Phân tích Input / Output & Các Edge Cases (Bẫy dữ liệu)

### 1.1. Tổng quan 4 hàm trong `giam_gia.py`

1. `discounted_price(price: int, percent: int) -> int`
   - **Đầu vào:**
     - `price` (`int`): Giá niêm yết của một sản phẩm (đơn vị: đồng).
     - `percent` (`int`): Phần trăm giảm giá, yêu cầu nằm trong khoảng `[1, 90]`.
   - **Đầu ra (trường hợp thường):** `int` — Giá sau khi giảm `percent` %, làm tròn **xuống** đến bội số của `1.000` đồng, không thấp hơn giá sàn `1.000` đồng.
   - **Khi gặp lỗi / bẫy:**
     - Nếu `percent < 1` hoặc `percent > 90` (ví dụ: `-5`, `0`, `91`, `95` — **Bẫy 1**): ném ngoại lệ `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
     - Nếu tính ra giá trị nhỏ hơn `1000` (ví dụ: `1.500đ` giảm `15%` ra `1.275đ`, làm tròn xuống thành `1.000đ`; hoặc trường hợp làm tròn xuống ra `0đ` — **Bẫy 3**): trả về `1000` (giá sàn).

2. `apply_discount_in_place(prices: list[int], percent: int) -> None`
   - **Đầu vào:**
     - `prices` (`list[int]`): Danh sách giá gốc của gian hàng (được cập nhật trực tiếp tại chỗ).
     - `percent` (`int`): Phần trăm giảm giá (`1 <= percent <= 90`).
   - **Đầu ra (trường hợp thường):** `None` — Cập nhật từng phần tử `prices[i]` thành giá sau giảm ngay trên chính list `prices` truyền vào. Không tạo list mới.
   - **Khi gặp lỗi / bẫy:**
     - Nếu `percent` ngoài khoảng `[1, 90]` (**Bẫy 1**): ném `ValueError("Phần trăm giảm phải từ 1 đến 90.")`. Kiểm tra `percent` ngay đầu hàm trước vòng lặp để không sửa dở dang `prices`.
     - Nếu `prices` rỗng (`[]`) và `percent` hợp lệ (**Bẫy 5**): không có phần tử nào cần sửa, giữ nguyên `[]` và trả về `None`.
     - Lưu ý sử dụng (**Bẫy 5**): không viết `prices = apply_discount_in_place(prices, percent)` vì hàm trả về `None`, sẽ ghi đè biến `prices` thành `None` và làm mất bảng giá.

3. `discounted_copy(prices: list[int], percent: int) -> list[int]`
   - **Đầu vào:**
     - `prices` (`list[int]`): Danh sách giá gốc của gian hàng.
     - `percent` (`int`): Phần trăm giảm giá (`1 <= percent <= 90`).
   - **Đầu ra (trường hợp thường):** `list[int]` — Một **list mới** chứa giá sau giảm theo đúng thứ tự của `prices`; list `prices` ban đầu được giữ nguyên hoàn toàn.
   - **Khi gặp lỗi / bẫy:**
     - Nếu `percent` ngoài khoảng `[1, 90]` (**Bẫy 1**): ném `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
     - Tránh lỗi **Bẫy 4**: không gán `result = prices` rồi sửa trực tiếp trên `result`, vì làm vậy cả hai tên biến cùng trỏ tới một list và làm hỏng giá gốc.
     - Nếu `prices` rỗng (`[]`) và `percent` hợp lệ (**Bẫy 5**): trả về một list rỗng mới `[]`.

4. `total_after_discount(prices: list[int], percent: int) -> int`
   - **Đầu vào:**
     - `prices` (`list[int]`): Danh sách giá gốc của gian hàng.
     - `percent` (`int`): Phần trăm giảm giá (`1 <= percent <= 90`).
   - **Đầu ra (trường hợp thường):** `int` — Tổng giá sau giảm của tất cả sản phẩm (mua mỗi sản phẩm một cái). Không tạo list mới.
   - **Khi gặp lỗi / bẫy:**
     - Nếu `percent` ngoài khoảng `[1, 90]` (**Bẫy 1**): ném `ValueError("Phần trăm giảm phải từ 1 đến 90.")`.
     - Nếu `prices` rỗng (`[]`) và `percent` hợp lệ (**Bẫy 5**): trả về `0`.

---

### 1.2. Bảng tổng hợp ứng xử theo từng Edge Case

| Edge Case | Hàm liên quan | Hành vi mong đợi |
| :--- | :--- | :--- |
| **Bẫy 1**: `percent` là `-5`, `0`, `91`, `95` | Cả 4 hàm | Raise `ValueError("Phần trăm giảm phải từ 1 đến 90.")` |
| **Bẫy 2**: Làm tròn xuống (vd `99.000đ`, giảm `15%`) | `discounted_price` và 3 hàm còn lại | Ra `84.150đ` -> làm tròn xuống `84.000đ` (không làm tròn lên/gần nhất) |
| **Bẫy 3**: Giá sàn `1.000đ` (vd `1.500đ`, giảm `15%`) | `discounted_price` và 3 hàm còn lại | `1.275đ` -> làm tròn xuống `1.000đ`; nếu `< 1.000đ` nâng lên `1.000đ` |
| **Bẫy 4**: Xem trước làm hỏng giá gốc | `discounted_copy` | Trả về list mới; list gốc giữ nguyên giá trị ban đầu |
| **Bẫy 5**: Dùng return của hàm áp dụng & list rỗng `[]` | `apply_discount_in_place`, cả 4 hàm | Hàm áp dụng trả về `None` (không gán đè biến); list `[]` chạy bình thường (`[]` / `0` / `None`) |

---

## 2. Thiết kế giải pháp & Công thức số nguyên

### 2.1. Công thức làm tròn xuống đến nghìn đồng chỉ dùng phép tính số nguyên

Quy tắc nghiệp vụ:
- Giá sau giảm lý thuyết: `int(round(discounted, -3))`
- Làm tròn **xuống** đến bội số của `1.000` đồng, và áp giá sàn tối thiểu `1.000` đồng.

Để tránh sai số dấu phẩy động (`float`) và chỉ sử dụng phép toán số nguyên:
- Gọi `remaining = 100 - percent` (với `1 <= percent <= 90`, ta có `10 <= remaining <= 99`).
- Giá trị sau giảm làm tròn xuống tới `1.000` đồng là:

```text
floor_thousand = ((price * (100 - percent)) // 100_000) * 1000
final_price = max(1000, floor_thousand)