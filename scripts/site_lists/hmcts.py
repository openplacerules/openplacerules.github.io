import json, re, sys, html as H
sys.path.insert(0, "/workspace/gb21"); import gentle
B = "https://www.find-court-tribunal.service.gov.uk"
slugs = set()
for q in ["court", "tribunal", "centre", "hearing", "justice", "magistrates", "crown", "county", "family", "civil", "house", "london", "office"]:
    h = gentle.get(f"{B}/courts?search={q}") or ""
    slugs |= set(re.findall(r'href="/courts/([a-z0-9-]+)"', h))
print("slugs", len(slugs), flush=True)
SCOT = re.compile(r"^(AB|DD|DG|EH|FK|G|HS|IV|KA|KW|KY|ML|PA|PH|TD|ZE|BT)\d")
out = []
for i, s in enumerate(sorted(slugs)):
    u = f"{B}/courts/{s}"
    p = gentle.get(u) or ""
    rec = {"slug": s, "url": u}
    m = re.search(r'maps\.google\.com/maps\?q=(-?[0-9.]+),(-?[0-9.]+)', p)
    if m: rec["lat"], rec["lng"] = float(m.group(1)), float(m.group(2))
    for blk in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', p, re.S):
        try: d = json.loads(blk)
        except Exception: continue
        if isinstance(d, dict) and d.get("name"):
            rec["name"] = H.unescape(d["name"]); a = d.get("address") or {}
            rec["address"] = ", ".join(H.unescape(str(a.get(k))) for k in ("streetAddress", "addressLocality", "postalCode") if a.get(k)); rec["postcode"] = a.get("postalCode") or ""
    txt = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", p)))
    rec["closed"] = bool(re.search(r"(This (court|tribunal|building) (is|has) (now )?closed|closed permanently)", txt, re.I))
    rec["scotland_or_ni"] = bool(SCOT.match(rec.get("postcode", "").upper()))
    rec["no_building"] = bool(re.search(r"(no public counter|not open to the public|does not have a building|cannot visit)", txt, re.I))
    out.append(rec)
    if i % 25 == 0: print(i, rec, flush=True)
json.dump(out, open("/workspace/gb21/hmcts.json", "w"), indent=1)
print("done", len(out))
