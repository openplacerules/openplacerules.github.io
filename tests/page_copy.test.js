'use strict';
const test = require('node:test'), assert = require('node:assert');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), os = require('os');
const copy = require('../lib/page_copy.js');
const { cardSvg } = require('../lib/og_card.js');
const root = path.join(__dirname, '..');
const seed = JSON.parse(fs.readFileSync(path.join(root, 'data/seed.json'), 'utf8'));
const TODAY = '2026-12-06';

const base = (over) => Object.assign({
  id: 'x', name: 'Test Place', kind: 'venue', country: 'GB', region: 'England',
  rules: { camera_glasses: 'prohibited' }, summary: 'The official page lists the rule.',
  status: 'in_force', source: { url: 'https://example.test/policy', publisher: 'Example' },
}, over);

test('sourceStates uses are for plural labels and is for singular', () => {
  assert.strictEqual(copy.sourceStates('camera_glasses', 'prohibited'), 'Source states smart glasses are not permitted');
  assert.strictEqual(copy.sourceStates('robots', 'restricted'), 'Source states robots are restricted');
  assert.strictEqual(copy.sourceStates('drones', 'prohibited'), 'Source states drones are not permitted');
  assert.strictEqual(copy.sourceStates('recording', 'allowed'), 'Source states photography is permitted');
  assert.strictEqual(copy.sourceStates('ai_capture', 'restricted'), 'Source states AI capture is restricted');
  assert.strictEqual(copy.sourceStates('recording', 'unspecified'), 'not stated');
});

test('in-force and in-force temporary titles have no status lead', () => {
  const e = base({ status: 'in_force', name: 'Rijksmuseum-like', kind: 'venue', rules: { recording: 'restricted' } });
  assert.strictEqual(copy.statusLead(e, TODAY), '');
  assert.strictEqual(copy.pageTitle(e, TODAY), 'Can I record or take photos at Rijksmuseum-like? Source states photography is restricted · OpenPlaceRules');
  const t = base({ status: 'in_force_temporary', temporary: true, effective_from: '2026-10-20', expires: '2026-12-18', name: 'Punjab-like', kind: 'jurisdiction', rules: { camera_glasses: 'prohibited' } });
  assert.strictEqual(copy.statusLead(t, TODAY), '');
  assert.ok(!copy.pageTitle(t, TODAY).includes('Proposed') && !copy.pageTitle(t, TODAY).startsWith('Restriction'));
  assert.ok(copy.pageTitle(t, TODAY).startsWith('Can I wear'));
});

test('proposed, starts_soon, expired, stale, under review and unverifiable titles', () => {
  const p = base({ status: 'proposed', name: 'Randwick City Council (Sydney): smart glasses resolution', kind: 'local_government' });
  assert.strictEqual(copy.statusLead(p, TODAY), 'Proposed restriction');
  assert.strictEqual(copy.pageTitle(p, TODAY), 'Proposed restriction: Can I wear Meta glasses or other camera glasses in Randwick City Council (Sydney): smart glasses resolution? Source states smart glasses are not permitted · OpenPlaceRules');
  assert.ok(copy.shareText(p, TODAY).startsWith('Proposed restriction: Can I wear'));
  assert.ok(copy.pageDescription(p, TODAY).startsWith('Proposed, not in force. '));
  assert.deepStrictEqual(copy.ogBanner(p, TODAY), { text: 'Proposed, not in force · what the proposal says', warn: true });

  const s = base({ status: 'starts_soon', effective_from: '2026-12-07', name: 'UK Parliament, Westminster estate (visitor security)', kind: 'legislature' });
  assert.strictEqual(copy.statusLead(s, TODAY), 'Restriction starts 2026-12-07');
  assert.ok(copy.pageTitle(s, TODAY).startsWith('Restriction starts 2026-12-07: Can I wear'));
  assert.ok(copy.shareText(s, TODAY).startsWith('Restriction starts 2026-12-07: Can I wear'));
  assert.ok(copy.pageDescription(s, TODAY).startsWith('Starts 2026-12-07. '));
  assert.deepStrictEqual(copy.ogBanner(s, TODAY), { text: 'Starts 2026-12-07 · not yet in force', warn: true });

  const soon = base({ status: 'starts_soon', effective_from: null, name: 'City pools', kind: 'pool' });
  assert.strictEqual(copy.statusLead(soon, TODAY), 'Restriction starts soon');
  assert.ok(copy.pageTitle(soon, TODAY).startsWith('Restriction starts soon: Can I wear'));
  assert.deepStrictEqual(copy.ogBanner(soon, TODAY), { text: 'Starts soon · not yet in force', warn: true });

  const exp = base({ status: 'in_force', expires: '2026-12-01', temporary: true, name: 'Ended Place', kind: 'venue' });
  assert.strictEqual(copy.statusLead(exp, TODAY), 'Restriction ended 2026-12-01');
  assert.ok(copy.pageTitle(exp, TODAY).startsWith('Restriction ended 2026-12-01: Can I wear'));
  assert.deepStrictEqual(copy.ogBanner(exp, TODAY), { text: 'Ended 2026-12-01 · no longer in force', warn: true });

  const stale = base({ status: 'in_force', stale: true, name: 'Stale Place' });
  assert.strictEqual(copy.statusLead(stale, TODAY), 'Source stale');
  assert.ok(copy.pageTitle(stale, TODAY).startsWith('Source stale: Can I wear'));
  assert.deepStrictEqual(copy.ogBanner(stale, TODAY), { text: 'Source stale · check before relying on this', warn: true });

  const ur = base({ status: 'under_review', name: 'Review Place' });
  assert.strictEqual(copy.statusLead(ur, TODAY), 'Under review');
  assert.ok(copy.pageTitle(ur, TODAY).startsWith('Under review: Can I wear'));
  assert.deepStrictEqual(copy.ogBanner(ur, TODAY), { text: 'Under review · check before relying on this', warn: true });

  const un = base({ status: 'unverifiable', name: 'Unverified Place' });
  assert.strictEqual(copy.statusLead(un, TODAY), 'Unverifiable');
  assert.ok(copy.pageTitle(un, TODAY).startsWith('Unverifiable: Can I wear'));
});

