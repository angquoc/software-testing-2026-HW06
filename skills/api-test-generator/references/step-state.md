# Bước S2 `state`: Mô hình chuyển trạng thái

Đầu ra: `<api>/ai_raw/s2_state.md`.

Căn cứ kỹ thuật: Slide S06.1 State Transition Testing. Mức phủ chốt ở G3: Mọi lần chuyển hợp lệ (0-switch), cộng mọi cặp trạng thái × sự kiện không hợp lệ trong bảng trạng thái. Không làm 1-switch.

## Đọc

`ai_raw/s0_spec.md`, `ai_raw/s1_domain.md` (bản mới nhất), lessons.

## Hỏi trước khi viết

- Feature có nhiều đối tượng có trạng thái (ví dụ phiên đăng nhập và tài nguyên): Mô hình một máy trạng thái chính hay nhiều máy? Đề xuất: Một máy cho tài nguyên chính của feature; quyền truy cập để ở S3.
- Đặc tả liệt kê trạng thái nhưng không nói chuyển nào hợp lệ: Hỏi trước, vì toàn bộ bảng phụ thuộc vào câu trả lời. Đề xuất mặc định kèm căn cứ (thứ tự nghiệp vụ trong SRS).

## Nội dung bản AI

1. Chọn đối tượng: Đối tượng có trạng thái, vì sao chọn (câu đặc tả). Feature không có trạng thái rõ (ví dụ chỉ tạo mới) thì mô hình tài nguyên đơn giản (chưa tồn tại, đã tồn tại) và nói rõ.
2. Trạng thái: `ST-nn | Tên | Mô tả | Trạng thái đầu / cuối | Nguồn`.
3. Sự kiện: `EV-nn | Sự kiện | Request (method, path, body) | Ai được làm | Nguồn`.
4. Sơ đồ Mermaid `stateDiagram-v2`: Mỗi mũi tên ghi `EV-nn [guard] / hành động`.
5. Bảng trạng thái: Hàng là trạng thái, cột là sự kiện; mỗi ô là `TR-nn → ST-xx` hoặc `IT-nn` (không hợp lệ). Phải đủ **mọi** ô.
6. Lần chuyển hợp lệ: `TR-nn | Từ | Sự kiện | Guard | Đến | Phản hồi mong đợi (status) | Tác dụng phụ kiểm được (gọi API nào) | Căn cứ`.
7. Cặp không hợp lệ: `IT-nn | Trạng thái | Sự kiện | Phản hồi mong đợi | Trạng thái sau (không đổi) | Căn cứ`. Đặc tả không nói mã lỗi thì `GĐ`.
8. Tiền điều kiện: Cách đưa đối tượng vào từng trạng thái bằng API (chuỗi request), để S5 và bước `postman` dùng lại.
9. Tóm tắt: Số trạng thái, sự kiện, `TR`, `IT`; số test case tối thiểu.

## Kiểm

`check_tc.py format ai_raw/s2_state.md`. Số ô của bảng trạng thái = số trạng thái × số sự kiện = số `TR` + số `IT` (ô của trạng thái cuối cũng tính).

Commit: `[<phạm vi>][gen] Add AI state transition model (AI draft)`.
