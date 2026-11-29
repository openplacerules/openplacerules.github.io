// Static, versioned read API (/api/v1/), written at build time by scripts/build_growth.js.
// Every file is a plain GET on GitHub Pages; the shapes are described in web/api/v1/openapi.json.
//
// Near tiles: 1 degree x 1 degree, keyed by floor(lat) and floor(lng).
//   /api/v1/near/<floor(lat)>/<floor(lng)>.json covers lat in [L, L+1), lng in [G, G+1).
//   An entry is listed in every tile that its map point falls in, or that its area touches
//   (circle: the circle's bounding box; Polygon/MultiPolygon: the outline crosses the tile or the
//   tile lies inside it, holes respected). Tiles with nothing in them are not written (404);
//   /api/v1/near/index.json lists the keys ("lat/lng") of the tiles that exist. Entries with no point and no area
//   (organisation- or nationwide rules) are in no tile: get them from /api/v1/countries/<cc>.json.
//   Neighbours: to find the nearest entries to a point, read its tile and the 8 tiles around it
//   (lat +-1, lng +-1, lng wraps at +-180); each tile lists the neighbours that exist.
'use strict';
const fs = require('fs'), path = require('path');
const core = require('./core');
const siteStats = require('./site_stats');

const VERSION = 'v1';
const TILE_DEG = 1;
const M_PER_DEG_LAT = 111320;

const floorLat = (lat) => Math.max(-90, Math.min(89, Math.floor(lat)));
const wrapLng = (g) => ((((g + 180) % 360) + 360) % 360) - 180; // integer tile column in [-180, 179]
const floorLng = (lng) => wrapLng(Math.floor(lng));
const tileKey = (lat, lng) => `${floorLat(lat)}/${floorLng(lng)}`;

function pointOf(e) {
  const L = e.location || {};
  return L.lat != null && L.lng != null ? [L.lat, L.lng] : null;
}

// Liang-Barsky: does segment (x0,y0)-(x1,y1) touch rectangle [xmin,xmax]x[ymin,ymax]?
function segHitsRect(x0, y0, x1, y1, xmin, ymin, xmax, ymax) {
  let t0 = 0, t1 = 1; const dx = x1 - x0, dy = y1 - y0;
  for (const [p, q] of [[-dx, x0 - xmin], [dx, xmax - x0], [-dy, y0 - ymin], [dy, ymax - y0]]) {
    if (p === 0) { if (q < 0) return false; continue; }
    const r = q / p;
    if (p < 0) { if (r > t1) return false; if (r > t0) t0 = r; } else { if (r < t0) return false; if (r < t1) t1 = r; }
  }
  return true;
}

function polygonTiles(polys, add) { // polys: array of Polygon coordinate arrays ([lng, lat] rings)
  for (const rings of polys) {
    const outer = rings[0]; if (!outer || !outer.length) continue;
    let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    for (const [x, y] of outer) { if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y; }
    for (let ty = floorLat(minY); ty <= floorLat(maxY); ty++) for (let tx = Math.floor(minX); tx <= Math.floor(maxX); tx++) {
      const xmin = tx, xmax = tx + TILE_DEG, ymin = ty, ymax = ty + TILE_DEG;
      let hit = core.inPolygon(tx + 0.5, ty + 0.5, rings);
      for (let r = 0; !hit && r < rings.length; r++) {
        const ring = rings[r];
        for (let i = 1; i < ring.length && !hit; i++) hit = segHitsRect(ring[i - 1][0], ring[i - 1][1], ring[i][0], ring[i][1], xmin, ymin, xmax, ymax);
      }
      if (hit) add(ty, wrapLng(tx));
    }
  }
}

// Tiles an entry belongs to, as "lat/lng" keys.
function tilesFor(e) {
  const keys = new Set();
  const add = (ty, tx) => keys.add(`${ty}/${tx}`);
  const p = pointOf(e);
  if (p) keys.add(tileKey(p[0], p[1]));
  const g = e.geometry;
  if (g && g.type === 'circle') {
    const [lat, lng] = g.center, dLat = g.radius_m / M_PER_DEG_LAT;
    const dLng = g.radius_m / (M_PER_DEG_LAT * Math.max(0.01, Math.cos((Math.min(89.9, Math.abs(lat) + dLat) * Math.PI) / 180)));
    for (let ty = floorLat(lat - dLat); ty <= floorLat(lat + dLat); ty++) for (let tx = Math.floor(lng - dLng); tx <= Math.floor(lng + dLng); tx++) add(ty, wrapLng(tx));
  } else if (g && g.type === 'Polygon') polygonTiles([g.coordinates], add);
  else if (g && g.type === 'MultiPolygon') polygonTiles(g.coordinates, add);
  return [...keys];
}

