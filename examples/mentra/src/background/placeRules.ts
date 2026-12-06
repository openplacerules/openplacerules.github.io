// placeRules.ts: single-file, zero-dependency lookup for the OpenPlaceRules static JSON API (v1).
// Works in browsers, Bun and Node 18+ (uses the global fetch). Copy this file into your project. No key, no sign-up. This file is the source; keep examples/mentra/src/background/placeRules.ts identical to it.
//
//   import { checkPlaceRules } from "./placeRules";
//   const r = await checkPlaceRules({ lat: 41.90293, lng: 12.4544, activity: "recording" });
//   r.answer      // "prohibited" | "restricted" | "allowed" | "unknown"
//   r.source      // URL of the official source of the deciding entry (null when unknown)
//   r.disclaimer  // always show or keep this: "informational, not legal advice"
//
// It reads the public 1°x1° near tiles (/api/v1/near/{floor(lat)}/{floor(lng)}.json, empty tiles are 404),
// then the full record of each candidate (/api/v1/places/{id}.json), and applies the same point rules as the
// registry's own lookup (lib/core.js, the code behind the MCP tool check_place_rules):
//   - a mapped circle or polygon counts when the point is inside it;
//   - a venue point with no mapped area counts within 150 m (or its own sourced location.reach_m);
//   - chains and operators ("applies_at": "own_sites") count only at their listed sites;
//   - only in-force (or temporary) entries decide. "proposed", expired and not-yet-in-force entries never do:
//     they are returned in `ignored` so you can show them as context;
//   - "unknown" means no in-force entry covers the point. It is not "not listed, so allowed". Never treat it as allowed.
//
// Advisory only. Information only, not legal advice or permission. Law and signs on site come first.
// Code: MIT (The OpenPlaceRules contributors). Data: ODbL-1.0, credit "OpenPlaceRules" and keep source links.

export type Activity = "camera_glasses" | "recording" | "ai_capture" | "robots" | "drones";
export type Value = "allowed" | "restricted" | "prohibited";

export interface RuleMatch {
  id: string;
  name: string;
  value: Value;
  /** "in_force" | "temporary" decide; "proposed" | "expired" | "not_yet_in_force" | "stale" never do. */
  state: string;
  /** "circle" | "polygon" | "site" | "near_point" */
  match: string;
  distanceMeters: number;
  /** Official source link for this entry. Keep it when you show the rule. */
  source: string | null;
  summary: string | null;
  /** The entry's page on openplacerules.org. */
  page: string | null;
  ownerVerified: boolean;
  /** Name of the listed site that matched, for chains and operators. */
  site?: string;
}

export interface PlaceRulesAnswer {
  query: { lat: number; lng: number; activity: Activity; date: string };
  /** "unknown" = no in-force entry covers this point. It does NOT mean allowed. */
  answer: Value | "unknown";
  decidedBy: "owner_verified" | "reported" | null;
  /** The entry that decided the answer, or null. */
  decidingEntry: RuleMatch | null;
  /** Official source URL of the deciding entry, or null when the answer is unknown. */
  source: string | null;
  explanation: string;
  confidence: string;
  /** Entries in force that cover the point, most restrictive first. */
  matches: RuleMatch[];
  /** Entries that cover the point but do not decide (proposed, expired, not yet in force). */
  ignored: RuleMatch[];
  /** Always present: show it or keep it with the answer. */
  disclaimer: string;
  terms: string;
}

export interface Options {
  lat: number;
  lng: number;
  activity?: Activity;
  /** Defaults to https://openplacerules.org/api/v1 */
  baseUrl?: string;
  /** Defaults to the global fetch. */
  fetch?: typeof fetch;
  /** YYYY-MM-DD, defaults to today (UTC). */
  date?: string;
  /** Optional cache shared between calls (tiles and place files). */
  cache?: Map<string, unknown>;
}

