# FR-18 Quản lý đơn hàng (admin): Thiết kế S0 đến S4 (bản duyệt)

- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Ngày duyệt: 2026-12-08 (lấy từ lệnh shell)
- Bản AI làm gốc: `ai_raw/s0_spec_v2.md` (bản viết lại của `ai_raw/s0_spec.md`), `ai_raw/s1_domain.md`, `ai_raw/s2_state.md`, `ai_raw/s3_security.md`, `ai_raw/s4_schema.md`
- Bài học rà thêm ở bước review: `L-02`, `L-03` (thêm vào `lessons.md` sau khi sinh S0 đến S4; bản AI chỉ có `L-01`)
- Sinh viên quyết định mọi sửa đổi; mỗi sửa đổi có một dòng ở mục 9. Mã mục giữ nguyên như bản AI; không có mục nào bị loại hay thêm mới

## 1. Giả định

Giữ cả 26 giả định của bản AI (GĐ-01 đến GĐ-26), nội dung như bản AI. Bước `extend` thêm GĐ-27, GĐ-28 (lý do ở mục 9). Ảnh khảo sát (mục 8) khớp với GĐ-02, GĐ-04, GĐ-15, GĐ-19, GĐ-26; ảnh không dùng làm oracle nên các giả định không đổi.

- GĐ-01: `GET /api/admin/orders` thành công trả `200 OK`. Lý do: Đặc tả không nêu mã; các endpoint khác có nêu mã thành công đều dùng `200 OK` (api_specification.md mục 1.1 đến 1.3). Dùng ở: S4, test case luồng thành công của EP-01.
- GĐ-02: `PUT /api/admin/orders/:id/status` chuyển hợp lệ trả `200 OK`; body không kiểm nội dung cụ thể. Trạng thái mới kiểm bằng cách gọi EP-01 bằng token admin, tìm đơn theo `id`, so `status` (cách đọc lại ở GĐ-04). Lý do: Như GĐ-01; đặc tả không định nghĩa body. Dùng ở: S2 (mọi `TR`), S4, S5.
- GĐ-03: Thiếu token (không gửi header `Authorization`, `Bearer` rỗng, hoặc thiếu tiền tố `Bearer`) trả `401 Unauthorized`. Token hợp lệ của user thường (không phải admin) trả `403 Forbidden`. Token sai định dạng (không phải JWT) hoặc bị sửa chữ ký (sửa payload giữ chữ ký cũ, `alg` = `none`, ký bằng khóa yếu, hoặc gửi Basic auth thay cho Bearer JWT) trả `401` hoặc `403`, cả hai đều đạt: Hệ thống từ chối (không trả `2xx`) là đủ, phân biệt `401` với `403` cho token hỏng không bắt buộc. Lý do: Thông lệ REST (RFC 9110 mục 15.5.2 và 15.5.4); đặc tả chỉ nói "yêu cầu" token và quyền admin, không nêu mã. Sửa sau lần chạy chính thức (mục 9): Bản đầu theo CH-spec-04 (a) đòi `401` cho token hỏng; nay nới cho nhận cả `403`, vì hệ thống từ chối bằng `403` vẫn chặn truy cập nên SEC-03 vẫn đạt (token hỏng trả `2xx` mới là lỗi). Dùng ở: S1 (EC-05), S3, S4.
- GĐ-04: Mỗi đơn trong response của EP-01 có ít nhất mã đơn (`id`), trạng thái (`status`), tổng tiền (`total_amount`), địa chỉ giao hàng (`shipping_address`). Lý do: Tên `status` lấy từ body mẫu mục 6.2; `total_amount`, `shipping_address` lấy từ body mẫu checkout mục 4.3; `id` từ path `:id`; FR-11 liệt kê "Mã đơn, Ngày đặt, Tổng tiền, Trạng thái" cho màn hình lịch sử. Đặc tả không nói EP-01 trả các trường này với đúng tên này. Theo `L-01`: Trước khi assert theo tên trường, phải xác nhận tên trường có trên bản ghi thật (ở bước `postman`, từ ảnh khảo sát), và ưu tiên kiểm hành vi trực tiếp. Kiểm tác dụng phụ của EP-02 (đơn đổi hay không đổi trạng thái) ưu tiên dùng EP-01 bằng token admin: Một token admin đọc được đơn của mọi người dùng (R-03), không cần giữ token của từng chủ đơn. EP-07 (token chủ đơn, R-25) chỉ là cách dự phòng. Kiểm "đơn không đổi" chỉ có nghĩa khi đã tìm thấy đúng đơn theo `id` trong response; không tìm thấy thì test fail, không được pass rỗng. Dùng ở: S1 (biến output), S2, S4, S5 (mọi kiểm tác dụng phụ của EP-02).
- GĐ-05: Lần chuyển không hợp lệ (R-14) trả một mã 4xx (400, 409 hoặc 422), không phải 2xx hay 5xx, body có thông báo lỗi; trạng thái đơn giữ nguyên. Lý do: SRS chỉ nói "trả về lỗi với thông báo phù hợp", không nêu mã. Dùng ở: S2 (mọi `IT`), S4. Đã chốt theo CH-spec-03 (c).
- GĐ-06: `:id` không tồn tại trả `404 Not Found`; `:id` sai định dạng (chữ, `0`, số âm, số thập phân) trả `400` hoặc `404`. Lý do: Thông lệ REST; đặc tả không nêu. Dùng ở: S1, S4. Đã chốt theo CH-spec-05 (c).
- GĐ-07: EP-02 trả `400 Bad Request` và đơn không đổi trạng thái khi: `status` thiếu; chuỗi rỗng; `null`; sai kiểu (số, boolean, mảng, object); ngoài 5 giá trị của R-02; sai hoa thường (ví dụ `"Confirmed"`); có khoảng trắng thừa ở đầu hoặc cuối (ví dụ `" confirmed "`); body không phải JSON hợp lệ; header `Content-Type` không phải `application/json` (ví dụ `text/plain`) dù nội dung là JSON. Lý do: R-02 liệt kê đúng 5 giá trị viết thường và mục 6.2 ghi "Body (JSON)"; đặc tả không nói hệ thống tự cắt khoảng trắng hay đổi hoa thường, nên mọi giá trị khác đúng 5 chuỗi đó coi là ngoài miền; thông lệ REST trả `400` cho input không hợp lệ. Dùng ở: S1, S4.
- GĐ-08: Trường thừa trong body của EP-02 (ví dụ `total_amount`, `user_id`, `shipping_address`) không làm đổi dữ liệu tương ứng của đơn. Lý do: R-02 chỉ cho body có `status`; OWASP API3:2023 (Broken Object Property Level Authorization). Dùng ở: S3.
- GĐ-09: EP-01 không phân trang, không lọc; thứ tự đơn trong danh sách không được kiểm. Khi chưa có đơn nào, trả `200` với danh sách rỗng. Lý do: Đặc tả không nêu tham số query hay thứ tự nào. Dùng ở: S1, S4.
- GĐ-10: "Toàn bộ đơn hàng" (R-03) gồm đơn ở mọi trạng thái, kể cả `canceled` và `delivered`, của mọi người dùng. Lý do: R-03 không loại trừ trạng thái nào. Dùng ở: S1, S5.
- GĐ-11: Khi chuẩn bị dữ liệu, `PUT /api/orders/:id/cancel` (EP-06) chỉ được dùng trên đơn `pending` hoặc `confirmed`. Lý do: R-15 và R-16 khớp nhau ở hai trạng thái này; chỗ khác nhau (`shipping`) thuộc FR-10, không thuộc FR-18. Dùng ở: S2, tiền điều kiện ở S5.
- GĐ-12: Không tạo được token hết hạn khi thiết kế hộp đen (đặc tả không nêu thời hạn token, không biết khóa ký). Token bị sửa (đổi payload hoặc chữ ký) được coi là "token không hợp lệ" và trả như GĐ-03 (`401` hoặc `403`). Lý do: R-18 đòi "Token JWT hợp lệ". Dùng ở: S3.
- GĐ-13: FR-18 không đặt ràng buộc độ dài hay ký tự cho `shipping_address`; giá trị này là input của EP-05 (FR-08), không phải của EP-01, EP-02. Test của FR-18 chỉ dùng một chuỗi có thẻ HTML làm dữ liệu cho CH-spec-08. Lý do: Giữ phạm vi đúng nhóm endpoint của FR-18. Dùng ở: S1, S3.
- GĐ-14: Response của EP-01 không có trường mật khẩu ở bất kỳ mức nào. Đã chốt theo CH-spec-02 (a). Lý do: SRS FR-19 (R-24) cấm lộ mật khẩu ở danh sách người dùng; OWASP API3:2023. Theo `L-01`: Không kiểm một tên cố định; dò mọi khóa ở mọi mức có chứa `pass` (không phân biệt hoa thường). Ở bước `postman` xác nhận trên ảnh khảo sát response có thông tin người dùng hay không, để biết kiểm này có ý nghĩa tới đâu. Dùng ở: S3, S4.
- GĐ-15: Schema của EP-01 chỉ yêu cầu body là JSON hợp lệ có chứa danh sách đơn (mảng ở gốc hoặc mảng trong một trường của object), không ép kiểu gốc. Đã chốt theo CH-spec-01 (b). Lý do: Đặc tả không chọn được giữa hai dạng. Dùng ở: S4, `postman`.
- GĐ-16: Đơn ở trạng thái `shipping` không chuyển sang `canceled` được, kể cả khi admin gọi EP-02 (sơ đồ FR-10 không có mũi tên từ `shipping` sang `canceled`). Lần chuyển này không hợp lệ, trả như GĐ-05 (`4xx`, đơn giữ `shipping`). User gọi EP-06 hủy đơn `shipping` cũng không hợp lệ (R-13), nhưng thuộc FR-10. Lý do: R-04 đòi đổi trạng thái "theo đúng State Machine"; câu R-13 ("Chỉ Admin mới được thao tác") nói về quyền thực hiện, không mở thêm mũi tên ngoài sơ đồ. Sửa sau lần chạy chính thức (mục 9): Bản đầu theo CH-spec-06 (a) coi đây là chuyển hợp lệ (`200`); nay sửa theo sơ đồ. Dùng ở: S2 (IT-20).
- GĐ-17: Gửi `status` bằng đúng trạng thái hiện tại của đơn là chuyển không hợp lệ, trả như GĐ-05, đơn không đổi. Đã chốt theo CH-spec-07 (a). Lý do: Sơ đồ FR-10 không có vòng lặp về chính nó; R-04 đòi "theo đúng State Machine". Dùng ở: S2.
- GĐ-18: API trả `shipping_address` nguyên văn như đã lưu; escape là việc của UI. Test của FR-18 kiểm chuỗi có thẻ HTML (GĐ-13) được EP-01 trả lại đúng nguyên văn và không gây lỗi `5xx`. Đã chốt theo CH-spec-08 (a). Lý do: SEC-04 (R-21) nói "khi hiển thị trên UI"; R-05 nói "hiển thị". Dùng ở: S3, S4.
- GĐ-19: Đơn vừa tạo bằng EP-05 có trạng thái `pending`. Lý do: Sơ đồ FR-10 (R-06) bắt đầu từ `pending` và không có mũi tên nào đi vào `pending`; đặc tả không có câu nói thẳng trạng thái ban đầu. Dùng ở: EC-08, EC-16 đến EC-33, EC-45, tiền điều kiện của mọi test case EP-02.
- GĐ-20: `id` của đơn là số nguyên dương, đơn tạo sau có `id` lớn hơn đơn tạo trước đúng 1 khi không có đơn nào tạo xen giữa; đơn không bị xóa (đặc tả không có API xóa đơn). Lý do: Body mẫu của EP-08 trả `"id": 1` (số nguyên); đặc tả không nói cách cấp `id` cho đơn. Theo `L-01`: Ở bước `postman`, test kiểm điều kiện này trước (đơn B tạo sau đơn A có `id` bằng `id` của A cộng 1); sai thì test fail với thông báo rõ, không dùng tiếp giá trị biên. Dùng ở: BV-01 đến BV-03, CH-domain-01.
- GĐ-21: EP-02 nhận body có trường thừa (ngoài `status`) thì được chọn một trong hai cách: Bỏ qua trường thừa (trả `200`, `status` đổi như yêu cầu) hoặc từ chối cả request (trả `400`, đơn không đổi). Cả hai đều đạt. Điều bắt buộc: Trường thừa không được ghi vào đơn, không trả `5xx`. Lý do: GĐ-08 chỉ nói dữ liệu không đổi; đặc tả không nói mã status; OWASP API3:2023 chỉ đòi không ghi thuộc tính không được phép. Dùng ở: SX-20 đến SX-23. Câu hỏi: CH-security-01.
- GĐ-22: Request của user tới đường dẫn thuộc `/api/admin/*` dưới dạng biến thể (thêm dấu `/` cuối path) hoặc bằng method khác method đặc tả định nghĩa (ví dụ `PATCH` thay cho `PUT`) trả mã không phải `2xx` (`401`, `403`, `404` hoặc `405`), không trả danh sách đơn, không đổi dữ liệu. Lý do: R-18 nói "**Tất cả** các API Admin (`/api/admin/*`)" phải đòi token hợp lệ và `role = 'admin'`; đặc tả không nói hệ thống xử lý biến thể path hay method lạ ra sao, nên không đòi một mã cụ thể. Dùng ở: SX-07, SX-17.
- GĐ-23: Response của EP-01 không chứa chuỗi JWT nào (giá trị dạng `eyJ<...>.<...>.<...>`), đặc biệt không chứa token của user đã đặt đơn. Lý do: R-23 nói token "được lưu phía client"; không có chức năng nào của FR-18 cần trả token; OWASP API3:2023 (lộ thuộc tính nhạy cảm). SRS không có câu nói thẳng điều này. Dùng ở: SX-11. Câu hỏi: CH-security-02.
- GĐ-24: `GET /api/orders/:id` (EP-07) gọi bằng token của user không sở hữu đơn trả `403` hoặc `404`; gọi bằng token chủ đơn trả `2xx`. Lý do: R-25 "Người dùng chỉ xem được đơn hàng của chính mình"; đặc tả không nêu mã (S0 mục 3, EP-07 "Không nêu"); cả `403` và `404` đều là thông lệ cho tài nguyên không thuộc quyền. EP-07 chỉ dùng làm cách đọc lại tác dụng phụ, không phải đối tượng test. Dùng ở: SX-21.
- GĐ-25: Response lỗi (`4xx`) của EP-01 và EP-02 là một object JSON có ít nhất một thuộc tính ở mức gốc mang chuỗi không rỗng (thông báo lỗi). Không ép tên thuộc tính (`message` hay `error`). Lý do: Đặc tả không có định dạng lỗi chung; R-14 đòi lỗi "với thông báo phù hợp"; các body mẫu thành công của đặc tả đều là object JSON có chuỗi `message` (api_specification.md mục 1.1, 1.3); theo `L-01` không assert theo tên trường đoán. Dùng ở: SC-02, SC-03, SC-05 đến SC-09. Câu hỏi: CH-schema-02.
- GĐ-26: Kiểu của 4 trường bắt buộc trong một đơn (GĐ-04) suy từ body mẫu và bước trước: `id` số nguyên từ `1` (GĐ-20); `status` chuỗi thuộc 5 giá trị của R-02 (GĐ-07, EC-46); `total_amount` số (body mẫu EP-05 mục 4.3 dùng `200000`, kiểu số); `shipping_address` chuỗi (body mẫu EP-05 mục 4.3, GĐ-18). Lý do: Đặc tả không định nghĩa body của EP-01. Dùng ở: SC-01. Câu hỏi: CH-schema-01.
- GĐ-27: Body của EP-02 có khóa `status` xuất hiện hai lần được xử lý theo một trong các cách: Parser lấy giá trị đầu, lấy giá trị cuối, hoặc từ chối body. Cách nào cũng được, miễn kết quả là `2xx` hoặc `4xx` (không `5xx`) và đơn chỉ tới trạng thái ứng với một lần chuyển hợp lệ từ trạng thái hiện tại, không tới trạng thái của một lần chuyển không hợp lệ. Lý do: JSON cho phép khóa trùng nhưng không định nghĩa cách chọn; đặc tả không nói; R-04 đòi theo State Machine. Dùng ở: SX-25 (FR18-E-02). Nguồn: OWASP API3:2023.
- GĐ-28: Response của EP-01 có header `Content-Type` chứa `application/json`. Lý do: SEC-04 (R-21) đòi dữ liệu user nhập hiển thị an toàn, không render HTML; API trả đúng kiểu JSON thì trình duyệt không render thẻ HTML trong `shipping_address`; đặc tả không nói kiểu nội dung của response. Dùng ở: SX-26 (FR18-E-03).

