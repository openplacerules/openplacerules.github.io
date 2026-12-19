'use strict';
// Official-source policy change detector (lib/source_watch.js, scripts/watch-sources.js).
const test = require('node:test');
const assert = require('node:assert');
const W = require('../lib/source_watch');

const page = (body, extra = '') => `<!doctype html><html><head><title>Rules</title><style>.a{}</style></head><body>
<nav><a href="/">Home</a><a>Cameras and drones menu</a></nav>
${extra}
<main>${body}</main>
<footer><p>Privacy policy</p><p>Photography archive</p></footer>
<script>var nonce = 'abc';</script></body></html>`;

test('normalization strips scripts, styles, nav, footer, comments and entities', () => {
  const lines = W.htmlToLines(page('<h1>Visit</h1><!-- hidden cameras --><p>Smart glasses &amp; cameras are <b>not permitted</b>.</p>'));
  assert.deepStrictEqual(lines, ['Visit', 'Smart glasses & cameras are not permitted .']);
  assert.ok(!lines.join(' ').includes('menu'), 'nav removed');
  assert.ok(!lines.join(' ').includes('archive'), 'footer removed');
  assert.ok(!lines.join(' ').includes('nonce'), 'script removed');
});

test('normalization removes request-to-request noise (relative times, support ids, random strings)', () => {
  const a = W.stripNoise('Posted 3 hours ago. Support ID: 18.abc-99 Reference ID 77aa Recording is prohibited.');
  assert.ok(!/hours ago/.test(a) && !/18\.abc-99/.test(a));
  assert.ok(a.includes('Recording is prohibited.'));
  const tok = W.stripNoise('Asset aZ39xQ81LmPq02aaZZ19kk recording rules');
  assert.ok(!tok.includes('aZ39xQ81LmPq02aaZZ19kk'));
});

test('policy-line extraction keeps rule lines and drops unrelated lines and duplicates', () => {
  const lines = W.htmlToLines(page('<p>Opening hours are 9 to 5 every day of the week.</p><ul><li>Drones are prohibited in the park.</li><li>Photography is allowed without flash.</li><li>Drones are prohibited in the park.</li><li>The cafe sells coffee and cake.</li></ul>'));
  const pol = W.policyLines(lines);
  assert.deepStrictEqual(pol, ['Drones are prohibited in the park.', 'Photography is allowed without flash.']);
  assert.strictEqual(W.hashLines(pol), W.hashLines(pol.slice()));
  assert.notStrictEqual(W.hashLines(pol), W.hashLines(pol.slice().reverse()));
});

