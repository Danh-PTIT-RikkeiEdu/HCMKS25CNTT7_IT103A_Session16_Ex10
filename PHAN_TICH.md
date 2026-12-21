# Phân tích và thiết kế: báo cáo bán chạy FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem báo cáo | Không nhập | Dòng top máy theo số lượng giảm dần, cùng số theo mã; sau đó là các dòng bỏ qua | Rỗng in Chưa có dòng bán; giữ nguyên chữ thường/hoa thành in hoa; dòng hỏng in đúng số dòng đếm từ 1 |
| 2. Thêm dòng bán | Mã mẫu máy (str), số lượng (str) | Đã thêm dòng <k> | Dòng sai vẫn được thêm, báo cáo sẽ bỏ qua khi tổng hợp |
| 3. Đo bản cũ và bản mới | Không nhập | Bảng thời gian (ms) với n = 500, 1000, 2000 | Không có |
| 4. Thoát | Không nhập | Tạm biệt! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo danh sách bán mẫu từ make_sales().
2. Lặp vô hạn: in menu chính, đọc lựa chọn 1-4 bằng match case.
3. Gọi chức năng tương ứng: xem báo cáo (sales_report), thêm dòng bán, đo benchmark hoặc thoát.
4. Nếu nhập sai lựa chọn menu thì báo lỗi và quay lại hỏi tiếp.

## 3. Vì sao slow_report chậm

- List units mở rộng mỗi máy thành một phần tử nên tốn O(U) bộ nhớ phụ (U là tổng số máy bán ra, U lớn hơn rất nhiều so với số dòng n).
- Đoạn chậm nhất: vòng lặp for m in units (chạy U lần), mỗi lần lại dò rows (O(m)) và gọi units.count(m) (O(U)) nên tốn tới O(U^2 + U*m).
- Đoạn Bubble sort tốn thêm O(m^2) với m là số mẫu máy khác nhau.

## 4. Thiết kế sales_report và vì sao cùng kết quả

- Lưu trực tiếp tổng số lượng từng mẫu vào một dict counts trong một lượt duyệt n dòng (O(n)), bỏ hoàn toàn list units.
- Đưa các cặp [mã, tổng] từ counts vào list rows (độ dài m), rồi xếp bằng sắp xếp chèn theo cặp (-tổng, mã) tốn O(m^2). Tổng thời gian là O(n + m^2), với m nhỏ (như 200 mẫu) thì gần như O(n).
- Kết quả giống hệt slow_report vì vẫn chuẩn hóa mã bằng strip().upper(), kiểm tra mã trống và số lượng bằng đúng quy tắc cũ để tạo skipped đúng thứ tự dòng 1..n, và dùng đúng khóa so sánh (-số lượng, mã) khi sắp xếp.

## 5. Bảng số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 500 | 2.9 | 0.3 |
| 1000 | 6.1 | 0.4 |
| 2000 | 12.5 | 0.9 |

Phiên bản Python, máy đo: Python 3.15.2, MSI GF65

## 6. Nghiên cứu mở rộng: collections.Counter

- collections.Counter dùng để đếm nhanh số lần/số lượng, phương thức most_common() sắp xếp theo số lượng giảm dần. Tuy nhiên khi hai mẫu có cùng số lượng, most_common() giữ theo thứ tự xuất hiện trước trong dict chứ không tự sắp xếp theo mã chữ cái.
- Kết quả nghien_cuu.py:
  - Trên dữ liệu mẫu, most_common() ra IP15-128, SS-A55, OPPO-A3 (sai thứ tự chữ của OPPO-A3 và SS-A55), còn khi kết hợp sorted(counts.items(), key=(-count, model)) thì khớp hoàn toàn với sales_report.
  - Trên 200.000 dòng: sales_report mất 0.0713 giây, Counter + sorted mất 0.0798 giây.

Nguồn đã đọc:

1. Google AI
