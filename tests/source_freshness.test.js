'use strict';
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const os = require('os');
const SF = require('../lib/source_freshness');
const F = require('../lib/freshness');

test('normalizeHtml ignores scripts, styles, comments, head and whitespace', () => {
  const a = '<html><head><title>x</title><meta name="csrf" content="abc"></head><body><!-- built 12:01 --><h1>No   smart\n glasses</h1><script>var n=123<\/script><style>p{}</style><p>Visitors &amp; staff</p></body></html>';
  const b = '<html><head><title>y</title></head><body><h1>No smart glasses</h1><script>var n=999<\/script><p>Visitors &amp; staff</p> </body></html>';
  assert.strictEqual(SF.normalizeHtml(a), 'No smart glasses Visitors & staff');
  assert.strictEqual(SF.fingerprint(a).hash, SF.fingerprint(b).hash);
  assert.notStrictEqual(SF.fingerprint(a).hash, SF.fingerprint(b.replace('No smart', 'Smart')).hash);
  assert.match(SF.fingerprint(a).hash, /^sha256:[0-9a-f]{64}$/);
  assert.strictEqual(SF.fingerprint(a).kind, 'html-text');
});

test('nextRecord: first fingerprint, unchanged, changed, re-read, failed fetch', () => {
  const h1 = 'sha256:' + '1'.repeat(64), h2 = 'sha256:' + '2'.repeat(64);
  const first = SF.nextRecord(undefined, { url: 'u', at: '2026-12-16T03:00:00Z', outcome: 'ok', status: 200, hash: h1, kind: 'html-text' }, '2026-11-21');
  assert.deepStrictEqual([first.checked_at, first.valid_until, first.source_hash, first.needs_reread], ['2026-12-16T03:00:00Z', '2027-01-15T03:00:00Z', h1, false]);
  const same = SF.nextRecord(first, { url: 'u', at: '2026-12-23T03:00:00Z', outcome: 'redirect', status: 200, hash: h1 }, '2026-11-21');
  assert.deepStrictEqual([same.checked_at, same.valid_until, same.needs_reread], ['2026-12-23T03:00:00Z', '2027-01-22T03:00:00Z', false]);
  const changed = SF.nextRecord(same, { url: 'u', at: '2026-12-30T03:00:00Z', outcome: 'ok', status: 200, hash: h2 }, '2026-11-21');
  assert.deepStrictEqual([changed.needs_reread, changed.checked_at, changed.source_hash, changed.previous_hash, changed.observed_hash], [true, '2026-12-23T03:00:00Z', h1, h1, h2]);
  const still = SF.nextRecord(changed, { url: 'u', at: '2027-01-06T03:00:00Z', outcome: 'ok', status: 200, hash: h2 }, '2026-11-21');
  assert.strictEqual(still.needs_reread, true, 'stays flagged until a person re-reads');
  const reread = SF.nextRecord(still, { url: 'u', at: '2027-01-07T03:00:00Z', outcome: 'ok', status: 200, hash: h2 }, '2026-12-31');
  assert.deepStrictEqual([reread.needs_reread, reread.source_hash, reread.checked_at], [false, h2, '2027-01-07T03:00:00Z']);
  const blocked = SF.nextRecord(same, { url: 'u', at: '2026-12-30T03:00:00Z', outcome: 'blocked-bot-wall', status: 403, hash: null }, '2026-11-21');
  assert.deepStrictEqual([blocked.checked_at, blocked.source_hash, blocked.link_outcome, blocked.http_status], [same.checked_at, h1, 'blocked-bot-wall', 403]);
});

test('entryFreshness states: unchecked, fresh, stale, changed', () => {
  const e = { id: 'a', source: { url: 'https://s.example/' } };
  assert.strictEqual(SF.entryFreshness(e, { sources: {} }).state, 'unchecked');
  const store = { ttl_days: 30, sources: { 'https://s.example/': { checked_at: '2026-12-16T00:00:00Z', valid_until: '2027-01-15T00:00:00Z', source_hash: 'sha256:aa', needs_reread: false } } };
  assert.strictEqual(SF.entryFreshness(e, store, new Date('2026-12-20T00:00:00Z')).state, 'fresh');
  assert.strictEqual(SF.entryFreshness(e, store, new Date('2027-02-01T00:00:00Z')).state, 'stale');
  store.sources['https://s.example/'].needs_reread = true;
  store.sources['https://s.example/'].observed_hash = 'sha256:bb';
  const c = SF.entryFreshness(e, store, new Date('2026-12-20T00:00:00Z'));
  assert.deepStrictEqual([c.state, c.needs_reread, c.source_hash], ['changed', true, 'sha256:bb']);
  const attached = SF.attach([e], store);
  assert.ok(attached[0].freshness && !e.freshness, 'attach returns new objects');
  assert.strictEqual(SF.attach([e], null)[0], e, 'no store: unchanged');
});

