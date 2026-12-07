# AI test generator: Pseudocode

Generator là Agent Skill `api-test-generator` (thư mục `skills/api-test-generator/`) chạy trong Claude Code, kèm 2 script Python kiểm và tóm tắt. Thiết kế theo quyết định G1 đến G7 của sinh viên (`WORKFLOW.md` mục 8). Sơ đồ ở `generator/` do sinh viên tự vẽ.

Quy ước: `AI(...)` là một lượt Claude làm theo hướng dẫn bước của skill; `STUDENT(...)` là việc sinh viên làm hoặc quyết định; `CHECK(...)` là `scripts/check_tc.py`.

```text
INPUT
  spec      = api_specification.md, README.md (SRS, gồm SEC-01..SEC-07)      # G1: Markdown, không qua OpenAPI
  feature   = một FR và nhóm endpoint của nó                                  # G2: Mỗi lần chạy một FR
  slides    = S04 Domain, S06.1 State Transition, S11.1 Security, API Testing
  lessons   = lessons.md mục "Rút từ lần làm thật" (bài học chung từ FR trước) # G6
  MIN_TC    = 35

OUTPUT
  test cases Markdown (ai_raw/s5, 02_audit, 03_extend)                        # G5
  Postman collection v2.1 + environment                                       # G5
  Newman report, 04_results.md, issue

PROCEDURE generate(feature):
  api_dir = features/<feature>/

  # Bước 0: Ngữ cảnh
  rules = read(WORKFLOW.md) overriding read(skill/rules.md)
  step  = first step whose output file is missing in api_dir

  # Bước S0 đến S4: Thiết kế, mỗi lượt một bước, dừng chờ người
  FOR step IN [spec, domain, state, security, schema]:
      questions = AI.ask_before_writing(step)                # quyết định ảnh hưởng cả bản
      IF questions: STUDENT.answer(questions)
      draft = AI.write(step, inputs = spec + latest drafts of previous steps + lessons)
          spec     -> EP-nn (endpoint), R-nn (câu trích), bảng "đặc tả không nói" (CH, GĐ)
          domain   -> V-nn, EC-nn (lớp hợp lệ / không hợp lệ),
                      BV-nn: với mỗi biên LB, UB lấy LB-1, LB, LB+1, UB-1, UB, UB+1   # G3
          state    -> ST-nn, EV-nn, sơ đồ Mermaid,
                      bảng trạng thái đủ |ST| x |EV| ô: mỗi ô là TR-nn hoặc IT-nn      # G3: 0-switch + cặp không hợp lệ
          security -> ma trận EP x (SEC-01..07 + mục OWASP API Top 10 (2023) liên quan):
                      ô là SX-nn hoặc N/A kèm lý do                                    # G3
          schema   -> SC-nn: JSON Schema cho mỗi EP x mã response                      # G3
      deliver(step, draft, checks = [CHECK.format])

  # Bước S5: Sinh test case từ các mục có mã
  tcs = []
  FOR item IN all items EC, BV, TR, IT, SX, SC of S1..S4:
      tcs += AI.make_testcase(item)                           # Mã FR01-D/T/S/C-nn, cột Truy vết = item
  deliver(testcases, tcs, checks = [CHECK.format, CHECK.coverage])
                                                              # G4: đủ cột, mã duy nhất, truy vết tồn tại,
                                                              #     % phủ mỗi loại mục, số TC >= MIN_TC

  # Duyệt thiết kế
  design = STUDENT.review(S0..S4) -> 01_design.md + bảng "Thay đổi so với bản AI"
  CHECK.changes(01_design.md)

  # Audit: Người đề xuất không phải phiên đã sinh test case
  FOR tc IN tcs:
      proposal[tc] = COORDINATOR.label(tc, spec, design)      # VALID / INVALID / INCOMPLETE + lý do + bản sửa
      final[tc]    = STUDENT.decide(proposal[tc])
  CHECK.audit(api_dir)                                        # đếm nhãn, số dòng sinh viên đổi
  lessons += STUDENT.approve(COORDINATOR.generalize(errors))   # G6: chỉ bài học chung, không ghi bug cụ thể

  # Extend
  extra = STUDENT.ideas()  (ưu tiên security, state)  -> 03_extend.md (+ "Vì sao AI bỏ sót")
  CHECK.extend(api_dir, min = 5)
  final_set = VALID(tcs) + fixed(INVALID, INCOMPLETE) + extra
  CHECK.coverage(api_dir, final = True)

  # Postman
  collection = AI.to_postman(final_set, design.schemas)       # 1 request / TC, tên bắt đầu bằng mã,
                                                              # pre-request cấp collection gắn X-Student-Id
  save(api_dir/ai_raw/collection.json, collection)            # JSON thuần, folder của FR
  save(api_dir/ai_raw/postman.md, header + mapping)           # đầu file, bảng ánh xạ TC và request
  copy folder of collection -> postman/<collection>.json; save postman/<environment>.json
  WHILE CHECK.collection(postman/<collection>.json, postman/<environment>.json, api_dir,
                         same = api_dir/ai_raw/collection.json) has ERROR:
                                                              # script đọc file trên ổ đĩa nên phải lưu trước;
                                                              # v2.1, baseUrl = localhost, mọi TC có request
      fix in place, cả ai_raw/collection.json lẫn postman/ (chưa giao nên được sửa)
      postman.md.header.fixed_before_delivery += errors
  STOP; STUDENT.review(collection); STUDENT.commit("(AI draft)") # ai_raw/ và postman/ cùng một commit
  REPEAT:
      result = STUDENT.trial_run(collection)                  # Postman Runner hoặc Newman ra _try/
      FOR failure IN result:
          IF failure caused by collection: STUDENT.approve(AI.minimal_fix(failure))
          ELSE IF system violates spec:    keep failing test  # là bug, không sửa test
  UNTIL no failure caused by collection

  # Chạy chính thức và báo lỗi
  STUDENT.restart_backend()
  newman_report = STUDENT.run_newman(collection) -> reports/newman/
  04_results.md = summarize_newman(newman_report)
  FOR bug IN failures classified as bug:
      draft_issue = AI.draft(bug, duplicates = search_existing_issues(bug))
      IF STUDENT.approves(draft_issue): post to GitHub Issues

PROCEDURE deliver(step, draft, checks):
  # Giao một bản AI của bước S0..S5. Bản viết lại đi lại đủ các bước như bản đầu.
  v = 1
  LOOP:
      file = ai_raw/s<n>_<step>.md  IF v = 1  ELSE ai_raw/s<n>_<step>_v<v>.md
      save(api_dir/file, draft)                               # file mới; bản trước giữ nguyên
      FOR check IN checks:                                    # script đọc file trên ổ đĩa nên lưu trước, kiểm sau
          WHILE check(api_dir/file) has ERROR:                # chỉ sửa lỗi script báo
              fix api_dir/file in place                       #   chưa giao nên được sửa;
                                                              #   S5: thêm TC cho mục chưa phủ hoặc ghi lý do
              file.header.fixed_before_delivery += errors     #   ghi ở đầu file
      STOP; STUDENT.review(file); STUDENT.commit("(AI draft)") # từ đây file không bao giờ sửa nữa
      IF NOT STUDENT.wants_rewrite: RETURN                    # bước sau đọc bản _v mới nhất
      v = v + 1
      draft = AI.write(step, feedback = STUDENT.feedback)     # header ghi lần sửa v, thời gian, lý do, bản trước

FOR feature IN [FR-01, FR-07, FR-18]:                         # lessons của FR trước dùng cho FR sau
  generate(feature)
```

