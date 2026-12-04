import json, math
RP = "https://www.royalparks.org.uk/sites/default/files/2024-12/Drone%20Policy%202024.pdf"
P = [("Hyde Park", "Hyde_Park"), ("Kensington Gardens", "Kensington_Gardens"), ("St James's Park", "St_Jamess_Park"),
     ("Victoria Tower Gardens", "Victoria_Tower_Gardens"), ("The Green Park", "The_Green_Park"), ("The Regent's Park", "The_Regents_Park"),
     ("Primrose Hill", "Primrose_Hill"), ("Brompton Cemetery", "Brompton_Cemetery")]
NOTE = {"Brompton Cemetery": "Named in the policy with LONDON HELIPORT APPROVAL REQUIRED (not NATS)."}
def rnd(c): return [rnd(x) for x in c] if isinstance(c[0], list) else [round(c[0], 5), round(c[1], 5)]
def area_m2(ring, lat0):
    k = math.cos(math.radians(lat0)) * 111320; m = 110540; a = 0
    for i in range(len(ring)): x1, y1 = ring[i-1]; x2, y2 = ring[i]; a += (x1*k)*(y2*m) - (x2*k)*(y1*m)
    return abs(a) / 2
sites = []
for name, f in P:
    r = [x for x in json.load(open(f"/workspace/gb21/nom/{f}.json")) if x["category"] in ("leisure", "landuse")][0]
    g = r["geojson"]; g = {"type": g["type"], "coordinates": rnd(g["coordinates"])}
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    lat = round(float(r["lat"]), 5); lng = round(float(r["lon"]), 5)
    a = sum(area_m2(p[0], lat) for p in polys)
    sites.append({"name": name, "address": "London" + (" (" + NOTE[name] + ")" if name in NOTE else ""), "lat": lat, "lng": lng,
                  "address_source": RP, "coordinates_source": f"OpenStreetMap outline ({r['osm_type']} {r['osm_id']}, {r['category']}={r['type']}) via Nominatim, simplified; © OpenStreetMap contributors (ODbL)",
                  "osm": f"https://www.openstreetmap.org/{r['osm_type']}/{r['osm_id']}", "area_ha": round(a / 10000, 1), "geometry": g})
    print(name, r["osm_type"], r["osm_id"], g["type"], round(a/10000, 1), "ha", sum(len(ring) for p in polys for ring in p), "pts")
doc = {
 "entry_id": "central-london-royal-parks-hyde-park-kensington-gardens-st-j",
 "source_url": RP, "retrieved": "2026-11-30",
 "list_basis": "The Royal Parks Drone Policy (2024), section on restricted airspace, names: Hyde Park, Kensington Gardens, St James's Park, Victoria Tower Gardens, The Green Park, The Regent's [Park] and Primrose Hill (NATS approval required) and Brompton Cemetery (London Heliport approval required).",
 "not_added": [
   {"name": "Greenwich Park", "reason": "Not named in the cited policy document."},
   {"name": "Bushy Park", "reason": "Not named in the cited policy document."},
   {"name": "Richmond Park", "reason": "Named only for its Flying Field, where recreational flying is allowed under Park Regulations; that field is the separate entry richmond-park-flying-field. The rest of the park is not named in the restricted-airspace list, so it is not added here."}],
 "method": "Each named park is matched as a site by its OpenStreetMap outline (polygon containment), fetched once from Nominatim (polygon_geojson, polygon_threshold 0.00005, one request at a time, at most 1 per second, user agent naming openplacerules.org, cached) and rounded to 5 decimals. The park's point is the Nominatim centre.",
 "licence": "Outlines © OpenStreetMap contributors, ODbL 1.0.",
 "sites": sites}
json.dump(doc, open("/workspace/openplacerules.github.io/data/site_lists/" + doc["entry_id"] + ".json", "w"), indent=1, ensure_ascii=False)
