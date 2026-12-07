# FR-01 Đăng ký tài khoản S1: Phân hoạch miền và giá trị biên (bản AI)

- Bước: `s1_domain`
- Feature: FR-01, endpoint `POST /api/register` (EP-01)
- Thời gian tạo: 2026-12-07 14:31 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: `ai_raw/s0_spec.md` (commit `f9c16d4`); slide `S04_Domain Testing` (trang 3 bốn bước, trang 8 đến 11 cách chọn lớp, trang 21 chọn test case, trang 26 giá trị biên); quyết định của sinh viên cho CH-spec-01 đến CH-spec-10 (chọn hết phương án đề xuất, 07/12/2026)
- Bài học đã có lúc sinh (G6): Không
- Đã sửa trước khi giao: Không

## Quyết định từ S0 áp dụng ở bước này

| Câu hỏi | Phương án chốt | Hệ quả trong S1 |
|---|---|---|
| CH-spec-01 | b | Không có biến Xác nhận mật khẩu. R-05 ngoài phạm vi API |
| CH-spec-02 | c | Lớp không hợp lệ mong đợi một mã 4xx (không 2xx, không 5xx) và không tạo tài khoản |
| CH-spec-03 | a | Không có biên trên cho độ dài. Mỗi trường chuỗi có một lớp "chuỗi rất dài", chỉ kiểm không 5xx |
| CH-spec-04 | a | `name` toàn khoảng trắng là lớp không hợp lệ |
| CH-spec-05 | a | Ký tự đặc biệt chỉ gồm 7 ký tự của R-04; mật khẩu chỉ có `#` là lớp không hợp lệ |
| CH-spec-06 | a | Email trùng khác hoa thường là lớp không hợp lệ |
| CH-spec-07 | a | Định dạng email theo tập tối thiểu: Đúng một `@`, hai phần không rỗng, phần sau có dấu chấm, không khoảng trắng |
| CH-spec-08 | c | Trường thừa (`role`) xét ở S3, không ở S1 |
| CH-spec-09 | b | `name` chứa HTML xét ở S3, không ở S1 |
| CH-spec-10 | a | Không có ở S1 |

## Giả định

Không có giả định mới. Bước này dùng GĐ-01 đến GĐ-10 của S0.

## Câu hỏi cho sinh viên

Không có câu hỏi mới.

## Nội dung

### Quy ước kết quả mong đợi

Hai kết quả dưới đây lặp lại ở nhiều lớp, nên đặt tên để bảng ngắn gọn.

- KQ-NHẬN: Status 200; body có `message` bằng `User registered successfully` và `id` là số nguyên dương, không có mật khẩu (R-08, GĐ-07); tài khoản được tạo: Đăng nhập EP-02 bằng email và mật khẩu vừa gửi trả 200 có `token` (R-11), EP-04 với token đó trả `name` đúng như đã gửi.
- KQ-TỪCHỐI: Status thuộc 4xx, không phải 2xx hay 5xx (CH-spec-02 phương án c, GĐ-03); không tạo tài khoản: Đăng nhập EP-02 bằng email và mật khẩu vừa gửi không thành công (GĐ-01). Lớp mà request không có email dùng được để đăng nhập (thiếu, null, sai kiểu) thì kiểm qua EP-03: Không có tài khoản nào mang `name` đã gửi (`name` có phần thay đổi theo lượt chạy).

Giá trị có `<ts>` là phần thay đổi theo lượt chạy (ví dụ timestamp), để email không trùng giữa các lượt.

### 1. Biến

