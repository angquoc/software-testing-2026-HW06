# FR-18 Quản lý đơn hàng (admin) S4: JSON Schema mong đợi (bản AI)

- Bước: `s4_schema`
- Feature: FR-18, endpoint `GET /api/admin/orders` (EP-01), `PUT /api/admin/orders/:id/status` (EP-02)
- Thời gian tạo: 2026-12-07 23:51 (+07:00, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec_v2.md` (mục 3 bảng response, mục 2 body mẫu, R-02, R-14, GĐ-01 đến GĐ-07, GĐ-14, GĐ-15, GĐ-18); `ai_raw/s1_domain.md` (V-08 đến V-12, EC-44, EC-46, GĐ-20); `ai_raw/s2_state.md` (mục 6, 7); `ai_raw/s3_security.md` (SX-02 đến SX-06, SX-10, SX-12 đến SX-16; sinh viên duyệt, CH-security-01 và CH-security-02 chốt phương án a); `eshop-sut/api_specification.md` (tìm định dạng lỗi chung: Không có; các body thành công có mẫu ở mục 1.1, 1.3 đều là object JSON)
- Bài học đã có lúc sinh (G6): `L-01`
- Đã sửa trước khi giao: Không

## Giả định

GĐ đánh số tiếp theo `s3_security.md` (GĐ-01 đến GĐ-24 vẫn dùng nguyên).

- GĐ-25: Response lỗi (`4xx`) của EP-01 và EP-02 là một object JSON có ít nhất một thuộc tính ở mức gốc mang chuỗi không rỗng (thông báo lỗi). Không ép tên thuộc tính (`message` hay `error`). Lý do: Đặc tả không có định dạng lỗi chung; R-14 đòi lỗi "với thông báo phù hợp"; các body mẫu thành công của đặc tả đều là object JSON có chuỗi `message` (api_specification.md mục 1.1, 1.3); theo `L-01` không assert theo tên trường đoán. Dùng ở: SC-02, SC-03, SC-05 đến SC-09. Câu hỏi: CH-schema-02.
- GĐ-26: Kiểu của 4 trường bắt buộc trong một đơn (GĐ-04) suy từ body mẫu và bước trước: `id` số nguyên từ `1` (GĐ-20); `status` chuỗi thuộc 5 giá trị của R-02 (GĐ-07, EC-46); `total_amount` số (body mẫu EP-05 mục 4.3 dùng `200000`, kiểu số); `shipping_address` chuỗi (body mẫu EP-05 mục 4.3, GĐ-18). Lý do: Đặc tả không định nghĩa body của EP-01. Dùng ở: SC-01. Câu hỏi: CH-schema-01.

## Câu hỏi cho sinh viên

Hai câu dưới đây không chặn việc viết: Bản này đã viết theo đề xuất, chỉ đổi schema của các `SC` được nêu.

- CH-schema-01: Đặc tả không định nghĩa body của EP-01, chỉ có body mẫu của endpoint khác. Schema của một đơn (SC-01) làm thế nào? Phương án: a. Bắt buộc 4 trường của GĐ-04 và kiểm kiểu suy từ body mẫu (GĐ-26); b. Chỉ bắt buộc 4 trường, không kiểm kiểu. Đề xuất: a, theo hướng dẫn bước S4 (suy kiểu từ body mẫu, đánh dấu `GĐ`); kiểu `status` dạng liệt kê còn bắt được giá trị lạ (EC-46). Rủi ro của a: Nếu hệ thống trả `total_amount` dạng chuỗi (ví dụ `"200000.00"`), test fail; khi đó ở bước `review` sinh viên quyết định đó là bug hay sửa giả định.
- CH-schema-02: Response lỗi của EP-01, EP-02 (SC-02, SC-03, SC-05 đến SC-09) kiểm schema thế nào? Phương án: a. Object JSON có ít nhất một chuỗi không rỗng ở mức gốc (GĐ-25), áp cho mọi mã lỗi; b. Chỉ áp cho lỗi chuyển trạng thái và lỗi input (SC-05, SC-06, nơi R-14 và GĐ-05 đòi thông báo), mã `401`, `403`, `404` chỉ kiểm status; c. Không kiểm schema lỗi, chỉ kiểm status. Đề xuất: a, vì một định dạng lỗi chung cho cả hai endpoint dễ kiểm và dễ đọc; R-14 đã đòi có thông báo, áp cùng mức cho các lỗi khác không thêm quy tắc mới về tên trường.

## Nội dung

### 1. Danh sách

Đặc tả không nêu mã status hay body nào cho EP-01, EP-02 (S0 mục 3), nên mọi `SC` đều dựa trên giả định.

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 | `200` | Token admin hợp lệ (EC-01, EC-38, EC-39, EC-44, SX-01, SX-08 đến SX-11; mọi lần đọc lại tác dụng phụ) | Không có body mẫu; tên trường từ body mẫu EP-05 (mục 4.3), mục 6.2 (`status`), path `:id` | GĐ-01, GĐ-04, GĐ-14, GĐ-15, GĐ-26 |
| SC-02 | EP-01 | `401` | Thiếu token, token sai, token giả (EC-02 đến EC-06, SX-02 đến SX-05) | Không có | GĐ-03, GĐ-12, GĐ-25 |
| SC-03 | EP-01 | `403` | Token user (EC-07, SX-06) | Không có | GĐ-03, GĐ-25 |
| SC-04 | EP-02 | `200` | Chuyển hợp lệ (TR-01 đến TR-06, EC-16 đến EC-19, BV-01, BV-02) | Không có | GĐ-02 |
| SC-05 | EP-02 | `400` | `status` hoặc định dạng body sai (EC-21 đến EC-37, SX-19); `:id` sai định dạng khi hệ thống chọn `400` (EC-10 đến EC-15, BV-04, SX-18) | Không có | GĐ-06, GĐ-07, GĐ-25 |
| SC-06 | EP-02 | `400`, `409` hoặc `422` | Chuyển trạng thái không hợp lệ (IT-01 đến IT-19, EC-20) | Không có | GĐ-05, GĐ-25 |
| SC-07 | EP-02 | `401` | Thiếu token, token sai, token giả (SX-12 đến SX-15) | Không có | GĐ-03, GĐ-12, GĐ-25 |
| SC-08 | EP-02 | `403` | Token user (EC-07 với EP-02, SX-16) | Không có | GĐ-03, GĐ-25 |
| SC-09 | EP-02 | `404` | `:id` không tồn tại (EC-09, BV-03); `:id` sai định dạng khi hệ thống chọn `404` (EC-10 đến EC-15, BV-04, SX-18) | Không có | GĐ-06, GĐ-25 |

Mã không có `SC`:

- `2xx` của SX-20 đến SX-23 (trường thừa, GĐ-21): Cùng SC-04; `400` của chúng cùng SC-05.
- `401`, `403`, `404`, `405` của SX-07 (path `/api/admin/orders/`) và SX-17 (method `PATCH`): Không phải response của EP-01 hay EP-02 theo đặc tả (GĐ-22 chỉ đòi không `2xx`), nên không ép schema.
- `5xx`: Không bước nào mong đợi `5xx`.

### 2. Quyết định chung

- Draft-07. Có dùng `propertyNames` (từ draft-06), nên không dùng được với `tv4` (draft-04); ở bước `postman` kiểm bằng `pm.response.to.have.jsonSchema`.
- Không đặt `additionalProperties: false` ở đâu cả: Đặc tả không liệt kê đủ trường của đơn hay của lỗi.
- Hình dạng gốc của EP-01 không ép (GĐ-15): Chấp nhận mảng các đơn, hoặc object có ít nhất một thuộc tính là mảng các đơn. Điều "có ít nhất một" viết bằng `not` + `additionalProperties` + `not` (không thuộc tính nào khác mẫu là sai, tức là có ít nhất một thuộc tính khớp mẫu); cùng cách cho "có ít nhất một chuỗi không rỗng" ở schema lỗi.
- Trường mật khẩu (GĐ-14): Schema chặn khóa chứa `pass` (không phân biệt hoa thường, viết bằng `[Pp][Aa][Ss][Ss]`) ở mức gốc và mức đơn bằng `propertyNames`. Mức sâu hơn (ví dụ object người dùng lồng trong đơn) schema không với tới, nên kiểm riêng bằng script dò mọi mức ở SX-10.
- Theo `L-01`: Schema chỉ kiểm hình dạng. Việc tìm đúng đơn theo `id` và so giá trị vẫn làm ở test case của S1 đến S3. Ở bước `postman` xác nhận tên 4 trường của GĐ-04 có trên bản ghi thật trước khi dùng SC-01.

### 3. Schema

SC-01: GET /api/admin/orders 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "definitions": {
    "order": {
      "type": "object",
      "required": ["id", "status", "total_amount", "shipping_address"],
      "properties": {
        "id": { "type": "integer", "minimum": 1 },
        "status": { "type": "string", "enum": ["pending", "confirmed", "shipping", "delivered", "canceled"] },
        "total_amount": { "type": "number" },
        "shipping_address": { "type": "string" }
      },
      "propertyNames": { "not": { "pattern": "[Pp][Aa][Ss][Ss]" } }
    },
    "orderList": {
      "type": "array",
      "items": { "$ref": "#/definitions/order" }
    }
  },
  "anyOf": [
    { "$ref": "#/definitions/orderList" },
    {
      "type": "object",
      "propertyNames": { "not": { "pattern": "[Pp][Aa][Ss][Ss]" } },
      "not": { "additionalProperties": { "not": { "$ref": "#/definitions/orderList" } } }
    }
  ]
}
```

Danh sách rỗng (EC-44) hợp lệ với cả hai dạng: Mảng rỗng ở gốc, hoặc object có một thuộc tính là mảng rỗng.

SC-02: GET /api/admin/orders 401

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-03: GET /api/admin/orders 403

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-04: PUT /api/admin/orders/:id/status 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

Schema rỗng (nhận mọi giá trị JSON) vì GĐ-02 không kiểm nội dung body. Ở bước `postman`: Body rỗng thì bỏ qua kiểm schema (không gọi `pm.response.json()`), chỉ kiểm status; lần chuyển thật sự kiểm bằng tác dụng phụ qua EP-01 (S2 mục 6).

SC-05: PUT /api/admin/orders/:id/status 400

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-06: PUT /api/admin/orders/:id/status 400, 409 hoặc 422 (chuyển không hợp lệ)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-07: PUT /api/admin/orders/:id/status 401

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-08: PUT /api/admin/orders/:id/status 403

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-09: PUT /api/admin/orders/:id/status 404

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "not": { "additionalProperties": { "not": { "type": "string", "minLength": 1 } } }
}
```

SC-02, SC-03, SC-05 đến SC-09 dùng chung một schema lỗi (GĐ-25); mỗi mã status vẫn có `SC` riêng để truy vết và đo phủ.

### 4. Tóm tắt

| Mục | Số lượng |
|---|---|
| `SC` | 9 (EP-01: 3; EP-02: 6) |
| `SC` dựa trên giả định | 9 (đặc tả không định nghĩa response nào của EP-01, EP-02) |
| Schema khác nhau | 3: Danh sách đơn (SC-01), body thành công của EP-02 không ràng buộc (SC-04), lỗi dùng chung (7 `SC` còn lại) |
| Test case tối thiểu để phủ | 9 (mỗi `SC` một test case). Mỗi `SC` đều gắn được vào request đã có ở S1 đến S3 (cột "Khi nào" ở mục 1), nên S5 thêm kiểm schema vào các test case đó hoặc tách thành nhóm Contract |
