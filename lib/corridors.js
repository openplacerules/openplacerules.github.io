'use strict';
// City corridor coverage: which registry entries sit in the three priority hardware corridors
// (San Francisco Bay Area, London, New York City), broken down by venue category, with the
// categories that are still thin or empty. Also builds the ready-to-use city packs (/api/packs/).
//
// Membership, in order:
//   1. a listed site of a chain or operator is inside the corridor -> in the corridor (only at those sites)
//   2. the entry's map point is inside the corridor, unless it is a country- or state-wide rule
//   3. the entry has no map point but its name/region names the corridor (e.g. "New York City parks")
//   4. the entry's area (polygon or circle) touches the corridor and is city-sized, not state-sized
// Country- and state-wide rules that apply inside a corridor (national drone rules, exam rules,
// national park defaults) are listed separately as "wider_rules": useful context, not counted as
// corridor coverage.
const fs = require('fs');
const path = require('path');
const core = require('./core');
const apiV1 = require('./api_v1');

const CATEGORIES = [
  ['airports', 'Airports'],
  ['transit', 'Transit (rail, subway, buses, stations)'],
  ['stadiums_arenas', 'Stadiums and arenas'],
  ['hospitals', 'Hospitals and healthcare'],
  ['museums_cultural', 'Museums and cultural venues'],
  ['universities_schools', 'Universities and schools'],
  ['courts_government', 'Courthouses and government buildings'],
  ['parks_drones', 'Parks and drone zones'],
  ['delivery_robots_sidewalks', 'Delivery robots'],
  ['sidewalks_micromobility', 'Other sidewalk, micromobility and autonomous vehicle rules'],
  ['other', 'Other venues and events'],
];
const CATEGORY_KEYS = CATEGORIES.map((c) => c[0]);
// A category with fewer than this many entries is listed as a gap.
const GAP_MIN = 3;

const CORRIDORS = [
  {
    id: 'sf-bay-area', name: 'San Francisco Bay Area', country: 'US',
    covers: 'San Francisco, Oakland, San Jose, Palo Alto, Mountain View, Berkeley, SFO/OAK/SJC, BART, Caltrain and Muni, and the Bay Area counties',
    bbox: { minLat: 36.89, maxLat: 38.87, minLng: -123.15, maxLng: -121.20 },
    names: /\b(san francisco|bay area|oakland|san jos[eé]|palo alto|mountain view|berkeley|silicon valley|sfo|bart|caltrain|santa clara|san mateo|fremont|hayward|sunnyvale|cupertino|redwood city|stanford)\b/i,
    wide_regions: /^(california)$/i,
  },
  {
    id: 'london', name: 'London', country: 'GB',
    covers: 'Greater London, TfL, Heathrow, London City, Gatwick, Stansted and Luton airports, and London boroughs, venues, stadiums, museums, hospitals and universities',
    bbox: { minLat: 51.28, maxLat: 51.70, minLng: -0.52, maxLng: 0.34 },
    extra_points: [],
    names: /\b(london|heathrow|gatwick|stansted|luton|tfl|transport for london)\b/i,
    airport_names: /\b(heathrow|gatwick|stansted|luton|london city airport)\b/i,
    wide_regions: /^(england|england and wales|great britain|united kingdom)$/i,
  },
  {
    id: 'nyc', name: 'New York City', country: 'US',
    covers: 'Manhattan, Brooklyn, Queens, the Bronx and Staten Island, the MTA, JFK, LaGuardia and Newark airports, and NYC venues, stadiums, museums, hospitals and universities',
    bbox: { minLat: 40.49, maxLat: 40.92, minLng: -74.26, maxLng: -73.68 },
    exclude_regions: /^new jersey$/i,
    names: /\b(new york city|nyc|manhattan|brooklyn|queens|bronx|staten island|mta|jfk|laguardia|newark liberty)\b/i,
    airport_names: /\b(newark liberty|john f\.? kennedy international|laguardia)\b/i,
    wide_regions: /^(new york)$/i,
  },
];
const corridorById = (id) => CORRIDORS.find((c) => c.id === id) || null;

