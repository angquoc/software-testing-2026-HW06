# FR-07 Giỏ hàng postman: Collection Postman v2.1 (bản AI)

- Bước: `collection`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02); `POST /api/register`, `POST /api/login`, `GET /api/products`, `GET /api/products/:id`, `POST /api/checkout`, `GET /api/admin/users` chỉ dùng để chuẩn bị dữ liệu và kiểm tác dụng phụ
- Thời gian tạo: 2026-12-08 00:25 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: Bộ test case cuối theo `check_tc.py coverage --final --list` (49 test case VALID và 11 bản sửa ở `02_audit.md`, 9 test case ở `03_extend.md`); `01_design.md` (SC-01 đến SC-06, Ký hiệu của S1, tiền điều kiện ở S2 phần 8, thứ tự chạy ở S3 phần 3); `02_audit.md` mục 5 "Ghi chú cho bước `postman`"; `03_extend.md` mục 3; `survey/EP-01.png`, `survey/EP-02.png`; `references/postman-patterns.md`; `WORKFLOW.md` mục 5 và 6; folder `FR-01 Register` của collection dự án (cách viết helper)
- Bài học đã có lúc sinh (G6): L-01, L-02, L-03
- Đã sửa trước khi giao:
  - Đọc lại thấy test SC-01 ở FR07-D-01 viết sai cách gọi assertion schema trên mảng giỏ đọc bằng `pm.sendRequest`. Đã đổi sang Ajv (`require('ajv')`, draft-07), như FR-01.
  - `check_tc.py collection ... --same ...`: 0 ERROR, 0 WARN.

## Giả định

Không có giả định mới. Hai chỗ đặc tả không nói, xử lý trong script như mục 3:

- Cấu trúc response của `GET /api/products` và `GET /api/products/:id`: Script nhận mảng ở gốc hoặc mảng đầu tiên trong object (danh sách), object ở gốc hoặc object con có `id` khớp (chi tiết). Không đọc được thì test `SETUP` fail.
- `id` trong response của `POST /api/register` dùng làm `uidA` (S-06, S-07). Trường này có ở SC-01 của FR-01. Không có thì cờ tiền điều kiện của S-06, S-07 báo lỗi.

## Câu hỏi cho sinh viên

Không có. Hai câu ở mục "Hỏi trước khi viết" của bước này đã có câu trả lời từ trước:

- Folder mới vào file chung: `WORKFLOW.md` mục 5 ("Mỗi API một folder" trong `postman/23120061_HW06_EShop.postman_collection.json`).
- Data-driven hay request riêng: Request riêng cho mọi test case, như FR-01.

## Nội dung

### 1. File

| File | Nội dung |
|---|---|
| `postman/23120061_HW06_EShop.postman_collection.json` | Collection của dự án. Thêm folder `FR-07 Cart` sau folder `FR-01 Register` và 20 biến collection mới. Folder `FR-01 Register` và các biến cũ không đổi (diff chỉ có dòng thêm) |
| `postman/local.postman_environment.json` | Không đổi |
| `ai_raw/collection.json` | Bản AI: Khung collection (biến, pre-request cấp collection) cộng folder `FR-07 Cart`. Folder này giống hệt folder trong collection dự án |

Biến collection mới (đặt bằng `pm.collectionVariables`, không ghi vào environment): `idX`, `nameX`, `priceX`, `idY`, `nameY`, `priceY`, `priceX2`, `priceXm1`, `priceXp1`, `cartReader`, `pre`, `tok`, `tokA`, `tokB`, `uidA`, `uidB`, `emailA`, `emailB`, `badTok`, `noneTok`. Biến `ts` dùng chung với FR-01; request `SETUP` đầu folder FR-07 đặt lại.

### 2. Bảng ánh xạ

Số test: Số assertion `pm.test` chạy được khi thử trên server giả làm đúng đặc tả (mục 6). Request có nhánh theo mã response (GĐ-18, E-04, E-05, S-07, E-07) chỉ chạy một nhánh, nên số assertion trên hệ thống thật có thể khác. Mỗi request có thêm test "precondition ready" ở đầu.

