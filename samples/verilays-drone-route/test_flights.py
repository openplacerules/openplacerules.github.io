"""Self-check for flight_followed_plan, no database needed. Run from the sample folder: python3 test_flights.py"""
from flights import flight_followed_plan, flight_store

flight_store["bkk-flight-0001"] = "flights/flown-compliant.json"
flight_store["bkk-flight-0002"] = "flights/flown-drift.json"
flight_store["bkk-flight-0003"] = "flights/flown-crossing.json"

res = flight_followed_plan({"route_id": "bkk-sample-detour-002"}, {"flight_id": "bkk-flight-0001"}, None)
assert res.status == "verified", res

res = flight_followed_plan({"route_id": "bkk-sample-detour-002"}, {"flight_id": "bkk-flight-0002"}, None)
assert res.status == "mismatch", res
assert set(res.evidence["diff"]) == {"drift"}, res.evidence

res = flight_followed_plan({"route_id": "bkk-sample-crossing-001"}, {"flight_id": "bkk-flight-0003"}, None)
assert res.status == "mismatch", res
assert set(res.evidence["diff"]) == {"no_drone_zone"}, res.evidence

res = flight_followed_plan({"route_id": "bkk-sample-detour-002"}, {"flight_id": "never-flown"}, None)
assert res.status == "not_found", res

print("ok")