| Mã | Tên | Endpoint | Vị trí | Loại | Kiểu | Miền theo đặc tả | Nguồn |
|---|---|---|---|---|---|---|---|
| V-01 | `name` | EP-01 | body | input | Chuỗi (GĐ-05) | Bắt buộc, không rỗng (GĐ-04); không nêu độ dài tối đa, không giới hạn ký tự (GĐ-10) | R-01, R-07 |
| V-02 | `email` (định dạng) | EP-01 | body | input | Chuỗi (GĐ-05) | Bắt buộc; định dạng `user@domain.com` theo tập tối thiểu của CH-spec-07; không nêu độ dài tối đa | R-01, R-02, R-07 |
| V-03 | `password` | EP-01 | body | input | Chuỗi (GĐ-05) | Bắt buộc; độ dài từ 8, không có trần; ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số (GĐ-09), 1 ký tự trong `@ $ ! % * ? &` | R-01, R-04, R-07 |
| V-04 | Định dạng body và `Content-Type` | EP-01 | header, body | input | JSON | Body JSON (GĐ-08) | R-07, GĐ-08 |
| V-05 | `Authorization` | EP-01 | header | input (ngầm) | `Bearer <token>` | Không yêu cầu (GĐ-02). Các lớp có token (user, admin, sai) phân tích ở S2 theo trạng thái phiên | GĐ-02 |
| V-06 | Email đã tồn tại trong hệ thống hay chưa | EP-01 | Dữ liệu đã có | input (ngầm) | Trạng thái dữ liệu | Email phải là duy nhất; email có sẵn: `test@eshop.com`, `admin@eshop.com` | R-03, R-09 |
| V-07 | Response của EP-01 (status, body) | EP-01 | response | output | JSON | 200 với body R-08; lỗi: 4xx (CH-spec-02) | R-08, GĐ-07 |
| V-08 | Tài khoản sau request (tác dụng phụ) | EP-02, EP-03, EP-04 | Dữ liệu hệ thống | output | Có / không có tài khoản | Đăng ký thành công thì đăng nhập được; bị từ chối thì không có tài khoản | R-06, R-11, GĐ-01 |

### 2. Lớp tương đương

Đại diện của lớp sai kiểu: `name` dùng số; `email` và `password` dùng mảng chứa một chuỗi hợp lệ. Lý do: Nếu hệ thống tự ép mảng thành chuỗi thì giá trị trở thành hợp lệ và request được nhận, lỗi thiếu kiểm kiểu lộ ra rõ; dùng số cho mật khẩu thì request bị từ chối vì thiếu chữ hoa, không biết do kiểu hay do nội dung. Kiểu khác (boolean, object) không tách lớp riêng.

