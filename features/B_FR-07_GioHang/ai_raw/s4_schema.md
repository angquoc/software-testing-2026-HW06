# FR-07 Giỏ hàng S4: JSON Schema mong đợi (bản AI)

- Bước: `s4_schema`
- Feature: FR-07, endpoint `GET /api/cart` (EP-01), `POST /api/cart` (EP-02)
- Thời gian tạo: 2026-12-07 15:23 (+0700, lấy từ lệnh shell)
- Công cụ: Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`)
- Căn cứ: `ai_raw/s0_spec.md` (mục 3: Đặc tả không định nghĩa response nào cho EP-01, EP-02; body mẫu mục 4.2), `ai_raw/s1_domain.md` (V-11 đến V-14, quyết định của sinh viên ở S0), `ai_raw/s2_state.md`, `ai_raw/s3_security.md`; `references/step-schema.md` và `references/postman-patterns.md` mục 6 của skill (Postman kiểm schema bằng Ajv, draft-07)
- Bài học đã có lúc sinh (G6): Không (mục "Rút từ lần làm thật" của `lessons.md` chưa có bài học nào)
- Đã sửa trước khi giao: Không

## Quyết định của sinh viên ở S3

- GĐ-23 giữ nguyên (response 500 hoặc lộ chi tiết nội bộ là sai); S3 được chốt.

## Giả định

GĐ-01 đến GĐ-24 ở các bước trước. Đặc tả không định nghĩa response nào cho hai endpoint của FR-07 (S0 mục 3), nên mọi schema ở đây dựa trên giả định. Giả định mới của bước này:

- GĐ-25: Vỏ ngoài body của `GET /api/cart` 200: Chấp nhận mảng ở gốc (mỗi phần tử là một dòng) hoặc object; với object thì mọi thuộc tính có giá trị là mảng phải gồm các dòng đúng schema dòng. Schema không ép tên thuộc tính chứa danh sách, vì đặc tả không nêu. Nhánh object vì thế không bắt buộc phải có danh sách; việc tìm dòng X trong giỏ là việc của assertion tác dụng phụ (bước `postman` lấy tên trường thật từ ảnh khảo sát). Sinh viên xác nhận vỏ ngoài ở bước `review` (CH-spec-08 a). Dùng ở: SC-01.
- GĐ-26: Kiểu của một dòng: `id` là số nguyên (mã sản phẩm, GĐ-07); `quantity` là số nguyên ≥ 1 (GĐ-06); `price` là số > 0 (giỏ lấy giá sản phẩm theo GĐ-05, mà giá sản phẩm phải dương theo SRS FR-15); `name` là chuỗi. Chỉ `id`, `quantity` bắt buộc (GĐ-09); `name`, `price` có thì phải đúng kiểu. Giá trị cụ thể (`name` = N, `price` = P) so ở assertion của test case, không ở schema. Dùng ở: SC-01.
- GĐ-27: Body lỗi (400, 404, 401, 403) dùng chung một schema: JSON không phải mảng. Lý do: GĐ-11 nói body lỗi là JSON và không kiểm tên trường; GĐ-03 nói body bị từ chối không chứa dữ liệu giỏ, nên body lỗi không được là danh sách dòng. Body không phải JSON (ví dụ trang HTML báo lỗi) làm assertion schema fail. Dùng ở: SC-02, SC-04, SC-05, SC-06.

## Câu hỏi cho sinh viên

Không có câu hỏi chặn việc viết. Câu "suy kiểu từ body mẫu hay chỉ kiểm trường bắt buộc" của bước này đã trả lời ở CH-spec-08 (chọn a: Kiểm `id`, `quantity` kiểu số, vỏ ngoài là giả định) và ở quyết định "POST chỉ kiểm JSON hợp lệ" của sinh viên sau S0.

## Nội dung

### 1. Danh sách

| Mã | Endpoint | Mã status | Khi nào | Nguồn (body mẫu ở đâu) | Giả định |
|---|---|---|---|---|---|
| SC-01 | EP-01 `GET /api/cart` | 200 | Token hợp lệ; giỏ rỗng hoặc có hàng | Không có body mẫu; tên trường của dòng lấy theo body mẫu của `POST /api/cart` (`api_specification.md` mục 4.2) | GĐ-01, GĐ-09, GĐ-14, GĐ-25, GĐ-26 |
| SC-02 | EP-01 `GET /api/cart` | 401 hoặc 403 | Thiếu token, token sai, token giả | Không có | GĐ-03, GĐ-11, GĐ-27 |
| SC-03 | EP-02 `POST /api/cart` | 200 hoặc 201 | Thêm thành công | Không có | GĐ-02; quyết định của sinh viên sau S0 (chỉ kiểm JSON hợp lệ) |
| SC-04 | EP-02 `POST /api/cart` | 400 | Body sai (GĐ-04), `name` hoặc `price` bị từ chối (GĐ-18), `id` không có (GĐ-07) | Không có | GĐ-04, GĐ-07, GĐ-11, GĐ-27 |
| SC-05 | EP-02 `POST /api/cart` | 404 | `id` không thuộc sản phẩm nào (GĐ-07) | Không có | GĐ-07, GĐ-11, GĐ-27 |
| SC-06 | EP-02 `POST /api/cart` | 401 hoặc 403 | Thiếu token, token sai, token giả | Không có | GĐ-03, GĐ-11, GĐ-27 |

401 và 403 gộp vào một `SC`, 200 và 201 gộp vào một `SC`, vì sinh viên đã chọn chấp nhận cả hai mã (CH-spec-01 a, CH-spec-02 a): Một test case chỉ nhận được một trong hai mã, tách ra thì luôn có `SC` không phủ được.

Trường nhạy cảm (`password`, GĐ-22): Schema của dòng và của object gốc có `"not": {"required": ["password"]}`. Vì schema không kiểm được mọi mức lồng, SX-10 kiểm riêng ở test bằng cách duyệt toàn bộ body tìm khóa `password`.

### 2. Schema

SC-01: GET /api/cart 200

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-01 GET /api/cart 200",
  "definitions": {
    "line": {
      "type": "object",
      "required": ["id", "quantity"],
      "properties": {
        "id": { "type": "integer" },
        "quantity": { "type": "integer", "minimum": 1 },
        "name": { "type": "string" },
        "price": { "type": "number", "exclusiveMinimum": 0 }
      },
      "not": { "required": ["password"] }
    }
  },
  "anyOf": [
    {
      "type": "array",
      "items": { "$ref": "#/definitions/line" }
    },
    {
      "type": "object",
      "not": { "required": ["password"] },
      "additionalProperties": {
        "if": { "type": "array" },
        "then": { "items": { "$ref": "#/definitions/line" } }
      }
    }
  ]
}
```

