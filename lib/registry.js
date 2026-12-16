// Loads seed + owner-verified + approved community entries and exposes query helpers.
const fs = require('fs');
const path = require('path');
const core = require('./core');
const store = require('./store');
const OPRV = require('./owner_verify');
const { validate } = require('./validate');
const SF = require('./source_freshness'); // per-source checked_at / valid_until / source_hash (data/source-freshness.json)

function readSeed(dir) {
  return JSON.parse(fs.readFileSync(path.join(dir, 'seed.json'), 'utf8'));
}

function loadOwnerRecords(dir) {
  const d = path.join(dir, 'owner');
  if (!fs.existsSync(d)) return [];
  return fs.readdirSync(d).filter((f) => f.endsWith('.json')).map((f) => store.readJson(path.join(d, f), null)).filter(Boolean);
}

// Merge reported seed entries with owner-verified records. Owner files override
// reported entries listed in rec.supersedes (SPEC §7.1). community is optional.
// Self-serve verification records (kind "entry-verification", written by
// scripts/verify_owner.js) mark an existing entry verified by owner, keeping its
// id. A lapsed proof leaves the entry reported, with a note. The domain rule is
// re-checked here so a hand-edited file cannot verify an unrelated entry.
function applyVerification(e, recs) {
  for (const r of recs) {
    const v = r.entries && r.entries[e.id];
    if (!v || !OPRV.matchDomain(r.domain, e).ok) continue;
    const ov = { status: v.status, domain: r.domain, method: v.method || null, verified_at: v.verified_at || null, last_checked: v.last_checked || null };
    if (v.status === 'lapsed') return { ...e, owner_verification: { ...ov, lapsed_at: v.lapsed_at || null, note: v.note || null } };
    if (v.status !== 'verified' || !/^\d{4}-\d{2}-\d{2}$/.test(v.verified_at || '')) continue;
    const out = { ...e, verification: `verified by owner (${v.method}, ${v.verified_at})`, owner_verification: ov };
    const o = r.owner_rules;
    if (o && o.for === e.id && o.doc && validate(o.doc).valid) {
      const d = o.doc;
      Object.assign(out, {
        rules: d.rules, zones: (d.zones || []).map((z) => ({ zone: z.name, ...z.rules, ...(z.hours ? { hours: z.hours } : {}) })),
        summary: d.conditions || e.summary, source: { url: o.url, publisher: r.domain, type: 'owner' }, reported_source: e.source, retrieved: String(o.fetched_at).slice(0, 10),
      });
      out.owner_verification.rules_from_owner = true;
    }
    return out;
  }
  return e;
}

function assemble(seed, ownerRecs, community = []) {
  const verRecs = ownerRecs.filter((r) => r && r.kind === 'entry-verification');
  const owners = ownerRecs.filter((r) => r && r.kind !== 'entry-verification' && r.file).map(store.ownerToEntry);
  const superseded = {};
  for (const o of owners) for (const id of o.supersedes || []) superseded[id] = o.id;
  const reported = seed.entries.map((e) => (superseded[e.id] ? { ...e, superseded_by: superseded[e.id] } : verRecs.length ? applyVerification(e, verRecs) : e));
  const entries = [...owners, ...reported.filter((e) => !e.superseded_by), ...community];
  return {
    dataset: seed.dataset, version: seed.version, generated: seed.generated, notice: seed.notice,
    count: entries.length, entries, superseded: reported.filter((e) => e.superseded_by),
  };
}

// Adds the optional per-entry "freshness" object from data/source-freshness.json when that file exists.
function withFreshness(db, dir) {
  const st = SF.load(dir);
  if (!st) return db;
  db.entries = SF.attach(db.entries, st);
  if (db.superseded) db.superseded = SF.attach(db.superseded, st);
  return db;
}

function load() {
  return withFreshness(assemble(readSeed(store.dataDir()), store.listOwners(), store.approvedCommunityEntries()), store.dataDir());
}

// For the static site: seed + committed owner files only (no local moderation queue).
function loadPublished(dir) {
  return withFreshness(assemble(readSeed(dir), loadOwnerRecords(dir), []), dir);
}

module.exports = {
  ACTIVITIES: core.ACTIVITIES, DISCLAIMER: core.DISCLAIMER, TERMS_URL: core.TERMS_URL, withNotice: core.withNotice,
  load, loadPublished, loadOwnerRecords, assemble,
  search: (db, q) => core.search(db.entries, q),
  get: (db, id) => db.entries.find((e) => e.id === id) || db.superseded.find((e) => e.id === id) || null,
  // index: which registry snapshot answered (version and generated_at of the seed).
  check: (db, q) => Object.assign(core.check(db.entries, q), { index: { version: db.version || null, generated_at: db.generated || null } }),
  stats: (db) => ({ ...core.stats(db.entries), superseded_reported: db.superseded.length }),
};
