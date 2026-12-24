# Dự án tra cứu học sinh bằng Python – MySQL (Bản minh họa)

Đây là kho mã nguồn minh họa tập trung vào chức năng tra cứu thông tin học sinh, sử dụng PHP, Flask, PyMySQL và hệ quản trị cơ sở dữ liệu MySQL/MariaDB.

## Nội dung dự án

- `database/`: Chứa cấu trúc cơ sở dữ liệu gồm 9 bảng được lựa chọn phục vụ chức năng tra cứu và dữ liệu mẫu giả lập.
- `pymysql_examples/`: Minh họa các thao tác CRUD (Thêm, Đọc, Cập nhật, Xóa) bằng PyMySQL với các câu lệnh SQL có tham số.
- `sqlalchemy_examples/`: Minh họa các thao tác CRUD sử dụng SQLAlchemy ORM.
- `tests/`: Chứa các bài kiểm thử cơ bản qua HTTP đối với API tra cứu học sinh bằng Flask.
- `php_integration/`: Chứa tài liệu hướng dẫn tích hợp mã PHP đã được xử lý an toàn.

## Hướng dẫn cài đặt và chạy thử

1. Tạo một cơ sở dữ liệu MySQL/MariaDB cục bộ dùng riêng cho mục đích thử nghiệm.
2. Chạy lần lượt hai tệp `database/schema.sql` và `database/sample_data.sql` để khởi tạo cấu trúc bảng và nạp dữ liệu mẫu.
3. Tạo môi trường ảo Python và cài đặt các thư viện cần thiết bằng lệnh:

   `pip install -r requirements.txt`

4. Sao chép tệp `.env.example` thành `.env`, sau đó điền thông tin tài khoản kết nối cơ sở dữ liệu dùng cho môi trường thử nghiệm cục bộ.
5. Chạy các ví dụ CRUD từ thư mục gốc của dự án.
6. Khởi chạy Flask API riêng biệt, sau đó thực hiện kiểm thử bằng lệnh:

   `python -m unittest discover -s tests -v`

## Các trường hợp dữ liệu minh họa

- `DEMO1001`: Học sinh không có dữ liệu vi phạm.
- `DEMO1002`: Học sinh có 3 bản ghi vi phạm được tạo giả lập.

Các mã học sinh và dữ liệu vi phạm trong phần này chỉ phục vụ mục đích minh họa, không phải dữ liệu thực tế.

## Lưu ý quan trọng

Đây là bộ mã nguồn minh họa được trích chọn từ một phần chức năng của hệ thống, không phải bản sao lưu đầy đủ của hệ thống đang vận hành.

Không được đưa lên GitHub các dữ liệu học sinh thực tế, thông tin cá nhân, mã băm mật khẩu tài khoản, khóa API hoặc mật khẩu truy cập môi trường sản xuất.

Trước khi mô tả bộ mã nguồn này là phiên bản sẵn sàng triển khai trong môi trường thực tế, cần kiểm tra và đối chiếu lại cấu trúc dữ liệu, các ràng buộc của cơ sở dữ liệu và định dạng phản hồi của Flask API với ứng dụng đang được triển khai.
