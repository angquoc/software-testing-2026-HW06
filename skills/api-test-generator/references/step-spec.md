# Bước S0 `spec`: Trích đặc tả của feature

Đầu ra: `<api>/ai_raw/s0_spec.md`. Sinh viên thêm ảnh khảo sát vào `<api>/survey/`.

Mục đích: Đặc tả dạng văn xuôi không có cấu trúc (quyết định G1), nên bước này gom mọi câu đặc tả liên quan tới feature thành danh sách có mã. Các bước sau chỉ trỏ về mã ở đây, không đọc lại đặc tả một cách tùy ý.

## Đọc

- Đặc tả API: Mục của từng endpoint trong feature, mục quy tắc chung (xác thực, định dạng lỗi, mã status chung).
- SRS: Mục chức năng của FR, mục yêu cầu bảo mật, mục dữ liệu và tài khoản mẫu, mục quy tắc nghiệp vụ liên quan (ví dụ trạng thái đơn hàng).
- Không đọc mã nguồn, không gọi API.

## Hỏi trước khi viết

- Danh sách endpoint của feature đã có ở tài liệu dự án chưa? Chưa thì hỏi, không tự suy từ tên FR.
- Đặc tả và SRS mâu thuẫn nhau ở chỗ ảnh hưởng nhiều test case: Hỏi nguồn nào ưu tiên trước khi viết (thường SRS là yêu cầu, đặc tả API là cách hiện thực; dự án quyết).

## Nội dung bản AI

1. Endpoint: Bảng `EP-nn | Method | Path | Xác thực | Mô tả ngắn | Nguồn`.
2. Tham số: Mỗi endpoint một bảng `Tên | Vị trí (path / query / body / header) | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn`. Cột ràng buộc chỉ ghi điều đặc tả nói; không nói thì ghi "Không nêu".
3. Response đã định nghĩa: Mỗi endpoint `Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn`.
4. Quy tắc: `R-nn | Câu trích nguyên văn | Nguồn (file, mục) | Endpoint liên quan`. Gồm quy tắc nghiệp vụ, yêu cầu bảo mật liên quan, quy tắc chung áp dụng.
5. Đặc tả không nói: Bảng `Mã | Chỗ thiếu | Ảnh hưởng tới bước nào | Câu hỏi / giả định đề xuất`. Mỗi dòng có `CH-spec-nn` hoặc `GĐ-nn`.
6. Hướng dẫn khảo sát cho sinh viên: Mỗi endpoint một request tối thiểu (method, path, header, body mẫu hợp lệ) để sinh viên gọi thử trong Postman và chụp ảnh vào `survey/<EP>.png`. Ghi rõ: Ảnh khảo sát không dùng làm kết quả mong đợi.

## Sau khi giao

- Sinh viên chụp ảnh khảo sát. Nếu ảnh cho thấy hành vi khác đặc tả hoặc chỗ đặc tả không nói, sinh viên ghi vào `01_design.md` ở bước `review` (loại `Mơ hồ` hoặc `Thiếu`), không sửa `ai_raw/`.
- Commit: `[<phạm vi>][gen] Add AI spec extraction (AI draft)`; ảnh khảo sát commit riêng `[<phạm vi>][gen] Add endpoint survey screenshots`.
