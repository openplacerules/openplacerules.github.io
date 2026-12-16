#!/usr/bin/env python3
"""Check that a flown drone track stayed with its planned route.

Standard library only.

    python3 check_drift.py <plan.json> <flown.json> [tolerance_m]

Walks the flown fixes in order along the planned legs. Each fix must be
within tolerance_m (default 50) of the leg the drone is on; once a fix
passes the end of that leg, the drone moves on to the next one. The flight
must start at the first waypoint and end at the last. Every problem found
is collected, not just the first.

Prints PASS, FAIL or UNKNOWN. Exit code: 0 PASS, 1 FAIL, 2 UNKNOWN.
Altitude and timestamps are not checked. Information only.
"""
import json
import math
import sys

from check_route import route_coords, seg_point_distance, to_xy


def past_end_of_leg(start, end, fix):
    leg_x, leg_y = end[0] - start[0], end[1] - start[1]
    fix_x, fix_y = fix[0] - start[0], fix[1] - start[1]
    along = fix_x * leg_x + fix_y * leg_y
    return along > leg_x * leg_x + leg_y * leg_y


def check_drift(plan_file, flown_file, tolerance_m=50):
    with open(plan_file, encoding="utf-8") as f:
        plan = json.load(f)
    with open(flown_file, encoding="utf-8") as f:
        flown = json.load(f)

    route_id = plan.get("properties", {}).get("route_id")
    planned_route_id = flown.get("properties", {}).get("planned_route_id")
    missing = []
    if route_id is None:
        missing.append("plan has no route_id")
    if planned_route_id is None:
        missing.append("flown track has no planned_route_id")
    if missing:
        return "UNKNOWN", missing

    if planned_route_id != route_id:
        return "UNKNOWN", [f"flown track is for plan {planned_route_id!r}, not {route_id!r}"]

    # Metres on a flat local map, centred on the plan's first waypoint.
    route_coords_values = route_coords(plan)
    lng0, lat0 = route_coords_values[0]
    waypoints = [to_xy(lng, lat, lng0, lat0) for lng, lat in route_coords_values]
    fixes = [to_xy(lng, lat, lng0, lat0) for lng, lat in route_coords(flown)]
    if len(waypoints) < 2 or len(fixes) < 2:
        return "UNKNOWN", ["plan and flown track need at least two points each"]

    last_leg = len(waypoints) - 2
    problems = []
    start_gap = math.dist(fixes[0], waypoints[0])
    if start_gap > tolerance_m:
        problems.append(f"flight started {start_gap:.0f} m from the first waypoint")

    leg = 0
    for fix_number, fix in enumerate(fixes, start=1):
        while leg < last_leg and past_end_of_leg(waypoints[leg], waypoints[leg + 1], fix):
            leg += 1
        off_route = seg_point_distance(waypoints[leg], waypoints[leg + 1], fix)
        if off_route > tolerance_m:
            problems.append(f"fix {fix_number} is {off_route:.0f} m off leg {leg + 1}")

    end_gap = math.dist(fixes[-1], waypoints[-1])
    if leg < last_leg or end_gap > tolerance_m:
        problems.append(f"flight ended on leg {leg + 1} of {last_leg + 1}, {end_gap:.0f} m from the last waypoint")

    verdict = "FAIL" if problems else "PASS"
    return verdict, problems


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    tolerance_m = float(argv[3]) if len(argv) > 3 else 50
    verdict, problems = check_drift(argv[1], argv[2], tolerance_m)
    print(f"{verdict}  {argv[2]} vs {argv[1]}: {len(problems)} problem(s)")
    for problem in problems:
        print(f"      {problem}")
    return {"PASS": 0, "FAIL": 1, "UNKNOWN": 2}[verdict]


if __name__ == "__main__":
    sys.exit(main(sys.argv))
