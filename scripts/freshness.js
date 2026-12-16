#!/usr/bin/env node
// Weekly freshness check (.github/workflows/freshness.yml).
//  1. Check every source URL: HEAD, then GET when HEAD is not ok. Each check retries,
//     runs at most CONCURRENCY at once, and makes one request at a time per host.
//  2. Re-check failures after a pause. A link is dead only after two consecutive failures.
//     Timeouts and connection resets count as blocked (runner-side), never dead.
//  3. Flag entries past their expires date or due for review (lib/freshness.js).
//  4. Sync GitHub issues (label "freshness", one per entry, stable title): create up to
//     MAX_NEW, refresh the ones already open, and close the ones whose entries are fixed.
//  5. Per distinct source URL, record the outcome category (ok / redirect / blocked-bot-wall / dead /
//     timeout), HTTP status and check time in data/freshness-last.json ("links"), with counts by
//     distinct URL and by entry.
//  6. Per distinct source URL, GET the page once and fingerprint its normalized content
//     (lib/source_freshness.js) into data/source-freshness.json: checked_at, valid_until (checked_at +
//     30 days), source_hash, and needs_reread when the fingerprint changed. NO_HASH=1 skips step 6.
//     OUT_DIR=<dir> writes both output files there instead of data/ (for LIMIT test runs).
// Env: GITHUB_TOKEN, GITHUB_REPOSITORY (owner/repo). DRY_RUN=1 prints the plan without touching
// issues. LIMIT=n checks only the first n URLs (for local tests). RECHECK_DELAY_MS sets the pause.
'use strict';
const fs = require('fs');
const path = require('path');
const F = require('../lib/freshness');
const registry = require('../lib/registry');
const SF = require('../lib/source_freshness');

