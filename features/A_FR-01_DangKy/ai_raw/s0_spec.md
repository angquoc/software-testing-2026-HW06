# FR-01 Đăng ký tài khoản S0: Trích đặc tả (bản AI)

- Bước: `s0_spec`
- Feature: FR-01, endpoint `POST /api/register`
- Thời gian tạo: 2026-12-07 13:48 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: `eshop-sut/api_specification.md` (cả file, chủ yếu mục 1.1, 1.2, 2, 6.1); `eshop-sut/README.md` (SRS: Mục 1, mục 2 FR-01, FR-02, FR-04, mục 6 FR-12, FR-19, mục 9 SEC-01 đến SEC-07); README repo nhóm mục 8 (danh sách endpoint của FR-01); `WORKFLOW.md`
- Bài học đã có lúc sinh (G6): Không
- Đã sửa trước khi giao: Đọc lại thấy câu trích có sẵn dấu `` ` `` bị lồng trong dấu `` ` `` (hiển thị sai), đổi sang hai dấu ở R-02, R-03, R-04, R-08, R-09, R-10, R-12, R-14, R-17, R-18, R-20 và câu trích của EP-02, FR-22; R-10 thiếu `**` đầu câu so với bản gốc, đã thêm. So khớp từng câu trích với file gốc bằng script: Khớp hết, trừ R-07 (khối JSON gộp một dòng, đã ghi rõ). `check_tc.py format`: 0 ERROR, 0 WARN

Ghi chú cách trích: Câu trích nguyên văn đặt trong dấu `` ` `` (hai dấu khi câu gốc có sẵn dấu `` ` ``) để giữ đúng bản gốc, kể cả ký hiệu Markdown (`**`) và dấu gạch dài của bản gốc. Số dòng là số dòng trong file tại commit EShop `85af3ba`.

## Giả định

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

## Câu hỏi cho sinh viên

Các câu dưới đây cần trả lời trước khi làm S1, vì chúng quyết định lớp tương đương và kết quả mong đợi.

