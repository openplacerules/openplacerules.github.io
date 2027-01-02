const test = require('node:test');
const assert = require('node:assert');
const core = require('../lib/core');
const seed = require('../data/seed.json');

const sq = { type: 'Polygon', coordinates: [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]] };
const mk = (o) => ({ id: o.id || 'x', name: o.id || 'x', summary: '', scope: 'venue', rules: {}, zones: [], location: {}, source: {}, ...o });

test('point in polygon and holes', () => {
  assert.equal(core.geometryHit(sq, 0.5, 0.5).hit, true);
  assert.equal(core.geometryHit(sq, 1.5, 0.5).hit, false);
  const holed = { type: 'Polygon', coordinates: [sq.coordinates[0], [[0.4, 0.4], [0.6, 0.4], [0.6, 0.6], [0.4, 0.6], [0.4, 0.4]]] };
  assert.equal(core.geometryHit(holed, 0.5, 0.5).hit, false);
  assert.equal(core.geometryHit({ type: 'MultiPolygon', coordinates: [sq.coordinates] }, 0.2, 0.2).hit, true);
});

test('circle radius', () => {
  const c = { type: 'circle', center: [13.68188, 100.74858], radius_m: 9000 };
  assert.equal(core.geometryHit(c, 13.70, 100.78).hit, true);
  assert.equal(core.geometryHit(c, 13.75, 100.50).hit, false);
});

test('owner-verified overrides reported, even if less strict', () => {
  const reported = mk({ id: 'r', geometry: sq, rules: { recording: 'prohibited' }, verification: 'reported, unverified by owner' });
  const owner = mk({ id: 'o', geometry: sq, rules: { recording: 'allowed' }, verification: 'verified by owner (dns, 2026-11-21)' });
  const r = core.check([reported, owner], { lat: 0.5, lng: 0.5, activity: 'recording' });
  assert.equal(r.answer, 'allowed'); assert.equal(r.decided_by, 'owner_verified');
  assert.equal(r.matches.length, 2);
  assert.equal(core.check([reported], { lat: 0.5, lng: 0.5, activity: 'recording' }).answer, 'prohibited');
});

test('most restrictive reported value wins', () => {
  const a = mk({ id: 'a', geometry: sq, rules: { drones: 'restricted' } });
  const b = mk({ id: 'b', geometry: sq, rules: { drones: 'prohibited' } });
  assert.equal(core.check([a, b], { lat: 0.5, lng: 0.5, activity: 'drones' }).answer, 'prohibited');
});

test('expired, not-yet and stale entries do not decide', () => {
  const exp = mk({ id: 'e', geometry: sq, rules: { camera_glasses: 'prohibited' }, expires: '2026-11-19' });
  const fut = mk({ id: 'f', geometry: sq, rules: { camera_glasses: 'prohibited' }, effective_from: '2027-01-27' });
  const stale = mk({ id: 's', geometry: sq, rules: { camera_glasses: 'allowed' }, stale: true, verification: 'verified by owner (well-known, 2026-01-01)' });
  const r = core.check([exp, fut, stale], { lat: 0.5, lng: 0.5, activity: 'camera_glasses', date: '2026-11-21' });
  assert.equal(r.answer, 'unknown'); assert.equal(r.matches.length, 3);
  assert.deepEqual(r.matches.map((m) => m.state).sort(), ['expired', 'not_yet_in_force', 'stale']);
  assert.equal(core.check([exp], { lat: 0.5, lng: 0.5, activity: 'camera_glasses', date: '2026-11-01' }).answer, 'prohibited');
});

test('bad input rejected', () => {
  assert.throws(() => core.check([], { lat: 'x', lng: 1 }));
  assert.throws(() => core.check([], { lat: 1, lng: 1, activity: 'teleport' }));
});

