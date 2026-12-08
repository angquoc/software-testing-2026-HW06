# Checklist tự kiểm và bài học

Đi qua checklist của bước trước khi giao. Mục "Rút từ lần làm thật" ghi điều đã gặp thật khi audit một feature (kèm ngày, feature). Các mục khác là kinh nghiệm chung về API testing, **chưa** kiểm chứng trên hệ thống đang test.

Theo quyết định G6: Mục "Rút từ lần làm thật" chỉ ghi bài học **chung** (áp dụng được cho API khác), không ghi bug, mã lỗi hay tên trường cụ thể của hệ thống. Mỗi bài học có mã `L-nn`; đầu file `ai_raw/` ghi các mã đã có lúc sinh, lấy bằng lệnh ở `SKILL.md` (vòng lặp, bước 1) chạy ngay trước khi viết.

## Checklist theo bước

### S0 `spec`

- [ ] Mỗi endpoint của feature có mã `EP-nn`, đủ method, path, xác thực cần gì, tham số (path, query, body), response đã định nghĩa (mã và body).
- [ ] Mỗi quy tắc nghiệp vụ là một dòng `R-nn` có câu trích nguyên văn và vị trí (file, mục).
- [ ] Đã đọc **cả** đặc tả API lẫn SRS (mục chức năng của FR, mục bảo mật, mục quy tắc chung như định dạng lỗi, xác thực).
- [ ] Bảng "Đặc tả không nói" liệt kê mọi chỗ thiếu: Mã lỗi, body lỗi, giới hạn độ dài, kiểu dữ liệu, trường thừa, phân trang, thứ tự sắp xếp.
- [ ] Không có câu nào lấy từ mã nguồn hay từ việc gọi thử.

### S1 `domain`

- [ ] Mọi tham số input (path, query, body, header xác thực) và output quan trọng có `V-nn`.
- [ ] Mỗi biến có lớp hợp lệ và lớp không hợp lệ: Thiếu, rỗng, null, sai kiểu, sai định dạng, ngoài miền, chuỗi rất dài, ký tự đặc biệt (khi có lý do).
- [ ] Biến có miền số hoặc độ dài: Đủ 6 giá trị biên LB-1, LB, LB+1, UB-1, UB, UB+1 (slide S04). Biên không có trong đặc tả thì ghi `GĐ` và câu hỏi.
- [ ] Biến chỉ có một đầu biên (ví dụ số lượng ≥ 1, không có trần): Ghi rõ đầu kia không xác định, chỉ lấy 3 giá trị của đầu có.
- [ ] Biến liệt kê (enum, trạng thái): Mỗi giá trị một lớp hợp lệ, cộng giá trị ngoài danh sách, sai hoa thường.
- [ ] Ràng buộc giữa các biến (ví dụ trùng với dữ liệu đã có) là lớp riêng.

### S2 `state`

- [ ] Có xác định feature có hành vi trạng thái hay không. Không có trạng thái rõ (ví dụ chỉ tạo mới) thì vẫn mô hình trạng thái của tài nguyên liên quan (chưa tồn tại, đã tồn tại) hoặc của phiên (chưa đăng nhập, user, admin), và nói rõ vì sao chọn.
- [ ] Sơ đồ Mermaid và bảng trạng thái khớp nhau.
- [ ] Bảng trạng thái có **mọi** cặp trạng thái × sự kiện; mỗi ô là trạng thái đích (`TR`) hoặc không hợp lệ (`IT`), kèm phản hồi mong đợi.
- [ ] Mỗi lần chuyển có điều kiện (guard) và hành động (tác dụng phụ) nếu đặc tả nói.
- [ ] Trạng thái cuối (không đi tiếp được) có ghi rõ.

### S3 `security`

