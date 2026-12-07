# Bước `audit`: Gắn nhãn test case AI sinh

Đầu ra: `<api>/02_audit.md`.

Người đề xuất nhãn **không** phải phiên đã sinh test case (để không tự chấm bài mình). Dự án quyết ai đề xuất (ví dụ phiên điều phối); sinh viên chốt từng dòng.

## Nhãn

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc không có trong đặc tả, trùng test case khác, hoặc không thực hiện được với API. Sửa lại thành test case đúng, hoặc loại.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu cụ thể, assertion (status, body, schema, tác dụng phụ) hoặc truy vết. Bổ sung.

## Đề xuất

1. Đọc: `ai_raw/s5_testcases.md`, `01_design.md`, đặc tả, SRS, và nguồn dự án cho phép ở bước này (ví dụ bài cũ của nhóm). Không đọc mã nguồn hệ thống: Nhãn phải dựa trên đặc tả.
2. Mỗi test case một dòng: `Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa`. Cột "SV chốt", "Lý do SV" để trống.
   - Lý do cụ thể: Trích câu đặc tả bị trái, chỉ ra thiếu gì.
   - Bản sửa: Với INVALID sửa được và INCOMPLETE, ghi bản sửa đầy đủ ở mục "Bản sửa" cuối file (bảng đủ cột theo `rules.md` mục 6, giữ mã cũ); ô này ghi "Xem bản sửa". INVALID loại thì ghi "Loại: <lý do>".
   - Test case trỏ về mục đã bị loại ở `01_design.md`: Thường INVALID hoặc INCOMPLETE tùy mục thay thế.
3. Giao cho sinh viên. Dừng.

## Sinh viên chốt

- Điền "SV chốt" mọi dòng. Đổi nhãn so với đề xuất thì ghi lý do.
- Có thể sửa bản sửa.
- Điều cần làm ở bước `postman` mà không đổi nhãn (lỗi gõ, thứ tự chạy, assertion phụ) ghi ở mục "Ghi chú cho bước `postman`" cuối file.

## Cuối file

- Bảng đếm: VALID, INVALID (sửa / loại), INCOMPLETE, tổng; số dòng sinh viên đổi nhãn. Lấy từ `check_tc.py audit <api>`.
- Tổng hợp loại lỗi của AI (để dùng cho AI Critique): Nhóm lỗi, số test case, ví dụ.

## Bài học (G6)

Sau khi sinh viên chốt: Rút bài học **chung** từ các lỗi lặp lại, đề xuất dòng `L-nn` cho `lessons.md` mục "Rút từ lần làm thật". Sinh viên duyệt rồi mới ghi vào skill (commit riêng `[skill] ...`). Không ghi bug cụ thể, tên trường, mã lỗi của hệ thống.

Kiểm: `check_tc.py audit <api>`, `format`.

Commit: `[<phạm vi>][audit] Label and correct AI test cases`.
