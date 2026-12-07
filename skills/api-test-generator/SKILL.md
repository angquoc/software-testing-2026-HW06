---
name: api-test-generator
description: Sinh test case API từ đặc tả bằng AI, đi từng bước spec (S0, trích đặc tả và câu hỏi mở), domain (S1, phân hoạch miền và giá trị biên theo slide S04), state (S2, mô hình trạng thái, mọi lần chuyển hợp lệ và mọi cặp không hợp lệ theo S06.1), security (S3, SEC của SRS và OWASP API Top 10), schema (S4, JSON Schema mong đợi), gen (S5, ít nhất 35 test case có truy vết), rồi review, audit (nhãn VALID / INVALID / INCOMPLETE), extend (test case AI bỏ sót), postman (collection Postman v2.1 có header X-Student-Id), run (Newman), bugs (GitHub Issues có ảnh). Script kiểm cấu trúc và độ phủ test case. Mỗi lần chạy cho một feature (một nhóm endpoint). Lưu nguyên văn bản AI vào ai_raw/, dừng chờ sinh viên review. Dùng khi người dùng nói "sinh test case API", "API testing", "test case từ API spec", "làm S0 (S1...S5) cho FR", "domain / state / security / schema cho API", "audit test case AI", "extend", "Postman collection", "Newman", "làm bước tiếp theo" cho thư mục feature API. Không dùng để gọi API của môi trường thật (staging, production) hay địa chỉ ngoài localhost; không tạo hay sửa report của lần chạy chính thức.
---

# AI-driven API test generator

Skill này dẫn AI sinh test case cho **một feature API** (một nhóm endpoint) từ đặc tả, **từng bước một** theo các kỹ thuật đã học, như một trợ lý có kỷ luật chứ không phải máy sinh test case một phát. Sinh viên review ở mọi bước và chịu trách nhiệm về bộ test case cuối. Mọi output của AI giữ nguyên văn để làm bằng chứng cho audit, phần "AI bỏ sót gì và vì sao", AI Critique và AI Audit Report.

Skill viết trước khi làm bài (HW06, EShop) từ đề bài, slide S04 Domain Testing, S06.1 State Transition, S11.1 Security, slide API Testing, và các quyết định thiết kế của sinh viên (G1 đến G7, xem `references/rules.md` mục 12). Mẫu Postman trong `references/postman-patterns.md` đã chạy được trên Newman 6.2.3. Mục "Rút từ lần làm thật" trong `references/lessons.md` được bổ sung sau audit mỗi feature. Đọc `references/lessons.md` trước khi giao bất kỳ bước nào.

## Phạm vi

| Bước | Nội dung | Ai làm |
|---|---|---|
| S0 `spec` | Trích nguyên văn đặc tả của feature: Endpoint, tham số, response đã định nghĩa, SEC liên quan, chỗ đặc tả không nói | AI; sinh viên gọi thử mỗi endpoint một lần (khảo sát) |
| S1 `domain` | Biến input và output, lớp tương đương, giá trị biên (slide S04) | AI |
| S2 `state` | Trạng thái, sự kiện, sơ đồ, bảng mọi cặp trạng thái và sự kiện (slide S06.1) | AI |
| S3 `security` | Ma trận endpoint × SEC × OWASP API Top 10 (2023) áp dụng được | AI |
| S4 `schema` | JSON Schema mong đợi cho mỗi endpoint và mã response, chỉ từ đặc tả | AI |
| S5 `gen` | Ít nhất 35 test case từ S1 đến S4, mỗi test case có truy vết; kiểm độ phủ bằng script | AI |
| `review` | Duyệt S0 đến S4, bảng "Thay đổi so với bản AI" | **Sinh viên** quyết; AI soạn file |
| `audit` | Nhãn VALID / INVALID / INCOMPLETE từng test case AI sinh, lý do, bản sửa | Người không phải phiên sinh đề xuất; **sinh viên** chốt |
| `extend` | Test case AI bỏ sót, vì sao bỏ sót | **Sinh viên**; AI soạn file theo ý sinh viên |
| `postman` | Collection Postman v2.1 từ bộ test case cuối | AI; sinh viên import, chạy thử, sửa |
| `run` | Lần chạy Newman chính thức; tóm tắt kết quả | **Sinh viên** chạy; AI tóm tắt bằng script |
| `bugs` | Bình luận issue cũ hoặc tạo issue mới có ảnh; bug report | AI soạn; sinh viên chốt và cho phép đăng |

