# Mẫu Postman và Newman

Các mẫu dưới đây đã chạy trên Newman 6.2.3 và `newman-reporter-htmlextra` 1.23.1 với một server giả ở `127.0.0.1` (07/12/2026), trừ chỗ ghi "chưa chạy thử". Tên trường của hệ thống thật (ví dụ `token`, `id`) phải lấy từ đặc tả và ảnh khảo sát, không lấy từ mẫu.

## Mục lục

1. Khung collection v2.1
2. Header `X-Student-Id` ở cấp collection
3. Environment
4. Request có body JSON và dữ liệu duy nhất
5. Đăng nhập và nối biến (token, id)
6. Test status, body, schema
7. Kiểm tác dụng phụ bằng `pm.sendRequest`
8. Data-driven bằng CSV
9. Thứ tự request và folder
10. Lệnh Newman
11. Lỗi hay gặp

---

## 1. Khung collection v2.1

```json
{
  "info": {
    "name": "<MSSV>_<HW>_<Hệ thống>",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "variable": [ { "key": "studentId", "value": "<MSSV>" } ],
  "event": [ { "listen": "prerequest", "script": { "type": "text/javascript", "exec": [ "..." ] } } ],
  "item": [
    { "name": "<FR> <tên feature>", "item": [ { "name": "<Mã TC> <tiêu đề tiếng Anh>", "request": { }, "event": [ ] } ] }
  ]
}
```

- Mỗi feature một folder; tên request bắt đầu bằng mã test case (ví dụ `FR01-D-03 Register with duplicate email`) để report Newman và `summarize_newman.py` gom đúng theo mã.
- Request chuẩn bị dữ liệu (không phải test case) đặt tên bắt đầu bằng `SETUP` (ví dụ `SETUP Login as user`), để script tóm tắt tách riêng.
- Không nối thư mục dự án vào Local View của Postman: Local View lưu dạng YAML v3, Newman không chạy được. Làm trên workspace, export "Collection v2.1".

## 2. Header `X-Student-Id` ở cấp collection

```javascript
pm.request.headers.upsert({ key: 'X-Student-Id', value: pm.collectionVariables.get('studentId') });
console.log('X-Student-Id: ' + pm.request.headers.get('X-Student-Id') + ' -> ' + pm.request.method + ' ' + pm.variables.replaceIn(pm.request.url.toString()));
```

- Script ở `event` cấp collection chạy trước **mọi** request, kể cả request trong folder.
- `pm.request.url.toString()` in nguyên `{{baseUrl}}`; `pm.variables.replaceIn(...)` in địa chỉ đã thay biến (thấy được `localhost` trong console).
- Newman in dòng `console.log` ra CLI; htmlextra đưa vào report khi có `--reporter-htmlextra-logs`.
- Thứ tự: Pre-request cấp collection chạy **trước** pre-request của request. Biến do request tự đặt ở pre-request của nó thì dòng console vẫn in `{{tên biến}}` chưa thay (đã chạy thử); request gửi đi vẫn đúng giá trị.

## 3. Environment

```json
{
  "name": "local",
  "values": [
    { "key": "baseUrl", "value": "http://localhost:3000", "enabled": true },
    { "key": "userEmail", "value": "<tài khoản mẫu của SRS>", "enabled": true },
    { "key": "userPassword", "value": "<mật khẩu mẫu của SRS>", "enabled": true }
  ]
}
```

Chỉ tài khoản mẫu mà đặc tả công bố cho môi trường local. Không bao giờ đưa tài khoản, khóa của môi trường thật.

## 4. Request có body JSON và dữ liệu duy nhất

```json
{
  "method": "POST",
  "url": "{{baseUrl}}/api/<path>",
  "header": [ { "key": "Content-Type", "value": "application/json" } ],
  "body": { "mode": "raw", "raw": "{\"email\":\"u{{$timestamp}}@test.com\",\"password\":\"{{userPassword}}\"}" }
}
```

- `{{$timestamp}}` (giây Unix) đổi theo lượt chạy; hai request trong cùng một giây trùng nhau. Cần nhiều giá trị khác nhau trong một lượt thì sinh ở pre-request của request: `pm.collectionVariables.set('uniq', Date.now() + '_' + Math.floor(Math.random()*1e6));` rồi dùng `{{uniq}}`.
- Biên độ dài chuỗi: Sinh ở pre-request của request, ví dụ `pm.collectionVariables.set('name255', 'a'.repeat(255));`, không viết tay chuỗi dài vào body. Đã chạy thử: Server nhận đủ 255 ký tự.
- Gửi sai kiểu, null, thiếu trường: Viết thẳng vào `raw` (`"quantity": "abc"`, `"quantity": null`), không dùng biến để kiểu không bị đổi thành chuỗi.

## 5. Đăng nhập và nối biến

Request `SETUP Login as user`, script test:

```javascript
pm.test('login ok', () => pm.response.to.have.status(200));
pm.collectionVariables.set('userToken', pm.response.json().token);
```

Request sau dùng header `Authorization: Bearer {{userToken}}`, hoặc khai báo `"auth": { "type": "bearer", "bearer": [ { "key": "token", "value": "{{userToken}}", "type": "string" } ] }`. Đã chạy thử cả hai cách. Test thiếu token hay token sai thì dùng cách header (xóa hẳn header, hoặc đặt giá trị sai), để thấy rõ trong collection request gửi gì.