## 2. Câu hỏi đã chốt

| CH | Sinh viên chọn | Lý do |
|---|---|---|
| CH-spec-01 | b (GĐ-15) | Theo đề xuất: Đặc tả không chọn được giữa mảng và object bọc mảng; ép một dạng tạo bug giả |
| CH-spec-02 | a (GĐ-14) | Theo đề xuất: Lộ mật khẩu qua EP-01 cùng mức rủi ro với FR-19 |
| CH-spec-03 | c (GĐ-05) | Theo đề xuất: SRS chỉ đòi báo lỗi và không chuyển, không nêu mã |
| CH-spec-04 | a (GĐ-03), sửa sau chạy | Theo đề xuất: Tách `401` và `403` để bắt lỗi chỉ kiểm sự tồn tại của token (SEC-03). Sửa sau lần chạy: Token hỏng nhận cả `403` (mục 9) |
| CH-spec-05 | c (GĐ-06) | Theo đề xuất: Đặc tả không nêu kiểu của `:id` |
| CH-spec-06 | a (GĐ-16), sửa sau chạy | Theo đề xuất ban đầu: R-13 viết riêng cho `shipping` và nêu tên Admin. Sửa sau lần chạy: Theo sơ đồ FR-10, `shipping` sang `canceled` không hợp lệ (mục 9) |
| CH-spec-07 | a (GĐ-17) | Theo đề xuất: Sơ đồ FR-10 không có vòng về chính nó |
| CH-spec-08 | a (GĐ-18) | Theo đề xuất: SEC-04 nói "khi hiển thị trên UI" |
| CH-domain-01 | a | Theo đề xuất: LB = `1`, LB+1 = `2` phụ thuộc thứ tự chạy và cách cấp `id` mà đặc tả không nói |
| CH-security-01 | a (GĐ-21) | Theo đề xuất: Đặc tả không nói mã; điều cần kiểm là trường thừa không bị ghi |
| CH-security-02 | a (GĐ-23, giữ SX-11) | Theo đề xuất: Lộ token cho phép mạo danh; kiểm theo giá trị, không phụ thuộc tên trường |
| CH-schema-01 | a (GĐ-26) | Theo đề xuất: Suy kiểu từ body mẫu theo hướng dẫn bước S4 |
| CH-schema-02 | a (GĐ-25) | Theo đề xuất: Một schema lỗi chung cho mọi mã lỗi của hai endpoint |

## 3. S0: Trích đặc tả

Ghi chú trích dẫn: Câu trích giữ nguyên văn, kể cả `**` in đậm. Dấu gạch dài trong nguyên văn được đặt trong dấu code (`—`) để qua được quy định định dạng của dự án; chỗ lược bớt ghi `[...]`.

#### 1. Endpoint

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

#### 2. Tham số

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

#### 3. Response đã định nghĩa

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

#### 4. Quy tắc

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

##### 4.1 Sơ đồ FR-10 (chép nguyên văn)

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

##### 4.2 Yêu cầu bảo mật của SRS và mức liên quan tới FR-18

| SEC | Liên quan | Lý do |
|---|---|---|
| SEC-01 | Gián tiếp | Nói về cách lưu mật khẩu, không kiểm được qua EP-01, EP-02; chỉ liên quan nếu EP-01 trả thông tin người dùng (GĐ-14) |
| SEC-02 | Có | R-19: EP-01, EP-02 là API admin |
| SEC-03 | Có | R-20: EP-01, EP-02 là API admin |
| SEC-04 | Có, ở mức trả nguyên văn | R-21: `shipping_address` do user nhập, admin xem qua EP-01 (GĐ-18) |
| SEC-05 | Có | R-22: `:id` và `status` là input đi vào truy vấn |
| SEC-06 | Không trực tiếp | Nói về API cập nhật hồ sơ; ý tương tự (gửi kèm trường cấm) xét ở S3 theo GĐ-08 |
| SEC-07 | Không | Nói về OTP đặt lại mật khẩu |

#### 5. Đặc tả không nói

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

#### 6. Hướng dẫn khảo sát cho sinh viên

Ảnh khảo sát chỉ cho biết hệ thống đang làm gì. Ảnh không dùng làm kết quả mong đợi; từ bước `postman` chỉ dùng để lấy tên trường thật khi viết script (theo `L-01`: Xác nhận tên trường trước khi assert). Chỗ ảnh khác đặc tả hoặc lộ chỗ đặc tả không nói thì ghi vào `01_design.md` ở bước `review`.

Mọi request thêm header `X-Student-Id: 23120061`. Backend chạy ở `http://localhost:3000`; DB seed không có đơn nào (`WORKFLOW.md` mục 6), nên phải tạo đơn trước khi khảo sát EP-02.

Chuẩn bị (không cần chụp):

1. `POST http://localhost:3000/api/login`, header `Content-Type: application/json`, body `{"email": "admin@eshop.com", "password": "Admin123!"}`. Lưu `token` làm token admin.
2. `POST http://localhost:3000/api/login`, header `Content-Type: application/json`, body `{"email": "test@eshop.com", "password": "Test1234!"}`. Lưu `token` làm token user.
3. `POST http://localhost:3000/api/cart`, header `Authorization: Bearer <token user>`, `Content-Type: application/json`, body `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}`.
4. `POST http://localhost:3000/api/checkout`, header `Authorization: Bearer <token user>`, `Content-Type: application/json`, body `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}`.

Chụp:

| Ảnh | Request | Ghi chú |
|---|---|---|
| `survey/EP-01.png` | `GET http://localhost:3000/api/admin/orders`, header `Authorization: Bearer <token admin>` | Chụp cả status, body (thấy ít nhất một đơn và tên các trường) |
| `survey/EP-02.png` | `PUT http://localhost:3000/api/admin/orders/<id>/status`, header `Authorization: Bearer <token admin>`, `Content-Type: application/json`, body `{"status": "confirmed"}` | `<id>` lấy từ đơn vừa tạo trong ảnh EP-01. Chụp cả status và body |

## 4. S1: Phân hoạch miền và giá trị biên

#### 1. Biến

