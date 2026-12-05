# Python lookup (`place_rules.py`)

One file, standard library only, Python 3.8+. Copy `place_rules.py` into your project. No key, no sign-up. Informational, not legal advice.

```python
from place_rules import check_place_rules, describe

r = check_place_rules(41.90293, 12.4544, "recording")
r["answer"]      # "prohibited" | "restricted" | "allowed" | "unknown"
r["source"]      # official source URL of the deciding entry (None when unknown)
r["matches"]     # every in-force entry covering the point, strictest first
r["ignored"]     # proposed / expired / not-yet-in-force entries: context only, never decisive
r["disclaimer"]  # keep it with the answer
describe(r)      # "Sistine Chapel, recording: prohibited. Source: https://... Informational, not legal advice."
```

`activity` is one of `camera_glasses`, `recording`, `ai_capture`, `robots`, `drones`.

## Rules it follows (same as `lib/core.js`, the code behind the MCP tool `check_place_rules`)

- Reads the 1° near tile of the point and its 8 neighbours, then each candidate's place file. Empty tiles are 404.
- A mapped circle or polygon counts when the point is inside it. A venue point without a mapped area counts within 150 m (or its own sourced reach). Chains count only at their listed sites.
- Only in-force (or temporary) entries decide. **`proposed` entries never decide.**
- **`unknown` means no in-force entry covers the point. It is never "allowed".**
- Every answer carries the deciding entry's source URL (or `None` when unknown) and `disclaimer`.

## Run

```bash
python3 demo.py                 # three live lookups
python3 test_place_rules.py     # live-data tests
```

The test checks Sistine Chapel recording = prohibited, Suvarnabhumi drones = prohibited, 0,-160 drones = unknown, that a proposed entry never decides, and (when `../test/answers.json` exists) that answers match `lib/core.js` for 10 points x 5 activities.

This lookup is blocking (`urllib`). In an async app call it with `asyncio.to_thread(check_place_rules, lat, lng, activity)`.
