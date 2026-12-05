#!/usr/bin/env bash
# Runs the tests of the integration examples (TypeScript, Python, Mentra, Omi, Brilliant Labs) against the live API and
# checks that the copies of the lookup files are identical to the originals.
# Needs: node (22.6+ for --experimental-strip-types) or bun, python3, bun for the Mentra miniapp. Omi needs
# `pip install fastapi httpx` (set OMI_PY=/path/to/python to use a venv).
set -euo pipefail
cd "$(dirname "$0")/.."
OMI_PY="${OMI_PY:-python3}"
echo "== copies are identical"
cmp typescript/placeRules.ts mentra/src/background/placeRules.ts
cmp python/place_rules.py omi/place-rules-check/place_rules.py
cmp python/place_rules.py brilliant-labs/place_rules.py
echo "ok"
echo "== reference answers from lib/core.js (needs dist/: node scripts/build_static.js dist)"
[ -d ../dist/api/v1/places ] && node test/answers.mjs || echo "skipped (no dist/); using the committed test/answers.json"
echo "== typescript"; (cd typescript && bun placeRules.test.ts)
echo "== python"; (cd python && python3 test_place_rules.py)
echo "== mentra"; (cd mentra && bun install --silent && bun run typecheck && bun run build && bun test)
echo "== omi"; (cd omi/place-rules-check && "$OMI_PY" -m unittest test_main)
echo "== brilliant-labs"; (cd brilliant-labs && python3 test_place_check.py)
echo "ALL INTEGRATION CHECKS PASSED"
