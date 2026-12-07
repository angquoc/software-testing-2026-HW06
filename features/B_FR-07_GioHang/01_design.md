# FR-07 Giỏ hàng: Thiết kế sau duyệt (S0 đến S4)

- Feature: FR-07 Giỏ hàng, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Ngày duyệt: 2026-12-07 (+0700)
- Bản AI làm gốc: `ai_raw/s0_spec.md`, `ai_raw/s1_domain.md`, `ai_raw/s2_state.md`, `ai_raw/s3_security.md`, `ai_raw/s4_schema.md` (không có bản `_vN`); test case ở `ai_raw/s5_testcases.md`
- Bài học dùng khi duyệt: `L-01` (thêm vào skill sau khi sinh S5; bản AI ghi "Bài học đã có lúc sinh: Không")
- Người quyết định: Sinh viên. AI soạn file theo câu trả lời của sinh viên; mọi thay đổi ở mục 7.
- Cập nhật ở bước `extend` (2026-12-08): Thêm GĐ-28, GĐ-29, SX-13 đến SX-17 và endpoint phụ `GET /api/admin/users` (mục 7, dòng 11 đến 15). Test case phủ các mục này ở `03_extend.md`.

File này là bản đầy đủ của S0 đến S4 sau duyệt. Mục 2 đến 6 chép phần Giả định và Nội dung của từng bản AI rồi áp các thay đổi; phần đầu file (header) và các mục "Câu hỏi cho sinh viên", "Quyết định của sinh viên" của bản AI được thay bằng mục 1.

## 1. Câu hỏi đã chốt

| Câu hỏi | Sinh viên chọn | Lý do |
|---|---|---|
| CH-spec-01 | a: `GET` 200; `POST` 200 hoặc 201 | Theo đề xuất của AI |
| CH-spec-02 | a: 401 hoặc 403 | Theo đề xuất của AI |
| CH-spec-03 | a: Đúng 400 | Theo đề xuất của AI |
| CH-spec-04 | a: Giỏ không tin giá client gửi; sinh viên bổ sung `name` cũng lấy theo sản phẩm gốc (GĐ-05 sửa) | Theo đề xuất của AI, mở rộng sang `name` |
| CH-spec-05 | a: `quantity` số nguyên ≥ 1, không có cận trên | Theo đề xuất của AI |
| CH-spec-06 | a: 400 hoặc 404, giỏ không đổi | Theo đề xuất của AI |
| CH-spec-07 | a: Cộng dồn `quantity`, cùng sản phẩm là cùng `id` | Theo đề xuất của AI |
| CH-spec-08 | a: S4 chỉ kiểm phần suy ra được của `GET`; sinh viên bổ sung: `POST /api/cart` chỉ kiểm response là JSON hợp lệ | Theo đề xuất của AI, thêm quyết định cho `POST` |
| CH-spec-09 | a: Kiểm cả cách ly giữa 2 user lẫn đăng nhập lại bằng token mới vẫn giữ giỏ | Khác đề xuất b của AI: Sinh viên muốn kiểm cả phần đăng nhập lại |
| CH-state-01 | a: IT-02 chỉ kiểm giỏ vẫn rỗng, không kiểm status của checkout | Theo đề xuất của AI |

Giả định: Giữ cả GĐ-01 đến GĐ-27. Sửa nội dung GĐ-05, GĐ-09, GĐ-25 (mục 7). Sinh viên xác nhận giữ nguyên GĐ-18 (sau S1) và GĐ-23 (sau S3) khi được hỏi.

## 2. S0 Trích đặc tả

Chép từ `ai_raw/s0_spec.md` (mục Giả định và Nội dung), đã áp các thay đổi ở mục 7.

### Giả định

Câu hỏi đi kèm (CH-spec-01 đến CH-spec-09) đã chốt ở mục 1.

- GĐ-01: `GET /api/cart` thành công trả 200, body JSON. Lý do: Mọi endpoint có nêu phản hồi trong `api_specification.md` đều dùng 200 OK. Dùng ở: S1 lớp hợp lệ của EP-01, S4. Câu hỏi: CH-spec-01.
- GĐ-02: `POST /api/cart` thành công trả 200 hoặc 201. Lý do: Đặc tả không nêu; `POST /api/register` (cũng tạo dữ liệu) dùng 200 OK, còn thông lệ REST cho tạo mới là 201. Chọn một mã sẽ thành tự đặt quy tắc. Dùng ở: S1 lớp hợp lệ của EP-02, S4. Câu hỏi: CH-spec-01.
- GĐ-03: Request không có token, token sai định dạng, sai chữ ký hoặc hết hạn bị từ chối với 401 hoặc 403; response không chứa dữ liệu giỏ; giỏ không đổi. Lý do: R-01, R-13 bắt buộc token hợp lệ nhưng không nêu mã. Dùng ở: S1 biến header, S2, S3. Câu hỏi: CH-spec-02.
- GĐ-04: Body `POST /api/cart` không hợp lệ (thiếu `id` hoặc `quantity`, sai kiểu so với body mẫu, JSON hỏng, body rỗng) trả 400; giỏ không đổi. Kiểu lấy theo body mẫu: `id`, `price`, `quantity` là số; `name` là chuỗi. `name` và `price` có bắt buộc hay không tùy CH-spec-04. Lý do: 400 là thông lệ REST cho dữ liệu sai; đặc tả không nêu. Dùng ở: S1, S4. Câu hỏi: CH-spec-03.
- GĐ-05: Giá và tên trong giỏ là giá và tên của sản phẩm gốc trên hệ thống (đọc bằng `GET /api/products/:id`); không tin `price`, `name` do client gửi. Client gửi giá trị khác sản phẩm gốc thì giỏ không lưu giá trị đó (bỏ qua giá trị client, hoặc từ chối request với 400; chi tiết ở GĐ-18). Lý do: R-08 nói tổng tiền thanh toán tính tự động từ giỏ và người dùng không được chỉnh trực tiếp; nếu giỏ lưu giá client gửi thì client chỉnh được tổng tiền gián tiếp. Dùng ở: S1 biến `price`, S3. Câu hỏi: CH-spec-04.
- GĐ-06: `quantity` hợp lệ là số nguyên ≥ 1, không có cận trên; 0, số âm, số thập phân trả 400. Lý do: R-07 (ô Số lượng ở trang chi tiết sản phẩm, nơi bấm "Thêm vào giỏ hàng"). Dùng ở: S1 biến `quantity`. Câu hỏi: CH-spec-05.
- GĐ-07: `id` không thuộc sản phẩm nào trên hệ thống trả 400 hoặc 404; giỏ không đổi. Lý do: Body mẫu cho thấy `id` là mã sản phẩm ("Sản phẩm A"); đặc tả không nêu mã lỗi. Dùng ở: S1 biến `id`. Câu hỏi: CH-spec-06.
- GĐ-08: Hai sản phẩm là "cùng một sản phẩm" khi trùng `id`. Thêm lại cùng `id` thì giỏ vẫn một dòng, số lượng bằng tổng các `quantity` đã gửi (ví dụ 2 rồi 3 thành 5). Lý do: R-04 nói tăng số lượng nhưng không nói tăng bao nhiêu; body có `quantity` nên cộng dồn là cách đọc sát nhất. Dùng ở: S1, S2. Câu hỏi: CH-spec-07.
- GĐ-09: Body của `GET /api/cart` có danh sách các dòng trong giỏ; mỗi dòng có ít nhất `id` và `quantity`, cùng tên trường như body mẫu của `POST /api/cart`. Vỏ ngoài chốt ở GĐ-25 (mảng ở gốc). Lý do: Đặc tả không nêu body nào cho mục 4.1. Dùng ở: S4, kiểm tác dụng phụ của mọi test case `POST`. Câu hỏi: CH-spec-08.
- GĐ-10: Giỏ gắn với user của token: User khác không thấy và không sửa được giỏ này; cùng user đăng nhập lại (token mới) vẫn thấy giỏ cũ. Lý do: Giỏ yêu cầu token (R-01), token là danh tính của user (R-11); OWASP API1. Dùng ở: S2, S3. Câu hỏi: CH-spec-09.
- GĐ-11: Body của response lỗi là JSON nhưng không kiểm tên trường, vì đặc tả không định nghĩa định dạng lỗi. Test case lỗi chỉ kiểm status, body không chứa dữ liệu giỏ, và giỏ không đổi (đọc lại bằng `GET /api/cart`). Dùng ở: S4, S5.
- GĐ-12: Trường không có trong body mẫu (ví dụ `user_id`, `total_amount`, `role`) không có tác dụng: Không ghi vào giỏ của user khác, không đổi giá. Lý do: OWASP API3 (mass assignment); R-09 cùng tinh thần. Dùng ở: S3.
- GĐ-13: Thứ tự các dòng trong giỏ không xác định; test case không dựa vào thứ tự, tìm dòng theo `id`. Dùng ở: S4, S5.
- GĐ-14: User chưa thêm gì vào giỏ (ví dụ user vừa đăng ký) có giỏ rỗng; `GET /api/cart` trả 200 với danh sách rỗng, không trả lỗi. Lý do: R-06 nói có trạng thái giỏ trống. Dùng ở: S2 trạng thái đầu.
- GĐ-15: Đặc tả không cấm admin dùng giỏ (R-16 không liệt kê `/api/cart` trong nhóm API admin). Không viết test case khẳng định admin bị chặn hay được phép dùng giỏ. Dùng ở: S3 (ô không áp dụng).
- GĐ-16: Giảm số lượng và xóa dòng trong giỏ: Giao diện có nút +/- và nút Xóa (R-05), nhưng đặc tả API không có endpoint nào cho việc này và README nhóm mục 8.1 chỉ gán `GET`, `POST /api/cart` cho FR-07. Hai thao tác này nằm ngoài phạm vi; `quantity` âm không phải cách giảm số lượng (theo GĐ-06). Dùng ở: S1, S2.

