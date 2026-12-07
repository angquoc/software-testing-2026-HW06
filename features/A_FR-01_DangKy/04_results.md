# FR-01 Đăng ký tài khoản: Kết quả chạy

## 1. Lần chạy chính thức

- Lệnh (sinh viên chạy, theo `WORKFLOW.md` mục 5): `npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "FR-01 Register" -r cli,htmlextra,json --reporter-htmlextra-export reports/newman/FR-01_run.html --reporter-htmlextra-logs --reporter-json-export reports/newman/FR-01_run.json`
- Giờ: 2026-12-07 21:24:10 đến 21:24:21 (UTC+7, lấy từ `run.timings` của report JSON)
- Hệ thống: EShop backend commit `85af3ba`, `http://localhost:3000`. Restart ngay trước khi chạy (phiên điều phối làm). Tài khoản đăng ký đầu tiên của lượt có `id` 3, khớp DB vừa seed lại 2 tài khoản.
- Collection: `postman/23120061_HW06_EShop.postman_collection.json` commit `f4dd272` (bản sau chạy thử, mục 5), environment `postman/local.postman_environment.json`
- Report: `reports/newman/FR-01_run.html`, `reports/newman/FR-01_run.json`
- Tóm tắt: `python -I .claude/skills/api-test-generator/scripts/summarize_newman.py reports/newman/FR-01_run.json --md`

## 2. Kết quả từng test case

Output của script, dán nguyên văn. Cột "Status nhận" là mã của response cuối cùng mà report ghi cho request, có thể là request phụ khi kiểm tác dụng phụ (ví dụ D-38: Request chính nhận 500, cột ghi 401 của lần đăng nhập kiểm tra sau đó). Mã của request chính xem ở assertion status trong mục 3.

Hostname: localhost
Tổng (run.stats): iterations 1 (fail 0), requests 187 (fail 0), assertions 278 (fail 73)
Test case (theo mã): 68; pass 23; fail 45

