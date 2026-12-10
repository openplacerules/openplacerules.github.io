# Sample: checking a drone route against a no-drones place rule

A small, self-contained sample for [Verilays](https://github.com/yinoni/verilays), which checks an AI agent's written output after it happens.

The idea: a delivery drone (or ground robot) looks up a place's rules in [OpenPlaceRules](https://openplacerules.org), then writes a route or flight plan. OpenPlaceRules says what the place's rule is. Verilays can check, after the fact, that the route the agent actually wrote really avoids the spots marked no-drones.

## What's here

| File | What it is |
|---|---|
| `rule-suvarnabhumi-airport-9-km-drone-zone.json` | One real entry copied unchanged from the [OpenPlaceRules public data](https://github.com/openplacerules/openplacerules.github.io/blob/main/data/seed.json): a 9 km circle around Suvarnabhumi Airport (Bangkok) where drone flights are prohibited without prior CAAT approval. Source: [Royal Thai Government, citing CAAT](https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand). The centre is the official aerodrome reference point from AIP Thailand. |
| `route-crossing.json` | A sample written route (GeoJSON `LineString`, with `route_id`, `agent`, `created_at`). Its middle leg goes straight across the zone. All four waypoints are outside the circle, so checking only the waypoints would miss it. |
| `route-compliant.json` | A second sample route with the same start and end, detouring south around the zone. |
| `check_route.py` | The check. Python 3 standard library only. |
| `expected-output.txt` | What the check prints for the two routes. |

## Run it

```
python3 check_route.py rule-suvarnabhumi-airport-9-km-drone-zone.json route-crossing.json route-compliant.json
```

```
FAIL  route bkk-sample-crossing-001: 1 of 3 legs cross Suvarnabhumi Airport 9 km drone zone [suvarnabhumi-airport-9-km-drone-zone]: leg 2 (waypoint 2 -> 3)
      source: https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand
PASS  route bkk-sample-detour-002: 0 of 4 legs cross Suvarnabhumi Airport 9 km drone zone [suvarnabhumi-airport-9-km-drone-zone]
      source: https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand
```

Exit code: `0` if every route is PASS, `1` if any is FAIL, `2` if none fail but at least one is UNKNOWN.

The check tests each leg (the straight line between two waypoints), not just the waypoints. It reads OpenPlaceRules circles (centre `[lat, lng]` plus `radius_m`) and GeoJSON Polygon/MultiPolygon areas. Route coordinates are GeoJSON order, `[lng, lat]`. Distances use a local flat projection around the zone, which is fine for zones of a few tens of kilometres.

## How Verilays could call it

Verilays lets you [write your own check](https://github.com/yinoni/verilays#not-postgres-or-mysql) and pass it as `verify=`. It receives the tool's arguments, its result and the action's row, and returns a `CheckResult`. The written route is the thing to read back, and this script is the check:

```python
import json
import subprocess
from verilays.checks import CheckResult
from check_route import check   # this folder

RULE = "rule-suvarnabhumi-airport-9-km-drone-zone.json"

def route_avoids_no_drone_zones(params, result, row):
    # Read back the route the agent actually saved, e.g. from your route store.
    route = route_store.get(result["route_id"])
    if route is None:
        return CheckResult.not_found()
    with open(RULE, encoding="utf-8") as f:
        rule = json.load(f)
    verdict, lines = check(rule, route)
    if verdict == "PASS":
        return CheckResult.verified()
    # FAIL, and UNKNOWN too: unknown never means allowed.
    return CheckResult.mismatch(diff={"no_drone_zone": {"expected": "no leg crosses",
                                                        "got": lines[0]}})
```

The snippet follows Verilays' documented `verify=` shape; it isn't wired to a running Verilays worker here. `check_route.py` can also be called as a command-line step from any pipeline.

## Unknown never means allowed

OpenPlaceRules only records what a public source says. If an entry is missing, says nothing about drones, or has no readable area, the check prints `UNKNOWN`, not `PASS`. A PASS only means no leg crosses the one area in the rule file you gave it; other rules (other zones, altitude limits, time-limited restrictions, permits) may still apply. Entries are reported from public sources and are not verified by the place's owner.

Information only, not legal advice.
