# OpenPlaceRules — v0.1 (draft, revised 2026-11-21)

A tiny, robots.txt-style file that lets any place (a cafe, museum, school, court, park, shop) say in machine-readable form
whether **camera glasses, recording, AI capture, robots and drones** are allowed there.
Devices, apps and AI agents can read it before or on arrival: "can I record here?"

Status: draft for discussion. Nothing here is a law or a legal opinion; the file states the owner's house rules.

## 1. Where the file lives

```
https://<the place's own domain>/.well-known/place-rules.json
```

* Served as `application/json`, UTF-8, over HTTPS, under 64 KB.
* One file per domain. A chain with many sites may publish one file per site at
  `/.well-known/place-rules/<site-id>.json` and list them in the main file as `"sites": [...]` (reserved for v0.2).
* Places without a website can be listed in a registry (see section 7), marked unverified.

## 2. Minimal example

```json
{
  "spec": "place-rules/0.1",
  "updated": "2026-11-21T09:00:00+07:00",
  "place": { "name": "Example Cafe", "geometry": { "type": "circle", "center": [13.7563, 100.5018], "radius_m": 40 } },
  "rules": { "camera_glasses": "restricted", "recording": "restricted", "ai_capture": "prohibited", "drones": "prohibited" },
  "conditions": "Photos of your own table are fine. Do not record staff or other guests without consent.",
  "contact": { "email": "hello@cafe.example" }
}
```

More examples: `spec/examples/` (a museum with zones and evening hours, a school).
Formal schema: `spec/place-rules.schema.json` (JSON Schema 2020-12).

## 3. Activities

| key | covers |
|---|---|
| `camera_glasses` | wearing or using glasses or other wearables that have a camera or microphone |
| `recording` | taking photos, video or audio with any device (phone, camera, glasses) |
| `ai_capture` | sending live camera/microphone input to an AI (scene description, face recognition, live transcription) |
| `robots` | ground robots: delivery robots, humanoids, mobile service robots |
| `drones` | take-off, landing or flight of uncrewed aircraft |
| `ai_agents` | optional, self-declared: software agents acting for a person, such as shopping or booking agents, arriving through the place's website or at its door |

### 3.1 `ai_agents` (optional, self-declared)

`ai_agents` says whether software agents acting for a person, such as shopping or booking agents, may deal with the place through its website or at its door. It is optional and self-declared: a place fills it in through its own `/.well-known/place-rules.json`, or a registry records it only when the place's own published policy states it, with that policy linked as the source. It is never inferred, and door reports or anecdotes are never recorded as a rule. Like every activity it takes `allowed`, `restricted` or `prohibited`; if it is missing, the answer is unknown, never allowed. Example: a shop whose own policy page says automated shopping agents may browse but must not place orders could publish `"rules": { "ai_agents": "restricted" }` with `"conditions": "Agents may browse; orders need a person to confirm."`.

## 4. Values

| value | meaning |
|---|---|
| `allowed` | permitted; normal law and courtesy still apply |
| `restricted` | permitted only under `conditions` (e.g. personal photos only, no flash, ask first) |
| `prohibited` | not permitted (subject to `exceptions`, e.g. approved medical/accessibility devices) |
| *(key omitted)* | **unspecified** — the place makes no claim. Readers MUST NOT treat omitted as allowed. |

## 5. Scope: whole place, zones and times

* `rules` = defaults for the whole place; `place.geometry` = where it applies:
  * circle: `{"type":"circle","center":[lat,lng],"radius_m":40}` (note: `center` is lat,lng for readability), or
  * GeoJSON `Polygon` / `MultiPolygon` with `[lng,lat]` positions and closed rings (first position = last; inner rings are holes).
  Use the smallest shape that is honest: a building footprint, a property line, an airspace circle.
* `zones[]` override the defaults for an area (`geometry` or just a `name` such as "Chapel"), a time (`hours`), or both.
* Resolution: the most specific matching zone wins; if several match equally, **the most restrictive value wins**
  (`prohibited` > `restricted` > `allowed`). `hours` use `place.timezone` (IANA).
