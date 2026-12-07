# Quy trình làm bài HW06: API Testing trên EShop

Tài liệu này là quy tắc của dự án. Chỗ skill (mục 8) và tài liệu này khác nhau thì tài liệu này ưu tiên. Phiên làm bài đọc file này trước tiên.

Sinh viên: Nguyễn Thị Ánh Ngọc, MSSV `23120061`. API đã chọn (bảng phân công ở mục 8.1 README repo nhóm `angquoc/software-testing-2026-HW02-group`):

| Pool | Feature | Nhóm endpoint | Thư mục |
|---|---|---|---|
| A | FR-01 Đăng ký tài khoản | `POST /api/register` | `features/A_FR-01_DangKy/` |
| B | FR-07 Giỏ hàng | `GET /api/cart`, `POST /api/cart` | `features/B_FR-07_GioHang/` |
| C | FR-18 Quản lý đơn hàng (admin) | `GET /api/admin/orders`, `PUT /api/admin/orders/:id/status` | `features/C_FR-18_QuanLyDonHang/` |

## 1. Nguyên tắc chung

### 1.1 Oracle và phạm vi được đọc

- Kết quả mong đợi lấy từ đặc tả: `eshop-sut/api_specification.md` và `eshop-sut/README.md` (SRS, gồm SEC-01 đến SEC-07 ở mục 9). Hệ thống làm khác đặc tả là bug, không sửa test cho khớp với hệ thống.
- Thiết kế và sinh test case là hộp đen: Không đọc mã nguồn backend hay frontend của EShop. Danh sách endpoint của từng FR lấy từ mục 8.1 README repo nhóm.
- Chỗ đặc tả không nói rõ (ví dụ mã lỗi, hình dạng response) thì ghi thành giả định hoặc câu hỏi mở, không tự đặt quy tắc. Giả định được dùng làm kết quả mong đợi phải ghi rõ là giả định trong test case.

### 1.2 AI-First, có người kiểm soát (đề §2, §6)

- AI được dẫn qua từng bước ở mục 3. Mỗi lượt chỉ làm một bước, sau đó dừng chờ sinh viên review. Không dùng một prompt chung kiểu "sinh hết test case rồi chạy".
- Đầu vào của AI khi sinh (S0 đến S5) chỉ gồm: Đặc tả và SRS của EShop, slide kỹ thuật của môn (mục 1.5). Không đưa bài HW02, HW04 hay danh sách issue cũ (sinh viên chốt mức A, 07/12/2026): Để bản AI cho thấy đúng AI tự làm được đến đâu. HW02 chỉ dùng lúc audit và extend.
- Output của AI lưu nguyên văn trong `features/<API>/ai_raw/`. Không bao giờ sửa hay ghi đè file trong `ai_raw/`. AI viết lại theo yêu cầu thì lưu file mới đuôi `_v2`, `_v3`; bản viết lại cũng qua tự kiểm, dừng chờ sinh viên duyệt và commit riêng như bản đầu.
- Sinh viên chịu trách nhiệm về bộ test case cuối.

### 1.3 Bằng chứng chạy thật (đề §11)

- Mọi request có header `X-Student-Id: 23120061`, gắn bằng pre-request script ở cấp collection, script này in giá trị ra console. Ảnh Postman Console thấy dòng này do sinh viên chụp.
- Output Newman có hostname `localhost` (backend chạy trên máy sinh viên).
- Lần chạy chính thức do sinh viên tự chạy. AI chỉ chạy thử để gỡ lỗi; report chạy thử ghi vào `_try/` (bị `.gitignore` chặn). AI không tạo, không sửa file trong `reports/`.
- Sơ đồ AI test generator do sinh viên tự quyết thiết kế và tự vẽ.

### 1.4 Phiên điều phối và phiên làm bài

| Phiên | Làm gì |
|---|---|
| Phiên điều phối (`7db6d995`, mở 06/12/2026) | Theo dõi tiến độ, sửa skill và tài liệu này, đề xuất nhãn audit, soạn commit message, xuất prompt log, chạy backend, kiểm phiên làm bài không đọc file bị cấm. Phiên này đã đọc mã backend và danh sách issue, nên không sinh test case |
| Phiên làm bài | Mở mới ở thư mục `HW06`, dùng skill làm S0 đến S5 và bước Postman của từng API. Không sửa skill, không xuất prompt log. Mở phiên mới thì báo session id cho phiên điều phối để thêm vào `tools/export_prompt_log.py` |