## Điểm người kiểm soát

| Điểm | Người làm | Vì sao |
|---|---|---|
| Sau mỗi bước S0 đến S5, kể cả mỗi bản viết lại `_vN` | Sinh viên duyệt, commit bản AI | Sai ở bước đầu lan sang mọi test case sau |
| Duyệt thiết kế | Sinh viên | Oracle là đặc tả; AI hay tự đặt quy tắc |
| Audit | Phiên khác đề xuất, sinh viên chốt | Không để AI tự chấm bài mình |
| Extend | Sinh viên | Phần AI bỏ sót phải do người tìm |
| Sửa collection, đăng issue, chạy chính thức | Sinh viên | Kết quả chạy thật và việc công khai do người chịu trách nhiệm |

## Script kiểm

| Lệnh | Kiểm |
|---|---|
| `check_tc.py format` | Dấu cấm, bảng lệch cột, khối JSON hỏng |
| `check_tc.py coverage` | Cột đủ, mã duy nhất, nhóm khớp mã, truy vết tồn tại, có mã status, số test case, % phủ `EC`, `BV`, `TR`, `IT`, `SX`, `SC` |
| `check_tc.py audit` | Mỗi test case AI đúng một dòng, nhãn hợp lệ, đổi nhãn có lý do, có bản sửa; đếm nhãn |
| `check_tc.py extend` | Đủ số, cột "Vì sao AI bỏ sót" đúng loại, không trùng mã |
| `check_tc.py changes` | Bảng "Thay đổi so với bản AI" đúng loại |
| `check_tc.py collection` | v2.1, `X-Student-Id`, `baseUrl` là localhost, mỗi test case cuối có request, mỗi request có test, folder giống bản AI |
| `summarize_newman.py` | Bảng pass / fail theo mã test case, hostname, assertion fail |
