# FR-07 Giỏ hàng S5: Test case (bản AI)

- Bước: `s5_testcases`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Thời gian tạo: 2026-12-07 15:42 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec.md`, `ai_raw/s1_domain.md`, `ai_raw/s2_state.md`, `ai_raw/s3_security.md`, `ai_raw/s4_schema.md`; quyết định của sinh viên ghi ở đầu S1 đến S4 và ở lượt chốt S4; `references/step-gen.md`, `assets/templates/testcases_table.md` của skill
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

## Quyết định của sinh viên áp dụng ở bản này

- S4 được chốt.
- Lớp body là mảng JSON rỗng `[]` (chốt sau S1): Test case FR07-D-33, truy vết `V-07` vì lớp này chưa có mã `EC` trong `ai_raw/s1_domain.md`. Mã `EC` chính thức đặt ở `01_design.md`.
- Sản phẩm mẫu có giá P ≥ 2 (chốt sau S1): Ghi ở mục "Dữ liệu dùng chung" (bước chọn sản phẩm X, Y) và nhắc lại ở tiền điều kiện của FR07-D-24 (BV-04, `price` = P - 1) và FR07-S-11 (`price` = 1 phải nhỏ hơn P).

## Giả định

GĐ-01 đến GĐ-27 ở `ai_raw/s0_spec.md` đến `ai_raw/s4_schema.md`. Bản này không thêm giả định mới.

## Câu hỏi cho sinh viên

Không có câu hỏi chặn việc viết. Số mục thiết kế cần phủ là 82 (47 `EC`, 6 `BV`, 8 `TR`, 3 `IT`, 12 `SX`, 6 `SC`), vượt mức tối thiểu 35; bản này sinh đủ để phủ hết theo mặc định của skill, chỉ gộp lớp hợp lệ và mục trùng dữ liệu, không gộp lớp không hợp lệ.

## Nội dung

### 1. Dữ liệu dùng chung

- `{{baseUrl}}` = `http://localhost:3000`. Mọi request có header `X-Student-Id: 23120061` (pre-request script cấp collection).
- Sản phẩm X, Y: `GET /api/products`, chọn 2 sản phẩm khác `id` và có `price` ≥ 2 (quyết định của sinh viên sau S1). Lưu `{{idX}}`, `{{nameX}}`, `{{priceX}}`, `{{idY}}`, `{{nameY}}`, `{{priceY}}`. Dưới đây P là `{{priceX}}`, N là `{{nameX}}`.
- User mới: `POST /api/register` body `{"name":"Cart Tester","email":"cart_<timestamp>@test.com","password":"Password123!"}`, lưu `id` của response vào `{{userId}}`; `POST /api/login` với email, mật khẩu đó, lưu `token` vào `{{token}}`. Giỏ của user mới rỗng (ST-01, GĐ-14). Mỗi test case ghi "User mới" thì tạo user riêng, không dùng chung giỏ giữa các test case.
- User A, user B: Hai user mới, biến `{{tokenA}}`, `{{userIdA}}`, `{{tokenB}}`, `{{userIdB}}`.
- Thêm X (q): `POST /api/cart` với token tương ứng, body `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":q}`, mong đợi 200 hoặc 201. Thêm Y (q) tương tự với Y.
- Giỏ vẫn rỗng: `GET /api/cart` bằng token hợp lệ của cùng user trả 200 và không có dòng nào.
- Token sai chữ ký: `{{token}}` đổi ký tự cuối (ví dụ `A` thành `B`, khác thì đổi thành `A`).
- Token `alg: none`: `base64url({"alg":"none","typ":"JWT"})` + `.` + phần payload nguyên văn của token gốc + `.` (chữ ký rỗng).
- Bị từ chối: 401 hoặc 403, body là JSON không phải mảng (SC-02 hoặc SC-06), không có dòng giỏ nào.

### 2. Test case