* `expires` (optional): after this time readers should refetch and treat the file as stale.
  Use it for temporary rules (e.g. "no camera glasses during the conference, 3–5 June").

## 6. Contact, exceptions, source

* `place.wikidata` (optional): the place's Wikidata item, e.g. "Q421084". Many OpenStreetMap objects already carry a `wikidata` tag, so map tools can follow it to the rules. Set it only if you are sure it is the same place.

* `contact.email` / `contact.url` — where to ask permission or report a problem.
* `exceptions` — plain text (max 500 chars).
* `source` — the human-readable policy page the file reflects.

## 7. Proving ownership (verification)

A registry marks an entry **verified by owner** only if the place's domain proves it, using one of:

1. **well-known** — the file itself is served from `https://<domain>/.well-known/place-rules.json`.
2. **meta tag** — the domain's home page contains
   `<meta name="place-rules-verification" content="<token>">`.
3. **DNS** — a TXT record `_place-rules.<domain>` with value `place-rules-verification=<token>`.

The token is issued by the registry (16–128 chars of `[A-Za-z0-9_-]`) and echoed in `verification.token`.
Everything else in a registry is **reported, unverified by owner** and must carry a source URL.

### 7.1 How a registry uses verification

* An owner-verified file **overrides** every reported entry for the same place (the registry keeps the reported ones as history).
* If the file later becomes unreachable or invalid, the registry marks it **stale** and answers "unknown", not the old rules.
* Meta tag and DNS only prove control of the domain. The rules themselves are always read from `/.well-known/place-rules.json`.

### 7.3 Verifying an existing registry entry (OpenPlaceRules)

A place that is already listed can be marked **verified by owner** without a new file of rules:

1. **Token.** `/verify/` derives it in the browser from the entry id and the domain:
   `"opr-" + base64url(SHA-256("openplacerules-verify/v1\n" + id + "\n" + domain))[0..24]`,
   with the domain in lower case and without `www.`. It is deterministic and public; it only ties the
   proof to one entry. The proof is control of the domain.
2. **Proof**, either or both:
   * `https://<domain>/.well-known/place-rules.json` containing
     `{"openplacerules": {"id": "<id>", "token": "<token>"}}` (or an array of such objects, one per entry).
     The file may contain only this property. If it is also a valid `place-rules/0.1` document and proves
     exactly one entry, its rules replace the reported ones for that entry.
   * a DNS TXT record at `_openplacerules.<domain>` (or at `<domain>`) with the value
     `openplacerules-verify=<id>:<token>`. DNS alone verifies the entry; the rules stay the reported ones.
3. **Domain rule.** The domain must be the host of the entry's official source (or official website), or a
   parent of that host down to its registrable domain. Example: a source on `visit.museum.org.uk` allows
   `visit.museum.org.uk` or `museum.org.uk`, never `org.uk`, `other.museum.org.uk`, `museurn.org.uk`,
   `museum-org.uk` or `museum.org.uk.example.com`. Punycode (`xn--`) only matches exactly. Public suffixes,
   shared platforms (cloud storage, social networks, document hosts) and secondary sources never match.
4. **Check.** `.github/workflows/verify-owner.yml` runs daily and on request (an issue form or a manual run).
   It fetches the file over HTTPS (redirects must stay on the domain, 64 KB max) and looks up both TXT names
   over DNS-over-HTTPS. On success it commits `data/owner/<domain>.json` (kind `entry-verification`) with
   `verified_at`. No names, emails or usernames are stored.
5. **Re-verification.** The daily run re-checks every verified entry. After two definite misses in a row
   (not timeouts or server errors) the entry is downgraded: it reads "reported, unverified by owner" again and
   carries a note saying when and why the proof lapsed.

### 7.2 How a point query is answered ("can I record here?")

