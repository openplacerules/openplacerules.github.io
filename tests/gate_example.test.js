'use strict';
// The gate example (examples/gate): the offline Python test runs here.
const test = require('node:test'), assert = require('node:assert');
const { spawnSync } = require('child_process'), path = require('path');
test('gate example: only an exact allowed proceeds; unknown, errors and odd values hold', () => {
  const r = spawnSync('python3', ['test_gate.py'], { cwd: path.join(__dirname, '..', 'examples', 'gate'), encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stderr + r.stdout, /OK/);
});
