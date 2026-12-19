'use strict';
// Official-source policy change detector (library). Used by scripts/watch-sources.js.
//
// For every distinct source URL cited by the registry it stores, in a baseline snapshot:
//   - the HTTP outcome of the fetch (ok / broken / blocked / timeout / error)
//   - the policy-relevant lines of the page (camera, glasses, recording, drones, robots, ...)
//   - a hash of those lines, so a changed cookie banner or news list does not count as a change
// A later check compares against the baseline and classifies each URL as
//   unchanged | changed | newly_broken_404 | unreachable | new_url | baseline_missing
// 403, 429, 5xx, timeouts and bot walls are "unreachable": they never count as a policy change.
const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const VERSION = 1;
const MAX_LINES = 80;
const MAX_LINE_CHARS = 400;

const KEYWORDS = /\b(cameras?|recording|recorded|records?|glasses|eyewear|wearables?|photo\w*|video\w*|film\w*|drones?|uavs?|uas|robots?|robotic|autonomous|delivery|deliveries|prohibit\w*|permitted|permission|allowed|banned?|bans|consent|privacy)\b|드론|촬영|카메라|안경|ドローン|撮影|無人|摄像|拍攝|无人机|無人機|禁止|ถ่าย|โดรน|Drohne\w*|Foto\w*|Aufnahme\w*|verboten|fotograf\w*|cámara\w*|prohibid\w*|riprese|fotografare|vietato|fotograferen|verboden|valokuv\w*|kuvaus/i;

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

// Page furniture that changes between requests without any rule changing.
function stripNoise(t) {
  return String(t)
    .replace(/\b\d+\s*(seconds?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?)\s+ago\b/gi, ' ')
    .replace(/\b(?:last\s+)?(?:updated|modified|reviewed)\s*(?:on)?:?\s*\d{1,2}[\/.\- ]\s*(?:\d{1,2}|[A-Za-z]{3,9})[\/.\- ,]+\s*\d{2,4}\b/gi, ' ')
    .replace(/\b(?:Incident ID|support ID is|Support ID|Request ID|Reference ID)\s*:?\s*[\w-]+/gi, ' ')
    .replace(/\bnonce-[\w-]+/gi, ' ')
    .replace(/[A-Za-z0-9+/=_-]{40,}/g, (m) => (/\d/.test(m) && /[A-Za-z]/.test(m) ? ' ' : m))
    .replace(/\b[A-Za-z0-9+/=_-]{16,39}\b/g, (m) => (/\d/.test(m) && /[a-z]/.test(m) && /[A-Z]/.test(m) ? ' ' : m))
    .replace(/[ \t\u00a0]+/g, ' ');
}

const BLOCK_END = /<\/?(?:p|div|li|ul|ol|h[1-6]|tr|td|th|table|section|article|blockquote|dt|dd|br|hr|pre|main|body|figcaption|summary|details|address)\b[^>]*>/gi;

// HTML -> visible text lines (one line per block element), without scripts, styles, navigation and footers.
function htmlToLines(html) {
  let s = String(html);
  s = s.replace(/<!--[\s\S]*?-->/g, ' ');
  s = s.replace(/<(script|style|noscript|template|svg|iframe|select)\b[\s\S]*?<\/\1\s*>/gi, ' ');
  s = s.replace(/<head\b[\s\S]*?<\/head\s*>/gi, ' ');
  s = s.replace(/<(nav|footer|aside)\b[\s\S]*?<\/\1\s*>/gi, ' ');
  s = s.replace(/<header\b[^>]*\brole=["']?banner[\s\S]*?<\/header\s*>/gi, ' ');
  s = s.replace(BLOCK_END, '\n');
  s = s.replace(/<[^>]+>/g, ' ');
  s = decodeEntities(s);
  return toLines(s);
}

function toLines(text) {
  return stripNoise(String(text).replace(/\r/g, '')).split('\n').map((l) => l.replace(/\s+/g, ' ').trim()).filter(Boolean);
}

function pdfToLines(buf) {
  const dir = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'opr-watch-pdf-'));
  try {
    const f = path.join(dir, 'in.pdf');
    fs.writeFileSync(f, buf);
    return toLines(execFileSync('pdftotext', ['-q', '-enc', 'UTF-8', '-layout', f, '-'], { maxBuffer: 64 * 1024 * 1024, timeout: 30000 }).toString('utf8'));
  } finally { fs.rmSync(dir, { recursive: true, force: true }); }
}

const CHALLENGE = /verifying your browser|request rejected|your support id is|attention required! \| cloudflare|just a moment\.\.\.|please enable (?:js|javascript) and cookies|access denied|captcha/i;
const isChallenge = (lines) => { const t = lines.join(' '); return t.length < 1500 && CHALLENGE.test(t); };

