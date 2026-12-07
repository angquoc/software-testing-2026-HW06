# FR-01 Đăng ký tài khoản: Thiết kế sau duyệt (S0 đến S4)

- Feature: FR-01 Đăng ký tài khoản, endpoint `POST /api/register` (EP-01)
- Ngày duyệt: 2026-12-07 (lấy từ lệnh shell)
- Người duyệt: Sinh viên Nguyễn Thị Ánh Ngọc (23120061)
- Bản AI làm gốc: `ai_raw/s0_spec.md` (commit `f9c16d4`), `ai_raw/s1_domain.md` (commit `18c6805`), `ai_raw/s2_state.md` (commit `b36e318`), `ai_raw/s3_security.md` (commit `0b4c6a1`), `ai_raw/s4_schema.md` (commit `1ecf7d4`); không có bản viết lại `_vN`
- Kết quả duyệt: Giữ nguyên nội dung của bản AI. Mọi câu hỏi mở đã chốt theo phương án AI đề xuất (mục 6). Không có thay đổi về nội dung (mục 7)

File này là bản đầy đủ của S0 đến S4 sau duyệt, chép từ bản AI và giữ nguyên mã mục. Phần "Câu hỏi cho sinh viên" của từng bước được gom vào mục 6.

## 1. S0 Đặc tả

Nguồn: `ai_raw/s0_spec.md`.

Ghi chú cách trích: Câu trích nguyên văn đặt trong dấu `` ` `` (hai dấu khi câu gốc có sẵn dấu `` ` ``) để giữ đúng bản gốc, kể cả ký hiệu Markdown (`**`) và dấu gạch dài của bản gốc. Số dòng là số dòng trong file tại commit EShop `85af3ba`.

### Giả định

- GĐ-01: Response lỗi (mọi trường hợp bị từ chối) có mã status không thuộc 2xx, và không tạo tài khoản. Kiểm tác dụng phụ bằng cách đăng nhập (EP-02) với email và mật khẩu vừa gửi: Đăng nhập phải không thành công. Lý do: Đặc tả không định nghĩa response lỗi nào cho EP-01; "từ chối" (R-05) và "phải" (R-01 đến R-04) chỉ có nghĩa khi tài khoản không được tạo. Dùng ở: Mọi lớp không hợp lệ của S1
- GĐ-02: EP-01 không yêu cầu token. Gửi kèm `Authorization` (token user, token admin, token sai) không làm đổi kết quả đăng ký. Lý do: Mục 1.1 của đặc tả API không ghi header `Authorization`, trong khi mục 2, 4, 5.2, 6 có ghi; đăng ký là thao tác của người chưa có tài khoản. Dùng ở: S2 (trạng thái phiên), S3 (ô SEC-02)
- GĐ-03: Với mọi input, EP-01 không trả 5xx. Input sai phải bị từ chối có kiểm soát (4xx). Lý do: Thông lệ REST; OWASP xếp lỗi máy chủ lộ ra ngoài do input sai vào nhóm xử lý lỗi kém. Đặc tả không nói. Dùng ở: Lớp sai kiểu, chuỗi rất dài, body hỏng, injection
- GĐ-04: Chuỗi rỗng `""` ở `name`, `email`, `password` được coi là "không cung cấp" theo R-01. Lý do: Trường có mặt nhưng không có nội dung thì không thỏa "phải cung cấp". Dùng ở: S1 lớp rỗng của V cho ba trường
- GĐ-05: `name`, `email`, `password` có kiểu chuỗi. Giá trị khác kiểu (số, boolean, `null`, mảng, object) bị từ chối theo GĐ-01. Lý do: Body mẫu ở mục 1.1 dùng chuỗi cho cả ba trường; đặc tả không ghi kiểu. Dùng ở: S1 lớp sai kiểu, S4 schema request
- GĐ-06: Tài khoản tạo qua EP-01 không có quyền admin (`role` khác `'admin'`). Lý do: SRS FR-12 chỉ nói Admin là tài khoản có `role = 'admin'`; SRS không có chức năng nào cho phép tự đăng ký thành admin. Dùng ở: S3 (gửi kèm trường `role`), kiểm qua EP-03 hoặc EP-02
- GĐ-07: Response 200 của EP-01: `id` là số nguyên dương; `message` bằng đúng chuỗi `User registered successfully`; response không chứa mật khẩu (dạng gốc hay dạng băm). Response được phép có thêm trường khác. Lý do: Body mẫu ở mục 1.1 có `"id": 1` (số nguyên) và chuỗi message cụ thể; SEC-01 và FR-19 cho thấy mật khẩu không được lộ ra; đặc tả không nói response có đủ trường hay không. Dùng ở: S4 `SC` của EP-01 mã 200
- GĐ-08: Body không phải JSON hợp lệ, thiếu body, hoặc `Content-Type` không phải `application/json` thì bị từ chối theo GĐ-01 và GĐ-03. Lý do: Mục 1.1 ghi "Body (JSON)"; đặc tả không nói hệ thống xử lý định dạng khác thế nào. Dùng ở: S1 biến header và body
- GĐ-09: "Chữ hoa", "chữ thường" trong R-04 hiểu là chữ Latin `A-Z`, `a-z`. Dữ liệu test mật khẩu chỉ dùng `A-Z`, `a-z`, `0-9` và 7 ký tự của R-04 (trừ lớp cố ý dùng ký tự ngoài danh sách ở CH-spec-05). Chữ có dấu tiếng Việt trong mật khẩu không test. Lý do: SRS không định nghĩa chữ hoa, chữ thường; ví dụ trong đặc tả chỉ có chữ Latin. Dùng ở: S1 biến `password`
- GĐ-10: Tên có dấu tiếng Việt (ví dụ `Nguyễn Văn A`) là tên hợp lệ. Lý do: SRS FR-21 yêu cầu giao diện tiếng Việt, người dùng là người Việt; SRS không giới hạn ký tự của Họ Tên. Dùng ở: S1 lớp hợp lệ của `name`

### Nội dung

#### 1. Endpoint

Base URL theo đặc tả API dòng 5: `http://localhost:3000`.

EP-01 là endpoint của FR-01 (đối tượng test). EP-02 đến EP-04 thuộc FR khác, chỉ dùng để chuẩn bị dữ liệu hoặc kiểm tác dụng phụ (README repo nhóm mục 8.1 cho phép); không thiết kế test case nhắm vào chúng.