- CH-spec-01: SRS (R-05) bắt buộc có trường Xác nhận mật khẩu và hệ thống từ chối khi hai trường không khớp, nhưng body ở đặc tả API mục 1.1 (R-07) chỉ có `name`, `email`, `password`, không có tên trường xác nhận. API có phải kiểm Xác nhận mật khẩu không? Phương án: a. Có: S1 thêm biến xác nhận mật khẩu với tên giả định (ví dụ `confirmPassword`), test "không khớp" mong đợi bị từ chối; b. Không: Xác nhận mật khẩu là yêu cầu của form giao diện (FR-22 cũng là quy tắc form), test API theo body của đặc tả API, ghi R-05 là ngoài phạm vi API trong báo cáo; c. Làm cả hai: Theo b cho thiết kế chính, thêm 1 test case gửi `confirmPassword` không khớp để ghi nhận hệ thống xử lý ra sao, kết quả mong đợi dựa trên giả định. Đề xuất: b, vì tên trường không có trong đặc tả nên mọi test theo a dựa trên tên tự đặt; nếu hệ thống bỏ qua trường lạ thì test fail nhưng không chứng minh được hệ thống sai đặc tả. Phương án c chỉ nên chọn nếu sinh viên muốn có bằng chứng cho báo cáo
- CH-spec-02: Đặc tả không định nghĩa mã status lỗi nào cho EP-01 (chỉ có 200). Kết quả mong đợi của lớp không hợp lệ ghi mã nào? Phương án: a. 400 cho mọi lỗi đầu vào, kể cả email trùng; b. 400 cho lỗi định dạng và thiếu trường, 409 cho email trùng; c. Một mã thuộc 4xx (không phải 2xx, không phải 5xx) cộng tác dụng phụ "không tạo tài khoản" (GĐ-01), ghi lại mã thật ở kết quả chạy. Đề xuất: c, vì a và b là thông lệ chứ không phải đặc tả: Hệ thống trả 400 cho email trùng thì theo b test fail nhưng không phải bug. Kiểm "4xx và không tạo tài khoản" vẫn phán đúng sai được và không tự đặt quy tắc
- CH-spec-03: Đặc tả không nêu độ dài tối đa của `name`, `email`, `password`, nên không có biên trên. Phương án: a. Không làm biên trên; thêm một lớp "chuỗi rất dài" (ví dụ 10.000 ký tự) với kết quả mong đợi chỉ là không trả 5xx (GĐ-03); b. Giả định trần 255 ký tự (giống tên sản phẩm ở FR-15) và làm đủ 3 giá trị biên trên. Đề xuất: a, vì trần 255 lấy từ FR khác, không có căn cứ cho FR-01
- CH-spec-04: `name` chỉ gồm khoảng trắng (ví dụ `"   "`) có được coi là đã cung cấp Họ Tên không? Phương án: a. Không, phải bị từ chối; b. Có, được nhận; c. Không test. Đề xuất: a, vì Họ Tên toàn khoảng trắng không phải là tên; nhưng đây là giả định, test case phải ghi rõ
- CH-spec-05: Danh sách ký tự đặc biệt ở R-04 (`@`, `$`, `!`, `%`, `*`, `?`, `&`) là danh sách đóng hay chỉ là ví dụ? Mật khẩu chỉ có ký tự đặc biệt ngoài danh sách (ví dụ `Password1#`) thì sao? Phương án: a. Danh sách đóng: `Password1#` bị từ chối; b. Chỉ là ví dụ: `Password1#` được nhận; c. Không test ký tự ngoài danh sách. Đề xuất: a, vì câu SRS liệt kê đủ 7 ký tự trong ngoặc ngay sau "1 ký tự đặc biệt", không có "ví dụ" hay "như"
- CH-spec-06: Kiểm email trùng có phân biệt hoa thường không? `TEST@eshop.com` có trùng với `test@eshop.com` (tài khoản mặc định, R-09) không? Phương án: a. Không phân biệt: `TEST@eshop.com` bị từ chối vì trùng; b. Phân biệt: Được nhận; c. Không test. Đề xuất: a, vì hai email chỉ khác hoa thường thường cùng một hộp thư, chấp nhận cả hai là cho một người có hai tài khoản; nhưng SRS không nói, test case phải ghi là giả định
- CH-spec-07: SRS chỉ cho ví dụ định dạng email (`user@domain.com`), không định nghĩa đầy đủ. Lấy tập quy tắc nào? Phương án: a. Tập tối thiểu: Có đúng một `@`, phần trước và sau `@` không rỗng, phần sau có dấu chấm, không có khoảng trắng; lớp không hợp lệ chỉ gồm ca vi phạm rõ (thiếu `@`, hai `@`, thiếu phần trước, thiếu phần sau, thiếu dấu chấm ở phần sau, có khoảng trắng); không test ca còn tranh cãi (dấu `+`, tên miền con, IP); b. Theo RFC 5322 đầy đủ. Đề xuất: a, vì b có nhiều ca mà chính RFC cho là hợp lệ nhưng hệ thống thông thường từ chối, test fail sẽ khó kết luận
- CH-spec-08: Đặc tả không nói EP-01 xử lý trường ngoài 3 trường của body (ví dụ `role`, `id`, `isAdmin`). Kết quả mong đợi khi gửi `"role": "admin"`? Phương án: a. Hệ thống bỏ qua trường thừa: 200, tài khoản tạo ra có role user; b. Hệ thống từ chối cả request: 4xx; c. Chấp nhận a hoặc b, chỉ bắt buộc: Nếu tài khoản được tạo thì nó không có quyền admin (GĐ-06). Đề xuất: c, vì SRS không chọn giữa a và b, còn điều chắc chắn là không được tự đăng ký thành admin (FR-12, tinh thần của SEC-06)
- CH-spec-09: `name` chứa HTML hoặc script (ví dụ `<script>alert(1)</script>`) thì API phải làm gì? Phương án: a. Từ chối; b. Được nhận và lưu nguyên văn; SEC-04 yêu cầu escape khi hiển thị trên giao diện, không yêu cầu API từ chối, nên test API chỉ kiểm không 5xx và giá trị đọc lại (EP-04) là chuỗi văn bản giữ nguyên; c. Không test ở FR-01. Đề xuất: b, vì SEC-04 đặt yêu cầu ở phía hiển thị
- CH-spec-10: Đặc tả không nêu giới hạn số lần đăng ký trong một khoảng thời gian (OWASP API4, tiêu thụ tài nguyên không giới hạn). Có test không? Phương án: a. Không test, ghi ô "không áp dụng" ở S3 với lý do không có ngưỡng trong đặc tả; b. Gửi nhiều request liên tiếp (ví dụ 50) và mong đợi bị chặn (429). Đề xuất: a, vì b không có ngưỡng nào để phán đúng sai

## Nội dung

### 1. Endpoint

Base URL theo đặc tả API dòng 5: `http://localhost:3000`.

EP-01 là endpoint của FR-01 (đối tượng test). EP-02 đến EP-04 thuộc FR khác, chỉ dùng để chuẩn bị dữ liệu hoặc kiểm tác dụng phụ (README repo nhóm mục 8.1 cho phép); không thiết kế test case nhắm vào chúng.

| Mã | Method | Path | Xác thực | Mô tả ngắn | Nguồn |
|---|---|---|---|---|---|
| EP-01 | POST | `/api/register` | Không ghi trong đặc tả (GĐ-02) | Đăng ký tài khoản mới | `api_specification.md` mục 1.1 (dòng 11 đến 21); README repo nhóm mục 8.1 |
| EP-02 | POST | `/api/login` | Không ghi trong đặc tả | Hỗ trợ: Kiểm tài khoản vừa tạo đăng nhập được (hoặc không, với request bị từ chối) | `api_specification.md` mục 1.2 (dòng 23 đến 32) |
| EP-03 | GET | `/api/admin/users` | `Authorization: Bearer <token admin>` | Hỗ trợ: Kiểm tài khoản đã lưu, role, không lộ mật khẩu | `api_specification.md` mục 6 (dòng 173), 6.1 (dòng 176); SRS FR-19 |
| EP-04 | GET | `/api/users/me` | `Authorization: Bearer <token>` | Hỗ trợ: Đọc lại hồ sơ của tài khoản vừa tạo (tên đã lưu) | `api_specification.md` mục 2 (dòng 59), 2.1 (dòng 62) |

