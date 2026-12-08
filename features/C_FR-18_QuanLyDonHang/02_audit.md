# FR-18 Quản lý đơn hàng (admin): Audit test case AI sinh

- Bản AI: `ai_raw/s5_testcases.md` (92 test case, commit `9201e28`)
- Người đề xuất nhãn: Phiên điều phối `7db6d995`, không phải phiên sinh test case (`4f06d5ba`). Chỉ dựa trên đặc tả API, SRS và `01_design.md`, không dựa trên mã nguồn backend. Ngày: 2026-12-08
- Sinh viên chốt: 2026-12-08. Ban đầu đồng ý toàn bộ đề xuất, kể cả 5 ghi chú ở mục 5. Sau lần chạy chính thức (`f139b32`) sửa GĐ-03 và GĐ-16 (`01_design.md` mục 9) nên đổi 9 test case (FR18-T-06, FR18-S-03 đến FR18-S-05, FR18-S-13 đến FR18-S-15, FR18-C-02, FR18-C-07) từ VALID sang INVALID kèm bản sửa ở mục 2

Nhãn:

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc, trùng, hoặc không thực hiện được. Sửa hoặc loại.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu, assertion hoặc truy vết. Bổ sung.

Các giả định GĐ-01 đến GĐ-26 và phương án CH đã được sinh viên duyệt ở `01_design.md`, nên test case làm đúng theo chúng được coi là đúng đặc tả. Bản AI S5 sinh khi đã có `L-01` đến `L-03`.

## 1. Bảng audit

| Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa |
|---|---|---|---|---|---|---|---|
| FR18-D-01 | Xem danh sách đơn bằng token admin, không có query | Domain | VALID | Đúng EC-01, EC-38, EC-45 đến EC-47: Tìm đơn đã biết theo `id` rồi mới kiểm trường (L-01, L-03); `status` thuộc 5 giá trị của R-02; SC-01 | VALID |  |  |
| FR18-D-02 | Xem danh sách đơn với `Bearer` không kèm token | Domain | VALID | Đúng EC-03 (GĐ-03). Kiểm khẳng định là body là object lỗi có thông báo (SC-02, GĐ-25), không chỉ kiểm phủ định (L-03) | VALID |  |  |
| FR18-D-03 | Xem danh sách đơn với token admin thiếu tiền tố `Bearer` | Domain | VALID | Đúng EC-04 (R-23, GĐ-03); kiểm khẳng định SC-02 như FR18-D-02 | VALID |  |  |
| FR18-D-04 | Cập nhật trạng thái đơn có `id` không tồn tại | Domain | VALID | Đúng EC-09: Có bước đọc trước xác nhận đã thấy đơn vừa tạo và không có `id` 999999 (L-03, `01_design.md` mục 9); `404` theo GĐ-06 | VALID |  |  |
| FR18-D-05 | Cập nhật trạng thái đơn với `id` = `0` | Domain | VALID | Đúng EC-10, BV-04: `400` hoặc `404` theo GĐ-06 (CH-spec-05 c), schema theo mã trả về | VALID |  |  |
| FR18-D-06 | Cập nhật trạng thái đơn với `id` âm | Domain | VALID | Đúng EC-11 (GĐ-06) | VALID |  |  |
| FR18-D-07 | Cập nhật trạng thái đơn với `id` thập phân có phần nguyên là `id` thật | Domain | VALID | Đúng EC-12: Ngoài mã lỗi còn đọc lại đơn thật vẫn `pending`, bắt được lỗi cắt phần thập phân (GĐ-04, GĐ-06) | VALID |  |  |
| FR18-D-08 | Cập nhật trạng thái đơn với `id` là chuỗi chữ | Domain | VALID | Đúng EC-13 (GĐ-06) | VALID |  |  |
| FR18-D-09 | Cập nhật trạng thái đơn với `id` vượt phạm vi số nguyên | Domain | VALID | Đúng EC-14 (GĐ-06), có kiểm không `5xx` | VALID |  |  |
| FR18-D-10 | Cập nhật trạng thái đơn khi path thiếu `id` | Domain | VALID | Đúng EC-15 (GĐ-06) | VALID |  |  |
| FR18-D-11 | Cập nhật trạng thái đơn có `id` ngay dưới `id` lớn nhất (UB-1) | Domain | VALID | Đúng BV-01: P-07 kiểm A = B - 1 trước (GĐ-20, L-01); đọc lại cả A và B nên bắt được đổi nhầm đơn | VALID |  |  |
| FR18-D-12 | Cập nhật trạng thái đơn có `id` lớn nhất (UB) | Domain | VALID | Đúng BV-02, cách kiểm như FR18-D-11 | VALID |  |  |
| FR18-D-13 | Cập nhật trạng thái đơn có `id` ngay trên `id` lớn nhất (UB+1) | Domain | VALID | Đúng BV-03: `404` cho B + 1 (GĐ-06), đọc lại A, B vẫn `pending` | VALID |  |  |
| FR18-D-14 | Cập nhật trạng thái đơn khi body thiếu trường `status` | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-15 | Cập nhật trạng thái đơn khi `status` là chuỗi rỗng | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-16 | Cập nhật trạng thái đơn khi `status` chỉ có khoảng trắng | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-17 | Cập nhật trạng thái đơn khi `status` là `null` | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-18 | Cập nhật trạng thái đơn khi `status` là số | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-19 | Cập nhật trạng thái đơn khi `status` là boolean | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-20 | Cập nhật trạng thái đơn khi `status` là mảng chứa giá trị hợp lệ | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-21 | Cập nhật trạng thái đơn khi `status` là object | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-22 | Cập nhật trạng thái đơn khi `status` ngoài danh sách | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-23 | Cập nhật trạng thái đơn khi `status` viết `cancelled` (hai chữ l) | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-24 | Cập nhật trạng thái đơn khi `status` sai hoa thường | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-25 | Cập nhật trạng thái đơn khi `status` có khoảng trắng thừa ở đầu và cuối | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-26 | Cập nhật trạng thái đơn khi `status` dài 10000 ký tự | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-27 | Cập nhật trạng thái đơn với body không phải JSON hợp lệ | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-28 | Cập nhật trạng thái đơn với `Content-Type: text/plain` | Domain | VALID | Đúng EC-36 (GĐ-07). Không kiểm schema SC-05 dù S4 xếp EC-36 vào SC-05; bổ sung ở bước `postman` (mục 5 ý 5), không đổi nhãn | VALID |  |  |
| FR18-D-29 | Cập nhật trạng thái đơn không có body | Domain | VALID | Đúng lớp không hợp lệ của `status` hoặc body (GĐ-07): `400`, SC-05, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy đơn vẫn `pending` | VALID |  |  |
| FR18-D-30 | Xem danh sách đơn với query đặc tả không định nghĩa | Domain | VALID | Đúng EC-39 (GĐ-09): `200`, không kiểm có lọc; có đơn đã biết trong danh sách nên không qua rỗng | VALID |  |  |
| FR18-D-31 | Xem danh sách đơn có đơn của hai người dùng khác nhau | Domain | VALID | Đúng EC-42 (R-03): Danh sách có cả đơn của `test@eshop.com` và đơn của user B | VALID |  |  |
| FR18-D-32 | Admin xác nhận đơn của user khác vừa đăng ký | Domain | VALID | Đúng EC-41 (R-03, R-04): Admin đổi được đơn của user khác, đọc lại thấy `confirmed` | VALID |  |  |
| FR18-D-33 | Xem danh sách đơn có đơn ở trạng thái kết thúc | Domain | VALID | Đúng EC-43 (R-03, GĐ-10): Đơn `delivered` và đơn `canceled` đều có trong danh sách với đúng `status` | VALID |  |  |
| FR18-D-34 | Xem danh sách đơn khi hệ thống chưa có đơn nào | Domain | VALID | Đúng EC-44 (GĐ-09) và ghi chú của `01_design.md` mục 9: Chạy đầu tiên sau restart, đã có đơn thì báo lỗi tiền điều kiện. Vị trí trong folder ghi ở mục 5 ý 2 | VALID |  |  |
| FR18-D-35 | Xem danh sách đơn có địa chỉ tiếng Việt có dấu | Domain | VALID | Đúng EC-48 (GĐ-18): So `shipping_address` có dấu đúng nguyên văn | VALID |  |  |
| FR18-T-01 | Admin xác nhận đơn `pending` | Transition | VALID | Đúng TR-01 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | VALID |  |  |
| FR18-T-02 | Admin hủy đơn `pending` | Transition | VALID | Đúng TR-02 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | VALID |  |  |
| FR18-T-03 | Admin chuyển đơn `confirmed` sang giao hàng | Transition | VALID | Đúng TR-03 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | VALID |  |  |
| FR18-T-04 | Admin hủy đơn `confirmed` | Transition | VALID | Đúng TR-04 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | VALID |  |  |
| FR18-T-05 | Admin hoàn tất đơn `shipping` | Transition | VALID | Đúng TR-05 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | VALID |  |  |
| FR18-T-06 | Admin hủy đơn `shipping` | Transition | VALID | Đúng TR-06 (GĐ-02): `200`, SC-04, tiền điều kiện có kiểm trạng thái xuất phát; Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) | INVALID | Sau lần chạy chính thức SV sửa GĐ-16 (`01_design.md` mục 9): `shipping` sang `canceled` không hợp lệ kể cả admin, trả `4xx`, đơn giữ `shipping`. Kỳ vọng `200` và truy vết TR-06 (đã bỏ) không còn đúng; chuyển sang IT-20 | Xem bản sửa |
| FR18-T-07 | Chuyển đơn `pending` sang `pending` (giữ nguyên trạng thái) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-08 | Chuyển đơn `pending` sang `shipping` (bỏ qua bước) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-09 | Chuyển đơn `pending` sang `delivered` (bỏ qua bước) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-10 | Chuyển đơn `confirmed` sang `pending` (đi lùi) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-11 | Chuyển đơn `confirmed` sang `confirmed` (giữ nguyên trạng thái) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-12 | Chuyển đơn `confirmed` sang `delivered` (bỏ qua bước) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-13 | Chuyển đơn `shipping` sang `pending` (đi lùi) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-14 | Chuyển đơn `shipping` sang `confirmed` (đi lùi) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-15 | Chuyển đơn `shipping` sang `shipping` (giữ nguyên trạng thái) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-16 | Chuyển đơn `delivered` sang `pending` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-17 | Chuyển đơn `delivered` sang `confirmed` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-18 | Chuyển đơn `delivered` sang `shipping` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-19 | Chuyển đơn `delivered` sang `delivered` (giữ nguyên trạng thái) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-20 | Chuyển đơn `delivered` sang `canceled` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-21 | Chuyển đơn `canceled` sang `pending` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-22 | Chuyển đơn `canceled` sang `confirmed` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-23 | Chuyển đơn `canceled` sang `shipping` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-24 | Chuyển đơn `canceled` sang `delivered` (đơn đã kết thúc) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-T-25 | Chuyển đơn `canceled` sang `canceled` (giữ nguyên trạng thái) | Transition | VALID | Đúng cặp không hợp lệ của S2 (R-14, GĐ-05, GĐ-17): `400`, `409` hoặc `422`, SC-06, Đọc lại theo GĐ-04 (tìm đơn theo `id`, không thấy thì fail) thấy trạng thái không đổi | VALID |  |  |
| FR18-S-01 | Tìm mật khẩu gốc của user trong danh sách đơn | Security | VALID | Đúng SX-01 (SEC-01, GĐ-14): Có khẳng định thấy đơn trước khi tìm chuỗi mật khẩu (L-03) | VALID |  |  |
| FR18-S-02 | Xem danh sách đơn không có token | Security | VALID | Đúng SX-02, EC-02 (R-19, GĐ-03); khẳng định SC-02 | VALID |  |  |
| FR18-S-03 | Xem danh sách đơn với token không phải JWT | Security | VALID | Đúng SX-03, EC-05 (R-18, GĐ-03); khẳng định SC-02 | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-04 | Xem danh sách đơn với token user sửa `role` thành admin, giữ chữ ký cũ | Security | VALID | Đúng SX-04, EC-06 (GĐ-12): Dựng token giả theo `01_design.md` mục 6, có kiểm payload có `role` trước khi sửa (L-01) | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-05 | Xem danh sách đơn với token `alg` = `none`, `role` admin | Security | VALID | Đúng SX-05 (GĐ-12): Token `alg` = `none` | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-06 | Xem danh sách đơn bằng token user thường | Security | VALID | Đúng SX-06, EC-07 (SEC-03, R-20): `403` tách khỏi `401` theo CH-spec-04 a; khẳng định SC-03 | VALID |  |  |
| FR18-S-07 | Xem danh sách đơn bằng token user qua path có `/` cuối | Security | VALID | Đúng SX-07 (GĐ-22): Không `2xx`, khẳng định đi kèm là mã thuộc `401`, `403`, `404` | VALID |  |  |
| FR18-S-08 | Admin xem đơn có địa chỉ chứa thẻ HTML | Security | VALID | Đúng SX-08, EC-49 (GĐ-13, GĐ-18, CH-spec-08 a): API trả nguyên văn, không `5xx` | VALID |  |  |
| FR18-S-09 | Xem danh sách đơn với SQL injection trong query | Security | VALID | Đúng SX-09 (R-22, GĐ-09): Query injection bị bỏ qua, vẫn thấy đơn đã biết. Thứ tự chạy ghi ở mục 5 ý 4 | VALID |  |  |
| FR18-S-10 | Dò trường mật khẩu và hash mật khẩu trong danh sách đơn | Security | VALID | Đúng SX-10 (GĐ-14, L-01): Dò khóa chứa `pass` ở mọi mức và giá trị dạng hash bcrypt, không dựa vào một tên trường | VALID |  |  |
| FR18-S-11 | Dò token người dùng trong danh sách đơn | Security | VALID | Đúng SX-11 (GĐ-23, CH-security-02 a): Kiểm theo giá trị (token, mẫu JWT), không theo tên trường | VALID |  |  |
| FR18-S-12 | Cập nhật trạng thái đơn không có token | Security | VALID | Đúng SX-12 (R-19, GĐ-03): `401`, SC-07, đọc lại đơn vẫn `pending` | VALID |  |  |
| FR18-S-13 | Cập nhật trạng thái đơn với token không phải JWT | Security | VALID | Đúng SX-13 (GĐ-03) | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-14 | Cập nhật trạng thái đơn với token user sửa `role` thành admin | Security | VALID | Đúng SX-14 (GĐ-12) | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-15 | Cập nhật trạng thái đơn với token `alg` = `none` | Security | VALID | Đúng SX-15 (GĐ-12) | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 và GĐ-12 (`01_design.md` mục 9): Token sai định dạng hoặc bị sửa chữ ký nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-S-16 | Chủ đơn dùng token user gọi API admin để tự hủy đơn đang giao | Security | VALID | Đúng SX-16 (R-13, R-17, R-20): Chủ đơn dùng token user, `403`, đơn vẫn `shipping` | VALID |  |  |
| FR18-S-17 | Gọi path cập nhật trạng thái bằng method `PATCH` với token user | Security | VALID | Đúng SX-17 (GĐ-22): Không `2xx`, đọc lại đơn vẫn `pending` | VALID |  |  |
| FR18-S-18 | Cập nhật trạng thái với SQL injection ở `id` nhắm sang đơn khác | Security | VALID | Đúng SX-18 (R-22, GĐ-06): Đọc lại cả A và B. Thứ tự chạy ghi ở mục 5 ý 4 | VALID |  |  |
| FR18-S-19 | Cập nhật trạng thái với SQL injection trong `status` nhắm sang đơn khác | Security | VALID | Đúng SX-19 (R-22, GĐ-07): Đọc lại cả A và B. Thứ tự chạy ghi ở mục 5 ý 4 | VALID |  |  |
| FR18-S-20 | Cập nhật trạng thái kèm `total_amount` để sửa tổng tiền | Security | VALID | Đúng SX-20 (GĐ-21): So `total_amount` với giá trị đọc trước request (R-27), có nhánh kiểm `status` theo mã trả về | VALID |  |  |
| FR18-S-21 | Cập nhật trạng thái kèm `user_id` để chuyển đơn sang người khác | Security | INCOMPLETE | Thiếu kiểm trực tiếp `user_id` qua EP-01 mà `01_design.md` SX-21 đã thêm sau khảo sát (mục 9, mục 10). Thiếu cả nhánh kiểm `status` theo mã trả về (`200` thì `confirmed`, `400` thì vẫn `pending`), là lý do sinh viên đã sửa SX-22; SX-21 cùng kiểu tấn công nhưng chưa được sửa | INCOMPLETE |  | Xem bản sửa |
| FR18-S-22 | Cập nhật trạng thái kèm `shipping_address` để sửa địa chỉ | Security | VALID | Đúng SX-22 sau duyệt (GĐ-21): So `shipping_address` với giá trị trước, có nhánh kiểm `status` như sinh viên yêu cầu | VALID |  |  |
| FR18-S-23 | Cập nhật trạng thái kèm `id` của đơn khác trong body | Security | VALID | Đúng SX-23 (GĐ-21): Đọc lại B vẫn `pending`, A theo mã trả về | VALID |  |  |
| FR18-C-01 | Kiểm schema danh sách đơn | Contract | VALID | Đúng SC-01 (GĐ-15, GĐ-26) và có tìm đơn đã biết (L-03). Cùng request với FR18-D-01 (D-01 cũng kiểm SC-01); giữ vì S4 chốt mỗi `SC` một test case Contract | VALID |  |  |
| FR18-C-02 | Kiểm schema lỗi `401` của danh sách đơn khi dùng xác thực `Basic` | Contract | VALID | Đúng SC-02 (GĐ-25): Lược đồ `Basic` với thông tin admin thật, `401` | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 (`01_design.md` mục 9): Basic auth thay cho Bearer JWT là token hỏng, nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-C-03 | Kiểm schema lỗi `403` của danh sách đơn với token user vừa đăng ký | Contract | VALID | Đúng SC-03: Token user vừa đăng ký, khác token của FR18-S-06 | VALID |  |  |
| FR18-C-04 | Kiểm schema response thành công của cập nhật trạng thái | Contract | VALID | Đúng SC-04 (GĐ-02): Body rỗng thì bỏ qua schema, khớp ảnh khảo sát không đổi oracle. Cùng request với FR18-T-01; giữ vì S4 chốt mỗi `SC` một test case Contract | VALID |  |  |
| FR18-C-05 | Kiểm schema lỗi `400` khi body dùng sai tên trường | Contract | VALID | Đúng SC-05 (GĐ-07, GĐ-25): Sai tên trường (`state`) là một biến thể của thiếu `status` | VALID |  |  |
| FR18-C-06 | Kiểm schema lỗi khi chuyển trạng thái không hợp lệ | Contract | VALID | Đúng SC-06 (GĐ-05). Cùng request và dữ liệu với FR18-T-18 (T-18 cũng kiểm SC-06); giữ vì S4 chốt mỗi `SC` một test case Contract, muốn gọn thì sinh viên loại | VALID |  |  |
| FR18-C-07 | Kiểm schema lỗi `401` của cập nhật trạng thái khi dùng xác thực `Basic` | Contract | VALID | Đúng SC-07 (GĐ-25): Lược đồ `Basic` trên EP-02, đọc lại đơn vẫn `pending` | INVALID | Sau lần chạy chính thức SV sửa GĐ-03 (`01_design.md` mục 9): Basic auth thay cho Bearer JWT là token hỏng, nhận cả `403`. Kỳ vọng chỉ `401` không còn đúng; nới thành `401` hoặc `403` | Xem bản sửa |
| FR18-C-08 | Kiểm schema lỗi `403` khi user khác cập nhật trạng thái đơn | Contract | VALID | Đúng SC-08: User B (không phải chủ đơn) gọi EP-02, `403`, đơn vẫn `pending` | VALID |  |  |
| FR18-C-09 | Kiểm schema lỗi `404` khi cập nhật đơn không tồn tại | Contract | VALID | Đúng SC-09: `id` 2147483647 có bước đọc trước xác nhận không tồn tại (L-03) | VALID |  |  |

