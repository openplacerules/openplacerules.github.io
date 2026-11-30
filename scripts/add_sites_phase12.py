"""Phase 12: mark multi-site entries (chains, operators, systems) as applying only at their own sites,
and add the site locations an official source gives. Site coordinates are OpenStreetMap Nominatim
geocodes of the name/address printed on the cited official page; nothing is applied by radius from a
representative point. Run once; idempotent."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import time, urllib.parse, urllib.request
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "geocode_cache.json")
UA = {"User-Agent": "OpenPlaceRules-seed/0.3 (+https://openplacerules.org; low volume)"}

class A:  # same cache and settings as append_phase11.py
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    @classmethod
    def geocode(cls, q):
        if q in cls.cache:
            return cls.cache[q]
        url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1})
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)); time.sleep(1.1)
        cls.cache[q] = {"lat": round(float(r[0]["lat"]), 5), "lng": round(float(r[0]["lon"]), 5), "osm_name": r[0]["display_name"]} if r else None
        json.dump(cls.cache, open(CACHE, "w"), indent=1)
        return cls.cache[q]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEED = os.path.join(ROOT, "data", "seed.json")
NOTE = "OpenStreetMap Nominatim geocode of the site name/address printed on the official page"

SITES = {
 "jeremy-king-restaurants-london": ("https://www.theparkrestaurant.com/visit-us/", [
   ("The Park", "Queensway, London W2 3RX", "Queensway, London W2 3RX")]),
 "tate-galleries": (None, [
   ("Tate Modern", "Bankside, London SE1 9TG", "Tate Modern, Bankside, London", "https://www.tate.org.uk/visit/tate-modern"),
   ("Tate Britain", "Millbank, London SW1P 4RG", "Tate Britain, Millbank, London", "https://www.tate.org.uk/visit/tate-britain"),
   ("Tate Liverpool + RIBA North (temporary home while the Royal Albert Dock gallery is redeveloped)", "Mann Island, Liverpool L3 1BP", "RIBA North, Mann Island, Liverpool", "https://www.tate.org.uk/visit/tate-liverpool"),
   ("Tate St Ives", "Porthmeor Beach, St Ives, Cornwall TR26 1TG", "Tate St Ives, Porthmeor, St Ives", "https://www.tate.org.uk/visit/tate-st-ives")]),
 "paris-opera-palais-garnier-and-opera-bastille": ("https://www.operadeparis.fr/en/visits/palais-garnier", [
   ("Palais Garnier", "Place de l'Opéra, 75009 Paris", "Palais Garnier, Paris"),
   ("Opéra Bastille", "Place de la Bastille, 75012 Paris", "Opéra Bastille, Paris")]),
 "j-paul-getty-museum-getty-center-and-getty-villa": ("https://www.getty.edu/visit/", [
   ("Getty Center", "1200 Getty Center Drive, Los Angeles, CA 90049", "Getty Center, Los Angeles"),
   ("Getty Villa", "17985 Pacific Coast Highway, Pacific Palisades, CA 90272", "Getty Villa, Pacific Palisades")]),
 "u-s-district-court-for-the-northern-district-of-illinois": ("https://www.ilnd.uscourts.gov/_assets/_documents/Joint%20Courthouse%20Security%20Order.pdf", [
   ("Everett McKinley Dirksen U.S. Courthouse", "219 S. Dearborn Street, Chicago, IL", "Dirksen Federal Building, Chicago"),
   ("Stanley J. Roszkowski U.S. Courthouse", "327 S. Church Street, Rockford, IL", "327 South Church Street, Rockford, Illinois"),
   ("Probation Office, John C. Kluczynski Federal Building (34th floor)", "John C. Kluczynski Federal Building, Chicago, IL", "Kluczynski Federal Building, Chicago"),
   ("Probation Office, Lisle", "801 Warrenville Road, Suite 753, Lisle, IL", "801 Warrenville Road, Lisle, Illinois")]),
 "tokyo-disneyland-and-tokyo-disneysea": ("https://www.tokyodisneyresort.jp/en/theme_park_terms_of_use.html", [
   ("Tokyo Disneyland", "Tokyo Disneyland, Maihama, Urayasu, Chiba", "Tokyo Disneyland, Urayasu"),
   ("Tokyo DisneySea", "Tokyo DisneySea, Maihama, Urayasu, Chiba", "Tokyo DisneySea, Urayasu")]),
}

def site_kinds(e):
    """Entries that cover many sites but carry one representative point: chains, operators, court
    systems, school systems, exam rooms. Mapped boundaries and single venues are not affected."""
    if e.get("geometry") or e["kind"] == "jurisdiction":
        return False  # mapped areas and area-wide laws (e.g. EU drone rules) are not site-scoped
    if e["scope"] in ("multi_site", "organization"):
        return True
    return e["scope"] == "jurisdiction" and e["location"].get("precision") == "representative_point" and e["kind"] != "jurisdiction"

def main():
    d = json.load(open(SEED)); n = 0; fail = []
    for e in d["entries"]:
        if not site_kinds(e):
            e.pop("applies_at", None); e.pop("sites", None)
            continue
        e["applies_at"] = "own_sites"; n += 1
        if e["id"] in SITES:
            src, rows = SITES[e["id"]]; out = []
            for row in rows:
                name, addr, q = row[:3]; url = row[3] if len(row) > 3 else src
                g = A.geocode(q)
                if not g:
                    fail.append((e["id"], q)); continue
                out.append({"name": name, "address": addr, "lat": g["lat"], "lng": g["lng"], "address_source": url, "coordinates_source": NOTE})
            e["sites"] = out
        else:
            e.setdefault("sites", [])
    json.dump(d, open(SEED, "w"), indent=1, ensure_ascii=False)
    print("own_sites entries:", n, "failed geocodes:", fail)

if __name__ == "__main__":
    main()
