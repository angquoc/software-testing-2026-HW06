# Tính năng Postman đã dùng

Sinh viên: Nguyễn Thị Ánh Ngọc, 23120061. Công cụ: Postman (ứng dụng desktop, workspace cá nhân), Newman 6.2.3.

## 1. Danh sách

| # | Tính năng | Dùng thế nào | Bằng chứng |
|---|---|---|---|
| 1 | Workspace | Workspace cá nhân trên Postman, import cả 3 collection và 2 environment | Ảnh mục 2 (thanh trên cùng ghi tên workspace) |
| 2 | Collection, folder | Collection chính chia 3 folder theo API: `FR-01 Register`, `FR-07 Cart`, `FR-18 Orders admin` | `postman/23120061_HW06_EShop.postman_collection.json` |
| 3 | Collection variables | `studentId`; token, id đơn, id sản phẩm sinh trong lúc chạy (`pm.collectionVariables`) | Collection chính, mục `variable` |
| 4 | Environment, environment variables | `local` (`baseUrl` = `http://localhost:3000`, tài khoản seed của SUT); `mock` (`baseUrl` = URL mock server) | `postman/local.postman_environment.json`, `postman/mock.postman_environment.json` |
| 5 | Pre-request script cấp collection | Gắn header `X-Student-Id: 23120061` vào mọi request và in ra Console. Có ở cả 3 collection | `reports/screenshots/postman_console_x_student_id.png` |
| 6 | Pre-request script cấp request | Dựng tiền điều kiện (tạo user, đơn hàng, giỏ hàng); sinh email không trùng cho chạy data-driven | Collection chính; `23120061_HW06_DataDriven` |
| 7 | Test script, assertion | `pm.test`, `pm.expect`: Kiểm status, body, tác dụng phụ | Mọi request trong 3 collection |
| 8 | Kiểm JSON Schema | `pm.response.to.have.jsonSchema` với schema của từng mã response | Collection chính |
| 9 | `pm.sendRequest` | Gọi request phụ trong script: Đọc lại giỏ hàng, danh sách đơn để kiểm tác dụng phụ | Collection chính |
| 10 | Bearer token | Header `Authorization: Bearer {{token}}`, token lấy từ đăng nhập trong script | Collection chính |
| 11 | Postman Console | Xem request thật đã gửi, header `X-Student-Id`, log của script | `reports/screenshots/postman_console_x_student_id.png` |
| 12 | Data-driven run (file dữ liệu) | Một request `POST /api/register` chạy 22 lần, mỗi dòng của `postman/data/fr01_register.csv` là một test case FR-01 đã có (cột `tc`). Chạy bằng Newman `-d`, vì Collection Runner của gói Postman miễn phí không cho dùng file dữ liệu | `postman/23120061_HW06_DataDriven.postman_collection.json`, `reports/newman/data_driven_run.html`, `reports/screenshots/newman_data_driven_report.png`, `reports/screenshots/postman_runner_data_file_paid.png` |
| 13 | Saved examples | Response thật của backend local lưu làm example cho 3 request | `postman/23120061_HW06_Mock.postman_collection.json` |
| 14 | Mock server | Mock tạo từ collection `23120061_HW06_Mock`, không gắn environment, trả các example ở mục 13 | `reports/screenshots/postman_mock_server.png`, `reports/screenshots/postman_monitor_run.png` |
| 15 | Monitor | Monitor chạy collection `23120061_HW06_Mock` trên environment `mock` (gọi vào mock server), lịch mỗi thứ Hai | `reports/screenshots/postman_monitor_run.png` |
| 16 | Lịch chạy định kỳ trên CI (bổ sung cho monitor) | Workflow GitHub Actions chạy bộ hồi quy mỗi ngày 08:00 (giờ Việt Nam) trên SUT thật, vì monitor không gọi được `localhost` | `.github/workflows/api-tests.yml` (`schedule`), `ci/ci_report.md` |
| 17 | Newman CLI, reporter htmlextra | Chạy chính thức từng API, xuất HTML report | `reports/newman/FR-01_run.html`, `FR-07_run.html`, `FR-18_run.html` |
| 18 | Newman trong CI | GitHub Actions chạy bộ hồi quy bằng Newman | `ci/ci_report.md` |

## 2. Data-driven run

