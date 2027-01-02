'use strict';
const test = require('node:test'), assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const front = require('../scripts/build_front_preview.js');
const preview = require('../lib/social_preview.js');

test('front-page preview follows data/stats.json and versions preview links', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-front-preview-'));
  fs.mkdirSync(path.join(out, 'data'));
  const build = (count) => {
    const entries = Array.from({ length: count }, (_, i) => ({ location: { lat: i === 0 ? null : 1 } }));
    fs.writeFileSync(path.join(out, 'data', 'stats.json'), JSON.stringify({ entries: count, jurisdictions: 2 }));
    fs.writeFileSync(path.join(out, 'data', 'seed.json'), JSON.stringify({ entries }));
    return front.built(out);
  };
  fs.writeFileSync(path.join(out, 'index.html'),
    '<meta property="og:image" content="https://openplacerules.org/' + preview.current + '">' +
    '<meta name="twitter:image" content="https://openplacerules.org/' + preview.current + '">');
  const first = build(3);
  const second = build(4);
  assert.notStrictEqual(first.version, second.version);
  for (const f of [preview.current, ...preview.legacy]) {
    const png = fs.readFileSync(path.join(out, f));
    assert.ok(png.equals(second.png), f);
    assert.ok(png.includes(Buffer.from('OpenPlaceRules preview: 4 of 4 entries; 1 shown in list only')), f);
  }
  const html = fs.readFileSync(path.join(out, 'index.html'), 'utf8');
  assert.strictEqual(html.split(preview.current + '?v=' + second.version).length - 1, 2);
  assert.ok(!html.includes(first.version));
});

test('full site build takes the front-page preview from its published stats', () => {
  const { execFileSync } = require('child_process');
  const root = path.join(__dirname, '..');
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-front-preview-build-'));
  execFileSync('node', [path.join(root, 'scripts', 'build_static.js'), out], { stdio: 'pipe' });
  execFileSync('node', [path.join(root, 'scripts', 'build_growth.js'), out], { stdio: 'pipe' });
  const stats = JSON.parse(fs.readFileSync(path.join(out, 'data', 'stats.json'), 'utf8'));
  const png = fs.readFileSync(path.join(out, preview.current));
  assert.ok(png.includes(Buffer.from('OpenPlaceRules preview: ' + stats.entries + ' of ' + stats.entries + ' entries;')));
  const home = fs.readFileSync(path.join(out, 'index.html'), 'utf8');
  assert.match(home, /property="og:image" content="https:.*og-front-2026-12-30[.]png[?]v=[a-f0-9]{12}"/);
});
