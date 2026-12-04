# PHÂN TÍCH MODULE EVN NEIGHBORHOOD BILLING CLI

## 1. Phân tích Input / Output

### Chức năng 1: Xem tiền điện

**Input:**
- Lựa chọn cách xem: 1 hoặc 2.
- Nếu chọn 2: nhập mã khách hàng.

**Output:**
- Chọn 1: hiển thị mã khách hàng, tên chủ hộ, số kWh tiêu thụ và tiền điện của tất cả hộ.
- Chọn 2: hiển thị tiền điện theo từng bậc của hộ được chọn.

**Trường hợp đặc biệt:**
- Mã khách hàng không tồn tại: thông báo lỗi.
- Hộ không sử dụng điện: `Tháng này không dùng điện.`
- Nhập lựa chọn không hợp lệ: `Lựa chọn không hợp lệ.`

### Chức năng 2: Ghi chỉ số mới

**Input:**
- Mã khách hàng.
- Chỉ số điện mới.

**Output:**
- Thành công: `Đã ghi <mã>: <kWh> kWh, <tiền>.`
- Thất bại: in thông báo lỗi tương ứng.

**Các trường hợp sai:**
- Mã khách hàng không tồn tại.
- Chỉ số không phải số nguyên không âm.
- Chỉ số mới nhỏ hơn chỉ số cũ.

Khi có lỗi, dữ liệu khách hàng không bị thay đổi.

### Chức năng 3: Tổng tiền cả tổ

**Input:** Danh sách khách hàng và bảng giá.

**Output:** Tổng tiền điện của tất cả hộ.

**Trường hợp đặc biệt:** Danh sách rỗng trả về 0.

### Chức năng 4: Hộ dùng nhiều điện nhất

**Input:** Danh sách khách hàng.

**Output:** Thông tin hộ có số kWh tiêu thụ lớn nhất.

**Trường hợp đặc biệt:**
- Danh sách rỗng trả về None.
- Nếu nhiều hộ có cùng số kWh, chọn hộ xuất hiện trước.

### Chức năng 5: Thoát

**Input:** Lựa chọn 5.

**Output:** `Đã chốt sổ ghi điện. Tạm biệt!`

---

## 2. Luồng chương trình

1. Khởi tạo danh sách 4 hộ bằng `make_customers()`.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1, hiển thị menu phụ để xem tiền điện.
5. Nếu chọn 2, nhận mã khách hàng và chỉ số mới để cập nhật.
6. Nếu chọn 3, tính tổng tiền điện cả tổ.
7. Nếu chọn 4, tìm hộ dùng nhiều điện nhất.
8. Nếu chọn 5, kết thúc chương trình.
9. Nếu nhập sai, hiển thị thông báo và quay lại menu chính.

---

## 3. Phân tích các hàm đệ quy

### 3.1. Hàm bill(kwh, tiers)

**Mục đích:** Tính tiền điện theo bảng giá bậc thang.

**Trường hợp cơ sở:**
- Nếu kWh bằng 0 hoặc nhỏ hơn 0, trả về 0.
- Nếu không còn bậc giá, trả về 0.

**Bước đệ quy:**
- Lấy số kWh tối đa của bậc hiện tại.
- Tính số kWh thuộc bậc hiện tại.
- Tính tiền của bậc hiện tại.
- Trừ số kWh đã tính và gọi lại hàm với các bậc còn lại.
- Bậc cuối có giới hạn None nên tính toàn bộ điện còn lại.

**Điều kiện dừng:** Khi kWh còn lại bằng 0 hoặc không còn bậc giá.

**Chạy tay bill(230, TIERS):**

Tầng 1:
- 230 kWh, bậc 1.
- Tính 50 × 1893 = 94.650.
- Còn 180 kWh.

Tầng 2:
- 180 kWh, bậc 2.
- Tính 50 × 1956 = 97.800.
- Còn 130 kWh.

