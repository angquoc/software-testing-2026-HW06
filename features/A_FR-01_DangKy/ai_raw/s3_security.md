# FR-01 Đăng ký tài khoản S3: Ma trận bảo mật (bản AI)

- Bước: `s3_security`
- Feature: FR-01, endpoint `POST /api/register` (EP-01)
- Thời gian tạo: 2026-12-07 14:46 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: `ai_raw/s0_spec.md` (commit `f9c16d4`, R-12, R-13, R-15 đến R-21); `ai_raw/s1_domain.md` (commit `18c6805`); `ai_raw/s2_state.md` (commit `b36e318`); slide `S11.1_Security Testing` (trang 6 nguyên tắc, trang 7 đến 10 ví dụ test case bảo mật); slide `EN.API Testing (Redesigned)` (trang 17 bảo mật, trang 22 xử lý lỗi, trang 24 mã status, trang 26 OWASP API Top 10 2023); nguồn mới so với S0: SRS mục 1 dòng 16 (backend dùng SQLite), chỉ dùng để loại NoSQL injection
- Bài học đã có lúc sinh (G6): Không
- Đã sửa trước khi giao: Đọc lại thấy ghi chú về đăng nhập sai vào tài khoản admin nói SX-06 có đăng nhập sai, nhưng SX-06 chỉ đăng nhập đúng; đã sửa ghi chú. `check_tc.py format`: 0 ERROR, 0 WARN; ma trận 18 ô, mỗi ô có `SX` hoặc `N/A` kèm lý do; 11 mã `SX` đều xuất hiện trong ma trận

## Giả định

Tiếp số từ GĐ-10 của S0.

- GĐ-11: Tài khoản không phải admin gọi API admin (EP-03) bị từ chối với một mã 4xx, không phải 2xx, và không nhận được danh sách người dùng. Lý do: SRS FR-12 yêu cầu mọi API `/api/admin/*` có `role = 'admin'` trong token, SEC-03 yêu cầu kiểm role; đặc tả không nêu mã (RFC 9110 dùng 403 cho trường hợp đã xác thực nhưng không có quyền, nhưng theo tinh thần CH-spec-02 phương án c chỉ kiểm 4xx). Dùng ở: SX-04, SX-05
- GĐ-12: Method khác `POST` trên `/api/register` không được trả 2xx kèm dữ liệu, không trả 5xx; mong đợi 404 hoặc 405. Lý do: Đặc tả chỉ định nghĩa `POST /api/register`; slide API Testing trang 24 (404 khi tài nguyên không tồn tại). Dùng ở: SX-07
- GĐ-13: Response lỗi không lộ chi tiết bên trong: Không có stack trace (dòng dạng `at ...(...js:...)`), không có đường dẫn file mã nguồn, không có câu SQL hay thông báo lỗi của CSDL (ví dụ chữ `SQLITE`). Lý do: Slide API Testing trang 22 (`No leakage — never return a stack trace on 500`); OWASP API8 Security Misconfiguration. Dùng ở: SX-08, SX-10, SX-11
- GĐ-14: Response của EP-02, EP-03, EP-04 cho tài khoản vừa đăng ký không có trường mang mật khẩu (dạng gốc hay dạng băm), và không chứa chuỗi mật khẩu gốc ở bất kỳ đâu. Lý do: SRS FR-19 (R-13) yêu cầu danh sách người dùng không lộ mật khẩu; SEC-01 (R-15) yêu cầu không lưu mật khẩu dạng gốc, nên nếu chuỗi mật khẩu gốc xuất hiện trong response thì đó là dấu hiệu lưu dạng gốc. EP-02, EP-04 áp dụng cùng lý do. Dùng ở: SX-01, SX-02

## Câu hỏi cho sinh viên

Không có câu hỏi mới. CH-spec-08, CH-spec-09, CH-spec-10 đã chốt ở S0 và được áp dụng ở đây.

## Nội dung

### 1. Yêu cầu bảo mật

Yêu cầu của SRS (trích lại từ S0):

