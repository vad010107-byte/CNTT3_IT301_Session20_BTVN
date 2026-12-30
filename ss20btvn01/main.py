
# main.py

from suat_chieu import make_shows, sort_shows, book, still_open


def display_shows(shows):
    """Hiển thị danh sách suất chiếu."""
    for index, show in enumerate(shows, start=1):
        show_id, movie, time, room, seats = show

        print(
            f"{index}. {show_id} | {time} | {room} | "
            f"{movie} | {seats} ghế"
        )


def display_main_menu():
    """Hiển thị menu chính."""
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def display_sort_menu():
    """Hiển thị menu tiêu chí."""
    print("1. Theo giờ chiếu")
    print("2. Nhiều ghế trống nhất")
    print("3. Theo tên phim")


def main():
    """Điều khiển chương trình CGV Showtimes CLI."""
    shows = make_shows()

    while True:
        display_main_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Xem lịch theo tiêu chí.
        if choice == "1":
            display_sort_menu()

            criterion = input("Chọn tiêu chí (1-3): ")

            try:
                result = sort_shows(shows, criterion)
                display_shows(result)

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 2: Đặt vé.
        elif choice == "2":
            show_id = input("Mã suất: ").strip()
            tickets = input("Số vé: ").strip()

            try:
                actual_id, remaining = book(
                    shows,
                    show_id,
                    tickets
                )

                print(
                    f"Đã đặt vé suất {actual_id}, "
                    f"còn {remaining} ghế"
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Xem suất còn vé.
        elif choice == "3":
            result = still_open(shows)
            display_shows(result)

        # Chức năng 4: Thoát.
        elif choice == "4":
            print("Tạm biệt!")
            break

        # Xử lý lựa chọn menu không hợp lệ.
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
            )


if __name__ == "__main__":
    main()
