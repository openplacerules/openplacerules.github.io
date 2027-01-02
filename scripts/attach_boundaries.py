#!/usr/bin/env python3
"""Attach cached OpenStreetMap boundaries to existing registry entries, offline.
Existing geometry is preserved. Run python3 scripts/attach_boundaries.py after adding entries.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOUNDARIES = {
    "punjab-province-pakistan": "state=Punjab|country=Pakistan",
    "singapore-lta-autonomous-mobile-robots-public-paths": "Singapore",
    "tokyo-metropolitan-police-remote-operated-small-vehicle-delivery-robot-notification": "Tokyo Metropolis, Japan",
    "transport-for-london-tfl-e-scooters-powered-transporters-pavements-sidewalks": "Greater London, United Kingdom",
    "lambeth-london-rental-e-scooters-pavement-riding-offence-sidewalks": "London Borough of Lambeth, London, United Kingdom",
    "richmond-upon-thames-london-rental-e-scooters-not-on-pavements-sidewalks": "London Borough of Richmond upon Thames, London, United Kingdom",
    "city-of-london-rental-e-scooters-illegal-on-pavement-sidewalks": "City of London, London, United Kingdom",
    "new-york-city-sidewalks-bicycle-and-e-bike-riding-not-permitted-nyc-dot": "New York City, New York, USA",
    "new-york-city-sidewalks-e-scooter-riders-may-not-ride-on-sidewalk": "New York City, New York, USA",
    "new-york-city-autonomous-vehicle-testing-permit-program-nyc-dot": "New York City, New York, USA",
    "berkeley-ca-shared-e-scooters-sidewalk-riding-prohibited": "Berkeley, Alameda County, California",
    "san-francisco-sfmta-electric-scooters-sidewalk-riding-illegal": "San Francisco, California, USA",
    "san-rafael-ca-filming-event-permits-business-license": "San Rafael, California",
    "alameda-ca-commercial-filming-still-photography-public-right-of-way": "Alameda, California, United States",
    "san-francisco-international-airport-sfo-filming-policy": "San Francisco International Airport",
    "it-gran-paradiso": "Parco Nazionale Gran Paradiso, Italy",
    "it-monviso": "Parco naturale del Monviso, Italy",
    "it-adamello-brenta": "Parco Naturale Adamello Brenta, Italy",
    "it-dolomiti-ampezzo": "Parco Naturale delle Dolomiti d’Ampezzo, Italy",
    "it-maremma": "Parco Regionale della Maremma, Italy",
    "it-bracciano-martignano": "Parco Naturale Regionale di Bracciano-Martignano, Italy",
    "it-banditaccia-cerveteri": "Necropoli della Banditaccia di Cerveteri, Italy",
    "it-ercolano": "Parco Archeologico di Ercolano, Italy",
    "it-isola-pantelleria": "Parco Nazionale Isola di Pantelleria, Italy",
}

def attach(entries, boundaries=None):
    if boundaries is None:
        with open(os.path.join(ROOT, "data", "boundary_cache.json")) as f:
            boundaries = json.load(f)
    for e in entries:
        if e["id"] in BOUNDARIES and not e.get("geometry"):
            b = boundaries[BOUNDARIES[e["id"]]]
            if not b:
                raise ValueError("Missing boundary for " + e["id"])
            e["geometry"] = {"type": b["type"], "coordinates": b["coordinates"],
                             "source": "OpenStreetMap " + b["osm"] + " (simplified)"}
    return entries

def write_preserved(raw, doc):
    """Replace only changed null geometries, preserving the rest of the file."""
    original = json.loads(raw)
    changed = {e["id"]: e["geometry"] for old, e in zip(original["entries"], doc["entries"])
               if old.get("geometry") != e.get("geometry")}
    if not changed:
        return raw
    decoder = json.JSONDecoder()
    m = re.search(r'^ "entries"\s*:\s*\[', raw, re.M)
    if not m:
        raise ValueError("Cannot locate entries array")
    pos = m.end()
    replacements = []
    while True:
        while pos < len(raw) and (raw[pos].isspace() or raw[pos] == ","):
            pos += 1
        if raw[pos] == "]":
            break
        obj, end = decoder.raw_decode(raw, pos)
        if obj.get("id") in changed:
            block = raw[pos:end]
            g = re.search(r'^   "geometry": null,', block, re.M)
            if not g:
                raise ValueError("Cannot locate geometry for " + obj["id"])
            encoded = json.dumps(changed[obj["id"]], indent=1, ensure_ascii=False)
            encoded = encoded.replace("\n", "\n   ")
            replacements.append((pos + g.start(), pos + g.end(), '   "geometry": ' + encoded + ","))
        pos = end
    for start, end, value in reversed(replacements):
        raw = raw[:start] + value + raw[end:]
    if json.loads(raw) != doc:
        raise ValueError("Unexpected change while writing seed")
    return raw

if __name__ == "__main__":
    path = os.path.join(ROOT, "data", "seed.json")
    with open(path) as f:
        raw = f.read()
    doc = json.loads(raw)
    attach(doc["entries"])
    output = write_preserved(raw, doc)
    with open(path, "w") as f:
        f.write(output)
    print("Attached cached boundaries.")
