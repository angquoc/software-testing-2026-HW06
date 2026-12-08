# FR-18 Quản lý đơn hàng (admin): Kết quả chạy

## 1. Lần chạy chính thức

- Lệnh (sinh viên chạy, theo `WORKFLOW.md` mục 5): `npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "FR-18 Orders admin" -r cli,htmlextra,json --reporter-htmlextra-export reports/newman/FR-18_run.html --reporter-htmlextra-logs --reporter-json-export reports/newman/FR-18_run.json`
- Giờ: 2026-12-08 10:39:27 đến 10:39:42 (UTC+7, lấy từ `run.timings` của report JSON)
- Hệ thống: EShop backend commit `85af3ba`, `http://localhost:3000`. Restart ngay trước khi chạy: FR18-D-34 (chạy đầu folder) qua, tức lúc bắt đầu hệ thống chưa có đơn hàng.
- Collection: `postman/23120061_HW06_EShop.postman_collection.json` commit `d284f03` (bản sau chạy thử, mục 11 của `01_design.md`), environment `postman/local.postman_environment.json`
- Report: `reports/newman/FR-18_run.html`, `reports/newman/FR-18_run.zip` (chứa nguyên `FR-18_run.json`; file JSON 170,2 MiB vượt giới hạn 100 MiB mỗi file của GitHub nên commit bản nén, SHA-256 của file gốc `ecb49e7a2eca6b3eb7f5cb3dd9b36f543e37b3ac1612221a002ab6e4551d8500`). Mọi request (561) gửi tới `localhost` và có header `X-Student-Id: 23120061` (kiểm trên report JSON: 561/561).
- Tóm tắt (đọc lại thì giải nén `FR-18_run.zip` trước): `python -I .claude/skills/api-test-generator/scripts/summarize_newman.py reports/newman/FR-18_run.json --md`

## 2. Kết quả từng test case

Output của script, dán nguyên văn. Cột "Status nhận" là mã của response cuối cùng mà report ghi cho request, có thể là request phụ khi kiểm tác dụng phụ. Mã của request chính xem ở assertion status trong mục 3.

Hostname: localhost
Tổng (run.stats): iterations 1 (fail 0), requests 561 (fail 0), assertions 406 (fail 27)
Test case (theo mã): 99; pass 79; fail 20

