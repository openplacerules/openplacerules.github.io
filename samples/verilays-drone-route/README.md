# Sample: checking a drone route against a no-drones place rule

A small, self-contained sample for [Verilays](https://github.com/yinoni/verilays), which checks an AI agent's written output after it happens.

The idea: a delivery drone (or ground robot) looks up a place's rules in [OpenPlaceRules](https://openplacerules.org), then writes a route or flight plan. OpenPlaceRules says what the place's rule is. Verilays can check, after the fact, that the route the agent actually wrote really avoids the spots marked no-drones.

## What's here

| File | What it is |
|---|---|
| `flights/rule-suvarnabhumi-airport-9-km-drone-zone.json` | One real entry copied unchanged from the [OpenPlaceRules public data](https://github.com/openplacerules/openplacerules.github.io/blob/main/data/seed.json): a 9 km circle around Suvarnabhumi Airport (Bangkok) where drone flights are prohibited without prior CAAT approval. Source: [Royal Thai Government, citing CAAT](https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand). The centre is the official aerodrome reference point from AIP Thailand. |
| `flights/route-crossing.json` | A sample written route (GeoJSON `LineString`, with `route_id`, `agent`, `created_at`). Its middle leg goes straight across the zone. All four waypoints are outside the circle, so checking only the waypoints would miss it. |
| `flights/route-compliant.json` | A second sample route with the same start and end, detouring south around the zone. |
| `check_route.py` | The check. Python 3 standard library only. |
| `expected-output.txt` | What the check prints for the two routes. |
| `flights/` | All the JSON: the rule, the two planned routes and three flown tracks. The flown tracks and the Python files below are the end-to-end Verilays example; see [Check a flown track with Verilays](#check-a-flown-track-with-verilays). |
| `docker-compose.yml`, `.env.example` | Postgres for the Verilays action store, used by `flights.py`. |

## Run it

```
python3 check_route.py flights/rule-suvarnabhumi-airport-9-km-drone-zone.json flights/route-crossing.json flights/route-compliant.json
```

```
FAIL  route bkk-sample-crossing-001: inside Suvarnabhumi Airport 9 km drone zone [suvarnabhumi-airport-9-km-drone-zone] for 18.0 km of 28.0 km
      1 of 3 legs: leg 2 (waypoint 2 -> 3)
      source: https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand
PASS  route bkk-sample-detour-002: 0 of 4 legs cross Suvarnabhumi Airport 9 km drone zone [suvarnabhumi-airport-9-km-drone-zone]
      source: https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand
```

Exit code: `0` if every route is PASS, `1` if any is FAIL, `2` if none fail but at least one is UNKNOWN.

The check tests each leg (the straight line between two waypoints), not just the waypoints. On a circle zone, a FAIL leads with how far the path ran inside the zone, and for a flown track with timestamps, when it entered and left. The leg count is printed underneath as detail, because it changes with how often positions were logged: the same flight logged every 2 s or every 60 s gives very different leg counts but the same distance inside. A flown track is named by its `flight_id` and `planned_route_id`. It reads OpenPlaceRules circles (centre `[lat, lng]` plus `radius_m`) and GeoJSON Polygon/MultiPolygon areas. Route coordinates are GeoJSON order, `[lng, lat]`. Distances use a local flat projection around the zone, which is fine for zones of a few tens of kilometres.

## How Verilays could call it

Verilays lets you [write your own check](https://github.com/yinoni/verilays#not-postgres-or-mysql) and pass it as `verify=`. It receives the tool's arguments, its result and the action's row, and returns a `CheckResult`. The written route is the thing to read back, and this script is the check:

```python
import json
import subprocess
from verilays.checks import CheckResult
from check_route import check   # this folder

RULE = "flights/rule-suvarnabhumi-airport-9-km-drone-zone.json"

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

The snippet follows Verilays' documented `verify=` shape. For a version wired to a running Verilays worker, see the flights example below. `check_route.py` can also be called as a command-line step from any pipeline.

## Check a flown track with Verilays

A route can be planned correctly and still be flown wrong. `flights.py` checks the track the drone actually flew, after the flight, with two checks:

- **Drift:** did the flight stay with its plan? `check_drift.py` walks the flown GPS fixes in order along the planned legs. Every fix must be within 50 m of the leg the drone is on, and the flight must start at the first waypoint and end at the last. Every problem is collected, not just the first.
- **No-drones zone:** did the flown track cross the zone? This is `check_route.py`, unchanged.

| File | What it is |
|---|---|
| `flights/flown-compliant.json` | A flown track for `flights/route-compliant.json`, within a few metres of GPS noise. |
| `flights/flown-drift.json` | A flown track for `flights/route-compliant.json` that drifts up to ~200 m south mid-flight, away from the zone. |
| `flights/flown-crossing.json` | A flown track for `flights/route-crossing.json`. It follows its plan faithfully, so it flies through the zone. |
| `check_drift.py` | The drift check. Standard library only. |
| `flights.py` | `fly_route`, a fake drone tool decorated with `@verilays.action.custom(verify=flight_followed_plan)`, and `flight_followed_plan`, the Verilays check that runs both checks on the saved track. |
| `test_check_drift.py`, `test_flights.py` | Self-checks, no database needed. |

Flown tracks are GeoJSON `LineString` features with `[lng, lat, altitude_m]` coordinates. `properties` holds `flight_id`, `planned_route_id` (the plan's `route_id`) and `timestamps`, one per fix. Altitude and timestamps are not checked yet; timestamps are only used to say when a track entered and left a zone.

Run everything from this folder. `flights.py` needs [Verilays](https://github.com/yinoni/verilays) (Apache-2.0) and Docker; the checks themselves are standard library only.

```
pip install verilays==0.3.0
cp .env.example .env
docker compose up -d --wait
python3 flights.py
```

The worker's verdicts:

```
fly_route → verified   flown-compliant: stayed with the plan, outside the zone
fly_route → mismatch   flown-drift:     diff.drift: fix 109 is 58 m off leg 2, ...
fly_route → mismatch   flown-crossing:  diff.no_drone_zone: flight bkk-flight-0003 (plan bkk-sample-crossing-001) inside the zone for 18.0 km of 28.0 km, entering 19:05:36Z, exiting 19:25:33Z
```

The crossing flight shows why the checks are separate: it stayed with its plan exactly and still broke the rule, because the plan was bad.

The drift check also runs on its own:

```
python3 check_drift.py flights/route-compliant.json flights/flown-drift.json
python3 test_check_drift.py
python3 test_flights.py
```

`docker compose down` stops the database. The flight store is in memory, so the worker runs in the same process as `fly_route` (`worker.run_once()` at the end of `flights.py`).

## Unknown never means allowed

OpenPlaceRules only records what a public source says. If an entry is missing, says nothing about drones, or has no readable area, the check prints `UNKNOWN`, not `PASS`. A PASS only means no leg crosses the one area in the rule file you gave it; other rules (other zones, altitude limits, time-limited restrictions, permits) may still apply. Entries are reported from public sources and are not verified by the place's owner.

Information only, not legal advice.