test('link categories: ok, redirect, blocked-bot-wall, dead, timeout; counts by URL and by entry', () => {
  assert.strictEqual(F.category('https://a.example/p', { status: 200, final: 'https://a.example/p' }), 'ok');
  assert.strictEqual(F.category('https://a.example/p', { status: 200, final: 'http://www.a.example/p/' }), 'ok', 'scheme, www and trailing slash are not a redirect');
  assert.strictEqual(F.category('https://a.example/p', { status: 200, final: 'https://a.example/q' }), 'redirect');
  assert.strictEqual(F.category('https://a.example/p', { status: 429 }), 'blocked-bot-wall');
  assert.strictEqual(F.category('https://a.example/p', { error: 'ETIMEDOUT' }), 'timeout');
  assert.strictEqual(F.category('https://a.example/p', { status: 404 }), 'dead');
  assert.strictEqual(F.category('https://a.example/p', { error: 'ENOTFOUND' }), 'dead');
  const urls = ['https://a.example/', 'https://b.example/', 'https://c.example/', 'https://d.example/'];
  const pass1 = new Map([
    ['https://a.example/', { status: 200, final: 'https://a.example/', at: 'T1' }],
    ['https://b.example/', { status: 403, at: 'T1' }],
    ['https://c.example/', { status: 404, at: 'T1' }],
    ['https://d.example/', { status: 500, at: 'T1' }],
  ]);
  const pass2 = new Map([['https://c.example/', { status: 404, at: 'T2' }], ['https://d.example/', { status: 200, final: 'https://d.example/new', at: 'T2' }]]);
  const rows = F.allLinkRecords(urls, pass1, pass2, new Map([['https://a.example/', 98], ['https://b.example/', 2], ['https://c.example/', 1], ['https://d.example/', 1]]));
  assert.deepStrictEqual(rows.map((r) => [r.url, r.outcome, r.status, r.checked_at]), [
    ['https://a.example/', 'ok', 200, 'T1'], ['https://b.example/', 'blocked-bot-wall', 403, 'T1'],
    ['https://c.example/', 'dead', 404, 'T2'], ['https://d.example/', 'redirect', 200, 'T2']]);
  assert.strictEqual(rows[3].final_url, 'https://d.example/new');
  const c = F.categoryCounts(rows);
  assert.deepStrictEqual(c.by_url, { ok: 1, redirect: 1, 'blocked-bot-wall': 1, dead: 1, timeout: 0 });
  assert.deepStrictEqual(c.by_entry, { ok: 98, redirect: 1, 'blocked-bot-wall': 2, dead: 1, timeout: 0 });
  assert.deepStrictEqual([c.distinct_urls, c.entries], [4, 102]);
});

test('published registry entries carry freshness when data/source-freshness.json exists', () => {
  const reg = require('../lib/registry');
  const d = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'opr-fresh-'));
  try {
    fs.copyFileSync(path.join(__dirname, '..', 'data', 'seed.json'), path.join(d, 'seed.json'));
    const seed = JSON.parse(fs.readFileSync(path.join(d, 'seed.json'), 'utf8'));
    const url = seed.entries[0].source.url;
    fs.writeFileSync(path.join(d, 'source-freshness.json'), JSON.stringify({ ttl_days: 30, sources: { [url]: { checked_at: '2026-12-16T03:00:00Z', valid_until: '2027-01-15T03:00:00Z', source_hash: 'sha256:' + 'a'.repeat(64), needs_reread: false, link_outcome: 'ok', http_status: 200 } } }));
    const db = reg.loadPublished(d);
    const mine = db.entries.filter((e) => e.source.url === url);
    assert.ok(mine.length >= 1 && mine.every((e) => e.freshness && e.freshness.checked_at === '2026-12-16T03:00:00Z' && e.freshness.ttl_days === 30));
    assert.ok(db.entries.filter((e) => e.source.url !== url).every((e) => e.freshness && e.freshness.state === 'unchecked'));
    assert.strictEqual(seed.entries[0].freshness, undefined, 'seed.json itself is not changed');
  } finally { fs.rmSync(d, { recursive: true, force: true }); }
});

test('noise stripping: counters, relative times, clock stamps, bot-wall ids and random tokens', () => {
  const a = SF.normalizeHtml('<body><p>No drones. 10542 프린트</p><p>Published 5 hours ago</p><p>인기뉴스 12:57 기준</p></body>');
  const b = SF.normalizeHtml('<body><p>No drones. 10999 프린트</p><p>Published 7 hours ago</p><p>인기뉴스 13:41 기준</p></body>');
  assert.strictEqual(a, b);
  assert.match(a, /No drones/);
  assert.strictEqual(SF.stripNoise('limit 25 miles per hour within 150 m'), 'limit 25 miles per hour within 150 m', 'rule numbers are kept');
  assert.strictEqual(SF.fingerprint('<html><body>Verifying your browser before proceeding... Incident ID: 07fe9ed7-cfij-4379-8885</body></html>').error, 'bot-wall page');
  const rej = SF.fingerprint('<html><head><title>Request Rejected</title></head><body>The requested URL was rejected.<br>Your support ID is: 1276307810239983514</body></html>');
  assert.strictEqual(rej.hash, null);
});

test('a fingerprint from an older normalization is re-baselined, not flagged', () => {
  const prev = { checked_at: '2026-12-16T03:00:00Z', valid_until: '2027-01-15T03:00:00Z', source_hash: 'sha256:' + '1'.repeat(64), needs_reread: true, observed_hash: 'sha256:' + '2'.repeat(64), changed_at: '2026-12-16T03:30:00Z' };
  const n = SF.nextRecord(prev, { url: 'u', at: '2026-12-17T03:00:00Z', outcome: 'ok', status: 200, hash: 'sha256:' + '3'.repeat(64) }, '2026-11-21');
  assert.deepStrictEqual([n.needs_reread, n.source_hash, n.hash_version, n.observed_hash], [false, 'sha256:' + '3'.repeat(64), SF.HASH_VERSION, undefined]);
});
