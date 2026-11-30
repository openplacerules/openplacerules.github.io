// Self-serve owner verification (SPEC §7.3): token, domain rule, proof parsing,
// and an end-to-end run against a local mock web server and mocked DNS-over-HTTPS.
// No real venue or real domain is contacted, and no real entry is marked verified.
const test = require('node:test');
const assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs'));
const os = require('os');
const path = require('path');
const http = require('http');
const { execFileSync } = require('child_process');
const V = require('../lib/owner_verify');
const C = require('../lib/owner_check');
const VO = require('../scripts/verify_owner');
const registry = require('../lib/registry');
const badge = require('../lib/badge');
const api = require('../lib/api_v1');
const W = require('../lib/widget');
const { validate } = require('../lib/validate');
const schemaCheck = require('../lib/schema_check');
const root = path.join(__dirname, '..');

const official = (id, url, extra = {}) => ({ id, name: id.replace(/-/g, ' '), kind: 'museum', scope: 'venue', country: 'NL', region: null,
  location: { lat: 52.36, lng: 4.88, precision: 'venue', radius_m: 150 }, geometry: null, rules: { camera_glasses: 'prohibited' }, zones: [],
  summary: 'Reported summary.', status: 'in_force', source: { url, publisher: 'Fixture', type: 'official' }, verification: 'reported, unverified by owner', retrieved: '2026-11-20', ...extra });

test('token: deterministic, www/case-insensitive, same in Node and Web Crypto', async () => {
  const t = V.token('rijksmuseum', 'rijksmuseum.nl');
  assert.match(t, V.TOKEN_RE);
  assert.strictEqual(t, V.token('rijksmuseum', 'WWW.Rijksmuseum.nl'));
  assert.notStrictEqual(t, V.token('rijksmuseum', 'rijksmuseum.com'));
  assert.notStrictEqual(t, V.token('van-gogh-museum', 'rijksmuseum.nl'));
  assert.strictEqual(await V.tokenAsync('rijksmuseum', 'rijksmuseum.nl'), t);
});

test('domain rule: official host or its parents only; lookalikes, suffixes, shared hosts and secondary sources blocked', () => {
  const e = official('m', 'https://visit.museum.org.uk/rules');
  for (const d of ['visit.museum.org.uk', 'museum.org.uk', 'www.museum.org.uk', 'https://museum.org.uk/', 'MUSEUM.org.uk.']) assert.ok(V.matchDomain(d, e).ok, d);
  for (const d of ['org.uk', 'uk', 'other.museum.org.uk', 'museurn.org.uk', 'museum-org.uk', 'museum.org.uk.example.com', 'xn--museum-9ya.org.uk', 'museum.org.uk:8443', 'user@museum.org.uk', '127.0.0.1', '']) assert.ok(!V.matchDomain(d, e).ok, d);
  assert.ok(V.matchDomain('innerwest.nsw.gov.au', official('i', 'https://yoursay.innerwest.nsw.gov.au/x')).ok);
  assert.ok(!V.matchDomain('nsw.gov.au', official('i', 'https://yoursay.innerwest.nsw.gov.au/x')).ok);
  assert.ok(!V.matchDomain('amazonaws.com', official('s', 'https://bucket.s3.amazonaws.com/a.pdf')).ok, 'shared platform');
  assert.ok(!V.matchDomain('culver-city.legistar.com', official('s', 'https://culver-city.legistar.com/LegislationDetail.aspx?ID=1')).ok, 'council agenda host');
  assert.ok(!V.matchDomain('korea.kr', official('s', 'https://www.korea.kr/news/policyNewsView.do?newsId=1')).ok, 'national government portal');
  assert.ok(!V.matchDomain('news.example', { id: 'n', source: { url: 'https://news.example/a', type: 'secondary' } }).ok, 'secondary source');
  assert.ok(V.matchDomain('venue.example', { id: 'w', website: 'https://www.venue.example/', source: { url: 'https://news.example/a', type: 'secondary' } }).ok, 'official website field');
  // every real entry with an official source can be verified from its own source host
  const seed = require('../data/seed.json');
  const bad = seed.entries.filter((x) => V.officialHosts(x).length && !V.matchDomain(V.officialHosts(x)[0], x).ok && V.registrable(V.officialHosts(x)[0]) && !V.SHARED.includes(V.registrable(V.officialHosts(x)[0])));
  assert.deepStrictEqual(bad.map((x) => x.id), []);
});