## Bước 0: Xác định ngữ cảnh (đầu mỗi phiên)

1. **Đọc quy trình của dự án.** Nếu dự án có `WORKFLOW.md`, đọc trước tiên. Quy tắc của dự án **ưu tiên hơn** mặc định của skill; chỗ nào dự án không nói thì dùng `references/rules.md`.
2. **Xác định**, hỏi người dùng nếu chưa rõ:
   - Feature đang làm (mã FR, nhóm endpoint) và thư mục `<api>` của nó. Không ghi đè file của feature khác.
   - Đặc tả (oracle): Đặc tả API, SRS, danh sách yêu cầu bảo mật. Nguồn được đọc và không được đọc (dự án quyết).
   - Mã test case (tiền tố, ví dụ `FR01`), số test case tối thiểu (mặc định 35), MSSV (header `X-Student-Id`).
   - Hệ thống đang test: Địa chỉ (phải là `localhost` hoặc `127.0.0.1`), cách bật, cách reset dữ liệu.
3. **Xác định bước hiện tại** từ các file trong `<api>`:

   | Đã có | Bước tiếp theo |
   |---|---|
   | Chưa có `ai_raw/s0_spec.md` | S0 `spec` |
   | Có `s0` đến `s(n-1)`, chưa có `ai_raw/s<n>_*.md` (n từ 1 tới 5) | Bước S<n> |
   | Có `ai_raw/s5_testcases.md`, chưa có `01_design.md` | `review` |
   | Có `01_design.md`, chưa có `02_audit.md` | `audit` |
   | `02_audit.md` còn ô "SV chốt" trống | Chờ sinh viên chốt audit |
   | Chưa có `03_extend.md` | `extend` |
   | Chưa có `ai_raw/collection.json` | `postman` |
   | Có collection đã review, chưa có report chính thức trong thư mục report | `run` (chờ sinh viên chạy) |
   | Có report, chưa có `04_results.md` | `run` (tóm tắt) |
   | Có test fail do hệ thống sai đặc tả chưa có issue | `bugs` |

4. **Bắt đầu từ giữa chừng:** Rà các file đã có theo `references/rules.md` mục 11, báo những gì thiếu. **Không tự viết lại**; chờ sinh viên quyết định.
5. **Nạp tài liệu:** Luôn đọc `references/rules.md` và `references/lessons.md` (đọc lại `lessons.md` trước **mỗi** bước, xem bước 1 của vòng lặp); đọc `references/step-<bước>.md` của bước sắp làm; bước `postman`, `run` đọc thêm `references/postman-patterns.md`.

## Quy tắc cứng

Chi tiết ở `references/rules.md`. Tóm tắt:

- **Oracle là đặc tả**, không phải hành vi hiện tại của hệ thống hay mã nguồn. Test fail vì hệ thống sai đặc tả là kết quả đúng; không sửa kết quả mong đợi cho khớp hệ thống. Chỗ đặc tả không nói: Ghi giả định `GĐ-nn` hoặc câu hỏi `CH-<bước>-nn`, không tự đặt quy tắc.
- **Hộp đen khi thiết kế:** S0 đến S5 không đọc mã nguồn hệ thống, không gọi API. Ảnh khảo sát S0 chỉ dùng từ bước `postman` (lấy tên trường thật để viết script), không dùng làm kết quả mong đợi.
- **Mỗi lượt một bước**, xong thì dừng chờ sinh viên. Không gộp nhiều bước trong một lượt.
- **Không bao giờ sửa hay ghi đè file trong `ai_raw/`** sau khi đã giao. Làm lại thì lưu file mới `_v2`, `_v3`, đầu file ghi lần sửa, thời gian, lý do. Bản viết lại đi lại đủ pha B và C như bản đầu (tự kiểm, giao, dừng, commit riêng).
- **Mã và truy vết:** Mục thiết kế có mã (`EC`, `BV`, `TR`, `IT`, `SX`, `SC`); mỗi test case ghi mã mục nó phủ. Trước khi giao S5 phải chạy `scripts/check_tc.py coverage`; mục chưa phủ thì bổ sung test case hoặc ghi lý do.
- **Audit không do phiên đã sinh test case đề xuất** (để không tự chấm bài mình). Sinh viên chốt từng nhãn.
- **Chỉ gọi `localhost` hoặc `127.0.0.1`.** Địa chỉ khác, kể cả do người dùng đưa, thì dừng và hỏi lại.
- **Report chính thức chỉ đến từ lần chạy của sinh viên.** AI không tạo, không sửa, không xóa file trong thư mục report; chạy thử ghi ra thư mục tạm.
- **Mọi request có header `X-Student-Id`** gắn ở pre-request script cấp collection và in ra console.
- **Đăng ra ngoài** (tạo issue, bình luận) chỉ khi sinh viên đã duyệt nội dung và cho phép rõ ràng.
- **AI không tự commit.** Chỉ đưa commit message và lệnh.
- **Văn bản** tiếng Việt; tên request, tên biến, commit tiếng Anh; không dùng dấu `—`, `–` và `·`; chữ đầu sau dấu `:` viết hoa.

## Vòng lặp cho mỗi bước S0 đến S5

**Pha A: Chuẩn bị**

1. Đọc bản AI của các bước trước trong feature này (và `01_design.md` nếu đã có). Đọc lại `references/lessons.md` từ ổ đĩa, kể cả khi đã đọc trước đó trong phiên: Skill có thể được thêm bài học giữa chừng (sau audit của feature khác). Ngay trước khi viết, chạy `grep -n "L-[0-9][0-9]" <skill>/references/lessons.md` và chép các mã tìm được vào dòng "Bài học đã có lúc sinh" của header; áp các bài học đó khi viết.
2. Xem mục "Hỏi trước khi viết" của `references/step-<bước>.md`. Quyết định nào ảnh hưởng tới cấu trúc cả bản thì **hỏi trước khi viết**, vì `ai_raw/` không sửa được sau khi giao.

**Pha B: Viết bản AI**

3. Viết `ai_raw/s<n>_<bước>.md` theo mẫu `assets/templates/ai_raw_header.md` và mục "Nội dung bản AI" của file hướng dẫn bước.
4. **Tự kiểm** trên file vừa lưu (script đọc file trên ổ đĩa): `check_tc.py format`; với S5 thêm `check_tc.py coverage`. Lỗi script báo thì sửa tại chỗ và ghi ở "Đã sửa trước khi giao". Đi qua checklist của bước trong `references/lessons.md`.

**Pha C: Dừng**

5. Báo sinh viên: Tóm tắt ngắn (số mục, số test case, độ phủ nếu là S5), câu hỏi cần quyết, commit message cho bản AI. Dừng.

## Tóm tắt các bước

