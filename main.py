from check_in import (
    make_passengers,
    format_passenger,
    normalize_code,
    parse_count,
    first_k,
    last_k,
    find_linear,
    find_early_stop,
    check_in,
    baggage_stats,
    BAGGAGE_LIMIT
)


def show_menu():
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    for i, passenger in enumerate(passengers, start=1):
        print(f"{i}. {format_passenger(passenger)}")


def view_menu(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")

    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")

    elif choice == "2":
        k = parse_count(input("Số hành khách: "))
        print_list(first_k(passengers, k))

    elif choice == "3":
        k = parse_count(input("Số hành khách: "))
        print_list(last_k(passengers, k))

    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg = input("Hành lý ký gửi (kg): ")

    position = check_in(passengers, code, name, kg)
    code = normalize_code(code)

    print(
        f"Đã check-in {code} "
        f"ở vị trí {position}/{len(passengers)}."
    )


def find_menu(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")

    choice = input("Chọn cách tìm: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = normalize_code(input("Mã đặt chỗ: "))

    if choice == "1":
        passenger, comparisons = find_linear(
            passengers, code
        )
        method = "Tìm tuần tự"

    else:
        passenger, comparisons = find_early_stop(
            passengers, code
        )
        method = "Tìm có dừng sớm"

    if passenger is not None:
        print(
            f"{method}: {format_passenger(passenger)} "
            f"(so sánh {comparisons} mã)."
        )
    else:
        print(
            f"{method}: không có {code} "
            f"(so sánh {comparisons} mã)."
        )


def main():
    passengers = make_passengers()

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        try:
            if choice == "1":
                view_menu(passengers)

            elif choice == "2":
                checkin_menu(passengers)

            elif choice == "3":
                find_menu(passengers)

            elif choice == "4":
                total_kg, over_limit = baggage_stats(
                    passengers
                )

                print(
                    f"Tổng hành lý: {total_kg} kg. "
                    f"Vượt {BAGGAGE_LIMIT} kg: "
                    f"{over_limit} hành khách."
                )

            elif choice == "5":
                print(
                    "Đóng quầy check-in. "
                    "Chúc chuyến bay tốt đẹp!"
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()