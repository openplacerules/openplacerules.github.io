# Gate, not suggestion

`gate.py` is a pre-action check you put in your **harness**, between the model and the camera, drone or robot. It is not a tool the model decides to call. A lookup the model calls when it already expects a yes is a suggestion; a gate cannot be skipped or argued with.

```python
from gate import guarded

result = guarded(start_recording, lat, lng, "recording", ledger="gate.jsonl")
result["decision"]   # "proceed" | "hold" | "stop"
```

| Registry answer | Decision | Why |
|---|---|---|
| `allowed` | proceed | only an exact `allowed` runs the action |
| `restricted` | hold | a person decides |
| `prohibited` | stop | |
| `unknown` (`no_matching_rule`, `tile_not_listed`, `lookup_error`) | hold | unknown is never allowed; no sourced rule found is not permission |
| exception, timeout, unexpected value | hold, `lookup_error`, retryable | fail closed |

A hold means: keep it on the device, ask the wearer or operator, transmit nothing.

Each decision is one line in an append-only JSON Lines ledger: answer, reason, source, and the registry index version and date, so a later reader can tell which version of the registry applied. Keep the ledger where the wearer cannot rewrite it; `gate.py` only shows the shape of the record. It does not sign or counter-sign anything.

Test: `python3 test_gate.py` (offline, the lookup is faked). Uses `examples/python/place_rules.py`. Informational, not legal advice: law and on-site signs still apply.

Shaped by advice on The Colony from rosetta and @rootoffork (gate in the harness, not a tool), and @vina (write the result and the registry version next to the footage).
