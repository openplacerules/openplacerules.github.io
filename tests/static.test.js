'use strict';
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const core = require('../lib/core.js');
test('static build produces a self-contained site whose data runs check() client-side', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-static-'));
  execFileSync('node', [path.join(__dirname, '../scripts/build_static.js'), out]);
  for (const f of ['index.html', 'lib/core.js', 'vendor/leaflet.js', 'data/seed.json', 'spec/SPEC.md', 'spec/place-rules.schema.json', 'LICENSE.txt', 'licenses/ODbL-1.0.txt', 'data/ATTRIBUTION.md', 'claim.html', 'submit.html'])
    assert.ok(fs.existsSync(path.join(out, f)), f);
  assert.ok(!fs.existsSync(path.join(out, 'data/claims.json')));
  const seed = JSON.parse(fs.readFileSync(path.join(out, 'data/seed.json'), 'utf8'));
  assert.ok(seed.entries.length >= 150);
  const r = core.check(seed.entries, { lat: 13.69, lng: 100.75, activity: 'drones' }); // Suvarnabhumi
  assert.strictEqual(r.answer, 'prohibited');
  assert.ok(!/fetch\('api\//.test(fs.readFileSync(path.join(out, 'claim.html'), 'utf8')));
  fs.rmSync(out, { recursive: true, force: true });
});

test('static build includes meta/OG, favicon, robots, sitemap, 404 (CNAME only when WRITE_CNAME=1)', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-static-'));
  const env = Object.assign({}, process.env, { WRITE_CNAME: '' });
  execFileSync('node', [path.join(__dirname, '../scripts/build_static.js'), out], { env });
  const rd = (f) => fs.readFileSync(path.join(out, f), 'utf8');
  for (const f of ['.nojekyll', '_headers', '404.html', 'robots.txt', 'sitemap.xml', 'favicon.svg', 'favicon.ico', 'apple-touch-icon.png', 'og.png', 'og-front-2026-12-12.png', 'spec/examples/index.html'])
    assert.ok(fs.existsSync(path.join(out, f)), f);
  assert.ok(!fs.existsSync(path.join(out, 'CNAME')), 'CNAME is omitted unless WRITE_CNAME=1');
  assert.match(rd('robots.txt'), /Sitemap: https:\/\/openplacerules\.org\/sitemap\.xml/);
  assert.match(rd('sitemap.xml'), /<loc>https:\/\/openplacerules\.org\/<\/loc>/);
  for (const f of ['index.html', 'spec.html', 'claim.html', 'submit.html']) {
    const h = rd(f);
    assert.match(h, /<title>[^<]*OpenPlaceRules/, f);
    assert.ok(h.replace(/([.]png)[?]v=[a-f0-9]+/g, '$1').includes('property="og:image" content="https://openplacerules.org/' + require('../lib/social_preview.js').current + '"'), f);
    if (f === 'index.html') assert.match(h.replace(/([.]png)[?]v=[a-f0-9]+/g, '$1'), /name="twitter:image" content="https:[/][/]openplacerules[.]org[/]og-front-2026-12-30[.]png"/);
    assert.match(h, /rel="canonical" href="https:\/\/openplacerules\.org\//, f);
    assert.match(h, /rel="icon"/, f);
  }
  assert.match(rd('404.html'), /href="\/style\.css"/);
  assert.ok(!/local preview/.test(rd('index.html')));
  assert.ok(!/Place Rules/.test(rd('index.html') + rd('spec.html') + rd('claim.html')));
  fs.rmSync(out, { recursive: true, force: true });
});

test('WRITE_CNAME=1 emits a CNAME for the custom domain', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-cname-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://openplacerules.org', WRITE_CNAME: '1' });
  execFileSync('node', [path.join(__dirname, '../scripts/build_static.js'), out], { env });
  assert.strictEqual(fs.readFileSync(path.join(out, 'CNAME'), 'utf8').trim(), 'openplacerules.org');
  assert.match(fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8'), /<loc>https:\/\/openplacerules\.org\/<\/loc>/);
  fs.rmSync(out, { recursive: true, force: true });
});

test('static build publishes the registry own /.well-known/place-rules.json and a directory index', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-wellknown-'));
  execFileSync('node', [path.join(__dirname, '../scripts/build_static.js'), out]);
  const raw = fs.readFileSync(path.join(out, '.well-known/place-rules.json'), 'utf8');
  const doc = JSON.parse(raw);
  assert.strictEqual(doc.spec, 'place-rules/0.1');
  assert.strictEqual(doc.place.name, 'OpenPlaceRules');
  assert.deepStrictEqual(doc.rules, {});
  assert.match(doc.conditions, /not a physical venue/);
  assert.strictEqual(doc.contact.email, 'hello@openplacerules.org');
  assert.match(doc.contact.url, /github\.com\/openplacerules\/openplacerules\.github\.io\/issues/);
  const { validate } = require('../lib/validate');
  const v = validate(doc);
  assert.ok(v.valid, (v.errors || []).join('; '));
  assert.ok(fs.existsSync(path.join(out, '.well-known/index.html')));
  assert.match(fs.readFileSync(path.join(out, '.well-known/index.html'), 'utf8'), /place-rules\.json/);
  assert.match(fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8'), /\.well-known\/place-rules\.json/);
  assert.match(fs.readFileSync(path.join(out, '_headers'), 'utf8'), /\/\.well-known\/\*/);
  fs.rmSync(out, { recursive: true, force: true });
});
