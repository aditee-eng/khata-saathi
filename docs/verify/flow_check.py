"""Task 8 Step 2, reproducible: the whole flow over HTTP, twice, against a running server.

Usage, from backend/:  uv run python ../docs/verify/flow_check.py http://127.0.0.1:8100
"""

import sys

import httpx2 as httpx

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8100"
ALL_NO = ["will", "second_marriage_or_adoption", "informal_sale", "objection", "informal_split", "fraud_or_possession"]


def ok(r):
    assert r.status_code in (200, 201), f"{r.request.method} {r.request.url} -> {r.status_code}: {r.text[:300]}"
    return r.json() if r.headers.get("content-type", "").startswith("application/json") else r.content


def run(web, n):
    print(f"\n===== run {n} =====")
    c = ok(web.post("/api/scenarios/ram_pal/photo"))
    cid, u = c["id"], f"/api/cases/{c['id']}"
    print("1 photo          state", c["state"], "case", cid)

    c = ok(web.post(f"{u}/read"))
    rev = c["review"]
    pen = [f for f in rev["fields"] if f["flagged"]]
    assert pen and {pen[0]["a"], pen[0]["b"]} == {"0.3500", "0.8500"}, pen
    print("2 read           reader", rev["reader"], "| disagreement", pen[0]["a"], "vs", pen[0]["b"],
          "| flagged", rev["left"])

    c = ok(web.put(f"{u}/field", json={"field": "plots[0].area_ha", "value": "0.3500"}))
    c = ok(web.post(f"{u}/review"))
    print("3 confirm        state", c["state"], "| total area", c["record"]["total_area_ha"])

    e = ok(web.get(f"{u}/explain"))
    assert e["text"], e
    print("4 explain        words", len(e["text"].split()), "| by", e["by"])

    c = ok(web.post(f"{u}/demo-family"))
    print("4b family        people", len(c["people"]), "| can_fill_family", c["can_fill_family"])

    c = ok(web.post(f"{u}/shares"))
    lines = c["shares"]["lines"]
    sh = {x["key"]: x["share"] for x in lines}
    print("5 shares         ", sh, "|", lines[0]["label"])
    assert sh == {"shanti": "1/4", "mahesh": "1/4", "suresh": "1/4", "pooja": "1/4", "sunita": "0"}, sh
    assert c["shares"]["status"] == "ok"

    c = ok(web.post(f"{u}/triage", json={"answers": dict.fromkeys(ALL_NO, False)}))
    assert c["tier"] == 1, c["tier"]
    print("6 triage         tier", c["tier"], c["tier_name"], "| next:", c["next"])

    ok(web.post(f"{u}/demo-papers"))
    ok(web.post(f"{u}/demo-papers?register=true"))
    c = ok(web.post(f"{u}/checks"))
    opened = [p for p in c["prepare"]["problems"] if p["status"] == "open"]
    for p in opened:
        ok(web.post(f"{u}/problems/{p['id']}/fixed"))
    print("7 papers+checks  problems fixed", len(opened))

    ok(web.post(f"{u}/ask-family"))
    for k, a in (("shanti", "approved"), ("mahesh", "approved"), ("suresh", "approved"),
                 ("pooja", "approved"), ("sunita", "informed")):
        ok(web.post(f"{u}/answers", json={"person": k, "answer": a}))
    c = ok(web.post(f"{u}/approval", json={"person": "mahesh"}))
    print("8 consent        approved by", c.get("prepare", {}).get("approved_by", "mahesh"))

    c = ok(web.post(f"{u}/file", json={"channel": "online"}))
    print("9 file           state", c["state"], "| app no", c.get("prepare", {}).get("application_no"))

    c = ok(web.post(f"{u}/clock", json={"action": "start"}))
    c = ok(web.post(f"{u}/clock", json={"action": "skip"}))
    t = c["tracking"]
    letter = t["letters"][0]
    pdf = web.get(f"{u}/letters/{letter['id']}").content
    assert pdf[:4] == b"%PDF"
    ok(web.post(f"{u}/letters/{letter['id']}/send", json={"person": "mahesh"}))
    for _ in range(3):
        c = ok(web.post(f"{u}/clock", json={"action": "skip"}))
    t = c["tracking"]
    print("10 track         day", t["day"], "| late stage", t["stages"][0]["late_by"], "| new record", t["new_record"]["arrived"])

    c = ok(web.post(f"{u}/new-record/read"))
    lines = c["tracking"]["new_record"]["check"]
    for i, line in enumerate(lines):
        if line["result"] == "unsure":
            c = ok(web.post(f"{u}/new-record/lines/{i}"))
    print("11 new record    lines", len(lines), "| state", c["state"])

    c = ok(web.post(f"{u}/value"))
    v, chk = c["value"], c["bank"]["checklist"]
    print("12 value         range", v["low"], "-", v["high"], "| confidence", v["label"], "| pledgeable", v["pledgeable"])
    c = ok(web.post(f"{u}/dossier"))
    pdf = web.get(f"{u}/dossier").content
    assert pdf[:4] == b"%PDF" and len(pdf) > 5000
    c = ok(web.post(f"{u}/send-to-bank"))
    print("13 bank          ref", c["bank"]["reference"], "| pdf bytes", len(pdf), "| checklist rows", len(chk))
    assert all(x["ok"] for x in chk), chk
    return cid


if __name__ == "__main__":
    web = httpx.Client(base_url=BASE, timeout=180)
    ok(web.post("/api/signin", json={"operator": "anita", "pin": "2468"}))
    a = run(web, 1)
    b = run(web, 2)
    assert a != b
    print(f"\nPASS — two independent runs, cases {a} and {b}, photo to bank file")
