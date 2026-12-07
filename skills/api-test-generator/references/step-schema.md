# Bước S4 `schema`: JSON Schema mong đợi

Đầu ra: `<api>/ai_raw/s4_schema.md`.

Mức phủ chốt ở G3: Mỗi endpoint với mỗi mã response trong đặc tả ít nhất 1 test case kiểm schema.

## Đọc

`ai_raw/s0_spec.md` (bảng response, body mẫu), `s1` đến `s3` (bản mới nhất), lessons.

## Hỏi trước khi viết

- Đặc tả chỉ có body mẫu, không có kiểu: Suy kiểu từ body mẫu (ghi `GĐ`) hay chỉ kiểm trường bắt buộc? Đề xuất: Suy kiểu từ body mẫu, đánh dấu `GĐ`.

## Nội dung bản AI

1. Danh sách: `SC-nn | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định`.
2. Mỗi `SC-nn` một khối JSON Schema (draft-07), ngay trước khối ghi `SC-nn: <METHOD> <path> <status>`.
   - `type`, `required` theo đặc tả; `properties` có kiểu, `format` (email, date-time) khi đặc tả nói.
   - Trường nhạy cảm SRS cấm lộ: Thêm `"not": { "required": ["password"] }` hoặc kiểm riêng ở test (ghi rõ chọn cách nào).
   - Mảng: `items` có schema của phần tử.
   - Không đặt `additionalProperties: false` trừ khi đặc tả liệt kê đủ mọi trường; nếu đặt thì ghi lý do.
   - Response lỗi đặc tả có định dạng chung (ví dụ `{ "error": "..." }`): Một schema lỗi dùng chung, mỗi mã status một `SC` trỏ về nó.
3. Mã response đặc tả không nêu nhưng các bước trước dùng (ví dụ 401, 403 từ S3): Ghi `SC` với schema lỗi giả định, đánh dấu `GĐ`.
4. Tóm tắt: Số `SC`, số `SC` dựa trên giả định.

## Kiểm

`check_tc.py format ai_raw/s4_schema.md` (kiểm cả khối JSON phân tích được).

Commit: `[<phạm vi>][gen] Add AI response schemas (AI draft)`.
