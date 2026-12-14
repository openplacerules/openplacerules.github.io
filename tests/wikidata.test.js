'use strict';
// Wikidata ids on registry entries (suggested by Matt Whilden, OpenStreetMap US board, 2026-12-13).
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const seed = require('../data/seed.json');
const validate = require('../lib/validate.js');
const SITE = 'https://example.test';
const withQid = seed.entries.filter((e) => e.wikidata);

let out;
function build() {
  if (out) return out;
  out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-wikidata-'));
  const env = Object.assign({}, process.env, { SITE_URL: SITE });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  return out;
}

test('wikidata: ids are well formed and never on temporary airspace or events', () => {
  assert.ok(withQid.length >= 100, 'entries with an id: ' + withQid.length);
  for (const e of withQid) {
    assert.match(e.wikidata, /^Q[1-9][0-9]*$/, e.id);
    assert.ok(!['airspace', 'event', 'exam'].includes(e.kind), e.id + ' kind ' + e.kind);
    assert.ok(!e.temporary, e.id + ' is temporary');
  }
});

test('wikidata: the build writes it to the API JSON and to the place page', () => {
  const dir = build();
  const e = withQid.find((x) => x.id === 'acropolis-museum');
  assert.ok(e, 'acropolis-museum has a Wikidata id');
  const one = JSON.parse(fs.readFileSync(path.join(dir, 'api/v1/places', e.id + '.json'), 'utf8'));
  assert.strictEqual(one.place.wikidata, e.wikidata);
  const list = JSON.parse(fs.readFileSync(path.join(dir, 'api/v1/places.json'), 'utf8')).places;
  assert.strictEqual(list.find((p) => p.id === e.id).wikidata, e.wikidata);
  const none = seed.entries.find((x) => !x.wikidata);
  assert.strictEqual(list.find((p) => p.id === none.id).wikidata, null);
  const html = fs.readFileSync(path.join(dir, 'p', e.id, 'index.html'), 'utf8');
  assert.ok(html.includes('Wikidata: <a href="https://www.wikidata.org/wiki/' + e.wikidata + '"'), 'page link');
  assert.ok(html.includes('https://www.wikidata.org/entity/' + e.wikidata), 'JSON-LD sameAs');
  const rules = JSON.parse(fs.readFileSync(path.join(dir, 'p', e.id, 'rules.json'), 'utf8'));
  assert.strictEqual(rules.wikidata, e.wikidata);
  const plain = fs.readFileSync(path.join(dir, 'p', none.id, 'index.html'), 'utf8');
  assert.ok(!plain.includes('Wikidata: <a'), 'no link without an id');
});

test('wikidata: an owner place-rules.json may carry place.wikidata, and only a real Q id', () => {
  const doc = (q) => ({ spec: 'place-rules/0.1', updated: '2026-12-14T09:00:00+07:00', place: Object.assign({ name: 'Example Cafe' }, q === undefined ? {} : { wikidata: q }), rules: { recording: 'restricted' } });
  assert.strictEqual(validate.validate(doc('Q421084')).valid, true);
  assert.strictEqual(validate.validate(doc(undefined)).valid, true);
  for (const bad of ['421084', 'Q0', 'q12', 'Q12x', 12]) assert.strictEqual(validate.validate(doc(bad)).valid, false, String(bad));
});
