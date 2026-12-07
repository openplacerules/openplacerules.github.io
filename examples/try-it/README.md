# Try-it snippets

Two small Python 3 scripts, standard library only, for a first look at the registry. They are informational, not legal advice. An `unknown` answer, or an activity that is not listed, never means allowed.

## A. Static JSON API (`static-api.py`)

No install and no key. Reads the public 1° near tiles at `https://openplacerules.org/api/v1/near/{floor(lat)}/{floor(lng)}.json` (it reads `near/index.json` first and requests only the tiles it lists; tiles with nothing in them are 404 and not listed, and a failed request is an error, never "nothing here") and prints the nearest entries that have a rule for the activity. This is a *nearest-entries* list, not a point-in-area decision. For a decision at a point (circles, polygons, chains and proposed rules handled), use the MCP tool `check_place_rules` below.

```bash
python3 static-api.py
```

Output, re-run 5 Dec 2026 at 00:58 (Asia/Bangkok) against the live API (0.53 s):

```
 0.00 km  Sistine Chapel  recording=prohibited  status=in_force
 0.23 km  Vatican Museums (excluding Sistine Chapel)  recording=restricted  status=in_force
 2.96 km  Roman Forum (Parco archeologico del Colosseo)  recording=restricted  status=in_force
```

## B. MCP server (`mcp-check.py`)

Calls `check_place_rules` on the stdio server. Needs Node 20+ and `npx`. The first run clones the repo through npx and can take from half a minute to several minutes depending on the network; later runs are cached (about 10 s each here). Faster: clone the repo with `git clone --depth 1` and change the command in `mcp-check.py` to `["node", "/path/to/openplacerules.github.io/mcp-server.js"]`. The snippet starts a new server for each point.

```bash
python3 mcp-check.py
```

It runs:

```bash
npx -y github:openplacerules/openplacerules.github.io
```

Output, re-run 5 Dec 2026 at 00:59 (Asia/Bangkok) against that command (26 s with npx already cached; a cold start is closer to 30 s per process):

```
(41.90293, 12.4544) recording: prohibited | source: https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html
(13.685833, 100.748889) drones: prohibited | source: https://www.thailand.go.th/issue-focus-detail/updated-guide-for-tourists-regarding-flying-a-drone-in-thailand
(0, -160) drones: unknown | source: -
```

The same three answers and sources were recorded earlier on 5 Dec 2026.

There is no npm package yet; do not run `npx -y @openplacerules/mcp`. The Docker image `ghcr.io/openplacerules/mcp:0.3.0` uses its bundled snapshot unless run with `-e PLACE_RULES_OFFLINE=0`.

Docs: [openplacerules.org/developers/](https://openplacerules.org/developers/#mcp).