SC-02, SC-04, SC-05, SC-06: Schema lỗi dùng chung (GET 401 hoặc 403; POST 400; POST 404; POST 401 hoặc 403)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-02, SC-04, SC-05, SC-06 error body",
  "not": { "type": "array" }
}
```

SC-03: POST /api/cart 200 hoặc 201

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SC-03 POST /api/cart 200 or 201"
}
```

Schema rỗng nhận mọi giá trị JSON; assertion schema vẫn fail nếu body không phân tích được thành JSON. Đây đúng là quyết định của sinh viên: Chỉ kiểm response là JSON hợp lệ.

Không schema nào đặt `additionalProperties: false`, vì đặc tả không liệt kê trường nào của response.

### 3. Tóm tắt

- Số `SC`: 6. Cả 6 dựa trên giả định, vì đặc tả không định nghĩa response nào cho EP-01, EP-02.
- Số khối schema: 3 (SC-01; schema lỗi dùng chung cho 4 `SC`; SC-03).
- Số test case tối thiểu: 6, mỗi `SC` một test case. Có thể gắn kiểm schema vào test case đã có ở S1 đến S3 thay vì tạo request mới:
  - SC-01: EC-43 (giỏ rỗng) hoặc EC-44 (giỏ có hàng).
  - SC-02: EC-02.
  - SC-03: EC-37.
  - SC-04: EC-35.
  - SC-05: EC-18 (chỉ khi hệ thống trả 404; trả 400 thì kiểm theo SC-04).
  - SC-06: EC-08.
- SC-05 phụ thuộc hệ thống chọn 404 hay 400 cho `id` không có (GĐ-07 nhận cả hai). S5 cần ghi cách xử lý: Assertion schema áp schema lỗi chung cho cả hai mã, nên test case vẫn kiểm được dù hệ thống trả mã nào.
