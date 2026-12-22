# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy và cách xử lý |
|---|---|---|---|
| Xem sản phẩm | Chọn Selection, Bubble hoặc Insertion sort | Bản sao danh sách theo giá tăng dần, cùng giá theo mã; in số phép so sánh | Cùng giá 690: DMX101 đứng trước DMX102; danh sách gốc không đổi |
| Thêm sản phẩm | Mã, tên, giá (nghìn đồng) | Thêm [mã, tên, giá]; chuẩn hóa mã chữ hoa | Mã sai định dạng/trùng, tên trống, giá không phải số nguyên hoặc ngoài 10..100000: báo lỗi, không thay đổi danh sách |
| Đo thời gian | Không cần nhập; n = 500, 1000, 2000 | Bảng thời gian của ba thuật toán, đơn vị ms | Dữ liệu ngẫu nhiên tạo trước khi đo; mỗi thuật toán nhận cùng dữ liệu gốc và tự xếp bản sao |
| Thoát | Chọn 4 | In Tạm biệt! và kết thúc | Lựa chọn menu chính sai thì báo lỗi và quay lại menu |

### Quy tắc kiểm tra dữ liệu

- Mã sau khi bỏ khoảng trắng và chuyển chữ hoa phải khớp DMX theo sau đúng 3 chữ số.
- Mã không phân biệt hoa thường; mã trùng bị từ chối.
- Tên sản phẩm sau khi bỏ khoảng trắng không được rỗng.
- Giá phải gồm chữ số nguyên và nằm trong khoảng 10 đến 100000 (nghìn đồng). Giá thập phân, âm, chữ hoặc ngoài khoảng đều không hợp lệ.
- Các lỗi nghiệp vụ được ném dưới dạng ValueError; giao diện bắt lỗi và in Lỗi: <thông báo>.
- Hàm nghiệp vụ không gọi input() hoặc print().

## 2. Luồng chương trình

1. Khởi tạo danh sách sản phẩm bằng make_products().
2. In menu chính và đọc lựa chọn.
3. Nếu chọn xem sản phẩm, in menu phụ, kiểm tra lựa chọn từ 1 đến 3, gọi sort_products() với thuật toán tương ứng, in danh sách và số phép so sánh.
4. Nếu chọn thêm sản phẩm, nhận mã, tên, giá; gọi add_product(). Nếu có lỗi, in thông báo và tiếp tục menu.
5. Nếu chọn đo thời gian, gọi bench([500, 1000, 2000]), in bảng thời gian ba thuật toán.
6. Nếu chọn thoát, in Tạm biệt! và dừng vòng lặp.
7. Lựa chọn menu không hợp lệ chỉ in thông báo, không làm chương trình dừng.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu:

| Mã | Tên | Giá |
|---|---|---:|
| DMX104 | Nồi cơm điện | 1290 |
| DMX101 | Quạt đứng | 690 |
| DMX107 | Máy xay sinh tố | 890 |
| DMX102 | Bàn ủi hơi nước | 690 |
| DMX110 | Lò vi sóng | 2190 |

Thứ tự đúng theo giá rồi theo mã: **DMX101, DMX102, DMX107, DMX104, DMX110**.

### Selection sort: 10 phép so sánh

Với 5 phần tử, Selection sort luôn quét toàn bộ phần chưa xếp:
- Lượt 1: 4 so sánh, chọn DMX101.
- Lượt 2: 3 so sánh, chọn DMX102.
- Lượt 3: 2 so sánh, chọn DMX107.
- Lượt 4: 1 so sánh, phần tử còn lại tự ở đúng vị trí.

Tổng: 4 + 3 + 2 + 1 = **10**.

### Bubble sort: 9 phép so sánh

- Lượt 1: so 4 cặp, đưa DMX104 dần về cuối; danh sách thành DMX101, DMX104, DMX102, DMX107, DMX110.
- Lượt 2: so 3 cặp, đổi DMX104 và DMX102; danh sách thành DMX101, DMX102, DMX104, DMX107, DMX110.
- Lượt 3: so 2 cặp, không đổi chỗ. Cờ dừng sớm được bật.

Tổng: 4 + 3 + 2 = **9**.

### Insertion sort: 7 phép so sánh

- Chèn DMX101 vào trước DMX104: 1 so sánh.
- Chèn DMX107 vào giữa DMX101 và DMX104 sau khi so với DMX104 rồi DMX101: 2 so sánh.
- Chèn DMX102: so với DMX104, DMX107 và DMX101: 3 so sánh.
- Chèn DMX110: 1 so sánh với DMX104.

Tổng: 1 + 2 + 3 + 1 = **7**.

| Thuật toán | Số phép so sánh |
|---|---:|
| Selection sort | 10 |
| Bubble sort có cờ | 9 |
| Insertion sort | 7 |

## 4. Bảng số đo trên môi trường thực thi

Bảng dưới được tạo bằng timeit, mỗi thuật toán chạy một lần trên bản sao của cùng dữ liệu ngẫu nhiên. Số đo thực tế phụ thuộc CPU, hệ điều hành và phiên bản Python; chạy lại python main.py và chọn chức năng 3 để lấy số đo trên máy nộp bài.

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---:|---:|---:|---:|
| 500 | 41.9 | 47.5 | 25.3 |
| 1000 | 155.1 | 219.4 | 140.2 |
| 2000 | 736.4 | 801.5 | 386.3 |

**Phiên bản Python, máy đo:** Python 3.13.5, môi trường thực thi Linux của phiên làm việc này. Đây là số đo tham khảo; máy của anh có thể cho kết quả khác.

### Nhận xét khi n tăng gấp đôi

Tỷ lệ thời gian khi n gấp đôi trong lần đo này:
- Selection sort: 3.70 lần (500→1000), 4.75 lần (1000→2000).
- Bubble sort: 4.62 lần, 3.65 lần.
- Insertion sort: 5.53 lần, 2.75 lần.

Các thuật toán có xu hướng tăng gần bậc hai trên dữ liệu ngẫu nhiên, nhưng số đo thực tế dao động do thời gian chạy ngắn, chi phí hệ thống và đặc điểm dữ liệu. Insertion sort cũng phụ thuộc mạnh vào mức độ có thứ tự ban đầu.

Số phép so sánh là thước đo tốt hơn thời gian khi so sánh thuật toán vì nó phản ánh lượng công việc thuật toán thực hiện, không bị ảnh hưởng trực tiếp bởi tốc độ CPU, tải hệ thống, bộ nhớ hay môi trường chạy. Thời gian thực nghiệm vẫn hữu ích để đánh giá hiệu năng thực tế trên một máy cụ thể.

## 5. Bảo đảm triển khai

- Cả ba thuật toán dùng cùng quy tắc so sánh: (giá, mã).
- Mỗi lần gọi sort_products() tạo bản sao từng sản phẩm; không sửa danh sách gốc.
- Selection sort đếm mỗi lần so sản phẩm để tìm phần tử nhỏ nhất.
- Bubble sort đếm mỗi lần so hai phần tử kề nhau, kể cả lượt cuối không đổi chỗ.
- Insertion sort đếm mỗi lần so sản phẩm đang chèn với phần tử phía trước; không đếm điều kiện chỉ số.
- Không dùng sort() hoặc sorted().
- Dữ liệu benchmark được tạo bằng random.Random(5) trước khi gọi timeit; thời gian chỉ tính phần sắp xếp.
