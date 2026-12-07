# FR-01 Đăng ký tài khoản S2: Mô hình chuyển trạng thái (bản AI)

- Bước: `s2_state`
- Feature: FR-01, endpoint `POST /api/register` (EP-01)
- Thời gian tạo: 2026-12-07 14:37 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: `ai_raw/s0_spec.md` (commit `f9c16d4`); `ai_raw/s1_domain.md` (commit `18c6805`); slide `S06.1_State Transition Tesing` (trang 2 cách làm chung, trang 5 bảng trạng thái, trang 9 0-switch, trang 15 bảng mọi cặp, trang 17 đến 19 test case từ bảng); nguồn mới so với S0: SRS FR-02 dòng 42 (khóa tài khoản), chỉ dùng cho ghi chú ở mục 8
- Bài học đã có lúc sinh (G6): Không
- Đã sửa trước khi giao: Đọc lại thấy mục 1 trích R-03 có rút gọn `(...)` nên không còn nguyên văn; đổi thành diễn giải kèm mã R-03. `check_tc.py format`: 0 ERROR, 0 WARN; bảng trạng thái 10 ô = 4 TR + 6 IT, mỗi mã định nghĩa đúng một lần

## Quyết định trước khi viết

Sinh viên chốt ngày 07/12/2026, trước khi viết bản này.

| Câu hỏi | Chốt | Hệ quả |
|---|---|---|
| Mô hình một máy hay nhiều máy (tài khoản của email E, phiên của người gọi) | Một máy cho tài khoản của email E; phiên của người gọi (không token, token user, token admin, token sai) đưa vào sự kiện | Giữ đúng điều S1 ghi: Lớp có token của V-05 phân tích ở S2 |
| Response đăng ký có được chứa token đăng nhập không | Không kiểm | Kết quả mong đợi không nói về trường `token` trong response của EP-01 (GĐ-07 cho phép trường thêm) |

## Giả định

Không có giả định mới. Bước này dùng GĐ-01, GĐ-02, GĐ-06, GĐ-07 của S0 và quy ước KQ-NHẬN, KQ-TỪCHỐI của S1.

## Câu hỏi cho sinh viên

Không có câu hỏi mới.

## Nội dung

### 1. Đối tượng có trạng thái

Đối tượng: Tài khoản gắn với một email E cụ thể (E = `user_<ts>@test.com`, mỗi test case một E riêng).

Lý do chọn:

- FR-01 chỉ tạo mới, SRS không nêu trạng thái nào cho tài khoản. Theo hướng dẫn của bước (feature chỉ tạo mới), mô hình tài nguyên đơn giản: Chưa tồn tại, đã tồn tại.
- Hành vi của EP-01 phụ thuộc vào trạng thái này: R-03 (email là duy nhất trong hệ thống) làm cùng một request được nhận khi E chưa có tài khoản và bị từ chối khi E đã có.
- Phiên của người gọi (có token hay không, token của ai) không đổi khi đăng ký và theo GĐ-02 không ảnh hưởng kết quả, nên đưa vào sự kiện thay vì tách máy thứ hai (quyết định ở trên).

Ngoài mô hình:

- Tài khoản bị tạm khóa do đăng nhập sai (FR-02): Với EP-01, trạng thái này cư xử như "đã có tài khoản" (email vẫn tồn tại), không tách trạng thái riêng.
- Tài khoản bị admin xóa (FR-19, `DELETE /api/admin/users/:id`): Sự kiện xóa thuộc FR khác. Kiểm "đăng ký lại email đã bị xóa" cần chuỗi hai lần chuyển (xóa rồi đăng ký), là 1-switch, ngoài mức phủ G3.

### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | Chưa có tài khoản E | Không tài khoản nào có email E | Đầu | R-03 |
| ST-02 | Đã có tài khoản E | Có đúng một tài khoản với email E, tên N1, mật khẩu P1 | Cuối (trong phạm vi mô hình: Không sự kiện nào của EP-01 đưa tài khoản ra khỏi trạng thái này) | R-03, R-08, R-11 |

### 3. Sự kiện

