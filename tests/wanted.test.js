const test = require('node:test');
const assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs'));
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const W = require('../lib/wanted');

const issue = (n, title, date, up = 0, extra = {}) => ({ number: n, title, created_at: date + 'T10:00:00Z', html_url: `https://github.com/o/r/issues/${n}`, reactions: { '+1': up }, comments: 1, state: 'open', ...extra });

test('build: only open requests, real 👍 counts, most 👍 then newest', () => {
  const d = W.build({
    issues: [issue(1, 'Report: Louvre', '2026-11-01', 0), issue(2, 'Report: Tate Modern', '2026-11-20', 3), issue(3, 'A PR', '2026-11-21', 9, { pull_request: {} }), issue(4, 'Closed one', '2026-11-22', 5, { state: 'closed' })],
    discussions: [{ title: 'Add: Prado', url: 'https://github.com/o/r/discussions/5', createdAt: '2026-11-25T00:00:00Z', upvoteCount: 0, closed: false, category: { slug: 'add-a-place' }, comments: { totalCount: 0 } },
      { title: 'Off-topic', url: 'https://github.com/o/r/discussions/6', createdAt: '2026-11-26T00:00:00Z', upvoteCount: 4, closed: false, category: { slug: 'q-a' } }],
    issuesOk: true, discussionsOk: true,
  });
  assert.deepStrictEqual(d.items.map((i) => i.title), ['Tate Modern', 'Prado', 'Louvre']);
  assert.strictEqual(d.items[0].thumbs, 3);
  assert.strictEqual(d.count, 3);
  assert.strictEqual(W.cleanTitle('  report:  X '), 'X');
});

function buildWith(json) {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-wanted-'));
  const env = { ...process.env, WANTED_JSON: json || path.join(out, 'missing.json') };
  if (json === null) env.WANTED_JSON = path.join(out, 'missing.json');
  execFileSync('node', [path.join(__dirname, '..', 'scripts', 'build_growth.js'), out], { env, stdio: 'ignore' });
  return out;
}

test('/wanted/ page: rows with date and link; honest empty and unavailable states', () => {
  const f = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'opr-w-')), 'w.json');
  fs.writeFileSync(f, JSON.stringify(W.build({ issues: [issue(7, 'Report: <Tate> Modern', '2026-11-20', 2)], issuesOk: true })));
  let out = buildWith(f);
  let h = fs.readFileSync(path.join(out, 'wanted', 'index.html'), 'utf8');
  assert.match(h, /&lt;Tate&gt; Modern/);
  assert.match(h, /2026-11-20/);
  assert.match(h, /issues\/7/);
  assert.match(h, /2 👍/);
  assert.match(h, /Request a place/);
  fs.writeFileSync(f, JSON.stringify(W.build({ issuesOk: true, discussionsOk: true })));
  out = buildWith(f);
  h = fs.readFileSync(path.join(out, 'wanted', 'index.html'), 'utf8');
  assert.match(h, /No open requests right now/);
  assert.match(h, /Request a place/);
  assert.doesNotMatch(h, /<table>/);
  out = buildWith(null);
  h = fs.readFileSync(path.join(out, 'wanted', 'index.html'), 'utf8');
  assert.match(h, /not available right now/);
  assert.ok(JSON.parse(fs.readFileSync(path.join(out, 'wanted', 'requests.json'), 'utf8')).items.length === 0);
});