test('proof parsing: well-known object or array, TXT records, schema accepts the openplacerules block', () => {
  const t = V.token('a-b', 'x.test');
  assert.deepStrictEqual(V.proofsFromWellKnown({ openplacerules: { id: 'a-b', token: t } }), [{ id: 'a-b', token: t }]);
  assert.strictEqual(V.proofsFromWellKnown({ openplacerules: [{ id: 'a', token: t }, { id: 'BAD', token: t }, { id: 'c', token: 'short' }] }).length, 1);
  assert.deepStrictEqual(V.proofsFromTxt(['v=spf1 -all', `openplacerules-verify=a-b:${t}`, `"openplacerules-verify=c:${t}"`]).map((p) => p.id), ['a-b', 'c']);
  const doc = JSON.parse(fs.readFileSync(path.join(root, 'spec/examples/museum-with-zones.json'), 'utf8'));
  const schema = JSON.parse(fs.readFileSync(path.join(root, 'spec/place-rules.schema.json'), 'utf8'));
  for (const [d, ok] of [[{ ...doc, openplacerules: { id: 'a-b', token: t } }, true], [{ ...doc, openplacerules: [{ id: 'a', token: t }] }, true], [{ ...doc, openplacerules: { id: 'a', token: 'nope' } }, false], [{ ...doc, openplacerules: { id: 'a', token: t, x: 1 } }, false]]) {
    assert.strictEqual(validate(d).valid, ok, JSON.stringify(d.openplacerules));
    assert.strictEqual(schemaCheck.check(schema, d).valid, ok, 'schema_check ' + JSON.stringify(d.openplacerules));
  }
});

// ---- end to end ----
function fixtureDir() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-owner-'));
  const entries = [official('fixture-museum', 'https://www.fixture-museum.test/visit'), official('fixture-pool', 'https://pools.fixture-council.test/rules'), official('fixture-park', 'https://parks.fixture-council.test/drones'),
    { ...official('fixture-news', 'https://news.test/story'), source: { url: 'https://news.test/story', publisher: 'News', type: 'secondary' } }];
  fs.writeFileSync(path.join(dir, 'seed.json'), JSON.stringify({ dataset: 'fixture', version: '0', generated: '2026-11-29', entries }));
  fs.mkdirSync(path.join(dir, 'owner'));
  return dir;
}
function mockWeb() {
  const files = {}; // domain -> { status, body, location }
  const hits = [];
  const srv = http.createServer((req, res) => {
    const [, domain, ...rest] = req.url.split('/');
    hits.push(domain + '/' + rest.join('/'));
    const f = files[domain];
    if (!f || rest.join('/') !== '.well-known/place-rules.json') { res.writeHead(404); return res.end('no'); }
    res.writeHead(f.status || 200, { 'content-type': 'application/json', ...(f.location ? { location: f.location } : {}) });
    res.end(typeof f.body === 'string' ? f.body : JSON.stringify(f.body || {}));
  });
  return new Promise((ok) => srv.listen(0, '127.0.0.1', () => ok({ srv, files, hits, base: (d) => `http://127.0.0.1:${srv.address().port}/${d}` })));
}
function mockDns() {
  const zone = {}; // name -> [txt] | 'error'
  return { zone, doh: async (name) => zone[name] === 'error' ? { state: 'error', txt: [] } : zone[name] ? { state: 'ok', txt: zone[name] } : { state: 'nxdomain', txt: [] } };
}

