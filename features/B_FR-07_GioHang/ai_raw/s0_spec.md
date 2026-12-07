# FR-07 Giỏ hàng S0: Trích đặc tả (bản AI)

- Bước: `s0_spec`
- Feature: FR-07, endpoint `GET /api/cart`, `POST /api/cart`
- Thời gian tạo: 2026-12-07 14:37 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `eshop-sut/api_specification.md` (đầu file, mục 1.2, 3.1, 3.2, 4, 4.1, 4.2, 4.3); `eshop-sut/README.md` (SRS: mục 1, FR-02, FR-06, FR-07, FR-08, FR-12, FR-23, FR-24, mục 9 SEC-01 đến SEC-07); `WORKFLOW.md`; `README.md` của HW06; README repo nhóm mục 8 (danh sách endpoint của FR-07 ở mục 8.1)
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

Câu trích nguyên văn bỏ dấu in đậm `**` của Markdown, giữ nguyên chữ.

## Giả định

Mỗi giả định đi kèm một câu hỏi ở mục dưới (trừ GĐ-11 đến GĐ-16). Sinh viên chọn phương án khác thì giả định tương ứng đổi theo ở `01_design.md`.

- GĐ-01: `GET /api/cart` thành công trả 200, body JSON. Lý do: Mọi endpoint có nêu phản hồi trong `api_specification.md` đều dùng 200 OK. Dùng ở: S1 lớp hợp lệ của EP-01, S4. Câu hỏi: CH-spec-01.
- GĐ-02: `POST /api/cart` thành công trả 200 hoặc 201. Lý do: Đặc tả không nêu; `POST /api/register` (cũng tạo dữ liệu) dùng 200 OK, còn thông lệ REST cho tạo mới là 201. Chọn một mã sẽ thành tự đặt quy tắc. Dùng ở: S1 lớp hợp lệ của EP-02, S4. Câu hỏi: CH-spec-01.
- GĐ-03: Request không có token, token sai định dạng, sai chữ ký hoặc hết hạn bị từ chối với 401 hoặc 403; response không chứa dữ liệu giỏ; giỏ không đổi. Lý do: R-01, R-13 bắt buộc token hợp lệ nhưng không nêu mã. Dùng ở: S1 biến header, S2, S3. Câu hỏi: CH-spec-02.
- GĐ-04: Body `POST /api/cart` không hợp lệ (thiếu `id` hoặc `quantity`, sai kiểu so với body mẫu, JSON hỏng, body rỗng) trả 400; giỏ không đổi. Kiểu lấy theo body mẫu: `id`, `price`, `quantity` là số; `name` là chuỗi. `name` và `price` có bắt buộc hay không tùy CH-spec-04. Lý do: 400 là thông lệ REST cho dữ liệu sai; đặc tả không nêu. Dùng ở: S1, S4. Câu hỏi: CH-spec-03.
- GĐ-05: Giá trong giỏ là giá của sản phẩm trên hệ thống (đọc bằng `GET /api/products/:id`). Client gửi `price` khác giá sản phẩm thì giỏ không lưu giá đó (bỏ qua giá client, hoặc từ chối request với 400). Lý do: R-08 nói tổng tiền thanh toán tính tự động từ giỏ và người dùng không được chỉnh trực tiếp; nếu giỏ lưu giá client gửi thì client chỉnh được tổng tiền gián tiếp. Dùng ở: S1 biến `price`, S3. Câu hỏi: CH-spec-04.
- GĐ-06: `quantity` hợp lệ là số nguyên ≥ 1, không có cận trên; 0, số âm, số thập phân trả 400. Lý do: R-07 (ô Số lượng ở trang chi tiết sản phẩm, nơi bấm "Thêm vào giỏ hàng"). Dùng ở: S1 biến `quantity`. Câu hỏi: CH-spec-05.
- GĐ-07: `id` không thuộc sản phẩm nào trên hệ thống trả 400 hoặc 404; giỏ không đổi. Lý do: Body mẫu cho thấy `id` là mã sản phẩm ("Sản phẩm A"); đặc tả không nêu mã lỗi. Dùng ở: S1 biến `id`. Câu hỏi: CH-spec-06.
- GĐ-08: Hai sản phẩm là "cùng một sản phẩm" khi trùng `id`. Thêm lại cùng `id` thì giỏ vẫn một dòng, số lượng bằng tổng các `quantity` đã gửi (ví dụ 2 rồi 3 thành 5). Lý do: R-04 nói tăng số lượng nhưng không nói tăng bao nhiêu; body có `quantity` nên cộng dồn là cách đọc sát nhất. Dùng ở: S1, S2. Câu hỏi: CH-spec-07.
- GĐ-09: Body của `GET /api/cart` có danh sách các dòng trong giỏ; mỗi dòng có ít nhất `id` và `quantity`, cùng tên trường như body mẫu của `POST /api/cart`. Vỏ ngoài (mảng ở gốc hay object chứa mảng) chưa biết. Lý do: Đặc tả không nêu body nào cho mục 4.1. Dùng ở: S4, kiểm tác dụng phụ của mọi test case `POST`. Câu hỏi: CH-spec-08.
- GĐ-10: Giỏ gắn với user của token: User khác không thấy và không sửa được giỏ này; cùng user đăng nhập lại (token mới) vẫn thấy giỏ cũ. Lý do: Giỏ yêu cầu token (R-01), token là danh tính của user (R-11); OWASP API1. Dùng ở: S2, S3. Câu hỏi: CH-spec-09.
- GĐ-11: Body của response lỗi là JSON nhưng không kiểm tên trường, vì đặc tả không định nghĩa định dạng lỗi. Test case lỗi chỉ kiểm status, body không chứa dữ liệu giỏ, và giỏ không đổi (đọc lại bằng `GET /api/cart`). Dùng ở: S4, S5.
- GĐ-12: Trường không có trong body mẫu (ví dụ `user_id`, `total_amount`, `role`) không có tác dụng: Không ghi vào giỏ của user khác, không đổi giá. Lý do: OWASP API3 (mass assignment); R-09 cùng tinh thần. Dùng ở: S3.
- GĐ-13: Thứ tự các dòng trong giỏ không xác định; test case không dựa vào thứ tự, tìm dòng theo `id`. Dùng ở: S4, S5.
- GĐ-14: User chưa thêm gì vào giỏ (ví dụ user vừa đăng ký) có giỏ rỗng; `GET /api/cart` trả 200 với danh sách rỗng, không trả lỗi. Lý do: R-06 nói có trạng thái giỏ trống. Dùng ở: S2 trạng thái đầu.
- GĐ-15: Đặc tả không cấm admin dùng giỏ (R-16 không liệt kê `/api/cart` trong nhóm API admin). Không viết test case khẳng định admin bị chặn hay được phép dùng giỏ. Dùng ở: S3 (ô không áp dụng).
- GĐ-16: Giảm số lượng và xóa dòng trong giỏ: Giao diện có nút +/- và nút Xóa (R-05), nhưng đặc tả API không có endpoint nào cho việc này và README nhóm mục 8.1 chỉ gán `GET`, `POST /api/cart` cho FR-07. Hai thao tác này nằm ngoài phạm vi; `quantity` âm không phải cách giảm số lượng (theo GĐ-06). Dùng ở: S1, S2.

