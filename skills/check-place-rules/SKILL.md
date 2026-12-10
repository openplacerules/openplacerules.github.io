---
name: check-place-rules
description: Check what public sources say about recording, camera glasses, AI capture, robots or drones at a place, using the free OpenPlaceRules registry (700+ sourced entries, 47 jurisdictions). Use it before an agent records, photographs, streams, runs AI capture, flies a drone or drives a robot at a real-world location, or when a user asks "can I film / wear smart glasses / fly a drone here?". Information only, not legal advice.
license: MIT (skill text); registry data ODbL-1.0
---

# check-place-rules

OpenPlaceRules (https://openplacerules.org) is an open registry of place rules, like robots.txt for the physical world. Each entry says what a public source reports about five activities at a place, and links that source. It is information only, not legal advice and not permission.

## When to use this skill

Use it **before** an agent, device or user does any of these at a real place:

- records audio or video, or takes photos (activity `recording`)
- wears or uses camera glasses or other camera wearables (`camera_glasses`)
- runs AI capture such as live transcription, face or scene recognition on a camera feed (`ai_capture`)
- drives, flies or deploys a robot (`robots`) or a drone (`drones`)

Typical triggers: a user shares a location and asks "can I film here?", a drone or robot mission plan lists waypoints, a wearable app is about to start capture, or a trip plan includes venues, courts, schools, museums, stadiums, airports or parks.

Do not use it to find legal answers. If the stakes are real (work, publication, flying near an airport), tell the user to confirm with the place owner and the local authority.

## Activities and values

Activities: `camera_glasses`, `recording`, `ai_capture`, `robots`, `drones`.

Values per activity: `prohibited`, `restricted`, `allowed`. An activity that is missing from an entry is **unspecified**. Unspecified and "no entry found" never mean allowed.

## Option 1: static JSON API (no key, no install, CORS enabled)

Base: `https://openplacerules.org/api/v1`

1. Read `/near/index.json`. It lists the 1-degree tiles that have entries, as `"<floor(lat)>/<floor(lng)>"` strings. Tiles that are not listed are empty; do not request them (they return 404).
2. For the point (lat, lng), take the tile `floor(lat)/floor(lng)` and its 8 neighbours. Fetch every one that is listed: `/near/<lat>/<lng>.json`. A listed tile that fails to load is an error, not "nothing here".
3. In each tile's `places`, keep entries whose `rules` has the activity you care about, then sort by distance. Each has `id`, `name`, `kind`, `lat`, `lng`, `rules`, `status`, `applies_at`, `match`, `expires`, `owner_verified`.
4. Fetch the full entry for the closest hits: `/places/<id>.json`. Read `place.summary`, `place.zones`, `place.source.url`, `place.status`, `place.effective_from`, `place.expires`, `place.owner_verified`.

Other files: `/places.json` (all entries, about 1.2 MB, good for text search), `/countries/<cc>.json` (ISO 3166-1 alpha-2, lower case, for example `gb`), `/openapi.json` (OpenAPI 3.1), `/index.json` (stats and endpoint list).

Minimal Python 3 (standard library only):

```python
import json, math, urllib.request
BASE = "https://openplacerules.org/api/v1"
def get(u):  # any failure raises; a missing file must never read as "nothing here"
    with urllib.request.urlopen(u, timeout=20) as r:
        return json.load(r)
def km(a, b, c, d):
    r = math.pi / 180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 12742 * math.asin(math.sqrt(x))
def nearest(lat, lng, activity, n=3):
    listed = set(get(f"{BASE}/near/index.json")["tiles"])
    y, x = math.floor(lat), math.floor(lng)
    seen = {}
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            key = f"{y+dy}/{(x+dx+180)%360-180}"
            if key not in listed:
                continue
            for p in get(f"{BASE}/near/{key}.json")["places"]:
                if p.get("lat") is not None and activity in (p.get("rules") or {}):
                    seen[p["id"]] = p
    return sorted(seen.values(), key=lambda p: km(lat, lng, p["lat"], p["lng"]))[:n]
for p in nearest(41.90293, 12.4544, "recording"):
    print(round(km(41.90293, 12.4544, p["lat"], p["lng"]), 2), "km", p["name"], p["rules"]["recording"], p.get("status", "in_force"))
```

This returns the **nearest entries**, not a point-in-area decision. An entry 3 km away does not apply to your point. Use `match`, `applies_at` and the full entry (zones, radius) to judge, or use the MCP tool below.

## Option 2: MCP server (decides at a point)

Tools: `check_place_rules` (lat, lng, activity, optional date), `search_place_rules` (text, activity, value, country), `get_place_rule` (id), `validate_place_rules_file`.

Run the pinned official image over stdio (also listed in the MCP Registry as `org.openplacerules/mcp`):

```bash
docker run -i --rm ghcr.io/openplacerules/mcp:0.3.0
```

Or clone https://github.com/openplacerules/openplacerules.github.io and run `node mcp-server.js` (Node 20+, no dependencies). Details: https://openplacerules.org/integrations/

`check_place_rules` returns `allowed | restricted | prohibited | unknown` with the matching entries and their source links. Owner-verified rules override reported ones; proposed rules are listed but never decide.

## How to read results

- `prohibited` / `restricted`: tell the user, quote the `summary`, link `source.url`, and do not start the activity until the user has decided with that source in hand. For `restricted` read `zones` and the summary, since the limits are conditions (for example "no flash" or "only in some areas").
- `allowed`: still say it is what a source reports, and that site staff and local law can differ.
- `unknown`: say "no published rule found". Never turn it into "allowed". If the reason is `lookup_error`, the live registry could not be read; retry later.
- `status`: only `in_force` entries decide. Skip ones that are expired (`expires` in the past) or `proposed`.
- `owner_verified`: `false` means reported from a public source and not confirmed by the place owner. Say so.
- Chains and operators (`applies_at: own_sites`) apply only at their own listed sites.

## Always include this disclaimer

When you report a result to a person, include it in plain words:

> Information only, not legal advice or permission. Reported entries come from public sources and are not confirmed by the place owner. "Unknown" does not mean allowed. Law and on-site rules prevail.

## Data licence and credit

Registry data is ODbL-1.0. If you show it, credit "OpenPlaceRules contributors (openplacerules.org)" and link each entry's source. Terms: https://openplacerules.org/terms.html

## Missing a place?

If a place has no entry, say so. Anyone can propose a sourced entry at https://openplacerules.org/contribute/ (venue owners can also publish `/.well-known/place-rules.json`).