| Mã test case | Tên request | Số test | Ghi chú |
|---|---|---|---|
| SETUP | SETUP Init run and pick products X and Y | 2 | Pre-request đặt `ts`; chọn 2 sản phẩm đầu có `id` nguyên, `name` chuỗi, `price` ≥ 2 |
| SETUP | SETUP Read X and Y from product detail | 4 | Đọc N, P của X, Y bằng `GET /api/products/:id`; đặt `priceX2`, `priceXm1`, `priceXp1` |
| SETUP | SETUP Confirm cart reader | 3 | Xác nhận cách đọc giỏ (`02_audit.md` mục 5 ý 2); đặt `cartReader` |
| FR07-D-01 | FR07-D-01 Add valid product to empty cart | 7 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-02 | FR07-D-02 Get cart with token missing Bearer prefix | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit: Body không chứa N |
| FR07-D-03 | FR07-D-03 Get cart with empty bearer token | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit. Header `Bearer ` có dấu cách cuối; Postman có thể cắt dấu cách, khi đó gửi `Bearer`, vẫn là token rỗng |
| FR07-D-04 | FR07-D-04 Get cart with non-JWT token | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit |
| FR07-D-05 | FR07-D-05 Get cart with JWT having wrong signature | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit. Pre-request đặt `badTok` (đổi ký tự cuối của token) |
| FR07-D-06 | FR07-D-06 Add to cart with token missing Bearer prefix | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-07 | FR07-D-07 Add to cart with empty bearer token | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-08 | FR07-D-08 Add to cart with non-JWT token | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-09 | FR07-D-09 Add to cart with JWT having wrong signature | 4 | Tiền điều kiện: User mới, giỏ rỗng. Pre-request đặt `badTok` |
| FR07-D-10 | FR07-D-10 Add to cart without id | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-11 | FR07-D-11 Add to cart with null id | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-12 | FR07-D-12 Add to cart with id as numeric string | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-13 | FR07-D-13 Add to cart with non-integer id | 4 | Tiền điều kiện: User mới, giỏ rỗng. Chấp nhận 400 hoặc 404 |
| FR07-D-14 | FR07-D-14 Add nonexistent product to cart | 4 | Tiền điều kiện: User mới, giỏ rỗng. Chấp nhận 400 hoặc 404 |
| FR07-D-15 | FR07-D-15 Add to cart with name different from product name | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-16 | FR07-D-16 Add to cart with empty name | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-17 | FR07-D-17 Add to cart without name | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-18 | FR07-D-18 Add to cart with numeric name | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-19 | FR07-D-19 Add to cart with double the original price | 4 | Tiền điều kiện: User mới, giỏ rỗng. Giá `{{priceX2}}` |
| FR07-D-20 | FR07-D-20 Add to cart with price 0 | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-21 | FR07-D-21 Add to cart with negative price | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-22 | FR07-D-22 Add to cart without price | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-23 | FR07-D-23 Add to cart with price as numeric string | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-24 | FR07-D-24 Add to cart with price 1 below original | 4 | Tiền điều kiện: User mới, giỏ rỗng. Giá `{{priceXm1}}` (P ≥ 2 đã kiểm ở SETUP) |
| FR07-D-25 | FR07-D-25 Add to cart with price 1 above original | 4 | Tiền điều kiện: User mới, giỏ rỗng. Giá `{{priceXp1}}` |
| FR07-D-26 | FR07-D-26 Add to cart with negative quantity | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-27 | FR07-D-27 Add to empty cart with quantity 0 | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-28 | FR07-D-28 Add to cart with non-integer quantity | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-29 | FR07-D-29 Add to cart with quantity as numeric string | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-30 | FR07-D-30 Add to cart without quantity | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-31 | FR07-D-31 Add to cart with null quantity | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-32 | FR07-D-32 Add to cart with empty object body | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-D-33 | FR07-D-33 Add to cart with empty JSON array body | 4 | Tiền điều kiện: User mới, giỏ rỗng. Bản sửa audit (truy vết EC-48); body `[]` |
| FR07-T-01 | FR07-T-01 Get empty cart twice | 6 | Tiền điều kiện: User mới, giỏ rỗng. Đọc giỏ lần 2 bằng `pm.sendRequest`, so bằng lần 1 |
| FR07-T-02 | FR07-T-02 Log in again with empty cart then get cart | 4 | Tiền điều kiện: User mới, giỏ rỗng. Request chính là đăng nhập lại; đọc giỏ bằng token mới |
| FR07-T-03 | FR07-T-03 Get cart with items twice | 8 | Tiền điều kiện: User mới, X (2). Đọc giỏ lần 2 bằng `pm.sendRequest`, so bằng lần 1 |
| FR07-T-04 | FR07-T-04 Add another product to cart with items | 3 | Tiền điều kiện: User mới, X (2) |
| FR07-T-05 | FR07-T-05 Add same product again and quantity accumulates | 4 | Tiền điều kiện: User mới, X (2) |
| FR07-T-06 | FR07-T-06 Checkout cart with items clears cart | 3 | Tiền điều kiện: User mới, X (2). Checkout không 2xx thì test fail với lời nhắn "blocked by FR-08", không chạy kiểm giỏ (`02_audit.md` mục 5 ý 6) |
| FR07-T-07 | FR07-T-07 Log in again with items in cart keeps cart | 4 | Tiền điều kiện: User mới, X (2). Request chính là đăng nhập lại; đọc giỏ bằng token mới |
| FR07-T-08 | FR07-T-08 Checkout empty cart keeps cart empty | 2 | Tiền điều kiện: User mới, giỏ rỗng. Không kiểm status checkout (GĐ-19) |
| FR07-T-09 | FR07-T-09 Add existing product again with quantity 0 | 4 | Tiền điều kiện: User mới, X (2) |
| FR07-E-01 | FR07-E-01 Add paid product again and cart has only the new line | 4 | Tiền điều kiện: User mới, X (2). Pre-request checkout X (2); checkout không 2xx thì cờ `pre` ghi "blocked by FR-08" |
| FR07-E-02 | FR07-E-02 Add existing product to multi-line cart accumulates only that line | 5 | Tiền điều kiện: User mới, X (2), Y (1) |
| FR07-E-03 | FR07-E-03 Valid add after a failed add still accumulates | 5 | Tiền điều kiện: User mới, X (2). Request chính là POST `quantity` -1; POST `quantity` 3 gửi bằng `pm.sendRequest` |
| FR07-S-01 | FR07-S-01 Get cart without token | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit |
| FR07-S-02 | FR07-S-02 Add to cart without token | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-S-03 | FR07-S-03 Add to cart with XSS payload in name | 5 | Tiền điều kiện: User mới, giỏ rỗng. Nhánh theo GĐ-18; cả hai nhánh: giỏ không chứa `<script>` |
| FR07-S-06 | FR07-S-06 Get another user's cart via user_id query | 3 | Tiền điều kiện: A có X (2), B có Y (1). Bản sửa audit: B có Y; query `user_id={{uidA}}` |
| FR07-S-07 | FR07-S-07 Add to another user's cart via user_id field | 4 | Tiền điều kiện: A có X (2), B mới. Body có `user_id`, `userId` = `{{uidA}}` |
| FR07-S-08 | FR07-S-08 Get cart with forged alg none token | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit. Pre-request đặt `noneTok` |
| FR07-S-09 | FR07-S-09 Add to cart with forged alg none token | 4 | Tiền điều kiện: User mới, giỏ rỗng. Pre-request đặt `noneTok` |
| FR07-S-10 | FR07-S-10 Get cart does not leak password | 5 | Tiền điều kiện: User mới, X (2). Duyệt mọi mức JSON tìm khóa chứa `password` |
| FR07-S-11 | FR07-S-11 Add to cart with client price 1 | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-S-12 | FR07-S-12 Add to cart with malformed JSON does not leak internals | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-S-13 | FR07-S-13 Get cart with other user's token does not show owner's items | 3 | Tiền điều kiện: A có X (2), B có Y (1). Bản sửa audit: B có Y |
| FR07-S-14 | FR07-S-14 Other user adding to cart does not change owner's cart | 3 | Tiền điều kiện: A có X (2), B mới |
| FR07-E-04 | FR07-E-04 Add to cart with JSON body but text/plain content type | 4 | Tiền điều kiện: User mới, X (2). `Content-Type: text/plain`; nhánh 400 hoặc 2xx |
| FR07-E-05 | FR07-E-05 Accumulate quantity beyond 2^53 - 1 | 4 | Tiền điều kiện: User mới, giỏ rỗng. Pre-request thêm X (9007199254740991); so `quantity` trên body thô |
| FR07-E-07 | FR07-E-07 Add to cart with total, discount and role fields | 7 | Tiền điều kiện: User mới, Y (1). Sau khi kiểm giỏ: Đăng nhập lại, gọi `GET /api/admin/users` |
| FR07-E-08 | FR07-E-08 Call PUT on /api/cart | 4 | Tiền điều kiện: User mới, X (2) |
| FR07-E-09 | FR07-E-09 Call DELETE on /api/cart | 4 | Tiền điều kiện: User mới, X (2) |
| FR07-C-01 | FR07-C-01 Check schema of cart with two lines | 4 | Tiền điều kiện: User mới, X (2), Y (1). Bản sửa audit: Đúng 2 dòng X (2), Y (1) |
| FR07-C-02 | FR07-C-02 Check error schema when getting cart with Basic scheme | 4 | Tiền điều kiện: User mới, X (2). Bản sửa audit |
| FR07-C-03 | FR07-C-03 Check schema when adding quantity 1 | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-C-04 | FR07-C-04 Check error schema when adding product id 0 | 4 | Tiền điều kiện: User mới, giỏ rỗng |
| FR07-S-04 | FR07-S-04 Add to cart with SQL injection in id | 4 | Tiền điều kiện: User mới, giỏ rỗng. SQL injection, cuối folder |
| FR07-S-05 | FR07-S-05 Add to cart with SQL injection in name | 6 | Tiền điều kiện: User mới, giỏ rỗng. SQL injection, cuối folder |
| FR07-E-06 | FR07-E-06 Get cart with SQL injection in user_id query | 5 | Tiền điều kiện: A có X (2), B có Y (1). SQL injection, cuối folder |

