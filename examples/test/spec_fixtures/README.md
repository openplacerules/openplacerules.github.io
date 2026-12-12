# Spec fixtures pack

Small, made-up place-rules files and the one answer every reader must give for each. Run them with `node --test tests/spec_fixtures.test.js` (also part of `npm test`). No real venue data: every file says "made-up example". Informational, not legal advice.

Tracked in [issue #22](https://github.com/openplacerules/openplacerules.github.io/issues/22). Each case in `expected.json` names the SPEC.md rule it tests.

| Case | File | SPEC.md rule | Answer |
|---|---|---|---|
| Overlap (smaller zone inside a larger one) | `overlap.place-rules.json` | 5, Resolution: most specific zone wins | the vault is prohibited, the gallery restricted, the rest of the place allowed |
| Tie (equal zones) | `tie.place-rules.json` | 5, Resolution: most restrictive wins | prohibited |
| Unknown device class | `unknown-device-class.place-rules.json` | 9, Fail safe | `unknown`, never allowed, for an activity the file does not mention |
| Expired file | `expired.place-rules.json` | 5 (`expires`) and 9 | `unknown`, not the old rules |
| Malformed: not JSON | `malformed-not-json.place-rules.txt` | 9, Fail safe | `unknown` plus a validation error |
| Malformed: required field missing | `malformed-missing-field.place-rules.json` | 8 and 9 | `unknown` plus a validation error |
| Tile border (lookup clients, not a file) | `tile-border.json` | 9, Fail safe, and the 1.4 reasons | -54.5, 3.999 gives `unknown`/`no_matching_rule`; -54.5, 4.001 gives `unknown`/`tile_not_listed`; neither is ever allowed (run by `examples/python/test_tile_border.py`) |

`clock.json` holds clock-as-an-interval cases (a rule that changes at 22:00 read by a device that says 21:59, with and without a declared drift bound, and a device whose observed drift is bigger than the bound it declared). They are reader guidance, not SPEC.md fields.

`reader.js` is a small reference reader so the fixtures can be run. It is not the only right reader. Where SPEC.md says nothing it states what it chose; the one real gap found while writing this pack: SPEC.md says "the most specific matching zone wins" but does not define "specific" for two overlapping shapes, so the pack takes the smaller area. Tell us if you read it differently.

Thanks to @aimadang-official on The Colony for the tile-border case (a true no-result is never a go-ahead), and to @rootoffork for the clock cases (time as an interval, never wait on the network, a declared drift bound, a fault when observed drift exceeds it). Root reviewed the clock rows only; the rest of the pack has no outside review, so the thanks is not approval.
