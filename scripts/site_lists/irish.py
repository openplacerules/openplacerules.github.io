import json, re, sys, html as H
sys.path.insert(0, "/workspace/gb21"); import gentle
lists = {
 "flyefit": ["https://www.flyefit.ie/gyms/" + s + "/" for s in "baggot-street blanchardstown chq cork-city crumlin drumcondra dundrum finglas galway georges-street inchicore jervis-street liffey-valley macken-street northside portobello ranelagh sallynoggin sandyford stillorgan swords swordsflyehub tallaght".split()],
 "bd": ["https://bdgyms.com/club/" + s + "/" for s in "blanchardstown carlisle cherrywood northwood portlaoise".split()],
 "westwood": ["https://westwood.ie/health-clubs/" + s for s in "aston-quay-dublin-2 leopardstown-dublin-18 clontarf-dublin-3 sandymount-dublin-4 dun-laoghaire westmanstown-dublin-15".split()],
}
out = {}
for k, urls in lists.items():
    out[k] = []
    for u in urls:
        p = gentle.get(u) or ""
        r = {"url": u}
        t = re.search(r"<title>(.*?)</title>", p, re.S); r["title"] = H.unescape(t.group(1).strip()) if t else None
        for blk in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', p, re.S):
            try: d = json.loads(blk)
            except Exception: continue
            for x in (d if isinstance(d, list) else d.get("@graph", [d])):
                if isinstance(x, dict) and isinstance(x.get("geo"), dict): r["geo"] = x["geo"]; r["ld_name"] = x.get("name")
                if isinstance(x, dict) and isinstance(x.get("address"), dict): r["ld_address"] = x["address"]
        r["coords"] = re.findall(r'(?:data-lat|lat|latitude)["\']?\s*[:=]\s*["\']?(5[1-5]\.\d{3,})["\']?[\s,]+["\']?(?:data-lng|lng|lon|longitude)?["\']?\s*[:=]?\s*["\']?(-[5-9]\.\d{3,})', p)[:3]
        r["eircode"] = sorted(set(re.findall(r"\b([AC-FHKNPRTV-Y]\d{2}|D6W) ?([0-9AC-FHKNPRTV-Y]{4})\b", p)))[:4]
        txt = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', p))))
        m = re.search(r".{0,160}(?:Co\.|County|Dublin \d+|D\d{2} ?\w{4}).{0,60}", txt); r["addr_snip"] = m.group(0) if m else None
        out[k].append(r); print(json.dumps(r, ensure_ascii=False)[:600], flush=True)
json.dump(out, open("/workspace/gb21/irish.json", "w"), indent=1, ensure_ascii=False)