const inBox = (b, lat, lng) => lat != null && lng != null && lat >= b.minLat && lat <= b.maxLat && lng >= b.minLng && lng <= b.maxLng;

function geometryPoints(g) {
  if (!g) return [];
  if (g.type === 'circle' && Array.isArray(g.center)) return [[g.center[1], g.center[0]]];
  const out = [];
  const walk = (a) => { if (Array.isArray(a) && typeof a[0] === 'number') out.push([a[1], a[0]]); else if (Array.isArray(a)) a.forEach(walk); };
  walk(g.coordinates);
  return out;
}
function spanDeg(pts) {
  if (!pts.length) return 0;
  const la = pts.map((p) => p[0]), ln = pts.map((p) => p[1]);
  return Math.max(Math.max(...la) - Math.min(...la), Math.max(...ln) - Math.min(...ln));
}

const textOf = (e) => [e.name, e.region, e.location && e.location.geocode_query].filter(Boolean).join(' | ');

// Airports named in the corridor brief that lie outside its bounding box (Gatwick, Stansted, Luton).
function namedAirport(c, e) {
  return !!(c.airport_names && (e.kind === 'airport' || /airport/i.test(e.name)) && c.airport_names.test(e.name));
}

// -> { member: bool, how: string, sites: [...] } for corridor membership.
function membership(c, e) {
  if (c.exclude_regions && c.exclude_regions.test(String(e.region || '')) && !namedAirport(c, e)) return { member: false };
  const sites = core.sitesOf(e);
  const ownSites = core.appliesAt(e) === 'own_sites';
  if (sites.length) {
    const hit = sites.filter((s) => inBox(c.bbox, s.lat, s.lng));
    if (hit.length) return { member: true, how: 'listed_site', sites: hit };
    if (ownSites) return { member: false };
  }
  const loc = e.location || {};
  const text = textOf(e);
  if (namedAirport(c, e)) return { member: true, how: 'named_airport' };
  if (loc.lat != null && loc.lng != null) {
    if (inBox(c.bbox, loc.lat, loc.lng)) {
      // Country-wide rules drawn at a representative point are not corridor places.
      if (e.scope === 'organization' && !sites.length && loc.precision === 'representative_point' && !c.names.test(e.name)) return { member: false, wide: true };
      return { member: true, how: 'map_point' };
    }
  } else if (c.names.test(text) || c.names.test(e.name)) {
    return { member: true, how: 'named' };
  }
  const gp = geometryPoints(e.geometry);
  if (gp.length && spanDeg(gp) <= 1.5 && (loc.lat == null || inBox(c.bbox, loc.lat, loc.lng)) && gp.some((p) => inBox(c.bbox, p[0], p[1]))) return { member: true, how: 'area' };
  return { member: false };
}

// A wider (country- or state-level) rule that applies across the corridor.
function bboxOf(pts) {
  const la = pts.map((p) => p[0]), ln = pts.map((p) => p[1]);
  return { minLat: Math.min(...la), maxLat: Math.max(...la), minLng: Math.min(...ln), maxLng: Math.max(...ln) };
}
const boxesOverlap = (a, b) => a.minLat <= b.maxLat && b.minLat <= a.maxLat && a.minLng <= b.maxLng && b.minLng <= a.maxLng;

function widerRule(c, e) {
  if (e.country !== c.country) return false;
  if (CORRIDORS.some((o) => o !== c && o.names.test(e.name))) return false; // belongs to another corridor by name
  const gp = geometryPoints(e.geometry);
  const loc = e.location || {};
  if (gp.length) {
    if (spanDeg(gp) <= 1.5) return false; // a city or county area: handled by membership
    return boxesOverlap(bboxOf(gp), c.bbox);
  }
  if (!(e.scope === 'organization' || e.scope === 'jurisdiction' || e.kind === 'jurisdiction')) return false;
  if (loc.lat != null) return false;
  if (!e.region) return true; // nationwide default with no point (exam rules, national park defaults)
  return c.wide_regions.test(String(e.region));
}

