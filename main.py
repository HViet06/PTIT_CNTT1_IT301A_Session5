"""Chương trình menu dòng lệnh xếp pallet kho Vinamilk. Chạy: python main.py"""
from xep_pallet import ways, count_calls, layouts, parse_length, benchmark

SIZES = (20, 24, 28)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====")
    print("1. Số cách xếp một dãy kệ")
    print("2. Số lời gọi của bản không nhớ")
    print("3. Liệt kê các cách xếp")
    print("4. Đo bản không nhớ và bản lru_cache")
    print("5. Thoát")


def read_length(high):
    """Đọc và kiểm tra chiều dài dãy kệ từ bàn phím."""
    raw = input(f"Nhập chiều dài dãy kệ (1-{high}): ")
    return parse_length(raw, high)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                n = read_length(1000)
                total_ways, method = ways(n)
                digits = len(str(total_ways))
                if digits >= 20:
                    print(
                        f"Dãy {n} m có số có {digits} chữ số cách xếp "
                        f"(tính bằng {method})."
                    )
                else:
                    print(
                        f"Dãy {n} m có {total_ways} cách xếp "
                        f"(tính bằng {method})."
                    )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            try:
                n = read_length(30)
                calls = count_calls(n)
                print(f"Bản không nhớ gọi hàm {calls} lần với n = {n}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                n = read_length(8)
                items = layouts(n)
                print(f"{len(items)} cách: {', '.join(items)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | không nhớ (ms) | lru_cache (ms)")
            for n, naive_ms, cached_ms in rows:
                print(f"{n} | {naive_ms:.3f} | {cached_ms:.3f}")

        elif choice == "5":
            print("Đã lưu phương án xếp kho. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()