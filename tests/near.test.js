'use strict';
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const near = require('../web/growth/near.js');
const core = require('../lib/core.js');

const E = (id, lat, lng, extra) => Object.assign({ id, name: id, country: 'TH', kind: 'venue', rules: { drones: 'prohibited' },
  location: { lat, lng }, geometry: null, source: { url: 'https://example.org/' + id, publisher: 'Pub ' + id } }, extra || {});
const BKK = [13.7563, 100.5018];

test('near: haversine distances match known values and lib/core', () => {
  assert.strictEqual(near.haversineKm(10, 20, 10, 20), 0);
  const bkkTokyo = near.haversineKm(BKK[0], BKK[1], 35.6762, 139.6503);
  assert.ok(Math.abs(bkkTokyo - 4600) < 30, 'Bangkok-Tokyo ~4600 km, got ' + bkkTokyo);
  assert.ok(Math.abs(near.haversineKm(0, 0, 0, 1) - 111.2) < 0.2, 'one degree of longitude at the equator');
  assert.ok(Math.abs(near.haversineKm(51.5, -0.12, 48.85, 2.35) * 1000 - core.haversine(51.5, -0.12, 48.85, 2.35)) < 200, 'agrees with lib/core');
  assert.ok(Math.abs(near.haversineKm(0, 179.5, 0, -179.5) - 111.2) < 0.2, 'wraps the antimeridian');
});

test('near: sorts nearest first, skips entries without coordinates and ended rules, honours limit', () => {
  const entries = [E('far', 35.68, 139.65), E('close', 13.75, 100.50), E('mid', 18.79, 98.98),
    E('nocoords', null, null), E('ended', 13.7563, 100.5018, { expires: '2000-01-01' }),
    E('circle', null, null, { geometry: { type: 'circle', center: [13.80, 100.55], radius_m: 500 } })];
  const r = near.nearest(entries, BKK[0], BKK[1], { today: '2026-11-29' });
  assert.deepStrictEqual(r.map((x) => x.e.id), ['close', 'circle', 'mid', 'far']);
  for (let i = 1; i < r.length; i++) assert.ok(r[i - 1].km <= r[i].km);
  assert.deepStrictEqual(near.nearest(entries, BKK[0], BKK[1], { limit: 2, today: '2026-11-29' }).map((x) => x.e.id), ['close', 'circle']);
  // ties break by name
  const tie = near.nearest([E('b', 1, 1), E('a', 1, 1)], 0, 0);
  assert.deepStrictEqual(tie.map((x) => x.e.id), ['a', 'b']);
  assert.throws(() => near.nearest(entries, NaN, 0));
  assert.throws(() => near.nearest(entries, 91, 0));
});

test('near: country-level fallback, likely country and local city search', () => {
  const entries = [E('th-point', 13.75, 100.5), E('th-wide', null, null), E('jp-wide', null, null, { country: 'JP' }),
    E('eu-wide', null, null, { country: 'EU' }), E('nl-venue', null, null, { country: 'NL' }),
    E('ams', 52.37, 4.9, { country: 'NL', region: 'North Holland', location: { lat: 52.37, lng: 4.9, geocode_query: 'Amsterdam, Netherlands' } })];
  assert.deepStrictEqual(near.countryWide(entries, 'TH').map((e) => e.id), ['th-wide']);
  assert.deepStrictEqual(near.countryWide(entries, 'nl').map((e) => e.id), ['eu-wide', 'nl-venue'], 'EU rules apply in member states');
  assert.deepStrictEqual(near.inCountryList(entries, 'NL').map((e) => e.id), ['ams', 'eu-wide', 'nl-venue']);
  const sorted = near.nearest(entries, 13.7, 100.4);
  assert.strictEqual(near.likelyCountry(sorted), 'TH');
  assert.strictEqual(near.likelyCountry(near.nearest(entries, -60, -40)), null, 'no country guess far from every point');
  const hit = near.findPlace(entries, 'amsterdam');
  assert.deepStrictEqual([hit.lat, hit.lng], [52.37, 4.9]);
  assert.strictEqual(near.findPlace(entries, 'north holland').lat, 52.37);
  assert.strictEqual(near.findPlace(entries, 'zzzz-nowhere'), null);
  assert.strictEqual(near.findPlace(entries, 'a'), null, 'too short');
});

test('near: display copy never grants permission, distances format, cards escape data and link sources', () => {
  assert.strictEqual(near.formatDistance(0.004), '10 m');
  assert.strictEqual(near.formatDistance(0.456), '460 m');
  assert.strictEqual(near.formatDistance(3.21), '3.2 km');
  assert.strictEqual(near.formatDistance(4600.4), '4,600 km');
  assert.strictEqual(near.displayVal('allowed'), 'source: permitted');
  assert.strictEqual(near.displayVal('prohibited'), 'source: not permitted');
  assert.strictEqual(near.displayVal(undefined), 'not stated');
  const html = near.cardHtml(E('x', 1, 1, { name: '<script>alert(1)</script>', source: { url: 'javascript:alert(1)' } }), 1.5, '../');
  assert.ok(!html.includes('<script>alert') && !html.includes('javascript:'), 'escaped, unsafe URL dropped');
  const ok = near.cardHtml(E('y', 1, 1, { rules: { camera_glasses: 'prohibited', drones: 'restricted' } }), 0.2, '../');
  assert.ok(ok.includes('href="../p/y/"') && ok.includes('href="https://example.org/y"') && ok.includes('200 m'));
  assert.ok(ok.includes('Camera glasses') && ok.includes('source: restricted') && ok.includes('Not stated: Recording / photos'));
  assert.ok(near.cardHtml(E('z', null, null), null).includes('country-wide'));
});

