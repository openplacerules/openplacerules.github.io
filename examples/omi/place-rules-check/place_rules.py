"""place_rules.py: single-file, standard-library-only lookup for the OpenPlaceRules static JSON API (v1).

Copy this file into your project (Python 3.8+). No key, no sign-up, no dependencies. This file is the source; keep examples/omi/place-rules-check/place_rules.py and examples/brilliant-labs/place_rules.py identical to it.

    from place_rules import check_place_rules
    r = check_place_rules(41.90293, 12.4544, "recording")
    r["answer"]      # "prohibited" | "restricted" | "allowed" | "unknown"
    r["source"]      # URL of the official source of the deciding entry (None when unknown)
    r["disclaimer"]  # always show or keep this: "informational, not legal advice"

It reads the public 1x1 degree near tiles (/api/v1/near/{floor(lat)}/{floor(lng)}.json, empty tiles are 404), then
the full record of each candidate (/api/v1/places/{id}.json), and applies the same point rules as the registry's
own lookup (lib/core.js, the code behind the MCP tool check_place_rules):
  - a mapped circle or polygon counts when the point is inside it;
  - a venue point with no mapped area counts within 150 m (or its own sourced location.reach_m);
  - chains and operators ("applies_at": "own_sites") count only at their listed sites;
  - only in-force (or temporary) entries decide. "proposed", expired and not-yet-in-force entries never do: they are
    returned in "ignored" so you can show them as context;
  - "unknown" means no in-force entry covers the point. It is not "not listed, so allowed". Never treat it as allowed.

Every "unknown" says why, in r["reason"] (machine-readable; None when the answer is allowed/restricted/prohibited):
  "tile_not_listed"  the index (near/index.json) loaded and does not list the point's 1x1 degree tile: the registry has
                     nothing there. r["index"] has the index version and generated_at. Not retryable.
  "lookup_error"     a file needed for the answer could not be read after retries (network, 5xx, bad JSON, or a tile
                     the index lists answering 404). r["retryable"] is True, r["error"] says what failed.
  "no_matching_rule" the tile loaded and no in-force rule covers the point (proposed or ended entries are in "ignored").
The client reads near/index.json first and requests only tiles it lists. If the index cannot be read it requests no
tile at all and returns unknown with "lookup_error". Network errors no longer raise: they come back as that result.

Advisory only. Information only, not legal advice or permission. Law and signs on site come first.
Code: MIT (The OpenPlaceRules contributors). Data: ODbL-1.0, credit "OpenPlaceRules" and keep source links.
"""
import datetime
import http.client
import time
import json
import math
import re
import urllib.error
import urllib.parse
import urllib.request

ACTIVITIES = ("camera_glasses", "recording", "ai_capture", "robots", "drones", "ai_agents")
BASE_URL = "https://openplacerules.org/api/v1"
TERMS_URL = "https://openplacerules.org/terms.html"
DISCLAIMER = ("Informational, not legal advice or permission. Reported entries come from public sources and are "
              "unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: " + TERMS_URL)
_RANK = {"allowed": 1, "restricted": 2, "prohibited": 3}
_SITE_REACH_M = 150
_DEFAULT_REACH_M = {"venue": 150, "zones": 150, "jurisdiction": 0}
_cache = {}


# Transient 5xx and network errors: 3 tries, waiting 0.5s then 1.5s.
_RETRY_DELAYS = (0.5, 1.5)
_TRANSIENT_HTTP = {500, 502, 503, 504}


def _get(url, timeout=20):
    """GET JSON. Returns None for 404 (empty tiles are not published).

    Transient 5xx (500, 502, 503, 504), network errors and unparseable bodies are retried up to 3 times,
    waiting 0.5s then 1.5s. Other HTTP errors are raised immediately.
    """
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "OpenPlaceRules-python-example"})
    delays = (0,) + _RETRY_DELAYS
    last = None
    for i, wait in enumerate(delays):
        if wait:
            time.sleep(wait)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            last = e
            if e.code not in _TRANSIENT_HTTP or i == len(delays) - 1:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError, ValueError, http.client.HTTPException) as e:
            last = e
            if i == len(delays) - 1:
                raise
    raise last