Lớp đánh dấu "Không xác định" là lớp mà đặc tả không cho biết hợp lệ hay không (không có độ dài tối đa); theo CH-spec-03 chỉ kiểm không 5xx.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|
| EC-01 | V-01 | Chuỗi chữ Latin, có khoảng trắng | Hợp lệ | `"Nguyen Van A <ts>"` | KQ-NHẬN | R-01, R-07 |
| EC-02 | V-01 | Tên có dấu tiếng Việt | Hợp lệ | `"Nguyễn Văn Á <ts>"` | KQ-NHẬN; EP-04 trả `name` giữ nguyên dấu | R-01, GĐ-10 |
| EC-03 | V-01 | Thiếu trường `name` | Không hợp lệ | Body chỉ có `email`, `password` | KQ-TỪCHỐI | R-01 |
| EC-04 | V-01 | Chuỗi rỗng | Không hợp lệ | `""` | KQ-TỪCHỐI | R-01, GĐ-04 |
| EC-05 | V-01 | Chỉ có khoảng trắng | Không hợp lệ | `"   "` (3 dấu cách) | KQ-TỪCHỐI | R-01, CH-spec-04 phương án a |
| EC-06 | V-01 | `null` | Không hợp lệ | `null` | KQ-TỪCHỐI | R-01, GĐ-05 |
| EC-07 | V-01 | Không phải chuỗi | Không hợp lệ | `12345` | KQ-TỪCHỐI | GĐ-05 |
| EC-08 | V-01 | Chuỗi rất dài | Không xác định | 10.000 ký tự `A` | Không trả 5xx (200 hoặc 4xx đều chấp nhận) | CH-spec-03 phương án a, GĐ-03 |
| EC-09 | V-02 | Đúng định dạng | Hợp lệ | `"user_<ts>@test.com"` | KQ-NHẬN | R-02 |
| EC-10 | V-02 | Thiếu trường `email` | Không hợp lệ | Body chỉ có `name`, `password` | KQ-TỪCHỐI | R-01 |
| EC-11 | V-02 | Chuỗi rỗng | Không hợp lệ | `""` | KQ-TỪCHỐI | R-01, GĐ-04 |
| EC-12 | V-02 | `null` | Không hợp lệ | `null` | KQ-TỪCHỐI | R-01, GĐ-05 |
| EC-13 | V-02 | Không phải chuỗi | Không hợp lệ | `["user_<ts>@test.com"]` | KQ-TỪCHỐI | GĐ-05 |
| EC-14 | V-02 | Không có `@` | Không hợp lệ | `"user_<ts>test.com"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-15 | V-02 | Có hai `@` | Không hợp lệ | `"user_<ts>@x@test.com"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-16 | V-02 | Phần trước `@` rỗng | Không hợp lệ | `"@t<ts>.com"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-17 | V-02 | Phần sau `@` rỗng | Không hợp lệ | `"user_<ts>@"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-18 | V-02 | Phần sau `@` không có dấu chấm | Không hợp lệ | `"user_<ts>@test"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-19 | V-02 | Có khoảng trắng | Không hợp lệ | `"user <ts>@test.com"` | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| EC-20 | V-02 | Chuỗi rất dài, đúng định dạng | Không xác định | Phần trước `@` 10.000 ký tự `a`, phần sau `t<ts>.com` | Không trả 5xx (200 hoặc 4xx đều chấp nhận) | CH-spec-03 phương án a, GĐ-03 |
| EC-21 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt `!` | Hợp lệ | `"Password123!"` | KQ-NHẬN | R-04 |
| EC-22 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `@` | Hợp lệ | `"Password123@"` | KQ-NHẬN | R-04 |
| EC-23 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `$` | Hợp lệ | `"Password123$"` | KQ-NHẬN | R-04 |
| EC-24 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `%` | Hợp lệ | `"Password123%"` | KQ-NHẬN | R-04 |
| EC-25 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `*` | Hợp lệ | `"Password123*"` | KQ-NHẬN | R-04 |
| EC-26 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `?` | Hợp lệ | `"Password123?"` | KQ-NHẬN | R-04 |
| EC-27 | V-03 | Đủ 5 điều kiện, ký tự đặc biệt duy nhất là `&` | Hợp lệ | `"Password123&"` | KQ-NHẬN | R-04 |
| EC-28 | V-03 | Thiếu trường `password` | Không hợp lệ | Body chỉ có `name`, `email` | KQ-TỪCHỐI | R-01 |
| EC-29 | V-03 | Chuỗi rỗng | Không hợp lệ | `""` | KQ-TỪCHỐI | R-01, R-04, GĐ-04 |
| EC-30 | V-03 | `null` | Không hợp lệ | `null` | KQ-TỪCHỐI | R-01, GĐ-05 |
| EC-31 | V-03 | Không phải chuỗi | Không hợp lệ | `["Password123!"]` | KQ-TỪCHỐI | GĐ-05 |
| EC-32 | V-03 | Ngắn hơn 8 ký tự, đủ 4 loại ký tự | Không hợp lệ | `"Pass12!"` (7 ký tự) | KQ-TỪCHỐI | R-04 |
| EC-33 | V-03 | Không có chữ hoa | Không hợp lệ | `"password123!"` | KQ-TỪCHỐI | R-04 |
| EC-34 | V-03 | Không có chữ thường | Không hợp lệ | `"PASSWORD123!"` | KQ-TỪCHỐI | R-04 |
| EC-35 | V-03 | Không có chữ số | Không hợp lệ | `"Password!"` | KQ-TỪCHỐI | R-04 |
| EC-36 | V-03 | Không có ký tự đặc biệt | Không hợp lệ | `"Password123"` | KQ-TỪCHỐI | R-04 |
| EC-37 | V-03 | Ký tự đặc biệt chỉ nằm ngoài danh sách | Không hợp lệ | `"Password123#"` | KQ-TỪCHỐI | R-04, CH-spec-05 phương án a |
| EC-38 | V-03 | Chuỗi rất dài, đủ 4 loại ký tự | Không xác định | `"Aa1!"` nối 9.996 ký tự `a` (tổng 10.000) | Không trả 5xx (200 hoặc 4xx đều chấp nhận) | CH-spec-03 phương án a, GĐ-03 |
| EC-39 | V-04 | Body JSON hợp lệ, `Content-Type: application/json` | Hợp lệ | Body như R-07, email `user_<ts>@test.com` | KQ-NHẬN | R-07 |
| EC-40 | V-04 | Body JSON hỏng | Không hợp lệ | `{"name": "A", "email": ` (cắt giữa chừng), `Content-Type: application/json` | KQ-TỪCHỐI | GĐ-08, GĐ-03 |
| EC-41 | V-04 | Không có body | Không hợp lệ | Body rỗng, `Content-Type: application/json` | KQ-TỪCHỐI | GĐ-08 |
| EC-42 | V-04 | `Content-Type` không phải JSON | Không hợp lệ | `Content-Type: application/x-www-form-urlencoded`, body `name=...&email=user_<ts>@test.com&password=Password123!` | KQ-TỪCHỐI | GĐ-08 |
| EC-43 | V-05 | Không gửi `Authorization` | Hợp lệ | Không có header | KQ-NHẬN (khi các biến khác hợp lệ) | GĐ-02 |
| EC-44 | V-06 | Email chưa tồn tại | Hợp lệ | `"user_<ts>@test.com"` | KQ-NHẬN | R-03 |
| EC-45 | V-06 | Email trùng chính xác email đã có | Không hợp lệ | `"test@eshop.com"`, mật khẩu khác mật khẩu cũ, ví dụ `"Newpass123!"` | KQ-TỪCHỐI; tài khoản cũ không đổi: Đăng nhập `test@eshop.com` / `Test1234!` vẫn trả 200, đăng nhập bằng mật khẩu mới không thành công | R-03, R-09, GĐ-01 |
| EC-46 | V-06 | Email trùng email đã có, khác hoa thường | Không hợp lệ | `"TEST@eshop.com"`, mật khẩu `"Newpass123!"` | KQ-TỪCHỐI; tài khoản `test@eshop.com` không đổi như EC-45 | R-03, R-09, CH-spec-06 phương án a |
| EC-47 | V-07 | Response thành công | Đầu ra hợp lệ | Request của EC-01, EC-09, EC-21 | Status 200, body như KQ-NHẬN | R-08, GĐ-07 |
| EC-48 | V-07 | Response lỗi | Đầu ra lỗi | Request của bất kỳ lớp không hợp lệ nào | Status 4xx, không 5xx | CH-spec-02 phương án c, GĐ-03 |
| EC-49 | V-08 | Tài khoản được tạo | Đầu ra hợp lệ | Sau request của EC-01, EC-09, EC-21 | EP-02 đăng nhập trả 200 có `token`; EP-04 trả `name` đã gửi | R-06, R-11 |
| EC-50 | V-08 | Không tạo tài khoản | Đầu ra lỗi | Sau request của bất kỳ lớp không hợp lệ nào | EP-02 đăng nhập không thành công (hoặc EP-03 không có `name` đã gửi) | GĐ-01 |

### 3. Giá trị biên

Biến chuỗi không có trần (CH-spec-03 phương án a), nên mọi biên ở đây là biên dưới: UB không xác định, chỉ lấy LB-1, LB, LB+1. Các "số lượng ít nhất 1" của R-04 là miền số nguyên có LB = 1. Số dấu `@` có đúng một giá trị hợp lệ (LB = UB = 1), nên lấy LB-1, LB (cũng là UB), UB+1.

Điểm biên hợp lệ có thể dùng chung một request khi S5 sinh test case (slide S04 trang 21); điểm biên không hợp lệ trùng lớp không hợp lệ ở mục 2 và dùng chung test case với lớp đó.

| Mã | Biến | Biên (LB / UB) | Điểm | Giá trị | Thuộc lớp (EC-nn) | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| BV-01 | V-01 độ dài | LB = 1 | LB-1 | `""` (0 ký tự) | EC-04 | KQ-TỪCHỐI | R-01, GĐ-04 |
| BV-02 | V-01 độ dài | LB = 1 | LB | `"A"` | EC-01 | KQ-NHẬN | R-01, GĐ-04 |
| BV-03 | V-01 độ dài | LB = 1 | LB+1 | `"AB"` | EC-01 | KQ-NHẬN | R-01, GĐ-04 |
| BV-04 | V-03 độ dài | LB = 8 | LB-1 | `"Pass12!"` (7) | EC-32 | KQ-TỪCHỐI | R-04 |
| BV-05 | V-03 độ dài | LB = 8 | LB | `"Pass123!"` (8) | EC-21 | KQ-NHẬN | R-04 |
| BV-06 | V-03 độ dài | LB = 8 | LB+1 | `"Pass1234!"` (9) | EC-21 | KQ-NHẬN | R-04 |
| BV-07 | V-03 số chữ hoa | LB = 1 | LB-1 | `"password123!"` (0) | EC-33 | KQ-TỪCHỐI | R-04 |
| BV-08 | V-03 số chữ hoa | LB = 1 | LB | `"Password123!"` (1) | EC-21 | KQ-NHẬN | R-04 |
| BV-09 | V-03 số chữ hoa | LB = 1 | LB+1 | `"PAssword123!"` (2) | EC-21 | KQ-NHẬN | R-04 |
| BV-10 | V-03 số chữ thường | LB = 1 | LB-1 | `"PASSWORD123!"` (0) | EC-34 | KQ-TỪCHỐI | R-04 |
| BV-11 | V-03 số chữ thường | LB = 1 | LB | `"PASSWORd123!"` (1) | EC-21 | KQ-NHẬN | R-04 |
| BV-12 | V-03 số chữ thường | LB = 1 | LB+1 | `"PASSWOrd123!"` (2) | EC-21 | KQ-NHẬN | R-04 |
| BV-13 | V-03 số chữ số | LB = 1 | LB-1 | `"Password!"` (0) | EC-35 | KQ-TỪCHỐI | R-04 |
| BV-14 | V-03 số chữ số | LB = 1 | LB | `"Password1!"` (1) | EC-21 | KQ-NHẬN | R-04 |
| BV-15 | V-03 số chữ số | LB = 1 | LB+1 | `"Password12!"` (2) | EC-21 | KQ-NHẬN | R-04 |
| BV-16 | V-03 số ký tự đặc biệt | LB = 1 | LB-1 | `"Password123"` (0) | EC-36 | KQ-TỪCHỐI | R-04 |
| BV-17 | V-03 số ký tự đặc biệt | LB = 1 | LB | `"Password123!"` (1) | EC-21 | KQ-NHẬN | R-04 |
| BV-18 | V-03 số ký tự đặc biệt | LB = 1 | LB+1 | `"Password123!@"` (2) | EC-21 | KQ-NHẬN | R-04 |
| BV-19 | V-02 độ dài phần trước `@` | LB = 1 | LB-1 | `"@t<ts>.com"` (0) | EC-16 | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| BV-20 | V-02 độ dài phần trước `@` | LB = 1 | LB | `"a@t<ts>.com"` (1) | EC-09 | KQ-NHẬN | R-02, CH-spec-07 phương án a |
| BV-21 | V-02 độ dài phần trước `@` | LB = 1 | LB+1 | `"ab@t<ts>.com"` (2) | EC-09 | KQ-NHẬN | R-02, CH-spec-07 phương án a |
| BV-22 | V-02 số dấu `@` | LB = UB = 1 | LB-1 | `"user_<ts>test.com"` (0) | EC-14 | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |
| BV-23 | V-02 số dấu `@` | LB = UB = 1 | LB (cũng là UB) | `"user_<ts>@test.com"` (1) | EC-09 | KQ-NHẬN | R-02, CH-spec-07 phương án a |
| BV-24 | V-02 số dấu `@` | LB = UB = 1 | UB+1 | `"user_<ts>@x@test.com"` (2) | EC-15 | KQ-TỪCHỐI | R-02, CH-spec-07 phương án a |

Ghi chú về biên:

- Biên trên của độ dài `name`, `email`, `password`: Không xác định (CH-spec-03). Thay bằng lớp "chuỗi rất dài" EC-08, EC-20, EC-38.
- Phần sau `@`: Quy tắc là "không rỗng, có dấu chấm" (CH-spec-07), không phải miền số; đã có lớp EC-17, EC-18, không lấy biên độ dài.
- Biến V-04, V-05, V-06 không có miền số, không có biên.

### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Biến | 8 (6 input, trong đó 2 ngầm; 2 output) |
| Lớp tương đương | 50: 13 hợp lệ (input), 30 không hợp lệ (input), 3 không xác định, 4 lớp đầu ra (2 hợp lệ, 2 lỗi) |
| Điểm biên | 24: 9 điểm không hợp lệ (trùng lớp không hợp lệ), 15 điểm hợp lệ |

Ước tính số test case tối thiểu để phủ S1 (slide S04 trang 21: Mỗi lớp không hợp lệ một test case, lớp và điểm hợp lệ gộp tối đa):

- 30 test case cho 30 lớp không hợp lệ (đã gồm 9 điểm biên không hợp lệ).
- 3 test case cho 3 lớp không xác định.
- Khoảng 10 test case cho lớp và điểm biên hợp lệ. Lý do không gộp được ít hơn: Mỗi request hợp lệ chỉ mang một mật khẩu, mà có 6 lớp ký tự đặc biệt (EC-22 đến EC-27) và 8 điểm biên hợp lệ của mật khẩu với giá trị khác nhau. Ví dụ gộp: `"Pass123@"` phủ BV-05 và EC-22 cùng lúc. Lớp đầu ra EC-47 đến EC-50 được phủ bởi chính các test case này.
- Tổng khoảng 43 test case nhóm Domain, chưa tính S2, S3, S4.

Phạm vi để lại cho bước sau:

- Lớp có token (user, admin, sai) của V-05: S2.
- Gửi kèm trường thừa (`role`), `name` chứa HTML hoặc chuỗi injection: S3.
- Xác nhận mật khẩu (R-05): Ngoài phạm vi API theo CH-spec-01.
