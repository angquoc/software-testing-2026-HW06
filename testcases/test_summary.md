# Test summary HW06

Sinh bằng `python -I tools/make_excel.py` từ các file Markdown của mỗi API; bản đầy đủ từng test case ở `testcases/23120061_HW06_TestCases.xlsx`.

## Theo API

| API | Endpoint | AI sinh | VALID | INVALID (có sửa) | INCOMPLETE | SV đổi nhãn | SV thêm (extend) | Bộ cuối | Đã chạy | Pass | Fail | Fail do bug | Fail do test sai | Issue mới | Issue cũ (bình luận) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FR-01 Đăng ký | POST /api/register | 63 | 62 | 0 | 1 | 0 | 5 | 68 | 68 | 23 | 45 | 45 | 0 | 2 | 7 |
| FR-07 Giỏ hàng | GET /api/cart, POST /api/cart | 60 | 49 | 0 | 11 | 0 | 9 | 69 | 69 | 30 | 39 | 39 | 0 | 3 | 5 |
| FR-18 Quản lý đơn hàng (admin) | GET /api/admin/orders, PUT /api/admin/orders/:id/status | 92 | 82 | 9 | 1 | 9 | 7 | 99 | 99 | 79 | 20 | 10 | 10 | 4 | 0 |
| Tổng |  | 215 | 193 | 9 | 13 | 9 | 21 | 236 | 236 | 132 | 104 | 94 | 10 | 9 | 12 |

## Theo nhóm kỹ thuật (bộ cuối)

| API | Domain | Transition | Security | Contract | Extend | Tổng |
|---|---|---|---|---|---|---|
| FR-01 Đăng ký | 43 | 8 | 10 | 2 | 5 | 68 |
| FR-07 Giỏ hàng | 33 | 9 | 14 | 4 | 9 | 69 |
| FR-18 Quản lý đơn hàng (admin) | 35 | 25 | 23 | 9 | 7 | 99 |
| Tổng | 111 | 42 | 47 | 15 | 21 | 236 |

Ghi chú:

- Kết quả chạy lấy từ lần chạy Newman chính thức của từng API (`features/<api>/04_results.md`).
- FR-18 có 10 test case fail vì giả định sai; sinh viên đổi kỳ vọng sau lần chạy (commit `a475c5b`). Chúng tính ở cột "Fail do test sai", không báo bug.
- Issue đếm theo `bugs/bug_report.md`: Issue mới do bài này tạo, issue cũ là issue của bài trước được bình luận thêm bằng chứng.
