# Bước S1 `domain`: Phân hoạch miền và giá trị biên

Đầu ra: `<api>/ai_raw/s1_domain.md`.

Căn cứ kỹ thuật: Slide S04 Domain Testing. Mức phủ chốt ở G3: Mỗi lớp tương đương ít nhất 1 test case; biên lấy 3 giá trị mỗi đầu (LB-1, LB, LB+1, UB-1, UB, UB+1).

## Đọc

`ai_raw/s0_spec.md` (bản mới nhất), lessons. Chỉ quay lại đặc tả để kiểm câu trích, không thêm nguồn mới mà không ghi.

## Hỏi trước khi viết

- Biến có miền số hoặc độ dài mà đặc tả không cho biên (ví dụ độ dài mật khẩu, số lượng tối đa): Đề xuất biên giả định hay để trống phần biên? Hỏi một lần cho cả bản; mặc định đề xuất là ghi `GĐ` kèm biên phổ biến và cho sinh viên chốt ở `review`.

## Nội dung bản AI

1. Biến: `V-nn | Tên | Endpoint | Vị trí | Loại (input / output) | Kiểu | Miền theo đặc tả | Nguồn (R-nn, EP-nn)`. Gồm cả biến ngầm: Token xác thực (có, không, sai, của người khác), id trong path, trạng thái dữ liệu đã có (ví dụ email đã tồn tại).
2. Lớp tương đương: `EC-nn | Biến | Lớp | Hợp lệ / Không hợp lệ | Giá trị đại diện | Kết quả mong đợi (status, ý chính) | Căn cứ`.
   - Với mỗi biến input, xét đủ: Thiếu trường, rỗng, chỉ khoảng trắng, null, sai kiểu, sai định dạng, ngoài miền, trùng với dữ liệu đã có. Không áp dụng thì không ghi, không cần giải thích từng loại.
   - Lớp không hợp lệ mỗi lớp một test case; lớp hợp lệ có thể dùng chung một request.
3. Giá trị biên: `BV-nn | Biến | Biên (LB / UB) | Điểm (LB-1, LB, LB+1, UB-1, UB, UB+1) | Giá trị | Thuộc lớp (EC-nn) | Kết quả mong đợi | Căn cứ`.
   - Biên số nguyên: Bước 1. Biên độ dài chuỗi: Bước 1 ký tự. Biên số thực (tiền): Bước theo độ chính xác đặc tả nêu; không nêu thì `GĐ` (ví dụ 0,01).
   - Biến chỉ có một đầu: Ghi "UB không xác định", lấy 3 điểm của đầu có.
   - Biến liệt kê (enum): Không có biên số; mỗi giá trị là lớp hợp lệ, thêm lớp "ngoài danh sách" và "sai hoa thường".
4. Tóm tắt: Số biến, số lớp (hợp lệ / không hợp lệ), số điểm biên; số test case tối thiểu để phủ (ước tính).

## Kiểm

`check_tc.py format ai_raw/s1_domain.md`. Mã `EC`, `BV` không trùng, mỗi `BV` trỏ về một `EC` có thật.

Commit: `[<phạm vi>][gen] Add AI domain partitions (AI draft)`.