function neighbourKeys(key) {
  const [ty, tx] = key.split('/').map(Number), out = [];
  for (const dy of [-1, 0, 1]) for (const dx of [-1, 0, 1]) {
    if (!dy && !dx) continue;
    const y = ty + dy; if (y < -90 || y > 89) continue;
    out.push(`${y}/${wrapLng(tx + dx)}`);
  }
  return out;
}

// Self-serve owner verification (SPEC §7.3): null for entries nobody has verified.
function ownerVerification(e) {
  const o = e.owner_verification;
  if (!o) return null;
  return { status: o.status, domain: o.domain, method: o.method || null, verified_at: o.verified_at || null, last_checked: o.last_checked || null, lapsed_at: o.lapsed_at || null, note: o.note || null, rules_from_owner: !!o.rules_from_owner };
}

// Compact record used in lists (places.json, countries/<cc>.json, near tiles). No geometry.
function summary(e, site) {
  const p = pointOf(e);
  return {
    id: e.id, name: e.name, kind: e.kind, scope: e.scope || null, country: e.country, region: e.region || null,
    lat: p ? p[0] : null, lng: p ? p[1] : null, precision: (e.location && e.location.precision) || null,
    geometry_type: e.geometry ? e.geometry.type : null,
    rules: e.rules || {}, status: e.status || null, effective_from: e.effective_from || null, expires: e.expires || null, temporary: !!e.temporary,
    reported_date: e.effective_or_reported_date || null,
    owner_verified: core.isOwner(e), verification: e.verification || null,
    owner_verification: ownerVerification(e),
    summary: e.summary || '',
    source: { url: (e.source && e.source.url) || null, publisher: (e.source && e.source.publisher) || null, type: (e.source && e.source.type) || null },
    retrieved: e.retrieved || null,
    page: `${site}/p/${e.id}/`, url: `${site}/api/${VERSION}/places/${e.id}.json`,
  };
}

// Lean record for near tiles (many tiles repeat the same big-area entries).
function tileRecord(e, site, match) {
  const p = pointOf(e);
  return { id: e.id, name: e.name, kind: e.kind, country: e.country, lat: p ? p[0] : null, lng: p ? p[1] : null,
    geometry_type: e.geometry ? e.geometry.type : null, match, rules: e.rules || {}, status: e.status || null, expires: e.expires || null,
    owner_verified: core.isOwner(e), url: `${site}/api/${VERSION}/places/${e.id}.json` };
}
const leanMeta = (m) => ({ version: m.version, generated_at: m.generated_at, licence: m.licence, attribution: m.attribution, terms: m.terms });

function meta(site, generatedAt, published) {
  return {
    api: 'OpenPlaceRules static API', version: VERSION, generated_at: generatedAt, data_generated: published.generated || null,
    licence: 'ODbL-1.0', licence_url: 'https://opendatacommons.org/licenses/odbl/1-0/',
    attribution: 'OpenPlaceRules contributors (openplacerules.org); boundaries and geocodes © OpenStreetMap contributors; each entry links its own source.',
    disclaimer: core.DISCLAIMER, terms: core.TERMS_URL,
  };
}

