# Bước `extend`: Test case AI bỏ sót

Đầu ra: `<api>/03_extend.md`.

Sinh viên nghĩ ra test case; AI soạn file theo ý sinh viên. Số tối thiểu theo dự án (mặc định 5), ưu tiên bảo mật và chuyển trạng thái.

## Trước khi viết

- Sinh viên nêu ý tưởng (tin nhắn). AI có thể gợi ý **hướng** để sinh viên tự xét (ví dụ "đã có BOLA cho GET chưa?") nhưng không viết test case khi sinh viên chưa chọn.
- Kiểm trùng với bộ sau audit (`02_audit.md`).

## Nội dung

Bảng đủ cột như `rules.md` mục 6, mã nhóm `E` (`FR01-E-01`), cộng 2 cột:

- Vì sao AI bỏ sót: `Prompt`, `Giới hạn model` hoặc `Đặc thù API`, kèm giải thích ngắn.
- Nguồn ý tưởng: Ví dụ bài cũ của nhóm, OWASP, đọc kỹ SRS mục ..., ảnh khảo sát.

Cột "Truy vết" trỏ về mục thiết kế ở `01_design.md`; test case phủ mục mới thì thêm mục đó vào `01_design.md` (dòng mới trong bảng thay đổi, loại `Thiếu`).

Kiểm: `check_tc.py extend <api> --min <n>`, `coverage <api> --final`, `format`.

Commit: `[<phạm vi>][extend] Add test cases the AI missed`.
