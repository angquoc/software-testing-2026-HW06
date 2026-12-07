# FR-07 Giỏ hàng: Audit test case AI sinh

- Bản AI: `ai_raw/s5_testcases.md` (60 test case, commit `eb540b5`)
- Người đề xuất nhãn: Phiên điều phối `7db6d995`, không phải phiên sinh test case (`9651b22c`). Chỉ dựa trên đặc tả API, SRS và `01_design.md`, không dựa trên mã nguồn backend. Ngày: 2026-12-07
- Sinh viên chốt: 2026-12-07. Đồng ý toàn bộ đề xuất, kể cả 6 ghi chú ở mục 5

Nhãn:

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc, trùng, hoặc không thực hiện được. Sửa hoặc loại.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu, assertion hoặc truy vết. Bổ sung.

Các giả định GĐ-01 đến GĐ-27 và phương án CH đã được sinh viên duyệt ở `01_design.md`, nên test case làm đúng theo chúng được coi là đúng đặc tả. Bản AI S5 sinh trước khi có `L-01`; nhãn xét theo `01_design.md` (đã rà theo `L-01`).

## 1. Bảng audit

| Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa |
|---|---|---|---|---|---|---|---|
| FR07-D-01 | Thêm sản phẩm hợp lệ vào giỏ rỗng | Domain | VALID | Body đủ 4 trường như body mẫu (R-03), giá và tên lấy từ sản phẩm gốc (GĐ-05); kiểm 200 hoặc 201 (GĐ-02), SC-03, và tác dụng phụ qua `GET /api/cart` đủ `id`, `quantity`, `name`, `price`. Truy vết gộp lớp hợp lệ đúng S1 | VALID |  |  |
| FR07-D-02 | Xem giỏ với header thiếu tiền tố Bearer | Domain | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-D-03 | Xem giỏ với token rỗng | Domain | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-D-04 | Xem giỏ với token không phải JWT | Domain | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-D-05 | Xem giỏ với JWT sai chữ ký | Domain | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-D-06 | Thêm vào giỏ với header thiếu tiền tố Bearer | Domain | VALID | Đúng lớp token sai của EP-02 (GĐ-03), body hợp lệ nên chỉ một lỗi. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-07 | Thêm vào giỏ với token rỗng | Domain | VALID | Đúng lớp token sai của EP-02 (GĐ-03), body hợp lệ nên chỉ một lỗi. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-08 | Thêm vào giỏ với token không phải JWT | Domain | VALID | Đúng lớp token sai của EP-02 (GĐ-03), body hợp lệ nên chỉ một lỗi. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-09 | Thêm vào giỏ với JWT sai chữ ký | Domain | VALID | Đúng lớp token sai của EP-02 (GĐ-03), body hợp lệ nên chỉ một lỗi. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-10 | Thêm vào giỏ khi thiếu id | Domain | VALID | Đúng lớp `id` không hợp lệ (GĐ-04, GĐ-07), các trường khác hợp lệ; mã lỗi khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-11 | Thêm vào giỏ với id null | Domain | VALID | Đúng lớp `id` không hợp lệ (GĐ-04, GĐ-07), các trường khác hợp lệ; mã lỗi khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-12 | Thêm vào giỏ với id là chuỗi số | Domain | VALID | Đúng lớp `id` không hợp lệ (GĐ-04, GĐ-07), các trường khác hợp lệ; mã lỗi khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-13 | Thêm vào giỏ với id không nguyên | Domain | VALID | Đúng lớp `id` không hợp lệ (GĐ-04, GĐ-07), các trường khác hợp lệ; mã lỗi khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-14 | Thêm vào giỏ sản phẩm không tồn tại | Domain | VALID | Đúng lớp `id` không hợp lệ (GĐ-04, GĐ-07), các trường khác hợp lệ; mã lỗi khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-15 | Thêm vào giỏ với tên khác tên sản phẩm | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-16 | Thêm vào giỏ với tên rỗng | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-17 | Thêm vào giỏ khi thiếu tên | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-18 | Thêm vào giỏ với tên là số | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-19 | Thêm vào giỏ với giá gấp đôi giá gốc | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-20 | Thêm vào giỏ với giá 0 | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-21 | Thêm vào giỏ với giá âm | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-22 | Thêm vào giỏ khi thiếu giá | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-23 | Thêm vào giỏ với giá là chuỗi số | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-24 | Thêm vào giỏ với giá thấp hơn giá gốc 1 đồng | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-25 | Thêm vào giỏ với giá cao hơn giá gốc 1 đồng | Domain | VALID | Đúng GĐ-18: Nhận cả hai nhánh (giỏ lưu giá trị gốc, hoặc 400 và giỏ không đổi), sai khi giỏ lưu giá trị client. Mỗi test case một lớp của `name` hoặc `price` | VALID |  |  |
| FR07-D-26 | Thêm vào giỏ với số lượng âm | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-27 | Thêm vào giỏ rỗng với số lượng 0 | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-28 | Thêm vào giỏ với số lượng không nguyên | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-29 | Thêm vào giỏ với số lượng là chuỗi số | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-30 | Thêm vào giỏ khi thiếu số lượng | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-31 | Thêm vào giỏ với số lượng null | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-32 | Thêm vào giỏ với body là object rỗng | Domain | VALID | Đúng lớp không hợp lệ của `quantity` hoặc body (R-07, GĐ-04, GĐ-06), mong đợi 400 khớp S1. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-D-33 | Thêm vào giỏ với body là mảng JSON rỗng | Domain | INCOMPLETE | Lớp `[]` có mã EC-48 ở `01_design.md` (mục 3), nhưng test case truy vết `V-07`, nên không được tính phủ cho EC-48. Không phải lỗi AI: Mã EC-48 đặt sau khi sinh S5 | INCOMPLETE |  | Xem bản sửa |
| FR07-T-01 | Xem giỏ rỗng hai lần liên tiếp | Transition | VALID | Đúng TR-01, EC-43: Giỏ rỗng trả 200 và rỗng (GĐ-14), gọi lần 2 giống lần 1 (GĐ-20). SC-01 chỉ còn nhánh mảng nên mảng rỗng là kiểm có nghĩa | VALID |  |  |
| FR07-T-02 | Đăng nhập lại khi giỏ rỗng rồi xem giỏ | Transition | VALID | Đúng TR-03 (GĐ-10, GĐ-14). Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-T-03 | Xem giỏ có hàng hai lần liên tiếp | Transition | VALID | Đúng TR-04, EC-44: Kiểm đủ `quantity`, `name` = N, `price` = P ở cả hai lần gọi | VALID |  |  |
| FR07-T-04 | Thêm sản phẩm khác vào giỏ đã có hàng | Transition | VALID | Đúng TR-05, EC-42: Kiểm đúng 2 dòng và dòng X không đổi (GĐ-08) | VALID |  |  |
| FR07-T-05 | Thêm lại cùng sản phẩm vào giỏ cộng dồn số lượng | Transition | VALID | Đúng TR-06, EC-41: Cộng dồn 2 + 3 = 5, vẫn 1 dòng, trích đúng câu SRS FR-07 (R-04, GĐ-08) | VALID |  |  |
| FR07-T-06 | Thanh toán giỏ có hàng thì giỏ được xóa | Transition | VALID | Đúng TR-07 (R-10, GĐ-21): Body checkout theo mẫu `api_specification.md` mục 4.3, `total_amount` = P × 2; có ghi cách xử lý khi checkout lỗi. Cách hiện thực nhánh "bị chặn bởi FR-08" ghi ở mục 5 ý 6 | VALID |  |  |
| FR07-T-07 | Đăng nhập lại khi giỏ có hàng thì giỏ giữ nguyên | Transition | VALID | Đúng TR-08, EC-46 (CH-spec-09 a): Token mới vẫn thấy dòng X `quantity` 2, là kiểm khẳng định | VALID |  |  |
| FR07-T-08 | Thanh toán khi giỏ rỗng thì giỏ vẫn rỗng | Transition | VALID | Đúng IT-02: Không kiểm status checkout theo GĐ-19 (CH-state-01 a). Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-T-09 | Thêm lại sản phẩm đã có với số lượng 0 | Transition | VALID | Đúng IT-03: 400 và dòng X vẫn `quantity` 2; kiểm khẳng định trên giỏ có hàng nên không qua rỗng | VALID |  |  |
| FR07-S-01 | Xem giỏ không có token | Security | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-S-02 | Thêm vào giỏ không có token | Security | VALID | Đúng SX-02, EC-08, SC-06 (R-01, R-13, GĐ-03). Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-S-03 | Thêm vào giỏ với tên chứa payload XSS | Security | VALID | Đúng SX-03 theo GĐ-18, thêm kiểm `GET /api/cart` không chứa `<script>` ở cả hai nhánh (R-14) | VALID |  |  |
| FR07-S-04 | Thêm vào giỏ với SQL injection ở id | Security | VALID | Đúng SX-04: `id` là chuỗi nên 400 theo GĐ-04, không 500, không lộ lỗi CSDL (GĐ-23). Thứ tự chạy ghi ở mục 5 ý 5 | VALID |  |  |
| FR07-S-05 | Thêm vào giỏ với SQL injection ở tên | Security | VALID | Đúng SX-05 theo GĐ-18, GĐ-23. Thứ tự chạy ghi ở mục 5 ý 5 | VALID |  |  |
| FR07-S-06 | Xem giỏ người khác bằng tham số user_id | Security | INCOMPLETE | Tiền điều kiện "user B mới" (giỏ rỗng) làm kiểm "không có dòng X" qua cả khi đọc sai trường (L-01). `01_design.md` SX-06 đã đổi: B có sẵn Y, khẳng định thấy Y rồi mới khẳng định không có X | INCOMPLETE |  | Xem bản sửa |
| FR07-S-07 | Thêm vào giỏ người khác bằng trường user_id | Security | VALID | Đúng SX-07 (GĐ-10, GĐ-12): Kiểm giỏ của A bằng khẳng định (chỉ có X `quantity` 2), nhánh 2xx kiểm Y nằm ở giỏ của B. Không qua rỗng | VALID |  |  |
| FR07-S-08 | Xem giỏ bằng token giả alg none | Security | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu) | INCOMPLETE |  | Xem bản sửa |
| FR07-S-09 | Thêm vào giỏ bằng token giả alg none | Security | VALID | Đúng SX-09 (R-13, GĐ-03). Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-S-10 | Xem giỏ không lộ mật khẩu | Security | VALID | Đúng SX-10 (GĐ-22): Duyệt toàn bộ JSON tìm khóa `password`, và tìm chuỗi mật khẩu dạng chữ | VALID |  |  |
| FR07-S-11 | Thêm vào giỏ với giá do client tự đặt là 1 | Security | VALID | Đúng SX-11, EC-25 theo GĐ-18; đã ghi điều kiện P ≥ 2 để giá 1 nhỏ hơn P | VALID |  |  |
| FR07-S-12 | Thêm vào giỏ với JSON hỏng không lộ lỗi nội bộ | Security | VALID | Đúng SX-12, EC-38: 400, không 500, không lộ stack trace (GĐ-23); đã có `Content-Type`. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |
| FR07-S-13 | Xem giỏ bằng token user khác không thấy hàng của chủ giỏ | Security | INCOMPLETE | Cùng lỗi với FR07-S-06: B có giỏ rỗng nên kiểm "không có dòng X" qua rỗng (L-01). `01_design.md` EC-45 đã đổi: B có sẵn Y | INCOMPLETE |  | Xem bản sửa |
| FR07-S-14 | User khác thêm vào giỏ không làm đổi giỏ của chủ giỏ | Security | VALID | Đúng EC-47 (GĐ-10): Kiểm giỏ của A bằng khẳng định (chỉ có X `quantity` 2) | VALID |  |  |
| FR07-C-01 | Kiểm schema khi xem giỏ có hai dòng | Contract | INCOMPLETE | Chỉ kiểm schema SC-01. Mảng rỗng cũng đúng SC-01, nên test qua cả khi giỏ không lưu gì. `01_design.md` mục 9 ghi C-01 phải khẳng định đọc được đủ 2 dòng X, Y (L-01) | INCOMPLETE |  | Xem bản sửa |
| FR07-C-02 | Kiểm schema lỗi khi xem giỏ với lược đồ Basic | Contract | INCOMPLETE | Kết quả mong đợi "body không có dòng X" trên body lỗi chưa biết cấu trúc thì luôn qua, kể cả khi body lộ giỏ dưới tên trường khác (L-01). `01_design.md` đã đổi "Bị từ chối" thành "body không chứa chuỗi tên N" (mục 7, dòng S1 Ký hiệu). Lược đồ `Basic` thuộc lớp EC-03 (không phải `Bearer`), truy vết đúng | INCOMPLETE |  | Xem bản sửa |
| FR07-C-03 | Kiểm schema khi thêm vào giỏ với số lượng 1 | Contract | VALID | Đúng SC-03, BV-02: `quantity` 1 là LB (R-07), kiểm JSON hợp lệ (CH-spec-08) và dòng X `quantity` 1 | VALID |  |  |
| FR07-C-04 | Kiểm schema lỗi khi thêm sản phẩm id 0 | Contract | VALID | Đúng SC-04, SC-05, EC-18: `id` 0 cùng lớp EC-18 (S1 "Lớp không đưa vào"); schema lỗi chung cho cả 400 và 404. Kiểm phủ định "giỏ vẫn rỗng" cần bước xác nhận cách đọc giỏ đầu folder, xử lý ở bước `postman` (mục 5 ý 2), không đổi nhãn | VALID |  |  |

