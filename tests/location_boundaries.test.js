const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');
const core = require('../lib/core');
const reg = require('../lib/registry');

const root = path.join(__dirname, '..');
const db = reg.loadPublished(path.join(root, 'data'));
const E = db.entries;
const SFO = [37.6213, -122.3790];
const DOWNTOWN = [37.7749, -122.4194];
const ALAMEDA = [37.7652, -122.2416];
const SFO_RULE = 'san-francisco-international-airport-sfo-filming-policy';
const ALAMEDA_RULE = 'alameda-ca-commercial-filming-still-photography-public-right-of-way';
const SAN_RAFAEL_RULE = 'san-rafael-ca-filming-event-permits-business-license';
const SF_PERMIT = 'san-francisco-permit-center-recording-policy-wearable-cameras';
const SF_SCOOTERS = 'san-francisco-sfmta-electric-scooters-sidewalk-riding-illegal';
const SF_SIDEWALKS = 'san-francisco-public-sidewalks';
const US_DRONES = 'united-states-recreational-drone-rules';

const check = ([lat, lng], activity = 'recording', entries = E) =>
  core.check(entries, { lat, lng, activity, date: '2027-01-02' });
const ids = (r) => r.matches.map((m) => m.id);
function expect(r, included, excluded) {
  for (const id of included) assert.ok(ids(r).includes(id), 'expected ' + id + ' in ' + ids(r).join(', '));
  for (const id of excluded) assert.ok(!ids(r).includes(id), 'unexpected ' + id);
}

test('SFO returns the airport rule, not distant city rules', () => {
  const r = check(SFO);
  assert.strictEqual(r.answer, 'restricted');
  expect(r, [SFO_RULE], [ALAMEDA_RULE, SAN_RAFAEL_RULE, SF_PERMIT]);
  expect(check(SFO, 'robots'), [], [SF_SCOOTERS, SF_SIDEWALKS]);
  expect(check(SFO, 'drones'), [US_DRONES], []);
});

test('downtown San Francisco returns San Francisco rules only', () => {
  const r = check(DOWNTOWN);
  assert.strictEqual(r.answer, 'restricted');
  expect(r, [SF_PERMIT], [ALAMEDA_RULE, SAN_RAFAEL_RULE, SFO_RULE]);
  const robots = check(DOWNTOWN, 'robots');
  assert.strictEqual(robots.answer, 'prohibited');
  expect(robots, [SF_SCOOTERS, SF_SIDEWALKS], ['berkeley-ca-shared-e-scooters-sidewalk-riding-prohibited']);
  expect(check(DOWNTOWN, 'drones'), [US_DRONES], []);
});

test('Alameda returns its city rule and federal rules, not other cities', () => {
  const r = check(ALAMEDA);
  assert.strictEqual(r.answer, 'restricted');
  expect(r, [ALAMEDA_RULE], [SAN_RAFAEL_RULE, SFO_RULE, SF_PERMIT]);
  expect(check(ALAMEDA, 'robots'), [], [SF_SCOOTERS, SF_SIDEWALKS]);
  expect(check(ALAMEDA, 'drones'), [US_DRONES], []);
  const sr = E.find((e) => e.id === SAN_RAFAEL_RULE);
  expect(check([sr.location.lat, sr.location.lng]), [SAN_RAFAEL_RULE], [ALAMEDA_RULE]);
});

test('jurisdiction rules with coordinates all have mapped boundaries', () => {
  const missing = E.filter((e) => e.scope === 'jurisdiction' && !core.isOwnSites(e) &&
    e.location && e.location.lat != null && !e.geometry && !(e.location.radius_m > 0));
  assert.deepStrictEqual(missing.map((e) => e.id), []);
});

test('a jurisdiction without a boundary never applies by distance; unknown is not allowed', () => {
  const city = { id: 'city', name: 'City', kind: 'jurisdiction', scope: 'jurisdiction', applies_at: 'area',
    location: { lat: ALAMEDA[0], lng: ALAMEDA[1], precision: 'representative_point' },
    rules: { recording: 'allowed' }, summary: 's', status: 'in_force' };
  for (const point of [ALAMEDA, [ALAMEDA[0] + 0.01, ALAMEDA[1]]]) {
    const r = check(point, 'recording', [city]);
    assert.deepStrictEqual(r.matches, []);
    assert.strictEqual(r.answer, 'unknown');
    assert.strictEqual(r.reason, 'no_matching_rule');
    assert.match(r.explanation, /Unknown does not mean allowed/);
  }
  for (const point of [SFO, ALAMEDA]) {
    const r = check(point, 'robots');
    assert.strictEqual(r.answer, 'unknown');
    assert.strictEqual(r.reason, 'no_matching_rule');
  }
});

test('nearby chains and operators are within 500 m, sorted, with distances, and never decide', () => {
  const north = (m) => 10 + m / 111195;
  const op = (id, m, extra = {}) => ({ id, name: id, kind: 'shop', scope: 'organization', applies_at: 'own_sites',
    location: { lat: north(m), lng: 10 }, rules: { recording: 'allowed' }, summary: 's', status: 'in_force', ...extra });
  const entries = [op('far', 600), op('second', 400), op('first', 200),
    op('sites', 0, { sites: [{ name: 'Away', lat: north(2000), lng: 10 }] }),
    op('site-close', 5000, { sites: [{ name: 'Close', lat: north(300), lng: 10 }] })];
  const r = check([10, 10], 'recording', entries);
  assert.deepStrictEqual(r.chains_and_operators.map((o) => o.id), ['first', 'site-close', 'second']);
  assert.deepStrictEqual(r.chains_and_operators.map((o) => o.distance_m), [200, 300, 400]);
  assert.strictEqual(r.answer, 'unknown');
  for (const point of [SFO, DOWNTOWN, ALAMEDA]) {
    for (const activity of core.ACTIVITIES) {
      const list = check(point, activity).chains_and_operators;
      list.forEach((o, i) => {
        assert.ok(typeof o.distance_m === 'number' && o.distance_m <= 500, o.id);
        if (i) assert.ok(list[i - 1].distance_m <= o.distance_m);
      });
    }
  }
});

test('MCP check_place_rules returns the correct Bay Area rules', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-location-'));
  try {
    fs.copyFileSync(path.join(root, 'data', 'seed.json'), path.join(dir, 'seed.json'));
    const points = [SFO, DOWNTOWN, ALAMEDA];
    const input = points.map(([lat, lng], i) => JSON.stringify({ jsonrpc: '2.0', id: i + 1, method: 'tools/call',
      params: { name: 'check_place_rules', arguments: { lat, lng, activity: 'recording', date: '2027-01-02' } } })).join('\n') + '\n';
    const p = spawnSync(process.execPath, [path.join(root, 'mcp-server.js')], {
      input, encoding: 'utf8', timeout: 15000,
      env: { ...process.env, PLACE_RULES_DATA: dir, PLACE_RULES_OFFLINE: '1' }
    });
    assert.strictEqual(p.status, 0, p.stderr);
    const out = p.stdout.trim().split('\n').map((l) => JSON.parse(JSON.parse(l).result.content[0].text));
    assert.strictEqual(out.length, 3);
    expect(out[0], [SFO_RULE], [ALAMEDA_RULE, SAN_RAFAEL_RULE]);
    expect(out[1], [SF_PERMIT], [ALAMEDA_RULE, SAN_RAFAEL_RULE, SFO_RULE]);
    expect(out[2], [ALAMEDA_RULE], [SAN_RAFAEL_RULE, SFO_RULE, SF_PERMIT]);
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
});