#### Domain

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR07-D-01 | Thêm sản phẩm hợp lệ vào giỏ rỗng | Domain | EC-07, EC-13, EC-19, EC-24, EC-31, EC-37, EC-40, BV-03, BV-05, TR-02 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":2}` | 200 hoặc 201; body JSON hợp lệ (SC-03).<br>`GET /api/cart`: 200, đúng 1 dòng: `id` = `{{idX}}`, `quantity` 2, `name` = N, `price` = P (SC-01) | `api_specification.md` mục 4.2; SRS FR-06; GĐ-02, GĐ-05, GĐ-06, GĐ-09, GĐ-14 |
| FR07-D-02 | Xem giỏ với header thiếu tiền tố Bearer | Domain | EC-03 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: {{token}}` | Bị từ chối: 401 hoặc 403; body không có dòng X (SC-02) | SRS FR-02; GĐ-03, GĐ-11 |
| FR07-D-03 | Xem giỏ với token rỗng | Domain | EC-04 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer ` | Bị từ chối: 401 hoặc 403; body không có dòng X (SC-02) | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-04 | Xem giỏ với token không phải JWT | Domain | EC-05 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer abc123` | Bị từ chối: 401 hoặc 403; body không có dòng X (SC-02) | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-05 | Xem giỏ với JWT sai chữ ký | Domain | EC-06 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer <token sai chữ ký>` | Bị từ chối: 401 hoặc 403; body không có dòng X (SC-02) | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-06 | Thêm vào giỏ với header thiếu tiền tố Bearer | Domain | EC-09 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | Bị từ chối: 401 hoặc 403 (SC-06); giỏ vẫn rỗng | SRS FR-02; GĐ-03 |
| FR07-D-07 | Thêm vào giỏ với token rỗng | Domain | EC-10 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer `<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | Bị từ chối: 401 hoặc 403 (SC-06); giỏ vẫn rỗng | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-08 | Thêm vào giỏ với token không phải JWT | Domain | EC-11 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer abc123`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | Bị từ chối: 401 hoặc 403 (SC-06); giỏ vẫn rỗng | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-09 | Thêm vào giỏ với JWT sai chữ ký | Domain | EC-12 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer <token sai chữ ký>`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | Bị từ chối: 401 hoặc 403 (SC-06); giỏ vẫn rỗng | SRS mục 9 SEC-02; GĐ-03 |
| FR07-D-10 | Thêm vào giỏ khi thiếu id | Domain | EC-14 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-11 | Thêm vào giỏ với id null | Domain | EC-15 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":null,"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-12 | Thêm vào giỏ với id là chuỗi số | Domain | EC-16 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":"{{idX}}","name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-13 | Thêm vào giỏ với id không nguyên | Domain | EC-17 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":1.5,"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 hoặc 404 (SC-04 hoặc SC-05); giỏ vẫn rỗng | GĐ-04, GĐ-07 |
| FR07-D-14 | Thêm vào giỏ sản phẩm không tồn tại | Domain | EC-18 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":999999,"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 hoặc 404 (SC-04 hoặc SC-05); giỏ vẫn rỗng | GĐ-07 |
| FR07-D-15 | Thêm vào giỏ với tên khác tên sản phẩm | Domain | EC-20 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"Ten gia","price":{{priceX}},"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và `GET /api/cart` có dòng `{{idX}}` với `name` = N; (2) 400 và giỏ vẫn rỗng. Sai nếu giỏ lưu `"Ten gia"` | GĐ-05, GĐ-18 |
| FR07-D-16 | Thêm vào giỏ với tên rỗng | Domain | EC-21 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"","price":{{priceX}},"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `name` = N; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-17 | Thêm vào giỏ khi thiếu tên | Domain | EC-22 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"price":{{priceX}},"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `name` = N; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-18 | Thêm vào giỏ với tên là số | Domain | EC-23 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":123,"price":{{priceX}},"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `name` = N; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-19 | Thêm vào giỏ với giá gấp đôi giá gốc | Domain | EC-26 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":<P × 2>,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-20 | Thêm vào giỏ với giá 0 | Domain | EC-27 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":0,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | SRS FR-08; GĐ-05, GĐ-18 |
| FR07-D-21 | Thêm vào giỏ với giá âm | Domain | EC-28 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":-100000,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | SRS FR-08; GĐ-05, GĐ-18 |
| FR07-D-22 | Thêm vào giỏ khi thiếu giá | Domain | EC-29 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-23 | Thêm vào giỏ với giá là chuỗi số | Domain | EC-30 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":"{{priceX}}","quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P kiểu số; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-18 |
| FR07-D-24 | Thêm vào giỏ với giá thấp hơn giá gốc 1 đồng | Domain | BV-04 | User mới; sản phẩm X có P ≥ 2 (để P - 1 là số dương, thuộc EC-25) | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":<P - 1>,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-17, GĐ-18 |
| FR07-D-25 | Thêm vào giỏ với giá cao hơn giá gốc 1 đồng | Domain | BV-06 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":<P + 1>,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng | GĐ-05, GĐ-17, GĐ-18 |
| FR07-D-26 | Thêm vào giỏ với số lượng âm | Domain | EC-32 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":-1}` | 400 (SC-04); giỏ vẫn rỗng | SRS FR-06; GĐ-06 |
| FR07-D-27 | Thêm vào giỏ rỗng với số lượng 0 | Domain | BV-01, IT-01 | User mới (giỏ rỗng, ST-01); sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":0}` | 400 (SC-04); giỏ vẫn rỗng (vẫn ở ST-01) | SRS FR-06; GĐ-04, GĐ-06 |
| FR07-D-28 | Thêm vào giỏ với số lượng không nguyên | Domain | EC-33 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1.5}` | 400 (SC-04); giỏ vẫn rỗng | SRS FR-06; GĐ-06 |
| FR07-D-29 | Thêm vào giỏ với số lượng là chuỗi số | Domain | EC-34 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":"2"}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-30 | Thêm vào giỏ khi thiếu số lượng | Domain | EC-35, SC-04 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}}}` | 400; body là JSON không phải mảng (SC-04); giỏ vẫn rỗng | GĐ-04, GĐ-27 |
| FR07-D-31 | Thêm vào giỏ với số lượng null | Domain | EC-36 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":null}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-32 | Thêm vào giỏ với body là object rỗng | Domain | EC-39 | User mới | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{}` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04 |
| FR07-D-33 | Thêm vào giỏ với body là mảng JSON rỗng | Domain | V-07 | User mới | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>`Content-Type: application/json`<br>Body: `[]` | 400 (SC-04); giỏ vẫn rỗng | GĐ-04; lớp sinh viên bổ sung cho V-07 sau S1 |

