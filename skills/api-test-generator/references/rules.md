# Quy tắc chung

Đây là mặc định của skill. Nếu dự án có tài liệu quy trình riêng (ví dụ `WORKFLOW.md`), tài liệu đó ưu tiên hơn.

## Mục lục

1. Nguồn được đọc và địa chỉ được gọi
2. Oracle và kết quả mong đợi
3. Khi thiếu thông tin
4. Thư mục, tên file và mã
5. Bản AI trong `ai_raw/`
6. Bảng test case
7. Bản review và bảng "Thay đổi so với bản AI"
8. Chạy thử và chạy chính thức
9. Commit
10. Định dạng văn bản
11. Rà bước trước
12. Quyết định thiết kế của generator (G1 đến G7)

---

## 1. Nguồn được đọc và địa chỉ được gọi

| Được đọc | Không được đọc |
|---|---|
| Đề bài, tài liệu quy trình và README của dự án | Prompt log, ghi chú cá nhân, checklist của sinh viên |
| Đặc tả API, SRS (kể cả danh sách yêu cầu bảo mật) | Log phiên AI (ví dụ file `.jsonl`) |
| Slide kỹ thuật dự án cho phép | **Mã nguồn** của hệ thống đang test (backend, frontend), ở mọi bước |
| Chính skill này; file trong thư mục `<api>` đang làm | Bài cũ, bài của thành viên khác, issue cũ (tới bước `bugs`) |
| Từ bước `postman`: Ảnh khảo sát `survey/`, thư mục `<api>` khác (để dùng lại request chuẩn bị dữ liệu) | Thư mục `<api>` khác trong lúc làm S0 đến S5 |
| `run`: Report JSON của Newman | Mọi file dự án ghi là cấm |
| `bugs`: README và template issue của repo nhóm; issue trên repo nhóm (đọc bằng `gh`) | |

Liệt kê thư mục để biết tên file không phải là đọc nội dung, nhưng không mở file bị cấm dù tên có vẻ hữu ích.

**Địa chỉ được gọi:** Chỉ `localhost`, `127.0.0.1`. Collection hay environment có địa chỉ khác thì không chạy, báo sinh viên. Không bao giờ dùng tài khoản, khóa hay địa chỉ của môi trường thật. S0 đến S5 không gọi API nào (thiết kế hộp đen từ đặc tả).

## 2. Oracle và kết quả mong đợi

- Kết quả mong đợi (mã trạng thái, trường trong body, thông báo, tác dụng phụ) lấy từ đặc tả API hoặc SRS. Mỗi kết quả mong đợi có cột "Căn cứ" trỏ về câu đặc tả (tên file, mục, câu trích ngắn) hoặc mã giả định `GĐ-nn`.
- Hệ thống trả khác đặc tả là **bug**, không phải test sai. Không đổi kết quả mong đợi cho khớp hệ thống, không xóa test case để kết quả đẹp.
- Ảnh khảo sát S0 và lần chạy thử chỉ cho biết hệ thống **đang** làm gì. Chúng được dùng để: Lấy tên trường thật khi viết script (bước `postman`); phát hiện chỗ đặc tả mơ hồ (ghi câu hỏi). Không được dùng làm căn cứ cho kết quả mong đợi.
- Chỗ đặc tả không nói (mã lỗi cụ thể, hình dạng body lỗi, giới hạn độ dài): Kết quả mong đợi dựa trên giả định phải ghi `GĐ-nn` ở cột "Căn cứ", và giả định có lý do (thông lệ REST, OWASP, SRS mục khác). Không viết như thể đặc tả đã nói.
- Một test case kiểm nhiều thứ thì ghi đủ: Status, body (trường nào, giá trị gì), schema (mã `SC-nn`), tác dụng phụ (gọi API nào để kiểm, mong đợi gì).

## 3. Khi thiếu thông tin

- Đặc tả hoặc dự án không nói: Ghi câu hỏi mở `CH-<bước>-nn` có phương án đánh chữ cái, kèm đề xuất của AI và lý do. Không tự chọn khi lựa chọn ảnh hưởng tới kết quả mong đợi.
- Câu hỏi không chặn được việc viết (AI vẫn viết được với một giả định) thì ghi giả định `GĐ-nn` và câu hỏi cùng lúc, nói rõ test case nào phụ thuộc.
- Không bù chỗ thiếu bằng cách đọc mã nguồn, gọi thử API trong S0 đến S5, hay đoán rồi viết như thể đã biết.

