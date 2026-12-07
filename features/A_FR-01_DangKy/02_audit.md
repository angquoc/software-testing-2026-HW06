# FR-01 Đăng ký tài khoản: Audit test case AI sinh

- Bản AI: `ai_raw/s5_testcases.md` (63 test case, commit `11ff40e`)
- Người đề xuất nhãn: Phiên điều phối `7db6d995`, không phải phiên sinh test case (`98663d0e`). Chỉ dựa trên đặc tả API, SRS và `01_design.md`, không dựa trên mã nguồn backend. Ngày: 2026-12-07
- Sinh viên chốt: 2026-12-07. Đồng ý toàn bộ đề xuất

Nhãn:

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc, trùng, hoặc không thực hiện được. Sửa hoặc loại.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu, assertion hoặc truy vết. Bổ sung.

Các giả định GĐ-01 đến GĐ-14 và phương án CH đã được sinh viên duyệt ở `01_design.md`, nên test case làm đúng theo chúng được coi là đúng đặc tả.

## 1. Bảng audit

| Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa |
|---|---|---|---|---|---|---|---|
| FR01-D-01 | Đăng ký với dữ liệu hợp lệ cơ bản, không token | Domain | VALID | Request đủ 3 trường hợp lệ như body mẫu (R-07); kết quả 200 và body theo R-08, GĐ-07; kiểm tài khoản được tạo thật qua EP-02, EP-04 (R-11). Truy vết khớp lớp, biên và TR-01 | VALID |  |  |
| FR01-D-02 | Đăng ký với tên có dấu tiếng Việt | Domain | VALID | Tên có dấu hợp lệ theo GĐ-10; kiểm thêm tên đọc lại giữ nguyên dấu | VALID |  |  |
| FR01-D-03 | Đăng ký với tên 1 ký tự, phần trước @ 1 ký tự, mật khẩu 8 ký tự có `@` | Domain | VALID | Đúng điểm LB: Tên 1 ký tự (BV-02), phần trước @ 1 ký tự (BV-20), mật khẩu `Pass123@` 8 ký tự đủ 4 loại (BV-05), ký tự đặc biệt duy nhất là `@` (EC-22) | VALID |  |  |
| FR01-D-04 | Đăng ký với tên 2 ký tự, phần trước @ 2 ký tự, mật khẩu 9 ký tự có `$` | Domain | VALID | Đúng điểm LB+1: Tên 2 ký tự, phần trước @ 2 ký tự, mật khẩu `Pass1234$` 9 ký tự; ký tự đặc biệt duy nhất là `$` (EC-23) | VALID |  |  |
| FR01-D-05 | Đăng ký với mật khẩu có 2 chữ hoa, ký tự đặc biệt `%` | Domain | VALID | `PAssword123%` có đúng 2 chữ hoa (BV-09), ký tự đặc biệt duy nhất là `%` (EC-24), các điều kiện khác của R-04 đủ | VALID |  |  |
| FR01-D-06 | Đăng ký với mật khẩu có 1 chữ thường, ký tự đặc biệt `*` | Domain | VALID | `PASSWORd123*` có đúng 1 chữ thường (BV-11), ký tự đặc biệt duy nhất là `*` (EC-25) | VALID |  |  |
| FR01-D-07 | Đăng ký với mật khẩu có 2 chữ thường, ký tự đặc biệt `?` | Domain | VALID | `PASSWOrd123?` có đúng 2 chữ thường (BV-12), ký tự đặc biệt duy nhất là `?` (EC-26) | VALID |  |  |
| FR01-D-08 | Đăng ký với mật khẩu có 1 chữ số, ký tự đặc biệt `&` | Domain | VALID | `Password1&` có đúng 1 chữ số (BV-14), ký tự đặc biệt duy nhất là `&` (EC-27) | VALID |  |  |
| FR01-D-09 | Đăng ký với mật khẩu có 2 chữ số | Domain | VALID | `Password12!` có đúng 2 chữ số (BV-15), các điều kiện khác đủ | VALID |  |  |
| FR01-D-10 | Đăng ký với mật khẩu có 2 ký tự đặc biệt | Domain | VALID | `Password123!@` có 2 ký tự đặc biệt (BV-18), các điều kiện khác đủ | VALID |  |  |
| FR01-D-11 | Đăng ký thiếu trường name | Domain | VALID | Thiếu `name` trái R-01; mong đợi 4xx theo CH-spec-02 c; kiểm không tạo tài khoản bằng EP-02 (GĐ-01) | VALID |  |  |
| FR01-D-12 | Đăng ký với name rỗng | Domain | VALID | `name` rỗng là không cung cấp (GĐ-04), đúng điểm BV-01; cách kiểm như FR01-D-11 | VALID |  |  |
| FR01-D-13 | Đăng ký với name chỉ có khoảng trắng | Domain | VALID | Tên toàn khoảng trắng bị từ chối theo CH-spec-04 a; kiểm qua EP-02 | VALID |  |  |
| FR01-D-14 | Đăng ký với name là null | Domain | VALID | `null` không phải chuỗi (GĐ-05), không cung cấp tên (R-01); kiểm qua EP-02 | VALID |  |  |
| FR01-D-15 | Đăng ký với name không phải chuỗi (số) | Domain | VALID | Số thay cho chuỗi trái GĐ-05; kiểm qua EP-02 | VALID |  |  |
| FR01-D-16 | Đăng ký thiếu trường email | Domain | VALID | Thiếu `email` trái R-01; không đăng nhập được nên kiểm qua EP-03 theo `name` có `{{ts}}`, đúng quy ước KQ-TỪCHỐI của S1. Xem ghi chú 1 | VALID |  |  |
| FR01-D-17 | Đăng ký với email rỗng | Domain | VALID | Email rỗng (GĐ-04); kiểm qua EP-03 như FR01-D-16. Xem ghi chú 1 | VALID |  |  |
| FR01-D-18 | Đăng ký với email là null | Domain | VALID | Email `null` (GĐ-05); kiểm qua EP-03. Xem ghi chú 1 | VALID |  |  |
| FR01-D-19 | Đăng ký với email không phải chuỗi (mảng chứa email hợp lệ) | Domain | VALID | Mảng thay chuỗi (GĐ-05); hệ thống tự ép mảng thành chuỗi thì EP-03 sẽ có email đó, nên test bắt được. Xem ghi chú 1 | VALID |  |  |
| FR01-D-20 | Đăng ký với email không có @ | Domain | VALID | Không có @ (BV-22), trái tập tối thiểu của CH-spec-07 a; kiểm qua EP-02 | VALID |  |  |
| FR01-D-21 | Đăng ký với email có hai @ | Domain | VALID | Hai @ (BV-24), trái CH-spec-07 a; kiểm qua EP-02 | VALID |  |  |
| FR01-D-22 | Đăng ký với email không có phần trước @ | Domain | VALID | Phần trước @ rỗng (BV-19), trái CH-spec-07 a | VALID |  |  |
| FR01-D-23 | Đăng ký với email không có phần sau @ | Domain | VALID | Phần sau @ rỗng (EC-17), trái CH-spec-07 a | VALID |  |  |
| FR01-D-24 | Đăng ký với email có phần sau @ không có dấu chấm | Domain | VALID | Phần sau @ không có dấu chấm (EC-18), trái CH-spec-07 a | VALID |  |  |
| FR01-D-25 | Đăng ký với email có khoảng trắng | Domain | VALID | Email có khoảng trắng (EC-19), trái CH-spec-07 a | VALID |  |  |
| FR01-D-26 | Đăng ký thiếu trường password | Domain | VALID | Thiếu `password` trái R-01; kiểm qua EP-03 theo email. Xem ghi chú 1 | VALID |  |  |
| FR01-D-27 | Đăng ký với password rỗng | Domain | VALID | Mật khẩu rỗng trái R-01, R-04. Xem ghi chú 1 | VALID |  |  |
| FR01-D-28 | Đăng ký với password là null | Domain | VALID | Mật khẩu `null` (GĐ-05). Xem ghi chú 1 | VALID |  |  |
| FR01-D-29 | Đăng ký với password không phải chuỗi (mảng chứa mật khẩu hợp lệ) | Domain | VALID | Mảng thay chuỗi (GĐ-05); kiểm cả EP-03 và EP-02 nên bắt được trường hợp hệ thống ép mảng thành chuỗi. Xem ghi chú 1 | VALID |  |  |
| FR01-D-30 | Đăng ký với password 7 ký tự, đủ 4 loại ký tự | Domain | VALID | `Pass12!` 7 ký tự, đủ 4 loại, chỉ vi phạm độ dài (BV-04) | VALID |  |  |
| FR01-D-31 | Đăng ký với password không có chữ hoa | Domain | VALID | `password123!` chỉ thiếu chữ hoa (BV-07) | VALID |  |  |
| FR01-D-32 | Đăng ký với password không có chữ thường | Domain | VALID | `PASSWORD123!` chỉ thiếu chữ thường (BV-10) | VALID |  |  |
| FR01-D-33 | Đăng ký với password không có chữ số | Domain | VALID | `Password!` chỉ thiếu chữ số (BV-13) | VALID |  |  |
| FR01-D-34 | Đăng ký email mới với password không có ký tự đặc biệt | Domain | VALID | `Password123` chỉ thiếu ký tự đặc biệt (BV-16); dùng chung cho IT-01 đúng như S2 mục 9 | VALID |  |  |
| FR01-D-35 | Đăng ký với password chỉ có ký tự đặc biệt ngoài danh sách (`#`) | Domain | VALID | `#` nằm ngoài danh sách đóng của R-04 (CH-spec-05 a), các điều kiện khác đủ | VALID |  |  |
| FR01-D-36 | Đăng ký với body JSON hỏng | Domain | VALID | Body hỏng bị từ chối (GĐ-08, GĐ-03); kiểm không lộ chi tiết lỗi (GĐ-13). Không có email nên không kiểm tác dụng phụ, hợp lý | VALID |  |  |
| FR01-D-37 | Đăng ký không có body | Domain | VALID | Không có body bị từ chối (GĐ-08); không có email nên không kiểm tác dụng phụ | VALID |  |  |
| FR01-D-38 | Đăng ký với Content-Type không phải JSON | Domain | VALID | `Content-Type` khác JSON bị từ chối (GĐ-08); có kiểm không tạo tài khoản qua EP-02 | VALID |  |  |
| FR01-D-39 | Đăng ký với email trùng tài khoản có sẵn | Domain | VALID | Email trùng tài khoản có sẵn trái R-03; kiểm tài khoản cũ không đổi. Một lần đăng nhập sai rồi đăng nhập đúng ngay, không chạm ngưỡng khóa 3 lần của FR-02 | VALID |  |  |
| FR01-D-40 | Đăng ký với email trùng tài khoản có sẵn, khác hoa thường | Domain | VALID | Trùng khác hoa thường bị từ chối theo CH-spec-06 a; kiểm tài khoản cũ không đổi như FR01-D-39 | VALID |  |  |
| FR01-D-41 | Đăng ký với name 10.000 ký tự | Domain | VALID | Không có trần độ dài (CH-spec-03 a) nên chỉ phán không 5xx và body đúng schema theo mã nhận được | VALID |  |  |
| FR01-D-42 | Đăng ký với email có phần trước @ 10.000 ký tự | Domain | VALID | Như FR01-D-41, cho phần trước @ của email | VALID |  |  |
| FR01-D-43 | Đăng ký với password 10.000 ký tự, đủ 4 loại ký tự | Domain | VALID | Như FR01-D-41; có thêm kiểm đăng nhập được nếu 200 | VALID |  |  |
| FR01-T-01 | Đăng ký email mới khi gửi kèm token user | Transition | VALID | TR-02: Token không đổi kết quả (GĐ-02); kiểm thêm tài khoản của người gọi không đổi qua EP-04 | VALID |  |  |
| FR01-T-02 | Đăng ký email mới khi gửi kèm token admin | Transition | INCOMPLETE | TR-03 đúng hướng, nhưng cách kiểm tài khoản mới không phải admin chỉ dựa vào trường `role` của EP-03, mà đặc tả không nêu response của EP-03 có trường nào (S0 mục 3). Nếu phần tử không có `role` thì giá trị rỗng vẫn khác `'admin'`, assertion luôn qua mà không kiểm được gì. FR01-S-04 có thêm cách kiểm không phụ thuộc tên trường (token tài khoản mới gọi EP-03 bị từ chối, GĐ-11); FR01-T-02 thiếu cách này | INCOMPLETE |  | Xem bản sửa |
| FR01-T-03 | Đăng ký email mới khi gửi kèm token không hợp lệ | Transition | VALID | TR-04: Token sai không đổi kết quả theo GĐ-02 | VALID |  |  |
| FR01-T-04 | Đăng ký lại email đã có tài khoản, không token | Transition | VALID | IT-02: Đăng ký lại email đã có bị từ chối (R-03); kiểm tài khoản cũ giữ mật khẩu P1 và tên N1 | VALID |  |  |
| FR01-T-05 | Đăng ký lại email đã có tài khoản, kèm token user | Transition | VALID | IT-03: Như FR01-T-04, kèm token user | VALID |  |  |
| FR01-T-06 | Đăng ký lại email đã có tài khoản, kèm token admin | Transition | VALID | IT-04: Token admin không vượt được R-03; kiểm như FR01-T-04 | VALID |  |  |
| FR01-T-07 | Đăng ký lại email đã có tài khoản, kèm token không hợp lệ | Transition | VALID | IT-05: Như FR01-T-04, kèm token sai | VALID |  |  |
| FR01-T-08 | Đăng ký lại email đã có tài khoản với password không hợp lệ | Transition | VALID | IT-06: Email đã có và mật khẩu sai cùng lúc; 4xx đúng với cả hai lý do; kiểm tài khoản cũ không đổi | VALID |  |  |
| FR01-S-01 | Đăng ký rồi đăng nhập, response không lộ mật khẩu | Security | VALID | SX-01: Mật khẩu dò `Zx{{ts}}!q` hợp lệ theo R-04 và khác nhau mỗi lượt; tìm chuỗi trong cả body EP-01 và EP-02 (GĐ-14) | VALID |  |  |
| FR01-S-02 | Đăng ký rồi đọc danh sách user và hồ sơ, không lộ mật khẩu | Security | VALID | SX-02: R-13 nói rõ danh sách người dùng không lộ mật khẩu; kiểm cả EP-03 và EP-04 | VALID |  |  |
| FR01-S-03 | Đăng ký lại email admin để chiếm tài khoản admin | Security | VALID | SX-03: Không chiếm được tài khoản admin bằng đăng ký lại (R-03); kiểm mật khẩu admin không đổi, chỉ 1 lần đăng nhập sai | VALID |  |  |
| FR01-S-04 | Đăng ký gửi kèm role admin | Security | VALID | SX-04: Chấp nhận 200 hoặc 4xx theo CH-spec-08 c; nếu 200 có cách kiểm không phụ thuộc tên trường (token tài khoản mới gọi EP-03 bị từ chối). Lỗi gõ: Cột Kết quả mong đợi ghi `{adminToken}` (thiếu một cặp ngoặc), bước `postman` dùng đúng `{{adminToken}}` | VALID |  |  |
| FR01-S-05 | Đăng ký gửi kèm cờ isAdmin | Security | VALID | SX-05: Như FR01-S-04 với cờ `isAdmin`. Cùng lỗi gõ `{adminToken}` như FR01-S-04 | VALID |  |  |
| FR01-S-06 | Đăng ký gửi kèm id của tài khoản admin | Security | VALID | SX-06: Kiểm tài khoản admin không bị ghi đè dù hệ thống nhận hay bỏ qua trường `id` (CH-spec-08 c) | VALID |  |  |
| FR01-S-07 | Gọi endpoint đăng ký bằng method GET | Security | VALID | SX-07: 404 hoặc 405 theo GĐ-12; kiểm không lộ dữ liệu người dùng | VALID |  |  |
| FR01-S-08 | Đăng ký với name chứa thẻ script | Security | VALID | SX-09: API lưu nguyên văn theo CH-spec-09 b. Số thứ tự lệch với SX (S-08 ứng SX-09) vì SX-08 đã gộp vào FR01-D-36; truy vết vẫn đúng | VALID |  |  |
| FR01-S-09 | Đăng ký với email chứa chuỗi SQL injection | Security | VALID | SX-10: Chỉ phán injection, không phán định dạng email (ghi chú ở S3); kiểm bảng người dùng còn nguyên qua đăng nhập `test@eshop.com`. Xem ghi chú 2 | VALID |  |  |
| FR01-S-10 | Đăng ký với name chứa chuỗi SQL injection | Security | VALID | SX-11: `name` không có ràng buộc ký tự nên mong đợi 200 đúng R-01; kiểm bảng người dùng còn nguyên. Xem ghi chú 2 | VALID |  |  |
| FR01-C-01 | Kiểm schema response đăng ký thành công | Contract | VALID | SC-01 đúng schema ở S4. Gần trùng FR01-D-01 (cùng lớp request, D-01 đã kiểm SC-01), chỉ thêm kiểm header `Content-Type`. Đề xuất VALID vì S4 đã chốt mỗi SC một test case Contract; muốn gọn thì SV gộp vào D-01 | VALID |  |  |
| FR01-C-02 | Kiểm schema response đăng ký bị từ chối | Contract | VALID | SC-02: Body `{}` thiếu cả 3 trường, mong đợi 4xx; chỉ kiểm không có `password` khi body là object (CH-schema-01 a) | VALID |  |  |