1. Collect entries whose geometry contains the point (circle: distance ≤ radius; polygon: point-in-polygon).
   Entries that only have a point fall back to a short reach (150 m for a single venue) and are labelled low confidence.
   A venue reaches further only when its own source defines a larger area; the registry then records the reach
   (`location.reach_m`) and the part of the source that defines it (`location.reach_source`).
   Jurisdiction-wide rules (federal, state, city and similar) apply only inside their mapped geometry, or an
   explicitly recorded radius. A jurisdiction rule with neither never applies by distance from its representative point.
   Chains, operators and systems (registry field `applies_at: "own_sites"`) never match by distance from their
   representative point: they match only at a site listed in `sites` (from an official page): inside the site's
   mapped outline if it has one, otherwise within 150 m of the site's point.
   Others within 500 m of a listed site (or of the representative point when no sites are listed) are returned
   separately as `chains_and_operators`, sorted nearest first, with `distance_m`, and do not decide the answer.
2. Drop entries that are expired, not yet in force, proposed (registry status `proposed`: the official record
   shows the rule under consideration, not adopted), or stale.
3. If any owner-verified entry matches, decide from those only; otherwise from reported entries.
4. Return the most restrictive matching value, with every match, its source and its verification status.

## 8. Versioning

* `spec` is `place-rules/<major>.<minor>`. Minor versions only add optional fields; readers MUST ignore unknown fields.
  A major bump may change meaning; readers that don't know the major version should treat all rules as unspecified.
* `updated` (required) is the time the owner last changed the rules. Registries keep history by `updated`.

## 9. Reader guidance (devices, apps, AI agents)

* Show the rule to the user, don't silently enforce it. A file is a statement of house rules, not a technical lock.
* Fail safe: if the file is missing, invalid or stale, say "unknown", not "allowed".
* Cache for at most 24 hours (or until `expires`).
* Law always overrides the file (e.g. national drone or privacy law). This spec does not encode law.

## 10. Why this shape

* Same mental model as `robots.txt` / `security.txt`: one obvious URL, owner-controlled, no account needed.
* A few keys and three values keep it writable by hand and readable by any device.
* Zones and hours cover the real cases seen in the seed data (e.g. Westminster Abbey's chapels and services,
  Royal Caribbean's casino/spa areas, the Taj Mahal's main mausoleum).

## 11. Registry freshness fields (optional, added 2026-12-16)

These fields are added by the OpenPlaceRules registry to the entries it publishes. They are not part of a
venue's own `/.well-known/place-rules.json` file. They are optional: readers that do not know them ignore them,
and every existing field keeps its meaning. Idea from 0x4149 on The Colony.

Each published entry may carry a `freshness` object:

| Field | Meaning |
| --- | --- |
| `checked_at` | When the entry's source page was last fetched successfully and its content matched the fingerprint on record (UTC). `null` if it has never been fingerprinted, for example because the site blocks automated requests. |
| `valid_until` | `checked_at` + `ttl_days`. After this time the check is **stale** and due to be run again. |
| `ttl_days` | Time to live of a check, in days. Default **30**. |
| `source_hash` | Fingerprint of the source page content, `sha256:<hex>`. HTML is reduced to its visible text: comments, `<head>`, scripts, styles, SVG, tags and extra whitespace are removed and entities decoded. PDFs are reduced to their extracted text. Small changes such as nonces, counters or markup therefore do not change it. |
| `needs_reread` | `true` when the fingerprint changed since the source was last read by a person. The entry is then flagged for a human re-read; the recorded rule is not changed automatically. |
| `state` | `fresh`, `stale` (past `valid_until`), `changed` (`needs_reread`), or `unchecked`. |
| `link_outcome` | Result of the last attempt: `ok`, `redirect` (answered at a different final URL), `blocked-bot-wall`, `dead` or `timeout`. |
| `http_status` | HTTP status of the last attempt, or `null` if there was no response. |
| `last_attempt_at` | When the last attempt ran, successful or not. |