Mã câu hỏi: `CH-<bước>-nn`, mỗi bước đánh số lại từ `01` (`CH-spec-01`, `CH-domain-02`). Giả định `GĐ-nn` đánh số liên tục trong cả feature (S1 tiếp số của S0), để test case trỏ về không nhầm.

## 4. Thư mục, tên file và mã

Mặc định (dự án đổi được trong `WORKFLOW.md`):

```
<api>/                      Một feature (một nhóm endpoint)
├── ai_raw/
│   ├── s0_spec.md
│   ├── s1_domain.md
│   ├── s2_state.md
│   ├── s3_security.md
│   ├── s4_schema.md
│   ├── s5_testcases.md
│   ├── postman.md          Đầu file, bảng ánh xạ test case và request, environment
│   └── collection.json     Collection v2.1 nguyên văn (chỉ folder của feature)
├── survey/                 Ảnh sinh viên gọi thử mỗi endpoint (S0)
├── 01_design.md            Bản duyệt S0 đến S4 + bảng thay đổi
├── 02_audit.md             Audit từng test case AI sinh
├── 03_extend.md            Test case tự thêm
└── 04_results.md           Kết quả chạy từng test case
```

Mã mục thiết kế (dùng ở cột "Truy vết" của test case):

| Bước | Mã | Ý nghĩa |
|---|---|---|
| S0 | `EP-nn` | Endpoint (method + path) |
| S0 | `R-nn` | Một yêu cầu, quy tắc trích từ đặc tả (câu trích) |
| S1 | `V-nn` | Biến input hoặc output |
| S1 | `EC-nn` | Lớp tương đương (ghi hợp lệ / không hợp lệ) |
| S1 | `BV-nn` | Giá trị biên |
| S2 | `ST-nn` | Trạng thái |
| S2 | `EV-nn` | Sự kiện |
| S2 | `TR-nn` | Lần chuyển hợp lệ |
| S2 | `IT-nn` | Cặp trạng thái và sự kiện không hợp lệ |
| S3 | `SX-nn` | Một ô áp dụng được của ma trận endpoint × yêu cầu bảo mật |
| S4 | `SC-nn` | Schema của một endpoint với một mã response |

Mã test case: `<FR>-<Nhóm>-nn`, ví dụ `FR01-D-01`. Nhóm: `D` Domain, `T` Transition, `S` Security, `C` Contract (schema), `E` test case tự thêm ở `extend`. Số thứ tự hai chữ số, đánh riêng trong mỗi nhóm. Mã không đổi sau audit; test case bị loại vẫn giữ mã trong `02_audit.md`.

## 5. Bản AI trong `ai_raw/`

- Đầu file theo `assets/templates/ai_raw_header.md`: Bước, feature, thời gian tạo (lệnh shell), công cụ và model, căn cứ (file đã đọc), đã sửa gì trước khi giao.
- Thứ tự trước khi giao: Lưu file, chạy `check_tc.py` (script đọc file trên ổ đĩa), sửa tại chỗ lỗi script báo, ghi lỗi đã sửa ở đầu file ("Đã sửa trước khi giao: ..."), rồi mới dừng chờ sinh viên. "Giao" là lúc dừng chờ sinh viên; từ đó file không sửa nữa. Không gọi API để kiểm.
- Không chép prompt vào file (prompt đã có trong prompt log).
- Sau khi giao, không sửa, không ghi đè. Lỡ sửa thì khôi phục bằng `git checkout -- <file>`.
- Bản viết lại `_v2`, `_v3`: Ghi lần sửa, thời gian, lý do, bản trước. Bản viết lại đi lại đủ vòng như bản đầu: Tự kiểm, giao, dừng chờ sinh viên duyệt, commit riêng (đuôi `(AI draft)`). Bước sau dùng bản mới nhất.
- `collection.json` là JSON thuần (không có đầu file Markdown), gồm khung collection và folder của feature. Đầu file, bảng ánh xạ, environment nằm ở `postman.md`. Ở commit bản AI, folder của feature trong collection của dự án phải giống hệt (`check_tc.py collection ... --same <api>/ai_raw/collection.json`).

