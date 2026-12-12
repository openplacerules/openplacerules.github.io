'use strict';
// The spec fixtures pack (examples/test/spec_fixtures): each case must give the one answer every reader should give.
const test = require('node:test'), assert = require('node:assert');
const fs = require('fs'), path = require('path');
const dir = path.join(__dirname, '..', 'examples', 'test', 'spec_fixtures');
const { readPlaceRules, readAtDeviceTime } = require(path.join(dir, 'reader.js'));
const expected = JSON.parse(fs.readFileSync(path.join(dir, 'expected.json'), 'utf8'));
const clock = JSON.parse(fs.readFileSync(path.join(dir, 'clock.json'), 'utf8'));

function same(r, want) {
  assert.strictEqual(r.answer, want.answer, JSON.stringify(r));
  if (want.reason) assert.strictEqual(r.reason, want.reason);
  if (want.decided_by) assert.strictEqual(r.decided_by, want.decided_by);
  if (want.validation_error) assert.ok(r.errors && r.errors.length, 'a validation error is reported');
  if (want.clock_fault_logged) assert.strictEqual(r.clock_fault_logged, true);
  if (want.answer === 'unknown') assert.notStrictEqual(r.answer, 'allowed', 'unknown is never allowed');
}

test('the pack covers the four edge cases of issue 22 and every case names its SPEC.md rule', () => {
  const names = expected.cases.map((c) => c.name).join(' | ');
  for (const w of ['overlap', 'unknown device class', 'expired', 'malformed']) assert.ok(names.includes(w), w);
  for (const c of expected.cases) { assert.ok(c.spec_rule && c.spec_rule.includes('SPEC.md'), c.name); assert.ok(fs.existsSync(path.join(dir, c.file)), c.file); }
});

for (const c of expected.cases) {
  test('spec fixture: ' + c.name, () => {
    const text = fs.readFileSync(path.join(dir, c.file), 'utf8');
    for (const q of c.queries) same(readPlaceRules(text, { lat: q.point.lat, lng: q.point.lng, activity: q.activity }, new Date(expected.now)), q.expect);
  });
}

for (const c of clock.cases) {
  test('clock fixture: ' + c.name, () => same(readAtDeviceTime(clock.rule_versions, clock.activity, c), c.expect));
}
