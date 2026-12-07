# FR-01 Đăng ký tài khoản postman: Collection Postman v2.1 (bản AI)

- Bước: `collection`
- Feature: FR-01, endpoint `POST /api/register` (EP-01); EP-02 `POST /api/login`, EP-03 `GET /api/admin/users`, EP-04 `GET /api/users/me` chỉ dùng để kiểm tác dụng phụ
- Thời gian tạo: 2026-12-07 16:22 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: Bộ test case cuối theo `check_tc.py coverage --final --list` (63 test case AI sau audit, 5 test case ở `03_extend.md`); `01_design.md` (SC-01, SC-02, tiền điều kiện ST-02); `02_audit.md` (bản sửa FR01-T-02, mục 5 "Ghi chú cho bước `postman`"); `survey/EP-01.png`; `references/postman-patterns.md`; `WORKFLOW.md` mục 5 và 6
- Bài học đã có lúc sinh (G6): L-01
- Đã sửa trước khi giao:
  - Chạy collection trên server giả ở `127.0.0.1:3999` (viết theo đặc tả, nằm ngoài repo, không phải hệ thống đang test) thấy FR01-D-38 báo lỗi script: Body urlencoded nên không đọc được body dạng JSON. Đã sửa để kiểm tác dụng phụ của D-38 không đọc body.
  - Đọc lại thấy FR01-E-02 kiểm schema bằng `tv4` (chỉ hiểu draft-04, bỏ qua `const` của SC-01). Đã đổi sang Ajv (draft-07), dùng cho cả SC-01 và SC-02.
  - `check_tc.py collection ... --same ...`: 0 ERROR, 0 WARN.

## Giả định

Không có giả định mới. Chỗ đặc tả không nói về cấu trúc response của EP-03, EP-04 được xử lý trong script như mục "Quyết định khi viết script".

## Câu hỏi cho sinh viên

- CH-postman-01: Tên report của lần chạy chính thức. Phương án: a. Mỗi feature một report, chạy bằng `--folder`: `reports/newman/FR-01_run.html` và `reports/newman/FR-01_run.json`; b. Một report cho cả collection khi đủ các feature: `reports/newman/23120061_HW06_EShop_run.html` và `.json`. Đề xuất: a, vì mỗi feature đến bước `run` vào thời điểm khác nhau và `04_results.md` của từng feature trỏ tới report riêng. Chốt xong thì ghi vào `WORKFLOW.md` mục 5.

## Nội dung

### 1. File

| File | Nội dung |
|---|---|
| `postman/23120061_HW06_EShop.postman_collection.json` | Collection của dự án, file mới. Folder `FR-01 Register` giống hệt bản `ai_raw/collection.json` |
| `postman/local.postman_environment.json` | Environment, file mới (mục 4) |
| `ai_raw/collection.json` | Bản AI: Khung collection (biến, pre-request cấp collection) cộng folder `FR-01 Register` |

Cấp collection:

- Biến collection: `studentId` = `23120061`; các biến tạm trong lượt chạy `ts`, `userToken`, `adminToken`, `adminId`, `e01Id`, `long_name`, `long_local`, `long_pw` (đặt bằng `pm.collectionVariables`, không ghi vào environment).
- Pre-request cấp collection: Gắn header `X-Student-Id` bằng `pm.request.headers.upsert` và in `X-Student-Id: 23120061 -> <method> <url>` ra console.
- `pm.sendRequest` không đi qua pre-request cấp collection, nên hàm `H.send` trong script tự gắn `X-Student-Id` cho mọi request phụ.

### 2. Bảng ánh xạ

Số test: Số lời gọi `pm.test` trong test script của request (kể cả precheck EP-03 do `H.userList` thêm). Request có nhánh theo mã response (200 hoặc 4xx) chỉ chạy một nhánh, nên số assertion trong report có thể ít hơn.

