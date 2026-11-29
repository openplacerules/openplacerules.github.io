const test = require('node:test');
const assert = require('node:assert');
const fs = (require('./tmp_cleanup'), require('fs'));
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');

// Real Discussions categories of openplacerules/openplacerules.github.io (checked 2026-11-29).
const CATEGORIES = ['add-a-place', 'announcements', 'integrations', 'polls', 'spec-ideas', 'venues-owners'];

test('/contribute/ links only to Discussions categories that exist, including add-a-place', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'opr-contrib-'));
  execFileSync('node', [path.join(__dirname, '..', 'scripts', 'build_growth.js'), out], { stdio: 'ignore', env: { ...process.env, WANTED_JSON: path.join(out, 'none.json') } });
  const h = fs.readFileSync(path.join(out, 'contribute', 'index.html'), 'utf8');
  const used = [...h.matchAll(/discussions\/categories\/([a-z0-9-]+)/g)].map((m) => m[1]);
  assert.ok(used.includes('add-a-place'));
  for (const c of used) assert.ok(CATEGORIES.includes(c), `unknown category ${c}`);
});
