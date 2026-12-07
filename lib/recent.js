// Recently added registry entries: added dates, sorted lists, and Atom/RSS/JSON feeds.
// Dates come from data/added-dates.json (scripts/build_added_dates.js), not from seed.json.
'use strict';
const fs = require('fs'), path = require('path');

const LIMIT = 100;
const NOTICE = 'Data is informational, not legal advice.';

function loadDates(dataDir) {
  const f = path.join(dataDir, 'added-dates.json');
  const raw = JSON.parse(fs.readFileSync(f, 'utf8'));
  return raw.dates || {};
}

// Existing dates are never overwritten. Missing current ids get fallbackDate.
function mergeDates(existing, discovered, currentIds, fallbackDate) {
  const dates = Object.assign({}, existing);
  for (const id of Object.keys(discovered)) {
    if (!dates[id]) dates[id] = discovered[id];
  }
  for (const id of currentIds) {
    if (!dates[id]) dates[id] = fallbackDate;
  }
  return dates;
}

function sortDates(dates) {
  const out = {};
  for (const id of Object.keys(dates).sort()) out[id] = dates[id];
  return out;
}

function statusLabel(e) {
  const s = String((e && e.status) || 'in_force');
  if (s === 'in_force_temporary') return 'in force, temporary';
  return s.replace(/_/g, ' ');
}

function jurisdictionOf(e, cname) {
  const raw = cname ? cname(e.country) : (e.country || '');
  const country = String(raw || '').replace(/^the /, '');
  if (e.region && country) return e.region + ', ' + country;
  return e.region || country || '';
}

function newest(entries, dates, opts) {
  const fallback = opts && opts.fallbackDate;
  const limit = (opts && opts.limit != null) ? opts.limit : LIMIT;
  const rows = [];
  for (const e of entries) {
    const added_at = (dates && dates[e.id]) || fallback;
    if (!added_at) continue;
    rows.push({ e, added_at });
  }
  rows.sort((a, b) => b.added_at.localeCompare(a.added_at) || a.e.id.localeCompare(b.e.id));
  return rows.slice(0, limit);
}