// Lines about cameras, glasses, recording, drones, robots or permission. Long paragraphs are trimmed to
// MAX_LINE_CHARS; duplicates removed, order preserved.
function policyLines(lines) {
  const out = [], seen = new Set();
  for (const l of lines) {
    if (l.length < 12 || !KEYWORDS.test(l)) continue;
    if (/^cookies?\b/i.test(l) && !/camera|glass|drone|robot|record/i.test(l)) continue;
    const t = l.length > MAX_LINE_CHARS ? l.slice(0, MAX_LINE_CHARS - 1) + '…' : l;
    const k = t.toLowerCase();
    if (seen.has(k)) continue;
    seen.add(k); out.push(t);
    if (out.length >= MAX_LINES) break;
  }
  return out;
}

// Whole-page fallback: a stable hash of every visible line, plus an even sample of lines for the diff.
const canonLine = (l) => l.toLowerCase().replace(/\s+/g, ' ').trim();
const SAMPLE = 60;
function sampleLines(lines) {
  const ls = lines.filter((l) => l.length >= 12).map((l) => (l.length > MAX_LINE_CHARS ? l.slice(0, MAX_LINE_CHARS - 1) + '…' : l));
  if (ls.length <= SAMPLE) return ls;
  const step = ls.length / SAMPLE, out = [];
  for (let i = 0; i < SAMPLE; i++) out.push(ls[Math.floor(i * step)]);
  return out;
}

// SHA-256 of a UTF-8 string, so the hash does not depend on any platform module.
const K256 = [
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2];
function sha256Hex(str) {
  const msg = Buffer.from(str, 'utf8');
  const bitLen = msg.length * 8;
  const padLen = ((msg.length + 9 + 63) >> 6) << 6;
  const m = Buffer.alloc(padLen); msg.copy(m); m[msg.length] = 0x80;
  m.writeUInt32BE(Math.floor(bitLen / 0x100000000), padLen - 8); m.writeUInt32BE(bitLen >>> 0, padLen - 4);
  const H = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
  const w = new Uint32Array(64);
  const rotr = (x, n) => ((x >>> n) | (x << (32 - n))) >>> 0;
  for (let off = 0; off < padLen; off += 64) {
    for (let i = 0; i < 16; i++) w[i] = m.readUInt32BE(off + i * 4);
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) >>> 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25), ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K256[i] + w[i]) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22), mj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + mj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    H[0] = (H[0] + a) >>> 0; H[1] = (H[1] + b) >>> 0; H[2] = (H[2] + c) >>> 0; H[3] = (H[3] + d) >>> 0;
    H[4] = (H[4] + e) >>> 0; H[5] = (H[5] + f) >>> 0; H[6] = (H[6] + g) >>> 0; H[7] = (H[7] + h) >>> 0;
  }
  return H.map((x) => x.toString(16).padStart(8, '0')).join('');
}
const hashLines = (lines) => 'sha256:' + sha256Hex(lines.join('\n'));

// Body -> { lines, kind } or { error, challenge }.
function extract(buf, contentType = '') {
  try {
    const b = Buffer.isBuffer(buf) ? buf : Buffer.from(buf);
    const isPdf = /^\s*%PDF-/.test(b.subarray(0, 1024).toString('latin1')) || /application\/pdf/i.test(contentType);
    let lines, kind;
    if (isPdf) { lines = pdfToLines(b); kind = 'pdf'; }
    else {
      const s = b.toString('utf8');
      if (/<html|<body|<div|<p[\s>]|<!doctype html/i.test(s.slice(0, 20000))) { lines = htmlToLines(s); kind = 'html'; }
      else if (/<\/?(?:table|tr|td|font|p|div|br)\b/i.test(s.slice(0, 20000))) { lines = htmlToLines(s); kind = 'html-fragment'; }
      else { lines = toLines(s); kind = 'text'; }
    }
    if (isChallenge(lines)) return { error: 'bot-wall page', challenge: true, kind };
    if (!lines.length) return { error: 'empty content', kind };
    const pol = policyLines(lines);
    if (pol.length) return { lines: pol, kind, basis: 'policy_lines' };
    if (lines.join(' ').length < 200) return { error: 'empty content (page text is probably loaded by JavaScript)', kind };
    return { lines: sampleLines(lines), kind, basis: 'page_text', page_hash: hashLines(lines.map(canonLine)) };
  } catch (e) { return { error: String(e.message || e).slice(0, 100) }; }
}

// Fetch result { status, error } -> ok | broken | blocked | timeout | error
function fetchOutcome(r) {
  if (r.error) return /timeout|abort/i.test(r.error) ? 'timeout' : 'error';
  const s = r.status;
  if (s >= 200 && s < 300) return 'ok';
  if (s === 404 || s === 410) return 'broken';
  return 'blocked'; // 401, 403, 429, 451, 5xx, anything else: could not read, not a policy change
}