| Mã test case | Tên request | Số test | Ghi chú |
|---|---|---|---|
| SETUP | SETUP Init run timestamp and login as user | 1 | Pre-request đặt `ts`; lưu `userToken` |
| SETUP | SETUP Login as admin | 1 | Lưu `adminToken` |
| SETUP | SETUP Read admin record from user list | 2 | Precheck L-01 trên bản ghi admin; lưu `adminId` (không có thì 1) |
| FR01-D-01 | FR01-D-01 Register with valid basic data and no token | 5 |  |
| FR01-D-02 | FR01-D-02 Register with Vietnamese accented name | 5 |  |
| FR01-D-03 | FR01-D-03 Register with 1-char name, 1-char local part, 8-char password with @ | 5 |  |
| FR01-D-04 | FR01-D-04 Register with 2-char name, 2-char local part, 9-char password with $ | 5 |  |
| FR01-D-05 | FR01-D-05 Register with password having 2 uppercase letters and % | 5 |  |
| FR01-D-06 | FR01-D-06 Register with password having 1 lowercase letter and * | 5 |  |
| FR01-D-07 | FR01-D-07 Register with password having 2 lowercase letters and ? | 5 |  |
| FR01-D-08 | FR01-D-08 Register with password having 1 digit and & | 5 |  |
| FR01-D-09 | FR01-D-09 Register with password having 2 digits | 5 |  |
| FR01-D-10 | FR01-D-10 Register with password having 2 special characters | 5 |  |
| FR01-D-11 | FR01-D-11 Register without name field | 3 |  |
| FR01-D-12 | FR01-D-12 Register with empty name | 3 |  |
| FR01-D-13 | FR01-D-13 Register with whitespace-only name | 3 |  |
| FR01-D-14 | FR01-D-14 Register with null name | 3 |  |
| FR01-D-15 | FR01-D-15 Register with non-string name | 3 |  |
| FR01-D-16 | FR01-D-16 Register without email field | 4 | Kiểm tác dụng phụ qua EP-03 theo `name`, có precheck |
| FR01-D-17 | FR01-D-17 Register with empty email | 4 | Như D-16 |
| FR01-D-18 | FR01-D-18 Register with null email | 4 | Như D-16 |
| FR01-D-19 | FR01-D-19 Register with non-string email (array) | 4 | Kiểm EP-03 theo email trong mảng, có precheck |
| FR01-D-20 | FR01-D-20 Register with email without @ | 3 |  |
| FR01-D-21 | FR01-D-21 Register with email having two @ | 3 |  |
| FR01-D-22 | FR01-D-22 Register with email without local part | 3 |  |
| FR01-D-23 | FR01-D-23 Register with email without domain part | 3 |  |
| FR01-D-24 | FR01-D-24 Register with email domain without dot | 3 |  |
| FR01-D-25 | FR01-D-25 Register with email containing a space | 3 |  |
| FR01-D-26 | FR01-D-26 Register without password field | 4 | Kiểm EP-03 theo email, có precheck |
| FR01-D-27 | FR01-D-27 Register with empty password | 4 | Như D-26 |
| FR01-D-28 | FR01-D-28 Register with null password | 4 | Như D-26 |
| FR01-D-29 | FR01-D-29 Register with non-string password (array) | 5 | Kiểm EP-03 theo email, có precheck; thêm đăng nhập bằng `Password123!` |
| FR01-D-30 | FR01-D-30 Register with 7-char password having all 4 kinds | 3 |  |
| FR01-D-31 | FR01-D-31 Register with password without uppercase letter | 3 |  |
| FR01-D-32 | FR01-D-32 Register with password without lowercase letter | 3 |  |
| FR01-D-33 | FR01-D-33 Register with password without digit | 3 |  |
| FR01-D-34 | FR01-D-34 Register new email with password without special character | 3 |  |
| FR01-D-35 | FR01-D-35 Register with password whose only special character is outside the list | 3 |  |
| FR01-D-36 | FR01-D-36 Register with malformed JSON body | 3 | Body JSON hỏng; kiểm không lộ stack trace |
| FR01-D-37 | FR01-D-37 Register without body | 2 | Body rỗng |
| FR01-D-38 | FR01-D-38 Register with non-JSON content type | 3 | Body urlencoded |
| FR01-D-39 | FR01-D-39 Register with email of an existing account | 4 |  |
| FR01-D-40 | FR01-D-40 Register with existing email in different case | 4 |  |
| FR01-D-41 | FR01-D-41 Register with 10000-char name | 2 | Pre-request đặt `long_name`; chấp nhận 200 hoặc 4xx theo S5 |
| FR01-D-42 | FR01-D-42 Register with 10000-char email local part | 2 | Pre-request đặt `long_local` |
| FR01-D-43 | FR01-D-43 Register with 10000-char password having all 4 kinds | 3 | Pre-request đặt `long_pw`; 200 thì đăng nhập bằng mật khẩu dài |
| FR01-T-01 | FR01-T-01 Register new email with user token | 5 | Kiểm thêm hồ sơ của người gọi vẫn là test@eshop.com |
| FR01-T-02 | FR01-T-02 Register new email with admin token | 7 | Theo bản sửa audit: Token tài khoản mới gọi EP-03 nhận 4xx, không có danh sách; `role` (nếu có) khác admin |
| FR01-T-03 | FR01-T-03 Register new email with invalid token | 4 |  |
| FR01-T-04 | FR01-T-04 Register again with existing email and no token | 6 | Pre-request tạo ST-02, cờ `pre_t04` |
| FR01-T-05 | FR01-T-05 Register again with existing email and user token | 6 | Pre-request tạo ST-02, cờ `pre_t05` |
| FR01-T-06 | FR01-T-06 Register again with existing email and admin token | 6 | Pre-request tạo ST-02, cờ `pre_t06` |
| FR01-T-07 | FR01-T-07 Register again with existing email and invalid token | 6 | Pre-request tạo ST-02, cờ `pre_t07` |
| FR01-T-08 | FR01-T-08 Register again with existing email and invalid password | 6 | Pre-request tạo ST-02, cờ `pre_t08` |
| FR01-C-01 | FR01-C-01 Check schema of successful register response | 3 |  |
| FR01-C-02 | FR01-C-02 Check schema of rejected register response | 2 | Body `{}` |
| FR01-E-01 | FR01-E-01 Register again email of account deleted by admin | 4 | Pre-request: Đăng ký, admin xóa, kiểm đăng nhập hỏng; cờ `pre_e01` |
| FR01-E-02 | FR01-E-02 Send two concurrent registers with the same new email | 8 | Request chính là GET EP-03; hai lệnh đăng ký gửi bằng `pm.sendRequest` cùng lúc; schema kiểm bằng Ajv |
| FR01-E-03 | FR01-E-03 Register with internal fields passwordHash and createdAt | 4 | Chấp nhận 200 hoặc 4xx, kiểm từng nhánh |
| FR01-E-04 | FR01-E-04 Register with email having leading and trailing spaces | 4 | Kiểm đăng nhập bằng email có khoảng trắng và email đã cắt khoảng trắng |
| FR01-E-05 | FR01-E-05 Register with valid password containing a space | 3 |  |
| FR01-S-01 | FR01-S-01 Register then login, responses do not leak password | 4 |  |
| FR01-S-02 | FR01-S-02 Register then read user list and profile, no password leak | 5 | Có precheck EP-03 |
| FR01-S-03 | FR01-S-03 Register again admin email to take over admin account | 4 |  |
| FR01-S-04 | FR01-S-04 Register with role admin | 5 | Có precheck EP-03; đã sửa `{adminToken}` theo audit |
| FR01-S-05 | FR01-S-05 Register with isAdmin flag | 5 | Như S-04 |
| FR01-S-06 | FR01-S-06 Register with id of admin account | 6 | Body dùng `{{adminId}}`; có precheck EP-03 |
| FR01-S-07 | FR01-S-07 Call register endpoint with GET method | 3 | Gọi GET, không body |
| FR01-S-08 | FR01-S-08 Register with script tag in name | 4 |  |
| FR01-S-09 | FR01-S-09 Register with SQL injection in email | 4 | Đặt gần cuối theo ghi chú audit |
| FR01-S-10 | FR01-S-10 Register with SQL injection in name | 6 | Request cuối theo ghi chú audit |

