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

- Reads `near/index.json` first, then the 1° near tile of the point and its 8 neighbours that the index lists (empty tiles are 404 and are not listed, so they are never requested), then each candidate's place file.
- A mapped circle or polygon counts when the point is inside it. A venue point without a mapped area counts within 150 m (or its own sourced reach). Chains count only at their listed sites.
- Only in-force (or temporary) entries decide. **`proposed` entries never decide.**
- **`unknown` means no in-force entry covers the point. It is never "allowed", and it carries a `reason`** (below).
- Every answer carries the deciding entry's source URL (or `None` when unknown) and `disclaimer`.

## When the answer is unknown (API 1.4.0)

`unknown` never means allowed, and every unknown now says why in `r["reason"]` (`None` when the answer is allowed, restricted or prohibited):

| `reason` | Meaning | `retryable` |
|---|---|---|
| `tile_not_listed` | `near/index.json` loaded and does not list the point's tile: the registry has nothing there. `r["index"]` has the index `version` and `generated_at`. | `False` |
| `lookup_error` | A file needed could not be read after 3 tries (network, 5xx, bad JSON, a tile the index lists answering 404, or the index itself unreadable). `r["error"]` says what failed. No exception is raised. | `True` |
| `no_matching_rule` | The tile loaded and no in-force rule covers the point (proposed and ended entries are in `ignored`). | `False` |

The client reads `near/index.json` first and requests only tiles it lists. If the index cannot be read it requests no tile at all and returns `unknown` with `lookup_error`. Extra result fields: `retryable`, `tile` (the point's own tile), `index` (`None` if unreadable), `error`.

```python
{"answer": "unknown", "reason": "tile_not_listed", "retryable": False, "tile": "51/-1",
 "index": {"version": "v1", "generated_at": "2026-12-07T01:02:03.000Z"}, "error": None, "source": None, ...}
```

## Run

```bash
python3 demo.py                 # three live lookups
python3 test_place_rules.py     # live-data tests
python3 test_unknown_reason.py  # offline fixture test: the reason follows the index (no network)
```

The test checks Sistine Chapel recording = prohibited, Suvarnabhumi drones = prohibited, 0,-160 drones = unknown, that a proposed entry never decides, and (when `../test/answers.json` exists) that answers match `lib/core.js` for 10 points x 5 activities.

This lookup is blocking (`urllib`). In an async app call it with `asyncio.to_thread(check_place_rules, lat, lng, activity)`.
