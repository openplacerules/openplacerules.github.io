#!/usr/bin/env python3
"""Live-data test. Run: python3 test_place_rules.py   (or: python3 -m unittest test_place_rules)"""
import json
import os
import unittest

from place_rules import check_place_rules


class LiveTests(unittest.TestCase):
    def test_sistine_chapel_recording_prohibited(self):
        r = check_place_rules(41.90293, 12.4544, "recording")
        self.assertEqual(r["answer"], "prohibited")
        self.assertEqual(r["deciding_entry"]["id"], "sistine-chapel")
        self.assertTrue(r["source"].startswith("https://www.museivaticani.va/"))
        self.assertIn("not legal advice", r["disclaimer"].lower())

    def test_suvarnabhumi_drones_prohibited(self):
        r = check_place_rules(13.685833, 100.748889, "drones")
        self.assertEqual(r["answer"], "prohibited")
        self.assertTrue(r["source"].startswith("https://"))

    def test_unknown_is_not_allowed(self):
        r = check_place_rules(0, -160, "drones")
        self.assertEqual(r["answer"], "unknown")
        self.assertIsNone(r["source"])
        self.assertIn("does not mean allowed", r["explanation"].lower())

    def test_proposed_never_decides(self):
        r = check_place_rules(34.02112, -118.39647, "robots")
        self.assertFalse(any(m["state"] == "proposed" for m in r["matches"]))
        self.assertTrue(any(m["id"] == "culver-city-sidewalk-delivery-robot-pilot" and m["state"] == "proposed" for m in r["ignored"]))
        self.assertNotEqual((r["deciding_entry"] or {}).get("id"), "culver-city-sidewalk-delivery-robot-pilot")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            check_place_rules(91, 0)
        with self.assertRaises(ValueError):
            check_place_rules(0, 0, "nope")

    def test_parity_with_core_js(self):
        """Compare with the registry's own lookup (lib/core.js), reference file written by examples/test/answers.mjs."""
        path = os.path.join(os.path.dirname(__file__), "..", "test", "answers.json")
        if not os.path.exists(path):
            self.skipTest("examples/test/answers.json not found")
        with open(path) as fh:
            answers = json.load(fh)
        for name, rows in answers.items():
            for x in rows:
                with self.subTest(point=name, activity=x["activity"]):
                    r = check_place_rules(x["lat"], x["lng"], x["activity"])
                    got = (r["answer"], (r["deciding_entry"] or {}).get("id"), r["source"])
                    self.assertEqual(got, (x["answer"], x["id"], x["source"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)


class RetryTests(unittest.TestCase):
    """Transient 5xx and network errors are retried 3 times (0.5s, then 1.5s)."""

    def setUp(self):
        import place_rules
        place_rules._cache.clear()

    def _patch(self, urlopen):
        from unittest import mock
        import place_rules
        ctx = mock.patch("urllib.request.urlopen", urlopen)
        sleep = mock.patch("time.sleep")
        return ctx, sleep

    def test_retries_503_then_succeeds(self):
        import io
        import urllib.error
        import place_rules
        from unittest import mock

        n = {"i": 0}

        def urlopen(req, timeout=None):
            n["i"] += 1
            if n["i"] < 3:
                raise urllib.error.HTTPError("http://example/x", 503, "Unavailable", {}, None)
            class R:
                def __enter__(self):
                    return io.BytesIO(b'{"ok": 1}')
                def __exit__(self, *a):
                    return False
            return R()

        with mock.patch("urllib.request.urlopen", urlopen), mock.patch("time.sleep") as sl:
            self.assertEqual(place_rules._get("http://example/x"), {"ok": 1})
        self.assertEqual(n["i"], 3)
        self.assertEqual([c.args[0] for c in sl.call_args_list], [0.5, 1.5])

    def test_404_is_none_without_retry(self):
        import urllib.error
        import place_rules
        from unittest import mock
        n = {"i": 0}

        def urlopen(req, timeout=None):
            n["i"] += 1
            raise urllib.error.HTTPError("http://example/missing", 404, "Not Found", {}, None)

        with mock.patch("urllib.request.urlopen", urlopen), mock.patch("time.sleep") as sl:
            self.assertIsNone(place_rules._get("http://example/missing"))
        self.assertEqual(n["i"], 1)
        sl.assert_not_called()

    def test_400_raises_without_retry(self):
        import urllib.error
        import place_rules
        from unittest import mock
        n = {"i": 0}

        def urlopen(req, timeout=None):
            n["i"] += 1
            raise urllib.error.HTTPError("http://example/bad", 400, "Bad Request", {}, None)

        with mock.patch("urllib.request.urlopen", urlopen), mock.patch("time.sleep") as sl:
            with self.assertRaises(urllib.error.HTTPError) as cm:
                place_rules._get("http://example/bad")
        self.assertEqual(cm.exception.code, 400)
        self.assertEqual(n["i"], 1)
        sl.assert_not_called()

    def test_network_error_exhausted(self):
        import urllib.error
        import place_rules
        from unittest import mock
        n = {"i": 0}

        def urlopen(req, timeout=None):
            n["i"] += 1
            raise urllib.error.URLError("timed out")

        with mock.patch("urllib.request.urlopen", urlopen), mock.patch("time.sleep") as sl:
            with self.assertRaises(urllib.error.URLError):
                place_rules._get("http://example/x")
        self.assertEqual(n["i"], 3)
        self.assertEqual([c.args[0] for c in sl.call_args_list], [0.5, 1.5])