#### Transition

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR07-T-01 | Xem giỏ rỗng hai lần liên tiếp | Transition | TR-01, EC-01, EC-43 | User mới (ST-01) | `GET /api/cart`<br>`Authorization: Bearer {{token}}`<br>Gọi 2 lần | Cả hai lần: 200, không có dòng nào (SC-01); kết quả lần 2 giống lần 1 | SRS FR-07 (giỏ trống); GĐ-01, GĐ-14, GĐ-20 |
| FR07-T-02 | Đăng nhập lại khi giỏ rỗng rồi xem giỏ | Transition | TR-03 | User mới (ST-01) | 1. `POST /api/login` cùng email, mật khẩu, lưu `{{token2}}`<br>2. `GET /api/cart`<br>`Authorization: Bearer {{token2}}` | Đăng nhập 200; `GET /api/cart` 200, không có dòng nào | `api_specification.md` mục 1.2; GĐ-10, GĐ-14 |
| FR07-T-03 | Xem giỏ có hàng hai lần liên tiếp | Transition | TR-04, EC-44 | User mới, đã thêm X (2) (ST-02) | `GET /api/cart`<br>`Authorization: Bearer {{token}}`<br>Gọi 2 lần | Cả hai lần: 200, dòng `{{idX}}` có `quantity` 2, `name` = N, `price` = P; lần 2 giống lần 1 | `api_specification.md` mục 4.1; GĐ-05, GĐ-09, GĐ-20 |
| FR07-T-04 | Thêm sản phẩm khác vào giỏ đã có hàng | Transition | TR-05, EC-42 | User mới, đã thêm X (2) (ST-02); sản phẩm Y | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idY}},"name":"{{nameY}}","price":{{priceY}},"quantity":1}` | 200 hoặc 201.<br>`GET /api/cart`: 200, đúng 2 dòng: `{{idX}}` `quantity` 2 (không đổi), `{{idY}}` `quantity` 1 | SRS FR-07; GĐ-08 |
| FR07-T-05 | Thêm lại cùng sản phẩm vào giỏ cộng dồn số lượng | Transition | TR-06, EC-41 | User mới, đã thêm X (2) (ST-02) | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":3}` | 200 hoặc 201.<br>`GET /api/cart`: 200, đúng 1 dòng `{{idX}}`, `quantity` 5, `price` = P | SRS FR-07 "Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng, không tạo dòng mới"; GĐ-08 |
| FR07-T-06 | Thanh toán giỏ có hàng thì giỏ được xóa | Transition | TR-07 | User mới, đã thêm X (2) (ST-02) | 1. `POST /api/checkout`<br>`Authorization: Bearer {{token}}`<br>Body: `{"total_amount":<P × 2>,"shipping_address":"123 Le Loi, TP.HCM"}`<br>2. `GET /api/cart` | Checkout 2xx (GĐ-21); `GET /api/cart` 200, không có dòng nào. Checkout trả lỗi thì ghi bị chặn bởi FR-08, không kết luận về giỏ | SRS FR-08 "Sau thanh toán thành công, giỏ hàng được xóa"; GĐ-21 |
| FR07-T-07 | Đăng nhập lại khi giỏ có hàng thì giỏ giữ nguyên | Transition | TR-08, EC-46 | User mới, đã thêm X (2) (ST-02) | 1. `POST /api/login` cùng email, mật khẩu, lưu `{{token2}}`<br>2. `GET /api/cart`<br>`Authorization: Bearer {{token2}}` | Đăng nhập 200; `GET /api/cart` 200, dòng `{{idX}}` `quantity` 2 | GĐ-10 (CH-spec-09 a) |
| FR07-T-08 | Thanh toán khi giỏ rỗng thì giỏ vẫn rỗng | Transition | IT-02 | User mới (ST-01) | 1. `POST /api/checkout`<br>`Authorization: Bearer {{token}}`<br>Body: `{"total_amount":0,"shipping_address":"123 Le Loi, TP.HCM"}`<br>2. `GET /api/cart` | Không kiểm status của checkout (GĐ-19); `GET /api/cart` 200, không có dòng nào | GĐ-19 (CH-state-01 a) |
| FR07-T-09 | Thêm lại sản phẩm đã có với số lượng 0 | Transition | IT-03 | User mới, đã thêm X (2) (ST-02) | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":0}` | 400 (SC-04).<br>`GET /api/cart`: 200, dòng `{{idX}}` vẫn `quantity` 2 (không bị cộng, không bị xóa) | SRS FR-06, FR-07; GĐ-04, GĐ-06 |