const STADIUM = /\b(stadium|arena|ballpark|field|cricket ground|grounds?|coliseum|the o2|chase center|wembley|twickenham|wimbledon|oracle park|madison square garden|yankee|citi field)\b/i;
const TRANSIT = /\b(mta|bart|caltrain|muni|tfl|transport for london|underground|subway|metro|railway|rail|train station|station|transit|amtrak|elizabeth line|overground|path train|port authority bus)\b/i;
const ROBOT = /\b(delivery robots?|personal delivery devices?|sidewalks?|delivery device|robot)\b/i;

const DELIVERY_ROBOT = /\b(robots?|robotic|personal delivery devices?|delivery devices?|PDDs?|micro-utility devices?)\b/i;
const OTHER_MOBILITY = /\b(e-scooters?|electric scooters?|bicycles?|e-bikes?|micromobility|autonomous vehicles?|powered transporters?)\b/i;
const NOT_DELIVERY_ROBOT = /\b(?:does not|do not|did not) (?:set|address|mention|include)\b[^.]*\b(?:delivery[- ]robots?|personal delivery devices?)\b|\bnot (?:about )?sidewalk delivery robots\b|\bnot about (?:delivery robots?|personal delivery devices?)\b/i;

function isOtherMobilityRule(e) {
  const full = (e.name || '') + '. ' + String(e.summary || '');
  const parts = full.split(/(?<=[.!?])\s+|;\s*/);
  const positive = parts.filter((part) => !NOT_DELIVERY_ROBOT.test(part)).join(' ');
  if (DELIVERY_ROBOT.test(positive)) return false;
  return parts.some((part) => NOT_DELIVERY_ROBOT.test(part)) || OTHER_MOBILITY.test(full);
}

function categoryOf(e) {
  const k = e.kind, n = e.name || '';
  if (ROBOT.test(n) || (e.rules && e.rules.robots && (k === 'jurisdiction' || k === 'street'))) {
    // Only rules about delivery robots count toward that category. E-scooter, bicycle and
    // on-street autonomous vehicle rules stay in the pack under their own category.
    return isOtherMobilityRule(e) ? 'sidewalks_micromobility' : 'delivery_robots_sidewalks';
  }
  if (k === 'airport') return 'airports';
  if (TRANSIT.test(n)) return 'transit';
  if (k === 'hospital') return 'hospitals';
  if (/\b(university|college|school|campus)\b/i.test(n)) return 'universities_schools';
  if (k === 'university' || k === 'school' || k === 'exam' || k === 'childcare') return 'universities_schools';
  if (['court', 'legislature', 'government', 'local_government', 'military'].includes(k)) return 'courts_government';
  if (['museum', 'monument', 'heritage', 'place_of_worship'].includes(k)) return 'museums_cultural';
  if (k === 'park' || k === 'airspace') return 'parks_drones';
  if (STADIUM.test(n)) return 'stadiums_arenas';
  if (/\b(theatre|theater|opera|hall|gallery|globe|tussauds?|studio tour|palace|abbey|cathedral|centre|center)\b/i.test(n) && !/convention|javits|shopping/i.test(n)) return 'museums_cultural';
  return 'other';
}

function coverage(entries) {
  return CORRIDORS.map((c) => {
    const members = [], wider = [];
    for (const e of entries) {
      const m = membership(c, e);
      if (m.member) members.push({ e, how: m.how, sites: m.sites || null });
      else if (widerRule(c, e)) wider.push(e);
    }
    const byCat = Object.fromEntries(CATEGORY_KEYS.map((k) => [k, []]));
    for (const m of members) byCat[categoryOf(m.e)].push(m);
    const categories = {};
    for (const [k, label] of CATEGORIES) categories[k] = { label, count: byCat[k].length, entries: byCat[k].map((m) => m.e.id).sort() };
    const gaps = CATEGORIES.filter(([k]) => k !== 'other' && k !== 'sidewalks_micromobility' && byCat[k].length < GAP_MIN).map(([k, label]) => ({ category: k, label, count: byCat[k].length, status: byCat[k].length ? 'thin' : 'missing' }));
    return { corridor: c, members, wider, categories, gaps };
  });
}