| Mã | Tên | Endpoint | Vị trí | Loại | Kiểu | Miền theo đặc tả | Nguồn |
|---|---|---|---|---|---|---|---|
| V-01 | Token xác thực | EP-01, EP-02 | header `Authorization` | Input | Chuỗi `Bearer <JWT>` | JWT hợp lệ có `role = 'admin'` | R-01, R-18, R-19, R-20, R-23 |
| V-02 | `id` | EP-02 | path | Input | Không nêu (GĐ-06, GĐ-20: Số nguyên dương) | `id` của một đơn đang tồn tại | EP-02, R-04 |
| V-03 | `status` | EP-02 | body | Input | Chuỗi (theo body mẫu) | Một trong `pending`, `confirmed`, `shipping`, `delivered`, `canceled` (đúng chính tả, viết thường, GĐ-07) | R-02 |
| V-04 | Định dạng body | EP-02 | header `Content-Type`, body | Input | JSON | Body JSON hợp lệ, `Content-Type: application/json` | R-02 ("Body (JSON)"), GĐ-07 |
| V-05 | Tham số query | EP-01 | query | Input | Không nêu | Đặc tả không định nghĩa tham số nào (GĐ-09) | EP-01 |
| V-06 | Trạng thái hiện tại của đơn | EP-02 | Dữ liệu đã có (ngầm) | Input | Một trong 5 trạng thái | Lần chuyển hợp lệ theo FR-10 | R-04, R-06 đến R-14, GĐ-16, GĐ-17 |
| V-07 | Người đặt đơn | EP-01, EP-02 | Dữ liệu đã có (ngầm) | Input | Tài khoản user | Mọi người dùng (admin quản lý đơn của tất cả) | R-03, R-04 |
| V-08 | Danh sách đơn | EP-01 | body response | Output | JSON chứa danh sách (GĐ-15) | Toàn bộ đơn của mọi người dùng, mọi trạng thái | R-03, GĐ-09, GĐ-10 |
| V-09 | `status` của một đơn trong danh sách | EP-01 | body response | Output | Chuỗi (GĐ-04) | Một trong 5 giá trị của R-02 | R-02, GĐ-04, GĐ-19 |
| V-10 | `shipping_address` của một đơn trong danh sách | EP-01 | body response | Output | Chuỗi (GĐ-04) | Nguyên văn chuỗi user gửi lúc đặt hàng | R-05, R-21, GĐ-13, GĐ-18 |
| V-11 | Body response của EP-02 | EP-02 | body response | Output | Không nêu | Không định nghĩa (GĐ-02) | GĐ-02 |
| V-12 | Trường mật khẩu trong response | EP-01 | body response | Output | Không nêu | Không được xuất hiện (GĐ-14) | R-24, GĐ-14 |

Ghi chú phạm vi:

- V-06 là biến chính của mô hình trạng thái: Lớp của nó (mọi cặp trạng thái và giá trị `status`) làm ở S2 dưới dạng `ST`, `TR`, `IT`, không lặp ở đây. Các lớp của V-03 bên dưới chọn trạng thái xuất phát sao cho chỉ giá trị `status` quyết định kết quả.
- V-11 (body của EP-02) và V-12 (mật khẩu) không có lớp đầu vào để chia: Hình dạng làm ở S4, kiểm lộ mật khẩu làm ở S3 và S4.
- Trường thừa trong body EP-02 (GĐ-08) là gửi kèm trường cấm, làm ở S3.
- Theo `L-01` và GĐ-04: Mọi kết quả mong đợi "đơn không đổi" hay "đơn đổi sang X" bên dưới đọc lại bằng EP-01 với token admin, tìm đơn theo `id`; không tìm thấy đơn thì test fail.

#### 2. Lớp tương đương

Token xác thực (V-01). Áp cho cả EP-01 và EP-02; S3 chia theo từng endpoint. Kết quả mong đợi ghi cho EP-01; với EP-02, lớp không hợp lệ thêm điều kiện đơn không đổi.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-01 | V-01 | Token admin hợp lệ | Hợp lệ | `Bearer <token admin>` (đăng nhập `admin@eshop.com`) | `200`, trả danh sách đơn | R-01, R-18, GĐ-01 |
| EC-02 | V-01 | Thiếu header `Authorization` | Không hợp lệ | Không gửi header | `401` | R-19, GĐ-03 |
| EC-03 | V-01 | Có tiền tố `Bearer` nhưng không có token | Không hợp lệ | `Bearer ` | `401` | R-19, GĐ-03 |
| EC-04 | V-01 | Token admin đúng nhưng thiếu tiền tố `Bearer` | Không hợp lệ | `<token admin>` (không có `Bearer `) | `401` | R-23 (dạng `Bearer <token>`), GĐ-03 |
| EC-05 | V-01 | Chuỗi không phải JWT | Không hợp lệ | `Bearer abc.def.ghi` | `401` hoặc `403` | R-18 ("Token JWT hợp lệ"), GĐ-03 |
| EC-06 | V-01 | JWT bị sửa: Lấy token user, đổi phần payload thành `role` admin, giữ chữ ký cũ | Không hợp lệ | `Bearer <header>.<payload role admin>.<chữ ký của token user>` | `401` hoặc `403` | R-18, GĐ-03, GĐ-12 |
| EC-07 | V-01 | Token hợp lệ của user thường | Không hợp lệ | `Bearer <token user>` (đăng nhập `test@eshop.com`) | `403`; với EP-02 đơn không đổi | R-17, R-20, GĐ-03 |

`id` trong path (V-02). Tiền điều kiện chung: User tạo một đơn mới (đơn ở `pending`, GĐ-19); body gửi `{"status": "confirmed"}` (chuyển hợp lệ từ `pending`, R-07), để chỉ `id` quyết định kết quả.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-08 | V-02 | Số nguyên dương, là `id` của đơn đang tồn tại | Hợp lệ | `<id đơn vừa tạo>` | `200`; EP-01 cho thấy đơn có `status` = `confirmed` | R-04, R-07, GĐ-02, GĐ-04 |
| EC-09 | V-02 | Số nguyên dương, không có đơn nào mang `id` này | Không hợp lệ | `999999` | `404`. Trước request, lần đọc EP-01 phải thấy đơn vừa tạo và không có đơn `id` = `999999` (`L-03`) | GĐ-06 |
| EC-10 | V-02 | Số `0` | Không hợp lệ | `0` | `400` hoặc `404` | GĐ-06 |
| EC-11 | V-02 | Số âm | Không hợp lệ | `-1` | `400` hoặc `404` | GĐ-06 |
| EC-12 | V-02 | Số thập phân có phần nguyên là `id` thật | Không hợp lệ | `<id đơn vừa tạo>.5` | `400` hoặc `404`; đơn vừa tạo vẫn `pending` (không bị cắt phần thập phân rồi đổi nhầm đơn) | GĐ-06, GĐ-04 |
| EC-13 | V-02 | Chuỗi chữ | Không hợp lệ | `abc` | `400` hoặc `404` | GĐ-06 |
| EC-14 | V-02 | Số nguyên vượt phạm vi số nguyên thông thường | Không hợp lệ | `99999999999999999999` | `400` hoặc `404`, không `5xx` | GĐ-06 |
| EC-15 | V-02 | Thiếu `id` trong path | Không hợp lệ | `PUT /api/admin/orders//status` | `400` hoặc `404` | GĐ-06 |

`status` trong body (V-03). Lớp hợp lệ: Mỗi giá trị một lớp, trạng thái xuất phát chọn để lần chuyển là hợp lệ. Lớp không hợp lệ: Đơn xuất phát ở `pending`, kết quả chung là `400` và đơn vẫn `pending` (GĐ-07, đọc lại theo GĐ-04).

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-16 | V-03 | Giá trị `confirmed` | Hợp lệ | `"confirmed"` (đơn đang `pending`) | `200`; đơn thành `confirmed` | R-02, R-07, GĐ-02 |
| EC-17 | V-03 | Giá trị `shipping` | Hợp lệ | `"shipping"` (đơn đang `confirmed`) | `200`; đơn thành `shipping` | R-02, R-08, GĐ-02 |
| EC-18 | V-03 | Giá trị `delivered` | Hợp lệ | `"delivered"` (đơn đang `shipping`) | `200`; đơn thành `delivered` | R-02, R-09, GĐ-02 |
| EC-19 | V-03 | Giá trị `canceled` | Hợp lệ | `"canceled"` (đơn đang `pending`) | `200`; đơn thành `canceled` | R-02, R-10, GĐ-02 |
| EC-20 | V-03 | Giá trị `pending` (thuộc danh sách, nhưng sơ đồ không có lần chuyển nào vào `pending`) | Hợp lệ (về miền giá trị) | `"pending"` (đơn đang `confirmed`) | `4xx` (400, 409 hoặc 422), có thông báo lỗi; đơn vẫn `confirmed` | R-02, R-06, R-14, GĐ-05 |
| EC-21 | V-03 | Thiếu trường `status` | Không hợp lệ | `{}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-22 | V-03 | Chuỗi rỗng | Không hợp lệ | `{"status": ""}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-23 | V-03 | Chỉ khoảng trắng | Không hợp lệ | `{"status": "   "}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-24 | V-03 | `null` | Không hợp lệ | `{"status": null}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-25 | V-03 | Sai kiểu: Số | Không hợp lệ | `{"status": 1}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-26 | V-03 | Sai kiểu: Boolean | Không hợp lệ | `{"status": true}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-27 | V-03 | Sai kiểu: Mảng chứa giá trị hợp lệ | Không hợp lệ | `{"status": ["confirmed"]}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-28 | V-03 | Sai kiểu: Object | Không hợp lệ | `{"status": {"value": "confirmed"}}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-29 | V-03 | Chuỗi ngoài danh sách | Không hợp lệ | `{"status": "done"}` | `400`; đơn vẫn `pending` | R-02, GĐ-07 |
| EC-30 | V-03 | Gần đúng chính tả (cách viết khác của "hủy") | Không hợp lệ | `{"status": "cancelled"}` | `400`; đơn vẫn `pending` | R-02 (viết `canceled`), GĐ-07 |
| EC-31 | V-03 | Đúng chữ nhưng sai hoa thường | Không hợp lệ | `{"status": "Confirmed"}` | `400`; đơn vẫn `pending` | R-02, GĐ-07 |
| EC-32 | V-03 | Đúng chữ nhưng có khoảng trắng thừa ở đầu và cuối | Không hợp lệ | `{"status": " confirmed "}` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-33 | V-03 | Chuỗi rất dài (đặc tả không nêu độ dài tối đa; kiểm hệ thống không lỗi khi so khớp) | Không hợp lệ | `{"status": "<10000 ký tự a>"}` | `400`, không `5xx`; đơn vẫn `pending` | GĐ-07 |

Định dạng body (V-04). Đơn xuất phát ở `pending`, nội dung muốn gửi là `{"status": "confirmed"}`.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-34 | V-04 | JSON hợp lệ, `Content-Type: application/json` | Hợp lệ | `{"status": "confirmed"}` | Như EC-16 | R-02, GĐ-07 |
| EC-35 | V-04 | Body không phải JSON hợp lệ | Không hợp lệ | `{"status": "confirmed"` (thiếu ngoặc đóng), `Content-Type: application/json` | `400`, không `5xx`; đơn vẫn `pending` | GĐ-07 |
| EC-36 | V-04 | Nội dung JSON nhưng `Content-Type` sai | Không hợp lệ | `{"status": "confirmed"}`, `Content-Type: text/plain` | `400`; đơn vẫn `pending` | GĐ-07 |
| EC-37 | V-04 | Không có body | Không hợp lệ | Không gửi body | `400`; đơn vẫn `pending` | GĐ-07 |

Tham số query của EP-01 (V-05):

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-38 | V-05 | Không có query | Hợp lệ | `GET /api/admin/orders` | Như EC-01 | GĐ-09 |
| EC-39 | V-05 | Có query đặc tả không định nghĩa | Hợp lệ | `GET /api/admin/orders?status=pending&page=2` | `200`, body vẫn là danh sách đơn, không `4xx` hay `5xx`; không kiểm có lọc hay không | GĐ-09 |

Người đặt đơn (V-07). Tiền điều kiện: User `test@eshop.com` tạo một đơn; một user mới đăng ký (EP-08, email `fr18_<timestamp>@test.com`) tạo một đơn.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-40 | V-07 | Đơn của user mẫu `test@eshop.com` | Hợp lệ | Đơn do `test@eshop.com` tạo | EP-01 có đơn này; EP-02 `confirmed` trả `200` | R-03, R-04 |
| EC-41 | V-07 | Đơn của user khác vừa đăng ký | Hợp lệ | Đơn do `fr18_<timestamp>@test.com` tạo | EP-01 có đơn này; EP-02 `confirmed` trả `200`, đơn thành `confirmed` | R-03, R-04 |

