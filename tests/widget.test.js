'use strict';
// Venue widget: render core (lib/widget.js), the /widget/v1.js bundle, /embed/<id>/ pages and links.
const test = require('node:test');
const assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs'));
const os = require('os');
const path = require('path');
const vm = require('vm');
const zlib = require('zlib');
const { execFileSync } = require('child_process');
const W = require('../lib/widget');
const registry = require('../lib/registry');

const root = path.join(__dirname, '..');
const entries = registry.loadPublished(path.join(root, 'data')).entries;
let out;
function built() {
  if (out) return out;
  out = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-widget-'));
  execFileSync('node', [path.join(root, 'scripts', 'build_growth.js'), out], { stdio: 'ignore', env: { ...process.env, WANTED_JSON: path.join(out, 'none.json') } });
  return out;
}
const place = (o) => Object.assign({ id: 'x-museum', name: 'X Museum', rules: { recording: 'restricted' }, zones: [], summary: 'Photos ok, no flash.', source: { url: 'https://x.example/rules', publisher: 'X Museum' }, retrieved: '2026-11-21', owner_verified: false, page: 'https://openplacerules.org/p/x-museum/' }, o);

test('render: name, all five rules with "Not stated", sources, disclaimer, link back, status', () => {
  const h = W.html(place());
  assert.match(h, /<h2 id="opr-h-x-museum">Rules for X Museum<\/h2>/);
  for (const [, label] of W.ACTS) assert.ok(h.includes(`<span>${label}</span>`), label);
  assert.strictEqual((h.match(/Not stated/g) || []).length, 4);
  assert.match(h, /class="v restricted">Restricted</);
  assert.match(h, /href="https:\/\/x\.example\/rules"/);
  assert.match(h, /Informational, not legal advice/);
  assert.match(h, /href="https:\/\/openplacerules\.org\/p\/x-museum\/"/);
  assert.match(h, />Listed</);
  assert.match(W.html(place({ owner_verified: true })), />Verified by owner</);
  assert.match(W.html(place({ owner_verified: true, owner_verification: { status: 'verified', domain: 'x.test', verified_at: '2026-12-01' } })), /proved its domain on 2026-12-01/);
  assert.match(h, /aria-labelledby="opr-h-x-museum"/);
  assert.match(h, /aria-label="Device rules"/);
});

test('render: escapes text and never links non-https URLs', () => {
  const h = W.html(place({ name: '<img src=x onerror=alert(1)>', source: { url: 'javascript:alert(1)', publisher: '"><b>' }, page: 'http://evil.example/' }));
  assert.ok(!h.includes('<img'));
  assert.ok(!/javascript:/i.test(h));
  assert.ok(!h.includes('evil.example'));
  assert.ok(h.includes('&lt;img'));
  assert.match(W.html(place(), { theme: 'dark' }), /data-theme="dark"/);
  assert.match(W.html(place(), { theme: 'bogus' }), /data-theme="auto"/);
});

function lum(hex) {
  const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };

test('contrast: every text colour is at least 4.5:1 in light and dark', () => {
  for (const th of ['light', 'dark']) {
    const p = W.PAL[th];
    for (const k of ['fg', 'mu', 'ln']) assert.ok(ratio(p[k], p.bg) >= 4.5, `${th} ${k} ${ratio(p[k], p.bg).toFixed(2)}`);
    for (const k of Object.keys(W.WORD)) assert.ok(ratio(p[k][0], p[k][1]) >= 4.5, `${th} ${k} ${ratio(p[k][0], p[k][1]).toFixed(2)}`);
  }
});