### Nội dung

#### 1. Endpoint

| EP | Method | Path | Xác thực | Mô tả ngắn | Nguồn |
|---|---|---|---|---|---|
| EP-01 | GET | `/api/cart` | `Authorization: Bearer <token>` | Lấy giỏ hàng | `api_specification.md` mục 4, 4.1 |
| EP-02 | POST | `/api/cart` | `Authorization: Bearer <token>` | Thêm vào giỏ hàng | `api_specification.md` mục 4, 4.2 |

Endpoint phụ, chỉ dùng để chuẩn bị dữ liệu hoặc kiểm tác dụng phụ, không phải đối tượng test của FR-07 (README nhóm mục 8.1 cho phép gọi endpoint của FR khác để chuẩn bị dữ liệu):

| Method | Path | Dùng để | Nguồn |
|---|---|---|---|
| POST | `/api/login` | Lấy token của user test, của user thứ hai, của admin | `api_specification.md` mục 1.2 |
| POST | `/api/register` | Tạo user mới (giỏ rỗng, user thứ hai cho kiểm cách ly giỏ) | `api_specification.md` mục 1.1 |
| GET | `/api/products`, `/api/products/:id` | Lấy `id`, `name`, `price` thật của sản phẩm để thêm vào giỏ và so giá | `api_specification.md` mục 3.1, 3.2 |
| POST | `/api/checkout` | Sự kiện làm giỏ được xóa (R-10) | `api_specification.md` mục 4.3 |
| GET | `/api/admin/users` | Kiểm user thường vẫn không có quyền admin sau khi gửi `role` trong body giỏ (SX-16, thêm ở bước `extend`) | `api_specification.md` mục 6.1 |

#### 2. Tham số

EP-01 `GET /api/cart`:

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | Chuỗi `Bearer <token>` | Có | Token JWT hợp lệ (R-01, R-11, R-13) | `api_specification.md` mục 4; SRS FR-02, mục 9 SEC-02 |

Đặc tả không nêu query hay path parameter nào cho EP-01.

EP-02 `POST /api/cart`:

| Tên | Vị trí | Kiểu | Bắt buộc | Ràng buộc đặc tả nêu | Nguồn |
|---|---|---|---|---|---|
| `Authorization` | header | Chuỗi `Bearer <token>` | Có | Token JWT hợp lệ (R-01, R-11, R-13) | `api_specification.md` mục 4; SRS FR-02, mục 9 SEC-02 |
| `id` | body | Không nêu; mẫu là số `1` | Không nêu | Không nêu. Body mẫu ghép với `"name": "Sản phẩm A"` nên đây là mã sản phẩm | `api_specification.md` mục 4.2 |
| `name` | body | Không nêu; mẫu là chuỗi `"Sản phẩm A"` | Không nêu | Không nêu | `api_specification.md` mục 4.2 |
| `price` | body | Không nêu; mẫu là số `100000` | Không nêu | Không nêu ở mục giỏ hàng. Liên quan: R-08, R-09 (client không quyết định tổng tiền) | `api_specification.md` mục 4.2; SRS FR-08 |
| `quantity` | body | Không nêu; mẫu là số `2` | Không nêu | Không nêu ở mục giỏ hàng. Liên quan: R-07 (số nguyên dương, tối thiểu là 1, ở ô nhập của FR-06) | `api_specification.md` mục 4.2; SRS FR-06 |
| `Content-Type` | header | Không nêu | Không nêu | Đặc tả ghi "Body (JSON)" | `api_specification.md` mục 4.2 |

Body mẫu nguyên văn (`api_specification.md` mục 4.2):

```json
{
  "id": 1,
  "name": "Sản phẩm A",
  "price": 100000,
  "quantity": 2
}
```

#### 3. Response đã định nghĩa

Đặc tả không định nghĩa response nào cho hai endpoint của FR-07. Mục 4.1 và 4.2 chỉ có endpoint (và body request cho 4.2).

EP-01 `GET /api/cart`:

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| Không nêu | Không nêu | Không có | `api_specification.md` mục 4.1 |

EP-02 `POST /api/cart`:

| Mã status | Khi nào | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| Không nêu | Không nêu | Không có | `api_specification.md` mục 4.2 |

Response của endpoint phụ có nêu trong đặc tả (dùng ở tiền điều kiện):

| Endpoint | Mã status | Body mẫu (nguyên văn) | Nguồn |
|---|---|---|---|
| `POST /api/login` | 200 | "Trả về chuỗi JWT `token` và thông tin `user`." | `api_specification.md` mục 1.2 |
| `POST /api/register` | 200 | `{"message": "User registered successfully", "id": 1}` | `api_specification.md` mục 1.1 |

#### 4. Quy tắc

| R | Câu trích nguyên văn | Nguồn (file, mục) | Endpoint liên quan |
|---|---|---|---|
| R-01 | "Yêu cầu Header: `Authorization: Bearer <token>`" | `api_specification.md` mục 4 (áp cho cả mục 4.1 đến 4.6) | EP-01, EP-02 |
| R-02 | "4.1 Lấy giỏ hàng. Endpoint: `GET /api/cart`" | `api_specification.md` mục 4.1 | EP-01 |
| R-03 | "4.2 Thêm vào giỏ hàng. Endpoint: `POST /api/cart`", kèm body mẫu ở mục 2 | `api_specification.md` mục 4.2 | EP-02 |
| R-04 | "Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng, không tạo dòng mới." | SRS FR-07 | EP-02, kiểm bằng EP-01 |
| R-05 | "Hiển thị danh sách sản phẩm với các cột: Sản phẩm, Đơn giá, Số lượng (có nút +/- để chỉnh), Thành tiền, Thao tác." | SRS FR-07 | EP-01 (gián tiếp: Dữ liệu một dòng giỏ gồm sản phẩm, đơn giá, số lượng; thành tiền suy ra được) |
| R-06 | "Giỏ hàng trống phải có hình minh họa và thông báo rõ ràng." | SRS FR-07 | EP-01 (gián tiếp: Có trạng thái giỏ trống) |
| R-07 | "Có ô nhập Số lượng (chỉ nhận số nguyên dương, tối thiểu là 1)." | SRS FR-06 | EP-02 (`quantity`, xem CH-spec-05) |
| R-08 | "Tổng tiền thanh toán được tính tự động từ giỏ hàng và không cho phép người dùng chỉnh sửa trực tiếp." | SRS FR-08 | EP-02 (`price`, xem CH-spec-04) |
| R-09 | "Backend phải tự tính lại tổng tiền; không chấp nhận giá trị `total_amount` do client gửi lên." | SRS FR-08 | EP-02 (gián tiếp, xem CH-spec-04) |
| R-10 | "Sau thanh toán thành công, giỏ hàng được xóa." | SRS FR-08 | EP-01 (sự kiện `POST /api/checkout` đưa giỏ về trống) |
| R-11 | "Đăng nhập thành công trả về JWT Token. Token được lưu phía client và gửi kèm tất cả các yêu cầu có xác thực qua header `Authorization: Bearer <token>`." | SRS FR-02 | EP-01, EP-02 |
| R-12 | "Phản hồi thành công (200 OK): Trả về chuỗi JWT `token` và thông tin `user`." | `api_specification.md` mục 1.2 | Tiền điều kiện của EP-01, EP-02 |
| R-13 | "SEC-02: Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ." | SRS mục 9 | EP-01, EP-02 |
| R-14 | "SEC-04: Mọi dữ liệu từ user nhập vào khi hiển thị trên UI phải được escape đúng cách, không dùng `innerHTML` trực tiếp." | SRS mục 9 | EP-02 (`name` do user gửi, hiện ở trang giỏ hàng), EP-01 |
| R-15 | "SEC-05: Truy vấn CSDL phải dùng Parameterized Query, không nối chuỗi trực tiếp." | SRS mục 9 | EP-02 (`id`, `name`, `price`, `quantity`) |
| R-16 | "Tất cả các API Admin (`/api/admin/*`) và các API có tính ảnh hưởng dữ liệu (`POST/PUT/DELETE /api/products`, `/api/categories`, `/api/coupons`) đều phải yêu cầu: 1. Token JWT hợp lệ. 2. `role = 'admin'` trong Token." | SRS FR-12 | EP-01, EP-02 (gián tiếp: `/api/cart` không thuộc danh sách, nên không đòi quyền admin) |
| R-17 | "Tài khoản mặc định: Admin: `admin@eshop.com` / `Admin123!`; User test: `test@eshop.com` / `Test1234!`" | SRS mục 1 | Tiền điều kiện |
| R-18 | "Base URL: `http://localhost:3000`" | `api_specification.md` đầu file | EP-01, EP-02 |

Yêu cầu bảo mật của SRS mục 9 và mức liên quan tới FR-07 (để S3 dùng):

