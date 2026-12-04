# PHÂN TÍCH MODULE VINAMILK PALLET PLANNER CLI

## 1. Phân tích Input / Output

### Chức năng 1: Số cách xếp một dãy kệ

**Input:**
- Chiều dài dãy kệ n, từ 1 đến 1.000 mét.

**Output:**
- Số cách xếp pallet loại 1 mét và 2 mét.
- Nếu kết quả có trên 30 chữ số, chỉ hiển thị số chữ số.
- n <= 400 sử dụng lru_cache.
- n > 400 sử dụng vòng lặp.

**Trường hợp đặc biệt:**
- n = 1: có 1 cách.
- n = 2: có 2 cách.
- n = 1.000: kết quả có 209 chữ số.
- Dữ liệu không hợp lệ: thông báo lỗi chiều dài từ 1 đến 1.000 mét.

### Chức năng 2: Số lời gọi của bản không nhớ

**Input:**
- n từ 1 đến 30.

**Output:**
- Số lần hàm ways_naive được gọi nếu tính theo đệ quy không nhớ.

**Trường hợp đặc biệt:**
- n = 1 hoặc n = 2: có 1 lời gọi.
- n không hợp lệ: thông báo lỗi chiều dài từ 1 đến 30 mét.

### Chức năng 3: Liệt kê các cách xếp

**Input:**
- n từ 1 đến 8.

**Output:**
- Danh sách các phương án xếp pallet.
- Các phương án bắt đầu bằng pallet 1 mét được liệt kê trước.

**Trường hợp đặc biệt:**
- n = 1: có một cách là 1.
- n = 8: có 34 cách.
- n ngoài giới hạn: thông báo lỗi chiều dài từ 1 đến 8 mét.

### Chức năng 4: Đo hiệu năng

**Input:**
- Các giá trị n = 20, 24, 28.

**Output:**
- Thời gian thực hiện của ways_naive và ways_cached tính bằng mili giây.

**Trường hợp đặc biệt:**
- Cache phải được xóa trước mỗi lần đo.
- Thời gian đo phụ thuộc vào cấu hình máy tính.

### Chức năng 5: Thoát

**Input:** Lựa chọn 5.

**Output:** `Đã lưu phương án xếp kho. Tạm biệt!`

---

## 2. Luồng chương trình

1. Hiển thị menu chính.
2. Nhận lựa chọn từ người dùng.
3. Nếu chọn 1:
   - Nhập chiều dài kệ.
   - Kiểm tra dữ liệu từ 1 đến 1.000.
   - Chọn cách tính dựa trên n.
   - Hiển thị số cách xếp.
4. Nếu chọn 2:
   - Nhập chiều dài từ 1 đến 30.
   - Tính số lời gọi bằng đệ quy.
5. Nếu chọn 3:
   - Nhập chiều dài từ 1 đến 8.
   - Liệt kê tất cả phương án bằng đệ quy.
6. Nếu chọn 4:
   - Đo thời gian của hai phương pháp.
   - Hiển thị bảng kết quả.
7. Nếu chọn 5, kết thúc chương trình.
8. Nếu lựa chọn không hợp lệ, thông báo và quay lại menu.

---

## 3. Phân tích đệ quy

### 3.1. Hàm ways_naive(n)

**Mục đích:** Tính số cách xếp pallet bằng đệ quy trực tiếp.

**Trường hợp cơ sở:**
- n = 1 trả về 1.
- n = 2 trả về 2.

**Bước đệ quy:**

ways_naive(n) = ways_naive(n - 1) + ways_naive(n - 2)

Hàm chia bài toán thành hai bài toán nhỏ hơn rồi cộng kết quả.

**Điều kiện dừng:** Khi n bằng 1 hoặc 2.

**Cây lời gọi ways_naive(5):**

```text
ways(5)
├── ways(4)
│   ├── ways(3)
│   │   ├── ways(2)
│   │   └── ways(1)
│   └── ways(2)
└── ways(3)
    ├── ways(2)
    └── ways(1)
```

Các lời gọi bị lặp:
- ways(3) xuất hiện 2 lần.
- ways(2) xuất hiện 3 lần.
- ways(1) xuất hiện 2 lần.

Tổng cộng có 9 lời gọi.

### 3.2. Hàm count_calls(n)

**Mục đích:** Đếm tổng số lần gọi hàm khi thực hiện ways_naive(n), bao gồm cả lời gọi ban đầu.

**Trường hợp cơ sở:**
- n = 1 hoặc n = 2 trả về 1.

**Bước đệ quy:**

count_calls(n) = 1 + count_calls(n - 1) + count_calls(n - 2)

