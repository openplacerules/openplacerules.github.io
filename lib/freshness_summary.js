// Data-freshness numbers for the site, computed only from data the registry already has:
//   - each entry's `retrieved` date (the day its public source was last read),
//   - the entry dates `expires` / `effective_from` / `status`,
//   - data/freshness-last.json, the summary the weekly source-link check writes (null when there is none).
// Nothing here is estimated. "Last read" is when the source page was read, not a legal review.
'use strict';
const F = require('./freshness');

const day = (s) => (/^\d{4}-\d{2}-\d{2}/.test(String(s || '')) ? String(s).slice(0, 10) : null);
const daysBetween = (a, b) => Math.round((Date.parse(b + 'T00:00:00Z') - Date.parse(a + 'T00:00:00Z')) / 864e5);

function summarize(entries, { generated, today, lastRun } = {}) {
  const t = day(today) || day(new Date().toISOString());
  const dates = entries.map((e) => day(e.retrieved)).filter(Boolean).sort();
  const buckets = { within_7_days: 0, within_30_days: 0, older: 0, no_date: entries.length - dates.length };
  for (const d of dates) { const n = daysBetween(d, t); if (n <= 7) buckets.within_7_days++; else if (n <= 30) buckets.within_30_days++; else buckets.older++; }
  const now = new Date(t + 'T12:00:00Z');
  let review_due = 0, expired = 0, starts_soon = 0;
  for (const e of entries) {
    const ps = F.staleProblems(e, now);
    if (ps.some((p) => p.kind === 'review')) review_due++;
    if (ps.some((p) => p.kind === 'expired')) expired++;
    if (e.status === 'starts_soon') starts_soon++;
  }
  const lr = lastRun && lastRun.run_at ? {
    run_at: lastRun.run_at, date: day(lastRun.run_at), run_url: lastRun.run_url || null,
    entries_checked: lastRun.entries_checked ?? null, source_urls_checked: lastRun.source_urls_checked ?? null,
    ok: lastRun.ok ?? null, blocked: lastRun.blocked ?? null, dead: lastRun.dead ?? null, entries_with_problems: lastRun.entries_with_problems ?? null,
  } : null;
  return {
    data_updated: day(generated) || t, as_of: t, entries: entries.length,
    source_last_read: { oldest: dates[0] || null, newest: dates[dates.length - 1] || null, ...buckets },
    review_due, expired, starts_soon, review_after_days: F.REVIEW_DAYS, last_link_check: lr,
  };
}

// The "checked <date>" line on a place page: the entry's own date, and the age at build time.
function ageWords(retrieved, today) {
  const d = day(retrieved), t = day(today);
  if (!d || !t) return '';
  const n = daysBetween(d, t);
  if (n <= 0) return 'today';
  if (n === 1) return '1 day ago';
  return n + ' days ago';
}

module.exports = { summarize, ageWords, daysBetween, day };
