# Place Rules Check (Omi chat tool)

An Omi app with one chat tool, `check_place_rules`. A user asks "can I record here?", "are camera glasses allowed here?" or "can I fly a drone here?". Omi calls this tool with the user's shared location, and the tool answers from the published, sourced rules in [OpenPlaceRules](https://openplacerules.org/developers/) and passes on the official source link. Information only, not legal advice.

## Features

- One tool, `check_place_rules`, optional `activity` (`camera_glasses`, `recording`, `ai_capture`, `robots`, `drones`). With none, it checks recording, camera glasses and AI capture together.
- Uses the `geolocation` Omi sends with the call. Optional `latitude` and `longitude` override it.
- Every answer has the source URL of the rule and "informational, not legal advice".
- **"No published rule found" is never reported as allowed.** Rules that are only proposed are listed as proposed and never decide an answer. If there is no location, the tool says so instead of guessing.
- No key, no database, no OAuth, no accounts: the OpenPlaceRules API is public static JSON.

## How it works

Omi reads the chat-tools manifest at `/.well-known/omi-tools.json`. On a tool call it POSTs `{uid, app_id, tool_name, geolocation?, ...params}` to `/api/check_place_rules` and shows the `result` string. `main.py` (FastAPI) serves both; `place_rules.py` (standard library, a copy of [`../../python/place_rules.py`](../../python/place_rules.py)) reads the near tile of the point and its neighbours and the place files, with the same rules as the registry's own lookup (`lib/core.js`).

## Setup

Prerequisites: Python 3.9+.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # no secrets needed
uvicorn main:app --port 8080
```

Test (uses the live API; needs `httpx` for FastAPI's test client):

```bash
pip install httpx
python -m unittest test_main -v
```

### Environment variables

| Variable | Description |
| --- | --- |
| `PLACE_RULES_API_BASE` | Optional. Where the static API is read from. Default `https://openplacerules.org/api/v1`. |
| `PORT` | Optional. Port for `uvicorn`. |

## Registering with Omi

Deploy `main.py` anywhere that serves HTTPS (any FastAPI host). In the Omi app: Apps > Create App > capability **External Integration**, set **App Home URL** to your deployment and **Chat Tools Manifest URL** to `https://<your-host>/.well-known/omi-tools.json`. See Omi's [chat tools](https://docs.omi.me/doc/developer/apps/ChatTools) guide. To contribute it to the open-source repo, follow Omi's [Open source your app](https://docs.omi.me/doc/developer/apps/OpenSource) guide (`plugins/place-rules-check/`).

## Usage

In Omi chat: "Can I take photos here?" or "Am I allowed to fly a drone here?". Example answer at the Sistine Chapel:

```
Published rules at 41.90293, 12.45440:
- photos, video and audio recording: PROHIBITED at Sistine Chapel. Forbidden to take photographs or films with any type of equipment; use of mobile phones is forbidden. Source: https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html
- camera glasses: no published rule found here (unknown, which is not the same as allowed).
- AI capture: no published rule found here (unknown, which is not the same as allowed).

If the registry cannot be read, the line says so instead ("could not be checked right now (lookup failed, try again; unknown, which is not the same as allowed)"): `place_rules.py` returns `unknown` with `reason: "lookup_error"` and never reads a failed lookup as "no rule".
Informational, not legal advice or permission. 'No published rule' is not the same as allowed. Local law and signs on site come first.
```

Omi's location is cached for up to 30 minutes and may be approximate; the tool says so when `location_type` is `approximate`.

## License

Code MIT (The OpenPlaceRules contributors). Data ODbL-1.0: credit "OpenPlaceRules" and keep the source links.