test('bundle: /widget/v1.js under 8 KB gzipped, no network beyond its own API, no storage or tracking', () => {
  const js = fs.readFileSync(path.join(built(), 'widget', 'v1.js'), 'utf8');
  const gz = zlib.gzipSync(js).length;
  assert.ok(gz < 8192, `gzipped ${gz} bytes`);
  new vm.Script(js); // parses
  const code = js.replace(/^\/\*![^]*?\*\//, '');
  assert.ok(!/https?:\/\//.test(code), 'no hard-coded URLs in code');
  for (const bad of ['XMLHttpRequest', 'sendBeacon', 'WebSocket', 'EventSource', 'localStorage', 'sessionStorage', 'document.cookie', 'new Image', 'import(', '@import', 'url(', 'createElement(\'script', 'createElement("script', 'createElement(\'img', 'ev' + 'al(']) assert.ok(!code.includes(bad), bad);
  assert.strictEqual((code.match(/fetch\(/g) || []).length, 1);
  assert.match(code, /fetch\(\(opt\.base \|\| BASE\) \+ '\/api\/v1\/places\/' \+ id \+ '\.json', \{ credentials: 'omit', referrerPolicy: 'no-referrer' \}\)/);
});

test('loader: fetches only /api/v1/places/<id>.json next to the script and renders into a Shadow DOM', async () => {
  const js = fs.readFileSync(path.join(built(), 'widget', 'v1.js'), 'utf8');
  const calls = [], shadows = [];
  const tag = { attrs: { 'data-place': 'x-museum', 'data-theme': 'dark' }, getAttribute(k) { return this.attrs[k] || null; }, setAttribute(k, v) { this.attrs[k] = v; }, parentNode: { insertBefore() {} }, nextSibling: null };
  const document = {
    currentScript: { src: 'https://openplacerules.org/widget/v1.js' }, readyState: 'complete',
    querySelectorAll: () => [tag],
    createElement: () => ({ setAttribute() {}, attachShadow() { const s = { innerHTML: '' }; shadows.push(s); this.shadowRoot = s; return s; } }),
  };
  const fetch = (u, o) => { calls.push([u, o]); return Promise.resolve({ ok: true, json: () => Promise.resolve({ place: place() }) }); };
  const ctx = { document, fetch, window: {} };
  vm.runInNewContext(js, ctx);
  await new Promise((r) => setTimeout(r, 20));
  assert.deepStrictEqual(calls.map((c) => c[0]), ['https://openplacerules.org/api/v1/places/x-museum.json']);
  assert.strictEqual(calls[0][1].credentials, 'omit');
  assert.strictEqual(shadows.length, 1);
  assert.match(shadows[0].innerHTML, /<style>:host\{all:initial/);
  assert.match(shadows[0].innerHTML, /Rules for X Museum/);
  assert.match(shadows[0].innerHTML, /data-theme="dark"/);
  assert.strictEqual(typeof ctx.window.OpenPlaceRulesWidget.mount, 'function');
  ctx.window.OpenPlaceRulesWidget.mount({ attachShadow() { return {}; } }, '../../etc/passwd');
  assert.strictEqual(calls.length, 1, 'bad ids are not fetched');
});

test('iframe: every entry has /embed/<id>/ with no external resources', () => {
  const o = built();
  for (const e of entries) {
    const f = path.join(o, 'embed', e.id, 'index.html');
    assert.ok(fs.existsSync(f), e.id);
  }
  for (const e of entries.slice(0, 40)) {
    const h = fs.readFileSync(path.join(o, 'embed', e.id, 'index.html'), 'utf8');
    assert.ok(h.includes('Rules for ' + W.esc(e.name)), e.id);
    assert.match(h, /Informational, not legal advice/);
    assert.ok(!/<script[^>]+src=|<link[^>]+href=|<img|<iframe|url\(|@import/i.test(h), e.id);
    assert.match(h, /name="robots" content="noindex"/);
  }
});

test('links: widget box on /p/ pages, /widget/ explainer, /badges/, /developers/, llms.txt, sitemap', () => {
  const o = built();
  const e = entries.find((x) => x.id === 'rijksmuseum');
  const p = fs.readFileSync(path.join(o, 'p', e.id, 'index.html'), 'utf8');
  assert.match(p, /Widget for your website/);
  assert.ok(p.includes('widget/v1.js&quot; data-place=&quot;rijksmuseum&quot;'));
  assert.ok(p.includes('/embed/rijksmuseum/'));
  const w = fs.readFileSync(path.join(o, 'widget', 'index.html'), 'utf8');
  assert.match(w, /id="w-place"/);
  assert.match(w, /Copy script/);
  assert.match(w, /Copy iframe/);
  assert.match(fs.readFileSync(path.join(o, 'badges', 'index.html'), 'utf8'), /href="\.\.\/widget\/"/);
  assert.match(fs.readFileSync(path.join(o, 'developers', 'index.html'), 'utf8'), /href="\.\.\/widget\/"/);
  assert.match(fs.readFileSync(path.join(o, 'llms.txt'), 'utf8'), /\/widget\/v1\.js/);
  assert.match(fs.readFileSync(path.join(o, 'sitemap.xml'), 'utf8'), /\/widget\/<\/loc>/);
});
