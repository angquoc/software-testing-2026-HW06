# FR-07 Giỏ hàng S1: Phân hoạch miền và giá trị biên (bản AI)

- Bước: `s1_domain`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Thời gian tạo: 2026-12-07 14:51 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec.md`; câu trả lời của sinh viên cho CH-spec-01 đến CH-spec-09 (chép ở mục "Quyết định của sinh viên ở S0" bên dưới); `references/step-domain.md` của skill (biên 3 giá trị theo slide S04, quyết định G3)
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

## Quyết định của sinh viên ở S0

Sinh viên trả lời các câu hỏi của `ai_raw/s0_spec.md` ngày 07/12/2026. File S0 không sửa; bản này và các bước sau dùng nội dung dưới đây.

- CH-spec-01 đến CH-spec-08: Chọn phương án a. Tức là GĐ-01, GĐ-02, GĐ-03, GĐ-04, GĐ-05, GĐ-06, GĐ-07, GĐ-08, GĐ-09 giữ như S0, trừ hai điểm sửa dưới đây.
- CH-spec-09: Chọn phương án a. GĐ-10 áp dụng đủ hai phần: User khác không thấy, không sửa được giỏ; cùng user đăng nhập lại (token mới) vẫn thấy giỏ cũ.
- GĐ-05 bổ sung: Cả `price` lẫn `name` của dòng trong giỏ phải lấy theo sản phẩm gốc trên hệ thống; không tin giá trị client gửi.
- S4: Với `POST /api/cart`, schema chỉ kiểm response là JSON hợp lệ (không kiểm trường nào).

## Giả định

GĐ-01 đến GĐ-16 ở `ai_raw/s0_spec.md`. Giả định mới của bước này:

- GĐ-17: Bước của `price` là 1 (đồng). Lý do: Đặc tả không nêu độ chính xác của tiền; body mẫu dùng số nguyên `100000`, SRS dùng đơn vị ₫ không có phần lẻ. Dùng ở: BV-04, BV-05, BV-06.
- GĐ-18: Với `name` và `price`, mọi giá trị client gửi khác sản phẩm gốc (khác giá trị, rỗng, thiếu, sai kiểu) cho một trong hai kết quả, cả hai đều đúng: (1) 200 hoặc 201 và dòng của `id` đó trong giỏ có `name` bằng tên gốc, `price` bằng giá gốc; (2) 400 và giỏ không đổi. Sai đặc tả là khi giỏ lưu giá trị client gửi. Lý do: GĐ-05 (đã bổ sung) nói không tin giá trị client nhưng đặc tả không nói server bỏ qua hay từ chối; GĐ-04 ("sai kiểu thì 400") không áp cho hai trường này, vì server bỏ qua hẳn trường thì không cần kiểm kiểu. Dùng ở: EC-20 đến EC-23, EC-25 đến EC-30, BV-04, BV-06.

## Câu hỏi cho sinh viên

Không có câu hỏi chặn việc viết. Các biến không có biên trong đặc tả (`quantity` không có cận trên, `name` không có giới hạn độ dài) đã chốt ở S0 (GĐ-06, mục 5 của S0), nên bản này không đặt biên giả định.

## Nội dung

Ký hiệu dùng trong bảng:

- P, N: Giá và tên của sản phẩm gốc, đọc bằng `GET /api/products/:id` ngay trước request.
- "Giỏ không đổi": `GET /api/cart` bằng token hợp lệ của cùng user, trước và sau request, cho cùng các dòng (so theo `id` và `quantity`, không theo thứ tự, GĐ-13).
- "Bị từ chối": 401 hoặc 403, body không chứa dữ liệu giỏ (GĐ-03, GĐ-11).

### 1. Biến

| Mã | Tên | Endpoint | Vị trí | Loại (input / output) | Kiểu | Miền theo đặc tả | Nguồn (R-nn, EP-nn) |
|---|---|---|---|---|---|---|---|
| V-01 | `Authorization` của GET | EP-01 | header | input | Chuỗi `Bearer <token>` | Token JWT hợp lệ | R-01, R-11, R-13, EP-01 |
| V-02 | `Authorization` của POST | EP-02 | header | input | Chuỗi `Bearer <token>` | Token JWT hợp lệ | R-01, R-11, R-13, EP-02 |
| V-03 | `id` | EP-02 | body | input | Số (GĐ-04) | Mã của một sản phẩm có trên hệ thống (GĐ-07) | R-03, EP-02 |
| V-04 | `name` | EP-02 | body | input | Chuỗi (GĐ-04) | Phải bằng N; giá trị khác không được lưu (GĐ-05 bổ sung, GĐ-18) | R-03, R-08, EP-02 |
| V-05 | `price` | EP-02 | body | input | Số (GĐ-04) | Phải bằng P; giá trị khác không được lưu (GĐ-05 bổ sung, GĐ-18) | R-03, R-08, R-09, EP-02 |
| V-06 | `quantity` | EP-02 | body | input | Số (GĐ-04) | Số nguyên ≥ 1, không có cận trên (GĐ-06) | R-03, R-07, EP-02 |
| V-07 | Body nói chung | EP-02 | body | input | Object JSON | Object JSON có các trường như body mẫu (GĐ-04) | R-03, EP-02 |
| V-08 | Giỏ trước khi POST (ngầm) | EP-02 | Dữ liệu đã có | input | Danh sách dòng | Rỗng; có cùng `id`; có `id` khác | R-04, GĐ-08, EP-02 |
| V-09 | Giỏ trước khi GET (ngầm) | EP-01 | Dữ liệu đã có | input | Danh sách dòng | Rỗng; có ít nhất 1 dòng | R-06, GĐ-14, EP-01 |
| V-10 | User của token so với chủ giỏ (ngầm) | EP-01, EP-02 | header | input | Danh tính | Cùng user cùng token; user khác; cùng user token mới | R-11, GĐ-10, EP-01, EP-02 |
| V-11 | Mã status | EP-01, EP-02 | Response | output | Số | GET 200 (GĐ-01); POST 200 hoặc 201 (GĐ-02); 400 (GĐ-04); 400 hoặc 404 (GĐ-07); 401 hoặc 403 (GĐ-03) | GĐ-01 đến GĐ-07 |
| V-12 | Body của GET | EP-01 | Response | output | JSON | Danh sách dòng, mỗi dòng có ít nhất `id`, `quantity` (GĐ-09) | GĐ-09, CH-spec-08 |
| V-13 | Body của POST | EP-02 | Response | output | JSON | JSON hợp lệ, không kiểm trường (quyết định của sinh viên ở S0) | CH-spec-08 |
| V-14 | Dòng trong giỏ sau POST (tác dụng phụ) | EP-02, đọc bằng EP-01 | Response của GET | output | Object | `name` = N, `price` = P, `quantity` = tổng các lần thêm cùng `id` | R-04, GĐ-05, GĐ-08 |

Lớp không đưa vào, có lý do:

- Token hết hạn (V-01, V-02): Đặc tả không nêu thời hạn token và không có endpoint đăng xuất, nên không tạo được token hết hạn mà không biết khóa ký. Không có lớp.
- Token của admin (V-01, V-02): GĐ-15, không viết kết quả mong đợi.
- `name` chứa HTML, script, chuỗi SQL; trường thừa trong body (`user_id`, `total_amount`): Thuộc S3 (SEC-04, SEC-05, GĐ-12), không lặp ở đây.
- `id` bằng 0 hoặc số âm: Cùng lớp với EC-18 (không thuộc sản phẩm nào); đặc tả không nói mã sản phẩm bắt đầu từ đâu, nên không có biên cho `id`.

### 2. Lớp tương đương

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-01 | V-01 | Token hợp lệ của user | Hợp lệ | `Bearer <token user vừa đăng nhập>` | 200; body là giỏ của chính user đó | R-01, R-11, GĐ-01 |
| EC-02 | V-01 | Thiếu header | Không hợp lệ | Không gửi `Authorization` | Bị từ chối | R-01, R-13, GĐ-03 |
| EC-03 | V-01 | Thiếu tiền tố `Bearer` | Không hợp lệ | `<token hợp lệ>` (chỉ có token) | Bị từ chối | R-11, GĐ-03 |
| EC-04 | V-01 | Có tiền tố, token rỗng | Không hợp lệ | `Bearer ` | Bị từ chối | R-13, GĐ-03 |
| EC-05 | V-01 | Chuỗi không phải JWT | Không hợp lệ | `Bearer abc123` | Bị từ chối | R-13, GĐ-03 |
| EC-06 | V-01 | JWT bị sửa, sai chữ ký | Không hợp lệ | Token hợp lệ đổi 1 ký tự ở phần chữ ký | Bị từ chối | R-13, GĐ-03 |
| EC-07 | V-02 | Token hợp lệ của user | Hợp lệ | `Bearer <token user vừa đăng nhập>` | 200 hoặc 201; dòng được thêm vào giỏ của chính user đó | R-01, R-11, GĐ-02 |
| EC-08 | V-02 | Thiếu header | Không hợp lệ | Không gửi `Authorization`, body hợp lệ | Bị từ chối; giỏ không đổi | R-01, R-13, GĐ-03 |
| EC-09 | V-02 | Thiếu tiền tố `Bearer` | Không hợp lệ | `<token hợp lệ>`, body hợp lệ | Bị từ chối; giỏ không đổi | R-11, GĐ-03 |
| EC-10 | V-02 | Có tiền tố, token rỗng | Không hợp lệ | `Bearer `, body hợp lệ | Bị từ chối; giỏ không đổi | R-13, GĐ-03 |
| EC-11 | V-02 | Chuỗi không phải JWT | Không hợp lệ | `Bearer abc123`, body hợp lệ | Bị từ chối; giỏ không đổi | R-13, GĐ-03 |
| EC-12 | V-02 | JWT bị sửa, sai chữ ký | Không hợp lệ | Token hợp lệ đổi 1 ký tự ở phần chữ ký, body hợp lệ | Bị từ chối; giỏ không đổi | R-13, GĐ-03 |
| EC-13 | V-03 | Mã của sản phẩm có trên hệ thống | Hợp lệ | `id` lấy từ `GET /api/products` | 200 hoặc 201; giỏ có dòng của `id` đó | R-03, GĐ-02 |
| EC-14 | V-03 | Thiếu trường | Không hợp lệ | Body không có `id` | 400; giỏ không đổi | GĐ-04 |
| EC-15 | V-03 | `null` | Không hợp lệ | `"id": null` | 400; giỏ không đổi | GĐ-04 |
| EC-16 | V-03 | Sai kiểu: Chuỗi số | Không hợp lệ | `"id": "1"` (chuỗi, với 1 là mã sản phẩm có thật) | 400; giỏ không đổi | GĐ-04 |
| EC-17 | V-03 | Số không nguyên | Không hợp lệ | `"id": 1.5` | 400 hoặc 404; giỏ không đổi | GĐ-04, GĐ-07 |
| EC-18 | V-03 | Số nguyên không thuộc sản phẩm nào | Không hợp lệ | `"id": 999999` | 400 hoặc 404; giỏ không đổi | GĐ-07 |
| EC-19 | V-04 | Bằng tên gốc N | Hợp lệ | `"name": N` | 200 hoặc 201; dòng có `name` = N | GĐ-05 |
| EC-20 | V-04 | Chuỗi khác tên gốc | Không hợp lệ | `"name": "Ten gia"` | Theo GĐ-18: Dòng có `name` = N, hoặc 400 và giỏ không đổi | GĐ-05, GĐ-18 |
| EC-21 | V-04 | Chuỗi rỗng | Không hợp lệ | `"name": ""` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-22 | V-04 | Thiếu trường | Không hợp lệ | Body không có `name` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-23 | V-04 | Sai kiểu: Số | Không hợp lệ | `"name": 123` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-24 | V-05 | Bằng giá gốc P | Hợp lệ | `"price": P` | 200 hoặc 201; dòng có `price` = P | GĐ-05 |
| EC-25 | V-05 | Số dương nhỏ hơn P | Không hợp lệ | `"price": 1` | Theo GĐ-18: Dòng có `price` = P, hoặc 400 và giỏ không đổi | R-08, GĐ-05, GĐ-18 |
| EC-26 | V-05 | Lớn hơn P | Không hợp lệ | `"price": P * 2` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-27 | V-05 | Bằng 0 | Không hợp lệ | `"price": 0` | Theo GĐ-18 | R-08, GĐ-05, GĐ-18 |
| EC-28 | V-05 | Số âm | Không hợp lệ | `"price": -100000` | Theo GĐ-18 | R-08, GĐ-05, GĐ-18 |
| EC-29 | V-05 | Thiếu trường | Không hợp lệ | Body không có `price` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-30 | V-05 | Sai kiểu: Chuỗi số | Không hợp lệ | `"price": "100000"` | Theo GĐ-18 | GĐ-05, GĐ-18 |
| EC-31 | V-06 | Số nguyên ≥ 1 | Hợp lệ | `"quantity": 2` | 200 hoặc 201; dòng có `quantity` = 2 (giỏ rỗng trước đó) | R-07, GĐ-06 |
| EC-32 | V-06 | Số nguyên ≤ 0 | Không hợp lệ | `"quantity": -1` | 400; giỏ không đổi | R-07, GĐ-06 |
| EC-33 | V-06 | Số không nguyên | Không hợp lệ | `"quantity": 1.5` | 400; giỏ không đổi | R-07, GĐ-06 |
| EC-34 | V-06 | Sai kiểu: Chuỗi số | Không hợp lệ | `"quantity": "2"` | 400; giỏ không đổi | GĐ-04 |
| EC-35 | V-06 | Thiếu trường | Không hợp lệ | Body không có `quantity` | 400; giỏ không đổi | GĐ-04 |
| EC-36 | V-06 | `null` | Không hợp lệ | `"quantity": null` | 400; giỏ không đổi | GĐ-04 |
| EC-37 | V-07 | Object JSON đủ trường như body mẫu | Hợp lệ | `{"id": <id>, "name": N, "price": P, "quantity": 2}` | 200 hoặc 201; body là JSON hợp lệ | R-03, GĐ-02 |
| EC-38 | V-07 | JSON hỏng | Không hợp lệ | `{"id": 1, "quantity": 2` (thiếu dấu đóng) | 400; giỏ không đổi | GĐ-04 |
| EC-39 | V-07 | Object rỗng | Không hợp lệ | `{}` | 400; giỏ không đổi | GĐ-04 |
| EC-40 | V-08 | Giỏ rỗng | Hợp lệ | User vừa đăng ký, POST `id` X, `quantity` 2 | 200 hoặc 201; giỏ có đúng 1 dòng: `id` X, `quantity` 2 | R-03, GĐ-14 |
| EC-41 | V-08 | Giỏ đã có cùng `id` | Hợp lệ | Giỏ có X với `quantity` 2, POST X với `quantity` 3 | 200 hoặc 201; giỏ vẫn 1 dòng cho X, `quantity` 5 | R-04, GĐ-08 |
| EC-42 | V-08 | Giỏ đã có `id` khác | Hợp lệ | Giỏ có Y, POST X | 200 hoặc 201; giỏ có 2 dòng X và Y; dòng Y không đổi | R-04, GĐ-08 |
| EC-43 | V-09 | Giỏ rỗng | Hợp lệ | User vừa đăng ký, chưa thêm gì | 200; danh sách dòng rỗng | R-06, GĐ-14 |
| EC-44 | V-09 | Giỏ có ít nhất 1 dòng | Hợp lệ | Đã POST X với `quantity` 2 | 200; có dòng X với `name` = N, `price` = P, `quantity` 2 | R-02, GĐ-05, GĐ-09 |
| EC-45 | V-10 | GET bằng token của user khác | Hợp lệ | User A đã thêm X; user B (giỏ rỗng) gọi GET | 200; giỏ của B không có dòng X | R-11, GĐ-10 |
| EC-46 | V-10 | GET bằng token mới của cùng user | Hợp lệ | User A đã thêm X, đăng nhập lại lấy token mới rồi gọi GET | 200; vẫn có dòng X, `quantity` như trước | GĐ-10 (CH-spec-09 a) |
| EC-47 | V-10 | POST bằng token của user khác | Hợp lệ | User A đã thêm X; user B POST Y | 200 hoặc 201; giỏ của A không đổi (không có Y) | R-11, GĐ-10 |

### 3. Giá trị biên

`quantity` có một đầu biên (LB = 1, R-07, GĐ-06); UB không xác định nên chỉ lấy 3 điểm của LB. `price` có miền một điểm (chỉ P hợp lệ, GĐ-05), nên LB = UB = P: LB-1 = P-1, LB = UB = P, UB+1 = P+1; điểm LB+1 và UB-1 trùng ra ngoài miền nên không lấy riêng. `id` và `name` không có biên trong đặc tả.

| Mã | Biến | Biên (LB / UB) | Điểm | Giá trị | Thuộc lớp | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| BV-01 | V-06 | LB = 1 | LB-1 | `"quantity": 0` | EC-32 | 400; giỏ không đổi | R-07, GĐ-06 |
| BV-02 | V-06 | LB = 1 | LB | `"quantity": 1` | EC-31 | 200 hoặc 201; dòng có `quantity` = 1 | R-07, GĐ-06 |
| BV-03 | V-06 | LB = 1 | LB+1 | `"quantity": 2` | EC-31 | 200 hoặc 201; dòng có `quantity` = 2 | R-07, GĐ-06 |
| BV-04 | V-05 | LB = UB = P | LB-1 | `"price": P - 1` | EC-25 | Theo GĐ-18: Dòng có `price` = P, hoặc 400 và giỏ không đổi | GĐ-05, GĐ-17, GĐ-18 |
| BV-05 | V-05 | LB = UB = P | LB = UB | `"price": P` | EC-24 | 200 hoặc 201; dòng có `price` = P | GĐ-05, GĐ-17 |
| BV-06 | V-05 | LB = UB = P | UB+1 | `"price": P + 1` | EC-26 | Theo GĐ-18 | GĐ-05, GĐ-17, GĐ-18 |

### 4. Tóm tắt

- Biến: 14 (10 input, trong đó 3 biến ngầm V-08, V-09, V-10; 4 output).
- Lớp tương đương: 47 (15 hợp lệ, 32 không hợp lệ).
- Điểm biên: 6 (`quantity` 3, `price` 3).
- Số test case tối thiểu để phủ (ước tính): Khoảng 43.
  - 32 test case cho 32 lớp không hợp lệ (mỗi lớp một request).
  - Khoảng 7 test case cho 15 lớp hợp lệ. EC-01, EC-07, EC-13, EC-19, EC-24, EC-31, EC-37, EC-40, EC-44 gộp được vào 1 hoặc 2 request; EC-41, EC-42, EC-43, EC-45, EC-46, EC-47 mỗi lớp cần dữ liệu riêng.
  - 4 test case cho điểm biên không trùng giá trị đại diện của lớp: BV-01, BV-02, BV-04, BV-06 (BV-03 trùng EC-31, BV-05 trùng EC-24).
- Nhiều lớp ở đây trùng với mục của S2 (giỏ rỗng, giỏ có hàng) và S3 (cách ly giỏ, token sai). S5 ghi nhiều mã truy vết cho một test case thay vì tạo test case trùng.
