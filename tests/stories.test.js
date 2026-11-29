'use strict';
// /stories/: data stories rebuilt from the registry at every build.
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const st = require('../lib/stories.js');
const core = require('../lib/core.js');
const entries = require('../lib/registry').loadPublished(path.join(root, 'data')).entries;
const SITE = 'https://example.test';

test('story counts are honest: every selected entry is counted once, by its own rule', () => {
  for (const story of st.STORIES) {
    const s = st.compute(story, entries);
    const expect = entries.filter(story.select);
    assert.strictEqual(s.total, expect.length, story.slug);
    assert.ok(s.total > 0, story.slug + ' has data');
    assert.strictEqual(Object.values(s.by).reduce((a, b) => a + b, 0), s.total);
    assert.strictEqual(s.rows.reduce((n, r) => n + r.total, 0), s.total);
    assert.strictEqual(s.jurisdictions, new Set(expect.map((e) => e.country)).size);
    for (const v of st.VALUES) assert.strictEqual(s.by[v], expect.filter((e) => st.valueOf(e, story.activity) === v).length, story.slug + ' ' + v);
    const lede = story.lede(s);
    assert.ok(lede.includes(String(s.total)) && lede.includes(String(s.jurisdictions)), lede);
    assert.ok(!/\b1 (say|restrict|state|do)\b/.test(lede), 'singular verbs: ' + lede);
  }
  assert.ok(st.isAirportRule({ kind: 'airport', rules: { drones: 'prohibited' }, name: 'X' }));
  assert.ok(!st.isAirportRule({ kind: 'airport', rules: { recording: 'prohibited' }, name: 'X' }), 'needs a drone rule');
  assert.ok(!st.isAirportRule({ kind: 'theme_park', rules: { drones: 'prohibited' }, name: 'Airport Land' }));
});

test('chart SVG: accessible, self-contained, bars match the counts', () => {
  for (const story of st.STORIES) {
    const s = st.compute(story, entries), svg = st.chartSvg(story, s, '2026-11-29');
    assert.match(svg, /^<svg xmlns="http:\/\/www\.w3\.org\/2000\/svg"[^>]*role="img"/);
    assert.ok(svg.includes(`<title>${story.title.replace(/&/g, '&amp;')}: ${s.total} entries in ${s.jurisdictions} jurisdictions</title>`));
    assert.ok(!/<image|href=|@import|url\(/.test(svg), 'self-contained');
    const segs = [...svg.matchAll(/<rect x="[\d.]+" y="\d+" width="[\d.]+" height="30" fill="#[0-9A-F]{6}"><title>[^<]*: (\d+) /g)].reduce((n, m) => n + Number(m[1]), 0);
    assert.strictEqual(segs, s.total, story.slug + ' segments add up');
    assert.ok(svg.includes('not legal advice'));
  }
});

test('build: /stories/ pages with chart, table, method, caveats, disclaimer and cite/embed', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-stories-'));
  const env = Object.assign({}, process.env, { SITE_URL: SITE });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const index = fs.readFileSync(path.join(out, 'stories/index.html'), 'utf8');
  const sm = fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8');
  assert.ok(sm.includes(`<loc>${SITE}/stories/</loc>`));
  for (const story of st.STORIES) {
    const s = st.compute(story, entries);
    const dir = path.join(out, 'stories', story.slug);
    const html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
    assert.ok(index.includes(`href="${story.slug}/"`), story.slug);
    assert.ok(sm.includes(`<loc>${SITE}/stories/${story.slug}/</loc>`), story.slug);
    for (const x of ['<img src="chart.svg"', 'href="chart.png"', 'href="data.csv"', '<h2>Method</h2>', '<h2>Caveats</h2>', 'not legal advice', 'Embed this chart', 'Cite', 'ODbL-1.0', `${SITE}/stories/${story.slug}/chart.svg`])
      assert.ok(html.includes(x), `${story.slug}: ${x}`);
    const rows = (html.match(/<tr><td><a href="\.\.\/\.\.\/p\//g) || []).length;
    assert.strictEqual(rows, s.total, story.slug + ' one table row per entry');
    for (const e of s.list) assert.ok(html.includes(`href="../../p/${e.id}/"`) && (!e.source.url || html.includes(`href="${e.source.url.replace(/&/g, '&amp;')}"`)), e.id + ' source link');
    assert.ok(fs.readFileSync(path.join(dir, 'chart.svg'), 'utf8').startsWith('<svg'));
    assert.strictEqual(fs.readFileSync(path.join(dir, 'chart.png')).slice(1, 4).toString(), 'PNG');
    assert.strictEqual(fs.readFileSync(path.join(dir, 'data.csv'), 'utf8').trim().split('\n').length, s.total + 1);
  }
  assert.ok(/href="\.\.\/stories\/">Stories<\/a>/.test(fs.readFileSync(path.join(out, 'press/index.html'), 'utf8')), 'nav link');
  assert.ok(fs.readFileSync(path.join(out, 'llms.txt'), 'utf8').includes(`${SITE}/stories/`));
  assert.ok(index.includes(core.DISCLAIMER.slice(0, 40).replace(/&/g, '&amp;')) || index.includes('not legal advice'));
});
