// Reference answers from the registry's own lookup (lib/core.js, the code behind the MCP tool check_place_rules),
// for every entry in the dataset, to compare with the Swift / Kotlin helpers.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire(import.meta.url);
const root = new URL('../../', import.meta.url).pathname;
const core = require(root + 'lib/core.js');
const dir = root + 'dist/api/v1/places/';
const entries = fs.readdirSync(dir).filter(f => f.endsWith('.json')).map(f => JSON.parse(fs.readFileSync(dir + f)).place);
const points = JSON.parse(fs.readFileSync(new URL('./points.json', import.meta.url)));
const radii = [150, 300];
const out = {};
for (const [name, lat, lng] of points) {
  out[name] = {};
  for (const r of radii) {
    // Union over activities of the entries that decide ("applies here"), keeping only in-force ones.
    const applies = new Map();
    for (const a of core.ACTIVITIES) {
      const res = core.check(entries, { lat, lng, activity: a });
      for (const m of res.matches) if (m.state === 'in_force' || m.state === 'temporary') applies.set(m.id, m.match);
    }
    out[name][r] = { applies: [...applies.entries()].map(([id, match]) => ({ id, match })).sort((x, y) => x.id.localeCompare(y.id)) };
  }
}
console.log(JSON.stringify(out, null, 1));
