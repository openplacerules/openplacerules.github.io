# Spec fixtures for reading a place-rules.json file

Each input is a made-up place (no real venue data) at made-up coordinates. `expected.json` gives the fixed point, activity and answer a reader must produce. `unknown` never means allowed. These test reading a file, not registry lookup or document shape: MCP `validate_place_rules_file` and `validate-action` only check shape, so they do not decide these answers.

| Input | SPEC.md rule tested | Expected answer |
| --- | --- | --- |
| `overlap.json` | Section 5 "Resolution": the most specific matching zone wins; on an equal tie the most restrictive value wins | `allowed` at `[0, 0]` (small photo nook inside the wide gallery), `prohibited` at `[0.0001, 0]` (two equally specific nooks, restrictive one wins) |
| `unknown_activity.json` | Section 4: an omitted activity is unspecified and must never be read as `allowed` | `unknown` for `robots` |
| `expired.json` | Section 5 `expires` and section 9 fail safe: after `expires` the file is stale | `unknown`, not the old `prohibited` |
| `malformed.json` | Section 9 fail safe: a file missing a required field is invalid | `unknown` plus validation error `$: missing required "rules"` |
