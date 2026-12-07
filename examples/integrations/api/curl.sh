#!/usr/bin/env bash
# Static API: no key, no sign-up, CORS enabled. Needs curl and jq.
set -euo pipefail
API=https://openplacerules.org/api/v1

# One place (full entry: rules, status, source, retrieved date)
curl -s "$API/places/uk-parliament-westminster-estate-visitor-security.json" \
  | jq '.place | {name, status, effective_from, rules, source: .source.url, retrieved}'

# The 1x1 degree tile around a point: floor(lat)/floor(lng). Heathrow (51.47, -0.45) is 51/-1.
# Read the index first and request only tiles it lists. A tile it does not list has nothing in it ("tile_not_listed");
# a 404 for a tile it lists, or an unreadable index, is an error ("lookup_error"), never "nothing nearby".
TILE=51/-1
INDEX=$(curl -sf "$API/near/index.json") || { echo "unknown: lookup_error (index unreadable, retry later; not the same as allowed)"; exit 1; }
if jq -e --arg t "$TILE" '.tiles | index($t)' <<<"$INDEX" >/dev/null; then
  curl -sf "$API/near/$TILE.json" | jq -r '.places[] | select(.rules.drones) | "\(.name): drones \(.rules.drones)"' | head -5 \
    || { echo "unknown: lookup_error (listed tile unreadable, retry later; not the same as allowed)"; exit 1; }
else
  echo "unknown: tile_not_listed (index $(jq -r .version <<<"$INDEX") of $(jq -r .generated_at <<<"$INDEX"))"
fi

# Everything in one jurisdiction (lower-case code)
curl -s "$API/countries/th.json" | jq '{count: (.places | length)}'
