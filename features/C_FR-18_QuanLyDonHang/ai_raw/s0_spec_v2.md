# FR-18 Quản lý đơn hàng (admin) S0: Trích đặc tả (bản AI, viết lại lần 1)

- Bước: `s0_spec` (bản `_v2`)
- Feature: FR-18, endpoint `GET /api/admin/orders`, `PUT /api/admin/orders/:id/status`
- Thời gian tạo: 2026-12-07 16:42 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `eshop-sut/api_specification.md` (mục đầu, 1.2, 4, 4.2 đến 4.6, 6, 6.2); `eshop-sut/README.md` (SRS: Mục 1, FR-02, FR-08, FR-10, FR-11, FR-12, FR-18, FR-19, FR-20, mục 9 SEC-01 đến SEC-07); `WORKFLOW.md` (bảng API, mục 6); README repo nhóm mục 8.1 và 8.5 (danh sách endpoint, ghi chú môi trường); `ai_raw/s0_spec.md` (bản trước)
- Bài học đã có lúc sinh (G6): `L-01`
- Đã sửa trước khi giao: Không
- Lần sửa: 1 (bản `_v2`). Thời gian: 2026-12-07 16:42. Lý do: Sinh viên review bản trước và chỉ ra 3 lỗi: (1) Ghi chú đầu file nói đã bổ sung `Content-Type` sai vào GĐ-07 nhưng GĐ-07 chỉ có "body không phải JSON", thiếu `Content-Type` sai và khoảng trắng thừa (bảng "Đặc tả không nói" dòng 09, 18 trỏ tới GĐ-07); (2) GĐ-06 thiếu giá trị `0` so với CH-spec-05; (3) GĐ-02, GĐ-04 chưa ghi rõ cách đọc lại trạng thái sau EP-02 (ưu tiên EP-01 bằng token admin). Sinh viên chốt cả 8 câu hỏi theo đề xuất; kết quả ghi thành GĐ-14 đến GĐ-18 và ghi chú "Đã chốt" ở GĐ-03, GĐ-05, GĐ-06. Bản trước: `ai_raw/s0_spec.md`

Ghi chú trích dẫn: Câu trích giữ nguyên văn, kể cả `**` in đậm. Dấu gạch dài trong nguyên văn được đặt trong dấu code (`—`) để qua được quy định định dạng của dự án; chỗ lược bớt ghi `[...]`.

## Giả định

