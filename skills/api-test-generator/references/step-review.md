# Bước `review`: Duyệt S0 đến S4

Đầu ra: `<api>/01_design.md`.

Sinh viên quyết định mọi sửa đổi. AI soạn file theo quyết định của sinh viên, chỉ ra chỗ nghi ngờ khi được hỏi.

## Trước khi viết

- Bản AI S0 đến S5 đã commit (`git log -1 -- <api>/ai_raw/`). Chưa thì dừng, đưa lệnh commit.
- Sinh viên đã đọc bản AI và có danh sách sửa (sinh viên nói, hoặc ghi chú trong tin nhắn). AI không tự quyết sửa.
- Đọc lại `references/lessons.md`. Bài học `L-nn` nào chưa có trong dòng "Bài học đã có lúc sinh" của bản AI (bài học thêm sau khi sinh) thì rà bản AI theo bài học đó, báo sinh viên chỗ vi phạm. Sinh viên đồng ý sửa thì ghi vào bảng thay đổi (cột Căn cứ ghi mã `L-nn`); `ai_raw/` giữ nguyên.

## Nội dung

1. Đầu file: Feature, ngày duyệt, bản AI làm gốc (`ai_raw/s0_spec.md`, ..., ghi cả `_vN` nếu có).
2. Năm mục S0 đến S4, mỗi mục là bản **đầy đủ** sau duyệt (chép từ bản AI rồi sửa), giữ nguyên mã. Mục bị loại thì giữ dòng, gạch ngang (`~~EC-07~~`) và ghi "Loại, xem bảng thay đổi". Mục thêm mới đánh số tiếp (không chèn giữa).
3. Câu hỏi đã chốt: `CH-... | Sinh viên chọn | Lý do`; giả định giữ hay bỏ.
4. Bảng "Thay đổi so với bản AI" theo `rules.md` mục 7 và `assets/templates/changes_table.md`.
5. Ảnh khảo sát: Mỗi ảnh trong `survey/` một dòng: Endpoint, thấy gì, có khác đặc tả không (khác thì là ứng viên bug cho bước `bugs`, không đổi oracle).

## Sau duyệt

- Test case S5 trỏ về mục đã bị loại hoặc đổi: Không sửa S5 ở đây; ghi chú để bước `audit` xử lý.
- `check_tc.py changes <api>/01_design.md`, `format`.

Commit: `[<phạm vi>][gen] Review AI design steps S0 to S4`.