export const ACTIVITIES: Activity[] = ["camera_glasses", "recording", "ai_capture", "robots", "drones"];
export const DISCLAIMER =
  "Informational, not legal advice or permission. Reported entries come from public sources and are unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: https://openplacerules.org/terms.html";
export const TERMS_URL = "https://openplacerules.org/terms.html";
const DEFAULT_BASE = "https://openplacerules.org/api/v1";
const RANK: Record<string, number> = { allowed: 1, restricted: 2, prohibited: 3 };
const SITE_REACH_M = 150;
const DEFAULT_REACH_M: Record<string, number> = { venue: 150, zones: 150, jurisdiction: 40000 };

/* eslint-disable @typescript-eslint/no-explicit-any */
type Json = any;

function haversine(lat1: number, lng1: number, lat2: number, lng2: number): number {
  const R = 6371000, r = Math.PI / 180;
  const dLat = (lat2 - lat1) * r, dLng = (lng2 - lng1) * r;
  const a = Math.sin(dLat / 2) ** 2 + Math.cos(lat1 * r) * Math.cos(lat2 * r) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(a)));
}
// Ray casting on a GeoJSON ring of [lng, lat].
function inRing(lng: number, lat: number, ring: number[][]): boolean {
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i], [xj, yj] = ring[j];
    if ((yi > lat) !== (yj > lat) && lng < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}
function inPolygon(lng: number, lat: number, rings: number[][][]): boolean {
  if (!inRing(lng, lat, rings[0])) return false;
  for (let k = 1; k < rings.length; k++) if (inRing(lng, lat, rings[k])) return false;
  return true;
}
// Circle centres are [lat, lng] in this API; polygon rings are GeoJSON [lng, lat].
function geometryHit(g: Json, lat: number, lng: number): { hit: boolean; distance: number; method: string } | null {
  if (!g) return null;
  if (g.type === "circle") {
    const d = haversine(lat, lng, g.center[0], g.center[1]);
    return { hit: d <= g.radius_m, distance: Math.round(d), method: "circle" };
  }
  if (g.type === "Polygon") return { hit: inPolygon(lng, lat, g.coordinates), distance: 0, method: "polygon" };
  if (g.type === "MultiPolygon") return { hit: g.coordinates.some((p: number[][][]) => inPolygon(lng, lat, p)), distance: 0, method: "polygon" };
  return null;
}
function appliesAt(e: Json): "own_sites" | "area" {
  if (e.applies_at === "own_sites" || e.applies_at === "area") return e.applies_at;
  if (e.geometry || e.kind === "jurisdiction") return "area";
  if (e.scope === "multi_site" || e.scope === "organization") return "own_sites";
  if (e.scope === "jurisdiction" && e.location && e.location.precision === "representative_point") return "own_sites";
  return "area";
}
function reachOf(e: Json): number {
  const L = e.location || {};
  if (e.scope === "venue" || e.scope === "zones") {
    return typeof L.reach_m === "number" && L.reach_m > 0 && L.reach_source ? L.reach_m : DEFAULT_REACH_M[e.scope];
  }
  return L.radius_m || DEFAULT_REACH_M[e.scope] || 0;
}
function siteHit(s: Json, lat: number, lng: number): number | null {
  const d = haversine(lat, lng, s.lat, s.lng);
  if (s.geometry && (s.geometry.type === "Polygon" || s.geometry.type === "MultiPolygon")) {
    const g = geometryHit(s.geometry, lat, lng);
    return g && g.hit ? d : null;
  }
  return d <= (s.radius_m || SITE_REACH_M) ? d : null;
}
function lifecycle(e: Json, today: string): string {
  if (e.stale) return "stale";
  if (e.status === "proposed") return "proposed";
  if (e.expires && e.expires < today) return "expired";
  if (e.effective_from && e.effective_from > today) return "not_yet_in_force";
  if (e.status === "starts_soon" && (!e.effective_from || e.effective_from > today)) return "not_yet_in_force";
  if (e.temporary) return "temporary";
  return "in_force";
}
const isOwner = (e: Json) => /^verified/.test(e.verification || "");