| SEC | Liên quan | Lý do |
|---|---|---|
| SEC-01 | Không | Về lưu mật khẩu; giỏ hàng không nhận hay trả mật khẩu |
| SEC-02 | Có | Cả hai endpoint yêu cầu token (R-01, R-13) |
| SEC-03 | Không trực tiếp | Giỏ không phải API admin (R-16); không có yêu cầu kiểm role |
| SEC-04 | Một phần | `name` do client gửi được lưu và hiện ở trang giỏ hàng; API chỉ kiểm được dữ liệu lưu và trả về ra sao, việc escape nằm ở giao diện |
| SEC-05 | Có | Tham số body có thể đi vào truy vấn CSDL; kiểm qua payload injection không làm lỗi 500, không lộ dữ liệu |
| SEC-06 | Không | Về API cập nhật hồ sơ |
| SEC-07 | Không | Về OTP đặt lại mật khẩu |

Câu của FR-07 và các FR liên quan chỉ nói về giao diện, không đưa thành quy tắc cho API:

| Câu trích nguyên văn | Nguồn | Vì sao không đưa vào API |
|---|---|---|
| "Nút Xóa sản phẩm phải có dialog xác nhận trước khi thực hiện." | SRS FR-07 | Dialog là giao diện; đặc tả API không có endpoint xóa dòng giỏ (GĐ-16) |
| "Có nút Tiếp tục mua sắm để quay về trang chủ." | SRS FR-07 | Điều hướng giao diện |
| "Tổng tiền hiển thị nhãn chính xác: "Tổng cộng" (không phải "Tổng tạm tính")." | SRS FR-07 | Nhãn giao diện; đặc tả không nói API có trả tổng tiền hay không |
| "Link "Giỏ hàng" phải hiển thị badge số lượng sản phẩm trong giỏ." | SRS FR-23 | Giao diện |
| "Sau khi bấm "Thêm vào giỏ", phải có phản hồi trực quan (toast/badge)." | SRS FR-24 | Giao diện |
| "Khi xóa item khỏi giỏ phải có dialog xác nhận." | SRS FR-24 | Giao diện, giống dòng đầu |

#### 5. Đặc tả không nói

| Mã | Chỗ thiếu | Ảnh hưởng tới bước nào | Câu hỏi / giả định đề xuất |
|---|---|---|---|
| CH-spec-01 | Mã status thành công của EP-01, EP-02 | S1, S4, S5 | GĐ-01, GĐ-02 |
| CH-spec-02 | Mã status khi thiếu token, token sai, token hết hạn | S1, S3, S4 | GĐ-03 |
| CH-spec-03 | Mã status khi body sai; trường nào bắt buộc; kiểu dữ liệu | S1, S4 | GĐ-04 |
| CH-spec-04 | Giỏ có tin `price`, `name` client gửi không; quan hệ với R-08, R-09 | S1, S3 | GĐ-05 |
| CH-spec-05 | Ràng buộc của `quantity` ở API; cận trên | S1 | GĐ-06 |
| CH-spec-06 | `id` không thuộc sản phẩm nào | S1 | GĐ-07 |
| CH-spec-07 | "Tăng số lượng" tăng bao nhiêu; thế nào là "cùng một sản phẩm" | S1, S2 | GĐ-08 |
| CH-spec-08 | Body của `GET /api/cart` và `POST /api/cart` | S4 | GĐ-09 |
| CH-spec-09 | Giỏ gắn với user hay với token; cách ly giỏ giữa các user | S2, S3 | GĐ-10 |
| GĐ-11 | Định dạng body lỗi | S4, S5 | Chỉ kiểm status, không lộ dữ liệu giỏ, giỏ không đổi |
| GĐ-12 | Trường thừa trong body (`user_id`, `total_amount`, `role`) | S3 | Không có tác dụng |
| GĐ-13 | Thứ tự dòng trong giỏ | S4, S5 | Không xác định, tìm dòng theo `id` |
| GĐ-14 | Giỏ của user chưa thêm gì | S2 | Giỏ rỗng, 200 |
| GĐ-15 | Admin có được dùng giỏ không | S3 | Không test |
| GĐ-16 | Giảm số lượng, xóa dòng qua API | S1, S2 | Ngoài phạm vi |

Các chỗ khác đặc tả không nói, ghi để S1 đến S4 biết, không cần chốt riêng:

- Giới hạn độ dài và ký tự của `name`: Không nêu. S1 chỉ xét chuỗi rỗng, rất dài, ký tự đặc biệt khi có lý do (SEC-04, SEC-05), không đặt biên độ dài.
- Giới hạn số dòng trong giỏ, phân trang: Không nêu. Không test.
- `GET /api/cart` có trả thành tiền từng dòng hay tổng tiền không: Không nêu (R-05 và câu "Tổng cộng" chỉ là giao diện). Không kiểm.
- Thời gian sống của giỏ: Đặc tả chỉ nói giỏ được xóa sau thanh toán thành công (R-10). `WORKFLOW.md` mục 6 ghi giỏ mất khi restart backend; đây là thông tin môi trường, không phải đặc tả, chỉ dùng để biết mỗi lượt chạy phải tự tạo giỏ.

#### 6. Hướng dẫn khảo sát cho sinh viên

Gọi thử mỗi endpoint một lần trong Postman và chụp ảnh (request, status, body). Ảnh khảo sát chỉ cho biết hệ thống đang làm gì; không dùng làm kết quả mong đợi. Từ bước `postman` mới dùng ảnh để lấy tên trường thật khi viết script.

Mọi request gắn header `X-Student-Id: 23120061`. Backend chạy ở `http://localhost:3000`.

Chuẩn bị (không cần chụp):

1. `POST /api/login`, body `{"email": "test@eshop.com", "password": "Test1234!"}`. Chép `token` trong response.
2. `GET /api/products`. Chọn một sản phẩm, ghi `id`, `name`, `price` của nó (đặc tả không liệt kê sản phẩm mẫu).

Khảo sát (thứ tự này để ảnh `GET` thấy được hình dạng một dòng trong giỏ):

| Ảnh | Request |
|---|---|
| `survey/EP-02.png` | `POST /api/cart`, header `Authorization: Bearer <token>`, `Content-Type: application/json`, body `{"id": <id sản phẩm>, "name": "<tên sản phẩm>", "price": <giá sản phẩm>, "quantity": 2}` |
| `survey/EP-01.png` | `GET /api/cart`, header `Authorization: Bearer <token>` |

Nếu ảnh cho thấy hành vi khác đặc tả hoặc lộ ra chỗ đặc tả không nói (ví dụ mã status, tên trường của body), ghi vào `01_design.md` ở bước `review`, không sửa file này.

## 3. S1 Phân hoạch miền và giá trị biên

Chép từ `ai_raw/s1_domain.md` (mục Giả định và Nội dung), đã áp các thay đổi ở mục 7.

### Giả định

GĐ-01 đến GĐ-16 ở mục 2. Giả định mới của bước này:

- GĐ-17: Bước của `price` là 1 (đồng). Lý do: Đặc tả không nêu độ chính xác của tiền; body mẫu dùng số nguyên `100000`, SRS dùng đơn vị ₫ không có phần lẻ. Dùng ở: BV-04, BV-05, BV-06.
- GĐ-18: Với `name` và `price`, mọi giá trị client gửi khác sản phẩm gốc (khác giá trị, rỗng, thiếu, sai kiểu) cho một trong hai kết quả, cả hai đều đúng: (1) 200 hoặc 201 và dòng của `id` đó trong giỏ có `name` bằng tên gốc, `price` bằng giá gốc; (2) 400 và giỏ không đổi. Sai đặc tả là khi giỏ lưu giá trị client gửi. Lý do: GĐ-05 (đã bổ sung) nói không tin giá trị client nhưng đặc tả không nói server bỏ qua hay từ chối; GĐ-04 ("sai kiểu thì 400") không áp cho hai trường này, vì server bỏ qua hẳn trường thì không cần kiểm kiểu. Dùng ở: EC-20 đến EC-23, EC-25 đến EC-30, BV-04, BV-06.

### Nội dung

Ký hiệu dùng trong bảng:

- P, N: Giá và tên của sản phẩm gốc, đọc bằng `GET /api/products/:id` ngay trước request.
- "Giỏ không đổi": `GET /api/cart` bằng token hợp lệ của cùng user, trước và sau request, cho cùng các dòng (so theo `id` và `quantity`, không theo thứ tự, GĐ-13), đọc bằng cách đọc giỏ đã xác nhận.
- Cách đọc giỏ: Body của `GET /api/cart` là mảng dòng ở gốc (GĐ-25). Đầu mỗi lượt chạy, cách đọc giỏ được xác nhận trên một giỏ có hàng: Một user kiểm tra thêm X (2) rồi gọi `GET /api/cart`, khẳng định đọc được dòng X với `quantity` 2 (mục 4, phần 8). Mọi kiểm phủ định ("giỏ không đổi", "giỏ vẫn rỗng", "không có dòng X") chỉ dùng cách đọc đã xác nhận này (L-01).
- Mọi request có body JSON gửi header `Content-Type: application/json` (`api_specification.md` mục 4.2 ghi "Body (JSON)").
- "Bị từ chối": 401 hoặc 403, body không chứa chuỗi tên của sản phẩm đang có trong giỏ (ví dụ N); cách kiểm này không phụ thuộc cấu trúc JSON (GĐ-03, GĐ-11, L-01).