| Mã | Method | Path | Xác thực | Mô tả ngắn | Nguồn |
|---|---|---|---|---|---|
| EP-01 | POST | `/api/register` | Không ghi trong đặc tả (GĐ-02) | Đăng ký tài khoản mới | `api_specification.md` mục 1.1 (dòng 11 đến 21); README repo nhóm mục 8.1 |
| EP-02 | POST | `/api/login` | Không ghi trong đặc tả | Hỗ trợ: Kiểm tài khoản vừa tạo đăng nhập được (hoặc không, với request bị từ chối) | `api_specification.md` mục 1.2 (dòng 23 đến 32) |
| EP-03 | GET | `/api/admin/users` | `Authorization: Bearer <token admin>` | Hỗ trợ: Kiểm tài khoản đã lưu, role, không lộ mật khẩu | `api_specification.md` mục 6 (dòng 173), 6.1 (dòng 176); SRS FR-19 |
| EP-04 | GET | `/api/users/me` | `Authorization: Bearer <token>` | Hỗ trợ: Đọc lại hồ sơ của tài khoản vừa tạo (tên đã lưu) | `api_specification.md` mục 2 (dòng 59), 2.1 (dòng 62) |

#### 2. Tham số

##### EP-01 `POST /api/register`

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `name` | body | Không nêu; ví dụ là chuỗi `"Nguyen Van A"` (GĐ-05) | Có | Không nêu (ngoài việc phải cung cấp) | SRS FR-01 dòng 32; `api_specification.md` mục 1.1 dòng 16 |
| `email` | body | Không nêu; ví dụ là chuỗi `"test@domain.com"` (GĐ-05) | Có | Định dạng hợp lệ (`user@domain.com`); duy nhất trong hệ thống | SRS FR-01 dòng 32, 33; `api_specification.md` mục 1.1 dòng 17 |
| `password` | body | Không nêu; ví dụ là chuỗi `"Password123!"` (GĐ-05) | Có | Tối thiểu 8 ký tự; ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số, 1 ký tự đặc biệt trong `@`, `$`, `!`, `%`, `*`, `?`, `&` | SRS FR-01 dòng 32, 34; `api_specification.md` mục 1.1 dòng 18 |
| Xác nhận mật khẩu (tên trường không có trong đặc tả API) | Không nêu | Không nêu | Có theo SRS; không có trong body của đặc tả API | Phải khớp `password` | SRS FR-01 dòng 35; xem CH-spec-01 |
| `Content-Type` | header | Không nêu; đặc tả ghi "Body (JSON)" | Không nêu (GĐ-08) | Không nêu | `api_specification.md` mục 1.1 dòng 13 |
| `Authorization` | header | Không nêu | Không (GĐ-02) | Không nêu | `api_specification.md` mục 1.1 (không có dòng header) |

##### EP-02 `POST /api/login` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `email` | body | Không nêu; ví dụ là chuỗi | Không nêu | Không nêu | `api_specification.md` mục 1.2 dòng 27 |
| `password` | body | Không nêu; ví dụ là chuỗi | Không nêu | Không nêu | `api_specification.md` mục 1.2 dòng 28 |

##### EP-03 `GET /api/admin/users` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | `Bearer <token>` | Có | Tài khoản phải có quyền Admin | `api_specification.md` mục 6 dòng 173 |

##### EP-04 `GET /api/users/me` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | `Bearer <token>` | Có | Không nêu | `api_specification.md` mục 2 dòng 59 |

#### 3. Response đã định nghĩa

##### EP-01

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| 200 | Đăng ký thành công | `{"message": "User registered successfully", "id": 1}` | `api_specification.md` mục 1.1 dòng 21 |

Đặc tả không định nghĩa response nào khác cho EP-01: Không có mã lỗi, không có body lỗi (xem CH-spec-02, GĐ-01).

##### EP-02 đến EP-04

| Endpoint | Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|---|
| EP-02 | 200 | Đăng nhập thành công | Không có body mẫu. Câu mô tả: ``Trả về chuỗi JWT `token` và thông tin `user`.`` | `api_specification.md` mục 1.2 dòng 32 |
| EP-03 | Không nêu | Không nêu | Không nêu. SRS FR-19 yêu cầu danh sách không lộ mật khẩu (R-13) | SRS FR-19 dòng 226 |
| EP-04 | Không nêu | Không nêu | Không nêu | `api_specification.md` mục 2.1 |

#### 4. Quy tắc