function build(out, published, opts = {}) {
  const site = (opts.site || 'https://openplacerules.org').replace(/\/$/, '');
  const generatedAt = opts.generatedAt || new Date().toISOString();
  const base = `${site}/api/${VERSION}`;
  const entries = published.entries;
  const write = (rel, obj) => { const f = path.join(out, 'api', VERSION, rel); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, JSON.stringify(obj)); };
  const m = meta(site, generatedAt, published);
  const stats = siteStats.compute(published);
  const { byCountry, countries } = siteStats.countriesOf(entries);

  write('places.json', Object.assign({}, m, { count: entries.length, places: entries.map((e) => summary(e, site)) }));
  for (const e of entries) write(`places/${e.id}.json`, Object.assign({}, m, { place: Object.assign({}, e, { owner_verified: core.isOwner(e), owner_verification: e.owner_verification || null, page: `${site}/p/${e.id}/`, url: `${base}/places/${e.id}.json` }) }));
  write('countries.json', Object.assign({}, m, { count: countries.length, countries: countries.map((cc) => ({ code: cc, count: byCountry[cc].length, url: `${base}/countries/${cc.toLowerCase()}.json` })) }));
  for (const cc of countries) write(`countries/${cc.toLowerCase()}.json`, Object.assign({}, m, { code: cc, count: byCountry[cc].length,
    places: byCountry[cc].slice().sort((a, b) => a.name.localeCompare(b.name)).map((e) => summary(e, site)) }));

  const tiles = new Map();
  for (const e of entries) for (const k of tilesFor(e)) (tiles.get(k) || tiles.set(k, []).get(k)).push(e);
  const tileUrl = (k) => `${base}/near/${k}.json`;
  const keys = [...tiles.keys()].sort((a, b) => { const [ay, ax] = a.split('/').map(Number), [by, bx] = b.split('/').map(Number); return ay - by || ax - bx; });
  for (const k of keys) {
    const [ty, tx] = k.split('/').map(Number);
    const list = tiles.get(k).slice().sort((a, b) => a.name.localeCompare(b.name));
    write(`near/${k}.json`, Object.assign(leanMeta(m), {
      tile: { lat: ty, lng: tx, bbox: [tx, ty, tx + TILE_DEG, ty + TILE_DEG], size_deg: TILE_DEG },
      neighbours: neighbourKeys(k).filter((n) => tiles.has(n)).map((n) => { const [y, x] = n.split('/').map(Number); return { lat: y, lng: x, url: tileUrl(n) }; }),
      count: list.length,
      places: list.map((e) => tileRecord(e, site, pointOf(e) && tileKey(...pointOf(e)) === k ? 'point' : 'area')),
    }));
  }
  const scheme = {
    tile_size_deg: TILE_DEG,
    key: 'lat = floor(latitude), lng = floor(longitude), both integers; a tile covers [lat, lat+1) x [lng, lng+1)',
    url_template: `${base}/near/{lat}/{lng}.json`,
    membership: 'An entry is in the tile that contains its map point, and in every tile its circle (bounding box) or polygon touches. Entries with neither a point nor an area are in no tile: use /countries/{cc}.json.',
    neighbours: 'For nearest-place queries read the tile and its 8 neighbours (lat +-1, lng +-1; lng wraps at +-180, lat stops at -90/89). Each tile lists the neighbours that exist.',
    missing_tiles: 'Tiles with no entries are not published (HTTP 404). near/index.json lists every published tile.',
  };
  // Slim index: just the published tile keys ("lat/lng", numeric order) and how to build their URLs.
  write('near/index.json', { version: VERSION, generated_at: generatedAt, tile_size: TILE_DEG, url_template: `${base}/near/{lat}/{lng}.json`, count: keys.length, tiles: keys });
  write('index.json', Object.assign({}, m, {
    stats: { entries: stats.entries, jurisdictions: stats.jurisdictions, owner_verified: stats.owner_verified, tiles: keys.length },
    endpoints: {
      openapi: `${base}/openapi.json`, places: `${base}/places.json`, place: `${base}/places/{id}.json`,
      countries: `${base}/countries.json`, country: `${base}/countries/{cc}.json`, near_index: `${base}/near/index.json`, near_tile: `${base}/near/{lat}/{lng}.json`,
      stats: `${site}/api/stats.json`, dataset: `${site}/data/seed.json`, csv: `${site}/data/places.csv`,
    },
    near_tiles: scheme,
    cors: 'GitHub Pages serves these files with Access-Control-Allow-Origin: *, so browsers can fetch them from any site.',
    country_codes: 'Country files use the lower-case code of the entry country (ISO 3166-1 alpha-2, plus "eu" for the European Union).',
  }));
  return { tiles: keys.length, files: 5 + entries.length + countries.length + keys.length, keys, tileMap: tiles };
}

module.exports = { VERSION, TILE_DEG, tileKey, tilesFor, neighbourKeys, summary, tileRecord, segHitsRect, build, floorLat, floorLng };