- GĐ-01: `GET /api/admin/orders` thành công trả `200 OK`. Lý do: Đặc tả không nêu mã; các endpoint khác có nêu mã thành công đều dùng `200 OK` (api_specification.md mục 1.1 đến 1.3). Dùng ở: S4, test case luồng thành công của EP-01.
- GĐ-02: `PUT /api/admin/orders/:id/status` chuyển hợp lệ trả `200 OK`; body không kiểm nội dung cụ thể. Trạng thái mới kiểm bằng cách gọi EP-01 bằng token admin, tìm đơn theo `id`, so `status` (cách đọc lại ở GĐ-04). Lý do: Như GĐ-01; đặc tả không định nghĩa body. Dùng ở: S2 (mọi `TR`), S4, S5.
- GĐ-03: Thiếu token hoặc token không hợp lệ trả `401 Unauthorized`; token hợp lệ nhưng không phải admin trả `403 Forbidden`. Lý do: Thông lệ REST (RFC 9110 mục 15.5.2 và 15.5.4); đặc tả chỉ nói "yêu cầu" token và quyền admin, không nêu mã. Dùng ở: S3, S4. Đã chốt theo CH-spec-04 (a).
- GĐ-04: Mỗi đơn trong response của EP-01 có ít nhất mã đơn (`id`), trạng thái (`status`), tổng tiền (`total_amount`), địa chỉ giao hàng (`shipping_address`). Lý do: Tên `status` lấy từ body mẫu mục 6.2; `total_amount`, `shipping_address` lấy từ body mẫu checkout mục 4.3; `id` từ path `:id`; FR-11 liệt kê "Mã đơn, Ngày đặt, Tổng tiền, Trạng thái" cho màn hình lịch sử. Đặc tả không nói EP-01 trả các trường này với đúng tên này. Theo `L-01`: Trước khi assert theo tên trường, phải xác nhận tên trường có trên bản ghi thật (ở bước `postman`, từ ảnh khảo sát), và ưu tiên kiểm hành vi trực tiếp. Kiểm tác dụng phụ của EP-02 (đơn đổi hay không đổi trạng thái) ưu tiên dùng EP-01 bằng token admin: Một token admin đọc được đơn của mọi người dùng (R-03), không cần giữ token của từng chủ đơn. EP-07 (token chủ đơn, R-25) chỉ là cách dự phòng. Kiểm "đơn không đổi" chỉ có nghĩa khi đã tìm thấy đúng đơn theo `id` trong response; không tìm thấy thì test fail, không được pass rỗng. Dùng ở: S1 (biến output), S2, S4, S5 (mọi kiểm tác dụng phụ của EP-02).
- GĐ-05: Lần chuyển không hợp lệ (R-14) trả một mã 4xx (400, 409 hoặc 422), không phải 2xx hay 5xx, body có thông báo lỗi; trạng thái đơn giữ nguyên. Lý do: SRS chỉ nói "trả về lỗi với thông báo phù hợp", không nêu mã. Dùng ở: S2 (mọi `IT`), S4. Đã chốt theo CH-spec-03 (c).
- GĐ-06: `:id` không tồn tại trả `404 Not Found`; `:id` sai định dạng (chữ, `0`, số âm, số thập phân) trả `400` hoặc `404`. Lý do: Thông lệ REST; đặc tả không nêu. Dùng ở: S1, S4. Đã chốt theo CH-spec-05 (c).
- GĐ-07: EP-02 trả `400 Bad Request` và đơn không đổi trạng thái khi: `status` thiếu; chuỗi rỗng; `null`; sai kiểu (số, boolean, mảng, object); ngoài 5 giá trị của R-02; sai hoa thường (ví dụ `"Confirmed"`); có khoảng trắng thừa ở đầu hoặc cuối (ví dụ `" confirmed "`); body không phải JSON hợp lệ; header `Content-Type` không phải `application/json` (ví dụ `text/plain`) dù nội dung là JSON. Lý do: R-02 liệt kê đúng 5 giá trị viết thường và mục 6.2 ghi "Body (JSON)"; đặc tả không nói hệ thống tự cắt khoảng trắng hay đổi hoa thường, nên mọi giá trị khác đúng 5 chuỗi đó coi là ngoài miền; thông lệ REST trả `400` cho input không hợp lệ. Dùng ở: S1, S4.
- GĐ-08: Trường thừa trong body của EP-02 (ví dụ `total_amount`, `user_id`, `shipping_address`) không làm đổi dữ liệu tương ứng của đơn. Lý do: R-02 chỉ cho body có `status`; OWASP API3:2023 (Broken Object Property Level Authorization). Dùng ở: S3.
- GĐ-09: EP-01 không phân trang, không lọc; thứ tự đơn trong danh sách không được kiểm. Khi chưa có đơn nào, trả `200` với danh sách rỗng. Lý do: Đặc tả không nêu tham số query hay thứ tự nào. Dùng ở: S1, S4.
- GĐ-10: "Toàn bộ đơn hàng" (R-03) gồm đơn ở mọi trạng thái, kể cả `canceled` và `delivered`, của mọi người dùng. Lý do: R-03 không loại trừ trạng thái nào. Dùng ở: S1, S5.
- GĐ-11: Khi chuẩn bị dữ liệu, `PUT /api/orders/:id/cancel` (EP-06) chỉ được dùng trên đơn `pending` hoặc `confirmed`. Lý do: R-15 và R-16 khớp nhau ở hai trạng thái này; chỗ khác nhau (`shipping`) thuộc FR-10, không thuộc FR-18. Dùng ở: S2, tiền điều kiện ở S5.
- GĐ-12: Không tạo được token hết hạn khi thiết kế hộp đen (đặc tả không nêu thời hạn token, không biết khóa ký). Token bị sửa (đổi payload hoặc chữ ký) được coi là "token không hợp lệ" và trả như GĐ-03 (`401`). Lý do: R-18 đòi "Token JWT hợp lệ". Dùng ở: S3.
- GĐ-13: FR-18 không đặt ràng buộc độ dài hay ký tự cho `shipping_address`; giá trị này là input của EP-05 (FR-08), không phải của EP-01, EP-02. Test của FR-18 chỉ dùng một chuỗi có thẻ HTML làm dữ liệu cho CH-spec-08. Lý do: Giữ phạm vi đúng nhóm endpoint của FR-18. Dùng ở: S1, S3.
- GĐ-14: Response của EP-01 không có trường mật khẩu ở bất kỳ mức nào. Đã chốt theo CH-spec-02 (a). Lý do: SRS FR-19 (R-24) cấm lộ mật khẩu ở danh sách người dùng; OWASP API3:2023. Theo `L-01`: Không kiểm một tên cố định; dò mọi khóa ở mọi mức có chứa `pass` (không phân biệt hoa thường). Ở bước `postman` xác nhận trên ảnh khảo sát response có thông tin người dùng hay không, để biết kiểm này có ý nghĩa tới đâu. Dùng ở: S3, S4.
- GĐ-15: Schema của EP-01 chỉ yêu cầu body là JSON hợp lệ có chứa danh sách đơn (mảng ở gốc hoặc mảng trong một trường của object), không ép kiểu gốc. Đã chốt theo CH-spec-01 (b). Lý do: Đặc tả không chọn được giữa hai dạng. Dùng ở: S4, `postman`.
- GĐ-16: Admin gọi EP-02 đổi đơn `shipping` sang `canceled` là chuyển hợp lệ (trả như GĐ-02). User gọi EP-06 hủy đơn `shipping` là không hợp lệ (R-13). Đã chốt theo CH-spec-06 (a). Lý do: R-13 viết riêng cho trường hợp `shipping` và nêu tên Admin. Dùng ở: S2.
- GĐ-17: Gửi `status` bằng đúng trạng thái hiện tại của đơn là chuyển không hợp lệ, trả như GĐ-05, đơn không đổi. Đã chốt theo CH-spec-07 (a). Lý do: Sơ đồ FR-10 không có vòng lặp về chính nó; R-04 đòi "theo đúng State Machine". Dùng ở: S2.
- GĐ-18: API trả `shipping_address` nguyên văn như đã lưu; escape là việc của UI. Test của FR-18 kiểm chuỗi có thẻ HTML (GĐ-13) được EP-01 trả lại đúng nguyên văn và không gây lỗi `5xx`. Đã chốt theo CH-spec-08 (a). Lý do: SEC-04 (R-21) nói "khi hiển thị trên UI"; R-05 nói "hiển thị". Dùng ở: S3, S4.

