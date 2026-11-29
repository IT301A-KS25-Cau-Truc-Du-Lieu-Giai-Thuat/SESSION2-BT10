# Phân tích bài toán chuỗi doanh thu tăng liên tiếp

## 1. Phân tích Input/Output

### 1.1. `longest_growth_streak(revenues)`

- Input: `revenues` là list chứa doanh thu theo thứ tự ngày; mỗi phần tử là một giá trị doanh thu.
- Output: bộ ba `(longest_length, start_day, comparisons)`:
  - `longest_length`: số ngày của chuỗi tăng dài nhất.
  - `start_day`: ngày bắt đầu, tính từ 1.
  - `comparisons`: số lần so sánh hai ngày liền nhau.

| Trường hợp | Input | Output |
|---|---|---|
| Dữ liệu thông thường | `[12, 15, 15, 18, 21, 25, 20, 22, 30]` | `(4, 3, 8)` |
| Không có hai ngày tăng liên tiếp | `[9, 8, 6, 6, 2]` | `(1, 1, 4)` |
| Hai chuỗi bằng độ dài | `[5, 7, 9, 3, 4, 6]` | `(3, 1, 5)` |
| Chuỗi tăng tới ngày cuối | `[4, 6, 2, 3, 5, 8]` | `(4, 3, 5)` |
| Một ngày | `[10]` | `(1, 1, 0)` |
| Không có dữ liệu | `[]` | `(0, None, 0)` |

### 1.2. `streak_message(revenues)`

- Input: list doanh thu `revenues`.
- Output: chuỗi thông báo:
  - Nếu list rỗng: `Chưa có dữ liệu doanh thu.`
  - Nếu không có cặp ngày liên tiếp tăng: `Chưa có hai ngày liên tiếp nào doanh thu tăng.`
  - Nếu có chuỗi tăng: thông báo độ dài, ngày bắt đầu và ngày kết thúc.

## 2. Thiết kế giải pháp

Duyệt list đúng một lượt, từ phần tử thứ hai đến phần tử cuối. Mỗi vòng lặp chỉ so sánh `revenues[i]` với `revenues[i - 1]` đúng một lần.

Các biến cần dùng:

- `current_length`: độ dài chuỗi tăng đang xét.
- `current_start`: ngày bắt đầu chuỗi đang xét.
- `longest_length`: độ dài chuỗi tăng dài nhất đã gặp.
- `longest_start`: ngày bắt đầu của chuỗi dài nhất.
- `comparisons`: số lần so sánh.

Nếu doanh thu hôm nay lớn hơn hôm trước, tăng `current_length` lên 1. Nếu không lớn hơn (nhỏ hơn hoặc bằng), chuỗi hiện tại bị ngắt: đặt `current_length = 1` và bắt đầu chuỗi mới tại ngày hiện tại.

Sau mỗi lần xử lý, nếu `current_length > longest_length` thì cập nhật kết quả tốt nhất. Dùng dấu `>` thay vì `>=` để khi hai chuỗi bằng độ dài, chuỗi xuất hiện sớm hơn được giữ lại.

Việc cập nhật kết quả sau mỗi ngày giúp xử lý chuỗi kéo dài tới ngày cuối: không cần chờ gặp một ngày giảm mới cập nhật kết quả.

## 3. Bảng chạy tay

Với dữ liệu:

`[12, 15, 15, 18, 21, 25, 20, 22, 30]`

Quy ước: `current` là độ dài chuỗi đang xét; `best` là độ dài chuỗi dài nhất.

| Ngày | Doanh thu | So sánh với ngày trước | current_length | current_start | longest_length | longest_start | comparisons |
|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | 12 | Chưa có ngày trước | 1 | 1 | 1 | 1 | 0 |
| 2 | 15 | 15 > 12 | 2 | 1 | 2 | 1 | 1 |
| 3 | 15 | 15 không > 15 | 1 | 3 | 2 | 1 | 2 |
| 4 | 18 | 18 > 15 | 2 | 3 | 2 | 1 | 3 |
| 5 | 21 | 21 > 18 | 3 | 3 | 3 | 3 | 4 |
| 6 | 25 | 25 > 21 | 4 | 3 | 4 | 3 | 5 |
| 7 | 20 | 20 không > 25 | 1 | 7 | 4 | 3 | 6 |
| 8 | 22 | 22 > 20 | 2 | 7 | 4 | 3 | 7 |
| 9 | 30 | 30 > 22 | 3 | 7 | 4 | 3 | 8 |

Kết quả cuối cùng: `(4, 3, 8)`. Chuỗi tăng dài nhất bắt đầu ngày 3 và kết thúc ngày 6.

## 4. Mã giả

```text
FUNCTION longest_growth_streak(revenues):
    IF revenues rỗng:
        RETURN (0, None, 0)

    current_length = 1
    current_start = 1
    longest_length = 1
    longest_start = 1
    comparisons = 0

    FOR i từ 1 đến độ dài revenues - 1:
        comparisons = comparisons + 1

        IF revenues[i] > revenues[i - 1]:
            current_length = current_length + 1
        ELSE:
            current_length = 1
            current_start = i + 1

        IF current_length > longest_length:
            longest_length = current_length
            longest_start = current_start

    RETURN (longest_length, longest_start, comparisons)
```

## 5. Mở rộng: chuỗi giảm liên tiếp dài nhất

Có thể tìm chuỗi giảm trong cùng một lượt duyệt. Khi so sánh hai ngày liền nhau:

- Nếu doanh thu ngày hiện tại lớn hơn ngày trước: cập nhật chuỗi tăng.
- Nếu doanh thu ngày hiện tại nhỏ hơn ngày trước: cập nhật chuỗi giảm.
- Nếu bằng nhau: ngắt cả chuỗi tăng và chuỗi giảm.

Cần bổ sung các biến theo dõi độ dài và ngày bắt đầu của chuỗi giảm hiện tại, cùng kết quả giảm dài nhất. Không cần duyệt thêm lượt thứ hai; mỗi cặp ngày vẫn chỉ cần một lần so sánh, sau đó có thể dùng nhánh `if/elif/else` để cập nhật hai loại chuỗi.

## 6. Độ phức tạp

### Thuật toán duyệt một lượt

- Thời gian: `O(n)` vì duyệt từ phần tử thứ hai đến phần tử cuối, thực hiện đúng `n - 1` lần so sánh.
- Bộ nhớ phụ: `O(1)` vì chỉ dùng một số biến đơn, không tạo list phụ.

Với 1.000 ngày, số lần so sánh là `1.000 - 1 = 999`.

### Cách xét mọi ngày bắt đầu

Nếu với mỗi ngày bắt đầu lại đếm tiếp khi doanh thu còn tăng, trường hợp doanh thu tăng đều có số lần so sánh:

`999 + 998 + ... + 2 + 1 = 999 × 1000 / 2 = 499.500`

Như vậy, với 1.000 ngày tăng đều:
- Cách xét mọi ngày bắt đầu: 499.500 lần so sánh.
- Cách duyệt một lượt: 999 lần so sánh.

Cách duyệt một lượt giảm số lần so sánh đáng kể và có độ phức tạp tuyến tính `O(n)`.