test('end to end: well-known proof verifies, shows everywhere with the date, then lapses honestly when removed', async () => {
  const dir = fixtureDir(), web = await mockWeb(), dns = mockDns();
  const opts = { baseUrl: web.base, doh: dns.doh };
  try {
    const d = 'fixture-museum.test', tok = V.token('fixture-museum', d);
    // no proof yet
    let r = await VO.single({ dataDir: dir, id: 'fixture-museum', domain: d, opts, now: new Date('2026-12-01T03:00:00Z') });
    assert.strictEqual(r.ok, false); assert.match(r.comment, new RegExp(tok)); assert.ok(!fs.existsSync(path.join(dir, 'owner', d + '.json')));
    // wrong token / other id
    web.files[d] = { body: { openplacerules: { id: 'fixture-museum', token: V.token('fixture-museum', 'other.test') } } };
    r = await VO.single({ dataDir: dir, id: 'fixture-museum', domain: d, opts }); assert.strictEqual(r.ok, false);
    // lookalike domain is refused before any request
    const before = web.hits.length;
    r = await VO.single({ dataDir: dir, id: 'fixture-museum', domain: 'fixture-museurn.test', opts }); assert.strictEqual(r.ok, false); assert.match(r.comment, /official domain/);
    assert.strictEqual(web.hits.length, before);
    // the right proof
    web.files[d] = { body: { openplacerules: { id: 'fixture-museum', token: tok } } };
    r = await VO.single({ dataDir: dir, id: 'fixture-museum', domain: 'www.fixture-museum.test', opts, now: new Date('2026-12-01T03:00:00Z') });
    assert.strictEqual(r.ok, true); assert.strictEqual(r.method, 'well-known'); assert.strictEqual(r.verified_at, '2026-12-01');
    const rec = JSON.parse(fs.readFileSync(path.join(dir, 'owner', d + '.json'), 'utf8'));
    assert.strictEqual(rec.kind, 'entry-verification'); assert.strictEqual(rec.entries['fixture-museum'].status, 'verified');
    assert.doesNotMatch(JSON.stringify(rec), /@|login|user/i, 'no personal data in the record');
    // registry, badge, API, widget/embed
    let e = registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-museum');
    assert.strictEqual(e.verification, 'verified by owner (well-known, 2026-12-01)');
    assert.strictEqual(badge.badgeStatus(e), 'owner-verified');
    const svg = badge.venueBadgeSvg(badge.badgeStatus(e), e.name, e.owner_verification.verified_at);
    assert.match(svg, />verified by owner ✓ 2026-12-01</); assert.match(svg, /verified by owner on 2026-12-01/);
    const s = api.summary(e, 'https://openplacerules.org');
    assert.strictEqual(s.owner_verified, true); assert.strictEqual(s.owner_verification.verified_at, '2026-12-01'); assert.strictEqual(s.owner_verification.domain, d);
    assert.match(W.html({ ...e, owner_verified: true }), /Verified by owner<\/span> <span class="mu">The place proved its domain on 2026-12-01/);
    assert.strictEqual(e.rules.camera_glasses, 'prohibited', 'token-only proof keeps the reported rules');
    // other entries untouched
    assert.strictEqual(registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-pool').verification, 'reported, unverified by owner');
    // a timeout / server error does not count as a miss
    web.files[d] = { status: 503, body: 'down' };
    let sc = await VO.scan({ dataDir: dir, opts, discover: false, now: new Date('2026-12-02T03:00:00Z') });
    assert.ok(sc.log.some((l) => /inconclusive/.test(l)));
    assert.strictEqual(JSON.parse(fs.readFileSync(path.join(dir, 'owner', d + '.json'), 'utf8')).entries['fixture-museum'].misses, 0);
    // proof removed: first miss keeps it, second lapses it
    web.files[d] = { status: 404 };
    await VO.scan({ dataDir: dir, opts, discover: false, now: new Date('2026-12-03T03:00:00Z') });
    assert.strictEqual(registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-museum').owner_verification.status, 'verified');
    sc = await VO.scan({ dataDir: dir, opts, discover: false, now: new Date('2026-12-04T03:00:00Z') });
    assert.deepStrictEqual(sc.changed, [d]);
    e = registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-museum');
    assert.strictEqual(e.verification, 'reported, unverified by owner'); assert.strictEqual(badge.badgeStatus(e), 'listed');
    assert.strictEqual(e.owner_verification.status, 'lapsed'); assert.match(e.owner_verification.note, /lapsed on 2026-12-04/);
    // proof back: verified again with a new date
    web.files[d] = { body: { openplacerules: [{ id: 'fixture-museum', token: tok }] } };
    await VO.scan({ dataDir: dir, opts, discover: false, now: new Date('2026-12-05T03:00:00Z') });
    assert.strictEqual(registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-museum').verification, 'verified by owner (well-known, 2026-12-05)');
  } finally { web.srv.close(); }
});

test('end to end: DNS-only proof at _openplacerules, discovery without an issue, owner rules from a valid file, redirect off-domain refused', async () => {
  const dir = fixtureDir(), web = await mockWeb(), dns = mockDns();
  const opts = { baseUrl: web.base, doh: dns.doh };
  try {
    const council = 'fixture-council.test';
    dns.zone['_openplacerules.' + council] = [`openplacerules-verify=fixture-park:${V.token('fixture-park', council)}`, `openplacerules-verify=fixture-news:${V.token('fixture-news', council)}`];
    // a valid place-rules file with its own rules for the pool, published on the pools subdomain
    const doc = JSON.parse(fs.readFileSync(path.join(root, 'spec/examples/museum-with-zones.json'), 'utf8'));
    web.files['pools.fixture-council.test'] = { body: { ...doc, rules: { ...doc.rules, recording: 'allowed' }, openplacerules: { id: 'fixture-pool', token: V.token('fixture-pool', 'pools.fixture-council.test') } } };
    // museum: redirect to another site holding a valid proof must not count
    web.files['fixture-museum.test'] = { status: 302, location: 'https://evil.test/.well-known/place-rules.json' };
    const sc = await VO.scan({ dataDir: dir, opts: { ...opts, baseUrl: undefined, fetchImpl: (u, i) => fetch(u.replace(/^https:\/\/([^/]+)/, (m, h) => web.base(h)), i) }, now: new Date('2026-12-01T03:00:00Z') });
    const pub = registry.loadPublished(dir).entries, by = (id) => pub.find((x) => x.id === id);
    assert.strictEqual(by('fixture-park').verification, 'verified by owner (dns, 2026-12-01)');
    assert.strictEqual(by('fixture-pool').verification, 'verified by owner (well-known, 2026-12-01)');
    assert.strictEqual(by('fixture-pool').owner_verification.rules_from_owner, true);
    assert.strictEqual(by('fixture-pool').rules.recording, 'allowed'); assert.strictEqual(by('fixture-pool').source.type, 'owner');
    assert.strictEqual(by('fixture-news').verification, 'reported, unverified by owner', 'secondary-source entry cannot be verified');
    assert.strictEqual(by('fixture-museum').verification, 'reported, unverified by owner', 'off-domain redirect refused');
    assert.ok(sc.changed.includes(council) && sc.changed.includes('pools.fixture-council.test'));
    // a hand-edited record for an unrelated entry is ignored at load time
    fs.writeFileSync(path.join(dir, 'owner', 'evil.test.json'), JSON.stringify({ kind: 'entry-verification', domain: 'evil.test', entries: { 'fixture-museum': { status: 'verified', method: 'dns', verified_at: '2026-12-01' } } }));
    assert.strictEqual(registry.loadPublished(dir).entries.find((x) => x.id === 'fixture-museum').verification, 'reported, unverified by owner');
    // issue form parsing
    assert.deepStrictEqual(VO.parseIssue('### Entry id\n\nfixture-park\n\n### Your domain\n\nfixture-council.test\n'), { id: 'fixture-park', domain: 'fixture-council.test' });
  } finally { web.srv.close(); }
});

test('real data: no real entry is marked verified by these tests; workflow and issue form exist', () => {
  const recs = registry.loadOwnerRecords(path.join(root, 'data')).filter((r) => r.kind === 'entry-verification');
  for (const r of recs) assert.ok(!/\.test$/.test(r.domain), 'fixture domain leaked into data/owner');
  const wf = fs.readFileSync(path.join(root, '.github/workflows/verify-owner.yml'), 'utf8');
  for (const k of ['schedule:', 'workflow_dispatch:', 'issues:', 'verify_owner.js --scan', 'gh workflow run pages.yml', 'contents: write']) assert.ok(wf.includes(k), k);
  const form = fs.readFileSync(path.join(root, '.github/ISSUE_TEMPLATE/verify-owner.yml'), 'utf8');
  assert.match(form, /username is visible/); assert.match(form, /id: entry_id/); assert.match(form, /id: domain/);
});

test('site: /verify/ page, "Is this your venue? Verify it" on every /p/ page, links from /badges/, /developers/, llms.txt', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-verify-'));
  execFileSync('node', [path.join(root, 'scripts', 'build_growth.js'), out], { stdio: 'ignore', env: { ...process.env, WANTED_JSON: path.join(out, 'none.json') } });
  const v = fs.readFileSync(path.join(out, 'verify/index.html'), 'utf8');
  assert.doesNotMatch(v, /TO CONFIRM|\[TODO/i);
  for (const k of ['_openplacerules.', 'openplacerules-verify=', '.well-known/place-rules.json', 'verified by owner', 'username is visible', 'not legal advice', 'owner_verify.js']) assert.ok(v.includes(k), k);
  assert.ok(fs.existsSync(path.join(out, 'lib/owner_verify.js')));
  assert.ok(v.includes('href="../claim.html"'), '/verify/ keeps the route to claim.html for a whole new rules file');
  assert.match(v, /\[\?&\]id=\(\[a-z0-9-\]\+\)\/\.exec\(location\.search\)/, '/verify/ preselects ?id=');
  const ids = require('../data/seed.json').entries.map((e) => e.id);
  for (const id of ids) {
    const h = fs.readFileSync(path.join(out, 'p', id, 'index.html'), 'utf8');
    assert.ok(h.includes(`verify/?id=${id}`) && h.includes('Is this your venue? Verify it'), id);
  }
  assert.match(fs.readFileSync(path.join(out, 'badges/index.html'), 'utf8'), /href="\.\.\/verify\/"/);
  assert.match(fs.readFileSync(path.join(out, 'developers/index.html'), 'utf8'), /owner_verification/);
  assert.match(fs.readFileSync(path.join(out, 'llms.txt'), 'utf8'), /\/verify\//);
  assert.match(fs.readFileSync(path.join(out, 'widget/index.html'), 'utf8'), /no account needed/);
  assert.ok(fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8').includes('/verify/'));
});
