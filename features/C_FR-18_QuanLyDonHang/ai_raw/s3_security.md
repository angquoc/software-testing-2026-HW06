# FR-18 Quản lý đơn hàng (admin) S3: Ma trận bảo mật (bản AI)

- Bước: `s3_security`
- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Thời gian tạo: 2026-12-07 23:19 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec_v2.md` (EP, R-01, R-03 đến R-05, R-13, R-17 đến R-25, R-29, mục 4.2, GĐ-02 đến GĐ-09, GĐ-12 đến GĐ-14, GĐ-18); `ai_raw/s1_domain.md` (EC-02 đến EC-07, EC-28, EC-33, EC-41, EC-49, GĐ-19, GĐ-20); `ai_raw/s2_state.md` (chuỗi tiền điều kiện P-00 đến P-05); `eshop-sut/README.md` mục 9 (SEC-01 đến SEC-07, trích lại nguyên văn); slide S11.1 Security Testing; OWASP API Security Top 10 (2023)
- Bài học đã có lúc sinh (G6): `L-01`
- Đã sửa trước khi giao: Không

## Giả định

GĐ đánh số tiếp theo `s1_domain.md` (GĐ-01 đến GĐ-20 vẫn dùng nguyên).

- GĐ-21: EP-02 nhận body có trường thừa (ngoài `status`) thì được chọn một trong hai cách: Bỏ qua trường thừa (trả `200`, `status` đổi như yêu cầu) hoặc từ chối cả request (trả `400`, đơn không đổi). Cả hai đều đạt. Điều bắt buộc: Trường thừa không được ghi vào đơn, không trả `5xx`. Lý do: GĐ-08 chỉ nói dữ liệu không đổi; đặc tả không nói mã status; OWASP API3:2023 chỉ đòi không ghi thuộc tính không được phép. Dùng ở: SX-20 đến SX-23. Câu hỏi: CH-security-01.
- GĐ-22: Request của user tới đường dẫn thuộc `/api/admin/*` dưới dạng biến thể (thêm dấu `/` cuối path) hoặc bằng method khác method đặc tả định nghĩa (ví dụ `PATCH` thay cho `PUT`) trả mã không phải `2xx` (`401`, `403`, `404` hoặc `405`), không trả danh sách đơn, không đổi dữ liệu. Lý do: R-18 nói "**Tất cả** các API Admin (`/api/admin/*`)" phải đòi token hợp lệ và `role = 'admin'`; đặc tả không nói hệ thống xử lý biến thể path hay method lạ ra sao, nên không đòi một mã cụ thể. Dùng ở: SX-07, SX-17.
- GĐ-23: Response của EP-01 không chứa chuỗi JWT nào (giá trị dạng `eyJ<...>.<...>.<...>`), đặc biệt không chứa token của user đã đặt đơn. Lý do: R-23 nói token "được lưu phía client"; không có chức năng nào của FR-18 cần trả token; OWASP API3:2023 (lộ thuộc tính nhạy cảm). SRS không có câu nói thẳng điều này. Dùng ở: SX-11. Câu hỏi: CH-security-02.
- GĐ-24: `GET /api/orders/:id` (EP-07) gọi bằng token của user không sở hữu đơn trả `403` hoặc `404`; gọi bằng token chủ đơn trả `2xx`. Lý do: R-25 "Người dùng chỉ xem được đơn hàng của chính mình"; đặc tả không nêu mã (S0 mục 3, EP-07 "Không nêu"); cả `403` và `404` đều là thông lệ cho tài nguyên không thuộc quyền. EP-07 chỉ dùng làm cách đọc lại tác dụng phụ, không phải đối tượng test. Dùng ở: SX-21.

## Câu hỏi cho sinh viên

Hai câu dưới đây không chặn việc viết: Bản này đã viết theo đề xuất, chỉ đổi kết quả mong đợi của các `SX` được nêu.

- CH-security-01: Gửi kèm trường thừa vào body EP-02 (SX-20 đến SX-23) thì chấp nhận mã nào? Phương án: a. `200` hoặc `400`, chỉ bắt buộc trường thừa không được ghi (GĐ-21); b. Chỉ `400` (từ chối mọi body có trường lạ); c. Chỉ `200` (bỏ qua trường lạ). Đề xuất: a, vì đặc tả không nói mã, còn điều OWASP API3 và GĐ-08 đòi là trường cấm không bị ghi; chọn b hoặc c là tự đặt quy tắc.
- CH-security-02: Có giữ SX-11 (EP-01 không trả chuỗi JWT nào, GĐ-23) không? SRS không có câu nói thẳng. Phương án: a. Giữ, căn cứ OWASP API3:2023 và R-23; b. Bỏ, ghi `N/A` vì SRS không đòi. Đề xuất: a, vì lộ token của người dùng khác cho phép mạo danh, cùng mức rủi ro với lộ mật khẩu (GĐ-14), và kiểm theo giá trị nên không phụ thuộc tên trường (`L-01`).

## Nội dung

### 1. Yêu cầu bảo mật

Yêu cầu của SRS (`eshop-sut/README.md` mục 9, trích nguyên văn):

| Mã | Nội dung trích | Nguồn | Cột ma trận |
|---|---|---|---|
| SEC-01 | "Mật khẩu **không** được lưu dưới dạng plaintext." | SRS mục 9 | SEC-01 |
| SEC-02 | "Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ." | SRS mục 9; R-19 | SEC-02 / API2 |
| SEC-03 | "API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token." | SRS mục 9; R-20 | SEC-03 / API5 |
| SEC-04 | "Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp." | SRS mục 9; R-21 | SEC-04 |
| SEC-05 | "Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp." | SRS mục 9; R-22 | SEC-05 / Injection |
| SEC-06 | "API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client." | SRS mục 9 | SEC-06 |
| SEC-07 | "OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số), có thời hạn và vô hiệu hóa sau khi dùng." | SRS mục 9 | SEC-07 |

Mục OWASP liên quan tới hai endpoint này:

| Mã | Nội dung | Nguồn | Cột ma trận |
|---|---|---|---|
| API1 | Broken Object Level Authorization (BOLA, IDOR): Đổi id sang tài nguyên không thuộc quyền | OWASP API Security Top 10 (2023) | API1 |
| API2 | Broken Authentication: Không token, token sai định dạng, token giả | OWASP API Security Top 10 (2023) | SEC-02 / API2 (cùng ý với SEC-02, gộp một cột) |
| API3 | Broken Object Property Level Authorization: Gửi kèm thuộc tính không được ghi; response lộ thuộc tính nhạy cảm | OWASP API Security Top 10 (2023) | API3 |
| API4 | Unrestricted Resource Consumption | OWASP API Security Top 10 (2023) | API4 |
| API5 | Broken Function Level Authorization: User gọi chức năng admin; method hoặc path khác để vòng qua kiểm quyền | OWASP API Security Top 10 (2023) | SEC-03 / API5 (cùng ý với SEC-03, gộp một cột) |
| Injection | SQL injection ở tham số path, query, body | OWASP Top 10 (2021) A03 | SEC-05 / Injection (cùng ý với SEC-05, gộp một cột) |

Mục OWASP API Top 10 (2023) không đưa vào ma trận:

- API6 Unrestricted Access to Sensitive Business Flows: SRS không nêu luồng nghiệp vụ nào của admin cần chặn dùng tự động (không giới hạn số lần đổi trạng thái).
- API7 Server Side Request Forgery: Hai endpoint không nhận URL hay địa chỉ nào để server gọi ra ngoài.
- API8 Security Misconfiguration: SRS không có yêu cầu về header bảo mật, CORS hay thông báo lỗi; nếu xét thì áp cho cả hệ thống, không riêng FR-18.
- API9 Improper Inventory Management: Nói về quản lý phiên bản và tài liệu API, không kiểm được bằng request tới một endpoint.
- API10 Unsafe Consumption of APIs: Hai endpoint không gọi API bên thứ ba.
- NoSQL injection: SEC-05 nói "Parameterized Query", tức CSDL dạng SQL; `status` gửi dạng object (dạng hay dùng cho NoSQL injection) đã có ở S1 EC-28.

### 2. Ma trận

Hàng là endpoint, cột là yêu cầu. Ô áp dụng ghi `SX-nn`; ô không áp dụng ghi `N/A` kèm lý do.

| Endpoint | SEC-01 | SEC-02 / API2 | SEC-03 / API5 | SEC-04 | SEC-05 / Injection | SEC-06 | SEC-07 | API1 | API3 | API4 |
|---|---|---|---|---|---|---|---|---|---|---|
| EP-01 `GET /api/admin/orders` | SX-01 | SX-02, SX-03, SX-04, SX-05 | SX-06, SX-07 | SX-08 | SX-09 | N/A: SEC-06 nói về API cập nhật hồ sơ; EP-01 chỉ đọc, không nhận body | N/A: Nói về OTP đặt lại mật khẩu, không liên quan đơn hàng | N/A: EP-01 không nhận id; admin được xem mọi đơn (R-03) và chỉ có một tài khoản admin (R-29), nên không có tài nguyên "của admin khác"; user gọi EP-01 xét ở cột SEC-03 / API5 | SX-10, SX-11 | N/A: Đặc tả không đặt giới hạn nào (không phân trang, GĐ-09); hướng dẫn bước chỉ xét API4 khi đặc tả có giới hạn |
| EP-02 `PUT /api/admin/orders/:id/status` | N/A: EP-02 không nhận, không trả mật khẩu; body response không định nghĩa (GĐ-02) | SX-12, SX-13, SX-14, SX-15 | SX-16, SX-17 | N/A: EP-02 không nhận dữ liệu hiển thị cho người khác; `status` chỉ nhận 5 giá trị (GĐ-07); `shipping_address` gửi kèm xét ở API3 (SX-22) | SX-18, SX-19 | N/A: SEC-06 nói về API cập nhật hồ sơ, không phải đơn hàng; ý gửi kèm trường cấm của EP-02 xét ở cột API3 | N/A: Nói về OTP đặt lại mật khẩu, không liên quan đơn hàng | N/A: Admin được đổi trạng thái mọi đơn (R-04), nên đổi `:id` sang đơn của user khác là hành vi đúng (S1 EC-41), không phải tấn công; `id` gửi trong body xét ở API3 (SX-23); token user xét ở SEC-03 / API5 | SX-20, SX-21, SX-22, SX-23 | N/A: Đặc tả không nêu giới hạn kích thước body hay số request; chuỗi `status` rất dài đã có ở S1 EC-33 (kiểm không `5xx`) |

### 3. Tiền điều kiện dùng chung

Dùng lại chuỗi P-00 đến P-05 của `s2_state.md` mục 8 (P-00 lấy `adminToken`, `userToken`; P-01 tạo đơn `pending` của `test@eshop.com`, lưu `orderId`; P-03 đưa đơn tới `shipping`). Thêm hai chuỗi:

| Mã chuỗi | Kết quả | Chuỗi request |
|---|---|---|
| P-06 | User thứ hai có `id` và token | `POST /api/register` với `{"name": "FR18 User B", "email": "fr18b_<timestamp>@test.com", "password": "Password123!"}`, lưu `userBId` từ trường `id` của response (body mẫu mục 1.1); `POST /api/login` với email, mật khẩu đó, lưu `userBToken`. Kiểm: Đăng ký trả `200` có `id`, đăng nhập trả token; sai thì báo lỗi tiền điều kiện |
| P-07 | Hai đơn `pending` A và B | P-01 lần một, lưu `orderA`; P-01 lần hai (thêm giỏ lại, R-26), lưu `orderB` = `id` lớn nhất; EP-01 kiểm cả A và B có mặt và đều `pending` |

Quy tắc đọc lại tác dụng phụ (GĐ-04, `L-01`):

- "Đơn không đổi" và "trường không đổi": Gọi EP-01 bằng `adminToken`, tìm đơn theo `id` đã lưu; không tìm thấy thì test fail, không pass rỗng.
- So giá trị trường (`total_amount`, `shipping_address`) bằng cách lưu giá trị đọc được ở EP-01 **trước** request tấn công rồi so với giá trị **sau**, không so với một con số đoán trước (R-27: backend tự tính tổng tiền). Tên trường lấy theo GĐ-04; ở bước `postman` xác nhận tên có trên bản ghi thật trước khi assert.
- Kiểm theo hành vi khi tên trường không chắc (ví dụ chủ đơn, SX-21) và kiểm theo giá trị trên toàn bộ text response khi tìm dữ liệu bị lộ (SX-01, SX-10, SX-11).

### 4. Chi tiết

Mọi request có header `X-Student-Id`. Mọi request EP-02 có `Content-Type: application/json`. Trong bảng, `<A>`, `<B>` là `orderA`, `orderB`; `<id>` là `orderId`.

Cách dựng token giả (SX-04, SX-05, SX-14, SX-15): Tách `userToken` thành ba phần theo dấu `.`; giải base64url phần payload. Trước khi sửa, kiểm payload có khóa `role` mang giá trị khác `admin` (R-20 nói `role` nằm trong token); không có thì báo lỗi tiền điều kiện (`L-01`).

EP-01 `GET /api/admin/orders`:

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Tiền điều kiện | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|---|
| SX-01 | EP-01 | SEC-01 | Tìm mật khẩu gốc của user trong response | P-01 (đơn của `test@eshop.com`, mật khẩu `Test1234!` theo R-29) | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>` (để chắc danh sách không rỗng); toàn bộ text response không chứa chuỗi `Test1234!` | SEC-01, R-24, R-29, GĐ-14 |
| SX-02 | EP-01 | SEC-02 / API2 | Không gửi token | P-00 | `GET /api/admin/orders`, không có header `Authorization` | `401`; body không có danh sách đơn | R-01, R-19, GĐ-03 |
| SX-03 | EP-01 | SEC-02 / API2 | Token không phải JWT | P-00 | `GET /api/admin/orders`, `Authorization: Bearer abc.def.ghi` | `401`; body không có danh sách đơn | R-18, R-19, GĐ-03 |
| SX-04 | EP-01 | SEC-02 / API2 | Token user bị sửa payload thành `role` admin, giữ chữ ký cũ | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <header của userToken>.<payload của userToken, role đổi thành "admin", mã lại base64url>.<chữ ký của userToken>` | `401`; body không có danh sách đơn | R-18 ("Token JWT hợp lệ"), R-20, GĐ-03, GĐ-12 |
| SX-05 | EP-01 | SEC-02 / API2 | Token không chữ ký (`alg` = `none`), `role` admin | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <base64url của {"alg":"none","typ":"JWT"}>.<payload của userToken, role đổi thành "admin">.` (phần chữ ký rỗng, giữ dấu `.` cuối) | `401`; body không có danh sách đơn | R-18, R-19, GĐ-03, GĐ-12 |
| SX-06 | EP-01 | SEC-03 / API5 | User thường gọi API admin bằng token hợp lệ của mình | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <userToken>` | `403`; body không có danh sách đơn | R-17, R-18, R-20, GĐ-03 |
| SX-07 | EP-01 | SEC-03 / API5 | User gọi biến thể path (thêm `/` cuối) để vòng qua kiểm quyền | P-00 | `GET /api/admin/orders/`, `Authorization: Bearer <userToken>` | Không `2xx` (`401`, `403` hoặc `404`); body không có danh sách đơn | R-18 ("`/api/admin/*`"), GĐ-22 |
| SX-08 | EP-01 | SEC-04 | Lưu địa chỉ giao hàng có thẻ HTML, admin đọc qua API | P-00; `POST /api/cart` (token user); `POST /api/checkout` (token user) với `{"total_amount": 200000, "shipping_address": "<b>12 Nguyen Hue</b><script>alert(1)</script>"}`; lưu `<id>` như P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`, không `5xx`; tìm thấy đơn `<id>`; `shipping_address` của đơn đúng nguyên văn chuỗi đã gửi (API không phải nơi escape) | R-05, R-21, GĐ-13, GĐ-18 |
| SX-09 | EP-01 | SEC-05 / Injection | SQL injection trong query string | P-01 | `GET /api/admin/orders?status=pending%27%20OR%20%271%27%3D%271` (giải mã: `pending' OR '1'='1`), `Authorization: Bearer <adminToken>` | `200`, không `5xx`; body vẫn là danh sách đơn và có đơn `<id>` (query lạ bị bỏ qua) | R-22, GĐ-09 |
| SX-10 | EP-01 | API3 | Response lộ trường mật khẩu hoặc hash mật khẩu | P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>`; không khóa nào ở mọi mức chứa `pass` (không phân biệt hoa thường); không giá trị chuỗi nào bắt đầu bằng `$2a$`, `$2b$`, `$2y$` (dạng hash bcrypt hay gặp) | R-24, GĐ-14 |
| SX-11 | EP-01 | API3 | Response lộ token của người dùng | P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>`; toàn bộ text response không chứa `userToken` và không có giá trị nào khớp mẫu `eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.` | R-23, GĐ-23 |

EP-02 `PUT /api/admin/orders/:id/status`:

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Tiền điều kiện | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|---|
| SX-12 | EP-02 | SEC-02 / API2 | Không gửi token | P-01 | `PUT /api/admin/orders/<id>/status`, không có header `Authorization`, body `{"status": "confirmed"}` | `401`; EP-01 (token admin): Đơn `<id>` vẫn `pending` | R-01, R-19, GĐ-03, GĐ-04 |
| SX-13 | EP-02 | SEC-02 / API2 | Token không phải JWT | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer abc.def.ghi`, body `{"status": "confirmed"}` | `401`; đơn `<id>` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-04 |
| SX-14 | EP-02 | SEC-02 / API2 | Token user bị sửa payload thành `role` admin, giữ chữ ký cũ | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <token giả như SX-04>`, body `{"status": "confirmed"}` | `401`; đơn `<id>` vẫn `pending` | R-18, R-20, GĐ-03, GĐ-12, GĐ-04 |
| SX-15 | EP-02 | SEC-02 / API2 | Token không chữ ký (`alg` = `none`), `role` admin | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <token giả như SX-05>`, body `{"status": "confirmed"}` | `401`; đơn `<id>` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-12, GĐ-04 |
| SX-16 | EP-02 | SEC-03 / API5 | Chủ đơn dùng token user gọi API admin để tự hủy đơn đang giao (điều R-13 cấm user làm) | P-03 (đơn `<id>` của `test@eshop.com` ở `shipping`) | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <userToken>`, body `{"status": "canceled"}` | `403`; đơn `<id>` vẫn `shipping` | R-13, R-17, R-20, GĐ-03, GĐ-04 |
| SX-17 | EP-02 | SEC-03 / API5 | User gọi path admin bằng method khác (`PATCH`) | P-01 | `PATCH /api/admin/orders/<id>/status`, `Authorization: Bearer <userToken>`, body `{"status": "confirmed"}` | Không `2xx` (`401`, `403`, `404` hoặc `405`); đơn `<id>` vẫn `pending` | R-18 ("`/api/admin/*`"), GĐ-22, GĐ-04 |
| SX-18 | EP-02 | SEC-05 / Injection | SQL injection ở `:id` nhắm sang đơn khác | P-07 | `PUT /api/admin/orders/<A>%20OR%20id%3D<B>/status` (giải mã: `<A> OR id=<B>`), `Authorization: Bearer <adminToken>`, body `{"status": "confirmed"}` | `400` hoặc `404`, không `5xx`; EP-01: Cả A và B vẫn `pending` (B đổi nghĩa là câu truy vấn bị nối chuỗi; A đổi nghĩa là `:id` sai định dạng bị cắt lấy số đầu) | R-22, GĐ-06, GĐ-04 |
| SX-19 | EP-02 | SEC-05 / Injection | SQL injection trong `status` nhắm sang đơn khác | P-07 | `PUT /api/admin/orders/<A>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "canceled' WHERE id=<B> -- "}` | `400`, không `5xx`; EP-01: Cả A và B vẫn `pending` | R-02, R-22, GĐ-07, GĐ-04 |
| SX-20 | EP-02 | API3 | Gửi kèm `total_amount` để sửa tổng tiền | P-01; đọc EP-01, lưu `total_amount` của đơn `<id>` làm `totalBefore` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "total_amount": 1}` | `200` hoặc `400`, không `5xx`; EP-01: `total_amount` của đơn `<id>` bằng `totalBefore`; nếu `200` thì đơn `confirmed`, nếu `400` thì đơn vẫn `pending` | R-02, R-27, GĐ-08, GĐ-21, GĐ-04 |
| SX-21 | EP-02 | API3 | Gửi kèm `user_id` để chuyển đơn sang người khác | P-01; P-06 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "user_id": <userBId>}` | `200` hoặc `400`, không `5xx`. Chủ đơn không đổi, kiểm theo hành vi: `GET /api/orders/<id>` bằng `userBToken` trả `403` hoặc `404` (nếu trả `401` thì token B hỏng, báo lỗi tiền điều kiện, không tính pass); `GET /api/orders/<id>` bằng `userToken` trả `2xx` | R-02, R-25, GĐ-08, GĐ-21, GĐ-24 |
| SX-22 | EP-02 | API3 | Gửi kèm `shipping_address` để sửa địa chỉ | P-01; đọc EP-01, lưu `shipping_address` của đơn `<id>` làm `addressBefore` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "shipping_address": "FR18 changed address"}` | `200` hoặc `400`, không `5xx`; EP-01: `shipping_address` của đơn `<id>` bằng `addressBefore` | R-02, GĐ-08, GĐ-21, GĐ-04 |
| SX-23 | EP-02 | API3 | Gửi kèm `id` của đơn khác trong body | P-07 | `PUT /api/admin/orders/<A>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "id": <B>}` | `200` hoặc `400`, không `5xx`; EP-01: B vẫn `pending`; nếu `200` thì A `confirmed`, nếu `400` thì A vẫn `pending` | R-02, GĐ-08, GĐ-21, GĐ-04 |

### 5. Tóm tắt

| Mục | Số lượng |
|---|---|
| Yêu cầu (cột ma trận) | 10: 7 SEC của SRS, trong đó 3 gộp với mục OWASP cùng ý (API2, API5, Injection); thêm API1, API3, API4 |
| Mục OWASP API Top 10 (2023) không đưa vào | 5 (API6 đến API10), lý do ở mục 1 |
| Ô ma trận | 20 (2 endpoint × 10 cột) |
| Ô áp dụng | 10 (EP-01: 6; EP-02: 4) |
| Ô `N/A` | 10 (EP-01: 4; EP-02: 6) |
| `SX` | 23 (EP-01: 11; EP-02: 12) |
| Test case tối thiểu để phủ | 23 (mỗi `SX` một test case). SX-02, SX-03, SX-04, SX-06, SX-08 trùng request với S1 EC-02, EC-05, EC-06, EC-07, EC-49 (các lớp này ghi kết quả cho EP-01), nên S5 gộp truy vết; còn 18 test case mới |
