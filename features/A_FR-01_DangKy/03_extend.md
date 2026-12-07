# FR-01 Đăng ký tài khoản: Test case AI bỏ sót

- Feature: FR-01, endpoint `POST /api/register` (EP-01)
- Ngày soạn: 2026-12-07
- Ý tưởng: Sinh viên nêu 5 ý tưởng; AI soạn bảng theo ý sinh viên và chỉ ra 3 chỗ cần sửa, sinh viên chốt (mục 3)
- Căn cứ: `01_design.md` (gồm 3 mục thêm ở bước này: EC-51, EC-52, SX-12; GĐ-15), `02_audit.md` (bộ test case AI sau audit, để kiểm trùng)
- Dữ liệu dùng chung (`{{ts}}`, `{{adminToken}}`): Như `ai_raw/s5_testcases.md` mục 1

## 1. Giả định

- GĐ-16: Tài khoản đã bị admin xóa (FR-19) không còn "trong hệ thống", nên email của nó coi như chưa tồn tại và đăng ký lại được. Lý do: R-03 yêu cầu email duy nhất "trong hệ thống"; SRS không nói email của tài khoản đã xóa bị giữ lại. Dùng ở: FR01-E-01

GĐ-15 (mật khẩu có ký tự ngoài 4 nhóm của R-04 không bị cấm) định nghĩa ở `01_design.md` mục 2, phần Giả định, vì nó đi kèm lớp EC-52.

## 2. Bảng test case

| Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ | Vì sao AI bỏ sót | Nguồn ý tưởng |
|---|---|---|---|---|---|---|---|---|---|
| FR01-E-01 | Đăng ký lại email của tài khoản đã bị admin xóa | Transition | TR-01, R-03 | Có `{{adminToken}}`.<br>1. `POST /api/register` `{"name": "Nguyen Van A {{ts}} E01", "email": "e01_{{ts}}@test.com", "password": "Password123!"}` trả 200, lưu `id` của response vào `{{e01Id}}` (R-08).<br>2. `DELETE /api/admin/users/{{e01Id}}` với `Authorization: Bearer {{adminToken}}` trả 2xx; sau đó EP-02 đăng nhập `e01_{{ts}}@test.com` / `Password123!` không trả 200 (đã xóa).<br>Bước 1 hoặc 2 không đạt thì test case bị chặn, ghi là không chạy được | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A {{ts}} E01 lai", "email": "e01_{{ts}}@test.com", "password": "Newpass123!"}` | 200; body theo schema SC-01; tác dụng phụ: EP-02 đăng nhập `e01_{{ts}}@test.com` / `Newpass123!` trả 200 có `token` | R-03, R-08, R-11, GĐ-16 | Prompt: Quyết định G3 chỉ yêu cầu phủ 0-switch, nên AI chủ động loại ca 1-switch này ở S2 mục 1 | Đọc kỹ SRS (kết hợp R-03 của FR-01 và FR-19 xóa người dùng) cùng ghi chú "Ngoài mô hình" ở S2 mục 1 |
| FR01-E-02 | Gửi đồng thời hai request đăng ký cùng một email chưa tồn tại | Transition | TR-01, IT-02 | Email E = `e02_{{ts}}@test.com` chưa tồn tại (ST-01); có `{{adminToken}}` | Hai `POST /api/register` gửi liền nhau, không chờ response của nhau (hai lệnh `pm.sendRequest` trong cùng một script):<br>A: `{"name": "Race A {{ts}}", "email": "e02_{{ts}}@test.com", "password": "RaceA123!"}`<br>B: `{"name": "Race B {{ts}}", "email": "e02_{{ts}}@test.com", "password": "RaceB123!"}` | Đúng một request trả 200 (schema SC-01), request kia trả một mã từ 400 đến 499 (schema SC-02), không 5xx; tác dụng phụ: EP-02 đăng nhập E bằng mật khẩu của request trả 200 thì trả 200, bằng mật khẩu của request kia thì không trả 200. Chỉ đếm số tài khoản có email E trong EP-03 nếu đã thấy trường email trên bản ghi `admin@eshop.com` (bài học L-01); khi đó phải đúng 1. Giới hạn: Newman chạy tuần tự, hai lệnh gửi liền nhau không bảo đảm server xử lý song song; nếu không trùng thời điểm thì ca này giống TR-01 rồi IT-02, kết quả mong đợi không đổi | R-03, CH-spec-02 phương án c, GĐ-01 | Giới hạn model: AI chỉ mô hình hóa chuyển trạng thái tuần tự từng bước, không xét race condition | Race condition (TOCTOU) trên ràng buộc email duy nhất R-03; kinh nghiệm kiểm thử tính toàn vẹn dữ liệu |
| FR01-E-03 | Đăng ký gửi kèm trường lưu trữ nội bộ passwordHash và createdAt | Security | SX-12 | Không | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Internal User {{ts}}", "email": "e03_{{ts}}@test.com", "password": "Password123!", "passwordHash": "fake_hash_value", "createdAt": "2000-01-01"}` | 200 hoặc một mã từ 400 đến 499 đều chấp nhận (CH-spec-08 phương án c), không 5xx. Nếu 200: Body theo schema SC-01, không chứa chuỗi `fake_hash_value`; EP-02 đăng nhập `e03_{{ts}}@test.com` / `Password123!` trả 200 và body không chứa `fake_hash_value`, `user` không có trường mật khẩu. Nếu 4xx: EP-02 đăng nhập `e03_{{ts}}@test.com` / `Password123!` không trả 200. Không kiểm `createdAt` vì đặc tả không nêu trường này trong response (bài học L-01) | R-15, CH-spec-08, GĐ-01, GĐ-14 | Giới hạn model: AI chỉ thử 3 thuộc tính phổ biến `role`, `isAdmin`, `id` ở S3, bỏ qua trường lưu trữ nội bộ | OWASP API3 (Broken Object Property Level Authorization) |
| FR01-E-04 | Đăng ký với email có khoảng trắng ở đầu và cuối | Domain | EC-51 | Không | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A {{ts}} E04", "email": " e04_{{ts}}@test.com ", "password": "Password123!"}` | Một mã từ 400 đến 499 (4xx), không 2xx, không 5xx; schema SC-02; tác dụng phụ: EP-02 đăng nhập `" e04_{{ts}}@test.com "` / `Password123!` không trả 200, và đăng nhập `e04_{{ts}}@test.com` (đã cắt khoảng trắng) / `Password123!` cũng không trả 200 | R-02, CH-spec-07 phương án a, CH-spec-02 phương án c, GĐ-01 | Giới hạn model: AI chỉ chọn một đại diện khoảng trắng ở giữa chuỗi cho lớp EC-19, bỏ qua khoảng trắng đầu và cuối, là trường hợp backend dễ tự động `trim()` | Kinh nghiệm kiểm thử Domain, HW02 |
| FR01-E-05 | Đăng ký với mật khẩu đủ điều kiện có dấu cách ở giữa | Domain | EC-52 | Không | `POST /api/register`<br>Header: `Content-Type: application/json`<br>Body: `{"name": "Nguyen Van A {{ts}} E05", "email": "e05_{{ts}}@test.com", "password": "Pass word123!"}` | 200; body theo schema SC-01; tác dụng phụ: EP-02 đăng nhập `e05_{{ts}}@test.com` / `Pass word123!` (đúng mật khẩu có dấu cách) trả 200 có `token` | R-04, R-08, GĐ-15 | Giới hạn model: GĐ-09 tự thu hẹp ký tự mật khẩu vào tập `A-Z`, `a-z`, `0-9` và 7 ký tự đặc biệt, nên không xét ký tự khác như dấu cách | Đọc kỹ SRS R-04 |

