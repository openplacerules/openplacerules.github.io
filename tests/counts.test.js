'use strict';
// Counts on the site must come from the build-time stats (same as /data/stats.json), never be typed in.
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');

// "315 entries", "35 jurisdictions", "287 from official sources", "1,200 source-linked rules", "in 42 countries"...
const HARD_COUNT = /\b\d{2,}(?:,\d{3})*\+?\s+(?:[a-z-]+\s+){0,2}(?:entries|rules|places|jurisdictions|countries)\b|\b\d{2,}\s+from official sources\b/i;

function templateFiles() {
  const list = ['scripts/build_static.js', 'scripts/build_growth.js', 'lib/badge.js', 'lib/site_stats.js', 'server.js', 'mcp-server.js'];
  const walk = (d) => { for (const f of fs.readdirSync(path.join(root, d), { withFileTypes: true })) {
    const rel = path.join(d, f.name);
    if (f.isDirectory()) { if (f.name !== 'vendor') walk(rel); } else if (/\.(html|js|css|md|txt)$/.test(f.name)) list.push(rel);
  } };
  walk('web');
  return list.filter((f) => fs.existsSync(path.join(root, f)));
}

test('HARD_COUNT catches the kinds of numbers that went stale before', () => {
  for (const s of ['seeded with 315 real rules', '35 jurisdictions incl. the EU', '287 from official sources', 'a registry of 435 source-linked rules', '1,024 entries'])
    assert.match(s, HARD_COUNT, s);
  for (const s of ['${entries.length} places', 'the first 10 are listed', 'limit=5000', '1,000 m from the boundary']) assert.doesNotMatch(s, HARD_COUNT, s);
});

test('no hardcoded entry or jurisdiction count in the site templates', () => {
  const hits = [];
  for (const f of templateFiles()) fs.readFileSync(path.join(root, f), 'utf8').split('\n').forEach((line, i) => {
    const m = line.match(HARD_COUNT);
    if (m) hits.push(`${f}:${i + 1}: "${m[0]}"`);
  });
  assert.deepStrictEqual(hits, [], 'use the build stats (lib/site_stats.js) instead of typing a count:\n' + hits.join('\n'));
});

test('README counts match the published registry (run scripts/update_readme_stats.js after data changes)', () => {
  const r = require('../scripts/update_readme_stats.js');
  const readme = fs.readFileSync(path.join(root, 'README.md'), 'utf8');
  assert.strictEqual(r.render(readme), readme, 'README.md stats blocks are stale: run node scripts/update_readme_stats.js');
  const f = r.figures();
  assert.ok(readme.includes(`seeded with ${f.entries.toLocaleString('en-US')} real rules`) && readme.includes(`${f.jurisdictions} jurisdictions`));
  assert.ok(readme.includes('https://openplacerules.org/data/stats.json'), 'README links the live stats');
  // outside the generated blocks, the summary paragraph carries no count
  const outside = readme.replace(/<!-- stats:[a-z]+ -->[\s\S]*?<!-- \/stats -->/g, '');
  const top = outside.split('\n## ')[0];
  assert.doesNotMatch(top, HARD_COUNT, 'README intro');
});

test('built pages show the same counts as /data/stats.json', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-counts-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test' });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const st = JSON.parse(fs.readFileSync(path.join(out, 'data/stats.json'), 'utf8'));
  const published = require('../lib/registry').loadPublished(path.join(root, 'data'));
  const { link_check_run_at, link_check_url, ...counts } = st;
  assert.deepStrictEqual(counts, require('../lib/site_stats').compute(published));
  assert.ok(link_check_run_at === null || !isNaN(Date.parse(link_check_run_at)), 'link_check_run_at is a timestamp or null');
  assert.match(link_check_url, /\/data\/freshness\.json$/);
  assert.deepStrictEqual(JSON.parse(fs.readFileSync(path.join(out, 'api/stats.json'), 'utf8')), st);

  const home = fs.readFileSync(path.join(out, 'index.html'), 'utf8');
  assert.ok(home.includes(`<b data-stat="entries">${st.entries}</b>`) && home.includes(`<b data-stat="jurisdictions">${st.jurisdictions}</b>`) && home.includes(`<b data-stat="owner_verified">${st.owner_verified}</b>`), 'home stat line');
  for (const k of ['description']) {
    const m = home.match(new RegExp(`<meta (?:name|property)="${k}" content="([^"]*)"`));
    assert.ok(m && m[1].includes(`${st.entries} source-linked entries in ${st.jurisdictions} jurisdictions`), k);
  }
  // og/twitter descriptions (link previews, e.g. the LinkedIn card) carry no entry counts
  for (const k of ['og:description', 'twitter:description']) {
    const m = home.match(new RegExp(`<meta (?:name|property)="${k}" content="([^"]*)"`));
    assert.ok(m && !/source-linked entries in \d+ jurisdictions/.test(m[1]), k);
  }
  const press = fs.readFileSync(path.join(out, 'press/index.html'), 'utf8');
  assert.ok(press.includes(`(${st.entries} places, ${st.jurisdictions} jurisdictions)`), 'press title');
  assert.ok(press.includes(`${st.entries} entries in ${st.jurisdictions} jurisdictions`), 'press description');
  assert.ok(press.includes(`<b>Source-linked rules</b><span>${st.entries}</span>`) && press.includes(`<b>Jurisdictions</b><span>${st.jurisdictions}</span>`), 'press figures');
  assert.ok(fs.readFileSync(path.join(out, 'llms.txt'), 'utf8').includes(`registry of ${st.entries} source-linked rules in ${st.jurisdictions} jurisdictions (${st.owner_verified} verified by the owner)`), 'llms.txt');
  assert.ok(fs.readFileSync(path.join(out, 'stats/index.html'), 'utf8').includes(`${st.entries} places, ${st.jurisdictions} jurisdictions`), 'stats page');
  // the home page template itself has no numbers in the stat slots
  assert.match(fs.readFileSync(path.join(root, 'web/index.html'), 'utf8'), /<b data-stat="entries"><\/b>/);
});
