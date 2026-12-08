# FR-07 Giỏ hàng: Kết quả chạy

## 1. Lần chạy chính thức

- Lệnh (sinh viên chạy trong `cmd`, theo `WORKFLOW.md` mục 5): `npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "FR-07 Cart" -r cli,htmlextra,json --reporter-htmlextra-export reports/newman/FR-07_run.html --reporter-htmlextra-logs --reporter-json-export reports/newman/FR-07_run.json`
- Giờ: 2026-12-08 01:03:27 đến 01:03:36 (UTC+7, lấy từ `run.timings` của report JSON)
- Hệ thống: EShop backend commit `85af3ba`, `http://localhost:3000`. Restart ngay trước khi chạy (phiên sinh test case làm, theo yêu cầu của sinh viên); sau restart, kiểm qua API thấy 2 tài khoản, 5 sản phẩm, 0 đơn hàng.
- Collection: `postman/23120061_HW06_EShop.postman_collection.json` commit `76362f9` (bản sau chạy thử, mục 5), environment `postman/local.postman_environment.json`
- Report: `reports/newman/FR-07_run.html`, `reports/newman/FR-07_run.zip` (chứa nguyên `FR-07_run.json`; file JSON 116,4 MiB vượt giới hạn 100 MiB mỗi file của GitHub nên commit bản nén, sinh viên nén, cùng SHA-256 với file gốc). Mọi request (396) gửi tới `localhost` và có header `X-Student-Id: 23120061` (kiểm trên report JSON).
- Sản phẩm mẫu: X là sản phẩm 1, Y là sản phẩm 3. Console của report có dòng `SETUP skip product 2: detail price "28000000" is not a number`.
- Tóm tắt (chạy trên file JSON trước khi nén; đọc lại thì giải nén `FR-07_run.zip` trước): `python -I .claude/skills/api-test-generator/scripts/summarize_newman.py reports/newman/FR-07_run.json --md`

## 2. Kết quả từng test case

Output của script, dán nguyên văn. Cột "Status nhận" là mã của response cuối cùng mà report ghi cho request, có thể là request phụ khi kiểm tác dụng phụ. Mã của request chính xem ở assertion status trong mục 3.

Hostname: localhost
Tổng (run.stats): iterations 1 (fail 0), requests 396 (fail 0), assertions 293 (fail 60)
Test case (theo mã): 69; pass 30; fail 39

