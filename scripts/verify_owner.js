#!/usr/bin/env node
// Self-serve owner verification (/verify/, SPEC §7.3, .github/workflows/verify-owner.yml).
//
//   node scripts/verify_owner.js --id <entry-id> --domain <domain>   check one request (issue form or manual run)
//   node scripts/verify_owner.js --issue-json issue.json               same, reading the issue form fields
//   node scripts/verify_owner.js --scan                                re-check every verified entry and look
//                                                                      for new proofs on official domains
// Options: --data-dir data  --result-file out.json  --dry-run
//
// Writes data/owner/<domain>.json records of kind "entry-verification". The
// workflow commits them; lib/registry.js applies them to the entries. No names,
// emails or GitHub usernames are stored.
'use strict';
const fs = require('fs');
const path = require('path');
const V = require('../lib/owner_verify');
const C = require('../lib/owner_check');

const MISSES_TO_LAPSE = 2; // two definite misses in a row (not timeouts) before an entry is downgraded
const KIND = 'entry-verification';
const today = (now) => now.toISOString().slice(0, 10);

function loadSeed(dataDir) { return JSON.parse(fs.readFileSync(path.join(dataDir, 'seed.json'), 'utf8')); }
function recPath(dataDir, domain) { return path.join(dataDir, 'owner', domain + '.json'); }
function readRec(dataDir, domain) {
  try { const r = JSON.parse(fs.readFileSync(recPath(dataDir, domain), 'utf8')); return r.kind === KIND ? r : null; } catch { return null; }
}
function listRecs(dataDir) {
  const d = path.join(dataDir, 'owner');
  if (!fs.existsSync(d)) return [];
  return fs.readdirSync(d).filter((f) => f.endsWith('.json')).map((f) => { try { return JSON.parse(fs.readFileSync(path.join(d, f), 'utf8')); } catch { return null; } }).filter((r) => r && r.kind === KIND);
}
function writeRec(dataDir, rec) {
  const p = recPath(dataDir, rec.domain);
  if (fs.existsSync(p) && !readRec(dataDir, rec.domain)) throw new Error(`${p} is an owner rules file from the claim flow; not overwriting it`);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  const ordered = { kind: KIND, domain: rec.domain, note: 'Written by scripts/verify_owner.js. Do not edit by hand.', entries: rec.entries, owner_rules: rec.owner_rules || null };
  fs.writeFileSync(p + '.tmp', JSON.stringify(ordered, null, 2) + '\n');
  fs.renameSync(p + '.tmp', p);
}

// Owner rules are applied only when the well-known file proves exactly one entry
// and is a valid place-rules/0.1 document.
function rulesFor(check, id, now) {
  const wkIds = [...new Set(check.proofs.filter((p) => p.method === 'well-known').map((p) => p.id))];
  if (!check.rules || wkIds.length !== 1 || wkIds[0] !== id) return null;
  return { for: id, url: check.rules_url, fetched_at: now.toISOString(), doc: check.rules };
}

// Apply one domain check to a record (new or existing). Returns change notes.
function applyCheck(rec, check, ids, now) {
  const notes = [];
  for (const id of ids) {
    const method = C.proves(check, id, rec.domain);
    const cur = rec.entries[id];
    if (method) {
      if (!cur || cur.status !== 'verified') notes.push(`${id}: verified via ${method}`);
      rec.entries[id] = { status: 'verified', method, verified_at: cur && cur.status === 'verified' ? cur.verified_at : today(now), last_checked: today(now), misses: 0, lapsed_at: null, note: null };
      const r = rulesFor(check, id, now);
      if (r) rec.owner_rules = r; else if (rec.owner_rules && rec.owner_rules.for === id) rec.owner_rules = null;
    } else if (cur && cur.status === 'verified') {
      if (!check.definite) { notes.push(`${id}: check inconclusive (${check.wellKnown.detail}; DNS ${check.dns.apex}/${check.dns.sub}), kept`); continue; }
      cur.misses = (cur.misses || 0) + 1;
      if (cur.misses >= MISSES_TO_LAPSE) {
        Object.assign(cur, { status: 'lapsed', lapsed_at: today(now), last_checked: today(now),
          note: `Owner verification lapsed on ${today(now)}: the proof was no longer found at ${rec.domain} on ${MISSES_TO_LAPSE} checks in a row (${check.wellKnown.detail}; no matching DNS TXT record). The entry is shown as reported again.` });
        if (rec.owner_rules && rec.owner_rules.for === id) rec.owner_rules = null;
        notes.push(`${id}: LAPSED`);
      } else notes.push(`${id}: proof missing (${cur.misses}/${MISSES_TO_LAPSE})`);
    }
  }
  return notes;
}