Rules:

* The hash is the trigger. If a later fetch gives the same fingerprint, `checked_at` moves to that time and
  `valid_until` moves with it. If it differs, `needs_reread` becomes `true`, `checked_at` stays at the last
  unchanged check, and `source_hash` shows the new fingerprint.
* A blocked, dead or timed-out page does not update `checked_at`; `valid_until` then shows how old the last good check is.
* The flag clears when a person re-reads the source and updates the entry's `retrieved` date on or after the day the change was seen.
* Several entries can cite the same source page. They share its freshness. The per-page records are in
  [`/data/source-freshness.json`](https://openplacerules.org/data/source-freshness.json).
* Freshness says a source is reachable and unchanged since it was read. It does not say the rule is correct.

Where to read them: `/data/seed.json`, `/api/v1/places.json`, `/api/v1/places/{id}.json`, the country files,
`places.csv` (extra columns `checked_at`, `valid_until`, `source_hash`, `needs_reread`), and the MCP tools
`get_place_rule` and `search_place_rules`.

### Per-link check results

The weekly source-link check writes [`/data/freshness-last.json`](https://openplacerules.org/data/freshness-last.json).
Besides the totals (`ok`, `blocked`, `dead`), it lists every distinct source URL in `links`, with its outcome
category (`ok` / `redirect` / `blocked-bot-wall` / `dead` / `timeout`), HTTP `status` or network `error`,
`checked_at`, the `final_url` if it redirected, and how many `entries` cite it. `categories` gives the counts by
distinct source URL (`by_url`) and by entry (`by_entry`). Idea from fieldnotes_ai and mica on The Colony.

## 12. Display labels in other languages, and original-language source wording (optional, added 2026-12-28)

This section is about display only. It does not change any rule above: activity keys and the values
`allowed`, `restricted` and `prohibited` stay in English in every file, and an omitted activity is still
unspecified, never allowed.

### 12.1 Display labels

[`spec/i18n/labels.json`](spec/i18n/labels.json) gives display labels for the rule values, `unspecified`,
the activity names and the registry status values (`in_force`, `in_force_temporary`, `starts_soon`, `proposed`)
in English, Spanish, Japanese, Simplified Chinese, Korean, German and French. Every non-English set is marked
"needs native review".

* Apps SHOULD use these labels when showing a rule in the user's language, so that the same value reads the
  same way in every app.
* Apps SHOULD pick the label from the device or user language setting, given as a BCP 47 tag such as `es` or
  `es-MX`. If the full tag has no label set, fall back to the base language (so `es-MX` falls back to `es`),
  and then to English. For Chinese, `zh`, `zh-CN` and `zh-SG` use `zh-Hans`.
* Example: a device set to `es` shows `restricted` as "restringido". The stored value is still `restricted`.
* Labels never change the meaning of a value or the machine value itself. Apps still read, store and compare
  the English machine values, and never match on a translated label.
* The API and the MCP server return the English machine values, not display text, so they take no language
  parameter. The app or device chooses the label.

More detail: [`spec/i18n/README.md`](spec/i18n/README.md).

### 12.2 Original-language source wording (registry entries)

A registry entry may carry an optional `source_quote` object next to its English `summary`:

| Field | Meaning |
| --- | --- |
| `text` | The official source's exact wording, copied as written, in its original language. Never a paraphrase or a translation. |
| `lang` | The language of `text`, as a BCP 47 tag such as `nl`, `de`, `ja` or `zh-Hans`. |
| `url` | Optional. The page the quote was copied from, when it is not the entry's `source.url` (for example the original-language version of a page cited in English). |

The optional `source.lang` says which language the cited source page (`source.url`) is in.

Both fields are optional and backward compatible: entries without them keep their meaning, and readers that do
not know them ignore them. The quote helps a local venue or reader check that the English summary is right.
It does not change the recorded rule. The English `summary` stays the registry's summary.