function tileKeys(lat: number, lng: number): string[] {
  const y = Math.floor(lat), x = Math.floor(lng), keys: string[] = [];
  for (let dy = -1; dy <= 1; dy++) {
    const ty = y + dy;
    if (ty < -90 || ty > 89) continue;
    for (let dx = -1; dx <= 1; dx++) keys.push(`${ty}/${((((x + dx + 180) % 360) + 360) % 360) - 180}`);
  }
  return keys;
}

/** Delays in ms after a failed attempt (3 tries: immediate, then 0.5s, then 1.5s). Tests may set this to [0, 0]. */
export const retryDelaysMs: number[] = [500, 1500];

async function getJson(f: typeof fetch, url: string): Promise<Json | null> {
  const delays = [0, ...retryDelaysMs];
  let last: unknown;
  for (let i = 0; i < delays.length; i++) {
    if (delays[i]) await new Promise((r) => setTimeout(r, delays[i]));
    try {
      const res = await f(url, { headers: { Accept: "application/json" } });
      if (res.status === 404) return null; // empty tiles are not published
      if (res.ok) return res.json() as Promise<Json>;
      last = new Error(`OpenPlaceRules: HTTP ${res.status} for ${url}`);
      if (res.status < 500 || res.status > 599) throw last;
    } catch (e) {
      last = e;
      const http = e instanceof Error ? /^OpenPlaceRules: HTTP (\d+)/.exec(e.message) : null;
      if (http && (+http[1] < 500 || +http[1] > 599)) throw e;
      if (i === delays.length - 1) throw e;
    }
  }
  throw last;
}
async function cached(cache: Map<string, unknown>, key: string, load: () => Promise<Json>): Promise<Json> {
  if (!cache.has(key)) cache.set(key, load());
  return cache.get(key) as Promise<Json>;
}

const defaultCache = new Map<string, unknown>();

