#!/usr/bin/env python3
# OpenPlaceRules try-it: nearest sourced place rules to a point (static JSON, no key).
import json, math, urllib.request, urllib.error
BASE = "https://openplacerules.org/api/v1"
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=20) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404: return None   # empty tiles are not published
        raise
def km(a, b, c, d):
    r = math.pi / 180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 12742 * math.asin(math.sqrt(x))
def nearest(lat, lng, activity, n=3):
    y, x = math.floor(lat), math.floor(lng); seen = {}
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            t = get(f"{BASE}/near/{y+dy}/{(x+dx+180)%360-180}.json")
            for p in (t or {}).get("places", []):
                if p.get("lat") is not None and activity in (p.get("rules") or {}):
                    seen[p["id"]] = p
    return sorted(seen.values(), key=lambda p: km(lat, lng, p["lat"], p["lng"]))[:n]
for p in nearest(41.90293, 12.4544, "recording"):
    print(f"{km(41.90293,12.4544,p['lat'],p['lng']):5.2f} km  {p['name']}  recording={p['rules']['recording']}  status={p.get('status','in_force')}")
