# <FR> <tên feature>: Audit test case AI sinh

- Bản AI: `ai_raw/s5_testcases.md` (<số> test case)
- Người đề xuất nhãn: <Phiên nào, không phải phiên sinh test case>. Ngày: <YYYY-MM-DD>
- Sinh viên chốt: <YYYY-MM-DD>

Nhãn:

- VALID: Đúng đặc tả, đủ thông tin để chạy và phán đúng sai.
- INVALID: Kết quả mong đợi trái đặc tả, tự đặt quy tắc, trùng, hoặc không thực hiện được. Sửa hoặc loại.
- INCOMPLETE: Đúng hướng nhưng thiếu tiền điều kiện, dữ liệu, assertion hoặc truy vết. Bổ sung.

## 1. Bảng audit

<!--
SV chốt: VALID, INVALID hoặc INCOMPLETE. Lý do SV bắt buộc khi khác "AI đề xuất".
Bản sửa: "Xem bản sửa" (có dòng cùng mã ở mục 2), "Loại: <lý do>", hoặc trống nếu VALID.
Kiểm bằng: check_tc.py audit <api>
-->

| Mã | Tiêu đề | Nhóm | AI đề xuất | Lý do AI đề xuất | SV chốt | Lý do SV | Bản sửa |
|---|---|---|---|---|---|---|---|
| FR01-D-01 | <...> | Domain | VALID | <...> | | | |

## 2. Bản sửa

<!-- Bảng đủ cột như testcases_table.md, giữ mã cũ. -->

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|

## 3. Đếm

<!-- Dán output của check_tc.py audit <api> -->

## 4. Loại lỗi của AI

| Nhóm lỗi | Số test case | Ví dụ (mã) |
|---|---|---|

## 5. Ghi chú cho bước `postman`

<!-- Điều bước postman phải làm mà không đổi nhãn: Lỗi gõ, thứ tự chạy, assertion phụ. Không có thì ghi "Không có". -->
