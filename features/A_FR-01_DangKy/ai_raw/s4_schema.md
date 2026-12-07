# FR-01 Đăng ký tài khoản S4: JSON Schema mong đợi (bản AI)

- Bước: `s4_schema`
- Feature: FR-01, endpoint `POST /api/register` (EP-01)
- Thời gian tạo: 2026-12-07 14:53 (UTC+7, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), skill `api-test-generator`
- Căn cứ: `ai_raw/s0_spec.md` (commit `f9c16d4`, mục 3 response, R-08, GĐ-01, GĐ-07); `ai_raw/s1_domain.md` (commit `18c6805`); `ai_raw/s2_state.md` (commit `b36e318`); `ai_raw/s3_security.md` (commit `0b4c6a1`, GĐ-12)
- Bài học đã có lúc sinh (G6): Không
- Đã sửa trước khi giao: Không. Đã kiểm: `check_tc.py format` 0 ERROR, 0 WARN (cả hai khối JSON phân tích được); chạy hai schema bằng Ajv 6.15.0 trong `node_modules` của repo với 12 body mẫu (đúng và sai), kết quả đúng như mong đợi cả 12

## Giả định

Không có giả định mới. Kiểu của từng trường suy từ body mẫu theo GĐ-07 (S0), đúng phương án mặc định của bước ("suy kiểu từ body mẫu, đánh dấu GĐ").

## Câu hỏi cho sinh viên

- CH-schema-01: Đặc tả không định nghĩa body lỗi nào cho EP-01. S0 đã chốt GĐ-01: Không kiểm hình dạng body lỗi. Schema lỗi SC-02 nên chặt tới đâu? Phương án: a. Giữ GĐ-01: SC-02 chỉ kiểm "nếu body là JSON object thì không có trường `password`", không yêu cầu trường nào; b. Thêm giả định body lỗi là JSON object có ít nhất một trường chuỗi mô tả lỗi (thường là `error` hoặc `message`). Đề xuất: a, vì b là thông lệ chứ không phải đặc tả, hệ thống trả body lỗi dạng khác thì test fail mà không chứng minh được hệ thống sai. Bản này viết theo phương án a; chọn b thì sửa ở `01_design.md` khi review

## Nội dung

### 1. Danh sách schema

FR-01 chỉ có EP-01 là đối tượng test. EP-02 đến EP-04 (endpoint hỗ trợ) không có `SC`, vì kiểm schema của chúng là kiểm FR khác; việc chúng không lộ mật khẩu đã kiểm ở S3 (SX-01, SX-02).

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 `POST /api/register` | 200 | Đăng ký thành công (KQ-NHẬN của S1, TR-01 đến TR-04 của S2) | `api_specification.md` mục 1.1 dòng 21, R-08 | GĐ-07: `id` là số nguyên dương, `message` đúng chuỗi mẫu, không có mật khẩu, cho phép trường thêm |
| SC-02 | EP-01 `POST /api/register` | 4xx (mọi mã từ 400 đến 499) | Request bị từ chối (KQ-TỪCHỐI của S1, IT-01 đến IT-06 của S2, SX-03, SX-07, SX-08 của S3) | Không có body mẫu; đặc tả không định nghĩa response lỗi | GĐ-01 (không kiểm hình dạng body lỗi), CH-spec-02 phương án c (một mã 4xx), GĐ-12 (404 hoặc 405 cho method khác), CH-schema-01 phương án a |

Mã 5xx không có `SC`: Theo GĐ-03, EP-01 không được trả 5xx với input nào, nên 5xx là kết quả sai chứ không phải một response cần mô tả.

### 2. Schema

Kiểm mật khẩu không lộ: Schema dùng `"not": {"required": ["password"]}` cho trường tên `password`. Việc tìm chuỗi mật khẩu gốc ở bất kỳ đâu trong body (tên trường khác, dạng băm) không làm được bằng JSON Schema, nên để ở test riêng (SX-01 của S3). Đây là cách chọn cho cả SC-01 và SC-02.

`additionalProperties`: Không đặt `false`. Đặc tả chỉ có body mẫu, không nói đó là đủ mọi trường (GĐ-07 cho phép trường thêm).

SC-01: POST /api/register 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-01 POST /api/register 200",
  "type": "object",
  "required": ["message", "id"],
  "properties": {
    "message": {
      "type": "string",
      "const": "User registered successfully"
    },
    "id": {
      "type": "integer",
      "minimum": 1
    }
  },
  "not": {
    "required": ["password"]
  }
}
```

Căn cứ từng phần của SC-01:

| Phần | Căn cứ |
|---|---|
| `type: object`, `required: [message, id]` | Body mẫu R-08 có đúng hai trường này |
| `message` là chuỗi, bằng `User registered successfully` | Body mẫu R-08 (chuỗi nguyên văn), GĐ-07 |
| `id` là số nguyên, nhỏ nhất 1 | Body mẫu R-08 có `"id": 1`; kiểu và giá trị nhỏ nhất là GĐ-07 |
| `not required password` | GĐ-07; SEC-01 (R-15) |

SC-02: POST /api/register 4xx

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-02 POST /api/register 4xx",
  "if": {
    "type": "object"
  },
  "then": {
    "not": {
      "required": ["password"]
    }
  }
}
```

Căn cứ của SC-02:

| Phần | Căn cứ |
|---|---|
| Không yêu cầu kiểu hay trường nào | GĐ-01, CH-schema-01 phương án a |
| `if object then not required password` | GĐ-14 (cùng lý do: Response không trả mật khẩu); dùng `if` để body không phải object (ví dụ chuỗi) vẫn hợp lệ, vì `required` với dữ liệu không phải object luôn đúng nên `not required` sẽ sai |

Ghi chú cho bước `postman`: `pm.response.to.have.jsonSchema` cần body là JSON. Với SC-02, body lỗi không phải JSON là được phép (GĐ-01), nên test kiểm `Content-Type` trước, chỉ chạy kiểm schema khi là JSON (mẫu ở `postman-patterns.md` mục 6). Với SC-01, body không phải JSON là sai đặc tả, để test fail.

### 3. Tóm tắt

| Mục | Số lượng |
|---|---|
| `SC` | 2 (SC-01: 200; SC-02: 4xx) |
| `SC` dựa trên giả định | 2: SC-01 một phần (kiểu `id`, không có mật khẩu, theo GĐ-07); SC-02 toàn bộ (đặc tả không có response lỗi) |

Số test case tối thiểu để phủ S4: 2 test case nhóm Contract, mỗi `SC` một test case. Kiểm schema SC-01 và SC-02 cũng nên gắn vào các test case Domain, Transition, Security có cùng mã status (S5 ghi `SC-nn` ở cột Truy vết).
