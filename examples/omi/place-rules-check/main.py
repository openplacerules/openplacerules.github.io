"""Place Rules Check: an Omi chat tool that answers "may I record / use camera glasses / fly a drone here?" from the
published, sourced rules in OpenPlaceRules (https://openplacerules.org). Information only, not legal advice.

Run:  uvicorn main:app --port 8080     (see README.md for registering it in the Omi app)
Test: python -m unittest test_main -v
"""
import os
from typing import Any, Dict, List, Optional

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from place_rules import ACTIVITIES, check_place_rules

app = FastAPI(title="OpenPlaceRules: Place Rules Check for Omi")

BASE_URL = os.environ.get("PLACE_RULES_API_BASE", "https://openplacerules.org/api/v1")
# With no activity given, check what a wearable that listens and sees touches.
DEFAULT_ACTIVITIES = ["recording", "camera_glasses", "ai_capture"]
LABEL = {"camera_glasses": "camera glasses", "recording": "photos, video and audio recording", "ai_capture": "AI capture",
         "robots": "robots", "drones": "drones"}
NOTICE = ("Informational, not legal advice or permission. 'No published rule' is not the same as allowed. "
          "Local law and signs on site come first.")


@app.get("/.well-known/omi-tools.json")
def manifest() -> Dict[str, Any]:
    """Chat tools manifest. Omi reads it from the 'Chat Tools Manifest URL' field of the app."""
    return {"tools": [{
        "name": "check_place_rules",
        "description": (
            "Look up the published rules of the place the user is at (or at given coordinates) for recording, camera glasses, "
            "AI capture, drones or robots, with the official source link. Use it when the user asks whether they may record, "
            "take photos or video, wear camera glasses, use AI capture, fly a drone or run a robot here, or asks what the rules "
            "are where they are. Always pass on the source link and say it is informational, not legal advice."),
        "endpoint": "/api/check_place_rules",
        "method": "POST",
        "parameters": {
            "properties": {
                "activity": {"type": "string", "enum": list(ACTIVITIES),
                             "description": "What the user wants to do. Leave out to check recording, camera glasses and AI capture together."},
                "latitude": {"type": "number", "description": "Only if the user names coordinates. Otherwise the user's shared location is used."},
                "longitude": {"type": "number", "description": "Only if the user names coordinates."},
            },
            "required": [],
        },
        "auth_required": False,
        "status_message": "Checking the published rules for this place...",
    }]}


def _line(r: Dict[str, Any]) -> str:
    what = LABEL[r["query"]["activity"]]
    if r["answer"] == "unknown":
        if r.get("reason") == "lookup_error":  # the registry could not be read: say so, never "no rule"
            return f"- {what}: could not be checked right now (lookup failed, try again; unknown, which is not the same as allowed)."
        return f"- {what}: no published rule found here (unknown, which is not the same as allowed)."
    e = r["deciding_entry"]
    summary = (e.get("summary") or "").strip()
    if len(summary) > 280:
        summary = summary[:277].rstrip() + "..."
    return f"- {what}: {r['answer'].upper()} at {e['name']}. {summary} Source: {r['source']}"


def _answer(lat: float, lng: float, activities: List[str], location_type: Optional[str]) -> str:
    rows = [check_place_rules(lat, lng, a, base_url=BASE_URL) for a in activities]
    out = [f"Published rules at {lat:.5f}, {lng:.5f}:"] + [_line(r) for r in rows]
    ignored = [m for r in rows for m in r["ignored"] if m["state"] == "proposed"]
    if ignored:
        out.append("Proposed, not in force (not decided on): " + "; ".join(sorted({m["name"] for m in ignored})) + ".")
    if location_type == "approximate":
        out.append("Your location is approximate (cached for up to 30 minutes), so check the signs on site.")
    out.append(NOTICE)
    return "\n".join(out)


@app.post("/api/check_place_rules")
def check_tool(data: Dict[str, Any]):
    """Omi sends {uid, app_id, tool_name, geolocation?, ...params}. Reply with {"result": str} or {"error": str}."""
    activity = data.get("activity")
    if activity and activity not in ACTIVITIES:
        return JSONResponse({"error": "activity must be one of: " + ", ".join(ACTIVITIES)}, status_code=400)
    geo = data.get("geolocation") or {}
    lat = data.get("latitude", geo.get("latitude"))
    lng = data.get("longitude", geo.get("longitude"))
    if lat is None or lng is None:
        return JSONResponse({"error": "I do not have a location. Share your location with Omi, or give coordinates, and I will check the published rules. Without a location I cannot say anything, and silence is not the same as allowed."}, status_code=400)
    try:
        return {"result": _answer(float(lat), float(lng), [activity] if activity else DEFAULT_ACTIVITIES, geo.get("location_type"))}
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    except Exception:
        return JSONResponse({"error": "The OpenPlaceRules service could not be reached. No answer is not the same as allowed; check the signs on site."}, status_code=502)


@app.get("/")
def home() -> Dict[str, str]:
    return {"app": "Place Rules Check", "manifest": "/.well-known/omi-tools.json", "data": "https://openplacerules.org/developers/", "notice": NOTICE}
