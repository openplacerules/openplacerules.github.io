# Place Rules Check: a Mentra miniapp

Before the glasses camera takes a photo, this miniapp reads the phone's location, looks up the published rule for that place in [OpenPlaceRules](https://openplacerules.org/developers/) (static JSON, no key, no server of ours), and **shows it on the lenses and speaks it, with the source**. Information only, not legal advice.

It is the Mentra Miniapp SDK (`@mentra/miniapp`, beta) scaffolded with `create-mentra-miniapp --type=camera`, then trimmed.

## What the wearer sees

1. Press the glasses button. The rule for this place is read out and shown: `Sistine Chapel: recording prohibited. Source: museivaticani.va.`
2. **Nothing is blocked.** If the rule is `prohibited` or `restricted`, press again within 8 seconds to take the photo anyway. If there is no published rule, the miniapp says so (*unknown is not the same as allowed*) and takes the photo. If the lookup fails (no location, no network), it says so and takes the photo. A long press cancels.
3. The miniapp's screen in the Mentra app shows the same answer with a tappable source link.

## Files

| File | What it is |
| --- | --- |
| `src/background/index.ts` | The glasses logic: button → location → lookup → display + speech → photo. About 100 lines. Constants at the top (`ACTIVITIES`, `CONFIRM_WHEN`, `SPEAK`). |
| `src/background/placeRules.ts` | A copy of [`../typescript/placeRules.ts`](../typescript/placeRules.ts) (zero dependencies, `fetch` only; the background runtime provides `fetch`). Keep the two identical. |
| `src/ui/`, `src/shared/channels.ts` | Small WebView that shows the last answer and its source link. |
| `miniapp.json` | Manifest: `LOCATION` and `CAMERA` permissions; camera and button required, display and speaker optional (Mentra Live has no screen, so it speaks). |
| `test/flow.test.ts` | Runs the background logic against a fake session and the live API. |

## Run it

You need [Bun](https://bun.sh), the Mentra app on your phone, and (optionally) camera glasses such as Mentra Live. Everything below also works without glasses; the display and camera just have nowhere to act.

```bash
bun install
bun run typecheck      # tsc --noEmit
bun run build          # bundles background + UI; checks the background for unsupported APIs
bun test               # flow test against the live API (about 16 s)
bun run dev            # scan the QR in Mentra app > Settings > Miniapp Developer Settings
bun run pack           # writes build/ for hosting at an HTTPS URL (see Mentra's "Publish your miniapp")
```

Last run, 5 Dec 2026, Bun 1.4.4, `@mentra/miniapp` 3.5.0-dev.1550: `typecheck` clean, `build` ok, `pack` ok, `bun test` 2 pass. Not run on hardware.

The package name `org.openplacerules.placecheck` is a placeholder in your namespace: change it, and `name`, to your own before publishing. To install from a URL, Mentra requires the package name to start with the reversed domain that serves it.

## Notes for makers

- The check uses the location the phone already has; no location is stored or sent anywhere but to read public files (`/api/v1/near/...`, `/api/v1/places/...`).
- Photo from camera glasses touches `camera_glasses` and `recording`; if your miniapp sends frames to an AI service, add `ai_capture` to `ACTIVITIES`.
- `session.camera.takePhoto()` is where you would do something with `photo.photoUrl`. This example only takes the photo.
- Data licence: ODbL-1.0, credit "OpenPlaceRules" and keep source links. Code: MIT.
