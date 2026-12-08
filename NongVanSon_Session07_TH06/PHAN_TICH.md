# PHAN TICH - SSI Price Lab CLI

## 1. Phân tích Input/Output

| Chức năng | Input | Output khi bình thường | Trường hợp đặc biệt / lỗi |
|---|---|---|---|
| 1. Thêm giá | List prices và chuỗi giá người dùng nhập | Thêm giá vào cuối list, trả về số phiên mới; menu in "Đã thêm phiên <n>." | Giá không phải số nguyên hoặc ngoài khoảng 1.000–10.000.000: báo "Giá phải là số nguyên từ 1.000 đến 10.000.000"; không thay đổi list. |
| 2. Xem k phiên | List giá và số nguyên dương k | Lấy k giá cuối theo thứ tự cũ đến mới; tính sum / số lượng, làm tròn xuống bằng //; in từng giá và trung bình | Nếu k lớn hơn số phiên thì lấy tất cả. List rỗng trả ([], None). k không phải số nguyên dương: báo "Số phiên phải là số nguyên dương". |
| 3. Mua bán tốt nhất | List giá, phiên cũ đứng trước | Trả (phiên_mua, phiên_bán, lãi); menu định dạng tiền và in kết quả | Chỉ xét bán ở phiên sau phiên mua. List rỗng, một phần tử hoặc giá giảm dần trả None; menu in "Không có cách mua bán nào có lãi.". Khi bằng lãi, giữ phương án được tìm thấy trước: bán sớm hơn, rồi mua sớm hơn. |
| 4. Đo hiệu năng | Các kích thước n, số lần đo number | Sinh list giá, dùng timeit đo thời gian trung bình của best_trade (ms), lấy sys.getsizeof của list; trả các bộ (n, ms, byte) | Kích thước cần đo trong menu là 50.000, 100.000 và 200.000. Tỉ lệ thời gian được tính so với dòng trước. |
| 5. Thoát | Lựa chọn 5 | In "Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!" và kết thúc vòng lặp | Lựa chọn menu khác 1–5: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." rồi hiện lại menu. |

## 2. Luồng chương trình

1. Tạo list giá ban đầu bằng make_prices().
2. In menu và đọc lựa chọn.
3. Nếu chọn 1, đọc giá, gọi add_price; nếu sai thì bắt ValueError, in lỗi và tiếp tục menu.
4. Nếu chọn 2, đọc k, kiểm tra là số nguyên dương, gọi recent_average; in các giá cuối và trung bình làm tròn xuống.
5. Nếu chọn 3, gọi best_trade; nếu kết quả là None thì in không có cách mua bán có lãi, nếu có thì in phiên mua, phiên bán và tiền lãi.
6. Nếu chọn 4, gọi benchmark với ba kích thước và in thời gian, tỉ lệ tăng, kích thước list.
7. Nếu chọn 5, in lời nhắc và thoát. Lựa chọn sai chỉ báo lỗi, không làm chương trình dừng.

## 3. Thuật toán best_trade

### Cách thử mọi cặp

Với mỗi phiên bán b, thử tất cả phiên mua a đứng trước b, tính prices[b] - prices[a], rồi giữ lãi lớn nhất. Số cặp phải xét là:

\[
\frac{n(n-1)}{2}
\]

Do đó thời gian là **O(n²)**, bộ nhớ phụ **O(1)**. Với 500.000 phiên có 124.999.750.000 cặp. Nếu mỗi cặp chỉ mất 1 micro giây thì đã cần khoảng 125.000 giây, tương đương gần 34,7 giờ; vòng lặp Python thực tế có thể còn lâu hơn.

### Cách một lượt duyệt

Chỉ cần giữ ba thông tin: giá thấp nhất đã gặp (min_price), số phiên của giá thấp nhất (min_index) và phương án lãi tốt nhất (best). Với mỗi phiên hiện tại:

1. Tính lãi nếu mua ở giá thấp nhất trước đó và bán ở phiên hiện tại.
2. Chỉ cập nhật best nếu lãi dương và lớn hơn lãi tốt nhất đang có.
3. Nếu giá hiện tại thấp hơn min_price, cập nhật giá thấp nhất và phiên mua.

Giá thấp nhất chỉ được cập nhật sau khi tính lãi nên phiên bán luôn nằm sau phiên mua. Chỉ dùng dấu > khi cập nhật best và min_price, vì vậy khi bằng nhau sẽ giữ phiên bán sớm nhất và phiên mua sớm nhất. Thời gian **O(n)**, bộ nhớ phụ **O(1)**.

### Chạy tay trên 10 phiên mẫu

Giá mẫu: 97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500.

| Phiên vừa xét | Giá phiên | Giá thấp nhất đến hiện tại | Phiên mua ứng viên | Lãi tốt nhất đến hiện tại |
|---:|---:|---:|---:|---:|
| 1 | 97.500 | 97.500 | 1 | Chưa có |
| 2 | 98.200 | 97.500 | 1 | 700 (mua 1, bán 2) |
| 3 | 96.800 | 96.800 | 3 | 700 (mua 1, bán 2) |
| 4 | 95.400 | 95.400 | 4 | 700 (mua 1, bán 2) |
| 5 | 99.100 | 95.400 | 4 | 3.700 (mua 4, bán 5) |
| 6 | 101.300 | 95.400 | 4 | 5.900 (mua 4, bán 6) |
| 7 | 100.200 | 95.400 | 4 | 5.900 (mua 4, bán 6) |
| 8 | 102.800 | 95.400 | 4 | 7.400 (mua 4, bán 8) |
| 9 | 101.900 | 95.400 | 4 | 7.400 (mua 4, bán 8) |
| 10 | 103.500 | 95.400 | 4 | 8.100 (mua 4, bán 10) |

Kết quả cuối: "Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu."

## 4. Đo hiệu năng

Đo trên môi trường Python của máy thực hiện bài, dùng benchmark((50000, 100000, 200000), number=10). Thời gian là trung bình mỗi lần gọi best_trade; kết quả có thể thay đổi theo CPU và tải máy.

| n | best_trade (ms) | Tỉ lệ thời gian so với n trước | getsizeof list giá (byte) | Tỉ lệ kích thước so với n trước |
|---:|---:|---:|---:|---:|
| 50.000 | 3,95 | — | 444.376 | — |
| 100.000 | 8,38 | x2,1 | 800.984 | x1,8 |
| 200.000 | 16,31 | x1,9 | 1.624.056 | x2,0 |

Khi n tăng gấp đôi, thời gian tăng xấp xỉ gấp đôi, phù hợp với thuật toán O(n). Kích thước list cũng tăng gần gấp đôi. Đoạn kiểm tra 500.000 phiên chạy trong khoảng 0,04 giây trên lần đo này, nhỏ hơn giới hạn 1 giây.

sys.getsizeof(prices) chỉ đo kích thước trực tiếp của đối tượng list, chủ yếu là vùng chứa các tham chiếu đến phần tử. Nó **không cộng kích thước bộ nhớ của từng số nguyên** được list tham chiếu đến. Vì vậy đây không phải tổng bộ nhớ mà toàn bộ list và các phần tử đang sử dụng.

## 5. Kiểm thử

Chạy lệnh python kiem_tra.py: **7/7 mục đạt**. Các mục gồm giá mẫu, trường hợp cùng lãi và 300 dãy ngẫu nhiên, 500.000 phiên trong 1 giây, xem k phiên, thêm giá và dữ liệu sai, benchmark, và chạy tự động menu với các lựa chọn hợp lệ/không hợp lệ.