- [ ] Ma trận có mọi endpoint × (mọi yêu cầu bảo mật của SRS cộng mục OWASP API Top 10 liên quan); ô không áp dụng có lý do ngắn.
- [ ] Đã xét các mục OWASP API Top 10 2023 hay gặp: API1 BOLA (truy cập tài nguyên của người khác bằng id), API2 xác thực (thiếu token, token sai, token hết hạn), API3 thuộc tính (gửi kèm trường cấm như `role`, `price`; response lộ trường nhạy cảm như mật khẩu), API5 phân quyền chức năng (user gọi API admin), injection (SQL, NoSQL) ở tham số chuỗi.
- [ ] Mỗi ô áp dụng được có `SX-nn`, request tấn công cụ thể, kết quả mong đợi có căn cứ.

### S4 `schema`

- [ ] Mỗi endpoint × mỗi mã response trong đặc tả có `SC-nn`, kể cả response lỗi.
- [ ] Schema chỉ lấy từ đặc tả; trường đặc tả không nói kiểu thì ghi `GĐ`.
- [ ] Có `required` cho trường đặc tả bắt buộc; có kiểm trường nhạy cảm **không** xuất hiện khi SRS cấm lộ.
- [ ] Quyết định `additionalProperties` có lý do (mặc định không đặt `false`, vì đặc tả thường không liệt kê hết trường).
- [ ] Schema là JSON hợp lệ (draft-07 hoặc draft-04 cho `tv4`).

### S5 `gen`

- [ ] `check_tc.py format` và `coverage` không ERROR; số test case ≥ mức tối thiểu.
- [ ] Mỗi mục `EC` không hợp lệ, `BV`, `TR`, `IT`, `SX`, `SC` có ít nhất một test case. Mục không phủ có lý do ghi trong mục "Mục không phủ".
- [ ] Mỗi test case có kết quả mong đợi cụ thể (mã status, không ghi "lỗi" chung chung).
- [ ] Tiền điều kiện đủ để chạy độc lập: Tạo dữ liệu bằng request nào, dùng tài khoản nào.
- [ ] Dữ liệu duy nhất (email, tên) có phần thay đổi theo lượt chạy.
- [ ] Không hai test case kiểm cùng một mục với cùng dữ liệu.

### `review`

- [ ] Bản AI đã commit trước khi viết `01_design.md`.
- [ ] Mỗi thay đổi có dòng trong bảng, có ai phát hiện và câu đặc tả.

### `audit`

- [ ] Phiên đề xuất nhãn không phải phiên đã sinh test case.
- [ ] Mọi test case AI có đúng một dòng; nhãn trong VALID, INVALID, INCOMPLETE.
- [ ] Dòng INVALID / INCOMPLETE có bản sửa hoặc ghi "Loại".

### `extend`

- [ ] Đủ số tối thiểu; ưu tiên bảo mật và chuyển trạng thái.
- [ ] Mỗi test case có "Vì sao AI bỏ sót" và "Nguồn ý tưởng".
- [ ] Không trùng test case AI đã có (sau audit).

### `postman`

- [ ] `check_tc.py collection` không ERROR.
- [ ] Mỗi test case cuối (VALID, đã sửa, tự thêm) có đúng một request, tên bắt đầu bằng mã.
- [ ] Pre-request cấp collection gắn `X-Student-Id` và in ra console.
- [ ] Không địa chỉ nào ngoài `{{baseUrl}}`; `baseUrl` là `localhost`.
- [ ] Mỗi request có test status; test body và schema khi kết quả mong đợi có.
- [ ] Request phụ thuộc (cần token, id) chạy sau request tạo ra giá trị; giá trị lưu vào biến collection.

### `run`

- [ ] Checklist trước khi chạy đã được sinh viên xác nhận.
- [ ] Số liệu trong `04_results.md` dán từ `summarize_newman.py`, có lệnh.
- [ ] Test fail được phân loại: Hệ thống sai đặc tả (bug), test sai (sửa ở `postman`), môi trường.

### `bugs`

- [ ] Đã tìm issue cũ trước khi đề xuất tạo mới.
- [ ] Mỗi issue có request, response thật, kết quả mong đợi và câu đặc tả, mã test case, ảnh.
- [ ] Không đăng khi chưa được cho phép.

