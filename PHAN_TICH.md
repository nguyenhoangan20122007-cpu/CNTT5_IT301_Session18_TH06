# Phân tích và thiết kế: Vietnam Airlines Upgrade Waitlist CLI

## 1. Input / Output từng chức năng

| Chức năng | Input | Output bình thường | Trường hợp biên / bẫy |
|---|---|---|---|
| Xem danh sách ưu tiên | Không có | In danh sách theo thứ tự hạng, điểm, giờ check-in, mã | Danh sách gốc không bị thay đổi; nếu rỗng thì không có hành khách để in. |
| Thêm hành khách | Mã, tên, hạng, điểm, giờ | Thêm tuple vào cuối danh sách, trả mã chuẩn hóa | Kiểm tra lần lượt mã, trùng mã, tên, hạng, điểm, giờ; sai ở bước nào báo đúng lỗi bước đó. |
| Cấp ghế | Số ghế trống k | Trả danh sách k người được nâng hạng, xóa họ khỏi danh sách chờ | Danh sách rỗng báo lỗi riêng; k phải là số nguyên từ 1 đến số người đang chờ. Người còn lại giữ thứ tự đăng ký. |
| Thoát | Lựa chọn 4 | In lời chào và kết thúc | Lựa chọn ngoài 1–4 báo không hợp lệ, sau đó menu tiếp tục. |

Thông báo lỗi phải được in sau tiền tố `Lỗi:`:
- `Mã hành khách phải có dạng VN và 4 chữ số`
- `Hành khách đã trong danh sách chờ: <mã>`
- `Tên hành khách không được để trống`
- `Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`
- `Điểm tích lũy phải là số nguyên từ 0 đến 10000000`
- `Giờ check-in phải có dạng HH:MM`
- `Số ghế phải từ 1 đến <n>`
- `Danh sách chờ đang trống`

## 2. Luồng chương trình

1. Khởi tạo danh sách đăng ký bằng `make_waitlist()`.
2. In menu, nhận lựa chọn trong vòng lặp.
3. Nếu chọn 1: gọi `priority_list(waitlist)`, in danh sách trả về. Hàm chỉ tạo danh sách mới.
4. Nếu chọn 2: nhận đủ năm trường, gọi `add_passenger`. Hàm kiểm tra tuần tự và chỉ thêm khi tất cả hợp lệ. Bắt `ValueError`, in lỗi và quay lại menu.
5. Nếu chọn 3: nhận số ghế, gọi `upgrade`. Hàm tìm k người đầu danh sách ưu tiên, xóa họ khỏi danh sách chờ, trả danh sách được cấp ghế. In số người còn lại.
6. Nếu chọn 4: kết thúc. Lựa chọn khác báo không hợp lệ và tiếp tục.

Mã giả cấp ghế:

```text
nếu danh sách chờ rỗng: báo "Danh sách chờ đang trống"
chuyển số ghế thành số nguyên
nếu k không thuộc [1, số người chờ]: báo lỗi số ghế
danh_sach_uu_tien = priority_list(danh_sach_cho)
nguoi_duoc_cap = k người đầu danh_sach_uu_tien
tạo tập mã của người được cấp
lọc danh_sach_cho, giữ lại người không nằm trong tập mã
trả nguoi_duoc_cap
```

## 3. Khóa tuple của priority_list

Khóa dùng cho mỗi hành khách:

```python
(TIER_RANK[tier], -points, check_in_time, passenger_code)
```

Python so sánh tuple từ trái sang phải và dừng ở tiêu chí đầu tiên khác nhau:

1. **Hạng thẻ:** tra `TIER_RANK`; số nhỏ hơn có ưu tiên cao hơn. Bạch kim = 0, Vàng = 1, Titan = 2, Bạc = 3, Thường = 4.
2. **Điểm:** dùng `-points`; điểm càng lớn thì số âm càng nhỏ, do đó được xếp trước.
3. **Giờ check-in:** chuỗi `HH:MM` có hai chữ số mỗi phần nên so sánh chuỗi cũng đúng thứ tự thời gian; giờ sớm hơn đứng trước.
4. **Mã hành khách:** nếu ba tiêu chí trên bằng nhau, mã theo thứ tự tăng dần đứng trước.

### Chạy tay với 7 hành khách mẫu