// Distinct source URLs -> sorted list of { url, entries: [ids], source_type }
function collectSources(entries, { officialOnly = true } = {}) {
  const map = new Map();
  for (const e of entries) {
    const src = e.source || {};
    if (!src.url || !/^https?:\/\//i.test(src.url)) continue;
    if (officialOnly && src.type !== 'official') continue;
    const u = src.url.trim();
    if (!map.has(u)) map.set(u, { url: u, entries: [], source_type: src.type || null });
    map.get(u).entries.push(e.id);
  }
  return [...map.values()].sort((a, b) => a.url.localeCompare(b.url)).map((s) => ({ ...s, entries: s.entries.sort() }));
}

// Line-level diff: lines removed from the baseline and lines added since.
function diffLines(before, after) {
  const b = new Set(before.map((l) => l.toLowerCase())), a = new Set(after.map((l) => l.toLowerCase()));
  return { removed: before.filter((l) => !a.has(l.toLowerCase())), added: after.filter((l) => !b.has(l.toLowerCase())) };
}

// Classify one URL. base: baseline record or undefined. cur: current record.
function classify(base, cur) {
  if (cur.outcome === 'broken') return 'newly_broken_404';
  if (cur.outcome !== 'ok' || cur.content_error) return 'unreachable';
  if (!base) return 'new_url';
  if (base.outcome !== 'ok' || !base.policy_hash) return 'baseline_missing';
  // The page yields policy lines now but the baseline had none (or the reverse): the hashes are not comparable.
  if ((base.hash_basis || 'policy_lines') !== (cur.hash_basis || 'policy_lines')) {
    const d = diffLines(base.policy_lines || [], cur.policy_lines || []);
    return d.added.length || d.removed.length ? 'changed' : 'unchanged';
  }
  if (base.policy_hash === cur.policy_hash) return 'unchanged';
  // Same lines in a different order (accordions, rotating blocks) are not a policy change.
  const d = diffLines(base.policy_lines || [], cur.policy_lines || []);
  return d.added.length || d.removed.length ? 'changed' : 'unchanged';
}

function compare(baseline, current) {
  const results = [];
  const urls = new Set([...Object.keys(baseline.sources || {}), ...Object.keys(current.sources || {})]);
  for (const url of [...urls].sort()) {
    const base = (baseline.sources || {})[url], cur = (current.sources || {})[url];
    if (!cur) { results.push({ url, entries: base.entries, status: 'removed_from_registry' }); continue; }
    const status = classify(base, cur);
    const r = { url, entries: cur.entries, status, http_status: cur.http_status ?? null, outcome: cur.outcome };
    if (cur.error || cur.content_error) r.error = cur.error || cur.content_error;
    if (status === 'changed') { r.diff = diffLines(base.policy_lines || [], cur.policy_lines || []); r.baseline_hash = base.policy_hash; r.current_hash = cur.policy_hash; }
    if (status === 'newly_broken_404' && base && base.outcome !== 'broken') r.newly = true;
    if (status === 'newly_broken_404' && base && base.outcome === 'broken') r.note = 'already broken in the baseline';
    results.push(r);
  }
  const counts = {};
  for (const r of results) counts[r.status] = (counts[r.status] || 0) + 1;
  return { results, counts };
}

function markdownReport(report) {
  const L = [];
  L.push('# OpenPlaceRules source change report', '');
  L.push(`Checked ${report.checked_at} against baseline from ${report.baseline_captured_at}.`, '');
  L.push('| Status | URLs |', '|---|---|');
  for (const [k, v] of Object.entries(report.counts).sort()) L.push(`| ${k} | ${v} |`);
  L.push('');
  const section = (title, st, fmt) => {
    const rows = report.results.filter((r) => r.status === st);
    if (!rows.length) return;
    L.push(`## ${title} (${rows.length})`, '');
    for (const r of rows) fmt(r);
    L.push('');
  };
  section('Changed policy text', 'changed', (r) => {
    L.push(`### ${r.url}`, `Entries: ${r.entries.join(', ')}`, '');
    for (const l of r.diff.removed) L.push(`- - ${l}`);
    for (const l of r.diff.added) L.push(`- + ${l}`);
    L.push('');
  });
  section('Newly broken (404/410)', 'newly_broken_404', (r) => L.push(`- ${r.url} (HTTP ${r.http_status}${r.note ? ', ' + r.note : ''}): ${r.entries.join(', ')}`));
  section('Unreachable (not a policy change)', 'unreachable', (r) => L.push(`- ${r.url} (${r.outcome}${r.http_status ? ' ' + r.http_status : ''}${r.error ? ', ' + r.error : ''}): ${r.entries.join(', ')}`));
  section('New URLs not in the baseline', 'new_url', (r) => L.push(`- ${r.url}: ${r.entries.join(', ')}`));
  section('No usable baseline capture', 'baseline_missing', (r) => L.push(`- ${r.url}: ${r.entries.join(', ')}`));
  return L.join('\n') + '\n';
}

module.exports = { VERSION, sampleLines, KEYWORDS, htmlToLines, toLines, stripNoise, policyLines, hashLines, extract, fetchOutcome, collectSources, diffLines, classify, compare, markdownReport, isChallenge };
