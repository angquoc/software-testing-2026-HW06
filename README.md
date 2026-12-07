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

Chưa có. Điền sau khi chạy.

| API | AI sinh | VALID | INVALID | INCOMPLETE | Tự thêm | Đã chạy | Pass | Fail | Bug |
|---|---|---|---|---|---|---|---|---|---|
| FR-01 | | | | | | | | | |
| FR-07 | | | | | | | | | |
| FR-18 | | | | | | | | | |
| Tổng | | | | | | | | | |

## Self-Assessment

| No. | Criteria | Grade | Self-Assessed Grade |
|---|---|---|---|
| 1 | API 1: FR-01 Đăng ký, full pipeline (generate + audit + extend + execute + bugs) | 30 | |
| 2 | API 2: FR-07 Giỏ hàng, full pipeline | 30 | |
| 3 | API 3: FR-18 Quản lý đơn hàng (admin), full pipeline | 30 | |
| 4 | Agent Skills (AI-driven test generator) | 10 | |
| | Total | 100 | |
