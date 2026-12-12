'use strict';
// A small reference reader for the fixtures in this folder. It follows SPEC.md sections 5 and 9 and is here so the
// fixtures can be run, not as the one right way to read a file. Informational, not legal advice.
// Where SPEC.md leaves a gap this reader says what it chose:
//   - "most specific" zone is not defined for overlapping shapes; this reader takes the zone with the smaller area.
//   - "hours" and zones without a geometry are not evaluated here (no fixture needs them).
const core = require('../../../lib/core');
const { validate } = require('../../../lib/validate');

const RANK = core.RANK;
const unknown = (reason, extra) => Object.assign({ answer: 'unknown', reason }, extra || {});

function area(g) {
  if (g.type === 'circle') return Math.PI * g.radius_m * g.radius_m / 1e10; // rough, only used to order shapes
  const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
  let a = 0;
  for (const poly of polys) poly.forEach((ring, i) => {
    let s = 0;
    for (let k = 0; k < ring.length - 1; k++) s += ring[k][0] * ring[k + 1][1] - ring[k + 1][0] * ring[k][1];
    a += (i === 0 ? 1 : -1) * Math.abs(s) / 2;
  });
  return a;
}

// text: the file as fetched. query: { lat, lng, activity }. now: a Date.
function readPlaceRules(text, query, now) {
  let doc;
  try { doc = JSON.parse(text); } catch (e) { return unknown('malformed', { errors: ['not JSON: ' + e.message] }); }
  const v = validate(doc);
  if (!v.valid) return unknown('malformed', { errors: v.errors });
  if (doc.expires && Date.parse(doc.expires) <= now.getTime()) return unknown('expired');
  const { lat, lng, activity } = query;
  if (doc.place.geometry && !core.geometryHit(doc.place.geometry, lat, lng).hit) return unknown('outside_place');
  const hits = (doc.zones || []).filter((z) => z.geometry && z.rules && z.rules[activity] && core.geometryHit(z.geometry, lat, lng).hit);
  if (hits.length) {
    const smallest = Math.min(...hits.map((z) => area(z.geometry)));
    const tied = hits.filter((z) => area(z.geometry) === smallest);
    tied.sort((a, b) => RANK[b.rules[activity]] - RANK[a.rules[activity]]);
    return { answer: tied[0].rules[activity], decided_by: tied[0].name };
  }
  if (doc.rules[activity]) return { answer: doc.rules[activity], decided_by: 'place defaults' };
  return unknown('activity_not_covered');
}

// Clock as an interval (reader guidance, not a SPEC.md field). versions: [{ effective_from, <activity>: value }].
function readAtDeviceTime(versions, activity, c) {
  if (typeof c.declared_drift_bound_s !== 'number') return unknown('no_drift_bound');
  if (c.observed_drift_s > c.declared_drift_bound_s) return unknown('clock_fault', { clock_fault_logged: true });
  const at = (ms) => {
    let cur = null;
    for (const r of versions) if (Date.parse(r.effective_from) <= ms) cur = r;
    return cur && cur[activity] ? cur[activity] : null;
  };
  const t = Date.parse(c.device_time), b = c.declared_drift_bound_s * 1000;
  const lo = at(t - b), hi = at(t + b);
  if (!lo || !hi) return unknown('no_rule_version');
  return lo === hi ? { answer: lo } : unknown('clock_straddles_rule_change');
}

module.exports = { readPlaceRules, readAtDeviceTime };