test('starts_soon becomes an ordinary in-force title once the start date arrives', () => {
  const s = base({ status: 'starts_soon', effective_from: '2026-12-07', name: 'UK Parliament, Westminster estate (visitor security)', kind: 'legislature' });
  assert.strictEqual(copy.statusLead(s, '2026-12-07'), '');
  assert.ok(copy.pageTitle(s, '2026-12-07').startsWith('Can I wear'));
});

test('OG cards for proposed keep the existing banner; starts_soon and in-force banners match status', () => {
  const proposed = seed.entries.find((e) => e.id === 'randwick-city-council-sydney-smart-glasses-resolution');
  const svgP = cardSvg(proposed, TODAY);
  assert.ok(svgP.includes('Proposed, not in force · what the proposal says'));
  assert.ok(svgP.includes('#FBBF24'));
  const soon = seed.entries.find((e) => e.id === 'uk-parliament-westminster-estate-visitor-security');
  const svgS = cardSvg(soon, TODAY);
  assert.ok(svgS.includes('Starts 2026-12-07 · not yet in force'));
  const rijks = seed.entries.find((e) => e.id === 'rijksmuseum');
  const svgR = cardSvg(rijks, TODAY);
  assert.ok(svgR.includes('What the source says'));
  assert.ok(!svgR.includes('Proposed') && !svgR.includes('Starts ') && !svgR.includes('#FBBF24'));
});

