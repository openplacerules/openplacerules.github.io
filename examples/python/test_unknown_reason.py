#!/usr/bin/env python3
"""Offline fixture test: every unknown carries a reason. Run: python3 test_unknown_reason.py

Same coordinate, same HTTP 404 tile response in every case, only the near index changes
(examples/test/unknown_reason_fixtures.json is shared with the TypeScript, Kotlin and Swift tests).
"""
import io
import json
import os
import unittest
import urllib.error
from unittest import mock

import place_rules

FIX = json.load(open(os.path.join(os.path.dirname(__file__), "..", "test", "unknown_reason_fixtures.json")))
BASE = "https://example.test/api/v1"


def _resp(spec):
    """(status, bytes) for a fixture response."""
    if "raw" in spec:
        return spec["status"], spec["raw"].encode()
    return spec["status"], json.dumps(spec.get("body", {})).encode()


class Server:
    """A fake urlopen: index per case, the tile per case (default 404), nothing else exists. Records every URL."""

    def __init__(self, case):
        self.case, self.requests = case, []

    def __call__(self, req, timeout=None):
        url = req.full_url
        self.requests.append(url)
        path = url[len(BASE):]
        if path == "/near/index.json":
            spec = self.case["index"]
        elif path.startswith("/near/") and path.endswith(".json"):
            spec = self.case.get("tile", FIX["tile_404"])
        else:
            spec = {"status": 404}
        status, body = _resp(spec)
        if status != 200:
            raise urllib.error.HTTPError(url, status, "x", {}, None)

        class R:
            def __enter__(self_):
                return io.BytesIO(body)

            def __exit__(self_, *a):
                return False
        return R()

    def tiles(self):
        return sorted(u[len(BASE) + len("/near/"):-len(".json")] for u in self.requests if u != BASE + "/near/index.json")


class UnknownReasonTests(unittest.TestCase):
    def setUp(self):
        place_rules._cache.clear()

    def run_case(self, case):
        srv = Server(case)
        with mock.patch("urllib.request.urlopen", srv), mock.patch("time.sleep"):
            p = FIX["point"]
            r = place_rules.check_place_rules(p["lat"], p["lng"], FIX["activity"], base_url=BASE)
        return r, srv

    def test_cases(self):
        for case in FIX["cases"]:
            with self.subTest(case["name"]):
                place_rules._cache.clear()
                r, srv = self.run_case(case)
                x = case["expect"]
                self.assertEqual(r["answer"], x["answer"])
                self.assertEqual(r["reason"], x["reason"])
                self.assertEqual(r["retryable"], x["retryable"])
                self.assertEqual(srv.tiles(), x["tiles_requested"], "tiles requested")
                self.assertEqual((r["index"] or {}).get("version"), x["index_version"])
                self.assertEqual((r["index"] or {}).get("generated_at"), x["index_generated_at"])
                self.assertEqual(r["tile"], FIX["own_tile"])
                self.assertIsNone(r["source"])
                self.assertIsNone(r["deciding_entry"])
                self.assertIn("does not mean allowed", r["explanation"].lower())
                self.assertIn("not legal advice", r["disclaimer"].lower())
                if x["reason"] == "lookup_error":
                    self.assertTrue(r["error"])
                else:
                    self.assertIsNone(r["error"])

    def test_reason_changes_only_with_the_index(self):
        reasons = []
        for case in FIX["cases"][:2]:  # same 404 tile response, index lists the tile / does not
            place_rules._cache.clear()
            reasons.append(self.run_case(case)[0]["reason"])
        self.assertEqual(reasons, ["lookup_error", "tile_not_listed"])

    def test_unreadable_index_is_retried_then_no_tile_is_requested(self):
        case = next(c for c in FIX["cases"] if c["name"].endswith("HTTP 503 on every try"))
        r, srv = self.run_case(case)
        self.assertEqual(srv.requests, [BASE + "/near/index.json"] * 3)  # 3 tries, then nothing else
        self.assertEqual(r["reason"], "lookup_error")

    def test_failures_are_not_cached(self):
        bad = next(c for c in FIX["cases"] if c["name"].endswith("HTTP 404"))
        good = FIX["cases"][1]
        self.assertEqual(self.run_case(bad)[0]["reason"], "lookup_error")
        self.assertEqual(self.run_case(good)[0]["reason"], "tile_not_listed")  # not a cached failure

    def test_network_errors_do_not_raise(self):
        def boom(req, timeout=None):
            raise urllib.error.URLError("no route")
        with mock.patch("urllib.request.urlopen", boom), mock.patch("time.sleep"):
            r = place_rules.check_place_rules(51.5, -0.1, "recording", base_url=BASE)
        self.assertEqual((r["answer"], r["reason"], r["retryable"]), ("unknown", "lookup_error", True))

    def test_describe_says_retry_for_lookup_error(self):
        r, _ = self.run_case(FIX["cases"][2])
        self.assertIn("retry", place_rules.describe(r).lower())
        self.assertIn("not the same as allowed", place_rules.describe(r))

    def test_decided_answers_have_no_reason(self):
        place = {"id": "x", "name": "X", "kind": "venue", "scope": "venue", "rules": {"recording": "prohibited"}, "status": "in_force",
                 "location": {"lat": 51.5, "lng": -0.1}, "source": {"url": "https://example.test/rule"}, "summary": "No filming."}
        tile = {"places": [{"id": "x", "rules": {"recording": "prohibited"}}]}

        def urlopen(req, timeout=None):
            url = req.full_url[len(BASE):]
            body = {"/near/index.json": {"version": "v1", "generated_at": "t", "tiles": ["51/-1"]}, "/near/51/-1.json": tile,
                    "/places/x.json": {"place": place}}.get(url)
            if body is None:
                raise urllib.error.HTTPError(req.full_url, 404, "x", {}, None)

            class R:
                def __enter__(self_):
                    return io.BytesIO(json.dumps(body).encode())

                def __exit__(self_, *a):
                    return False
            return R()
        with mock.patch("urllib.request.urlopen", urlopen):
            r = place_rules.check_place_rules(51.5, -0.1, "recording", base_url=BASE)
        self.assertEqual((r["answer"], r["reason"], r["retryable"]), ("prohibited", None, False))

    def test_a_missing_place_file_is_a_lookup_error_not_a_skip(self):
        tile = {"places": [{"id": "gone", "rules": {"recording": "prohibited"}}]}

        def urlopen(req, timeout=None):
            url = req.full_url[len(BASE):]
            body = {"/near/index.json": {"version": "v1", "generated_at": "t", "tiles": ["51/-1"]}, "/near/51/-1.json": tile}.get(url)
            if body is None:
                raise urllib.error.HTTPError(req.full_url, 404, "x", {}, None)

            class R:
                def __enter__(self_):
                    return io.BytesIO(json.dumps(body).encode())

                def __exit__(self_, *a):
                    return False
            return R()
        with mock.patch("urllib.request.urlopen", urlopen):
            r = place_rules.check_place_rules(51.5, -0.1, "recording", base_url=BASE)
        self.assertEqual((r["answer"], r["reason"]), ("unknown", "lookup_error"))
        self.assertIn("places/gone.json", r["error"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
