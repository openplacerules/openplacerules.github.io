# Data attribution

`data/seed.json` is licensed under the Open Database License 1.0 (ODbL), see `licenses/ODbL-1.0.txt`.

- **Boundaries and geocoded points:** © OpenStreetMap contributors, available under the ODbL
  (https://www.openstreetmap.org/copyright), retrieved via the Nominatim API. Polygons are simplified.
- **Site lists** (`data/site_lists/*.json`, merged into `sites` by `scripts/add_sites_phase13.py`): names,
  addresses and coordinates of a chain's or operator's sites, read from its own official location pages, with
  the list page and retrieval date recorded in each file. Where a page publishes coordinates they are used as
  given; otherwise the printed address is geocoded with Nominatim (© OpenStreetMap contributors). Park outlines
  are OpenStreetMap polygons (ODbL). Court and tribunal locations from GOV.UK Find a Court or Tribunal contain
  public sector information licensed under the Open Government Licence v3.0.
- **Rules:** each entry is a short factual summary written for this registry, with a link to the public
  source it was taken from (`source.url`, `source.publisher`, `source.type`). Entries marked
  `secondary` rely on a news or aggregator page rather than the rule-maker's own publication.
  No source text is redistributed; check the linked source before relying on an entry.
- **Owner-verified entries** come from the owner's own `/.well-known/place-rules.json` and stay
  the owner's statement of their rules.

Wikidata item ids (the `wikidata` field) come from Wikidata, whose data is CC0 1.0 (https://www.wikidata.org/wiki/Wikidata:Licensing). We record only the id.