Mọi sự kiện là một request tới EP-01 với email E. "Dữ liệu hợp lệ" là `name`, `password` thuộc lớp hợp lệ của S1 (ví dụ `name` = `"Nguyen Van A <ts>"`, `password` = `"Password123!"`).

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Đăng ký E, dữ liệu hợp lệ, không token | `POST /api/register`, không `Authorization`, body `{"name": N, "email": E, "password": P}` | Khách (không cần đăng nhập) | R-07, GĐ-02 |
| EV-02 | Đăng ký E, dữ liệu hợp lệ, kèm token user | Như EV-01, thêm `Authorization: Bearer <token user>` (token của `test@eshop.com`) | Không nêu; GĐ-02: Token không đổi kết quả | GĐ-02, R-09 |
| EV-03 | Đăng ký E, dữ liệu hợp lệ, kèm token admin | Như EV-01, thêm `Authorization: Bearer <token admin>` (token của `admin@eshop.com`) | Không nêu; GĐ-02 | GĐ-02, R-09 |
| EV-04 | Đăng ký E, dữ liệu hợp lệ, kèm token không hợp lệ | Như EV-01, thêm `Authorization: Bearer invalid.token.value` | Không nêu; GĐ-02 | GĐ-02 |
| EV-05 | Đăng ký E, dữ liệu không hợp lệ | Như EV-01, nhưng `password` = `"Password123"` (lớp EC-36, thiếu ký tự đặc biệt) | Khách | R-04 |

### 4. Sơ đồ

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

### 5. Bảng trạng thái

Mọi cặp trạng thái × sự kiện (2 × 5 = 10 ô).

| Trạng thái | EV-01 | EV-02 | EV-03 | EV-04 | EV-05 |
|---|---|---|---|---|---|
| ST-01 | TR-01 → ST-02 | TR-02 → ST-02 | TR-03 → ST-02 | TR-04 → ST-02 | IT-01 |
| ST-02 | IT-02 | IT-03 | IT-04 | IT-05 | IT-06 |

### 6. Lần chuyển hợp lệ

| Mã | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ |
|---|---|---|---|---|---|---|---|
| TR-01 | ST-01 | EV-01 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | EP-02 đăng nhập E / P trả 200 có `token`; EP-04 với token đó trả `name` = N | R-03, R-08, R-11, GĐ-07 |
| TR-02 | ST-01 | EV-02 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01. Thêm: EP-04 với token user trả lại đúng hồ sơ `test@eshop.com` (đăng ký kèm token không làm đổi tài khoản của người gọi) | R-08, GĐ-02 |
| TR-03 | ST-01 | EV-03 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01. Thêm: EP-03 (token admin) có tài khoản E với `role` khác `'admin'` (token admin của người gọi không làm tài khoản mới thành admin) | R-08, R-12, GĐ-02, GĐ-06 |
| TR-04 | ST-01 | EV-04 | E chưa tồn tại, dữ liệu hợp lệ | ST-02 | 200, body như KQ-NHẬN | Như TR-01 | R-08, GĐ-02 |

### 7. Cặp không hợp lệ

Ở ST-02, request mang tên N2 và mật khẩu P2 khác N1, P1 (P2 hợp lệ, ví dụ `"Newpass123!"`), để phát hiện tài khoản cũ bị ghi đè.

| Mã | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ |
|---|---|---|---|---|---|
| IT-01 | ST-01 | EV-05 | 4xx, không phải 5xx (KQ-TỪCHỐI) | ST-01: EP-02 đăng nhập E / `Password123` không thành công | R-04, CH-spec-02 phương án c, GĐ-01 |
| IT-02 | ST-02 | EV-01 | 4xx, không phải 5xx | ST-02 giữ nguyên: EP-02 đăng nhập E / P1 trả 200; đăng nhập E / P2 không thành công; EP-04 (token của E / P1) trả `name` = N1 | R-03, CH-spec-02 phương án c, GĐ-01 |
| IT-03 | ST-02 | EV-02 | 4xx, không phải 5xx | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-04 | ST-02 | EV-03 | 4xx, không phải 5xx (token admin không cho vượt quy tắc email duy nhất) | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-05 | ST-02 | EV-04 | 4xx, không phải 5xx | Như IT-02 | R-03, GĐ-02, GĐ-01 |
| IT-06 | ST-02 | EV-05 | 4xx, không phải 5xx | Như IT-02, với P2 = `"Password123"` | R-03, R-04, GĐ-01 |

### 8. Tiền điều kiện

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

### 9. Tóm tắt

| Mục | Số lượng |
|---|---|
| Trạng thái | 2 (ST-01 đầu, ST-02 cuối) |
| Sự kiện | 5 |
| Ô bảng trạng thái | 10 = 4 TR + 6 IT |

Số test case tối thiểu để phủ mọi `TR` và `IT` (0-switch cộng mọi cặp không hợp lệ): 10. Hai ô có thể dùng chung test case với S1:

- TR-01 trùng request hợp lệ cơ bản của S1 (EC-09, EC-21, EC-43, EC-44).
- IT-01 trùng lớp EC-36 của S1.

Số test case mới cần thêm cho S2: Khoảng 8 (TR-02, TR-03, TR-04, IT-02 đến IT-06).