function explain(check) {
  return `- well-known: ${check.wellKnown.url} → ${check.wellKnown.detail || check.wellKnown.state}\n- DNS TXT: ${check.domain} → ${check.dns.apex}, _openplacerules.${check.domain} → ${check.dns.sub}`;
}

async function single({ dataDir, id, domain, opts = {}, now = new Date(), dryRun = false }) {
  const seed = loadSeed(dataDir);
  const e = seed.entries.find((x) => x.id === String(id || '').trim());
  if (!e) return { ok: false, status: 'needs-info', comment: `There is no registry entry with the id \`${id}\`. Copy the id from the place page (the part after /p/), or pick the place on https://openplacerules.org/verify/.` };
  const m = V.matchDomain(domain, e);
  if (!m.ok) return { ok: false, status: 'needs-info', id: e.id, comment: `\`${domain}\` cannot verify **${e.name}**. ${m.reason} See the matching rule on https://openplacerules.org/verify/.` };
  const d = m.domain, tok = V.token(e.id, d);
  const check = await C.checkDomain(d, opts);
  const rec = readRec(dataDir, d) || { domain: d, entries: {}, owner_rules: null };
  const notes = applyCheck(rec, check, [e.id], now);
  const method = C.proves(check, e.id, d);
  if (!method) {
    return { ok: false, status: 'needs-info', id: e.id, domain: d, check,
      comment: `No proof for **${e.name}** was found on \`${d}\` yet. We looked for the token \`${tok}\`:\n\n${explain(check)}\n\nPublish one of these, then edit this issue (or wait for the daily check):\n\n- \`https://${d}/.well-known/place-rules.json\` containing \`{"openplacerules": {"id": "${e.id}", "token": "${tok}"}}\`\n- a DNS TXT record at \`${d}\` or \`_openplacerules.${d}\` with the value \`openplacerules-verify=${e.id}:${tok}\`` };
  }
  if (!dryRun) writeRec(dataDir, rec);
  const v = rec.entries[e.id];
  return { ok: true, status: 'verified', id: e.id, domain: d, method, verified_at: v.verified_at, notes, owner_rules: !!(rec.owner_rules && rec.owner_rules.for === e.id),
    file: path.join('data', 'owner', d + '.json'),
    comment: `Verified: \`${d}\` published the proof for **${e.name}** (\`${e.id}\`) via **${method}**. The entry now shows "verified by owner" with the date ${v.verified_at}, after the site rebuilds (a few minutes).${rec.owner_rules && rec.owner_rules.for === e.id ? ' Your file is also a valid place-rules document, so its rules now replace the reported ones.' : check.rules_errors.length ? ' Your file has rules, but they are not a valid place-rules/0.1 document, so the reported rules stay: ' + check.rules_errors.join('; ') : ''}\n\nKeep the proof in place: a daily check re-verifies it, and the entry goes back to "listed" if the proof is gone on two checks in a row.\n\n_Informational, not legal advice._` };
}

// Pool with a small concurrency; each domain is checked once.
async function pool(items, n, fn) {
  const out = []; let i = 0;
  await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => { while (i < items.length) { const k = i++; out[k] = await fn(items[k]); } }));
  return out;
}