## 6. Bảng test case

Cột (theo thứ tự, dùng ở `s5_testcases.md`, `02_audit.md` mục bản sửa, `03_extend.md`):

`Mã | Tiêu đề | Nhóm | Truy vết | Tiền điều kiện | Request | Kết quả mong đợi | Căn cứ`

- Tiêu đề: Hành động + chức năng + điều kiện, ví dụ "Đăng ký với email đã tồn tại".
- Nhóm: `Domain`, `Transition`, `Security`, `Contract` (khớp chữ cái trong mã).
- Truy vết: Một hoặc nhiều mã mục thiết kế, cách nhau bằng dấu phẩy, ví dụ `EC-03, BV-02`. Test case Security trỏ `SX-nn`; Contract trỏ `SC-nn`; Transition trỏ `TR-nn` hoặc `IT-nn`.
- Tiền điều kiện: Trạng thái dữ liệu cần có và cách tạo (request nào chạy trước). "Không" nếu không cần.
- Request: `METHOD /path`, header cần thiết (ví dụ `Authorization: Bearer <token user>`), body JSON ngắn gọn trong `code`. Giá trị duy nhất ghi dạng mẫu, ví dụ `user_<timestamp>@test.com`.
- Kết quả mong đợi: Status; body; schema `SC-nn`; tác dụng phụ (gọi gì để kiểm).
- Căn cứ: `api_specification.md` mục ..., `SRS` mục ..., hoặc `GĐ-nn`.
- Ô trong bảng Markdown không chứa ký tự `|` (viết `\|` nếu bắt buộc) và không xuống dòng (dùng `<br>`).

Một test case kiểm **một** điều chính. Không gộp hai lớp không hợp lệ vào một request (lỗi che nhau). Lớp hợp lệ có thể gộp khi một request hợp lệ phủ nhiều lớp hợp lệ cùng lúc (slide S04).

## 7. Bản review và bảng "Thay đổi so với bản AI"

- `01_design.md` là bản đầy đủ của S0 đến S4 sau khi sinh viên duyệt (không chỉ phần sửa), để bước sau và người chấm đọc một file.
- Bảng theo `assets/templates/changes_table.md`, cột: `Vị trí | Thay đổi | Loại | Vì sao AI sai / bỏ sót | Căn cứ`.
  - Loại: `Sai` (trái đặc tả), `Thiếu` (đặc tả có mà AI không đưa), `Thừa` (AI tự đặt quy tắc, trùng lặp), `Mơ hồ` (không kiểm chứng được), `Quyết định của SV` (AI không sai, sinh viên chọn khác).
  - Vì sao AI sai / bỏ sót: Mở đầu bằng `Prompt` (prompt thiếu thông tin), `Giới hạn model` (model không biết, suy luận sai) hoặc `Đặc thù API` (hành vi riêng của hệ thống mà không gọi thử thì không biết), kèm giải thích ngắn. Bỏ trống chỉ khi Loại là `Quyết định của SV`.
- Cột "Căn cứ" ghi **ai phát hiện** (sinh viên đọc bản AI, sinh viên thấy khi khảo sát, AI chỉ ra khi sinh viên hỏi) và câu đặc tả; không rõ thì hỏi sinh viên.
- Ghi mọi thay đổi về nội dung; không ghi thay đổi thuần hình thức.
- Kiểm bằng `check_tc.py changes`.

## 8. Chạy thử và chạy chính thức

| | Chạy thử (gỡ lỗi) | Chạy chính thức |
|---|---|---|
| Ai chạy | Sinh viên trong Postman, hoặc AI bằng Newman khi sinh viên nhờ | **Sinh viên** |
| Nơi ghi report | Thư mục tạm bị `.gitignore` chặn (ví dụ `_try/`) | Thư mục report của dự án |
| Trước khi chạy | Hệ thống đang chạy ở `localhost` | Restart hệ thống (reset dữ liệu), checklist ở `step-run.md` |
| Dùng cho | Sửa collection ở bước `postman` | Nộp bài, `04_results.md`, `bugs` |

- AI không tạo, không sửa, không xóa file trong thư mục report chính thức.
- Lần chạy hỏng (hệ thống chết giữa chừng, quên restart) thì sinh viên quyết định chạy lại.