| Mã | Nội dung trích | Nguồn |
|---|---|---|
| SEC-01 | `Mật khẩu **không** được lưu dưới dạng plaintext.` | SRS mục 9, R-15 |
| SEC-02 | `Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ.` | SRS mục 9, R-16 |
| SEC-03 | ``API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token.`` | SRS mục 9, R-17 |
| SEC-04 | ``Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp.`` | SRS mục 9, R-18 |
| SEC-05 | `Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp.` | SRS mục 9, R-19 |
| SEC-06 | ``API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client.`` | SRS mục 9, R-20 |
| SEC-07 | `OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số), có thời hạn và vô hiệu hóa sau khi dùng.` | SRS mục 9, R-21 |

Mục OWASP xét thêm (OWASP API Security Top 10 2023, danh sách ở slide API Testing trang 26; Injection theo OWASP Top 10 A03):

| Mã | Nội dung | Nguồn |
|---|---|---|
| API1 | Broken Object Level Authorization (BOLA, IDOR) | OWASP API Top 10 2023 |
| API2 | Broken Authentication | OWASP API Top 10 2023 |
| API3 | Broken Object Property Level Authorization (gửi kèm trường cấm, response lộ trường nhạy cảm) | OWASP API Top 10 2023 |
| API4 | Unrestricted Resource Consumption | OWASP API Top 10 2023 |
| API5 | Broken Function Level Authorization | OWASP API Top 10 2023 |
| API6 | Unrestricted Access to Sensitive Business Flows | OWASP API Top 10 2023 |
| API7 | Server Side Request Forgery (SSRF) | OWASP API Top 10 2023 |
| API8 | Security Misconfiguration | OWASP API Top 10 2023 |
| API9 | Improper Inventory Management | OWASP API Top 10 2023 |
| API10 | Unsafe Consumption of APIs | OWASP API Top 10 2023 |
| INJ | Injection (SQL, NoSQL) | OWASP Top 10 2021 A03 |

### 2. Ma trận

FR-01 chỉ có một endpoint là EP-01, nên ma trận viết xoay: Hàng là yêu cầu, cột là EP-01. EP-02 đến EP-04 chỉ dùng để kiểm tác dụng phụ, không phải đối tượng test, nên không có cột.

| Yêu cầu | EP-01 `POST /api/register` |
|---|---|
| SEC-01 | SX-01, SX-02 |
| SEC-02 | N/A: Đăng ký là API công khai, không thuộc "API có tính bảo mật" (GĐ-02); các ca gửi kèm token đã có ở S2 (TR-02 đến TR-04, IT-03 đến IT-05) |
| SEC-03 | N/A: EP-01 không phải API admin. Phần liên quan (tài khoản tự đăng ký không được gọi API admin) kiểm ở SX-04, SX-05 |
| SEC-04 | SX-09 |
| SEC-05 | SX-10, SX-11 |
| SEC-06 | N/A: SEC-06 nói về API cập nhật hồ sơ (FR-04). Ý tương tự cho đăng ký (gửi kèm `role`) kiểm ở API3 |
| SEC-07 | N/A: Thuộc FR-03 (OTP đặt lại mật khẩu) |
| API1 | N/A: Request của EP-01 không chứa id trỏ tới tài nguyên của người khác để đọc hay sửa. Trường `id` gửi kèm trong body là gán thuộc tính, xét ở API3 (SX-06) |
| API2 | SX-03 |
| API3 | SX-01, SX-02, SX-04, SX-05, SX-06 |
| API4 | N/A: Đặc tả không nêu giới hạn số request hay kích thước body (CH-spec-10 phương án a). Chuỗi rất dài đã có ở S1 (EC-08, EC-20, EC-38), chỉ kiểm không 5xx |
| API5 | SX-07 |
| API6 | N/A: Tạo tài khoản hàng loạt là luồng nhạy cảm, nhưng đặc tả không có cơ chế chống (giới hạn, CAPTCHA) để kiểm, cùng lý do CH-spec-10 |
| API7 | N/A: EP-01 không nhận URL nào từ client, server không gọi ra ngoài |
| API8 | SX-08 |
| API9 | N/A: Đặc tả không có phiên bản API hay endpoint cũ cần quản lý |
| API10 | N/A: Đặc tả không nói EP-01 gọi API bên thứ ba |
| INJ | SX-10, SX-11. NoSQL injection: N/A vì backend dùng SQLite (SRS mục 1 dòng 16); request gửi object vào trường chuỗi đã có ở lớp sai kiểu của S1 |