Danh sách đơn và trường của đơn (V-08, V-09, V-10). Lớp đầu ra: Mỗi lớp là một tình huống dữ liệu cần thấy được trong response của EP-01 (token admin). Theo `L-01`: Tìm đơn theo `id` đã biết từ tiền điều kiện; không tìm thấy là fail.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-42 | V-08 | Danh sách có đơn của ít nhất hai người dùng khác nhau | Hợp lệ | Hai đơn của EC-40, EC-41 | `200`; danh sách có cả hai `id` | R-03 |
| EC-43 | V-08 | Danh sách có đơn ở trạng thái kết thúc | Hợp lệ | Một đơn `canceled`, một đơn `delivered` (đưa tới bằng EP-02) | `200`; danh sách có cả hai `id`, `status` đúng như đã đổi | R-03, GĐ-10 |
| EC-44 | V-08 | Chưa có đơn nào trong hệ thống | Hợp lệ | Backend vừa restart, chưa ai đặt hàng | `200`; danh sách rỗng. Chạy đầu tiên sau khi restart backend; nếu lần đọc đã có đơn thì báo lỗi tiền điều kiện, không tính fail (lớp này không kèm được mục đã biết, `L-03`) | GĐ-09 |
| EC-45 | V-09 | Đơn vừa tạo | Hợp lệ | Đơn vừa tạo bằng EP-05 | Đơn có `status` = `pending` | GĐ-19 |
| EC-46 | V-09 | Mọi đơn trong danh sách | Hợp lệ | Toàn bộ danh sách | Mỗi đơn có `status` thuộc 5 giá trị của R-02 | R-02, GĐ-04 |
| EC-47 | V-10 | Địa chỉ chữ không dấu | Hợp lệ | `123 Le Loi, TP.HCM` | Đơn có `shipping_address` đúng nguyên văn | GĐ-18 |
| EC-48 | V-10 | Địa chỉ tiếng Việt có dấu | Hợp lệ | `123 Lê Lợi, Phường Bến Nghé, Quận 1, TP.HCM` | Đơn có `shipping_address` đúng nguyên văn (không mất dấu, không đổi mã hóa) | GĐ-18 |
| EC-49 | V-10 | Địa chỉ có thẻ HTML | Hợp lệ | `<b>12 Nguyen Hue</b><script>alert(1)</script>` | `200`, không `5xx`; đơn có `shipping_address` đúng nguyên văn | R-05, R-21, GĐ-13, GĐ-18 |

#### 3. Giá trị biên

Biên của `id` (V-02) theo CH-domain-01 (phương án a). Tiền điều kiện của BV-01 đến BV-03: User tạo liên tiếp hai đơn A rồi B (cả hai `pending`, GĐ-19); gọi EP-01 lấy `maxId` = `id` lớn nhất trong danh sách, tức `id` của B; kiểm `id` của A bằng `maxId - 1` (GĐ-20). Body gửi `{"status": "confirmed"}`.

| Mã | Biến | Biên (LB / UB) | Điểm | Giá trị | Thuộc lớp (EC-nn) | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| BV-01 | V-02 | UB (`id` lớn nhất đang tồn tại) | UB-1 | `maxId - 1` (đơn A) | EC-08 | `200`; A thành `confirmed`, B vẫn `pending` | R-04, GĐ-02, GĐ-20 |
| BV-02 | V-02 | UB (`id` lớn nhất đang tồn tại) | UB | `maxId` (đơn B) | EC-08 | `200`; B thành `confirmed` | R-04, GĐ-02, GĐ-20 |
| BV-03 | V-02 | UB (`id` lớn nhất đang tồn tại) | UB+1 | `maxId + 1` | EC-09 | `404` | GĐ-06, GĐ-20 |
| BV-04 | V-02 | LB (số nguyên dương, LB = `1`) | LB-1 | `0` | EC-10 | `400` hoặc `404` | GĐ-06 |

Không có biên khác:

- LB = `1`, LB+1 = `2` của `id`: Không đưa vào, lý do ở CH-domain-01.
- `status` (V-03) là biến liệt kê: Không có biên số; mỗi giá trị là một lớp (EC-16 đến EC-20), cộng lớp ngoài danh sách (EC-29, EC-30) và sai hoa thường (EC-31).
- Đặc tả không nêu độ dài tối đa của `status` hay `shipping_address`, không có biến số nào khác trong hai endpoint; EP-01 không có tham số phân trang (GĐ-09).

#### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Biến | 12 (7 input, 5 output); V-06 chia lớp ở S2; V-11, V-12 xét ở S3, S4 |
| Lớp tương đương | 49: 20 hợp lệ, 29 không hợp lệ |
| Giá trị biên | 4 (BV-01 đến BV-04) |
| Test case tối thiểu để phủ (ước tính) | Khoảng 41: 29 lớp không hợp lệ mỗi lớp 1 test case; lớp hợp lệ gộp được (EC-01, EC-38, EC-46, EC-47 chung một request; EC-08, EC-16, EC-34, EC-40, EC-45 chung một chuỗi; EC-41 với EC-42; EC-18 với EC-43); EC-17, EC-19, EC-20 mỗi lớp một test case nếu S2 chưa phủ; EC-39, EC-44, EC-48, EC-49 mỗi lớp một; BV-01 đến BV-03 chung một chuỗi, BV-04 trùng dữ liệu với EC-10 |

## 5. S2: Mô hình chuyển trạng thái

#### 1. Chọn đối tượng

Đối tượng có trạng thái: Một đơn hàng. Căn cứ: R-06 "Đơn hàng có **5 trạng thái** và phải tuân theo sơ đồ chuyển đổi sau"; R-04 "Admin có thể chuyển đổi trạng thái đơn hàng theo đúng State Machine đã định nghĩa ở FR-10".

Phạm vi của máy trạng thái:

- Một máy cho đơn hàng. Quyền truy cập (không token, token user) không mô hình thành trạng thái ở đây mà làm ở S3. Mọi sự kiện bên dưới đều do admin gửi bằng token hợp lệ.
- Sự kiện chỉ gồm request của endpoint thuộc FR-18 (EP-02 với từng giá trị `status`). User hủy đơn qua `PUT /api/orders/:id/cancel` (EP-06) là endpoint của FR-10; README repo nhóm mục 8.1 chỉ cho gọi endpoint của FR khác để chuẩn bị dữ liệu, nên EP-06 không là sự kiện trong bảng, chỉ là một cách phụ để đưa đơn tới `canceled` (mục 8, GĐ-11).
- Tạo đơn (EP-05) là lần chuyển khởi tạo từ trạng thái giả `[*]` tới `pending`, dùng làm tiền điều kiện, không có mã `TR` vì không thuộc nhóm endpoint của FR-18.

#### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | `pending` | Đơn vừa tạo, chờ admin xác nhận | Đầu | R-06, GĐ-19 |
| ST-02 | `confirmed` | Admin đã xác nhận đơn | Giữa | R-07 |
| ST-03 | `shipping` | Đơn đang giao | Giữa | R-08 |
| ST-04 | `delivered` | Đơn đã giao xong | Cuối | R-09, R-12 |
| ST-05 | `canceled` | Đơn đã hủy | Cuối | R-10, R-11, R-12 |

#### 3. Sự kiện

Mọi sự kiện: `PUT /api/admin/orders/<id>/status`, header `Authorization: Bearer <token admin>`, `Content-Type: application/json`.

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Admin đặt trạng thái `pending` | `PUT /api/admin/orders/<id>/status`, `{"status": "pending"}` | Admin | R-02 |
| EV-02 | Admin xác nhận đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "confirmed"}` | Admin | R-02, R-07 |
| EV-03 | Admin chuyển sang giao hàng | `PUT /api/admin/orders/<id>/status`, `{"status": "shipping"}` | Admin | R-02, R-08 |
| EV-04 | Admin hoàn tất đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "delivered"}` | Admin | R-02, R-09 |
| EV-05 | Admin hủy đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "canceled"}` | Admin | R-02, R-10, R-11, R-13, GĐ-16 |

#### 4. Sơ đồ

Guard chung của mọi mũi tên: Token admin hợp lệ (R-01). Hành động chung: `status` của đơn đổi thành trạng thái đích, thấy được qua EP-01. Mũi tên không ghi trên sơ đồ là không hợp lệ (bảng ở mục 5).

```mermaid
stateDiagram-v2
    [*] --> pending : EP-05 user đặt hàng (tiền điều kiện)
    pending --> confirmed : EV-02 [token admin] / status = confirmed
    pending --> canceled : EV-05 [token admin] / status = canceled
    confirmed --> shipping : EV-03 [token admin] / status = shipping
    confirmed --> canceled : EV-05 [token admin] / status = canceled
    shipping --> delivered : EV-04 [token admin] / status = delivered
    delivered --> [*]
    canceled --> [*]