function xml(s) {
  return String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function atomDate(d) {
  const s = String(d || '');
  if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return s + 'T00:00:00Z';
  const t = new Date(s);
  return Number.isNaN(t.getTime()) ? s : t.toISOString().replace(/\.\d{3}Z$/, 'Z');
}

function rfc822(d) {
  return new Date(atomDate(d)).toUTCString().replace('GMT', '+0000');
}

function itemSummary(row, cname) {
  const e = row.e;
  const bits = [e.summary || '', statusLabel(e), jurisdictionOf(e, cname)].filter(Boolean);
  return bits[0] + (bits.length > 1 ? ' (' + bits.slice(1).join(' · ') + ')' : '');
}

function feedUpdated(rows, fallback) {
  let max = fallback || '';
  for (const r of rows) if (r.added_at && r.added_at > max) max = r.added_at;
  return atomDate(max || '1970-01-01');
}

function atom(rows, opts) {
  const site = opts.site.replace(/\/$/, '');
  const pageUrl = opts.pageUrl || (site + '/recent/');
  const feedUrl = opts.feedUrl || (site + '/feed.xml');
  const updated = opts.updated ? atomDate(opts.updated) : feedUpdated(rows, null);
  const cname = opts.cname;
  const entries = rows.map((row) => {
    const e = row.e;
    const url = site + '/p/' + e.id + '/';
    const src = e.source && e.source.url;
    return `<entry><title>${xml(e.name)}</title>`
      + `<link href="${xml(url)}"/>`
      + (src ? `<link rel="related" href="${xml(src)}"/>` : '')
      + `<id>${xml(url)}</id>`
      + `<updated>${atomDate(row.added_at)}</updated>`
      + `<summary>${xml(itemSummary(row, cname) + ' ' + NOTICE)}</summary></entry>`;
  });
  return `<?xml version="1.0" encoding="utf-8"?>\n`
    + `<feed xmlns="http://www.w3.org/2005/Atom">`
    + `<title>OpenPlaceRules: recently added</title>`
    + `<link href="${xml(pageUrl)}"/>`
    + `<link rel="self" href="${xml(feedUrl)}"/>`
    + `<id>${xml(feedUrl)}</id>`
    + `<updated>${updated}</updated>`
    + `<subtitle>${xml('Newest source-linked place rules, by the date each entry was added to the registry. ' + NOTICE)}</subtitle>`
    + `<author><name>OpenPlaceRules</name></author>\n`
    + entries.join('\n')
    + `\n</feed>\n`;
}

function rss(rows, opts) {
  const site = opts.site.replace(/\/$/, '');
  const pageUrl = opts.pageUrl || (site + '/recent/');
  const feedUrl = opts.feedUrl || (site + '/rss.xml');
  const updated = opts.updated ? rfc822(opts.updated) : rfc822(feedUpdated(rows, '1970-01-01').slice(0, 10));
  const cname = opts.cname;
  const items = rows.map((row) => {
    const e = row.e;
    const url = site + '/p/' + e.id + '/';
    const src = e.source && e.source.url;
    const pub = (e.source && e.source.publisher) || src || '';
    return `<item><title>${xml(e.name)}</title>`
      + `<link>${xml(url)}</link>`
      + `<guid isPermaLink="true">${xml(url)}</guid>`
      + `<pubDate>${rfc822(row.added_at)}</pubDate>`
      + `<description>${xml(itemSummary(row, cname) + ' ' + NOTICE)}</description>`
      + (src ? `<source url="${xml(src)}">${xml(pub)}</source>` : '')
      + `</item>`;
  });
  return `<?xml version="1.0" encoding="utf-8"?>\n`
    + `<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n`
    + `<channel><title>OpenPlaceRules: recently added</title>`
    + `<link>${xml(pageUrl)}</link>`
    + `<description>${xml('Newest source-linked place rules, by the date each entry was added to the registry. ' + NOTICE)}</description>`
    + `<atom:link rel="self" type="application/rss+xml" href="${xml(feedUrl)}"/>`
    + `<lastBuildDate>${updated}</lastBuildDate>`
    + `<language>en</language>\n`
    + items.join('\n')
    + `\n</channel></rss>\n`;
}

function jsonFeed(rows, opts) {
  const site = opts.site.replace(/\/$/, '');
  const pageUrl = opts.pageUrl || (site + '/recent/');
  const feedUrl = opts.feedUrl || (site + '/recent.json');
  const cname = opts.cname;
  const disclaimer = opts.disclaimer || NOTICE;
  const items = rows.map((row) => {
    const e = row.e;
    const url = site + '/p/' + e.id + '/';
    const src = e.source && e.source.url;
    const item = {
      id: url,
      url,
      title: e.name,
      summary: itemSummary(row, cname),
      content_text: itemSummary(row, cname) + ' ' + NOTICE,
      date_published: atomDate(row.added_at),
      date_modified: atomDate(row.added_at)
    };
    if (src) item.external_url = src;
    if (e.source && e.source.publisher) item.authors = [{ name: e.source.publisher }];
    item._openplacerules = {
      id: e.id,
      jurisdiction: jurisdictionOf(e, cname),
      status: e.status || 'in_force',
      added_at: row.added_at,
      source: e.source ? { url: e.source.url || null, publisher: e.source.publisher || null } : null
    };
    return item;
  });
  return JSON.stringify({
    version: 'https://jsonfeed.org/version/1.1',
    title: 'OpenPlaceRules: recently added',
    home_page_url: pageUrl,
    feed_url: feedUrl,
    description: 'Newest source-linked place rules, by the date each entry was added to the registry. ' + NOTICE,
    disclaimer,
    items
  }, null, 2) + '\n';
}

module.exports = {
  LIMIT, NOTICE,
  loadDates, mergeDates, sortDates,
  statusLabel, jurisdictionOf, newest,
  xml, atomDate, rfc822, itemSummary, feedUpdated,
  atom, rss, jsonFeed
};
