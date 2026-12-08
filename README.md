# HW06-AI: API Testing on EShop (Software Testing 2026)

Sinh viên: Nguyễn Thị Ánh Ngọc
MSSV: 23120061

SUT: [EShop](https://github.com/ttbhanh/eshop-sut), backend API `http://localhost:3000` (commit `85af3ba`)

Công cụ: Postman, Newman 6.2.3, newman-reporter-htmlextra 1.23.1, Node.js 24.11.0

Repo: https://github.com/angquoc/software-testing-2026-HW06

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `report.md` / `report.pdf` | Báo cáo chính: Báo cáo API testing, AI Critique, AI Audit Report |
| `features/` | Mỗi API một thư mục: Test case AI sinh nguyên văn (`ai_raw/`), bản audit, test case tự thêm, kết quả chạy |
| `postman/` | Postman collection (`.json`), environment, file dữ liệu cho chạy data-driven (`data/`) |
| `reports/newman/` | Newman HTML report |
| `ci/` | CI/CD report, ảnh và link 2 lần chạy mẫu |
| `generator/` | Thiết kế AI test generator: Sơ đồ tự vẽ, pseudocode |
| `testcases/` | Excel test case và test summary |
| `bugs/` | Bug report, liên kết tới GitHub Issues của nhóm, ảnh trang Issues |
| `WORKFLOW.md` | Quy trình làm bài: Nguồn được đọc, các bước của một API, review, Postman, môi trường, commit |
| `forms/` | [AI-02] Audit Report, [AI-03] Disclosure, [AI-05] Privacy Checklist |
| `tools/` | Script hỗ trợ (xuất prompt log, xuất PDF, đóng gói) |
| `git_log.txt` | Git commit log (chỉ có trong file nộp) |
| `prompt_log.md` / `.pdf` | Prompt log có timestamp (chỉ có trong file nộp, không đưa lên repo) |

## API đã chọn

Phân công trong nhóm ở mục 8.1 README repo nhóm [software-testing-2026-HW02-group](https://github.com/angquoc/software-testing-2026-HW02-group).

| Pool | Feature | Nhóm endpoint |
|---|---|---|
| A | FR-01 Đăng ký tài khoản | `POST /api/register` |
| B | FR-07 Giỏ hàng | `GET /api/cart`, `POST /api/cart` |
| C | FR-18 Quản lý đơn hàng (admin) | `GET /api/admin/orders`, `PUT /api/admin/orders/:id/status` |

## Test Summary Report

Số liệu sinh bằng `tools/make_excel.py` từ các file Markdown của mỗi API. Bản đầy đủ: [`testcases/test_summary.md`](testcases/test_summary.md) và [`testcases/23120061_HW06_TestCases.xlsx`](testcases/23120061_HW06_TestCases.xlsx). Giải thích ở [`report.md`](report.md) mục 2 và 7.

- Số API: 3 (FR-01, FR-07, FR-18; 5 endpoint).
- Test case AI sinh: 215. Sinh viên tự thêm (AI bỏ sót): 21. Bộ cuối: 236.
- Đã chạy: 236. Pass: 132. Fail: 104 (94 do bug của hệ thống, 10 do test sai ở FR-18).
- Bug: 9 issue mới, 12 issue cũ có thêm bình luận và bằng chứng ([`bugs/bug_report.md`](bugs/bug_report.md)).

| API | AI sinh | VALID | INVALID | INCOMPLETE | Tự thêm | Đã chạy | Pass | Fail | Bug (issue mới / issue cũ) |
|---|---|---|---|---|---|---|---|---|---|
| FR-01 | 63 | 62 | 0 | 1 | 5 | 68 | 23 | 45 | 2 / 7 |
| FR-07 | 60 | 49 | 0 | 11 | 9 | 69 | 30 | 39 | 3 / 5 |
| FR-18 | 92 | 82 | 9 | 1 | 7 | 99 | 79 | 20 | 4 / 0 |
| Tổng | 215 | 193 | 9 | 13 | 21 | 236 | 132 | 104 | 9 / 12 |

## Self-Assessment

| No. | Criteria | Grade | Self-Assessed Grade |
|---|---|---|---|
| 1 | API 1: FR-01 Đăng ký, full pipeline (generate + audit + extend + execute + bugs) | 30 | 30 |
| 2 | API 2: FR-07 Giỏ hàng, full pipeline | 30 | 30 |
| 3 | API 3: FR-18 Quản lý đơn hàng (admin), full pipeline | 30 | 30 |
| 4 | Agent Skills (AI-driven test generator) | 10 | 10 |
| | Total | 100 | 100 |