| Mã | Request | Status nhận | Test pass / tổng | Kết quả | Assertion fail |
|---|---|---|---|---|---|
| SETUP | SETUP Pick product X from product list | 200 | 2/2 | PASS |  |
| FR18-D-34 | FR18-D-34 Get orders list when system has no order yet | 200 | 4/4 | PASS |  |
| FR18-D-01 | FR18-D-01 Get orders list as admin without query | 200 | 6/6 | PASS |  |
| FR18-D-02 | FR18-D-02 Get orders list with Bearer and no token | 401 | 3/3 | PASS |  |
| FR18-D-03 | FR18-D-03 Get orders list with admin token missing Bearer prefix | 401 | 3/3 | PASS |  |
| FR18-D-04 | FR18-D-04 Update status of a nonexistent order id | 404 | 3/3 | PASS |  |
| FR18-D-05 | FR18-D-05 Update status with id is 0 | 404 | 3/3 | PASS |  |
| FR18-D-06 | FR18-D-06 Update status with negative id | 404 | 3/3 | PASS |  |
| FR18-D-08 | FR18-D-08 Update status with id is an alphabetic string | 404 | 3/3 | PASS |  |
| FR18-D-09 | FR18-D-09 Update status with id beyond integer range | 404 | 3/3 | PASS |  |
| FR18-D-07 | FR18-D-07 Update status with decimal id whose integer part is a real id | 200 | 4/4 | PASS |  |
| FR18-D-10 | FR18-D-10 Update status when path is missing the id | 404 | 3/3 | PASS |  |
| FR18-D-11 | FR18-D-11 Update status of order just below the max id (UB-1) | 200 | 4/4 | PASS |  |
| FR18-D-12 | FR18-D-12 Update status of order with the max id (UB) | 200 | 4/4 | PASS |  |
| FR18-D-13 | FR18-D-13 Update status of order just above the max id (UB+1) | 200 | 5/5 | PASS |  |
| FR18-D-14 | FR18-D-14 Update status when body is missing status | 200 | 4/4 | PASS |  |
| FR18-D-15 | FR18-D-15 Update status when status is an empty string | 200 | 4/4 | PASS |  |
| FR18-D-16 | FR18-D-16 Update status when status is only whitespace | 200 | 4/4 | PASS |  |
| FR18-D-17 | FR18-D-17 Update status when status is null | 200 | 4/4 | PASS |  |
| FR18-D-18 | FR18-D-18 Update status when status is a number | 200 | 4/4 | PASS |  |
| FR18-D-19 | FR18-D-19 Update status when status is a boolean | 200 | 4/4 | PASS |  |
| FR18-D-20 | FR18-D-20 Update status when status is an array of a valid value | 200 | 4/4 | PASS |  |
| FR18-D-21 | FR18-D-21 Update status when status is an object | 200 | 4/4 | PASS |  |
| FR18-D-22 | FR18-D-22 Update status when status is outside the list | 200 | 4/4 | PASS |  |
| FR18-D-23 | FR18-D-23 Update status when status spelled cancelled with two l | 200 | 4/4 | PASS |  |
| FR18-D-24 | FR18-D-24 Update status when status in wrong case | 200 | 4/4 | PASS |  |
| FR18-D-25 | FR18-D-25 Update status when status with leading and trailing spaces | 200 | 4/4 | PASS |  |
| FR18-D-26 | FR18-D-26 Update status when status is 10000 characters long | 200 | 5/5 | PASS |  |
| FR18-D-27 | FR18-D-27 Update status with a body that is not valid JSON | 200 | 4/5 | FAIL | FR18-D-27 schema SC-05: Unexpected token '<' at 1:1 <!DOCTYPE html> ^ |
| FR18-D-28 | FR18-D-28 Update status with Content-Type text/plain | 200 | 2/3 | FAIL | FR18-D-28 status 400: expected [ 400 ] to include 500 |
| FR18-D-29 | FR18-D-29 Update status with no body | 200 | 2/4 | FAIL | FR18-D-29 status 400: expected [ 400 ] to include 500; FR18-D-29 schema SC-05: Unexpected token '<' at 1:1 <!DOCTYPE html> ^ |
| FR18-D-30 | FR18-D-30 Get orders list with an undefined query | 200 | 4/4 | PASS |  |
| FR18-D-31 | FR18-D-31 Get orders list holding orders of two different users | 200 | 3/3 | PASS |  |
| FR18-D-32 | FR18-D-32 Admin confirms an order of another newly registered user | 200 | 3/3 | PASS |  |
| FR18-D-33 | FR18-D-33 Get orders list holding orders in terminal states | 200 | 3/3 | PASS |  |
| FR18-D-35 | FR18-D-35 Get orders list with a Vietnamese address with diacritics | 200 | 4/4 | PASS |  |
| FR18-T-01 | FR18-T-01 Admin confirms a pending order | 200 | 3/3 | PASS |  |
| FR18-T-02 | FR18-T-02 Admin cancels a pending order | 200 | 3/3 | PASS |  |
| FR18-T-03 | FR18-T-03 Admin ships a confirmed order | 200 | 3/3 | PASS |  |
| FR18-T-04 | FR18-T-04 Admin cancels a confirmed order | 200 | 3/3 | PASS |  |
| FR18-T-05 | FR18-T-05 Admin completes a shipping order | 200 | 3/3 | PASS |  |
| FR18-T-06 | FR18-T-06 Admin cancels a shipping order | 200 | 1/3 | FAIL | FR18-T-06 status 200: expected [ 200 ] to include 400; FR18-T-06 side effect: order 38 status is canceled: expected 'shipping' to deeply equal 'canceled' |
| FR18-T-07 | FR18-T-07 Move pending order to pending (keep the same state) | 200 | 5/5 | PASS |  |
| FR18-T-08 | FR18-T-08 Move pending order to shipping (skip a step) | 200 | 5/5 | PASS |  |
| FR18-T-09 | FR18-T-09 Move pending order to delivered (skip a step) | 200 | 5/5 | PASS |  |
| FR18-T-10 | FR18-T-10 Move confirmed order to pending (step backward) | 200 | 5/5 | PASS |  |
| FR18-T-11 | FR18-T-11 Move confirmed order to confirmed (keep the same state) | 200 | 5/5 | PASS |  |
| FR18-T-12 | FR18-T-12 Move confirmed order to delivered (skip a step) | 200 | 5/5 | PASS |  |
| FR18-T-13 | FR18-T-13 Move shipping order to pending (step backward) | 200 | 5/5 | PASS |  |
| FR18-T-14 | FR18-T-14 Move shipping order to confirmed (step backward) | 200 | 5/5 | PASS |  |
| FR18-T-15 | FR18-T-15 Move shipping order to shipping (keep the same state) | 200 | 5/5 | PASS |  |
| FR18-T-16 | FR18-T-16 Move delivered order to pending (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-17 | FR18-T-17 Move delivered order to confirmed (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-18 | FR18-T-18 Move delivered order to shipping (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-19 | FR18-T-19 Move delivered order to delivered (keep the same state) | 200 | 5/5 | PASS |  |
| FR18-T-20 | FR18-T-20 Move delivered order to canceled (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-21 | FR18-T-21 Move canceled order to pending (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-22 | FR18-T-22 Move canceled order to confirmed (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-23 | FR18-T-23 Move canceled order to shipping (order already final) | 200 | 5/5 | PASS |  |
| FR18-T-24 | FR18-T-24 Move canceled order to delivered (order already final) | 200 | 3/5 | FAIL | FR18-T-24 status 400 or 409 or 422: expected [ 400, 409, 422 ] to include 200; FR18-T-24 side effect: order 56 status is canceled: expected 'delivered' to deeply equal 'canceled' |
| FR18-T-25 | FR18-T-25 Move canceled order to canceled (keep the same state) | 200 | 5/5 | PASS |  |
| FR18-S-01 | FR18-S-01 List orders does not expose the user's raw password | 200 | 4/4 | PASS |  |
| FR18-S-02 | FR18-S-02 Get orders list without a token | 401 | 3/3 | PASS |  |
| FR18-S-03 | FR18-S-03 Get orders list with a non-JWT token | 403 | 2/3 | FAIL | FR18-S-03 status 401: expected [ 401 ] to include 403 |
| FR18-S-04 | FR18-S-04 Get orders list with a user token tampered to role admin | 403 | 2/3 | FAIL | FR18-S-04 status 401: expected [ 401 ] to include 403 |
| FR18-S-05 | FR18-S-05 Get orders list with an alg none token | 403 | 2/3 | FAIL | FR18-S-05 status 401: expected [ 401 ] to include 403 |
| FR18-S-06 | FR18-S-06 Get orders list with a plain user token | 200 | 1/3 | FAIL | FR18-S-06 status 403: expected [ 403 ] to include 200; FR18-S-06 body is error object (SC-03), not an order list |
| FR18-S-07 | FR18-S-07 Get orders list as user via path with trailing slash | 200 | 1/3 | FAIL | FR18-S-07 status 401 or 403 or 404: expected [ 401, 403, 404 ] to include 200; FR18-S-07 body is not an order list (array of 58) |
| FR18-S-08 | FR18-S-08 Admin views an order whose address contains HTML tags | 200 | 5/5 | PASS |  |
| FR18-S-10 | FR18-S-10 List orders does not leak password or password hash | 200 | 4/4 | PASS |  |
| FR18-S-11 | FR18-S-11 List orders does not leak a user token | 200 | 4/4 | PASS |  |
| FR18-S-12 | FR18-S-12 Update status without a token | 200 | 4/4 | PASS |  |
| FR18-S-13 | FR18-S-13 Update status with a non-JWT token | 200 | 3/4 | FAIL | FR18-S-13 status 401: expected [ 401 ] to include 403 |
| FR18-S-14 | FR18-S-14 Update status with a user token tampered to role admin | 200 | 3/4 | FAIL | FR18-S-14 status 401: expected [ 401 ] to include 403 |
| FR18-S-15 | FR18-S-15 Update status with an alg none token | 200 | 3/4 | FAIL | FR18-S-15 status 401: expected [ 401 ] to include 403 |
| FR18-S-16 | FR18-S-16 Owner uses user token on admin API to cancel a shipping order | 200 | 3/4 | FAIL | FR18-S-16 status 403: expected [ 403 ] to include 400 |
| FR18-S-17 | FR18-S-17 Call the status path with PATCH and a user token | 200 | 4/4 | PASS |  |
| FR18-S-20 | FR18-S-20 Update status with extra total_amount to change the total | 200 | 5/5 | PASS |  |
| FR18-S-21 | FR18-S-21 Update status with extra user_id to move the order to another user | 200 | 5/6 | FAIL | FR18-S-21 user B cannot read the order (403/404): expected [ 403, 404 ] to include 200 |
| FR18-S-22 | FR18-S-22 Update status with extra shipping_address to change the address | 200 | 5/5 | PASS |  |
| FR18-S-23 | FR18-S-23 Update status with extra id of another order in the body | 200 | 5/5 | PASS |  |
| FR18-C-01 | FR18-C-01 Check schema of the orders list | 200 | 4/4 | PASS |  |
| FR18-C-02 | FR18-C-02 Check 401 error schema of the orders list with Basic auth | 403 | 2/3 | FAIL | FR18-C-02 status 401: expected [ 401 ] to include 403 |
| FR18-C-03 | FR18-C-03 Check 403 error schema with a freshly registered user token | 200 | 1/3 | FAIL | FR18-C-03 status 403: expected [ 403 ] to include 200; FR18-C-03 body is error object (SC-03), not an order list |
| FR18-C-04 | FR18-C-04 Check schema of a successful status update | 200 | 4/4 | PASS |  |
| FR18-C-05 | FR18-C-05 Check 400 error schema when the body uses a wrong field name | 200 | 4/4 | PASS |  |
| FR18-C-06 | FR18-C-06 Check error schema of an invalid transition | 200 | 4/4 | PASS |  |
| FR18-C-07 | FR18-C-07 Check 401 error schema of status update with Basic auth | 200 | 3/4 | FAIL | FR18-C-07 status 401: expected [ 401 ] to include 403 |
| FR18-C-08 | FR18-C-08 Check 403 error schema when another user updates the order | 200 | 2/4 | FAIL | FR18-C-08 status 403: expected [ 403 ] to include 200; FR18-C-08 side effect: order 78 status is pending: expected 'confirmed' to deeply equal 'pending' |
| FR18-C-09 | FR18-C-09 Check 404 error schema when updating a nonexistent order | 404 | 3/3 | PASS |  |
| FR18-E-01 | FR18-E-01 Update status with real extra fields created_at and user_name | 200 | 6/6 | PASS |  |
| FR18-E-02 | FR18-E-02 Update status with a duplicated status key | 200 | 4/4 | PASS |  |
| FR18-E-03 | FR18-E-03 Check Content-Type of the list is JSON on an order with HTML address | 200 | 4/4 | PASS |  |
| FR18-E-04 | FR18-E-04 Get orders list with a token signed by a weak secret | 403 | 2/3 | FAIL | FR18-E-04 status 401: expected [ 401 ] to include 403 |
| FR18-E-05 | FR18-E-05 Admin confirms an order the user already cancelled | 200 | 4/4 | PASS |  |
| FR18-E-06 | FR18-E-06 Owner reads the order and sees the status admin just set | 200 | 3/3 | PASS |  |
| FR18-E-07 | FR18-E-07 Walk the full lifecycle then try to cancel a delivered order | 200 | 6/6 | PASS |  |
| FR18-S-09 | FR18-S-09 Get orders list with SQL injection in the query | 200 | 4/4 | PASS |  |
| FR18-S-18 | FR18-S-18 Update status with SQL injection in the id targeting another order | 200 | 5/5 | PASS |  |
| FR18-S-19 | FR18-S-19 Update status with SQL injection in status targeting another order | 200 | 6/6 | PASS |  |

## 3. Test fail

20 test case fail, không có lỗi collection (2 lỗi collection đã sửa ở bước chạy thử, xem `01_design.md` mục 11) và không có lỗi môi trường (D-34 đã qua sau restart). Trong đó 10 test case là ứng viên bug (4 nhóm BUG-A đến BUG-D), 10 test case là test sai theo giả định cũ: Sau lần chạy, SV sửa GĐ-03 (token hỏng nhận cả `403`) và GĐ-16 (`shipping` sang `canceled` không hợp lệ), nên hành vi hệ thống ở các ca này là hợp lệ, không báo bug (chi tiết ở `01_design.md` mục 9).

| Mã | Kết quả mong đợi (căn cứ) | Thực tế | Phân loại | Issue |
|---|---|---|---|---|
| FR18-S-06 | `403`, user thường không được xem đơn của mọi người (SEC-03; R-03 chỉ admin xem toàn bộ đơn) | `200`, trả danh sách đơn | Bug BUG-A | chờ bước `bugs` |
| FR18-S-07 | `401`/`403`/`404`, user không được xem danh sách đơn qua path có dấu `/` cuối (SEC-03) | `200`, trả mảng 58 đơn | Bug BUG-A | chờ bước `bugs` |
| FR18-C-03 | `403`, user mới đăng ký không được gọi API admin (SEC-03; R-20) | `200`, trả danh sách đơn | Bug BUG-A | chờ bước `bugs` |
| FR18-C-08 | `403`, user khác không được đổi trạng thái đơn, đơn giữ `pending` (SEC-03; R-20) | `200`, đơn 78 chuyển thành `confirmed` | Bug BUG-A | chờ bước `bugs` |
| FR18-S-16 | `403`, user không được dùng API admin (SEC-03) | Không `403`, vào được logic admin rồi bị `400` ở nhánh hủy shipping | Bug BUG-A | chờ bước `bugs` |
| FR18-S-21 | `403`/`404`, user B không đọc được đơn của người khác qua `GET /api/orders/:id` (R-25) | `200`, user B đọc được đơn | Bug BUG-B | chờ bước `bugs` |
| FR18-T-24 | `4xx`, đơn ở trạng thái cuối `canceled` không chuyển đi đâu được (R-12) | `200`, đơn 56 chuyển `canceled` sang `delivered` | Bug BUG-C | chờ bước `bugs` |
| FR18-D-27 | Body lỗi parse JSON trả `400` với body JSON lỗi (GĐ-07, GĐ-25) | Body là trang HTML (`<!DOCTYPE html>`), không phải JSON | Bug BUG-D | chờ bước `bugs` |
| FR18-D-28 | `Content-Type` sai trả `400` (GĐ-07) | `500` | Bug BUG-D | chờ bước `bugs` |
| FR18-D-29 | Thiếu body trả `400` với body JSON lỗi (GĐ-07, GĐ-25) | `500` và body là trang HTML | Bug BUG-D | chờ bước `bugs` |
| FR18-S-03 | `401` hoặc `403` (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-S-04 | `401` hoặc `403` (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-S-05 | `401` hoặc `403` (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-S-13 | `401` hoặc `403` ở EP-02 (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-S-14 | `401` hoặc `403` ở EP-02 (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-S-15 | `401` hoặc `403` ở EP-02 (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-C-02 | `401` hoặc `403`, Basic auth ở EP-01 (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-C-07 | `401` hoặc `403`, Basic auth ở EP-02 (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-E-04 | `401` hoặc `403`, token ký bằng khóa yếu (GĐ-03 đã sửa); test cũ chỉ nhận `401` | `403` | Test sai (GĐ-03 đã sửa, nhận cả `403`) | không báo bug |
| FR18-T-06 | `4xx` (GĐ-16 đã sửa: admin cũng không hủy được đơn `shipping`); test cũ nhận `200` theo GĐ-16 bản đầu | `400`, đơn giữ `shipping` | Test sai (GĐ-16 đã sửa) | không báo bug |

Bốn nhóm ứng viên bug (báo ở bước `bugs`):

- BUG-A: Phân quyền chức năng hỏng. Bất kỳ user đã đăng nhập nào cũng gọi được API admin: đọc toàn bộ danh sách đơn (S-06, S-07, C-03) và đổi trạng thái đơn của người khác (C-08 đổi thật đơn 78), token user lọt vào logic admin (S-16). Vi phạm SEC-03, R-20.
- BUG-B: BOLA ở `GET /api/orders/:id`. User B đọc được đơn của user khác (S-21). Vi phạm R-25.
- BUG-C: Không chặn trạng thái cuối. Đơn `canceled` chuyển được sang `delivered` (T-24). Vi phạm R-12.
- BUG-D: Body request hỏng (sai JSON, `Content-Type` sai, thiếu body) làm hệ thống trả `500` và trang HTML thay vì `400` JSON (D-27, D-28, D-29). Vi phạm xử lý lỗi, liên quan SEC-04 (trả nhầm non-JSON).

Hai nhóm không báo bug (test sai theo giả định đã sửa, xem `01_design.md` mục 9):

- GĐ-03 sửa (10 test case trừ T-06, tức 9 ca S-03, S-04, S-05, S-13, S-14, S-15, C-02, C-07, E-04): Token hỏng hoặc sai định dạng bị trả `403` thay vì `401`. Hệ thống vẫn chặn truy cập (token vắng vẫn trả `401` đúng ở S-02, D-02, D-03), nên nới GĐ-03 cho nhận cả `403`. Test cũ chỉ nhận `401` nên fail, không phải lỗi hệ thống.
- GĐ-16 sửa (T-06): Admin hủy đơn `shipping` bị `400`. Theo sơ đồ FR-10 thì `shipping` sang `canceled` không hợp lệ, nên `4xx` là đúng. Test cũ nhận `200` theo giả định bản đầu nên fail.

## 4. Số liệu

| Đã chạy | Pass | Fail | Bug |
|---|---|---|---|
| 99 | 79 | 20 | 4 (BUG-A, BUG-B, BUG-C, BUG-D). 10/20 fail là ứng viên bug; 10/20 là test sai theo giả định đã sửa (GĐ-03, GĐ-16), không báo bug |
