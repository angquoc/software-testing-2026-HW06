# Bước `postman`: Collection Postman v2.1

Đầu ra: `<api>/ai_raw/collection.json` và `<api>/ai_raw/postman.md` (bản AI); collection và environment trong thư mục Postman của dự án.

Đọc thêm: `references/postman-patterns.md`.

## Bộ test case cuối

Bộ test case đưa vào collection = test case ở `ai_raw/s5_testcases.md` có nhãn chốt VALID, cộng bản sửa của INVALID (không loại) và INCOMPLETE ở `02_audit.md`, cộng `03_extend.md`. In danh sách bằng `check_tc.py coverage <api> --final --list`.

## Đọc

Bộ test case cuối, `01_design.md` (schema `SC`, tiền điều kiện của S2), mục "Ghi chú cho bước `postman`" của `02_audit.md` (nếu có), ảnh `survey/` (tên trường thật để viết script, ví dụ trường chứa token), collection hiện có của dự án (feature trước đã làm), `lessons.md` (đọc lại từ ổ đĩa; mã `L-nn` ghi vào header của `postman.md` theo lệnh ở `SKILL.md`, vòng lặp bước 1).

## Hỏi trước khi viết

- Collection của dự án đã có folder của feature khác: Thêm folder mới vào file chung (mặc định) hay tách file?
- Test case nào chạy data-driven (CSV) và test case nào là request riêng? Đề xuất: Request riêng cho mọi test case (report đọc theo mã dễ hơn); CSV chỉ khi dự án yêu cầu hoặc nhiều test case cùng một request chỉ khác dữ liệu.

## Nội dung bản AI

1. Folder của feature, trong đó:
   - Request `SETUP` đầu folder: Đăng nhập (user, admin, user thứ hai cho BOLA), tạo dữ liệu nền.
   - Mỗi test case một request, tên `<Mã> <tiêu đề tiếng Anh>`, theo thứ tự chạy được (tiền điều kiện đứng trước).
   - Test script: Status; body; schema (`SC-nn` dán thẳng vào script); tác dụng phụ (`pm.sendRequest` hoặc request `verify` liền sau). Tên test bắt đầu bằng mã test case.
2. Cấp collection (nếu chưa có): Biến `studentId`, pre-request gắn `X-Student-Id` và in console.
3. Environment: `baseUrl` = `http://localhost:<cổng>`, tài khoản mẫu của SRS.
4. `ai_raw/collection.json`: JSON thuần, khung collection (mục 2) cộng folder của feature. Chép folder này vào collection của dự án; ở commit bản AI hai bản giống hệt.
5. `ai_raw/postman.md`: Đầu file theo `assets/templates/ai_raw_header.md`; bảng ánh xạ `Mã test case | Tên request | Số test | Ghi chú` (test case không chuyển được thành request thì ghi lý do); khối JSON của environment nếu tạo mới hoặc đổi; lệnh chạy đề xuất.

## Kiểm trước khi giao

Lưu `ai_raw/collection.json`, `ai_raw/postman.md`, chép folder vào collection của dự án và lưu environment **trước**, vì script đọc file trên ổ đĩa. Lỗi script báo thì sửa tại chỗ (cả `ai_raw/` lẫn thư mục Postman, để `--same` vẫn khớp), ghi vào "Đã sửa trước khi giao" ở `postman.md`.

```bash
python -I <skill>/scripts/check_tc.py collection <collection.json> <environment.json> <api> --same <api>/ai_raw/collection.json
```

Kiểm: JSON hợp lệ v2.1, có pre-request `X-Student-Id`, mọi URL dùng `{{baseUrl}}`, `baseUrl` là `localhost`, mỗi test case cuối có đúng 1 request, mỗi request có ít nhất 1 `pm.test`, không biến nào dùng mà không đặt.

Không chạy collection vào hệ thống trước khi giao.

## Sau khi giao: Chạy thử và sửa

1. Sinh viên commit bản AI: `ai_raw/collection.json`, `ai_raw/postman.md` và file trong thư mục Postman cùng một commit (`[<phạm vi>][run] Add AI-generated Postman requests (AI draft)`).
2. Sinh viên import vào Postman, chạy thử bằng Collection Runner; hoặc AI chạy Newman ghi ra thư mục tạm (`postman-patterns.md` mục 10) khi sinh viên nhờ.
3. Mỗi test fail: Phân loại
   - Lỗi collection (sai tên trường, thiếu header, thứ tự): Đề xuất sửa nhỏ nhất, sinh viên duyệt rồi sửa. Ghi vào bảng thay đổi của collection (cuối `04_results.md` hoặc `01_design.md`, dự án quyết).
   - Hệ thống sai đặc tả: **Giữ** test fail, ghi là ứng viên bug.
   - Môi trường (hệ thống chưa chạy, dữ liệu cũ): Sửa môi trường, chạy lại.
4. Sinh viên export lại collection v2.1 vào thư mục Postman (ghi đè file), commit `[<phạm vi>][run] Review Postman requests after trial run`.
