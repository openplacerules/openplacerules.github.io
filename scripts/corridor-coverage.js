#!/usr/bin/env node
// City corridor coverage tracker.
//   node scripts/corridor-coverage.js            readable summary for the SF Bay Area, London and NYC corridors
//   node scripts/corridor-coverage.js --json     the same as JSON (counts, categories, gaps, entry ids)
//   node scripts/corridor-coverage.js --packs D  also write the city packs into D/api/packs/ (the site build does this)
'use strict';
const path = require('path');
const C = require('../lib/corridors');
const registry = require('../lib/registry');
const root = path.join(__dirname, '..');
const args = process.argv.slice(2);

const published = registry.loadPublished(path.join(root, 'data'));
const cov = C.coverage(published.entries);

if (args.includes('--json')) {
  console.log(JSON.stringify({ data_generated: published.generated || null, gap_threshold: C.GAP_MIN, corridors: cov.map((r) => ({
    corridor: r.corridor.id, name: r.corridor.name, count: r.members.length, wider_rules: r.wider.length,
    categories: Object.fromEntries(C.CATEGORY_KEYS.map((k) => [k, r.categories[k].count])),
    gaps: r.gaps, entries: Object.fromEntries(C.CATEGORY_KEYS.map((k) => [k, r.categories[k].entries])),
  })) }, null, 2));
} else {
  console.log(`OpenPlaceRules corridor coverage (dataset generated ${published.generated || 'unknown'}; a category with fewer than ${C.GAP_MIN} entries is a gap)`);
  for (const r of cov) {
    console.log(`\n${r.corridor.name} (${r.corridor.id}): ${r.members.length} entries in the corridor, plus ${r.wider.length} wider country/state rules`);
    for (const k of C.CATEGORY_KEYS) console.log(`  ${r.categories[k].label.padEnd(40)} ${String(r.categories[k].count).padStart(3)}`);
    console.log(`  gaps: ${r.gaps.map((g) => `${g.label} (${g.count}, ${g.status})`).join('; ') || 'none'}`);
  }
}
const pi = args.indexOf('--packs');
if (pi >= 0 && args[pi + 1]) console.error(JSON.stringify(C.buildPacks(path.resolve(args[pi + 1]), published)));
