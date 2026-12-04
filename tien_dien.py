TIERS = [
    (50, 1893),
    (50, 1956),
    (100, 2271),
    (100, 2860),
    (100, 2339),
    (None, 3302),
]


def make_customers():
    """Khởi tạo danh sách khách hàng mẫu: [ma_kh, ten_kh, chi_so_cu, chi_so_moi]."""
    return [
        ["PE001", "Nguyễn Văn Hòa", 100, 330],
        ["PE002", "Trần Thị Mai", 880, 880],
        ["PE003", "Lê Minh Tâm", 200, 600],
        ["PE004", "Đỗ Khánh Vy", 300, 300],
    ]


def money(amount):
    """Định dạng số tiền theo kiểu Việt Nam, ví dụ: 505350 -> '505.350đ'."""
    return f"{int(amount):,}".replace(",", ".") + "đ"


def usage(customer):
    """Tính số kWh tiêu thụ của một khách hàng."""
    old_reading = customer[2]
    new_reading = customer[3]
    return max(0, new_reading - old_reading)


def bill(kwh, tiers):
    """Tính tiền điện theo bậc thang bằng đệ quy (limit là số kWh của từng bậc)."""
    if kwh <= 0 or not tiers:
        return 0

    limit, price = tiers[0]

    if limit is None:
        return kwh * price

    used = min(kwh, limit)
    current_bill = used * price
    return current_bill + bill(kwh - used, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """Trả về chi tiết (bậc, số_kwh, thành_tiền) từng bậc bằng đệ quy."""
    if kwh <= 0 or not tiers:
        return []

    limit, price = tiers[0]
    used = kwh if limit is None else min(kwh, limit)
    amount = used * price
    current = (level, used, amount)

    return [current] + breakdown(kwh - used, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tính tổng tiền điện toàn tổ bằng đệ quy."""
    if not customers:
        return 0

    first_customer = customers[0]
    current_bill = bill(usage(first_customer), tiers)
    return current_bill + total_bill(customers[1:], tiers)


def top_user(customers):
    """Tìm khách hàng dùng nhiều điện nhất bằng đệ quy."""
    if not customers:
        return None
    if len(customers) == 1:
        return customers[0]

    best = top_user(customers[1:])
    if usage(customers[0]) >= usage(best):
        return customers[0]
    return best


def update_reading(customers, code, reading_text):
    """Cập nhật chỉ số điện mới cho khách hàng."""
    normalized_code = code.strip().upper()
    customer = next(
        (c for c in customers if c[0].strip().upper() == normalized_code),
        None,
    )

    if customer is None:
        raise ValueError(f"Không có khách hàng {normalized_code}")

    if isinstance(reading_text, bool) or not isinstance(reading_text, (int, str)):
        raise ValueError("Chỉ số phải là số nguyên không âm")

    try:
        new_reading = (
            int(reading_text.strip())
            if isinstance(reading_text, str)
            else int(reading_text)
        )
    except ValueError:
        raise ValueError("Chỉ số phải là số nguyên không âm")

    if new_reading < 0:
        raise ValueError("Chỉ số phải là số nguyên không âm")

    old_reading = customer[2]
    if new_reading < old_reading:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({old_reading})")

    customer[3] = new_reading
    return customer