test('policy-line extraction recognises non-English rule wording, and falls back to page text otherwise', () => {
  const ko = W.extract(Buffer.from(page('<p>공원 내 드론 비행과 촬영은 금지되어 있습니다.</p>')), 'text/html');
  assert.strictEqual(ko.basis, 'policy_lines');
  const plain = W.extract(Buffer.from(page('<p>' + 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. '.repeat(6) + '</p><p>' + 'Sed do eiusmod tempor incididunt ut labore. '.repeat(6) + '</p>')), 'text/html');
  assert.strictEqual(plain.basis, 'page_text');
  assert.ok(plain.page_hash.startsWith('sha256:'));
});

test('bot walls and JavaScript shells are not fingerprinted', () => {
  const wall = W.extract(Buffer.from('<html><body><h1>Just a moment...</h1><p>Verifying your browser</p></body></html>'), 'text/html');
  assert.ok(wall.error && wall.challenge);
  const shell = W.extract(Buffer.from('<html><body><div>Loading...</div></body></html>'), 'text/html');
  assert.ok(shell.error);
});

test('diff detection: unchanged text, changed policy line, and line-level diff', () => {
  const before = W.policyLines(W.htmlToLines(page('<p>Drones are prohibited in the park.</p><p>Photography is allowed without flash.</p>')));
  const same = W.policyLines(W.htmlToLines(page('<p>Drones are prohibited in the park.</p><p>Photography is allowed without flash.</p>', '<p>New banner: 5 hours ago</p>')));
  const after = W.policyLines(W.htmlToLines(page('<p>Drones are prohibited in the park.</p><p>Photography is not permitted anywhere.</p><p>Smart glasses must be handed in.</p>')));
  const base = { outcome: 'ok', policy_hash: W.hashLines(before), policy_lines: before, hash_basis: 'policy_lines' };
  const cur = (lines) => ({ outcome: 'ok', policy_hash: W.hashLines(lines), policy_lines: lines, hash_basis: 'policy_lines', entries: ['x'] });
  assert.strictEqual(W.classify(base, cur(same)), 'unchanged');
  assert.strictEqual(W.classify(base, cur(after)), 'changed');
  const d = W.diffLines(before, after);
  assert.deepStrictEqual(d.removed, ['Photography is allowed without flash.']);
  assert.deepStrictEqual(d.added, ['Photography is not permitted anywhere.', 'Smart glasses must be handed in.']);

  const baseline = { sources: { 'https://a.test/': Object.assign({ entries: ['x'] }, base) } };
  const rep = W.compare(baseline, { sources: { 'https://a.test/': cur(after) } });
  assert.strictEqual(rep.counts.changed, 1);
  assert.deepStrictEqual(rep.results[0].diff.added, d.added);
  const md = W.markdownReport(Object.assign({ checked_at: 'now', baseline_captured_at: 'then' }, rep));
  assert.ok(md.includes('+ Smart glasses must be handed in.') && md.includes('- Photography is allowed without flash.'));
});

test('403, 429, 5xx, timeouts and bot walls are unreachable; 404/410 are newly broken', () => {
  assert.strictEqual(W.fetchOutcome({ status: 200 }), 'ok');
  assert.strictEqual(W.fetchOutcome({ status: 404 }), 'broken');
  assert.strictEqual(W.fetchOutcome({ status: 410 }), 'broken');
  for (const s of [401, 403, 405, 406, 429, 500, 503]) assert.strictEqual(W.fetchOutcome({ status: s }), 'blocked', String(s));
  assert.strictEqual(W.fetchOutcome({ error: 'timeout' }), 'timeout');
  assert.strictEqual(W.fetchOutcome({ error: 'ECONNRESET' }), 'error');

  const base = { outcome: 'ok', policy_hash: 'sha256:1', policy_lines: ['Recording is prohibited here.'], entries: ['x'] };
  assert.strictEqual(W.classify(base, { outcome: 'blocked', http_status: 403 }), 'unreachable');
  assert.strictEqual(W.classify(base, { outcome: 'blocked', http_status: 503 }), 'unreachable');
  assert.strictEqual(W.classify(base, { outcome: 'timeout' }), 'unreachable');
  assert.strictEqual(W.classify(base, { outcome: 'error', error: 'ECONNRESET' }), 'unreachable');
  assert.strictEqual(W.classify(base, { outcome: 'ok', content_error: 'bot-wall page' }), 'unreachable');
  assert.strictEqual(W.classify(base, { outcome: 'broken', http_status: 404 }), 'newly_broken_404');
  assert.strictEqual(W.classify(base, { outcome: 'broken', http_status: 410 }), 'newly_broken_404');
  assert.strictEqual(W.classify(undefined, { outcome: 'ok', policy_hash: 'sha256:2' }), 'new_url');
  assert.strictEqual(W.classify({ outcome: 'blocked', http_status: 403 }, { outcome: 'ok', policy_hash: 'sha256:2' }), 'baseline_missing');
});

test('collectSources maps each distinct official URL to the entries that cite it', () => {
  const entries = [
    { id: 'b', source: { url: 'https://x.test/rules', type: 'official' } },
    { id: 'a', source: { url: 'https://x.test/rules', type: 'official' } },
    { id: 'c', source: { url: 'https://news.test/story', type: 'secondary' } },
    { id: 'd', source: { url: 'https://y.test/', type: 'official' } },
  ];
  assert.deepStrictEqual(W.collectSources(entries), [
    { url: 'https://x.test/rules', entries: ['a', 'b'], source_type: 'official' },
    { url: 'https://y.test/', entries: ['d'], source_type: 'official' },
  ]);
  assert.strictEqual(W.collectSources(entries, { officialOnly: false }).length, 3);
});

test('the same policy lines in a different order are unchanged', () => {
  const a = ['Drones are prohibited in the park.', 'Photography is allowed without flash.'];
  const base = { outcome: 'ok', policy_hash: W.hashLines(a), policy_lines: a };
  const rev = a.slice().reverse();
  assert.strictEqual(W.classify(base, { outcome: 'ok', policy_hash: W.hashLines(rev), policy_lines: rev }), 'unchanged');
});

test('the built-in hash matches known SHA-256 values', () => {
  assert.strictEqual(W.hashLines([]), 'sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855');
  assert.strictEqual(W.hashLines(['abc']), 'sha256:ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
  assert.strictEqual(W.hashLines(['a'.repeat(1000)]), 'sha256:41edece42d63e8d9bf515a9ba6932e1c20cbc9f5a5d134645adb5db1b9737ea3');
  assert.strictEqual(W.hashLines(['x'.repeat(55), 'y'.repeat(64)]), 'sha256:121f6df142961eaec3c3b443e18216169cab375d3c95ea6e52f6303cb4b73bb7');
  assert.strictEqual(W.hashLines(['Drones are prohibited.', '撮影禁止']), 'sha256:29a22ae040f298e5e8a1b6e0a0ecb69e483a901b6d5db1d888e6bc13c0e8167c');
});
