#!/usr/bin/env python3
"""Check a written drone route against an OpenPlaceRules no-drones entry.

Standard library only.

    python3 check_route.py <rule.json> <route.json> [<route.json> ...]

Prints PASS, FAIL or UNKNOWN for each route, and which leg(s) cross the
no-drones area. Exit code: 0 if every route is PASS, 1 if any is FAIL,
2 if none fail but at least one is UNKNOWN.

Unknown never means allowed: a missing rule, a rule that does not say
"prohibited", or geometry this script cannot read gives UNKNOWN, not PASS.

Geometry: the OpenPlaceRules circle stores center as [lat, lng]; GeoJSON
routes store coordinates as [lng, lat]. Distances use a local flat-earth
projection around the zone centre (fine for zones of a few tens of km).
Information only, not legal advice.
"""
import json
import math
import sys

EARTH_R = 6371008.8  # mean Earth radius, metres


def to_xy(lng, lat, lng0, lat0):
    x = math.radians(lng - lng0) * math.cos(math.radians(lat0)) * EARTH_R
    y = math.radians(lat - lat0) * EARTH_R
    return x, y


def seg_point_distance(a, b, p=(0.0, 0.0)):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    if L2 == 0:
        t = 0.0
    else:
        t = ((p[0] - ax) * dx + (p[1] - ay) * dy) / L2
        t = max(0.0, min(1.0, t))
    cx, cy = ax + t * dx, ay + t * dy
    return math.hypot(cx - p[0], cy - p[1])


def point_in_polygon(pt, ring):
    x, y = pt
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if (y1 > y) != (y2 > y):
            xin = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < xin:
                inside = not inside
    return inside


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_seg(a, b, c):
    return (min(a[0], b[0]) <= c[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= c[1] <= max(a[1], b[1]))


def segments_intersect(p1, p2, p3, p4):
    d1, d2 = orient(p3, p4, p1), orient(p3, p4, p2)
    d3, d4 = orient(p1, p2, p3), orient(p1, p2, p4)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)):
        return True
    for d, a, b, c in ((d1, p3, p4, p1), (d2, p3, p4, p2),
                       (d3, p1, p2, p3), (d4, p1, p2, p4)):
        if d == 0 and on_seg(a, b, c):
            return True
    return False


def load_zone(rule):
    """Return (kind, tester) where tester(a, b) -> True if leg a-b hits the zone."""
    g = rule.get("geometry")
    if not isinstance(g, dict):
        return None
    if g.get("type") == "circle":
        lat0, lng0 = g["center"]  # OPR circle center is [lat, lng]
        radius = float(g["radius_m"])

        def hit_circle(a, b):
            return seg_point_distance(to_xy(*a, lng0, lat0),
                                      to_xy(*b, lng0, lat0)) <= radius
        return ("circle", (lat0, lng0), radius, hit_circle)
    if g.get("type") in ("Polygon", "MultiPolygon"):
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        ref = polys[0][0][0]
        lng0, lat0 = ref[0], ref[1]
        rings = []
        for poly in polys:
            rings.append(([to_xy(c[0], c[1], lng0, lat0) for c in poly[0]],
                          [[to_xy(c[0], c[1], lng0, lat0) for c in h] for h in poly[1:]]))

        def inside(pt):
            for outer, holes in rings:
                if point_in_polygon(pt, outer) and not any(point_in_polygon(pt, h) for h in holes):
                    return True
            return False

        def hit_poly(a, b):
            pa, pb = to_xy(*a, lng0, lat0), to_xy(*b, lng0, lat0)
            if inside(pa) or inside(pb):
                return True
            for outer, holes in rings:
                for ring in [outer] + holes:
                    for i in range(len(ring)):
                        if segments_intersect(pa, pb, ring[i], ring[(i + 1) % len(ring)]):
                            return True
            return False
        return ("polygon", (lat0, lng0), None, hit_poly)
    return None


def route_coords(route):
    geom = route.get("geometry", route)
    if geom.get("type") == "Feature":
        geom = geom["geometry"]
    if geom.get("type") != "LineString":
        raise ValueError("route geometry must be a GeoJSON LineString")
    return [(c[0], c[1]) for c in geom["coordinates"]]


def check(rule, route):
    rid = (route.get("properties") or {}).get("route_id", "(no route_id)")
    lines = []
    drones = (rule.get("rules") or {}).get("drones")
    zone = load_zone(rule)
    if drones != "prohibited" or zone is None:
        lines.append(f"UNKNOWN  route {rid}: rule {rule.get('id')} does not give a readable "
                     f"no-drones area (drones={drones!r}). Unknown never means allowed.")
        return "UNKNOWN", lines
    coords = route_coords(route)
    if len(coords) < 2:
        lines.append(f"UNKNOWN  route {rid}: fewer than two waypoints.")
        return "UNKNOWN", lines
    hit = zone[3]
    bad = []
    for i in range(len(coords) - 1):
        if hit(coords[i], coords[i + 1]):
            bad.append(i + 1)  # legs numbered from 1
    legs = len(coords) - 1
    if bad:
        which = ", ".join(f"leg {n} (waypoint {n} -> {n + 1})" for n in bad)
        lines.append(f"FAIL  route {rid}: {len(bad)} of {legs} legs cross "
                     f"{rule.get('name')} [{rule.get('id')}]: {which}")
        verdict = "FAIL"
    else:
        lines.append(f"PASS  route {rid}: 0 of {legs} legs cross "
                     f"{rule.get('name')} [{rule.get('id')}]")
        verdict = "PASS"
    src = (rule.get("source") or {}).get("url")
    if src:
        lines.append(f"      source: {src}")
    return verdict, lines


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        rule = json.load(f)
    verdicts = []
    for path in argv[2:]:
        with open(path, encoding="utf-8") as f:
            route = json.load(f)
        verdict, lines = check(rule, route)
        verdicts.append(verdict)
        print("\n".join(lines))
    if "FAIL" in verdicts:
        return 1
    if "UNKNOWN" in verdicts:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