Tầng 3:
- 130 kWh, bậc 3.
- Tính 100 × 2271 = 227.100.
- Còn 30 kWh.

Tầng 4:
- 30 kWh, bậc 4.
- Tính 30 × 2860 = 85.800.
- Còn 0 kWh.

Tầng 5:
- kWh bằng 0.
- Trả về 0 và kết thúc đệ quy.

Kết quả:

94.650 + 97.800 + 227.100 + 85.800 = **505.350đ**

**Độ sâu đệ quy:** Phụ thuộc chủ yếu vào số bậc giá cần đi qua, không phụ thuộc trực tiếp vào số kWh. Dù sử dụng 230 hay 100.000 kWh, với bảng giá 6 bậc thì tối đa chỉ cần đi qua 6 bậc.

### 3.2. Hàm breakdown(kwh, tiers, level)

**Mục đích:** Trả về danh sách chi tiết số điện và tiền ở từng bậc.

**Trường hợp cơ sở:**
- kWh bằng 0 hoặc nhỏ hơn 0.
- Không còn bậc giá.

Trả về danh sách rỗng.

**Bước đệ quy:**
- Tính số kWh thuộc bậc hiện tại.
- Tính tiền của bậc hiện tại.
- Tạo một phần tử gồm số thứ tự bậc, kWh và tiền.
- Gọi đệ quy với kWh còn lại và các bậc tiếp theo.
- Ghép kết quả hiện tại với kết quả đệ quy.

**Điều kiện dừng:** Khi không còn điện tiêu thụ hoặc hết bậc giá.

**Độ sâu đệ quy:** Phụ thuộc vào số bậc giá được sử dụng.

### 3.3. Hàm total_bill(customers, tiers)

**Mục đích:** Tính tổng tiền điện của toàn bộ khách hàng.

**Trường hợp cơ sở:** Danh sách khách hàng rỗng, trả về 0.

**Bước đệ quy:**
- Lấy khách hàng đầu tiên.
- Tính tiền điện của khách hàng đó bằng `bill()`.
- Gọi lại `total_bill()` với danh sách còn lại.
- Cộng tiền hiện tại với tổng tiền của các hộ còn lại.

**Điều kiện dừng:** Khi danh sách khách hàng rỗng.

**Độ sâu đệ quy:** Phụ thuộc vào số lượng khách hàng. Với 2.000 hộ, hàm có thể vượt giới hạn đệ quy mặc định của Python (thường khoảng 1.000 tầng), gây lỗi RecursionError.

### 3.4. Hàm top_user(customers)

**Mục đích:** Tìm hộ tiêu thụ điện nhiều nhất.

**Trường hợp cơ sở:**
- Danh sách rỗng trả về None.
- Danh sách chỉ có một hộ trả về hộ đó.

**Bước đệ quy:**
- Tìm hộ dùng nhiều điện nhất trong phần danh sách còn lại.
- So sánh với hộ đầu tiên.
- Nếu hộ đầu tiên có số kWh lớn hơn hoặc bằng hộ phía sau thì chọn hộ đầu tiên.
- Ngược lại chọn hộ phía sau.

**Điều kiện dừng:** Khi danh sách còn một hộ hoặc rỗng.

**Độ sâu đệ quy:** Phụ thuộc vào số lượng khách hàng. Với 2.000 hộ, có thể vượt giới hạn đệ quy mặc định và gây RecursionError.

---

## 4. Kết luận

Chương trình sử dụng đệ quy để xử lý các phép tính tiền điện, chi tiết bậc thang, tổng tiền và tìm hộ sử dụng điện nhiều nhất.

Các hàm nghiệp vụ không sử dụng vòng lặp, không gọi input() hoặc print(), đồng thời không làm thay đổi dữ liệu khi thực hiện tính toán.

Chương trình menu xử lý các dữ liệu nhập sai để không bị dừng đột ngột.