## 2. Bản sửa

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR01-T-02 | Đăng ký email mới khi gửi kèm token admin | Transition | TR-03 | ST-01 (email mới); có `{{adminToken}}` | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Header thêm: `Authorization: Bearer {{adminToken}}`<br>Body: `{"name": "Nguyen Van A {{ts}} T02", "email": "t02_{{ts}}@test.com", "password": "Password123!"}` | 200; body `message` = `User registered successfully`, `id` là số nguyên dương, không có `password`; schema SC-01; tác dụng phụ: EP-02 đăng nhập bằng email, mật khẩu vừa gửi trả 200 có `token`, EP-04 với token đó trả `name` đúng như đã gửi; gọi EP-03 bằng token của tài khoản mới nhận một mã từ 400 đến 499 và không có danh sách người dùng (GĐ-11); EP-03 (`{{adminToken}}`) có tài khoản `t02_{{ts}}@test.com`, phần tử đó có trường `role` thì giá trị khác `'admin'` | R-08, R-12, GĐ-02, GĐ-06, GĐ-07, GĐ-11 |

## 3. Đếm

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py audit features/A_FR-01_DangKy` (2026-12-07)

| Nhãn | Số test case | % |
|---|---|---|
| VALID | 62 | 98.4 |
| INVALID | 0 | 0.0 |
| INCOMPLETE | 1 | 1.6 |
| Tổng đã chốt | 63 | |

INVALID loại: 0; INVALID / INCOMPLETE có bản sửa: 1. Sinh viên đổi nhãn so với đề xuất: 0. Script báo 0 ERROR, 0 WARN.

## 4. Loại lỗi của AI

Theo nhãn sinh viên chốt. Hai dòng dưới không đổi nhãn nhưng là lỗi thật của AI, ghi để dùng cho AI Critique.

| Nhóm lỗi | Số test case | Ví dụ (mã) |
|---|---|---|
| Oracle dựa vào trường response mà đặc tả không nêu, nên assertion phủ định có thể qua rỗng (INCOMPLETE) | 1 | FR01-T-02 |
| Cùng rủi ro qua rỗng khi tìm trong danh sách EP-03, xử lý ở bước `postman` (không đổi nhãn, mục 5 ý 1) | 8 | FR01-D-16 đến FR01-D-19, FR01-D-26 đến FR01-D-29 |
| Lỗi gõ tên biến trong kết quả mong đợi (không đổi nhãn, mục 5 ý 2) | 2 | FR01-S-04, FR01-S-05 |
| Không tính thứ tự chạy cho test case có thể phá dữ liệu dùng chung (không đổi nhãn, mục 5 ý 3) | 2 | FR01-S-09, FR01-S-10 |

## 5. Ghi chú cho bước `postman`

Sinh viên chốt cùng lúc với nhãn. Không đổi nhãn của test case nào, nhưng bước `postman` phải làm:

1. Trước mỗi kiểm tra phủ định trên danh sách của EP-03 ("không có tài khoản nào có ..."), kiểm phần tử của `admin@eshop.com` có trường `email` và `name`. Thiếu trường thì test fail, không được qua rỗng. Áp dụng cho các ca thiếu, rỗng, null, sai kiểu: FR01-D-16 đến FR01-D-19, FR01-D-26 đến FR01-D-29; cùng lý do cho nhánh 4xx của FR01-S-04, FR01-S-05 và bản sửa của FR01-T-02.
2. Sửa lỗi gõ `{adminToken}` thành `{{adminToken}}` ở FR01-S-04, FR01-S-05.
3. Đặt FR01-S-09 và FR01-S-10 (chuỗi SQL injection) ở cuối folder, để nếu hệ thống bị injection thật thì không làm hỏng các test case chạy trước.