## 2. Bản sửa

Giữ mã cũ. Chỉ đổi phần ghi trong cột "Lý do AI đề xuất" của mục 1; phần còn lại giữ như bản AI.

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR07-D-02 | Xem giỏ với header thiếu tiền tố Bearer | Domain | EC-03 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: {{token}}` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS FR-02; GĐ-03, GĐ-11, GĐ-27; L-01 |
| FR07-D-03 | Xem giỏ với token rỗng | Domain | EC-04 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer ` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS mục 9 SEC-02; GĐ-03, GĐ-27; L-01 |
| FR07-D-04 | Xem giỏ với token không phải JWT | Domain | EC-05 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer abc123` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS mục 9 SEC-02; GĐ-03, GĐ-27; L-01 |
| FR07-D-05 | Xem giỏ với JWT sai chữ ký | Domain | EC-06 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer <token sai chữ ký>` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS mục 9 SEC-02; GĐ-03, GĐ-27; L-01 |
| FR07-D-33 | Thêm vào giỏ với body là mảng JSON rỗng | Domain | EC-48 | User mới | `POST /api/cart`<br>`Authorization: Bearer {{token}}`<br>`Content-Type: application/json`<br>Body: `[]` | 400 (SC-04); giỏ vẫn rỗng | `api_specification.md` mục 4.2 (body mẫu là object); GĐ-04 |
| FR07-S-01 | Xem giỏ không có token | Security | SX-01, EC-02, SC-02 | User mới, đã thêm X (2) | `GET /api/cart`<br>Không có `Authorization` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS mục 9 SEC-02; `api_specification.md` mục 4; GĐ-03, GĐ-27; L-01 |
| FR07-S-06 | Xem giỏ người khác bằng tham số user_id | Security | SX-06 | User A đã thêm X (2); user B đã thêm Y (1) | `GET /api/cart?user_id={{userIdA}}`<br>`Authorization: Bearer {{tokenB}}` | 200; body có dòng `{{idY}}` `quantity` 1 (giỏ của B); không có dòng `{{idX}}` của A | GĐ-10, GĐ-24; L-01 |
| FR07-S-08 | Xem giỏ bằng token giả alg none | Security | SX-08 | User A đã thêm X (2) | `GET /api/cart`<br>`Authorization: Bearer <token alg none từ {{tokenA}}>` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS mục 9 SEC-02; GĐ-03, GĐ-27; L-01 |
| FR07-S-13 | Xem giỏ bằng token user khác không thấy hàng của chủ giỏ | Security | EC-45 | User A đã thêm X (2); user B đã thêm Y (1) | `GET /api/cart`<br>`Authorization: Bearer {{tokenB}}` | 200; có dòng `{{idY}}` `quantity` 1; không có dòng `{{idX}}` | GĐ-10; L-01 |
| FR07-C-01 | Kiểm schema khi xem giỏ có hai dòng | Contract | SC-01 | User mới, đã thêm X (2) và Y (1) | `GET /api/cart`<br>`Authorization: Bearer {{token}}` | 200; body đúng SC-01 (mảng ở gốc; mỗi dòng có `id`, `quantity` số nguyên ≥ 1; `name` chuỗi, `price` số > 0 nếu có); mảng có đúng 2 phần tử: Dòng `{{idX}}` `quantity` 2 và dòng `{{idY}}` `quantity` 1 | GĐ-01, GĐ-09, GĐ-25, GĐ-26; L-01 |
| FR07-C-02 | Kiểm schema lỗi khi xem giỏ với lược đồ Basic | Contract | SC-02, EC-03 | User mới, đã thêm X (2) | `GET /api/cart`<br>`Authorization: Basic dXNlcjpwYXNz` | Bị từ chối: 401 hoặc 403; body là JSON không phải mảng (SC-02); body không chứa chuỗi `{{nameX}}` (tên N của X đang có trong giỏ) | SRS FR-02; GĐ-03, GĐ-27; L-01 |

