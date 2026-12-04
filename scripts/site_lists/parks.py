import json, time, urllib.request, urllib.parse, os
UA = "OpenPlaceRules-seed/0.3 (+https://openplacerules.org; low volume)"
Q = [("Hyde Park", "Hyde Park, London"), ("Kensington Gardens", "Kensington Gardens, London"),
     ("St James's Park", "St James's Park, London"), ("Victoria Tower Gardens", "Victoria Tower Gardens, London"),
     ("The Green Park", "Green Park, London"), ("The Regent's Park", "The Regent's Park, London"),
     ("Primrose Hill", "Primrose Hill, London"), ("Brompton Cemetery", "Brompton Cemetery, London")]
res = {}
for name, q in Q:
    f = "/workspace/gb21/nom/" + name.replace(" ", "_").replace("'", "") + ".json"
    if not os.path.exists(f):
        url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "jsonv2", "polygon_geojson": 1, "polygon_threshold": 0.00005, "limit": 5, "countrycodes": "gb"})
        body = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read()
        open(f, "wb").write(body); time.sleep(1.5)
    r = json.load(open(f))
    for x in r:
        g = x.get("geojson", {})
        n = len(g.get("coordinates", [[]])[0]) if g.get("type") == "Polygon" else g.get("type")
        print(name, "|", x["osm_type"], x["osm_id"], x["category"], x["type"], x["display_name"][:60], "|", g.get("type"), n)