### 1.5 Phiên làm bài được đọc và không được đọc

| Được đọc | Không được đọc |
|---|---|
| Đề `2026.HW06.API Testing_En.pdf`, file này, `README.md`, file của skill | `CHECKLIST.md`, `_NOTES.md`, `prompt_log.*`, file `.jsonl` trong `~/.claude/projects/` |
| `eshop-sut/README.md` (SRS), `eshop-sut/api_specification.md` | Mã nguồn `eshop-sut/backend/`, `frontend-web/`, `frontend-admin/`, `frontend-mobile/` |
| Mục 8 README repo nhóm (bản local `HW02/HW02_group/README.md`) | GitHub Issues của repo nhóm (cho tới bước `bugs`) |
| Slide: `S04_Domain Testing`, `S06.1_State Transition Tesing`, `S11.1_Security Testing`, `EN.API Testing (Redesigned)`, `EN.Test_Cases_AI_First` | Thư mục `HW02/`, `HW04/`, `HW05/` (bài cũ), `HW06_chon_feature/` |
| File trong thư mục của API đang làm. Thư mục API khác chỉ được đọc từ bước `postman` (dùng lại request chuẩn bị dữ liệu) | Thư mục API khác trong lúc làm S0 đến S5 |

Từ bước `bugs`, phiên làm bài được đọc Issues của repo nhóm để tìm issue trùng.

## 2. Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `features/<API>/ai_raw/` | Bản AI nguyên văn: `s0_spec.md`, `s1_domain.md`, `s2_state.md`, `s3_security.md`, `s4_schema.md`, `s5_testcases.md`, `postman.md` (đầu file, bảng ánh xạ test case và request), `collection.json` (JSON thuần, folder của API) |
| `features/<API>/survey/` | Ảnh khảo sát S0: Sinh viên gọi thử mỗi endpoint một lần trong Postman |
| `features/<API>/01_design.md` | Bản duyệt S0 đến S4, bảng "Thay đổi so với bản AI" |
| `features/<API>/02_audit.md` | Audit từng test case AI sinh (mục 4.2) |
| `features/<API>/03_extend.md` | Test case tự thêm, vì sao AI bỏ sót (mục 4.3) |
| `features/<API>/04_results.md` | Kết quả chạy từng test case, link Newman report, bug |
| `postman/` | Collection v2.1 JSON, environment, file dữ liệu cho chạy data-driven (`data/`) |
| `reports/newman/` | Newman HTML report của lần chạy chính thức; `reports/screenshots/` ảnh Postman Console, Collection Runner |
| `testcases/` | Excel test case và test summary, sinh bằng script từ các file Markdown |
| `ci/`, `.github/workflows/` | CI/CD report và workflow GitHub Actions |
| `generator/` | Sơ đồ tự vẽ và pseudocode của AI test generator |
| `bugs/` | `bug_report.md`, ảnh trang Issues |

## 3. Các bước của một API