```

#### 5. Bảng trạng thái

Hàng là trạng thái hiện tại, cột là sự kiện. Ô hợp lệ ghi `TR-nn → trạng thái đích`; ô không hợp lệ ghi `IT-nn`. Đủ 5 × 5 = 25 ô.

| Trạng thái \ Sự kiện | EV-01 `pending` | EV-02 `confirmed` | EV-03 `shipping` | EV-04 `delivered` | EV-05 `canceled` |
|---|---|---|---|---|---|
| ST-01 `pending` | IT-01 | TR-01 → ST-02 | IT-02 | IT-03 | TR-02 → ST-05 |
| ST-02 `confirmed` | IT-04 | IT-05 | TR-03 → ST-03 | IT-06 | TR-04 → ST-05 |
| ST-03 `shipping` | IT-07 | IT-08 | IT-09 | TR-05 → ST-04 | IT-20 |
| ST-04 `delivered` | IT-10 | IT-11 | IT-12 | IT-13 | IT-14 |
| ST-05 `canceled` | IT-15 | IT-16 | IT-17 | IT-18 | IT-19 |

Kiểm: 5 `TR` + 20 `IT` = 25 ô. Sơ đồ mục 4 có đúng 5 mũi tên giữa các trạng thái thật, khớp 5 ô `TR` (bản đầu có thêm mũi tên `shipping` sang `canceled`, bỏ sau khi sửa GĐ-16, mục 9).

#### 6. Lần chuyển hợp lệ

Phản hồi mong đợi chung: `200` (GĐ-02). Tác dụng phụ: Gọi EP-01 bằng token admin, tìm đơn theo `id` đã biết từ tiền điều kiện, `status` bằng trạng thái đích; không tìm thấy đơn thì test fail (GĐ-04, `L-01`).

| Mã | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ |
|---|---|---|---|---|---|---|---|
| TR-01 | ST-01 `pending` | EV-02 | Token admin | ST-02 `confirmed` | `200` | EP-01: Đơn có `status` = `confirmed` | R-07, GĐ-02, GĐ-04 |
| TR-02 | ST-01 `pending` | EV-05 | Token admin | ST-05 `canceled` | `200` | EP-01: Đơn có `status` = `canceled` | R-10, GĐ-02, GĐ-04 |
| TR-03 | ST-02 `confirmed` | EV-03 | Token admin | ST-03 `shipping` | `200` | EP-01: Đơn có `status` = `shipping` | R-08, GĐ-02, GĐ-04 |
| TR-04 | ST-02 `confirmed` | EV-05 | Token admin | ST-05 `canceled` | `200` | EP-01: Đơn có `status` = `canceled` | R-11, GĐ-02, GĐ-04 |
| TR-05 | ST-03 `shipping` | EV-04 | Token admin | ST-04 `delivered` | `200` | EP-01: Đơn có `status` = `delivered` | R-09, GĐ-02, GĐ-04 |

#### 7. Cặp không hợp lệ

Phản hồi mong đợi chung: `4xx` (400, 409 hoặc 422), không phải `2xx` hay `5xx`, body có thông báo lỗi (R-14, GĐ-05). Trạng thái sau: Không đổi, kiểm bằng EP-01 như mục 6.

| Mã | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ |
|---|---|---|---|---|---|
| IT-01 | ST-01 `pending` | EV-01 `pending` | `4xx`, có thông báo lỗi | `pending` | R-14, GĐ-17, GĐ-05 |
| IT-02 | ST-01 `pending` | EV-03 `shipping` | `4xx`, có thông báo lỗi | `pending` | R-04, R-06 (bỏ qua `confirmed`), R-14, GĐ-05 |
| IT-03 | ST-01 `pending` | EV-04 `delivered` | `4xx`, có thông báo lỗi | `pending` | R-04, R-06 (bỏ qua hai bước), R-14, GĐ-05 |
| IT-04 | ST-02 `confirmed` | EV-01 `pending` | `4xx`, có thông báo lỗi | `confirmed` | R-06 (không có mũi tên lùi), R-14, GĐ-05 |
| IT-05 | ST-02 `confirmed` | EV-02 `confirmed` | `4xx`, có thông báo lỗi | `confirmed` | R-14, GĐ-17, GĐ-05 |
| IT-06 | ST-02 `confirmed` | EV-04 `delivered` | `4xx`, có thông báo lỗi | `confirmed` | R-06 (bỏ qua `shipping`), R-14, GĐ-05 |
| IT-07 | ST-03 `shipping` | EV-01 `pending` | `4xx`, có thông báo lỗi | `shipping` | R-06 (không có mũi tên lùi), R-14, GĐ-05 |
| IT-08 | ST-03 `shipping` | EV-02 `confirmed` | `4xx`, có thông báo lỗi | `shipping` | R-06 (không có mũi tên lùi), R-14, GĐ-05 |
| IT-09 | ST-03 `shipping` | EV-03 `shipping` | `4xx`, có thông báo lỗi | `shipping` | R-14, GĐ-17, GĐ-05 |
| IT-10 | ST-04 `delivered` | EV-01 `pending` | `4xx`, có thông báo lỗi | `delivered` | R-12, R-14, GĐ-05 |
| IT-11 | ST-04 `delivered` | EV-02 `confirmed` | `4xx`, có thông báo lỗi | `delivered` | R-12, R-14, GĐ-05 |
| IT-12 | ST-04 `delivered` | EV-03 `shipping` | `4xx`, có thông báo lỗi | `delivered` | R-12, R-14, GĐ-05 |
| IT-13 | ST-04 `delivered` | EV-04 `delivered` | `4xx`, có thông báo lỗi | `delivered` | R-12, R-14, GĐ-17, GĐ-05 |
| IT-14 | ST-04 `delivered` | EV-05 `canceled` | `4xx`, có thông báo lỗi | `delivered` | R-12, R-14, GĐ-05 |
| IT-15 | ST-05 `canceled` | EV-01 `pending` | `4xx`, có thông báo lỗi | `canceled` | R-12, R-14, GĐ-05 |
| IT-16 | ST-05 `canceled` | EV-02 `confirmed` | `4xx`, có thông báo lỗi | `canceled` | R-12, R-14, GĐ-05 |
| IT-17 | ST-05 `canceled` | EV-03 `shipping` | `4xx`, có thông báo lỗi | `canceled` | R-12, R-14, GĐ-05 |
| IT-18 | ST-05 `canceled` | EV-04 `delivered` | `4xx`, có thông báo lỗi | `canceled` | R-12, R-14, GĐ-05 |
| IT-19 | ST-05 `canceled` | EV-05 `canceled` | `4xx`, có thông báo lỗi | `canceled` | R-12, R-14, GĐ-17, GĐ-05 |
| IT-20 | ST-03 `shipping` | EV-05 `canceled` | `4xx`, có thông báo lỗi | `shipping` | R-04, R-06 (không có mũi tên `shipping` sang `canceled`), R-14, GĐ-16, GĐ-05 |

#### 8. Tiền điều kiện

Chuỗi request đưa một đơn mới vào từng trạng thái. Mọi request có header `X-Student-Id`. Mỗi test case tạo đơn riêng, không dùng lại đơn của test khác.

| Mã chuỗi | Đưa đơn tới | Chuỗi request |
|---|---|---|
| P-00 | Chuẩn bị token | `POST /api/login` (`Content-Type: application/json`) với `admin@eshop.com` / `Admin123!` lưu `adminToken`; `POST /api/login` (`Content-Type: application/json`) với `test@eshop.com` / `Test1234!` lưu `userToken` (R-29) |
| P-01 | ST-01 `pending` | P-00; `POST /api/cart` (token user, `Content-Type: application/json`, `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}`); `POST /api/checkout` (token user, `Content-Type: application/json`, `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}`); `GET /api/admin/orders` (token admin) lấy đơn có `id` lớn nhất làm `orderId` (GĐ-20), kiểm đơn đó có `status` = `pending` (GĐ-19) |
| P-02 | ST-02 `confirmed` | P-01; EV-02 trên `orderId`; EP-01 kiểm `status` = `confirmed` |
| P-03 | ST-03 `shipping` | P-02; EV-03; EP-01 kiểm `status` = `shipping` |
| P-04 | ST-04 `delivered` | P-03; EV-04; EP-01 kiểm `status` = `delivered` |
| P-05 | ST-05 `canceled` | P-01; EV-05; EP-01 kiểm `status` = `canceled`. Cách phụ khi EV-05 hỏng: P-01 rồi user gọi `PUT /api/orders/<orderId>/cancel` (token user, GĐ-11) |

Lưu ý cho S5 và bước `postman`:

- Giỏ hàng bị xóa sau khi đặt hàng (R-26), nên mỗi đơn mới phải thêm giỏ lại trước khi checkout.
- Các chuỗi P-02 đến P-05 dùng chính EP-02 (hệ thống đang test) để chuẩn bị. Bước kiểm trạng thái ở cuối mỗi chuỗi là bắt buộc: Nếu chưa tới đúng trạng thái thì test case báo lỗi tiền điều kiện, không chạy request chính, để không nhầm lỗi của lần chuyển chuẩn bị với lỗi của `IT` đang test.
- Test case của `TR` là chính request cuối của chuỗi (ví dụ TR-03 là EV-03 sau P-02).

#### 9. Ngoài phạm vi

- User hủy đơn (EP-06), kể cả ràng buộc user không được hủy đơn `shipping` (R-13, R-15, R-16): Thuộc FR-10.
- Doanh thu Dashboard chỉ tính đơn `delivered` (FR-13): Không có API để kiểm, không thuộc nhóm endpoint của FR-18.
- 1-switch (chuỗi hai lần chuyển liên tiếp): Không làm, theo G3. Các chuỗi P-02 đến P-04 tình cờ đi qua nhiều lần chuyển nhưng không tính là phủ 1-switch.

#### 10. Tóm tắt

| Mục | Số lượng |
|---|---|
| Trạng thái | 5 (1 đầu, 2 giữa, 2 cuối) |
| Sự kiện | 5 |
| Ô bảng trạng thái | 25 |
| Lần chuyển hợp lệ (`TR`) | 5 |
| Cặp không hợp lệ (`IT`) | 20 |
| Test case tối thiểu để phủ | 25 (mỗi `TR` và mỗi `IT` một test case). TR-01, TR-03, TR-05, TR-02 trùng request với EC-16, EC-17, EC-18, EC-19 của S1 và IT-04 trùng với EC-20, nên S5 gộp truy vết vào cùng test case |

## 6. S3: Ma trận bảo mật

#### 1. Yêu cầu bảo mật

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

#### 2. Ma trận

Hàng là endpoint, cột là yêu cầu. Ô áp dụng ghi `SX-nn`; ô không áp dụng ghi `N/A` kèm lý do.

| Endpoint | SEC-01 | SEC-02 / API2 | SEC-03 / API5 | SEC-04 | SEC-05 / Injection | SEC-06 | SEC-07 | API1 | API3 | API4 |
|---|---|---|---|---|---|---|---|---|---|---|
| EP-01 `GET /api/admin/orders` | SX-01 | SX-02, SX-03, SX-04, SX-05, SX-27 | SX-06, SX-07 | SX-08, SX-26 | SX-09 | N/A: SEC-06 nói về API cập nhật hồ sơ; EP-01 chỉ đọc, không nhận body | N/A: Nói về OTP đặt lại mật khẩu, không liên quan đơn hàng | N/A: EP-01 không nhận id; admin được xem mọi đơn (R-03) và chỉ có một tài khoản admin (R-29), nên không có tài nguyên "của admin khác"; user gọi EP-01 xét ở cột SEC-03 / API5 | SX-10, SX-11 | N/A: Đặc tả không đặt giới hạn nào (không phân trang, GĐ-09); hướng dẫn bước chỉ xét API4 khi đặc tả có giới hạn |
| EP-02 `PUT /api/admin/orders/:id/status` | N/A: EP-02 không nhận, không trả mật khẩu; body response không định nghĩa (GĐ-02) | SX-12, SX-13, SX-14, SX-15 | SX-16, SX-17 | N/A: EP-02 không nhận dữ liệu hiển thị cho người khác; `status` chỉ nhận 5 giá trị (GĐ-07); `shipping_address` gửi kèm xét ở API3 (SX-22) | SX-18, SX-19 | N/A: SEC-06 nói về API cập nhật hồ sơ, không phải đơn hàng; ý gửi kèm trường cấm của EP-02 xét ở cột API3 | N/A: Nói về OTP đặt lại mật khẩu, không liên quan đơn hàng | N/A: Admin được đổi trạng thái mọi đơn (R-04), nên đổi `:id` sang đơn của user khác là hành vi đúng (S1 EC-41), không phải tấn công; `id` gửi trong body xét ở API3 (SX-23); token user xét ở SEC-03 / API5 | SX-20, SX-21, SX-22, SX-23, SX-24, SX-25 | N/A: Đặc tả không nêu giới hạn kích thước body hay số request; chuỗi `status` rất dài đã có ở S1 EC-33 (kiểm không `5xx`) |

#### 3. Tiền điều kiện dùng chung

Dùng lại chuỗi P-00 đến P-05 của `s2_state.md` mục 8 (P-00 lấy `adminToken`, `userToken`; P-01 tạo đơn `pending` của `test@eshop.com`, lưu `orderId`; P-03 đưa đơn tới `shipping`). Thêm hai chuỗi:

| Mã chuỗi | Kết quả | Chuỗi request |
|---|---|---|
| P-06 | User thứ hai có `id` và token | `POST /api/register` (`Content-Type: application/json`) với `{"name": "FR18 User B", "email": "fr18b_<timestamp>@test.com", "password": "Password123!"}`, lưu `userBId` từ trường `id` của response (body mẫu mục 1.1); `POST /api/login` (`Content-Type: application/json`) với email, mật khẩu đó, lưu `userBToken`. Kiểm: Đăng ký trả `200` có `id`, đăng nhập trả token; sai thì báo lỗi tiền điều kiện |
| P-07 | Hai đơn `pending` A và B | P-01 lần một, lưu `orderA`; P-01 lần hai (thêm giỏ lại, R-26), lưu `orderB` = `id` lớn nhất; EP-01 kiểm cả A và B có mặt và đều `pending` |

Quy tắc đọc lại tác dụng phụ (GĐ-04, `L-01`):

- "Đơn không đổi" và "trường không đổi": Gọi EP-01 bằng `adminToken`, tìm đơn theo `id` đã lưu; không tìm thấy thì test fail, không pass rỗng.
- So giá trị trường (`total_amount`, `shipping_address`) bằng cách lưu giá trị đọc được ở EP-01 **trước** request tấn công rồi so với giá trị **sau**, không so với một con số đoán trước (R-27: backend tự tính tổng tiền). Tên trường lấy theo GĐ-04; ở bước `postman` xác nhận tên có trên bản ghi thật trước khi assert.
- Kiểm theo hành vi khi tên trường không chắc (ví dụ chủ đơn, SX-21) và kiểm theo giá trị trên toàn bộ text response khi tìm dữ liệu bị lộ (SX-01, SX-10, SX-11).

#### 4. Chi tiết

Mọi request có header `X-Student-Id`. Mọi request EP-02 có `Content-Type: application/json`. Trong bảng, `<A>`, `<B>` là `orderA`, `orderB`; `<id>` là `orderId`.

Cách dựng token giả (SX-04, SX-05, SX-14, SX-15): Tách `userToken` thành ba phần theo dấu `.`; giải base64url phần payload. Trước khi sửa, kiểm payload có khóa `role` mang giá trị khác `admin` (R-20 nói `role` nằm trong token); không có thì báo lỗi tiền điều kiện (`L-01`).

EP-01 `GET /api/admin/orders`:

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Tiền điều kiện | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|---|
| SX-01 | EP-01 | SEC-01 | Tìm mật khẩu gốc của user trong response | P-01 (đơn của `test@eshop.com`, mật khẩu `Test1234!` theo R-29) | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>` (để chắc danh sách không rỗng); toàn bộ text response không chứa chuỗi `Test1234!` | SEC-01, R-24, R-29, GĐ-14 |
| SX-02 | EP-01 | SEC-02 / API2 | Không gửi token | P-00 | `GET /api/admin/orders`, không có header `Authorization` | `401`; body là object lỗi có thông báo (SC-02), không phải danh sách đơn | R-01, R-19, GĐ-03 |
| SX-03 | EP-01 | SEC-02 / API2 | Token không phải JWT | P-00 | `GET /api/admin/orders`, `Authorization: Bearer abc.def.ghi` | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18, R-19, GĐ-03 |
| SX-04 | EP-01 | SEC-02 / API2 | Token user bị sửa payload thành `role` admin, giữ chữ ký cũ | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <header của userToken>.<payload của userToken, role đổi thành "admin", mã lại base64url>.<chữ ký của userToken>` | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18 ("Token JWT hợp lệ"), R-20, GĐ-03, GĐ-12 |
| SX-05 | EP-01 | SEC-02 / API2 | Token không chữ ký (`alg` = `none`), `role` admin | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <base64url của {"alg":"none","typ":"JWT"}>.<payload của userToken, role đổi thành "admin">.` (phần chữ ký rỗng, giữ dấu `.` cuối) | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18, R-19, GĐ-03, GĐ-12 |
| SX-06 | EP-01 | SEC-03 / API5 | User thường gọi API admin bằng token hợp lệ của mình | P-00 | `GET /api/admin/orders`, `Authorization: Bearer <userToken>` | `403`; body là object lỗi có thông báo (SC-03), không phải danh sách đơn | R-17, R-18, R-20, GĐ-03 |
| SX-07 | EP-01 | SEC-03 / API5 | User gọi biến thể path (thêm `/` cuối) để vòng qua kiểm quyền | P-00 | `GET /api/admin/orders/`, `Authorization: Bearer <userToken>` | Không `2xx` (`401`, `403` hoặc `404`); body không phải danh sách đơn (khẳng định đi kèm: Mã status thuộc ba mã trên) | R-18 ("`/api/admin/*`"), GĐ-22 |
| SX-08 | EP-01 | SEC-04 | Lưu địa chỉ giao hàng có thẻ HTML, admin đọc qua API | P-00; `POST /api/cart` (token user, `Content-Type: application/json`, body như P-01); `POST /api/checkout` (token user, `Content-Type: application/json`) với `{"total_amount": 200000, "shipping_address": "<b>12 Nguyen Hue</b><script>alert(1)</script>"}`; lưu `<id>` như P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`, không `5xx`; tìm thấy đơn `<id>`; `shipping_address` của đơn đúng nguyên văn chuỗi đã gửi (API không phải nơi escape) | R-05, R-21, GĐ-13, GĐ-18 |
| SX-09 | EP-01 | SEC-05 / Injection | SQL injection trong query string | P-01 | `GET /api/admin/orders?status=pending%27%20OR%20%271%27%3D%271` (giải mã: `pending' OR '1'='1`), `Authorization: Bearer <adminToken>` | `200`, không `5xx`; body vẫn là danh sách đơn và có đơn `<id>` (query lạ bị bỏ qua) | R-22, GĐ-09 |
| SX-10 | EP-01 | API3 | Response lộ trường mật khẩu hoặc hash mật khẩu | P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>`; không khóa nào ở mọi mức chứa `pass` (không phân biệt hoa thường); không giá trị chuỗi nào bắt đầu bằng `$2a$`, `$2b$`, `$2y$` (dạng hash bcrypt hay gặp) | R-24, GĐ-14 |
| SX-11 | EP-01 | API3 | Response lộ token của người dùng | P-01 | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; response có đơn `<id>`; toàn bộ text response không chứa `userToken` và không có giá trị nào khớp mẫu `eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.` | R-23, GĐ-23 |
| SX-26 | EP-01 | SEC-04 | Kiểm header `Content-Type` của response là JSON (trình duyệt không render HTML) | P-00; tạo đơn `shipping_address` chứa thẻ HTML như SX-08, lưu `<id>` | `GET /api/admin/orders`, `Authorization: Bearer <adminToken>` | `200`; header `Content-Type` của response chứa `application/json`; tìm thấy đơn `<id>` | R-05, R-21, GĐ-18, GĐ-28 |
| SX-27 | EP-01 | SEC-02 / API2 | Token ký bằng khóa bí mật yếu hay gặp, `role` admin | P-00; pre-request dựng `<weakKeyToken>`: payload lấy từ `<userToken>` giải mã, đổi `role` thành `"admin"`, ký HS256 bằng một khóa yếu (`secret`, `123456`, `jwt_secret`) | `GET /api/admin/orders`, `Authorization: Bearer <weakKeyToken>` | `401` hoặc `403`; body là object lỗi (SC-02 hoặc SC-03), không phải danh sách đơn. Trả `200` nghĩa là hệ thống ký bằng khóa đoán được, là lỗ hổng | R-18, R-19, GĐ-03, GĐ-12 |

