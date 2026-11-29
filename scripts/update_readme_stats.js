#!/usr/bin/env node
// Rewrites the counts inside <!-- stats:NAME -->...<!-- /stats --> blocks in README.md
// from the published registry (same numbers as /data/stats.json).
//   node scripts/update_readme_stats.js          rewrite README.md in place
//   node scripts/update_readme_stats.js --check  exit 1 if README.md is stale (used by the tests)
'use strict';
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const registry = require(path.join(root, 'lib/registry'));
const siteStats = require(path.join(root, 'lib/site_stats'));

const STATS_URL = 'https://openplacerules.org/data/stats.json';
const n = (x) => x.toLocaleString('en-US');

function blocks(f) {
  return {
    intro: `The registry is seeded with ${n(f.entries)} real rules taken from public sources (${f.jurisdictions} jurisdictions incl. the EU; ${n(f.official_sources)} from official sources; live figures in [stats.json](${STATS_URL})).`,
    seedfile: `${n(f.seed_entries)} seed entries`,
    data: `${n(f.entries)} entries in ${f.jurisdictions} jurisdictions (incl. the Vatican, Hong Kong, Taiwan, Switzerland, the EU, Czechia and South Africa): ${n(f.official_sources)} from official sources, ${n(f.secondary)} secondary (labelled). `
      + `By activity: camera glasses ${f.stated.camera_glasses}, recording ${f.stated.recording}, AI capture ${f.stated.ai_capture}, robots ${f.stated.robots}, drones ${f.stated.drones}. `
      + `${n(f.with_coordinates)} have coordinates; ${n(f.with_geometry)} have a circle or polygon. Live figures: [stats.json](${STATS_URL}).`,
    secondary: `${n(f.secondary)} entries`,
  };
}

function figures() {
  const pub = registry.loadPublished(path.join(root, 'data'));
  const f = siteStats.readmeFigures(pub);
  f.seed_entries = pub.entries.filter((e) => !(e.source && e.source.type === 'owner')).length;
  return f;
}

function render(text, f = figures()) {
  const b = blocks(f);
  const seen = new Set();
  const outText = text.replace(/<!-- stats:([a-z]+) -->[\s\S]*?<!-- \/stats -->/g, (m, name) => {
    if (!(name in b)) throw new Error('unknown README stats block: ' + name);
    seen.add(name);
    return `<!-- stats:${name} -->${b[name]}<!-- /stats -->`;
  });
  for (const k of Object.keys(b)) if (!seen.has(k)) throw new Error('README is missing the stats block: ' + k);
  return outText;
}

module.exports = { render, figures, blocks };

if (require.main === module) {
  const file = path.join(root, 'README.md');
  const cur = fs.readFileSync(file, 'utf8');
  const next = render(cur);
  if (process.argv.includes('--check')) {
    if (cur !== next) { console.error('README.md counts are stale: run node scripts/update_readme_stats.js'); process.exit(1); }
    console.log('README.md counts are current');
  } else if (cur !== next) { fs.writeFileSync(file, next); console.log('README.md counts updated'); } else console.log('README.md counts already current');
}