## Câu hỏi cho sinh viên

Sinh viên đã chốt cả 8 câu theo đề xuất (2026-12-07). Câu hỏi giữ nguyên để truy vết; kết quả chốt ghi cuối mỗi câu.

- CH-spec-01: Response của EP-01 có hình dạng nào: Mảng JSON các đơn, hay object bọc mảng (ví dụ `{"orders": [...]}`)? Đặc tả không nói. Phương án: a. Ghi giả định mảng JSON, kiểm lại bằng ảnh khảo sát ở bước `review`; b. Để S4 chỉ yêu cầu "JSON hợp lệ có chứa danh sách đơn", không ép kiểu gốc. Đề xuất: b, vì đặc tả không có câu nào chọn được giữa hai dạng, và ép một dạng sẽ biến chỗ đặc tả không nói thành bug giả. Đã chốt: b, ghi ở GĐ-15.
- CH-spec-02: Response của EP-01 có kèm thông tin người đặt (tên, email) không, và có cần kiểm là **không** lộ mật khẩu hay trường nhạy cảm của người dùng không? SRS chỉ nói "không lộ mật khẩu" ở FR-19 (danh sách người dùng). Phương án: a. Áp FR-19 và OWASP API3 làm giả định: Response EP-01 không có trường mật khẩu (dạng `password`, `password_hash`) ở bất kỳ mức nào; b. Không kiểm. Đề xuất: a, vì đây là lộ dữ liệu nhạy cảm qua API khác, cùng mức rủi ro với FR-19. Đã chốt: a, ghi ở GĐ-14.
- CH-spec-03: Mã lỗi khi chuyển trạng thái không hợp lệ (R-12, R-14). Phương án: a. Chỉ chấp nhận `400`; b. Chỉ chấp nhận `409 Conflict`; c. Chấp nhận `400`, `409` hoặc `422`, cộng kiểm trạng thái đơn không đổi. Đề xuất: c (đang ghi ở GĐ-05), vì SRS chỉ nói "trả về lỗi", chọn một mã cụ thể là tự đặt quy tắc; điều SRS thật sự đòi là không chuyển và có báo lỗi. Đã chốt: c, ghi ở GĐ-05.
- CH-spec-04: Mã lỗi xác thực và phân quyền (R-01, R-18 đến R-20). Phương án: a. `401` cho thiếu hoặc sai token, `403` cho token user (GĐ-03); b. Chấp nhận `401` hoặc `403` cho cả hai trường hợp. Đề xuất: a, vì phân biệt "chưa xác thực" và "không đủ quyền" là thông lệ chung, và giúp phát hiện hệ thống chỉ kiểm sự tồn tại của token (SEC-03). Đã chốt: a, ghi ở GĐ-03.
- CH-spec-05: Mã lỗi khi `:id` sai định dạng (chữ, `0`, số âm, số thập phân). Phương án: a. Chỉ `400`; b. Chỉ `404`; c. `400` hoặc `404` (GĐ-06). Đề xuất: c, vì đặc tả không nêu kiểu của `:id`, cả hai cách hiểu (sai input, không tìm thấy) đều hợp lý. Đã chốt: c, ghi ở GĐ-06.
- CH-spec-06: Admin có được hủy đơn đang `shipping` không? SRS mâu thuẫn nội bộ: Sơ đồ FR-10 (R-06 đến R-11) chỉ có mũi tên hủy từ `pending` và `confirmed`; R-13 nói ở `shipping` "**User không được phép tự hủy** `—` chỉ Admin mới có thể thao tác"; R-15 (FR-20, mobile) nói "chỉ được hủy khi `pending` hoặc `confirmed`". Phương án: a. `shipping` sang `canceled` là hợp lệ khi admin gọi EP-02; b. Không hợp lệ với ai cả (theo sơ đồ), câu của R-13 chỉ nói user không được hủy. Đề xuất: a, vì R-13 là câu viết riêng cho đúng trường hợp `shipping` và nêu tên Admin; nếu chọn b thì vế "chỉ Admin mới có thể thao tác" không còn nghĩa gì với việc hủy. Câu này đổi một ô của bảng trạng thái S2 (`TR` hay `IT`), nên cần chốt trước S2. Đã chốt: a, ghi ở GĐ-16.
- CH-spec-07: Gửi `status` bằng đúng trạng thái hiện tại của đơn (ví dụ đơn `pending`, gửi `"pending"`) là hợp lệ hay không? Phương án: a. Không hợp lệ (4xx, theo GĐ-05), vì sơ đồ FR-10 không có vòng lặp về chính nó và R-04 đòi "theo đúng State Machine"; b. Hợp lệ, trả `200`, đơn không đổi. Đề xuất: a, vì đó là cách đọc sát chữ của R-04 và R-14. Đã chốt: a, ghi ở GĐ-17.
- CH-spec-08: R-05 (FR-18) và SEC-04 nói địa chỉ giao hàng phải "hiển thị an toàn" trên UI. Với API thì kiểm gì? Phương án: a. API trả nguyên chuỗi đã lưu (escape là việc của UI); test chỉ kiểm chuỗi có HTML được lưu và trả lại đúng nguyên văn, không gây lỗi `5xx`; b. API phải trả chuỗi đã escape. Đề xuất: a, vì SEC-04 nói rõ "khi hiển thị trên UI", và FR-18 nói "hiển thị"; đặc tả API không có câu nào bắt API escape. Đã chốt: a, ghi ở GĐ-18.