| Mã | Câu trích nguyên văn | Nguồn | Endpoint liên quan |
|---|---|---|---|
| R-01 | `Người dùng phải cung cấp: **Họ Tên**, **Email**, **Mật khẩu**.` | SRS mục 2, FR-01 dòng 32 | EP-01 |
| R-02 | ``Email phải có định dạng hợp lệ (`user@domain.com`) và là duy nhất trong hệ thống.`` (phần định dạng) | SRS mục 2, FR-01 dòng 33 | EP-01 |
| R-03 | ``Email phải có định dạng hợp lệ (`user@domain.com`) và là duy nhất trong hệ thống.`` (phần duy nhất) | SRS mục 2, FR-01 dòng 33 | EP-01 |
| R-04 | ``**Yêu cầu mật khẩu mạnh**: Tối thiểu 8 ký tự, có ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số và 1 ký tự đặc biệt (`@`, `$`, `!`, `%`, `*`, `?`, `&`).`` | SRS mục 2, FR-01 dòng 34 | EP-01 |
| R-05 | `Phải có trường **Xác nhận mật khẩu** — hệ thống từ chối nếu hai trường không khớp.` | SRS mục 2, FR-01 dòng 35 | EP-01 (xem CH-spec-01) |
| R-06 | `Sau khi đăng ký thành công, người dùng được chuyển tới trang Đăng nhập.` | SRS mục 2, FR-01 dòng 36 | Giao diện; API không kiểm được việc chuyển trang. Liên quan EP-01 ở chỗ: Sau đăng ký, người dùng tự đăng nhập (EP-02) |
| R-07 | Body mẫu: `{"name": "Nguyen Van A", "email": "test@domain.com", "password": "Password123!"}` (trích từ khối JSON nhiều dòng, gộp một dòng) | `api_specification.md` mục 1.1 dòng 13 đến 20 | EP-01 |
| R-08 | ``**Phản hồi thành công (200 OK):** `{"message": "User registered successfully", "id": 1}` `` | `api_specification.md` mục 1.1 dòng 21 | EP-01 |
| R-09 | ``Admin: `admin@eshop.com` / `Admin123!` `` và ``User test: `test@eshop.com` / `Test1234!` `` (tài khoản mặc định, tức hai email đã tồn tại khi hệ thống khởi động) | SRS mục 1 dòng 21 đến 24 | EP-01 (dữ liệu cho email trùng), EP-03 (token admin) |
| R-10 | ``**Phạm vi tài liệu**: Mô tả **yêu cầu nghiệp vụ đúng** của hệ thống EShop.`` và `Sinh viên sử dụng tài liệu này làm cơ sở thiết kế test case, sau đó kiểm thử hệ thống thực để tìm ra các điểm triển khai không tuân thủ đặc tả.` | SRS đầu file dòng 5, 6 | Mọi endpoint (quy tắc chung: SRS là yêu cầu đúng) |
| R-11 | `Đăng nhập thành công trả về JWT Token.` | SRS mục 2, FR-02 dòng 43 | EP-02 (kiểm tài khoản mới đăng nhập được) |
| R-12 | ``Phân hệ Admin chỉ dành cho tài khoản có `role = 'admin'`.`` | SRS mục 6, FR-12 dòng 176 | EP-01 (gián tiếp: Tài khoản tự đăng ký không được là admin, GĐ-06), EP-03 |
| R-13 | `Admin xem danh sách tất cả người dùng (không lộ mật khẩu).` | SRS mục 6, FR-19 dòng 226 | EP-03 (kiểm mật khẩu của tài khoản vừa tạo không lộ) |
| R-14 | ``Người dùng chỉ có thể cập nhật hồ sơ của chính mình; không thể tự thay đổi thuộc tính `role`.`` | SRS mục 2, FR-04 dòng 67 | Nói về hồ sơ (FR-04), không về đăng ký. Ghi lại vì cùng nguyên tắc với CH-spec-08 |
| R-15 | SEC-01: `Mật khẩu **không** được lưu dưới dạng plaintext.` | SRS mục 9 dòng 278 | EP-01 (mật khẩu được lưu khi đăng ký). Hộp đen chỉ kiểm gián tiếp: Mật khẩu không xuất hiện trong response của EP-01, EP-02, EP-03, EP-04 |
| R-16 | SEC-02: `Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ.` | SRS mục 9 dòng 279 | EP-01 không yêu cầu token (GĐ-02); S3 xét áp dụng |
| R-17 | SEC-03: ``API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token.`` | SRS mục 9 dòng 280 | EP-01 không phải API admin; EP-03 là API admin (hỗ trợ) |
| R-18 | SEC-04: ``Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp.`` | SRS mục 9 dòng 281 | EP-01 (`name` do user nhập, xem CH-spec-09); phần hiển thị là giao diện |
| R-19 | SEC-05: `Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp.` | SRS mục 9 dòng 282 | EP-01 (`email` dùng để kiểm trùng, cả ba trường được lưu) |
| R-20 | SEC-06: ``API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client.`` | SRS mục 9 dòng 283 | Nói về API hồ sơ; S3 xét có áp dụng tương tự cho EP-01 không (CH-spec-08) |
| R-21 | SEC-07: `OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số), có thời hạn và vô hiệu hóa sau khi dùng.` | SRS mục 9 dòng 284 | Không liên quan EP-01 (thuộc FR-03) |

Câu SRS về đăng ký nhưng thuộc giao diện, không kiểm qua API: R-06; FR-22 (``Trường Email phải dùng `type="email"`.``, ``Trường Mật khẩu phải dùng `type="password"` (không hiển thị rõ).``, dấu `*` ở trường bắt buộc, vị trí thông báo lỗi); FR-20 (đăng ký trên Mobile).

#### 5. Đặc tả không nói

| Mã | Chỗ thiếu | Ảnh hưởng tới bước nào | Câu hỏi / giả định đề xuất |
|---|---|---|---|
| CH-spec-01 | Tên trường Xác nhận mật khẩu trong body API; API có phải kiểm hay không (SRS có, đặc tả API không có) | S1, S4, S5 | Xem CH-spec-01, đề xuất b |
| CH-spec-02 | Mã status lỗi của EP-01 | S1, S2, S3, S4, S5 | Xem CH-spec-02, đề xuất c |
| GĐ-01 | Body lỗi và tác dụng phụ khi bị từ chối | S1, S4, S5 | Không assert hình dạng body lỗi; kiểm không tạo tài khoản qua EP-02 |
| GĐ-02 | EP-01 có yêu cầu token không | S2, S3 | Không yêu cầu |
| CH-spec-03 | Độ dài tối đa của `name`, `email`, `password` | S1 | Xem CH-spec-03, đề xuất a |
| GĐ-03 | Hệ thống phản ứng thế nào với input sai kiểu, rất dài, hỏng | S1, S3, S5 | Không trả 5xx |
| GĐ-04 | Chuỗi rỗng có tính là đã cung cấp không | S1 | Không |
| CH-spec-04 | `name` toàn khoảng trắng | S1 | Xem CH-spec-04, đề xuất a |
| GĐ-05 | Kiểu dữ liệu của 3 trường | S1, S4 | Chuỗi |
| GĐ-10 | Ký tự được phép trong `name` | S1 | Tên có dấu tiếng Việt hợp lệ |
| CH-spec-05 | Ký tự đặc biệt ngoài danh sách của R-04 | S1 | Xem CH-spec-05, đề xuất a |
| GĐ-09 | Định nghĩa chữ hoa, chữ thường | S1 | Chữ Latin `A-Z`, `a-z` |
| CH-spec-06 | Email trùng có phân biệt hoa thường không | S1, S2 | Xem CH-spec-06, đề xuất a |
| CH-spec-07 | Quy tắc định dạng email đầy đủ | S1 | Xem CH-spec-07, đề xuất a |
| CH-spec-08 | Trường thừa trong body (`role`, `id`, `isAdmin`) | S1, S3 | Xem CH-spec-08, đề xuất c |
| GĐ-06 | Role của tài khoản mới | S3, S4 | Không phải admin |
| GĐ-07 | Kiểu của `id`, trường khác trong response 200, mật khẩu trong response | S4 | `id` số nguyên dương, `message` đúng chuỗi, không có mật khẩu, cho phép trường thêm |
| GĐ-08 | Body không phải JSON, thiếu body, `Content-Type` khác | S1 | Bị từ chối, không 5xx |
| CH-spec-09 | `name` chứa HTML hoặc script | S1, S3 | Xem CH-spec-09, đề xuất b |
| CH-spec-10 | Giới hạn số lần đăng ký (OWASP API4) | S3 | Xem CH-spec-10, đề xuất a |