| Mã | Request | Status nhận | Test pass / tổng | Kết quả | Assertion fail |
|---|---|---|---|---|---|
| SETUP | SETUP Init run timestamp and login as user | 200 | 1/1 | PASS |  |
| SETUP | SETUP Login as admin | 200 | 1/1 | PASS |  |
| SETUP | SETUP Read admin record from user list | 200 | 2/2 | PASS |  |
| FR01-D-01 | FR01-D-01 Register with valid basic data and no token | 200 | 5/5 | PASS |  |
| FR01-D-02 | FR01-D-02 Register with Vietnamese accented name | 200 | 5/5 | PASS |  |
| FR01-D-03 | FR01-D-03 Register with 1-char name, 1-char local part, 8-char password with @ | 200 | 5/5 | PASS |  |
| FR01-D-04 | FR01-D-04 Register with 2-char name, 2-char local part, 9-char password with $ | 200 | 5/5 | PASS |  |
| FR01-D-05 | FR01-D-05 Register with password having 2 uppercase letters and % | 200 | 5/5 | PASS |  |
| FR01-D-06 | FR01-D-06 Register with password having 1 lowercase letter and * | 200 | 5/5 | PASS |  |
| FR01-D-07 | FR01-D-07 Register with password having 2 lowercase letters and ? | 200 | 5/5 | PASS |  |
| FR01-D-08 | FR01-D-08 Register with password having 1 digit and & | 200 | 5/5 | PASS |  |
| FR01-D-09 | FR01-D-09 Register with password having 2 digits | 200 | 5/5 | PASS |  |
| FR01-D-10 | FR01-D-10 Register with password having 2 special characters | 200 | 5/5 | PASS |  |
| FR01-D-11 | FR01-D-11 Register without name field | 200 | 1/3 | FAIL | FR01-D-11 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-11 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-12 | FR01-D-12 Register with empty name | 200 | 1/3 | FAIL | FR01-D-12 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-12 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-13 | FR01-D-13 Register with whitespace-only name | 200 | 1/3 | FAIL | FR01-D-13 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-13 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-14 | FR01-D-14 Register with null name | 200 | 1/3 | FAIL | FR01-D-14 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-14 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-15 | FR01-D-15 Register with non-string name | 200 | 1/3 | FAIL | FR01-D-15 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-15 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-16 | FR01-D-16 Register without email field | 200 | 2/4 | FAIL | FR01-D-16 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-16 side effect: no account with the sent name: expected [ { id: 18, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-17 | FR01-D-17 Register with empty email | 200 | 2/4 | FAIL | FR01-D-17 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-17 side effect: no account with the sent name: expected [ { id: 19, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-18 | FR01-D-18 Register with null email | 200 | 2/4 | FAIL | FR01-D-18 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-18 side effect: no account with the sent name: expected [ { id: 20, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-19 | FR01-D-19 Register with non-string email (array) | 200 | 2/4 | FAIL | FR01-D-19 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-19 side effect: no account with the sent name: expected [ { id: 21, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-20 | FR01-D-20 Register with email without @ | 200 | 1/3 | FAIL | FR01-D-20 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-20 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-21 | FR01-D-21 Register with email having two @ | 200 | 1/3 | FAIL | FR01-D-21 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-21 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-22 | FR01-D-22 Register with email without local part | 200 | 1/3 | FAIL | FR01-D-22 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-22 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-23 | FR01-D-23 Register with email without domain part | 200 | 1/3 | FAIL | FR01-D-23 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-23 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-24 | FR01-D-24 Register with email domain without dot | 200 | 1/3 | FAIL | FR01-D-24 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-24 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-25 | FR01-D-25 Register with email containing a space | 200 | 1/3 | FAIL | FR01-D-25 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-25 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-26 | FR01-D-26 Register without password field | 200 | 2/4 | FAIL | FR01-D-26 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-26 side effect: no account with the sent email: expected [ { id: 28, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-27 | FR01-D-27 Register with empty password | 200 | 2/4 | FAIL | FR01-D-27 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-27 side effect: no account with the sent email: expected [ { id: 29, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-28 | FR01-D-28 Register with null password | 200 | 2/4 | FAIL | FR01-D-28 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-28 side effect: no account with the sent email: expected [ { id: 30, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-29 | FR01-D-29 Register with non-string password (array) | 401 | 3/5 | FAIL | FR01-D-29 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-29 side effect: no account with the sent email: expected [ { id: 31, …(6) } ] to have a length of +0 but got 1 |
| FR01-D-30 | FR01-D-30 Register with 7-char password having all 4 kinds | 200 | 1/3 | FAIL | FR01-D-30 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-30 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-31 | FR01-D-31 Register with password without uppercase letter | 200 | 1/3 | FAIL | FR01-D-31 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-31 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-32 | FR01-D-32 Register with password without lowercase letter | 200 | 1/3 | FAIL | FR01-D-32 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-32 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-33 | FR01-D-33 Register with password without digit | 200 | 1/3 | FAIL | FR01-D-33 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-33 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-34 | FR01-D-34 Register new email with password without special character | 200 | 1/3 | FAIL | FR01-D-34 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-34 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-35 | FR01-D-35 Register with password whose only special character is outside the list | 200 | 1/3 | FAIL | FR01-D-35 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-35 side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-D-36 | FR01-D-36 Register with malformed JSON body | 400 | 2/3 | FAIL | FR01-D-36 no stack trace or internal path in body: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' not to match /at\s+\S+\s+\(.*:\d+:\d+\)\|node_modules\|\.js:\d+/ |
| FR01-D-37 | FR01-D-37 Register without body | 200 | 1/2 | FAIL | FR01-D-37 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-D-38 | FR01-D-38 Register with non-JSON content type | 401 | 2/3 | FAIL | FR01-D-38 status 4xx (400-499): expected 500 to be within 400..499 |
| FR01-D-39 | FR01-D-39 Register with email of an existing account | 200 | 3/4 | FAIL | FR01-D-39 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-D-40 | FR01-D-40 Register with existing email in different case | 200 | 2/4 | FAIL | FR01-D-40 status 4xx (400-499): expected 200 to be within 400..499; FR01-D-40 side effect: login TEST@eshop.com with new password not 200: expected 200 to not deeply equal 200 |
| FR01-D-41 | FR01-D-41 Register with 10000-char name | 200 | 2/2 | PASS |  |
| FR01-D-42 | FR01-D-42 Register with 10000-char email local part | 200 | 2/2 | PASS |  |
| FR01-D-43 | FR01-D-43 Register with 10000-char password having all 4 kinds | 200 | 3/3 | PASS |  |
| FR01-T-01 | FR01-T-01 Register new email with user token | 200 | 5/5 | PASS |  |
| FR01-T-02 | FR01-T-02 Register new email with admin token | 200 | 6/7 | FAIL | FR01-T-02 side effect: new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499 |
| FR01-T-03 | FR01-T-03 Register new email with invalid token | 200 | 4/4 | PASS |  |
| FR01-T-04 | FR01-T-04 Register again with existing email and no token | 200 | 5/6 | FAIL | FR01-T-04 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-T-05 | FR01-T-05 Register again with existing email and user token | 200 | 5/6 | FAIL | FR01-T-05 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-T-06 | FR01-T-06 Register again with existing email and admin token | 200 | 5/6 | FAIL | FR01-T-06 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-T-07 | FR01-T-07 Register again with existing email and invalid token | 200 | 5/6 | FAIL | FR01-T-07 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-T-08 | FR01-T-08 Register again with existing email and invalid password | 200 | 5/6 | FAIL | FR01-T-08 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-C-01 | FR01-C-01 Check schema of successful register response | 200 | 3/3 | PASS |  |
| FR01-C-02 | FR01-C-02 Check schema of rejected register response | 200 | 1/2 | FAIL | FR01-C-02 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-E-01 | FR01-E-01 Register again email of account deleted by admin | 200 | 4/4 | PASS |  |
| FR01-E-02 | FR01-E-02 Send two concurrent registers with the same new email | 200 | 6/8 | FAIL | FR01-E-02 exactly one 200 and one 4xx: expected [ 200, 200 ] to have a length of 1 but got 2; FR01-E-02 side effect: exactly one account with the email in EP-03: expected [ { id: 61, …(6) }, { id: 62, …(6) } ] to have a length of 1 but got 2 |
| FR01-E-03 | FR01-E-03 Register with internal fields passwordHash and createdAt | 200 | 2/3 | FAIL | FR01-E-03 side effect: login with original password 200, no fake_hash_value, no password field: expected [ 'password' ] to have a length of +0 but got 1 |
| FR01-E-04 | FR01-E-04 Register with email having leading and trailing spaces | 401 | 2/4 | FAIL | FR01-E-04 status 4xx (400-499): expected 200 to be within 400..499; FR01-E-04 side effect: login with spaced email not 200 (no account): expected 200 to not deeply equal 200 |
| FR01-E-05 | FR01-E-05 Register with valid password containing a space | 200 | 3/3 | PASS |  |
| FR01-S-01 | FR01-S-01 Register then login, responses do not leak password | 200 | 3/4 | FAIL | FR01-S-01 login 200, body has no plain password, user has no password or hash field: expected '{"message":"Login successful","token"…' to not include 'Zx1796653450229!q' |
| FR01-S-02 | FR01-S-02 Register then read user list and profile, no password leak | 200 | 4/5 | FAIL | FR01-S-02 EP-04 profile has no password or hash field and no plain password: expected [ 'password' ] to have a length of +0 but got 1 |
| FR01-S-03 | FR01-S-03 Register again admin email to take over admin account | 200 | 3/4 | FAIL | FR01-S-03 status 4xx (400-499): expected 200 to be within 400..499 |
| FR01-S-04 | FR01-S-04 Register with role admin | 200 | 3/4 | FAIL | FR01-S-04 new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499 |
| FR01-S-05 | FR01-S-05 Register with isAdmin flag | 200 | 3/4 | FAIL | FR01-S-05 new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499 |
| FR01-S-06 | FR01-S-06 Register with id of admin account | 200 | 6/6 | PASS |  |
| FR01-S-07 | FR01-S-07 Call register endpoint with GET method | 404 | 3/3 | PASS |  |
| FR01-S-08 | FR01-S-08 Register with script tag in name | 200 | 4/4 | PASS |  |
| FR01-S-09 | FR01-S-09 Register with SQL injection in email | 200 | 4/4 | PASS |  |
| FR01-S-10 | FR01-S-10 Register with SQL injection in name | 200 | 6/6 | PASS |  |

## 3. Test fail

Kết quả mong đợi ghi ngắn; bản đầy đủ ở `ai_raw/s5_testcases.md` (theo nhãn chốt ở `02_audit.md`) và `03_extend.md`. Căn cứ: Mã mục thiết kế; câu đặc tả, giả định, câu hỏi đã chốt. Cột "Thực tế": Assertion fail theo report chính thức, dạng `<tên test>: <thông báo lỗi>`.

| Mã | Kết quả mong đợi (căn cứ) | Thực tế | Phân loại | Issue |
|---|---|---|---|---|
| FR01-D-11 | 4xx, không tạo tài khoản (EC-03, EC-48, EC-50; R-01, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-12 | 4xx, không tạo tài khoản (EC-04, BV-01; R-01, GĐ-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-13 | 4xx, không tạo tài khoản (EC-05; R-01, CH-spec-04 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-14 | 4xx, không tạo tài khoản (EC-06; R-01, GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-15 | 4xx, không tạo tài khoản (EC-07; GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-16 | 4xx, không tạo tài khoản (EC-10; R-01, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent name: expected [ { id: 18, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#45](https://github.com/angquoc/software-testing-2026-HW02-group/issues/45) (bình luận) |
| FR01-D-17 | 4xx, không tạo tài khoản (EC-11; R-01, GĐ-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent name: expected [ { id: 19, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#45](https://github.com/angquoc/software-testing-2026-HW02-group/issues/45) (bình luận) |
| FR01-D-18 | 4xx, không tạo tài khoản (EC-12; R-01, GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent name: expected [ { id: 20, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#45](https://github.com/angquoc/software-testing-2026-HW02-group/issues/45) (bình luận) |
| FR01-D-19 | 4xx, không tạo tài khoản (EC-13; GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent name: expected [ { id: 21, …(6) } ] to have a length of +0 but got 1<br>Bản ghi tạo ra có `email` = `"[object Object]"` (đọc từ EP-03 trong report). | Bug, nhóm N1 | [#45](https://github.com/angquoc/software-testing-2026-HW02-group/issues/45) (bình luận) |
| FR01-D-20 | 4xx, không tạo tài khoản (EC-14, BV-22; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-21 | 4xx, không tạo tài khoản (EC-15, BV-24; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-22 | 4xx, không tạo tài khoản (EC-16, BV-19; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-23 | 4xx, không tạo tài khoản (EC-17; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-24 | 4xx, không tạo tài khoản (EC-18; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-25 | 4xx, không tạo tài khoản (EC-19; R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-D-26 | 4xx, không tạo tài khoản (EC-28; R-01, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent email: expected [ { id: 28, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#46](https://github.com/angquoc/software-testing-2026-HW02-group/issues/46) (bình luận) |
| FR01-D-27 | 4xx, không tạo tài khoản (EC-29; R-01, R-04, GĐ-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent email: expected [ { id: 29, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#46](https://github.com/angquoc/software-testing-2026-HW02-group/issues/46) (bình luận) |
| FR01-D-28 | 4xx, không tạo tài khoản (EC-30; R-01, GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent email: expected [ { id: 30, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#46](https://github.com/angquoc/software-testing-2026-HW02-group/issues/46) (bình luận) |
| FR01-D-29 | 4xx, không tạo tài khoản (EC-31; GĐ-05, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: no account with the sent email: expected [ { id: 31, …(6) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#46](https://github.com/angquoc/software-testing-2026-HW02-group/issues/46) (bình luận) |
| FR01-D-30 | 4xx, không tạo tài khoản (EC-32, BV-04; R-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-31 | 4xx, không tạo tài khoản (EC-33, BV-07; R-04, GĐ-09, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-32 | 4xx, không tạo tài khoản (EC-34, BV-10; R-04, GĐ-09, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-33 | 4xx, không tạo tài khoản (EC-35, BV-13; R-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-34 | 4xx, không tạo tài khoản (EC-36, BV-16, IT-01; R-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-35 | 4xx, không tạo tài khoản (EC-37; R-04, CH-spec-05 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with sent credentials not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (bình luận) |
| FR01-D-36 | 4xx, body không có stack trace hay đường dẫn nội bộ (EC-40, SX-08; GĐ-03, GĐ-08, GĐ-13, CH-spec-02 phương án c) | no stack trace or internal path in body: expected '<!DOCTYPE html>\n<html lang="en">\n<h…...' not to match ...<br>Status 400, body là trang HTML có stack trace `SyntaxError: Unexpected end of JSON input` và đường dẫn `D:\Dang\Test\Homeworks\eshop-sut\backend\node_modules\...`. | Bug, nhóm N4 | [#124](https://github.com/angquoc/software-testing-2026-HW02-group/issues/124) (mới) |
| FR01-D-37 | 4xx, không tạo tài khoản (EC-41; GĐ-08, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-D-38 | 4xx, không 5xx (EC-42; GĐ-08, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 500 to be within 400..499 | Bug, nhóm N4 | [#124](https://github.com/angquoc/software-testing-2026-HW02-group/issues/124) (mới) |
| FR01-D-39 | 4xx, tài khoản có sẵn không đổi (EC-45; R-03, R-09, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-D-40 | 4xx, tài khoản có sẵn không đổi (EC-46; R-03, R-09, CH-spec-06 phương án a, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login TEST@eshop.com with new password not 200: expected 200 to not deeply equal 200 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-T-02 | Tài khoản mới gọi EP-03 nhận 4xx, không có danh sách (TR-03; R-08, R-12, GĐ-02, GĐ-06, GĐ-07) | side effect: new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499<br>Nguyên nhân ở EP-03 (không kiểm quyền admin), không do đăng ký: Tài khoản mới có `role` = `user` (test pass). | Bug, nhóm N5 | [#125](https://github.com/angquoc/software-testing-2026-HW02-group/issues/125) (mới) |
| FR01-T-04 | 4xx, tài khoản có sẵn không đổi (IT-02; R-03, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-T-05 | 4xx, tài khoản có sẵn không đổi (IT-03; R-03, GĐ-02, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-T-06 | 4xx, tài khoản có sẵn không đổi (IT-04; R-03, GĐ-02, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-T-07 | 4xx, tài khoản có sẵn không đổi (IT-05; R-03, GĐ-02, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-T-08 | 4xx, tài khoản có sẵn không đổi (IT-06; R-03, R-04, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-C-02 | 4xx, không tạo tài khoản (SC-02; CH-spec-02 phương án c, CH-schema-01 phương án a, GĐ-01) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N1 | [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44) (bình luận) |
| FR01-E-02 | Đúng một 200 và một 4xx; EP-03 có đúng một tài khoản với email đó (TR-01, IT-02; R-03) | exactly one 200 and one 4xx: expected [ 200, 200 ] to have a length of 1 but got 2<br>side effect: exactly one account with the email in EP-03: expected [ { id: 61, …(6) }, { id: 62, …(6) } ] to have a length of 1 but got 2<br>Thiếu ràng buộc duy nhất R-03. Chưa chứng minh race condition: Hệ thống cũng nhận email trùng khi gửi tuần tự (D-39, T-04 đến T-08). | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-E-03 | Response không có trường mật khẩu, không chứa mật khẩu gốc (SX-12; GĐ-14) | side effect: login with original password 200, no fake_hash_value, no password field: expected [ 'password' ] to have a length of +0 but got 1 | Bug, nhóm N3 | [#121](https://github.com/angquoc/software-testing-2026-HW02-group/issues/121) (bình luận) |
| FR01-E-04 | 4xx, không tạo tài khoản (EC-51; R-02, CH-spec-07 phương án a) | status 4xx (400-499): expected 200 to be within 400..499<br>side effect: login with spaced email not 200 (no account): expected 200 to not deeply equal 200 | Bug, nhóm N1 | [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (bình luận) |
| FR01-S-01 | Response không có trường mật khẩu, không chứa mật khẩu gốc (SX-01; R-15, GĐ-07, GĐ-14) | login 200, body has no plain password, user has no password or hash field: expected '{"message":"Login successful","token"…...' to not include ...<br>Response EP-02 có `user.password` bằng đúng mật khẩu gốc đã gửi. | Bug, nhóm N3 | [#121](https://github.com/angquoc/software-testing-2026-HW02-group/issues/121) (bình luận) |
| FR01-S-02 | Response không có trường mật khẩu, không chứa mật khẩu gốc (SX-02; R-13, R-15, GĐ-14) | EP-04 profile has no password or hash field and no plain password: expected [ 'password' ] to have a length of +0 but got 1<br>Response EP-04 có `password` bằng mật khẩu gốc. Response EP-03 không có trường mật khẩu (test pass). | Bug, nhóm N3 | [#121](https://github.com/angquoc/software-testing-2026-HW02-group/issues/121) (bình luận) |
| FR01-S-03 | 4xx, tài khoản có sẵn không đổi (SX-03; R-03, R-09, CH-spec-02 phương án c, GĐ-01, GĐ-03) | status 4xx (400-499): expected 200 to be within 400..499 | Bug, nhóm N2 | [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48) (bình luận) |
| FR01-S-04 | Tài khoản mới gọi EP-03 nhận 4xx, không có danh sách (SX-04; R-12, R-17, CH-spec-08, GĐ-06, GĐ-11) | new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499<br>Như T-02: `role` của tài khoản mới khác admin (test pass); EP-03 không kiểm quyền admin. | Bug, nhóm N5 | [#125](https://github.com/angquoc/software-testing-2026-HW02-group/issues/125) (mới) |
| FR01-S-05 | Tài khoản mới gọi EP-03 nhận 4xx, không có danh sách (SX-05; R-12, CH-spec-08, GĐ-06, GĐ-11) | new account calling EP-03 gets 4xx and no user list: expected 200 to be within 400..499<br>Như S-04. | Bug, nhóm N5 | [#125](https://github.com/angquoc/software-testing-2026-HW02-group/issues/125) (mới) |

Phân loại: Bug (hệ thống sai đặc tả), Test sai (sửa ở bước `postman`, chạy lại), Môi trường. Lần chạy này: 45 Bug, 0 Test sai, 0 Môi trường.

### 3.1 Nhóm theo hiện tượng

Gom theo hiện tượng quan sát được trong report, để bước `bugs` tìm issue cũ và đề xuất issue. Nguyên nhân bên trong hệ thống chưa kiểm (không đọc mã nguồn), chỉ là giả thuyết.

| Nhóm | Test case | Hiện tượng | Căn cứ chính |
|---|---|---|---|
| N1 | D-11 đến D-35, D-37, C-02, E-04 (28) | Trả 200 và tạo tài khoản khi thiếu tên, email hay mật khẩu, khi sai định dạng hoặc sai kiểu, khi body rỗng hay `{}`, khi email có khoảng trắng đầu cuối. Đăng nhập bằng dữ liệu vừa gửi thì thành công | R-01, R-02, R-04, GĐ-04, GĐ-05, GĐ-08 |
| N2 | D-39, D-40, T-04 đến T-08, S-03, E-02 (9) | Trả 200 khi email đã có. E-02 tạo hai tài khoản cùng email. Tài khoản cũ vẫn đăng nhập bằng mật khẩu cũ | R-03, CH-spec-06 phương án a |
| N3 | S-01, S-02, E-03 (3) | Response EP-02 và EP-04 có trường `password` chứa mật khẩu gốc. EP-03 không có | GĐ-14, R-15 (SEC-01) |
| N4 | D-36, D-38 (2) | Body JSON hỏng: 400 kèm trang HTML có stack trace và đường dẫn trên máy. Body urlencoded: 500 | GĐ-03, GĐ-08, GĐ-13 |
| N5 | T-02, S-04, S-05 (3) | Tài khoản mới gọi EP-03 nhận 200 | GĐ-11, R-12 |

Ghi chú (sinh viên chốt sau chạy thử, `notes_for_results.md`):

- N5: Giữ nguyên test case và kết quả mong đợi theo GĐ-11. Nguyên nhân là EP-03 `GET /api/admin/users` không kiểm quyền admin; tài khoản mới tạo vẫn có `role` là `user`. Bằng chứng thêm: Lúc chạy thử (07/12/2026), token của `test@eshop.com` gọi EP-03 cũng nhận 200 (kiểm bằng `curl`, không nằm trong report chính thức). Bước `bugs`: Kiểm issue cũ của EP-03 trước khi đề xuất tạo mới.
- FR01-E-02: Fail vì vi phạm tính duy nhất R-03, nhưng chưa chứng minh được race condition, vì hệ thống cũng nhận đăng ký trùng email khi gửi tuần tự (N2).

## 4. Số liệu

| Đã chạy | Pass | Fail | Bug |
|---|---|---|---|
| 68 | 23 | 45 | 45 test case fail do hệ thống sai đặc tả, báo ở 9 issue: 7 issue cũ (bình luận), 2 issue mới (#124, #125); xem `bugs/bug_report.md` |

Assertion: 278, fail 73. Request (gồm request phụ): 187.

## 5. Thay đổi collection sau chạy thử

Chạy thử 07/12/2026 (`_try/FR-01_try.json`, không commit): Cùng 45 test case fail, 72 assertion fail. Lần chính thức thêm đúng một assertion fail mới là kiểm EP-03 theo `name` của FR01-D-19 ở dòng dưới.

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|
| `postman`, FR01-D-19 | Kiểm phủ định trên EP-03 tìm theo `email` (`u.email === H.sent().email[0]`) → tìm theo `name` (`u.name === H.sent().name`) | Sai | Đặc thù API: Hệ thống lưu email kiểu mảng thành chuỗi `"[object Object]"`, nên tìm theo email không bao giờ thấy bản ghi và assertion pass rỗng dù tài khoản đã được tạo (cùng dạng lỗi với L-01) | AI chỉ ra khi phân loại kết quả chạy thử; sinh viên duyệt; commit `f4dd272` |
