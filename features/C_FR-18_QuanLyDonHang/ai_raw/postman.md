# FR-18 Quản lý đơn hàng (admin) postman: Collection Postman v2.1 (bản AI)

- Bước: `postman`
- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Thời gian tạo: 2026-12-08 09:43 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 4.8 (`claude-opus-4-8`)
- Căn cứ: Bộ test case cuối (`ai_raw/s5_testcases.md` nhãn VALID, bản sửa FR18-S-21 ở `02_audit.md`, `03_extend.md`); `01_design.md` (schema SC-01 đến SC-09, tiền điều kiện P-00 đến P-08, cấu trúc response thật ở mục 8); `02_audit.md` mục 5 (ghi chú cho bước postman); ảnh `survey/EP-01.png`, `survey/EP-02.png` (tên trường thật); collection hiện có của dự án (folder FR-01, FR-07 làm khuôn); `references/postman-patterns.md`; `references/lessons.md`
- Bài học đã có lúc sinh (G6): `L-01`, `L-02`, `L-03`, `L-04`, `L-05`
- Đã sửa trước khi giao: Không (lần chạy `check_tc.py collection ... --same` đầu tiên đã 0 ERROR, 0 WARN sau khi đổi builder `status` phát `pm.test` trực tiếp)

## Ghi chú chung

- Một folder `FR-18 Orders admin` thêm vào collection chung `postman/23120061_HW06_EShop.postman_collection.json` (FR-01, FR-07 đã có trong file này). `ai_raw/collection.json` là JSON thuần gồm khung collection cộng folder này, giống hệt folder trong file dự án (`check_tc.py collection --same` xác nhận).
- Mỗi test case một request, tên bắt đầu bằng mã. Request chuẩn bị tên bắt đầu `SETUP`.
- Pre-request cấp collection (đã có sẵn) gắn `X-Student-Id` = `{{studentId}}` và in ra console.
- Mỗi request nhúng helper `H` ở pre-request (giống khuôn FR-07): `H` lo đăng nhập, tạo đơn, đọc lại trạng thái, dựng token giả, schema. Pre-request gọi `H.build(async () => {...})` dựng tiền điều kiện và đặt cờ `pre`. Test script gọi `H.ready('<mã>')` để chặn khi tiền điều kiện hỏng (tên test `<mã> precondition ready (else blocked: <lý do>)`), nên report tách được test bị chặn với test fail do hệ thống sai đặc tả.
- Chưa chạy collection vào hệ thống (đúng quy định bước postman: Không chạy trước khi giao).

## 1. Ánh xạ test case và request