class _LookupFailed(Exception):
    """A file the answer depends on could not be read (after retries). Never turned into "allowed"."""


def _load(key, url, what):
    """Cached GET of a file that must exist. 404, network, 5xx and parse failures raise _LookupFailed and are not cached."""
    if key in _cache:
        return _cache[key]
    try:
        body = _get(url)
    except (urllib.error.URLError, OSError, ValueError, http.client.HTTPException) as e:
        raise _LookupFailed(f"{what}: {e}")
    if body is None:
        raise _LookupFailed(f"{what}: HTTP 404")
    _cache[key] = body
    return body


def _read_index(base):
    """near/index.json: {"version", "generated_at", "tiles": ["lat/lng", ...]}. Raises _LookupFailed if unusable."""
    key = f"{base}/near/index"
    idx = _load(key, f"{base}/near/index.json", "near/index.json")
    if not isinstance(idx, dict) or not isinstance(idx.get("tiles"), list):
        _cache.pop(key, None)
        raise _LookupFailed("near/index.json: no tiles list")
    return idx


def _haversine(lat1, lng1, lat2, lng2):
    r = math.pi / 180
    a = math.sin((lat2 - lat1) * r / 2) ** 2 + math.cos(lat1 * r) * math.cos(lat2 * r) * math.sin((lng2 - lng1) * r / 2) ** 2
    return 2 * 6371000 * math.asin(min(1.0, math.sqrt(a)))


def _in_ring(lng, lat, ring):  # ray casting on a GeoJSON ring of [lng, lat]
    inside = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > lat) != (yj > lat) and lng < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def _in_polygon(lng, lat, rings):  # first ring = outer, the rest = holes
    return _in_ring(lng, lat, rings[0]) and not any(_in_ring(lng, lat, h) for h in rings[1:])


def _geometry_hit(g, lat, lng):
    """(hit, distance_m, method) for a circle / polygon / multipolygon, else None. Circle centres are [lat, lng]."""
    if not g:
        return None
    t = g.get("type")
    if t == "circle":
        d = _haversine(lat, lng, g["center"][0], g["center"][1])
        return (d <= g["radius_m"], round(d), "circle")
    if t == "Polygon":
        return (_in_polygon(lng, lat, g["coordinates"]), 0, "polygon")
    if t == "MultiPolygon":
        return (any(_in_polygon(lng, lat, p) for p in g["coordinates"]), 0, "polygon")
    return None


def _applies_at(e):
    if e.get("applies_at") in ("own_sites", "area"):
        return e["applies_at"]
    loc = e.get("location") or {}
    if e.get("geometry") or e.get("kind") == "jurisdiction":
        return "area"
    if e.get("scope") in ("multi_site", "organization"):
        return "own_sites"
    if e.get("scope") == "jurisdiction" and loc.get("precision") == "representative_point":
        return "own_sites"
    return "area"


def _reach_of(e):
    loc = e.get("location") or {}
    if e.get("scope") in ("venue", "zones"):
        r = loc.get("reach_m")
        return r if isinstance(r, (int, float)) and r > 0 and loc.get("reach_source") else _DEFAULT_REACH_M[e["scope"]]
    return loc.get("radius_m") or _DEFAULT_REACH_M.get(e.get("scope"), 0)


def _site_hit(s, lat, lng):
    d = _haversine(lat, lng, s["lat"], s["lng"])
    g = s.get("geometry")
    if g and g.get("type") in ("Polygon", "MultiPolygon"):
        h = _geometry_hit(g, lat, lng)
        return d if h and h[0] else None
    return d if d <= (s.get("radius_m") or _SITE_REACH_M) else None


