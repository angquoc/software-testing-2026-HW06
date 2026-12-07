# Bước S3 `security`: Ma trận bảo mật

Đầu ra: `<api>/ai_raw/s3_security.md`.

Căn cứ kỹ thuật: Slide S11.1 Security Testing, slide API Testing, OWASP API Security Top 10 (2023). Mức phủ chốt ở G3: Ma trận endpoint × (yêu cầu bảo mật của SRS cộng mục OWASP API Top 10 (2023) liên quan); mỗi ô áp dụng được (`SX`) ít nhất 1 test case, ô không áp dụng ghi lý do.

## Đọc

`ai_raw/s0_spec.md` (các `R` về bảo mật), `s1`, `s2` (bản mới nhất), lessons.

## Hỏi trước khi viết

- SRS không có danh sách yêu cầu bảo mật đánh mã: Dùng OWASP API Top 10 làm cột chính? Hỏi trước, vì đổi cấu trúc ma trận.

## Nội dung bản AI

1. Yêu cầu bảo mật: `Mã (theo SRS, ví dụ SEC-01) | Nội dung trích | Nguồn`. Thêm các mục OWASP API Top 10 2023 liên quan tới API REST có xác thực:
   - API1 Broken Object Level Authorization (BOLA, IDOR): Đổi id trong path, query hoặc body sang tài nguyên của người khác.
   - API2 Broken Authentication: Không token, token sai định dạng, token giả, token hết hạn (khi tạo được), đăng nhập sai nhiều lần (nếu SRS có khóa).
   - API3 Broken Object Property Level Authorization: Gửi kèm trường không được phép (`role`, `isAdmin`, `price`, `userId`, `status`); response lộ trường nhạy cảm (mật khẩu, hash, token người khác).
   - API4 Unrestricted Resource Consumption: Chỉ khi đặc tả có giới hạn (phân trang, số lượng tối đa, kích thước body).
   - API5 Broken Function Level Authorization: User gọi API admin; method không được phép.
   - Injection (OWASP Top 10 A03): SQL, NoSQL injection ở tham số chuỗi, path, query.
   Mục không liên quan tới feature thì bỏ, kèm một câu lý do.
2. Ma trận: Hàng là endpoint (`EP-nn`), cột là yêu cầu bảo mật. Ô ghi `SX-nn` (áp dụng) hoặc `N/A: <lý do ngắn>`.
3. Chi tiết: `SX-nn | Endpoint | Yêu cầu | Kiểu tấn công | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ`.
   - BOLA cần 2 tài khoản cùng quyền: Ghi rõ tiền điều kiện tạo tài khoản thứ hai.
   - Mass assignment: Kiểm cả response và tác dụng phụ (đọc lại tài nguyên xem trường cấm có bị ghi không).
   - Kết quả mong đợi khi đặc tả không nói mã (401 hay 403, 400 hay 422): `GĐ` kèm lý do (RFC 9110: 401 khi chưa xác thực, 403 khi đã xác thực nhưng không có quyền).
4. Tóm tắt: Số ô áp dụng, số `N/A`.

## Kiểm

`check_tc.py format ai_raw/s3_security.md`. Mỗi ô ma trận có `SX` hoặc `N/A` kèm lý do.

Commit: `[<phạm vi>][gen] Add AI security test matrix (AI draft)`.