## Nội dung

### 1. Endpoint

Endpoint của feature (đối tượng test, theo `WORKFLOW.md` và README repo nhóm mục 8.1):

| Mã | Method | Path | Xác thực | Mô tả ngắn | Nguồn |
|---|---|---|---|---|---|
| EP-01 | GET | `/api/admin/orders` | `Authorization: Bearer <token>`, tài khoản admin | Lấy danh sách đơn hàng toàn hệ thống | api_specification.md mục 6, 6.2; SRS FR-12, FR-18 |
| EP-02 | PUT | `/api/admin/orders/:id/status` | `Authorization: Bearer <token>`, tài khoản admin | Cập nhật trạng thái một đơn hàng | api_specification.md mục 6, 6.2; SRS FR-10, FR-12, FR-18 |

Endpoint hỗ trợ (chỉ để chuẩn bị dữ liệu hoặc đọc lại tác dụng phụ, không phải đối tượng test; README repo nhóm mục 8.1 cho phép gọi endpoint của FR khác để chuẩn bị dữ liệu):

| Mã | Method | Path | Xác thực | Dùng để | Nguồn |
|---|---|---|---|---|---|
| EP-03 | POST | `/api/login` | Không | Lấy token admin và token user | api_specification.md mục 1.2; SRS FR-02 |
| EP-04 | POST | `/api/cart` | `Authorization: Bearer <token>` | Thêm sản phẩm vào giỏ trước khi đặt hàng | api_specification.md mục 4, 4.2 |
| EP-05 | POST | `/api/checkout` | `Authorization: Bearer <token>` | Tạo đơn hàng mới (trạng thái ban đầu) | api_specification.md mục 4, 4.3; SRS FR-08 |
| EP-06 | PUT | `/api/orders/:id/cancel` | `Authorization: Bearer <token>` | User hủy đơn (đưa đơn tới `canceled` bằng đường user) | api_specification.md mục 4, 4.6; SRS FR-10, FR-20 |
| EP-07 | GET | `/api/orders/:id` | `Authorization: Bearer <token>` | Dự phòng: User chủ đơn đọc lại trạng thái đơn (cách ưu tiên là EP-01, GĐ-04) | api_specification.md mục 4, 4.5; SRS FR-11 |
| EP-08 | POST | `/api/register` | Không | Tạo user thứ hai để có đơn của nhiều người dùng | api_specification.md mục 1.1 |