### 2. Tham số

#### EP-01 `POST /api/register`

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `name` | body | Không nêu; ví dụ là chuỗi `"Nguyen Van A"` (GĐ-05) | Có | Không nêu (ngoài việc phải cung cấp) | SRS FR-01 dòng 32; `api_specification.md` mục 1.1 dòng 16 |
| `email` | body | Không nêu; ví dụ là chuỗi `"test@domain.com"` (GĐ-05) | Có | Định dạng hợp lệ (`user@domain.com`); duy nhất trong hệ thống | SRS FR-01 dòng 32, 33; `api_specification.md` mục 1.1 dòng 17 |
| `password` | body | Không nêu; ví dụ là chuỗi `"Password123!"` (GĐ-05) | Có | Tối thiểu 8 ký tự; ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số, 1 ký tự đặc biệt trong `@`, `$`, `!`, `%`, `*`, `?`, `&` | SRS FR-01 dòng 32, 34; `api_specification.md` mục 1.1 dòng 18 |
| Xác nhận mật khẩu (tên trường không có trong đặc tả API) | Không nêu | Không nêu | Có theo SRS; không có trong body của đặc tả API | Phải khớp `password` | SRS FR-01 dòng 35; xem CH-spec-01 |
| `Content-Type` | header | Không nêu; đặc tả ghi "Body (JSON)" | Không nêu (GĐ-08) | Không nêu | `api_specification.md` mục 1.1 dòng 13 |
| `Authorization` | header | Không nêu | Không (GĐ-02) | Không nêu | `api_specification.md` mục 1.1 (không có dòng header) |

#### EP-02 `POST /api/login` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `email` | body | Không nêu; ví dụ là chuỗi | Không nêu | Không nêu | `api_specification.md` mục 1.2 dòng 27 |
| `password` | body | Không nêu; ví dụ là chuỗi | Không nêu | Không nêu | `api_specification.md` mục 1.2 dòng 28 |

#### EP-03 `GET /api/admin/users` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | `Bearer <token>` | Có | Tài khoản phải có quyền Admin | `api_specification.md` mục 6 dòng 173 |

#### EP-04 `GET /api/users/me` (hỗ trợ)

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | `Bearer <token>` | Có | Không nêu | `api_specification.md` mục 2 dòng 59 |

### 3. Response đã định nghĩa

#### EP-01

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| 200 | Đăng ký thành công | `{"message": "User registered successfully", "id": 1}` | `api_specification.md` mục 1.1 dòng 21 |

Đặc tả không định nghĩa response nào khác cho EP-01: Không có mã lỗi, không có body lỗi (xem CH-spec-02, GĐ-01).

#### EP-02 đến EP-04

| Endpoint | Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|---|
| EP-02 | 200 | Đăng nhập thành công | Không có body mẫu. Câu mô tả: ``Trả về chuỗi JWT `token` và thông tin `user`.`` | `api_specification.md` mục 1.2 dòng 32 |
| EP-03 | Không nêu | Không nêu | Không nêu. SRS FR-19 yêu cầu danh sách không lộ mật khẩu (R-13) | SRS FR-19 dòng 226 |
| EP-04 | Không nêu | Không nêu | Không nêu | `api_specification.md` mục 2.1 |

### 4. Quy tắc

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

### 5. Đặc tả không nói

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

### 6. Hướng dẫn khảo sát cho sinh viên

Ảnh khảo sát chỉ cho biết hệ thống đang làm gì; không dùng làm kết quả mong đợi. Từ bước `postman` mới dùng ảnh để lấy tên trường thật khi viết script. Hành vi khác đặc tả hoặc chỗ đặc tả không nói thấy trong ảnh thì ghi ở `01_design.md` khi review (loại `Mơ hồ` hoặc `Thiếu`), không sửa file này.

Trước khi gọi: Bật backend (`cd eshop-sut/backend && node server.js`), kiểm địa chỉ là `http://localhost:3000`.

| Ảnh | Bắt buộc | Request | Ghi chú |
|---|---|---|---|
| `survey/EP-01.png` | Có | `POST http://localhost:3000/api/register`<br>Header: `Content-Type: application/json`, `X-Student-Id: 23120061`<br>Body: `{"name": "Survey User", "email": "survey_<giờ phút>@test.com", "password": "Password123!"}` | Chụp cả status, body response và header response. Email có giờ phút để không trùng nếu gọi lại |
| `survey/EP-02.png` | Không | `POST http://localhost:3000/api/login`<br>Header: `Content-Type: application/json`, `X-Student-Id: 23120061`<br>Body: Email và mật khẩu vừa đăng ký ở `EP-01.png` | Giúp bước `postman` biết tên trường trong `user` (ví dụ có trường role hay không) |