const UA = 'OpenPlaceRules-freshness/1.0 (+https://openplacerules.org/; weekly source-link check)';
const CONCURRENCY = +(process.env.CONCURRENCY || 6);
const TIMEOUT_MS = 20000;
const RETRIES = 2;
const RECHECK_DELAY_MS = +(process.env.RECHECK_DELAY_MS || 90000);
const DRY = process.env.DRY_RUN === '1';
const REPO = process.env.GITHUB_REPOSITORY || 'openplacerules/openplacerules.github.io';
const TOKEN = process.env.GITHUB_TOKEN || '';
const RUN_URL = process.env.GITHUB_RUN_ID ? `${process.env.GITHUB_SERVER_URL || 'https://github.com'}/${REPO}/actions/runs/${process.env.GITHUB_RUN_ID}` : '';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function once(url, method) {
  try {
    const res = await fetch(url, { method, redirect: 'follow', headers: { 'user-agent': UA, accept: 'text/html,application/pdf,*/*;q=0.8' }, signal: AbortSignal.timeout(TIMEOUT_MS) });
    if (res.body) res.body.cancel().catch(() => {});
    return { status: res.status, method, final: res.url, at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') };
  } catch (e) {
    const c = e.cause && (e.cause.code || e.cause.message);
    return { error: String(c || e.name || e.message).slice(0, 80), method, at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') };
  }
}

async function checkUrl(url) {
  let last;
  for (let a = 0; a <= RETRIES; a++) {
    if (a) await sleep(2000 * a);
    const head = await once(url, 'HEAD');
    last = F.needsGetFallback(head) ? await once(url, 'GET') : head;
    const c = F.classify(last);
    if (c === 'ok') return last;
    if (c === 'blocked' && a >= 1) return last; // bot walls rarely clear on retry
  }
  return last;
}

// Pool with per-host serialisation.
async function checkAll(urls) {
  const out = new Map(), busy = new Set(), queue = [...urls];
  const host = (u) => { try { return new URL(u).host; } catch { return u; } };
  async function worker() {
    while (queue.length) {
      const i = queue.findIndex((u) => !busy.has(host(u)));
      if (i < 0) { await sleep(200); continue; }
      const u = queue.splice(i, 1)[0], h = host(u);
      busy.add(h);
      try { out.set(u, await checkUrl(u)); } finally { busy.delete(h); }
      await sleep(250);
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, worker));
  return out;
}

// GET the body once for the fingerprint. Only for links that answered ok (or redirected to an ok page).
async function fetchBody(url) {
  try {
    const res = await fetch(url, { method: 'GET', redirect: 'follow', headers: { 'user-agent': UA, accept: 'text/html,application/pdf,*/*;q=0.8' }, signal: AbortSignal.timeout(TIMEOUT_MS) });
    const at = new Date().toISOString().replace(/\.\d+Z$/, 'Z');
    if (res.status < 200 || res.status >= 400) { if (res.body) res.body.cancel().catch(() => {}); return { status: res.status, final: res.url, at, error: `HTTP ${res.status}` }; }
    const len = +(res.headers.get('content-length') || 0);
    if (len > SF.MAX_BYTES) { if (res.body) res.body.cancel().catch(() => {}); return { status: res.status, final: res.url, at, error: 'too large' }; }
    const buf = Buffer.from(await res.arrayBuffer());
    if (buf.length > SF.MAX_BYTES) return { status: res.status, final: res.url, at, error: 'too large' };
    const fp = SF.fingerprint(buf, res.headers.get('content-type') || '');
    return { status: res.status, final: res.url, at, hash: fp.hash, kind: fp.kind, hash_error: fp.error || null };
  } catch (e) {
    const c = e.cause && (e.cause.code || e.cause.message);
    return { error: String(c || e.name || e.message).slice(0, 80), at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') };
  }
}

// Same pool rules as checkAll: at most CONCURRENCY at once, one request at a time per host.
async function mapPool(urls, fn) {
  const out = new Map(), busy = new Set(), queue = [...urls];
  const host = (u) => { try { return new URL(u).host; } catch { return u; } };
  async function worker() {
    while (queue.length) {
      const i = queue.findIndex((u) => !busy.has(host(u)));
      if (i < 0) { await sleep(200); continue; }
      const u = queue.splice(i, 1)[0], h = host(u);
      busy.add(h);
      try { out.set(u, await fn(u)); } finally { busy.delete(h); }
      await sleep(+(process.env.HOST_DELAY_MS || 250));
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, worker));
  return out;
}

async function gh(method, p, body) {
  const res = await fetch(`https://api.github.com${p}`, {
    method, headers: { authorization: `Bearer ${TOKEN}`, accept: 'application/vnd.github+json', 'x-github-api-version': '2022-11-28', 'user-agent': UA, ...(body ? { 'content-type': 'application/json' } : {}) },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok && res.status !== 422) throw new Error(`${method} ${p}: ${res.status} ${(await res.text()).slice(0, 200)}`);
  return res.status === 204 ? null : res.json();
}

async function openIssues() {
  const all = [];
  for (let page = 1; page < 20; page++) {
    const r = await gh('GET', `/repos/${REPO}/issues?state=open&labels=${F.LABEL}&per_page=100&page=${page}`);
    all.push(...r.filter((i) => !i.pull_request));
    if (r.length < 100) break;
  }
  return all;
}

async function main() {
  const db = registry.loadPublished(path.join(__dirname, '..', 'data'));
  const entries = db.entries;
  let urls = [...new Set(entries.map((e) => e.source && e.source.url).filter(Boolean))];
  if (process.env.LIMIT) urls = urls.slice(0, +process.env.LIMIT);
  const t0 = Date.now();
  console.log(`Checking ${urls.length} source URLs for ${entries.length} entries (concurrency ${CONCURRENCY}, one request per host at a time)...`);
  const pass1 = await checkAll(urls);
  const failed = urls.filter((u) => F.classify(pass1.get(u)) === 'dead');
  console.log(`Pass 1: ${failed.length} failing. Re-checking after ${RECHECK_DELAY_MS / 1000}s...`);
  let pass2 = new Map();
  if (failed.length) { await sleep(RECHECK_DELAY_MS); pass2 = await checkAll(failed); }

  const entriesByUrl = new Map();
  for (const e of entries) { const u = e.source && e.source.url; if (u) entriesByUrl.set(u, (entriesByUrl.get(u) || 0) + 1); }
  const linkRows = F.allLinkRecords(urls, pass1, pass2, entriesByUrl);
  const linkCounts = F.categoryCounts(linkRows);
  const rowByUrl = new Map(linkRows.map((r) => [r.url, r]));
  const dataDir = path.join(__dirname, '..', 'data');
  const outDir = process.env.OUT_DIR ? path.resolve(process.env.OUT_DIR) : dataDir;

  // Step 6: fingerprint reachable sources (one GET each, same politeness rules).
  const prevStore = SF.load(dataDir) || { sources: {} };
  const readDay = new Map();
  for (const e of entries) { const u = e.source && e.source.url; if (u && e.retrieved && (!readDay.has(u) || e.retrieved > readDay.get(u))) readDay.set(u, String(e.retrieved).slice(0, 10)); }
  let bodies = new Map();
  const doHash = process.env.NO_HASH !== '1';
  if (doHash) {
    const reachable = urls.filter((u) => ['ok', 'redirect'].includes(rowByUrl.get(u).outcome));
    console.log(`Fingerprinting ${reachable.length} reachable source pages...`);
    bodies = await mapPool(reachable, fetchBody);
  }
  const sources = { ...(prevStore.sources || {}) };
  const hashTally = { fingerprinted: 0, no_content: 0, changed: 0, fresh: 0, stale: 0, unchecked: 0 };
  if (doHash) for (const u of urls) {
    const row = rowByUrl.get(u);
    const b = bodies.get(u);
    const obs = { url: u, at: (b && b.at) || row.checked_at || new Date().toISOString().replace(/\.\d+Z$/, 'Z'), outcome: row.outcome,
      status: b && b.status != null ? b.status : row.status, error: row.error || (b && !b.hash && b.error) || null,
      final_url: (b && b.final) || row.final_url || null, hash: b ? b.hash : null, kind: b ? b.kind : null, hash_error: b ? (b.hash_error || b.error) : null };
    // The link check said ok but the GET for content failed: record the attempt, keep the last good fingerprint.
    // (link_outcome stays the link check's result, so the per-source file agrees with freshness-last.json.)
    if (b && !b.hash) obs.hash_error = b.hash_error || b.error || 'no content';
    sources[u] = SF.nextRecord(prevStore.sources && prevStore.sources[u], obs, readDay.get(u) || null);
    if (b && b.hash) hashTally.fingerprinted++; else if (b) hashTally.no_content++;
  }
  const nowIso = new Date();
  for (const u of Object.keys(sources)) {
    const r = sources[u];
    if (r.needs_reread) hashTally.changed++;
    else if (!r.checked_at) hashTally.unchecked++;
    else if (r.valid_until && new Date(r.valid_until) < nowIso) hashTally.stale++;
    else hashTally.fresh++;
  }
  const store = { about: 'Per source page: checked_at (last time the page was fetched ok and matched the fingerprint on record), valid_until (checked_at + ttl_days), source_hash (sha256 of the normalized page text), needs_reread (the fingerprint changed; a person should re-read the source). Written by scripts/freshness.js. See SPEC.md, "Registry freshness fields". Informational, not legal advice.',
    ttl_days: SF.TTL_DAYS, run_at: nowIso.toISOString().replace(/\.\d+Z$/, 'Z'), distinct_sources: Object.keys(sources).length, sources: Object.fromEntries(Object.keys(sources).sort().map((k) => [k, sources[k]])) };

  const tally = { ok: 0, blocked: 0, dead: 0 };
  for (const u of urls) tally[F.classify(pass1.get(u)) === 'dead' && pass2.has(u) && F.classify(pass2.get(u)) !== 'dead' ? 'ok' : F.classify(pass1.get(u))]++;
  const now = new Date();
  const problems = new Map(), checkedOk = new Set();
  for (const e of entries) {
    const ps = F.staleProblems(e, now);
    const u = e.source && e.source.url;
    if (u && pass1.has(u)) {
      const lp = F.linkProblem(u, pass1, pass2);
      if (lp) ps.push(lp); else checkedOk.add(e.id);
    }
    if (ps.length) problems.set(e.id, { entry: e, problems: ps });
  }
  const ids = new Set(entries.map((e) => e.id));
  const deadShare = urls.length ? tally.dead / urls.length : 0;
  const lines = [`## Freshness check`, '', `- By distinct source URL: ${F.CATEGORIES.map((k) => k + ' ' + linkCounts.by_url[k]).join(', ')}`, `- By entry: ${F.CATEGORIES.map((k) => k + ' ' + linkCounts.by_entry[k]).join(', ')}`, ...(doHash ? [`- Fingerprints: ${hashTally.fingerprinted} pages fingerprinted, ${hashTally.changed} changed since last read (needs re-read), ${hashTally.fresh} fresh, ${hashTally.stale} stale, ${hashTally.unchecked} not fingerprinted`] : []), `- Source URLs checked: ${urls.length} (ok ${tally.ok}, blocked or timed out (bot walls, runner IP blocks) ${tally.blocked}, dead after two checks ${tally.dead})`, `- Entries with problems: ${problems.size}`, `- Time: ${Math.round((Date.now() - t0) / 1000)}s`];
  for (const [id, p] of problems) lines.push(`  - \`${id}\`: ${p.problems.map((x) => x.kind).join(', ')}`);

  if (deadShare > 0.3) {
    lines.push('', `More than 30% of links failed (${Math.round(deadShare * 100)}%). That usually means a network problem on the runner, so issues were not changed.`);
    finish(lines); process.exitCode = 1; return;
  }
  if (!DRY && (!process.env.LIMIT || process.env.OUT_DIR)) { // the site's freshness summary reads this (lib/freshness_summary.js); the workflow commits it
    const rec = { about: 'Summary of the last weekly source-link check (scripts/freshness.js, .github/workflows/freshness.yml). Written by that script; the workflow commits it. The site shows it as it is.',
      run_at: now.toISOString().replace(/\.\d+Z$/, 'Z'), run_url: RUN_URL || null, entries_checked: entries.length, source_urls_checked: urls.length, ok: tally.ok, blocked: tally.blocked, dead: tally.dead, entries_with_problems: problems.size,
      not_ok_links: F.linkRecords(urls, pass1, pass2),
      categories: { about: 'Per distinct source URL: ok, redirect (answered ok at a different final URL), blocked-bot-wall, dead, timeout. by_entry counts the entries that cite each URL.', ...linkCounts },
      links: linkRows,
      ...(doHash ? { source_fingerprints: hashTally } : {}) };
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'freshness-last.json'), JSON.stringify(rec, null, 2) + '\n');
    if (doHash) fs.writeFileSync(path.join(outDir, SF.FILE), JSON.stringify(store, null, 2) + '\n');
  }
  if (DRY || !TOKEN) { lines.push('', DRY ? 'DRY_RUN: issues not changed.' : 'No GITHUB_TOKEN: issues not changed.'); finish(lines); return; }

  const label = await gh('GET', `/repos/${REPO}/labels/${F.LABEL}`).catch(() => null);
  if (!label || !label.name) await gh('POST', `/repos/${REPO}/labels`, { name: F.LABEL, color: 'C2E0C6', description: 'Dead source link or entry past its expires/review date (weekly check)' });
  const open = await openIssues();
  for (const i of open) { const id = F.idFromIssue(i); if (id && !ids.has(id)) checkedOk.add(id); } // entry removed = fixed
  const pl = F.plan(problems, open, checkedOk);
  const res = { created: [], updated: [], closed: [] };
  for (const c of pl.create) {
    const r = await gh('POST', `/repos/${REPO}/issues`, { title: F.titleFor(c.id), body: F.issueBody(c.id, c.entry, c.problems, undefined, RUN_URL), labels: [F.LABEL] });
    res.created.push(r.html_url);
  }
  for (const u of pl.update) {
    const body = F.issueBody(u.id, u.entry, u.problems, undefined, RUN_URL);
    if (body !== u.issue.body) await gh('PATCH', `/repos/${REPO}/issues/${u.issue.number}`, { body });
    res.updated.push(u.issue.html_url);
  }
  for (const c of pl.close) {
    await gh('POST', `/repos/${REPO}/issues/${c.issue.number}/comments`, { body: `The latest freshness check passed for \`${c.id}\`${ids.has(c.id) ? '' : ' (the entry is no longer in the data)'}. Closing.${RUN_URL ? ' ' + RUN_URL : ''}` });
    await gh('PATCH', `/repos/${REPO}/issues/${c.issue.number}`, { state: 'closed', state_reason: 'completed' });
    res.closed.push(c.issue.html_url);
  }
  lines.push('', `Issues: ${res.created.length} created, ${res.updated.length} still open (refreshed), ${res.closed.length} closed, ${pl.deferred.length} deferred by the cap of ${F.MAX_NEW_ISSUES} new per run.`);
  for (const k of ['created', 'updated', 'closed']) for (const u of res[k]) lines.push(`- ${k}: ${u}`);
  if (pl.deferred.length) lines.push(`- deferred to the next run: ${pl.deferred.join(', ')}`);
  finish(lines);
}

function finish(lines) {
  const s = lines.join('\n') + '\n';
  console.log(s);
  if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, s);
}

main().catch((e) => { console.error(e); process.exit(1); });
