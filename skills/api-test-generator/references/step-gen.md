# Bước S5 `gen`: Sinh test case

Đầu ra: `<api>/ai_raw/s5_testcases.md`.

Số tối thiểu: Theo dự án (mặc định 35 mỗi feature). Mức phủ: Mọi mục `EC` không hợp lệ, `BV`, `TR`, `IT`, `SX`, `SC` có ít nhất 1 test case (G3). Lớp `EC` hợp lệ có thể phủ chung.

## Đọc

`ai_raw/s0` đến `s4` (bản mới nhất), lessons, `assets/templates/testcases_table.md`.

## Hỏi trước khi viết

- Số mục cần phủ vượt xa số tối thiểu (ví dụ 80 mục): Sinh đủ để phủ hết (mặc định) hay gộp? Không tự gộp mục không hợp lệ; gộp chỉ ở lớp hợp lệ.
- Ít mục hơn số tối thiểu: Thêm test case từ đâu? Đề xuất: Thêm giá trị đại diện thứ hai cho lớp không hợp lệ quan trọng, kết hợp biến, chuỗi chuyển trạng thái dài hơn; ghi rõ mỗi test case thêm vì sao.

## Nội dung bản AI

1. Bảng test case theo `rules.md` mục 6, chia 4 mục: Domain (`D`), Transition (`T`), Security (`S`), Contract (`C`).
   - Test case Contract chủ yếu kiểm schema; test case nhóm khác cũng ghi `SC-nn` ở kết quả mong đợi khi có kiểm schema, nhưng chỉ cột "Truy vết" mới được tính phủ.
   - Test case Transition dùng cột "Tiền điều kiện" để đưa đối tượng vào trạng thái nguồn (chuỗi request theo S2 mục 8).
2. Mục không phủ: `Mã mục | Lý do không có test case` (ví dụ không tạo được trạng thái bằng API). Không có thì ghi "Không".
3. Dữ liệu dùng chung: Tài khoản, dữ liệu tạo trước, biến (`{{userToken}}`) mà nhiều test case cần.
4. Kết quả kiểm: Dán output của `check_tc.py coverage <api>` (bảng % phủ từng kỹ thuật).

## Tự kiểm trước khi giao

```bash
python -I <skill>/scripts/check_tc.py format <api>/ai_raw/s5_testcases.md
python -I <skill>/scripts/check_tc.py coverage <api>
```

- Không còn ERROR. Mục chưa phủ thì thêm test case, hoặc ghi vào "Mục không phủ".
- Sửa trước khi giao ghi ở đầu file ("Đã sửa trước khi giao: Thêm 3 test case phủ BV-04, BV-05, IT-02 sau khi chạy coverage").

Commit: `[<phạm vi>][gen] Add AI-generated test cases (AI draft)`.
