"""Append phase-15+ entries (module from $PHASE_SRC) to the existing data/seed.json (does not rebuild earlier phases).
Geocodes via OpenStreetMap Nominatim and, for national entries with `boundary`, adds the simplified
OSM admin boundary, using the same caches and settings as build_seed.py.
"""
import json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import importlib
SRC = importlib.import_module(os.environ.get("PHASE_SRC", "seed_source_phase15"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "geocode_cache.json")
BCACHE = os.path.join(ROOT, "data", "boundary_cache.json")
SEED = os.path.join(ROOT, "data", "seed.json")
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
bcache = json.load(open(BCACHE)) if os.path.exists(BCACHE) else {}
UA = {"User-Agent": "OpenPlaceRules-seed/0.3 (+https://openplacerules.org; low volume)"}
RETRIEVED = "2026-12-07"

def nominatim(params):
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({**params, "format": "json", "limit": 1})
    r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
    time.sleep(1.1)
    return r[0] if r else None

def geocode(q):
    if q in cache:
        return cache[q]
    try:
        r = nominatim({"q": q})
        cache[q] = {"lat": round(float(r["lat"]), 5), "lng": round(float(r["lon"]), 5), "osm_name": r["display_name"]} if r else None
    except Exception as e:
        print("geocode fail", q, e)
        return None
    json.dump(cache, open(CACHE, "w"), indent=1)
    return cache[q]

def rnd(c):  # round nested coordinate arrays to 4 dp (~11 m)
    return [rnd(x) for x in c] if isinstance(c[0], list) else [round(c[0], 4), round(c[1], 4)]

def boundary(q, threshold=0.05):
    """Simplified admin boundary polygon from OSM (GeoJSON, [lng,lat]); countries use the coarse threshold, small holes a fine one."""
    if q in bcache:
        return bcache[q]
    try:
        r = nominatim({"q": q, "polygon_geojson": 1, "polygon_threshold": threshold})
        g = r and r.get("geojson")
        if g and g["type"] in ("Polygon", "MultiPolygon"):
            bcache[q] = {"type": g["type"], "coordinates": rnd(g["coordinates"]), "osm": f'{r["osm_type"]}/{r["osm_id"]}',
                         "center": [round(float(r["lat"]), 5), round(float(r["lon"]), 5)], "osm_name": r["display_name"]}
        else:
            bcache[q] = None
    except Exception as e:
        print("boundary fail", q, e)
        return None
    json.dump(bcache, open(BCACHE, "w"))
    return bcache[q]

def in_ring(lng, lat, ring):
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        (xi, yi), (xj, yj) = ring[i], ring[j]
        if (yi > lat) != (yj > lat) and lng < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside

def cut_holes(geom, holes):
    """Cut other admin areas (e.g. Hong Kong and Macao out of China) as interior rings."""
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for q in holes:
        h = boundary(q, 0.005)
        if not h:
            print("NO HOLE BOUNDARY", q)
            continue
        hpolys = h["coordinates"] if h["type"] == "MultiPolygon" else [h["coordinates"]]
        clat, clng = h["center"]
        target = next((p for p in polys if in_ring(clng, clat, p[0])), max(polys, key=lambda p: len(p[0])))
        target.extend(hp[0] for hp in hpolys)
    return {**geom, "coordinates": polys if geom["type"] == "MultiPolygon" else polys[0],
            "source": geom["source"] + ", minus " + " and ".join(holes)}

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]

SECONDARY = ["dunya", "times", "guardian", "bbc", "abc news", "dawn", "rte", "joongang", "nation.cymru", "delivery tech", "cuscoperu", "xtour", "seoul window", "phnom penh post"]

seed = json.load(open(SEED))
existing_ids = {e["id"] for e in seed["entries"]}
out = []
for e in SRC.E:
    lat = e.get("lat"); lng = e.get("lng"); prec = None; geom = None
    if lat is not None:
        prec = "official_coordinates"
    elif e.get("geo"):
        g = geocode(e["geo"])
        if g:
            lat, lng = g["lat"], g["lng"]
            prec = "landmark" if e["scope"] in ("venue", "zones", "radius") else "representative_point"
        else:
            print("NO GEOCODE", e["name"], e.get("geo"))
    if e.get("radius_m") and lat is not None:
        geom = {"type": "circle", "center": [lat, lng], "radius_m": e["radius_m"]}
    if e.get("polygon"):
        geom = {"type": "Polygon", "coordinates": e["polygon"], "source": e.get("coord_source")}
    if e.get("boundary"):
        b = boundary(e["boundary"], e.get("threshold", 0.05))
        if b:
            geom = {"type": b["type"], "coordinates": json.loads(json.dumps(b["coordinates"])), "source": "OpenStreetMap " + b["osm"] + " (simplified)"}
            if e.get("holes"):
                geom = cut_holes(geom, e["holes"])
            if lat is None:
                lat, lng = b["center"]
            prec = "admin_boundary"
        else:
            print("NO BOUNDARY", e["name"], e["boundary"])
    rec = {
        "id": e.get("id") or slug(e["name"]),
        "name": e["name"], "kind": e["kind"], "scope": e["scope"],
        "country": e["country"], "region": e.get("region"),
        "location": {"lat": lat, "lng": lng, "precision": prec or "none", "geocode_query": e.get("geo") or e.get("boundary"), "radius_m": e.get("radius_m"), "coordinates_source": e.get("coord_source")},
        "geometry": geom,
        "rules": e["rules"], "zones": e.get("zones", []),
        "summary": e["summary"],
        "effective_or_reported_date": e.get("date"), "status": e["status"],
        "effective_from": e.get("effective_from"),
        "expires": e.get("expires"),
        "temporary": e.get("temporary", False),
        "lifecycle_note": e.get("lifecycle_note"),
        "source": {"url": e["source"], "publisher": e["publisher"], "found_via": e.get("via"),
                   "type": e.get("source_type") or ("secondary" if any(x in e["publisher"].lower() for x in SECONDARY) else "official")},
        "verification": "reported, unverified by owner",
        "retrieved": e.get("retrieved") or RETRIEVED,
    }
    if e["scope"] in ("multi_site", "organization"):
        rec["applies_at"] = "own_sites"; rec["sites"] = []
    if rec["id"] in existing_ids or rec["id"] in {r["id"] for r in out}:
        print(f"SKIP existing {rec['id']}")
        continue
    out.append(rec)
    print(f"OK {rec['id']}  {rec['location']['lat']},{rec['location']['lng']}  {rec['location']['precision']}")

seed["entries"].extend(out)
seed["count"] = len(seed["entries"])
seed["generated"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
json.dump(seed, open(SEED, "w"), indent=1, ensure_ascii=False)
print(len(out), "appended;", seed["count"], "total;",
      sum(1 for r in seed["entries"] if r["location"]["lat"] is not None), "with coordinates")
