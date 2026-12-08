> Bản text-based của `[AI-02] - FIT@HCMUS - AI Audit Report_Vn.docx` (bản binary: .docx / .pdf cùng tên).

Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)

CS423 / CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)

CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0

# AI Audit Report — Mẫu 5 mục cho mỗi Artifact

Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).

Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.

## 1. Thông tin Sinh viên

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | NGUYỄN THỊ ÁNH NGỌC |
| MSSV: | 23120061 |
| Lớp / Khoá: | Kiểm thử phần mềm - CQ2023/3 |
| Mã bài tập (ví dụ HW#00, HW#02): | HW06-AI |
| Ngày làm bài: | 06/12/2026 đến 09/12/2026 |
| Công cụ AI đã dùng: | Claude Code (Anthropic, claude-opus-5-5) |
| Công cụ AI đã dùng: | [x] Có  [ ] Không |

## 2. Hướng dẫn (đọc trước khi điền)

- Thêm 1 hàng cho mỗi artifact AI sinh (test case, script, checklist, OpenAPI spec, JMeter plan…).

- Dán nguyên văn prompt — KHÔNG paraphrase.

- Dán nguyên văn output AI (hoặc kèm screenshot có chú thích trong báo cáo).

- Gắn nhãn: VALID / INVALID / INCOMPLETE.

- Lý do phải dẫn chiếu slide, mục ISTQB, hoặc RFC kỹ thuật.

- Hiển thị bản sửa với phần thay đổi được tô sáng.

- Hàng mẫu in nghiêng — thay trước khi nộp.

## 3. Bảng Audit — 1 hàng / artifact

| (1) Prompt + Công cụ | (2) Output AI | (3) Verdict | (4) Lý do (ISTQB) | (5) Bản SV sửa |
|---|---|---|---|---|
| B01: Phân tích đề, file chọn feature cho nhóm, khung repo <br> Claude Code, phiên điều phối 7db6d995, C01 đến C10, 06/12/2026 | Tóm tắt yêu cầu và file nộp; file Excel chọn feature; khung repo, .gitignore, tools/ | VALID | Sinh viên duyệt từng phần trước khi commit | Không sửa nội dung AI |
| B02: WORKFLOW.md, Agent Skill bản đầu, pseudocode <br> Phiên 7db6d995, C11 đến C22, 07/12/2026 | WORKFLOW.md, skills/api-test-generator/, generator/pseudocode.md | INCOMPLETE | Sinh viên chỉ ra 3 chỗ: Mức phủ Security ở bảng G3 lệch với bước S3; vòng viết lại _v2 thiếu điểm dừng chờ duyệt; gọi check_tc.py trước khi lưu file. AI cũng nhận xét quá mức rằng sơ đồ của sinh viên "ngược thứ tự", rồi rút lại | Sửa trước commit đầu (b8ed9c4, f326ebd); sinh viên tự vẽ và sửa sơ đồ (9d6a892) |
| B03: FR-01 thiết kế S0 đến S4 <br> Phiên 98663d0e, C23, C24, C27, C29, C32, C33, 07/12/2026 | ai_raw/s0_spec.md đến s4_schema.md | INCOMPLETE | Lúc review 0 dòng sửa; đến extend thêm 3 dòng Thiếu (EC-51, EC-52, SX-12); GĐ-09 tự thu hẹp ký tự mật khẩu | 01_design.md mục 7 (84a4433) |
| B04: FR-01 test case S5 <br> Phiên 98663d0e, C35, C36; audit ở phiên 7db6d995, C38 đến C41; extend C44 | 63 test case | INCOMPLETE | 62 VALID, 1 INCOMPLETE (T-02 kiểm phủ định qua tên trường suy đoán); AI bỏ sót 5 ca (1-switch, đồng thời, trường nội bộ, khoảng trắng đầu cuối, dấu cách trong mật khẩu) | 02_audit.md, 03_extend.md (E-01 đến E-05) |
| B05: FR-01 collection và chạy thử <br> Phiên 98663d0e, C48, C54, C55, C64, 07/12/2026 | Folder FR-01 Register | INCOMPLETE | Kiểm phủ định FR01-D-19 tìm theo email qua rỗng vì hệ thống lưu email mảng thành "[object Object]" | Đổi sang tìm theo name (f4dd272); sinh viên chạy chính thức (C66, C67) |
| B06: FR-01 bug report <br> Phiên 98663d0e, C68, C72, C73, C75 đến C77, C80 đến C82, 07/12/2026 | bugs_draft.md, issue #124, #125, 7 bình luận | VALID | Đăng sau khi sinh viên duyệt; nội dung kiểm lại trên GitHub | Sinh viên chụp và tải ảnh lên GitHub |
| B07: FR-07 thiết kế S0 đến S4 <br> Phiên 9651b22c, C28, C31, C34, C37, C39, C42, 07/12/2026; review C50, C70, C86 | ai_raw/s0_spec.md đến s4_schema.md | INCOMPLETE | Bảng thay đổi 15 dòng: Thiếu (mảng rỗng, P ≥ 2, Content-Type, vượt 2^53 - 1, PUT/DELETE, SQLi ở query), Mơ hồ (kiểm phủ định phụ thuộc cấu trúc body), Quyết định của SV | 01_design.md mục 7 |
| B08: FR-07 test case S5 <br> Phiên 9651b22c, C42, C45; audit ở phiên 7db6d995, C79, C83; extend C87, C90 | 60 test case | INCOMPLETE | 49 VALID, 11 INCOMPLETE (kiểm phủ định qua rỗng); S5 không áp L-01 dù L-01 đã có (phiên không đọc lại bài học); AI bỏ sót 9 ca | 02_audit.md, 03_extend.md (E-01 đến E-09) |
| B09: FR-07 collection và chạy thử <br> Phiên 9651b22c, C91, C94, C95, C98, C101, 08/12/2026 | Folder FR-07 Cart | INCOMPLETE | Chọn 2 sản phẩm đầu danh sách nhưng sản phẩm 2 trả price dạng chuỗi; FR07-E-07 không tách được lỗi giỏ với lỗi API admin | 04_results.md mục 5; sinh viên chạy chính thức (C104 đến C107) |
| B10: FR-07 bug report <br> Phiên 9651b22c, C110 đến C112, C114 đến C116, 08/12/2026 | Issue #126 đến #128, 5 bình luận | VALID | Đăng sau khi sinh viên duyệt | Sinh viên chụp và tải ảnh |
| B11: FR-18 thiết kế S0 đến S4 <br> Phiên 4f06d5ba, C51, C56, C60, C71, C74, C78, C84, C88, C92, 07/12 đến 08/12/2026 | ai_raw/s0_spec.md, s0_spec_v2.md đến s4_schema.md | INCOMPLETE | S0 khai "đã sửa" GĐ-07 nhưng chưa sửa, GĐ-06 thiếu 0, chưa rõ API đọc lại đơn; P-01 chép sản phẩm từ body mẫu; GĐ-16 đọc R-13 trái sơ đồ FR-10; GĐ-03 chỉ nhận 401 | s0_spec_v2.md; 01_design.md mục 9 (18 dòng, gồm GĐ-03, GĐ-16 sửa sau lần chạy ở fd4c367) |
| B12: FR-18 test case S5 <br> Phiên 4f06d5ba, C89; audit ở phiên 7db6d995, C93, C97, C99; extend C100, C102 | 92 test case | INCOMPLETE | Lúc chốt: 91 VALID, 1 INCOMPLETE (S-21). Sau khi đổi GĐ-03, GĐ-16: 9 test case thành INVALID có bản sửa; AI bỏ sót 7 ca | 02_audit.md, 03_extend.md (E-01 đến E-07), đồng bộ ở a475c5b |
| B13: FR-18 collection và chạy thử <br> Phiên 4f06d5ba, C109, C113, C117, 08/12/2026 | Folder FR-18 Orders admin | INCOMPLETE | Khối helper H không sang script test trong Newman; 14 request admin thiếu header token | 01_design.md mục 11 (d284f03); sinh viên chạy chính thức (C119) |
| B14: FR-18 bug report và đổi giả định <br> Phiên 4f06d5ba, C121 đến C127, C129, C130, 08/12/2026 | Issue #129 đến #132; sửa GĐ-03, GĐ-16 | INCOMPLETE | Lần sửa đầu (fd4c367) chỉ sửa 2 file, coverage --final báo 2 ERROR; phiên điều phối phát hiện | Phiên FR-18 đồng bộ audit, extend, collection (a475c5b); sinh viên quyết định không báo 10 fail do test sai |
| B15: Đề xuất nhãn audit 3 API và bài học L-01 đến L-06 <br> Phiên 7db6d995, C38, C40, C41, C79, C83, C85, C93, C97, C99, C137 | Cột "AI đề xuất" của 3 file 02_audit.md; mục "Rút từ lần làm thật" của lessons.md | INCOMPLETE | Sinh viên đồng ý toàn bộ đề xuất lúc chốt; sau lần chạy FR-18, 9 nhãn VALID phải đổi thành INVALID vì giả định gốc sai | 02_audit.md của FR-18 (a475c5b); skill dd9f6b4, 54a3114, cd5b9de, 96abb93, 5aaec12 |
| B16: Điều phối: Kiểm trạng thái các phiên, restart backend, xuất prompt log <br> Phiên 7db6d995, C46, C52, C53, C57 đến C59, C65, C69, C118, C120, C128, C132 | Báo cáo tiến độ, lệnh restart, prompt_log.md | VALID | Phát hiện phiên FR-07 không đọc lại bài học và lần sửa fd4c367 chưa đồng bộ; số liệu kiểm bằng script | Không sửa |
| B17: Tính năng Postman <br> Phiên 7db6d995, C134, C135, C144 đến C160, 08/12/2026 | Collection data-driven và mock, file CSV, hướng dẫn tạo mock và monitor, reports/postman_features.md | INCOMPLETE | Hướng dẫn theo giao diện cũ (2 cột giá trị); bảo xóa và import lại environment làm mock ngừng chạy; kết luận "monitor bị khóa" và commit lý do đó (b4d911b) trước khi kiểm | Tạo mock mới không gắn environment, chia sẻ giá trị environment; sửa lý do ở ee20dbd; sinh viên tự cấu hình trên Postman và chụp ảnh |
| B18: CI/CD <br> Phiên 7db6d995, C137 đến C143, 08/12/2026 | Workflow GitHub Actions, ci/build_ci_collection.js, ci/regression_cases.txt, ci/ci_report.md | VALID | 3 lần chạy đúng như thiết kế (xanh, đỏ đúng 1 test case, xanh) | Sinh viên chụp ảnh run và log |
| B19: Excel và test summary <br> Phiên 7db6d995, C161 đến C164, 08/12/2026 | tools/make_excel.py, file Excel, testcases/test_summary.md | INCOMPLETE | Cột "Đã chạy" đếm cả dòng SETUP (AI tự bắt trước khi giao); sheet Tóm tắt ban đầu ghi số tĩnh, sinh viên yêu cầu dùng công thức | Sheet Tóm tắt dùng công thức, thêm sheet Issue, kiểm bằng Excel 2007 (42a84b8) |
| B20: Báo cáo, README, các form <br> Phiên 7db6d995, từ C165, 08/12/2026 | report.md, README, form [AI-02], [AI-03], [AI-05] | VALID | Số liệu lấy từ các file đã kiểm; sinh viên đọc và duyệt trước khi commit | Sinh viên duyệt điểm tự chấm và AI Critique |

## 4. Tổng kết Độ chính xác AI

Tổng hợp verdict từ Mục 3 và điền vào bảng dưới.

| Chỉ số | Số lượng | Tỉ lệ |
|---|---|---|
| Tổng artifact AI sinh đã audit | 20 | 100% |
| VALID (đúng, dùng nguyên) | 6 | 30,0% |
| INVALID (sai; loại bỏ) | 0 | 0,0% |
| INCOMPLETE (chấp nhận sau khi sửa) | 14 | 70,0% |

## 5. Kết luận — Khi nào nên / không nên dùng AI?

Viết 80–150 chữ mô tả pattern quan sát được. AI mạnh ở đâu? AI sai ở đâu? Khuyến nghị của bạn cho việc dùng AI trong loại công việc này?

Nên dùng AI cho phần việc khối lượng lớn mà kiểm được bằng máy: Liệt kê lớp tương đương và giá trị biên, dựng ma trận bảo mật, sinh test case có truy vết, viết collection và script, tóm tắt report Newman. Không nên để AI tự chốt cách hiểu đặc tả ở chỗ đặc tả mơ hồ (như R-13 hay mã lỗi của token), tự kết luận một kiểm phủ định là đủ, hay tự kết luận về công cụ khi chưa thử. Các quyết định về giả định, nhãn audit, việc đăng issue và mọi lần chạy chính thức phải do người làm bài chốt.

## 6. Mandatory Disclosure (dán nguyên văn)

"Tôi dùng AI (Claude Code, Anthropic, claude-opus-5-5) cho các việc sau: Phân tích đề và lập kế hoạch; viết Agent Skill `api-test-generator` và sửa skill theo bài học sau audit mỗi API; dẫn AI qua từng bước của skill để sinh bản gốc đặc tả, phân hoạch miền, mô hình trạng thái, ma trận bảo mật, JSON Schema, test case và Postman collection cho 3 API; đề xuất nhãn audit; viết test case mở rộng theo ý của tôi; chạy thử Newman khi tôi nhờ và tóm tắt kết quả; soạn và đăng issue, bình luận sau khi tôi duyệt; viết collection data-driven, mock, workflow CI/CD, script Excel; soạn báo cáo, README, các form và script hỗ trợ. Mọi bản gốc của AI giữ nguyên trong các thư mục `ai_raw/`, mọi chỗ sửa ghi trong bảng "Thay đổi so với bản AI" và `02_audit.md`. Tôi tự chọn API, trả lời mọi câu hỏi mở, chốt từng nhãn audit, nêu ý cho phần mở rộng, tự chạy mọi lần chạy chính thức, tự chụp ảnh, tự vẽ sơ đồ generator, tự cấu hình mock server và monitor trên Postman và tự chấm điểm. Tôi chịu trách nhiệm về toàn bộ nội dung nộp."

## Chữ ký

| Họ tên sinh viên (in hoa): | NGUYỄN THỊ ÁNH NGỌC |
|---|---|
| MSSV: | 23120061 |
| Lớp / Khoá: | Kiểm thử phần mềm - CQ2023/3 |
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | Lâm Quang Vũ <br> Hồ Tuấn Thanh <br> Trương Phước Lộc |
| Ngày: | 09/12/2026 |
| Chữ ký: | *(Ảnh chữ ký: Xem bản PDF)* |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

- ISTQB Foundation Level Syllabus (latest version).

- Hardman, P. (2025). A Post-AI Learning Taxonomy.

- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

- Anthropic (2025). Building reliable AI test agents — engineering blog.

- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