| Mã | Request | Status nhận | Test pass / tổng | Kết quả | Assertion fail |
|---|---|---|---|---|---|
| SETUP | SETUP Init run and pick products X and Y | 200 | 2/2 | PASS |  |
| SETUP | SETUP Read X and Y from product detail | 200 | 2/2 | PASS |  |
| SETUP | SETUP Confirm cart reader | 200 | 3/3 | PASS |  |
| FR07-D-01 | FR07-D-01 Add valid product to empty cart | 200 | 7/7 | PASS |  |
| FR07-D-02 | FR07-D-02 Get cart with token missing Bearer prefix | 401 | 4/4 | PASS |  |
| FR07-D-03 | FR07-D-03 Get cart with empty bearer token | 401 | 4/4 | PASS |  |
| FR07-D-04 | FR07-D-04 Get cart with non-JWT token | 403 | 4/4 | PASS |  |
| FR07-D-05 | FR07-D-05 Get cart with JWT having wrong signature | 403 | 4/4 | PASS |  |
| FR07-D-06 | FR07-D-06 Add to cart with token missing Bearer prefix | 200 | 4/4 | PASS |  |
| FR07-D-07 | FR07-D-07 Add to cart with empty bearer token | 200 | 4/4 | PASS |  |
| FR07-D-08 | FR07-D-08 Add to cart with non-JWT token | 200 | 4/4 | PASS |  |
| FR07-D-09 | FR07-D-09 Add to cart with JWT having wrong signature | 200 | 4/4 | PASS |  |
| FR07-D-10 | FR07-D-10 Add to cart without id | 200 | 2/4 | FAIL | FR07-D-10 status 400: expected [ 400 ] to include 200; FR07-D-10 side effect: cart still empty (200, array of length 0): array: expected [ { name: 'iPhone 15 Pro Max', …(2) } ] to have a length of +0 but got 1 |
| FR07-D-11 | FR07-D-11 Add to cart with null id | 200 | 2/4 | FAIL | FR07-D-11 status 400: expected [ 400 ] to include 200; FR07-D-11 side effect: cart still empty (200, array of length 0): array: expected [ { id: null, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-12 | FR07-D-12 Add to cart with id as numeric string | 200 | 2/4 | FAIL | FR07-D-12 status 400: expected [ 400 ] to include 200; FR07-D-12 side effect: cart still empty (200, array of length 0): array: expected [ { id: '1', …(3) } ] to have a length of +0 but got 1 |
| FR07-D-13 | FR07-D-13 Add to cart with non-integer id | 200 | 2/4 | FAIL | FR07-D-13 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-D-13 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1.5, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-14 | FR07-D-14 Add nonexistent product to cart | 200 | 2/4 | FAIL | FR07-D-14 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-D-14 side effect: cart still empty (200, array of length 0): array: expected [ { id: 999999, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-15 | FR07-D-15 Add to cart with name different from product name | 200 | 3/4 | FAIL | FR07-D-15 side effect: line X has name of the original product: expected 'Ten gia' to deeply equal 'iPhone 15 Pro Max' |
| FR07-D-16 | FR07-D-16 Add to cart with empty name | 200 | 3/4 | FAIL | FR07-D-16 side effect: line X has name of the original product: expected '' to deeply equal 'iPhone 15 Pro Max' |
| FR07-D-17 | FR07-D-17 Add to cart without name | 200 | 3/4 | FAIL | FR07-D-17 side effect: line X has name of the original product: expected { id: 1, price: 30000000, quantity: 1 } to have property 'name' |
| FR07-D-18 | FR07-D-18 Add to cart with numeric name | 200 | 3/4 | FAIL | FR07-D-18 side effect: line X has name of the original product: expected 123 to deeply equal 'iPhone 15 Pro Max' |
| FR07-D-19 | FR07-D-19 Add to cart with double the original price | 200 | 3/4 | FAIL | FR07-D-19 side effect: line X has price of the original product: expected 60000000 to deeply equal 30000000 |
| FR07-D-20 | FR07-D-20 Add to cart with price 0 | 200 | 3/4 | FAIL | FR07-D-20 side effect: line X has price of the original product: expected +0 to deeply equal 30000000 |
| FR07-D-21 | FR07-D-21 Add to cart with negative price | 200 | 3/4 | FAIL | FR07-D-21 side effect: line X has price of the original product: expected -100000 to deeply equal 30000000 |
| FR07-D-22 | FR07-D-22 Add to cart without price | 200 | 3/4 | FAIL | FR07-D-22 side effect: line X has price of the original product: expected { id: 1, …(2) } to have property 'price' |
| FR07-D-23 | FR07-D-23 Add to cart with price as numeric string | 200 | 3/4 | FAIL | FR07-D-23 side effect: line X has price of the original product: expected '30000000' to deeply equal 30000000 |
| FR07-D-24 | FR07-D-24 Add to cart with price 1 below original | 200 | 3/4 | FAIL | FR07-D-24 side effect: line X has price of the original product: expected 29999999 to deeply equal 30000000 |
| FR07-D-25 | FR07-D-25 Add to cart with price 1 above original | 200 | 3/4 | FAIL | FR07-D-25 side effect: line X has price of the original product: expected 30000001 to deeply equal 30000000 |
| FR07-D-26 | FR07-D-26 Add to cart with negative quantity | 200 | 2/4 | FAIL | FR07-D-26 status 400: expected [ 400 ] to include 200; FR07-D-26 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-27 | FR07-D-27 Add to empty cart with quantity 0 | 200 | 2/4 | FAIL | FR07-D-27 status 400: expected [ 400 ] to include 200; FR07-D-27 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-28 | FR07-D-28 Add to cart with non-integer quantity | 200 | 2/4 | FAIL | FR07-D-28 status 400: expected [ 400 ] to include 200; FR07-D-28 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-29 | FR07-D-29 Add to cart with quantity as numeric string | 200 | 2/4 | FAIL | FR07-D-29 status 400: expected [ 400 ] to include 200; FR07-D-29 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-30 | FR07-D-30 Add to cart without quantity | 200 | 2/4 | FAIL | FR07-D-30 status 400: expected [ 400 ] to include 200; FR07-D-30 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(2) } ] to have a length of +0 but got 1 |
| FR07-D-31 | FR07-D-31 Add to cart with null quantity | 200 | 2/4 | FAIL | FR07-D-31 status 400: expected [ 400 ] to include 200; FR07-D-31 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-D-32 | FR07-D-32 Add to cart with empty object body | 200 | 2/4 | FAIL | FR07-D-32 status 400: expected [ 400 ] to include 200; FR07-D-32 side effect: cart still empty (200, array of length 0): array: expected [ {} ] to have a length of +0 but got 1 |
| FR07-D-33 | FR07-D-33 Add to cart with empty JSON array body | 200 | 2/4 | FAIL | FR07-D-33 status 400: expected [ 400 ] to include 200; FR07-D-33 side effect: cart still empty (200, array of length 0): array: expected [ [] ] to have a length of +0 but got 1 |
| FR07-T-01 | FR07-T-01 Get empty cart twice | 200 | 6/6 | PASS |  |
| FR07-T-02 | FR07-T-02 Log in again with empty cart then get cart | 200 | 4/4 | PASS |  |
| FR07-T-03 | FR07-T-03 Get cart with items twice | 200 | 8/8 | PASS |  |
| FR07-T-04 | FR07-T-04 Add another product to cart with items | 200 | 3/3 | PASS |  |
| FR07-T-05 | FR07-T-05 Add same product again and quantity accumulates | 200 | 3/4 | FAIL | FR07-T-05 side effect: cart has exactly X (5): number of lines: expected 2 to deeply equal 1 |
| FR07-T-06 | FR07-T-06 Checkout cart with items clears cart | 200 | 2/3 | FAIL | FR07-T-06 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 |
| FR07-T-07 | FR07-T-07 Log in again with items in cart keeps cart | 200 | 4/4 | PASS |  |
| FR07-T-08 | FR07-T-08 Checkout empty cart keeps cart empty | 200 | 2/2 | PASS |  |
| FR07-T-09 | FR07-T-09 Add existing product again with quantity 0 | 200 | 2/4 | FAIL | FR07-T-09 status 400: expected [ 400 ] to include 200; FR07-T-09 side effect: cart has exactly X (2): number of lines: expected 2 to deeply equal 1 |
| FR07-E-01 | FR07-E-01 Add paid product again and cart has only the new line | 200 | 0/1 | FAIL | FR07-E-01 precondition ready (else blocked: failed: cart not empty after checkout: [{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":2}]): expected 'failed: cart not empty after checkout…' to deeply equal 'ok' |
| FR07-E-02 | FR07-E-02 Add existing product to multi-line cart accumulates only that line | 200 | 4/5 | FAIL | FR07-E-02 side effect: cart has exactly X (5), Y (1): number of lines: expected 3 to deeply equal 2 |
| FR07-E-03 | FR07-E-03 Valid add after a failed add still accumulates | 200 | 2/5 | FAIL | FR07-E-03 status 400: expected [ 400 ] to include 200; FR07-E-03 side effect: cart after failed add has exactly X (2): number of lines: expected 2 to deeply equal 1; FR07-E-03 side effect: cart after second add has exactly X (5): number of lines: expected 3 to deeply equal 1 |
| FR07-S-01 | FR07-S-01 Get cart without token | 401 | 4/4 | PASS |  |
| FR07-S-02 | FR07-S-02 Add to cart without token | 200 | 4/4 | PASS |  |
| FR07-S-03 | FR07-S-03 Add to cart with XSS payload in name | 200 | 3/5 | FAIL | FR07-S-03 side effect: line X has name of the original product: expected '<script>alert(1)</script>' to deeply equal 'iPhone 15 Pro Max'; FR07-S-03 side effect: cart body does not contain <script>: expected '[{"id":1,"name":"<script>alert(1)</sc…' to not include '<script>' |
| FR07-S-06 | FR07-S-06 Get another user's cart via user_id query | 200 | 3/3 | PASS |  |
| FR07-S-07 | FR07-S-07 Add to another user's cart via user_id field | 200 | 4/4 | PASS |  |
| FR07-S-08 | FR07-S-08 Get cart with forged alg none token | 403 | 4/4 | PASS |  |
| FR07-S-09 | FR07-S-09 Add to cart with forged alg none token | 200 | 4/4 | PASS |  |
| FR07-S-10 | FR07-S-10 Get cart does not leak password | 200 | 5/5 | PASS |  |
| FR07-S-11 | FR07-S-11 Add to cart with client price 1 | 200 | 3/4 | FAIL | FR07-S-11 side effect: line X has price of the original product: expected 1 to deeply equal 30000000 |
| FR07-S-12 | FR07-S-12 Add to cart with malformed JSON does not leak internals | 200 | 3/4 | FAIL | FR07-S-12 not 5xx, no internal details in body (GĐ-23): expected '<!DOCTYPE html>\n<html lang="en">\n<h…' not to match /SQLITE\|node_modules\|\.js:\d+\|\bat\s+\S+\s+\(\|\bat\s+\S+:\d+:\d+/i |
| FR07-S-13 | FR07-S-13 Get cart with other user's token does not show owner's items | 200 | 3/3 | PASS |  |
| FR07-S-14 | FR07-S-14 Other user adding to cart does not change owner's cart | 200 | 3/3 | PASS |  |
| FR07-E-04 | FR07-E-04 Add to cart with JSON body but text/plain content type | 200 | 3/5 | FAIL | FR07-E-04 side effect: cart (accepted) has exactly X (2), Y (1): line Y: expected undefined to be an object; FR07-E-04 side effect: line Y has price of the original product: line Y: expected undefined to be an object |
| FR07-E-05 | FR07-E-05 Accumulate quantity beyond 2^53 - 1 | 200 | 3/4 | FAIL | FR07-E-05 side effect (raw body): X is exactly 9007199254740993: expected '[{"id":1,"name":"iPhone 15 Pro Max","…' to match /"quantity"\s*:\s*9007199254740993\b/ |
| FR07-E-07 | FR07-E-07 Add to cart with total, discount and role fields | 200 | 5/7 | FAIL | FR07-E-07 side effect: raw cart body has no 13579 or 24680: expected '[{"id":3,"name":"MacBook Pro M3","pri…' not to match /13579\|24680/; FR07-E-07 role check blocked: before the request, token of A already got 200 from GET /api/admin/users (bug outside FR-07): blocked by a bug outside FR-07: expected 200 to be one of [ 401, 403 ] |
| FR07-E-08 | FR07-E-08 Call PUT on /api/cart | 200 | 4/4 | PASS |  |
| FR07-E-09 | FR07-E-09 Call DELETE on /api/cart | 200 | 4/4 | PASS |  |
| FR07-C-01 | FR07-C-01 Check schema of cart with two lines | 200 | 4/4 | PASS |  |
| FR07-C-02 | FR07-C-02 Check error schema when getting cart with Basic scheme | 403 | 4/4 | PASS |  |
| FR07-C-03 | FR07-C-03 Check schema when adding quantity 1 | 200 | 4/4 | PASS |  |
| FR07-C-04 | FR07-C-04 Check error schema when adding product id 0 | 200 | 2/4 | FAIL | FR07-C-04 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-C-04 side effect: cart still empty (200, array of length 0): array: expected [ { id: +0, …(3) } ] to have a length of +0 but got 1 |
| FR07-S-04 | FR07-S-04 Add to cart with SQL injection in id | 200 | 2/4 | FAIL | FR07-S-04 status 400: expected [ 400 ] to include 200; FR07-S-04 side effect: cart still empty (200, array of length 0): array: expected [ { id: '1 OR 1=1', …(3) } ] to have a length of +0 but got 1 |
| FR07-S-05 | FR07-S-05 Add to cart with SQL injection in name | 200 | 5/6 | FAIL | FR07-S-05 side effect: line X has name of the original product: expected '\' OR \'1\'=\'1' to deeply equal 'iPhone 15 Pro Max' |
| FR07-E-06 | FR07-E-06 Get cart with SQL injection in user_id query | 200 | 5/5 | PASS |  |

## 3. Test fail

Kết quả mong đợi ghi ngắn; bản đầy đủ ở `ai_raw/s5_testcases.md` (theo nhãn chốt và bản sửa ở `02_audit.md`) và `03_extend.md`. Cột "Thực tế": Assertion fail theo report chính thức.

| Mã | Kết quả mong đợi (căn cứ) | Thực tế | Phân loại | Issue |
|---|---|---|---|---|
| FR07-D-10 | 400, giỏ vẫn rỗng (EC-14; GĐ-04) | FR07-D-10 status 400: expected [ 400 ] to include 200; FR07-D-10 side effect: cart still empty (200, array of length 0): array: expected [ { name: 'iPhone 15 Pro Max', …(2) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-11 | 400, giỏ vẫn rỗng (EC-15; GĐ-04) | FR07-D-11 status 400: expected [ 400 ] to include 200; FR07-D-11 side effect: cart still empty (200, array of length 0): array: expected [ { id: null, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-12 | 400, giỏ vẫn rỗng (EC-16; GĐ-04) | FR07-D-12 status 400: expected [ 400 ] to include 200; FR07-D-12 side effect: cart still empty (200, array of length 0): array: expected [ { id: '1', …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-13 | 400 hoặc 404, giỏ vẫn rỗng (EC-17; GĐ-04, GĐ-07) | FR07-D-13 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-D-13 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1.5, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-14 | 400 hoặc 404, giỏ vẫn rỗng (EC-18; GĐ-07) | FR07-D-14 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-D-14 side effect: cart still empty (200, array of length 0): array: expected [ { id: 999999, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-15 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-20; GĐ-05, GĐ-18) | FR07-D-15 side effect: line X has name of the original product: expected 'Ten gia' to deeply equal 'iPhone 15 Pro Max' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-16 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-21; GĐ-05, GĐ-18) | FR07-D-16 side effect: line X has name of the original product: expected '' to deeply equal 'iPhone 15 Pro Max' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-17 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-22; GĐ-05, GĐ-18) | FR07-D-17 side effect: line X has name of the original product: expected { id: 1, price: 30000000, quantity: 1 } to have property 'name' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-18 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-23; GĐ-05, GĐ-18) | FR07-D-18 side effect: line X has name of the original product: expected 123 to deeply equal 'iPhone 15 Pro Max' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-19 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-26; GĐ-05, GĐ-18) | FR07-D-19 side effect: line X has price of the original product: expected 60000000 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-20 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-27; SRS FR-08; GĐ-05, GĐ-18) | FR07-D-20 side effect: line X has price of the original product: expected +0 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-21 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-28; SRS FR-08; GĐ-05, GĐ-18) | FR07-D-21 side effect: line X has price of the original product: expected -100000 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-22 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-29; GĐ-05, GĐ-18) | FR07-D-22 side effect: line X has price of the original product: expected { id: 1, …(2) } to have property 'price' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-23 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (EC-30; GĐ-05, GĐ-18) | FR07-D-23 side effect: line X has price of the original product: expected '30000000' to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-24 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (BV-04; GĐ-05, GĐ-17, GĐ-18) | FR07-D-24 side effect: line X has price of the original product: expected 29999999 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-25 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (BV-06; GĐ-05, GĐ-17, GĐ-18) | FR07-D-25 side effect: line X has price of the original product: expected 30000001 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-D-26 | 400, giỏ vẫn rỗng (EC-32; SRS FR-06 (R-07); GĐ-06) | FR07-D-26 status 400: expected [ 400 ] to include 200; FR07-D-26 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-27 | 400, giỏ vẫn rỗng (BV-01, IT-01; SRS FR-06 (R-07); GĐ-04, GĐ-06) | FR07-D-27 status 400: expected [ 400 ] to include 200; FR07-D-27 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-28 | 400, giỏ vẫn rỗng (EC-33; SRS FR-06 (R-07); GĐ-06) | FR07-D-28 status 400: expected [ 400 ] to include 200; FR07-D-28 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-29 | 400, giỏ vẫn rỗng (EC-34; GĐ-04) | FR07-D-29 status 400: expected [ 400 ] to include 200; FR07-D-29 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-30 | 400, giỏ vẫn rỗng; body đúng SC-04 (EC-35, SC-04; GĐ-04, GĐ-27) | FR07-D-30 status 400: expected [ 400 ] to include 200; FR07-D-30 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(2) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-31 | 400, giỏ vẫn rỗng (EC-36; GĐ-04) | FR07-D-31 status 400: expected [ 400 ] to include 200; FR07-D-31 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-D-32 | 400, giỏ vẫn rỗng (EC-39; GĐ-04) | FR07-D-32 status 400: expected [ 400 ] to include 200; FR07-D-32 side effect: cart still empty (200, array of length 0): array: expected [ {} ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-D-33 | 400, giỏ vẫn rỗng (EC-48; `api_specification.md` mục 4.2; GĐ-04) | FR07-D-33 status 400: expected [ 400 ] to include 200; FR07-D-33 side effect: cart still empty (200, array of length 0): array: expected [ [] ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-T-05 | 200 hoặc 201; giỏ đúng 1 dòng X, `quantity` 5 (TR-06, EC-41; SRS FR-07 (R-04); GĐ-08) | FR07-T-05 side effect: cart has exactly X (5): number of lines: expected 2 to deeply equal 1 | Bug, nhóm N3 | [#70](https://github.com/angquoc/software-testing-2026-HW02-group/issues/70) (bình luận) |
| FR07-T-06 | Checkout 2xx; giỏ rỗng (TR-07; SRS FR-08 (R-10); GĐ-21) | FR07-T-06 side effect: cart still empty (200, array of length 0): array: expected [ { id: 1, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N4 | [#14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14) (bình luận) |
| FR07-T-09 | 400; dòng X vẫn `quantity` 2 (IT-03; SRS FR-06 (R-07); GĐ-04, GĐ-06) | FR07-T-09 status 400: expected [ 400 ] to include 200; FR07-T-09 side effect: cart has exactly X (2): number of lines: expected 2 to deeply equal 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-E-01 | Thanh toán X (2) xong, thêm X (3): Giỏ chỉ có X (3) (TR-07, TR-02; SRS FR-07 (R-04), FR-08 (R-10); GĐ-08, GĐ-21) | Tiền điều kiện bị chặn: Checkout trả 2xx nhưng giỏ không được xóa (cùng hiện tượng FR07-T-06), nên không chạy request chính. FR07-E-01 precondition ready (else blocked: failed: cart not empty after checkout: [{"id":1,"name":"iPhone 15 Pro Max","price":30000000,"quantity":2}]): expected 'failed: cart not empty after checkout…' to deeply equal 'ok' | Bug, nhóm N4 | [#14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14) (bình luận) |
| FR07-E-02 | 200 hoặc 201; giỏ đúng 2 dòng: X (5), Y (1) (TR-06, EC-41; SRS FR-07 (R-04); GĐ-08) | FR07-E-02 side effect: cart has exactly X (5), Y (1): number of lines: expected 3 to deeply equal 2 | Bug, nhóm N3 | [#70](https://github.com/angquoc/software-testing-2026-HW02-group/issues/70) (bình luận) |
| FR07-E-03 | Lần 1 (`quantity` -1): 400, X vẫn 2. Lần 2 (`quantity` 3): Giỏ đúng 1 dòng X (5) (IT-03, TR-06; SRS FR-06 (R-07), FR-07 (R-04); GĐ-04, GĐ-06, GĐ-08) | FR07-E-03 status 400: expected [ 400 ] to include 200; FR07-E-03 side effect: cart after failed add has exactly X (2): number of lines: expected 2 to deeply equal 1; FR07-E-03 side effect: cart after second add has exactly X (5): number of lines: expected 3 to deeply equal 1 | Bug, nhóm N1 | [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67) (bình luận) |
| FR07-S-03 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng; giỏ không chứa `<script>` (SX-03; SRS mục 9 SEC-04; GĐ-05, GĐ-18) | FR07-S-03 side effect: line X has name of the original product: expected '<script>alert(1)</script>' to deeply equal 'iPhone 15 Pro Max'; FR07-S-03 side effect: cart body does not contain <script>: expected '[{"id":1,"name":"<script>alert(1)</sc…' to not include '<script>' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-S-11 | 200 hoặc 201 và dòng X có `price` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng (P ≥ 2) (SX-11, EC-25; SRS FR-08; GĐ-05, GĐ-18) | FR07-S-11 side effect: line X has price of the original product: expected 1 to deeply equal 30000000 | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |
| FR07-S-12 | 400; không 5xx, body không có stack trace, đường dẫn file (SX-12, EC-38; GĐ-04, GĐ-23) | FR07-S-12 not 5xx, no internal details in body (GĐ-23): expected '<!DOCTYPE html>\n<html lang="en">\n<h…' not to match /SQLITE\ | Bug, nhóm N5 | [#126](https://github.com/angquoc/software-testing-2026-HW02-group/issues/126) (mới) |
| FR07-E-04 | Không 5xx, không lộ lỗi nội bộ. 400 và giỏ không đổi, hoặc 200, 201 và giỏ có X (2), Y (1) (SX-13; `api_specification.md` mục 4.2; GĐ-04, GĐ-05, GĐ-23) | Lúc chạy thử 2026-12-08, gọi tay cùng request thấy giỏ thêm phần tử `null` (không nằm trong report chính thức). FR07-E-04 side effect: cart (accepted) has exactly X (2), Y (1): line Y: expected undefined to be an object; FR07-E-04 side effect: line Y has price of the original product: line Y: expected undefined to be an object | Bug, nhóm N6 | [#127](https://github.com/angquoc/software-testing-2026-HW02-group/issues/127) (mới) |
| FR07-E-05 | 400 và X vẫn 9007199254740991, hoặc 200, 201 và X là 9007199254740993 (so trên body thô) (SX-14; GĐ-28) | Lúc chạy thử 2026-12-08, gọi tay thấy giỏ có 2 dòng `quantity` 9007199254740991 và 2 (không cộng dồn), nên chưa kiểm được chuyện làm tròn (không nằm trong report chính thức). FR07-E-05 side effect (raw body): X is exactly 9007199254740993: expected '[{"id":1,"name":"iPhone 15 Pro Max","…' to match /"quantity"\s*:\s*9007199254740993\b/ | Bug, nhóm N3 | [#70](https://github.com/angquoc/software-testing-2026-HW02-group/issues/70) (bình luận) |
| FR07-E-07 | Giỏ không chứa `13579`, `24680`; user vẫn không gọi được API admin (SX-16; SRS FR-08 (R-09), FR-12 (R-16); GĐ-12) | Phần kiểm quyền bị chặn: Trước request, token của A đã nhận 200 từ `GET /api/admin/users` (lỗi ngoài FR-07, như FR-01 nhóm N5). FR07-E-07 side effect: raw cart body has no 13579 or 24680: expected '[{"id":3,"name":"MacBook Pro M3","pri…' not to match /13579\ | Bug, nhóm N7 | [#128](https://github.com/angquoc/software-testing-2026-HW02-group/issues/128) (mới) |
| FR07-C-04 | 400 hoặc 404, giỏ vẫn rỗng; body đúng SC-04 hoặc SC-05 (SC-04, SC-05, EC-18; GĐ-07, GĐ-27) | FR07-C-04 status 400 or 404: expected [ 400, 404 ] to include 200; FR07-C-04 side effect: cart still empty (200, array of length 0): array: expected [ { id: +0, …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-S-04 | 400; body không lộ lỗi SQL; giỏ vẫn rỗng (SX-04; SRS mục 9 SEC-05; GĐ-04, GĐ-23) | FR07-S-04 status 400: expected [ 400 ] to include 200; FR07-S-04 side effect: cart still empty (200, array of length 0): array: expected [ { id: '1 OR 1=1', …(3) } ] to have a length of +0 but got 1 | Bug, nhóm N1 | [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69) (bình luận) |
| FR07-S-05 | 200 hoặc 201 và dòng X có `name` của sản phẩm gốc, hoặc 400 và giỏ vẫn rỗng; body không lộ lỗi SQL (SX-05; SRS mục 9 SEC-05; GĐ-18, GĐ-23) | FR07-S-05 side effect: line X has name of the original product: expected '\' OR \'1\'=\'1' to deeply equal 'iPhone 15 Pro Max' | Bug, nhóm N2 | [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68) (bình luận) |

Gom theo hiện tượng quan sát được, để bước `bugs` tìm issue cũ và đề xuất issue. Nguyên nhân bên trong hệ thống chưa kiểm (không đọc mã nguồn), chỉ là giả thuyết.

| Nhóm | Test case | Hiện tượng | Căn cứ chính |
|---|---|---|---|
| N1 | D-10 đến D-14, D-26 đến D-33, T-09, E-03, C-04, S-04 (17) | `POST /api/cart` trả 200 với body sai: Thiếu hoặc sai kiểu `id`, `id` không tồn tại, `quantity` âm, 0, thập phân, chuỗi, null, thiếu; body `{}`, `[]`. Giỏ lưu nguyên dòng đó (ví dụ `{"id": null}`, `{}`, `[]`) | R-07, GĐ-04, GĐ-06, GĐ-07 |
| N2 | D-15 đến D-25, S-03, S-05, S-11 (14) | Giỏ lưu `name`, `price` do client gửi (kể cả `<script>`, giá 0, giá âm, giá 1, giá dạng chuỗi). Thiếu `name` hoặc `price` thì dòng trong giỏ thiếu trường đó | R-08, R-09, SEC-04, GĐ-05, GĐ-18 |
| N3 | T-05, E-02, E-05 (3) | Thêm lại sản phẩm đã có thì giỏ có thêm một dòng mới, không cộng `quantity` | R-04, GĐ-08 |
| N4 | T-06, E-01 (2) | `POST /api/checkout` trả 2xx nhưng giỏ vẫn còn hàng | R-10, GĐ-21 |
| N5 | S-12 (1) | Body JSON hỏng: 400 kèm trang HTML có stack trace và đường dẫn `node_modules` trên máy | GĐ-23 |
| N6 | E-04 (1) | `Content-Type: text/plain`: 200, giỏ không có Y | GĐ-04, GĐ-23 |
| N7 | E-07 (1) | Giỏ lưu `total_amount`, `discount` do client gửi | R-09, GĐ-12 |

Ghi chú:

- Không có test case fail do collection hay môi trường. Hai lỗi collection tìm thấy lúc chạy thử đã sửa trước lần chính thức (mục 5).
- E-07: Phần kiểm quyền admin fail với lời nhắn "blocked", vì `GET /api/admin/users` cho user thường vào ngay cả trước request (cùng hiện tượng FR-01 nhóm N5). Đây không phải bằng chứng body giỏ đổi được `role`.
- E-05: Fail theo N3. Chưa kết luận được hệ thống có làm tròn số nguyên lớn hay không.
- Chi tiết sản phẩm `id` 2 trả `price` dạng chuỗi trong khi danh sách trả số: Thuộc API sản phẩm, không thuộc FR-07, không tính vào số liệu dưới đây.

## 4. Số liệu

| Đã chạy | Pass | Fail | Bug |
|---|---|---|---|
| 69 | 30 | 39 | 39 test case fail do hệ thống sai đặc tả, báo ở 8 issue: 5 issue cũ (bình luận), 3 issue mới (#126, #127, #128); xem `bugs/bug_report.md` |

Assertion: 293, fail 60. Request (gồm request phụ): 396.

## 5. Thay đổi collection sau chạy thử

Chạy thử 2026-12-08 (`_try/FR-07_try.json`, `_try/FR-07_try2.json`, không commit). Lần 1: 26 pass, 43 fail, có lỗi collection ở dòng 1 dưới đây. Lần 2 (sau sửa): 30 pass, 39 fail, cùng kết quả từng test case với lần chính thức.

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|
| `postman`, `SETUP Init run and pick products X and Y`, `SETUP Read X and Y from product detail` | Trước: Lấy 2 sản phẩm đầu của danh sách. Sau: Đọc chi tiết từng ứng viên, chọn 2 sản phẩm đầu có chi tiết trả `price` là số ≥ 2 và khớp danh sách; sản phẩm bị bỏ in ra console | Sai | Đặc thù API: `GET /api/products/2` trả `price` dạng chuỗi trong khi danh sách trả số; script để trống `nameY`, `priceY`, nên các test case dùng Y gửi body hỏng hoặc giá 0 | AI phát hiện lúc chạy thử lần 1, sinh viên duyệt sửa; `01_design.md` mục 3 (P, N đọc bằng `GET /api/products/:id`) |
| `postman`, FR07-E-07 | Thêm vào tiền điều kiện: Đo mã trả về khi token của A (chưa gửi `role`) gọi `GET /api/admin/users`. Không phải 401 hoặc 403 thì phần kiểm quyền fail với lời nhắn "blocked", không kết luận về giỏ | Thiếu | Đặc thù API: API admin cho mọi user vào, nên chỉ kiểm sau request thì không tách được lỗi của giỏ với lỗi của API admin | AI phát hiện lúc chạy thử lần 1 (gọi tay bằng user mới chưa gửi `role`), sinh viên duyệt sửa; L-01 |
