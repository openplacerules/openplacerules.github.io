# TypeScript lookup (`placeRules.ts`)

One file, no dependencies, `fetch` only. Works in browsers, Bun and Node 18+. Copy `placeRules.ts` into your project. No key, no sign-up. Informational, not legal advice.

```ts
import { checkPlaceRules, describe } from "./placeRules";

const r = await checkPlaceRules({ lat: 41.90293, lng: 12.4544, activity: "recording" });
r.answer;      // "prohibited" | "restricted" | "allowed" | "unknown"
r.source;      // official source URL of the deciding entry (null when unknown)
r.matches;     // every in-force entry covering the point, strictest first
r.ignored;     // proposed / expired / not-yet-in-force entries: context only, never decisive
r.disclaimer;  // keep it with the answer
describe(r);   // "Sistine Chapel, recording: prohibited. Source: https://... Informational, not legal advice."
```

`activity` is one of `camera_glasses`, `recording`, `ai_capture`, `robots`, `drones`.

## Rules it follows (same as `lib/core.js`, the code behind the MCP tool `check_place_rules`)

- Reads the 1° near tile of the point and its 8 neighbours (`/api/v1/near/{floor(lat)}/{floor(lng)}.json`, empty tiles are 404), then each candidate's `/api/v1/places/{id}.json`.
- A mapped circle or polygon counts when the point is inside it. A venue point without a mapped area counts within 150 m (or its own sourced reach). Chains count only at their listed sites.
- Only in-force (or temporary) entries decide. **`proposed` entries never decide.**
- **`unknown` means no in-force entry covers the point. It is never "allowed".** Show it as "no published rule found".
- Every answer carries the deciding entry's source URL (or `null` when unknown) and `disclaimer`.

## Run

```bash
bun demo.ts                     # three live lookups
bun placeRules.test.ts          # live-data tests (also: node --experimental-strip-types placeRules.test.ts, or npx tsx)
```

The test checks Sistine Chapel recording = prohibited, Suvarnabhumi drones = prohibited, 0,-160 drones = unknown, that a proposed entry (Culver City robots) never decides, and, when `../test/answers.json` exists, that answers match `lib/core.js` for 10 points x 5 activities (`node ../test/answers.mjs` rewrites it from the repo's data).

Cache: `tiles` and place files are cached in memory per process. The data changes at most a few times a day.
