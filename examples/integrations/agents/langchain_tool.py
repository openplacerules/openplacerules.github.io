# pip install langchain-core       (also needs place_rules.py next to this file, see /integrations/)
from langchain_core.tools import tool
from place_rules import check_place_rules, describe

@tool
def place_rules(lat: float, lng: float, activity: str = "recording") -> str:
    """Look up published rules at a location before recording, wearing camera glasses, using AI capture,
    running a robot or flying a drone. activity is one of: camera_glasses, recording, ai_capture, robots, drones.
    'unknown' means no published rule was found; it never means allowed. Not legal advice."""
    return describe(check_place_rules(lat, lng, activity))

if __name__ == "__main__":
    # Call it directly; pass `place_rules` in `tools=[...]` to any LangChain agent or model.bind_tools().
    print(place_rules.invoke({"lat": 13.685833, "lng": 100.748889, "activity": "drones"}))
