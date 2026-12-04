import json, re, sys
sys.path.insert(0, "/workspace/gb21"); import gentle
urls = sorted(set(re.findall(r"https://www\.puregym\.com/gyms/[a-z0-9-]+/", open("/workspace/gb20/pg-urls.txt").read())))
out = []
for i, u in enumerate(urls):
    h = gentle.get(u)
    if not h: continue
    for blk in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: d = json.loads(blk)
        except Exception: continue
        for x in (d if isinstance(d, list) else d.get("@graph", [d])):
            if isinstance(x, dict) and isinstance(x.get("geo"), dict) and x["geo"].get("latitude") is not None:
                a = x.get("address") or {}
                out.append({"url": u, "name": x.get("name"), "lat": float(x["geo"]["latitude"]), "lng": float(x["geo"]["longitude"]),
                            "address": ", ".join(str(a.get(k)) for k in ("streetAddress", "addressLocality", "postalCode") if a.get(k)), "type": x.get("@type")})
    if i % 50 == 0: print(i, len(out), flush=True)
json.dump(out, open("/workspace/gb21/puregym.json", "w"), indent=1)
print("done", len(urls), "pages", len(out), "geo records")
