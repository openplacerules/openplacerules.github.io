'use strict';
// Tile border fixture (examples/test/spec_fixtures/tile-border.json): either side of a 1-degree border, never allowed.
const test = require('node:test'), assert = require('node:assert');
const { spawnSync } = require('child_process'), path = require('path');
test('tile border: listed tile gives no_matching_rule, unlisted neighbour gives tile_not_listed, neither is allowed', () => {
  const r = spawnSync('python3', ['test_tile_border.py'], { cwd: path.join(__dirname, '..', 'examples', 'python'), encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stderr + r.stdout, /OK/);
});