## 9. Commit

- Theo quy ước của dự án. Mặc định: `[<phạm vi>][<bước>] <Verb> <nội dung>`, tiếng Anh, động từ mệnh lệnh, không dấu chấm cuối.
- Tách commit để lịch sử cho thấy phần AI viết và phần sinh viên sửa: Mỗi bản AI một commit (đuôi `(AI draft)`); bản duyệt, audit, extend, collection sau chạy thử, lần chạy chính thức mỗi thứ một commit.
- Trước khi sửa file vừa chép từ `ai_raw/` (ví dụ collection): Kiểm bản AI đã commit chưa (`git status --short <file>`, `git log -1 -- <file>`). Chưa thì dừng, đưa lệnh commit bản AI.
- AI không tự commit; đưa message và lệnh `git add` / `git commit` cho sinh viên.

## 10. Định dạng văn bản

- Tiếng Việt; tên request, tên biến, commit bằng tiếng Anh.
- Không dùng dấu `—`, `–` và dấu `·`.
- Chữ cái đầu tiên sau dấu ":" viết hoa (trừ code, tên label, đường dẫn, giờ).
- Không in đậm nhãn đầu gạch đầu dòng, không emoji trong file nộp.

## 11. Rà bước trước

Khi bắt đầu từ giữa chừng, hoặc trước `postman`, kiểm:

- Có đủ `ai_raw/s0` đến `s5`; mỗi mục thiết kế có mã; `check_tc.py coverage <api>` chạy được.
- `01_design.md` có đủ S0 đến S4 bản duyệt và bảng thay đổi đúng cột (`check_tc.py changes`).
- `02_audit.md`: Mọi test case AI sinh có đúng một dòng, cột "SV chốt" không trống (`check_tc.py audit`).
- `03_extend.md` đủ số test case tối thiểu (`check_tc.py extend`).
- Bộ cuối phủ đủ (`check_tc.py coverage <api> --final`).
- Báo những gì thiếu, không tự viết lại.

## 12. Quyết định thiết kế của generator (G1 đến G7)

Sinh viên chốt ngày 07/12/2026, trước khi viết skill.

| Mã | Câu hỏi | Chốt | Hệ quả trong skill |
|---|---|---|---|
| G1 | Đầu vào | Đọc thẳng đặc tả API và SRS (Markdown), không qua OpenAPI | S0 trích nguyên văn đặc tả thành danh sách `EP`, `R` có mã, để bù cho đặc tả không có cấu trúc |
| G2 | Phạm vi một lần chạy | Một feature (một nhóm endpoint) | Mọi bước làm trong một thư mục `<api>` |
| G3 | Mức phủ | Domain: Biên 3 giá trị theo slide S04 (LB-1, LB, LB+1, UB-1, UB, UB+1). State: Mọi lần chuyển hợp lệ (0-switch) cộng mọi cặp không hợp lệ trong bảng trạng thái; không làm 1-switch. Security: Ma trận endpoint × (yêu cầu bảo mật của SRS cộng mục OWASP API Top 10 (2023) liên quan); mỗi ô áp dụng được (`SX`) ít nhất 1 test case, ô không áp dụng ghi lý do. Schema: Mỗi endpoint với mỗi mã response trong đặc tả ít nhất 1 test case | Mục tiêu ở `step-domain.md`, `step-state.md`, `step-security.md`, `step-schema.md`; `check_tc.py coverage` đo |
| G4 | Kiểm tự động | Kiểm cấu trúc (ít nhất 35 test case, mã không trùng, đủ cột, có truy vết) cộng độ phủ (mỗi mục S1 đến S4 có test case phủ, in %) | `scripts/check_tc.py` |
| G5 | Đầu ra | Bảng test case Markdown cộng collection Postman v2.1; Excel sinh ngoài generator | Bước `postman`; Excel không thuộc skill |
| G6 | Học giữa các feature | Sau audit mỗi feature, ghi bài học **chung** vào `lessons.md` mục "Rút từ lần làm thật"; không ghi bug cụ thể | Bản AI của feature sau không còn "AI thuần": Đầu file `ai_raw/` ghi số bài học đã có lúc sinh; report nói rõ |
| G7 | Hiện thực | Agent Skill của Claude Code, kèm script Python kiểm | Skill này |