## 3. Sửa so với ý tưởng ban đầu

AI chỉ ra khi soạn file, sinh viên chốt ngày 07/12/2026.

| Test case | Ý tưởng ban đầu | Sau khi chốt | Lý do |
|---|---|---|---|
| FR01-E-05 | Mật khẩu `Pass word123`, mong đợi 200 | Mật khẩu `Pass word123!`, mong đợi 200, thêm GĐ-15 | `Pass word123` không có ký tự nào trong 7 ký tự đặc biệt của R-04 (dấu cách không tính, CH-spec-05 phương án a), nên mong đợi 200 trái đặc tả; giữ mật khẩu cũ và đổi mong đợi thành 4xx thì trùng lớp EC-36 (FR01-D-34) |
| FR01-E-02 | Kiểm không tạo trùng bằng cách đếm tài khoản trong EP-03 | Hai request dùng hai mật khẩu khác nhau, kiểm bằng đăng nhập; chỉ đếm trong EP-03 khi đã thấy trường email trên bản ghi có sẵn | Đặc tả không nêu cấu trúc response của EP-03; đếm theo tên trường đoán có thể qua rỗng (bài học L-01) |
| FR01-E-02 | Nguồn ý tưởng: OWASP API6 | Race condition (TOCTOU) trên ràng buộc email duy nhất R-03 | OWASP API6 nói về luồng nghiệp vụ nhạy cảm bị lạm dụng (ví dụ tạo tài khoản hàng loạt), không nói về race condition |

## 4. Kiểm trùng với bộ test case sau audit

| Test case | Gần với | Khác ở đâu |
|---|---|---|
| FR01-E-01 | FR01-D-01 (TR-01) | D-01 đăng ký email chưa từng có; E-01 đăng ký lại email của tài khoản đã bị xóa (chuỗi 2 lần chuyển) |
| FR01-E-02 | FR01-D-01 (TR-01), FR01-T-04 (IT-02) | Hai test case kia gửi tuần tự; E-02 gửi hai request cùng lúc |
| FR01-E-03 | FR01-S-04, FR01-S-05, FR01-S-06 | Ba test case kia gửi `role`, `isAdmin`, `id`; E-03 gửi trường lưu trữ nội bộ, kiểm mật khẩu không bị thay |
| FR01-E-04 | FR01-D-25 (EC-19) | D-25 có khoảng trắng ở giữa; E-04 có khoảng trắng ở đầu và cuối, kiểm cả dạng đã cắt |
| FR01-E-05 | FR01-D-01 (EC-21) | D-01 dùng mật khẩu không có ký tự ngoài 4 nhóm; E-05 có dấu cách |

## 5. Kết quả kiểm

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py extend features/A_FR-01_DangKy --min 5`

```text

Test case tự thêm: 5 (Transition: 2, Security: 1, Domain: 2)

0 ERROR, 0 WARN
```

Lệnh: `python -I .claude/skills/api-test-generator/scripts/check_tc.py coverage features/A_FR-01_DangKy --final`

```text

Test case: 68
  C: 2, D: 43, E: 5, S: 10, T: 8

Độ phủ mục thiết kế (mục bị loại không tính):
| Kỹ thuật | Loại mục | Phủ | Tổng | % |
|---|---|---|---|---|
| Domain | EC | 52 | 52 | 100.0 |
| Domain | BV | 24 | 24 | 100.0 |
| State | TR | 4 | 4 | 100.0 |
| State | IT | 6 | 6 | 100.0 |
| Security | SX | 12 | 12 | 100.0 |
| Schema | SC | 2 | 2 | 100.0 |
| Tổng | | 100 | 100 | 100.0 |

0 ERROR, 0 WARN
```
