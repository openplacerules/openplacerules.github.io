"""Run: pip install -r requirements.txt httpx && python -m unittest test_main -v   (uses the live OpenPlaceRules API)"""
import unittest

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def call(**body):
    return client.post("/api/check_place_rules", json={"uid": "u", "app_id": "a", "tool_name": "check_place_rules", **body})


class Tests(unittest.TestCase):
    def test_manifest(self):
        t = client.get("/.well-known/omi-tools.json").json()["tools"][0]
        self.assertEqual(t["name"], "check_place_rules")
        self.assertEqual(t["endpoint"], "/api/check_place_rules")
        self.assertIn("drones", t["parameters"]["properties"]["activity"]["enum"])
        self.assertFalse(t["auth_required"])

    def test_sistine_chapel_from_omi_geolocation(self):
        r = call(activity="recording", geolocation={"latitude": 41.90293, "longitude": 12.4544, "location_type": "approximate"})
        self.assertEqual(r.status_code, 200)
        text = r.json()["result"]
        self.assertIn("PROHIBITED", text)
        self.assertIn("https://www.museivaticani.va/", text)
        self.assertIn("not legal advice", text.lower())
        self.assertIn("approximate", text)

    def test_default_checks_three_activities(self):
        text = call(latitude=41.90293, longitude=12.4544).json()["result"]
        self.assertEqual(sum(1 for l in text.splitlines() if l.startswith("- ")), 3)

    def test_suvarnabhumi_drones(self):
        text = call(activity="drones", latitude=13.685833, longitude=100.748889).json()["result"]
        self.assertIn("PROHIBITED", text)
        self.assertIn("Source: https://", text)

    def test_unknown_is_not_allowed(self):
        text = call(activity="drones", latitude=0, longitude=-160).json()["result"]
        self.assertIn("no published rule", text)
        self.assertIn("not the same as allowed", text)
        self.assertNotIn("ALLOWED", text)

    def test_no_location(self):
        r = call(activity="drones")
        self.assertEqual(r.status_code, 400)
        self.assertIn("error", r.json())

    def test_bad_activity(self):
        self.assertEqual(call(activity="nope", latitude=1, longitude=1).status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)


class OfflineTests(unittest.TestCase):
    def test_failed_lookup_is_not_reported_as_no_rule(self):
        from unittest import mock
        import urllib.error
        import place_rules
        place_rules._cache.clear()
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError("offline")), mock.patch("time.sleep"):
            text = call(activity="drones", latitude=0, longitude=-160).json()["result"]
        self.assertIn("could not be checked", text)
        self.assertIn("not the same as allowed", text)
        self.assertNotIn("no published rule", text)
        self.assertNotIn("ALLOWED", text)
        place_rules._cache.clear()
