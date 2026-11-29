// Single source for the published counts. scripts/build_growth.js writes these to
// /data/stats.json and /api/stats.json and fills every count shown on the site from them;
// scripts/update_readme_stats.js rewrites the README's stats blocks from the same numbers.
'use strict';
const core = require('./core');
const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones'];

// Jurisdictions are ordered by entry count (largest first), then by code.
function countriesOf(entries) {
  const by = {};
  for (const e of entries) (by[e.country] = by[e.country] || []).push(e);
  const countries = Object.keys(by).sort((a, b) => by[b].length - by[a].length || a.localeCompare(b));
  return { byCountry: by, countries };
}

function compute(published) {
  const entries = published.entries;
  const { byCountry, countries } = countriesOf(entries);
  return {
    generated: published.generated,
    entries: entries.length,
    jurisdictions: countries.length,
    owner_verified: entries.filter(core.isOwner).length,
    official_sources: entries.filter((e) => e.source && e.source.type === 'official').length,
    by_activity: Object.fromEntries(ACTS.map((a) => [a, Object.fromEntries(['prohibited', 'restricted', 'allowed'].map((v) => [v, entries.filter((e) => e.rules[a] === v).length]))])),
    by_jurisdiction: Object.fromEntries(countries.map((cc) => [cc, byCountry[cc].length])),
  };
}

// Extra figures used only in README prose (not part of stats.json).
function readmeFigures(published) {
  const entries = published.entries;
  const s = compute(published);
  const stated = (a) => entries.filter((e) => e.rules && e.rules[a]).length;
  return Object.assign({}, s, {
    secondary: entries.filter((e) => !(e.source && (e.source.type === 'official' || e.source.type === 'owner'))).length,
    with_coordinates: entries.filter((e) => e.location && e.location.lat != null).length,
    with_geometry: entries.filter((e) => e.geometry).length,
    stated: Object.fromEntries(ACTS.map((a) => [a, stated(a)])),
  });
}

module.exports = { ACTS, compute, countriesOf, readmeFigures };
