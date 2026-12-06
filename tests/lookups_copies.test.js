'use strict';
const test = require('node:test'), assert = require('node:assert');
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const same = (src, copy) => {
  const a = fs.readFileSync(path.join(root, src));
  const b = fs.readFileSync(path.join(root, copy));
  assert.ok(Buffer.compare(a, b) === 0, `${copy} must be identical to ${src} (edit the source, then copy it)`);
};

test('Python lookup copies match examples/python/place_rules.py', () => {
  same('examples/python/place_rules.py', 'examples/omi/place-rules-check/place_rules.py');
  same('examples/python/place_rules.py', 'examples/brilliant-labs/place_rules.py');
});

test('TypeScript lookup copy matches examples/typescript/placeRules.ts', () => {
  same('examples/typescript/placeRules.ts', 'examples/mentra/src/background/placeRules.ts');
});