| Bước | Ai làm | Nội dung | File |
|---|---|---|---|
| S0 `spec` | AI, rồi sinh viên | AI trích nguyên văn đặc tả của FR: Endpoint, tham số, response đã định nghĩa, SEC liên quan, chỗ đặc tả không nói. Sinh viên gọi thử mỗi endpoint một lần trong Postman và chụp ảnh (khảo sát, không phải oracle) | `ai_raw/s0_spec.md`, `survey/` |
| S1 `domain` | AI | Phân hoạch miền và giá trị biên theo S04 cho mọi tham số: Biến input và output, lớp hợp lệ và không hợp lệ, biên | `ai_raw/s1_domain.md` |
| S2 `state` | AI | Mô hình trạng thái theo S06.1: Sơ đồ Mermaid, bảng mọi cặp trạng thái và sự kiện (kể cả cặp không hợp lệ), mục tiêu phủ mọi lần chuyển (0-switch) | `ai_raw/s2_state.md` |
| S3 `security` | AI | Ma trận endpoint × SEC-01 đến SEC-07 × mục OWASP API Top 10 (2023) áp dụng được (BOLA/IDOR, xác thực, leo quyền, gửi kèm trường cấm, injection) | `ai_raw/s3_security.md` |
| S4 `schema` | AI | JSON Schema mong đợi cho mỗi endpoint và mã response, chỉ lấy từ đặc tả; chỗ đặc tả không nói ghi rõ giả định | `ai_raw/s4_schema.md` |
| S5 `gen` | AI | Sinh ít nhất 35 test case từ S1 đến S4, mỗi test case truy vết về lớp, biên, cặp chuyển, SEC hoặc schema | `ai_raw/s5_testcases.md` |
| Duyệt S0 đến S4 | Sinh viên | Chỉ sửa chỗ sai, ghi vào bảng "Thay đổi so với bản AI" | `01_design.md` |
| `audit` | Phiên điều phối đề xuất, sinh viên chốt | Nhãn VALID / INVALID / INCOMPLETE từng test case AI sinh, lý do, bản sửa | `02_audit.md` |
| `extend` | Sinh viên | Ít nhất 5 test case AI bỏ sót, ưu tiên bảo mật và chuyển trạng thái, kèm vì sao AI bỏ sót | `03_extend.md` |
| `postman` | AI, rồi sinh viên | AI sinh collection v2.1 JSON từ bộ test case cuối (đã audit và extend). Sinh viên import vào Postman, chạy thử, sửa, export lại vào `postman/` | `ai_raw/postman.md`, `ai_raw/collection.json`, `postman/` |
| `run` | Sinh viên | Restart backend, chạy Newman chính thức, chụp Postman Console. AI tóm tắt kết quả từ report JSON | `reports/newman/`, `04_results.md` |
| `bugs` | Sinh viên, AI soạn nháp | Issue có ảnh theo mục 8.4 README repo nhóm | `bugs/` |

Thứ tự: FR-01, FR-07, FR-18. Sau 3 API: Danh sách tính năng Postman, CI/CD, Excel, báo cáo.

### 3.1 Mã và cột của test case

- Mã: `FR01-D-01` (Domain), `FR01-T-01` (Transition, chuyển trạng thái), `FR01-S-01` (Security), `FR01-C-01` (Contract, schema). Test case tự thêm: `FR01-E-01`. Mã không đổi sau khi audit; test case bị loại vẫn giữ mã trong `02_audit.md`.
- Cột: Mã | Tiêu đề (hành động + chức năng + điều kiện) | Nhóm | Truy vết (lớp, biên, cặp chuyển, SEC, schema) | Tiền điều kiện | Request (method, path, header, body) | Kết quả mong đợi (status, body, schema, tác dụng phụ) | Căn cứ (câu đặc tả hoặc giả định).

## 4. Review

### 4.1 Bảng "Thay đổi so với bản AI" (`01_design.md`)

| Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ |
|---|---|---|---|---|

- Loại: `Sai` (trái đặc tả), `Thiếu` (đặc tả có mà AI không đưa), `Thừa` (AI tự đặt quy tắc, trùng lặp), `Mơ hồ` (không kiểm chứng được), `Quyết định của SV` (AI không sai, sinh viên chọn khác).
- Vì sao AI sai / bỏ sót (đề §6.3): `Prompt`, `Giới hạn model`, `Đặc thù API`, kèm giải thích ngắn.

### 4.2 Audit (`02_audit.md`)

| Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa |
|---|---|---|---|---|---|---|---|

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc không có trong đặc tả, trùng test case khác, hoặc không thực hiện được với API. Sửa lại hoặc loại, ghi rõ.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu cụ thể, assertion (status, body, schema, tác dụng phụ) hoặc truy vết. Bổ sung.
- Cột "AI đề xuất" do phiên điều phối điền, chỉ dựa trên đặc tả, SRS và HW02 (không dựa trên mã backend). Sinh viên duyệt từng dòng; chỗ đổi nhãn ghi lý do ở cột "Lý do SV". Cuối file có bảng đếm: Số VALID, INVALID, INCOMPLETE, số dòng sinh viên đổi nhãn.

### 4.3 Extend (`03_extend.md`)

Mỗi test case tự thêm có đủ cột như mục 3.1, cộng cột "Vì sao AI bỏ sót" (`Prompt`, `Giới hạn model`, `Đặc thù API`, kèm giải thích) và cột "Nguồn ý tưởng" (ví dụ HW02, OWASP, đọc kỹ SRS).

## 5. Postman và Newman