#### 1. Biến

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
| V-12 | Body của GET | EP-01 | Response | output | JSON | Mảng dòng ở gốc, mỗi dòng có ít nhất `id`, `quantity` (GĐ-09, GĐ-25) | GĐ-09, CH-spec-08 |
| V-13 | Body của POST | EP-02 | Response | output | JSON | JSON hợp lệ, không kiểm trường (quyết định của sinh viên ở S0) | CH-spec-08 |
| V-14 | Dòng trong giỏ sau POST (tác dụng phụ) | EP-02, đọc bằng EP-01 | Response của GET | output | Object | `name` = N, `price` = P, `quantity` = tổng các lần thêm cùng `id` | R-04, GĐ-05, GĐ-08 |

Lớp không đưa vào, có lý do:

- Token hết hạn (V-01, V-02): Đặc tả không nêu thời hạn token và không có endpoint đăng xuất, nên không tạo được token hết hạn mà không biết khóa ký. Không có lớp.
- Token của admin (V-01, V-02): GĐ-15, không viết kết quả mong đợi.
- `name` chứa HTML, script, chuỗi SQL; trường thừa trong body (`user_id`, `total_amount`): Thuộc S3 (SEC-04, SEC-05, GĐ-12), không lặp ở đây.
- `id` bằng 0 hoặc số âm: Cùng lớp với EC-18 (không thuộc sản phẩm nào); đặc tả không nói mã sản phẩm bắt đầu từ đâu, nên không có biên cho `id`.

#### 2. Lớp tương đương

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
| EC-45 | V-10 | GET bằng token của user khác | Hợp lệ | User A đã thêm X; user B đã thêm Y rồi gọi GET | 200; giỏ của B có dòng Y, không có dòng X | R-11, GĐ-10, L-01 |
| EC-46 | V-10 | GET bằng token mới của cùng user | Hợp lệ | User A đã thêm X, đăng nhập lại lấy token mới rồi gọi GET | 200; vẫn có dòng X, `quantity` như trước | GĐ-10 (CH-spec-09 a) |
| EC-47 | V-10 | POST bằng token của user khác | Hợp lệ | User A đã thêm X; user B POST Y | 200 hoặc 201; giỏ của A không đổi (không có Y) | R-11, GĐ-10 |
| EC-48 | V-07 | Mảng JSON rỗng | Không hợp lệ | `[]` | 400; giỏ không đổi | R-03, GĐ-04 |

#### 3. Giá trị biên

`quantity` có một đầu biên (LB = 1, R-07, GĐ-06); UB không xác định nên chỉ lấy 3 điểm của LB. `price` có miền một điểm (chỉ P hợp lệ, GĐ-05), nên LB = UB = P (sản phẩm mẫu phải có P ≥ 2 để LB-1 = P - 1 là số dương, thuộc EC-25): LB-1 = P-1, LB = UB = P, UB+1 = P+1; điểm LB+1 và UB-1 trùng ra ngoài miền nên không lấy riêng. `id` và `name` không có biên trong đặc tả.

| Mã | Biến | Biên (LB / UB) | Điểm | Giá trị | Thuộc lớp | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| BV-01 | V-06 | LB = 1 | LB-1 | `"quantity": 0` | EC-32 | 400; giỏ không đổi | R-07, GĐ-06 |
| BV-02 | V-06 | LB = 1 | LB | `"quantity": 1` | EC-31 | 200 hoặc 201; dòng có `quantity` = 1 | R-07, GĐ-06 |
| BV-03 | V-06 | LB = 1 | LB+1 | `"quantity": 2` | EC-31 | 200 hoặc 201; dòng có `quantity` = 2 | R-07, GĐ-06 |
| BV-04 | V-05 | LB = UB = P | LB-1 | `"price": P - 1` | EC-25 | Theo GĐ-18: Dòng có `price` = P, hoặc 400 và giỏ không đổi | GĐ-05, GĐ-17, GĐ-18 |
| BV-05 | V-05 | LB = UB = P | LB = UB | `"price": P` | EC-24 | 200 hoặc 201; dòng có `price` = P | GĐ-05, GĐ-17 |
| BV-06 | V-05 | LB = UB = P | UB+1 | `"price": P + 1` | EC-26 | Theo GĐ-18 | GĐ-05, GĐ-17, GĐ-18 |

#### 4. Tóm tắt

- Biến: 14 (10 input, trong đó 3 biến ngầm V-08, V-09, V-10; 4 output).
- Lớp tương đương: 48 (15 hợp lệ, 33 không hợp lệ; EC-48 thêm ở bước duyệt).
- Điểm biên: 6 (`quantity` 3, `price` 3).
- Số test case tối thiểu để phủ (ước tính): Khoảng 44.
  - 33 test case cho 33 lớp không hợp lệ (mỗi lớp một request).
  - Khoảng 7 test case cho 15 lớp hợp lệ. EC-01, EC-07, EC-13, EC-19, EC-24, EC-31, EC-37, EC-40, EC-44 gộp được vào 1 hoặc 2 request; EC-41, EC-42, EC-43, EC-45, EC-46, EC-47 mỗi lớp cần dữ liệu riêng.
  - 4 test case cho điểm biên không trùng giá trị đại diện của lớp: BV-01, BV-02, BV-04, BV-06 (BV-03 trùng EC-31, BV-05 trùng EC-24).
- Nhiều lớp ở đây trùng với mục của S2 (giỏ rỗng, giỏ có hàng) và S3 (cách ly giỏ, token sai). S5 ghi nhiều mã truy vết cho một test case thay vì tạo test case trùng.

## 4. S2 Mô hình chuyển trạng thái

Chép từ `ai_raw/s2_state.md` (mục Giả định và Nội dung), đã áp các thay đổi ở mục 7.

### Giả định

GĐ-01 đến GĐ-16 ở mục 2, GĐ-17 và GĐ-18 ở mục 3. Giả định mới của bước này:

- GĐ-19: `POST /api/checkout` khi giỏ rỗng: Đặc tả không nói thanh toán giỏ rỗng trả gì (thuộc FR-08). FR-07 chỉ kiểm giỏ vẫn rỗng sau request (đọc bằng `GET /api/cart`), không kiểm status của checkout. Dùng ở: IT-02. Câu hỏi: CH-state-01.
- GĐ-20: `GET /api/cart` chỉ đọc, không làm đổi giỏ; gọi hai lần liên tiếp cho cùng kết quả. Lý do: GET là phương thức an toàn theo thông lệ HTTP; đặc tả ghi mục 4.1 là "Lấy giỏ hàng". Dùng ở: TR-01, TR-04.
- GĐ-21: `POST /api/checkout` thành công trả 2xx (đặc tả mục 4.3 không nêu mã). Request checkout gửi `total_amount` đúng bằng tổng P × `quantity` của giỏ, để lần chuyển không bị chặn bởi chuyện tính tiền của FR-08 (R-09). Nếu checkout trả lỗi thì TR-07 không kết luận được về FR-07, ghi là bị chặn bởi FR-08 chứ không phải bug của giỏ. Dùng ở: TR-07, mục 8.

### Nội dung

#### 1. Chọn đối tượng

Mô hình một máy trạng thái cho giỏ hàng của một user. Lý do:

- Đặc tả nói tới hai tình trạng của giỏ: Giỏ trống (R-06) và giỏ có sản phẩm (R-04, R-05); và ba việc làm giỏ thay đổi hoặc không: Thêm sản phẩm (R-03), thêm lại cùng sản phẩm (R-04), thanh toán xong thì giỏ được xóa (R-10).
- Giỏ không có trạng thái được đặt tên trong đặc tả (khác với đơn hàng ở FR-10), nên trạng thái ở đây là trạng thái nội dung của giỏ: Rỗng hoặc có hàng.
- Quyền truy cập (thiếu token, token sai, user khác đọc hay sửa giỏ) không đưa vào máy này mà để ở S3, theo mặc định của skill. Riêng việc cùng user đăng nhập lại vẫn giữ giỏ (GĐ-10, CH-spec-09 a) là sự kiện của chính chủ giỏ nên đưa vào đây (EV-05).
- Không đưa vào: Giảm số lượng, xóa dòng (GĐ-16, không có endpoint); restart backend (thông tin môi trường, không phải đặc tả); user khác thêm hàng (S1 EC-47, S3).

#### 2. Trạng thái

| Mã | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn |
|---|---|---|---|---|
| ST-01 | Rỗng | Giỏ của user không có dòng nào; `GET /api/cart` trả danh sách rỗng | Đầu (user vừa đăng ký, GĐ-14) | R-06, GĐ-14 |
| ST-02 | Có hàng | Giỏ có ít nhất 1 dòng | Không | R-04, R-05 |

Không có trạng thái cuối: Từ cả hai trạng thái đều còn sự kiện hợp lệ đi tiếp.

#### 3. Sự kiện

