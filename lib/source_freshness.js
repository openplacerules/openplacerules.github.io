// Per-source freshness for registry entries (idea from 0x4149 on The Colony).
// Each distinct source URL gets:
//   checked_at   when the source was last fetched ok AND its content matched the fingerprint on record
//                (or the first time it was fingerprinted)
//   valid_until  checked_at + TTL_DAYS (default 30); after this the check is "stale" and should be re-run
//   source_hash  "sha256:<hex>" of the normalized page content (scripts, styles, comments, tags,
//                entities and whitespace removed; PDF text extracted), so trivial noise does not change it
//   needs_reread true when the fingerprint changed since the entry's source was last read by a person;
//                a person re-reads the source and updates the entry (and its retrieved date) to clear it
// The store is data/source-freshness.json, written by scripts/freshness.js. attach() adds a "freshness"
// object to each entry when the registry is loaded or published; nothing in data/seed.json changes.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execFileSync } = require('child_process');
const os = require('os');

const TTL_DAYS = 30;
const HASH_VERSION = 2; // bump when normalization changes: old fingerprints are then re-baselined, not flagged as changed
const FILE = 'source-freshness.json';
const MAX_BYTES = 15 * 1024 * 1024;

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '-', mdash: '-', lsquo: "'", rsquo: "'", ldquo: '"', rdquo: '"', hellip: '...' };
function decodeEntities(s) {
  return s.replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (m, e) => {
    if (e[0] === '#') {
      const n = e[1].toLowerCase() === 'x' ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      try { return Number.isFinite(n) && n > 0 && n < 0x110000 ? String.fromCodePoint(n) : ' '; } catch { return ' '; }
    }
    const k = e.toLowerCase();
    return k in ENTITIES ? ENTITIES[k] : m;
  });
}

// Visible text of an HTML page, with the parts that change on every request removed.
function normalizeHtml(html) {
  let s = String(html);
  s = s.replace(/<!--[\s\S]*?-->/g, ' ');
  s = s.replace(/<(script|style|noscript|template|svg|iframe)\b[\s\S]*?<\/\1\s*>/gi, ' ');
  s = s.replace(/<head\b[\s\S]*?<\/head\s*>/gi, ' '); // meta tags, titles set by CMSs, cache busters
  s = s.replace(/<[^>]+>/g, ' ');
  s = decodeEntities(s);
  return stripNoise(s.replace(/\s+/g, ' ').trim());
}

// Page furniture that changes between requests without the rules changing: view and like counters,
// "5 hours ago" stamps, "as of 12:57" times, bot-wall support ids, and long random tokens some sites
// print into the page. Removing them keeps the fingerprint stable; a changed rule still changes it.
function stripNoise(t) {
  return String(t)
    .replace(/\b\d+\s*(seconds?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?)\s+ago\b/gi, ' ')
    .replace(/\b\d{1,2}[.:]\d{2}(?:[.:]\d{2})?\s*(?:기준|Uhr|hrs)?(?=\s|$)/g, ' ')
    .replace(/\b\d[\d,.]*\s*(?=(?:(?:views?|viewed|reads?|likes?|hits)\b|조회|좋아요|프린트))/gi, ' ')
    .replace(/\b(?:Incident ID|support ID is|Support ID|Request ID|Reference ID)\s*:?\s*[\w-]+/gi, ' ')
    .replace(/[A-Za-z0-9+/=_-]{40,}/g, (m) => (/\d/.test(m) && /[A-Za-z]/.test(m) ? ' ' : m))
    .replace(/\b[A-Za-z0-9+/=_-]{12,39}\b/g, (m) => (/\d/.test(m) && /[a-z]/.test(m) && /[A-Z]/.test(m) ? ' ' : m))
    .replace(/\s+/g, ' ').trim();
}

