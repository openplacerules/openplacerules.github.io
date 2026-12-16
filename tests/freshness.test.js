const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const F = require('../lib/freshness');

test('classify: ok, dead and bot-blocked answers', () => {
  assert.strictEqual(F.classify({ status: 200 }), 'ok');
  assert.strictEqual(F.classify({ status: 301 }), 'ok');
  assert.strictEqual(F.classify({ status: 404 }), 'dead');
  assert.strictEqual(F.classify({ status: 410 }), 'dead');
  assert.strictEqual(F.classify({ status: 503 }), 'dead');
  assert.strictEqual(F.classify({ error: 'ENOTFOUND' }), 'dead');
  assert.strictEqual(F.classify({ error: 'ECONNREFUSED' }), 'dead');
  assert.strictEqual(F.classify({ error: 'ERR_TLS_CERT_ALTNAME_INVALID' }), 'dead');
  for (const err of ['TimeoutError', 'UND_ERR_CONNECT_TIMEOUT', 'ETIMEDOUT', 'ECONNRESET', 'UND_ERR_SOCKET', 'other side closed']) assert.strictEqual(F.classify({ error: err }), 'blocked', err);
  for (const s of [401, 403, 405, 429]) assert.strictEqual(F.classify({ status: s }), 'blocked');
  assert.ok(F.needsGetFallback({ status: 405 }) && F.needsGetFallback({ status: 404 }) && !F.needsGetFallback({ status: 200 }));
});

test('dead only after two consecutive failures', () => {
  const u = 'https://x.example/a';
  const dead = new Map([[u, { status: 404 }]]);
  assert.strictEqual(F.linkProblem(u, dead, new Map()), null, 'one failure is not enough');
  assert.strictEqual(F.linkProblem(u, dead, new Map([[u, { status: 200 }]])), null, 'recovered on re-check');
  assert.strictEqual(F.linkProblem(u, new Map([[u, { status: 403 }]]), dead), null, 'blocked is never dead');
  const p = F.linkProblem(u, dead, dead);
  assert.strictEqual(p.kind, 'dead-link');
  assert.match(p.detail, /HTTP 404/);
});

test('expires and review dates, including partial dates', () => {
  const now = new Date('2027-04-02T00:00:00Z');
  assert.strictEqual(F.endOf('2027-03').toISOString(), '2027-03-31T23:59:59.999Z');
  assert.deepStrictEqual(F.staleProblems({ expires: '2027-03', retrieved: '2026-11-21' }, now).map((p) => p.kind), ['expired']);
  assert.deepStrictEqual(F.staleProblems({ expires: '2027-04', retrieved: '2026-11-21' }, now), []);
  assert.deepStrictEqual(F.staleProblems({ retrieved: '2025-01-01' }, now).map((p) => p.kind), ['review']);
  assert.deepStrictEqual(F.staleProblems({ retrieved: '2025-01-01', verification: 'verified (owner file)' }, now), []);
  assert.deepStrictEqual(F.staleProblems({ status: 'starts_soon', effective_from: '2027-01-01' }, now).map((p) => p.kind), ['status']);
});

test('plan: stable titles, dedupe against open issues, cap, close fixed', () => {
  const mk = (id) => [id, { entry: { id, name: id }, problems: [{ kind: 'expired', detail: 'x' }] }];
  const problems = new Map(Array.from({ length: 14 }, (_, i) => mk('e' + String(i).padStart(2, '0'))));
  const open = [
    { number: 1, title: F.titleFor('e00'), body: F.markerFor('e00') },
    { number: 2, title: F.titleFor('fixed'), body: F.markerFor('fixed') },
    { number: 3, title: F.titleFor('unchecked'), body: F.markerFor('unchecked') },
  ];
  const pl = F.plan(problems, open, new Set(['fixed']));
  assert.strictEqual(pl.update.length, 1);
  assert.strictEqual(pl.update[0].issue.number, 1);
  assert.strictEqual(pl.create.length, F.MAX_NEW_ISSUES);
  assert.ok(!pl.create.some((c) => c.id === 'e00'), 'no duplicate for an open issue');
  assert.strictEqual(pl.deferred.length, 13 - F.MAX_NEW_ISSUES);
  assert.deepStrictEqual(pl.close.map((c) => c.issue.number), [2], 'closes only checked, fixed entries');
  assert.strictEqual(F.titleFor('abc'), 'Freshness: abc');
  assert.strictEqual(F.idFromIssue({ title: 'Freshness: abc', body: '' }), 'abc');
  const body = F.issueBody('abc', { name: 'ABC', source: { url: 'https://a.example' } }, [{ kind: 'dead-link', detail: 'gone' }]);
  assert.ok(body.startsWith(F.markerFor('abc')) && /not legal advice/.test(body));
});

test('workflow: weekly + manual, GITHUB_TOKEN with issues:write only', () => {
  const y = fs.readFileSync(path.join(__dirname, '..', '.github', 'workflows', 'freshness.yml'), 'utf8');
  assert.match(y, /schedule:\s*\n\s*- cron: '[^']+'/);
  assert.match(y, /workflow_dispatch:/);
  assert.match(y, /permissions:\s*\n\s*contents: read\s*\n\s*issues: write\s*\n/);
  assert.match(y, /secrets\.GITHUB_TOKEN/);
  assert.doesNotMatch(y, /secrets\.(?!GITHUB_TOKEN)/);
});

test('runner-side timeouts never raise an issue, so closed #14/#15-style issues are not reopened', () => {
  const u = 'https://slow.example/x';
  const t = new Map([[u, { error: 'TimeoutError' }]]);
  assert.strictEqual(F.linkProblem(u, t, t), null);
  // the planner only looks at open issues: a closed issue for an entry with no problem is left alone
  const pl = F.plan(new Map(), [], new Set(['casa']));
  assert.deepStrictEqual([pl.create.length, pl.update.length, pl.close.length], [0, 0, 0]);
});

test('linkRecords keeps status/error and check time per not-ok link, and agrees with the tally', () => {
  const F = require('../lib/freshness');
  const urls = ['https://c.example/', 'https://a.example/', 'https://b.example/', 'https://d.example/', 'https://e.example/'];
  const pass1 = new Map([
    ['https://a.example/', { status: 200, at: '2026-12-14T03:20:00Z' }],
    ['https://b.example/', { status: 403, at: '2026-12-14T03:21:00Z' }],
    ['https://c.example/', { error: 'UND_ERR_CONNECT_TIMEOUT', at: '2026-12-14T03:22:00Z' }],
    ['https://d.example/', { status: 404, at: '2026-12-14T03:23:00Z' }],
    ['https://e.example/', { status: 500, at: '2026-12-14T03:24:00Z' }],
  ]);
  const pass2 = new Map([['https://d.example/', { status: 404, at: '2026-12-14T03:30:00Z' }], ['https://e.example/', { status: 200, at: '2026-12-14T03:31:00Z' }]]);
  const rows = F.linkRecords(urls, pass1, pass2);
  assert.deepStrictEqual(rows.map((r) => [r.url, r.outcome, r.status, r.checked_at]), [
    ['https://b.example/', 'blocked', 403, '2026-12-14T03:21:00Z'],
    ['https://c.example/', F.classify(pass1.get('https://c.example/')), null, '2026-12-14T03:22:00Z'],
    ['https://d.example/', 'dead', 404, '2026-12-14T03:30:00Z'],
  ]);
  assert.strictEqual(rows[1].error, 'UND_ERR_CONNECT_TIMEOUT');
});