| Mã | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn |
|---|---|---|---|---|
| EV-01 | Xem giỏ | `GET /api/cart` | Chủ giỏ (token hợp lệ) | R-02 |
| EV-02 | Thêm sản phẩm hợp lệ | `POST /api/cart`, body `{"id": X, "name": N, "price": P, "quantity": q}` với X là sản phẩm có thật, q ≥ 1 | Chủ giỏ | R-03, R-04 |
| EV-03 | Thêm sản phẩm với body không hợp lệ | `POST /api/cart`, body có `quantity` 0 (đại diện; mọi lớp không hợp lệ trả 400 của S1 đều thuộc sự kiện này) | Chủ giỏ | R-07, GĐ-04, GĐ-06 |
| EV-04 | Thanh toán | `POST /api/checkout`, body `{"total_amount": <tổng P × q>, "shipping_address": "123 Le Loi, TP.HCM"}` | Chủ giỏ | R-10, `api_specification.md` mục 4.3 |
| EV-05 | Đăng nhập lại | `POST /api/login` cùng email, mật khẩu; các request sau dùng token mới | Chủ giỏ | R-11, GĐ-10 |

#### 4. Sơ đồ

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

#### 5. Bảng trạng thái

| Trạng thái | EV-01 Xem giỏ | EV-02 Thêm hợp lệ | EV-03 Thêm không hợp lệ | EV-04 Thanh toán | EV-05 Đăng nhập lại |
|---|---|---|---|---|---|
| ST-01 Rỗng | TR-01 → ST-01 | TR-02 → ST-02 | IT-01 | IT-02 | TR-03 → ST-01 |
| ST-02 Có hàng | TR-04 → ST-02 | TR-05 [X chưa có] → ST-02<br>TR-06 [X đã có] → ST-02 | IT-03 | TR-07 → ST-01 | TR-08 → ST-02 |

Số ô: 2 trạng thái × 5 sự kiện = 10 ô. Có 9 ô hợp lệ, 3 ô không hợp lệ (IT-01, IT-02, IT-03), nên 8 `TR` cộng 3 `IT` là 11 mã. Ô ST-02 × EV-02 có 2 `TR` vì guard (X đã có trong giỏ hay chưa) cho hai tác dụng phụ khác nhau: Thêm dòng mới hay cộng dồn số lượng (R-04).

#### 6. Lần chuyển hợp lệ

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

#### 7. Cặp không hợp lệ

| Mã | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ |
|---|---|---|---|---|---|
| IT-01 | ST-01 | EV-03 (`quantity` 0) | 400 | ST-01: `GET /api/cart` vẫn rỗng | R-07, GĐ-04, GĐ-06 |
| IT-02 | ST-01 | EV-04 | Không kiểm status của checkout (GĐ-19) | ST-01: `GET /api/cart` vẫn rỗng | R-10, GĐ-19 |
| IT-03 | ST-02 | EV-03 (thêm lại X đã có với `quantity` 0) | 400 | ST-02: `GET /api/cart` có dòng X với `quantity` như trước (không bị cộng, không bị xóa) | R-04, R-07, GĐ-04, GĐ-06 |

#### 8. Tiền điều kiện

Chuỗi request đưa giỏ vào từng trạng thái, dùng lại ở S5 và bước `postman`. Mỗi lượt chạy tạo user mới, không dùng giỏ của `test@eshop.com` (giỏ có thể còn hàng từ lượt trước). Mọi request có body JSON (đăng ký, đăng nhập, thêm vào giỏ, thanh toán) gửi header `Content-Type: application/json`.

