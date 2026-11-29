'use strict';
// /og/<id>.png share cards: one 1200x630 PNG per entry, wired into og:image / twitter:image.
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const { cardSvg } = require('../lib/og_card.js');
const entries = require('../lib/registry').loadPublished(path.join(root, 'data')).entries;
const SITE = 'https://example.test';

function pngSize(buf) {
  assert.strictEqual(buf.slice(0, 8).toString('hex'), '89504e470d0a1a0a', 'PNG signature');
  assert.strictEqual(buf.slice(12, 16).toString(), 'IHDR');
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

test('card SVG: name, country, five statuses with "Not stated", source domain, brand', () => {
  const e = entries.find((x) => x.id === 'rijksmuseum');
  const svg = cardSvg(e);
  assert.strictEqual(svg, cardSvg(JSON.parse(JSON.stringify(e))), 'deterministic');
  for (const s of ['Rijksmuseum', 'Netherlands', 'Glasses', 'Recording', 'AI capture', 'Robots', 'Drones', '>Restricted<', '>stated<', 'Source: rijksmuseum.nl', 'openplacerules.org', '#EA580C', 'Not legal advice', 'width="1200" height="630"'])
    assert.ok(svg.includes(s), s);
  assert.ok(!/<image|href=|https?:\/\/(?!www\.w3\.org)/.test(svg), 'self-contained');
  const evil = cardSvg({ id: 'x', name: 'A <script>&"', country: 'TH', rules: { drones: 'prohibited' }, source: { url: 'https://example.org/x' } });
  assert.ok(evil.includes('A &lt;script&gt;&amp;&quot;') && evil.includes('>permitted<'));
  const long = cardSvg({ id: 'y', name: 'word '.repeat(80), country: 'GB', rules: {}, source: {} });
  assert.ok(long.includes('…'), 'long names are cut, not overflowed');
});

test('build: /og/<id>.png for every entry, 1200x630, linked from its /p/ page', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-og-'));
  const env = Object.assign({}, process.env, { SITE_URL: SITE });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  assert.strictEqual(fs.readdirSync(path.join(out, 'og')).length, entries.length);
  for (const e of entries) {
    assert.deepStrictEqual(pngSize(fs.readFileSync(path.join(out, 'og', e.id + '.png'))), [1200, 630], e.id);
    const html = fs.readFileSync(path.join(out, 'p', e.id, 'index.html'), 'utf8');
    for (const m of [`<meta property="og:image" content="${SITE}/og/${e.id}.png">`, '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
      '<meta name="twitter:card" content="summary_large_image">', `<meta name="twitter:image" content="${SITE}/og/${e.id}.png">`, '<meta property="og:image:alt" content="'])
      assert.ok(html.includes(m), e.id + ' ' + m);
  }
  // a second run is served from the content-hash cache
  const again = execFileSync('node', [path.join(root, 'scripts/build_og.js'), out]).toString();
  assert.match(again, /\(0 rendered, \d+ from cache\)/);
});