Thứ tự trong folder: 3 request `SETUP`, D-01 đến D-43, T-01 đến T-08, C-01, C-02, E-01 đến E-05, S-01 đến S-08, rồi S-09, S-10 ở cuối (ghi chú audit mục 5.3). 68 test case, mỗi test case đúng một request; không có test case nào không chuyển được.

### 3. Quyết định khi viết script

- Dữ liệu duy nhất mỗi lượt: Request `SETUP` đầu tiên đặt `ts` = `Date.now()`. Email và tên có `{{ts}}` và mã test case (ví dụ `d01_{{ts}}@test.com`, `Nguyen Van A {{ts}} D01`), nên chạy lại không cần reset DB. D-39, D-40, S-03 cố ý dùng email có sẵn theo S5.
- Kết quả KQ-NHẬN (S1): Status 200, schema SC-01, rồi đăng nhập bằng email và mật khẩu vừa gửi phải 200 có `token`, và EP-04 trả `name` bằng tên đã gửi.
- Kết quả KQ-TỪCHỐI (S1): Status 400 đến 499, schema SC-02 khi response là JSON, rồi kiểm không có tài khoản: Đăng nhập không ra 200; khi request thiếu email hoặc mật khẩu thì không đăng nhập được nên kiểm trên danh sách EP-03.
- Body đã gửi được đọc lại bằng `pm.variables.replaceIn(pm.request.body.raw)`, nên script kiểm tác dụng phụ dùng đúng giá trị đã thay `{{ts}}`.
- Tên trường: `token` của EP-02 lấy theo đặc tả; `message`, `id` của EP-01 theo SC-01 và ảnh `survey/EP-01.png`. Đặc tả không cho cấu trúc response của EP-03, EP-04, nên:
  - `H.list` nhận mảng ở gốc hoặc mảng đầu tiên trong object.
  - `H.profile` nhận object người dùng ở gốc hoặc trong trường `user`.