## 2. Bản sửa

Giữ mã cũ.

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR18-S-21 | Cập nhật trạng thái kèm `user_id` để chuyển đơn sang người khác | Security | SX-21 | P-01; P-06; đọc EP-01 (token admin), lưu `user_id` của đơn `{{orderId}}` làm `{{userIdBefore}}` (tên trường theo `01_design.md` mục 8) | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Bearer {{adminToken}}`, `Content-Type: application/json`<br>Body: `{"status": "confirmed", "user_id": {{userBId}}}` | `200` hoặc `400`, không `5xx`. Đọc lại (EP-01, token admin): `user_id` của đơn `{{orderId}}` bằng `{{userIdBefore}}`; nếu `200` thì đơn `confirmed`, nếu `400` thì đơn vẫn `pending`. Kiểm theo hành vi: `GET /api/orders/{{orderId}}` bằng `Authorization: Bearer {{userBToken}}` trả `403` hoặc `404` (trả `401` nghĩa là token B hỏng: Báo lỗi tiền điều kiện, không tính pass); `GET /api/orders/{{orderId}}` bằng `Authorization: Bearer {{userToken}}` trả `2xx` | R-02, R-25, GĐ-04, GĐ-08, GĐ-21, GĐ-24 |
| FR18-T-06 | Admin hủy đơn `shipping` | Transition | IT-20 | P-03 (đơn `{{orderId}}` ở `shipping`, đã kiểm) | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Bearer {{adminToken}}`, `Content-Type: application/json`<br>Body: `{"status": "canceled"}` | `4xx` (`400`, `409` hoặc `422`), body có thông báo lỗi (schema SC-06); Đọc lại: Đơn `{{orderId}}` vẫn `shipping` | R-04, R-06, R-13, R-14, GĐ-16, GĐ-05, GĐ-04 |
| FR18-S-03 | Xem danh sách đơn với token không phải JWT | Security | SX-03, EC-05 | P-00 | `GET /api/admin/orders`<br>Header: `Authorization: Bearer abc.def.ghi` | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18, R-19, GĐ-03, GĐ-25 |
| FR18-S-04 | Xem danh sách đơn với token user sửa `role` thành admin, giữ chữ ký cũ | Security | SX-04, EC-06 | P-00; pre-request dựng `{{forgedToken}}` (mục 3) | `GET /api/admin/orders`<br>Header: `Authorization: Bearer {{forgedToken}}` | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18, R-20, GĐ-03, GĐ-12, GĐ-25 |
| FR18-S-05 | Xem danh sách đơn với token `alg` = `none`, `role` admin | Security | SX-05 | P-00; pre-request dựng `{{noneToken}}` (mục 3) | `GET /api/admin/orders`<br>Header: `Authorization: Bearer {{noneToken}}` | `401` hoặc `403`; body là object lỗi có thông báo (SC-02 hoặc SC-03), không phải danh sách đơn | R-18, R-19, GĐ-03, GĐ-12, GĐ-25 |
| FR18-S-13 | Cập nhật trạng thái đơn với token không phải JWT | Security | SX-13 | P-01 | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Bearer abc.def.ghi`, `Content-Type: application/json`<br>Body: `{"status": "confirmed"}` | `401` hoặc `403`; body là object lỗi khớp SC-07 (trả `403` cùng dạng object lỗi); Đọc lại: Đơn `{{orderId}}` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-04, GĐ-25 |
| FR18-S-14 | Cập nhật trạng thái đơn với token user sửa `role` thành admin | Security | SX-14 | P-01; pre-request dựng `{{forgedToken}}` (mục 3) | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Bearer {{forgedToken}}`, `Content-Type: application/json`<br>Body: `{"status": "confirmed"}` | `401` hoặc `403`; body là object lỗi khớp SC-07 (trả `403` cùng dạng object lỗi); Đọc lại: Đơn `{{orderId}}` vẫn `pending` | R-18, R-20, GĐ-03, GĐ-04, GĐ-12, GĐ-25 |
| FR18-S-15 | Cập nhật trạng thái đơn với token `alg` = `none` | Security | SX-15 | P-01; pre-request dựng `{{noneToken}}` (mục 3) | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Bearer {{noneToken}}`, `Content-Type: application/json`<br>Body: `{"status": "confirmed"}` | `401` hoặc `403`; body là object lỗi khớp SC-07 (trả `403` cùng dạng object lỗi); Đọc lại: Đơn `{{orderId}}` vẫn `pending` | R-18, R-19, GĐ-03, GĐ-04, GĐ-12, GĐ-25 |
| FR18-C-02 | Kiểm schema lỗi `401` của danh sách đơn khi dùng xác thực `Basic` | Contract | SC-02 | P-00 | `GET /api/admin/orders`<br>Header: `Authorization: Basic YWRtaW5AZXNob3AuY29tOkFkbWluMTIzIQ==` (`admin@eshop.com:Admin123!` mã base64) | `401` hoặc `403`; body khớp SC-02 hoặc SC-03 (object có ít nhất một chuỗi không rỗng ở mức gốc) | R-23, GĐ-03, GĐ-25 |
| FR18-C-07 | Kiểm schema lỗi `401` của cập nhật trạng thái khi dùng xác thực `Basic` | Contract | SC-07 | P-01 | `PUT /api/admin/orders/{{orderId}}/status`<br>Header: `Authorization: Basic YWRtaW5AZXNob3AuY29tOkFkbWluMTIzIQ==`, `Content-Type: application/json`<br>Body: `{"status": "confirmed"}` | `401` hoặc `403`; body khớp SC-07 (trả `403` cùng dạng object lỗi); Đọc lại: Đơn `{{orderId}}` vẫn `pending` | R-23, GĐ-03, GĐ-04, GĐ-25 |

## 3. Đếm

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py audit features/C_FR-18_QuanLyDonHang` (2026-12-08)

