'use strict';
// Unknown carries a reason: the offline fixture tests of the Python and TypeScript clients run here, and the docs and the
// OpenAPI file are checked. (Kotlin and Swift: examples/test/unknown_reason.sh needs their toolchains.)
const test = require('node:test'), assert = require('node:assert');
const { spawnSync, execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const fixtures = JSON.parse(fs.readFileSync(path.join(root, 'examples/test/unknown_reason_fixtures.json'), 'utf8'));

test('fixture: same point and same 404 tile, only the index differs, one case per reason', () => {
  assert.strictEqual(fixtures.tile_404.status, 404);
  const reasons = new Set(fixtures.cases.map((c) => c.expect.reason));
  assert.deepStrictEqual([...reasons].sort(), ['lookup_error', 'no_matching_rule', 'tile_not_listed']);
  const [listed, notListed] = fixtures.cases;
  assert.ok(listed.index.body.tiles.includes(fixtures.own_tile) && !notListed.index.body.tiles.includes(fixtures.own_tile));
  assert.ok(!listed.tile && !notListed.tile, 'the first two cases share the default 404 tile response');
  for (const c of fixtures.cases.filter((c) => c.expect.reason === 'tile_not_listed' || c.expect.index_version === null)) assert.deepStrictEqual(c.expect.tiles_requested, [], c.name);
});

test('Python client: offline fixture test (reason follows the index, no blind tile fetches)', () => {
  const r = spawnSync('python3', ['test_unknown_reason.py'], { cwd: path.join(root, 'examples/python'), encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stderr + r.stdout, /OK/);
});

test('TypeScript client: offline fixture test (node strips the types)', () => {
  const r = spawnSync(process.execPath, ['--experimental-strip-types', '--no-warnings', 'unknownReason.test.ts'], { cwd: path.join(root, 'examples/typescript'), encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /ALL CHECKS PASSED/);
});

test('MCP and the core lookup return reason fields; the clients return them additively (existing fields kept)', () => {
  const core = require('../lib/core');
  const r = core.check([], { lat: 1, lng: 1, activity: 'drones' });
  for (const k of ['query', 'answer', 'decided_by', 'explanation', 'confidence', 'matches', 'chains_and_operators', 'disclaimer', 'terms']) assert.ok(k in r, k);
  assert.deepStrictEqual([r.answer, r.reason, r.retryable], ['unknown', 'no_matching_rule', false]);
});

test('OpenAPI is 1.4.0 and documents UnknownReason; /developers/ explains the reasons and reads the index first', () => {
  const spec = JSON.parse(fs.readFileSync(path.join(root, 'web/api/v1/openapi.json'), 'utf8'));
  assert.strictEqual(spec.info.version, '1.4.0');
  assert.deepStrictEqual(spec.components.schemas.UnknownReason.enum, ['tile_not_listed', 'lookup_error', 'no_matching_rule']);
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-unknown-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test' });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const html = fs.readFileSync(path.join(out, 'developers/index.html'), 'utf8');
  for (const s of ['id="unknown"', 'tile_not_listed', 'lookup_error', 'no_matching_rule', 'retryable', 'near/index.json', 'unknown_reason_fixtures.json']) assert.ok(html.includes(s), s);
  // The copy-paste examples read the index first and never treat a 404 as "nothing here".
  assert.ok(/const listed = new Set\(/.test(html.replace(/&#39;/g, "'")) || html.includes('listed = new Set'), 'js example reads the index');
  assert.ok(html.includes('listed = set(get('), 'python example reads the index');
  assert.ok(!html.includes('if e.code == 404'), 'no example swallows a 404');
  const llms = fs.readFileSync(path.join(out, 'llms.txt'), 'utf8');
  assert.ok(llms.includes('near/index.json') && !llms.includes('if e.code == 404'));
});
