// Freshness checks for registry entries: dead source links and entries past
// their expires/review date. Pure helpers here; the network runner and the
// GitHub issue sync live in scripts/freshness.js (.github/workflows/freshness.yml).
'use strict';

const LABEL = 'freshness';
const REVIEW_DAYS = 365; // a reported entry is due for review a year after it was retrieved
const MAX_NEW_ISSUES = 10;

const titleFor = (id) => `Freshness: ${id}`;
const markerFor = (id) => `<!-- freshness:id=${id} -->`;
const idFromIssue = (issue) => {
  const m = /<!-- freshness:id=([^ ]+) -->/.exec(issue.body || '');
  if (m) return m[1];
  const t = /^Freshness: (\S+)$/.exec(issue.title || '');
  return t ? t[1] : null;
};

// Classify one HTTP result. ok: the page answered. dead: the page is gone or
// the server is failing. blocked: bot protection or rate limiting; we can't
// tell, so it never counts as dead.
// Timeouts and dropped connections usually mean the site blocks or throttles
// the runner's (cloud) IP range, not that the page is gone, so they count as
// blocked. DNS failures, refused connections and certificate errors stay dead.
const RUNNER_SIDE = /timeout|timedout|ETIMEDOUT|ECONNRESET|EPIPE|UND_ERR_SOCKET|other side closed|socket hang up|HTTP\/2|ERR_HTTP2|stream/i;
const isRunnerSide = (err) => RUNNER_SIDE.test(String(err || ''));

function classify(r) {
  if (!r) return 'dead';
  if (r.error) return isRunnerSide(r.error) ? 'blocked' : 'dead';
  const s = r.status;
  if (s >= 200 && s < 400) return 'ok';
  if ([401, 403, 405, 406, 418, 429, 451, 999].includes(s)) return 'blocked';
  if (s === 404 || s === 410 || s >= 500 || s === 400) return 'dead';
  return 'blocked';
}

// HEAD is cheap, but many servers answer HEAD wrongly, so any HEAD that is
// not ok is retried as GET and the GET wins.
const needsGetFallback = (head) => classify(head) !== 'ok';

// Partial dates (YYYY or YYYY-MM) end at the end of that year or month.
function endOf(d) {
  if (!d) return null;
  const s = String(d);
  if (/^\d{4}$/.test(s)) return new Date(Date.UTC(+s + 1, 0, 1) - 1);
  if (/^\d{4}-\d{2}$/.test(s)) { const [y, m] = s.split('-').map(Number); return new Date(Date.UTC(y, m, 1) - 1); }
  if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return new Date(s + 'T23:59:59Z');
  const t = new Date(s);
  return isNaN(t) ? null : t;
}

function staleProblems(e, now = new Date()) {
  const out = [];
  const exp = endOf(e.expires);
  if (exp && exp < now) out.push({ kind: 'expired', detail: `The entry's expires date (${e.expires}) has passed. Check whether the rule was renewed or ended, then update or remove the entry.` });
  const from = endOf(e.effective_from);
  if (e.status === 'starts_soon' && from && from < now) out.push({ kind: 'status', detail: `Status is starts_soon but effective_from (${e.effective_from}) has passed. Confirm the rule is in force and update the status.` });
  if (e.stale) out.push({ kind: 'owner-stale', detail: 'The owner file could not be re-fetched, so the entry is marked stale.' });
  const ret = endOf(e.retrieved);
  if (ret && !(e.verification || '').startsWith('verified') && (now - ret) / 864e5 > REVIEW_DAYS) out.push({ kind: 'review', detail: `The source was last retrieved on ${e.retrieved}, more than ${REVIEW_DAYS} days ago. Re-read the source and update the retrieved date.` });
  return out;
}

// pass1/pass2: Map url -> result of the first check and of the re-check.
// A link is dead only when both consecutive checks fail.
function linkProblem(url, pass1, pass2) {
  const a = classify(pass1.get(url));
  if (a !== 'dead') return null;
  const b2 = pass2.get(url);
  if (!b2 || classify(b2) !== 'dead') return null;
  const r = b2;
  const what = r.error ? `network error (${r.error})` : `HTTP ${r.status}`;
  return { kind: 'dead-link', detail: `The source link ${url} failed two consecutive checks: ${what}. Find the page's new address (or an archived copy) and update source.url.` };
}

// One row per source link that did not come back ok, so two weekly runs can be compared link by link
// (data/freshness-last.json is committed every week, so its git history keeps each run's list).
// Keeps the HTTP status or network error and when the deciding check ran; a link that failed pass 1
// but recovered on pass 2 counts as ok, matching the tally.
function linkRecords(urls, pass1, pass2) {
  const out = [];
  for (const url of [...urls].sort()) {
    const a = pass1.get(url);
    let r = a, outcome = classify(a);
    if (outcome === 'dead' && pass2 && pass2.has(url)) { r = pass2.get(url); outcome = classify(r) === 'dead' ? 'dead' : 'ok'; }
    if (outcome === 'ok') continue;
    out.push({ url, outcome, status: (r && r.status) || null, error: (r && r.error) || null, checked_at: (r && r.at) || null });
  }
  return out;
}