- Collection: `postman/23120061_HW06_EShop.postman_collection.json`, định dạng v2.1. Mỗi API một folder; tên request bắt đầu bằng mã test case. Không nối thư mục HW06 vào Local View của Postman (Local View lưu v3 YAML, Newman không chạy được).
- Pre-request script cấp collection: Gắn `X-Student-Id` từ biến collection `studentId` = `23120061` và in ra console.
- Environment: `postman/local.postman_environment.json` có `baseUrl` = `http://localhost:3000` và tài khoản mặc định của SRS.
- Mỗi lượt chạy tự tạo dữ liệu: Email có timestamp, đơn hàng tạo qua giỏ hàng và thanh toán, đăng nhập admin để đổi trạng thái đơn. Không phụ thuộc dữ liệu còn sót từ lần chạy trước.
- Test kiểm status, body, schema (`pm.response.to.have.jsonSchema`) và tác dụng phụ (gọi lại API để đọc trạng thái). Test fail khi hệ thống sai đặc tả là đúng.
- Tên report (chốt ở bước `postman` của FR-01, CH-postman-01 phương án a, 07/12/2026): Mỗi feature một report, chạy riêng folder của feature bằng `--folder`. HTML và JSON: `reports/newman/FR-01_run.html`, `reports/newman/FR-01_run.json`; FR-07, FR-18 theo cùng mẫu `FR-xx_run`.
- Chạy thử (AI hoặc sinh viên): Report ghi vào `_try/` (bị `.gitignore` chặn), ví dụ `npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "<folder>" -r cli,json --reporter-json-export _try/FR-xx_try.json`.
- Chạy chính thức (sinh viên): Restart backend, rồi `npx newman run postman/23120061_HW06_EShop.postman_collection.json -e postman/local.postman_environment.json --folder "<folder>" -r cli,htmlextra,json --reporter-htmlextra-export reports/newman/FR-xx_run.html --reporter-htmlextra-logs --reporter-json-export reports/newman/FR-xx_run.json`.
- Restart backend xóa DB và giỏ hàng (giỏ nằm trong RAM). Chạy chính thức từng feature một; trong lúc chạy, không chạy thử feature khác.

## 6. Môi trường

| Thành phần | Giá trị |
|---|---|
| Hệ thống | EShop backend, `D:\Dang\Test\Homeworks\eshop-sut\backend`, commit `85af3ba`, `http://localhost:3000` (cổng ghi cứng trong mã) |
| Node | 24.11.0 |
| Newman | 6.2.3, `newman-reporter-htmlextra` 1.23.1 (cài trong `node_modules/` của repo) |
| Postman | x64 12.39.6, workspace cloud "Nguyễn Thị Ánh Ngọc's Workspace" |
| Tài khoản | Admin `admin@eshop.com` / `Admin123!`; user `test@eshop.com` / `Test1234!` |

- Bật backend: `cd eshop-sut/backend && node server.js`. Mỗi lần khởi động, DB bị xóa và seed lại (2 tài khoản, 3 danh mục, 5 sản phẩm, 4 mã giảm giá, 0 đơn hàng); giỏ hàng nằm trong RAM nên mất khi restart.
- Trước mỗi lần chạy chính thức: Restart backend.
- Các điểm khác về môi trường: Mục 7.5 và 8.5 README repo nhóm.

## 7. Commit

Định dạng theo mục 3 và 8.3 README repo nhóm: `[<phạm vi>][<bước>] <Verb> <nội dung>`, tiếng Anh, động từ mệnh lệnh, không dấu chấm cuối. Bản AI thêm đuôi `(AI draft)`. Phạm vi: `A-FR01`, `B-FR07`, `C-FR18`.

| Bước | Commit |
|---|---|
| S0 đến S5 | Mỗi bước một commit bản AI, ví dụ `[A-FR01][gen] Add AI domain partitions (AI draft)`; rồi `[A-FR01][gen] Review AI design steps S0 to S4` |
| `audit` | `[A-FR01][audit] Label and correct AI test cases` |
| `extend` | `[A-FR01][extend] Add test cases the AI missed` |
| `postman` | `[A-FR01][run] Add AI-generated Postman requests (AI draft)`, rồi `[A-FR01][run] Review Postman requests after trial run` |
| `run` | `[A-FR01][run] Add official Newman run and HTML report` |
| `bugs` | `[A-FR01][bugs] Report bugs found by API tests` |
| Skill | `[skill] <Verb> ...` |

Mỗi commit một việc. AI đưa message, sinh viên duyệt rồi mới commit.