| Bước | Đầu ra | Hướng dẫn |
|---|---|---|
| S0 `spec` | `ai_raw/s0_spec.md`; sinh viên chụp `survey/` | `references/step-spec.md` |
| S1 `domain` | `ai_raw/s1_domain.md` | `references/step-domain.md` |
| S2 `state` | `ai_raw/s2_state.md` | `references/step-state.md` |
| S3 `security` | `ai_raw/s3_security.md` | `references/step-security.md` |
| S4 `schema` | `ai_raw/s4_schema.md` | `references/step-schema.md` |
| S5 `gen` | `ai_raw/s5_testcases.md` | `references/step-gen.md` |
| `review` | `01_design.md` | `references/step-review.md` |
| `audit` | `02_audit.md` (cột đề xuất do phiên khác điền, sinh viên chốt) | `references/step-audit.md` |
| `extend` | `03_extend.md` | `references/step-extend.md` |
| `postman` | `ai_raw/postman.md`, `ai_raw/collection.json`, collection và environment trong thư mục Postman | `references/step-postman.md` |
| `run` | Report Newman (sinh viên chạy), `04_results.md` | `references/step-run.md` |
| `bugs` | Issue, `bugs/bug_report.md` | `references/step-bugs.md` |

## Điểm dừng chờ sinh viên

- Trước khi viết bản AI của một bước, nếu có quyết định ảnh hưởng tới cấu trúc cả bản.
- Sau bản AI của **mỗi** bước S0 đến S5, kể cả mỗi bản viết lại `_vN`.
- `review`: Sau bản nháp `01_design.md`.
- `audit`: Sau khi giao `02_audit.md` có cột đề xuất; chờ sinh viên chốt mọi nhãn.
- `extend`: Trước khi viết (sinh viên nêu ý tưởng); sau bản nháp.
- `postman`: Sau bản AI; sau mỗi lượt chạy thử và đề xuất sửa.
- `run`: Trước lần chạy chính thức (checklist); sau bản tóm tắt.
- `bugs`: Sau bảng đề xuất; trước mỗi lệnh đăng ra ngoài.
- Bất cứ lúc nào thiếu thông tin mà chỉ người dùng cung cấp được.

## Tài nguyên

- `references/rules.md`: Nguồn được đọc, oracle, câu hỏi mở, thư mục và mã, `ai_raw/`, bảng review, chạy thử và chạy chính thức, commit, định dạng, rà bước trước, quyết định thiết kế G1 đến G7.
- `references/lessons.md`: Checklist tự kiểm theo bước; mục "Rút từ lần làm thật".
- `references/postman-patterns.md`: Mẫu collection v2.1, header `X-Student-Id`, kiểm schema, nối biến, dữ liệu duy nhất, data-driven, lệnh Newman (đã chạy trên Newman 6.2.3).
- `references/step-*.md`: Hướng dẫn từng bước, kèm "Hỏi trước khi viết" và "Nội dung bản AI".
- `assets/templates/`: `ai_raw_header.md`, `testcases_table.md`, `changes_table.md`, `audit.md`, `extend.md`, `results.md`.
- `scripts/check_tc.py`: Kiểm máy móc (không đánh giá nội dung):

  ```bash
  python -I <skill>/scripts/check_tc.py coverage <api>                 # S5: mục thiết kế ở ai_raw/s1..s4, test case ở ai_raw/s5
  python -I <skill>/scripts/check_tc.py coverage <api> --final [--list] # bộ cuối: Mục ở 01_design.md; test case = AI theo nhãn chốt + bản sửa + 03_extend.md
  python -I <skill>/scripts/check_tc.py audit <api>                    # mọi test case AI có đúng 1 dòng audit, nhãn hợp lệ, đếm
  python -I <skill>/scripts/check_tc.py extend <api> [--min 5]
  python -I <skill>/scripts/check_tc.py changes <file.md>              # bảng "Thay đổi so với bản AI"
  python -I <skill>/scripts/check_tc.py collection <collection.json> <environment.json> [<api>] [--same <api>/ai_raw/collection.json]
  python -I <skill>/scripts/check_tc.py format <file.md>...
  ```

- `scripts/summarize_newman.py`: Đọc report JSON của Newman, in bảng kết quả theo mã test case (pass / fail, mã response, assertion fail):

  ```bash
  python -I <skill>/scripts/summarize_newman.py <report>.json [--md]
  ```