async function scan({ dataDir, opts = {}, now = new Date(), dryRun = false, discover = true, concurrency = 6 }) {
  const seed = loadSeed(dataDir);
  const byId = new Map(seed.entries.map((e) => [e.id, e]));
  const recs = new Map(listRecs(dataDir).map((r) => [r.domain, r]));
  // candidate domains: existing records + (discovery) every official host and its registrable domain
  const cand = new Map(); // domain -> Set(ids)
  const addC = (d, id) => { if (!cand.has(d)) cand.set(d, new Set()); if (id) cand.get(d).add(id); };
  for (const r of recs.values()) { addC(r.domain); for (const id of Object.keys(r.entries)) addC(r.domain, id); }
  if (discover) for (const e of seed.entries) for (const h of V.officialHosts(e)) for (const d of [h, V.registrable(h)]) if (d && V.matchDomain(d, e).ok) addC(d, e.id);
  const domains = [...cand.keys()].sort();
  const log = [], changed = [];
  await pool(domains, concurrency, async (d) => {
    const check = await C.checkDomain(d, opts);
    const existing = recs.get(d);
    // ids to evaluate: those already recorded, plus proofs naming an entry this domain may verify
    const ids = new Set(existing ? Object.keys(existing.entries) : []);
    for (const p of check.proofs) { const e = byId.get(p.id); if (e && V.matchDomain(d, e).ok) ids.add(p.id); }
    if (!ids.size) return;
    const rec = existing || { domain: d, entries: {}, owner_rules: null };
    const before = JSON.stringify(rec);
    const notes = applyCheck(rec, check, [...ids].filter((id) => byId.has(id) || rec.entries[id]), now);
    if (!Object.keys(rec.entries).length) return;
    log.push(...notes.map((n) => `${d}: ${n}`));
    if (JSON.stringify(rec) !== before) { changed.push(d); if (!dryRun) writeRec(dataDir, rec); }
  });
  return { ok: true, status: 'scanned', domains: domains.length, changed: changed.sort(), log: log.sort() };
}

// Issue form body: "### Entry id\n\n<id>\n\n### Your domain\n\n<domain>"
function parseIssue(body) {
  const get = (label) => { const m = new RegExp('###\\s*' + label + '[^\\n]*\\n+([^\\n#][^\\n]*)', 'i').exec(String(body || '')); return m ? m[1].trim().replace(/^`|`$/g, '') : ''; };
  return { id: get('Entry id'), domain: get('Your domain') };
}

function args(argv) {
  const a = { dataDir: path.join(__dirname, '..', 'data') };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i], nx = () => argv[++i];
    if (k === '--id') a.id = nx(); else if (k === '--domain') a.domain = nx();
    else if (k === '--issue-json') Object.assign(a, parseIssue(JSON.parse(fs.readFileSync(nx(), 'utf8')).body));
    else if (k === '--scan') a.scan = true; else if (k === '--no-discover') a.discover = false;
    else if (k === '--data-dir') a.dataDir = path.resolve(nx()); else if (k === '--result-file') a.resultFile = nx();
    else if (k === '--dry-run') a.dryRun = true; else throw new Error('unknown argument ' + k);
  }
  return a;
}

async function main() {
  const a = args(process.argv.slice(2));
  const r = a.scan ? await scan({ dataDir: a.dataDir, dryRun: a.dryRun, discover: a.discover !== false })
    : (a.id && a.domain) ? await single({ dataDir: a.dataDir, id: a.id, domain: a.domain, dryRun: a.dryRun })
    : { ok: false, status: 'needs-info', comment: 'Please fill in both the entry id and your domain. The easiest way is https://openplacerules.org/verify/.' };
  const { check, ...out } = r;
  if (a.resultFile) fs.writeFileSync(a.resultFile, JSON.stringify(out, null, 2) + '\n');
  console.log(r.status === 'scanned' ? `owner scan: ${r.domains} domains, ${r.changed.length} records changed\n${r.log.join('\n')}` : `${r.status}: ${r.comment}`);
  if (process.env.GITHUB_STEP_SUMMARY && r.status === 'scanned') fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `## Owner verification scan\n\n- Domains checked: ${r.domains}\n- Records changed: ${r.changed.join(', ') || 'none'}\n${r.log.map((l) => '  - ' + l).join('\n')}\n`);
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { single, scan, applyCheck, parseIssue, listRecs, KIND, MISSES_TO_LAPSE };