// Bot walls and rejection pages that answer HTTP 200: never fingerprint them.
const CHALLENGE = /verifying your browser|request rejected|your support id is|attention required! \| cloudflare|just a moment\.\.\.|please enable (?:js|javascript) and cookies|captcha/i;
const isChallenge = (text) => text.length < 1500 && CHALLENGE.test(text);
// Challenge check on the page text before noise stripping (which removes the support id) and including <title>.
function rawText(html) {
  let s = String(html).replace(/<!--[\s\S]*?-->/g, ' ').replace(/<(script|style|noscript)\b[\s\S]*?<\/\1\s*>/gi, ' ').replace(/<[^>]+>/g, ' ');
  return decodeEntities(s).replace(/\s+/g, ' ').trim();
}

function normalizeText(t) { return stripNoise(String(t).replace(/\s+/g, ' ').trim()); }

function pdfText(buf) {
  const dir = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'opr-pdf-'));
  try {
    const f = path.join(dir, 'in.pdf');
    fs.writeFileSync(f, buf);
    return execFileSync('pdftotext', ['-q', '-enc', 'UTF-8', f, '-'], { maxBuffer: 64 * 1024 * 1024, timeout: 30000 }).toString('utf8');
  } finally { fs.rmSync(dir, { recursive: true, force: true }); }
}

// Returns { hash, kind } or { hash: null, kind, error }.
function fingerprint(buf, contentType = '') {
  try {
    const b = Buffer.isBuffer(buf) ? buf : Buffer.from(buf);
    const isPdf = /^\s*%PDF-/.test(b.subarray(0, 1024).toString('latin1')) || /application\/pdf/i.test(contentType);
    let text, kind;
    if (isPdf) { text = normalizeText(pdfText(b)); kind = 'pdf-text'; }
    else {
      const s = b.toString('utf8');
      if (/<html|<body|<div|<p[\s>]|<!doctype html/i.test(s.slice(0, 20000))) { text = normalizeHtml(s); kind = 'html-text'; if (isChallenge(rawText(s))) return { hash: null, kind, error: 'bot-wall page', challenge: true }; }
      else { text = normalizeText(s); kind = 'text'; }
    }
    if (!text) return { hash: null, kind, error: 'empty content' };
    if (isChallenge(text)) return { hash: null, kind, error: 'bot-wall page', challenge: true };
    return { hash: 'sha256:' + crypto.createHash('sha256').update(text, 'utf8').digest('hex'), kind, chars: text.length };
  } catch (e) { return { hash: null, kind: null, error: String(e.message || e).slice(0, 80) }; }
}

const iso = (d) => new Date(d).toISOString().replace(/\.\d+Z$/, 'Z');
const plusDays = (t, n) => iso(new Date(t).getTime() + n * 864e5);
const dayOf = (t) => (t ? String(t).slice(0, 10) : null);