Lưu id vừa tạo: `pm.collectionVariables.set('newId', pm.response.json().id);` rồi dùng `{{newId}}` trong path. Đã chạy thử: Biến đặt ở request trước đọc được ở request sau cùng lượt.

Tên trường (`token`, `id`) lấy từ đặc tả; đặc tả không nói thì lấy từ ảnh khảo sát và ghi vào bảng thay đổi.

## 6. Test status, body, schema

```javascript
const schema = { /* SC-nn của 01_design.md */ };
pm.test('FR01-C-01 status 201', () => pm.response.to.have.status(201));
pm.test('FR01-C-01 schema SC-01', () => pm.response.to.have.jsonSchema(schema));
pm.test('FR01-C-01 body message', () => pm.expect(pm.response.json().message).to.be.a('string'));
pm.test('FR01-S-04 no password in response', () => pm.expect(pm.response.json()).to.not.have.property('password'));
```

- Tên test bắt đầu bằng mã test case để report đọc được.
- `pm.response.to.have.jsonSchema` dùng Ajv (draft-07). `tv4.validate(data, schema)` trả `true`/`false`, dùng khi cần kiểm phủ định. Đã chạy thử cả hai.
- Response không phải JSON thì `pm.response.json()` ném lỗi và test fail với lỗi cú pháp; nếu kết quả mong đợi là JSON thì để fail như vậy (đó là phát hiện), nếu không chắc thì kiểm `pm.response.headers.get('Content-Type')` trước.
- Không nới test khi hệ thống sai đặc tả.

## 7. Kiểm tác dụng phụ bằng `pm.sendRequest`

```javascript
pm.sendRequest({
  url: pm.environment.get('baseUrl') + '/api/<path đọc lại>',
  method: 'GET',
  header: { 'Authorization': 'Bearer ' + pm.collectionVariables.get('userToken'),
            'X-Student-Id': pm.collectionVariables.get('studentId') }
}, (err, res) => {
  pm.test('FR07-D-02 side effect: item added', () => {
    pm.expect(err).to.be.null;
    pm.expect(res.json()).to.be.an('array');
  });
});
```

- `pm.sendRequest` **không** đi qua pre-request cấp collection (chạy thử: Không có dòng console nào cho request này), nên phải tự gắn `X-Student-Id`.
- Cách khác dễ đọc hơn trong report: Một request riêng ngay sau (tên `<Mã TC> verify ...`), khi dự án chấp nhận một test case có hai request.

## 8. Data-driven bằng CSV

`postman/data/<feature>.csv`:

```csv
caseId,email,password,expectedStatus
FR01-D-05,,Password1!,400
FR01-D-06,notanemail,Password1!,400
```

Script test: `pm.expect(pm.response.code).to.eql(Number(pm.iterationData.get('expectedStatus')));`. Chạy: `newman run ... -d postman/data/<feature>.csv`. Đã chạy thử.

- Mỗi dòng là một iteration chạy **cả collection** (hoặc cả folder với `--folder`). Dùng data-driven cho một folder riêng chứa một request tham số hóa, chạy bằng lệnh riêng; không trộn với folder chạy một lần.
- Cột `caseId` để biết dòng nào fail; đưa vào tên test: `pm.test(pm.iterationData.get('caseId') + ' status', ...)`.

## 9. Thứ tự request và folder

- Newman chạy theo thứ tự trong file. Request tạo dữ liệu đứng trước request dùng nó.
- Mỗi folder tự đăng nhập lại (request `SETUP` đầu folder) để chạy riêng một folder bằng `--folder` vẫn được.
- Test case chuyển trạng thái: Một chuỗi request trong cùng folder, mỗi request một lần chuyển, sau mỗi lần chuyển đọc lại trạng thái.

## 10. Lệnh Newman

Chạy thử (ghi ra thư mục tạm):

```bash
npx newman run postman/<collection>.json -e postman/<env>.json -r cli,json --reporter-json-export _try/<tên>.json
```

Chạy chính thức (sinh viên chạy; tên report do dự án chốt):

```bash
npx newman run postman/<collection>.json -e postman/<env>.json \
  -r cli,htmlextra,json \
  --reporter-htmlextra-export reports/newman/<tên>.html \
  --reporter-htmlextra-logs \
  --reporter-json-export reports/newman/<tên>.json
```

- `--folder "<tên folder>"` chạy một folder; lặp `--folder` để chạy nhiều folder.
- Mã thoát khác 0 khi có assertion fail; CI dựa vào mã này.
- Report JSON dùng cho `summarize_newman.py`.

## 11. Lỗi hay gặp

- Request thiếu `Content-Type: application/json`: Body JSON đến server thành chuỗi, server báo thiếu trường, test "đúng" vì lý do sai.
- Biến chưa đặt (`{{userToken}}` khi login fail): Postman gửi nguyên chuỗi `{{userToken}}`; test 401 vẫn qua. Request `SETUP` phải có test status để thấy nguyên nhân.
- Dùng `pm.environment.set` cho giá trị trong lượt chạy: Newman không ghi lại environment trừ khi có `--export-environment`; dùng `pm.collectionVariables` cho giá trị tạm.
- Đặt test trong `prerequest` thay vì `test`: Test không có response để kiểm.
- Export collection v2.0 thay vì v2.1: Một số trường `auth` khác cấu trúc.
