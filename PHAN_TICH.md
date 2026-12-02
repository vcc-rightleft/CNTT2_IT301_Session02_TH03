# Phân tích và thiết kế: Vietjet Check-in CLI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Cách xem (str), k (int) | Toàn bộ, k người đầu hoặc k người cuối | Lỗi: Số hành khách phải là số nguyên dương |
| 2. Check-in | Mã đặt chỗ (str), họ tên (str), hành lý (int) | Đã check-in <mã> ở vị trí <i>/<n>. | Báo lỗi nếu mã sai, mã trùng, tên trống hoặc hành lý không hợp lệ |
| 3. Tra cứu | Cách tìm (str), mã đặt chỗ (str) | Thông tin hành khách hoặc không tìm thấy, kèm số lần so sánh | Báo lỗi nếu mã sai định dạng |
| 4. Thống kê | Danh sách hành khách (list 2 chiều) | Tổng kg hành lý và số hành khách vượt 20 kg | Danh sách rỗng trả về tổng 0 kg và 0 hành khách vượt mức |
| Menu | Lựa chọn từ 1 đến 5 (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |


## 2. Luồng chương trình

```text
BẮT ĐẦU

    Khởi tạo danh sách bằng make_passengers()

    LẶP LIÊN TỤC:

        Hiển thị menu chính
        Nhập lựa chọn

        NẾU chọn 1:
            Hiển thị menu phụ xem danh sách

            NẾU chọn xem toàn bộ:
                In tất cả hành khách
                In tổng số hành khách

            NẾU chọn k người đầu:
                Nhập và kiểm tra k
                In k người đầu

            NẾU chọn k người cuối:
                Nhập và kiểm tra k
                In k người cuối

        NẾU chọn 2:
            Nhập mã đặt chỗ, họ tên và hành lý
            Kiểm tra dữ liệu
            Kiểm tra mã trùng
            Tìm vị trí chèn phù hợp
            Chèn hành khách
            In vị trí sau khi check-in

        NẾU chọn 3:
            Hiển thị menu phụ tra cứu
            Chọn tìm tuần tự hoặc tìm có dừng sớm
            Nhập và chuẩn hóa mã đặt chỗ
            Thực hiện tìm kiếm
            In kết quả và số lần so sánh

        NẾU chọn 4:
            Khởi tạo tổng hành lý bằng 0
            Khởi tạo số người vượt mức bằng 0

            Duyệt từng hành khách:
                Cộng số kg vào tổng hành lý
                Nếu hành lý vượt 20 kg:
                    Tăng biến đếm

            In kết quả thống kê

        NẾU chọn 5:
            In thông báo đóng quầy
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            In thông báo lỗi

        Nếu xảy ra ValueError:
            In thông báo lỗi
            Quay lại menu chính

KẾT THÚC
```


## 3. So sánh hai phương pháp tìm kiếm

Danh sách mã đặt chỗ ban đầu:

AB123, BK207, CK310, DN452, HV518, QT609.

| Mã tìm kiếm | Tìm tuần tự | Tìm có dừng sớm | Số lần tiết kiệm |
|---|---|---|---|
| DN452 | 4 | 4 | 0 |
| CA000 | 6 | 3 | 3 |
| AA000 | 6 | 1 | 5 |
| ZZ999 | 6 | 6 | 0 |

### Tìm tuần tự

Duyệt từ đầu danh sách, so sánh từng mã.

Nếu tìm thấy thì trả về ngay.

Nếu không tìm thấy thì phải duyệt hết
toàn bộ danh sách.

### Tìm có dừng sớm

Do danh sách đã được sắp xếp tăng dần,
khi gặp mã lớn hơn mã cần tìm thì có thể
dừng ngay vì các mã phía sau cũng lớn hơn.


## 4. Check-in giữ thứ tự và thống kê hành lý

### 4.1. Check-in giữ thứ tự

Ví dụ thêm mã CM211:

Trước khi thêm:

AB123, BK207, CK310, DN452, HV518, QT609

Sau khi thêm:

AB123, BK207, CK310, CM211, DN452, HV518, QT609

CM211 được chèn vào vị trí thứ 4.

Sử dụng tìm kiếm tuần tự để tìm vị trí chèn.

Nếu gặp mã trùng thì báo lỗi.

Nếu gặp mã lớn hơn mã mới thì dừng tìm
và chèn vào trước mã đó.

Sử dụng:

passengers.insert(index, passenger)

Tìm vị trí chèn tốn tối đa O(n).

Chèn vào list có thể phải dịch chuyển tối đa
n phần tử về phía sau nên tốn O(n).

Tổng thời gian:

O(n) + O(n) = O(n).

Bộ nhớ phụ theo số hành khách là O(1),
không tính phần tử mới và bộ nhớ của list gốc.

### 4.2. Thống kê hành lý

Chỉ cần hai biến:

- total_kg: Tổng số kg hành lý.
- over_limit: Số hành khách vượt 20 kg.

Duyệt danh sách đúng một lần.

Tổng hành lý của 6 hành khách mẫu:

15 + 23 + 7 + 20 + 32 + 0 = 97 kg.

Có 2 hành khách vượt 20 kg:

- BK207: 23 kg.
- HV518: 32 kg.

Hành khách DN452 có đúng 20 kg nên
không được tính là vượt mức.

Không cần tạo list phụ vì chỉ cần cộng
dồn tổng hành lý và tăng biến đếm.

Thời gian: O(n).
Bộ nhớ phụ: O(1).
