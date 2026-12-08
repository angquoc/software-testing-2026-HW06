# Bước `run`: Chạy chính thức và tóm tắt

Đầu ra: Report Newman trong thư mục report (sinh viên chạy), `<api>/04_results.md`.

## Checklist trước khi chạy (sinh viên xác nhận)

- [ ] Collection và environment là bản đã chạy thử và commit.
- [ ] Hệ thống restart ngay trước khi chạy (dữ liệu seed lại), chạy ở `localhost`.
- [ ] Postman Console mở sẵn để chụp dòng `X-Student-Id` (nếu chạy cả trong Postman).
- [ ] Tên report theo quy ước dự án, chưa có file trùng tên (không ghi đè lần chạy trước).
- [ ] Ghi giờ bắt đầu (lệnh shell).

## Chạy

Sinh viên chạy lệnh ở `postman-patterns.md` mục 10 (bản chính thức), với `--folder` của feature nếu dự án chạy theo feature. AI không chạy lần chính thức.

## Tóm tắt

```bash
python -I <skill>/scripts/summarize_newman.py <report>.json --md
```

`04_results.md` gồm:

1. Lần chạy: Lệnh, giờ, phiên bản hệ thống (commit), tên report HTML và JSON, hostname (`localhost`).
2. Bảng kết quả từ script: `Mã | Request | Status nhận | Test pass / tổng | Kết quả | Assertion fail`.
3. Phân loại test fail: `Mã | Kết quả mong đợi (căn cứ) | Thực tế | Phân loại (bug / test sai / môi trường) | Issue`.
4. Số liệu cho README: Số test case đã chạy, pass, fail, số bug.

Chỉ ghi số đã in ra từ script; nguyên nhân chưa có bằng chứng ghi là giả thuyết.

Nếu sinh viên đổi giả định sau khi xem kết quả: Làm theo `L-06` (`lessons.md`). Các ca fail vì giả định cũ ghi phân loại "test sai", nêu giả định đã đổi; report giữ nguyên.

Commit: `[<phạm vi>][run] Add official Newman run and HTML report`.