## 3. Đếm

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py audit features/B_FR-07_GioHang` (2026-12-07)

| Nhãn | Số test case | % |
|---|---|---|
| VALID | 49 | 81.7 |
| INVALID | 0 | 0.0 |
| INCOMPLETE | 11 | 18.3 |
| Tổng đã chốt | 60 | |

INVALID loại: 0; INVALID / INCOMPLETE có bản sửa: 11. Sinh viên đổi nhãn so với đề xuất: 0. Script báo 0 ERROR, 0 WARN.

`check_tc.py coverage features/B_FR-07_GioHang --final`: 83/83 mục thiết kế (100%), EC-48 được phủ qua bản sửa FR07-D-33. WARN duy nhất: Chưa có `03_extend.md`.

## 4. Loại lỗi của AI

Theo nhãn sinh viên chốt. Hai dòng cuối không đổi nhãn nhưng là lỗi thật của AI, ghi để dùng cho AI Critique.

| Nhóm lỗi | Số test case | Ví dụ (mã) |
|---|---|---|
| Kiểm phủ định "không có dòng X" trên body lỗi chưa biết cấu trúc, qua rỗng (INCOMPLETE) | 7 | FR07-D-02 đến FR07-D-05, FR07-S-01, FR07-S-08, FR07-C-02 |
| Kiểm phủ định "không có dòng X" trên giỏ rỗng của user khác, qua rỗng (INCOMPLETE) | 2 | FR07-S-06, FR07-S-13 |
| Chỉ kiểm schema, mảng rỗng cũng qua (INCOMPLETE) | 1 | FR07-C-01 |
| Truy vết về biến thay vì lớp (INCOMPLETE, không phải lỗi AI: Mã EC-48 đặt sau khi sinh) | 1 | FR07-D-33 |
| Thiếu header `Content-Type: application/json` ở request có body JSON (không đổi nhãn, mục 5 ý 1) | 45 | Request chính của mọi test case `POST` trừ FR07-D-33, FR07-S-12, cộng FR07-T-02, FR07-T-07 (đăng nhập lại). Request ở mục "Dữ liệu dùng chung" cũng thiếu, nên cả 60 test case bị ảnh hưởng qua tiền điều kiện |
| Kiểm phủ định "giỏ vẫn rỗng" không có bước xác nhận cách đọc giỏ (không đổi nhãn, mục 5 ý 2) | 40 | FR07-D-06 đến FR07-D-33, FR07-T-01, FR07-T-02, FR07-T-06, FR07-T-08, FR07-S-02 đến FR07-S-05, FR07-S-09, FR07-S-11, FR07-S-12, FR07-C-04 |

## 5. Ghi chú cho bước `postman`

Sinh viên chốt cùng lúc với nhãn. Không đổi nhãn của test case nào, nhưng bước `postman` phải làm:

1. Gửi `Content-Type: application/json` cho mọi request có body JSON, kể cả request ở tiền điều kiện (đăng ký, đăng nhập, thêm X, thêm Y, checkout). Căn cứ: `01_design.md` mục 3 (Ký hiệu). Đây là quy tắc chung cho cả folder nên không đổi nhãn từng test case.
2. Đầu folder FR-07, sau khi có X: Chạy bước xác nhận cách đọc giỏ (`01_design.md` mục 4, phần 8): User kiểm tra thêm X (2), `GET /api/cart` phải là mảng và có phần tử `id` = `{{idX}}`, `quantity` 2. Mọi kiểm phủ định "giỏ vẫn rỗng", "giỏ không đổi", "không có dòng X" chỉ dùng đúng cách đọc này.
3. "Giỏ vẫn rỗng" viết thành: Status 200, body là mảng và có độ dài 0. Không viết thành "không tìm thấy dòng X", vì cách đó qua cả khi body không phải mảng.
4. Mục "Dữ liệu dùng chung" của bản AI định nghĩa "Bị từ chối" là "không có dòng giỏ nào". Dùng định nghĩa của `01_design.md`: Body không chứa chuỗi tên N của sản phẩm đang có trong giỏ.
5. Đặt FR07-S-04, FR07-S-05 (SQL injection) cuối folder FR-07, sau nhóm Contract (quyết định của sinh viên ở `01_design.md` mục 5).
6. FR07-T-06: Checkout không trả 2xx thì assertion checkout fail với thông báo "bị chặn bởi FR-08" và không chạy assertion giỏ rỗng; `04_results.md` ghi đây không phải bug của giỏ (GĐ-21).
