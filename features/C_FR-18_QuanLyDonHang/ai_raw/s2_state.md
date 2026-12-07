# FR-18 Quản lý đơn hàng (admin) S2: Mô hình chuyển trạng thái (bản AI)

- Bước: `s2_state`
- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Thời gian tạo: 2026-12-07 22:09 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec_v2.md` (R-02, R-04, R-06 đến R-14, R-26, GĐ-02, GĐ-04, GĐ-05, GĐ-11, GĐ-16, GĐ-17); `ai_raw/s1_domain.md` (V-03, V-06, EC-16 đến EC-20, GĐ-19, GĐ-20; sinh viên duyệt, CH-domain-01 chốt phương án a); slide S06.1 State Transition Testing (bảng trạng thái, phủ 0-switch, cặp không hợp lệ)
- Bài học đã có lúc sinh (G6): `L-01`
- Đã sửa trước khi giao: Không

## Giả định

Không có giả định mới. Bản này dùng GĐ-02 (chuyển hợp lệ trả `200`), GĐ-04 (đọc lại trạng thái qua EP-01 bằng token admin), GĐ-05 (chuyển không hợp lệ trả `4xx`), GĐ-16 (admin hủy đơn `shipping` là hợp lệ), GĐ-17 (chuyển về chính trạng thái hiện tại là không hợp lệ), GĐ-19 (đơn mới ở `pending`), GĐ-20 (`id` đơn mới là `id` lớn nhất).

## Câu hỏi cho sinh viên

Không có.

## Nội dung

### 1. Chọn đối tượng

Đối tượng có trạng thái: Một đơn hàng. Căn cứ: R-06 "Đơn hàng có **5 trạng thái** và phải tuân theo sơ đồ chuyển đổi sau"; R-04 "Admin có thể chuyển đổi trạng thái đơn hàng theo đúng State Machine đã định nghĩa ở FR-10".

Phạm vi của máy trạng thái:

- Một máy cho đơn hàng. Quyền truy cập (không token, token user) không mô hình thành trạng thái ở đây mà làm ở S3. Mọi sự kiện bên dưới đều do admin gửi bằng token hợp lệ.
- Sự kiện chỉ gồm request của endpoint thuộc FR-18 (EP-02 với từng giá trị `status`). User hủy đơn qua `PUT /api/orders/:id/cancel` (EP-06) là endpoint của FR-10; README repo nhóm mục 8.1 chỉ cho gọi endpoint của FR khác để chuẩn bị dữ liệu, nên EP-06 không là sự kiện trong bảng, chỉ là một cách phụ để đưa đơn tới `canceled` (mục 8, GĐ-11).
- Tạo đơn (EP-05) là lần chuyển khởi tạo từ trạng thái giả `[*]` tới `pending`, dùng làm tiền điều kiện, không có mã `TR` vì không thuộc nhóm endpoint của FR-18.

### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | `pending` | Đơn vừa tạo, chờ admin xác nhận | Đầu | R-06, GĐ-19 |
| ST-02 | `confirmed` | Admin đã xác nhận đơn | Giữa | R-07 |
| ST-03 | `shipping` | Đơn đang giao | Giữa | R-08 |
| ST-04 | `delivered` | Đơn đã giao xong | Cuối | R-09, R-12 |
| ST-05 | `canceled` | Đơn đã hủy | Cuối | R-10, R-11, R-12 |

### 3. Sự kiện

Mọi sự kiện: `PUT /api/admin/orders/<id>/status`, header `Authorization: Bearer <token admin>`, `Content-Type: application/json`.

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Admin đặt trạng thái `pending` | `PUT /api/admin/orders/<id>/status`, `{"status": "pending"}` | Admin | R-02 |
| EV-02 | Admin xác nhận đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "confirmed"}` | Admin | R-02, R-07 |
| EV-03 | Admin chuyển sang giao hàng | `PUT /api/admin/orders/<id>/status`, `{"status": "shipping"}` | Admin | R-02, R-08 |
| EV-04 | Admin hoàn tất đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "delivered"}` | Admin | R-02, R-09 |
| EV-05 | Admin hủy đơn | `PUT /api/admin/orders/<id>/status`, `{"status": "canceled"}` | Admin | R-02, R-10, R-11, R-13, GĐ-16 |

### 4. Sơ đồ

Guard chung của mọi mũi tên: Token admin hợp lệ (R-01). Hành động chung: `status` của đơn đổi thành trạng thái đích, thấy được qua EP-01. Mũi tên không ghi trên sơ đồ là không hợp lệ (bảng ở mục 5).

```mermaid
stateDiagram-v2
    [*] --> pending : EP-05 user đặt hàng (tiền điều kiện)
    pending --> confirmed : EV-02 [token admin] / status = confirmed
    pending --> canceled : EV-05 [token admin] / status = canceled
    confirmed --> shipping : EV-03 [token admin] / status = shipping
    confirmed --> canceled : EV-05 [token admin] / status = canceled
    shipping --> delivered : EV-04 [token admin] / status = delivered
    shipping --> canceled : EV-05 [token admin] / status = canceled (GĐ-16)
    delivered --> [*]
    canceled --> [*]