| Mã test case | Tên request | pm.test trong script | Ghi chú |
|---|---|---|---|
| SETUP | SETUP Pick product X from product list | 2 | Chuẩn bị: Lấy sản phẩm thật qua GET /api/products (L-04). Chạy đầu folder |
| FR18-D-34 | Get orders list when system has no order yet | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-01 | Get orders list as admin without query | 4 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-02 | Get orders list with Bearer and no token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-03 | Get orders list with admin token missing Bearer prefix | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-04 | Update status of a nonexistent order id | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-05 | Update status with id is 0 | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-06 | Update status with negative id | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-08 | Update status with id is an alphabetic string | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-09 | Update status with id beyond integer range | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-07 | Update status with decimal id whose integer part is a real id | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-10 | Update status when path is missing the id | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-11 | Update status of order just below the max id (UB-1) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-12 | Update status of order with the max id (UB) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-13 | Update status of order just above the max id (UB+1) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-14 | Update status when body is missing status | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-15 | Update status when status is an empty string | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-16 | Update status when status is only whitespace | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-17 | Update status when status is null | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-18 | Update status when status is a number | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-19 | Update status when status is a boolean | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-20 | Update status when status is an array of a valid value | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-21 | Update status when status is an object | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-22 | Update status when status is outside the list | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-23 | Update status when status spelled cancelled with two l | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-24 | Update status when status in wrong case | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-25 | Update status when status with leading and trailing spaces | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-26 | Update status when status is 10000 characters long | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-27 | Update status with a body that is not valid JSON | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-28 | Update status with Content-Type text/plain | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-29 | Update status with no body | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-30 | Get orders list with an undefined query | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-31 | Get orders list holding orders of two different users | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-32 | Admin confirms an order of another newly registered user | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-33 | Get orders list holding orders in terminal states | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-D-35 | Get orders list with a Vietnamese address with diacritics | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-01 | Admin confirms a pending order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-02 | Admin cancels a pending order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-03 | Admin ships a confirmed order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-04 | Admin cancels a confirmed order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-05 | Admin completes a shipping order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-06 | Admin cancels a shipping order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-07 | Move pending order to pending (keep the same state) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-08 | Move pending order to shipping (skip a step) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-09 | Move pending order to delivered (skip a step) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-10 | Move confirmed order to pending (step backward) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-11 | Move confirmed order to confirmed (keep the same state) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-12 | Move confirmed order to delivered (skip a step) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-13 | Move shipping order to pending (step backward) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-14 | Move shipping order to confirmed (step backward) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-15 | Move shipping order to shipping (keep the same state) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-16 | Move delivered order to pending (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-17 | Move delivered order to confirmed (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-18 | Move delivered order to shipping (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-19 | Move delivered order to delivered (keep the same state) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-20 | Move delivered order to canceled (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-21 | Move canceled order to pending (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-22 | Move canceled order to confirmed (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-23 | Move canceled order to shipping (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-24 | Move canceled order to delivered (order already final) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-T-25 | Move canceled order to canceled (keep the same state) | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-01 | List orders does not expose the user's raw password | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-02 | Get orders list without a token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-03 | Get orders list with a non-JWT token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-04 | Get orders list with a user token tampered to role admin | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-05 | Get orders list with an alg none token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-06 | Get orders list with a plain user token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-07 | Get orders list as user via path with trailing slash | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-08 | Admin views an order whose address contains HTML tags | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-10 | List orders does not leak password or password hash | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-11 | List orders does not leak a user token | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-12 | Update status without a token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-13 | Update status with a non-JWT token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-14 | Update status with a user token tampered to role admin | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-15 | Update status with an alg none token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-16 | Owner uses user token on admin API to cancel a shipping order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-17 | Call the status path with PATCH and a user token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-20 | Update status with extra total_amount to change the total | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-21 | Update status with extra user_id to move the order to another user | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-22 | Update status with extra shipping_address to change the address | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-23 | Update status with extra id of another order in the body | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-01 | Check schema of the orders list | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-02 | Check 401 error schema of the orders list with Basic auth | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-03 | Check 403 error schema with a freshly registered user token | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-04 | Check schema of a successful status update | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-05 | Check 400 error schema when the body uses a wrong field name | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-06 | Check error schema of an invalid transition | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-07 | Check 401 error schema of status update with Basic auth | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-08 | Check 403 error schema when another user updates the order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-C-09 | Check 404 error schema when updating a nonexistent order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-01 | Update status with real extra fields created_at and user_name | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-02 | Update status with a duplicated status key | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-03 | Check Content-Type of the list is JSON on an order with HTML address | 3 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-04 | Get orders list with a token signed by a weak secret | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-05 | Admin confirms an order the user already cancelled | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-06 | Owner reads the order and sees the status admin just set | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-E-07 | Walk the full lifecycle then try to cancel a delivered order | 5 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-09 | Get orders list with SQL injection in the query | 2 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-18 | Update status with SQL injection in the id targeting another order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |
| FR18-S-19 | Update status with SQL injection in status targeting another order | 1 | 1 request. Thêm pm.test trong helper H (ready, side effect) |

## 2. Environment và biến collection

- Environment `postman/local.postman_environment.json` không đổi: Đã có `baseUrl` = `http://localhost:3000`, `userEmail`/`userPassword` (`test@eshop.com` / `Test1234!`), `adminEmail`/`adminPassword` (`admin@eshop.com` / `Admin123!`). Chỉ tài khoản mẫu local của SRS.
- Thêm vào biến cấp collection (giá trị rỗng, script đặt lúc chạy): `ts`, `idX`, `nameX`, `priceX`, `prodReady`, `userToken`, `adminToken`, `orderId`, `orderA`, `orderB`, `orderNext`, `orderOfB`, `orderDelivered`, `orderCanceled`, `userBId`, `userBToken`, `forgedToken`, `noneToken`, `weakKeyToken`, `longStatus`, `addr0`, `total0`, `createdBefore`, `userNameBefore`, `userIdBefore`, `pre`. Biến của FR-01, FR-07 giữ nguyên.

## 3. Lệnh chạy đề xuất

Chạy thử (ghi ra `_try/`, bị `.gitignore` chặn; AI hoặc sinh viên chạy sau khi backend chạy ở localhost):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "FR-18 Orders admin" -r cli,json --reporter-json-export _try/FR-18_try.json
```

Chạy chính thức (sinh viên, sau khi restart backend):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "FR-18 Orders admin" -r cli,htmlextra,json --reporter-htmlextra-export reports/newman/FR-18_run.html --reporter-htmlextra-logs --reporter-json-export reports/newman/FR-18_run.json
```

## 4. Lưu ý về thứ tự và một số request

- Thứ tự trong folder: `SETUP Pick product X`, rồi `FR18-D-34` (danh sách rỗng, phải chạy đầu sau restart; nếu đã có đơn thì bị chặn, không tính fail), rồi Domain, Transition, Security (trừ SQL), Contract, Extend, cuối cùng ba request SQL injection `FR18-S-09`, `FR18-S-18`, `FR18-S-19` (theo quyết định của sinh viên ở FR-01, FR-07).
- Tiền điều kiện tạo đơn: `H.newOrder` lấy sản phẩm từ `SETUP Pick product X` (GET /api/products), thêm giỏ số lượng 2, checkout với `total_amount` = `price` × 2, rồi đọc EP-01 lấy đơn có `id` lớn nhất và xác nhận `pending` (GĐ-19, GĐ-20, L-04). Không chép sản phẩm từ body mẫu của đặc tả.
- Đọc lại tác dụng phụ: `H.statusOf`/`H.sideField` gọi EP-01 bằng token admin, tìm đơn theo `id`; không thấy thì test fail, không pass rỗng (GĐ-04, L-01). Tên trường (`status`, `total_amount`, `shipping_address`, `user_id`, `created_at`, `user_name`) lấy từ `01_design.md` mục 8 (xác nhận trên `survey/EP-01.png`).
- Token giả: `FR18-S-04`/`S-14` sửa payload `role` thành `admin` giữ chữ ký cũ; `FR18-S-05`/`S-15` dùng `alg` = `none`; `FR18-E-04` ký lại HS256 bằng khóa yếu `secret` (CryptoJS trong sandbox). Mọi token giả mong đợi `401`.
- `FR18-S-21` kiểm `user_id` không đổi (đọc EP-01) và kiểm hành vi (user B đọc `GET /api/orders/:id` trả 403/404; 401 nghĩa là token B hỏng, báo chặn tiền điều kiện).
- `FR18-E-07` chạy trọn vòng đời bằng các lệnh trong test script (confirmed, shipping, delivered, rồi canceled bị từ chối), request chính là GET danh sách.
