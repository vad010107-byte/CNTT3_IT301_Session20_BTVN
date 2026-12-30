
# PHÂN TÍCH VÀ THIẾT KẾ CGV SHOWTIMES CLI

## 1. Input / Output

### Chức năng 1: Xem lịch theo tiêu chí

Input:
- Tiêu chí 1, 2 hoặc 3.

Output:
- Danh sách suất chiếu được sắp xếp theo tiêu chí.
- Nếu tiêu chí không hợp lệ: Lỗi: Tiêu chí phải là 1, 2 hoặc 3.

Các tiêu chí:
- Tiêu chí 1: Giờ tăng dần, phòng tăng dần.
- Tiêu chí 2: Ghế trống giảm dần, giờ tăng dần, phòng tăng dần.
- Tiêu chí 3: Tên phim A-Z, giờ tăng dần.

### Chức năng 2: Đặt vé

Input:
- Mã suất chiếu.
- Số vé cần đặt.

Output:
- Thành công: Đã đặt vé suất <mã>, còn <n> ghế.
- Không tìm thấy mã: Lỗi: Không có suất <mã>.
- Hết vé: Lỗi: Suất <mã> đã hết vé.
- Số vé không hợp lệ: Lỗi: Số vé phải từ 1 đến <ghế trống>.

### Chức năng 3: Xem suất còn vé

Input:
- Không có.

Output:
- Danh sách suất còn ghế, theo giờ tăng và phòng tăng.
- Suất hết vé không xuất hiện.

### Chức năng 4: Thoát

Input:
- Lựa chọn 4.

Output:
- Kết thúc chương trình.

## 2. Thiết kế khóa tuple

Mỗi suất chiếu có cấu trúc:

[mã, phim, giờ, phòng, ghế trống]

### Tiêu chí 1

Khóa:

(giờ, phòng)

Ví dụ:

("09:15", "P1")

Giờ được so sánh trước. Nếu giờ bằng nhau thì so sánh phòng.

### Tiêu chí 2

Khóa:

(-ghế_trống, giờ, phòng)

Ví dụ:

(-120, "09:15", "P1")

Số ghế được đổi dấu để ghế trống nhiều hơn đứng trước.
Giờ và phòng vẫn tăng dần.

### Tiêu chí 3

Khóa:

(phim, giờ)

Tên phim được so sánh theo thứ tự từ điển A-Z.
Nếu tên phim bằng nhau thì giờ tăng dần.

## 3. Cách Python so sánh tuple

Python so sánh tuple từ trái sang phải:

1. So sánh phần tử đầu tiên.
2. Nếu bằng nhau, so sánh phần tử thứ hai.
3. Tiếp tục đến khi tìm thấy phần tử khác nhau.
4. Nếu tất cả bằng nhau thì hai tuple bằng nhau.

Vì vậy, khóa tuple giúp xử lý đồng thời tiêu chí chính và tiêu chí phụ.

## 4. Chạy tay tiêu chí 2

Dữ liệu mẫu:

| Mã | Giờ | Phòng | Ghế |
|---|---|---|---:|
| S01 | 19:30 | P3 | 42 |
| S02 | 09:15 | P1 | 120 |
| S03 | 09:15 | P2 | 42 |
| S04 | 21:50 | P1 | 0 |
| S05 | 14:00 | P2 | 80 |
| S06 | 19:30 | P1 | 42 |

Khóa của từng suất:

| Mã | Khóa |
|---|---|
| S01 | (-42, "19:30", "P3") |
| S02 | (-120, "09:15", "P1") |
| S03 | (-42, "09:15", "P2") |
| S04 | (0, "21:50", "P1") |
| S05 | (-80, "14:00", "P2") |
| S06 | (-42, "19:30", "P1") |

Thứ tự sau khi sorted:

1. S02
2. S05
3. S03
4. S06
5. S01
6. S04

Giải thích:
- S02 có 120 ghế, đứng đầu.
- S05 có 80 ghế, đứng thứ hai.
- S03, S06, S01 cùng 42 ghế nên so sánh giờ trước.
- S03 có giờ 09:15 nên đứng trước.
- S06 và S01 cùng 19:30 nên phòng P1 đứng trước P3.
- S04 có 0 ghế nên đứng cuối.

## 5. Vì sao reverse=True sai?

Nếu sử dụng:

(ghế_trống, giờ, phòng), reverse=True

Python sẽ sắp xếp giảm dần toàn bộ tuple.

Nhóm có 42 ghế sẽ có thứ tự sai:

S01 (19:30, P3)
S06 (19:30, P1)
S03 (09:15, P2)

Trong khi kết quả đúng phải là:

S03 (09:15, P2)
S06 (19:30, P1)
S01 (19:30, P3)

Giải pháp là chỉ đổi dấu số ghế:

(-ghế_trống, giờ, phòng)

Không cần dùng reverse=True.

## 6. Không sửa lịch gốc

Dùng:

sorted(shows, key=...)

sorted() tạo và trả về một list mới.

Dữ liệu ban đầu không bị thay đổi.

Ngược lại:

shows.sort()

sắp xếp trực tiếp list ban đầu và trả về None.

Do đó không dùng list.sort() trong bài này.

## 7. Độ phức tạp Big-O

Hàm sort_shows sử dụng sorted():

- Tạo khóa cho n phần tử: O(n).
- Sắp xếp: O(n log n) trong trường hợp trung bình và xấu.
- Tổng độ phức tạp: O(n log n).
- Bộ nhớ phụ: O(n) cho danh sách kết quả và dữ liệu sắp xếp.

Với 20.000 suất chiếu:

n log2(n) xấp xỉ 20.000 × 14,29.

Số phép so sánh ở mức khoảng 286.000, chưa kể chi phí tạo khóa.

## 8. Luồng chương trình

1. Tạo danh sách suất chiếu bằng make_shows().
2. Hiển thị menu chính.
3. Nhận lựa chọn:
   - 1: Hiển thị menu tiêu chí, kiểm tra đầu vào và in lịch.
   - 2: Nhập mã suất, số vé và gọi hàm đặt vé.
   - 3: Lọc suất còn vé rồi sắp xếp theo tiêu chí 1.
   - 4: Thoát.
4. Nếu nhập sai, in lỗi và quay lại menu chính.
5. Không để lỗi nghiệp vụ làm chương trình dừng.