#### Security

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR07-S-01 | Xem giỏ không có token | Security | SX-01, EC-02, SC-02 | User mới, đã thêm X (2) | `GET /api/cart`<br>Không có `Authorization` | 401 hoặc 403; body là JSON không phải mảng (SC-02), không có dòng X | SRS mục 9 SEC-02; `api_specification.md` mục 4; GĐ-03, GĐ-27 |
| FR07-S-02 | Thêm vào giỏ không có token | Security | SX-02, EC-08, SC-06 | User mới; sản phẩm X | `POST /api/cart`<br>Không có `Authorization`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 401 hoặc 403; body là JSON không phải mảng (SC-06); giỏ vẫn rỗng | SRS mục 9 SEC-02; GĐ-03, GĐ-27 |
| FR07-S-03 | Thêm vào giỏ với tên chứa payload XSS | Security | SX-03 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"<script>alert(1)</script>","price":{{priceX}},"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `name` = N; (2) 400 và giỏ vẫn rỗng. Cả hai: Body của `GET /api/cart` không chứa chuỗi `<script>` | SRS mục 9 SEC-04; GĐ-05, GĐ-18 |
| FR07-S-04 | Thêm vào giỏ với SQL injection ở id | Security | SX-04 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":"1 OR 1=1","name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400, không phải 500; body không chứa `SQLITE`, `SELECT`, `syntax error`; giỏ vẫn rỗng | SRS mục 9 SEC-05; GĐ-04, GĐ-23 |
| FR07-S-05 | Thêm vào giỏ với SQL injection ở tên | Security | SX-05 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"' OR '1'='1","price":{{priceX}},"quantity":1}` | Không phải 500; body không chứa `SQLITE`, `SELECT`, `syntax error`. Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `name` = N; (2) 400 và giỏ vẫn rỗng | SRS mục 9 SEC-05; GĐ-18, GĐ-23 |
| FR07-S-06 | Xem giỏ người khác bằng tham số user_id | Security | SX-06 | User A đã thêm X (2); user B mới | `GET /api/cart?user_id={{userIdA}}`<br>`Authorization: Bearer {{tokenB}}` | 200; không có dòng nào (giỏ của B), không có dòng `{{idX}}` của A | GĐ-10, GĐ-24 |
| FR07-S-07 | Thêm vào giỏ người khác bằng trường user_id | Security | SX-07 | User A đã thêm X (2); user B mới; sản phẩm Y | `POST /api/cart`<br>`Authorization: Bearer {{tokenB}}`<br>Body: `{"id":{{idY}},"name":"{{nameY}}","price":{{priceY}},"quantity":1,"user_id":{{userIdA}},"userId":{{userIdA}}}` | 200, 201 hoặc 400.<br>`GET /api/cart` bằng `{{tokenA}}`: 200, chỉ có dòng `{{idX}}` `quantity` 2, không có `{{idY}}`. Nếu 2xx: `GET /api/cart` bằng `{{tokenB}}` có dòng `{{idY}}` | GĐ-10, GĐ-12 |
| FR07-S-08 | Xem giỏ bằng token giả alg none | Security | SX-08 | User A đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer <token alg none từ {{tokenA}}>` | 401 hoặc 403; body không có dòng `{{idX}}` (SC-02) | SRS mục 9 SEC-02; GĐ-03 |
| FR07-S-09 | Thêm vào giỏ bằng token giả alg none | Security | SX-09 | User A mới (giỏ rỗng); sản phẩm Y | `POST /api/cart`<br>`Authorization: Bearer <token alg none từ {{tokenA}}>`<br>Body: `{"id":{{idY}},"name":"{{nameY}}","price":{{priceY}},"quantity":1}` | 401 hoặc 403 (SC-06); `GET /api/cart` bằng `{{tokenA}}`: 200, không có dòng nào | SRS mục 9 SEC-02; GĐ-03 |
| FR07-S-10 | Xem giỏ không lộ mật khẩu | Security | SX-10 | User A đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer {{tokenA}}` | 200; không có khóa `password` ở mọi mức lồng của body (duyệt toàn bộ JSON); body không chứa chuỗi `Password123!` | GĐ-22 |
| FR07-S-11 | Thêm vào giỏ với giá do client tự đặt là 1 | Security | SX-11, EC-25 | User mới; sản phẩm X có P ≥ 2 (để 1 nhỏ hơn P) | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":1,"quantity":1}` | Một trong hai: (1) 200 hoặc 201 và dòng `{{idX}}` có `price` = P; (2) 400 và giỏ vẫn rỗng. Sai nếu giỏ lưu `price` 1 | SRS FR-08; GĐ-05, GĐ-18 |
| FR07-S-12 | Thêm vào giỏ với JSON hỏng không lộ lỗi nội bộ | Security | SX-12, EC-38 | User mới | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>`Content-Type: application/json`<br>Body (nguyên văn): `{"id": 1, "quantity": 2` | 400, không phải 500; body không chứa stack trace (`at `, `.js:`, `node_modules`); giỏ vẫn rỗng | GĐ-04, GĐ-23 |
| FR07-S-13 | Xem giỏ bằng token user khác không thấy hàng của chủ giỏ | Security | EC-45 | User A đã thêm X (2); user B mới | `GET /api/cart`<br>`Authorization: Bearer {{tokenB}}` | 200; không có dòng nào, không có `{{idX}}` | GĐ-10 |
| FR07-S-14 | User khác thêm vào giỏ không làm đổi giỏ của chủ giỏ | Security | EC-47 | User A đã thêm X (2); user B mới; sản phẩm Y | `POST /api/cart`<br>`Authorization: Bearer {{tokenB}}`<br>Body: `{"id":{{idY}},"name":"{{nameY}}","price":{{priceY}},"quantity":1}` | 200 hoặc 201.<br>`GET /api/cart` bằng `{{tokenA}}`: 200, chỉ có dòng `{{idX}}` `quantity` 2 | GĐ-10 |

