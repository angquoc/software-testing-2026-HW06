# <FR> <tên feature>: Kết quả chạy

## 1. Lần chạy chính thức

- Lệnh: `<lệnh newman>`
- Giờ: <YYYY-MM-DD HH:MM> (lệnh shell)
- Hệ thống: <commit>, `http://localhost:<cổng>`, restart ngay trước khi chạy
- Report: `<thư mục report>/<tên>.html`, `<tên>.json`

## 2. Kết quả từng test case

<!-- Dán output của summarize_newman.py <report>.json --md -->

## 3. Test fail

| Mã | Kết quả mong đợi (căn cứ) | Thực tế | Phân loại | Issue |
|---|---|---|---|---|

Phân loại: Bug (hệ thống sai đặc tả), Test sai (sửa ở bước postman, chạy lại), Môi trường.

## 4. Số liệu

| Đã chạy | Pass | Fail | Bug |
|---|---|---|---|
