'use strict';
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const badge = require('../lib/badge.js');
const registry = require('../lib/registry');
const store = require('../lib/store');
const SITE = 'https://example.test';

let out;
function build() {
  if (out) return out;
  out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-badges-'));
  const env = Object.assign({}, process.env, { SITE_URL: SITE });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  return out;
}

function assertValidBadge(svg, status, msg) {
  assert.ok(svg.startsWith('<svg xmlns="http://www.w3.org/2000/svg"'), msg);
  assert.match(svg, /role="img"/, msg);
  const title = svg.match(/<title>([^<]*)<\/title>/);
  assert.ok(title && title[1].startsWith(`Place rules: OpenPlaceRules, ${status === 'owner-verified' ? 'verified by owner' : status}`), msg + ' title');
  assert.match(svg, />Place rules<\/text>/, msg); assert.match(svg, />OpenPlaceRules<\/text>/, msg);
  assert.ok(svg.includes(`>${badge.STATUS[status].text}</text>`), msg + ' status text');
  assert.ok(svg.includes('fill="#EA580C"'), msg + ' orange');
  assert.match(svg, /height="20"/, msg);
  assert.ok(!/href=|xlink:|@import|url\((?!#)|<image|<script|https?:\/\/(?!www\.w3\.org\/2000\/svg)/.test(svg), msg + ' self-contained');
  // well-formed enough: balanced tags, one root
  const opens = (svg.match(/<(?!\/)[a-zA-Z][^>]*[^/]>/g) || []).length, closes = (svg.match(/<\/[a-zA-Z]+>/g) || []).length;
  assert.strictEqual(opens, closes, msg + ' balanced tags');
}

function luminance(hex) {
  const c = hex.replace('#', '').match(/../g).map((h) => parseInt(h, 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
const contrast = (a, b) => { const [x, y] = [luminance(a), luminance(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };

test('badge status: listed for reported entries, owner-verified only for owner files from the claim flow', () => {
  assert.strictEqual(badge.badgeStatus({ verification: 'reported, unverified by owner' }), 'listed');
  assert.strictEqual(badge.badgeStatus({}), 'listed');
  assert.strictEqual(badge.badgeStatus({ verification: 'verified by owner (dns, 2026-12-01)' }), 'owner-verified');
  assert.strictEqual(badge.badgeStatus({ verification: 'verified by owner (meta, 2026-12-01)', stale: true }), 'listed', 'stale owner file');
  assert.strictEqual(badge.badgeStatus({ verification: 'unverified; verified by owner later?' }), 'listed', 'prefix only');
  assert.strictEqual(badge.badgeStatus({ verification: 'reported, unverified by owner', status: 'proposed' }), 'proposed', 'proposed entry');
  assert.strictEqual(badge.badgeStatus({ verification: 'verified by owner (dns, 2026-12-01)', status: 'proposed' }), 'owner-verified');
  // the record scripts/verify_claim.js writes to data/owner/<domain>.json, run through the same merge the build uses
  const rec = { domain: 'museum.example', method: 'well-known', verified_at: '2026-12-01T00:00:00Z', fetched_at: '2026-12-01T00:00:00Z', file_url: 'https://museum.example/.well-known/place-rules.json',
    file: { place: { name: 'Example Museum' }, rules: { recording: 'restricted' }, updated: '2026-12-01' }, supersedes: ['rijksmuseum'] };
  const seed = JSON.parse(fs.readFileSync(path.join(root, 'data/seed.json'), 'utf8'));
  const db = registry.assemble(seed, [rec]);
  const owner = db.entries.find((e) => e.id === 'owner-museum-example');
  assert.deepStrictEqual(store.ownerToEntry(rec).verification.startsWith('verified by owner'), true);
  assert.strictEqual(badge.badgeStatus(owner), 'owner-verified');
  assert.ok(db.superseded.some((e) => e.id === 'rijksmuseum' && e.superseded_by === owner.id));
  // every published seed entry today is listed (or proposed, when its official record shows only a proposal)
  for (const e of registry.loadPublished(path.join(root, 'data')).entries) if (!/^verified/.test(e.verification || '')) assert.strictEqual(badge.badgeStatus(e), e.status === 'proposed' ? 'proposed' : 'listed', e.id);
});

test('badge SVGs are accessible, self-contained and readable', () => {
  for (const st of ['listed', 'owner-verified', 'proposed']) assertValidBadge(badge.venueBadgeSvg(st, 'A & B <Museum>'), st, st);
  assert.ok(badge.venueBadgeSvg('listed', 'A & B <Museum>').includes('A &amp; B &lt;Museum&gt;'), 'escaped name');
  assert.match(badge.venueBadgeSvg('owner-verified', 'X', '2026-12-01'), />verified by owner ✓ 2026-12-01<\/text>/);
  assert.doesNotMatch(badge.venueBadgeSvg('owner-verified', 'X', 'bad<date'), /bad/);
  const svg = badge.venueBadgeSvg('owner-verified');
  const pairs = [...svg.matchAll(/<rect x="\d+" width="\d+" height="20" fill="(#[0-9A-F]{6})"\/>/g)].map((m) => m[1]);
  const inks = [...svg.matchAll(/<text [^>]*fill="(#[0-9A-F]{6})"/g)].map((m) => m[1]);
  assert.strictEqual(pairs.length, 3); assert.strictEqual(inks.length, 3);
  for (const st of ['listed', 'owner-verified']) {
    const s = badge.venueBadgeSvg(st);
    const bg = [...s.matchAll(/<rect x="\d+" width="\d+" height="20" fill="(#[0-9A-F]{6})"\/>/g)].map((m) => m[1]);
    const fg = [...s.matchAll(/<text [^>]*fill="(#[0-9A-F]{6})"/g)].map((m) => m[1]);
    bg.forEach((b, i) => assert.ok(contrast(b, fg[i]) >= 4.5, `${st} segment ${i}: ${b}/${fg[i]} contrast ${contrast(b, fg[i]).toFixed(2)}`));
  }
  // segments tile the badge exactly
  const W = Number(svg.match(/width="(\d+)"/)[1]);
  const segs = [...svg.matchAll(/<rect x="(\d+)" width="(\d+)" height="20"/g)].map((m) => [+m[1], +m[2]]);
  assert.strictEqual(segs[0][0], 0); segs.slice(1).forEach((s, i) => assert.strictEqual(s[0], segs[i][0] + segs[i][1]));
  assert.strictEqual(segs[2][0] + segs[2][1], W);
});

test('snippets point at the entry page and its badge', () => {
  const e = { id: 'rijksmuseum', name: 'Rijks "museum" [A]' };
  const s = badge.snippets(e, SITE);
  assert.strictEqual(s.page, `${SITE}/p/rijksmuseum/`); assert.strictEqual(s.img, `${SITE}/badge/rijksmuseum.svg`);
  assert.strictEqual(s.html, `<a href="${SITE}/p/rijksmuseum/"><img src="${SITE}/badge/rijksmuseum.svg" alt="Place rules for Rijks &quot;museum&quot; [A] on OpenPlaceRules" height="20"></a>`);
  assert.strictEqual(s.markdown, `[![Place rules for Rijks "museum" \\[A\\] on OpenPlaceRules](${SITE}/badge/rijksmuseum.svg)](${SITE}/p/rijksmuseum/)`);
});

test('build: every entry gets /badge/<id>.svg and a "Badge for your website" box with matching snippets', () => {
  const dir = build();
  const entries = registry.loadPublished(path.join(root, 'data')).entries;
  const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  for (const e of entries) {
    const st = badge.badgeStatus(e);
    const svg = fs.readFileSync(path.join(dir, 'badge', e.id + '.svg'), 'utf8');
    assertValidBadge(svg, st, e.id);
    assert.ok(svg.includes(`<title>Place rules: OpenPlaceRules, ${st} (`), e.id);
    const html = fs.readFileSync(path.join(dir, 'p', e.id, 'index.html'), 'utf8');
    const sn = badge.snippets(e, SITE);
    assert.ok(html.includes('<b>Badge for your website</b>'), e.id);
    assert.ok(html.includes(esc(sn.html)) && html.includes(esc(sn.markdown)), e.id + ' snippets');
    assert.ok(sn.html.includes(`href="${SITE}/p/${e.id}/"`) && sn.html.includes(`src="${SITE}/badge/${e.id}.svg"`) && /alt="[^"]+"/.test(sn.html), e.id);
    assert.ok(html.includes(`Status: <b>${st === 'proposed' ? 'listed, proposed (not in force)' : st}</b>`) && html.includes('href="../../badges/"') && html.includes('data-copy="badge-html-'), e.id);
  }
  // generic badges survive alongside the per-entry ones
  for (const f of ['published.svg', 'verified.svg', 'camera-glasses-prohibited.svg']) assert.ok(fs.readFileSync(path.join(dir, 'badge', f), 'utf8').startsWith('<svg'), f);
});

test('build: /badges/ explainer, footer link and sitemap entry', () => {
  const dir = build();
  const page = fs.readFileSync(path.join(dir, 'badges/index.html'), 'utf8');
  for (const s of ['not an endorsement', 'not legal advice', '<b>listed</b>', '<b>verified by owner</b>', 'href="../verify/"', 'href="../claim.html"', 'issues/new?template=claim.md&amp;labels=claim', 'src="../badge/rijksmuseum.svg"', 'data-copy="ex-html"'])
    assert.ok(page.includes(s), s);
  assert.ok(fs.existsSync(path.join(root, '.github/ISSUE_TEMPLATE/claim.md')), 'the claim issue form the page links to');
  assertValidBadge(fs.readFileSync(path.join(dir, 'badges/listed.svg'), 'utf8'), 'listed', 'sample listed');
  assertValidBadge(fs.readFileSync(path.join(dir, 'badges/owner-verified.svg'), 'utf8'), 'owner-verified', 'sample owner-verified');
  for (const f of ['press/index.html', 'places/index.html', 'p/rijksmuseum/index.html']) assert.ok(/href="(\.\.\/)+badges\/">Badges<\/a>/.test(fs.readFileSync(path.join(dir, f), 'utf8')), 'footer link on ' + f);
  assert.ok(fs.readFileSync(path.join(dir, 'p/rijksmuseum/index.html'), 'utf8').includes('https://x.com/intent/post') && fs.readFileSync(path.join(dir, 'p/rijksmuseum/index.html'), 'utf8').includes('via=openplacerules'), 'place pages have a user-clicked Share on X link credited to @openplacerules');
  assert.ok(fs.readFileSync(path.join(dir, 'p/rijksmuseum/index.html'), 'utf8').includes('https://bsky.app/profile/openplacerules.bsky.social'), 'place page footer links to Bluesky');
  assert.ok(fs.readFileSync(path.join(dir, 'index.html'), 'utf8').includes('href="badges/">Badges</a>'), 'home link');
  assert.ok(fs.readFileSync(path.join(dir, 'sitemap.xml'), 'utf8').includes(`<loc>${SITE}/badges/</loc>`), 'sitemap');
  assert.ok(fs.readFileSync(path.join(dir, 'llms.txt'), 'utf8').includes(`${SITE}/badges/`), 'llms.txt');
});

test('no entry id collides with a generic badge name', () => {
  const entries = registry.loadPublished(path.join(root, 'data')).entries;
  for (const e of entries) {
    assert.match(e.id, /^[a-z0-9][a-z0-9-]*$/, e.id);
    assert.ok(!badge.RESERVED.has(e.id) && !/^(camera-glasses|recording|ai-capture|robots|drones)-(prohibited|restricted|allowed|unspecified)$/.test(e.id), e.id);
  }
});

test('changelog: dated site updates on /changes/ and in the feed', () => {
  const dir = build();
  const log = JSON.parse(fs.readFileSync(path.join(root, 'data/site-changes.json'), 'utf8')).updates;
  const html = fs.readFileSync(path.join(dir, 'changes/index.html'), 'utf8');
  const feed = fs.readFileSync(path.join(dir, 'changes.xml'), 'utf8');
  for (const c of log) {
    assert.match(c.date, /^\d{4}-\d{2}-\d{2}$/);
    assert.ok(html.includes(`id="update-${c.id}"`) && html.includes(`${c.date}: ${c.title}`), c.id);
    assert.ok(feed.includes(`<id>${SITE}/changes/#update-${c.id}</id>`), c.id + ' feed');
  }
  for (const h of ['5a1e86b', '47e2a68', 'd928418', 'cb7afc4']) assert.ok(html.includes(`/commit/${h}"`), h);
  assert.ok(html.includes('data-filter="site"'));
});
