# OpenPlaceRules

[![openplacerules/openplacerules.github.io MCP server](https://glama.ai/mcp/servers/openplacerules/openplacerules.github.io/badges/score.svg)](https://glama.ai/mcp/servers/openplacerules/openplacerules.github.io)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-openplacerules-openplacerules-github-io-a115e809/badge.svg)](https://www.tensorblock.co/mcp/servers/github-openplacerules-openplacerules-github-io-a115e809)


Live site: **https://openplacerules.org**. [https://openplacerules.github.io](https://openplacerules.github.io) and **https://openplacerules.com** redirect there (see `docs/custom-domain.md`). Spec file path stays `/.well-known/place-rules.json`, spec id `place-rules/0.1`.

**Launch summary.** Camera glasses, AI assistants, delivery robots and drones are arriving faster than the rules for using them.
Courts, schools, pools, gyms, theatres, museums, parks and cities are already writing those rules, but only as PDFs, signs and news stories that no device can read.
OpenPlaceRules is an open, robots.txt-style file (`/.well-known/place-rules.json`) where any place can publish whether
camera glasses, recording, AI capture, robots and drones are **allowed / restricted / prohibited**, by zone and time.
Owners prove they control the place with a meta tag or a DNS record. Alongside the file there is a free public registry, a map, and an API and MCP server that AI agents and devices can ask:
*"Can I record here?"* <!-- stats:intro -->The registry is seeded with 1,274 real rules taken from public sources (49 jurisdictions incl. the EU; 1,270 from official sources; live figures in [stats.json](https://openplacerules.org/data/stats.json)).<!-- /stats -->

> Every seed entry is **reported, unverified by owner** and links to its source; owner-verified files override them. Not legal advice.

## What's new in v0.2
* **Owner verification + "claim your place"** (`lib/verify.js`, `web/claim.html`, `POST /api/claims`, `POST /api/claims/:id/verify`):
  the owner proves domain control with the `verification.token` in `/.well-known/place-rules.json`, a `<meta name="place-rules-verification">` tag,
  or DNS TXT `_place-rules.<domain>`. Owner-verified entries override reported ones (the reported entry gets `superseded_by`). If the owner file later
  becomes unreachable the owner entry is marked stale and the answer is "unknown" rather than a guess (SPEC §7.1).
* **Crawler / refresher** (`scripts/crawl.js`): fetches owner files for domains in `data/crawl-domains.txt`, validates them, updates owner records,
  re-checks every source link (`data/link_check.json`), and writes `data/refresh-report.md` flagging expired, expiring (30 days), temporary,
  not-yet-in-force, review-due and broken-link entries. Its first real run caught Punjab's 30-day ban expiring; the 30-day extension was then verified and recorded.
* **Wikidata ids** (optional `wikidata`, e.g. `Q421084`): set on entries for real named places and jurisdictions where the name, country and coordinates agree, so tools that follow OpenStreetMap's `wikidata` tag can find the rules. Never on temporary airspace or events. Suggested by Matt Whilden (OpenStreetMap US board). Wikidata data is CC0; `scripts/wikidata_link.py` shows how matches are made and `data/wikidata-link-report.json` lists what was linked or skipped.
* **Lifecycle fields**: `effective_from`, `expires`, `temporary`, `lifecycle_note`. Only in-force/temporary entries decide `check`.
* **Submissions** (`web/submit.html` → `POST /api/submissions` → `data/moderation/queue.jsonl`), moderated with `node scripts/moderate.js list|approve|reject`.
* **Geometry**: circle (`radius_m`) and GeoJSON Polygon/MultiPolygon in the spec, schema, `check` API and map (67 entries; jurisdiction boundaries from OpenStreetMap).
* **Seed 55 → 151**: Thailand (palaces, national parks, airports), Japan, Singapore, Hong Kong, Korea, Cambodia, India, Malaysia; 25 US state delivery-robot laws with boundaries; more drone and AI-capture rules.
* **Static edition** (`node scripts/build_static.js` → `dist/`): API-free site for free static hosting; the map runs `check()` in the browser.
* **Tests** for core, validator, verifier (mock HTTP + mock DNS), crawler, API (full claim flow), MCP, static build, plus a Python jsonschema cross-check.
* **Licences**: code MIT, spec CC-BY-4.0, data ODbL 1.0 (required by the OSM-derived boundaries); copyright © 2026 The OpenPlaceRules contributors. See `LICENSE`, `licenses/`, `data/ATTRIBUTION.md`.

## v0.4: growth layer (2026-11-22)
* `npm run site` = `build_static.js` + `build_growth.js` + `render_share_cards.js`, all into `dist/`.
* One indexable page per place (`/p/<id>/`: the search question as the title, the answer, the source, JSON-LD, a share card, LINE/X/WhatsApp share, badge, embed), 33 jurisdiction pages (`/c/<cc>/`), `/places/`, `/stats/`, `/changes/` + Atom `changes.xml`, `/recent/` + Atom `/feed.xml`, RSS `/rss.xml` and JSON `/recent.json`.
* Venue tools: `/new/` (place-rules.json generator with templates and validation), `/sign.html` (printable A4/A5/sticker door sign, EN/TH/NL, QR), static `/claim.html` and `/submit.html` (pre-filled GitHub issue), badges in `/badge/`, `/embed.js` widget.
* **Claim verification on the static site**: issues labelled `claim` are checked server-side by `.github/workflows/verify-claim.yml` (`scripts/verify_claim.js`). A valid well-known file plus proof of domain control (token in the file, home-page meta tag, or DNS TXT) opens a PR that imports `data/owner/<domain>.json`. The site build merges those files; `stats.json` counts `owner_verified`. See `CONTRIBUTING.md`.
* For agents and journalists: `/llms.txt`, `/llms-full.txt`, `/data/places.csv`, `/data/stats.json`, `/data/bundle-<date>.json`, and a deploy-ready read-only API worker (`deploy/worker/`, `node scripts/build_worker.js`).

## v0.3.1: rebrand to OpenPlaceRules and deployment prep (2026-11-22)
* Name **OpenPlaceRules**. Protocol identifiers are unchanged so existing files stay valid: `place-rules/0.1`, `/.well-known/place-rules.json`,
  `place-rules-verification` meta tag, `_place-rules.<domain>` TXT, MCP tool names. Schema `$id` is `https://openplacerules.org/spec/place-rules.schema.json`.
* `dist/` is deploy-ready: canonical + Open Graph/Twitter tags, favicons, `og.png`, robots.txt + sitemap.xml, 404.html,
  `spec/examples/` index, Cloudflare `_headers`. GitHub Pages deploys from `.github/workflows/pages.yml` with `SITE_URL=https://openplacerules.org` and `WRITE_CNAME=1` (see `docs/custom-domain.md`).
* MCP Registry name **org.openplacerules/mcp**, published as the public OCI image `ghcr.io/openplacerules/mcp:0.3.0` (see `packages/mcp/server.json` and `packages/mcp/PUBLISH.md`). An npm package **@openplacerules/mcp** still builds into `packages/mcp/` with `npm run mcp-package`, but is not on npm yet.

## What's new in v0.3 (polish)
* **Official sources replace secondary ones** (secondary 59 → 28): Grand Palace and royal palaces now cite the Bureau of the Royal Household regulation B.E. 2567 itself
  (scanned PDF, clauses 11-12 read from the page images) and the palace's No Drone Zone notice; 22 of 25 US state robot laws and 4 California cities cite the
  official statute/agency/council page (verified to mention delivery devices; `research/dtw/`); Seoul entries cite Seoul's Hangang HQ and MOLIT's Drone One-Stop.
* **Official coordinates**: Thai (15) and Singapore (5) airport circles are centred on the aerodrome reference point from the official eAIPs (`scripts/aip_arp.py`,
  `research/aip/arp.json`; `location.coordinates_source`).
* **Japan 300 m vs 1,000 m resolved**: Act No. 47 of 2026 (in force 2026-07-14) amended the Drone Act to "about 1,000 m" (e-Gov current text; NPA notice). The NPA English
  facilities page still says 300 m and is out of date. All 8 airports MLIT designated (notice 2026-07-03, applied 2026-07-14) are in.
* **Punjab**: extension order issued 2026-11-19 for 30 days; `expires` 2026-12-18 is derived (official notification text not found online) and labelled as such.
* **+43 entries**: 20 FAA security TFRs with official circles/polygons and expiry dates (`scripts/faa_tfrs.py`), national drone rules (US, Canada, Australia, NZ, Taiwan,
  Hong Kong, EASA), 7 more Thai aerodromes, 5 Japanese airports, Seoul Hangang parks, PSAT/SAT School Day/AP exam rules.
* `tests/seed.test.js` (data invariants), `scripts/mcp_demo.js` (agent ↔ MCP demo).

## Commands
```bash
node server.js 8787                  # web + API at http://127.0.0.1:8787  (claim.html, submit.html, spec.html)
npm test                             # node --test tests/*.test.js && python3 tests/test_schema.py
CAFE_TOKEN=<token from claim> node scripts/mock-sites.js 8799   # fake owner sites (cafe.test, museum.test, broken.test, gone.test)
PLACE_RULES_DEV_MAP='{"cafe.test":"http://127.0.0.1:8799/cafe.test"}' node server.js 8787   # claim a mock domain locally
node scripts/crawl.js [--domains file] [--no-links] [--today YYYY-MM-DD]
node scripts/moderate.js list pending
python3 scripts/build_seed.py        # rebuild data/seed.json (Nominatim geocodes + boundaries, cached)
node scripts/build_static.js [outdir]
node scripts/watch-sources.js --init # baseline of policy text on each official source URL (data/source-snapshots/baseline.json)
node scripts/watch-sources.js        # compare sources with the baseline -> data/source-snapshots/report.md and report.json
node scripts/corridor-coverage.js    # coverage and gaps for the SF Bay Area, London and NYC corridors (city packs: /api/packs/)
npm run site                         # static + growth pages + share cards into dist/
node scripts/build_worker.js         # read-only API bundle for a serverless host (not deployed)
node scripts/mcp_demo.js --out mcp-demo-transcript.md               # scripted agent ↔ MCP session
scripts/rdap_check.sh name.org ...   # read-only domain availability lookup
```
Tests and mock sites use `.test` domains and temporary data directories, never the real `data/`.

## What's in the box

| path | what |
|---|---|
| `SPEC.md` | the open spec: file location, five activities, three values, zones/hours, contact, ownership verification (well-known / meta tag / DNS TXT), versioning |
| `spec/place-rules.schema.json` | JSON Schema (2020-12) for the file |
| `spec/examples/*.json` | cafe, museum with zones and hours, school, park with polygon + circle zones (all validate against the schema) |
| `data/seed.json` | <!-- stats:seedfile -->1,274 seed entries<!-- /stats --> (name, kind, scope, country/region, lat/lng + precision, rules, zones, summary, date, status, source URL/publisher/type, verification) |
| `data/link_check.json` | HTTP status of every source URL at build time |
| `scripts/seed_source.py`, `scripts/build_seed.py` | hand-curated entries → geocoded `seed.json` (OpenStreetMap Nominatim, cached in `data/geocode_cache.json`) |
| `lib/core.js` | search / check / lifecycle / geometry (Node + browser) |
| `lib/registry.js`, `lib/store.js` | merges owner, reported and approved community entries; claims, owner records, moderation queue |
| `lib/verify.js`, `lib/validate.js` | ownership verifier (well-known / meta / DNS TXT) and dependency-free file validator |
| `scripts/verify_claim.js`, `.github/workflows/verify-claim.yml` | server-side claim check on GitHub issues; imports `data/owner/*.json` via a PR |
| `data/owner/` | committed owner-verified files (empty until the first claim is merged) |
| `scripts/crawl.js`, `scripts/moderate.js`, `scripts/build_static.js` | refresher, moderation CLI, static build |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CREDITS.md` | how to report, correct, or claim a place; community standards; opt-in credits |
| `server.js` | local read-only server: web app + JSON API (Node, zero dependencies) |
| `web/index.html` | map (Leaflet, vendored) + searchable/filterable list + click-the-map "can I … here?" |
| `mcp-server.js` | minimal MCP server (stdio), zero dependencies |
| `screenshot-*.png` | headless-Chrome screenshots: world, Asia, US robot-law boundaries, static edition (Bangkok) |

## Run it

```bash
cd openplacerules   # your clone
node server.js 8787          # open http://127.0.0.1:8787
```
The map tiles load from tile.openstreetmap.org, so the background map needs internet. The data, list and API work offline.

### JSON API (read-only)
```
GET /api                                   endpoint list
GET /api/stats
GET /api/places?q=court&activity=camera_glasses&value=prohibited&country=US&limit=50
GET /api/places/<id>
GET /api/check?lat=41.9029&lng=12.4545&activity=recording
     → {"answer":"prohibited","explanation":"Sistine Chapel: …","confidence":"…","matches":[…]}
GET /data/seed.json                        full dataset
GET /spec/place-rules.schema.json
```
`activity` is one of `camera_glasses | recording | ai_capture | robots | drones`. `answer` is `allowed | restricted | prohibited | unknown`. **Unknown never means allowed**, and every unknown carries a machine-readable `reason` (API 1.4.0): `no_matching_rule` here (the registry was read and no in-force rule covers the point), plus `lookup_error` and `tile_not_listed` from the static-API clients below. `reason` is `null` for a decided answer; `retryable` and `index` (`version`, `generated_at`) are added too.

### Unknown always says why (API 1.4.0)
The lookup clients (Python, TypeScript, Kotlin, Swift, the MCP tool) never let an unknown read as allowed. Every unknown has a `reason`:

| `reason` | Meaning | `retryable` |
|---|---|---|
| `tile_not_listed` | the near index (`/api/v1/near/index.json`) loaded and does not list the point's 1° tile: the registry has nothing there. The result carries the index `version` and `generated_at`. | false |
| `lookup_error` | a file needed could not be read after 3 tries (network, 5xx, bad JSON, a tile the index lists answering 404, or the index itself unreadable). `error` says what failed. | true |
| `no_matching_rule` | the tile loaded and no in-force rule covers the point. Read it as "no sourced rule found", never as permission, and rules may still apply: clients should show it with the coverage and index date, not as a go-ahead (thanks to @aimadang-official and @ruki on The Colony) | false |

The clients read `near/index.json` first and request only tiles it lists; if the index cannot be read they request no tile and return unknown with `lookup_error`. The MCP server holds the whole registry, so it returns `no_matching_rule` (or `lookup_error` when only its bundled snapshot could be read; the next call retries the live registry) and never `tile_not_listed`. Details and the result shape: [/developers/#unknown](https://openplacerules.org/developers/#unknown). Offline fixture tests (same coordinate, same 404 tile, only the index changes): `examples/python/test_unknown_reason.py`, `examples/typescript/unknownReason.test.ts`, `examples/test/unknown_reason.sh` (Kotlin and Swift), all reading `examples/test/unknown_reason_fixtures.json`.

### Gate, not suggestion, and the spec fixtures pack
`examples/gate/gate.py` is a pre-action check for your harness, not a tool the model chooses to call: only an exact allowed lets the action run; unknown (any reason), restricted, errors and unexpected values hold, prohibited stops, and each decision is logged with the registry index version (offline test: examples/gate/test_gate.py). examples/test/spec_fixtures/ is a small pack of made-up place-rules files with the one answer every reader must give (overlap, tie, unknown device class, expired, malformed, a tile border, and clock-as-an-interval cases), run by tests/spec_fixtures.test.js. Both came from advice on The Colony (see the [changes page](https://openplacerules.org/changes/)).

### MCP server (for AI agents)
Zero dependencies, stdio JSON-RPC. By default the server loads the live registry at `https://openplacerules.org/data/seed.json`. Set `PLACE_RULES_DATA` to a directory that contains `seed.json` to use a local snapshot, or `PLACE_RULES_OFFLINE=1` to use the copy bundled in the repo (used if the live fetch fails, too).

Run it:

```bash
# official image (also listed in the MCP Registry as org.openplacerules/mcp)
# Uses the snapshot bundled in the image unless you pass -e PLACE_RULES_OFFLINE=0 (needs network).
docker run -i --rm ghcr.io/openplacerules/mcp:0.3.0
docker run -i --rm -e PLACE_RULES_OFFLINE=0 ghcr.io/openplacerules/mcp:0.3.0

# from GitHub (no install step; the first run clones the repo and can take 30 s to several minutes, so run it once to warm npx's cache; later starts take about 10 s)
npx -y github:openplacerules/openplacerules.github.io

# or clone and run (faster and more reliable: about 6 s with --depth 1)
git clone --depth 1 https://github.com/openplacerules/openplacerules.github.io.git
cd openplacerules.github.io
node mcp-server.js
```

Client config examples:

```json
{ "mcpServers": { "openplacerules": { "command": "npx", "args": ["-y", "github:openplacerules/openplacerules.github.io"] } } }
```

```json
{ "mcpServers": { "openplacerules": { "command": "node", "args": ["/path/to/openplacerules.github.io/mcp-server.js"] } } }
```

```json
{ "mcpServers": { "openplacerules": { "command": "docker", "args": ["run", "-i", "--rm", "ghcr.io/openplacerules/mcp:0.3.0"] } } }
```

The Docker image uses its bundled snapshot unless you add `"-e", "PLACE_RULES_OFFLINE=0"` to the args (and the container has network). An npm package (`@openplacerules/mcp`) is not published yet; use the image or the git/npx commands above. Do not run `npx -y @openplacerules/mcp`: that package 404s on npm.

Tools: `check_place_rules(lat, lng, activity)`, `search_place_rules(q, activity, value, country, limit)`, `get_place_rule(id)`, `validate_place_rules_file(document)`. Worked, tested snippets (static API and MCP) are in [`examples/try-it/`](examples/try-it/).

Mobile and smart-glasses apps: single-file [Swift](examples/swift/) and [Kotlin](examples/kotlin/) helpers, `OpenPlaceRules.check(lat, lon, radiusMeters)`, an advisory check before capturing, recording or streaming (see [developers/#mobile-glasses](https://openplacerules.org/developers/#mobile-glasses)).

### Agent skill: check-place-rules
An [Agent Skills](https://agentskills.io) folder, `skills/check-place-rules/SKILL.md`, tells an AI agent when and how to check this registry before it records, captures, flies a drone or drives a robot at a place. It reads the static JSON API (or the MCP server), explains how to read the results (unknown never means allowed) and carries the disclaimer. Information only, not legal advice.

```bash
npx skills add openplacerules/openplacerules.github.io --skill check-place-rules
```

Works with Claude Code, Cursor, Codex, OpenCode, Gemini CLI and other agents that load `SKILL.md` folders (the `skills` CLI places the folder in the right directory for each). You can also copy `skills/check-place-rules/` into your agent's skills directory by hand. Listed on [skills.sh](https://skills.sh/openplacerules/openplacerules.github.io).

### Rebuild the seed
```bash
python3 scripts/build_seed.py     # re-geocodes only new queries (1 req/s, cached)
```

## Contribute

Community conversation is in [GitHub Discussions](https://github.com/openplacerules/openplacerules.github.io/discussions). Start with the [Start here](https://github.com/openplacerules/openplacerules.github.io/discussions/12) post. A short guide is at [openplacerules.org/contribute/](https://openplacerules.org/contribute/). Updates are posted at [@openplacerules on X](https://x.com/openplacerules).

- Add a sourced rule with the [generator](https://openplacerules.org/new/) or an [Add a place rule](https://github.com/openplacerules/openplacerules.github.io/issues/new?template=report.md) issue.
- Pick a [good first issue](https://github.com/openplacerules/openplacerules.github.io/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- Venues can [claim their place](https://openplacerules.org/claim.html).
- Please follow the [Code of Conduct](CODE_OF_CONDUCT.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for the full process.
- Contributors are listed on the [credits page](https://openplacerules.org/credits/) only if they opt in.
- The [contributor leaderboard](https://openplacerules.org/leaderboard/) recognizes public GitHub contributions. Email hello@openplacerules.org to be removed from it.

## Static API and validator
* `/api/v1/` is a read-only JSON API written at build time by `lib/api_v1.js`: `index.json`, `places.json`, `places/<id>.json`, `countries.json`, `countries/<cc>.json`, `near/index.json` and 1° tiles `near/<floor(lat)>/<floor(lng)>.json`. It is described by the hand-written OpenAPI 3.1 file `web/api/v1/openapi.json` (served at `/api/v1/openapi.json`). Guide and examples: [openplacerules.org/developers/](https://openplacerules.org/developers/). `/api/stats.json` and `/data/*` stay as they were.
* [openplacerules.org/validate/](https://openplacerules.org/validate/) checks a `place-rules.json` in the browser with `lib/schema_check.js` (a small JSON Schema checker that reads `spec/place-rules.schema.json`) plus `lib/validate.js`. Nothing is uploaded. `tests/validator.test.js` and `tests/test_schema.py` check that it agrees with `lib/validate.js` and with Python `jsonschema`; `tests/test_openapi.py` checks the OpenAPI file and the generated API files.

## Badges and counts
* Every entry has a website badge at `/badge/<id>.svg` ("Place rules: OpenPlaceRules" + **listed** or **owner-verified**) and copy-paste HTML/Markdown on its `/p/<id>/` page; [openplacerules.org/badges/](https://openplacerules.org/badges/) explains it. The status is derived in `lib/badge.js` from the `verification` field the claim flow sets (`data/owner/README.md`). It is not an endorsement and not legal advice.
* Counts on the site (home page, `/press/`, `/stats/`, `llms.txt`, meta descriptions) are filled at build time from `lib/site_stats.js`, the same numbers as [`/data/stats.json`](https://openplacerules.org/data/stats.json). The README's counts sit in `<!-- stats:... -->` blocks: run `npm run readme-stats` after a data change. `tests/counts.test.js` fails if a typed count comes back or the README is stale.

## Seed data: what's in it and how it was collected
* <!-- stats:data -->1,274 entries in 49 jurisdictions (incl. the Vatican, Hong Kong, Taiwan, Switzerland, the EU, Czechia and South Africa): 1,270 from official sources, 4 secondary (labelled). By activity: camera glasses 201, recording 733, AI capture 10, robots 57, drones 600. 1,205 have coordinates; 270 have a circle or polygon. Live figures: [stats.json](https://openplacerules.org/data/stats.json).<!-- /stats -->
* Entries without coordinates are organization- or nationwide (exam boards, park agencies, etc.) and appear in the list only.
* Smart-glasses entries were found via VR.org's tracker "Where Smart Glasses Are Banned" (updated Nov 15, 2026). Each links the primary or press source that the tracker cites.
  The landmark, drone and robot entries come from official pages (NPS, FAA TFRs, Royal Parks, English Heritage, National Trust, Vatican Museums, Westminster Abbey, Taj Mahal, Toronto, SF Public Works) or from secondary sources, labelled `source.type`.
* Coordinate `precision`: `official_coordinates` (FAA TFR centres), `landmark` (OSM geocode of the venue), `representative_point` (a city or HQ point for multi-site or jurisdiction rules).

## Known gaps
* No entry is owner-verified yet (the first successful claim PR has not been merged). The verifier is tested with fixtures, not live venues; `data/crawl-domains.txt` lists no real domains.
* <!-- stats:secondary -->4 entries<!-- /stats --> still rely on secondary sources (news reports, including of smart-glasses bans;
  Gimpo control-zone radius and the P73 radius via Seoul Window).
* Circles are approximations of official zones: Japan's 1,000 m is measured from the facility boundary (circle from a centre point under-covers); CAAS/OneMap and
  CAD Drone Map are authoritative; Hong Kong airport and Gimpo still use geocoded points. Two Thai palaces (Phu Phan, Thaksin) have no coordinates.
* FAA TFRs are a snapshot of 2026-11-21: only security TFRs lasting 30+ days; multi-area NOTAMs draw their first area only. Re-run `scripts/faa_tfrs.py` to refresh.
* Punjab's extension expiry (2026-12-18) is derived from "30 days from 19 Nov 2026"; the notification itself was not found online.
* Some source links return 403/500/503 to scripted requests (see `data/refresh-report.md`); they open in a browser.
* The static edition cannot accept in-browser reports (use a GitHub issue). Owner claims opened with the `claim` label are verified by GitHub Actions. The map tiles come from tile.openstreetmap.org, whose usage policy would need a different tile provider for real traffic.
* Not checked: trademarks (only quick web searches), .io domain availability, any legal review.