Thứ tự trong folder: 3 request `SETUP`, D-01 đến D-33, T-01 đến T-09, E-01 đến E-03 (chuyển trạng thái), S-01 đến S-14 trừ S-04 và S-05, E-04, E-05, E-07, E-08, E-09 (bảo mật), C-01 đến C-04, rồi S-04, S-05, E-06 ở cuối (SQL injection, `01_design.md` mục 5 phần 3, `03_extend.md` mục 3). 69 test case, mỗi test case đúng một request; không có test case nào không chuyển được.

### 3. Quyết định khi viết script

- Mỗi test case một user mới, tạo ở pre-request bằng `pm.sendRequest`: Đăng ký `c07_<a|b>_<ts>_<số ngẫu nhiên>@test.com`, mật khẩu `Password123!`, đăng nhập lấy `token`, thêm hàng theo tiền điều kiện, rồi đọc giỏ phải đúng như vừa thêm. Bước nào hỏng thì cờ `pre` = `failed: <lý do>`; test đầu tiên của request kiểm cờ, và các test còn lại không chạy (test case bị chặn, không phải giỏ sai). Mọi request phụ có body JSON gửi `Content-Type: application/json` (L-02, `02_audit.md` mục 5 ý 1).
- Sản phẩm X, Y: Hai sản phẩm đầu của `GET /api/products` có `id` nguyên, `name` chuỗi (không có dấu `"` hay `\`, để body JSON viết tay không hỏng), `price` số ≥ 2. N, P đọc lại bằng `GET /api/products/:id` (Ký hiệu của S1).
- Cách đọc giỏ: Body của `GET /api/cart` là mảng ở gốc (GĐ-25), tìm dòng theo `id` (GĐ-13). Request `SETUP Confirm cart reader` xác nhận cách đọc trên giỏ có X (2) và đặt `cartReader` = `ok`. Pre-request của mọi test case kiểm `cartReader` trước khi chạy; chưa xác nhận thì test case bị chặn (L-01, `02_audit.md` mục 5 ý 2).
- "Giỏ vẫn rỗng": 200, body là mảng độ dài 0 (`02_audit.md` mục 5 ý 3). "Giỏ không đổi", "chỉ có X (2)": Mảng đúng số dòng, mỗi dòng đúng `quantity`.
- "Bị từ chối" của GET (D-02 đến D-05, S-01, S-08, C-02): 401 hoặc 403, body đúng schema lỗi chung (JSON không phải mảng), body không chứa chuỗi N (`02_audit.md` mục 5 ý 4).
- Kiểm phủ định đi cùng một khẳng định trên cùng lần đọc (L-03): S-06, S-13, E-06 khẳng định thấy Y của B trước khi khẳng định không có X; S-07, S-14 khẳng định giỏ của A vẫn có X (2); E-07 khẳng định thấy Y.
- Schema: SC-01, schema lỗi chung (SC-02, SC-04, SC-05, SC-06) và SC-03 dán nguyên văn từ `01_design.md` mục 6. Response chính kiểm bằng `pm.response.to.have.jsonSchema`; giỏ đọc bằng `pm.sendRequest` kiểm bằng Ajv.
- Không lộ lỗi nội bộ (GĐ-23): Status dưới 500, body không khớp `/SQLITE|node_modules|\.js:\d+|\bat\s+\S+\s+\(|\bat\s+\S+:\d+:\d+/i` (dòng stack trace kiểu Node). Ca SQL injection kiểm thêm `/SQLITE|\bSELECT\b|syntax error/i`.
- Token sai chữ ký: Đổi ký tự cuối của token (`A` thành `B`, khác thì thành `A`). Token `alg: none`: `eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0` + `.` + phần payload của token A + `.`.
- E-05: Pre-request gửi `quantity` 9007199254740991 bằng chuỗi JSON viết tay, rồi kiểm body thô của giỏ có đúng số này. Request chính gửi `quantity` 2. Kết quả so bằng regex trên `pm.response.text()` của giỏ, không qua `JSON.parse` (`03_extend.md` mục 3).
- E-07: Trước khi gửi, kiểm `idX`, `priceX`, `idY`, `priceY` không chứa `13579`, `24680`.
- Lỗi ngoài dự kiến trong phần kiểm tác dụng phụ được bắt và ghi thành test fail `<mã> side effect script error`, không làm dừng lượt chạy.
- Helper `H` chép vào từng script (pre-request và test) như FR-01, vì script của request không gọi được hàm khai báo ở script khác.

### 4. Environment

Không đổi. Dùng `baseUrl` = `http://localhost:3000` của `postman/local.postman_environment.json`. FR-07 không dùng tài khoản mẫu của SRS: Mọi user đều tạo mới mỗi lượt (`01_design.md` mục 4, phần 8).

### 5. Lệnh chạy đề xuất

Chạy thử (ghi ra `_try/`, đã có trong `.gitignore`):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json \
  --folder "FR-07 Cart" -r cli,json --reporter-json-export _try/FR-07_try.json
python -I .claude/skills/api-test-generator/scripts/summarize_newman.py _try/FR-07_try.json
```

Chạy chính thức (sinh viên chạy sau khi restart backend; tên report theo `WORKFLOW.md` mục 5):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json \
  --folder "FR-07 Cart" \
  -r cli,htmlextra,json \
  --reporter-htmlextra-export reports/newman/FR-07_run.html \
  --reporter-htmlextra-logs \
  --reporter-json-export reports/newman/FR-07_run.json
```

### 6. Đã kiểm trước khi giao

- `check_tc.py collection postman/23120061_HW06_EShop.postman_collection.json postman/local.postman_environment.json features/B_FR-07_GioHang --same features/B_FR-07_GioHang/ai_raw/collection.json`: 143 request (cả FR-01 và FR-07), folder `FR-07 Cart` giống bản AI, mọi test case cuối của FR-07 có request, 0 ERROR, 0 WARN.
- `node --check` trên 143 script (pre-request và test) của folder `FR-07 Cart`: Không lỗi cú pháp.
- Chưa chạy vào hệ thống đang test (`localhost:3000`). Chỉ chạy Newman 6.2.3 vào hai server giả trong thư mục tạm của phiên (nằm ngoài repo), để kiểm cơ chế script (chuỗi `await` nhiều `pm.sendRequest` ở pre-request, cờ tiền điều kiện, Ajv, so trên body thô):
  - Server giả làm đúng đặc tả (`127.0.0.1:3999`): 396 request, 297 assertion, 69/69 test case pass.
  - Server giả cố ý sai đặc tả (`127.0.0.1:3998`: lưu `name`, `price` client gửi, nhận token `alg: none`, đọc giỏ theo query `user_id`, ghi giỏ theo trường `user_id`, trả 500 kèm stack trace khi JSON hỏng, không chặn tổng vượt 2^53 - 1, lưu `total_amount` và `discount`, nhận `role` từ body, cài `DELETE /api/cart`): 20/69 test case fail, đúng các chỗ cố ý làm sai. Các test case còn pass là chỗ chế độ lỗi không đụng tới.
  - Kết quả này chỉ cho biết script chạy và assertion bắt được lỗi; không nói gì về hệ thống thật.
