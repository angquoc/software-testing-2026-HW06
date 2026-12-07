# FR-07 Giỏ hàng S2: Mô hình chuyển trạng thái (bản AI)

- Bước: `s2_state`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Thời gian tạo: 2026-12-07 14:59 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec.md`, `ai_raw/s1_domain.md`; câu trả lời của sinh viên sau S1 (chép ở mục "Quyết định của sinh viên ở S1" bên dưới); `references/step-state.md` của skill (0-switch cộng mọi cặp không hợp lệ, quyết định G3)
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

## Quyết định của sinh viên ở S1

Sinh viên trả lời ngày 07/12/2026. File S1 không sửa; các điểm dưới đây áp dụng ở S5.

- GĐ-18 giữ nguyên; S1 được chốt.
- S5 thêm một lớp cho V-07 (body nói chung): Body là mảng JSON rỗng `[]`, mong đợi 400, giỏ không đổi. Lớp này chưa có mã `EC` trong `ai_raw/s1_domain.md`; test case ở S5 truy vết về `V-07` và ghi rõ là lớp sinh viên bổ sung. Mã `EC` chính thức đặt ở `01_design.md` bước `review`.
- Sản phẩm dùng làm mẫu có giá P ≥ 2, để BV-04 (P - 1) là số dương và thuộc đúng lớp EC-25 (số dương nhỏ hơn P). Tiền điều kiện ở mục 8 bên dưới đã theo điều này.

## Giả định

GĐ-01 đến GĐ-16 ở `ai_raw/s0_spec.md`, GĐ-17 và GĐ-18 ở `ai_raw/s1_domain.md`. Giả định mới của bước này:

- GĐ-19: `POST /api/checkout` khi giỏ rỗng: Đặc tả không nói thanh toán giỏ rỗng trả gì (thuộc FR-08). FR-07 chỉ kiểm giỏ vẫn rỗng sau request (đọc bằng `GET /api/cart`), không kiểm status của checkout. Dùng ở: IT-02. Câu hỏi: CH-state-01.
- GĐ-20: `GET /api/cart` chỉ đọc, không làm đổi giỏ; gọi hai lần liên tiếp cho cùng kết quả. Lý do: GET là phương thức an toàn theo thông lệ HTTP; đặc tả ghi mục 4.1 là "Lấy giỏ hàng". Dùng ở: TR-01, TR-04.
- GĐ-21: `POST /api/checkout` thành công trả 2xx (đặc tả mục 4.3 không nêu mã). Request checkout gửi `total_amount` đúng bằng tổng P × `quantity` của giỏ, để lần chuyển không bị chặn bởi chuyện tính tiền của FR-08 (R-09). Nếu checkout trả lỗi thì TR-07 không kết luận được về FR-07, ghi là bị chặn bởi FR-08 chứ không phải bug của giỏ. Dùng ở: TR-07, mục 8.

## Câu hỏi cho sinh viên

- CH-state-01: Ô "giỏ rỗng × thanh toán" (IT-02) mong đợi gì? Phương án: a. Chỉ kiểm giỏ vẫn rỗng, không kiểm status của checkout (GĐ-19); b. Thêm mong đợi checkout bị từ chối với 400; c. Không viết test case cho ô này, ghi vào "Mục không phủ" ở S5. Đề xuất: a, vì đặc tả không nói checkout giỏ rỗng bị từ chối (b là tự đặt quy tắc), còn phần giỏ vẫn rỗng thì kiểm được trong phạm vi FR-07.

## Nội dung

### 1. Chọn đối tượng

Mô hình một máy trạng thái cho giỏ hàng của một user. Lý do:

- Đặc tả nói tới hai tình trạng của giỏ: Giỏ trống (R-06) và giỏ có sản phẩm (R-04, R-05); và ba việc làm giỏ thay đổi hoặc không: Thêm sản phẩm (R-03), thêm lại cùng sản phẩm (R-04), thanh toán xong thì giỏ được xóa (R-10).
- Giỏ không có trạng thái được đặt tên trong đặc tả (khác với đơn hàng ở FR-10), nên trạng thái ở đây là trạng thái nội dung của giỏ: Rỗng hoặc có hàng.
- Quyền truy cập (thiếu token, token sai, user khác đọc hay sửa giỏ) không đưa vào máy này mà để ở S3, theo mặc định của skill. Riêng việc cùng user đăng nhập lại vẫn giữ giỏ (GĐ-10, CH-spec-09 a) là sự kiện của chính chủ giỏ nên đưa vào đây (EV-05).
- Không đưa vào: Giảm số lượng, xóa dòng (GĐ-16, không có endpoint); restart backend (thông tin môi trường, không phải đặc tả); user khác thêm hàng (S1 EC-47, S3).

### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | Rỗng | Giỏ của user không có dòng nào; `GET /api/cart` trả danh sách rỗng | Đầu (user vừa đăng ký, GĐ-14) | R-06, GĐ-14 |
| ST-02 | Có hàng | Giỏ có ít nhất 1 dòng | Không | R-04, R-05 |

Không có trạng thái cuối: Từ cả hai trạng thái đều còn sự kiện hợp lệ đi tiếp.

### 3. Sự kiện

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Xem giỏ | `GET /api/cart` | Chủ giỏ (token hợp lệ) | R-02 |
| EV-02 | Thêm sản phẩm hợp lệ | `POST /api/cart`, body `{"id": X, "name": N, "price": P, "quantity": q}` với X là sản phẩm có thật, q ≥ 1 | Chủ giỏ | R-03, R-04 |
| EV-03 | Thêm sản phẩm với body không hợp lệ | `POST /api/cart`, body có `quantity` 0 (đại diện; mọi lớp không hợp lệ trả 400 của S1 đều thuộc sự kiện này) | Chủ giỏ | R-07, GĐ-04, GĐ-06 |
| EV-04 | Thanh toán | `POST /api/checkout`, body `{"total_amount": <tổng P × q>, "shipping_address": "123 Le Loi, TP.HCM"}` | Chủ giỏ | R-10, `api_specification.md` mục 4.3 |
| EV-05 | Đăng nhập lại | `POST /api/login` cùng email, mật khẩu; các request sau dùng token mới | Chủ giỏ | R-11, GĐ-10 |

### 4. Sơ đồ

```mermaid
stateDiagram-v2
    [*] --> ST01
    ST01: ST-01 Rỗng
    ST02: ST-02 Có hàng
    ST01 --> ST01: EV-01 / trả danh sách rỗng
    ST01 --> ST02: EV-02 / tạo dòng X, quantity q
    ST01 --> ST01: EV-05 / giỏ vẫn rỗng
    ST02 --> ST02: EV-01 / trả các dòng, không đổi
    ST02 --> ST02: EV-02 [X chưa có] / thêm dòng X
    ST02 --> ST02: EV-02 [X đã có] / cộng dồn quantity
    ST02 --> ST01: EV-04 [thanh toán thành công] / xóa giỏ
    ST02 --> ST02: EV-05 / giỏ giữ nguyên
