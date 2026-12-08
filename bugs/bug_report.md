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

## FR-07 Giỏ hàng

- Lần chạy: Newman chính thức 08/12/2026 01:03, EShop commit `85af3ba`, `reports/newman/FR-07_run.html`. Chi tiết từng test case: `features/B_FR-07_GioHang/04_results.md`.
- Đăng issue và bình luận: 08/12/2026.
- 39 test case fail, đều do hệ thống sai đặc tả: 36 test case vào 5 issue cũ (bình luận), 3 test case vào 3 issue mới.

| Issue | Feature | Mã test case | Tóm tắt | Severity | Mới / bình luận |
|---|---|---|---|---|---|
| [#126](https://github.com/angquoc/software-testing-2026-HW02-group/issues/126) | FR-07 | FR07-S-12 | `POST /api/cart`: JSON hỏng trả 400 kèm trang lỗi HTML có stack trace và đường dẫn tệp | Medium | Mới |
| [#127](https://github.com/angquoc/software-testing-2026-HW02-group/issues/127) | FR-07 | FR07-E-04 | `POST /api/cart`: Body gửi với `Content-Type: text/plain` trả 200 và thêm phần tử `null` vào giỏ | Medium | Mới |
| [#128](https://github.com/angquoc/software-testing-2026-HW02-group/issues/128) | FR-07 | FR07-E-07 | `POST /api/cart`: Giỏ lưu nguyên trường lạ client gửi (`total_amount`, `discount`, `role`) | Medium | Mới |
| [#67](https://github.com/angquoc/software-testing-2026-HW02-group/issues/67#issuecomment-7504152440) | FR-07 | FR07-D-26 đến FR07-D-31, FR07-T-09, FR07-E-03 | Nhận `quantity` âm, 0, thập phân, chuỗi, `null`, thiếu, kể cả khi thêm lại sản phẩm đã có | High | Bình luận |
| [#68](https://github.com/angquoc/software-testing-2026-HW02-group/issues/68#issuecomment-7504152923) | FR-07 | FR07-D-15 đến FR07-D-25, FR07-S-03, FR07-S-05, FR07-S-11 | Giỏ lưu `name`, `price` client gửi (tên giả, `<script>`, chuỗi SQLi, giá lệch 1, 0, âm, chuỗi, thiếu) | High | Bình luận |
| [#69](https://github.com/angquoc/software-testing-2026-HW02-group/issues/69#issuecomment-7504153514) | FR-07 | FR07-D-10 đến FR07-D-14, FR07-D-32, FR07-D-33, FR07-C-04, FR07-S-04 | Nhận `id` không tồn tại (999999, 0), thiếu, `null`, chuỗi, thập phân, chuỗi SQLi; body `{}`, `[]` | High | Bình luận |
| [#70](https://github.com/angquoc/software-testing-2026-HW02-group/issues/70#issuecomment-7504154129) | FR-07 | FR07-T-05, FR07-E-02, FR07-E-05 | Thêm lại sản phẩm đã có tạo dòng mới, không cộng số lượng | Medium | Bình luận |
| [#14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7504154529) | FR-08 (phát hiện khi test FR-07) | FR07-T-06, FR07-E-01 | Checkout 200 nhưng giỏ không được xóa | Medium | Bình luận |

Ghi chú:

- Bug chỉ test case sinh viên tự thêm (AI bỏ sót) tìm ra: FR07-E-04 (#127), FR07-E-07 (#128). Hai issue này có label `ai: missed`. FR07-E-01, E-02, E-03, E-05 rơi vào lỗi mà test case AI sinh cũng tìm ra (T-05, T-06, T-09), nên #14, #67, #70 không gắn `ai: missed`.
- Issue cũ đã thêm label `hw: HW06` và label kỹ thuật của test case tìm ra (`technique: state`, `technique: BVA`, `technique: security`). Giữ nguyên `platform: web` của issue gốc.
- FR07-E-07: Phần kiểm quyền bị chặn vì `GET /api/admin/users` cho user thường vào ngay cả trước request (#125), nên không kết luận được giỏ có làm user lên quyền hay không.
- `GET /api/products/2` trả `price` dạng chuỗi trong khi danh sách sản phẩm trả số (thấy lúc chạy thử). Lỗi thuộc API sản phẩm, ngoài FR-07, chưa báo.

## FR-18 Quản lý đơn hàng (admin)

- Lần chạy: Newman chính thức 08/12/2026 10:39, EShop commit `85af3ba`, `reports/newman/FR-18_run.html`. Chi tiết từng test case: `features/C_FR-18_QuanLyDonHang/04_results.md`.
- Đăng issue: 08/12/2026.
- 20 test case fail: 10 do hệ thống sai đặc tả (4 issue mới), 10 là test sai theo giả định đã sửa sau lần chạy (GĐ-03, GĐ-16), không báo.

| Issue | Feature | Mã test case | Tóm tắt | Severity | Mới / bình luận |
|---|---|---|---|---|---|
| [#129](https://github.com/angquoc/software-testing-2026-HW02-group/issues/129) | FR-18 | FR18-S-06, FR18-S-07, FR18-C-03, FR18-C-08, FR18-S-16 | `GET`/`PUT /api/admin/orders`: User thường đọc toàn bộ đơn và đổi trạng thái đơn người khác (không kiểm `role` admin) | Critical | Mới |
| [#130](https://github.com/angquoc/software-testing-2026-HW02-group/issues/130) | FR-11 (phát hiện khi test FR-18) | FR18-S-21 | `GET /api/orders/:id`: User đọc được đơn của người khác (BOLA) | High | Mới |
| [#131](https://github.com/angquoc/software-testing-2026-HW02-group/issues/131) | FR-18 | FR18-T-24 | `PUT /api/admin/orders/:id/status`: Đơn `canceled` chuyển được sang `delivered` (trạng thái cuối không chặn) | High | Mới |
| [#132](https://github.com/angquoc/software-testing-2026-HW02-group/issues/132) | FR-18 | FR18-D-27, FR18-D-28, FR18-D-29 | `PUT /api/admin/orders/:id/status`: Body sai JSON hoặc `Content-Type` sai trả 500 và trang lỗi HTML có stack trace, đường dẫn tệp | Medium | Mới |

Ghi chú:

- Không issue nào gắn `ai: missed`: Cả 4 bug đều do test case AI sinh (S, T, D, C ở S1 đến S4) tìm ra, không phải test tự thêm ở bước `extend`.
- 10 test case fail không báo bug: 9 ca token hỏng trả `403` thay vì `401` (FR18-S-03, S-04, S-05, S-13, S-14, S-15, C-02, C-07, E-04) và FR18-T-06 (admin không hủy được đơn `shipping`). Sau lần chạy, sinh viên sửa GĐ-03 (token hỏng nhận cả `403`) và GĐ-16 (`shipping` sang `canceled` không hợp lệ theo sơ đồ FR-10), nên hành vi hệ thống ở các ca này là hợp lệ (xem `features/C_FR-18_QuanLyDonHang/04_results.md` mục 3, `01_design.md` mục 9).
- #130 ngoài nhóm endpoint của FR-18 (thuộc FR-11), báo vì chưa có issue nào cho lỗi này.
- #132 cùng dạng #124, #126, #65 (body sai trả 500/trang HTML), khác endpoint; #129 cùng gốc thiếu kiểm `role` admin với #125, #107, #60.

Ảnh trang Issues (lọc `hw: HW06`): `bugs/issues_HW06.png` (sinh viên chụp)
