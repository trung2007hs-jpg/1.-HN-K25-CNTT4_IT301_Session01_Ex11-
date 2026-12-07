def validate_discount(percent):
    if not (1 <= percent <= 90):
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

def discounted_price(price, percent):
    validate_discount(percent)
    discounted = price * (100 - percent) // 100
    rounded_down = discounted // 1000 * 1000
    return max(1000, rounded_down)

def apply_discount_in_place(prices, percent):
    validate_discount(percent)
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)

def discounted_copy(prices, percent):
    validate_discount(percent)
    return [discounted_price(price, percent) for price in prices]

def total_after_discount(prices, percent):
    validate_discount(percent)
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total

sample_prices = [259000, 99000, 1490000, 1500]
discount_rate = 15

print(f"Giá 259.000đ giảm 15%: {discounted_price(259000, discount_rate)}")

preview_prices = discounted_copy(sample_prices, discount_rate)
print(f"Xem trước: {preview_prices} | giá gốc: {sample_prices}")

total_amount = total_after_discount(sample_prices, discount_rate)
print(f"Tổng nếu mua mỗi món một cái: {total_amount}")

apply_result = apply_discount_in_place(sample_prices, discount_rate)
print(f"Áp dụng tại chỗ trả về: {apply_result}")
print(f"Giá sau khi áp dụng: {sample_prices}")

empty_prices: list[int] = []
print(
    f"Gian hàng trống: {discounted_copy(empty_prices, discount_rate)} "
    f"{total_after_discount(empty_prices, discount_rate)}"
)