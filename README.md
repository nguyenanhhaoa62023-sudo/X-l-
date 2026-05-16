# Hướng Dẫn Chạy Dự Án Nhận Dạng Biển Báo Giao Thông

Dự án này sử dụng mô hình CNN (Convolutional Neural Network) để nhận dạng 5 loại biển báo giao thông cơ bản. Dưới đây là các bước để cài đặt và chạy dự án trên Visual Studio Code (VS Code).

## 1. Yêu Cầu Hệ Thống
- Đã cài đặt **Python** (Phiên bản 3.8 trở lên).
- Đã cài đặt **VS Code**.

## 2. Các Bước Cài Đặt

### Bước 1: Mở thư mục dự án trong VS Code
1. Mở VS Code.
2. Chọn `File` -> `Open Folder...` và chọn thư mục `Bài tập lớn - XLA`.

### Bước 2: Tạo môi trường ảo (Khuyến nghị)
Mở Terminal trong VS Code (`Ctrl + `` hoặc `Terminal` -> `New Terminal`) và chạy lệnh:
```bash
python -m venv venv
```
Sau đó kích hoạt môi trường ảo:
- **Windows:** `.\venv\Scripts\activate`
- **macOS/Linux:** `source venv/bin/activate`

### Bước 3: Cài đặt các thư viện cần thiết
Chạy lệnh sau để cài đặt các thư viện từ file `requirements.txt`:
```bash
pip install -r requirements.txt
```

## 3. Cách Chạy Chương Trình

Dự án gồm 2 phần chính:

### Phần 1: Giao diện nhận dạng (Dành cho người dùng)
Để mở giao diện GUI và bắt đầu nhận dạng biển báo, chạy lệnh:
```bash
python Test/gui.py
```
**Cách sử dụng:**
1. Nhấn nút **"Tai anh len"** để chọn một hình ảnh biển báo từ máy tính.
2. Nhấn nút **"Nhan dang"** để xem kết quả dự đoán từ mô hình.

### Phần 2: Huấn luyện lại mô hình (Dành cho nhà phát triển)
Nếu bạn muốn huấn luyện lại mô hình với dữ liệu mới, chạy lệnh:
```bash
python Test/traffic_sign.py
```
Mô hình mới sẽ được lưu đè vào file `my_model.h5`.

## 4. Cấu Trúc Thư Mục
- `Test/`: Chứa các file mã nguồn chính.
    - `gui.py`: File chạy giao diện người dùng.
    - `traffic_sign.py`: File chứa logic huấn luyện mô hình.
    - `my_model.h5`: File mô hình đã được huấn luyện sẵn.
    - `Train/`: Thư mục chứa dữ liệu hình ảnh dùng để huấn luyện.
- `requirements.txt`: Danh sách các thư viện cần cài đặt.

## 5. Lưu ý
Nếu gặp lỗi về `tkinter`, hãy đảm bảo Python của bạn đã được cài đặt đầy đủ các thành phần (đặc biệt là trên Linux). Trên Windows, `tkinter` thường đi kèm sẵn với Python.
