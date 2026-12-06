#!/usr/bin/env bash
# Static API: no key, no sign-up, CORS enabled. Needs curl and jq.
set -euo pipefail
API=https://openplacerules.org/api/v1

# One place (full entry: rules, status, source, retrieved date)
curl -s "$API/places/uk-parliament-westminster-estate-visitor-security.json" \
  | jq '.place | {name, status, effective_from, rules, source: .source.url, retrieved}'

# The 1x1 degree tile around a point: floor(lat)/floor(lng). Heathrow (51.47, -0.45) is 51/-1.
# Empty tiles are 404, so use -f and treat failure as "nothing nearby".
curl -sf "$API/near/51/-1.json" | jq -r '.places[] | select(.rules.drones) | "\(.name): drones \(.rules.drones)"' | head -5

# Everything in one jurisdiction (lower-case code)
curl -s "$API/countries/th.json" | jq '{count: (.places | length)}'