### 2. Tham số

EP-01 `GET /api/admin/orders`:

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | Chuỗi `Bearer <token>` | Có | Token JWT hợp lệ; `role = 'admin'` trong token | api_specification.md mục 6; SRS FR-12, SEC-02, SEC-03 |
| (query) | query | Không nêu | Không nêu | Đặc tả không nêu tham số query nào (không phân trang, không lọc) | api_specification.md mục 6.2 |

EP-02 `PUT /api/admin/orders/:id/status`:

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | Chuỗi `Bearer <token>` | Có | Token JWT hợp lệ; `role = 'admin'` trong token | api_specification.md mục 6; SRS FR-12, SEC-02, SEC-03 |
| `id` | path | Không nêu | Có (nằm trong path) | Không nêu kiểu, miền; là mã của một đơn hàng | api_specification.md mục 6.2 |
| `status` | body (JSON) | Không nêu (body mẫu dùng chuỗi) | Không nêu (body mẫu chỉ có trường này) | Một trong `pending`, `confirmed`, `shipping`, `delivered`, `canceled`; lần chuyển phải theo State Machine FR-10 | api_specification.md mục 6.2; SRS FR-10, FR-18 |
| `Content-Type` | header | Không nêu | Không nêu | Mục 6.2 ghi "Body (JSON)" | api_specification.md mục 6.2 |

Endpoint hỗ trợ (body mẫu nguyên văn của đặc tả, chỉ để chuẩn bị dữ liệu):

| Mã | Body mẫu | Nguồn |
|---|---|---|
| EP-03 | `{"email": "test@domain.com", "password": "Password123!"}` | api_specification.md mục 1.2 |
| EP-04 | `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}` | api_specification.md mục 4.2 |
| EP-05 | `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}` | api_specification.md mục 4.3 |
| EP-06 | Không có body | api_specification.md mục 4.6 |
| EP-07 | Không có body | api_specification.md mục 4.5 |
| EP-08 | `{"name": "Nguyen Van A", "email": "test@domain.com", "password": "Password123!"}` | api_specification.md mục 1.1 |

### 3. Response đã định nghĩa

EP-01 `GET /api/admin/orders`:

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| Không nêu | Thành công | Không có. Chỉ có nội dung: "Admin xem toàn bộ đơn hàng của tất cả người dùng." | SRS FR-18 |
| Không nêu | Thiếu token, token sai, không phải admin | Không có. Chỉ có yêu cầu: "yêu cầu `Authorization: Bearer <token>` và tài khoản phải có quyền Admin." | api_specification.md mục 6 |