def _lifecycle(e, today):
    if e.get("stale"):
        return "stale"
    if e.get("status") == "proposed":
        return "proposed"
    if e.get("expires") and e["expires"] < today:
        return "expired"
    if e.get("effective_from") and e["effective_from"] > today:
        return "not_yet_in_force"
    if e.get("status") == "starts_soon" and (not e.get("effective_from") or e["effective_from"] > today):
        return "not_yet_in_force"
    if e.get("temporary"):
        return "temporary"
    return "in_force"


def _is_owner(e):
    return bool(re.match(r"^verified", e.get("verification") or ""))


def _tile_keys(lat, lng):
    y, x = math.floor(lat), math.floor(lng)
    return [(y + dy, (x + dx + 180) % 360 - 180) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if -90 <= y + dy <= 89]


def _own_tile(lat, lng):
    return f"{min(89, math.floor(lat))}/{(math.floor(lng) + 180) % 360 - 180}"


def check_place_rules(lat, lng, activity="recording", base_url=BASE_URL, date=None):
    """'Can I <activity> here?' for a point, with the official source link. Raises ValueError on bad input."""
    lat, lng = float(lat), float(lng)
    if not (math.isfinite(lat) and math.isfinite(lng)) or abs(lat) > 90 or abs(lng) > 180:
        raise ValueError("lat and lng must be numbers (lat -90..90, lng -180..180)")
    if activity not in ACTIVITIES:
        raise ValueError("activity must be one of " + ", ".join(ACTIVITIES))
    base = base_url.rstrip("/")
    today = date or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    query = {"lat": lat, "lng": lng, "activity": activity, "date": today}
    own = _own_tile(lat, lng)
    index = None
    try:
        # 0. The index first: only tiles it lists are ever requested. If it cannot be read, nothing else is requested.
        idx = _read_index(base)
        index = {"version": idx.get("version"), "generated_at": idx.get("generated_at")}
        listed = set(idx["tiles"])

        # 1. Candidate ids from the listed tiles around the point and its 8 neighbours. Chains and operators are
        #    candidates only where the tile says a listed site matched (match == "site"), never from a representative point.
        ids = []
        for ty, tx in _tile_keys(lat, lng):
            if f"{ty}/{tx}" not in listed:
                continue
            tile = _load(f"{base}/near/{ty}/{tx}", f"{base}/near/{ty}/{tx}.json", f"near/{ty}/{tx}.json (listed in the index)")
            for p in (tile if isinstance(tile, dict) else {}).get("places", []):
                if activity not in (p.get("rules") or {}):
                    continue
                if p.get("applies_at") == "own_sites" and p.get("match") != "site":
                    continue
                if p["id"] not in ids:
                    ids.append(p["id"])

        # 2. Full record of each candidate (geometry, listed sites, reach, source) and the point test.
        found = []
        for pid in ids:
            file = _load(f"{base}/places/{pid}", f"{base}/places/{urllib.parse.quote(pid)}.json", f"places/{pid}.json")
            e = (file or {}).get("place")
            if not e or activity not in (e.get("rules") or {}):
                continue
            hit = _geometry_hit(e.get("geometry"), lat, lng)
            site = None
            if hit is None and _applies_at(e) == "own_sites":
                best = None
                for s in e.get("sites") or []:
                    if not isinstance(s, dict) or not isinstance(s.get("lat"), (int, float)) or not isinstance(s.get("lng"), (int, float)):
                        continue
                    d = _site_hit(s, lat, lng)
                    if d is not None and (best is None or d < best[0]):
                        best = (d, s)
                if best is None:
                    continue  # a chain or operator without a listed site here never applies
                hit, site = (True, round(best[0]), "site"), best[1]
            if hit is None:
                loc = e.get("location") or {}
                if loc.get("lat") is None:
                    continue
                if (e.get("scope") == "jurisdiction" or e.get("kind") == "jurisdiction") and not _reach_of(e) > 0:
                    continue
                d = _haversine(lat, lng, loc["lat"], loc["lng"])
                hit = (d <= _reach_of(e), round(d), "near_point")
            if not hit[0]:
                continue
            found.append((e, {
                "id": e["id"], "name": e.get("name"), "value": e["rules"][activity], "state": _lifecycle(e, today),
                "match": hit[2], "distance_m": hit[1], "source": (e.get("source") or {}).get("url"), "summary": e.get("summary"),
                "page": e.get("page"), "owner_verified": _is_owner(e), "site": site.get("name") if site else None}))
    except _LookupFailed as err:
        return _unknown_result(query, own, index, "lookup_error", str(err))

    # 3. Decide: owner-verified entries override reported ones; only in-force or temporary entries decide.
    strength = lambda x: (-_RANK[x[1]["value"]], x[1]["distance_m"])
    live = [x for x in found if x[1]["state"] in ("in_force", "temporary")]
    owner = [x for x in live if x[1]["owner_verified"]]
    deciding = sorted(owner or live, key=strength)
    top = deciding[0] if deciding else None
    confidence = "none"
    if top:
        e, m = top
        scope = e.get("scope")
        if m["owner_verified"]:
            confidence = "high (verified by owner)"
        elif m["match"] == "near_point" and scope not in ("venue", "zones"):
            confidence = "low (location approximate)"
        elif m["match"] == "near_point":
            confidence = "medium-low (near a reported venue point)"
        elif m["match"] == "site" and any(s.get("name") == m["site"] and s.get("geometry") for s in e.get("sites") or []):
            confidence = "medium (inside the mapped outline of a listed site; reported, unverified by owner)"
        elif m["match"] == "site":
            confidence = "medium-low (near a listed site of a chain or operator)"
        else:
            confidence = "medium (inside a mapped boundary; reported, unverified by owner)"
    reason = None
    if not top:
        reason = "no_matching_rule" if own in listed else "tile_not_listed"
    return {
        "query": query,
        "answer": top[1]["value"] if top else "unknown",
        "reason": reason,
        "retryable": False,
        "decided_by": ("owner_verified" if owner else "reported") if top else None,
        "deciding_entry": top[1] if top else None,
        "source": top[1]["source"] if top else None,
        "explanation": f"{top[1]['name']}: {top[1]['summary'] or top[1]['value']}" if top else _UNKNOWN_TEXT[reason],
        "confidence": confidence,
        "matches": [x[1] for x in sorted(live, key=strength)],
        "ignored": [x[1] for x in sorted((x for x in found if x not in live), key=strength)],
        "tile": own,
        "index": index,
        "error": None,
        "disclaimer": DISCLAIMER,
        "terms": TERMS_URL,
    }