Số 1 đại diện cho lời gọi hiện tại.

**Điều kiện dừng:** Khi n bằng 1 hoặc 2.

Bảng số lời gọi:

| n | Số lời gọi |
|---|---:|
| 10 | 109 |
| 20 | 13.529 |
| 25 | 150.049 |
| 30 | 1.664.079 |

Khi n tăng thêm 1, số lời gọi tăng xấp xỉ 1,618 lần khi n đủ lớn.

Đây là tốc độ tăng theo cấp số Fibonacci, có độ phức tạp thời gian xấp xỉ O(φⁿ), với φ ≈ 1,618.

### 3.3. Hàm ways_cached(n)

**Mục đích:** Tính số cách xếp bằng đệ quy có ghi nhớ kết quả với lru_cache.

**Trường hợp cơ sở:**
- n = 1 trả về 1.
- n = 2 trả về 2.

**Bước đệ quy:**
- Tính ways_cached(n - 1).
- Tính ways_cached(n - 2).
- Cộng hai kết quả.

**Vì sao nhanh hơn ways_naive?**

lru_cache lưu kết quả đã tính theo từng giá trị n.

Ví dụ:
- ways_cached(5) cần tính các giá trị 5, 4, 3, 2, 1.
- Mỗi giá trị chỉ cần tính một lần.
- Những lần gọi lại cùng tham số sẽ lấy kết quả từ cache.

Do đó, số lượng phép tính giảm từ tăng theo hàm mũ xuống O(n).

**Vì sao vẫn có RecursionError?**

Mặc dù lru_cache giảm số phép tính, hàm vẫn gọi đệ quy theo chuỗi n, n-1, n-2.

Độ sâu ngăn xếp vẫn tỷ lệ với n. Khi n quá lớn, số tầng đệ quy có thể vượt giới hạn mặc định của Python và gây RecursionError.

### 3.4. Hàm ways_loop(n)

**Mục đích:** Tính số cách xếp bằng vòng lặp.

**Cách thực hiện:**
- Khởi tạo hai giá trị đầu là 1 và 2.
- Lần lượt tính tổng hai giá trị trước đó.
- Cập nhật hai biến để tiếp tục tính.
- Kết thúc khi đạt n.

**Đặc điểm:**
- Không sử dụng đệ quy.
- Không bị giới hạn độ sâu đệ quy.
- Độ phức tạp thời gian O(n).
- Độ phức tạp bộ nhớ O(1).

Vì vậy, phương pháp này phù hợp với dãy kệ dài 1.000 mét.

### 3.5. Hàm layouts(n)

**Mục đích:** Liệt kê tất cả phương án xếp pallet.

**Trường hợp cơ sở:**
- n = 1 trả về ["1"].
- n = 2 trả về ["1+1", "2"].

**Bước đệ quy:**
- Lấy các cách xếp phần còn lại dài n-1 và thêm pallet 1 mét vào đầu.
- Lấy các cách xếp phần còn lại dài n-2 và thêm pallet 2 mét vào đầu.
- Ghép hai danh sách theo thứ tự đó.

**Điều kiện dừng:** Khi n bằng 1 hoặc 2.

Với n = 3:

```text
1+1+1
1+2
2+1
```

Với n = 8 có đúng 34 phương án khác nhau.

---

## 4. Đo hiệu năng

Bảng số đo tham khảo trên máy soạn đề Python 3.10:

| n | Không nhớ (ms) | lru_cache (ms) |
|---|---:|---:|
| 20 | 0.6 | 0.005 |
| 24 | 4.0 | 0.004 |
| 28 | 27.4 | 0.005 |

Thời gian thực tế trên máy khác có thể chênh lệch do CPU, phiên bản Python và môi trường chạy.

**Nhận xét:**

- ways_naive tăng thời gian rất nhanh khi n tăng.
- ways_cached có thời gian ổn định hơn do mỗi giá trị chỉ tính một lần.
- ways_loop phù hợp với n lớn vì không phụ thuộc độ sâu đệ quy.

## 5. Kết luận

Module Vinamilk Pallet Planner CLI áp dụng ba phương pháp tính toán:

- Đệ quy trực tiếp để minh họa vấn đề tính toán lặp.
- Đệ quy có ghi nhớ bằng lru_cache để tăng tốc.
- Vòng lặp để xử lý các dãy kệ dài.

Qua việc đo thời gian và đếm số lời gọi, có thể thấy việc ghi nhớ kết quả giúp giảm đáng kể số phép tính trùng lặp. Tuy nhiên, với dữ liệu lớn, vòng lặp vẫn là lựa chọn phù hợp hơn vì không gặp giới hạn độ sâu đệ quy.