test('near: real data has enough located entries and every located entry gets a finite distance', () => {
  const seed = require('../lib/registry').loadPublished(path.join(root, 'data'));
  const r = near.nearest(seed.entries, BKK[0], BKK[1], { today: '2000-01-01' });
  assert.strictEqual(r.length, seed.entries.filter((e) => near.isOwnSites(e) ? near.sitesOf(e).length : near.pointOf(e)).length);
  assert.ok(r.length >= seed.entries.length * 0.6, 'most entries have coordinates');
  assert.ok(r.every((x) => Number.isFinite(x.km)));
});

test('near: the built /near/ page asks before locating, sends nothing, and is linked from the nav and home page', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-near-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test' });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const html = fs.readFileSync(path.join(out, 'near/index.html'), 'utf8');
  assert.ok(html.includes('<link rel="canonical" href="https://example.test/near/">'));
  assert.ok(html.includes('Your location never leaves your device') && /not legal advice/i.test(html));
  assert.ok(html.includes('src="../growth/near.js"') && fs.existsSync(path.join(out, 'growth/near.js')));
  assert.ok(html.includes('#EA580C'), 'orange brand');
  assert.ok(!/google-analytics|googletagmanager|gtag\(|plausible|<script[^>]+src="https?:/i.test(html), 'no trackers or third-party scripts');
  const js = fs.readFileSync(path.join(root, 'web/growth/near.js'), 'utf8');
  assert.ok(!/localStorage|sessionStorage|document\.cookie|sendBeacon|XMLHttpRequest|history\.(push|replace)State/.test(js), 'location is never stored or put in the URL');
  const fetches = [...js.matchAll(/fetch\(([^,)]+)/g)].map((m) => m[1].trim());
  assert.deepStrictEqual(fetches, ["up + 'data/seed.json'"], 'the only request is the site\'s own data file');
  // geolocation is only requested inside the button's click handler
  const geo = js.indexOf('getCurrentPosition'), click = js.indexOf("btn.addEventListener('click'");
  assert.ok(click > 0 && geo > click && js.indexOf('getCurrentPosition', geo + 1) === -1);
  assert.ok(fs.readFileSync(path.join(out, 'press/index.html'), 'utf8').includes('href="../near/">Near me</a>'), 'growth nav links /near/');
  assert.ok(fs.readFileSync(path.join(out, 'index.html'), 'utf8').includes('href="near/">Near me</a>'), 'home page links /near/');
  assert.ok(fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8').includes('<loc>https://example.test/near/</loc>'));
  assert.ok(!/presale|pre-sale|deflationary|\btoken sale\b|airdrop|cryptocurrency/i.test(html), 'no token talk');
});

test('near: chains and operators are listed separately and count only at their listed sites', () => {
  const seed = require('../lib/registry').loadPublished(path.join(root, 'data'));
  for (const e of seed.entries) { const bare = Object.assign({}, e); delete bare.applies_at; assert.strictEqual(near.isOwnSites(e), core.isOwnSites(e), e.id); assert.strictEqual(near.isOwnSites(bare), core.isOwnSites(bare), 'detected ' + e.id); }
  const CX = [51.5074, -0.1278]; // Charing Cross
  const main = near.nearest(seed.entries, CX[0], CX[1], { today: '2026-12-01' });
  assert.ok(!main.some((x) => near.isOwnSites(x.e) && !x.site), 'no chain by its representative point in the main list');
  const jk = main.find((x) => x.e.id === 'jeremy-king-restaurants-london');
  assert.ok(jk && jk.site.name === 'The Park' && jk.km > 3, 'Jeremy King listed at The Park, Queensway, not at central London');
  const chains = near.chainsNear(seed.entries, CX[0], CX[1], { today: '2026-12-01' });
  assert.ok(chains.some((x) => x.e.id === 'soho-house-uk'), 'soho-house-uk listed separately (no site list)');
  for (const id of ['atg-theatres-uk', 'puregym-uk-clubs', 'courts-and-tribunals-of-england-and-wales-hmcts']) {
    assert.ok(!chains.some((x) => x.e.id === id), id + ' has London sites, so it is not in the separate list');
    const m = main.find((x) => x.e.id === id); assert.ok(m && m.site && m.km < 3, id + ' listed at its nearest site');
  }
  assert.ok(!chains.some((x) => x.e.id === 'jeremy-king-restaurants-london'), 'a chain with a nearby listed site is in the main list instead');
  const card = near.cardHtml(chains[0].e, chains[0].km, '../', { chain: true });
  assert.match(card, /Applies only at .*own sites/);
  const prop = near.cardHtml({ id: 'p', name: 'P', status: 'proposed', rules: {}, source: {} }, 1, '../');
  assert.match(prop, /Proposed, not in force/);
});