// Decide which issues to create, update and close.
// problems: Map id -> {entry, problems[]}. open: open issues labelled freshness.
// checkedOk: Set of entry ids whose checks completed cleanly this run (safe to close).
function plan(problems, open, checkedOk, cap = MAX_NEW_ISSUES) {
  const byId = new Map();
  for (const i of open) { const id = idFromIssue(i); if (id && !byId.has(id)) byId.set(id, i); }
  const create = [], update = [], close = [], deferred = [];
  for (const [id, p] of [...problems].sort((a, b) => a[0].localeCompare(b[0]))) {
    const ex = byId.get(id);
    if (ex) update.push({ issue: ex, id, ...p });
    else if (create.length < cap) create.push({ id, ...p });
    else deferred.push(id);
  }
  for (const [id, issue] of byId) if (!problems.has(id) && checkedOk.has(id)) close.push({ issue, id });
  return { create, update, close, deferred };
}

function issueBody(id, entry, problems, site = 'https://openplacerules.org', runUrl = '') {
  const lines = [
    markerFor(id),
    `The weekly freshness check found ${problems.length === 1 ? 'a problem' : problems.length + ' problems'} with **${entry ? entry.name : id}** (\`${id}\`).`,
    '',
    ...problems.map((p) => `- **${p.kind}**: ${p.detail}`),
    '',
    entry ? `Entry: ${site}/p/${encodeURIComponent(id)}/ · Source: ${entry.source && entry.source.url ? entry.source.url : 'none'}` : 'The entry is no longer in the data.',
    '',
    'To fix it, edit the entry in `data/seed.json` (or the owner file in `data/owner/`) and open a pull request. This issue closes automatically after a later check passes.',
    runUrl ? `\nLast checked by ${runUrl}` : '',
    '\n_Automated check. Informational only, not legal advice._',
  ];
  return lines.join('\n');
}


// Outcome category of one link check, finer than classify(): ok / redirect / blocked-bot-wall / dead / timeout.
// redirect: answered ok, but the final URL differs from the source URL (ignoring a trailing slash,
// http vs https and a leading www.). timeout: no answer in time or the connection was dropped.
function urlKey(u) {
  try { const x = new URL(u); return x.host.replace(/^www\./, '') + x.pathname.replace(/\/+$/, '') + x.search; } catch { return String(u); }
}
function category(url, r) {
  const c = classify(r);
  if (c === 'dead') return 'dead';
  if (c === 'blocked') return r && r.error && isRunnerSide(r.error) ? 'timeout' : 'blocked-bot-wall';
  if (r && r.final && urlKey(r.final) !== urlKey(url)) return 'redirect';
  return 'ok';
}

const CATEGORIES = ['ok', 'redirect', 'blocked-bot-wall', 'dead', 'timeout'];

// Deciding result of a URL: a link that failed pass 1 as dead is decided by its pass 2 re-check when there was one.
function deciding(url, pass1, pass2) {
  const a = pass1.get(url);
  if (classify(a) === 'dead' && pass2 && pass2.has(url)) return pass2.get(url);
  return a;
}

// One row per distinct source URL, ok ones included: category, HTTP status (or network error) and check time.
// entries: how many registry entries cite this URL.
function allLinkRecords(urls, pass1, pass2, entriesByUrl = new Map()) {
  return [...new Set(urls)].sort().map((url) => {
    const r = deciding(url, pass1, pass2) || {};
    return { url, outcome: category(url, r), status: r.status ?? null, error: r.error || null, checked_at: r.at || null,
      ...(r.final && urlKey(r.final) !== urlKey(url) ? { final_url: r.final } : {}), entries: entriesByUrl.get(url) || 0 };
  });
}

// Counts by distinct source URL and by entry (entries that cite each URL).
function categoryCounts(rows) {
  const by_url = Object.fromEntries(CATEGORIES.map((k) => [k, 0])), by_entry = Object.fromEntries(CATEGORIES.map((k) => [k, 0]));
  for (const r of rows) { by_url[r.outcome] = (by_url[r.outcome] || 0) + 1; by_entry[r.outcome] = (by_entry[r.outcome] || 0) + (r.entries || 0); }
  return { distinct_urls: rows.length, entries: rows.reduce((n, r) => n + (r.entries || 0), 0), by_url, by_entry };
}

module.exports = { category, CATEGORIES, allLinkRecords, categoryCounts, isRunnerSide, LABEL, REVIEW_DAYS, MAX_NEW_ISSUES, titleFor, markerFor, idFromIssue, classify, needsGetFallback, endOf, staleProblems, linkProblem, linkRecords, plan, issueBody };
