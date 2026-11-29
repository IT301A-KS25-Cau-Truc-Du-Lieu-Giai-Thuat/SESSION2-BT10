# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_orders_v1(ours, carrier)` | Hai list mã đơn dạng chuỗi (`list[str]`) | `True` nếu hai list có cùng mã sau chuẩn hóa và cùng số lần xuất hiện; ngược lại `False` | Khác thứ tự/cách viết: `True`; khác số lần: `False`; khác số đơn: `False`; hai list rỗng: `True`; list gốc không đổi |
| `same_orders_v2(ours, carrier)` | Hai list mã đơn dạng chuỗi (`list[str]`) | Cùng quy tắc với V1 | Kết quả phải giống V1 ở cả 5 bẫy |
| `reconcile_message(ours, carrier)` | Hai list mã đơn dạng chuỗi (`list[str]`) | Trả về một chuỗi thông báo tiếng Việt | Cả hai rỗng: `Chưa có đơn để đối soát.`; khác số lượng: ghi số lượng hai bên; cùng số lượng nhưng khác mã/tần suất: `Lệch: có mã đơn không khớp.` |

## 2. Giải pháp 1 – Chuẩn hóa, sắp xếp rồi so sánh

**Ý tưởng:** Kiểm tra số lượng trước. Tạo hai list mới bằng cách gọi `normalize_code()` cho từng mã, sắp xếp hai list mới rồi so sánh chúng; vì sắp xếp đưa các mã giống nhau về cùng thứ tự nên số lần lặp cũng được kiểm tra chính xác.

**Minh họa:** Với list của Shopee `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]` và list vận chuyển `["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]`, chuẩn hóa xong ta có cùng tập phần tử theo dạng list; sau khi sắp xếp, hai list giống hệt nhau nên trả về `True`.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
Tạo list mới chứa mã đã chuẩn hóa từ ours
Tạo list mới chứa mã đã chuẩn hóa từ carrier
Sắp xếp hai list mới
Trả về kết quả so sánh hai list
```

**Độ phức tạp:** Thời gian `O(n log n)` do sắp xếp; bộ nhớ phụ `O(n)` do tạo hai list đã chuẩn hóa.

## 3. Giải pháp 2 – Đếm số lần xuất hiện bằng `list.count()`

**Ý tưởng:** Kiểm tra số lượng trước, chuẩn hóa hai list vào hai list mới. Với từng mã trong list thứ nhất, dùng `count()` đếm số lần mã đó xuất hiện ở cả hai list; nếu hai số đếm khác nhau thì trả về `False`, nếu kiểm tra hết thì trả về `True`.

**Minh họa trên bẫy 2:** Với `ours = ["DH9001", "DH9001", "DH9002"]` và `carrier = ["DH9001", "DH9002", "DH9002"]`, mã `DH9001` có số lần xuất hiện lần lượt là 2 và 1. Hai số đếm khác nhau nên hàm trả về `False` ngay ở mã đầu tiên.

**Mã giả:**

```text
NẾU độ dài hai list khác nhau: trả về False
Tạo hai list mới chứa mã đã chuẩn hóa
VỚI mỗi mã trong list thứ nhất:
    Đếm số lần mã xuất hiện trong list thứ nhất
    Đếm số lần mã xuất hiện trong list thứ hai
    NẾU hai số đếm khác nhau: trả về False
Trả về True
```

**Độ phức tạp:** Thời gian xấu nhất `O(n²)` vì `count()` quét list tuyến tính và được gọi cho từng phần tử; bộ nhớ phụ `O(n)` do tạo hai list chuẩn hóa. Mã trùng được đếm đúng, không cần `set`, `dict` hoặc `collections`.

## 4. Đo thời gian bằng `timeit`

Dữ liệu đo: hai list khớp nhau, list thứ hai đảo ngược thứ tự list thứ nhất. Mỗi lần đo gồm cả chuẩn hóa và đối soát. Bảng ghi thời gian trung bình mỗi lần gọi; V1 lấy số đo tốt nhất trong 3 lần lặp, mỗi lần lặp 5 lượt; V2 lấy số đo tốt nhất trong 3 lần lặp, mỗi lần lặp 1 lượt để hạn chế thời gian đo thuật toán bậc hai.

| n (đơn mỗi bên) | Giải pháp 1 – sắp xếp (giây/lần) | Giải pháp 2 – count (giây/lần) |
|---:|---:|---:|
| 1,000 | 0.000161 | 0.020098 |\n| 2,000 | 0.000356 | 0.080410 |\n| 4,000 | 0.000663 | 0.316386 |\n
**Môi trường đo:** Python 3.13.5; Linux 6.18.57, x86_64, CPU: không xác định. Thời gian phụ thuộc phần cứng, tải hệ thống và phiên bản Python; có thể khác khi chạy trên máy khác.

## 5. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1 – sắp xếp | Giải pháp 2 – `count()` |
|---|---|---|
| Thời gian (Big-O) | `O(n log n)` | `O(n²)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Kết quả đo | Nhanh hơn rõ rệt khi n tăng | Thời gian tăng nhanh theo n |
| Dễ đọc, dễ bảo trì | Các bước chuẩn hóa, sắp xếp, so sánh rõ ràng | Dễ hiểu nhưng gọi `count()` lặp lại nhiều lần |
| Phù hợp bối cảnh | Phù hợp 50.000 đơn và giới hạn 3 giây | Chỉ phù hợp minh họa hoặc dữ liệu nhỏ; không phù hợp dữ liệu lớn |

**Lựa chọn cho `reconcile_message`:** Chọn giải pháp 1. Với 50.000 đơn mỗi bên, `O(n log n)` có khả năng đáp ứng giới hạn 3 giây tốt hơn nhiều so với `O(n²)`. Ngoài ra, sắp xếp hai bản sao giữ nguyên list gốc và tự xử lý chính xác số lần xuất hiện của mã trùng. Hàm kiểm tra số lượng trước, nên hai list khác số đơn được kết luận ngay mà không cần chuẩn hóa và sắp xếp.

## 6. Chạy tay trên bẫy 2

Dữ liệu:

```python
ours = ["DH9001", "DH9001", "DH9002"]
carrier = ["DH9001", "DH9002", "DH9002"]
```

### Giải pháp 1 – sắp xếp

| Bước | Thao tác | Kết quả |
|---:|---|---|
| 1 | So sánh độ dài | Cùng bằng 3, tiếp tục |
| 2 | Chuẩn hóa hai list | Cả hai list không đổi nội dung vì mã đã chuẩn hóa |
| 3 | Sắp xếp list thứ nhất | `["DH9001", "DH9001", "DH9002"]` |
| 4 | Sắp xếp list thứ hai | `["DH9001", "DH9002", "DH9002"]` |
| 5 | So sánh hai list | Khác nhau tại phần tử thứ hai, trả về `False` |

### Giải pháp 2 – `count()`

| Bước | Thao tác | Kết quả |
|---:|---|---|
| 1 | So sánh độ dài | Cùng bằng 3, tiếp tục |
| 2 | Chuẩn hóa hai list | Hai list mã đã chuẩn hóa |
| 3 | Xét mã đầu tiên `DH9001` | Bên ours có 2 lần, bên carrier có 1 lần |
| 4 | So sánh số lần xuất hiện | 2 khác 1, trả về `False` ngay |

Cả hai giải pháp đều phát hiện đúng trường hợp hai bên có cùng các loại mã nhưng số lần xuất hiện khác nhau.