## 8. Agent Skill

Skill `api-test-generator`, viết trước khi làm 3 API (D5). Bản nộp ở `skills/api-test-generator/`; bản Claude Code nạp ở `.claude/skills/api-test-generator/` (bị `.git/info/exclude` chặn). Sửa skill thì sửa ở `skills/` (phiên điều phối) rồi chép sang `.claude/skills/`.

| Thành phần | Nội dung |
|---|---|
| `SKILL.md` | Bước 0 xác định ngữ cảnh và bước hiện tại, quy tắc cứng, vòng lặp mỗi bước, điểm dừng chờ sinh viên |
| `references/rules.md` | Quy tắc chung, mã mục thiết kế (`EP`, `R`, `V`, `EC`, `BV`, `ST`, `EV`, `TR`, `IT`, `SX`, `SC`), quyết định G1 đến G7 |
| `references/step-*.md` | Hướng dẫn từng bước ở mục 3, có mục "Hỏi trước khi viết" |
| `references/lessons.md` | Checklist tự kiểm; mục "Rút từ lần làm thật" ghi bài học chung sau audit mỗi API (G6) |
| `references/postman-patterns.md` | Mẫu collection, `X-Student-Id`, schema, nối biến, lệnh Newman; đã chạy trên Newman 6.2.3 với server giả |
| `scripts/check_tc.py` | Kiểm cấu trúc và độ phủ (G4): `format`, `coverage`, `audit`, `extend`, `changes`, `collection` |
| `scripts/summarize_newman.py` | Bảng kết quả theo mã test case từ report JSON của Newman |
| `assets/templates/` | Mẫu đầu file `ai_raw/`, bảng test case, bảng thay đổi, audit, extend, kết quả |

Quyết định thiết kế (sinh viên chốt 07/12/2026, chi tiết ở `references/rules.md` mục 12):

| Mã | Chốt |
|---|---|
| G1 | Đầu vào: Đọc thẳng `api_specification.md` và SRS (Markdown), không qua OpenAPI |
| G2 | Mỗi lần chạy cho một FR (một nhóm endpoint) |
| G3 | Domain: Biên 3 giá trị theo slide S04. State: Mọi lần chuyển hợp lệ (0-switch) cộng mọi cặp không hợp lệ trong bảng trạng thái. Security: Ma trận endpoint × (SEC-01 đến SEC-07 cộng mục OWASP API Top 10 (2023) liên quan), mỗi ô áp dụng được ít nhất 1 test case, ô không áp dụng ghi lý do (khớp bước S3 ở mục 3). Schema: Mỗi endpoint × mỗi mã response |
| G4 | Script kiểm cấu trúc cộng độ phủ, in % phủ từng kỹ thuật |
| G5 | Đầu ra: Bảng test case Markdown cộng collection Postman v2.1; Excel sinh bằng script ngoài generator |
| G6 | Sau audit mỗi API ghi bài học chung vào skill; bản AI của API sau ghi rõ đã dùng bài học nào (report nói rõ không còn "AI thuần") |
| G7 | Agent Skill của Claude Code, kèm script Python |

Sơ đồ generator (`generator/`) do sinh viên tự vẽ; pseudocode ở `generator/pseudocode.md`.

## 9. Định dạng văn bản

- Tiếng Việt; tên request, tên biến, commit bằng tiếng Anh.
- Không dùng dấu `—`, `–` và `·`; chữ đầu sau dấu `:` viết hoa (trừ code, tên label, đường dẫn, giờ).
- Mọi file Markdown nộp bài có bản PDF (`python tools/md_to_pdf.py`).

## 10. Quyết định đã chốt

| Mã | Quyết định | Chốt |
|---|---|---|
| D1 | Sinh test case ở phiên làm bài riêng, không ở phiên điều phối | 07/12/2026 |
| D2 | Đầu vào của AI khi sinh: Mức A (đặc tả, SRS, slide); không đưa HW02, HW04, issue cũ | 07/12/2026 |
| D3 | Audit: Phiên điều phối đề xuất nhãn, sinh viên duyệt từng dòng | 07/12/2026 |
| D4 | Collection tự tạo dữ liệu mỗi lượt chạy; restart backend trước lần chạy chính thức | 07/12/2026 |
| D5 | Viết Agent Skill trước, dùng skill làm 3 API | 07/12/2026 |