## Câu hỏi cho sinh viên

- CH-spec-01: Mã status khi thành công. Phương án: a. `GET` 200, `POST` 200 hoặc 201; b. `GET` 200, `POST` đúng 200 (theo kiểu của `POST /api/register`); c. `GET` 200, `POST` đúng 201. Đề xuất: a, vì đặc tả không nêu mã cho mục 4.1, 4.2, chọn một mã sẽ báo bug dựa trên quy tắc tự đặt.
- CH-spec-02: Mã status khi thiếu token hoặc token không hợp lệ. Phương án: a. 401 hoặc 403; b. Đúng 401. Đề xuất: a, vì SRS chỉ nói "phải yêu cầu JWT Token hợp lệ" mà không phân biệt 401 và 403; lỗi bảo mật thật là trả 2xx hoặc lộ dữ liệu giỏ, không phải chọn 401 hay 403.
- CH-spec-03: Mã status khi body sai (thiếu trường, sai kiểu, ngoài miền, JSON hỏng). Phương án: a. Đúng 400; b. Bất kỳ 4xx. Đề xuất: a, vì 400 là thông lệ REST và checklist của skill đòi mã status cụ thể; test case ghi rõ là giả định GĐ-04.
- CH-spec-04: Giỏ có được tin `price` (và `name`) do client gửi không? Phương án: a. Không: Giá trong giỏ phải là giá sản phẩm trên hệ thống (GĐ-05); test gửi giá sai (rẻ hơn, 0, âm) mong đợi giỏ không lưu giá đó; b. Có: Giỏ lưu nguyên giá client gửi, chuyện giá sai chỉ kiểm ở FR-08 (ngoài phạm vi); c. Không viết test case về giá. Đề xuất: a, vì R-08 và R-09 cấm client quyết định tổng tiền, mà tổng tiền tính từ giỏ. Câu này ảnh hưởng nhiều test case ở S1 (biến `price`, `name`) và S3, nên cần chốt trước S1.
- CH-spec-05: Ràng buộc "số nguyên dương, tối thiểu là 1" ở FR-06 (ô nhập trên giao diện) có áp cho `quantity` của `POST /api/cart` không? Phương án: a. Có (GĐ-06): Biên dưới 0, 1, 2; không có cận trên; b. Không, chỉ là giao diện: Không có biên cho `quantity`. Đề xuất: a, vì API là nơi chặn cuối cùng; client gọi thẳng API thì giao diện không chặn được.
- CH-spec-06: `id` không thuộc sản phẩm nào. Phương án: a. 400 hoặc 404, giỏ không đổi (GĐ-07); b. Đúng 404; c. Không viết test case. Đề xuất: a, vì đặc tả không nêu mã lỗi.
- CH-spec-07: "Thêm cùng một sản phẩm vào giỏ sẽ tăng số lượng" tăng bao nhiêu? Phương án: a. Cộng dồn `quantity` gửi lên, xác định "cùng sản phẩm" bằng `id` (GĐ-08); b. Tăng 1 mỗi lần, bỏ qua `quantity`. Đề xuất: a, vì body có `quantity` và ô Số lượng (R-07) cho chọn nhiều hơn 1.
- CH-spec-08: Đặc tả không nêu body của `GET /api/cart`. Phương án: a. Schema ở S4 chỉ kiểm phần suy ra được (GĐ-09): Có danh sách dòng, mỗi dòng có `id`, `quantity` kiểu số; vỏ ngoài ghi là giả định, sinh viên xác nhận ở bước `review`; b. S4 không kiểm schema cho `GET /api/cart`. Đề xuất: a, vì kiểm tác dụng phụ của `POST` cần đọc được dòng trong giỏ.
- CH-spec-09: Giỏ gắn với user hay với token? Phương án: a. Gắn với user (GĐ-10): Đăng nhập lại vẫn thấy giỏ cũ, user khác không thấy; b. Chỉ kiểm user khác không thấy, không kiểm đăng nhập lại; c. Không viết test case cho việc này. Đề xuất: b, vì phần "user khác không thấy" có căn cứ là token xác định user (R-11) và OWASP API1, còn phần "đăng nhập lại vẫn thấy" đặc tả không nói gì.

## Nội dung

### 1. Endpoint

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

### 2. Tham số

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

### 3. Response đã định nghĩa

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

### 4. Quy tắc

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

### 5. Đặc tả không nói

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

### 6. Hướng dẫn khảo sát cho sinh viên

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
