"""Build the Excel test cases and test summary from the Markdown files of each API.

Usage: python -I tools/make_excel.py
Output: testcases/23120061_HW06_TestCases.xlsx, testcases/test_summary.md

Sources (read only):
  features/<api>/ai_raw/s5_testcases*.md, 02_audit.md, 03_extend.md  -> final test case set
  features/<api>/04_results.md                                         -> official run result
  bugs/bug_report.md                                                   -> issue of each test case
The final set is computed with the skill's own check_tc.py, so the Excel matches `coverage --final`.
"""
import importlib.util
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")

spec = importlib.util.spec_from_file_location("check_tc", ROOT / "skills/api-test-generator/scripts/check_tc.py")
ct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ct)

APIS = [
    ("FR-01", "Đăng ký", "A_FR-01_DangKy", "POST /api/register"),
    ("FR-07", "Giỏ hàng", "B_FR-07_GioHang", "GET /api/cart, POST /api/cart"),
    ("FR-18", "Quản lý đơn hàng (admin)", "C_FR-18_QuanLyDonHang",
     "GET /api/admin/orders, PUT /api/admin/orders/:id/status"),
]
GROUP_NAMES = {"D": "Domain", "T": "Transition", "S": "Security", "C": "Contract", "E": "Extend"}


def clean(cell):
    """Markdown cell -> plain text for Excel."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell)
    s = s.replace("<br>", "\n").replace("`", "")
    s = re.sub(r"~~(.+?)~~", r"\1", s)
    return s.strip()


def rows_of(text, first_cols):
    out = {}
    for t in ct.find_tables(text, first_cols):
        for _, cells in t["rows"]:
            out[cells[0]] = dict(zip(t["header"], cells))
    return out


def expand(spec_text):
    """'FR01-D-11 đến FR01-D-15, FR01-C-02' -> list of codes."""
    codes = []
    for part in re.split(r",\s*", clean(spec_text)):
        m = re.fullmatch(r"(FR\d+-[A-Z]-)(\d+) đến (FR\d+-[A-Z]-)(\d+)", part.strip())
        if m and m.group(1) == m.group(3):
            width = len(m.group(2))
            codes += [f"{m.group(1)}{i:0{width}d}" for i in range(int(m.group(2)), int(m.group(4)) + 1)]
        elif re.fullmatch(r"FR\d+-[A-Z]-\d+", part.strip()):
            codes.append(part.strip())
    return codes


def issues_by_feature():
    """Feature section of bug_report.md -> ({code: ['#47', ...]}, new, comment, {issue: (kind, [codes])})."""
    text = (ROOT / "bugs/bug_report.md").read_text(encoding="utf-8")
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    result = {}
    for sec in sections:
        fr = re.match(r"(FR-\d+)", sec)
        if not fr:
            continue
        codes, new, comment, per_issue = {}, set(), set(), {}
        for t in ct.find_tables(sec, ["Issue"]):
            hdr = t["header"]
            if "Mã test case" not in hdr:
                continue
            for _, cells in t["rows"]:
                row = dict(zip(hdr, cells))
                num = clean(row["Issue"])
                kind = clean(row.get("Mới / bình luận", ""))
                is_new = kind.lower().startswith("mới")
                (new if is_new else comment).add(num)
                entry = per_issue.setdefault(num, ("Mới" if is_new else "Bình luận", []))
                for c in expand(row["Mã test case"]):
                    codes.setdefault(c, []).append(num)
                    entry[1].append(c)
        result[fr.group(1)] = (codes, new, comment, per_issue)
    return result


def label_of(audit, code):
    a = audit.get(code)
    return (clean(a["AI đề xuất"]), clean(a["SV chốt"])) if a else ("", "")


def build():
    issue_map = issues_by_feature()
    wb = Workbook()
    summary_ws = wb.active
    summary_ws.title = "Tóm tắt"
    summary_rows, group_rows, sheet_rows = [], [], []

    for fr, name, folder, endpoints in APIS:
        api = ROOT / "features" / folder
        rep = ct.Report()
        final = ct.final_set(str(api), rep)
        if rep.errors:
            sys.exit(f"{fr}: check_tc final_set có ERROR, dừng")
        ai = ct.parse_tcs(ct.read(ct.latest(str(api), "s5_testcases")), "s5", rep)
        audit = rows_of(ct.read(api / "02_audit.md"), ct.AUDIT_COLS[:4])
        res_text = ct.read(api / "04_results.md")
        run = rows_of(res_text, ["Mã", "Request", "Status nhận"])
        fails = rows_of(res_text, ["Mã", "Kết quả mong đợi (căn cứ)"])
        codes_issue, new_issues, comment_issues, _ = issue_map.get(fr, ({}, set(), set(), {}))

        ws = wb.create_sheet(fr)
        header = ["Mã", "Tiêu đề", "Nhóm", "Truy vết", "Tiền điều kiện", "Request", "Kết quả mong đợi", "Căn cứ",
                  "Nguồn", "Nhãn đề xuất", "Nhãn SV chốt", "Kết quả chạy chính thức", "Test pass / tổng",
                  "Assertion fail", "Phân loại khi fail", "Issue", "Vì sao AI bỏ sót"]
        ws.append(header)
        n_pass = n_fail = n_bug = n_testwrong = 0
        groups = {}
        for tc in final:
            code = tc["Mã"]
            proposed, chosen = label_of(audit, code)
            if tc["src"] == "03_extend.md":
                source = "SV thêm (extend)"
            elif chosen == "VALID":
                source = "AI"
            else:
                source = f"AI, sửa sau audit ({chosen})"
            r = run.get(code, {})
            result = clean(r.get("Kết quả", ""))
            f = fails.get(code, {})
            klass = clean(f.get("Phân loại", ""))
            n_pass += result == "PASS"
            if result == "FAIL":
                n_fail += 1
                n_bug += klass.lower().startswith("bug")
                n_testwrong += klass.lower().startswith("test sai")
            g = code.split("-")[1]
            groups[g] = groups.get(g, 0) + 1
            ws.append([code, clean(tc["Tiêu đề"]), clean(tc["Nhóm"]), clean(tc["Truy vết"]),
                       clean(tc["Tiền điều kiện"]), clean(tc["Request"]), clean(tc["Kết quả mong đợi"]),
                       clean(tc["Căn cứ"]), source, proposed, chosen, result,
                       clean(r.get("Test pass / tổng", "")), clean(r.get("Assertion fail", "")), klass,
                       ", ".join(codes_issue.get(code, [])), clean(tc.get("Vì sao AI bỏ sót", ""))])
        style_sheet(ws, [12, 40, 12, 24, 36, 48, 48, 28, 18, 12, 12, 12, 10, 40, 24, 12, 36])
        sheet_rows.append((fr, ws.max_row))

        labels = [label_of(audit, t["Mã"])[1] for t in ai]
        changed = sum(1 for t in ai if label_of(audit, t["Mã"])[0] != label_of(audit, t["Mã"])[1])
        n_ext = sum(1 for t in final if t["src"] == "03_extend.md")
        summary_rows.append([f"{fr} {name}", endpoints, len(ai), labels.count("VALID"), labels.count("INVALID"),
                             labels.count("INCOMPLETE"), changed, n_ext, len(final), sum(1 for tc in final if tc["Mã"] in run), n_pass, n_fail,
                             n_bug, n_testwrong, len(new_issues), len(comment_issues)])
        group_rows.append([f"{fr} {name}"] + [groups.get(k, 0) for k in "DTSCE"] + [len(final)])

    s_header = ["API", "Endpoint", "AI sinh", "VALID", "INVALID (có sửa)", "INCOMPLETE", "SV đổi nhãn",
                "SV thêm (extend)", "Bộ cuối", "Đã chạy", "Pass", "Fail", "Fail do bug", "Fail do test sai",
                "Issue mới", "Issue cũ (bình luận)"]
    total = ["Tổng", ""] + [sum(r[i] for r in summary_rows) for i in range(2, len(s_header))]
    g_header = ["API"] + [GROUP_NAMES[k] for k in "DTSCE"] + ["Tổng"]
    g_total = ["Tổng"] + [sum(r[i] for r in group_rows) for i in range(1, len(g_header))]
    n_issue = issue_sheet(wb, issue_map)

    summary_ws.append(["Test summary HW06, Nguyễn Thị Ánh Ngọc, 23120061"])
    summary_ws.append([])
    summary_ws.append(s_header)
    first = summary_ws.max_row + 1
    for (fr, n), r in zip(sheet_rows, summary_rows):
        summary_ws.append(r[:2] + summary_formulas(fr, n, n_issue))
    last = summary_ws.max_row
    summary_ws.append(["Tổng", ""] + [f"=SUM({c}{first}:{c}{last})" for c in cols("C", len(s_header) - 2)])
    summary_ws.append([])
    summary_ws.append(g_header)
    first = summary_ws.max_row + 1
    for (fr, n), r in zip(sheet_rows, group_rows):
        row = summary_ws.max_row + 1
        summary_ws.append(r[:1] + [f'=COUNTIF({rng(fr, "A", n)},"*-{k}-*")' for k in "DTSCE"]
                          + [f"=SUM(B{row}:F{row})"])
    last = summary_ws.max_row
    summary_ws.append(["Tổng"] + [f"=SUM({c}{first}:{c}{last})" for c in cols("B", len(g_header) - 1)])
    summary_ws.append([])
    summary_ws.append(["Ghi chú: Mọi số ở hai bảng trên là công thức đếm trên các sheet FR-xx và sheet Issue, "
                       "sửa dữ liệu ở đó thì số tự cập nhật. Kết quả chạy lấy từ lần chạy Newman chính thức "
                       "của từng API (04_results.md). FR-18 có 10 test case fail vì giả định sai, SV đổi kỳ vọng "
                       "sau lần chạy (commit a475c5b); chúng tính ở cột \"Fail do test sai\". Issue lấy từ "
                       "bugs/bug_report.md."])
    for row in (3, 3 + len(summary_rows) + 3):
        for c in summary_ws[row]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="DDEBF7")
    summary_ws["A1"].font = Font(bold=True, size=13)
    for i, w in enumerate([30, 44] + [11] * 14, 1):
        summary_ws.column_dimensions[get_column_letter(i)].width = w
    for row in summary_ws.iter_rows(min_row=3):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")

    out = ROOT / "testcases"
    out.mkdir(exist_ok=True)
    wb.calculation.fullCalcOnLoad = True
    wb.save(out / "23120061_HW06_TestCases.xlsx")
    write_md(out / "test_summary.md", s_header, summary_rows + [total], g_header, group_rows + [g_total])
    print("wrote testcases/23120061_HW06_TestCases.xlsx, testcases/test_summary.md")
    for r in summary_rows + [total]:
        print(r)


def cols(start, count):
    return [get_column_letter(i) for i in range(ord(start) - 64, ord(start) - 64 + count)]


def rng(sheet, col, last_row):
    return f"'{sheet}'!${col}$2:${col}${last_row}"


def summary_formulas(fr, n, n_issue):
    """Columns C..P of the summary row; letters refer to the per-API sheet header in build()."""
    src, proposed, chosen, result, klass = (rng(fr, c, n) for c in "IJKLO")
    issue_api, issue_kind = (f"Issue!${c}$2:${c}${n_issue + 1}" for c in "BC")
    return [
        f'=COUNTIF({src},"AI*")',
        f'=COUNTIFS({src},"AI*",{chosen},"VALID")',
        f'=COUNTIFS({src},"AI*",{chosen},"INVALID")',
        f'=COUNTIFS({src},"AI*",{chosen},"INCOMPLETE")',
        f'=SUMPRODUCT((LEFT({src},2)="AI")*({proposed}<>{chosen}))',
        f'=COUNTIF({src},"SV thêm*")',
        f"=COUNTA({rng(fr, 'A', n)})",
        f'=COUNTIF({result},"PASS")+COUNTIF({result},"FAIL")',
        f'=COUNTIF({result},"PASS")',
        f'=COUNTIF({result},"FAIL")',
        f'=COUNTIFS({result},"FAIL",{klass},"Bug*")',
        f'=COUNTIFS({result},"FAIL",{klass},"Test sai*")',
        f'=COUNTIFS({issue_api},"{fr}",{issue_kind},"Mới")',
        f'=COUNTIFS({issue_api},"{fr}",{issue_kind},"Bình luận")',
    ]


def issue_sheet(wb, issue_map):
    """One row per (API, issue) so the summary can count issues with COUNTIFS."""
    ws = wb.create_sheet("Issue")
    ws.append(["Issue", "API", "Loại", "Mã test case", "Số test case"])
    for fr, (_, _, _, per_issue) in issue_map.items():
        for num, (kind, codes) in per_issue.items():
            ws.append([num, fr, kind, ", ".join(codes), len(codes)])
    for i, w in enumerate([10, 8, 12, 80, 12], 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="DDEBF7")
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    return ws.max_row - 1


def style_sheet(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="DDEBF7")
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    red, green = PatternFill("solid", fgColor="F8CBAD"), PatternFill("solid", fgColor="C6EFCE")
    for row in ws.iter_rows(min_row=2):
        cell = row[11]
        if cell.value == "FAIL":
            cell.fill = red
        elif cell.value == "PASS":
            cell.fill = green
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions


def write_md(path, s_header, s_rows, g_header, g_rows):
    def table(h, rows):
        lines = ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)]
        lines += ["| " + " | ".join(str(v) for v in r) + " |" for r in rows]
        return "\n".join(lines)

    path.write_text(
        "# Test summary HW06\n\n"
        "Sinh bằng `python -I tools/make_excel.py` từ các file Markdown của mỗi API; bản đầy đủ từng test case ở "
        "`testcases/23120061_HW06_TestCases.xlsx`.\n\n"
        "## Theo API\n\n" + table(s_header, s_rows) + "\n\n"
        "## Theo nhóm kỹ thuật (bộ cuối)\n\n" + table(g_header, g_rows) + "\n\n"
        "Ghi chú:\n\n"
        "- Kết quả chạy lấy từ lần chạy Newman chính thức của từng API (`features/<api>/04_results.md`).\n"
        "- FR-18 có 10 test case fail vì giả định sai; sinh viên đổi kỳ vọng sau lần chạy (commit `a475c5b`). "
        "Chúng tính ở cột \"Fail do test sai\", không báo bug.\n"
        "- Issue đếm theo `bugs/bug_report.md`: Issue mới do bài này tạo, issue cũ là issue của bài trước được "
        "bình luận thêm bằng chứng.\n",
        encoding="utf-8")


if __name__ == "__main__":
    build()