| Mã | Hạng | Điểm | Check-in | Khóa tuple |
|---|---|---:|---|---|
| VN1001 | Bạc | 52.000 | 06:40 | `(3, -52000, "06:40", "VN1001")` |
| VN1002 | Vàng | 88.000 | 06:55 | `(1, -88000, "06:55", "VN1002")` |
| VN1003 | Bạch kim | 150.000 | 07:20 | `(0, -150000, "07:20", "VN1003")` |
| VN1004 | Vàng | 88.000 | 06:30 | `(1, -88000, "06:30", "VN1004")` |
| VN1005 | Titan | 61.000 | 06:10 | `(2, -61000, "06:10", "VN1005")` |
| VN1006 | Thường | 0 | 06:05 | `(4, 0, "06:05", "VN1006")` |
| VN1007 | Vàng | 120.000 | 07:05 | `(1, -120000, "07:05", "VN1007")` |

Thứ tự sau khi sắp xếp khóa tăng dần:

1. VN1003 — Bạch kim, 150.000 điểm, 07:20
2. VN1007 — Vàng, 120.000 điểm, 07:05
3. VN1004 — Vàng, 88.000 điểm, 06:30
4. VN1002 — Vàng, 88.000 điểm, 06:55
5. VN1005 — Titan, 61.000 điểm, 06:10
6. VN1001 — Bạc, 52.000 điểm, 06:40
7. VN1006 — Thường, 0 điểm, 06:05

VN1004 trước VN1002 vì cùng hạng và điểm nhưng check-in sớm hơn. Nếu giờ cũng bằng nhau, mã nhỏ hơn sẽ đứng trước.

## 4. Kết quả sai của hai cách xếp thử nghiệm

### So sánh tên hạng thẻ như chuỗi

Nếu khóa là `(tier, -points, check_in_time, code)`, Python so tên hạng theo thứ tự từ điển thay vì thứ tự nghiệp vụ. Với dữ liệu mẫu, thứ tự nhóm hạng sẽ là:

`Bạc (VN1001) → Bạch kim (VN1003) → Thường (VN1006) → Titan (VN1005) → Vàng (VN1007, VN1004, VN1002)`.

Cách này sai vì Bạch kim không được đứng đầu và Vàng bị xếp sau các hạng thấp hơn.

### Dùng khóa (hạng, điểm, giờ) kèm reverse=True

`reverse=True` đảo toàn bộ các tiêu chí chứ không chỉ đảo điểm. Nó khiến giờ check-in muộn đứng trước giờ sớm. Ví dụ VN1002 check-in 06:55 sẽ đứng trước VN1004 check-in 06:30 khi cùng hạng Vàng và cùng 88.000 điểm. Điều này trái nghiệp vụ. Cách đúng là khóa tuple tăng dần, chỉ đổi dấu điểm bằng `-points`.

## 5. Big-O

Gọi n là số hành khách đang chờ:

- `priority_list`: tạo khóa và sắp xếp n phần tử bằng `sorted`, thời gian `O(n log n)`; danh sách kết quả và vùng nhớ phục vụ sắp xếp cần `O(n)`.
- `upgrade`: gọi `priority_list` tốn `O(n log n)`; tạo tập mã và lọc danh sách còn lại tốn `O(n)`. Tổng thời gian vẫn là `O(n log n)`, bộ nhớ phụ `O(n)`.
- `TIER_RANK[tier]` trung bình `O(1)): dict băm khóa để truy cập trực tiếp giá trị; số lượng hạng thẻ cũng cố định.

Với 30.000 hành khách, một lần `sorted` với khóa tuple có độ phức tạp phù hợp yêu cầu. Không dùng `list.sort()`.

## 6. Các bẫy đã xử lý

- Không so sánh tên hạng thẻ trực tiếp; dùng bảng `TIER_RANK`.
- Không dùng `reverse=True`; chỉ đổi dấu điểm.
- Hạng thẻ nhập không phân biệt hoa thường và bỏ khoảng trắng thừa.
- Mã được chuẩn hóa chữ hoa trước khi kiểm tra trùng.
- Kiểm tra thêm hành khách đúng thứ tự đề bài.
- Danh sách ưu tiên không sửa danh sách đăng ký gốc.
- Cấp ghế xóa đúng người được chọn; người còn lại giữ thứ tự đăng ký.
- Hàm nghiệp vụ không gọi `input()` hoặc `print()`.
