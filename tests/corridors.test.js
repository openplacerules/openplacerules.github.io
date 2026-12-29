'use strict';
// City corridor coverage and packs (lib/corridors.js, scripts/corridor-coverage.js).
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const C = require('../lib/corridors.js');
const published = require('../lib/registry').loadPublished(path.join(root, 'data'));
const byId = (id) => published.entries.find((e) => e.id === id);
const corr = (id) => C.corridorById(id);

test('corridor membership: city places in, neighbour states and other cities out', () => {
  assert.ok(C.membership(corr('sf-bay-area'), byId('oracle-park')).member);
  assert.ok(C.membership(corr('sf-bay-area'), byId('stanford-university-assessments-smart-glasses-guidance')).member);
  assert.ok(C.membership(corr('london'), byId('british-museum')).member);
  assert.ok(C.membership(corr('london'), byId('london-gatwick-airport-5-km-drone-restricted-zone')).member, 'Gatwick is a London-corridor airport');
  assert.ok(C.membership(corr('london'), byId('tate-galleries')).member, 'a chain with listed sites in London');
  assert.ok(C.membership(corr('nyc'), byId('mta-new-york-filming-photography-and-audio-recording')).member);
  assert.ok(C.membership(corr('nyc'), byId('new-york-city-parks-aviation-and-model-aircraft')).member, 'named NYC entry without a map point');
  assert.ok(!C.membership(corr('nyc'), byId('hoboken-delivery-robot-pilot-personal-delivery-devices')).member, 'Hoboken is in New Jersey');
  assert.ok(!C.membership(corr('london'), byId('windsor-castle')).member, 'Windsor is outside Greater London');
  assert.ok(!C.membership(corr('sf-bay-area'), byId('los-angeles-delivery-robot-permit-pilot')).member);
  assert.ok(!C.membership(corr('sf-bay-area'), byId('new-york-city-parks-aviation-and-model-aircraft')).member);
});

test('categories follow the corridor brief', () => {
  assert.strictEqual(C.categoryOf(byId('heathrow-airport-drone-flight-restriction-zone')), 'airports');
  assert.strictEqual(C.categoryOf(byId('mta-new-york-filming-photography-and-audio-recording')), 'transit');
  assert.strictEqual(C.categoryOf(byId('madison-square-garden-new-york')), 'stadiums_arenas');
  assert.strictEqual(C.categoryOf(byId('memorial-sloan-kettering-cancer-center')), 'hospitals');
  assert.strictEqual(C.categoryOf(byId('british-museum')), 'museums_cultural');
  assert.strictEqual(C.categoryOf(byId('stanford-university-assessments-smart-glasses-guidance')), 'universities_schools');
  assert.strictEqual(C.categoryOf(byId('supreme-court-of-the-united-kingdom-visitors')), 'courts_government');
  assert.strictEqual(C.categoryOf(byId('kew-gardens-visitor-rules-drones-and-cameras')), 'parks_drones');
  assert.strictEqual(C.categoryOf(byId('san-jose-sidewalks')), 'delivery_robots_sidewalks');
});

test('delivery robot coverage excludes unrelated sidewalk and road vehicle rules', () => {
  const ids = [
    'transport-for-london-tfl-e-scooters-powered-transporters-pavements-sidewalks',
    'lambeth-london-rental-e-scooters-pavement-riding-offence-sidewalks',
    'city-of-london-rental-e-scooters-illegal-on-pavement-sidewalks',
    'richmond-upon-thames-london-rental-e-scooters-not-on-pavements-sidewalks',
    'new-york-city-sidewalks-bicycle-and-e-bike-riding-not-permitted-nyc-dot',
    'new-york-city-sidewalks-e-scooter-riders-may-not-ride-on-sidewalk',
    'new-york-city-autonomous-vehicle-testing-permit-program-nyc-dot',
  ];
  const cov = C.coverage(published.entries);
  for (const id of ids) {
    assert.ok(byId(id), id);
    assert.strictEqual(C.categoryOf(byId(id)), 'sidewalks_micromobility', id);
    assert.ok(cov.some((r) => r.categories.sidewalks_micromobility.entries.includes(id)), id + ' remains in a city pack');
  }
  for (const id of ['san-francisco-public-sidewalks', 'san-jose-sidewalks', 'fremont-ca-doordash-robot-encroachment-permit', 'concord-ca-delivery-robot-encroachment-permits', 'foster-city-autonomous-delivery-robots-pilot']) {
    assert.strictEqual(C.categoryOf(byId(id)), 'delivery_robots_sidewalks', id);
  }
});

test('coverage counts add up and gaps are categories under the threshold', () => {
  for (const r of C.coverage(published.entries)) {
    const sum = C.CATEGORY_KEYS.reduce((n, k) => n + r.categories[k].count, 0);
    assert.strictEqual(sum, r.members.length, r.corridor.id);
    for (const g of r.gaps) assert.ok(g.count < C.GAP_MIN && r.categories[g.category].count === g.count);
    for (const e of r.wider) assert.ok(!r.members.some((m) => m.e.id === e.id), 'wider rules are not corridor members');
  }
});

let out;
test('site build writes the city packs and the pack index', () => {
  out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-packs-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test' });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const read = (f) => JSON.parse(fs.readFileSync(path.join(out, 'api/packs', f), 'utf8'));
  const idx = read('index.json');
  assert.deepStrictEqual(idx.corridors.map((c) => c.corridor), ['sf-bay-area', 'london', 'nyc']);
  const cov = C.coverage(published.entries);
  for (const c of idx.corridors) {
    assert.strictEqual(c.url, `https://example.test/api/packs/${c.corridor}.json`);
    const pack = read(`${c.corridor}.json`);
    const r = cov.find((x) => x.corridor.id === c.corridor);
    assert.strictEqual(pack.count, r.members.length);
    assert.strictEqual(pack.places.length, pack.count);
    assert.strictEqual(c.count, pack.count);
    assert.ok(!isNaN(Date.parse(pack.generated_at)));
    for (const p of pack.places) assert.ok(C.CATEGORY_KEYS.includes(p.category) && p.id && p.rules && p.source);
  }
});