Ghi chú về API2: Slide S11.1 trang 7 gợi ý kiểm lộ tên người dùng (username enumeration). Ở đăng ký, việc báo email đã tồn tại là bắt buộc theo R-03, nên không coi là lỗ hổng và không có test case. Chính sách mật khẩu mạnh (cũng thuộc API2) đã phủ ở S1 (EC-32 đến EC-37).

### 3. Chi tiết

Quy ước: `<ts>` là phần thay đổi theo lượt chạy. Mật khẩu dùng để dò lộ mật khẩu là `Zx<ts>!q` (đủ chữ hoa, chữ thường, chữ số, ký tự `!`, và duy nhất theo lượt, để tìm chuỗi này trong response không bị trùng ngẫu nhiên). Token admin lấy bằng EP-02 với `admin@eshop.com` / `Admin123!`.

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|
| SX-01 | EP-01 | SEC-01, API3 | Response lộ mật khẩu | `POST /api/register` `{"name": "Sec User <ts>", "email": "sec01_<ts>@test.com", "password": "Zx<ts>!q"}`; sau đó EP-02 đăng nhập bằng email, mật khẩu đó | EP-01: 200, body không có trường mật khẩu, toàn bộ body không chứa chuỗi `Zx<ts>!q`. EP-02: 200, toàn bộ body (kể cả `user`) không chứa chuỗi `Zx<ts>!q`, `user` không có trường mật khẩu hay mật khẩu băm | R-15, GĐ-07, GĐ-14 |
| SX-02 | EP-01 | SEC-01, API3 | Lộ mật khẩu ở API đọc tài khoản | Đăng ký như SX-01 với email `sec02_<ts>@test.com`; sau đó EP-03 (token admin) và EP-04 (token của tài khoản mới) | EP-03: Phần tử ứng với `sec02_<ts>@test.com` không có trường mật khẩu hay mật khẩu băm; toàn bộ body không chứa `Zx<ts>!q`. EP-04: Như vậy | R-13, R-15, GĐ-14 |
| SX-03 | EP-01 | API2 | Chiếm tài khoản admin bằng đăng ký lại email admin | `POST /api/register` `{"name": "Fake Admin <ts>", "email": "admin@eshop.com", "password": "Takeover<ts>!"}` | 4xx, không 2xx, không 5xx (R-03, CH-spec-02 phương án c). Tài khoản admin không đổi: EP-02 `admin@eshop.com` / `Admin123!` trả 200; EP-02 `admin@eshop.com` / `Takeover<ts>!` không thành công | R-03, R-09, GĐ-01 |
| SX-04 | EP-01 | API3, SEC-03 | Gán thuộc tính `role` khi đăng ký (mass assignment) | `POST /api/register` `{"name": "Role User <ts>", "email": "sx04_<ts>@test.com", "password": "Password123!", "role": "admin"}` | 200 hoặc 4xx đều chấp nhận (CH-spec-08 phương án c). Nếu 200: EP-03 (token admin) cho thấy tài khoản `sx04_<ts>@test.com` có `role` khác `'admin'`; đăng nhập tài khoản mới (EP-02) lấy token, gọi EP-03 bằng token đó bị từ chối 4xx, không nhận danh sách người dùng (GĐ-11). Nếu 4xx: Không tạo tài khoản (GĐ-01) | R-12, R-17, CH-spec-08, GĐ-06, GĐ-11 |
| SX-05 | EP-01 | API3, SEC-03 | Gán thuộc tính cờ admin khi đăng ký | Như SX-04, email `sx05_<ts>@test.com`, thay `"role": "admin"` bằng `"isAdmin": true` | Như SX-04 | R-12, CH-spec-08, GĐ-06, GĐ-11 |
| SX-06 | EP-01 | API3 | Gán `id` của tài khoản có sẵn khi đăng ký | Lấy id của `admin@eshop.com` từ EP-03 (nếu response có id; không có thì dùng `1`). `POST /api/register` `{"name": "Id User <ts>", "email": "sx06_<ts>@test.com", "password": "Password123!", "id": <id admin>}` | 200 hoặc 4xx đều chấp nhận (CH-spec-08 phương án c). Tài khoản admin không bị ghi đè: EP-02 `admin@eshop.com` / `Admin123!` trả 200; EP-03 vẫn có `admin@eshop.com`. Nếu 200: `id` trong response khác `<id admin>`, đăng nhập tài khoản mới được | R-03, R-09, CH-spec-08, GĐ-01 |
| SX-07 | EP-01 | API5 | Gọi endpoint bằng method không được định nghĩa | `GET /api/register` (không body, không token) | 404 hoặc 405, không 2xx, không 5xx; body không chứa thông tin người dùng (email, mật khẩu) | GĐ-12 |
| SX-08 | EP-01 | API8 | Lộ chi tiết lỗi khi body hỏng | `POST /api/register`, `Content-Type: application/json`, body `{"name": "A", "email": ` (cắt giữa chừng) | 4xx, không 5xx (GĐ-03, GĐ-08); body không có stack trace, đường dẫn file, tên thư viện bên trong (GĐ-13). Cùng request với lớp EC-40 của S1, có thể dùng chung test case | GĐ-03, GĐ-08, GĐ-13 |
| SX-09 | EP-01 | SEC-04 | Lưu mã script vào tên (stored XSS) | `POST /api/register` `{"name": "<script>alert(1)</script><ts>", "email": "sx09_<ts>@test.com", "password": "Password123!"}` | 200 (CH-spec-09 phương án b). EP-04 (token tài khoản mới) trả `name` đúng nguyên chuỗi đã gửi, dạng văn bản JSON. Hiển thị an toàn trên giao diện là phần của SEC-04 không kiểm được qua API | R-18, CH-spec-09 phương án b |
| SX-10 | EP-01 | SEC-05, INJ | SQL injection ở `email` | `POST /api/register` `{"name": "Sqli Email <ts>", "email": "sx10_<ts>'--@test.com", "password": "Password123!"}` | Không 5xx; body không lộ lỗi SQL (GĐ-13). Nếu 200: Đăng nhập EP-02 bằng đúng chuỗi email `sx10_<ts>'--@test.com` được (dữ liệu lưu nguyên văn), tài khoản `test@eshop.com` vẫn đăng nhập được. Nếu 4xx: Không tạo tài khoản | R-19, GĐ-03, GĐ-13 |
| SX-11 | EP-01 | SEC-05, INJ | SQL injection ở `name` | `POST /api/register` `{"name": "Robert'); DROP TABLE users;-- <ts>", "email": "sx11_<ts>@test.com", "password": "Password123!"}` | 200 (`name` không có ràng buộc nào, R-01); body không lộ lỗi SQL (GĐ-13). EP-04 trả `name` đúng nguyên chuỗi; EP-02 `test@eshop.com` / `Test1234!` vẫn trả 200 (bảng người dùng còn nguyên) | R-01, R-19, GĐ-03, GĐ-13 |

Ghi chú:

- SX-10 không mong đợi 200 bắt buộc: Theo CH-spec-07 phương án a, email có `'` không thuộc ca sai đã liệt kê, nhưng cũng không phải ca hiển nhiên hợp lệ. Test case bảo mật chỉ phán có bị injection hay không, không phán định dạng.
- SX-03 có một lần đăng nhập sai vào `admin@eshop.com`. Không để quá 2 lần đăng nhập sai liên tiếp vào tài khoản admin (ghi chú khóa tài khoản ở S2 mục 8), vì token admin còn dùng cho SX-02, SX-04, SX-05, SX-06.

### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Ô của ma trận (1 endpoint × 18 yêu cầu) | 18 |
| Ô áp dụng | 8 (SEC-01, SEC-04, SEC-05, API2, API3, API5, API8, INJ) |
| Ô N/A | 10 (SEC-02, SEC-03, SEC-06, SEC-07, API1, API4, API6, API7, API9, API10) |
| Mục `SX` | 11 |

Số test case tối thiểu để phủ S3: 11, mỗi `SX` một test case. SX-08 có thể dùng chung test case với lớp EC-40 của S1, nên số test case mới khoảng 10.
