// Writes answers.json: for each test point and activity, what the registry's own lookup (lib/core.js) answers,
// from the built dataset in dist/. The TypeScript and Python lookups (examples/typescript, examples/python) are
// compared with it. Run from the repo root after `node scripts/build_static.js dist`:  node examples/test/answers.mjs
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire(import.meta.url);
const root = new URL('../../', import.meta.url).pathname;
const core = require(root + 'lib/core.js');
const dir = root + 'dist/api/v1/places/';
const entries = fs.readdirSync(dir).filter(f => f.endsWith('.json')).map(f => JSON.parse(fs.readFileSync(dir + f)).place);
const points = JSON.parse(fs.readFileSync(new URL('./points.json', import.meta.url)));
points.push(['Culver City (proposed robots entry)', 34.02112, -118.39647], ['Yarra pools (proposed camera-glasses entry)', -37.80745, 144.99072]);
const out = {};
for (const [name, lat, lng] of points) {
  out[name] = core.ACTIVITIES.map(activity => {
    const r = core.check(entries, { lat, lng, activity });
    const top = r.matches.find(m => m.state === 'in_force' || m.state === 'temporary');
    return { lat, lng, activity, answer: r.answer, id: r.answer === 'unknown' ? null : (r.matches.filter(m => m.state === 'in_force' || m.state === 'temporary')[0] || {}).id ?? null,
      source: r.answer === 'unknown' ? null : (r.matches.filter(m => m.state === 'in_force' || m.state === 'temporary')[0] || {}).source ?? null };
  });
}
fs.writeFileSync(new URL('./answers.json', import.meta.url), JSON.stringify(out, null, 1) + '\n');
console.log('wrote answers.json for', Object.keys(out).length, 'points');