```

Cặp không hợp lệ (EV-03 ở cả hai trạng thái, EV-04 ở ST-01) không vẽ mũi tên; chúng ở bảng mục 5 và mục 7.

### 5. Bảng trạng thái

| Trạng thái | EV-01 Xem giỏ | EV-02 Thêm hợp lệ | EV-03 Thêm không hợp lệ | EV-04 Thanh toán | EV-05 Đăng nhập lại |
|---|---|---|---|---|---|
| ST-01 Rỗng | TR-01 → ST-01 | TR-02 → ST-02 | IT-01 | IT-02 | TR-03 → ST-01 |
| ST-02 Có hàng | TR-04 → ST-02 | TR-05 [X chưa có] → ST-02<br>TR-06 [X đã có] → ST-02 | IT-03 | TR-07 → ST-01 | TR-08 → ST-02 |

Số ô: 2 trạng thái × 5 sự kiện = 10 ô. Có 9 ô hợp lệ, 3 ô không hợp lệ (IT-01, IT-02, IT-03), nên 8 `TR` cộng 3 `IT` là 11 mã. Ô ST-02 × EV-02 có 2 `TR` vì guard (X đã có trong giỏ hay chưa) cho hai tác dụng phụ khác nhau: Thêm dòng mới hay cộng dồn số lượng (R-04).

### 6. Lần chuyển hợp lệ

| Mã | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ |
|---|---|---|---|---|---|---|---|
| TR-01 | ST-01 | EV-01 | Không | ST-01 | 200; danh sách dòng rỗng | Gọi `GET /api/cart` lần nữa: Vẫn rỗng | R-06, GĐ-01, GĐ-14, GĐ-20 |
| TR-02 | ST-01 | EV-02 | Không | ST-02 | 200 hoặc 201; body JSON hợp lệ | `GET /api/cart`: Đúng 1 dòng, `id` X, `quantity` q, `name` N, `price` P | R-03, GĐ-02, GĐ-05, GĐ-09 |
| TR-03 | ST-01 | EV-05 | Không | ST-01 | Đăng nhập 200 (R-12) | `GET /api/cart` bằng token mới: 200, danh sách rỗng | R-12, GĐ-10, GĐ-14 |
| TR-04 | ST-02 | EV-01 | Không | ST-02 | 200; có các dòng đã thêm | Gọi `GET /api/cart` lần nữa: Cùng các dòng, cùng `quantity` | R-02, GĐ-09, GĐ-20 |
| TR-05 | ST-02 | EV-02 | X chưa có trong giỏ (giỏ có Y) | ST-02 | 200 hoặc 201 | `GET /api/cart`: 2 dòng X và Y; dòng Y không đổi | R-03, R-04, GĐ-08 |
| TR-06 | ST-02 | EV-02 | X đã có trong giỏ với `quantity` 2; thêm `quantity` 3 | ST-02 | 200 hoặc 201 | `GET /api/cart`: Vẫn 1 dòng X, `quantity` 5, `price` P | R-04, GĐ-05, GĐ-08 |
| TR-07 | ST-02 | EV-04 | Checkout thành công (GĐ-21) | ST-01 | Checkout 2xx (GĐ-21) | `GET /api/cart`: 200, danh sách rỗng | R-10, GĐ-21 |
| TR-08 | ST-02 | EV-05 | Không | ST-02 | Đăng nhập 200 (R-12) | `GET /api/cart` bằng token mới: Cùng các dòng, cùng `quantity` như trước khi đăng nhập lại | R-12, GĐ-10 (CH-spec-09 a) |

### 7. Cặp không hợp lệ

| Mã | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ |
|---|---|---|---|---|---|
| IT-01 | ST-01 | EV-03 (`quantity` 0) | 400 | ST-01: `GET /api/cart` vẫn rỗng | R-07, GĐ-04, GĐ-06 |
| IT-02 | ST-01 | EV-04 | Không kiểm status của checkout (GĐ-19) | ST-01: `GET /api/cart` vẫn rỗng | R-10, GĐ-19 |
| IT-03 | ST-02 | EV-03 (thêm lại X đã có với `quantity` 0) | 400 | ST-02: `GET /api/cart` có dòng X với `quantity` như trước (không bị cộng, không bị xóa) | R-04, R-07, GĐ-04, GĐ-06 |

### 8. Tiền điều kiện

Chuỗi request đưa giỏ vào từng trạng thái, dùng lại ở S5 và bước `postman`. Mỗi lượt chạy tạo user mới, không dùng giỏ của `test@eshop.com` (giỏ có thể còn hàng từ lượt trước).

| Đưa vào | Chuỗi request |
|---|---|
| ST-01 | 1. `POST /api/register`, body `{"name": "Cart Tester", "email": "cart_<timestamp>@test.com", "password": "Password123!"}` (body mẫu mục 1.1).<br>2. `POST /api/login` với email, mật khẩu đó; lưu `token`. |
| Sản phẩm mẫu X, Y | `GET /api/products`; chọn 2 sản phẩm khác nhau có `price` ≥ 2 (quyết định của sinh viên ở S1); lưu `id`, `name`, `price` của mỗi sản phẩm (X: `idX`, N, P; Y: `idY`, NY, PY). |
| ST-02 (1 dòng X) | Từ ST-01: `POST /api/cart`, body `{"id": idX, "name": N, "price": P, "quantity": 2}`. |
| ST-02 (2 dòng X, Y) | Từ ST-02 (1 dòng X): `POST /api/cart`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1}`. |
| Từ ST-02 về ST-01 | `POST /api/checkout`, body `{"total_amount": <tổng P × quantity>, "shipping_address": "123 Le Loi, TP.HCM"}` (GĐ-21). |
| Token mới (EV-05) | `POST /api/login` lại với cùng email, mật khẩu; lưu `token` mới, giữ token cũ để so sánh nếu cần. |

### 9. Tóm tắt

- Trạng thái: 2 (ST-01 đầu; không có trạng thái cuối).
- Sự kiện: 5.
- Lần chuyển hợp lệ: 8 (`TR-01` đến `TR-08`); cặp không hợp lệ: 3 (`IT-01` đến `IT-03`).
- Số test case tối thiểu: 11 (mỗi `TR`, `IT` một test case). Nhiều mục trùng với lớp của S1 và S5 nên dùng chung test case, ghi nhiều mã truy vết:
  - TR-01 và EC-43.
  - TR-02 và EC-40.
  - TR-05 và EC-42.
  - TR-06 và EC-41.
  - TR-08 và EC-46.
  - IT-01 và BV-01.
- Phần mới so với S1: TR-03, TR-04, TR-07, IT-02, IT-03. Riêng TR-07 phụ thuộc `POST /api/checkout` (FR-08) chạy được (GĐ-21).