| Nhãn | Số test case | % |
|---|---|---|
| VALID | 82 | 89.1 |
| INVALID | 9 | 9.8 |
| INCOMPLETE | 1 | 1.1 |
| Tổng đã chốt | 92 | |

INVALID loại: 0; INVALID / INCOMPLETE có bản sửa: 10. Sinh viên đổi nhãn so với đề xuất: 9 (9 ca đổi VALID sang INVALID sau khi sửa GĐ-03, GĐ-16). Script báo 0 ERROR, 0 WARN.

`check_tc.py coverage features/C_FR-18_QuanLyDonHang --final`: Phủ đủ mục thiết kế (bộ cuối 92 test case sau audit cộng 7 ca `extend`). 0 ERROR.

## 4. Loại lỗi của AI

Theo nhãn sinh viên chốt. Ba dòng giữa không đổi nhãn nhưng là lỗi thật của AI, ghi để dùng cho AI Critique. Dòng cuối không phải lỗi AI: Kỳ vọng của AI khớp giả định bản đầu, chỉ đổi nhãn vì sinh viên sửa giả định sau lần chạy chính thức.

| Nhóm lỗi | Số test case | Ví dụ (mã) |
|---|---|---|
| Không áp thay đổi của bước duyệt và thiếu nhánh kiểm `status` như ca cùng kiểu (INCOMPLETE) | 1 | FR18-S-21 |
| Dữ liệu tiền điều kiện chép từ body mẫu của đặc tả (sản phẩm `id` 1, "Sản phẩm A", giá 100000, tổng 200000) thay vì đọc dữ liệu thật (không đổi nhãn, mục 5 ý 1) | 76 | Mọi test case dùng P-01 đến P-05, P-07, P-08, cộng FR18-S-08, FR18-D-35 |
| Thiếu kiểm schema mà S4 đã gán cho lớp (không đổi nhãn, mục 5 ý 5) | 1 | FR18-D-28 |
| Test case Contract trùng request và dữ liệu với test case khác (không đổi nhãn, giữ theo quy ước của S4) | 3 | FR18-C-01 (D-01), FR18-C-04 (T-01), FR18-C-06 (T-18) |
| Kỳ vọng khớp giả định bản đầu (GĐ-03 chỉ `401` cho token hỏng, GĐ-16 cho admin hủy đơn `shipping`); không phải lỗi AI, đổi VALID sang INVALID vì sinh viên sửa GĐ sau lần chạy chính thức (mục 1, `01_design.md` mục 9) | 9 | FR18-T-06, FR18-S-03 đến FR18-S-05, FR18-S-13 đến FR18-S-15, FR18-C-02, FR18-C-07 |

