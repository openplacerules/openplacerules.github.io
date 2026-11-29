'use strict';
// The /validate/ page (lib/schema_check.js + lib/validate.js in the browser) must agree with the repo's validators.
const test = require('node:test'), assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs')), path = require('path'), vm = require('vm'), os = require('os');
const { execFileSync } = require('child_process');
const root = path.join(__dirname, '..');
const schema = require('../spec/place-rules.schema.json');
const sc = require('../lib/schema_check.js');
const { validate } = require('../lib/validate.js');
const { corpus } = require('./fixtures/validator_corpus.js');

test('schema checker supports every keyword the schema uses', () => {
  const known = new Set(['$schema', '$id', '$defs', '$ref', 'title', 'description', 'type', 'const', 'enum', 'properties', 'required', 'additionalProperties', 'patternProperties', 'items', 'prefixItems',
    'minItems', 'maxItems', 'minLength', 'maxLength', 'pattern', 'minimum', 'maximum', 'exclusiveMinimum', 'exclusiveMaximum', 'allOf', 'anyOf', 'oneOf', 'not', 'if', 'then', 'else', 'format']);
  const used = new Set();
  (function walk(s) {
    if (Array.isArray(s)) return s.forEach(walk);
    if (!s || typeof s !== 'object') return;
    for (const [k, v] of Object.entries(s)) {
      used.add(k);
      if (k === 'properties' || k === '$defs' || k === 'patternProperties') Object.values(v).forEach(walk);
      else if (k !== 'enum' && k !== 'const' && k !== 'required') walk(v);
    }
  })(schema);
  assert.deepStrictEqual([...used].filter((k) => !known.has(k)), []);
});

test('the page verdict agrees with lib/validate.js on every corpus document', () => {
  const items = corpus();
  assert.ok(items.length > 200, 'corpus size ' + items.length);
  let valid = 0, invalid = 0;
  for (const it of items) {
    const lib = validate(it.doc).valid, page = sc.full(schema, it.doc, validate);
    assert.strictEqual(page.valid, lib, it.name + ': ' + JSON.stringify(page.errors));
    if (lib) valid++; else { invalid++; assert.ok(page.errors.length > 0 && page.errors.every((e) => /^\$/.test(e.path) && e.message), it.name); }
    // where only format/ring rules differ, the schema half must still pass
    if (!it.formatSafe) assert.strictEqual(page.schema_valid, true, it.name);
  }
  assert.ok(valid > 30 && invalid > 150, `valid ${valid}, invalid ${invalid}`);
});

test('errors carry precise paths and plain messages', () => {
  const base = { spec: 'place-rules/0.1', updated: '2026-11-21T00:00:00Z', place: { name: 'x' }, rules: { drones: 'prohibited' } };
  const errs = (d) => sc.full(schema, d, validate).errors.map((e) => `${e.path}: ${e.message}`);
  assert.deepStrictEqual(errs(Object.assign({}, base, { rules: { drones: 'maybe' } })), ['$.rules.drones: must be one of "allowed", "restricted", "prohibited" (got "maybe")']);
  assert.deepStrictEqual(errs(Object.assign({}, base, { foo: 1 })), ['$.foo: unknown property "foo" (not in the place-rules/0.1 spec)']);
  assert.deepStrictEqual(errs(Object.assign({}, base, { zones: [{ name: 'z', rules: {}, hours: [{ days: ['mon'], from: '25:00', to: '10:00' }] }] })),
    ['$.zones[0].hours[0].from: must be a 24-hour time HH:MM from 00:00 to 23:59 (got "25:00")']);
  assert.deepStrictEqual(errs(Object.assign({}, base, { place: { name: 'x', geometry: { type: 'circle', center: [95, 0], radius_m: 5 } } })), ['$.place.geometry.center[0]: must be at most 90 (got 95)']);
  assert.deepStrictEqual(errs({ spec: 'place-rules/0.1', updated: '2026-11-21T00:00:00Z', rules: {} }), ['$: missing required property "place"']);
  assert.deepStrictEqual(errs(Object.assign({}, base, { updated: 'soon' })), ['$.updated: must be an ISO date-time']);
});

test('the built /validate/ page embeds the real schema and runs in a browser-like sandbox', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-validate-'));
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out]);
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out]);
  const html = fs.readFileSync(path.join(out, 'validate/index.html'), 'utf8');
  const tag = (id) => JSON.parse(html.match(new RegExp(`<script type="application/json" id="${id}">([\\s\\S]*?)</script>`))[1]);
  assert.deepStrictEqual(tag('opr-schema'), schema, 'schema is the repo schema');
  const samples = tag('opr-samples');
  assert.ok(validate(samples.valid).valid && !validate(samples.invalid).valid);
  assert.ok(html.includes('Nothing is uploaded') && html.includes('/.well-known/place-rules.json') && html.includes('Content-Type: application/json') && html.includes('Access-Control-Allow-Origin') && html.includes('href="../claim.html"') && html.includes('href="../badges/"'));
  assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon/.test(fs.readFileSync(path.join(root, 'web/growth/validate.js'), 'utf8')), 'the page script makes no network calls');
  // load the two browser bundles the page uses and compare with Node
  const ctx = { URL }; ctx.self = ctx; vm.createContext(ctx); // browsers provide URL
  for (const f of ['lib/schema_check.js', 'lib/place_rules_validate.js']) vm.runInContext(fs.readFileSync(path.join(out, f), 'utf8'), ctx, { filename: f });
  for (const it of corpus()) assert.strictEqual(ctx.PlaceRulesSchema.full(schema, it.doc, ctx.PlaceRulesValidate.validate).valid, validate(it.doc).valid, it.name);
});