Chỗ thiếu khác, không cần câu hỏi riêng: Đặc tả không nói `id` tăng dần hay có giá trị cụ thể nào, nên test không assert giá trị `id`. Đặc tả không nói hệ thống có cắt khoảng trắng đầu cuối của `email`, `name` hay không; theo CH-spec-07 phương án a, email có khoảng trắng là định dạng sai.

#### 6. Hướng dẫn khảo sát cho sinh viên

Ảnh khảo sát chỉ cho biết hệ thống đang làm gì; không dùng làm kết quả mong đợi. Từ bước `postman` mới dùng ảnh để lấy tên trường thật khi viết script. Hành vi khác đặc tả hoặc chỗ đặc tả không nói thấy trong ảnh thì ghi ở `01_design.md` khi review (loại `Mơ hồ` hoặc `Thiếu`), không sửa file này.

Trước khi gọi: Bật backend (`cd eshop-sut/backend && node server.js`), kiểm địa chỉ là `http://localhost:3000`.

| Ảnh | Bắt buộc | Request | Ghi chú |
|---|---|---|---|
| `survey/EP-01.png` | Có | `POST http://localhost:3000/api/register`<br>Header: `Content-Type: application/json`, `X-Student-Id: 23120061`<br>Body: `{"name": "Survey User", "email": "survey_<giờ phút>@test.com", "password": "Password123!"}` | Chụp cả status, body response và header response. Email có giờ phút để không trùng nếu gọi lại |
| `survey/EP-02.png` | Không | `POST http://localhost:3000/api/login`<br>Header: `Content-Type: application/json`, `X-Student-Id: 23120061`<br>Body: Email và mật khẩu vừa đăng ký ở `EP-01.png` | Giúp bước `postman` biết tên trường trong `user` (ví dụ có trường role hay không) |

## 2. S1 Phân hoạch miền và giá trị biên

Nguồn: `ai_raw/s1_domain.md`.

### Quyết định từ S0 áp dụng ở bước này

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

### Giả định

Không có giả định mới. Bước này dùng GĐ-01 đến GĐ-10 của S0.

Thêm ở bước extend (xem mục 7):

- GĐ-15: R-04 chỉ nêu các loại ký tự mật khẩu phải có, không nêu ký tự nào bị cấm. Mật khẩu đủ 5 điều kiện của R-04 mà có thêm ký tự khác (ví dụ dấu cách) là hợp lệ. Lý do: Đặc tả không có câu nào cấm ký tự; CH-spec-05 phương án a chỉ quyết ký tự nào được tính là ký tự đặc biệt. Dùng ở: EC-52, FR01-E-05

### Nội dung

#### Quy ước kết quả mong đợi

Hai kết quả dưới đây lặp lại ở nhiều lớp, nên đặt tên để bảng ngắn gọn.

- KQ-NHẬN: Status 200; body có `message` bằng `User registered successfully` và `id` là số nguyên dương, không có mật khẩu (R-08, GĐ-07); tài khoản được tạo: Đăng nhập EP-02 bằng email và mật khẩu vừa gửi trả 200 có `token` (R-11), EP-04 với token đó trả `name` đúng như đã gửi.
- KQ-TỪCHỐI: Status thuộc 4xx, không phải 2xx hay 5xx (CH-spec-02 phương án c, GĐ-03); không tạo tài khoản: Đăng nhập EP-02 bằng email và mật khẩu vừa gửi không thành công (GĐ-01). Lớp mà request không có email dùng được để đăng nhập (thiếu, null, sai kiểu) thì kiểm qua EP-03: Không có tài khoản nào mang `name` đã gửi (`name` có phần thay đổi theo lượt chạy).

Giá trị có `<ts>` là phần thay đổi theo lượt chạy (ví dụ timestamp), để email không trùng giữa các lượt.

#### 1. Biến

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

#### 2. Lớp tương đương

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
| EC-51 | V-02 | Có khoảng trắng ở đầu và cuối (thêm ở bước extend) | Không hợp lệ | `" e04_<ts>@test.com "` | KQ-TỪCHỐI; đăng nhập bằng cả dạng có khoảng trắng lẫn dạng đã cắt khoảng trắng đều không thành công | R-02, CH-spec-07 phương án a |
| EC-52 | V-03 | Đủ 5 điều kiện, có dấu cách ở giữa (thêm ở bước extend) | Hợp lệ | `"Pass word123!"` | KQ-NHẬN; đăng nhập bằng đúng mật khẩu có dấu cách được | R-04, GĐ-15 |

#### 3. Giá trị biên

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

#### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Biến | 8 (6 input, trong đó 2 ngầm; 2 output) |
| Lớp tương đương | 50: 13 hợp lệ (input), 30 không hợp lệ (input), 3 không xác định, 4 lớp đầu ra (2 hợp lệ, 2 lỗi). Bước extend thêm EC-51 (không hợp lệ), EC-52 (hợp lệ), tổng 52 |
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

## 3. S2 Mô hình chuyển trạng thái

Nguồn: `ai_raw/s2_state.md`.

### Quyết định trước khi viết

Sinh viên chốt ngày 07/12/2026, trước khi viết bản này.

| Câu hỏi | Chốt | Hệ quả |
|---|---|---|
| Mô hình một máy hay nhiều máy (tài khoản của email E, phiên của người gọi) | Một máy cho tài khoản của email E; phiên của người gọi (không token, token user, token admin, token sai) đưa vào sự kiện | Giữ đúng điều S1 ghi: Lớp có token của V-05 phân tích ở S2 |
| Response đăng ký có được chứa token đăng nhập không | Không kiểm | Kết quả mong đợi không nói về trường `token` trong response của EP-01 (GĐ-07 cho phép trường thêm) |

### Giả định

Không có giả định mới. Bước này dùng GĐ-01, GĐ-02, GĐ-06, GĐ-07 của S0 và quy ước KQ-NHẬN, KQ-TỪCHỐI của S1.

### Nội dung

#### 1. Đối tượng có trạng thái

Đối tượng: Tài khoản gắn với một email E cụ thể (E = `user_<ts>@test.com`, mỗi test case một E riêng).

Lý do chọn:

- FR-01 chỉ tạo mới, SRS không nêu trạng thái nào cho tài khoản. Theo hướng dẫn của bước (feature chỉ tạo mới), mô hình tài nguyên đơn giản: Chưa tồn tại, đã tồn tại.
- Hành vi của EP-01 phụ thuộc vào trạng thái này: R-03 (email là duy nhất trong hệ thống) làm cùng một request được nhận khi E chưa có tài khoản và bị từ chối khi E đã có.
- Phiên của người gọi (có token hay không, token của ai) không đổi khi đăng ký và theo GĐ-02 không ảnh hưởng kết quả, nên đưa vào sự kiện thay vì tách máy thứ hai (quyết định ở trên).

Ngoài mô hình:

- Tài khoản bị tạm khóa do đăng nhập sai (FR-02): Với EP-01, trạng thái này cư xử như "đã có tài khoản" (email vẫn tồn tại), không tách trạng thái riêng.
- Tài khoản bị admin xóa (FR-19, `DELETE /api/admin/users/:id`): Sự kiện xóa thuộc FR khác. Kiểm "đăng ký lại email đã bị xóa" cần chuỗi hai lần chuyển (xóa rồi đăng ký), là 1-switch, ngoài mức phủ G3.

#### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | Chưa có tài khoản E | Không tài khoản nào có email E | Đầu | R-03 |
| ST-02 | Đã có tài khoản E | Có đúng một tài khoản với email E, tên N1, mật khẩu P1 | Cuối (trong phạm vi mô hình: Không sự kiện nào của EP-01 đưa tài khoản ra khỏi trạng thái này) | R-03, R-08, R-11 |

#### 3. Sự kiện

Mọi sự kiện là một request tới EP-01 với email E. "Dữ liệu hợp lệ" là `name`, `password` thuộc lớp hợp lệ của S1 (ví dụ `name` = `"Nguyen Van A <ts>"`, `password` = `"Password123!"`).

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Đăng ký E, dữ liệu hợp lệ, không token | `POST /api/register`, không `Authorization`, body `{"name": N, "email": E, "password": P}` | Khách (không cần đăng nhập) | R-07, GĐ-02 |
| EV-02 | Đăng ký E, dữ liệu hợp lệ, kèm token user | Như EV-01, thêm `Authorization: Bearer <token user>` (token của `test@eshop.com`) | Không nêu; GĐ-02: Token không đổi kết quả | GĐ-02, R-09 |
| EV-03 | Đăng ký E, dữ liệu hợp lệ, kèm token admin | Như EV-01, thêm `Authorization: Bearer <token admin>` (token của `admin@eshop.com`) | Không nêu; GĐ-02 | GĐ-02, R-09 |
| EV-04 | Đăng ký E, dữ liệu hợp lệ, kèm token không hợp lệ | Như EV-01, thêm `Authorization: Bearer invalid.token.value` | Không nêu; GĐ-02 | GĐ-02 |
| EV-05 | Đăng ký E, dữ liệu không hợp lệ | Như EV-01, nhưng `password` = `"Password123"` (lớp EC-36, thiếu ký tự đặc biệt) | Khách | R-04 |

#### 4. Sơ đồ

Sơ đồ chỉ vẽ lần chuyển hợp lệ (như slide S06.1 trang 4). Cặp không hợp lệ (request bị từ chối, trạng thái giữ nguyên) nằm ở bảng trạng thái mục 5.

```mermaid
stateDiagram-v2
    state "ST-01 Chưa có tài khoản E" as ST01
    state "ST-02 Đã có tài khoản E" as ST02
    [*] --> ST01
    ST01 --> ST02 : EV-01 [E chưa tồn tại] / tạo tài khoản, trả 200
    ST01 --> ST02 : EV-02 [E chưa tồn tại] / tạo tài khoản, trả 200
    ST01 --> ST02 : EV-03 [E chưa tồn tại] / tạo tài khoản không có quyền admin, trả 200
    ST01 --> ST02 : EV-04 [E chưa tồn tại] / tạo tài khoản, trả 200
    ST02 --> [*]
```

#### 5. Bảng trạng thái

Mọi cặp trạng thái × sự kiện (2 × 5 = 10 ô).

| Trạng thái | EV-01 | EV-02 | EV-03 | EV-04 | EV-05 |
|---|---|---|---|---|---|
| ST-01 | TR-01 → ST-02 | TR-02 → ST-02 | TR-03 → ST-02 | TR-04 → ST-02 | IT-01 |
| ST-02 | IT-02 | IT-03 | IT-04 | IT-05 | IT-06 |

#### 6. Lần chuyển hợp lệ

| Mã | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ |
|---|---|---|---|---|---|---|---|
| TR-01 | ST-01 | EV-01 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | EP-02 đăng nhập E / P trả 200 có `token`; EP-04 với token đó trả `name` = N | R-03, R-08, R-11, GĐ-07 |
| TR-02 | ST-01 | EV-02 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01. Thêm: EP-04 với token user trả lại đúng hồ sơ `test@eshop.com` (đăng ký kèm token không làm đổi tài khoản của người gọi) | R-08, GĐ-02 |
| TR-03 | ST-01 | EV-03 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01. Thêm: EP-03 (token admin) có tài khoản E với `role` khác `'admin'` (token admin của người gọi không làm tài khoản mới thành admin) | R-08, R-12, GĐ-02, GĐ-06 |
| TR-04 | ST-01 | EV-04 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01 | R-08, GĐ-02 |

#### 7. Cặp không hợp lệ

Ở ST-02, request mang tên N2 và mật khẩu P2 khác N1, P1 (P2 hợp lệ, ví dụ `"Newpass123!"`), để phát hiện tài khoản cũ bị ghi đè.

| Mã | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ |
|---|---|---|---|---|---|
| IT-01 | ST-01 | EV-05 | 4xx, không phải 5xx (KQ-TỪCHỐI) | ST-01: EP-02 đăng nhập E / `Password123` không thành công | R-04, CH-spec-02 phương án c, GĐ-01 |
| IT-02 | ST-02 | EV-01 | 4xx, không phải 5xx | ST-02 giữ nguyên: EP-02 đăng nhập E / P1 trả 200; đăng nhập E / P2 không thành công; EP-04 (token của E / P1) trả `name` = N1 | R-03, CH-spec-02 phương án c, GĐ-01 |
| IT-03 | ST-02 | EV-02 | 4xx, không phải 5xx | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-04 | ST-02 | EV-03 | 4xx, không phải 5xx (token admin không cho vượt quy tắc email duy nhất) | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-05 | ST-02 | EV-04 | 4xx, không phải 5xx | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-06 | ST-02 | EV-05 | 4xx, không phải 5xx | Như IT-02, với P2 = `"Password123"` | R-03, R-04, GĐ-01 |

