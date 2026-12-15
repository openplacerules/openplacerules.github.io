#!/usr/bin/env python3
"""Fly the sample routes and let a Verilays worker check each flight afterwards.

    cp .env.example .env
    docker compose up -d --wait
    python3 flights.py

fly_route stands in for a drone: it "flies" by saving a recorded flown track
into an in-memory flight store. flight_followed_plan is the Verilays check:
it reads the saved track back and runs the drift check (check_drift.py) and
the no-drones zone check (check_route.py) on it.
"""
import json
import logging
import os

import verilays
from verilays import worker
from verilays.checks import CheckResult

from check_drift import check_drift
from check_route import check

# flight_id → flown track file; the drone's flight log in a real system.
flight_store = {}




def flight_followed_plan(params, result, row):
    route_files = {
        "bkk-sample-detour-002": "flights/route-compliant.json",
        "bkk-sample-crossing-001": "flights/route-crossing.json",
    }
    rule_file = "flights/rule-suvarnabhumi-airport-9-km-drone-zone.json"

    flown_file = flight_store.get(result["flight_id"])
    if flown_file is None:
        return CheckResult.not_found()
    plan_file = route_files.get(params["route_id"])
    if plan_file is None:
        return CheckResult.not_found(missing_plan=params["route_id"])

    drift_verdict, drift_problems = check_drift(plan_file, flown_file)
    with open(rule_file, encoding="utf-8") as f:
        rule = json.load(f)
    with open(flown_file, encoding="utf-8") as f:
        flown = json.load(f)
    zone_verdict, zone_lines = check(rule, flown)

    # FAIL and UNKNOWN both count against the flight: unknown never means allowed.
    diff = {}
    if drift_verdict != "PASS":
        diff["drift"] = {"expected": "within 50 m of the plan", "got": drift_problems}
    if zone_verdict != "PASS":
        diff["no_drone_zone"] = {"expected": "no leg crosses", "got": zone_lines[0]}
    if diff:
        return CheckResult.mismatch(diff=diff)
    return CheckResult.verified()


@verilays.action.custom(verify=flight_followed_plan)
def fly_route(route_id, flown_track_file):
    with open(flown_track_file, encoding="utf-8") as f:
        flown = json.load(f)
    flight_id = flown["properties"]["flight_id"]
    flight_store[flight_id] = flown_track_file
    return {"flight_id": flight_id}


def load_env(path=".env"):
    # Variables already set in the shell win over the file.
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            name, value = line.split("=", 1)
            os.environ.setdefault(name.strip(), value.strip())


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    load_env()
    dsn = os.environ.get("VERILAYS_DSN")
    if not dsn:
        raise SystemExit("VERILAYS_DSN is not set: copy .env.example to .env")
    verilays.init(dsn)
    fly_route("bkk-sample-detour-002", "flights/flown-compliant.json")
    fly_route("bkk-sample-detour-002", "flights/flown-drift.json")
    fly_route("bkk-sample-crossing-001", "flights/flown-crossing.json")
    worker.run_once()