```

### 5. Bảng trạng thái

Hàng là trạng thái hiện tại, cột là sự kiện. Ô hợp lệ ghi `TR-nn → trạng thái đích`; ô không hợp lệ ghi `IT-nn`. Đủ 5 × 5 = 25 ô.

| Trạng thái \ Sự kiện | EV-01 `pending` | EV-02 `confirmed` | EV-03 `shipping` | EV-04 `delivered` | EV-05 `canceled` |
|---|---|---|---|---|---|
| ST-01 `pending` | IT-01 | TR-01 → ST-02 | IT-02 | IT-03 | TR-02 → ST-05 |
| ST-02 `confirmed` | IT-04 | IT-05 | TR-03 → ST-03 | IT-06 | TR-04 → ST-05 |
| ST-03 `shipping` | IT-07 | IT-08 | IT-09 | TR-05 → ST-04 | TR-06 → ST-05 |
| ST-04 `delivered` | IT-10 | IT-11 | IT-12 | IT-13 | IT-14 |
| ST-05 `canceled` | IT-15 | IT-16 | IT-17 | IT-18 | IT-19 |

Kiểm: 6 `TR` + 19 `IT` = 25 ô. Sơ đồ mục 4 có đúng 6 mũi tên giữa các trạng thái thật, khớp 6 ô `TR`.

### 6. Lần chuyển hợp lệ

Phản hồi mong đợi chung: `200` (GĐ-02). Tác dụng phụ: Gọi EP-01 bằng token admin, tìm đơn theo `id` đã biết từ tiền điều kiện, `status` bằng trạng thái đích; không tìm thấy đơn thì test fail (GĐ-04, `L-01`).

| Mã | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ |
|---|---|---|---|---|---|---|---|
| TR-01 | ST-01 `pending` | EV-02 | Token admin | ST-02 `confirmed` | `200` | EP-01: Đơn có `status` = `confirmed` | R-07, GĐ-02, GĐ-04 |
| TR-02 | ST-01 `pending` | EV-05 | Token admin | ST-05 `canceled` | `200` | EP-01: Đơn có `status` = `canceled` | R-10, GĐ-02, GĐ-04 |
| TR-03 | ST-02 `confirmed` | EV-03 | Token admin | ST-03 `shipping` | `200` | EP-01: Đơn có `status` = `shipping` | R-08, GĐ-02, GĐ-04 |
| TR-04 | ST-02 `confirmed` | EV-05 | Token admin | ST-05 `canceled` | `200` | EP-01: Đơn có `status` = `canceled` | R-11, GĐ-02, GĐ-04 |
| TR-05 | ST-03 `shipping` | EV-04 | Token admin | ST-04 `delivered` | `200` | EP-01: Đơn có `status` = `delivered` | R-09, GĐ-02, GĐ-04 |
| TR-06 | ST-03 `shipping` | EV-05 | Token admin | ST-05 `canceled` | `200` | EP-01: Đơn có `status` = `canceled` | R-13, GĐ-16, GĐ-02, GĐ-04 |

### 7. Cặp không hợp lệ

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

### 8. Tiền điều kiện

Chuỗi request đưa một đơn mới vào từng trạng thái. Mọi request có header `X-Student-Id`. Mỗi test case tạo đơn riêng, không dùng lại đơn của test khác.

| Mã chuỗi | Đưa đơn tới | Chuỗi request |
|---|---|---|
| P-00 | Chuẩn bị token | `POST /api/login` với `admin@eshop.com` / `Admin123!` lưu `adminToken`; `POST /api/login` với `test@eshop.com` / `Test1234!` lưu `userToken` (R-29) |
| P-01 | ST-01 `pending` | P-00; `POST /api/cart` (token user, `{"id": 1, "name": "Sản phẩm A", "price": 100000, "quantity": 2}`); `POST /api/checkout` (token user, `{"total_amount": 200000, "shipping_address": "123 Le Loi, TP.HCM"}`); `GET /api/admin/orders` (token admin) lấy đơn có `id` lớn nhất làm `orderId` (GĐ-20), kiểm đơn đó có `status` = `pending` (GĐ-19) |
| P-02 | ST-02 `confirmed` | P-01; EV-02 trên `orderId`; EP-01 kiểm `status` = `confirmed` |
| P-03 | ST-03 `shipping` | P-02; EV-03; EP-01 kiểm `status` = `shipping` |
| P-04 | ST-04 `delivered` | P-03; EV-04; EP-01 kiểm `status` = `delivered` |
| P-05 | ST-05 `canceled` | P-01; EV-05; EP-01 kiểm `status` = `canceled`. Cách phụ khi EV-05 hỏng: P-01 rồi user gọi `PUT /api/orders/<orderId>/cancel` (token user, GĐ-11) |

Lưu ý cho S5 và bước `postman`:

- Giỏ hàng bị xóa sau khi đặt hàng (R-26), nên mỗi đơn mới phải thêm giỏ lại trước khi checkout.
- Các chuỗi P-02 đến P-05 dùng chính EP-02 (hệ thống đang test) để chuẩn bị. Bước kiểm trạng thái ở cuối mỗi chuỗi là bắt buộc: Nếu chưa tới đúng trạng thái thì test case báo lỗi tiền điều kiện, không chạy request chính, để không nhầm lỗi của lần chuyển chuẩn bị với lỗi của `IT` đang test.
- Test case của `TR` là chính request cuối của chuỗi (ví dụ TR-03 là EV-03 sau P-02).

### 9. Ngoài phạm vi

- User hủy đơn (EP-06), kể cả ràng buộc user không được hủy đơn `shipping` (R-13, R-15, R-16): Thuộc FR-10.
- Doanh thu Dashboard chỉ tính đơn `delivered` (FR-13): Không có API để kiểm, không thuộc nhóm endpoint của FR-18.
- 1-switch (chuỗi hai lần chuyển liên tiếp): Không làm, theo G3. Các chuỗi P-02 đến P-04 tình cờ đi qua nhiều lần chuyển nhưng không tính là phủ 1-switch.

### 10. Tóm tắt

| Mục | Số lượng |
|---|---|
| Trạng thái | 5 (1 đầu, 2 giữa, 2 cuối) |
| Sự kiện | 5 |
| Ô bảng trạng thái | 25 |
| Lần chuyển hợp lệ (`TR`) | 6 |
| Cặp không hợp lệ (`IT`) | 19 |
| Test case tối thiểu để phủ | 25 (mỗi `TR` và mỗi `IT` một test case). TR-01, TR-03, TR-05, TR-02 trùng request với EC-16, EC-17, EC-18, EC-19 của S1 và IT-04 trùng với EC-20, nên S5 gộp truy vết vào cùng test case |