#### 8. Tiền điều kiện

| Cần | Chuỗi request |
|---|---|
| ST-01 | Không cần request. Sinh email E mới cho test case: `user_<ts>_<mã test case>@test.com` |
| ST-02 | Sinh E như ST-01, rồi `POST /api/register` `{"name": N1, "email": E, "password": P1}` phải trả 200 (đây là TR-01). Không trả 200 thì test case sau bị chặn, ghi là không chạy được chứ không phải pass hay fail |
| Token user | `POST /api/login` `{"email": "test@eshop.com", "password": "Test1234!"}`, lưu `token` |
| Token admin | `POST /api/login` `{"email": "admin@eshop.com", "password": "Admin123!"}`, lưu `token` |
| Token không hợp lệ | Chuỗi cố định `invalid.token.value` |

Ghi chú cho S5 và bước `postman`: SRS FR-02 dòng 42 ghi ``Nếu đăng nhập sai từ **3 lần trở lên** liên tiếp, tài khoản bị tạm khóa **30 giây** (môi trường demo).`` Các bước kiểm "đăng nhập không thành công" là đăng nhập sai. Vì vậy:

- Mỗi test case ở ST-02 dùng email E riêng, không dùng chung một E cho IT-02 đến IT-06.
- Lớp EC-45, EC-46 của S1 kiểm đăng nhập `test@eshop.com` bằng mật khẩu sai. Không để quá 2 lần đăng nhập sai liên tiếp vào `test@eshop.com`, vì tài khoản này còn dùng để lấy token user (EV-02).

#### 9. Tóm tắt

| Mục | Số lượng |
|---|---|
| Trạng thái | 2 (ST-01 đầu, ST-02 cuối) |
| Sự kiện | 5 |
| Ô bảng trạng thái | 10 = 4 TR + 6 IT |

Số test case tối thiểu để phủ mọi `TR` và `IT` (0-switch cộng mọi cặp không hợp lệ): 10. Hai ô có thể dùng chung test case với S1:

- TR-01 trùng request hợp lệ cơ bản của S1 (EC-09, EC-21, EC-43, EC-44).
- IT-01 trùng lớp EC-36 của S1.

Số test case mới cần thêm cho S2: Khoảng 8 (TR-02, TR-03, TR-04, IT-02 đến IT-06).

## 4. S3 Ma trận bảo mật

Nguồn: `ai_raw/s3_security.md`.

### Giả định

Tiếp số từ GĐ-10 của S0.

- GĐ-11: Tài khoản không phải admin gọi API admin (EP-03) bị từ chối với một mã 4xx, không phải 2xx, và không nhận được danh sách người dùng. Lý do: SRS FR-12 yêu cầu mọi API `/api/admin/*` có `role = 'admin'` trong token, SEC-03 yêu cầu kiểm role; đặc tả không nêu mã (RFC 9110 dùng 403 cho trường hợp đã xác thực nhưng không có quyền, nhưng theo tinh thần CH-spec-02 phương án c chỉ kiểm 4xx). Dùng ở: SX-04, SX-05
- GĐ-12: Method khác `POST` trên `/api/register` không được trả 2xx kèm dữ liệu, không trả 5xx; mong đợi 404 hoặc 405. Lý do: Đặc tả chỉ định nghĩa `POST /api/register`; slide API Testing trang 24 (404 khi tài nguyên không tồn tại). Dùng ở: SX-07
- GĐ-13: Response lỗi không lộ chi tiết bên trong: Không có stack trace (dòng dạng `at ...(...js:...)`), không có đường dẫn file mã nguồn, không có câu SQL hay thông báo lỗi của CSDL (ví dụ chữ `SQLITE`). Lý do: Slide API Testing trang 22 (`No leakage — never return a stack trace on 500`); OWASP API8 Security Misconfiguration. Dùng ở: SX-08, SX-10, SX-11
- GĐ-14: Response của EP-02, EP-03, EP-04 cho tài khoản vừa đăng ký không có trường mang mật khẩu (dạng gốc hay dạng băm), và không chứa chuỗi mật khẩu gốc ở bất kỳ đâu. Lý do: SRS FR-19 (R-13) yêu cầu danh sách người dùng không lộ mật khẩu; SEC-01 (R-15) yêu cầu không lưu mật khẩu dạng gốc, nên nếu chuỗi mật khẩu gốc xuất hiện trong response thì đó là dấu hiệu lưu dạng gốc. EP-02, EP-04 áp dụng cùng lý do. Dùng ở: SX-01, SX-02

### Nội dung

#### 1. Yêu cầu bảo mật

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

#### 2. Ma trận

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
| API3 | SX-01, SX-02, SX-04, SX-05, SX-06, SX-12 |
| API4 | N/A: Đặc tả không nêu giới hạn số request hay kích thước body (CH-spec-10 phương án a). Chuỗi rất dài đã có ở S1 (EC-08, EC-20, EC-38), chỉ kiểm không 5xx |
| API5 | SX-07 |
| API6 | N/A: Tạo tài khoản hàng loạt là luồng nhạy cảm, nhưng đặc tả không có cơ chế chống (giới hạn, CAPTCHA) để kiểm, cùng lý do CH-spec-10 |
| API7 | N/A: EP-01 không nhận URL nào từ client, server không gọi ra ngoài |
| API8 | SX-08 |
| API9 | N/A: Đặc tả không có phiên bản API hay endpoint cũ cần quản lý |
| API10 | N/A: Đặc tả không nói EP-01 gọi API bên thứ ba |
| INJ | SX-10, SX-11. NoSQL injection: N/A vì backend dùng SQLite (SRS mục 1 dòng 16); request gửi object vào trường chuỗi đã có ở lớp sai kiểu của S1 |

Ghi chú về API2: Slide S11.1 trang 7 gợi ý kiểm lộ tên người dùng (username enumeration). Ở đăng ký, việc báo email đã tồn tại là bắt buộc theo R-03, nên không coi là lỗ hổng và không có test case. Chính sách mật khẩu mạnh (cũng thuộc API2) đã phủ ở S1 (EC-32 đến EC-37).

