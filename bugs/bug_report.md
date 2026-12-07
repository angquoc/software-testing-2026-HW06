# Bug report HW06

Bug tìm được bằng test API của các feature, báo trên GitHub Issues của repo nhóm [software-testing-2026-HW02-group](https://github.com/angquoc/software-testing-2026-HW02-group/issues?q=label%3A%22hw%3A+HW06%22) (lọc theo label `hw: HW06`). Quy ước: Mục 8.4 README repo nhóm. Bug đã có issue thì bình luận vào issue cũ, không tạo mới.

## FR-01 Đăng ký tài khoản

- Lần chạy: Newman chính thức 07/12/2026 21:24, EShop commit `85af3ba`, `reports/newman/FR-01_run.html`. Chi tiết từng test case: `features/A_FR-01_DangKy/04_results.md`.
- Đăng issue và bình luận: 07/12/2026.
- 45 test case fail, đều do hệ thống sai đặc tả: 40 test case vào 7 issue cũ (bình luận), 5 test case vào 2 issue mới.

| Issue | Feature | Mã test case | Tóm tắt | Severity | Mới / bình luận |
|---|---|---|---|---|---|
| [#124](https://github.com/angquoc/software-testing-2026-HW02-group/issues/124) | FR-01 | FR01-D-36, FR01-D-38 | `POST /api/register`: Body dạng form trả 500; JSON hỏng trả 400. Cả hai trả trang lỗi HTML có stack trace và đường dẫn tệp | Medium | Mới |
| [#125](https://github.com/angquoc/software-testing-2026-HW02-group/issues/125) | FR-19 (phát hiện khi test FR-01) | FR01-T-02, FR01-S-04, FR01-S-05 | `GET /api/admin/users` trả 200 và danh sách người dùng khi user thường gọi | Critical | Mới |
| [#44](https://github.com/angquoc/software-testing-2026-HW02-group/issues/44#issuecomment-7486168419) | FR-01 | FR01-D-11 đến FR01-D-15, FR01-D-37, FR01-C-02 | Tạo tài khoản khi thiếu Họ Tên (thiếu trường, rỗng, dấu cách, `null`, số), body rỗng hay `{}` | High | Bình luận |
| [#45](https://github.com/angquoc/software-testing-2026-HW02-group/issues/45#issuecomment-7486169337) | FR-01 | FR01-D-16 đến FR01-D-19 | Tạo tài khoản khi thiếu Email (thiếu trường, rỗng, `null`, mảng) | High | Bình luận |
| [#46](https://github.com/angquoc/software-testing-2026-HW02-group/issues/46#issuecomment-7486170378) | FR-01 | FR01-D-26 đến FR01-D-29 | Tạo tài khoản khi thiếu Mật khẩu (thiếu trường, rỗng, `null`, mảng) | High | Bình luận |
| [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47#issuecomment-7486171314) | FR-01 | FR01-D-20 đến FR01-D-25, FR01-E-04 | Tạo tài khoản với Email sai định dạng, kể cả email có dấu cách ở đầu và cuối | High | Bình luận |
| [#48](https://github.com/angquoc/software-testing-2026-HW02-group/issues/48#issuecomment-7486172290) | FR-01 | FR01-D-39, FR01-D-40, FR01-T-04 đến FR01-T-08, FR01-S-03, FR01-E-02 | Nhận 200 khi email đã có; tạo được tài khoản trùng email | High | Bình luận |
| [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49#issuecomment-7486173242) | FR-01 | FR01-D-30 đến FR01-D-35 | Tạo tài khoản với mật khẩu không đủ yêu cầu mạnh | High | Bình luận |
| [#121](https://github.com/angquoc/software-testing-2026-HW02-group/issues/121#issuecomment-7486174172) | FR-02, FR-04 (phát hiện khi test FR-01) | FR01-S-01, FR01-S-02, FR01-E-03 | `POST /api/login` và `GET /api/users/me` trả mật khẩu dạng rõ | High | Bình luận |

Ghi chú:

- Test case sinh viên tự thêm (AI bỏ sót) tìm ra lỗi: FR01-E-02 (#48), FR01-E-03 (#121), FR01-E-04 (#47). Các issue này có label `ai: missed`.
- Issue cũ đã thêm label `hw: HW06`, để trang Issues lọc theo `hw: HW06` có đủ bug của HW06.
- #125 nằm ngoài nhóm endpoint của FR-01. Sinh viên chọn báo vì FR-19 chưa có người nhận và chưa có issue nào cho lỗi này.

Ảnh trang Issues (lọc `hw: HW06`): `bugs/issues_HW06.png` (sinh viên chụp)
