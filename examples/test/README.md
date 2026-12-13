# Test for the Swift and Kotlin helpers

`run.sh` checks that [`../swift/OpenPlaceRules.swift`](../swift/OpenPlaceRules.swift) and [`../kotlin/OpenPlaceRules.kt`](../kotlin/OpenPlaceRules.kt) agree with the registry's own point lookup in `lib/core.js` (the code behind the MCP tool `check_place_rules`), against the live API.

- `points.json`: 8 test points, including the Sistine Chapel (recording prohibited) and Suvarnabhumi Airport.
- `Reference.mjs`: for each point, the entries `lib/core.js` says apply there (union over all activities, in-force only), from the built dataset in `dist/`.
- `Dump.swift`, `Dump.kt`: run the helper at each point with `radiusMeters` 150 and 300 and print JSON (`swift.json`, `kotlin.json` are the last outputs).
- `compare.py`: the entries each helper marks `appliesHere` must equal the `lib/core.js` set; Swift and Kotlin must return identical lists; Sistine Chapel must read recording = prohibited.

```bash
node scripts/build_static.js dist   # from the repo root, if dist/ is missing
ORGJSON=/path/to/json-20240303.jar bash examples/test/run.sh
```

Last run: 5 Dec 2026, Swift 6.4.3 and Kotlin 2.5.0 (Java 21) on Linux, live API:

```
OK   Sistine Chapel (radius 150 m): core.js applies=['italy-drone-uas-geographical-zones-near-airports', 'sistine-chapel']
OK   Sistine Chapel (radius 300 m): core.js applies=['italy-drone-uas-geographical-zones-near-airports', 'sistine-chapel']
OK   Suvarnabhumi Airport (radius 150 m): core.js applies=['suvarnabhumi-airport-9-km-drone-zone', 'thailand-national-drone-rules']
OK   Suvarnabhumi Airport (radius 300 m): core.js applies=['suvarnabhumi-airport-9-km-drone-zone', 'thailand-national-drone-rules']
OK   Hyde Park (outlined listed site) (radius 150 m): core.js applies=['central-london-royal-parks-hyde-park-kensington-gardens-st-j', 'uk-aerodrome-flight-restriction-zones']
OK   Hyde Park (outlined listed site) (radius 300 m): core.js applies=['central-london-royal-parks-hyde-park-kensington-gardens-st-j', 'uk-aerodrome-flight-restriction-zones']
OK   Aberystwyth Justice Centre (listed site) (radius 150 m): core.js applies=['courts-and-tribunals-of-england-and-wales-hmcts', 'uk-aerodrome-flight-restriction-zones']
OK   Aberystwyth Justice Centre (listed site) (radius 300 m): core.js applies=['courts-and-tribunals-of-england-and-wales-hmcts', 'uk-aerodrome-flight-restriction-zones']
OK   Tokyo Disneyland (listed site) (radius 150 m): core.js applies=['japan-national-drone-flight-rules', 'tokyo-disneyland-and-tokyo-disneysea']
OK   Tokyo Disneyland (listed site) (radius 300 m): core.js applies=['japan-national-drone-flight-rules', 'tokyo-disneyland-and-tokyo-disneysea']
OK   Mid-Pacific (no entries) (radius 150 m): core.js applies=[]
OK   Mid-Pacific (no entries) (radius 300 m): core.js applies=[]
OK   Antimeridian (radius 150 m): core.js applies=[]
OK   Antimeridian (radius 300 m): core.js applies=[]
OK   Near North Pole (radius 150 m): core.js applies=[]
OK   Near North Pole (radius 300 m): core.js applies=[]
OK   Swift and Kotlin return identical lists (ids, applies_here, match, distance, source, order)
OK   swift: Sistine Chapel recording=prohibited, source=https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html
OK   kotlin: Sistine Chapel recording=prohibited, source=https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html
ALL CHECKS PASSED
```

## Unknown carries a reason (`unknown_reason.sh`)

`unknown_reason_fixtures.json` is the shared fixture for the "every unknown says why" test in the Python (`../python/test_unknown_reason.py`), TypeScript (`../typescript/unknownReason.test.ts`), Kotlin and Swift clients: the same coordinate and the same HTTP 404 tile response in every case, only the near index changes. The index lists the tile → `lookup_error` (the 404 is an error, retryable); the index does not list it → `tile_not_listed` with the index version and no tile request; the index is unreadable (503, 404, not JSON, no `tiles` list) → `lookup_error` and no tile request; the tile loads empty → `no_matching_rule`.

```bash
ORGJSON=/path/to/json.jar bash examples/test/unknown_reason.sh   # Kotlin + Swift, offline (local server / URLProtocol)
```

## Spec fixtures for reading a place-rules.json file

[`spec_fixtures/`](spec_fixtures/) holds synthetic file-level cases (overlap, tie, unknown device class, expired, malformed) plus clock cases, with the fixed point, activity and expected answer in `spec_fixtures/expected.json`.