#### 3. Chi tiết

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
| SX-12 | EP-01 | API3 | Gán thuộc tính lưu trữ nội bộ khi đăng ký (thêm ở bước extend) | `POST /api/register` `{"name": "Internal User <ts>", "email": "e03_<ts>@test.com", "password": "Password123!", "passwordHash": "fake_hash_value", "createdAt": "2000-01-01"}` | 200 hoặc 4xx đều chấp nhận (CH-spec-08 phương án c), không 5xx. Nếu 200: EP-02 đăng nhập `e03_<ts>@test.com` / `Password123!` trả 200 (mật khẩu không bị thay bằng giá trị client gửi); body của EP-01 và EP-02 không chứa chuỗi `fake_hash_value`, không có trường mật khẩu. Không kiểm `createdAt` vì đặc tả không nêu trường này trong response (bài học L-01). Nếu 4xx: Không tạo tài khoản (GĐ-01) | R-15, CH-spec-08, GĐ-01, GĐ-14 |

Ghi chú:

- SX-10 không mong đợi 200 bắt buộc: Theo CH-spec-07 phương án a, email có `'` không thuộc ca sai đã liệt kê, nhưng cũng không phải ca hiển nhiên hợp lệ. Test case bảo mật chỉ phán có bị injection hay không, không phán định dạng.
- SX-03 có một lần đăng nhập sai vào `admin@eshop.com`. Không để quá 2 lần đăng nhập sai liên tiếp vào tài khoản admin (ghi chú khóa tài khoản ở S2 mục 8), vì token admin còn dùng cho SX-02, SX-04, SX-05, SX-06.

#### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Ô của ma trận (1 endpoint × 18 yêu cầu) | 18 |
| Ô áp dụng | 8 (SEC-01, SEC-04, SEC-05, API2, API3, API5, API8, INJ) |
| Ô N/A | 10 (SEC-02, SEC-03, SEC-06, SEC-07, API1, API4, API6, API7, API9, API10) |
| Mục `SX` | 11 (bước extend thêm SX-12, tổng 12) |

Số test case tối thiểu để phủ S3: 11, mỗi `SX` một test case. SX-08 có thể dùng chung test case với lớp EC-40 của S1, nên số test case mới khoảng 10.

## 5. S4 JSON Schema mong đợi

Nguồn: `ai_raw/s4_schema.md`.

### Giả định

Không có giả định mới. Kiểu của từng trường suy từ body mẫu theo GĐ-07 (S0), đúng phương án mặc định của bước ("suy kiểu từ body mẫu, đánh dấu GĐ").

### Nội dung

#### 1. Danh sách schema

FR-01 chỉ có EP-01 là đối tượng test. EP-02 đến EP-04 (endpoint hỗ trợ) không có `SC`, vì kiểm schema của chúng là kiểm FR khác; việc chúng không lộ mật khẩu đã kiểm ở S3 (SX-01, SX-02).

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 `POST /api/register` | 200 | Đăng ký thành công (KQ-NHẬN của S1, TR-01 đến TR-04 của S2) | `api_specification.md` mục 1.1 dòng 21, R-08 | GĐ-07: `id` là số nguyên dương, `message` đúng chuỗi mẫu, không có mật khẩu, cho phép trường thêm |
| SC-02 | EP-01 `POST /api/register` | 4xx (mọi mã từ 400 đến 499) | Request bị từ chối (KQ-TỪCHỐI của S1, IT-01 đến IT-06 của S2, SX-03, SX-07, SX-08 của S3) | Không có body mẫu; đặc tả không định nghĩa response lỗi | GĐ-01 (không kiểm hình dạng body lỗi), CH-spec-02 phương án c (một mã 4xx), GĐ-12 (404 hoặc 405 cho method khác), CH-schema-01 phương án a |

Mã 5xx không có `SC`: Theo GĐ-03, EP-01 không được trả 5xx với input nào, nên 5xx là kết quả sai chứ không phải một response cần mô tả.

#### 2. Schema

Kiểm mật khẩu không lộ: Schema dùng `"not": {"required": ["password"]}` cho trường tên `password`. Việc tìm chuỗi mật khẩu gốc ở bất kỳ đâu trong body (tên trường khác, dạng băm) không làm được bằng JSON Schema, nên để ở test riêng (SX-01 của S3). Đây là cách chọn cho cả SC-01 và SC-02.

`additionalProperties`: Không đặt `false`. Đặc tả chỉ có body mẫu, không nói đó là đủ mọi trường (GĐ-07 cho phép trường thêm).

SC-01: POST /api/register 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-01 POST /api/register 200",
  "type": "object",
  "required": ["message", "id"],
  "properties": {
    "message": {
      "type": "string",
      "const": "User registered successfully"
    },
    "id": {
      "type": "integer",
      "minimum": 1
    }
  },
  "not": {
    "required": ["password"]
  }
}
```

Căn cứ từng phần của SC-01:

| Phần | Căn cứ |
|---|---|
| `type: object`, `required: [message, id]` | Body mẫu R-08 có đúng hai trường này |
| `message` là chuỗi, bằng `User registered successfully` | Body mẫu R-08 (chuỗi nguyên văn), GĐ-07 |
| `id` là số nguyên, nhỏ nhất 1 | Body mẫu R-08 có `"id": 1`; kiểu và giá trị nhỏ nhất là GĐ-07 |
| `not required password` | GĐ-07; SEC-01 (R-15) |

SC-02: POST /api/register 4xx

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-02 POST /api/register 4xx",
  "if": {
    "type": "object"
  },
  "then": {
    "not": {
      "required": ["password"]
    }
  }
}
```

Căn cứ của SC-02:

| Phần | Căn cứ |
|---|---|
| Không yêu cầu kiểu hay trường nào | GĐ-01, CH-schema-01 phương án a |
| `if object then not required password` | GĐ-14 (cùng lý do: Response không trả mật khẩu); dùng `if` để body không phải object (ví dụ chuỗi) vẫn hợp lệ, vì `required` với dữ liệu không phải object luôn đúng nên `not required` sẽ sai |

Ghi chú cho bước `postman`: `pm.response.to.have.jsonSchema` cần body là JSON. Với SC-02, body lỗi không phải JSON là được phép (GĐ-01), nên test kiểm `Content-Type` trước, chỉ chạy kiểm schema khi là JSON (mẫu ở `postman-patterns.md` mục 6). Với SC-01, body không phải JSON là sai đặc tả, để test fail.

#### 3. Tóm tắt

| Mục | Số lượng |
|---|---|
| `SC` | 2 (SC-01: 200; SC-02: 4xx) |
| `SC` dựa trên giả định | 2: SC-01 một phần (kiểu `id`, không có mật khẩu, theo GĐ-07); SC-02 toàn bộ (đặc tả không có response lỗi) |

