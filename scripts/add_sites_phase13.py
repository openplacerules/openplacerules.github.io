"""Phase 13 (2026-11-30): merge official site lists (data/site_lists/<entry-id>.json) into the seed, give the
Royal Parks entry its named parks as outlined sites, and record source-defined reach overrides for venue
entries (location.reach_m + location.reach_source; default venue reach is 150 m, see lib/core.js).
Idempotent: re-running gives the same seed."""
import json, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = os.path.join(ROOT, "data", "seed.json")
SITE_KEYS = ("name", "address", "lat", "lng", "address_source", "coordinates_source", "area_ha", "geometry")

MLIT = ("MLIT, 小型無人機等飛行禁止法に基づき小型無人機等の飛行が禁止される空港の指定, section 2 (飛行が禁止される地域): "
        "the prohibited area is the airport's premises (敷地又は区域, Red Zone) plus the surrounding area (周辺地域, Yellow Zone), each shown on a map. "
        "reach_m is kept inside the premises: the shortest distance from this point to the airport's OpenStreetMap aerodrome outline, rounded down to 100 m.")
# id -> (reach_m, reach_source). Only entries whose own source defines an area larger than the 150 m default.
REACH = {
 "haneda-airport-airspace-drones": (600, MLIT),
 "narita-international-airport-airspace-drones": (400, MLIT),
 "new-chitose-airport-airspace-drones": (600, MLIT),
 "chubu-centrair-international-airport-airspace-drones": (700, MLIT),
 "fukuoka-airport-airspace-drones": (500, MLIT),
 "naha-airport-airspace-drones": (600, MLIT),
 "heathrow-airport-flight-restriction-zone": (800, "Heathrow, Drone operations: 'The FRZ (Flight Restriction Zone) shape at Heathrow Airport is made by using the aerodrome traffic zone and the Runway Protection Zone(s). It is a rectangular shape that is 5 kilometres long and 1 kilometre wide, starting from the end of each runway.' reach_m is kept inside the airfield itself (shortest distance from this point to the OpenStreetMap aerodrome outline, rounded down to 100 m), which the aerodrome traffic zone contains."),
}
# Kansai (117 m) and Osaka Itami (163 m) points are within 200 m of the aerodrome outline, so they keep the 150 m default.

RP_ID = "central-london-royal-parks-hyde-park-kensington-gardens-st-j"

def main():
    d = json.load(open(SEED)); E = {e["id"]: e for e in d["entries"]}
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "site_lists", "*.json"))):
        doc = json.load(open(f)); e = E[doc["entry_id"]]
        assert e.get("applies_at") == "own_sites", doc["entry_id"]
        e["sites"] = [{k: s[k] for k in SITE_KEYS if k in s} for s in doc["sites"]]
        e["site_list"] = {"source_url": doc["source_url"], "retrieved": doc["retrieved"], "file": "data/site_lists/" + os.path.basename(f)}
    for i, (r, src) in REACH.items():
        L = E[i]["location"]; L["reach_m"] = r; L["reach_source"] = src
    # Naha: the earlier geocode had matched a different airport named Naha (in Indonesia).
    L = E["naha-airport-airspace-drones"]["location"]
    if L["lat"] < 10:
        L.update({"lat": 26.1967, "lng": 127.64895, "geocode_query": "那覇空港 (Naha Airport, Okinawa)"})
        E["naha-airport-airspace-drones"]["lifecycle_note"] = "Correction 2026-11-30: the map point had been geocoded to a different airport named Naha (in Indonesia); it is now Naha Airport, Okinawa."
    e = E[RP_ID]
    e["name"] = "Central London Royal Parks (Hyde Park, Kensington Gardens, St James's Park, Victoria Tower Gardens, Green Park, Regent's Park, Primrose Hill and Brompton Cemetery)"
    e["summary"] = ("Under Park Regulation 6, flying a drone becomes prohibited once a constable asks you to stop or where a notice in the park says so. "
                    "Commercial or news-gathering drone use needs The Royal Parks' written permission, and the policy says all central London parks are in "
                    "restricted airspace needing extra approval: NATS for Hyde Park, Kensington Gardens, St James's Park, Victoria Tower Gardens, The Green Park, "
                    "The Regent's Park and Primrose Hill; London Heliport for Brompton Cemetery.")
    json.dump(d, open(SEED, "w"), indent=1, ensure_ascii=False)
    print("site lists merged; reach overrides:", len(REACH))

if __name__ == "__main__":
    main()
