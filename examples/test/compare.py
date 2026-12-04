#!/usr/bin/env python3
"""Compares the Swift and Kotlin helpers' output (swift.json, kotlin.json) with the registry's own
point lookup in lib/core.js (reference.json): the set of entries that apply at each test point must match."""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
load = lambda f: json.load(open(os.path.join(here, f)))
ref, sw, kt = load("reference.json"), load("swift.json"), load("kotlin.json")
fails = 0
for name in ref:
    for r in ("150", "300"):
        want = sorted(a["id"] for a in ref[name][r]["applies"])
        got = {}
        for lang, d in (("swift", sw), ("kotlin", kt)):
            got[lang] = sorted(x["id"] for x in d[name][r]["results"] if x["applies_here"])
        ok = all(got[l] == want for l in got)
        fails += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {name} (radius {r} m): core.js applies={want}")
        for l in got:
            if got[l] != want: print(f"       {l} applies={got[l]}")
# Swift and Kotlin must return identical lists (including nearby entries and order)
for name in sw:
    for r in sw[name]:
        a = [(x["id"], x["applies_here"], x["match"], x["distance_m"], x["source"]) for x in sw[name][r]["results"]]
        b = [(x["id"], x["applies_here"], x["match"], x["distance_m"], x["source"]) for x in kt[name][r]["results"]]
        if a != b:
            fails += 1
            print(f"FAIL Swift vs Kotlin differ: {name} r={r}\n  swift={a}\n  kotlin={b}")
same = all([(x["id"], x["applies_here"], x["match"], x["distance_m"], x["source"]) for x in sw[n][r]["results"]] ==
            [(x["id"], x["applies_here"], x["match"], x["distance_m"], x["source"]) for x in kt[n][r]["results"]] for n in sw for r in sw[n])
print("OK   Swift and Kotlin return identical lists (ids, applies_here, match, distance, source, order)" if same else "")
# Expected: Sistine Chapel recording prohibited
for lang, d in (("swift", sw), ("kotlin", kt)):
    s = [x for x in d["Sistine Chapel"]["150"]["results"] if x["id"] == "sistine-chapel"]
    ok = bool(s) and s[0]["recording"] == "prohibited" and s[0]["applies_here"]
    fails += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {lang}: Sistine Chapel recording={s[0]['recording'] if s else None}, source={s[0]['source'] if s else None}")
print("ALL CHECKS PASSED" if fails == 0 else f"{fails} CHECK(S) FAILED")
