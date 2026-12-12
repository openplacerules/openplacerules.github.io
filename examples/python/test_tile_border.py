#!/usr/bin/env python3
"""Offline tile-border test (examples/test/spec_fixtures/tile-border.json). Run: python3 test_tile_border.py"""
import json
import os
import unittest
from unittest import mock

import place_rules
from test_unknown_reason import BASE, Server

FIX = json.load(open(os.path.join(os.path.dirname(__file__), "..", "test", "spec_fixtures", "tile-border.json")))


class TileBorderTests(unittest.TestCase):
    def test_neither_side_of_the_border_is_allowed(self):
        for case in FIX["cases"]:
            with self.subTest(case["name"]):
                place_rules._cache.clear()
                srv = Server({"index": FIX["index"], "tile": FIX["tile"]})
                p = case["point"]
                with mock.patch("urllib.request.urlopen", srv), mock.patch("time.sleep"):
                    r = place_rules.check_place_rules(p["lat"], p["lng"], FIX["activity"], base_url=BASE)
                x = case["expect"]
                self.assertEqual((r["answer"], r["reason"], r["retryable"]), (x["answer"], x["reason"], x["retryable"]))
                self.assertEqual(r["tile"], case["own_tile"])
                self.assertEqual(srv.tiles(), x["tiles_requested"])
                self.assertNotEqual(r["answer"], "allowed")
                self.assertIsNone(r["source"])


if __name__ == "__main__":
    unittest.main()
