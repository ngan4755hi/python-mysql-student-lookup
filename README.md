Python – MySQL Student Lookup

1. Giới thiệu

Đây là kho mã nguồn phục vụ chuyên đề nghiên cứu ứng dụng Python và MySQL/MariaDB trong xây dựng chức năng tra cứu thông tin học sinh theo mã học sinh.

Dự án được tích hợp vào website Quản lý Thi đua – Nề nếp, sử dụng PHP làm giao diện và Flask API làm tầng xử lý nghiệp vụ.

2. Công nghệ sử dụng

Python 3.11

Flask

PyMySQL

PHP

MySQL/MariaDB

SQLAlchemy ORM

HTTP API và JSON

3. Kiến trúc hệ thống

Luồng xử lý:

Người dùng nhập mã học sinh trên giao diện PHP.

PHP gửi yêu cầu đến Flask API.

Flask xác thực API Key và kiểm tra dữ liệu đầu vào.

Flask sử dụng PyMySQL kết nối MySQL/MariaDB.

Cơ sở dữ liệu trả về thông tin học sinh.

Flask trả kết quả JSON cho PHP.

PHP hiển thị thông tin trên giao diện website.

4. Cấu trúc dự án
- `database/`: Cấu trúc cơ sở dữ liệu và dữ liệu mẫu giả lập.
- `flask_api/`: Mã nguồn xây dựng API tra cứu học sinh bằng Python Flask.
- `php_integration/`: Tài liệu tích hợp PHP với Flask API.
- `pymysql_examples/`: Ví dụ thao tác CRUD bằng PyMySQL.
- `sqlalchemy_examples/`: Ví dụ thao tác CRUD bằng SQLAlchemy ORM.
- `tests/`: Các bài kiểm thử API.
- `docs/`: Tài liệu mô tả kiến trúc và hướng dẫn dự án.
- `.env.example`: Tệp cấu hình môi trường mẫu.
- `.gitignore`: Danh sách tệp và thư mục không đưa lên GitHub.
- `requirements.txt`: Danh sách thư viện Python cần cài đặt.
- `README.md`: Tài liệu giới thiệu và hướng dẫn sử dụng dự án.

5. Hướng dẫn cài đặt

Bước 1. Tạo môi trường ảo

python -m venv .venv

Bước 2. Kích hoạt môi trường

Windows:

.venv\Scripts\activate

Bước 3. Cài đặt thư viện

pip install -r requirements.txt

Bước 4. Cấu hình biến môi trường

Thiết lập các biến kết nối cơ sở dữ liệu và API Key theo mẫu .env.example.

Bước 5. Chạy Flask

flask --app app run

Lưu ý: Cần cấu hình đúng đường dẫn thư mục và môi trường trước khi chạy.

6. Kiểm thử

Các chương trình kiểm thử được lưu trong thư mục tests/, phục vụ kiểm tra chức năng tra cứu, xác thực API Key và xử lý một số tình huống lỗi.

7. Bảo mật

Repository không chứa API Key, mật khẩu cơ sở dữ liệu hoặc dữ liệu cá nhân thật của học sinh.

8. Mục đích sử dụng

Mã nguồn được cung cấp nhằm phục vụ nghiên cứu, học tập, tham khảo và tái thực hiện các nội dung thực nghiệm trong báo cáo chuyên đề.
