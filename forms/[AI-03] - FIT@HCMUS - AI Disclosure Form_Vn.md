> Bản text-based của `[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.docx` (bản binary: .docx / .pdf cùng tên).

Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)

CS423 / CSC15003 – Kiểm chứng Phần mềm (AI-augmented · 2026)

CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0

# Biểu mẫu Khai báo Sử dụng AI

Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.

Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.

## 1. Thông tin Môn học & Sinh viên

| Mục | Giá trị |
|---|---|
| Môn học: | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập: | HW06-AI |
| Tên bài tập: | API Testing on EShop (Postman, Newman: Sinh test case bằng AI theo từng bước, audit, extend, chạy và báo bug cho FR-01 Đăng ký, FR-07 Giỏ hàng, FR-18 Quản lý đơn hàng admin; tính năng Postman; CI/CD bằng GitHub Actions; Agent Skill api-test-generator) |
| Cấp độ AI (1–5): | Cấp 4 – AI hỗ trợ sản xuất |
| Ngày: | 09/12/2026 |
| Họ tên sinh viên: | Nguyễn Thị Ánh Ngọc |
|  |  |
| MSSV: | 23120061 |

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:

Liệt kê mọi công cụ AI dùng cho bài tập này (ví dụ AI Tool (e.g., ChatGPT, Claude, Gemini), ChatGPT, GitHub Copilot, Cursor, Gemini).

Claude Code (Anthropic, claude-opus-5-5), chạy trong VS Code: 1 phiên điều phối (7db6d995); 3 phiên làm bài, mỗi API một phiên (98663d0e FR-01, 9651b22c FR-07, 4f06d5ba FR-18). Không dùng công cụ AI nào khác. Công cụ kiểm thử: Postman (ứng dụng desktop, gói miễn phí), Newman 6.2.3 với reporter htmlextra, GitHub Actions.

### 2. Giai đoạn nào của bài tập có dùng AI:

Tick tất cả: [x] brainstorm  [x] outline  [x] viết nháp  [x] phản hồi  [x] sửa chữa  [x] code  [x] phân tích dữ liệu  [ ] thiết kế đồ hoạ  [x] khác (ghi rõ).

Khác: Dẫn AI qua từng bước của Agent Skill api-test-generator (S0 đặc tả, S1 domain, S2 state, S3 security, S4 schema, S5 test case, review, audit, extend, postman, run, bugs; bản gốc của AI lưu trong features/<API>/ai_raw/); đề xuất nhãn audit để tôi chốt từng dòng; chạy thử Newman khi tôi nhờ; soạn và đăng issue, bình luận lên GitHub sau khi tôi duyệt; một phiên riêng điều phối, kiểm từng phiên làm bài và sửa skill theo bài học tôi duyệt. Code: Postman collection (chính, data-driven, mock), Agent Skill và 2 script (check_tc.py, summarize_newman.py), workflow GitHub Actions và script lọc bộ hồi quy, script sinh Excel, script xuất prompt log, PDF, đóng gói. Phân tích dữ liệu: Tóm tắt report JSON của Newman theo mã test case. Thiết kế đồ hoạ: Không dùng AI, sơ đồ generator do tôi tự vẽ.

### 3. Prompt / nhiệm vụ chính cho AI:

Dán nguyên văn 2–3 prompt quan trọng nhất. Để xem đầy đủ, đính kèm Phụ lục A (prompt_log.md).

(1) C14, Claude Code, 10:32 07/12/2026 (chốt thiết kế generator): "G1. a G2. a G3. Domain: Lấy theo biên slide; State: Mọi lần chuyển hợp lệ (0-switch), cộng mọi cặp không hợp lệ trong bảng trạng thái; Security + Schema: Theo bạn viết. G4. c G5. b G6. b G7. a Tên skill: api-test-generator [...]"

(2) C44, Claude Code, 15:54 07/12/2026 (extend FR-01): "File audit đã được chốt xong. Bây giờ làm tiếp bước extend. Tôi sẽ nói các ý của mình: 1. FR01-E-01 (Nhóm Transition, 1-switch): Ý tưởng: Đăng ký tài khoản mới e01_{{ts}}@test.com trả 200 -> Admin xóa tài khoản đó qua -> Đăng ký lại chính email e01_{{ts}}@test.com với dữ liệu hợp lệ. [...] Vì sao AI bỏ sót: Quyết định G3 chỉ yêu cầu phủ 0-switch nên AI chủ động loại ca 1-switch này ở S2 mục 1. [...]"

