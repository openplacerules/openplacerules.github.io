"""Self-check for check_drift.py. Run from the sample folder: python3 test_check_drift.py"""
import json
import os
import tempfile

from check_drift import check_drift


def write_reversed(flown_file):
    with open(flown_file, encoding="utf-8") as f:
        flown = json.load(f)
    flown["geometry"]["coordinates"].reverse()
    path = os.path.join(tempfile.mkdtemp(), "flown-reversed.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(flown, f)
    return path


def write_without_ids(track_file):
    with open(track_file, encoding="utf-8") as f:
        track = json.load(f)
    track["properties"].pop("route_id", None)
    track["properties"].pop("planned_route_id", None)
    path = os.path.join(tempfile.mkdtemp(), os.path.basename(track_file))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(track, f)
    return path


verdict, _ = check_drift("flights/route-compliant.json", "flights/flown-compliant.json")
assert verdict == "PASS", verdict

verdict, problems = check_drift("flights/route-compliant.json", "flights/flown-drift.json")
assert verdict == "FAIL", verdict
assert len(problems) > 1, problems  # keeps going past the first drifted fix

# Followed its own plan faithfully; the zone check, not this one, fails it.
verdict, _ = check_drift("flights/route-crossing.json", "flights/flown-crossing.json")
assert verdict == "PASS", verdict

# Every fix sits on the plan, but flown end to start.
verdict, _ = check_drift("flights/route-compliant.json", write_reversed("flights/flown-compliant.json"))
assert verdict == "FAIL", verdict

verdict, _ = check_drift("flights/route-crossing.json", "flights/flown-compliant.json")
assert verdict == "UNKNOWN", verdict

# Neither file has an id: None == None must not count as a match.
verdict, problems = check_drift(write_without_ids("flights/route-compliant.json"),
                                write_without_ids("flights/flown-compliant.json"))
assert verdict == "UNKNOWN", verdict
assert len(problems) == 2, problems

print("ok")