/** "Can I <activity> here?" for a point, with the official source link. Throws on bad input or network errors. */
export async function checkPlaceRules(opts: Options): Promise<PlaceRulesAnswer> {
  const lat = Number(opts.lat), lng = Number(opts.lng);
  const activity: Activity = opts.activity ?? "recording";
  if (!Number.isFinite(lat) || !Number.isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) throw new Error("lat and lng must be numbers (lat -90..90, lng -180..180)");
  if (!ACTIVITIES.includes(activity)) throw new Error("activity must be one of " + ACTIVITIES.join(", "));
  const base = (opts.baseUrl ?? DEFAULT_BASE).replace(/\/$/, "");
  const f = opts.fetch ?? globalThis.fetch;
  const cache = opts.cache ?? defaultCache;
  const today = opts.date ?? new Date().toISOString().slice(0, 10);

  // 1. Candidate ids from the tile around the point and its 8 neighbours. Chains and operators are candidates
  //    only where the tile says a listed site matched (match === "site"), never from a representative point.
  const tiles = await Promise.all(tileKeys(lat, lng).map((k) => cached(cache, `${base}/near/${k}`, () => getJson(f, `${base}/near/${k}.json`))));
  const ids = new Set<string>();
  for (const t of tiles) for (const p of (t && t.places) || []) {
    if (!p.rules || !p.rules[activity]) continue;
    if (p.applies_at === "own_sites" && p.match !== "site") continue;
    ids.add(p.id);
  }

  // 2. Full record of each candidate (geometry, listed sites, reach, source) and the point test.
  const places = await Promise.all([...ids].map((id) => cached(cache, `${base}/places/${id}`, () => getJson(f, `${base}/places/${encodeURIComponent(id)}.json`))));
  const found: { e: Json; m: RuleMatch }[] = [];
  for (const file of places) {
    const e = file && file.place;
    if (!e || !e.rules || !e.rules[activity]) continue;
    let hit = geometryHit(e.geometry, lat, lng);
    let method = hit ? hit.method : "";
    let site: Json;
    if (!hit && appliesAt(e) === "own_sites") {
      let best: { d: number; s: Json } | null = null;
      for (const s of (e.sites || []).filter((s: Json) => s && typeof s.lat === "number" && typeof s.lng === "number")) {
        const d = siteHit(s, lat, lng);
        if (d != null && (!best || d < best.d)) best = { d, s };
      }
      if (!best) continue; // a chain or operator without a listed site here never applies
      hit = { hit: true, distance: Math.round(best.d), method: "site" }; method = "site"; site = best.s;
    }
    if (!hit) {
      const L = e.location || {};
      if (L.lat == null) continue;
      const d = haversine(lat, lng, L.lat, L.lng);
      hit = { hit: d <= reachOf(e), distance: Math.round(d), method: "near_point" }; method = "near_point";
    }
    if (!hit.hit) continue;
    found.push({ e, m: {
      id: e.id, name: e.name, value: e.rules[activity], state: lifecycle(e, today), match: method, distanceMeters: hit.distance,
      source: (e.source && e.source.url) || null, summary: e.summary ?? null, page: e.page ?? null, ownerVerified: isOwner(e), site: site ? site.name : undefined,
    } });
  }

  // 3. Decide: owner-verified entries override reported ones; only in-force or temporary entries decide.
  const live = found.filter((x) => x.m.state === "in_force" || x.m.state === "temporary");
  const owner = live.filter((x) => x.m.ownerVerified);
  const deciding = (owner.length ? owner : live).slice().sort((a, b) => RANK[b.m.value] - RANK[a.m.value] || a.m.distanceMeters - b.m.distanceMeters);
  const top = deciding[0];
  const byStrength = (a: { m: RuleMatch }, b: { m: RuleMatch }) => RANK[b.m.value] - RANK[a.m.value] || a.m.distanceMeters - b.m.distanceMeters;
  const scope = top ? top.e.scope : "";
  let confidence = "none";
  if (top) confidence = top.m.ownerVerified ? "high (verified by owner)"
    : top.m.match === "near_point" && scope !== "venue" && scope !== "zones" ? "low (location approximate)"
    : top.m.match === "near_point" ? "medium-low (near a reported venue point)"
    : top.m.match === "site" && top.m.site && (top.e.sites || []).some((s: Json) => s.name === top.m.site && s.geometry) ? "medium (inside the mapped outline of a listed site; reported, unverified by owner)"
    : top.m.match === "site" ? "medium-low (near a listed site of a chain or operator)"
    : "medium (inside a mapped boundary; reported, unverified by owner)";

  return {
    query: { lat, lng, activity, date: today },
    answer: top ? top.m.value : "unknown",
    decidedBy: top ? (owner.length ? "owner_verified" : "reported") : null,
    decidingEntry: top ? top.m : null,
    source: top ? top.m.source : null,
    explanation: top ? `${top.m.name}: ${top.m.summary ?? top.m.value}`
      : "No in-force rule in this registry covers this point. Unknown does not mean allowed; local law and on-site signs still apply.",
    confidence,
    matches: live.slice().sort(byStrength).map((x) => x.m),
    ignored: found.filter((x) => !live.includes(x)).sort(byStrength).map((x) => x.m),
    disclaimer: DISCLAIMER,
    terms: TERMS_URL,
  };
}

/** One line for a heads-up, speech or a small display. Always carries the source (when known) and the disclaimer. */
export function describe(r: PlaceRulesAnswer): string {
  const what = r.query.activity.replace("_", " ");
  if (r.answer === "unknown") return `No published ${what} rule found here (unknown, not the same as allowed). Informational, not legal advice.`;
  return `${r.decidingEntry?.name}, ${what}: ${r.answer}. Source: ${r.source}. Informational, not legal advice.`;
}
