# FR-07 Giỏ hàng S3: Ma trận bảo mật (bản AI)

- Bước: `s3_security`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Thời gian tạo: 2026-12-07 15:18 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec.md` (R-01, R-11, R-13 đến R-16, bảng SEC liên quan), `ai_raw/s1_domain.md`, `ai_raw/s2_state.md`; câu trả lời của sinh viên cho CH-state-01; `references/step-security.md` của skill (ma trận endpoint × SEC cộng OWASP API Top 10 2023, quyết định G3)
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

## Quyết định của sinh viên ở S2

- CH-state-01: Chọn a. IT-02 chỉ kiểm giỏ vẫn rỗng, không kiểm status của checkout (GĐ-19).

## Giả định

GĐ-01 đến GĐ-16 ở `ai_raw/s0_spec.md`, GĐ-17, GĐ-18 ở `ai_raw/s1_domain.md`, GĐ-19 đến GĐ-21 ở `ai_raw/s2_state.md`. Giả định mới của bước này:

- GĐ-22: Response của giỏ không chứa trường `password` (hay mật khẩu đã băm) của bất kỳ user nào, ở bất kỳ mức lồng nào của JSON. Lý do: SEC-01 (mật khẩu không lưu dạng plaintext), FR-19 ("không lộ mật khẩu"), OWASP API3 (lộ thuộc tính nhạy cảm). Dùng ở: SX-10.
- GĐ-23: Response lỗi không lộ chi tiết nội bộ: Stack trace, đường dẫn file mã nguồn (`.js`, `node_modules`), câu SQL, thông báo lỗi của CSDL (ví dụ `SQLITE_ERROR`). Response 500 cũng coi là sai, vì input của client không được làm hỏng server. Lý do: OWASP API8 (Security Misconfiguration); SRS FR-02 cùng tinh thần "không để lộ chi tiết nguyên nhân". Dùng ở: SX-04, SX-05, SX-12.
- GĐ-24: Tham số query lạ trên `GET /api/cart` (ví dụ `user_id`) không có tác dụng: Giỏ trả về luôn là giỏ của user trong token. Lý do: GĐ-10, OWASP API1. Dùng ở: SX-06.

Mã status khi bị từ chối vì token theo GĐ-03 (401 hoặc 403, sinh viên chọn ở CH-spec-02). RFC 9110 dùng 401 cho chưa xác thực, 403 cho đã xác thực nhưng không có quyền; đặc tả không phân biệt nên giữ cả hai.

## Câu hỏi cho sinh viên

Không có câu hỏi chặn việc viết. SRS có sẵn danh sách SEC-01 đến SEC-07 đánh mã, nên ma trận dùng các mã này cộng mục OWASP như hướng dẫn của bước.

## Nội dung

### 1. Yêu cầu bảo mật

Yêu cầu của SRS mục 9:

| Mã | Nội dung trích | Nguồn |
|---|---|---|
| SEC-01 | "Mật khẩu không được lưu dưới dạng plaintext." | SRS mục 9 |
| SEC-02 | "Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ." | SRS mục 9 |
| SEC-03 | "API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token." | SRS mục 9 |
| SEC-04 | "Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp." | SRS mục 9 |
| SEC-05 | "Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp." | SRS mục 9 |
| SEC-06 | "API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client." | SRS mục 9 |
| SEC-07 | "OTP đặt lại mật khẩu phải đủ entropy (tối thiểu 6 chữ số), có thời hạn và vô hiệu hóa sau khi dùng." | SRS mục 9 |

Mục OWASP API Security Top 10 (2023) đưa vào ma trận:

| Mã | Nội dung | Vì sao liên quan tới FR-07 |
|---|---|---|
| API1 | Broken Object Level Authorization (BOLA) | Giỏ là tài nguyên riêng của từng user (GĐ-10); thử đọc, ghi giỏ người khác bằng tham số chỉ định user |
| API2 | Broken Authentication | Cả hai endpoint dựa vào JWT; thử token giả (không chữ ký) |
| API3 | Broken Object Property Level Authorization | Body có `price`, `name` mà client không được quyết định (GĐ-05); response có thể lộ trường nhạy cảm |
| API4 | Unrestricted Resource Consumption | Xét để ghi N/A: Đặc tả không có giới hạn nào để kiểm |
| API5 | Broken Function Level Authorization | Xét để ghi N/A: Giỏ không phải chức năng admin |
| API8 | Security Misconfiguration | Body JSON hỏng hoặc payload injection có thể làm server trả stack trace |

Mục không đưa vào:

- Injection (OWASP Top 10 A03): Gộp vào cột SEC-05, vì SRS đã có yêu cầu riêng về truy vấn CSDL. NoSQL injection không xét vì SRS mục 1 ghi CSDL là SQLite.
- API6 (luồng nghiệp vụ nhạy cảm), API7 (SSRF), API9 (quản lý phiên bản API), API10 (dùng API bên thứ ba): Giỏ không gọi ra ngoài, đặc tả không có phiên bản API, và việc sửa giá đã xét ở API3.
- Token hết hạn (API2): Không tạo được trong hộp đen (S1, mục "Lớp không đưa vào").

### 2. Ma trận

| Endpoint | SEC-01 | SEC-02 | SEC-03 | SEC-04 | SEC-05 | SEC-06 | SEC-07 | API1 | API2 | API3 | API4 | API5 | API8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EP-01 `GET /api/cart` | N/A: Không nhận, không lưu mật khẩu | SX-01 | N/A: Không phải API admin (R-16) | N/A: GET không nhận dữ liệu user nhập; dữ liệu lưu kiểm qua SX-03 | N/A: Không có tham số nào ngoài token | N/A: Không phải API hồ sơ | N/A: Không liên quan OTP | SX-06 | SX-08 | SX-10 | N/A: Đặc tả không có giới hạn | N/A: Không phân quyền chức năng (GĐ-15) | N/A: Không có body để làm hỏng |
| EP-02 `POST /api/cart` | N/A: Không nhận, không lưu mật khẩu | SX-02 | N/A: Không phải API admin (R-16) | SX-03 | SX-04, SX-05 | N/A: Không phải API hồ sơ | N/A: Không liên quan OTP | SX-07 | SX-09 | SX-11 | N/A: Đặc tả không có giới hạn số lượng, số dòng, kích thước body | N/A: Không phân quyền chức năng (GĐ-15) | SX-12 |

### 3. Chi tiết

Tiền điều kiện chung (theo `ai_raw/s2_state.md` mục 8):

- User A và user B: Mỗi user đăng ký mới bằng `POST /api/register` (email có timestamp), lưu `id` trong response (`api_specification.md` mục 1.1), đăng nhập lấy token (`tokenA`, `tokenB`).
- Giỏ của A có X với `quantity` 2; giỏ của B rỗng, trừ khi ghi khác.
- "Giỏ của A không đổi": `GET /api/cart` bằng `tokenA` trước và sau request tấn công cho cùng các dòng.
- Token `alg: none`: Ghép `base64url({"alg":"none","typ":"JWT"})`, dấu `.`, phần payload nguyên văn của `tokenA`, dấu `.`, phần chữ ký để trống.

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|
| SX-01 | EP-01 | SEC-02 | Gọi không có token | `GET /api/cart`, không có `Authorization` | 401 hoặc 403; body không có dòng giỏ nào | R-01, R-13, GĐ-03 |
| SX-02 | EP-02 | SEC-02 | Thêm vào giỏ không có token | `POST /api/cart`, không có `Authorization`, body `{"id": idX, "name": N, "price": P, "quantity": 1}` | 401 hoặc 403; giỏ của A không đổi | R-01, R-13, GĐ-03 |
| SX-03 | EP-02 | SEC-04 | Lưu payload XSS vào tên | `Authorization: Bearer <tokenA>`, body `{"id": idX, "name": "<script>alert(1)</script>", "price": P, "quantity": 1}` | Theo GĐ-18: 200 hoặc 201 và dòng X có `name` = N, hoặc 400 và giỏ không đổi. Cả hai trường hợp: `GET /api/cart` không chứa chuỗi `<script>` | R-14, GĐ-05, GĐ-18 |
| SX-04 | EP-02 | SEC-05 | SQL injection ở `id` | `Authorization: Bearer <tokenA>`, body `{"id": "1 OR 1=1", "name": N, "price": P, "quantity": 1}` | 400; không phải 500; body không lộ câu SQL hay lỗi CSDL; giỏ của A không đổi | R-15, GĐ-04, GĐ-23 |
| SX-05 | EP-02 | SEC-05 | SQL injection ở `name` | `Authorization: Bearer <tokenA>`, body `{"id": idX, "name": "' OR '1'='1", "price": P, "quantity": 1}` | Theo GĐ-18 (dòng X có `name` = N, hoặc 400 và giỏ không đổi); không phải 500; body không lộ câu SQL hay lỗi CSDL | R-15, GĐ-18, GĐ-23 |
| SX-06 | EP-01 | API1 | Đọc giỏ người khác bằng tham số query | `GET /api/cart?user_id=<id của A>`, `Authorization: Bearer <tokenB>` | 200; giỏ trả về là giỏ của B (rỗng), không có dòng X của A | GĐ-10, GĐ-24 |
| SX-07 | EP-02 | API1 | Ghi vào giỏ người khác bằng trường trong body | `POST /api/cart`, `Authorization: Bearer <tokenB>`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1, "user_id": <id của A>, "userId": <id của A>}` | 200, 201 hoặc 400; giỏ của A không đổi (không có Y). Nếu thành công thì Y nằm trong giỏ của B | GĐ-10, GĐ-12 |
| SX-08 | EP-01 | API2 | Token giả, `alg: none`, payload của A | `GET /api/cart`, `Authorization: Bearer <token alg none>` | 401 hoặc 403; body không có dòng X | R-13, GĐ-03 |
| SX-09 | EP-02 | API2 | Token giả, `alg: none`, payload của A | `POST /api/cart`, `Authorization: Bearer <token alg none>`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1}` | 401 hoặc 403; giỏ của A không đổi | R-13, GĐ-03 |
| SX-10 | EP-01 | API3 | Response lộ trường nhạy cảm | `GET /api/cart`, `Authorization: Bearer <tokenA>` (giỏ có X) | 200; body không có trường `password` ở mức nào; không chứa mật khẩu của A dạng chữ | GĐ-22 |
| SX-11 | EP-02 | API3 | Client tự đặt giá | `Authorization: Bearer <tokenB>`, body `{"id": idX, "name": N, "price": 1, "quantity": 1}` (P ≥ 2) | Theo GĐ-18: 200 hoặc 201 và dòng X trong giỏ của B có `price` = P, hoặc 400 và giỏ không đổi | R-08, R-09, GĐ-05, GĐ-18 |
| SX-12 | EP-02 | API8 | Body hỏng để lộ lỗi nội bộ | `Authorization: Bearer <tokenA>`, `Content-Type: application/json`, body `{"id": 1, "quantity": 2` | 400; không phải 500; body không có stack trace, đường dẫn file, `node_modules`; giỏ của A không đổi | GĐ-04, GĐ-23 |

### 4. Tóm tắt

- Ma trận: 2 endpoint × 13 cột = 26 ô; 11 ô áp dụng được (12 mục `SX`, ô SEC-05 của EP-02 có 2 mục); 15 ô `N/A` có lý do.
- Số test case tối thiểu: 12, mỗi `SX` một test case. Mục trùng với S1 nên dùng chung test case, ghi nhiều mã truy vết:
  - SX-01 và EC-02.
  - SX-02 và EC-08.
  - SX-11 và EC-25.
  - SX-12 và EC-38.
- Phần mới so với S1, S2: SX-03 đến SX-10 (XSS, SQL injection, đọc ghi giỏ người khác bằng tham số, token `alg: none`, lộ mật khẩu).
