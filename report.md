# HW06-AI: API Testing trên EShop

| | |
|---|---|
| Sinh viên | Nguyễn Thị Ánh Ngọc |
| MSSV | 23120061 |
| API đã chọn | FR-01 Đăng ký (Pool A), FR-07 Giỏ hàng (Pool B), FR-18 Quản lý đơn hàng admin (Pool C) |
| Bloom-AI | G9.2 (Apply), G9.3 (Analyse), G9.4 (Collaborate), G9.5 (Create) |
| SUT | [EShop](https://github.com/ttbhanh/eshop-sut), backend API `http://localhost:3000`, commit `85af3ba` |
| Công cụ kiểm thử | Postman (ứng dụng desktop), Newman 6.2.3, newman-reporter-htmlextra 1.23.1, Node.js 24.11.0, GitHub Actions |
| Công cụ AI | Claude Code (Anthropic, claude-opus-5-5), dùng Agent Skill `api-test-generator` |
| Repo bài làm | https://github.com/angquoc/software-testing-2026-HW06 |
| Repo nhóm (GitHub Issues) | https://github.com/angquoc/software-testing-2026-HW02-group |
| Test Summary, Self-Assessment | [`README.md`](README.md) |

> Báo cáo này là bản tổng hợp. Chi tiết từng API nằm ở `features/<API>/`: Bản gốc của AI (`ai_raw/`), thiết kế đã duyệt (`01_design.md`), audit (`02_audit.md`), test case tự thêm (`03_extend.md`), kết quả chạy (`04_results.md`). Các đường dẫn bên dưới tính từ thư mục gốc của repo.

## Mục lục

- [1. Cách làm](#1-cách-làm)
- [2. Kết quả từng API](#2-kết-quả-từng-api)
  - [2.1 FR-01 Đăng ký](#21-fr-01-đăng-ký)
  - [2.2 FR-07 Giỏ hàng](#22-fr-07-giỏ-hàng)
  - [2.3 FR-18 Quản lý đơn hàng (admin)](#23-fr-18-quản-lý-đơn-hàng-admin)
- [3. Bug](#3-bug)
- [4. Tính năng Postman](#4-tính-năng-postman)
- [5. CI/CD](#5-cicd)
- [6. Agent Skill (G9.5)](#6-agent-skill-g95)
- [7. Test Summary](#7-test-summary)
- [AI Critique](#ai-critique)
- [Mandatory Disclosure](#mandatory-disclosure)
- [Self-Assessment](#self-assessment)
- [Appendix A: Prompt log](#appendix-a-prompt-log)
- [Appendix B: AI Audit Report](#appendix-b-ai-audit-report)

---

## 1. Cách làm

### 1.1 Ba API

Phân công trong nhóm ở mục 8.1 README repo nhóm, không trùng bộ ba với thành viên khác.

| Pool | Feature | Endpoint | Vì sao chọn |
|---|---|---|---|
| A | FR-01 Đăng ký tài khoản | `POST /api/register` | Nhiều tham số có ràng buộc (email, mật khẩu mạnh, email duy nhất), hợp với phân hoạch miền và giá trị biên |
| B | FR-07 Giỏ hàng | `GET /api/cart`, `POST /api/cart` | Có trạng thái giỏ (rỗng, có hàng, sau thanh toán), dữ liệu client gửi lên (`price`, `name`) dễ bị tin nhầm |
| C | FR-18 Quản lý đơn hàng (admin) | `GET /api/admin/orders`, `PUT /api/admin/orders/:id/status` | Máy trạng thái đơn hàng FR-10 và phân quyền admin |

### 1.2 Quy trình

Quy trình đầy đủ ở [`WORKFLOW.md`](WORKFLOW.md). Mỗi API đi qua các bước của Agent Skill `api-test-generator` (mục 6):

| Bước | Việc | Ai làm | File |
|---|---|---|---|
| S0 | Trích đặc tả thành danh sách endpoint (`EP`), yêu cầu (`R`), giả định (`GĐ`) và câu hỏi mở | AI sinh, SV trả lời câu hỏi | `ai_raw/s0_spec.md` |
| S1 | Phân hoạch miền và giá trị biên theo slide S04 | AI sinh, SV duyệt | `ai_raw/s1_domain.md` |
| S2 | Mô hình trạng thái: Mọi lần chuyển hợp lệ và mọi cặp không hợp lệ theo S06.1 | AI sinh, SV duyệt | `ai_raw/s2_state.md` |
| S3 | Ma trận endpoint × (SEC-01 đến SEC-07 cộng OWASP API Top 10) | AI sinh, SV duyệt | `ai_raw/s3_security.md` |
| S4 | JSON Schema mong đợi cho mỗi endpoint × mã response | AI sinh, SV duyệt | `ai_raw/s4_schema.md` |
| S5 | Sinh test case, mỗi test case truy vết về mục thiết kế | AI sinh | `ai_raw/s5_testcases.md` |
| review | Gom S0 đến S4 đã duyệt, ghi bảng "Thay đổi so với bản AI" | SV | `01_design.md` |
| audit | Gán nhãn VALID / INVALID / INCOMPLETE và sửa | Phiên điều phối đề xuất, SV chốt từng dòng | `02_audit.md` |
| extend | Test case AI bỏ sót, kèm "Vì sao AI bỏ sót" | SV nêu ý, AI viết | `03_extend.md` |
| postman | Collection Postman v2.1, chạy thử, sửa lỗi của chính collection | AI sinh, SV duyệt | `postman/` |
| run | Restart backend, chạy Newman chính thức, phân loại fail | SV chạy | `04_results.md`, `reports/newman/` |
| bugs | Soạn issue, SV duyệt và chụp ảnh, đăng lên Issues repo nhóm | AI soạn, SV duyệt | `bugs/bug_report.md` |

Mỗi bước dừng chờ sinh viên duyệt, rồi commit riêng (bản AI có đuôi `(AI draft)`). Bản AI giữ nguyên trong `ai_raw/`; mọi chỗ sửa ghi ở bảng thay đổi.

Bài làm chạy trên 4 phiên Claude Code (Appendix A):

- Phiên điều phối: Phân tích đề, viết skill, đề xuất nhãn audit, kiểm từng phiên, restart backend, các phần chung (Postman, CI/CD, Excel, báo cáo).
- Ba phiên làm bài, mỗi API một phiên. Phiên làm bài không đọc ghi chú của phiên điều phối, mã nguồn backend, thư mục API khác hay bài HW cũ (WORKFLOW mục 1.5), để test case chỉ dựa vào đặc tả.

Các quyết định chung (WORKFLOW mục 10):

| Mã | Quyết định |
|---|---|
| D1 | Sinh test case ở phiên làm bài riêng, không ở phiên điều phối |
| D2 | Đầu vào của AI khi sinh: Đặc tả, SRS, slide; không đưa HW02, HW04, issue cũ |
| D3 | Audit: Phiên điều phối đề xuất nhãn, sinh viên duyệt từng dòng |
| D4 | Collection tự tạo dữ liệu mỗi lượt chạy; restart backend trước lần chạy chính thức |
| D5 | Viết Agent Skill trước, dùng skill làm 3 API |

### 1.3 Nguyên tắc

- Oracle là `api_specification.md` và SRS (README của SUT). Chỗ đặc tả không nói thì ghi thành giả định `GĐ` có mã, sinh viên chốt.
- Chỉ gọi `localhost:3000`. Mọi request mang header `X-Student-Id: 23120061`, gắn bằng pre-request script cấp collection ([ảnh Console](reports/screenshots/postman_console_x_student_id.png)).
- Lần chạy chính thức do sinh viên chạy ngay sau khi restart backend. Report của lần chạy chính thức không sửa sau đó.
- Chạy thử chỉ để sửa lỗi của chính collection, không nới kết quả mong đợi.

### 1.4 Môi trường

| Mục | Giá trị |
|---|---|
| Máy | Windows 11, Node.js 24.11.0 |
| SUT | `ttbhanh/eshop-sut` commit `85af3ba`, `node server.js` ở thư mục `backend`, SQLite seed lại mỗi lần khởi động |
| Postman | Ứng dụng desktop, workspace cá nhân, gói miễn phí |
| Newman | 6.2.3, reporter `cli`, `htmlextra`, `json` (cài bằng `npm ci` từ `package.json` của repo) |

---

## 2. Kết quả từng API

Số liệu lấy bằng `check_tc.py` (`changes`, `audit`, `coverage --final`) và report JSON của Newman, không đếm tay. Bảng tổng ở mục 7.

### 2.1 FR-01 Đăng ký

| Bước | Kết quả |
|---|---|
| Sinh | 63 test case: 43 Domain, 8 Transition, 10 Security, 2 Contract ([`ai_raw/s5_testcases.md`](features/A_FR-01_DangKy/ai_raw/s5_testcases.md)) |
| Review | Sinh viên giữ nguyên S0 đến S4, chọn phương án AI đề xuất cho mọi câu hỏi. Bảng thay đổi có 3 dòng loại Thiếu, đều thêm ở bước extend (EC-51, EC-52 cùng GĐ-15, SX-12) |
| Audit | 62 VALID, 0 INVALID, 1 INCOMPLETE (FR01-T-02) ([`02_audit.md`](features/A_FR-01_DangKy/02_audit.md)) |
| Extend | 5 test case: E-01 đăng ký lại email của tài khoản đã bị xóa, E-02 hai request đồng thời cùng email, E-03 gửi kèm `passwordHash` và `createdAt`, E-04 email có khoảng trắng đầu cuối, E-05 mật khẩu có dấu cách ([`03_extend.md`](features/A_FR-01_DangKy/03_extend.md)) |
| Chạy chính thức | 07/12/2026 21:24. 68 test case: 23 pass, 45 fail. 278 assertion, 73 fail ([HTML](reports/newman/FR-01_run.html), [`04_results.md`](features/A_FR-01_DangKy/04_results.md)) |
| Bug | 45 fail đều do hệ thống. 2 issue mới (#124, #125), bình luận vào 7 issue cũ |

AI sai gì:

- FR01-T-02 kiểm "tài khoản mới không phải admin" chỉ bằng trường `role` của `GET /api/admin/users`, trường mà đặc tả không nêu. Thiếu trường thì kiểm phủ định luôn qua. FR01-S-04 có cách kiểm không phụ thuộc tên trường, nhưng AI không áp lại cho T-02. Rút thành bài học L-01.
- GĐ-09 tự thu hẹp ký tự mật khẩu về chữ, số và 7 ký tự đặc biệt, trong khi R-04 không cấm ký tự khác. Sinh viên đã duyệt GĐ-09 ở review, đến extend mới thấy (E-05).
- AI chỉ làm 0-switch, chỉ thử 3 thuộc tính phổ biến (`role`, `isAdmin`, `id`) và chỉ mô hình hóa request tuần tự, nên bỏ sót E-01, E-02, E-03.
- Sau chạy thử, kiểm phủ định của FR01-D-19 tìm theo `email` không bao giờ thấy bản ghi vì hệ thống lưu email kiểu mảng thành `"[object Object]"`. Đổi sang tìm theo `name` (`f4dd272`).

Điểm làm tốt: Giá trị biên đúng từng ký tự, mỗi mật khẩu sai chỉ vi phạm một điều kiện, có tính tới ngưỡng khóa đăng nhập của FR-02 khi kiểm tác dụng phụ.

### 2.2 FR-07 Giỏ hàng

| Bước | Kết quả |
|---|---|
| Sinh | 60 test case: 33 Domain, 9 Transition, 14 Security, 4 Contract |
| Review | Bảng thay đổi 15 dòng: Thiếu (mảng rỗng `[]`, điều kiện giá P ≥ 2, `Content-Type`, bước xác nhận cách đọc giỏ), Mơ hồ (kiểm "không có dòng X" phụ thuộc cấu trúc body), Quyết định của SV (không tin cả `name` lẫn `price` client gửi; SQL injection chạy cuối folder) ([`01_design.md`](features/B_FR-07_GioHang/01_design.md) mục 7) |
| Audit | 49 VALID, 0 INVALID, 11 INCOMPLETE ([`02_audit.md`](features/B_FR-07_GioHang/02_audit.md)) |
| Extend | 9 test case: 3 Transition (thêm lại sản phẩm đã thanh toán, cộng dồn đúng dòng khi giỏ nhiều dòng, thêm hợp lệ sau lần thêm lỗi), 6 Security (`Content-Type: text/plain`, số lượng vượt 2^53 - 1, SQL injection ở query `user_id`, gửi kèm `total_amount`, `discount`, `role`, `PUT` và `DELETE /api/cart`) |
| Chạy chính thức | 08/12/2026 01:03. 69 test case: 30 pass, 39 fail. 293 assertion, 60 fail ([HTML](reports/newman/FR-07_run.html), [`04_results.md`](features/B_FR-07_GioHang/04_results.md)) |
| Bug | 39 fail đều do hệ thống. 3 issue mới (#126 đến #128, hai issue chỉ test case tự thêm tìm ra), bình luận vào 5 issue cũ |

AI sai gì:

- 11 INCOMPLETE đều cùng một gốc: Kiểm phủ định qua rỗng. Ví dụ "giỏ của user B không có dòng X" trong khi giỏ B rỗng, hoặc "body lỗi không có dòng X". Nếu đọc sai cấu trúc body thì các kiểm này vẫn qua. Rút thành bài học L-03: Đối tượng được đọc phải có sẵn một mục đã biết, khẳng định thấy mục đó rồi mới khẳng định không có mục kia.
- Chỉ 2 trên 60 test case ghi header `Content-Type: application/json`. Rút thành L-02.
- Phiên FR-07 chỉ đọc `lessons.md` lúc mở phiên. Bản S5 tạo khi L-01 đã có trong skill nhưng không áp. Phiên điều phối phát hiện khi xuất prompt log; skill được sửa để bắt đọc lại bài học trước mỗi bước (`54a3114`).
- Sau chạy thử: Script lấy 2 sản phẩm đầu danh sách, nhưng `GET /api/products/2` trả `price` dạng chuỗi nên tiền điều kiện hỏng. Đổi sang đọc chi tiết và chọn sản phẩm có giá là số.

### 2.3 FR-18 Quản lý đơn hàng (admin)

| Bước | Kết quả |
|---|---|
| Sinh | 92 test case: 35 Domain, 25 Transition, 23 Security, 9 Contract. Sinh khi skill đã có L-01 đến L-03 |
| Review | S0 viết lại thành `s0_spec_v2.md` sau khi sinh viên chỉ ra 3 chỗ sai. Bảng thay đổi 18 dòng, gồm 2 dòng đổi giả định sau lần chạy chính thức (dưới đây) ([`01_design.md`](features/C_FR-18_QuanLyDonHang/01_design.md) mục 9) |
| Audit | Lúc chốt (08/12 00:40): 91 VALID, 1 INCOMPLETE (FR18-S-21). Sau khi đổi giả định: 82 VALID, 9 INVALID có bản sửa, 1 INCOMPLETE ([`02_audit.md`](features/C_FR-18_QuanLyDonHang/02_audit.md)) |
| Extend | 7 test case: 4 Security (trường `created_at`, `user_name` có thật trong đơn; khóa `status` lặp; header `Content-Type` của response; token ký bằng khóa bí mật yếu), 3 Transition (admin xác nhận đơn user đã hủy; chủ đơn thấy trạng thái mới; hủy đơn đã giao sau trọn vòng đời) |
| Chạy chính thức | 08/12/2026 10:39. 99 test case: 79 pass, 20 fail. 406 assertion, 27 fail ([HTML](reports/newman/FR-18_run.html), [`04_results.md`](features/C_FR-18_QuanLyDonHang/04_results.md)) |
| Bug | 10 fail do hệ thống, 4 issue mới (#129 đến #132). 10 fail là test sai, không báo |

AI sai gì:

- S0: Dòng "Đã sửa trước khi giao" khai đã thêm trường hợp `Content-Type` sai vào GĐ-07, nhưng GĐ-07 không có. GĐ-06 bỏ sót `id` = 0 dù câu hỏi CH-spec-05 có nêu. Chưa nói rõ đọc lại trạng thái đơn bằng API nào.
- P-01 chép sản phẩm `id` 1 "Sản phẩm A" giá 100000 từ body mẫu của đặc tả, 76 test case phụ thuộc vào nó. Đổi sang đọc `GET /api/products` ở bước `postman`. Rút thành L-04.
- FR18-S-21 không áp thay đổi SX-21 của bước duyệt. Khi sửa SX-22, cả AI lẫn sinh viên đều bỏ sót SX-21 cùng kiểu. Rút thành L-05.
- Sau chạy thử: Khối helper `H` khai ở pre-request không sang được script test trong Newman; 14 request admin thiếu header token (`d284f03`).

Đổi giả định sau lần chạy chính thức. Phần này cần nói rõ vì kết quả mong đợi đã đổi sau khi thấy hệ thống trả gì:

- GĐ-16: Ở CH-spec-06, AI đọc câu R-13 ("Chỉ Admin mới được thao tác") thành một lần chuyển mới `shipping` → `canceled`, trái với sơ đồ trạng thái FR-10. Sinh viên đồng ý theo ở S0. Khi hệ thống trả `400`, sinh viên đọc lại sơ đồ và sửa GĐ-16: Lần chuyển đó không hợp lệ. FR18-T-06 thành test sai.
- GĐ-03: Đặc tả không nêu mã cho token sai định dạng hay sai chữ ký. AI chốt chỉ nhận `401`; hệ thống trả `403`. Sinh viên nới thành `401` hoặc `403`, vì `403` vẫn chặn truy cập và đặc tả không quy định mã. 9 test case thành test sai. Đây là sửa kỳ vọng theo hệ thống, nên được ghi riêng ở đây và ở Appendix B.
- Sửa ở `fd4c367`; lần đầu chỉ sửa `01_design.md` và `04_results.md`, phiên điều phối thấy `coverage --final` báo 2 ERROR, phiên FR-18 đồng bộ nốt audit, extend, collection ở `a475c5b`. Rút thành L-06. `04_results.md` giữ nguyên số của lần chạy chính thức.

Bằng chứng bài học có tác dụng (G6): FR-07 sinh khi chưa có bài học, audit ra 11 INCOMPLETE do kiểm phủ định qua rỗng. FR-18 sinh khi đã có L-01 đến L-03, phiên FR-18 tự áp L-01 vào GĐ-04 và GĐ-14, audit chỉ còn 1 INCOMPLETE.

---

## 3. Bug

Chi tiết ở [`bugs/bug_report.md`](bugs/bug_report.md). Issue đăng trên repo nhóm, lọc theo label `hw: HW06`, mỗi issue có ảnh. Ảnh trang Issues: [`bugs/issues_HW06.png`](bugs/issues_HW06.png).

| Issue | Feature | Tóm tắt | Severity | Test case tự thêm tìm ra |
|---|---|---|---|---|
| [#124](https://github.com/angquoc/software-testing-2026-HW02-group/issues/124) | FR-01 | Body form trả 500, JSON hỏng trả 400, cả hai trả trang lỗi HTML có stack trace | Medium | |
| [#125](https://github.com/angquoc/software-testing-2026-HW02-group/issues/125) | FR-19 | `GET /api/admin/users` cho user thường xem danh sách người dùng | Critical | |
| [#126](https://github.com/angquoc/software-testing-2026-HW02-group/issues/126) | FR-07 | `POST /api/cart`: JSON hỏng trả trang lỗi HTML có stack trace | Medium | |
| [#127](https://github.com/angquoc/software-testing-2026-HW02-group/issues/127) | FR-07 | Body gửi với `Content-Type: text/plain` vẫn thêm phần tử `null` vào giỏ | Medium | FR07-E-04 |
| [#128](https://github.com/angquoc/software-testing-2026-HW02-group/issues/128) | FR-07 | Giỏ lưu nguyên trường lạ client gửi (`total_amount`, `discount`, `role`) | Medium | FR07-E-07 |
| [#129](https://github.com/angquoc/software-testing-2026-HW02-group/issues/129) | FR-18 | User thường đọc mọi đơn và đổi trạng thái đơn người khác | Critical | |
| [#130](https://github.com/angquoc/software-testing-2026-HW02-group/issues/130) | FR-11 | `GET /api/orders/:id`: User đọc được đơn của người khác (BOLA) | High | |
| [#131](https://github.com/angquoc/software-testing-2026-HW02-group/issues/131) | FR-18 | Đơn `canceled` chuyển được sang `delivered` | High | |
| [#132](https://github.com/angquoc/software-testing-2026-HW02-group/issues/132) | FR-18 | Body sai JSON hoặc `Content-Type` sai trả 500 và trang lỗi HTML | Medium | |

Bug đã có issue từ bài trước thì bình luận thêm bằng chứng vào issue cũ, không tạo mới: FR-01 bình luận vào #44 đến #49 và #121 (E-02, E-03, E-04 nằm trong đó); FR-07 bình luận vào #14, #67 đến #70.

Tổng: 9 issue mới, 12 issue cũ có bình luận; 94 test case fail do bug. Issue do test case tự thêm tìm ra có label `ai: missed`.

---

## 4. Tính năng Postman

Danh sách 18 tính năng và ảnh ở [`reports/postman_features.md`](reports/postman_features.md). Tóm tắt:

- Workspace, collection chia 3 folder, collection variables, 2 environment (`local`, `mock`).
- Pre-request script cấp collection gắn `X-Student-Id`; script cấp request dựng tiền điều kiện; test script, kiểm JSON Schema, `pm.sendRequest` để đọc lại tác dụng phụ; Bearer token; Postman Console.
- Data-driven: Collection [`23120061_HW06_DataDriven`](postman/23120061_HW06_DataDriven.postman_collection.json) chạy 22 dòng của `postman/data/fr01_register.csv`. Collection Runner của gói miễn phí không cho dùng file dữ liệu, nên chạy bằng `newman run -d` ([report](reports/newman/data_driven_run.html)).
- Saved examples, mock server, monitor gọi vào mock server.
- Newman và reporter htmlextra; lịch chạy hằng ngày trên GitHub Actions thay cho monitor gọi SUT thật (monitor chạy trên cloud của Postman, không gọi được `localhost`).

---

## 5. CI/CD

Chi tiết ở [`ci/ci_report.md`](ci/ci_report.md), workflow [`.github/workflows/api-tests.yml`](.github/workflows/api-tests.yml).

- Pipeline checkout SUT đúng commit `85af3ba`, chạy từng folder trên một backend vừa khởi động, xuất HTML report làm artifact.
- Bộ chạy là bộ hồi quy 142 test case (các test case đã pass ở lần chạy chính thức, cộng 10 ca FR-18 đã sửa kỳ vọng). Collection đầy đủ có test lộ bug chưa sửa, chạy cả bộ thì pipeline luôn đỏ.

| Commit | Run | Kết quả |
|---|---|---|
| `df1888b` | [#1](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004233191) | Success: 142 test case, 603 assertion, 0 fail |
| `95f54f1` | [#2](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004374946) | Failure: Đúng 1 test case fail (`FR18-D-28`, bug #132) |
| `cd5e946` | [#3](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004504407) | Success, `main` xanh lại |

---

## 6. Agent Skill (G9.5)

### 6.1 Thiết kế

- Sơ đồ tự vẽ: [`generator/TestingSkill.png`](generator/TestingSkill.png). Sinh viên tự vẽ và sửa 2 lần theo pseudocode (`9d6a892`).
- Pseudocode: [`generator/pseudocode.md`](generator/pseudocode.md).
- Skill: [`skills/api-test-generator/`](skills/api-test-generator/SKILL.md). Bản Claude Code nạp ở `.claude/skills/` chép từ đây và kiểm bằng `diff -r` sau mỗi lần sửa.

Quyết định thiết kế (sinh viên chốt 07/12/2026, `references/rules.md` mục 12):

| Mã | Chốt |
|---|---|
| G1 | Đầu vào: Đọc thẳng `api_specification.md` và SRS (Markdown), không qua OpenAPI |
| G2 | Mỗi lần chạy cho một FR (một nhóm endpoint) |
| G3 | Domain: Biên 3 giá trị theo slide S04. State: Mọi lần chuyển hợp lệ (0-switch) cộng mọi cặp không hợp lệ. Security: Ma trận endpoint × (SEC-01 đến SEC-07 cộng OWASP API Top 10), ô không áp dụng ghi lý do. Schema: Mỗi endpoint × mỗi mã response |
| G4 | Script kiểm cấu trúc và độ phủ, in % phủ từng kỹ thuật |
| G5 | Đầu ra: Bảng test case Markdown và collection Postman v2.1; Excel sinh bằng script ngoài generator |
| G6 | Sau audit mỗi API ghi bài học chung vào skill; bản AI của API sau ghi rõ đã dùng bài học nào |
| G7 | Agent Skill của Claude Code, kèm script Python |

| Thành phần | Nội dung |
|---|---|
| `SKILL.md` | Xác định bước hiện tại từ trạng thái thư mục, quy tắc cứng (chỉ `localhost`, `ai_raw/` không sửa, không tự commit, không tạo report chính thức), vòng lặp mỗi bước, điểm dừng chờ sinh viên |
| `references/` | Một file cho mỗi bước (`step-*.md`), `rules.md` (mã mục thiết kế, G1 đến G7), `lessons.md` (checklist tự kiểm và "Rút từ lần làm thật"), `postman-patterns.md` |
| `scripts/check_tc.py` | `format`, `coverage` (thường và `--final`), `audit`, `extend`, `changes`, `collection` |
| `scripts/summarize_newman.py` | Bảng kết quả theo mã test case từ report JSON của Newman |
| `assets/templates/` | Mẫu đầu file `ai_raw/`, bảng test case, bảng thay đổi, audit, extend, kết quả |

### 6.2 Skill được sửa khi dùng thật

Skill viết trước khi làm 3 API (`b8ed9c4`), rồi được sửa sau mỗi lần audit:

| Commit | Thay đổi | Từ đâu |
|---|---|---|
| `dd9f6b4` | L-01: Kiểm tác dụng phụ không dựa vào tên trường suy đoán | Audit FR-01 (FR01-T-02) |
| `54a3114` | Bắt đọc lại bài học trước mỗi bước; bước review rà bản AI theo bài học có sau khi sinh | Phiên FR-07 không áp L-01 vào S5 |
| `cd5b9de` | L-02: Mọi body JSON ghi `Content-Type`. L-03: Kiểm phủ định cần khẳng định thấy một mục đã biết | Audit FR-07 |
| `96abb93` | L-04: Dữ liệu tiền điều kiện đọc từ hệ thống, không chép body mẫu. L-05: Sửa một mục thì rà mục cùng kiểu | Audit FR-18 |
| `5aaec12` | L-06: Đổi giả định sau lần chạy thì sửa theo mọi file đã dùng giả định đó, rồi chạy `coverage --final` | Đổi GĐ-03, GĐ-16 của FR-18 |

Khi viết skill, các script được chạy thử trên một thư mục mẫu có lỗi cài sẵn. Cách này bắt được 4 lỗi của chính script trước khi dùng (regex bị shell đổi ký tự, mã giả do ghép cột, đếm sai dòng có bản sửa, cảnh báo nhầm sau dấu hai chấm).

---

## 7. Test Summary

Bảng sinh bằng [`tools/make_excel.py`](tools/make_excel.py) từ các file Markdown của mỗi API. Bản đầy đủ từng test case: [`testcases/23120061_HW06_TestCases.xlsx`](testcases/23120061_HW06_TestCases.xlsx) (sheet Tóm tắt dùng công thức đếm trên các sheet FR-xx và sheet Issue). Bản Markdown: [`testcases/test_summary.md`](testcases/test_summary.md).

| API | AI sinh | VALID | INVALID (có sửa) | INCOMPLETE | SV thêm | Bộ cuối | Đã chạy | Pass | Fail | Fail do bug | Fail do test sai | Issue mới | Issue cũ có bình luận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FR-01 | 63 | 62 | 0 | 1 | 5 | 68 | 68 | 23 | 45 | 45 | 0 | 2 | 7 |
| FR-07 | 60 | 49 | 0 | 11 | 9 | 69 | 69 | 30 | 39 | 39 | 0 | 3 | 5 |
| FR-18 | 92 | 82 | 9 | 1 | 7 | 99 | 99 | 79 | 20 | 10 | 10 | 4 | 0 |
| Tổng | 215 | 193 | 9 | 13 | 21 | 236 | 236 | 132 | 104 | 94 | 10 | 9 | 12 |

- Nhãn FR-18 là nhãn sau khi đổi GĐ-03, GĐ-16 (mục 2.3). Lúc chốt audit ban đầu: 91 VALID, 1 INCOMPLETE.
- Bộ cuối = test case AI (bản đã sửa nếu INVALID hoặc INCOMPLETE) cộng test case tự thêm. `coverage --final` của cả 3 API phủ 100% mục thiết kế.

---

## AI Critique

AI sai, thiếu ở đâu: Lỗi lặp lại nhiều nhất là kiểm phủ định qua rỗng: "Giỏ của B không có dòng X" khi giỏ B rỗng, hay dựa vào trường `role` mà đặc tả không nêu. Các kiểm này luôn qua dù hệ thống sai, chiếm cả 11 INCOMPLETE của FR-07. AI còn tự thu hẹp đặc tả cho dễ test (GĐ-09 cấm ký tự lạ trong mật khẩu) và đọc câu R-13 thành một lần chuyển `shipping` → `canceled` trái sơ đồ FR-10. AI chỉ nghĩ trong mức được giao, nên bỏ sót 1-switch, request đồng thời, trường nội bộ. Có lần AI khai "đã sửa" ở đầu file khi nội dung chưa sửa. Phiên điều phối cũng hướng dẫn Postman theo giao diện cũ và kết luận "monitor bị khóa" trước khi kiểm.

Vì sao không bắt được: Độ phủ 100% chỉ đo trên các mục AI tự đặt ra, nên ca nằm ngoài các mục đó không bị báo thiếu. AI suy luận từ mặc định và từ những gì đọc đầu phiên, không đối chiếu lại với file đã đổi hay hệ thống thật. Bản AI trông đầy đủ nên tôi cũng đồng ý theo ở S0 (GĐ-16). Lỗi chỉ lộ ra khi chạy thật hoặc tự nghĩ ca mới.

Nguyên tắc rút ra: Mỗi kiểm phủ định phải kèm một khẳng định chứng minh đã đọc được dữ liệu. Câu "đã sửa", "đã phủ" của AI phải đối chiếu với nội dung và script kiểm. Sửa một quyết định thì rà mọi file nhắc tới nó. Giả định về công cụ phải thử trên công cụ thật. Chúng đã thành L-01 đến L-06 trong skill; FR-18 sinh sau các bài học chỉ còn 1 INCOMPLETE.

---

## Mandatory Disclosure

"Tôi dùng AI (Claude Code, Anthropic, claude-opus-5-5) cho các việc sau: Phân tích đề và lập kế hoạch; viết Agent Skill `api-test-generator` và sửa skill theo bài học sau audit mỗi API; dẫn AI qua từng bước của skill để sinh bản gốc đặc tả, phân hoạch miền, mô hình trạng thái, ma trận bảo mật, JSON Schema, test case và Postman collection cho 3 API; đề xuất nhãn audit; viết test case mở rộng theo ý của tôi; chạy thử Newman khi tôi nhờ và tóm tắt kết quả; soạn và đăng issue, bình luận sau khi tôi duyệt; viết collection data-driven, mock, workflow CI/CD, script Excel; soạn báo cáo, README, các form và script hỗ trợ. Mọi bản gốc của AI giữ nguyên trong các thư mục `ai_raw/`, mọi chỗ sửa ghi trong bảng "Thay đổi so với bản AI" và `02_audit.md`. Tôi tự chọn API, trả lời mọi câu hỏi mở, chốt từng nhãn audit, nêu ý cho phần mở rộng, tự chạy mọi lần chạy chính thức, tự chụp ảnh, tự vẽ sơ đồ generator, tự cấu hình mock server và monitor trên Postman và tự chấm điểm. Tôi chịu trách nhiệm về toàn bộ nội dung nộp."

---

## Self-Assessment

| No. | Criteria | Grade | Self-Assessed Grade |
|---|---|---|---|
| 1 | API 1: FR-01 Đăng ký, full pipeline (generate + audit + extend + execute + bugs) | 30 | 30 |
| 2 | API 2: FR-07 Giỏ hàng, full pipeline | 30 | 30 |
| 3 | API 3: FR-18 Quản lý đơn hàng (admin), full pipeline | 30 | 30 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 10 |
| | Total | 100 | 100 |

---

## Appendix A: Prompt log

Xem [`prompt_log.md`](prompt_log.md) (và `prompt_log.pdf`), chỉ có trong file nộp, không đưa lên repo. Log xuất tự động từ transcript Claude Code bằng [`tools/export_prompt_log.py`](tools/export_prompt_log.py), chỉ gồm các phiên của HW06 (danh sách trắng). Mỗi lượt có mã `Cnn`, giờ Việt Nam, tên công cụ và model, session id, prompt nguyên văn, các thao tác AI đã làm (đọc, ghi file, chạy lệnh) và câu trả lời của AI.

| Phiên | Vai trò | Thời gian |
|---|---|---|
| `7db6d995` | Phiên điều phối: Phân tích đề, quy trình, skill, đề xuất audit, kiểm từng phiên, Postman, CI/CD, Excel, báo cáo | 06/12 đến 08/12/2026 |
| `98663d0e` | Phiên làm bài FR-01 Đăng ký: S0 đến bugs | 07/12/2026 |
| `9651b22c` | Phiên làm bài FR-07 Giỏ hàng: S0 đến bugs | 07/12 đến 08/12/2026 |
| `4f06d5ba` | Phiên làm bài FR-18 Quản lý đơn hàng: S0 đến bugs, đồng bộ sau khi đổi giả định | 07/12 đến 08/12/2026 |

---

## Appendix B: AI Audit Report

> Theo mẫu [AI-02] (5 mục cho mỗi artifact). Nguyên văn prompt và output ở `prompt_log.md` (Appendix A, dẫn bằng mã `Cnn`); bản gốc của AI ở các thư mục `ai_raw/`. Cột (4) dựa trên bảng "Thay đổi so với bản AI" (`01_design.md`, `04_results.md` mục 5), `02_audit.md` và commit sửa.

Công cụ khai báo theo đề §8: Claude Code (Anthropic, claude-opus-5-5) là công cụ AI duy nhất; Postman và Newman 6.2.3.

"I use AI tools for the following tasks" (Tôi dùng công cụ AI cho các việc dưới đây):

| Artifact | (1) Prompt + công cụ + thời gian | (2) Output AI | (3) Verdict | (4) Lý do | (5) Bản SV sửa |
|---|---|---|---|---|---|
| B01: Phân tích đề, file chọn feature cho nhóm, khung repo | Claude Code, phiên điều phối `7db6d995`, C01 đến C10, 06/12/2026 | Tóm tắt yêu cầu và file nộp; file Excel chọn feature; khung repo, `.gitignore`, `tools/` | VALID | Sinh viên duyệt từng phần trước khi commit | Không sửa nội dung AI |
| B02: `WORKFLOW.md`, Agent Skill bản đầu, pseudocode | Phiên `7db6d995`, C11 đến C22, 07/12/2026 | `WORKFLOW.md`, `skills/api-test-generator/`, `generator/pseudocode.md` | INCOMPLETE | Sinh viên chỉ ra 3 chỗ: Mức phủ Security ở bảng G3 lệch với bước S3; vòng viết lại `_v2` thiếu điểm dừng chờ duyệt; gọi `check_tc.py` trước khi lưu file. AI cũng nhận xét quá mức rằng sơ đồ của sinh viên "ngược thứ tự", rồi rút lại | Sửa trước commit đầu (`b8ed9c4`, `f326ebd`); sinh viên tự vẽ và sửa sơ đồ (`9d6a892`) |
| B03: FR-01 thiết kế S0 đến S4 | Phiên `98663d0e`, C23, C24, C27, C29, C32, C33, 07/12/2026 | `ai_raw/s0_spec.md` đến `s4_schema.md` | INCOMPLETE | Lúc review 0 dòng sửa; đến extend thêm 3 dòng Thiếu (EC-51, EC-52, SX-12); GĐ-09 tự thu hẹp ký tự mật khẩu | `01_design.md` mục 7 (`84a4433`) |
| B04: FR-01 test case S5 | Phiên `98663d0e`, C35, C36; audit ở phiên `7db6d995`, C38 đến C41; extend C44 | 63 test case | INCOMPLETE | 62 VALID, 1 INCOMPLETE (T-02 kiểm phủ định qua tên trường suy đoán); AI bỏ sót 5 ca (1-switch, đồng thời, trường nội bộ, khoảng trắng đầu cuối, dấu cách trong mật khẩu) | `02_audit.md`, `03_extend.md` (E-01 đến E-05) |
| B05: FR-01 collection và chạy thử | Phiên `98663d0e`, C48, C54, C55, C64, 07/12/2026 | Folder `FR-01 Register` | INCOMPLETE | Kiểm phủ định FR01-D-19 tìm theo `email` qua rỗng vì hệ thống lưu email mảng thành `"[object Object]"` | Đổi sang tìm theo `name` (`f4dd272`); sinh viên chạy chính thức (C66, C67) |
| B06: FR-01 bug report | Phiên `98663d0e`, C68, C72, C73, C75 đến C77, C80 đến C82, 07/12/2026 | `bugs_draft.md`, issue #124, #125, 7 bình luận | VALID | Đăng sau khi sinh viên duyệt; nội dung kiểm lại trên GitHub | Sinh viên chụp và tải ảnh lên GitHub |
| B07: FR-07 thiết kế S0 đến S4 | Phiên `9651b22c`, C28, C31, C34, C37, C39, C42, 07/12/2026; review C50, C70, C86 | `ai_raw/s0_spec.md` đến `s4_schema.md` | INCOMPLETE | Bảng thay đổi 15 dòng: Thiếu (mảng rỗng, P ≥ 2, `Content-Type`, vượt 2^53 - 1, `PUT`/`DELETE`, SQLi ở query), Mơ hồ (kiểm phủ định phụ thuộc cấu trúc body), Quyết định của SV | `01_design.md` mục 7 |
| B08: FR-07 test case S5 | Phiên `9651b22c`, C42, C45; audit ở phiên `7db6d995`, C79, C83; extend C87, C90 | 60 test case | INCOMPLETE | 49 VALID, 11 INCOMPLETE (kiểm phủ định qua rỗng); S5 không áp L-01 dù L-01 đã có (phiên không đọc lại bài học); AI bỏ sót 9 ca | `02_audit.md`, `03_extend.md` (E-01 đến E-09) |
| B09: FR-07 collection và chạy thử | Phiên `9651b22c`, C91, C94, C95, C98, C101, 08/12/2026 | Folder `FR-07 Cart` | INCOMPLETE | Chọn 2 sản phẩm đầu danh sách nhưng sản phẩm 2 trả `price` dạng chuỗi; FR07-E-07 không tách được lỗi giỏ với lỗi API admin | `04_results.md` mục 5; sinh viên chạy chính thức (C104 đến C107) |
| B10: FR-07 bug report | Phiên `9651b22c`, C110 đến C112, C114 đến C116, 08/12/2026 | Issue #126 đến #128, 5 bình luận | VALID | Đăng sau khi sinh viên duyệt | Sinh viên chụp và tải ảnh |
| B11: FR-18 thiết kế S0 đến S4 | Phiên `4f06d5ba`, C51, C56, C60, C71, C74, C78, C84, C88, C92, 07/12 đến 08/12/2026 | `ai_raw/s0_spec.md`, `s0_spec_v2.md` đến `s4_schema.md` | INCOMPLETE | S0 khai "đã sửa" GĐ-07 nhưng chưa sửa, GĐ-06 thiếu `0`, chưa rõ API đọc lại đơn; P-01 chép sản phẩm từ body mẫu; GĐ-16 đọc R-13 trái sơ đồ FR-10; GĐ-03 chỉ nhận `401` | `s0_spec_v2.md`; `01_design.md` mục 9 (18 dòng, gồm GĐ-03, GĐ-16 sửa sau lần chạy ở `fd4c367`) |
| B12: FR-18 test case S5 | Phiên `4f06d5ba`, C89; audit ở phiên `7db6d995`, C93, C97, C99; extend C100, C102 | 92 test case | INCOMPLETE | Lúc chốt: 91 VALID, 1 INCOMPLETE (S-21). Sau khi đổi GĐ-03, GĐ-16: 9 test case thành INVALID có bản sửa; AI bỏ sót 7 ca | `02_audit.md`, `03_extend.md` (E-01 đến E-07), đồng bộ ở `a475c5b` |
| B13: FR-18 collection và chạy thử | Phiên `4f06d5ba`, C109, C113, C117, 08/12/2026 | Folder `FR-18 Orders admin` | INCOMPLETE | Khối helper `H` không sang script test trong Newman; 14 request admin thiếu header token | `01_design.md` mục 11 (`d284f03`); sinh viên chạy chính thức (C119) |
| B14: FR-18 bug report và đổi giả định | Phiên `4f06d5ba`, C121 đến C127, C129, C130, 08/12/2026 | Issue #129 đến #132; sửa GĐ-03, GĐ-16 | INCOMPLETE | Lần sửa đầu (`fd4c367`) chỉ sửa 2 file, `coverage --final` báo 2 ERROR; phiên điều phối phát hiện | Phiên FR-18 đồng bộ audit, extend, collection (`a475c5b`); sinh viên quyết định không báo 10 fail do test sai |
| B15: Đề xuất nhãn audit 3 API và bài học L-01 đến L-06 | Phiên `7db6d995`, C38, C40, C41, C79, C83, C85, C93, C97, C99, C137 | Cột "AI đề xuất" của 3 file `02_audit.md`; mục "Rút từ lần làm thật" của `lessons.md` | INCOMPLETE | Sinh viên đồng ý toàn bộ đề xuất lúc chốt; sau lần chạy FR-18, 9 nhãn VALID phải đổi thành INVALID vì giả định gốc sai | `02_audit.md` của FR-18 (`a475c5b`); skill `dd9f6b4`, `54a3114`, `cd5b9de`, `96abb93`, `5aaec12` |
| B16: Điều phối: Kiểm trạng thái các phiên, restart backend, xuất prompt log | Phiên `7db6d995`, C46, C52, C53, C57 đến C59, C65, C69, C118, C120, C128, C132 | Báo cáo tiến độ, lệnh restart, `prompt_log.md` | VALID | Phát hiện phiên FR-07 không đọc lại bài học và lần sửa `fd4c367` chưa đồng bộ; số liệu kiểm bằng script | Không sửa |
| B17: Tính năng Postman | Phiên `7db6d995`, C134, C135, C144 đến C160, 08/12/2026 | Collection data-driven và mock, file CSV, hướng dẫn tạo mock và monitor, `reports/postman_features.md` | INCOMPLETE | Hướng dẫn theo giao diện cũ (2 cột giá trị); bảo xóa và import lại environment làm mock ngừng chạy; kết luận "monitor bị khóa" và commit lý do đó (`b4d911b`) trước khi kiểm | Tạo mock mới không gắn environment, chia sẻ giá trị environment; sửa lý do ở `ee20dbd`; sinh viên tự cấu hình trên Postman và chụp ảnh |
| B18: CI/CD | Phiên `7db6d995`, C137 đến C143, 08/12/2026 | Workflow GitHub Actions, `ci/build_ci_collection.js`, `ci/regression_cases.txt`, `ci/ci_report.md` | VALID | 3 lần chạy đúng như thiết kế (xanh, đỏ đúng 1 test case, xanh) | Sinh viên chụp ảnh run và log |
| B19: Excel và test summary | Phiên `7db6d995`, C161 đến C164, 08/12/2026 | `tools/make_excel.py`, file Excel, `testcases/test_summary.md` | INCOMPLETE | Cột "Đã chạy" đếm cả dòng SETUP (AI tự bắt trước khi giao); sheet Tóm tắt ban đầu ghi số tĩnh, sinh viên yêu cầu dùng công thức | Sheet Tóm tắt dùng công thức, thêm sheet Issue, kiểm bằng Excel 2007 (`42a84b8`) |
| B20: Báo cáo, README, các form | Phiên `7db6d995`, từ C165, 08/12/2026 | `report.md`, README, form [AI-02], [AI-03], [AI-05] | VALID | Số liệu lấy từ các file đã kiểm; sinh viên đọc và duyệt trước khi commit | Sinh viên duyệt điểm tự chấm và AI Critique |

### Tổng kết độ chính xác AI

| Chỉ số | Số lượng | Tỉ lệ |
|---|---|---|
| Tổng artifact AI sinh đã audit | 20 | 100% |
| VALID (đúng, dùng nguyên) | 6 | 30,0% |
| INVALID (sai, loại bỏ) | 0 | 0,0% |
| INCOMPLETE (chấp nhận sau khi sửa) | 14 | 70,0% |

Ở mức test case: 215 test case AI sinh, 193 VALID (89,8%), 9 INVALID (4,2%), 13 INCOMPLETE (6,0%); sinh viên thêm 21 test case AI bỏ sót.

### Kết luận: Khi nào nên, không nên dùng AI?

Nên dùng AI cho phần việc khối lượng lớn mà kiểm được bằng máy: Liệt kê lớp tương đương và giá trị biên, dựng ma trận bảo mật, sinh test case có truy vết, viết collection và script, tóm tắt report Newman. Không nên để AI tự chốt cách hiểu đặc tả ở chỗ đặc tả mơ hồ (như R-13 hay mã lỗi của token), tự kết luận một kiểm phủ định là đủ, hay tự kết luận về công cụ khi chưa thử. Các quyết định về giả định, nhãn audit, việc đăng issue và mọi lần chạy chính thức phải do người làm bài chốt.