- File dữ liệu `postman/data/fr01_register.csv` có 22 dòng, cột `tc, name, email, password, expected`:
  - 10 dòng hợp lệ (FR01-D-01 đến D-10), mong đợi `200`.
  - 6 dòng email sai định dạng (D-20 đến D-25) và 6 dòng mật khẩu không đạt quy tắc (D-30 đến D-35), mong đợi `4xx`.
- Chỗ cần phần không trùng thì ghi `{rand}`. Pre-request script thay `{rand}` bằng chuỗi sinh từ thời gian và số ngẫu nhiên, nên chạy lại nhiều lần không vướng email đã có.
  - Dòng mật khẩu sai cũng cần email mới. Nếu dùng lại email cũ, hệ thống có thể trả `4xx` vì trùng email, test pass sai lý do.
- Collection Runner trong ứng dụng Postman (gói miễn phí) không cho chọn file dữ liệu: Bấm Select File thì hiện hộp thoại yêu cầu nâng cấp gói Solo (ảnh cuối mục này). Vì vậy chạy bằng Newman, công cụ dòng lệnh của Postman, với cùng collection và file dữ liệu:

  ```
  npx newman run postman/23120061_HW06_DataDriven.postman_collection.json -e postman/local.postman_environment.json -d postman/data/fr01_register.csv -r cli,htmlextra --reporter-htmlextra-export reports/newman/data_driven_run.html
  ```

- Kết quả (`reports/newman/data_driven_run.html`, 08/12/2026 14:23): 22 lần lặp, 22 request tới `localhost:3000` đều có header `X-Student-Id`, 44 assertion, 12 fail. Chạy lại lần nữa cho cùng kết quả, không vướng email trùng. 12 dòng fail là D-20 đến D-25 và D-30 đến D-35: Hệ thống trả `200` thay vì `4xx`. Kết quả này khớp lần chạy chính thức FR-01; bug đã báo ở issue [#47](https://github.com/angquoc/software-testing-2026-HW02-group/issues/47) (email) và [#49](https://github.com/angquoc/software-testing-2026-HW02-group/issues/49) (mật khẩu), xem `bugs/bug_report.md`.
- Đây là cách chạy khác của test case đã có, không tính thêm vào số test case của bài.

![Newman data-driven report](screenshots/newman_data_driven_report.png)

Collection Runner yêu cầu gói trả phí khi chọn file dữ liệu:

![Collection Runner data file paywall](screenshots/postman_runner_data_file_paid.png)

## 3. Mock server và monitor

Monitor chạy trên máy chủ của Postman nên không gọi được `localhost`. Vì vậy monitor chạy vào mock server.

- Collection `23120061_HW06_Mock` có 3 request: `GET /api/products` (`200`), `POST /api/register` (`200`), `GET /api/cart` không token (`401`). Mỗi request có một saved example là response thật của backend local (commit `85af3ba`). Chạy collection này trên environment `local` thì 6/6 assertion pass, nên example khớp hệ thống thật.
- Mock server tạo từ collection đó, không gắn environment (mock chỉ trả example, không cần biến).
- Environment `mock` có `baseUrl` là URL của mock (`postman/mock.postman_environment.json`). Giá trị này phải ở chế độ chia sẻ (shared) thì monitor mới đọc được: Monitor chạy trên cloud, giá trị chỉ lưu trên máy không đến được monitor.
- Monitor `23120061_HW06_Mock` chạy collection trên environment `mock`, lịch mỗi thứ Hai 15:00. Lần chạy 08/12/2026 15:31 (vùng US East): 3 request, 6 test pass, 0 lỗi, trạng thái Healthy.

Gửi request tới mock từ ứng dụng Postman:

![Mock server](screenshots/postman_mock_server.png)

Kết quả monitor:

![Monitor](screenshots/postman_monitor_run.png)

Giới hạn: Mock chỉ trả dữ liệu mẫu, nên monitor ở đây chỉ kiểm hợp đồng (status, các trường chính) và việc mock còn sống. Kiểm định kỳ trên hệ thống thật do lịch chạy của CI đảm nhận (mục 4).

## 4. Lịch chạy định kỳ trên CI

Workflow `.github/workflows/api-tests.yml` có lịch `schedule` (cron `0 1 * * *`, tức 08:00 giờ Việt Nam mỗi ngày). Mỗi ngày GitHub Actions bật SUT mới và chạy bộ hồi quy 142 test case. Phần này bổ sung cho monitor: Nó chạy trên hệ thống thật thay vì mock. Cấu hình và các lần chạy xem `ci/ci_report.md`.