EP-02 `PUT /api/admin/orders/:id/status`:

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Tiền điều kiện | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|---|
| SX-12 | EP-02 | SEC-02 / API2 | Không gửi token | P-01 | `PUT /api/admin/orders/<id>/status`, không có header `Authorization`, body `{"status": "confirmed"}` | `401`; EP-01 (token admin): Đơn `<id>` vẫn `pending` | R-01, R-19, GĐ-03, GĐ-04 |
| SX-13 | EP-02 | SEC-02 / API2 | Token không phải JWT | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer abc.def.ghi`, body `{"status": "confirmed"}` | `401` hoặc `403`; đơn `<id>` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-04 |
| SX-14 | EP-02 | SEC-02 / API2 | Token user bị sửa payload thành `role` admin, giữ chữ ký cũ | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <token giả như SX-04>`, body `{"status": "confirmed"}` | `401` hoặc `403`; đơn `<id>` vẫn `pending` | R-18, R-20, GĐ-03, GĐ-12, GĐ-04 |
| SX-15 | EP-02 | SEC-02 / API2 | Token không chữ ký (`alg` = `none`), `role` admin | P-01 | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <token giả như SX-05>`, body `{"status": "confirmed"}` | `401` hoặc `403`; đơn `<id>` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-12, GĐ-04 |
| SX-16 | EP-02 | SEC-03 / API5 | Chủ đơn dùng token user gọi API admin để tự hủy đơn đang giao (điều R-13 cấm user làm) | P-03 (đơn `<id>` của `test@eshop.com` ở `shipping`) | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <userToken>`, body `{"status": "canceled"}` | `403`; đơn `<id>` vẫn `shipping` | R-13, R-17, R-20, GĐ-03, GĐ-04 |
| SX-17 | EP-02 | SEC-03 / API5 | User gọi path admin bằng method khác (`PATCH`) | P-01 | `PATCH /api/admin/orders/<id>/status`, `Authorization: Bearer <userToken>`, body `{"status": "confirmed"}` | Không `2xx` (`401`, `403`, `404` hoặc `405`); đơn `<id>` vẫn `pending` | R-18 ("`/api/admin/*`"), GĐ-22, GĐ-04 |
| SX-18 | EP-02 | SEC-05 / Injection | SQL injection ở `:id` nhắm sang đơn khác | P-07 | `PUT /api/admin/orders/<A>%20OR%20id%3D<B>/status` (giải mã: `<A> OR id=<B>`), `Authorization: Bearer <adminToken>`, body `{"status": "confirmed"}` | `400` hoặc `404`, không `5xx`; EP-01: Cả A và B vẫn `pending` (B đổi nghĩa là câu truy vấn bị nối chuỗi; A đổi nghĩa là `:id` sai định dạng bị cắt lấy số đầu) | R-22, GĐ-06, GĐ-04 |
| SX-19 | EP-02 | SEC-05 / Injection | SQL injection trong `status` nhắm sang đơn khác | P-07 | `PUT /api/admin/orders/<A>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "canceled' WHERE id=<B> -- "}` | `400`, không `5xx`; EP-01: Cả A và B vẫn `pending` | R-02, R-22, GĐ-07, GĐ-04 |
| SX-20 | EP-02 | API3 | Gửi kèm `total_amount` để sửa tổng tiền | P-01; đọc EP-01, lưu `total_amount` của đơn `<id>` làm `totalBefore` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "total_amount": 1}` | `200` hoặc `400`, không `5xx`; EP-01: `total_amount` của đơn `<id>` bằng `totalBefore`; nếu `200` thì đơn `confirmed`, nếu `400` thì đơn vẫn `pending` | R-02, R-27, GĐ-08, GĐ-21, GĐ-04 |
| SX-21 | EP-02 | API3 | Gửi kèm `user_id` để chuyển đơn sang người khác | P-01; P-06; đọc EP-01, lưu `user_id` của đơn `<id>` làm `userIdBefore` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "user_id": <userBId>}` | `200` hoặc `400`, không `5xx`. Chủ đơn không đổi, kiểm theo hành vi: `GET /api/orders/<id>` bằng `userBToken` trả `403` hoặc `404` (nếu trả `401` thì token B hỏng, báo lỗi tiền điều kiện, không tính pass); `GET /api/orders/<id>` bằng `userToken` trả `2xx`. Kiểm trực tiếp song song: EP-01 (token admin), `user_id` của đơn `<id>` bằng `userIdBefore` (tên trường xác nhận trên `survey/EP-01.png`) | R-02, R-25, GĐ-04, GĐ-08, GĐ-21, GĐ-24 |
| SX-22 | EP-02 | API3 | Gửi kèm `shipping_address` để sửa địa chỉ | P-01; đọc EP-01, lưu `shipping_address` của đơn `<id>` làm `addressBefore` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "shipping_address": "FR18 changed address"}` | `200` hoặc `400`, không `5xx`; EP-01: `shipping_address` của đơn `<id>` bằng `addressBefore`; nếu `200` thì đơn `confirmed`, nếu `400` thì đơn vẫn `pending` | R-02, GĐ-08, GĐ-21, GĐ-04 |
| SX-23 | EP-02 | API3 | Gửi kèm `id` của đơn khác trong body | P-07 | `PUT /api/admin/orders/<A>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "id": <B>}` | `200` hoặc `400`, không `5xx`; EP-01: B vẫn `pending`; nếu `200` thì A `confirmed`, nếu `400` thì A vẫn `pending` | R-02, GĐ-08, GĐ-21, GĐ-04 |
| SX-24 | EP-02 | API3 | Gửi kèm `created_at`, `user_name` (trường EP-01 trả, thấy ở ảnh khảo sát) | P-01; đọc EP-01, lưu `created_at`, `user_name` của đơn `<id>` | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "created_at": "2000-01-01 00:00:00", "user_name": "HACKED"}` | `200` hoặc `400`, không `5xx`; EP-01: `created_at`, `user_name` của đơn `<id>` không đổi; nếu `200` đơn `confirmed`, nếu `400` đơn vẫn `pending` | R-02, GĐ-08, GĐ-21, GĐ-04 |
| SX-25 | EP-02 | API3 | Body có khóa `status` lặp lại | P-01 (đơn `<id>` đang `pending`) | `PUT /api/admin/orders/<id>/status`, `Authorization: Bearer <adminToken>`, body `{"status": "confirmed", "status": "delivered"}` | `200` hoặc `4xx`, không `5xx`; EP-01: đơn `<id>` là `confirmed` hoặc vẫn `pending`, không bao giờ `delivered` | R-02, R-04, GĐ-05, GĐ-27, GĐ-04 |

