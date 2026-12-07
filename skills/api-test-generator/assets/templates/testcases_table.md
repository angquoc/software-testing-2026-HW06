<!--
Cột theo rules.md mục 6. Một test case kiểm một điều chính.
Nhóm: Domain (D), Transition (T), Security (S), Contract (C). Test case tự thêm: mã nhóm E, Nhóm ghi kỹ thuật thật.
Truy vết: Mã mục thiết kế, cách nhau bằng dấu phẩy (EC-03, BV-02).
Ô không chứa "|" (viết \|) và không xuống dòng (dùng <br>).
Kiểm bằng: check_tc.py format, check_tc.py coverage
-->

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ |
|---|---|---|---|---|---|---|---|
| FR01-D-01 | <Hành động + chức năng + điều kiện> | Domain | EC-01, EC-03 | <Không / dữ liệu cần có và cách tạo> | `POST /api/<path>`<br>Body: `{"email":"u_<timestamp>@test.com"}` | 201; body có `message`; schema SC-01; <tác dụng phụ> | `api_specification.md` mục ...; GĐ-02 |