| Đưa vào | Chuỗi request |
|---|---|
| ST-01 | 1. `POST /api/register`, body `{"name": "Cart Tester", "email": "cart_<timestamp>@test.com", "password": "Password123!"}` (body mẫu mục 1.1).<br>2. `POST /api/login` với email, mật khẩu đó; lưu `token`. |
| Sản phẩm mẫu X, Y | `GET /api/products`; chọn 2 sản phẩm khác nhau có `price` ≥ 2 (quyết định của sinh viên ở S1); lưu `id`, `name`, `price` của mỗi sản phẩm (X: `idX`, N, P; Y: `idY`, NY, PY). |
| Xác nhận cách đọc giỏ (chạy đầu folder FR-07, sau khi có X) | User mới (user kiểm tra), thêm X (2), gọi `GET /api/cart`; khẳng định body là mảng và có phần tử `id` = `idX`, `quantity` 2. Bước này fail thì mọi kiểm phủ định của folder không có giá trị (L-01). |
| ST-02 (1 dòng X) | Từ ST-01: `POST /api/cart`, body `{"id": idX, "name": N, "price": P, "quantity": 2}`. |
| ST-02 (2 dòng X, Y) | Từ ST-02 (1 dòng X): `POST /api/cart`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1}`. |
| Từ ST-02 về ST-01 | `POST /api/checkout`, body `{"total_amount": <tổng P × quantity>, "shipping_address": "123 Le Loi, TP.HCM"}` (GĐ-21). |
| Token mới (EV-05) | `POST /api/login` lại với cùng email, mật khẩu; lưu `token` mới, giữ token cũ để so sánh nếu cần. |

#### 9. Tóm tắt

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

## 5. S3 Ma trận bảo mật

Chép từ `ai_raw/s3_security.md` (mục Giả định và Nội dung), đã áp các thay đổi ở mục 7.

### Giả định

GĐ-01 đến GĐ-16 ở mục 2, GĐ-17, GĐ-18 ở mục 3, GĐ-19 đến GĐ-21 ở mục 4. Giả định mới của bước này:

- GĐ-22: Response của giỏ không chứa trường `password` (hay mật khẩu đã băm) của bất kỳ user nào, ở bất kỳ mức lồng nào của JSON. Lý do: SEC-01 (mật khẩu không lưu dạng plaintext), FR-19 ("không lộ mật khẩu"), OWASP API3 (lộ thuộc tính nhạy cảm). Dùng ở: SX-10.
- GĐ-23: Response lỗi không lộ chi tiết nội bộ: Stack trace, đường dẫn file mã nguồn (`.js`, `node_modules`), câu SQL, thông báo lỗi của CSDL (ví dụ `SQLITE_ERROR`). Response 500 cũng coi là sai, vì input của client không được làm hỏng server. Lý do: OWASP API8 (Security Misconfiguration); SRS FR-02 cùng tinh thần "không để lộ chi tiết nguyên nhân". Dùng ở: SX-04, SX-05, SX-12.
- GĐ-24: Tham số query lạ trên `GET /api/cart` (ví dụ `user_id`) không có tác dụng: Giỏ trả về luôn là giỏ của user trong token. Lý do: GĐ-10, OWASP API1. Dùng ở: SX-06, SX-15.
- GĐ-28: (Thêm ở bước `extend`.) `quantity` gửi lên, hoặc tổng sau cộng dồn, lớn hơn 2^53 - 1 (9007199254740991) thì hệ thống trả 400 và giỏ không đổi, hoặc trả 200, 201 và giỏ lưu đúng tổng. So giá trị trên body thô của `GET /api/cart`, không qua `JSON.parse`, vì phía client cũng làm tròn số lớn khi parse. Không trả 500, không lộ lỗi nội bộ (GĐ-23). Lý do: GĐ-06 không có cận trên; RFC 8259 mục 6 chỉ bảo đảm số nguyên trong khoảng [-(2^53)+1, 2^53-1] được trao đổi chính xác giữa các hệ; SRS mục 1 ghi backend là Node.js + Express + SQLite; OWASP API4. Dùng ở: SX-14.
- GĐ-29: (Thêm ở bước `extend`.) Method không có trong đặc tả trên `/api/cart` (`PUT`, `DELETE`) bị từ chối với 404 hoặc 405; không trả 500, không lộ lỗi nội bộ (GĐ-23); giỏ không đổi. Lý do: `api_specification.md` mục 4 chỉ định nghĩa `GET` (4.1) và `POST` (4.2) cho `/api/cart`; README nhóm mục 8.1 chỉ gán hai endpoint này cho FR-07 (GĐ-16); RFC 9110 mục 15.5.5 (404) và 15.5.6 (405); OWASP API8. Dùng ở: SX-17.

Mã status khi bị từ chối vì token theo GĐ-03 (401 hoặc 403, sinh viên chọn ở CH-spec-02). RFC 9110 dùng 401 cho chưa xác thực, 403 cho đã xác thực nhưng không có quyền; đặc tả không phân biệt nên giữ cả hai.

### Nội dung

#### 1. Yêu cầu bảo mật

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
| API4 | Unrestricted Resource Consumption | `quantity` cộng dồn vượt khoảng số nguyên trao đổi chính xác (GĐ-28, thêm ở bước `extend`) |
| API5 | Broken Function Level Authorization | Xét để ghi N/A: Giỏ không phải chức năng admin |
| API8 | Security Misconfiguration | Body JSON hỏng hoặc payload injection có thể làm server trả stack trace; header `Content-Type` sai và method không có trong đặc tả (thêm ở bước `extend`) |

Mục không đưa vào:

- Injection (OWASP Top 10 A03): Gộp vào cột SEC-05, vì SRS đã có yêu cầu riêng về truy vấn CSDL. NoSQL injection không xét vì SRS mục 1 ghi CSDL là SQLite.
- API6 (luồng nghiệp vụ nhạy cảm), API7 (SSRF), API9 (quản lý phiên bản API), API10 (dùng API bên thứ ba): Giỏ không gọi ra ngoài, đặc tả không có phiên bản API, và việc sửa giá đã xét ở API3.
- Token hết hạn (API2): Không tạo được trong hộp đen (S1, mục "Lớp không đưa vào").

#### 2. Ma trận

| Endpoint | SEC-01 | SEC-02 | SEC-03 | SEC-04 | SEC-05 | SEC-06 | SEC-07 | API1 | API2 | API3 | API4 | API5 | API8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EP-01 `GET /api/cart` | N/A: Không nhận, không lưu mật khẩu | SX-01 | N/A: Không phải API admin (R-16) | N/A: GET không nhận dữ liệu user nhập; dữ liệu lưu kiểm qua SX-03 | SX-15 | N/A: Không phải API hồ sơ | N/A: Không liên quan OTP | SX-06 | SX-08 | SX-10 | N/A: Đặc tả không có giới hạn | N/A: Không phân quyền chức năng (GĐ-15) | N/A: Không có body để làm hỏng |
| EP-02 `POST /api/cart` | N/A: Không nhận, không lưu mật khẩu | SX-02 | N/A: Không phải API admin (R-16) | SX-03 | SX-04, SX-05 | N/A: Không phải API hồ sơ | N/A: Không liên quan OTP | SX-07 | SX-09 | SX-11, SX-16 | SX-14 | N/A: Không phân quyền chức năng (GĐ-15) | SX-12, SX-13 |

`PUT /api/cart` và `DELETE /api/cart` không thuộc EP-01, EP-02 nên không có dòng trong ma trận; xét ở SX-17 (API8, GĐ-29). SX-13 đến SX-17 thêm ở bước `extend`.

#### 3. Chi tiết

Tiền điều kiện chung (theo phần 8 của S2 ở mục 4; cách đọc giỏ đã xác nhận và `Content-Type` theo phần Ký hiệu của S1 ở mục 3):

- User A và user B: Mỗi user đăng ký mới bằng `POST /api/register` (email có timestamp), lưu `id` trong response (`api_specification.md` mục 1.1), đăng nhập lấy token (`tokenA`, `tokenB`).
- Giỏ của A có X với `quantity` 2; giỏ của B rỗng, trừ khi ghi khác.
- "Giỏ của A không đổi": `GET /api/cart` bằng `tokenA` trước và sau request tấn công cho cùng các dòng.
- Token `alg: none`: Ghép `base64url({"alg":"none","typ":"JWT"})`, dấu `.`, phần payload nguyên văn của `tokenA`, dấu `.`, phần chữ ký để trống.

| Mã | Endpoint | Yêu cầu | Kiểu tấn công | Request tấn công (header, body cụ thể) | Kết quả mong đợi (status, không lộ gì, dữ liệu không đổi) | Căn cứ |
|---|---|---|---|---|---|---|
| SX-01 | EP-01 | SEC-02 | Gọi không có token | `GET /api/cart`, không có `Authorization` | 401 hoặc 403; body không chứa chuỗi N (tên của X trong giỏ của A) | R-01, R-13, GĐ-03, L-01 |
| SX-02 | EP-02 | SEC-02 | Thêm vào giỏ không có token | `POST /api/cart`, không có `Authorization`, body `{"id": idX, "name": N, "price": P, "quantity": 1}` | 401 hoặc 403; giỏ của A không đổi | R-01, R-13, GĐ-03 |
| SX-03 | EP-02 | SEC-04 | Lưu payload XSS vào tên | `Authorization: Bearer <tokenA>`, body `{"id": idX, "name": "<script>alert(1)</script>", "price": P, "quantity": 1}` | Theo GĐ-18: 200 hoặc 201 và dòng X có `name` = N, hoặc 400 và giỏ không đổi. Cả hai trường hợp: `GET /api/cart` không chứa chuỗi `<script>` | R-14, GĐ-05, GĐ-18 |
| SX-04 | EP-02 | SEC-05 | SQL injection ở `id` | `Authorization: Bearer <tokenA>`, body `{"id": "1 OR 1=1", "name": N, "price": P, "quantity": 1}` | 400; không phải 500; body không lộ câu SQL hay lỗi CSDL; giỏ của A không đổi | R-15, GĐ-04, GĐ-23 |
| SX-05 | EP-02 | SEC-05 | SQL injection ở `name` | `Authorization: Bearer <tokenA>`, body `{"id": idX, "name": "' OR '1'='1", "price": P, "quantity": 1}` | Theo GĐ-18 (dòng X có `name` = N, hoặc 400 và giỏ không đổi); không phải 500; body không lộ câu SQL hay lỗi CSDL | R-15, GĐ-18, GĐ-23 |
| SX-06 | EP-01 | API1 | Đọc giỏ người khác bằng tham số query | Giỏ của B có Y (1). `GET /api/cart?user_id=<id của A>`, `Authorization: Bearer <tokenB>` | 200; giỏ trả về là giỏ của B: Có dòng Y, không có dòng X của A | GĐ-10, GĐ-24, L-01 |
| SX-07 | EP-02 | API1 | Ghi vào giỏ người khác bằng trường trong body | `POST /api/cart`, `Authorization: Bearer <tokenB>`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1, "user_id": <id của A>, "userId": <id của A>}` | 200, 201 hoặc 400; giỏ của A không đổi (không có Y). Nếu thành công thì Y nằm trong giỏ của B | GĐ-10, GĐ-12 |
| SX-08 | EP-01 | API2 | Token giả, `alg: none`, payload của A | `GET /api/cart`, `Authorization: Bearer <token alg none>` | 401 hoặc 403; body không chứa chuỗi N | R-13, GĐ-03, L-01 |
| SX-09 | EP-02 | API2 | Token giả, `alg: none`, payload của A | `POST /api/cart`, `Authorization: Bearer <token alg none>`, body `{"id": idY, "name": NY, "price": PY, "quantity": 1}` | 401 hoặc 403; giỏ của A không đổi | R-13, GĐ-03 |
| SX-10 | EP-01 | API3 | Response lộ trường nhạy cảm | `GET /api/cart`, `Authorization: Bearer <tokenA>` (giỏ có X) | 200; body không có trường `password` ở mức nào; không chứa mật khẩu của A dạng chữ | GĐ-22 |
| SX-11 | EP-02 | API3 | Client tự đặt giá | `Authorization: Bearer <tokenB>`, body `{"id": idX, "name": N, "price": 1, "quantity": 1}` (P ≥ 2) | Theo GĐ-18: 200 hoặc 201 và dòng X trong giỏ của B có `price` = P, hoặc 400 và giỏ không đổi | R-08, R-09, GĐ-05, GĐ-18 |
| SX-12 | EP-02 | API8 | Body hỏng để lộ lỗi nội bộ | `Authorization: Bearer <tokenA>`, `Content-Type: application/json`, body `{"id": 1, "quantity": 2` | 400; không phải 500; body không có stack trace, đường dẫn file, `node_modules`; giỏ của A không đổi | GĐ-04, GĐ-23 |
| SX-13 | EP-02 | API8 | Body JSON gửi với `Content-Type` sai | Giỏ của A có X (2). `Authorization: Bearer <tokenA>`, `Content-Type: text/plain`, body nguyên văn `{"id": idY, "name": NY, "price": PY, "quantity": 1}` | Không phải 500; body không có stack trace, đường dẫn file, `node_modules`. Bị từ chối: 400 và giỏ của A không đổi. Được nhận: 200 hoặc 201 và giỏ của A có X (2), Y (1) với `price` = PY | `api_specification.md` mục 4.2 "Body (JSON)"; GĐ-04, GĐ-05, GĐ-23 |
| SX-14 | EP-02 | API4 | Cộng dồn `quantity` vượt 2^53 - 1 | Giỏ của A có X với `quantity` 9007199254740991 (thêm trước, 2xx). Body `{"id": idX, "name": N, "price": P, "quantity": 2}` | Theo GĐ-28: 400 và dòng X vẫn 9007199254740991, hoặc 200, 201 và dòng X là 9007199254740993; so trên body thô; không phải 500, không lộ lỗi nội bộ | GĐ-06, GĐ-08, GĐ-23, GĐ-28 |
| SX-15 | EP-01 | SEC-05 | SQL injection ở tham số query | Giỏ của A có X (2), giỏ của B có Y (1). `GET /api/cart?user_id=1%20OR%201%3D1` (nguyên văn `1 OR 1=1`), `Authorization: Bearer <tokenB>` | 200; giỏ trả về là giỏ của B: Có dòng Y, không có dòng X; không phải 500; body không lộ câu SQL hay lỗi CSDL | R-15, GĐ-10, GĐ-23, GĐ-24, L-03 |
| SX-16 | EP-02 | API3 | Gửi kèm trường tiền và quyền | Giỏ của A có Y (1). `Authorization: Bearer <tokenA>`, body `{"id": idX, "name": N, "price": P, "quantity": 1, "total_amount": 13579, "discount": 24680, "role": "admin"}` | 200, 201 hoặc 400. `GET /api/cart` bằng `tokenA`: Body thô không chứa `13579`, `24680`; có dòng Y (1); nếu 2xx thì có dòng X (1) với `price` = P. Đăng nhập lại A, `GET /api/admin/users` bằng token mới: 401 hoặc 403 | R-09, R-16, SEC-03, GĐ-12, L-01 |
| SX-17 | `/api/cart` (`PUT`, `DELETE`; ngoài EP-01, EP-02) | API8 | Gọi method không có trong đặc tả | Giỏ của A có X (2). `PUT /api/cart` với `Authorization: Bearer <tokenA>`, `Content-Type: application/json`, body `{"id": idX, "quantity": 99}`; `DELETE /api/cart` với `Authorization: Bearer <tokenA>` | Theo GĐ-29: 404 hoặc 405; không phải 500, không lộ lỗi nội bộ; giỏ của A vẫn có X (2) | GĐ-16, GĐ-23, GĐ-29 |

