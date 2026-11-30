// "Place rules: OpenPlaceRules" venue badges, written by scripts/build_growth.js to /badge/<id>.svg.
//
// Status comes from the same field the claim flow sets:
//   .github/workflows/verify-claim.yml runs scripts/verify_claim.js on issues labelled `claim`.
//   When the domain check and the /.well-known/place-rules.json check both pass, it opens a PR
//   that adds data/owner/<domain>.json. After that PR is merged, lib/registry.loadPublished()
//   turns the file into an entry (lib/store.ownerToEntry) whose `verification` starts with
//   "verified by owner (...)", and the reported entries it supersedes leave the registry.
//   core.isOwner() tests that prefix. Every reported seed entry reads
//   "reported, unverified by owner", so it is 'listed'.
// An owner record marked stale (its file could not be re-fetched) falls back to 'listed'.
// Self-serve verification (/verify/, scripts/verify_owner.js, SPEC §7.3) sets the same
// "verified by owner (...)" prefix on an existing entry; the badge then reads
// "verified by owner ✓ <date>". The status key and /badges/owner-verified.svg stay "owner-verified".
'use strict';
const core = require('./core');

const ORANGE = '#EA580C';
const STATUS = {
  listed: { text: 'listed', bg: '#F5F5F4', fg: '#1C1917' },
  'owner-verified': { text: 'verified by owner ✓', bg: '#166534', fg: '#FFFFFF' }, // key and URLs stay 'owner-verified'
  proposed: { text: 'proposed, not in force', bg: '#FEF3C7', fg: '#78350F' }, // #78350F on #FEF3C7 is 9.4:1
};
const RESERVED = new Set(['published', 'verified']); // generic badges in /badge/

// A listed entry whose official record shows only a proposal reads "proposed, not in force".
function badgeStatus(e) {
  if (e && core.isOwner(e) && !e.stale) return 'owner-verified';
  return e && e.status === 'proposed' ? 'proposed' : 'listed';
}

// Approximate Verdana 11px advance widths (px); textLength pins the final width anyway.
const NARROW = new Set([...'iljtfrI.,:;!|\'() ']);
const WIDE = new Set([...'mwMWOQGDHNU✓']);
function textWidth(s) {
  let w = 0;
  for (const ch of s) w += NARROW.has(ch) ? 3.9 : WIDE.has(ch) ? 9.4 : /[A-Z]/.test(ch) ? 7.6 : 6.8;
  return Math.round(w);
}

const xmlEsc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&apos;' }[c]));

// Three-part shields-style badge: [Place rules][OpenPlaceRules][status]. Self-contained:
// no external fonts, images or links. Text contrast: white on #1C1C1C 17:1, #111 on #EA580C 5.3:1,
// #1C1917 on #F5F5F4 16:1, white on #166534 7.1:1.
// date (YYYY-MM-DD, optional): when the owner verified; shown in the title and as "verified by owner ✓ <date>".
function venueBadgeSvg(status, placeName, date) {
  const st = STATUS[status] || STATUS.listed;
  const parts = [
    { t: 'Place rules', bg: '#1C1C1C', fg: '#FFFFFF' },
    { t: 'OpenPlaceRules', bg: ORANGE, fg: '#111111' },
    { t: st.text + (status === 'owner-verified' && /^\d{4}-\d{2}-\d{2}$/.test(date || '') ? ' ' + date : ''), bg: st.bg, fg: st.fg },
  ];
  let x = 0;
  const seg = parts.map((p) => { const tw = textWidth(p.t), w = tw + 12, s = { ...p, x, w, tw }; x += w; return s; });
  const W = x;
  const label = `Place rules: OpenPlaceRules, ${status === 'owner-verified' ? 'verified by owner' + (/^\d{4}-\d{2}-\d{2}$/.test(date || '') ? ' on ' + date : '') : status}` + (placeName ? ` (${placeName})` : '');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="20" viewBox="0 0 ${W} 20" role="img" aria-label="${xmlEsc(label)}">`
    + `<title>${xmlEsc(label)}</title>`
    + `<clipPath id="r"><rect width="${W}" height="20" rx="3"/></clipPath><g clip-path="url(#r)">`
    + seg.map((s) => `<rect x="${s.x}" width="${s.w}" height="20" fill="${s.bg}"/>`).join('')
    + `<rect width="${W}" height="20" fill="none" stroke="#000" stroke-opacity=".15" rx="3"/></g>`
    + `<g font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11" text-rendering="geometricPrecision">`
    + seg.map((s) => `<text x="${s.x + 6}" y="14" fill="${s.fg}" textLength="${s.tw}" lengthAdjust="spacingAndGlyphs"${s.t === 'OpenPlaceRules' ? ' font-weight="bold"' : ''}>${xmlEsc(s.t)}</text>`).join('')
    + `</g></svg>\n`;
}

function badgeWidth(status) { return Number(/width="(\d+)"/.exec(venueBadgeSvg(status))[1]); }

// Copy-paste snippets for one entry. The alt text names the place but not the status,
// so a snippet pasted today stays accurate after the place becomes owner-verified.
function snippets(e, site) {
  const page = `${site}/p/${e.id}/`, img = `${site}/badge/${e.id}.svg`;
  const alt = `Place rules for ${e.name} on OpenPlaceRules`;
  const attr = (s) => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const md = (s) => String(s).replace(/([\\[\]])/g, '\\$1');
  return {
    page, img, alt,
    html: `<a href="${page}"><img src="${img}" alt="${attr(alt)}" height="20"></a>`,
    markdown: `[![${md(alt)}](${img})](${page})`,
  };
}

module.exports = { ORANGE, STATUS, RESERVED, badgeStatus, venueBadgeSvg, badgeWidth, snippets, textWidth };
