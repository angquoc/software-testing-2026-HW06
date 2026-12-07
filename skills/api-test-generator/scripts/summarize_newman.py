"""Tóm tắt report JSON của Newman theo mã test case.

  python -I summarize_newman.py <report>.json [--md]

In: Hostname đã gọi, số liệu tổng (từ run.stats), bảng từng request (mã test case, status nhận,
test pass / tổng, assertion fail), danh sách request SETUP fail.
"""

import argparse
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

TC = re.compile(r"^([A-Z]+\d*-[DTSCE]-\d{2,})\b")


def host_of(req):
    u = req.get("url", {})
    if isinstance(u, dict):
        h = u.get("host", [])
        return ".".join(h) if isinstance(h, list) else str(h)
    m = re.match(r"https?://([^/:]+)", str(u))
    return m.group(1) if m else str(u)


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--md", action="store_true", help="In bảng Markdown")
    a = ap.parse_args()
    with open(a.report, encoding="utf-8") as f:
        run = json.load(f)["run"]

    # pm.sendRequest tạo thêm execution cùng cursor.ref, lặp lại assertion: Gộp theo (iteration, ref).
    rows = {}
    for e in run.get("executions", []):
        cur = e.get("cursor", {})
        key = (cur.get("iteration", 0), cur.get("ref") or e.get("id"))
        r = rows.get(key)
        if r is None:
            resp = e.get("response") or {}
            r = rows[key] = {
                "name": e.get("item", {}).get("name", ""),
                "iteration": cur.get("iteration", 0),
                "code": resp.get("code", "-"),
                "host": host_of(e.get("request", {})),
                "error": (e.get("requestError") or {}).get("message", ""),
                "asserts": [],
            }
        if len(e.get("assertions") or []) >= len(r["asserts"]):
            r["asserts"] = e.get("assertions") or []

    hosts = sorted({r["host"] for r in rows.values()})
    st = run.get("stats", {})
    print(f"Hostname: {', '.join(hosts)}")
    print("Tổng (run.stats): " + ", ".join(
        f"{k} {v.get('total', 0)} (fail {v.get('failed', 0)})"
        for k, v in st.items() if k in ("iterations", "requests", "assertions")))
    iters = len({r["iteration"] for r in rows.values()})

    out = []
    for r in rows.values():
        fails = [x for x in r["asserts"] if x.get("error")]
        skipped = [x for x in r["asserts"] if x.get("skipped")]
        n = len(r["asserts"]) - len(skipped)
        ok = not fails and not r["error"]
        m = TC.match(r["name"])
        out.append({
            "id": m.group(1) if m else ("SETUP" if r["name"].startswith("SETUP") else "-"),
            "name": r["name"] + (f" (lượt {r['iteration'] + 1})" if iters > 1 else ""),
            "code": r["code"],
            "tests": f"{n - len(fails)}/{n}",
            "result": "PASS" if ok else "FAIL",
            "fail": "; ".join([f"{x['assertion']}: {x['error'].get('message', '')}" for x in fails]
                              + ([f"Lỗi request: {r['error']}"] if r["error"] else [])),
        })

    tcs = [o for o in out if o["id"] not in ("SETUP", "-")]
    ids = {}
    for o in tcs:
        ids.setdefault(o["id"], []).append(o["result"])
    tc_pass = sum(1 for v in ids.values() if all(x == "PASS" for x in v))
    print(f"Test case (theo mã): {len(ids)}; pass {tc_pass}; fail {len(ids) - tc_pass}")
    bad_setup = [o for o in out if o["id"] == "SETUP" and o["result"] == "FAIL"]
    if bad_setup:
        print("SETUP fail (kết quả các test case sau có thể sai vì thiếu dữ liệu): "
              + ", ".join(o["name"] for o in bad_setup))
    print()
    if a.md:
        print("| Mã | Request | Status nhận | Test pass / tổng | Kết quả | Assertion fail |")
        print("|---|---|---|---|---|---|")
        for o in out:
            print(f"| {o['id']} | {cell(o['name'])} | {o['code']} | {o['tests']} | {o['result']} | {cell(o['fail'])} |")
    else:
        for o in out:
            print(f"{o['result']:4}  {o['code']!s:>4}  {o['tests']:>5}  {o['name']}")
            if o["fail"]:
                print(f"      {o['fail']}")


if __name__ == "__main__":
    main()
