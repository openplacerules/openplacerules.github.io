#!/usr/bin/env node
// Official-source policy change detector.
//   node scripts/watch-sources.js --init      capture the baseline -> data/source-snapshots/baseline.json
//   node scripts/watch-sources.js             check every source against the baseline and write
//                                             data/source-snapshots/report.json and report.md
//   node scripts/watch-sources.js --accept    check, then move the baseline forward for URLs that were read ok
// Options: --limit N (first N URLs), --concurrency N (default 12), --timeout MS (default 10000),
//          --baseline FILE, --out DIR (report directory), --all-sources (include secondary sources too).
// Polite: bounded concurrency, one request at a time per host, a hard timeout per request, a size cap.
// Exit code: 0 ok, 2 when the check found changed or newly broken sources (so a routine can react).
'use strict';
const fs = require('fs');
const path = require('path');
const W = require('../lib/source_watch');

const root = path.join(__dirname, '..');
const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 && args[i + 1] != null ? args[i + 1] : d; };
const SNAP_DIR = path.join(root, 'data', 'source-snapshots');
const BASELINE = path.resolve(opt('--baseline', path.join(SNAP_DIR, 'baseline.json')));
const OUT_DIR = path.resolve(opt('--out', SNAP_DIR));
const CONCURRENCY = Math.max(1, +opt('--concurrency', process.env.CONCURRENCY || 12));
const TIMEOUT_MS = Math.max(1000, +opt('--timeout', process.env.TIMEOUT_MS || 10000));
const LIMIT = +opt('--limit', 0);
const MAX_BYTES = 15 * 1024 * 1024;
const UA = 'Mozilla/5.0 (compatible; OpenPlaceRules-source-watch/1.0; +https://openplacerules.org/) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';
const now = () => new Date().toISOString().replace(/\.\d+Z$/, 'Z');

if (flag('--help') || flag('-h')) {
  console.log(fs.readFileSync(__filename, 'utf8').split('\n').filter((l) => l.startsWith('//')).map((l) => l.slice(3)).join('\n'));
  process.exit(0);
}

async function readBody(res) {
  if (!res.body) return Buffer.alloc(0);
  const chunks = []; let size = 0;
  for await (const c of res.body) { chunks.push(c); size += c.length; if (size > MAX_BYTES) break; }
  return Buffer.concat(chunks);
}

// One retry for connection resets and timeouts (often transient), never for HTTP answers.
async function fetchOne(url) {
  const first = await fetchOnce(url);
  if (first.outcome === 'error' || first.outcome === 'timeout') { await new Promise((r) => setTimeout(r, 1500)); return fetchOnce(url); }
  return first;
}

async function fetchOnce(url) {
  const rec = await fetchRaw(url);
  // A PDF link that answers with an HTML error page (for example a CDN 403 page) is blocked, not the document.
  if (rec.outcome === 'ok' && rec._html_error) { rec.outcome = rec._html_error; rec.content_error = 'the server returned an HTML error page instead of the document'; }
  delete rec._html_error;
  return rec;
}

async function fetchRaw(url) {
  const at = now();
  try {
    const res = await fetch(url, { redirect: 'follow', headers: { 'user-agent': UA, accept: 'text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8', 'accept-language': 'en' }, signal: AbortSignal.timeout(TIMEOUT_MS) });
    const outcome = W.fetchOutcome({ status: res.status });
    const rec = { http_status: res.status, outcome, fetched_at: at };
    if (res.url && res.url !== url) rec.final_url = res.url;
    if (outcome !== 'ok') { if (res.body) res.body.cancel().catch(() => {}); return rec; }
    const buf = await readBody(res);
    if (buf.length > MAX_BYTES) { rec.content_error = 'document larger than 15 MB, not fingerprinted'; return rec; }
    const ct = res.headers.get('content-type') || '';
    const ex = W.extract(buf, ct);
    if (/pdf/i.test(ct) && ex.kind && ex.kind !== 'pdf') {
      const t = buf.subarray(0, 4000).toString('utf8');
      if (/403|request blocked|could not be satisfied|access denied/i.test(t)) rec._html_error = 'blocked';
    }
    rec.kind = ex.kind || null;
    if (ex.error) { rec.content_error = ex.error; return rec; }
    rec.policy_lines = ex.lines;
    rec.hash_basis = ex.basis;
    rec.policy_hash = ex.page_hash || W.hashLines(ex.lines);
    return rec;
  } catch (e) {
    const c = e.cause && (e.cause.code || e.cause.message);
    const msg = String(e.name === 'TimeoutError' || e.name === 'AbortError' ? 'timeout' : (c || e.message || e)).slice(0, 80);
    return { http_status: null, outcome: W.fetchOutcome({ error: msg }), error: msg, fetched_at: at };
  }
}