## Lỗi hay gặp khi AI sinh test case API

Kinh nghiệm chung, dùng để tự rà; chưa kiểm chứng trên hệ thống đang test.

- Kết quả mong đợi chung chung ("trả về lỗi") thay vì mã status cụ thể.
- Tự đặt quy tắc không có trong đặc tả (độ dài mật khẩu, định dạng số điện thoại) rồi viết như thể đặc tả nói.
- Chỉ test đường thành công và lỗi thiếu trường; bỏ sót sai kiểu, null, chuỗi rỗng, khoảng trắng.
- Gộp nhiều lớp không hợp lệ vào một request, nên không biết lỗi nào gây ra response.
- Quên tác dụng phụ: Test "thêm vào giỏ" chỉ kiểm status, không đọc lại giỏ.
- Bỏ sót BOLA: Chỉ test "không có token", không test "token của người khác".
- Bỏ sót mass assignment: Không gửi kèm trường cấm (`role`, `isAdmin`, `price`, `status`).
- Dữ liệu cố định (email cố định) làm test chỉ chạy được một lần.
- Test phụ thuộc thứ tự mà không ghi tiền điều kiện.

## Rút từ lần làm thật

Ghi sau audit mỗi feature. Mỗi dòng: `L-nn` (ngày, feature): Bài học chung. Áp dụng ở bước nào.

- `L-01` (2026-12-07, FR-01): Khi kiểm tra tác dụng phụ qua API đọc dữ liệu mà đặc tả không định nghĩa cấu trúc response, không chỉ dựa vào tên trường suy đoán (dễ gây pass rỗng khi kiểm phủ định); cần ưu tiên kiểm tra hành vi hoặc phân quyền trực tiếp (như gọi API bị cấm bằng token mới) hoặc xác nhận sự tồn tại của tên trường trên bản ghi mẫu có sẵn trước khi assert. Áp dụng ở: S1, S2, S3 (cột kết quả mong đợi có tác dụng phụ), S5, `postman`.
- `L-02` (2026-12-07, FR-07): Mọi request có body JSON phải ghi rõ header `Content-Type: application/json`, cả ở request chính lẫn request tiền điều kiện (đăng ký, đăng nhập, tạo dữ liệu). Không chỉ ghi ở các ca có body đặc biệt. Áp dụng ở: S2 (tiền điều kiện), S5, `postman`.
- `L-03` (2026-12-07, FR-07): Kiểm phủ định ("không có X", "không thấy dữ liệu của người khác") chỉ có nghĩa khi cùng lần đọc đó đã khẳng định thấy một dữ liệu khác. Vì vậy, cho đối tượng được đọc có sẵn một mục đã biết, không để nó rỗng. Áp dụng ở: S1, S3, S5.
- `L-04` (2026-12-08, FR-18): Dữ liệu tiền điều kiện (sản phẩm, giá, tổng tiền) phải đọc từ hệ thống bằng API đọc, không chép từ body mẫu của đặc tả. Body mẫu chỉ là ví dụ, không bảo đảm dữ liệu đó có thật. Áp dụng ở: S2 (tiền điều kiện), S3, S5, `postman`.
- `L-05` (2026-12-08, FR-18): Khi sửa một mục vì thiếu một nhánh kiểm, rà mọi mục cùng kiểu tấn công hoặc cùng lớp để sửa cùng lúc. Áp dụng ở: S3, `review`.
- `L-06` (2026-12-08, FR-18): Khi đổi một giả định sau lần chạy chính thức, sửa theo mọi file đã dùng giả định đó (`01_design.md`, nhãn và bản sửa ở `02_audit.md`, `03_extend.md`, collection), rồi chạy `coverage --final` và `collection` trước khi commit. Không sửa report của lần chạy đã có; `04_results.md` ghi rõ ca fail nào đổi thành test sai và vì sao. Áp dụng ở: `run`.