function summaryText(cov) {
  const L = [];
  for (const r of cov) {
    L.push(`${r.corridor.name} (${r.corridor.id}): ${r.members.length} entries, ${r.wider.length} wider country/state rules`);
    for (const [k] of CATEGORIES) L.push(`  ${k}: ${r.categories[k].count}`);
    L.push(`  gaps (<${GAP_MIN}): ${r.gaps.map((g) => `${g.category} ${g.count}`).join(', ') || 'none'}`);
  }
  return L.join('\n');
}

// ---- packs -------------------------------------------------------------------------------------
function packRecord(m, site) {
  const rec = apiV1.summary(m.e, site);
  rec.category = categoryOf(m.e);
  rec.corridor_match = m.how;
  if (m.sites) rec.corridor_sites = m.sites.map((s) => ({ name: s.name, lat: s.lat, lng: s.lng }));
  return rec;
}

function buildPacks(out, published, opts = {}) {
  const site = (opts.site || 'https://openplacerules.org').replace(/\/$/, '');
  const generatedAt = opts.generatedAt || new Date().toISOString();
  const dir = path.join(out, 'api', 'packs');
  fs.mkdirSync(dir, { recursive: true });
  const cov = coverage(published.entries);
  const meta = {
    api: 'OpenPlaceRules city packs', generated_at: generatedAt, data_generated: published.generated || null,
    licence: 'ODbL-1.0', licence_url: 'https://opendatacommons.org/licenses/odbl/1-0/',
    attribution: 'OpenPlaceRules contributors (openplacerules.org); each entry links its own source.',
    disclaimer: core.DISCLAIMER, terms: core.TERMS_URL,
  };
  const index = [];
  for (const r of cov) {
    const c = r.corridor;
    const places = r.members.map((m) => packRecord(m, site)).sort((a, b) => a.category.localeCompare(b.category) || a.name.localeCompare(b.name));
    const pack = Object.assign({}, meta, {
      corridor: c.id, name: c.name, covers: c.covers, bbox: [c.bbox.minLng, c.bbox.minLat, c.bbox.maxLng, c.bbox.maxLat],
      count: places.length,
      categories: Object.fromEntries(CATEGORY_KEYS.map((k) => [k, r.categories[k].count])),
      category_labels: Object.fromEntries(CATEGORIES),
      category_notes: {
        delivery_robots_sidewalks: 'Counts only entries about delivery robots or personal delivery devices. E-scooter, bicycle and other autonomous vehicle rules are listed separately and do not count toward this category.',
      },
      gaps: r.gaps,
      places,
      wider_rules_note: 'Country- or state-wide rules that also apply inside this corridor (for example national drone rules or exam rules). Not counted in "count".',
      wider_rules: r.wider.map((e) => apiV1.summary(e, site)).sort((a, b) => a.name.localeCompare(b.name)),
      usage: `const pack = await (await fetch('${site}/api/packs/${c.id}.json')).json(); pack.places.forEach(...)`,
    });
    fs.writeFileSync(path.join(dir, `${c.id}.json`), JSON.stringify(pack, null, 1) + '\n');
    index.push({ corridor: c.id, name: c.name, covers: c.covers, count: places.length, wider_rules: r.wider.length, categories: pack.categories, gaps: r.gaps.map((g) => g.category), url: `${site}/api/packs/${c.id}.json` });
  }
  fs.writeFileSync(path.join(dir, 'index.json'), JSON.stringify(Object.assign({}, meta, {
    category_labels: Object.fromEntries(CATEGORIES),
    count: index.length,
    description: 'One JSON file per priority city corridor, with every registry entry in it, its category, and the categories still thin or missing.',
    corridors: index,
  }), null, 1) + '\n');
  return { corridors: index.length, files: index.length + 1 };
}

module.exports = { CATEGORIES, CATEGORY_KEYS, GAP_MIN, CORRIDORS, corridorById, membership, widerRule, categoryOf, coverage, summaryText, buildPacks, inBox };