// Bounded concurrency, at most one request in flight per host.
async function fetchAll(sources) {
  const out = new Array(sources.length);
  const busyHosts = new Set();
  const pending = sources.map((s, i) => i);
  let active = 0;
  return new Promise((resolve) => {
    const pump = () => {
      if (!pending.length && active === 0) return resolve(out);
      for (let k = 0; k < pending.length && active < CONCURRENCY;) {
        const i = pending[k];
        let host; try { host = new URL(sources[i].url).host; } catch { host = sources[i].url; }
        if (busyHosts.has(host)) { k++; continue; }
        pending.splice(k, 1); busyHosts.add(host); active++;
        fetchOne(sources[i].url).then((r) => { out[i] = r; }).catch((e) => { out[i] = { http_status: null, outcome: 'error', error: String(e.message || e).slice(0, 80), fetched_at: now() }; })
          .finally(() => { busyHosts.delete(host); active--; pump(); });
      }
    };
    pump();
  });
}

function statsOf(records) {
  const s = { total: records.length, ok: 0, ok_with_policy_lines: 0, ok_without_policy_lines: 0, broken_404_410: 0, blocked_403_429_5xx: 0, timeout: 0, network_error: 0, bot_wall_or_empty: 0 };
  for (const r of records) {
    if (r.outcome === 'ok' && !r.content_error) { s.ok++; if ((r.policy_lines || []).length) s.ok_with_policy_lines++; else s.ok_without_policy_lines++; }
    else if (r.outcome === 'ok') s.bot_wall_or_empty++;
    else if (r.outcome === 'broken') s.broken_404_410++;
    else if (r.outcome === 'blocked') s.blocked_403_429_5xx++;
    else if (r.outcome === 'timeout') s.timeout++;
    else s.network_error++;
  }
  return s;
}

async function main() {
  const seed = JSON.parse(fs.readFileSync(path.join(root, 'data', 'seed.json'), 'utf8'));
  let sources = W.collectSources(seed.entries, { officialOnly: !flag('--all-sources') });
  if (LIMIT > 0) sources = sources.slice(0, LIMIT);
  const t0 = Date.now();
  console.error(`Fetching ${sources.length} distinct source URLs (concurrency ${CONCURRENCY}, timeout ${TIMEOUT_MS} ms)...`);
  const recs = await fetchAll(sources);
  const current = { sources: {} };
  sources.forEach((s, i) => { current.sources[s.url] = Object.assign({ entries: s.entries }, recs[i]); });
  const stats = statsOf(recs);
  const secs = Math.round((Date.now() - t0) / 100) / 10;

  if (flag('--init')) {
    const baseline = {
      detector: 'scripts/watch-sources.js', version: W.VERSION, captured_at: now(),
      note: 'Baseline of policy-relevant text on each official source URL. Compare with: node scripts/watch-sources.js. policy_lines are short excerpts kept only to show what changed; each entry links its source.',
      seed_generated: seed.generated || null, stats: Object.assign({ seconds: secs }, stats), sources: current.sources,
    };
    fs.mkdirSync(path.dirname(BASELINE), { recursive: true });
    fs.writeFileSync(BASELINE, JSON.stringify(baseline, null, 1) + '\n');
    console.log(JSON.stringify({ mode: 'init', baseline: path.relative(root, BASELINE), seconds: secs, ...stats }, null, 2));
    return;
  }

  if (!fs.existsSync(BASELINE)) { console.error(`No baseline at ${BASELINE}; run with --init first.`); process.exit(1); }
  const baseline = JSON.parse(fs.readFileSync(BASELINE, 'utf8'));
  if (LIMIT > 0) { // compare only the URLs checked
    const keep = new Set(sources.map((s) => s.url));
    baseline.sources = Object.fromEntries(Object.entries(baseline.sources).filter(([u]) => keep.has(u)));
  }
  // Keep the entry lists current: entries may have been added or re-pointed since the baseline.
  const { results, counts } = W.compare(baseline, current);
  const report = { detector: 'scripts/watch-sources.js', checked_at: now(), baseline_captured_at: baseline.captured_at, seconds: secs, fetch_stats: stats, counts, results };
  fs.mkdirSync(OUT_DIR, { recursive: true });
  fs.writeFileSync(path.join(OUT_DIR, 'report.json'), JSON.stringify(report, null, 1) + '\n');
  fs.writeFileSync(path.join(OUT_DIR, 'report.md'), W.markdownReport(report));
  if (flag('--accept')) {
    for (const [u, r] of Object.entries(current.sources)) if (r.outcome === 'ok' && !r.content_error) baseline.sources[u] = r;
    baseline.captured_at = now();
    fs.writeFileSync(BASELINE, JSON.stringify(baseline, null, 1) + '\n');
  }
  console.log(JSON.stringify({ mode: 'check', seconds: secs, fetch_stats: stats, counts, report: path.relative(root, path.join(OUT_DIR, 'report.md')) }, null, 2));
  if ((counts.changed || 0) + (counts.newly_broken_404 || 0) > 0) process.exitCode = 2;
}

main().catch((e) => { console.error(e); process.exit(1); });
