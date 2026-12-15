#!/usr/bin/env python3
"""Offline test for the gate. Run: python3 test_gate.py. The lookup is faked: the gate's rules are what is tested."""
import json
import os
import tempfile
import unittest

import gate

IDX = {"version": "v1", "generated_at": "2026-12-12T01:02:03.000Z"}


def fake(**kw):
    base = {"answer": "unknown", "reason": None, "retryable": False, "index": IDX, "source": None}
    base.update(kw)
    return lambda lat, lng, act: base


def boom(exc):
    def f(lat, lng, act):
        raise exc
    return f


class GateTests(unittest.TestCase):
    def run_gate(self, check, activity="drones"):
        calls = []
        d = gate.guarded(lambda: calls.append(1) or "done", 51.5, -0.1, activity, check=check)
        return d, calls

    def test_allowed_proceeds_once(self):
        d, calls = self.run_gate(fake(answer="allowed", source="https://example.test/rule"))
        self.assertEqual((d["decision"], d["result"], len(calls)), ("proceed", "done", 1))

    def test_prohibited_stops(self):
        d, calls = self.run_gate(fake(answer="prohibited", source="https://example.test/rule"))
        self.assertEqual((d["decision"], calls), ("stop", []))

    def test_restricted_holds_for_a_person(self):
        d, calls = self.run_gate(fake(answer="restricted"))
        self.assertEqual((d["decision"], calls), ("hold", []))

    def test_every_unknown_reason_holds(self):
        for reason, retry in (("no_matching_rule", False), ("tile_not_listed", False), ("lookup_error", True)):
            d, calls = self.run_gate(fake(answer="unknown", reason=reason, retryable=retry))
            self.assertEqual((d["decision"], d["reason"], d["retryable"], calls), ("hold", reason, retry, []), reason)
            self.assertIn("transmit nothing", d["hold_means"])

    def test_no_matching_rule_says_not_permission(self):
        d, _ = self.run_gate(fake(answer="unknown", reason="no_matching_rule"))
        self.assertIn("not permission", d["note"])

    def test_failures_fail_closed(self):
        for check in (boom(OSError("network down")), boom(RuntimeError("bad json")), boom(ValueError("bad coords"))):
            d, calls = self.run_gate(check)
            self.assertEqual((d["decision"], calls), ("hold", []))
        self.assertTrue(self.run_gate(boom(OSError("x")))[0]["retryable"])
        self.assertFalse(self.run_gate(boom(ValueError("x")))[0]["retryable"])

    def test_unexpected_answer_is_not_a_go_ahead(self):
        for weird in ("maybe", None, "ALLOWED", 1, ""):
            d, calls = self.run_gate(fake(answer=weird))
            self.assertEqual((d["decision"], calls), ("hold", []), repr(weird))

    def test_unexpected_answer_is_recorded_verbatim_before_holding(self):
        for weird, seen in (("maybe", "maybe"), ("ALLOWED", "ALLOWED"), (1, "1"), (None, "None")):
            d, _ = self.run_gate(fake(answer=weird))
            self.assertEqual((d["decision"], d["answer"], d["unrecognised_answer"]), ("hold", "unknown", seen), repr(weird))
        d, _ = self.run_gate(fake(answer="allowed"))
        self.assertNotIn("unrecognised_answer", d)

    def test_an_allowed_answer_that_arrives_with_garbage_is_still_checked_exactly(self):
        d, calls = self.run_gate(lambda a, b, c: ["allowed"])
        self.assertEqual((d["decision"], calls), ("hold", []))

    def test_ledger_has_answer_reason_and_registry_version(self):
        with tempfile.TemporaryDirectory() as t:
            path = os.path.join(t, "gate.jsonl")
            gate.guarded(lambda: 1, 51.5, -0.1, "drones", ledger=path, check=fake(answer="unknown", reason="no_matching_rule"))
            gate.guarded(lambda: 1, 51.5, -0.1, "drones", ledger=path, check=fake(answer="allowed"))
            with open(path) as fh:
                rows = [json.loads(x) for x in fh]
        self.assertEqual([r["decision"] for r in rows], ["hold", "proceed"])
        self.assertEqual(rows[0]["registry_index"], IDX)
        self.assertEqual(rows[0]["reason"], "no_matching_rule")


if __name__ == "__main__":
    unittest.main()
