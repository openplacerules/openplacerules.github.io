"""Run: python3 test_place_check.py   (live OpenPlaceRules data; no glasses and no brilliant-ble needed)"""
import asyncio
import unittest

import place_check as pc


class FakeBle:
    def __init__(self):
        self.sent = []

    async def send_lua(self, s, await_print=False):
        self.sent.append((s, await_print))


def run(coro):
    return asyncio.run(coro)


class Tests(unittest.TestCase):
    def test_sistine_chapel(self):
        ble = FakeBle()
        r = run(pc.heads_up(ble, 41.90293, 12.4544, "recording"))
        self.assertEqual(r["answer"], "prohibited")
        self.assertTrue(r["source"].startswith("https://www.museivaticani.va/"))
        lua, awaited = ble.sent[0]
        self.assertTrue(awaited)
        self.assertIn("PROHIBITED", lua)
        self.assertIn("not legal advice", lua)
        self.assertIn("frame.display.show()", lua)
        self.assertTrue(lua.isascii())

    def test_lines_fit_the_display(self):
        for lat, lng, act in [(41.90293, 12.4544, "recording"), (13.685833, 100.748889, "drones"), (0, -160, "drones")]:
            lines = pc.heads_up_lines(pc.check_place_rules(lat, lng, act))
            self.assertLessEqual(len(lines), pc.MAX_LINES)
            self.assertTrue(all(len(l) <= pc.LINE_CHARS for l in lines), lines)

    def test_suvarnabhumi_drones(self):
        self.assertEqual(run(pc.heads_up(None, 13.685833, 100.748889, "drones"))["answer"], "prohibited")

    def test_unknown_is_not_allowed(self):
        r = run(pc.heads_up(None, 0, -160, "drones"))
        self.assertEqual(r["answer"], "unknown")
        text = " ".join(pc.heads_up_lines(r))
        self.assertIn("NO RULE FOUND", text)
        self.assertIn("not the same as allowed", text)

    def test_failed_lookup_is_not_shown_as_no_rule(self):
        from unittest import mock
        import urllib.error
        import place_rules
        place_rules._cache.clear()
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError("offline")), mock.patch("time.sleep"):
            r = run(pc.heads_up(None, 0, -160, "drones"))
        place_rules._cache.clear()
        self.assertEqual((r["answer"], r["reason"]), ("unknown", "lookup_error"))
        lines = pc.heads_up_lines(r)
        text = " ".join(lines)
        self.assertIn("LOOKUP FAILED", text)
        self.assertNotIn("NO RULE FOUND", text)
        self.assertIn("allowed", text)
        self.assertLessEqual(len(lines), pc.MAX_LINES)
        self.assertTrue(all(len(l) <= pc.LINE_CHARS for l in lines), lines)

    def test_lua_escaping(self):
        self.assertIn('say \\"hi\\"', pc.lua_for(['say "hi"']))
        self.assertTrue(pc.ascii_text("Café Zürich").isascii())


if __name__ == "__main__":
    unittest.main(verbosity=2)
