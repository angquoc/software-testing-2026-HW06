"""Kiểm máy móc các file của skill api-test-generator (không đánh giá nội dung).

Lệnh con:
  format <file.md>...                 Dấu cấm, bảng lệch cột, khối JSON hỏng
  coverage <api> [--final] [--list] [--min N]
                                      Test case: cột, mã, truy vết; độ phủ mục thiết kế
  audit <api>                         02_audit.md khớp test case AI, nhãn hợp lệ, đếm
  extend <api> [--min N]              03_extend.md
  changes <file.md>                   Bảng "Thay đổi so với bản AI"
  collection <collection.json> <environment.json> [<api>] [--same <ai_raw/collection.json>]
                                      Collection Postman v2.1

Mã thoát: 0 khi không có ERROR, 1 khi có ERROR, 2 khi sai cách gọi.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.stdout.reconfigure(encoding="utf-8")

TC_COLS = ["Mã", "Tiêu đề", "Nhóm", "Truy vết", "Tiền điều kiện", "Request", "Kết quả mong đợi", "Căn cứ"]
EXTEND_COLS = TC_COLS + ["Vì sao AI bỏ sót", "Nguồn ý tưởng"]
AUDIT_COLS = ["Mã", "Tiêu đề", "Nhóm", "AI đề xuất", "Lý do AI đề xuất", "SV chốt", "Lý do SV", "Bản sửa"]
CHANGES_COLS = ["Vị trí", "Thay đổi", "Loại", "Vì sao AI sai / bỏ sót", "Căn cứ"]

GROUPS = {"D": "Domain", "T": "Transition", "S": "Security", "C": "Contract"}
TC_ID = re.compile(r"^([A-Z]+\d*)-([DTSCE])-(\d{2,})$")
ITEM_ID = re.compile(r"\b(EP|R|V|EC|BV|ST|EV|TR|IT|SX|SC)-\d{2,}\b")
COVER_KINDS = {"EC": "Domain", "BV": "Domain", "TR": "State", "IT": "State", "SX": "Security", "SC": "Schema"}
GD_ID = re.compile(r"GĐ-\d{2,}")
LABELS = {"VALID", "INVALID", "INCOMPLETE"}
CHANGE_TYPES = {"Sai", "Thiếu", "Thừa", "Mơ hồ", "Quyết định của SV"}
WHY_PREFIX = ("Prompt", "Giới hạn model", "Đặc thù API")
STEP_FILES = ["s0_spec", "s1_domain", "s2_state", "s3_security", "s4_schema", "s5_testcases"]


class Report:
    def __init__(self):
        self.errors = 0
        self.warns = 0

    def error(self, msg):
        self.errors += 1
        print(f"ERROR {msg}")

    def warn(self, msg):
        self.warns += 1
        print(f"WARN  {msg}")

    def info(self, msg):
        print(msg)

    def done(self):
        print(f"\n{self.errors} ERROR, {self.warns} WARN")
        return 1 if self.errors else 0


# ---------- Markdown ----------

def split_row(line):
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    cells = re.split(r"(?<!\\)\|", body)
    return [c.strip() for c in cells]


def is_sep(cells):
    return all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c) and any(cells)


def tables(text):
    """Trả về danh sách bảng: {'header', 'rows': [(lineno, cells)], 'line', 'section'} (bỏ qua khối code)."""
    out, cur, in_code, section = [], None, False, ""
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            cur = None
            continue
        if in_code:
            continue
        if line.startswith("#"):
            section = line.lstrip("#").strip()
        s = line.strip()
        if not s.startswith("|"):
            cur = None
            continue
        cells = split_row(s)
        if cur is None:
            nxt = lines[i] if i < len(lines) else ""
            if nxt.strip().startswith("|") and is_sep(split_row(nxt)):
                cur = {"header": cells, "rows": [], "line": i, "section": section}
                out.append(cur)
            continue
        if is_sep(cells) and not cur["rows"]:
            continue
        cur["rows"].append((i, cells))
    return out


def find_tables(text, first_cols):
    n = len(first_cols)
    return [t for t in tables(text) if t["header"][:n] == first_cols]


def latest(api, stem):
    d = Path(api) / "ai_raw"
    cands = []
    for p in d.glob(f"{stem}*.md"):
        m = re.fullmatch(re.escape(stem) + r"(?:_v(\d+))?\.md", p.name)
        if m:
            cands.append((int(m.group(1) or 1), p))
    return max(cands)[1] if cands else None


def read(p):
    return Path(p).read_text(encoding="utf-8")


def strip_strike(cell):
    m = re.fullmatch(r"~~(.+)~~", cell.strip())
    return (m.group(1).strip(), True) if m else (cell.strip(), False)


# ---------- Mục thiết kế ----------

def design_items(texts):
    """Mục được định nghĩa = ô đầu của một dòng bảng (trừ bảng thay đổi và bảng mục không phủ)."""
    items, removed, not_covered = {}, set(), {}
    for src, text in texts:
        for t in tables(text):
            h0 = t["header"][0] if t["header"] else ""
            if h0 == "Vị trí":
                continue
            if h0 == "Mã mục":
                for _, cells in t["rows"]:
                    if cells and ITEM_ID.fullmatch(cells[0]):
                        not_covered[cells[0]] = cells[1] if len(cells) > 1 else ""
                continue
            for _, cells in t["rows"]:
                if not cells:
                    continue
                cid, struck = strip_strike(cells[0])
                if ITEM_ID.fullmatch(cid):
                    items.setdefault(cid, src)
                    if struck:
                        removed.add(cid)
    return items, removed, not_covered


def gd_defined(texts):
    found = set()
    for _, text in texts:
        for line in text.splitlines():
            m = re.match(r"\s*[-|]?\s*(GĐ-\d{2,})\s*[:|]", line)
            if m:
                found.add(m.group(1))
    return found


# ---------- Test case ----------

def parse_tcs(text, src, rep, cols=TC_COLS, label="test case"):
    tcs = []
    tabs = find_tables(text, cols[:2])
    if not tabs:
        rep.error(f"{src}: Không thấy bảng {label} (tiêu đề bắt đầu bằng '| {' | '.join(cols[:2])} |')")
        return tcs
    for t in tabs:
        if t["header"] != cols:
            rep.error(f"{src}:{t['line']}: Cột phải là: {' | '.join(cols)}; đang là: {' | '.join(t['header'])}")
            continue
        for ln, cells in t["rows"]:
            if len(cells) != len(cols):
                rep.error(f"{src}:{ln}: {len(cells)} ô, cần {len(cols)}")
                continue
            tcs.append({"src": src, "line": ln, **dict(zip(cols, cells))})
    return tcs


def check_tcs(tcs, items, gds, rep, extend=False):
    seen = {}
    for tc in tcs:
        where = f"{tc['src']}:{tc['line']}"
        tid = tc["Mã"]
        m = TC_ID.fullmatch(tid)
        if not m:
            rep.error(f"{where}: Mã '{tid}' sai dạng <FR>-<D|T|S|C|E>-nn")
            continue
        if tid in seen:
            rep.error(f"{where}: Mã {tid} trùng với dòng {seen[tid]}")
        seen[tid] = where
        g = m.group(2)
        if g == "E":
            if not extend:
                rep.error(f"{where}: {tid} nhóm E chỉ dùng ở extend")
            if tc["Nhóm"] not in GROUPS.values():
                rep.error(f"{where}: {tid} cột Nhóm '{tc['Nhóm']}' không thuộc {list(GROUPS.values())}")
        elif tc["Nhóm"] != GROUPS[g]:
            rep.error(f"{where}: {tid} cột Nhóm '{tc['Nhóm']}' không khớp chữ {g} ({GROUPS[g]})")
        elif extend:
            rep.error(f"{where}: {tid} test case tự thêm phải dùng nhóm E")
        for col in TC_COLS[1:]:
            if not tc[col]:
                rep.error(f"{where}: {tid} cột '{col}' trống")
        ids = [x.group(0) for x in ITEM_ID.finditer(tc["Truy vết"])]
        for odd in re.findall(r"\b[A-Z]{1,3}-\d+\b", ITEM_ID.sub("", tc["Truy vết"])):
            rep.warn(f"{where}: {tid} truy vết có mã lạ {odd}")
        if not ids:
            rep.error(f"{where}: {tid} cột Truy vết không có mã mục thiết kế")
        for r in ids:
            if r not in items:
                rep.error(f"{where}: {tid} truy vết {r} không có trong mục thiết kế")
        if not re.search(r"\b[1-5]\d\d\b", tc["Kết quả mong đợi"]):
            rep.warn(f"{where}: {tid} kết quả mong đợi không có mã status")
        for gd in GD_ID.findall(tc["Căn cứ"] + " " + tc["Kết quả mong đợi"]):
            if gd not in gds:
                rep.warn(f"{where}: {tid} dùng {gd} nhưng không thấy định nghĩa")
    return seen


def final_set(api, rep):
    """Bộ cuối: Test case AI (bản mới nhất) theo nhãn chốt ở 02_audit.md, cộng 03_extend.md."""
    s5 = latest(api, "s5_testcases")
    audit_p = Path(api) / "02_audit.md"
    ext_p = Path(api) / "03_extend.md"
    if not s5 or not audit_p.exists():
        rep.error("--final cần ai_raw/s5_testcases*.md và 02_audit.md")
        return []
    ai = parse_tcs(read(s5), s5.name, rep)
    atext = read(audit_p)
    audit_rows = {}
    for t in find_tables(atext, AUDIT_COLS[:4]):
        for ln, cells in t["rows"]:
            if len(cells) == len(AUDIT_COLS):
                audit_rows[cells[0]] = dict(zip(AUDIT_COLS, cells))
    fixes = {tc["Mã"]: tc for t in find_tables(atext, TC_COLS) for tc in parse_tcs_rows(t, "02_audit.md")}
    out = []
    for tc in ai:
        a = audit_rows.get(tc["Mã"])
        if not a or a["SV chốt"] not in LABELS:
            rep.error(f"02_audit.md: {tc['Mã']} chưa có nhãn chốt")
            continue
        if a["SV chốt"] == "VALID":
            out.append(tc)
        elif a["Bản sửa"].startswith("Loại"):
            continue
        elif tc["Mã"] in fixes:
            out.append(fixes[tc["Mã"]])
        else:
            rep.error(f"02_audit.md: {tc['Mã']} nhãn {a['SV chốt']} nhưng không có bản sửa ở mục Bản sửa")
    if ext_p.exists():
        out += parse_tcs(read(ext_p), "03_extend.md", rep, EXTEND_COLS, "extend")
    else:
        rep.warn("Chưa có 03_extend.md")
    return out


def parse_tcs_rows(t, src):
    return [{"src": src, "line": ln, **dict(zip(TC_COLS, cells))}
            for ln, cells in t["rows"] if len(cells) == len(TC_COLS)]


def cmd_coverage(a):
    rep = Report()
    api = Path(a.api)
    if a.final:
        dpath = api / "01_design.md"
        if not dpath.exists():
            rep.error("--final cần 01_design.md")
            return rep.done()
        dtexts = [("01_design.md", read(dpath))]
        tcs = final_set(api, rep)
        extra = [(p.name, read(p)) for p in [api / "02_audit.md", api / "03_extend.md"] if p.exists()]
        s5 = latest(api, "s5_testcases")
        nc_texts = [(s5.name, read(s5))] if s5 else []
    else:
        dtexts = []
        for stem in STEP_FILES[:5]:
            p = latest(api, stem)
            if p:
                dtexts.append((p.name, read(p)))
            else:
                rep.warn(f"Không có ai_raw/{stem}.md")
        s5 = latest(api, "s5_testcases")
        if not s5:
            rep.error("Không có ai_raw/s5_testcases.md")
            return rep.done()
        tcs = parse_tcs(read(s5), s5.name, rep)
        extra = []
        nc_texts = [(s5.name, read(s5))]
    items, removed, _ = design_items(dtexts)
    _, _, not_covered = design_items(nc_texts + extra)
    gds = gd_defined(dtexts + nc_texts + extra)
    check_tcs([t for t in tcs if not t["Mã"].split("-")[1:2] == ["E"]], items, gds, rep)
    ext = [t for t in tcs if t["Mã"].split("-")[1:2] == ["E"]]
    if ext:
        check_tcs(ext, items, gds, rep, extend=True)

    print(f"\nTest case: {len(tcs)}")
    by_group = {}
    for t in tcs:
        g = t["Mã"].split("-")[1] if "-" in t["Mã"] else "?"
        by_group[g] = by_group.get(g, 0) + 1
    print("  " + ", ".join(f"{g}: {n}" for g, n in sorted(by_group.items())))
    if len(tcs) < a.min:
        rep.error(f"Có {len(tcs)} test case, cần ít nhất {a.min}")

    covered = {}
    for t in tcs:
        for r in ITEM_ID.finditer(t["Truy vết"]):
            covered.setdefault(r.group(0), []).append(t["Mã"])
    print("\nĐộ phủ mục thiết kế (mục bị loại không tính):")
    print(f"| Kỹ thuật | Loại mục | Phủ | Tổng | % |\n|---|---|---|---|---|")
    missing = []
    tot_c = tot_n = 0
    for kind, tech in COVER_KINDS.items():
        ids = sorted(i for i in items if i.startswith(kind + "-") and i not in removed)
        if not ids:
            continue
        c = [i for i in ids if i in covered]
        tot_c += len(c)
        tot_n += len(ids)
        print(f"| {tech} | {kind} | {len(c)} | {len(ids)} | {100 * len(c) / len(ids):.1f} |")
        missing += [i for i in ids if i not in covered]
    if tot_n:
        print(f"| Tổng | | {tot_c} | {tot_n} | {100 * tot_c / tot_n:.1f} |")
    for i in missing:
        if i in not_covered:
            rep.warn(f"{i} không có test case; lý do đã ghi: {not_covered[i]}")
        else:
            rep.error(f"{i} ({items[i]}) không có test case và không có trong bảng 'Mã mục' (mục không phủ)")
    for r in sorted(covered):
        if r in removed:
            rep.warn(f"{r} đã bị loại ở bản duyệt nhưng vẫn được {', '.join(covered[r])} truy vết")
    if a.list:
        print("\nDanh sách test case:")
        for t in tcs:
            print(f"  {t['Mã']}  {t['Tiêu đề']}")
    return rep.done()


def cmd_audit(a):
    rep = Report()
    api = Path(a.api)
    s5 = latest(api, "s5_testcases")
    ap = api / "02_audit.md"
    if not s5 or not ap.exists():
        rep.error("Cần ai_raw/s5_testcases*.md và 02_audit.md")
        return rep.done()
    ai = parse_tcs(read(s5), s5.name, rep)
    atext = read(ap)
    rows = []
    tabs = find_tables(atext, AUDIT_COLS[:4])
    if not tabs:
        rep.error("02_audit.md: Không thấy bảng audit")
        return rep.done()
    for t in tabs:
        if t["header"] != AUDIT_COLS:
            rep.error(f"02_audit.md:{t['line']}: Cột phải là: {' | '.join(AUDIT_COLS)}")
            continue
        for ln, cells in t["rows"]:
            if len(cells) != len(AUDIT_COLS):
                rep.error(f"02_audit.md:{ln}: {len(cells)} ô, cần {len(AUDIT_COLS)}")
                continue
            rows.append((ln, dict(zip(AUDIT_COLS, cells))))
    fixes = {tc["Mã"] for t in find_tables(atext, TC_COLS) for tc in parse_tcs_rows(t, "02_audit.md")}
    ai_ids = [t["Mã"] for t in ai]
    count = {}
    for i in ai_ids:
        count[i] = 0
    counts = {k: 0 for k in LABELS}
    changed = removed = pending = fixed = 0
    for ln, r in rows:
        tid = r["Mã"]
        if tid not in count:
            rep.error(f"02_audit.md:{ln}: {tid} không có trong {s5.name}")
            continue
        count[tid] += 1
        if r["AI đề xuất"] not in LABELS:
            rep.error(f"02_audit.md:{ln}: {tid} 'AI đề xuất' = '{r['AI đề xuất']}' không hợp lệ")
        if not r["Lý do AI đề xuất"]:
            rep.error(f"02_audit.md:{ln}: {tid} thiếu lý do AI đề xuất")
        sv = r["SV chốt"]
        if not sv:
            pending += 1
            continue
        if sv not in LABELS:
            rep.error(f"02_audit.md:{ln}: {tid} 'SV chốt' = '{sv}' không hợp lệ")
            continue
        counts[sv] += 1
        if sv != r["AI đề xuất"]:
            changed += 1
            if not r["Lý do SV"]:
                rep.error(f"02_audit.md:{ln}: {tid} SV đổi nhãn mà không ghi lý do")
        if sv != "VALID":
            if r["Bản sửa"].startswith("Loại"):
                removed += 1
            elif tid not in fixes:
                rep.error(f"02_audit.md:{ln}: {tid} nhãn {sv} cần bản sửa ở mục Bản sửa hoặc 'Loại: <lý do>'")
            else:
                fixed += 1
    for tid, n in count.items():
        if n == 0:
            rep.error(f"02_audit.md: {tid} chưa có dòng audit")
        elif n > 1:
            rep.error(f"02_audit.md: {tid} có {n} dòng audit")
    if pending:
        rep.warn(f"{pending} dòng chưa có 'SV chốt'")
    total = sum(counts.values())
    print(f"\n| Nhãn | Số test case | % |\n|---|---|---|")
    for k in ["VALID", "INVALID", "INCOMPLETE"]:
        pct = f"{100 * counts[k] / total:.1f}" if total else "0"
        print(f"| {k} | {counts[k]} | {pct} |")
    print(f"| Tổng đã chốt | {total} | |")
    print(f"\nINVALID loại: {removed}; INVALID / INCOMPLETE có bản sửa: {fixed}")
    print(f"Sinh viên đổi nhãn so với đề xuất: {changed}")
    return rep.done()


def cmd_extend(a):
    rep = Report()
    api = Path(a.api)
    p = api / "03_extend.md"
    if not p.exists():
        rep.error("Không có 03_extend.md")
        return rep.done()
    tcs = parse_tcs(read(p), "03_extend.md", rep, EXTEND_COLS, "extend")
    dtexts = [(q.name, read(q)) for q in [api / "01_design.md"] if q.exists()]
    if not dtexts:
        rep.warn("Không có 01_design.md, không kiểm được truy vết")
    items, _, _ = design_items(dtexts)
    gds = gd_defined(dtexts + [("03_extend.md", read(p))])
    if dtexts:
        check_tcs(tcs, items, gds, rep, extend=True)
    s5 = latest(api, "s5_testcases")
    ai_ids = {t["Mã"] for t in parse_tcs(read(s5), s5.name, Report())} if s5 else set()
    for t in tcs:
        where = f"03_extend.md:{t['line']}"
        if t["Mã"] in ai_ids:
            rep.error(f"{where}: {t['Mã']} trùng mã test case AI")
        if not t["Vì sao AI bỏ sót"].startswith(WHY_PREFIX):
            rep.error(f"{where}: {t['Mã']} 'Vì sao AI bỏ sót' phải mở đầu bằng {' / '.join(WHY_PREFIX)}")
        if not t["Nguồn ý tưởng"]:
            rep.error(f"{where}: {t['Mã']} thiếu 'Nguồn ý tưởng'")
    by = {}
    for t in tcs:
        by[t["Nhóm"]] = by.get(t["Nhóm"], 0) + 1
    print(f"\nTest case tự thêm: {len(tcs)} ({', '.join(f'{k}: {v}' for k, v in by.items())})")
    if len(tcs) < a.min:
        rep.error(f"Cần ít nhất {a.min}")
    return rep.done()


def cmd_changes(a):
    rep = Report()
    text = read(a.file)
    tabs = find_tables(text, CHANGES_COLS[:2])
    if not tabs:
        rep.error(f"{a.file}: Không thấy bảng thay đổi")
        return rep.done()
    n = 0
    for t in tabs:
        if t["header"] != CHANGES_COLS:
            rep.error(f"{a.file}:{t['line']}: Cột phải là: {' | '.join(CHANGES_COLS)}")
            continue
        for ln, cells in t["rows"]:
            if len(cells) != len(CHANGES_COLS):
                rep.error(f"{a.file}:{ln}: {len(cells)} ô, cần {len(CHANGES_COLS)}")
                continue
            r = dict(zip(CHANGES_COLS, cells))
            n += 1
            for col in ["Vị trí", "Thay đổi", "Căn cứ"]:
                if not r[col]:
                    rep.error(f"{a.file}:{ln}: Cột '{col}' trống")
            if r["Loại"] not in CHANGE_TYPES:
                rep.error(f"{a.file}:{ln}: Loại '{r['Loại']}' không thuộc {sorted(CHANGE_TYPES)}")
            why = r["Vì sao AI sai / bỏ sót"]
            if r["Loại"] == "Quyết định của SV":
                continue
            if not why.startswith(WHY_PREFIX):
                rep.error(f"{a.file}:{ln}: 'Vì sao AI sai / bỏ sót' phải mở đầu bằng {' / '.join(WHY_PREFIX)}")
    print(f"\nSố dòng thay đổi: {n}")
    return rep.done()


# ---------- format ----------

def cmd_format(a):
    rep = Report()
    for f in a.files:
        text = read(f)
        in_code, lang, buf, start = False, "", [], 0
        for i, line in enumerate(text.splitlines(), 1):
            st = line.lstrip()
            if st.startswith("```"):
                if not in_code:
                    in_code, lang, buf, start = True, st[3:].strip().lower(), [], i
                else:
                    if lang == "json":
                        try:
                            json.loads("\n".join(buf))
                        except json.JSONDecodeError as e:
                            rep.error(f"{f}:{start}: Khối JSON không hợp lệ: {e}")
                    in_code = False
                continue
            if in_code:
                buf.append(line)
                continue
            plain = re.sub(r"`[^`]*`", "X", line)
            for ch, name in [("—", "gạch dài"), ("–", "gạch ngắn"), ("·", "chấm giữa")]:
                if ch in plain:
                    rep.error(f"{f}:{i}: Có dấu {name} '{ch}'")
            if re.search(r"(?<![\w/]):\s+[a-zàáảãạăắằẳẵặâấầẩẫậđèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵ]", plain) \
                    and not re.search(r"https?:", plain):
                rep.warn(f"{f}:{i}: Có thể chưa viết hoa sau dấu ':'")
        if in_code:
            rep.error(f"{f}: Khối code mở ở dòng {start} chưa đóng")
        for t in tables(text):
            w = len(t["header"])
            for ln, cells in t["rows"]:
                if len(cells) != w:
                    rep.error(f"{f}:{ln}: Bảng ở dòng {t['line']} có {w} cột, dòng này {len(cells)} ô")
    return rep.done()


# ---------- collection ----------

def walk(items, path=()):
    for it in items:
        if "item" in it:
            yield from walk(it["item"], path + (it.get("name", ""),))
        else:
            yield path, it


def scripts(obj, listen=None):
    out = []
    for ev in obj.get("event", []) or []:
        if listen and ev.get("listen") != listen:
            continue
        ex = ev.get("script", {}).get("exec", [])
        out.append("\n".join(ex) if isinstance(ex, list) else str(ex))
    return "\n".join(out)


def url_raw(req):
    u = req.get("url", "")
    return u.get("raw", "") if isinstance(u, dict) else u


def cmd_collection(a):
    rep = Report()
    try:
        col = json.loads(read(a.collection))
        env = json.loads(read(a.environment))
    except (OSError, json.JSONDecodeError) as e:
        rep.error(f"Không đọc được JSON: {e}")
        return rep.done()
    if "v2.1" not in col.get("info", {}).get("schema", ""):
        rep.error("info.schema không phải v2.1")
    env_vars = {v["key"]: v.get("value", "") for v in env.get("values", []) if v.get("enabled", True)}
    base = env_vars.get("baseUrl")
    if not base:
        rep.error("Environment không có baseUrl")
    else:
        host = urlparse(base).hostname
        if host not in ("localhost", "127.0.0.1"):
            rep.error(f"baseUrl = {base}: Chỉ được localhost / 127.0.0.1")
    pre = scripts(col, "prerequest")
    if "X-Student-Id" not in pre or "console.log" not in pre:
        rep.error("Pre-request cấp collection phải gắn X-Student-Id và console.log")
    col_vars = {v["key"] for v in col.get("variable", [])}
    all_scripts = scripts(col)
    reqs = list(walk(col.get("item", [])))
    for _, it in reqs:
        all_scripts += "\n" + scripts(it)
    set_vars = set(re.findall(r"\.(?:collectionVariables|environment|variables|globals)\.set\(\s*['\"]([^'\"]+)", all_scripts))
    known = set(env_vars) | col_vars | set_vars
    names = {}
    for path, it in reqs:
        name = it.get("name", "")
        where = "/".join(path + (name,))
        req = it.get("request", {})
        raw = url_raw(req)
        if not raw.startswith("{{baseUrl}}"):
            rep.error(f"{where}: URL '{raw}' không bắt đầu bằng {{{{baseUrl}}}}")
        blob = json.dumps(req, ensure_ascii=False)
        for v in set(re.findall(r"\{\{([^{}$][^{}]*)\}\}", blob)):
            if v not in known:
                rep.warn(f"{where}: Biến {{{{{v}}}}} không thấy đặt ở environment, collection hay script")
        tests = scripts(it, "test")
        if "pm.test" not in tests:
            rep.error(f"{where}: Không có pm.test")
        elif not name.startswith("SETUP") and "status" not in tests:
            rep.warn(f"{where}: Không thấy kiểm status")
        m = re.match(r"([A-Z]+\d*-[DTSCE]-\d{2,})\b", name)
        if m:
            names.setdefault(m.group(1), []).append(where)
        elif not name.startswith("SETUP"):
            rep.warn(f"{where}: Tên request không bắt đầu bằng mã test case hay SETUP")
    print(f"\nRequest: {len(reqs)}; mã test case có request: {len(names)}")
    for tid, ws in names.items():
        if len(ws) > 1:
            rep.warn(f"{tid} có {len(ws)} request: {', '.join(ws)}")
    if a.api:
        frep = Report()
        print("\n(Đọc bộ test case cuối)")
        final = {t["Mã"] for t in final_set(Path(a.api), frep)}
        rep.errors += frep.errors
        prefix = {i.split("-")[0] for i in final}
        for tid in sorted(final - set(names)):
            rep.error(f"{tid} (bộ cuối) không có request")
        for tid in sorted(set(names) - final):
            if tid.split("-")[0] in prefix:
                rep.warn(f"{tid} có request nhưng không thuộc bộ cuối")
    if a.same:
        try:
            ai = json.loads(read(a.same))
        except (OSError, json.JSONDecodeError) as e:
            rep.error(f"--same: Không đọc được {a.same}: {e}")
            return rep.done()
        cur = {it.get("name"): it for it in col.get("item", []) if "item" in it}
        for folder in [it for it in ai.get("item", []) if "item" in it]:
            fn = folder.get("name")
            if fn not in cur:
                rep.error(f"--same: Folder '{fn}' của bản AI không có trong collection")
            elif cur[fn] != folder:
                rep.error(f"--same: Folder '{fn}' khác bản AI")
            else:
                print(f"--same: Folder '{fn}' giống bản AI")
    return rep.done()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("format")
    p.add_argument("files", nargs="+")
    p = sub.add_parser("coverage")
    p.add_argument("api")
    p.add_argument("--final", action="store_true")
    p.add_argument("--list", action="store_true")
    p.add_argument("--min", type=int, default=35)
    p = sub.add_parser("audit")
    p.add_argument("api")
    p = sub.add_parser("extend")
    p.add_argument("api")
    p.add_argument("--min", type=int, default=5)
    p = sub.add_parser("changes")
    p.add_argument("file")
    p = sub.add_parser("collection")
    p.add_argument("collection")
    p.add_argument("environment")
    p.add_argument("api", nargs="?")
    p.add_argument("--same")
    a = ap.parse_args()
    fn = {"format": cmd_format, "coverage": cmd_coverage, "audit": cmd_audit, "extend": cmd_extend,
          "changes": cmd_changes, "collection": cmd_collection}[a.cmd]
    sys.exit(fn(a))


if __name__ == "__main__":
    main()