// One source's next record. prev: last record or undefined. obs: { at, outcome, status, error, final_url, hash, kind }.
// readDay: newest "retrieved" date among the entries that cite this URL (the day a person last read it).
function nextRecord(prev, obs, readDay, ttl = TTL_DAYS) {
  const p = prev || {};
  const rec = {
    checked_at: p.checked_at || null, valid_until: p.valid_until || null, source_hash: p.source_hash || null,
    hash_kind: p.hash_kind || null, baseline_retrieved: p.baseline_retrieved || null,
    needs_reread: !!p.needs_reread, changed_at: p.changed_at || null, previous_hash: p.previous_hash || null,
    last_attempt_at: obs.at, link_outcome: obs.outcome, http_status: obs.status ?? null, error: obs.error || null,
    final_url: obs.final_url && obs.final_url !== obs.url ? obs.final_url : (p.final_url || null),
  };
  const reachable = obs.outcome === 'ok' || obs.outcome === 'redirect';
  if (!reachable) return rec; // could not verify: keep the last good check; valid_until tells how old it is
  if (!obs.hash) {
    const why = obs.hash_error || 'no content';
    // The page answered but gave no text to fingerprint (for example a JavaScript-only app shell): a note, not a failure.
    if (why === 'bot-wall page') rec.content_note = 'answered with a bot-wall or rejection page, not fingerprinted';
    else if (why === 'empty content') rec.content_note = 'no text to fingerprint (page content is probably loaded by JavaScript)';
    else rec.hash_error = why;
    return rec;
  }
  delete rec.hash_error;
  delete rec.content_note;
  // Fingerprint made with an older normalization: take the new one as the baseline instead of flagging a change.
  if (rec.source_hash && (p.hash_version || 1) !== HASH_VERSION) {
    Object.assign(rec, { source_hash: obs.hash, hash_kind: obs.kind || null, hash_version: HASH_VERSION, needs_reread: false, changed_at: null, previous_hash: null });
    delete rec.observed_hash;
    if (!rec.checked_at) rec.checked_at = obs.at;
    rec.valid_until = plusDays(obs.at, ttl);
    rec.checked_at = obs.at;
    return rec;
  }
  rec.hash_version = HASH_VERSION;
  // A person re-read the source on or after the change was seen: accept the new content as the baseline.
  const rereadDone = rec.needs_reread && readDay && rec.changed_at && readDay >= dayOf(rec.changed_at) && readDay > (rec.baseline_retrieved || '');
  if (!rec.source_hash || rereadDone) {
    rec.hash_version = HASH_VERSION;
    Object.assign(rec, { source_hash: obs.hash, hash_kind: obs.kind || null, checked_at: obs.at, valid_until: plusDays(obs.at, ttl),
      baseline_retrieved: readDay || rec.baseline_retrieved, needs_reread: false, changed_at: rereadDone ? rec.changed_at : null });
    if (rereadDone) rec.reread_accepted_at = obs.at;
    return rec;
  }
  if (obs.hash === rec.source_hash) {
    if (!rec.needs_reread) Object.assign(rec, { checked_at: obs.at, valid_until: plusDays(obs.at, ttl), hash_kind: obs.kind || rec.hash_kind });
    return rec; // still changed and not re-read: stays flagged, checked_at stays the last unchanged check
  }
  if (!rec.needs_reread) Object.assign(rec, { needs_reread: true, changed_at: obs.at, previous_hash: rec.source_hash });
  rec.observed_hash = obs.hash;
  return rec;
}

function load(dir) {
  try { return JSON.parse(fs.readFileSync(path.join(dir, FILE), 'utf8')); } catch { return null; }
}

// The public "freshness" object for one entry.
function entryFreshness(e, store, now = new Date()) {
  const url = e.source && e.source.url;
  const r = store && store.sources && url ? store.sources[url] : null;
  const ttl = (store && store.ttl_days) || TTL_DAYS;
  if (!r) return { checked_at: null, valid_until: null, ttl_days: ttl, source_hash: null, needs_reread: false, state: 'unchecked',
    link_outcome: null, http_status: null, last_attempt_at: null };
  let state;
  if (r.needs_reread) state = 'changed';
  else if (!r.checked_at) state = 'unchecked';
  else if (r.valid_until && new Date(r.valid_until) < now) state = 'stale';
  else state = 'fresh';
  // source_hash is the fingerprint of the content fetched at the last attempt that got content;
  // while needs_reread is set it differs from the fingerprint recorded when the source was last read.
  const hash = r.needs_reread && r.observed_hash ? r.observed_hash : r.source_hash;
  return { checked_at: r.checked_at, valid_until: r.valid_until, ttl_days: ttl, source_hash: hash,
    needs_reread: !!r.needs_reread, state, link_outcome: r.link_outcome || null, http_status: r.http_status ?? null,
    last_attempt_at: r.last_attempt_at || null };
}

// Adds entry.freshness to every entry (new objects; input is not mutated). No store: entries unchanged.
function attach(entries, store, now = new Date()) {
  if (!store || !store.sources) return entries;
  return entries.map((e) => ({ ...e, freshness: entryFreshness(e, store, now) }));
}

module.exports = { HASH_VERSION, stripNoise, isChallenge, TTL_DAYS, FILE, MAX_BYTES, normalizeHtml, normalizeText, fingerprint, nextRecord, load, entryFreshness, attach, plusDays };
