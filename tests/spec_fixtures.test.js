'use strict';
const test = require('node:test'), assert = require('node:assert');
const fs = require('fs'), path = require('path');
const { validate } = require('../lib/validate.js');
const dir = path.join(__dirname, '..', 'examples/test/spec_fixtures');
const expected = JSON.parse(fs.readFileSync(path.join(dir, 'expected.json'), 'utf8'));
const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones'];
const ANS = ['allowed', 'restricted', 'prohibited', 'unknown'];

test('spec fixtures: every case has an input, a fixed point, an activity and an expected answer', () => {
  assert.deepStrictEqual(expected.cases.map((c) => c.file).sort(), ['expired.json', 'malformed.json', 'overlap.json', 'unknown_activity.json']);
  for (const c of expected.cases) {
    assert.match(c.spec_rule, /^SPEC\.md/, c.name);
    assert.ok(fs.existsSync(path.join(dir, c.file)), c.file);
    assert.ok(c.checks.length > 0, c.name);
    for (const chk of c.checks) {
      assert.equal(typeof chk.point.lat, 'number', c.name);
      assert.equal(typeof chk.point.lng, 'number', c.name);
      assert.ok(ACTS.includes(chk.activity), c.name + ': ' + chk.activity);
      assert.ok(ANS.includes(chk.expect.answer), c.name + ': ' + chk.expect.answer);
    }
  }
});

test('spec fixtures: shape validation agrees with the malformed case', () => {
  for (const c of expected.cases) {
    const doc = JSON.parse(fs.readFileSync(path.join(dir, c.file), 'utf8'));
    const v = validate(doc);
    if (c.name === 'malformed file') {
      assert.equal(v.valid, false, c.file);
      assert.ok(v.errors.includes(c.checks[0].expect.validation_error), c.file + ': ' + JSON.stringify(v.errors));
    } else assert.deepStrictEqual(v.errors, [], c.file);
  }
});