Thứ tự chạy: SX-04, SX-05 và SX-15 (SQL injection; SX-15 thêm ở bước `extend`) chạy cuối folder FR-07, sau nhóm Contract, để nếu backend lỗi vì payload injection thì các test case khác của FR-07 không bị kéo theo (quyết định của sinh viên ở bước duyệt).

#### 4. Tóm tắt

- Ma trận: 2 endpoint × 13 cột = 26 ô; 13 ô áp dụng được (16 mục `SX`; ô SEC-05, API3, API8 của EP-02 mỗi ô có 2 mục); 13 ô `N/A` có lý do. SX-17 nằm ngoài ma trận. Trước bước `extend`: 11 ô áp dụng được, 12 mục `SX`.
- Số test case tối thiểu: 12, mỗi `SX` một test case. Mục trùng với S1 nên dùng chung test case, ghi nhiều mã truy vết:
  - SX-01 và EC-02.
  - SX-02 và EC-08.
  - SX-11 và EC-25.
  - SX-12 và EC-38.
- Phần mới so với S1, S2: SX-03 đến SX-10 (XSS, SQL injection, đọc ghi giỏ người khác bằng tham số, token `alg: none`, lộ mật khẩu).
- Thêm ở bước `extend`: SX-13 đến SX-17, mỗi mục có test case ở `03_extend.md` (SX-17 có 2 test case, một cho `PUT`, một cho `DELETE`).

## 6. S4 JSON Schema mong đợi

Chép từ `ai_raw/s4_schema.md` (mục Giả định và Nội dung), đã áp các thay đổi ở mục 7.

### Giả định

GĐ-01 đến GĐ-24 ở các bước trước. Đặc tả không định nghĩa response nào cho hai endpoint của FR-07 (S0 mục 3), nên mọi schema ở đây dựa trên giả định. Giả định mới của bước này:

- GĐ-25: Vỏ ngoài body của `GET /api/cart` 200 là mảng ở gốc, mỗi phần tử là một dòng. Đặc tả không nêu, nên đây vẫn là giả định; sinh viên chốt ở bước duyệt, theo ảnh khảo sát `survey/EP-01.png` (CH-spec-08 a, L-01). Ảnh khảo sát không làm căn cứ cho giá trị mong đợi; assertion tác dụng phụ và kiểm phủ định dùng cách đọc giỏ đã xác nhận (phần Ký hiệu của S1 ở mục 3). Dùng ở: SC-01.
- GĐ-26: Kiểu của một dòng: `id` là số nguyên (mã sản phẩm, GĐ-07); `quantity` là số nguyên ≥ 1 (GĐ-06); `price` là số > 0 (giỏ lấy giá sản phẩm theo GĐ-05, mà giá sản phẩm phải dương theo SRS FR-15); `name` là chuỗi. Chỉ `id`, `quantity` bắt buộc (GĐ-09); `name`, `price` có thì phải đúng kiểu. Giá trị cụ thể (`name` = N, `price` = P) so ở assertion của test case, không ở schema. Dùng ở: SC-01.
- GĐ-27: Body lỗi (400, 404, 401, 403) dùng chung một schema: JSON không phải mảng. Lý do: GĐ-11 nói body lỗi là JSON và không kiểm tên trường; GĐ-03 nói body bị từ chối không chứa dữ liệu giỏ, nên body lỗi không được là danh sách dòng. Body không phải JSON (ví dụ trang HTML báo lỗi) làm assertion schema fail. Dùng ở: SC-02, SC-04, SC-05, SC-06.

### Nội dung

#### 1. Danh sách

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 `GET /api/cart` | 200 | Token hợp lệ; giỏ rỗng hoặc có hàng | Không có body mẫu; tên trường của dòng lấy theo body mẫu của `POST /api/cart` (`api_specification.md` mục 4.2) | GĐ-01, GĐ-09, GĐ-14, GĐ-25, GĐ-26 |
| SC-02 | EP-01 `GET /api/cart` | 401 hoặc 403 | Thiếu token, token sai, token giả | Không có | GĐ-03, GĐ-11, GĐ-27 |
| SC-03 | EP-02 `POST /api/cart` | 200 hoặc 201 | Thêm thành công | Không có | GĐ-02; quyết định của sinh viên sau S0 (chỉ kiểm JSON hợp lệ) |
| SC-04 | EP-02 `POST /api/cart` | 400 | Body sai (GĐ-04), `name` hoặc `price` bị từ chối (GĐ-18), `id` không có (GĐ-07) | Không có | GĐ-04, GĐ-07, GĐ-11, GĐ-27 |
| SC-05 | EP-02 `POST /api/cart` | 404 | `id` không thuộc sản phẩm nào (GĐ-07) | Không có | GĐ-07, GĐ-11, GĐ-27 |
| SC-06 | EP-02 `POST /api/cart` | 401 hoặc 403 | Thiếu token, token sai, token giả | Không có | GĐ-03, GĐ-11, GĐ-27 |

401 và 403 gộp vào một `SC`, 200 và 201 gộp vào một `SC`, vì sinh viên đã chọn chấp nhận cả hai mã (CH-spec-01 a, CH-spec-02 a): Một test case chỉ nhận được một trong hai mã, tách ra thì luôn có `SC` không phủ được.

Trường nhạy cảm (`password`, GĐ-22): Schema của dòng có `"not": {"required": ["password"]}`. Vì schema không kiểm được mọi mức lồng, SX-10 kiểm riêng ở test bằng cách duyệt toàn bộ body tìm khóa `password`.

#### 2. Schema

SC-01: GET /api/cart 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-01 GET /api/cart 200",
  "definitions": {
    "line": {
      "type": "object",
      "required": ["id", "quantity"],
      "properties": {
        "id": { "type": "integer" },
        "quantity": { "type": "integer", "minimum": 1 },
        "name": { "type": "string" },
        "price": { "type": "number", "exclusiveMinimum": 0 }
      },
      "not": { "required": ["password"] }
    }
  },
  "type": "array",
  "items": { "$ref": "#/definitions/line" }
}
```

SC-02, SC-04, SC-05, SC-06: Schema lỗi dùng chung (GET 401 hoặc 403; POST 400; POST 404; POST 401 hoặc 403)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-02, SC-04, SC-05, SC-06 error body",
  "not": { "type": "array" }
}
```

