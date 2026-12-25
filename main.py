"""Menu CLI danh sách chờ nâng hạng ghế Vietnam Airlines."""

from nang_hang import make_waitlist, add_passenger, priority_list, upgrade


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETNAM AIRLINES - CHỜ NÂNG HẠNG VN220 =====")
    print("1. Xem danh sách ưu tiên")
    print("2. Thêm hành khách chờ")
    print("3. Cấp ghế Thương gia")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In danh sách hành khách theo định dạng đề bài."""
    for index, (code, name, tier, points, check_in) in enumerate(rows, 1):
        print("%d. %s %s | %s | %d điểm | %s" %
              (index, code, name, tier, points, check_in))


def main():
    """Lặp menu cho đến khi người dùng chọn thoát; lỗi không làm dừng chương trình."""
    waitlist = make_waitlist()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_rows(priority_list(waitlist))
        elif choice == "2":
            code = input("Mã hành khách: ")
            name = input("Tên: ")
            tier = input("Hạng thẻ: ")
            points = input("Điểm tích lũy: ")
            check_in = input("Giờ check-in (HH:MM): ")
            try:
                added_code = add_passenger(
                    waitlist, code, name, tier, points, check_in
                )
                print("Đã thêm %s" % added_code)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            seats = input("Số ghế Thương gia còn trống: ")
            try:
                upgraded = upgrade(waitlist, seats)
                print("Được nâng hạng:")
                show_rows(upgraded)
                print("Còn %d hành khách chờ" % len(waitlist))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