Số test case tối thiểu để phủ S4: 2 test case nhóm Contract, mỗi `SC` một test case. Kiểm schema SC-01 và SC-02 cũng nên gắn vào các test case Domain, Transition, Security có cùng mã status (S5 ghi `SC-nn` ở cột Truy vết).

## 6. Câu hỏi đã chốt

Sinh viên chọn phương án AI đề xuất cho mọi câu hỏi. Chi tiết các phương án ở bản AI của từng bước.

| Câu hỏi | Sinh viên chọn | Lý do |
|---|---|---|
| CH-spec-01 Xác nhận mật khẩu ở API | b: Không kiểm ở API | Tên trường không có trong đặc tả API; test API theo body của đặc tả API, R-05 ngoài phạm vi API |
| CH-spec-02 Mã status lỗi | c: Một mã 4xx và không tạo tài khoản | Đặc tả không nêu mã lỗi; ép 400 hay 409 là tự đặt quy tắc |
| CH-spec-03 Độ dài tối đa | a: Không làm biên trên, thêm lớp chuỗi rất dài chỉ kiểm không 5xx | Trần 255 lấy từ FR khác, không có căn cứ cho FR-01 |
| CH-spec-04 `name` toàn khoảng trắng | a: Từ chối | Tên toàn khoảng trắng không phải là tên |
| CH-spec-05 Ký tự đặc biệt ngoài danh sách | a: Danh sách đóng | SRS liệt kê đủ 7 ký tự, không có chữ "ví dụ" |
| CH-spec-06 Email trùng khác hoa thường | a: Coi là trùng, từ chối | Tránh một người có hai tài khoản cho cùng hộp thư |
| CH-spec-07 Quy tắc định dạng email | a: Tập tối thiểu, chỉ test ca sai rõ ràng | Ca còn tranh cãi theo RFC khó kết luận khi fail |
| CH-spec-08 Trường thừa `role`, `isAdmin`, `id` | c: Bỏ qua hay từ chối đều được, tài khoản tạo ra không có quyền admin | SRS không chọn giữa hai cách; điều chắc chắn là không tự đăng ký thành admin |
| CH-spec-09 `name` chứa HTML | b: API nhận và lưu nguyên văn | SEC-04 đặt yêu cầu ở phía hiển thị |
| CH-spec-10 Giới hạn số lần đăng ký | a: Không test | Đặc tả không có ngưỡng để phán đúng sai |
| S2: Một máy hay nhiều máy trạng thái | Một máy cho tài khoản email E, token đưa vào sự kiện | Giữ đúng điều S1 ghi; phần lớn ô dùng chung test case với S1 |
| S2: Response đăng ký có được chứa token | Không kiểm | GĐ-07 cho phép trường thêm; kiểm điều này dễ ra bug không có căn cứ |
| CH-schema-01 Mức chặt của schema lỗi SC-02 | a: Chỉ kiểm không có `password` khi body là JSON object | Giữ GĐ-01; đặc tả không định nghĩa body lỗi |

Giả định: Giữ cả 14 giả định GĐ-01 đến GĐ-14 (GĐ-01 đến GĐ-10 ở S0, GĐ-11 đến GĐ-14 ở S3), không bỏ giả định nào.

## 7. Thay đổi so với bản AI

Lúc duyệt S0 đến S4: Không có thay đổi về nội dung; sinh viên giữ nguyên bản AI và chọn phương án AI đề xuất cho mọi câu hỏi (mục 6).

Bước extend: Sinh viên thêm test case AI bỏ sót (`03_extend.md`); ba test case phủ mục thiết kế mới, nên thêm ba mục dưới đây.

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|
| S1, EC-51 | Thêm lớp không hợp lệ "Email có khoảng trắng ở đầu và cuối", đại diện `" e04_<ts>@test.com "` | Thiếu | Giới hạn model: AI chọn một đại diện khoảng trắng ở giữa chuỗi cho EC-19, bỏ qua khoảng trắng đầu và cuối, là trường hợp backend có thể tự cắt (trim) nên xử lý khác (slide S04 trang 11: Tách lớp khi có lý do tin xử lý khác nhau) | SV phát hiện khi làm extend (FR01-E-04); R-02, CH-spec-07 phương án a |
| S1, EC-52 và GĐ-15 | Thêm lớp hợp lệ "Mật khẩu đủ 5 điều kiện, có dấu cách ở giữa", đại diện `"Pass word123!"`; thêm GĐ-15 (ký tự ngoài 4 nhóm của R-04 không bị cấm) | Thiếu | Giới hạn model: GĐ-09 tự thu hẹp dữ liệu test mật khẩu vào `A-Z`, `a-z`, `0-9` và 7 ký tự đặc biệt, nên không xét ký tự khác như dấu cách | SV phát hiện khi đọc kỹ R-04 (FR01-E-05); AI chỉ ra khi soạn extend rằng đại diện ban đầu `"Pass word123"` thiếu ký tự đặc biệt, SV đổi thành `"Pass word123!"` |
| S3, SX-12 | Thêm ô API3: Gửi kèm trường lưu trữ nội bộ `passwordHash`, `createdAt` khi đăng ký | Thiếu | Giới hạn model: AI chỉ thử 3 thuộc tính phổ biến `role`, `isAdmin`, `id` ở S3, bỏ qua trường lưu trữ nội bộ của bảng người dùng | SV phát hiện khi làm extend (FR01-E-03); OWASP API3 |

Ghi chú cho bước `audit`: Không có mục thiết kế nào bị loại hay đổi, nên mọi truy vết của `ai_raw/s5_testcases.md` vẫn trỏ đúng mục ở file này. Ba mục thêm ở bước extend chỉ được truy vết bởi test case trong `03_extend.md`.

## 8. Ảnh khảo sát

Ảnh khảo sát chỉ cho biết hệ thống đang làm gì, không dùng làm kết quả mong đợi.

| Ảnh | Endpoint | Request | Thấy gì | Khác đặc tả không |
|---|---|---|---|---|
| `survey/EP-01.png` | EP-01 `POST /api/register` | Body `{"name": "Survey User", "email": "survey_1428@test.com", "password": "Password123!"}` | `200 OK`, body `{"message": "User registered successfully", "id": 3}` | Không: Khớp mã và body mẫu ở `api_specification.md` mục 1.1 (R-08). `id` = 3 phù hợp với 2 tài khoản có sẵn, nhưng đặc tả không nói giá trị `id` nên không dùng làm kết quả mong đợi |