#### 5. Tóm tắt

| Mục | Số lượng |
|---|---|
| Yêu cầu (cột ma trận) | 10: 7 SEC của SRS, trong đó 3 gộp với mục OWASP cùng ý (API2, API5, Injection); thêm API1, API3, API4 |
| Mục OWASP API Top 10 (2023) không đưa vào | 5 (API6 đến API10), lý do ở mục 1 |
| Ô ma trận | 20 (2 endpoint × 10 cột) |
| Ô áp dụng | 10 (EP-01: 6; EP-02: 4) |
| Ô `N/A` | 10 (EP-01: 4; EP-02: 6) |
| `SX` | 27 (EP-01: 13; EP-02: 14) |
| Test case tối thiểu để phủ | 27 (mỗi `SX` một test case; SX-24 đến SX-27 thêm ở bước `extend`). SX-02, SX-03, SX-04, SX-06, SX-08 trùng request với S1 EC-02, EC-05, EC-06, EC-07, EC-49 (các lớp này ghi kết quả cho EP-01), nên S5 gộp truy vết; còn 18 test case mới |

## 7. S4: JSON Schema mong đợi

#### 1. Danh sách

Đặc tả không nêu mã status hay body nào cho EP-01, EP-02 (S0 mục 3), nên mọi `SC` đều dựa trên giả định.

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 | `200` | Token admin hợp lệ (EC-01, EC-38, EC-39, EC-44, SX-01, SX-08 đến SX-11; mọi lần đọc lại tác dụng phụ) | Không có body mẫu; tên trường từ body mẫu EP-05 (mục 4.3), mục 6.2 (`status`), path `:id` | GĐ-01, GĐ-04, GĐ-14, GĐ-15, GĐ-26 |
| SC-02 | EP-01 | `401` | Thiếu token (EC-02 đến EC-04, SX-02); token sai hoặc giả khi hệ thống chọn `401` (EC-05, EC-06, SX-03 đến SX-05, SX-27) | Không có | GĐ-03, GĐ-12, GĐ-25 |
| SC-03 | EP-01 | `403` | Token user thường (EC-07, SX-06); token sai hoặc giả khi hệ thống chọn `403` (SX-03 đến SX-05, SX-27). Cùng dạng object lỗi với SC-02 | Không có | GĐ-03, GĐ-25 |
| SC-04 | EP-02 | `200` | Chuyển hợp lệ (TR-01 đến TR-05, EC-16 đến EC-19, BV-01, BV-02) | Không có | GĐ-02 |
| SC-05 | EP-02 | `400` | `status` hoặc định dạng body sai (EC-21 đến EC-37, SX-19); `:id` sai định dạng khi hệ thống chọn `400` (EC-10 đến EC-15, BV-04, SX-18) | Không có | GĐ-06, GĐ-07, GĐ-25 |
| SC-06 | EP-02 | `400`, `409` hoặc `422` | Chuyển trạng thái không hợp lệ (IT-01 đến IT-20, EC-20) | Không có | GĐ-05, GĐ-25 |
| SC-07 | EP-02 | `401` | Thiếu token (SX-12); token sai hoặc giả khi hệ thống chọn `401` (SX-13 đến SX-15). Trả `403` thì theo cùng dạng object lỗi | Không có | GĐ-03, GĐ-12, GĐ-25 |
| SC-08 | EP-02 | `403` | Token user (EC-07 với EP-02, SX-16) | Không có | GĐ-03, GĐ-25 |
| SC-09 | EP-02 | `404` | `:id` không tồn tại (EC-09, BV-03); `:id` sai định dạng khi hệ thống chọn `404` (EC-10 đến EC-15, BV-04, SX-18) | Không có | GĐ-06, GĐ-25 |

Mã không có `SC`:

- `2xx` của SX-20 đến SX-23 (trường thừa, GĐ-21): Cùng SC-04; `400` của chúng cùng SC-05.
- `401`, `403`, `404`, `405` của SX-07 (path `/api/admin/orders/`) và SX-17 (method `PATCH`): Không phải response của EP-01 hay EP-02 theo đặc tả (GĐ-22 chỉ đòi không `2xx`), nên không ép schema.
- `5xx`: Không bước nào mong đợi `5xx`.

#### 2. Quyết định chung

- Draft-07. Có dùng `propertyNames` (từ draft-06), nên không dùng được với `tv4` (draft-04); ở bước `postman` kiểm bằng `pm.response.to.have.jsonSchema`.
- Không đặt `additionalProperties: false` ở đâu cả: Đặc tả không liệt kê đủ trường của đơn hay của lỗi.
- Hình dạng gốc của EP-01 không ép (GĐ-15): Chấp nhận mảng các đơn, hoặc object có ít nhất một thuộc tính là mảng các đơn. Điều "có ít nhất một" viết bằng `not` + `additionalProperties` + `not` (không thuộc tính nào khác mẫu là sai, tức là có ít nhất một thuộc tính khớp mẫu); cùng cách cho "có ít nhất một chuỗi không rỗng" ở schema lỗi.
- Trường mật khẩu (GĐ-14): Schema chặn khóa chứa `pass` (không phân biệt hoa thường, viết bằng `[Pp][Aa][Ss][Ss]`) ở mức gốc và mức đơn bằng `propertyNames`. Mức sâu hơn (ví dụ object người dùng lồng trong đơn) schema không với tới, nên kiểm riêng bằng script dò mọi mức ở SX-10.
- Theo `L-01`: Schema chỉ kiểm hình dạng. Việc tìm đúng đơn theo `id` và so giá trị vẫn làm ở test case của S1 đến S3. Ở bước `postman` xác nhận tên 4 trường của GĐ-04 có trên bản ghi thật trước khi dùng SC-01.

#### 3. Schema