EP-02 `PUT /api/admin/orders/:id/status`:

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| Không nêu | Chuyển hợp lệ | Không có | api_specification.md mục 6.2 |
| Không nêu | Chuyển không hợp lệ | Không có. Chỉ có yêu cầu: "Mọi chuyển đổi không hợp lệ phải trả về lỗi với thông báo phù hợp." | SRS FR-10 |
| Không nêu | Thiếu token, token sai, không phải admin | Không có | api_specification.md mục 6 |
| Không nêu | `:id` không tồn tại, `status` sai | Không có | Không có câu nào |

Endpoint hỗ trợ:

| Mã | Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|---|
| EP-03 | 200 OK | Đăng nhập đúng | "Trả về chuỗi JWT `token` và thông tin `user`." | api_specification.md mục 1.2 |
| EP-08 | 200 OK | Đăng ký thành công | `{"message": "User registered successfully", "id": 1}` | api_specification.md mục 1.1 |
| EP-04, EP-05, EP-06, EP-07 | Không nêu | Thành công | Không có | api_specification.md mục 4.2 đến 4.6 |

### 4. Quy tắc

| Mã | Câu trích nguyên văn | Nguồn (file, mục) | Endpoint liên quan |
|---|---|---|---|
| R-01 | "*Tất cả API dưới đây yêu cầu `Authorization: Bearer <token>` và tài khoản phải có quyền Admin.*" | api_specification.md mục 6 | EP-01, EP-02 |
| R-02 | "**Body (JSON):** `{"status": "confirmed"}` (Các trạng thái: `pending`, `confirmed`, `shipping`, `delivered`, `canceled`)." | api_specification.md mục 6.2 | EP-02 |
| R-03 | "Admin xem toàn bộ đơn hàng của tất cả người dùng." | SRS FR-18 | EP-01 |
| R-04 | "Admin có thể chuyển đổi trạng thái đơn hàng theo đúng State Machine đã định nghĩa ở FR-10." | SRS FR-18 | EP-02 |
| R-05 | "Địa chỉ giao hàng phải được hiển thị **an toàn** (không render HTML)." | SRS FR-18 | EP-01 |
| R-06 | "Đơn hàng có **5 trạng thái** và phải tuân theo sơ đồ chuyển đổi sau:" (sơ đồ chép ở mục 4.1 bên dưới) | SRS FR-10 | EP-02 |
| R-07 | Sơ đồ FR-10: Mũi tên nhãn "[Admin xác nhận]" từ `pending` tới `confirmed` | SRS FR-10 | EP-02 |
| R-08 | Sơ đồ FR-10: Mũi tên nhãn "[Admin giao hàng]" từ `confirmed` tới `shipping` | SRS FR-10 | EP-02 |
| R-09 | Sơ đồ FR-10: Mũi tên nhãn "[Admin hoàn tất]" từ `shipping` tới `delivered` | SRS FR-10 | EP-02 |
| R-10 | Sơ đồ FR-10: Mũi tên nhãn "[User/Admin hủy]" từ `pending` tới `canceled` | SRS FR-10 | EP-02, EP-06 |
| R-11 | Sơ đồ FR-10: Mũi tên nhãn "[User/Admin hủy]" từ `confirmed` tới `canceled` | SRS FR-10 | EP-02, EP-06 |
| R-12 | "Trạng thái `delivered` và `canceled` là **trạng thái kết thúc** `—` không được phép chuyển sang bất kỳ trạng thái nào khác." | SRS FR-10 | EP-02, EP-06 |
| R-13 | "Khi đơn hàng đã ở trạng thái `shipping`, **User không được phép tự hủy** `—` chỉ Admin mới có thể thao tác." | SRS FR-10 | EP-02, EP-06 |
| R-14 | "Mọi chuyển đổi không hợp lệ phải trả về lỗi với thông báo phù hợp." | SRS FR-10 | EP-02 |
| R-15 | "Chức năng Hủy đơn hàng tuân theo đúng State Machine ở FR-10 (chỉ được hủy khi `pending` hoặc `confirmed`)." | SRS FR-20 | EP-06 |
| R-16 | "Chuyển trạng thái đơn hàng sang `canceled`. Chỉ được thực hiện khi đơn hàng chưa giao." | api_specification.md mục 4.6 | EP-06 |
| R-17 | "Phân hệ Admin chỉ dành cho tài khoản có `role = 'admin'`." | SRS FR-12 | EP-01, EP-02 |
| R-18 | "**Tất cả** các API Admin (`/api/admin/*`) [...] đều phải yêu cầu: 1. Token JWT hợp lệ. 2. `role = 'admin'` trong Token." | SRS FR-12 | EP-01, EP-02 |
| R-19 | "Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ." | SRS mục 9, SEC-02 | EP-01, EP-02 |
| R-20 | "API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token." | SRS mục 9, SEC-03 | EP-01, EP-02 |
| R-21 | "Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp." | SRS mục 9, SEC-04 | EP-01 (`shipping_address` do user nhập ở EP-05) |
| R-22 | "Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp." | SRS mục 9, SEC-05 | EP-01, EP-02 (`:id`, `status`) |
| R-23 | "Đăng nhập thành công trả về JWT Token. Token được lưu phía client và gửi kèm tất cả các yêu cầu có xác thực qua header `Authorization: Bearer <token>`." | SRS FR-02 | EP-01, EP-02, EP-03 |
| R-24 | "Admin xem danh sách tất cả người dùng (không lộ mật khẩu)." | SRS FR-19 | EP-01 (GĐ-14) |
| R-25 | "Người dùng chỉ xem được đơn hàng của chính mình." | SRS FR-11 | EP-07 (dự phòng khi đọc lại tác dụng phụ, GĐ-04) |
| R-26 | "Sau thanh toán thành công, giỏ hàng được xóa." | SRS FR-08 | EP-05 (mỗi đơn cần thêm giỏ lại trước khi checkout) |
| R-27 | "Backend phải tự tính lại tổng tiền; không chấp nhận giá trị `total_amount` do client gửi lên." | SRS FR-08 | EP-05 (giá trị `total_amount` của đơn thấy ở EP-01) |
| R-28 | "**Base URL:** `http://localhost:3000`" | api_specification.md đầu file | Mọi endpoint |
| R-29 | "Admin: `admin@eshop.com` / `Admin123!`" và "User test: `test@eshop.com` / `Test1234!`" | SRS mục 1 | EP-03 |