- L-01 và ghi chú audit mục 5.1: Trước mỗi kiểm phủ định trên EP-03 có một test precheck: EP-03 trả 200, đọc được mảng, bản ghi `admin@eshop.com` có `email` và `name`. Precheck fail thì kiểm phủ định đi kèm không đáng tin. Áp dụng ở D-16 đến D-19, D-26 đến D-29, T-02, S-02, S-04, S-05, S-06, E-02.
- Trường mật khẩu trong response: `H.passKeys` tìm khóa có chữ `pass` hoặc `hash` (không phân biệt hoa thường), dùng ở S-01, S-02, E-03.
- Tiền điều kiện ST-02 (T-04 đến T-08): Pre-request đăng ký email trước bằng `pm.sendRequest`, ghi cờ `pre_t0x` = `ok` hoặc `failed: <lý do>`. Test đầu tiên kiểm cờ; cờ khác `ok` nghĩa là test case bị chặn, không phải hệ thống sai ở bước đang kiểm.
- E-01: Pre-request đăng ký, admin xóa bằng `DELETE /api/admin/users/{id}`, kiểm đăng nhập không còn được, ghi cờ `pre_e01`.
- E-02: Request chính là `GET /api/admin/users` (đọc danh sách trước, để biết có đếm được trên EP-03 không). Test script gửi hai lệnh đăng ký cùng email bằng `Promise.all`. Giới hạn: Newman gửi hai lệnh liền nhau không chờ nhau, nhưng không bảo đảm server xử lý song song; test pass chưa chứng minh không có race condition.
- Sửa lỗi gõ `{adminToken}` ở S-04, S-05 thành biến `{{adminToken}}` của collection (ghi chú audit mục 5.2).
- Chuỗi dài 10000 ký tự (D-41 đến D-43) đặt ở pre-request, không ghi cứng trong body.
- Lỗi ngoài dự kiến trong phần kiểm tác dụng phụ (ví dụ đăng nhập không trả `token`) được bắt và ghi thành test fail `<mã> side effect script error`, không làm dừng lượt chạy.

### 4. Environment

```json
{
  "name": "local",
  "values": [
    { "key": "baseUrl", "value": "http://localhost:3000", "type": "default", "enabled": true },
    { "key": "userEmail", "value": "test@eshop.com", "type": "default", "enabled": true },
    { "key": "userPassword", "value": "Test1234!", "type": "secret", "enabled": true },
    { "key": "adminEmail", "value": "admin@eshop.com", "type": "default", "enabled": true },
    { "key": "adminPassword", "value": "Admin123!", "type": "secret", "enabled": true }
  ],
  "_postman_variable_scope": "environment"
}
```

### 5. Lệnh chạy đề xuất

Chạy thử (ghi ra `_try/`, đã có trong `.gitignore`):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json \
  --folder "FR-01 Register" -r cli,json --reporter-json-export _try/FR-01_try.json
python -I .claude/skills/api-test-generator/scripts/summarize_newman.py _try/FR-01_try.json
```

Chạy chính thức (sinh viên chạy sau khi restart backend; tên report theo CH-postman-01 phương án a):

```bash
npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json \
  --folder "FR-01 Register" \
  -r cli,htmlextra,json \
  --reporter-htmlextra-export reports/newman/FR-01_run.html \
  --reporter-htmlextra-logs \
  --reporter-json-export reports/newman/FR-01_run.json
```

### 6. Đã kiểm trước khi giao

- `check_tc.py collection postman/23120061_HW06_EShop.postman_collection.json postman/local.postman_environment.json features/A_FR-01_DangKy --same features/A_FR-01_DangKy/ai_raw/collection.json`: 71 request, 68 mã test case có request, folder giống bản AI, 0 ERROR, 0 WARN.
- `node --check` trên 82 script (pre-request và test) của collection: Không lỗi cú pháp.
- Chưa chạy vào hệ thống đang test (`localhost:3000`). Chỉ chạy Newman 6.2.3 vào hai server giả trong thư mục tạm của phiên, để kiểm cơ chế script (chuỗi `await` nhiều `pm.sendRequest`, Ajv, cờ tiền điều kiện):
  - Server giả làm đúng đặc tả (`127.0.0.1:3999`): 187 request, 278 assertion, 68/68 test case pass.
  - Server giả cố ý sai đặc tả (`127.0.0.1:3998`: không kiểm dữ liệu, ghi đè tài khoản trùng email, trả mật khẩu, nhận `role` từ body): 64/68 test case fail. Bốn test case còn pass (D-36, D-37, D-38, S-07) là những chỗ chế độ lỗi không đụng tới.
  - Kết quả này chỉ cho biết script chạy và assertion bắt được lỗi; không nói gì về hệ thống thật.
