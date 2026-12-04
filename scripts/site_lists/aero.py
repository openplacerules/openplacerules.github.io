import json, time, urllib.request, urllib.parse, os, math, sys
sys.path.insert(0,'/workspace/openplacerules.github.io')
UA = "OpenPlaceRules-seed/0.3 (+https://openplacerules.org; low volume)"
E = json.load(open('/workspace/openplacerules.github.io/data/seed.json'))['entries']
Q = {'haneda':'東京国際空港','narita':'Narita International Airport','kansai':'関西国際空港','new-chitose':'New Chitose Airport','chubu':'Chubu Centrair International Airport','osaka-international':'大阪国際空港','fukuoka':'Fukuoka Airport','naha':'那覇空港','heathrow':'Heathrow Airport'}
def segdist(p, a, b):  # metres, local equirectangular
    k = math.cos(math.radians(p[1])) * 111320; m = 110540
    ax, ay, bx, by = (a[0]-p[0])*k, (a[1]-p[1])*m, (b[0]-p[0])*k, (b[1]-p[1])*m
    dx, dy = bx-ax, by-ay; t = max(0, min(1, -(ax*dx+ay*dy)/((dx*dx+dy*dy) or 1)))
    return math.hypot(ax+t*dx, ay+t*dy)
def inring(x, y, r):
    c = False
    for i in range(len(r)):
        (xi, yi), (xj, yj) = r[i], r[i-1]
        if (yi > y) != (yj > y) and x < (xj-xi)*(y-yi)/(yj-yi)+xi: c = not c
    return c
for key, q in Q.items():
    e = next(x for x in E if x['id'].startswith(key) and 'airport' in x['id'] and not x.get('geometry'))
    f = f"/workspace/gb21/nom/aero_{key}.json"
    if not os.path.exists(f):
        url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "jsonv2", "polygon_geojson": 1, "limit": 3})
        open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read()); time.sleep(1.5)
    r = [x for x in json.load(open(f)) if x['category'] == 'aeroway']
    if not r: print(key, 'no aerodrome'); continue
    g = r[0]['geojson']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'] if g['type'] == 'MultiPolygon' else []
    L = e['location']; p = (L['lng'], L['lat'])
    if key in ('naha','kansai','osaka-international') or '--nom' in sys.argv: p = (float(r[0]['lon']), float(r[0]['lat']))
    inside = any(inring(p[0], p[1], pl[0]) for pl in polys)
    d = min(segdist(p, ring[i-1], ring[i]) for pl in polys for ring in pl for i in range(1, len(ring))) if polys else None
    print(key, e['id'], p, g['type'], 'inside' if inside else 'OUTSIDE', 'min edge dist m', round(d) if d else d, r[0]['osm_type'], r[0]['osm_id'])