#### 4.1 Sơ đồ FR-10 (chép nguyên văn)

```text
                 [Admin xác nhận]          [Admin giao hàng]      [Admin hoàn tất]
  ┌──────────┐ ─────────────────► ┌───────────┐ ──────────────► ┌──────────┐ ──────────► ┌───────────┐
  │ pending  │                    │ confirmed │                  │ shipping │             │ delivered │
  └──────────┘                    └───────────┘                  └──────────┘             └───────────┘
       │                               │
       │ [User/Admin hủy]              │ [User/Admin hủy]
       ▼                               ▼
  ┌──────────┐                    ┌──────────┐
  │ canceled │                    │ canceled │
  └──────────┘                    └──────────┘
```

#### 4.2 Yêu cầu bảo mật của SRS và mức liên quan tới FR-18

| SEC | Liên quan | Lý do |
|---|---|---|
| SEC-01 | Gián tiếp | Nói về cách lưu mật khẩu, không kiểm được qua EP-01, EP-02; chỉ liên quan nếu EP-01 trả thông tin người dùng (GĐ-14) |
| SEC-02 | Có | R-19: EP-01, EP-02 là API admin |
| SEC-03 | Có | R-20: EP-01, EP-02 là API admin |
| SEC-04 | Có, ở mức trả nguyên văn | R-21: `shipping_address` do user nhập, admin xem qua EP-01 (GĐ-18) |
| SEC-05 | Có | R-22: `:id` và `status` là input đi vào truy vấn |
| SEC-06 | Không trực tiếp | Nói về API cập nhật hồ sơ; ý tương tự (gửi kèm trường cấm) xét ở S3 theo GĐ-08 |
| SEC-07 | Không | Nói về OTP đặt lại mật khẩu |

### 5. Đặc tả không nói

