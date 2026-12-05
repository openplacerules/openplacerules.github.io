#!/usr/bin/env python3
"""Run: python3 demo.py"""
from place_rules import check_place_rules, describe

for name, lat, lng, activity in [
    ("Sistine Chapel", 41.90293, 12.4544, "recording"),
    ("Suvarnabhumi Airport", 13.685833, 100.748889, "drones"),
    ("Mid-Pacific", 0, -160, "drones"),
]:
    r = check_place_rules(lat, lng, activity)
    print(f"{name:<22} {r['answer']:<10} {describe(r)}")
