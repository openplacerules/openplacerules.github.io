'use strict';
// Synthetic verification value used by the validator fixtures below (not a credential).
const FIXTURE_PROOF = 'pr-abcdefghijklmnop';
// Shared corpus for the validator parity checks (tests/validator.test.js and tests/test_schema.py):
// every spec example and fixture, plus mutations of them that are valid or invalid in known ways.
// Each item: { name, doc, formatSafe } where formatSafe means no date-time/uri/email/closed-ring
// problem was introduced (those are checked by lib/validate.js but not by the JSON Schema).
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..');
const clone = (x) => JSON.parse(JSON.stringify(x));
const sq = [[100.49, 13.75], [100.5, 13.75], [100.5, 13.76], [100.49, 13.76], [100.49, 13.75]];

const MUTATIONS = {
  'unknown value': (d) => { d.rules.drones = 'maybe'; },
  'unknown activity': (d) => { d.rules.teleport = 'allowed'; },
  'rules not an object': (d) => { d.rules = ['drones']; },
  'missing place': (d) => { delete d.place; },
  'missing place name': (d) => { delete d.place.name; },
  'place name number': (d) => { d.place.name = 42; },
  'missing updated': (d) => { delete d.updated; },
  'wrong spec': (d) => { d.spec = 'place-rules/0.2'; },
  'extra top-level': (d) => { d.opening_hours = '9-5'; },
  'extra place field': (d) => { d.place.phone = '123'; },
  'circle ok': (d) => { d.place.geometry = { type: 'circle', center: [13.75, 100.49], radius_m: 150 }; },
  'circle lat out of range': (d) => { d.place.geometry = { type: 'circle', center: [95, 0], radius_m: 10 }; },
  'circle lng out of range': (d) => { d.place.geometry = { type: 'circle', center: [0, 190], radius_m: 10 }; },
  'circle zero radius': (d) => { d.place.geometry = { type: 'circle', center: [0, 0], radius_m: 0 }; },
  'circle three numbers': (d) => { d.place.geometry = { type: 'circle', center: [0, 0, 0], radius_m: 5 }; },
  'circle extra field': (d) => { d.place.geometry = { type: 'circle', center: [0, 0], radius_m: 5, colour: 'red' }; },
  'circle missing radius': (d) => { d.place.geometry = { type: 'circle', center: [0, 0] }; },
  'polygon ok': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [sq] }; },
  'polygon with hole ok': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [sq, [[100.492, 13.752], [100.494, 13.752], [100.494, 13.754], [100.492, 13.752]]] }; },
  'multipolygon ok': (d) => { d.place.geometry = { type: 'MultiPolygon', coordinates: [[sq]] }; },
  'polygon short ring': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [[[0, 0], [1, 0], [0, 0]]] }; },
  'polygon lat out of range': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [[[0, 0], [1, 95], [1, 1], [0, 0]]] }; },
  'polygon empty': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [] }; },
  'unknown geometry type': (d) => { d.place.geometry = { type: 'Point', coordinates: [0, 0] }; },
  'zone ok with hours': (d) => { d.zones = [{ name: 'Night', hours: [{ days: ['fri', 'sat'], from: '20:00', to: '24:00' }], rules: { recording: 'prohibited' }, note: 'concerts' }]; },
  'zone missing rules': (d) => { d.zones = [{ name: 'z' }]; },
  'zone missing name': (d) => { d.zones = [{ rules: {} }]; },
  'zone extra field': (d) => { d.zones = [{ name: 'z', rules: {}, colour: 'red' }]; },
  'zone bad value': (d) => { d.zones = [{ name: 'z', rules: { robots: 'sometimes' } }]; },
  'zones not array': (d) => { d.zones = { name: 'z' }; },
  'hours bad day': (d) => { d.zones = [{ name: 'z', rules: {}, hours: [{ days: ['someday'], from: '10:00', to: '11:00' }] }]; },
  'hours empty days': (d) => { d.zones = [{ name: 'z', rules: {}, hours: [{ days: [], from: '10:00', to: '11:00' }] }]; },
  'hours 24:00 from': (d) => { d.zones = [{ name: 'z', rules: {}, hours: [{ days: ['mon'], from: '24:00', to: '24:00' }] }]; },
  'hours missing to': (d) => { d.zones = [{ name: 'z', rules: {}, hours: [{ days: ['mon'], from: '10:00' }] }]; },
  'conditions too long': (d) => { d.conditions = 'x'.repeat(2001); },
  'conditions at limit': (d) => { d.conditions = 'x'.repeat(2000); },
  'exceptions number': (d) => { d.exceptions = 5; },
  'contact extra': (d) => { d.contact = { phone: '1' }; },
  'contact ok': (d) => { d.contact = { email: 'rules@museum.example', url: 'https://museum.example/rules' }; },
  'verification ok': (d) => { d.verification = { method: 'well-known', token: FIXTURE_PROOF }; },
  'verification short token': (d) => { d.verification = { method: 'dns', token: 'abc' }; },
  'verification bad method': (d) => { d.verification = { method: 'email', token: FIXTURE_PROOF }; },
  'verification extra': (d) => { d.verification = { method: 'dns', token: FIXTURE_PROOF, when: 'now' }; },
  'empty rules ok': (d) => { d.rules = {}; },
  'expires ok': (d) => { d.expires = '2027-01-01T00:00:00Z'; },
  'updated number': (d) => { d.updated = 20261121; },
};
// Problems only lib/validate.js reports (the JSON Schema treats "format" as an annotation and has no ring-closure rule).
const SPEC_ONLY = {
  'open ring': (d) => { d.place.geometry = { type: 'Polygon', coordinates: [[[0, 0], [1, 0], [1, 1], [0, 1]]] }; },
  'updated not a date': (d) => { d.updated = 'yesterday'; },
  'place url not a uri': (d) => { d.place.url = 'museum dot example'; },
  'contact email bad': (d) => { d.contact = { email: 'not-an-email' }; },
  'source not a uri': (d) => { d.source = 'see our website'; },
};

function corpus() {
  const bases = [];
  for (const f of fs.readdirSync(path.join(root, 'spec/examples')).sort()) bases.push({ name: 'example ' + f, doc: JSON.parse(fs.readFileSync(path.join(root, 'spec/examples', f), 'utf8')) });
  for (const f of ['cafe.test.json', 'museum.test.json']) bases.push({ name: 'fixture ' + f, doc: JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures', f), 'utf8')) });
  const items = bases.map((b) => ({ ...b, formatSafe: true }));
  for (const b of bases.slice(0, 4)) {
    for (const [n, m] of Object.entries(MUTATIONS)) { const d = clone(b.doc); m(d); items.push({ name: `${b.name} / ${n}`, doc: d, formatSafe: true }); }
    for (const [n, m] of Object.entries(SPEC_ONLY)) { const d = clone(b.doc); m(d); items.push({ name: `${b.name} / ${n}`, doc: d, formatSafe: false }); }
  }
  items.push({ name: 'array', doc: [], formatSafe: true }, { name: 'string', doc: 'hello', formatSafe: true }, { name: 'null', doc: null, formatSafe: true });
  return items;
}
module.exports = { corpus };
if (require.main === module) process.stdout.write(JSON.stringify(corpus()));