| Mã | Chỗ thiếu | Ảnh hưởng tới bước nào | Câu hỏi / giả định đề xuất |
|---|---|---|---|
| 01 | Mã status thành công của EP-01 | S4, S5 | GĐ-01 |
| 02 | Mã status và body thành công của EP-02 | S2, S4, S5 | GĐ-02 |
| 03 | Hình dạng body của EP-01 (mảng hay object bọc mảng) | S4, S5, `postman` | CH-spec-01, GĐ-15 |
| 04 | Tên và kiểu trường của một đơn trong EP-01 | S1, S4, mọi kiểm tác dụng phụ | GĐ-04 (theo `L-01`; ưu tiên đọc lại qua EP-01) |
| 05 | EP-01 có kèm thông tin người đặt không; có phải ẩn mật khẩu không | S3, S4 | CH-spec-02, GĐ-14 |
| 06 | Mã lỗi khi chuyển trạng thái không hợp lệ; tên trường chứa thông báo lỗi | S2, S4 | CH-spec-03, GĐ-05 |
| 07 | Mã lỗi thiếu token, token sai, token user | S3, S4 | CH-spec-04, GĐ-03 |
| 08 | Kiểu và miền của `:id`; mã lỗi khi `:id` không tồn tại hoặc sai định dạng | S1, S4 | CH-spec-05, GĐ-06 |
| 09 | `status` có bắt buộc không, kiểu gì, có phân biệt hoa thường không, khoảng trắng thừa | S1, S4 | GĐ-07 |
| 10 | Admin có được hủy đơn `shipping` không (sơ đồ và câu chữ FR-10 khác nhau) | S2 | CH-spec-06, GĐ-16 |
| 11 | Chuyển về đúng trạng thái hiện tại có hợp lệ không | S2 | CH-spec-07, GĐ-17 |
| 12 | Trường thừa trong body EP-02 bị bỏ qua hay báo lỗi | S1, S3 | GĐ-08 |
| 13 | Phân trang, lọc, thứ tự sắp xếp, danh sách rỗng của EP-01 | S1, S4 | GĐ-09 |
| 14 | "Toàn bộ đơn hàng" có gồm đơn đã hủy, đã giao không | S1, S5 | GĐ-10 |
| 15 | "Hiển thị an toàn" địa chỉ giao hàng thì API phải làm gì | S3 | CH-spec-08, GĐ-18 |
| 16 | Mục 4.6 nói user hủy khi "chưa giao", SRS nói user không hủy được ở `shipping` (thuộc FR-10, chỉ ảnh hưởng cách chuẩn bị dữ liệu) | S2, S5 (tiền điều kiện) | GĐ-11 |
| 17 | Thời hạn của token; cách tạo token hết hạn khi không biết khóa ký | S3 | GĐ-12 |
| 18 | `Content-Type` sai hoặc body không phải JSON | S1, S4 | GĐ-07 |
| 19 | Giới hạn độ dài, ký tự cho phép của `shipping_address` (dữ liệu hiển thị ở EP-01) | S1, S3 | GĐ-13, GĐ-18 |

### 6. Hướng dẫn khảo sát cho sinh viên

Ảnh khảo sát chỉ cho biết hệ thống đang làm gì. Ảnh không dùng làm kết quả mong đợi; từ bước `postman` chỉ dùng để lấy tên trường thật khi viết script (theo `L-01`: Xác nhận tên trường trước khi assert). Chỗ ảnh khác đặc tả hoặc lộ chỗ đặc tả không nói thì ghi vào `01_design.md` ở bước `review`.

Mọi request thêm header `X-Student-Id: 23120061`. Backend chạy ở `http://localhost:3000`; DB seed không có đơn nào (`WORKFLOW.md` mục 6), nên phải tạo đơn trước khi khảo sát EP-02.

Chuẩn bị (không cần chụp):

1. `POST http://localhost:3000/api/login`, body `{"email": "admin@eshop.com", "password": "Admin123!"}`. Lưu `token` làm token admin.
2. `POST http://localhost:3000/api/login`, body `{"email": "test@eshop.com", "password": "Test1234!"}`. Lưu `token` làm token user.
3. `POST http://localhost:3000/api/cart`, header `Authorization: Bearer <token user>`, body `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}`.
4. `POST http://localhost:3000/api/checkout`, header `Authorization: Bearer <token user>`, body `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}`.

Chụp:

| Ảnh | Request | Ghi chú |
|---|---|---|
| `survey/EP-01.png` | `GET http://localhost:3000/api/admin/orders`, header `Authorization: Bearer <token admin>` | Chụp cả status, body (thấy ít nhất một đơn và tên các trường) |
| `survey/EP-02.png` | `PUT http://localhost:3000/api/admin/orders/<id>/status`, header `Authorization: Bearer <token admin>`, `Content-Type: application/json`, body `{"status": "confirmed"}` | `<id>` lấy từ đơn vừa tạo trong ảnh EP-01. Chụp cả status và body |