test('seed data sanity: 150+ entries, every entry sourced; unverified unless a committed owner record backs it', () => {
  assert.ok(seed.entries.length >= 150, `only ${seed.entries.length}`);
  // seed.json itself is always strict; owner verification is applied from data/owner/ at load time.
  for (const e of seed.entries) assert.equal(e.verification, 'reported, unverified by owner', e.id);
  const pub = require('../lib/registry').loadPublished(require('path').join(__dirname, '..', 'data'));
  const recs = require('../lib/registry').loadOwnerRecords(require('path').join(__dirname, '..', 'data'));
  const backed = new Set(recs.filter((r) => r.kind === 'entry-verification').flatMap((r) => Object.entries(r.entries || {}).filter(([, v]) => v.status === 'verified').map(([id]) => id)));
  for (const e of pub.entries) {
    if (e.id.startsWith('owner-')) { assert.match(e.verification, /^verified by owner \((well-known|meta|dns), \d{4}-\d{2}-\d{2}\)$/, e.id); continue; }
    if (backed.has(e.id)) { assert.match(e.verification, /^verified by owner \((well-known|dns), \d{4}-\d{2}-\d{2}\)$/, e.id); assert.equal(e.owner_verification.status, 'verified', e.id); }
    else assert.equal(e.verification, 'reported, unverified by owner', e.id);
  }
  for (const e of seed.entries) {
    assert.match(e.source.url, /^https?:\/\//, e.id);
    assert.ok(Object.keys(e.rules).length > 0, e.id);
    for (const v of Object.values(e.rules)) assert.ok(core.VALUES.includes(v), e.id);
  }
});

test('real seed queries', () => {
  const E = seed.entries;
  assert.equal(core.check(E, { lat: 13.70, lng: 100.78, activity: 'drones' }).answer, 'prohibited'); // near Suvarnabhumi
  assert.equal(core.check(E, { lat: 40.44, lng: -79.99, activity: 'robots' }).answer, 'restricted'); // Pittsburgh, PA state law polygon
  assert.equal(core.check(E, { lat: 31.52, lng: 74.35, activity: 'camera_glasses', date: '2026-11-21' }).answer, 'prohibited'); // Punjab order (extended)
  assert.equal(core.check(E, { lat: 31.52, lng: 74.35, activity: 'camera_glasses', date: '2027-01-20' }).answer, 'unknown'); // after estimated expiry (extended to 2027-01-17 on 2026-12-19)
});

// Chains and operators (applies_at "own_sites") never decide by distance from their representative point.
test('chains: a chain point does not make central London prohibited; listed sites still count', () => {
  const seed = require('../data/seed.json');
  const E = seed.entries;
  const CHAINS = ['atg-theatres-uk', 'soho-house-uk', 'jeremy-king-restaurants-london', 'courts-and-tribunals-of-england-and-wales-hmcts', 'puregym-uk-clubs'];
  for (const id of CHAINS) assert.strictEqual(core.appliesAt(E.find((e) => e.id === id)), 'own_sites', id);
  // Westminster Abbey: before the fix the London chain points made this "prohibited".
  const wa = core.check(E, { lat: 51.4995, lng: -0.1275, activity: 'recording', date: '2026-12-01' });
  assert.strictEqual(wa.answer, 'restricted');
  assert.ok(!wa.matches.some((m) => CHAINS.includes(m.id)), 'no chain in matches');
  assert.ok(!wa.chains_and_operators.some((m) => m.id === 'soho-house-uk'), 'operator more than 500 m away is not nearby');
  const nearChains = core.check(E, { lat: 51.5074, lng: -0.1278, activity: 'recording', date: '2026-12-01' }).chains_and_operators;
  assert.ok(nearChains.some((m) => m.id === 'soho-house-uk') && nearChains.every((m) => m.applies_at === 'own_sites' && m.distance_m <= 500), 'listed separately when close');
  // Charing Cross: no chain point matches or decides, for any activity.
  for (const activity of core.ACTIVITIES) {
    const r = core.check(E, { lat: 51.5074, lng: -0.1278, activity, date: '2026-12-01' });
    assert.ok(!r.matches.some((m) => m.applies_at === 'own_sites' && m.match !== 'site'), activity + ': chains only via listed sites');
    if (r.answer === 'prohibited') assert.ok(!core.isOwnSites(E.find((e) => e.id === r.matches[0].id)), activity + ': decided by a venue/area entry');
  }
  // Camera glasses at Charing Cross: only chains have a rule nearby, so the answer is unknown, not prohibited.
  const cg = core.check(E, { lat: 51.5074, lng: -0.1278, activity: 'camera_glasses', date: '2026-12-01' });
  assert.strictEqual(cg.answer, 'unknown');
  assert.ok(cg.chains_and_operators.length >= 1);
  // A listed site (The Park, Queensway, from the restaurant's own page) does count, as a site match.
  const park = core.check(E, { lat: 51.5105, lng: -0.1872, activity: 'camera_glasses', date: '2026-12-01' });
  assert.strictEqual(park.answer, 'prohibited');
  assert.strictEqual(park.matches[0].id, 'jeremy-king-restaurants-london'); assert.strictEqual(park.matches[0].match, 'site'); assert.strictEqual(park.matches[0].site, 'The Park');
});

test('chains: synthetic multi-site entry matches only at listed sites', () => {
  const chain = { id: 'c', name: 'Chain', kind: 'gym', scope: 'multi_site', location: { lat: 10, lng: 10, precision: 'representative_point' }, rules: { recording: 'prohibited' }, summary: 's', status: 'in_force' };
  assert.strictEqual(core.appliesAt(chain), 'own_sites');
  assert.strictEqual(core.check([chain], { lat: 10, lng: 10, activity: 'recording' }).answer, 'unknown', 'representative point never matches');
  const withSite = Object.assign({}, chain, { sites: [{ name: 'Branch', lat: 10.5, lng: 10.5 }] });
  assert.strictEqual(core.check([withSite], { lat: 10.5, lng: 10.501, activity: 'recording' }).answer, 'prohibited');
  assert.strictEqual(core.check([withSite], { lat: 10, lng: 10, activity: 'recording' }).answer, 'unknown');
  assert.strictEqual(core.appliesAt({ scope: 'organization', kind: 'jurisdiction' }), 'area', 'area-wide laws stay area');
  assert.strictEqual(core.appliesAt({ scope: 'venue', kind: 'museum', location: {} }), 'area');
});

test('status: proposed entries are listed but never decide', () => {
  assert.ok(core.STATUSES.includes('proposed'));
  const p = { id: 'p', name: 'P', kind: 'pool', scope: 'venue', location: { lat: 1, lng: 1 }, rules: { camera_glasses: 'prohibited' }, summary: 's', status: 'proposed' };
  assert.strictEqual(core.lifecycle(p, '2026-12-01'), 'proposed');
  const r = core.check([p], { lat: 1, lng: 1, activity: 'camera_glasses' });
  assert.strictEqual(r.answer, 'unknown'); assert.strictEqual(r.matches[0].state, 'proposed');
  const seed = require('../data/seed.json');
  for (const e of seed.entries) assert.ok(core.STATUSES.includes(e.status), 'known status for ' + e.id);
  assert.strictEqual(seed.entries.find((e) => e.id === 'yarra-city-council-pools-gyms-playgrounds-and-childcare').status, 'proposed');
});

test('publishedStatus flips starts_soon on the start date and expires after the end date', () => {
  const soon = mk({ status: 'starts_soon', effective_from: '2026-12-07' });
  assert.strictEqual(core.publishedStatus(soon, '2026-12-06'), 'starts_soon');
  assert.strictEqual(core.publishedStatus(soon, '2026-12-07'), 'in_force');
  assert.strictEqual(core.publishedStatus(soon, '2026-12-08'), 'in_force');
  assert.strictEqual(core.publishedStatus(mk({ status: 'starts_soon' }), '2026-12-07'), 'starts_soon', 'no date stays starts_soon');
  const temp = mk({ status: 'starts_soon', effective_from: '2026-12-11', temporary: true, expires: '2026-12-16' });
  assert.strictEqual(core.publishedStatus(temp, '2026-12-10'), 'starts_soon');
  assert.strictEqual(core.publishedStatus(temp, '2026-12-11'), 'in_force_temporary');
  assert.strictEqual(core.publishedStatus(mk({ status: 'proposed', effective_from: '2026-12-01' }), '2026-12-07'), 'proposed');
  assert.strictEqual(core.publishedStatus(mk({ status: 'in_force' }), '2026-12-07'), 'in_force');
  const punjab = mk({ status: 'in_force_temporary', temporary: true, effective_from: '2026-10-20', expires: '2026-12-18' });
  assert.strictEqual(core.publishedStatus(punjab, '2026-12-18'), 'in_force_temporary', 'still in force on the last day');
  assert.strictEqual(core.publishedStatus(punjab, '2026-12-19'), 'expired');
  assert.strictEqual(core.publishedStatus(mk({ status: 'proposed', expires: '2026-12-01' }), '2026-12-19'), 'proposed');
  const flipped = core.withPublishedStatus(soon, '2026-12-07');
  assert.strictEqual(flipped.status, 'in_force');
  assert.notStrictEqual(flipped, soon);
  assert.strictEqual(core.withPublishedStatus(soon, '2026-12-06'), soon);
});

test('reach: a single venue counts within 150 m unless its source defines a larger area', () => {
  const E = require('../data/seed.json').entries;
  assert.strictEqual(core.DEFAULT_REACH_M.venue, 150); assert.strictEqual(core.SITE_REACH_M, 150);
  const v = { id: 'v', name: 'V', scope: 'venue', kind: 'venue', rules: { recording: 'prohibited' }, location: { lat: 10, lng: 10 }, verification: 'reported, unverified by owner' };
  const at = (e, m) => core.check([e], { lat: 10 + m / 111195, lng: 10, activity: 'recording' }).answer;
  assert.strictEqual(at(v, 140), 'prohibited'); assert.strictEqual(at(v, 200), 'unknown');
  // reach_m alone (no reach_source) is ignored; both together extend the reach.
  assert.strictEqual(at(Object.assign({}, v, { location: { lat: 10, lng: 10, reach_m: 500 } }), 400), 'unknown');
  assert.strictEqual(at(Object.assign({}, v, { location: { lat: 10, lng: 10, reach_m: 500, reach_source: 'Section 2 defines the premises' } }), 400), 'prohibited');
  for (const e of E) {
    const L = e.location || {};
    if (L.reach_m != null || L.reach_source != null) {
      assert.ok(e.scope === 'venue' || e.scope === 'zones', e.id + ' reach override only on venues');
      assert.ok(L.reach_m > 150 && typeof L.reach_source === 'string' && L.reach_source.length > 40, e.id + ' override names the part of its source');
    }
  }
  // Naha's map point is in Okinawa (it had been geocoded to another airport named Naha).
  const naha = E.find((e) => e.id === 'naha-airport-airspace-drones').location;
  assert.ok(naha.lat > 26 && naha.lat < 26.4 && naha.lng > 127.5 && naha.lng < 127.8);
  // Haneda terminal 1 (about 530 m from the airport point) is inside the airport premises the source names.
  assert.strictEqual(core.check(E, { lat: 35.5494, lng: 139.7798, activity: 'drones', date: '2026-12-01' }).matches.find((m) => m.id === 'haneda-airport-airspace-drones').match, 'near_point');
});

test('Royal Parks: the parks the policy names are outlined sites, so the drone rule applies inside them', () => {
  const E = require('../data/seed.json').entries;
  const rp = E.find((e) => e.id.startsWith('central-london-royal-parks'));
  assert.strictEqual(core.appliesAt(rp), 'own_sites');
  const names = rp.sites.map((s) => s.name);
  for (const n of ['Hyde Park', 'Kensington Gardens', "St James's Park", 'Victoria Tower Gardens', 'The Green Park', "The Regent's Park", 'Primrose Hill', 'Brompton Cemetery']) assert.ok(names.includes(n), n);
  for (const n of ['Greenwich Park', 'Bushy Park', 'Richmond Park']) assert.ok(!names.includes(n), n + ' is not named in the cited policy');
  for (const s of rp.sites) { assert.ok(s.geometry && /Polygon$/.test(s.geometry.type), s.name + ' outline'); assert.ok(core.geometryHit(s.geometry, s.lat, s.lng).hit, s.name + ' point inside its outline'); }
  const at = (lat, lng) => core.check(E, { lat, lng, activity: 'drones', date: '2026-12-01' }).matches.find((m) => m.id === rp.id);
  const serp = at(51.5045, -0.1650); // the Serpentine, Hyde Park, ~380 m from the park's point
  assert.ok(serp && serp.match === 'site' && serp.site === 'Hyde Park');
  assert.ok(!at(51.5131, -0.1589), 'Marble Arch (outside the park) is not inside a park outline');
  assert.ok(!at(51.5074, -0.1278), 'Charing Cross is not in a park');
});

test('every unknown carries a reason; decided answers carry none', () => {
  const venue = { id: 'v', name: 'V', kind: 'venue', scope: 'venue', rules: { recording: 'prohibited' }, status: 'in_force', location: { lat: 10, lng: 10 }, summary: 's', source: { url: 'https://example.test/' } };
  const hit = core.check([venue], { lat: 10, lng: 10, activity: 'recording' });
  assert.strictEqual(hit.answer, 'prohibited'); assert.strictEqual(hit.reason, null); assert.strictEqual(hit.retryable, false);
  const far = core.check([venue], { lat: 40, lng: 40, activity: 'recording' });
  assert.strictEqual(far.answer, 'unknown'); assert.strictEqual(far.reason, 'no_matching_rule'); assert.strictEqual(far.retryable, false);
  // A proposed rule covers the point but never decides: still unknown, still a reason.
  const proposed = core.check([{ ...venue, status: 'proposed' }], { lat: 10, lng: 10, activity: 'recording' });
  assert.strictEqual(proposed.answer, 'unknown'); assert.strictEqual(proposed.reason, 'no_matching_rule');
  assert.match(far.explanation, /does not mean allowed/i);
});
