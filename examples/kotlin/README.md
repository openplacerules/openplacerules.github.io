# OpenPlaceRules for Kotlin (Android)

A single-file Kotlin helper for Android smart-glasses and camera apps. Before the app starts capturing, recording or streaming, it asks the open [OpenPlaceRules](https://openplacerules.org) registry whether sources report rules for camera glasses, recording or AI capture where the wearer is.

**Advisory only.** The helper returns what sources say; it never blocks anything. Show a heads-up and let the wearer decide. Information only, not legal advice or permission. An activity that is not listed is unspecified and **never means allowed**. Local law and signs on site come first.

## Add it

Copy [`OpenPlaceRules.kt`](OpenPlaceRules.kt) into your app (package `org.openplacerules`).

- HTTP: `java.net.HttpURLConnection`, no OkHttp needed.
- JSON: `org.json`, built into Android. On a plain JVM add `org.json:json` (for example `implementation("org.json:json:20240303")`).
- `check()` blocks on the network: call it off the main thread, for example `withContext(Dispatchers.IO) { ... }`.

## Use it

```kotlin
val rules = OpenPlaceRules.check(lat = 41.90293, lon = 12.4544, radiusMeters = 150.0)
for (r in rules) {
    println("${r.name} camera_glasses=${r.cameraGlasses ?: "unspecified"} " +
        "recording=${r.recording ?: "unspecified"} ai_capture=${r.aiCapture ?: "unspecified"} " +
        "appliesHere=${r.appliesHere} distance=${r.distanceMeters.toInt()} m source=${r.sourceUrl}")
}
```

Before you start recording (warn, wearer decides), see [`BeforeRecording.kt`](BeforeRecording.kt):

```kotlin
fun beforeRecording(lat: Double, lon: Double, warn: (String) -> Unit) {
    val result = OpenPlaceRules.lookup(lat, lon, 150.0)
    val flagged = result.rules.filter { it.appliesHere && listOf(it.cameraGlasses, it.recording, it.aiCapture).any { v -> v == "prohibited" || v == "restricted" } }
    for (r in flagged) {
        warn("Heads-up: ${r.name} lists camera glasses ${r.cameraGlasses ?: "unspecified"}, recording ${r.recording ?: "unspecified"}. Source: ${r.sourceUrl ?: "n/a"}")
    }
    // result.unknown says why nothing applies: "lookup_error" (could not check: retry), "tile_not_listed" or "no_matching_rule".
    if (result.reason == "lookup_error") warn("Could not check the published rules here (try again). That does not mean it is allowed.")
    // No match, or a failed lookup, never means allowed: signs and local law still apply. The wearer decides.
}
```

Output at the Sistine Chapel, run against the live API on 5 Dec 2026:

```
Heads-up: Sistine Chapel lists camera glasses unspecified, recording prohibited. Source: https://www.museivaticani.va/content/museivaticani/en/organizza-visita/consigli-utili.html
```

## What `check` returns

`List<PlaceRule>`, entries that apply at the point first (`appliesHere == true`), then entries whose map point or listed site is within `radiusMeters` (`appliesHere == false`, "nearby" context). Among entries that apply, those with a camera-glasses, recording or AI-capture rule come before drone- or robot-only entries.

| Field | Meaning |
|---|---|
| `name`, `id` | The registry entry |
| `cameraGlasses`, `recording`, `aiCapture` | `"allowed"`, `"restricted"`, `"prohibited"`, or `null` = unspecified (not allowed) |
| `sourceUrl` | The public source the rule was taken from; keep this link when you show the rule |
| `distanceMeters` | Distance to the entry's map point or matched listed site; `0` inside a mapped polygon |
| `appliesHere` | The point is inside the entry's mapped area or reach, or at a listed site |
| `match` | `"polygon"`, `"circle"`, `"near_point"`, `"site"`, `"site_outline"`, `"nearby"` |
| `rules`, `status`, `ownerVerified`, `summary`, `pageUrl` | All activities (also robots, drones), lifecycle status, owner verification, summary, page on openplacerules.org |


## When nothing applies: `lookup()` and the reason (API 1.4.0)

`check()` returns the list of rules; an empty list is **not** "allowed". `lookup()` returns the same list in a `LookupResult` and says why nothing applies:

| `reason` (when `unknown` is true) | Meaning | `retryable` |
|---|---|---|
| `tile_not_listed` | `near/index.json` loaded and does not list the point's tile: the registry has nothing there. `indexVersion` and `indexGeneratedAt` say which index. | false |
| `lookup_error` | A file needed could not be read after 3 tries (network, 5xx, bad JSON, a tile the index lists answering 404, or the index itself unreadable). `error` says what failed. | true |
| `no_matching_rule` | The tile loaded and no in-force entry applies at the point. | false |

The helper reads `near/index.json` first and requests only tiles it lists; if the index cannot be read it requests no tile at all. `LookupResult` also has `tile` (the point's own tile) and `rules` (empty for a `lookup_error`). `check()` throws on a `lookup_error` (`OpenPlaceRulesException`) instead of returning an empty list. Offline fixture test: `examples/test/unknown_reason.sh` (same coordinate, same 404 tile, only the index changes).

## How the lookup works (no server of ours)

The static API v1 is plain JSON on GitHub Pages: no key, no query string, CORS enabled.

0. Read `https://openplacerules.org/api/v1/near/index.json`, the list of published tiles. Request only tiles it lists (3 tries each: 0.5 s, then 1.5 s). If it cannot be read, request no tile at all.
1. Read the 1°×1° near tiles around the point that the index lists, `https://openplacerules.org/api/v1/near/{floor(lat)}/{floor(lon)}.json` plus neighbours (at least the 8 neighbours; more when `radiusMeters` is large). Empty tiles are not published, so they are not listed.
2. Read the full record of each candidate, `https://openplacerules.org/api/v1/places/{id}.json`, for its geometry, listed sites, reach and source link. There are few candidates (median 1 per lookup).
3. Apply the registry's point rules (the same as `lib/core.js`, behind the MCP tool `check_place_rules`):
   - a mapped circle or polygon counts when the point is inside it;
   - a venue point without a mapped area counts within 150 m (or its own sourced `location.reach_m`);
   - chains and operators (`"applies_at": "own_sites"`) count only at their listed sites (150 m around the site point, or inside the site's mapped outline); the tile's separate `operators` list is never used;
   - only in-force entries are returned (proposed, starts-soon and expired entries are ignored).

Tiles and place files are cached in memory. The site asks clients to cache: the data changes at most a few times a day. Call `OpenPlaceRules.clearCache()` to refresh.

Limits: entries with no map point and no area (some exam-board or nationwide rules) are in no tile and are not returned. A network error is an unknown (`lookup()` reason `lookup_error`), never "allowed".

For a full Android reference app (Compose UI, offline tile cache), see [Place Rules for Android](https://github.com/openplacerules/android-sample).

## Tested

Compiled and run with Kotlin 2.5.0 (JVM, Java 21) against the live API; results compared with `lib/core.js` at 8 points (see [`../test/`](../test/)). Data: ODbL-1.0, credit "OpenPlaceRules". Code: MIT.
