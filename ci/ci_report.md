# CI/CD: Chạy test API bằng Newman trên GitHub Actions

Sinh viên: Nguyễn Thị Ánh Ngọc, 23120061. Repo: `angquoc/software-testing-2026-HW06`.

## 1. Pipeline

File: [`.github/workflows/api-tests.yml`](../.github/workflows/api-tests.yml).

| Mục | Cấu hình |
|---|---|
| Khi nào chạy | Push lên `main` có đổi `postman/**`, `ci/**` hoặc `.github/workflows/**`; chạy tay (`workflow_dispatch`); mỗi ngày lúc 08:00 giờ Việt Nam (`schedule`, cron `0 1 * * *` theo UTC). Postman monitor chỉ gọi được mock server (`reports/postman_features.md` mục 3), nên lịch này là phần chạy định kỳ trên hệ thống thật |
| Máy chạy | `ubuntu-latest`, Node 24 |
| SUT | Checkout `ttbhanh/eshop-sut` đúng commit `85af3ba`, là bản đã dùng cho các lần chạy chính thức. Cài backend bằng `npm ci` |
| Công cụ | Newman 6.2.3 và `newman-reporter-htmlextra`, cài bằng `npm ci` từ `package-lock.json` của repo |
| Collection | `ci/build_ci_collection.js` lọc `postman/23120061_HW06_EShop.postman_collection.json` theo `ci/regression_cases.txt` |
| Environment | `postman/local.postman_environment.json` (`baseUrl` = `http://localhost:3000`) |
| Cách chạy | Lần lượt từng folder FR-01, FR-07, FR-18. Mỗi folder: Bật backend mới (backend tạo lại dữ liệu mẫu khi khởi động), đợi cổng 3000, chạy Newman, tắt backend |
| Kết quả | Bảng requests, test-scripts, assertions của mỗi folder ghi vào trang Summary của run. HTML report tải lên làm artifact `newman-reports` |
| Pass hay fail | Job fail khi Newman của một folder bất kỳ có assertion fail. Các folder còn lại vẫn chạy hết |

Header `X-Student-Id: 23120061` do pre-request script cấp collection gắn vào mọi request, nên lần chạy CI cũng có header này.

## 2. Bộ test chạy trong CI

CI chạy bộ hồi quy (regression), không chạy cả collection. Collection đầy đủ có các test case lộ bug thật của hệ thống. Các bug này đã báo trong Issues và chưa được sửa. Nếu chạy cả collection thì pipeline sẽ luôn đỏ, và một lỗi mới sẽ lẫn vào các lỗi đã biết.

Quy tắc chọn, ghi ở đầu `ci/regression_cases.txt`:

- Lấy các test case đã pass ở lần chạy chính thức (`04_results.md` của mỗi API): FR-01 có 23, FR-07 có 30, FR-18 có 79.
- Cộng thêm 10 ca FR-18 đổi kỳ vọng sau lần chạy chính thức (commit `a475c5b`).
- Tổng cộng 142 test case. Request SETUP của mỗi folder luôn được giữ.
- Trước khi commit, chạy thử trên máy 2 lần với backend mới cho mỗi folder. Cả 2 lần đều 142/142 pass.
- Mã nào trong danh sách không có trong collection thì script dừng với lỗi. Nhờ vậy, một request bị đổi tên sẽ không âm thầm biến mất khỏi CI.

Test case lộ bug không nằm trong bộ này. Khi một bug được sửa, thêm mã của test case tương ứng vào danh sách để CI giữ cho bug đó không quay lại.

## 3. Hai lần chạy mẫu

| Commit | Thay đổi | Run | Kết quả |
|---|---|---|---|
| [`df1888b`](https://github.com/angquoc/software-testing-2026-HW06/commit/df1888b430c4d77d8ba8f43da19b8deac58ddf6c) | Thêm workflow, script lọc và danh sách 142 test case | [#1](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004233191) | Success: 142 test case, 603 assertion, 0 fail |
| [`95f54f1`](https://github.com/angquoc/software-testing-2026-HW06/commit/95f54f1907714111ae57d12df6f6b61321563b91) | Thêm `FR18-D-28` vào danh sách | [#2](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004374946) | Failure: Đúng 1 test case fail (`FR18-D-28`), 1 trên 606 assertion |
| [`cd5e946`](https://github.com/angquoc/software-testing-2026-HW06/commit/cd5e946a8c923cedb7577331cc8199f6c1ba049d) | Bỏ `FR18-D-28` khỏi danh sách | [#3](https://github.com/angquoc/software-testing-2026-HW06/actions/runs/48004504407) | Success, `main` xanh lại |

Số liệu theo folder (lấy từ log run):

| Folder | Run #1 assertion (fail) | Run #2 assertion (fail) |
|---|---|---|
| FR-01 Register | 103 (0) | 103 (0) |
| FR-07 Cart | 132 (0) | 132 (0) |
| FR-18 Orders admin | 368 (0) | 371 (1) |

### Run #1: Mọi test case pass

![Run 1 pass](img/run1_pass.png)

### Run #2: Một test case fail

`FR18-D-28` gửi `PUT /api/admin/orders/:id/status` với `Content-Type: text/plain`. Test mong đợi `400`, hệ thống trả `500` (bug [#132](https://github.com/angquoc/software-testing-2026-HW02-group/issues/132)). Đây là bug thật, không phải test bị làm hỏng cho mục đích minh họa. Các kiểm tra khác của chính ca này vẫn pass (đơn vẫn `pending`), và không ca nào khác bị ảnh hưởng.

![Run 2 fail](img/run2_fail.png)

Log của bước Newman, phần FR-18:

![Run 2 log](img/run2_fail_log.png)

### Run #3: Trở lại xanh

![Run 3 pass](img/run3_pass.png)

## 4. Ghi chú

- GitHub cảnh báo `actions/checkout@v4` và `actions/setup-node@v4` chạy trên Node 20 đã cũ. Cảnh báo này không ảnh hưởng kết quả.
- Lần chạy CI không thay cho lần chạy chính thức. Report chính thức của mỗi API vẫn là `reports/newman/FR-xx_run.html`.
