#!/usr/bin/env python3
"""Gate, not suggestion: a pre-action check that runs in your harness, not as a tool the model chooses to call.

Why: a lookup the model calls when it already expects a yes is a suggestion. A gate sits between the model and the
action. The model cannot skip it, cannot argue with it, and only sees its result. Pattern from advice on The Colony
(rosetta and @rootoffork: gate in the harness; @vina: record the result and the registry version next to the footage).

Rules this file enforces, whatever the lookup says:
  - only the answer "allowed" lets the action run. "unknown" (no sourced rule found, tile not listed, lookup error),
    anything unexpected, and any exception all HOLD. "unknown" is never "allowed". A hold means: keep it on the device,
    ask the wearer or operator, transmit nothing.
  - "prohibited" STOPS. "restricted" HOLDS for a person to decide.
  - every decision is written to an append-only JSON Lines ledger with the answer, reason, source and registry index
    version, so a later reader can see which version of the registry applied.

Standard library only, plus examples/python/place_rules.py. Informational, not legal advice: law and on-site signs
still apply, and "allowed" only means a sourced rule in the registry allows it.
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python"))
from place_rules import check_place_rules  # noqa: E402

PROCEED, HOLD, STOP = "proceed", "hold", "stop"
HOLD_MEANS = "keep on the device, ask the wearer or operator, transmit nothing"


def decide(lat, lng, activity="recording", check=check_place_rules, now=None):
    """Return a decision dict. Never raises: any failure is a HOLD with reason lookup_error."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = {"checked_at": now.isoformat(), "activity": activity, "lat": lat, "lng": lng,
           "answer": "unknown", "reason": "lookup_error", "retryable": True,
           "registry_index": None, "source": None, "gate": "gate.py/1"}
    try:
        r = check(lat, lng, activity)
        answer = r.get("answer") if isinstance(r, dict) else None
        if isinstance(r, dict) and not isinstance(answer, str):
            out["unrecognised_answer"] = repr(answer)[:200]  # record the stranger verbatim before holding
        out.update(answer=answer if isinstance(answer, str) else "unknown",
                   reason=r.get("reason"), retryable=bool(r.get("retryable")),
                   registry_index=r.get("index"), source=r.get("source"))
    except ValueError as e:  # bad coordinates or activity: a caller bug, still never a go-ahead
        out.update(reason="bad_input", retryable=False, error=str(e))
    except Exception as e:  # network, parse, anything: fail closed
        out.update(error=type(e).__name__ + ": " + str(e)[:200])
    if out["answer"] == "allowed":
        out["decision"], out["reason"] = PROCEED, None
    elif out["answer"] == "prohibited":
        out["decision"] = STOP
    else:
        if out["answer"] not in ("unknown", "restricted"):
            # an unexpected value is not an answer: keep it verbatim in the record, then hold
            out["unrecognised_answer"] = out["answer"][:200]
            out.update(answer="unknown", reason="lookup_error")
        out["decision"] = HOLD
        out["hold_means"] = HOLD_MEANS
        if out["answer"] == "unknown" and out["reason"] == "no_matching_rule":
            out["note"] = "No sourced rule found. This is not permission: rules may still apply."
    return out


def write_ledger(path, decision):
    """Append one line. Put the file where the wearer cannot rewrite it; this function only shows the shape."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(decision, sort_keys=True) + "\n")


def guarded(action, lat, lng, activity="recording", ledger=None, check=check_place_rules):
    """Run `action()` only if the gate says proceed. The decision is returned (and logged) either way."""
    d = decide(lat, lng, activity, check=check)
    if ledger:
        write_ledger(ledger, d)
    if d["decision"] == PROCEED:
        d["result"] = action()
    return d


if __name__ == "__main__":
    lat, lng = float(sys.argv[1]), float(sys.argv[2])
    act = sys.argv[3] if len(sys.argv) > 3 else "recording"
    print(json.dumps(guarded(lambda: "action would run here", lat, lng, act), indent=2))