(3) C122, Claude Code, 10:54 08/12/2026 (FR-18 sau lần chạy chính thức): "1. Về BUG-E và BUG-F: Không báo bug cho hai nhóm này. Bạn cập nhật lại giả định trong 01_design.md: GĐ-16: Sửa lại theo đúng sơ đồ FR-10 là đơn ở trạng thái shipping không được chuyển sang canceled (kể cả admin), nên trả 4xx là hợp lệ. GĐ-03: Chấp nhận 401 hoặc 403 đối với token sai định dạng hoặc bị sửa chữ ký [...]"

Toàn bộ prompt có timestamp, nguyên văn: Phụ lục A (prompt_log.md).

### 4. Phần cụ thể AI đóng góp:

Càng cụ thể càng tốt. Ví dụ: 'AI sinh TC01–TC15 ở Mục 3.2; tôi viết lại TC04 và TC11; AI KHÔNG đóng góp vào Mục 1, 2, 4, hoặc AI Critique.'

Mỗi API: AI viết bản gốc S0 đến S5 (lưu nguyên văn trong ai_raw/, tổng 215 test case), 01_design.md soạn theo quyết định của tôi, cột "AI đề xuất" của 02_audit.md, 03_extend.md viết theo ý tôi nêu (21 test case), folder trong Postman collection và các lần sửa sau chạy thử, 04_results.md tóm tắt từ report JSON, nội dung 9 issue mới và 12 bình luận cùng việc đăng bằng gh sau khi tôi duyệt. Phần chung: Collection data-driven và mock, reports/postman_features.md, workflow CI/CD và ci/ci_report.md, file Excel và test summary. Agent Skill: Toàn bộ skills/api-test-generator/, generator/pseudocode.md, 6 bài học L-01 đến L-06. Chung: WORKFLOW.md, README, report.md, các form, Appendix B, tools/.

AI KHÔNG đóng góp vào: Chọn 3 API; câu trả lời cho mọi câu hỏi mở (CH-...); nhãn "SV chốt" của từng test case; ý tưởng của test case mở rộng; quyết định đổi GĐ-03, GĐ-16 sau lần chạy; mọi lần chạy chính thức sinh report Newman (tôi tự gõ lệnh trên máy mình); sơ đồ generator; cấu hình mock server và monitor trên Postman; ảnh Postman Console, ảnh lỗi, ảnh trang Issues, ảnh CI; việc tải ảnh lên GitHub; điểm tự chấm. Chi tiết từng artifact: AI Audit Report (Appendix B của report.md).

### 5. Cách tôi rà soát / chỉnh sửa / xác minh đầu ra AI:

Mô tả phương pháp xác minh (chạy test, kiểm tra spec, hỏi TA, tra RFC, đối chiếu ISTQB syllabus, v.v.).

Mỗi bước, bản AI được commit riêng trước khi tôi sửa; mọi chỗ sửa ghi vào bảng "Thay đổi so với bản AI" (Loại: Sai, Thiếu, Thừa, Mơ hồ, Quyết định của SV; vì sao AI sai: Prompt, Giới hạn model, Đặc thù API). Đối chiếu từng test case với api_specification.md và SRS của EShop; gán nhãn VALID, INVALID, INCOMPLETE cho 215 test case AI sinh, có lý do và bản sửa; kiểm cấu trúc và độ phủ bằng check_tc.py (coverage --final của cả 3 API đạt 100%); chạy thử Newman trước lần chính thức, chỉ sửa lỗi của chính collection, không nới kết quả mong đợi; tự chạy lần chính thức sau khi restart backend; duyệt nội dung issue, bình luận trước khi AI đăng và kiểm lại trên GitHub. Một phiên Claude riêng điều phối, kiểm từng phiên làm bài (file đã đọc, commit, số liệu tính lại bằng script). Kết quả rà soát: Appendix B (VALID, INCOMPLETE, INVALID).

### 6. Trích dẫn (nếu môn yêu cầu):

Môn Kiểm chứng Phần mềm dùng phong cách IEEE. Ví dụ: Anthropic. (2026). AI Tool (e.g., ChatGPT, Claude, Gemini) [Large language model]. https://claude.ai

[1] Anthropic, "Claude Code (claude-opus-5-5)," [Large language model], 2026. [Online]. Available: https://claude.ai

## 3. Cam đoan Trung thực

Bằng việc ký tên dưới đây, tôi cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Tôi hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài tập cùng việc bị chuyển lên hội đồng kỷ luật.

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

Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

ISTQB Foundation Level Syllabus (latest version).

Hardman, P. (2025). A Post-AI Learning Taxonomy.

Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

Anthropic (2025). Building reliable AI test agents — engineering blog.

DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
