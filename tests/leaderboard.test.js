'use strict';
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const path = require('path');
const Q = require('../web/growth/quick-check.js');
const L = require('../web/growth/leaderboard.js');

const root = path.join(__dirname, '..');
const load = () => import('node:url').then(({ pathToFileURL }) => import(pathToFileURL(path.join(root, 'scripts/build-leaderboard.mjs')).href));

test('quick checks prefill both GitHub issue templates', () => {
  const e = { id: 'test-place', name: 'A & B <Museum>', source: { url: 'https://example.org/rules?a=1&b=2' } };
  for (const [kind, label] of [['confirmed', 'check:confirmed'], ['changed', 'check:changed']]) {
    const u = new URL(Q.issueUrl(e, kind));
    assert.strictEqual(u.origin + u.pathname, 'https://github.com/openplacerules/openplacerules.github.io/issues/new');
    assert.strictEqual(u.searchParams.get('labels'), label);
    const body = u.searchParams.get('body');
    assert.ok(body.includes('Entry id: test-place'));
    assert.ok(body.includes(e.name));
    assert.ok(body.includes(e.source.url));
    assert.ok(u.searchParams.get('title').includes('test-place'));
    const template = fs.readFileSync(path.join(root, '.github/ISSUE_TEMPLATE', u.searchParams.get('template')), 'utf8');
    assert.ok(template.includes(label));
  }
  const h = Q.html(e, true);
  assert.ok(h.includes('Yes, still right') && h.includes('Something changed'));
  assert.ok(!h.includes('<Museum>'));
});

test('leaderboard counts reviewed contributions, limits repeats and separates maintainers', async () => {
  const M = await load();
  const owner = { login: 'openplacerules', type: 'User' };
  const alice = { login: 'alice', type: 'User' };
  const bob = { login: 'bob', type: 'User' };
  const bot = { login: 'dependabot[bot]', type: 'Bot' };
  let n = 0;
  const base = (user, title, labels = []) => {
    n++;
    return { number: n, user, title, state: 'closed', created_at: '2026-12-01T10:00:00Z',
      html_url: 'https://github.com/openplacerules/openplacerules.github.io/issues/' + n,
      labels: labels.map((name) => ({ name })), body: '' };
  };
  const pr = (user, filename, diff = { added: [], changed: [] }, merged = true) => {
    const item = base(user, 'PR');
    item.pull_request = { merged_at: merged ? '2026-12-02T10:00:00Z' : null };
    if (!merged) item.state = 'open';
    return { item, files: [{ filename, additions: 20, deletions: 0 }], diff, reviews: [], inline: [] };
  };
  const issue = (type, id, accepted = true, actor = owner) => {
    const label = type === 'confirmed' ? 'check:accepted' : 'check:fixed';
    const x = base(alice, 'Check', ['check:' + type].concat(accepted ? [label] : []));
    x.body = 'Check: ' + type + '\nEntry id: ' + id;
    x._events = accepted ? [{ event: 'labeled', actor, label: { name: label } }] : [];
    return x;
  };
  const rule = pr(alice, 'data/seed.json', { added: ['a', 'b'], changed: ['c'] });
  rule.reviews = [
    { id: 1, user: bob, state: 'APPROVED', body: '', submitted_at: '2026-12-02T09:00:00Z' },
    { id: 2, user: bob, state: 'COMMENTED', body: 'Another comment', submitted_at: '2026-12-02T09:01:00Z' },
    { id: 3, user: alice, state: 'COMMENTED', body: 'My own review', submitted_at: '2026-12-02T09:02:00Z' }
  ];
  const prs = [
    rule,
    pr(bob, 'spec/i18n/SPEC.fr.md'),
    pr(bob, 'spec/i18n/SPEC.de.md', undefined, false),
    pr(owner, 'README.md'),
    pr(bot, 'package-lock.json')
  ];
  const items = prs.map((p) => p.item).concat([
    issue('confirmed', 'pending', false),
    issue('confirmed', 'untrusted', true, bob),
    issue('confirmed', 'same'),
    issue('confirmed', 'same'),
    issue('confirmed', 'two'),
    issue('confirmed', 'three'),
    issue('confirmed', 'four'),
    issue('changed', 'changed'),
    issue('changed', 'changed')
  ]);
  const data = { items, prs, byIssue: new Map(), discussions: [], historical: [], maintainers: ['openplacerules'] };
  const result = M.score(data, { maintainers: ['openplacerules'], hidden: [] });
  const a = result.leaderboard.find((p) => p.name === 'alice');
  const b = result.leaderboard.find((p) => p.name === 'bob');
  assert.strictEqual(a.points, 25 * 2 + 10 + 3 + 10);
  assert.strictEqual(b.points, 20 + 5);
  assert.deepStrictEqual(result.team.map((p) => p.name).sort(), ['dependabot[bot]', 'openplacerules']);
  assert.strictEqual(result.pending.length, 1);
  const hidden = M.score(data, { maintainers: ['openplacerules'], hidden: ['ALICE'] });
  assert.ok(!hidden.leaderboard.some((p) => p.name === 'alice'));

  const rendered = L.render(result, 'https://github.com/openplacerules/openplacerules.github.io');
  assert.ok(rendered.includes('How points work'));
  assert.ok(rendered.includes('alice'));
});

test('leaderboard detects only sourced new rules and meaningful corrections', async () => {
  const M = await load();
  const before = [
    { id: 'a', summary: 'Old', retrieved: '2026-01-01', source: { url: 'https://example.org/a' } },
    { id: 'b', summary: 'Same', retrieved: '2026-01-01', source: { url: 'https://example.org/b' } }
  ];
  const after = [
    { ...before[0], summary: 'New' },
    { ...before[1], retrieved: '2026-02-01' },
    { id: 'c', source: { url: 'https://example.org/c' } },
    { id: 'd', source: {} }
  ];
  assert.deepStrictEqual(M.diffEntries(before, after), { added: ['c'], changed: ['a'] });
});
