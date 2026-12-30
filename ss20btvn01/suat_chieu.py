
# suat_chieu.py

def make_shows():
    """Tạo danh sách 6 suất chiếu mẫu."""
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def check_criterion(criterion):
    """Kiểm tra và chuẩn hóa tiêu chí sắp xếp."""
    criterion = str(criterion).strip()

    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    return criterion


def sort_shows(shows, criterion):
    """
    Sắp xếp danh sách suất chiếu theo tiêu chí.
    Sử dụng sorted() để không thay đổi danh sách gốc.
    """
    criterion = check_criterion(criterion)

    if criterion == "1":
        # Giờ tăng dần, phòng tăng dần.
        return sorted(
            shows,
            key=lambda show: (show[2], show[3])
        )

    if criterion == "2":
        # Ghế trống giảm dần, giờ và phòng tăng dần.
        return sorted(
            shows,
            key=lambda show: (-show[4], show[2], show[3])
        )

    # Tiêu chí 3: Tên phim A-Z, giờ tăng dần.
    return sorted(
        shows,
        key=lambda show: (show[1], show[2])
    )


def book(shows, show_id, tickets):
    """
    Đặt vé cho một suất chiếu.

    show_id: Mã suất chiếu.
    tickets: Số vé dạng chuỗi.

    Trả về tuple (mã suất chuẩn, số ghế còn lại).
    """
    show_id = str(show_id).strip()

    # Tìm suất chiếu không phân biệt chữ hoa, chữ thường.
    target = None

    for show in shows:
        if show[0].lower() == show_id.lower():
            target = show
            break

    # Kiểm tra mã suất.
    if target is None:
        raise ValueError(f"Không có suất {show_id.upper()}")

    # Kiểm tra suất đã hết vé.
    available_seats = target[4]

    if available_seats == 0:
        raise ValueError(f"Suất {target[0]} đã hết vé")

    # Chuyển số vé và kiểm tra dữ liệu.
    try:
        ticket_count = int(tickets)
    except (ValueError, TypeError):
        ticket_count = 0

    if not (1 <= ticket_count <= available_seats):
        raise ValueError(
            f"Số vé phải từ 1 đến {available_seats}"
        )

    # Cập nhật số ghế còn lại.
    target[4] -= ticket_count

    return target[0], target[4]


def still_open(shows):
    """
    Lấy các suất còn ghế.
    Sắp xếp theo tiêu chí 1.
    Không thay đổi danh sách gốc.
    """
    available = [
        show for show in shows
        if show[4] > 0
    ]

    return sort_shows(available, "1")