_UNKNOWN_TEXT = {
    "no_matching_rule": "No sourced rule found in this registry for this point. This is not permission: rules may still apply, including local law and on-site signs. Unknown does not mean allowed.",
    "tile_not_listed": "The registry lists nothing in this 1 degree tile (the index does not list it). Unknown does not mean allowed; local law and on-site signs still apply.",
    "lookup_error": "The registry could not be read, so nothing is known about this point. Retry later. Unknown does not mean allowed; local law and on-site signs still apply.",
}


def _unknown_result(query, own, index, reason, error=None):
    return {
        "query": query, "answer": "unknown", "reason": reason, "retryable": reason == "lookup_error",
        "decided_by": None, "deciding_entry": None, "source": None, "explanation": _UNKNOWN_TEXT[reason],
        "confidence": "none", "matches": [], "ignored": [], "tile": own, "index": index, "error": error,
        "disclaimer": DISCLAIMER, "terms": TERMS_URL,
    }


def describe(r):
    """One line for a heads-up, speech or a small display. Always carries the source (when known) and the disclaimer."""
    what = r["query"]["activity"].replace("_", " ")
    if r["answer"] == "unknown":
        if r.get("reason") == "lookup_error":
            return f"Could not check {what} rules here (lookup failed, retry later; unknown, not the same as allowed). Informational, not legal advice."
        return f"No published {what} rule found here (unknown, not the same as allowed). Informational, not legal advice."
    return f"{r['deciding_entry']['name']}, {what}: {r['answer']}. Source: {r['source']}. Informational, not legal advice."
