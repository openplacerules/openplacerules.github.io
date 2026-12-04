import json, re, sys, html as H
sys.path.insert(0, "/workspace/gb21"); import gentle
h = gentle.get("https://www.atgtickets.com/venues/")
slugs = sorted(set(re.findall(r"/venues/([a-z0-9-]+)/", h)))
out = []
for s in slugs:
    u = f"https://www.atgtickets.com/venues/{s}/"
    p = gentle.get(u) or ""
    rec = {"slug": s, "url": u}
    for blk in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', p, re.S):
        try: d = json.loads(blk)
        except Exception: continue
        for x in (d if isinstance(d, list) else d.get("@graph", [d])):
            if not isinstance(x, dict): continue
            if isinstance(x.get("geo"), dict): rec["lat"] = float(x["geo"]["latitude"]); rec["lng"] = float(x["geo"]["longitude"])
            a = x.get("address")
            if isinstance(a, dict) and "address" not in rec:
                rec["address"] = ", ".join(str(a.get(k)) for k in ("streetAddress", "addressLocality", "postalCode") if a.get(k)); rec["name"] = x.get("name"); rec["type"] = x.get("@type")
    if "address" not in rec:
        m = re.search(r'(?is)(?:address|venue-address)[^>]*>(.{0,300}?)</', p)
        rec["raw_address"] = H.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).strip() if m else None
    t = re.search(r"<title>(.*?)</title>", p, re.S); rec["title"] = H.unescape(t.group(1).strip()) if t else None
    out.append(rec); print(rec, flush=True)
json.dump(out, open("/workspace/gb21/atg.json", "w"), indent=1)