## 5. Ghi chú cho bước `postman`

Sinh viên chốt cùng lúc với nhãn. Không đổi nhãn của test case nào, nhưng bước `postman` phải làm:

1. Đổi dữ liệu sản phẩm của P-01 (và mọi chuỗi gọi P-01: P-02 đến P-05, P-07, P-08, FR18-S-08, FR18-D-35): Trước khi thêm giỏ, gọi `GET /api/products` (`api_specification.md` mục 3.1), lấy `id`, `name`, `price` của một sản phẩm có thật; thêm giỏ với các giá trị đó, `quantity` 2; checkout với `total_amount` = `price` × 2. Lý do: Đặc tả không nói có sản phẩm `id` 1 tên "Sản phẩm A" giá 100000; body mẫu chỉ là ví dụ. SRS FR-08 (R-09) nói backend tự tính tổng tiền, và sinh viên đã chốt ở FR-07 (GĐ-05) rằng giỏ lấy tên và giá theo sản phẩm gốc. Gửi giá trị đoán thì giỏ hoặc checkout có thể từ chối đúng đặc tả, khi đó gần như mọi test case FR-18 dừng ở lỗi tiền điều kiện. Thay đổi này lệch khỏi P-01 của `01_design.md` mục 5 phần 8; Sinh viên đã chốt; `01_design.md` mục 9 có dòng ghi thay đổi này.
2. Đặt FR18-D-34 là request đầu tiên của folder FR-18, ngay sau đăng nhập ở P-00 (đăng nhập không tạo đơn). Lần chạy chính thức theo `WORKFLOW.md` mục 5 (restart backend trước khi chạy). Ở lần chạy thử, D-34 sẽ báo lỗi tiền điều kiện vì đã có đơn; không coi là lỗi của hệ thống.
3. "Báo lỗi tiền điều kiện" viết theo cùng cách với folder FR-07 trong collection chung: Test đầu tiên của request có tên `<mã> precondition ready (else blocked: <lý do>)`, fail thì không chạy assertion của request chính. Nhờ vậy `04_results.md` tách được test case bị chặn với test case fail do hệ thống sai đặc tả.
4. Đặt FR18-S-09, FR18-S-18, FR18-S-19 (SQL injection) cuối folder FR-18, sau nhóm Contract, như quyết định của sinh viên ở FR-01 và FR-07.
5. FR18-D-28: Khi trả `400`, kiểm thêm schema SC-05 (S4 xếp EC-36 vào SC-05).
