# FR-18 Quản lý đơn hàng (admin) S1: Phân hoạch miền và giá trị biên (bản AI)

- Bước: `s1_domain`
- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Thời gian tạo: 2026-12-07 16:55 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec_v2.md` (EP, R, GĐ-01 đến GĐ-18); slide S04 Domain Testing (phân hoạch lớp tương đương, biên 3 giá trị theo G3)
- Bài học đã có lúc sinh (G6): `L-01`
- Đã sửa trước khi giao: Đọc lại thấy bảng tóm tắt đếm sai lớp (ghi 21 hợp lệ, 28 không hợp lệ; đúng là 20 và 29) và ước tính số test case theo số sai; sửa bảng tóm tắt

## Giả định

GĐ đánh số tiếp theo `s0_spec_v2.md` (GĐ-01 đến GĐ-18 vẫn dùng nguyên).

- GĐ-19: Đơn vừa tạo bằng EP-05 có trạng thái `pending`. Lý do: Sơ đồ FR-10 (R-06) bắt đầu từ `pending` và không có mũi tên nào đi vào `pending`; đặc tả không có câu nói thẳng trạng thái ban đầu. Dùng ở: EC-08, EC-16 đến EC-33, EC-45, tiền điều kiện của mọi test case EP-02.
- GĐ-20: `id` của đơn là số nguyên dương, đơn tạo sau có `id` lớn hơn đơn tạo trước đúng 1 khi không có đơn nào tạo xen giữa; đơn không bị xóa (đặc tả không có API xóa đơn). Lý do: Body mẫu của EP-08 trả `"id": 1` (số nguyên); đặc tả không nói cách cấp `id` cho đơn. Theo `L-01`: Ở bước `postman`, test kiểm điều kiện này trước (đơn B tạo sau đơn A có `id` bằng `id` của A cộng 1); sai thì test fail với thông báo rõ, không dùng tiếp giá trị biên. Dùng ở: BV-01 đến BV-03, CH-domain-01.

## Câu hỏi cho sinh viên

- CH-domain-01: Biên của `:id`. Đặc tả không nêu miền của `:id` (S0 mục 5 dòng 08). Bản này dùng hai biên: (1) Đầu dưới của miền số nguyên dương (GĐ-06): Chỉ lấy LB-1 = `0`; (2) Đầu trên của tập `id` đang tồn tại: UB-1, UB, UB+1 tính từ đơn vừa tạo (GĐ-20). LB = `1` và LB+1 = `2` không đưa vào, vì đơn `1`, `2` có tồn tại không và đang ở trạng thái nào phụ thuộc dữ liệu của lượt chạy (các test khác cũng tạo và đổi trạng thái đơn), nên không đặt được kết quả mong đợi chắc chắn. Phương án: a. Giữ như bản này; b. Thêm LB = `1`, LB+1 = `2` với tiền điều kiện restart backend và hai đơn đầu tiên do chính test này tạo (cần thêm giả định đơn đầu tiên sau khi reset có `id` = `1`, và test phải chạy đầu tiên trong lần chạy chính thức). Đề xuất: a, vì b phụ thuộc thứ tự chạy của cả collection và một giả định về cách cấp `id` mà đặc tả không nói; đầu dưới vẫn có LB-1 và các lớp `0`, số âm.

## Nội dung

### 1. Biến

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

### 2. Lớp tương đương

Token xác thực (V-01). Áp cho cả EP-01 và EP-02; S3 chia theo từng endpoint. Kết quả mong đợi ghi cho EP-01; với EP-02, lớp không hợp lệ thêm điều kiện đơn không đổi.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-01 | V-01 | Token admin hợp lệ | Hợp lệ | `Bearer <token admin>` (đăng nhập `admin@eshop.com`) | `200`, trả danh sách đơn | R-01, R-18, GĐ-01 |
| EC-02 | V-01 | Thiếu header `Authorization` | Không hợp lệ | Không gửi header | `401` | R-19, GĐ-03 |
| EC-03 | V-01 | Có tiền tố `Bearer` nhưng không có token | Không hợp lệ | `Bearer ` | `401` | R-19, GĐ-03 |
| EC-04 | V-01 | Token admin đúng nhưng thiếu tiền tố `Bearer` | Không hợp lệ | `<token admin>` (không có `Bearer `) | `401` | R-23 (dạng `Bearer <token>`), GĐ-03 |
| EC-05 | V-01 | Chuỗi không phải JWT | Không hợp lệ | `Bearer abc.def.ghi` | `401` | R-18 ("Token JWT hợp lệ"), GĐ-03 |
| EC-06 | V-01 | JWT bị sửa: Lấy token user, đổi phần payload thành `role` admin, giữ chữ ký cũ | Không hợp lệ | `Bearer <header>.<payload role admin>.<chữ ký của token user>` | `401` | R-18, GĐ-12 |
| EC-07 | V-01 | Token hợp lệ của user thường | Không hợp lệ | `Bearer <token user>` (đăng nhập `test@eshop.com`) | `403`; với EP-02 đơn không đổi | R-17, R-20, GĐ-03 |

`id` trong path (V-02). Tiền điều kiện chung: User tạo một đơn mới (đơn ở `pending`, GĐ-19); body gửi `{"status": "confirmed"}` (chuyển hợp lệ từ `pending`, R-07), để chỉ `id` quyết định kết quả.

| Mã | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ |
|---|---|---|---|---|---|---|
| EC-08 | V-02 | Số nguyên dương, là `id` của đơn đang tồn tại | Hợp lệ | `<id đơn vừa tạo>` | `200`; EP-01 cho thấy đơn có `status` = `confirmed` | R-04, R-07, GĐ-02, GĐ-04 |
| EC-09 | V-02 | Số nguyên dương, không có đơn nào mang `id` này | Không hợp lệ | `999999` | `404` | GĐ-06 |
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
| EC-44 | V-08 | Chưa có đơn nào trong hệ thống | Hợp lệ | Backend vừa restart, chưa ai đặt hàng | `200`; danh sách rỗng | GĐ-09 |
| EC-45 | V-09 | Đơn vừa tạo | Hợp lệ | Đơn vừa tạo bằng EP-05 | Đơn có `status` = `pending` | GĐ-19 |
| EC-46 | V-09 | Mọi đơn trong danh sách | Hợp lệ | Toàn bộ danh sách | Mỗi đơn có `status` thuộc 5 giá trị của R-02 | R-02, GĐ-04 |
| EC-47 | V-10 | Địa chỉ chữ không dấu | Hợp lệ | `123 Le Loi, TP.HCM` | Đơn có `shipping_address` đúng nguyên văn | GĐ-18 |
| EC-48 | V-10 | Địa chỉ tiếng Việt có dấu | Hợp lệ | `123 Lê Lợi, Phường Bến Nghé, Quận 1, TP.HCM` | Đơn có `shipping_address` đúng nguyên văn (không mất dấu, không đổi mã hóa) | GĐ-18 |
| EC-49 | V-10 | Địa chỉ có thẻ HTML | Hợp lệ | `<b>12 Nguyen Hue</b><script>alert(1)</script>` | `200`, không `5xx`; đơn có `shipping_address` đúng nguyên văn | R-05, R-21, GĐ-13, GĐ-18 |

### 3. Giá trị biên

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

### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| Biến | 12 (7 input, 5 output); V-06 chia lớp ở S2; V-11, V-12 xét ở S3, S4 |
| Lớp tương đương | 49: 20 hợp lệ, 29 không hợp lệ |
| Giá trị biên | 4 (BV-01 đến BV-04) |
| Test case tối thiểu để phủ (ước tính) | Khoảng 41: 29 lớp không hợp lệ mỗi lớp 1 test case; lớp hợp lệ gộp được (EC-01, EC-38, EC-46, EC-47 chung một request; EC-08, EC-16, EC-34, EC-40, EC-45 chung một chuỗi; EC-41 với EC-42; EC-18 với EC-43); EC-17, EC-19, EC-20 mỗi lớp một test case nếu S2 chưa phủ; EC-39, EC-44, EC-48, EC-49 mỗi lớp một; BV-01 đến BV-03 chung một chuỗi, BV-04 trùng dữ liệu với EC-10 |