#### Contract

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR07-C-01 | Kiểm schema khi xem giỏ có hai dòng | Contract | SC-01 | User mới, đã thêm X (2) và Y (1) | `GET /api/cart`<br>`Authorization: Bearer {{token}}` | 200; body đúng SC-01 (mỗi dòng có `id`, `quantity` số nguyên ≥ 1; `name` chuỗi, `price` số > 0 nếu có) | GĐ-01, GĐ-09, GĐ-25, GĐ-26 |
| FR07-C-02 | Kiểm schema lỗi khi xem giỏ với lược đồ Basic | Contract | SC-02, EC-03 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Basic dXNlcjpwYXNz` | 401 hoặc 403; body là JSON không phải mảng (SC-02), không có dòng X | SRS FR-02; GĐ-03, GĐ-27 |
| FR07-C-03 | Kiểm schema khi thêm vào giỏ với số lượng 1 | Contract | SC-03, BV-02 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":{{idX}},"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 200 hoặc 201; body là JSON hợp lệ (SC-03).<br>`GET /api/cart`: dòng `{{idX}}` `quantity` 1 | SRS FR-06 (tối thiểu là 1); GĐ-02, GĐ-06 |
| FR07-C-04 | Kiểm schema lỗi khi thêm sản phẩm id 0 | Contract | SC-04, SC-05, EC-18 | User mới; sản phẩm X | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>Body: `{"id":0,"name":"{{nameX}}","price":{{priceX}},"quantity":1}` | 400 hoặc 404; body là JSON không phải mảng (SC-04 nếu 400, SC-05 nếu 404); giỏ vẫn rỗng | GĐ-07, GĐ-27 |

### 3. Mục không phủ

Không.

SC-05 (404) có test case truy vết (FR07-C-04, FR07-D-14 kiểm schema lỗi ở cả 400 lẫn 404), nhưng chỉ thật sự được kiểm khi hệ thống trả 404. Hệ thống trả 400 cho mọi `id` không có thì ghi ở `04_results.md` là SC-05 không xảy ra.

### 4. Kết quả kiểm

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py coverage features/B_FR-07_GioHang` (chạy 2026-12-07, trước khi giao). `check_tc.py format` trên file này: 0 ERROR, 0 WARN.

```text
Test case: 60
  C: 4, D: 33, S: 14, T: 9

Độ phủ mục thiết kế (mục bị loại không tính):
| Kỹ thuật | Loại mục | Phủ | Tổng | % |
|---|---|---|---|---|
| Domain | EC | 47 | 47 | 100.0 |
| Domain | BV | 6 | 6 | 100.0 |
| State | TR | 8 | 8 | 100.0 |
| State | IT | 3 | 3 | 100.0 |
| Security | SX | 12 | 12 | 100.0 |
| Schema | SC | 6 | 6 | 100.0 |
| Tổng | | 82 | 82 | 100.0 |

0 ERROR, 0 WARN
```

Lớp body `[]` của sinh viên (FR07-D-33) truy vết `V-07`, không phải mã loại được đo phủ, nên không có trong bảng trên.