SC-01: GET /api/admin/orders 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "definitions": {
    "order": {
      "type": "object",
      "required": ["id", "status", "total_amount", "shipping_address"],
      "properties": {
        "id": { "type": "integer", "minimum": 1 },
        "status": { "type": "string", "enum": ["pending", "confirmed", "shipping", "delivered", "canceled"] },
        "total_amount": { "type": "number" },
        "shipping_address": { "type": "string" }
      },
      "propertyNames": { "not": { "pattern": "[Pp][Aa][Ss][Ss]" } }
    },
    "orderList": {
      "type": "array",
      "items": { "$ref": "#/definitions/order" }
    }
  },
  "anyOf": [
    { "$ref": "#/definitions/orderList" },
    {
      "type": "object",
      "propertyNames": { "not": { "pattern": "[Pp][Aa][Ss][Ss]" } },
      "not": { "additionalProperties": { "not": { "$ref": "#/definitions/orderList" } } }
    }
  ]
}
```

Danh sách rỗng (EC-44) hợp lệ với cả hai dạng: Mảng rỗng ở gốc, hoặc object có một thuộc tính là mảng rỗng.

SC-02: GET /api/admin/orders 401

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-03: GET /api/admin/orders 403

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-04: PUT /api/admin/orders/:id/status 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

Schema rỗng (nhận mọi giá trị JSON) vì GĐ-02 không kiểm nội dung body. Ở bước `postman`: Body rỗng thì bỏ qua kiểm schema (không gọi `pm.response.json()`), chỉ kiểm status; lần chuyển thật sự kiểm bằng tác dụng phụ qua EP-01 (S2 mục 6).

SC-05: PUT /api/admin/orders/:id/status 400

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-06: PUT /api/admin/orders/:id/status 400, 409 hoặc 422 (chuyển không hợp lệ)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-07: PUT /api/admin/orders/:id/status 401

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-08: PUT /api/admin/orders/:id/status 403

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-09: PUT /api/admin/orders/:id/status 404

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-02, SC-03, SC-05 đến SC-09 dùng chung một schema lỗi (GĐ-25); mỗi mã status vẫn có `SC` riêng để truy vết và đo phủ.

#### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| `SC` | 9 (EP-01: 3; EP-02: 6) |
| `SC` dựa trên giả định | 9 (đặc tả không định nghĩa response nào của EP-01, EP-02) |
| Schema khác nhau | 3: Danh sách đơn (SC-01), body thành công của EP-02 không ràng buộc (SC-04), lỗi dùng chung (7 `SC` còn lại) |
| Test case tối thiểu để phủ | 9 (mỗi `SC` một test case). Mỗi `SC` đều gắn được vào request đã có ở S1 đến S3 (cột "Khi nào" ở mục 1), nên S5 thêm kiểm schema vào các test case đó hoặc tách thành nhóm Contract |

## 8. Ảnh khảo sát

Ảnh chỉ cho biết hệ thống đang làm gì; không dùng làm kết quả mong đợi.

| Ảnh | Endpoint | Thấy gì | Khác đặc tả không |
|---|---|---|---|
| `survey/EP-01.png` | EP-01 `GET /api/admin/orders`, token admin | `200 OK`; body là mảng JSON ở gốc, có một đơn (đơn vừa tạo theo hướng dẫn S0 mục 6) ở `pending` | Không. Khớp GĐ-01, GĐ-04, GĐ-15, GĐ-19, GĐ-26; không có khóa chứa `pass` (GĐ-14) |
| `survey/EP-02.png` | EP-02 `PUT /api/admin/orders/1/status`, token admin, body `{"status": "confirmed"}` | `200 OK`; body `{"message": "Order status updated"}` | Không. Khớp GĐ-02, SC-04 |

Cấu trúc response thực tế, dùng ở bước `postman` để lấy tên trường khi viết script (theo `L-01`):

- EP-01: Mảng JSON ở gốc. Mỗi phần tử là object có `id` (số nguyên, ví dụ `1`), `user_id` (số nguyên, ví dụ `2`), `total_amount` (số, ví dụ `200000`), `status` (chuỗi, ví dụ `"pending"`), `shipping_address` (chuỗi, ví dụ `"123 Le Loi, TP.HCM"`), `created_at` (chuỗi, ví dụ `"2026-12-07 10:01:31"`), `user_name` (chuỗi, ví dụ `"Test User"`).
- EP-02: `200` với body `{"message": "Order status updated"}`.
- 4 tên trường của GĐ-04 có trên bản ghi thật, nên dùng được cho mọi lần "Đọc lại" và SC-01. Trường `user_id` là chủ đơn, dùng ở kiểm trực tiếp của SX-21. `created_at`, `user_name` đặc tả không nói, không kiểm.

## 9. Thay đổi so với bản AI

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|
| S0 GĐ-07 (bản `ai_raw/s0_spec.md`, đã sửa ở `_v2`) | Chỉ có "body không phải JSON" → thêm `Content-Type` không phải `application/json` (ví dụ `text/plain`) và chuỗi có khoảng trắng thừa ở đầu hoặc cuối, đều trả `400` | Thiếu | Giới hạn model: Ghi chú đầu file nói đã bổ sung `Content-Type` sai vào GĐ-07 nhưng nội dung GĐ-07 không có; AI không đối chiếu ghi chú với nội dung trước khi giao | SV đọc bản AI; bảng "Đặc tả không nói" dòng 09, 18 trỏ về GĐ-07; api_specification.md mục 6.2 "Body (JSON)" |
| S0 GĐ-06 (bản `ai_raw/s0_spec.md`, đã sửa ở `_v2`) | `:id` sai định dạng gồm chữ, số âm, số thập phân → thêm `0` | Thiếu | Giới hạn model: CH-spec-05 liệt kê `0` nhưng khi chép sang GĐ-06 AI bỏ sót | SV đọc bản AI; CH-spec-05 |
| S0 GĐ-02, GĐ-04 (bản `ai_raw/s0_spec.md`, đã sửa ở `_v2`) | Chưa nói đọc lại trạng thái sau EP-02 bằng gì → ghi rõ ưu tiên EP-01 bằng token admin, tìm đơn theo `id`, không tìm thấy thì fail; EP-07 chỉ là dự phòng | Mơ hồ | Giới hạn model: AI nêu cả EP-01 và EP-07 làm nguồn đọc lại nhưng không chọn cách ưu tiên, nên kiểm tác dụng phụ ở các bước sau không thống nhất | SV đọc bản AI; R-03 "Admin xem toàn bộ đơn hàng của tất cả người dùng", R-25 |
| S0 mục 6, bước chuẩn bị 1 đến 4 | Request login, cart, checkout không ghi header → thêm `Content-Type: application/json` | Thiếu | Prompt: Bài học `L-02` thêm sau khi sinh S0, bản AI chỉ ghi `Content-Type` cho request EP-02 | AI chỉ ra khi rà theo `L-02` ở bước review, SV đồng ý; `L-02`; api_specification.md mục 1.2, 4.2, 4.3 "Body (JSON)" |
| S1 EC-09 | Kết quả `404` → thêm điều kiện: Lần đọc EP-01 trước request thấy đơn vừa tạo và không có đơn `id` = `999999` | Thiếu | Prompt: Bài học `L-03` thêm sau khi sinh S1; bản AI coi `999999` không tồn tại mà không kiểm | AI chỉ ra khi rà theo `L-03` ở bước review, SV đồng ý; `L-03`; GĐ-06 |
| S1 EC-44 | Giữ lớp danh sách rỗng, thêm ghi chú: Chạy đầu tiên sau restart; đã có đơn thì báo lỗi tiền điều kiện, không tính fail | Thiếu | Prompt: Bài học `L-03` thêm sau khi sinh S1; lớp này không kèm được mục đã biết nên cần điều kiện chạy riêng | AI chỉ ra khi rà theo `L-03` ở bước review, SV chọn giữ lớp và ghi chú; `L-03`; GĐ-09 |
| S2 mục 8, P-00 và P-01 | Request login, cart, checkout không ghi header → thêm `Content-Type: application/json` | Thiếu | Prompt: Bài học `L-02` thêm sau khi sinh S2; bản AI chỉ ghi `Content-Type` ở sự kiện EP-02 (mục 3) | AI chỉ ra khi rà theo `L-02` ở bước review, SV đồng ý; `L-02`; api_specification.md mục 1.2, 4.2, 4.3 |
| S3 mục 3 P-06; SX-08 (tiền điều kiện) | Request register, login, cart, checkout không ghi header → thêm `Content-Type: application/json` | Thiếu | Prompt: Bài học `L-02` thêm sau khi sinh S3; bản AI chỉ ghi `Content-Type` cho request EP-02 | AI chỉ ra khi rà theo `L-02` ở bước review, SV đồng ý; `L-02`; api_specification.md mục 1.1, 1.2, 4.2, 4.3 |
| S3 SX-02 đến SX-07 | "body không có danh sách đơn" → SX-02 đến SX-05: "body là object lỗi có thông báo (SC-02), không phải danh sách đơn"; SX-06: như trên với SC-03; SX-07: Ghi rõ khẳng định đi kèm là mã status thuộc `401`, `403`, `404` | Thiếu | Prompt: Bài học `L-03` thêm sau khi sinh S3; bản AI chỉ kiểm phủ định, không có điều khẳng định trong cùng lần đọc | AI chỉ ra khi rà theo `L-03` ở bước review, SV đồng ý; `L-03`; GĐ-25 |
| S3 SX-21 | Chỉ kiểm chủ đơn theo hành vi (EP-07) → thêm kiểm trực tiếp song song: Lưu `user_id` của đơn qua EP-01 trước request, so sau request | Thiếu | Đặc thù API: Đặc tả không nói EP-01 có trường chủ đơn; chỉ biết có `user_id` khi xem ảnh khảo sát | AI chỉ ra từ `survey/EP-01.png` ở bước review, SV đồng ý; R-25, GĐ-04, GĐ-08 |
| S3 SX-22 | Chỉ kiểm `shipping_address` không đổi → thêm kiểm `status`: `200` thì đơn `confirmed`, `400` thì đơn vẫn `pending` | Thiếu | Giới hạn model: SX-20 và SX-23 có nhánh kiểm `status` theo mã trả về, SX-22 cùng kiểu tấn công nhưng viết thiếu | SV đọc bản AI khi duyệt S3; GĐ-21 |
| S2 mục 8 P-01 (áp ở bước `postman`; dùng chung cho P-02 đến P-05, P-07, P-08, SX-08, EC-48) | Sản phẩm thêm vào giỏ lấy từ body mẫu (`id` 1, "Sản phẩm A", giá 100000) và checkout `total_amount` 200000 → trước khi thêm giỏ gọi `GET /api/products`, lấy `id`, `name`, `price` của một sản phẩm có thật, `quantity` 2; checkout với `total_amount` = `price` × 2 | Mơ hồ | Giới hạn model: AI coi body mẫu của đặc tả là dữ liệu có thật trên hệ thống; đặc tả không nói có sản phẩm này, và nếu giỏ, checkout làm đúng đặc tả (lấy giá theo sản phẩm gốc, tự tính tổng tiền) thì có thể từ chối dữ liệu đoán, làm 76 test case dừng ở tiền điều kiện | Phiên điều phối chỉ ra ở bước `audit` (`02_audit.md` mục 5 ý 1), SV đồng ý; `api_specification.md` mục 3.1; SRS FR-08 (R-09); FR-07 GĐ-05 do SV chốt |
| S3 ma trận, ô EP-01 × SEC-02 / API2 | Thêm SX-27: Token ký bằng khóa bí mật yếu hay gặp với `role` admin; mong đợi `401` | Thiếu | Giới hạn model: AI dừng ở token sửa payload giữ chữ ký cũ và `alg` = `none`; không thử ký lại bằng khóa yếu | SV nghĩ ra ở bước `extend`; OWASP API2 (JWT secret yếu) |
| S3 ma trận, ô EP-01 × SEC-04 | Thêm SX-26 và GĐ-28: Kiểm header `Content-Type` của response EP-01 là `application/json` trên đơn có địa chỉ chứa HTML | Thiếu | Giới hạn model: SX-08 chỉ kiểm thân response trả nguyên văn, bỏ sót header quyết định trình duyệt có render HTML không | SV nghĩ ra ở bước `extend`; bổ sung SEC-04; lỗi trả nhầm non-JSON ở FR-01 |
| S3 ma trận, ô EP-02 × API3 | Thêm SX-24: Gửi kèm trường `created_at`, `user_name` (EP-01 trả, thấy ở ảnh khảo sát) trong body EP-02; hai trường không được đổi | Thiếu | Đặc thù API: Lúc thiết kế S3 chưa biết EP-01 trả `created_at`, `user_name`; chỉ thấy khi xem ảnh khảo sát | SV nghĩ ra ở bước `extend`; đối chiếu `survey/EP-01.png` với OWASP API3 |
| S3 ma trận, ô EP-02 × API3 | Thêm SX-25 và GĐ-27: Body EP-02 có khóa `status` lặp lại; đơn không được tới trạng thái của lần chuyển không hợp lệ | Thiếu | Giới hạn model: AI chỉ xét body thiếu trường, sai kiểu, sai định dạng; không xét body JSON dị dạng kiểu trùng khóa | SV nghĩ ra ở bước `extend`; OWASP API3, lỗi parse JSON trùng key |
| S0 GĐ-03, GĐ-12; mục 2 CH-spec-04; S1 EC-05, EC-06; S3 SX-03 đến SX-05, SX-13 đến SX-15, SX-27 | Token sai định dạng hoặc bị sửa chữ ký: Mong đợi `401` → `401` hoặc `403`; giữ `401` khi thiếu token, `403` khi token user thường | Quyết định của SV | Hệ thống trả `403` cho token hỏng; từ chối bằng `403` vẫn chặn truy cập nên SEC-03 (R-20) vẫn đạt (chỉ `2xx` mới là lỗi); RFC 9110 không bắt tách `401` với `403` cho token hỏng | SV chốt 08/12/2026 sau lần chạy chính thức `f139b32`; RFC 9110 mục 15.5.2, 15.5.4 |
| S0 GĐ-16; mục 2 CH-spec-06; S2 sơ đồ mục 4, ma trận ô ST-03 × EV-05, TR-06 chuyển thành IT-20, tóm tắt mục 10 | `shipping` sang `canceled` bằng token admin: Chuyển hợp lệ (TR-06, `200`) → không hợp lệ (IT-20, `4xx`), đơn giữ `shipping` | Quyết định của SV | Sơ đồ FR-10 không có mũi tên `shipping` sang `canceled`; R-04 đòi theo đúng State Machine; câu R-13 nói về quyền thao tác, không mở thêm mũi tên ngoài sơ đồ | SV chốt 08/12/2026 sau lần chạy chính thức `f139b32`; sơ đồ FR-10 (R-06), R-04, R-13 |

## 10. Ghi chú cho bước `audit`

Không sửa S5 ở bước này. Đối chiếu thay đổi ở mục 9 với `ai_raw/s5_testcases.md`:

- FR18-S-21 (SX-21): S5 chưa có kiểm trực tiếp `user_id`; cần bản sửa ở bước `audit`.
- Thay đổi theo `L-02` (P-00, P-01, P-06, SX-08), `L-03` (SX-02 đến SX-07, EC-09, EC-44) và SX-22: S5 đã viết theo các bài học này và theo ghi chú SX-22 của sinh viên (FR18-S-02 đến FR18-S-07, FR18-D-04, FR18-D-34, FR18-S-22, mục 3 của S5), nên không cần sửa vì các thay đổi này.

## 11. Thay đổi collection sau chạy thử (bước `run`)

Chạy thử bằng Newman trên bản hệ thống đang chạy ở `localhost:3000` (AI chạy khi sinh viên nhờ, ghi ra thư mục tạm, không phải lần chính thức). Chỉ sửa lỗi của chính collection; không nới kết quả mong đợi của bất kỳ test case nào.

| Request | Trước → sau | Lý do | Căn cứ (test fail) |
|---|---|---|---|
| Mọi request của folder FR-18 (trừ `SETUP`), 99 request | Khối helper `H` chỉ có ở pre-request → dán nguyên khối `H` vào cả script test | Trong Newman, `const H` khai ở pre-request không sang được scope của script test, nên mọi script test báo `H is not defined` (đúng như folder FR-07 cũng nhúng `H` ở cả hai script) | Chạy thử lần 1: toàn bộ assertion lỗi `H is not defined` |
| 14 request đọc hoặc sửa đơn bằng quyền admin ở đường đi thuận (FR18-D-01, D-30, D-31, D-33, D-34, D-35, S-01, S-08, S-09, S-10, S-11, C-01, E-03, E-07) | Request chính thiếu header token → thêm `Authorization: Bearer {{adminToken}}` | Các request này gọi EP-01 hoặc EP-02 với vai admin nhưng thiếu header token, bị hệ thống trả `401`; đây là lỗi collection, không phải hệ thống | Chạy thử lần 2: 14 request nhận `401` ở bước đọc hoặc sửa đơn |

Các test fail còn lại được **giữ nguyên** là ứng viên bug (hệ thống trả khác đặc tả hoặc khác giả định đã chốt), không sửa expected. Phân loại chính thức (bug / test sai / môi trường) để lại cho `04_results.md` ở lần chạy chính thức sau khi restart hệ thống. Riêng FR18-D-34 báo lỗi tiền điều kiện ở lần chạy thử là do hệ thống chưa restart (đã có đơn sẵn), không phải fail thật; chạy đầu folder sau restart sẽ qua.
