# Owner-verified place-rules files

Two kinds of file live here:

1. **Entry verification records** (`"kind": "entry-verification"`), written and
   committed by `scripts/verify_owner.js` from `.github/workflows/verify-owner.yml`
   (daily, or on the "Verify my place" issue form). A record says that `<domain>`
   proved one or more existing entries with a token from https://openplacerules.org/verify/
   (SPEC.md section 7.3). `lib/registry.js` then marks those entries
   `verified by owner (<method>, <verified_at>)` and adds `owner_verification`.
   A lapsed record leaves the entry reported, with a note. Records hold only the
   domain, entry ids, method and dates: no names, emails or GitHub usernames.
2. **Owner rules files** from the older claim flow, described below.

Each `*.json` file in this directory is a place whose operator has proven
control of the domain, as described in SPEC.md section 7.

The static site build (`scripts/build_static.js` + `scripts/build_growth.js`)
merges these records into the published registry. An owner file overrides any
reported seed entry listed in its `supersedes` array; the reported entry is
kept as history (`superseded_by`).

Files are written by `scripts/verify_claim.js` (run from
`.github/workflows/verify-claim.yml` on issues labelled `claim`) and by the
local claim API. Do not add or edit them by hand unless you have run the
verifier against the live domain.

## Badge status

The venue badge at `/badge/<id>.svg` (see `lib/badge.js` and `/badges/`) reads
**owner-verified** (shown as "verified by owner", with the date for entry verification records) only for entries backed by a file in this directory: their
`verification` field starts with `verified by owner (...)`. A record marked
`stale` and every reported seed entry (`reported, unverified by owner`) show
**listed**. A reported entry that an owner file supersedes keeps its badge URL,
which then shows the owner file's status.
