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

- Reads `/api/v1/near/index.json` first, then the 1° near tile of the point and its 8 neighbours that the index lists (`/api/v1/near/{floor(lat)}/{floor(lng)}.json`; empty tiles are 404 and not listed, so never requested), then each candidate's `/api/v1/places/{id}.json`.
- A mapped circle or polygon counts when the point is inside it. A venue point without a mapped area counts within 150 m (or its own sourced reach). Chains count only at their listed sites.
- Only in-force (or temporary) entries decide. **`proposed` entries never decide.**
- **`unknown` means no in-force entry covers the point. It is never "allowed", and it carries a `reason`** (below). Show it as "no published rule found", or "could not check, try again" for `lookup_error`.
- Every answer carries the deciding entry's source URL (or `null` when unknown) and `disclaimer`.

## When the answer is unknown (API 1.4.0)

`unknown` never means allowed, and every unknown now says why in `r.reason` (`null` when the answer is allowed, restricted or prohibited):

| `reason` | Meaning | `retryable` |
|---|---|---|
| `tile_not_listed` | `near/index.json` loaded and does not list the point's tile: the registry has nothing there. `r.index` has the index `version` and `generatedAt`. | `false` |
| `lookup_error` | A file needed could not be read after 3 tries (network, 5xx, bad JSON, a tile the index lists answering 404, or the index itself unreadable). `r.error` says what failed. No exception is thrown. | `true` |
| `no_matching_rule` | The tile loaded and no in-force rule covers the point (proposed and ended entries are in `ignored`). | `false` |

The client reads `near/index.json` first and requests only tiles it lists. If the index cannot be read it requests no tile at all and returns `unknown` with `lookup_error`. Extra result fields: `retryable`, `tile` (the point's own tile), `index` (`null` if unreadable), `error`.

```ts
{ answer: "unknown", reason: "tile_not_listed", retryable: false, tile: "51/-1",
  index: { version: "v1", generatedAt: "2026-12-07T01:02:03.000Z" }, error: null, source: null, /* ... */ }
```

## Run

```bash
bun demo.ts                     # three live lookups
bun unknownReason.test.ts        # offline fixture test: the reason follows the index (also: node --experimental-strip-types unknownReason.test.ts)
bun placeRules.test.ts          # live-data tests (also: node --experimental-strip-types placeRules.test.ts, or npx tsx)
```

The test checks Sistine Chapel recording = prohibited, Suvarnabhumi drones = prohibited, 0,-160 drones = unknown, that a proposed entry (Culver City robots) never decides, and, when `../test/answers.json` exists, that answers match `lib/core.js` for 10 points x 5 activities (`node ../test/answers.mjs` rewrites it from the repo's data).

Cache: `tiles` and place files are cached in memory per process. The data changes at most a few times a day.