test('built /p/ pages, meta tags, share links and OG alts follow status-aware titles', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-copy-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test', TODAY });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const checks = {
    'randwick-city-council-sydney-smart-glasses-resolution': {
      title: copy.pageTitle(seed.entries.find((e) => e.id === 'randwick-city-council-sydney-smart-glasses-resolution'), TODAY),
      share: copy.shareText(seed.entries.find((e) => e.id === 'randwick-city-council-sydney-smart-glasses-resolution'), TODAY),
      lead: 'Proposed restriction:',
    },
    'uk-parliament-westminster-estate-visitor-security': {
      title: copy.pageTitle(seed.entries.find((e) => e.id === 'uk-parliament-westminster-estate-visitor-security'), TODAY),
      share: copy.shareText(seed.entries.find((e) => e.id === 'uk-parliament-westminster-estate-visitor-security'), TODAY),
      lead: 'Restriction starts 2026-12-07:',
    },
    'miami-g20-summit-drone-restriction-faa-tfr-fdc-6-1301': {
      title: copy.pageTitle(seed.entries.find((e) => e.id === 'miami-g20-summit-drone-restriction-faa-tfr-fdc-6-1301'), TODAY),
      share: copy.shareText(seed.entries.find((e) => e.id === 'miami-g20-summit-drone-restriction-faa-tfr-fdc-6-1301'), TODAY),
      lead: 'Restriction starts 2026-12-12:',
    },
    'rijksmuseum': {
      title: copy.pageTitle(seed.entries.find((e) => e.id === 'rijksmuseum'), TODAY),
      share: copy.shareText(seed.entries.find((e) => e.id === 'rijksmuseum'), TODAY),
      lead: null,
    },
  };
  for (const [id, want] of Object.entries(checks)) {
    const html = fs.readFileSync(path.join(out, 'p', id, 'index.html'), 'utf8');
    assert.ok(html.includes(`<title>${want.title.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</title>`), id + ' title');
    assert.ok(html.includes(`property="og:title" content="${want.title.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}"`), id + ' og:title');
    assert.ok(html.includes('name="twitter:title" content="' + want.title.replace(/&/g, '&amp;').replace(/"/g, '&quot;') + '"'), id + ' twitter:title');
    assert.ok(html.includes('https://x.com/intent/post?text=' + encodeURIComponent(want.share)), id + ' share');
    if (want.lead) {
      assert.ok(want.title.startsWith(want.lead), id + ' lead');
      assert.ok(!/Source states smart glasses is /.test(html), id + ' grammar');
    } else {
      assert.ok(want.title.startsWith('Can I '), id + ' in-force unchanged shape');
      assert.ok(!want.title.includes('Proposed') && !want.title.includes('Restriction starts'), id + ' no lead');
    }
  }
  // An in-force glasses page must keep the Can I … shape, with only the plural grammar fix.
  const climb = fs.readFileSync(path.join(out, 'p', 'sydney-harbour-bridgeclimb', 'index.html'), 'utf8');
  assert.match(climb, /<title>Can I wear Meta glasses or other camera glasses at Sydney Harbour BridgeClimb\? Source states smart glasses are not permitted · OpenPlaceRules<\/title>/);
  assert.ok(!/smart glasses is /.test(climb));
  fs.rmSync(out, { recursive: true, force: true });
});

test('on the start date, a starts_soon entry is published as in force in the page and API', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-copy-live-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test', TODAY: '2026-12-07' });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const id = 'uk-parliament-westminster-estate-visitor-security';
  const e = seed.entries.find((x) => x.id === id);
  const title = copy.pageTitle(e, '2026-12-07');
  assert.ok(title.startsWith('Can I wear'), title);
  assert.ok(!title.includes('Restriction starts'), title);
  const html = fs.readFileSync(path.join(out, 'p', id, 'index.html'), 'utf8');
  assert.ok(html.includes(`<title>${title.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</title>`), 'title');
  assert.ok(html.includes('Status: in force'), 'status line');
  assert.ok(!html.includes('Status: starts soon'), 'no starts-soon line');
  assert.ok(!html.includes('Restriction starts 2026-12-07'), 'no starts-soon title');
  const api = JSON.parse(fs.readFileSync(path.join(out, 'api/v1/places', id + '.json'), 'utf8'));
  assert.strictEqual(api.place.status, 'in_force');
  const rules = JSON.parse(fs.readFileSync(path.join(out, 'p', id, 'rules.json'), 'utf8'));
  assert.strictEqual(rules.status, 'in_force');
  const listed = JSON.parse(fs.readFileSync(path.join(out, 'api/v1/places.json'), 'utf8')).places.find((p) => p.id === id);
  assert.strictEqual(listed.status, 'in_force');
  // A later starts_soon entry must not flip early.
  const miami = JSON.parse(fs.readFileSync(path.join(out, 'api/v1/places', 'miami-g20-summit-drone-restriction-faa-tfr-fdc-6-1301.json'), 'utf8'));
  assert.strictEqual(miami.place.status, 'starts_soon');
  fs.rmSync(out, { recursive: true, force: true });
});

test('after the end date, a temporary entry is published as expired in the page and API', () => {
  const id = 'punjab-province-pakistan';
  const buildOn = (day) => {
    const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-copy-exp-'));
    const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test', TODAY: day });
    execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
    return out;
  };
  let out = buildOn('2026-12-19');
  const html = fs.readFileSync(path.join(out, 'p', id, 'index.html'), 'utf8');
  assert.ok(html.includes('Restriction ended 2026-12-18'), 'ended title');
  assert.ok(html.includes('Status: expired'), 'status line');
  assert.strictEqual(JSON.parse(fs.readFileSync(path.join(out, 'api/v1/places', id + '.json'), 'utf8')).place.status, 'expired');
  assert.strictEqual(JSON.parse(fs.readFileSync(path.join(out, 'p', id, 'rules.json'), 'utf8')).status, 'expired');
  fs.rmSync(out, { recursive: true, force: true });
  out = buildOn('2026-12-18');
  const html18 = fs.readFileSync(path.join(out, 'p', id, 'index.html'), 'utf8');
  assert.ok(!html18.includes('Restriction ended'), 'still in force on the last day');
  assert.ok(html18.includes('Status: in force temporary'), 'status line on last day');
  assert.strictEqual(JSON.parse(fs.readFileSync(path.join(out, 'api/v1/places', id + '.json'), 'utf8')).place.status, 'in_force_temporary');
  fs.rmSync(out, { recursive: true, force: true });
});