SC-03: POST /api/cart 200 hoặc 201

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-03 POST /api/cart 200 or 201"
}
```

Schema rỗng nhận mọi giá trị JSON; assertion schema vẫn fail nếu body không phân tích được thành JSON. Đây đúng là quyết định của sinh viên: Chỉ kiểm response là JSON hợp lệ.

Không schema nào đặt `additionalProperties: false`, vì đặc tả không liệt kê trường nào của response.

#### 3. Tóm tắt

- Số `SC`: 6. Cả 6 dựa trên giả định, vì đặc tả không định nghĩa response nào cho EP-01, EP-02.
- Số khối schema: 3 (SC-01; schema lỗi dùng chung cho 4 `SC`; SC-03).
- Số test case tối thiểu: 6, mỗi `SC` một test case. Có thể gắn kiểm schema vào test case đã có ở S1 đến S3 thay vì tạo request mới:
  - SC-01: EC-43 (giỏ rỗng) hoặc EC-44 (giỏ có hàng).
  - SC-02: EC-02.
  - SC-03: EC-37.
  - SC-04: EC-35.
  - SC-05: EC-18 (chỉ khi hệ thống trả 404; trả 400 thì kiểm theo SC-04).
  - SC-06: EC-08.
- SC-05 phụ thuộc hệ thống chọn 404 hay 400 cho `id` không có (GĐ-07 nhận cả hai). S5 cần ghi cách xử lý: Assertion schema áp schema lỗi chung cho cả hai mã, nên test case vẫn kiểm được dù hệ thống trả mã nào.

## 7. Thay đổi so với bản AI

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|
| S0 GĐ-05 | Trước: Chỉ không tin `price` client gửi. Sau: Không tin cả `price` lẫn `name`; giỏ lấy cả hai theo sản phẩm gốc | Quyết định của SV | | Sinh viên trả lời CH-spec-04 sau S0; SRS FR-08 (R-08, R-09) |
| S0 CH-spec-08; S4 SC-03 | Thêm: `POST /api/cart` chỉ kiểm response là JSON hợp lệ, không kiểm trường nào (bản AI S4 đã áp) | Quyết định của SV | | Sinh viên trả lời sau S0 |
| S1 V-07, thêm EC-48 | Thêm lớp không hợp lệ: Body là mảng JSON rỗng `[]`, mong đợi 400, giỏ không đổi | Thiếu | Giới hạn model: AI xét object rỗng và JSON hỏng nhưng bỏ sót body là JSON hợp lệ có kiểu gốc sai (mảng thay vì object) | Sinh viên phát hiện khi đọc bản AI S1; `api_specification.md` mục 4.2 (body mẫu là object) |
| S1 mục 3 (BV-04) | Thêm điều kiện: Sản phẩm mẫu có P ≥ 2 | Thiếu | Giới hạn model: AI không kiểm P - 1 còn là số dương (thuộc EC-25) khi P = 1 | Sinh viên phát hiện khi đọc bản AI S1; GĐ-05, GĐ-17 |
| S1 Ký hiệu; S2 phần 8 | Thêm: Mọi request có body JSON gửi header `Content-Type: application/json` | Thiếu | Giới hạn model: AI chỉ ghi header khi body đặc biệt (mảng rỗng, JSON hỏng), các request thường ngầm coi là có; ở S5 chỉ 2 trên 32 test case `POST /api/cart` có header | Sinh viên phát hiện khi đọc bản AI S5; `api_specification.md` mục 4.2 "Body (JSON)" |
| S1 Ký hiệu "Giỏ không đổi"; S2 phần 8 | Thêm bước xác nhận cách đọc giỏ trên một giỏ có hàng (thêm X (2), đọc được dòng X) trước mọi kiểm phủ định "giỏ không đổi", "giỏ vẫn rỗng", "không có dòng X" | Mơ hồ | Prompt: L-01 thêm vào skill sau khi sinh; lúc sinh, skill chưa nhắc rằng kiểm phủ định dựa trên tên trường đoán có thể qua mà không kiểm được gì | AI chỉ ra khi rà theo L-01, sinh viên đồng ý; L-01 |
| S1 Ký hiệu "Bị từ chối"; S3 SX-01, SX-08 | Trước: "Body không chứa dữ liệu giỏ", "body không có dòng X". Sau: "Body không chứa chuỗi tên N của sản phẩm trong giỏ" (không phụ thuộc cấu trúc JSON) | Mơ hồ | Prompt: L-01 thêm vào skill sau khi sinh; kiểm "không có dòng" trên body lỗi chưa biết cấu trúc luôn qua | AI chỉ ra khi rà theo L-01, sinh viên đồng ý; L-01 |
| S1 EC-45; S3 SX-06 | Trước: B có giỏ rỗng, kiểm "không có dòng X". Sau: B có sẵn Y; khẳng định B thấy Y rồi mới khẳng định không có X | Mơ hồ | Prompt: L-01 thêm vào skill sau khi sinh; giỏ rỗng làm kiểm "không có X" qua dù đọc sai trường | AI chỉ ra khi rà theo L-01, sinh viên đồng ý; L-01 |
| S0 GĐ-09; S1 V-12; S4 GĐ-25, SC-01 | Trước: Vỏ ngoài body `GET /api/cart` là mảng hoặc object, SC-01 có hai nhánh. Sau: Mảng ở gốc (vẫn là giả định); SC-01 chỉ còn nhánh mảng | Mơ hồ | Đặc thù API: Đặc tả không nêu body của `GET /api/cart`, chỉ khảo sát mới thấy dạng thật; nhánh object của SC-01 qua cả với `{}` | Sinh viên khảo sát (`survey/EP-01.png`), AI chỉ ra khi rà theo L-01; L-01. Ảnh chỉ dùng để chốt giả định về cấu trúc, không làm căn cứ cho giá trị mong đợi |
| S3 phần 3 (thứ tự SX-04, SX-05) | Thêm: Hai ca SQL injection chạy cuối folder FR-07, sau nhóm Contract | Quyết định của SV | | Sinh viên đề xuất khi đọc bản AI S5: Đề phòng backend (SQLite) lỗi vì payload injection kéo theo các test case sau |
| S3 GĐ-28, SX-14; ma trận ô API4 của EP-02 | Thêm: `quantity` cộng dồn vượt 2^53 - 1 phải bị từ chối hoặc lưu đúng tổng, không 500. Ô API4 của EP-02 từ N/A thành SX-14 | Thiếu | Giới hạn model: Đặc tả không ghi cận trên của `quantity` nên AI để API4 là N/A, bỏ qua giới hạn số học của kiểu số trong JSON và của backend (SRS mục 1: Node.js + SQLite) | AI gợi ý hướng ở bước `extend`, sinh viên chọn và chỉnh số; OWASP API4; RFC 8259 mục 6 |
| S3 GĐ-29, SX-17 | Thêm: `PUT`, `DELETE /api/cart` bị từ chối với 404 hoặc 405, không 500, giỏ không đổi | Thiếu | Giới hạn model: Thấy đặc tả không có API sửa, xóa giỏ (GĐ-16) nên AI loại hẳn khỏi phạm vi, không xét route `/api/cart` có chặn method chưa định nghĩa hay không | AI gợi ý hướng ở bước `extend`, sinh viên chọn; `api_specification.md` mục 4.1, 4.2; README nhóm mục 8.1; OWASP API8 |
| S3 SX-13; ma trận ô API8 của EP-02 | Thêm: Body JSON đúng nhưng `Content-Type: text/plain`; không 500, không lộ lỗi nội bộ; bị từ chối thì giỏ không đổi | Thiếu | Giới hạn model: Thiết kế mặc định gắn `Content-Type: application/json` cho mọi request có body nên AI không phân hoạch trường hợp sai media type | AI gợi ý hướng ở bước `extend`, sinh viên chọn; `api_specification.md` mục 4.2 "Body (JSON)"; OWASP API8 |
| S3 SX-15; ma trận ô SEC-05 của EP-01 | Thêm: SQL injection trong query `user_id` của `GET /api/cart`. Ô SEC-05 của EP-01 từ N/A thành SX-15; SX-15 chạy cuối folder cùng SX-04, SX-05 | Thiếu | Giới hạn model: AI ghi SEC-05 là N/A cho `GET /api/cart` với lý do không có tham số nào ngoài token, dù SX-06 đã dùng query `user_id` | AI gợi ý hướng ở bước `extend`, sinh viên chọn; SRS mục 9 SEC-05; OWASP API1 |
| S3 SX-16; ma trận ô API3 của EP-02; S0 endpoint phụ `GET /api/admin/users` | Thêm: Gửi kèm `total_amount`, `discount`, `role` trong body `POST /api/cart`; giỏ không lưu các giá trị này, user vẫn không gọi được API admin | Thiếu | Giới hạn model: GĐ-12 ở S0 đã nêu `total_amount`, `role`, nhưng SX-07 ở S3 chỉ thử `user_id` để ghi vào giỏ người khác, không thử nhồi trường tiền hay quyền | AI gợi ý hướng ở bước `extend`, sinh viên chọn; OWASP API3; SRS FR-08 (R-09), FR-12 (R-16) |

## 8. Ảnh khảo sát

Ảnh chỉ cho biết hệ thống đang làm gì, không đổi oracle.

| Ảnh | Endpoint | Thấy gì | Khác đặc tả không |
|---|---|---|---|
| `survey/EP-02.png` | `POST /api/cart`, body `{"id": 1, "name": "iPhone 15 Pro Max", "price": 30000000, "quantity": 2}` | 200, body `{"message": "Added to cart"}` | Không: Đặc tả không định nghĩa response; khớp GĐ-02 (200 hoặc 201) và SC-03 (JSON hợp lệ) |
| `survey/EP-01.png` | `GET /api/cart` | 200, body là mảng ở gốc, 1 phần tử `{"id": 1, "name": "iPhone 15 Pro Max", "price": 30000000, "quantity": 2}` | Không: Đặc tả không định nghĩa response; khớp GĐ-09, dùng để chốt vỏ ngoài ở GĐ-25. Ảnh chụp lúc tab Body của request GET còn JSON từ lần gửi trước; không ảnh hưởng kết quả |

## 9. Ghi chú cho bước `audit`

Không sửa `ai_raw/s5_testcases.md` ở bước này. Các test case S5 dưới đây bị ảnh hưởng bởi thay đổi ở mục 7; bước `audit` xét nhãn và bản sửa:

- `Content-Type: application/json`: Mọi test case có request `POST` (thêm vào giỏ, thanh toán) trừ FR07-D-33 và FR07-S-12 chưa ghi header; mục "Dữ liệu dùng chung" (đăng ký, đăng nhập, thêm X, thêm Y) cũng chưa ghi.
- EC-48: FR07-D-33 truy vết `V-07`, đổi thành `EC-48`.
- Xác nhận cách đọc giỏ (L-01): Mục "Dữ liệu dùng chung" chưa có bước này. Ảnh hưởng mọi test case có kiểm phủ định giỏ, gồm FR07-D-06 đến FR07-D-33 (các ca "giỏ vẫn rỗng"), FR07-T-01, FR07-T-02, FR07-T-06, FR07-T-08, FR07-S-02 đến FR07-S-05, FR07-S-09, FR07-S-11, FR07-S-12, FR07-C-04.
- Body lỗi tìm theo tên N (L-01): FR07-D-02 đến FR07-D-05, FR07-S-01, FR07-S-08, FR07-C-02 còn ghi "body không có dòng X".
- B có sẵn Y (L-01): FR07-S-06, FR07-S-13 còn tiền điều kiện "user B mới" (giỏ rỗng).
- SC-01 chỉ còn nhánh mảng: FR07-C-01 nên khẳng định đọc được đủ 2 dòng X, Y; FR07-T-01 kiểm SC-01 trên mảng rỗng.
- Thứ tự chạy: FR07-S-04, FR07-S-05 xếp cuối folder FR-07 ở bước `postman`.
- P ≥ 2: FR07-D-24 và FR07-S-11 đã ghi trong bản AI S5, không cần sửa.
