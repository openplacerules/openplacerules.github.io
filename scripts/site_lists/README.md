# Site lists: how they were made

`data/site_lists/<entry-id>.json` holds the sites of one chain or operator, read from that organisation's
own official location pages, with `source_url`, `retrieved`, `list_basis`, `method`, `robots_terms` and any
pages or sites left out (`skipped_pages`, `not_added`). `scripts/add_sites_phase13.py` merges them into
`data/seed.json` (`sites` and `site_list`).

Rules followed for every list (30 Nov 2026):

- Only official public location pages. robots.txt and the site's terms were read first; a site whose terms
  forbid automated collection was skipped (Soho House: its website terms forbid robots, scrapers and data
  mining, so it has no site list).
- One request at a time, at least 2 seconds apart, with a user agent naming openplacerules.org; every page
  was fetched once and cached (`gentle.py`).
- Coordinates published on the page (schema.org GeoCoordinates, or the court finder's map link) are used as
  given. Where a page gives none, the printed address was geocoded with OpenStreetMap Nominatim within its
  usage policy (at most 1 request per second, identifying user agent, results cached, attribution in
  `data/ATTRIBUTION.md`). An address that geocoded only to a street or not at all was left out.
- Park outlines (Royal Parks) are OpenStreetMap polygons from Nominatim, simplified and rounded to 5 decimals.

The fetch and extraction scripts used are kept here for reference; they read and write a local working
directory and are not part of the build.
