# Bước `bugs`: Báo lỗi

Đầu ra: Issue trên repo nhóm (bình luận issue cũ hoặc tạo mới), `bugs/bug_report.md`.

## Đọc

README và template issue của repo nhóm (quy ước tiêu đề, label), danh sách issue (`gh issue list --repo <repo> --search "<từ khóa>" --state all`), `04_results.md`, report Newman.

## Đề xuất

1. Mỗi test fail phân loại "bug": Tìm issue cũ cùng hiện tượng (cùng endpoint, cùng quy tắc bị vi phạm).
2. Bảng: `Mã test case | Hiện tượng | Issue cũ (số) hoặc "Mới" | Hành động đề xuất (bình luận / tạo mới) | Severity đề xuất | Label`.
3. Nội dung mỗi issue mới hoặc bình luận (theo template repo nhóm):
   - Tiêu đề theo quy ước dự án.
   - Bước tái hiện: Request đầy đủ (method, URL `localhost`, header, body), có thể kèm lệnh `curl`.
   - Kết quả mong đợi, trích câu đặc tả; kết quả thực tế (status, body từ report).
   - Mã test case, tên report Newman, ảnh (report hoặc Postman).
   - Môi trường: Commit hệ thống, ngày chạy.
4. Giao cho sinh viên. Dừng.

## Đăng

- Chỉ sau khi sinh viên duyệt nội dung **và** cho phép đăng. Mỗi lệnh `gh issue create` / `gh issue comment` đưa sinh viên xem trước.
- Ảnh: `gh` không tải ảnh lên issue; sinh viên kéo thả ảnh trên giao diện web, hoặc ảnh đã commit trong repo được dẫn bằng link.

## `bugs/bug_report.md`

Bảng tổng: `Issue | Feature | Mã test case | Tóm tắt | Severity | Mới / bình luận`, cộng ảnh trang Issues.

Commit: `[<phạm vi>][bugs] Report bugs found by API tests`.
