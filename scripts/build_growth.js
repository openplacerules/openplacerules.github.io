#!/usr/bin/env node
// Growth layer for the static site. Run AFTER scripts/build_static.js (which wipes the output dir).
// Writes, into the same output dir (default dist/):
//   p/<id>/index.html   one shareable, indexable page per registry entry (SEO + "check this place" link target)
//   p/<id>/badge.svg    embeddable status badge for that place
//   p/<id>/rules.json   that entry as JSON (for agents / embeds)
//   c/<cc>/             "rules in <country>" landing pages;  places/  full index
//   check.html          share link: check.html?lat=..&lng=..&a=camera_glasses  (runs lib/core.js client-side)
//   sign.html           free printable door sign + place-rules.json generator (QR back to the registry)
//   p/<id>/card.html    1200x630 share card (scripts/render_share_cards.js turns it into card.png + og:image)
//   badge/*.svg         generic "publishes OpenPlaceRules" badges, plus badge/<id>.svg per entry (listed | owner-verified)
//   badges/             what the venue badge means, its two statuses, how to become owner-verified
//   sitemap.xml (merged with the one build_static writes), robots.txt Sitemap line if missing, llms.txt
//   recent/             newest entries by date added; /feed.xml (Atom), /rss.xml (RSS 2.0), /recent.json
// Nothing is uploaded or published. SITE_URL env sets the canonical origin (default https://openplacerules.org).
'use strict';
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const socialPreview = require(path.join(root, 'lib/social_preview.js'));
const out = path.resolve(process.argv[2] || path.join(root, 'dist'));
const SITE = (process.env.SITE_URL || 'https://openplacerules.org').replace(/\/$/, '');
const pageCopy = require(path.join(root, 'lib/page_copy.js'));
const REPO = (process.env.REPO_URL || 'https://github.com/openplacerules/openplacerules.github.io').replace(/\/$/, '');
function correctionHref(e, pageUrl) {
  const title = 'Correction: ' + e.name + ' (' + e.id + ')';
  const body = 'Place: ' + e.name + '\nId: ' + e.id + '\nPage: ' + pageUrl + '\nCurrent source: ' + ((e.source && e.source.url) || '') + '\nCurrent rules: ' + JSON.stringify(e.rules) + '\n\nWhat is wrong?\n\n\nCorrect rule or wording:\n\n\nPublic source that supports the correction:\nhttps://\n';
  return REPO + '/issues/new?labels=correction&title=' + encodeURIComponent(title) + '&body=' + encodeURIComponent(body);
}
function claimEntryHref(e, pageUrl) {
  const title = 'Claim this entry: ' + e.name + ' (' + e.id + ')';
  const body = [
    'I work at this place and want to confirm or correct the registry entry, and/or publish our own place-rules.json.',
    '',
    'Place: ' + e.name,
    'Id: ' + e.id,
    'Page: ' + pageUrl,
    'Current source: ' + ((e.source && e.source.url) || ''),
    'Current rules: ' + JSON.stringify(e.rules),
    '',
    'Your name and role:',
    '',
    'Official email or domain for this place:',
    '',
    'The current entry is (tick one):',
    '- [ ] Accurate — please leave it as reported until we publish our own file',
    '- [ ] Needs a correction (describe below)',
    '',
    'Correction (if any):',
    '',
    'Public source that supports the correction:',
    'https://',
    '',
    'We want to publish our own /.well-known/place-rules.json:',
    '- [ ] Yes — our domain is:',
    '- [ ] Not yet, but we may later',
    '',
    'A generator and door-sign tool is at ' + SITE + '/new/ and ' + SITE + '/sign.html',
    'To prove domain control so the owner file overrides the reported entry, use ' + SITE + '/claim.html?id=' + e.id
  ].join('\n');
  return REPO + '/issues/new?labels=claim&title=' + encodeURIComponent(title) + '&body=' + encodeURIComponent(body);
}

const qrcode = require(path.join(root, 'web/vendor/qrcode.js'));
const core = require(path.join(root, 'lib/core.js'));
const scenes = require(path.join(root, 'lib/scenes.js')); // shared DISCLAIMER / TERMS_URL / withNotice (legal/terms-of-use.md)
const TODAY = process.env.TODAY || new Date().toISOString().slice(0, 10);
const seed = require(path.join(root, 'lib/registry')).loadPublished(path.join(root, 'data'));
seed.entries = seed.entries.map((e) => core.withPublishedStatus(e, TODAY));
const siteStats = require(path.join(root, 'lib/site_stats.js')); // every count on the site comes from here (same as /data/stats.json)
const venueBadge = require(path.join(root, 'lib/badge.js'));     // /badge/<id>.svg "Place rules: OpenPlaceRules" + listed | owner-verified
const entries = seed.entries;
const builder = require(path.join(root, 'lib/builder_pages.js'));
const freshSummary = require(path.join(root, 'lib/freshness_summary.js'));
const added = require(path.join(root, 'lib/recent.js'));
const FRESH = freshSummary.summarize(entries, { generated: seed.generated, today: TODAY,
  lastRun: (() => { try { return JSON.parse(fs.readFileSync(path.join(root, 'data/freshness-last.json'), 'utf8')); } catch { return null; } })() });

const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones'];
const LABEL = { camera_glasses: 'Camera glasses', recording: 'Recording / photos', ai_capture: 'AI capture', robots: 'Robots', drones: 'Drones', ai_agents: 'AI agents' };
// ai_agents is optional and self-declared: forms offer it, and pages show it only where it is stated.
const FORM_ACTS = ACTS.concat(['ai_agents']);
const shownActs = (e) => ACTS.concat(e && e.rules && e.rules.ai_agents ? ['ai_agents'] : []);
const SHORT = { camera_glasses: 'smart glasses', recording: 'recording', ai_capture: 'AI capture', robots: 'robots', drones: 'drones', ai_agents: 'AI agents' };
const VERB = { camera_glasses: 'wear Meta glasses or other camera glasses', recording: 'record or take photos', ai_capture: 'use AI camera capture', robots: 'run a robot', drones: 'fly a drone', ai_agents: 'send an AI agent' };
const IN_KINDS = new Set(['jurisdiction', 'airspace', 'park', 'street', 'local_government', 'heritage', 'theme_park']);
const COLOR = { prohibited: '#c0392b', restricted: '#b9770e', allowed: '#1e8449', unspecified: '#7f8c8d' };
const COUNTRY = { TH: 'Thailand', JP: 'Japan', US: 'the United States', GB: 'the United Kingdom', SG: 'Singapore', KR: 'South Korea', NO: 'Norway',
  NL: 'the Netherlands', AU: 'Australia', PK: 'Pakistan', HK: 'Hong Kong', KH: 'Cambodia', FR: 'France', DE: 'Germany', IT: 'Italy', ES: 'Spain',
  CA: 'Canada', VA: 'Vatican City', PE: 'Peru', IE: 'Ireland', NZ: 'New Zealand', IN: 'India', AE: 'the United Arab Emirates', CN: 'China', TW: 'Taiwan', MY: 'Malaysia', VN: 'Vietnam',
  ID: 'Indonesia', PH: 'the Philippines', SE: 'Sweden', DK: 'Denmark', FI: 'Finland', BE: 'Belgium', CH: 'Switzerland', AT: 'Austria', EU: 'the European Union',
  MX: 'Mexico', ZA: 'South Africa', QA: 'Qatar', PL: 'Poland', GR: 'Greece', BR: 'Brazil', PT: 'Portugal', TR: 'Turkey', EG: 'Egypt', AR: 'Argentina',
  CL: 'Chile', KE: 'Kenya', SA: 'Saudi Arabia', JO: 'Jordan', CZ: 'Czechia', HU: 'Hungary', CO: 'Colombia', NG: 'Nigeria', IL: 'Israel', MA: 'Morocco', MO: 'Macao' };
const cname = (cc) => COUNTRY[cc] || cc;
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const write = (rel, body) => { const f = path.join(out, rel); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, body); };
const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const ruleOf = (e, a) => (e.rules && e.rules[a]) || 'unspecified';
// Display copy must never sound like OpenPlaceRules is granting permission.
function displayVal(value) {
  const base = String(value || '').trim().split(/\s/)[0].toLowerCase();
  return { allowed: 'source: permitted', restricted: 'source: restricted', prohibited: 'source: not permitted', unspecified: 'not stated' }[base] || String(value || '');
}
function sourceStates(key, value) { return pageCopy.sourceStates(key, value); }
const RANK = { unspecified: 0, allowed: 1, restricted: 2, prohibited: 3 };
const headline = (e) => { // the most newsworthy rule on the entry, for titles
  const set = ACTS.filter((a) => e.rules && e.rules[a]);
  set.sort((x, y) => RANK[ruleOf(e, y)] - RANK[ruleOf(e, x)] || ACTS.indexOf(x) - ACTS.indexOf(y));
  return set;
};

function qrSvg(text, px = 4) {
  const q = qrcode(0, 'M'); q.addData(text); q.make();
  const n = q.getModuleCount(), m = 4, size = (n + m * 2) * px; let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) d += `M${(c + m) * px},${(r + m) * px}h${px}v${px}h-${px}z`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${size} ${size}" width="${size}" height="${size}" role="img" aria-label="QR code"><rect width="100%" height="100%" fill="#fff"/><path d="${d}" fill="#000"/></svg>`;
}

function badgeSvg(left, right, color) { // shields-style, no external fonts
  const w = (s) => Math.round(s.length * 6.6 + 12);
  const lw = w(left), rw = w(right), W = lw + rw;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="20" role="img" aria-label="${esc(left)}: ${esc(right)}"><title>${esc(left)}: ${esc(right)}</title>
<rect rx="3" width="${W}" height="20" fill="#333"/><rect rx="3" x="${lw}" width="${rw}" height="20" fill="${color}"/><rect x="${lw}" width="4" height="20" fill="${color}"/>
<g fill="#fff" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11"><text x="6" y="14">${esc(left)}</text><text x="${lw + 6}" y="14">${esc(right)}</text></g></svg>`;
}

const CSS = `*,*::before,*::after{box-sizing:border-box}
body{margin:0;font:15.5px/1.55 var(--opr-font-sans,-apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,Segoe UI,Roboto,sans-serif);color:var(--opr-ink,#1d1d1f);background:var(--opr-bg,#fbfbfd);-webkit-font-smoothing:antialiased}
a{color:var(--opr-link,#0066cc);text-decoration:none}a:hover{text-decoration:underline}
header{position:sticky;top:0;z-index:100;padding:12px 24px;background:var(--opr-surface-glass,rgba(255,255,255,.86));-webkit-backdrop-filter:saturate(180%) blur(20px);backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid var(--opr-hairline,rgba(0,0,0,.08));display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header .brand{color:var(--opr-ink,#1d1d1f);font-size:17px;font-weight:650;letter-spacing:-.015em;text-decoration:none;display:inline-flex;align-items:center;gap:9px;white-space:nowrap}header .brand img{width:26px;height:26px;display:block}
header .sub{color:var(--opr-muted,#6e6e73);font-size:12.5px}
header nav{margin-left:auto;display:flex;gap:2px;font-size:13px;flex-wrap:wrap}
header nav a{padding:5px 10px;border-radius:999px;color:var(--opr-ink-secondary,#424245);white-space:nowrap}header nav a:hover{background:var(--opr-surface-subtle,#f0f1f4);color:var(--opr-ink,#1d1d1f);text-decoration:none}
main{max-width:860px;margin:28px auto 40px;padding:0 20px}
h1{font-size:clamp(24px,3.2vw,32px);line-height:1.18;letter-spacing:-.025em;font-weight:700;margin:10px 0 12px;color:var(--opr-ink,#1d1d1f)}
.place-hero{position:relative;overflow:hidden;background:var(--opr-surface,#fff);border:1px solid var(--opr-hairline,rgba(0,0,0,.08));border-radius:var(--opr-radius-xl,24px);box-shadow:var(--opr-shadow-md,0 8px 24px rgba(0,0,0,.06));margin:0 0 20px}
.place-scene{position:relative;height:180px;overflow:hidden;border-bottom:1px solid var(--opr-hairline,rgba(0,0,0,.08));background:var(--opr-surface-muted,#f5f5f7)}
.place-scene .opr-scene-svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.place-scene::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,255,255,.72) 0%,rgba(255,255,255,.18) 55%,rgba(255,255,255,0) 100%),linear-gradient(180deg,rgba(255,255,255,0) 55%,rgba(255,255,255,.88) 100%);pointer-events:none}
.scene-tag{position:absolute;top:14px;right:16px;z-index:2;padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.82);border:1px solid var(--opr-hairline,rgba(0,0,0,.08));font-size:11.5px;font-weight:550;color:var(--opr-muted,#6e6e73);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.place-hero-body{position:relative;z-index:2;padding:22px 26px 24px}
.place-crumb{margin:0 0 6px;font-size:13px;color:var(--opr-muted,#6e6e73)}
.place-summary{font-size:16.5px;line-height:1.55;color:var(--opr-ink-secondary,#424245);margin:0 0 18px;max-width:66ch}
.rules{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin:16px 0 14px}
.rule{background:var(--opr-bg,#fbfbfd);border:1px solid var(--opr-hairline,rgba(0,0,0,.08));border-radius:var(--opr-radius-md,14px);padding:11px 13px;display:flex;flex-direction:column;gap:6px}
.rule b{display:block;font-size:12px;font-weight:600;color:var(--opr-muted,#6e6e73)}
.rule span{display:inline-flex;align-items:center;gap:6px;align-self:flex-start;padding:3px 9px;border-radius:999px;font-size:12.5px;font-weight:600;line-height:1.3;text-transform:capitalize}
.rule span::before{content:"";width:7px;height:7px;border-radius:50%;flex:none}
.rule.prohibited span{color:var(--opr-prohibited,#c9342b);background:var(--opr-prohibited-bg,#fdf2f1);border:1px solid var(--opr-prohibited-border,rgba(201,52,43,.22))}
.rule.prohibited span::before{background:var(--opr-prohibited,#c9342b)}
.rule.restricted span{color:var(--opr-restricted,#a66310);background:var(--opr-restricted-bg,#fdf7ec);border:1px solid var(--opr-restricted-border,rgba(166,99,16,.24))}
.rule.restricted span::before{background:var(--opr-restricted,#a66310)}
.rule.allowed span{color:var(--opr-allowed,#1f7a44);background:var(--opr-allowed-bg,#eef8f2);border:1px solid var(--opr-allowed-border,rgba(31,122,68,.22))}
.rule.allowed span::before{background:var(--opr-allowed,#1f7a44)}
.rule.unspecified span{color:var(--opr-unknown,#636366);background:var(--opr-unknown-bg,#f2f2f5);border:1px solid var(--opr-unknown-border,rgba(99,99,102,.2))}
.rule.unspecified span::before{background:var(--opr-unknown,#636366)}
.place-note{margin:10px 0 0;font-size:13px;color:var(--opr-muted,#6e6e73)}
.box{background:var(--opr-surface,#fff);border:1px solid var(--opr-hairline,rgba(0,0,0,.08));border-radius:var(--opr-radius-lg,18px);padding:16px 20px;margin:14px 0;box-shadow:var(--opr-shadow-sm,0 1px 2px rgba(0,0,0,.04))}
.muted{color:var(--opr-muted,#6e6e73);font-size:13.5px}
.btn{display:inline-flex;align-items:center;padding:8px 14px;border-radius:999px;background:var(--opr-link,#0066cc);color:#fff;text-decoration:none;margin:6px 8px 4px 0;font-size:13.5px;font-weight:550;border:1px solid transparent;cursor:pointer;font-family:inherit}
.btn:hover{background:var(--opr-link-hover,#004fa3);text-decoration:none}
.btn.alt{background:var(--opr-surface,#fff);color:var(--opr-ink,#1d1d1f);border:1px solid var(--opr-border,rgba(0,0,0,.12))}
.btn.alt:hover{background:var(--opr-surface-muted,#f5f5f7)}
code,pre{background:var(--opr-surface-muted,#f5f5f7);padding:3px 7px;border-radius:8px;font-family:var(--opr-font-mono,ui-monospace,SFMono-Regular,Menlo,monospace);font-size:12.5px;white-space:pre-wrap;word-break:break-all;color:var(--opr-ink-secondary,#424245)}
pre{padding:10px 12px;border:1px solid var(--opr-hairline,rgba(0,0,0,.08))}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid var(--opr-hairline,rgba(0,0,0,.08));padding:8px 6px;text-align:left;vertical-align:top}
.pill{display:inline-block;padding:2px 9px;border-radius:999px;font-size:12px;font-weight:600;margin:1px 2px}
.pill.prohibited{color:var(--opr-prohibited,#c9342b);background:var(--opr-prohibited-bg,#fdf2f1);border:1px solid var(--opr-prohibited-border,rgba(201,52,43,.22))}
.pill.restricted{color:var(--opr-restricted,#a66310);background:var(--opr-restricted-bg,#fdf7ec);border:1px solid var(--opr-restricted-border,rgba(166,99,16,.24))}
.pill.allowed{color:var(--opr-allowed,#1f7a44);background:var(--opr-allowed-bg,#eef8f2);border:1px solid var(--opr-allowed-border,rgba(31,122,68,.22))}
.pill.unspecified{color:var(--opr-unknown,#636366);background:var(--opr-unknown-bg,#f2f2f5);border:1px solid var(--opr-unknown-border,rgba(99,99,102,.2))}
.pill.botw{background:var(--opr-ink,#1d1d1f);color:#fff}
footer{max-width:860px;margin:36px auto;padding:24px 20px 40px;border-top:1px solid var(--opr-hairline,rgba(0,0,0,.08));color:var(--opr-muted,#6e6e73);font-size:13px}
footer .disclaimer{color:var(--opr-ink-secondary,#424245);font-weight:550}
#chg-filters{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0 8px}
#chg-filters button{background:var(--opr-surface,#fff);color:var(--opr-ink-secondary,#424245);border:1px solid var(--opr-border,rgba(0,0,0,.12));border-radius:999px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer}
#chg-filters button.on{background:var(--opr-ink,#1d1d1f);border-color:var(--opr-ink,#1d1d1f);color:#fff}
@media(max-width:640px){header{padding:10px 16px}header nav{width:100%;overflow-x:auto;flex-wrap:nowrap}main{padding:0 14px;margin-top:18px}.place-scene{height:132px}.place-hero-body{padding:18px 16px 20px}.rules{grid-template-columns:repeat(2,minmax(0,1fr))}}`;

function page({ rel, title, desc, body, jsonld, ogImage = '/' + socialPreview.current, ogAlt = socialPreview.alt, depth }) {
  const up = depth ? '../'.repeat(depth) : './';
  const url = SITE + '/' + rel.replace(/index\.html$/, '');
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title><meta name="description" content="${esc(desc)}"><link rel="canonical" href="${esc(url)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="OpenPlaceRules"><meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${esc(url)}"><meta property="og:image" content="${SITE}${ogImage}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="${esc(ogAlt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="${esc(title)}"><meta name="twitter:description" content="${esc(desc)}"><meta name="twitter:image" content="${SITE}${ogImage}"><meta name="twitter:image:alt" content="${esc(ogAlt)}">
${jsonld ? `<script type="application/ld+json">${JSON.stringify(jsonld).replace(/</g, '\\u003c')}</script>` : ''}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#fbfbfd">
<link rel="alternate" type="application/atom+xml" title="Recently added entries" href="${SITE}/feed.xml">
<link rel="stylesheet" href="${up}theme.css">
<style>${CSS}</style></head><body>
<header><a class="brand" href="${up}"><img src="${up}favicon.svg" width="26" height="26" alt="">OpenPlaceRules</a><span class="sub">robots.txt for the physical world</span>
<nav aria-label="Primary"><a href="${up}near/">Near me</a><a href="${up}places/">All places</a><a href="${up}changes/">Changes</a><a href="${up}recent/">Recent</a><a href="${up}stories/">Stories</a><a href="${up}contribute/">Contribute</a><a href="${up}press/">Press</a><a href="${up}new/">Make your file</a><a href="${up}sign.html">Free door sign</a><a href="${up}spec.html">Spec</a><a href="${up}developers/">Developers</a></nav></header>
<main>${body}</main>
<footer><p class="disclaimer">${esc(core.DISCLAIMER.replace(/ Terms: \S+$/, ''))}</p><p class="muted" id="data-updated">Data updated ${esc(FRESH.data_updated)} · ${FRESH.entries} entries · <a href="${up}developers/#freshness">how fresh is it?</a></p><a href="${up}contribute/">Contribute</a> · <a href="${up}recent/">Recently added</a> · <a href="${up}credits/">Credits</a> · <a href="${up}badges/">Badges</a> · <a href="${up}wanted/">Most wanted</a> · <a href="${up}developers/">Developers</a> · <a href="${up}integrations/">Integrations</a> · <a href="${up}for-venues/">For venues</a> · <a href="${up}glasses-sdks/">Glasses SDKs</a> · <a href="${up}examples/">Examples</a> · <a href="${up}validate/">Validate a file</a> · <a href="${up}terms.html">Terms of Use</a> · <a href="${up}privacy.html">Privacy</a> · <a href="${up}data/ATTRIBUTION.md">Data attribution</a> · <a href="https://x.com/openplacerules" rel="me">X (@openplacerules)</a> · <a href="https://bsky.app/profile/openplacerules.bsky.social" rel="me">Bluesky</a> · Data ODbL-1.0 · spec CC-BY-4.0 · code MIT</footer>
</body></html>`;
}

function shareRow(url, text) {
  const u = encodeURIComponent(url), t = encodeURIComponent(text);
  return `<a class="btn alt" href="https://x.com/intent/post?text=${t}&url=${u}&via=openplacerules" rel="noopener">Share on X</a>`
    + `<a class="btn alt" href="https://social-plugins.line.me/lineit/share?url=${u}" rel="noopener">LINE</a>`
    + `<a class="btn alt" href="https://wa.me/?text=${encodeURIComponent(text + ' ' + url)}" rel="noopener">WhatsApp</a>`
    + `<button class="btn alt" onclick="navigator.clipboard&&navigator.clipboard.writeText('${esc(url)}');this.textContent='Link copied'">Copy link</button>`;
}


// ---------- venue widget (/widget/v1.js script, /embed/<id>/ iframe) ----------
const OPRW = require(path.join(root, 'lib/widget.js'));
// Iframe height: enough for the five rules plus listed zones (visitors can scroll inside if text wraps more).
const widgetHeight = (e) => Math.min(990, 530 + 48 * ((e.zones || []).length));
const widgetSnippets = (e) => ({
  script: `<script src="${SITE}/widget/v1.js" data-place="${e.id}" async></script>`,
  iframe: `<iframe src="${SITE}/embed/${e.id}/" title="Place rules for ${String(e.name).replace(/"/g, '&quot;')} (OpenPlaceRules)" width="100%" height="${widgetHeight(e)}" style="max-width:480px;border:0" loading="lazy"></iframe>`,
});
function widgetBox(e) {
  const w = widgetSnippets(e), id = esc(e.id);
  return `<div class="box" id="widget"><b>Widget for your website</b>
<p class="muted" style="margin:.3em 0">Shows this place's five rules, the source, its status and a link back here. No cookies, no tracking; it only loads this site's open API. <a href="../../widget/?id=${encodeURIComponent(e.id)}">Preview and options</a>.</p>
<label for="widget-js-${id}"><b>Script</b></label> <button type="button" class="btn alt" data-copy="widget-js-${id}">Copy script</button>
<textarea id="widget-js-${id}" readonly rows="2" style="width:100%;font:13px ui-monospace,monospace">${esc(w.script)}</textarea>
<label for="widget-if-${id}"><b>Iframe</b></label> <button type="button" class="btn alt" data-copy="widget-if-${id}">Copy iframe</button>
<textarea id="widget-if-${id}" readonly rows="3" style="width:100%;font:13px ui-monospace,monospace">${esc(w.iframe)}</textarea></div>`;
}
// ---------- owner verification wording (one wording everywhere: "verified by owner") ----------
const OV = (e) => e.owner_verification || null;
const verifyUrl = (e, depth) => `${'../'.repeat(depth)}verify/?id=${encodeURIComponent(e.id)}`;
function ownerLine(e, depth) {
  const o = OV(e);
  if (/^verified/.test(e.verification || '') && o && o.status === 'verified') return `<b>Verified by owner</b> on ${esc(o.verified_at)}: the place proved control of <code>${esc(o.domain)}</code> (${esc(o.method === 'dns' ? 'DNS TXT record' : 'well-known file')}), last checked ${esc(o.last_checked || o.verified_at)}.${o.rules_from_owner ? ' The rules come from the owner\'s own file.' : ' The rules below are still the reported ones, from the source.'}`;
  if (/^verified/.test(e.verification || '')) return '<b>Verified by owner.</b>';
  const lapsed = o && o.status === 'lapsed' ? ` <b>Note:</b> ${esc(o.note || 'Owner verification lapsed.')}` : '';
  return `Reported from a public source, <b>unverified by owner</b>.${lapsed} <a href="${verifyUrl(e, depth)}">Is this your venue? Verify it</a>.`;
}
// ---------- venue badge (/badge/<id>.svg) ----------
const copyJs = `<script>document.addEventListener('click',function(ev){var b=ev.target.closest&&ev.target.closest('[data-copy]');if(!b)return;var t=document.getElementById(b.getAttribute('data-copy'));if(!t)return;var v=t.value!=null?t.value:t.textContent,done=function(){var o=b.textContent;b.textContent='Copied';setTimeout(function(){b.textContent=o},1500)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(v).then(done,function(){t.select&&t.select()});else{t.select&&t.select();try{document.execCommand('copy');done()}catch(_){}}});</script>`;
function badgeBox(e) {
  const sn = venueBadge.snippets(e, SITE), st = venueBadge.badgeStatus(e);
  return `<div class="box" id="badge"><b>Badge for your website</b>
<p class="muted" style="margin:.3em 0">Status: <b>${st === 'owner-verified' ? 'verified by owner' + (OV(e) && OV(e).verified_at ? ' on ' + esc(OV(e).verified_at) : '') : st === 'proposed' ? 'listed, proposed (not in force)' : 'listed'}</b>. ${st === 'owner-verified' ? 'This place proved control of its domain.' : 'This place is listed from a public source. It becomes verified by owner once the place <a href="../../verify/?id=' + encodeURIComponent(e.id) + '">verifies it</a> (free, automatic, no account needed).'} The badge links back to this page. It is not an endorsement and not legal advice. <a href="../../badges/">What the badge means</a>.</p>
<p><a href="${esc(sn.page)}"><img src="../../badge/${encodeURIComponent(e.id)}.svg" alt="${esc(sn.alt)}" height="20"></a></p>
<label for="badge-html-${esc(e.id)}"><b>HTML</b></label> <button type="button" class="btn alt" data-copy="badge-html-${esc(e.id)}">Copy HTML</button>
<textarea id="badge-html-${esc(e.id)}" readonly rows="3" style="width:100%;font:13px ui-monospace,monospace">${esc(sn.html)}</textarea>
<label for="badge-md-${esc(e.id)}"><b>Markdown</b></label> <button type="button" class="btn alt" data-copy="badge-md-${esc(e.id)}">Copy Markdown</button>
<textarea id="badge-md-${esc(e.id)}" readonly rows="2" style="width:100%;font:13px ui-monospace,monospace">${esc(sn.markdown)}</textarea>
${copyJs}</div>`;
}
{ // a per-entry badge must never overwrite a generic /badge/*.svg
  const reserved = new Set([...venueBadge.RESERVED, ...ACTS.flatMap((a) => ['prohibited', 'restricted', 'allowed', 'unspecified'].map((v) => `${a.replace(/_/g, '-')}-${v}`))]);
  const bad = entries.filter((e) => reserved.has(e.id) || !/^[a-z0-9][a-z0-9-]*$/.test(e.id));
  if (bad.length) throw new Error('entry ids clash with generic badge names or are not URL-safe: ' + bad.map((e) => e.id).join(', '));
}

// ---------- per-place pages ----------
const byCountry = {};
const urls = ['/', '/places/', '/sign.html', '/check.html', '/spec.html', '/for-venues/', '/glasses-sdks/'];
for (const e of entries) {
  (byCountry[e.country] = byCountry[e.country] || []).push(e);
  const rel = `p/${e.id}/index.html`, url = `${SITE}/p/${e.id}/`;
  const acts = headline(e), top = acts[0];
  const verified = /^verified/.test(e.verification || '');
  const L = e.location || {};
  const q = pageCopy.question(e);
  const ans = pageCopy.answer(e);
  const title = pageCopy.pageTitle(e, TODAY);
  const desc = pageCopy.pageDescription(e, TODAY);
  const chips = shownActs(e).map((a) => `<div class="rule ${ruleOf(e, a)}"><b>${LABEL[a]}</b><span>${esc(displayVal(ruleOf(e, a)))}</span></div>`).join('');
  const checkUrl = L.lat != null ? `../../check.html?lat=${L.lat}&lng=${L.lng}&a=${top || 'recording'}` : null;
  const embed = `<a href="${url}"><img src="${url}badge.svg" alt="${esc(e.name)} — ${esc(ans)} (OpenPlaceRules)"></a>`;
  const zones = (e.zones || []).length ? `<div class="box"><b>Zones</b><ul>${e.zones.map((z) => `<li>${esc(z.zone || z.name || z.id || 'zone')}: ${esc(Object.entries(z.rules || z).filter(([k]) => FORM_ACTS.includes(k)).map(([k, v]) => sourceStates(k, v)).join('; '))}</li>`).join('')}</ul></div>` : '';
  const sitesList = core.sitesOf(e);
  const siteLi = (x) => `<li>${esc(x.name)}${x.address ? ', ' + esc(x.address) : ''}${x.address_source ? ` (<a href="${esc(x.address_source)}" rel="nofollow noopener">source</a>)` : ''}${x.geometry ? ' · matched inside its mapped outline' : ''}</li>`;
  const siteUl = sitesList.length > 12 ? `<details><summary>${sitesList.length} listed sites</summary><ul>${sitesList.map(siteLi).join('')}</ul></details>` : `<ul>${sitesList.map(siteLi).join('')}</ul>`;
  const sl = e.site_list;
  const siteProv = sl ? `<p class="muted">Site list from <a href="${esc(sl.source_url)}" rel="nofollow noopener">${esc(sl.source_url)}</a>, retrieved ${esc(sl.retrieved)} (<a href="${REPO}/blob/main/${esc(sl.file)}">how it was made</a>). A site without an outline counts within ${core.SITE_REACH_M} m of its point.</p>` : '';
  const ownBox = core.isOwnSites(e) ? `<div class="box"><b>Applies only at its own sites.</b> This is a chain, operator or system entry: the rule applies at ${esc(e.name)}'s own sites, not across the area around its map point${L.lat != null ? ' (the map point is representative only)' : ''}. Nearby lookups count it only at listed sites.${sitesList.length ? siteUl + siteProv : ' The registry has no site locations for it yet.'}</div>` : '';
  const reachBox = !core.isOwnSites(e) && !e.geometry && (e.scope === 'venue' || e.scope === 'zones') && L.lat != null
    ? `<p class="muted">Nearby lookups count this entry within ${core.reachOf(e)} m of its map point${L.reach_m && L.reach_source ? `, because its source defines a larger area: ${esc(L.reach_source)}` : ' (the default for a single venue)'}.</p>` : '';
  // Optional original-language source wording (SPEC section 12.2), shown next to the English summary.
  const QUOTE_LANGS = { nl: 'Dutch', de: 'German', es: 'Spanish', ja: 'Japanese', ko: 'Korean', fr: 'French', 'zh-Hans': 'Chinese (Simplified)', 'zh-Hant': 'Chinese (Traditional)', it: 'Italian', pt: 'Portuguese', th: 'Thai', en: 'English', ca: 'Catalan', ur: 'Urdu' };
  const quoteBox = (en) => {
    const sq = en.source_quote;
    if (!sq || typeof sq.text !== 'string' || !sq.text.trim() || typeof sq.lang !== 'string') return '';
    const langName = QUOTE_LANGS[sq.lang] || sq.lang;
    const from = sq.url ? ` <a href="${esc(sq.url)}" rel="nofollow noopener" hreflang="${esc(sq.lang)}">Original-language source</a>.` : '';
    return `<blockquote class="box source-quote" lang="${esc(sq.lang)}" cite="${esc(sq.url || (en.source && en.source.url) || '')}"><b>Original source wording (${esc(langName)})</b><br>${esc(sq.text)}${from ? '<br><span class="muted" style="font-size:13px">' + from.trim() + '</span>' : ''}</blockquote>`;
  };
  const proposedBox = e.status === 'proposed' ? `<div class="box" style="border-left:6px solid #b45309;background:#fef3c7"><b>Proposed, not in force.</b> The official record shows this rule under consideration, not adopted. It is listed so you can follow it; it does not decide any lookup.</div>` : '';
  const wdId = typeof e.wikidata === 'string' && /^Q[1-9][0-9]*$/.test(e.wikidata) ? e.wikidata : null;
  const wdLine = wdId ? '<p class="muted" style="font-size:13px">Wikidata: <a href="https://www.wikidata.org/wiki/' + wdId + '" rel="nofollow noopener">' + wdId + '</a> (the place or organisation this entry is about)</p>' : '';
  const life = [e.status && `Status: ${esc(e.status === 'proposed' ? 'proposed (not in force)' : e.status.replace(/_/g, ' '))}`, e.effective_from && `from ${esc(e.effective_from)}`, e.expires && `until ${esc(e.expires)}`, e.temporary && 'temporary rule'].filter(Boolean).join(' · ');
  const jsonld = { '@context': 'https://schema.org', '@type': 'WebPage', name: q, url, description: desc, dateModified: e.retrieved || seed.generated,
    about: Object.assign({ '@type': 'Place', name: e.name, sameAs: wdId ? 'https://www.wikidata.org/entity/' + wdId : undefined, address: { '@type': 'PostalAddress', addressRegion: e.region || undefined, addressCountry: e.country } },
      L.lat != null ? { geo: { '@type': 'GeoCoordinates', latitude: L.lat, longitude: L.lng } } : {}),
    isBasedOn: e.source && e.source.url, license: 'https://opendatacommons.org/licenses/odbl/1-0/' };
  const sceneKey = scenes.sceneFor(e);
  const sceneLabel = scenes.SCENE_LABELS[sceneKey] || 'Place';
  const body = `<section class="place-hero" data-scene="${esc(sceneKey)}">
<div class="place-scene">${scenes.sceneSvg(sceneKey)}<span class="scene-tag">${esc(sceneLabel)}</span></div>
<div class="place-hero-body">
<p class="place-crumb"><a href="../../c/${e.country.toLowerCase()}/">${esc(cname(e.country))}</a>${e.region ? ' · ' + esc(e.region) : ''} · ${esc(String(e.kind).replace(/_/g, ' '))}</p>
<h1>${esc(q)}</h1>
${proposedBox}<p class="place-summary">${esc(e.summary)}</p>${quoteBox(e)}${e.lifecycle_note ? `<p class="muted"><b>Note:</b> ${esc(e.lifecycle_note)}</p>` : ''}
<div class="rules">${chips}</div>
<p class="place-note">${ownerLine(e, 2)} "Not stated" never means allowed: local law and on-site signs still apply. Info only, not legal advice.${life ? '<br>' + life : ''}</p>
</div>
</section>
${ownBox}${reachBox}${zones}
<div class="box"><b>Source</b>: <a href="${esc(e.source && e.source.url)}" rel="nofollow noopener">${esc((e.source && e.source.publisher) || (e.source && e.source.url))}</a> (${esc((e.source && e.source.type) || 'source')}; source last read <time datetime="${esc(e.retrieved || '')}">${esc(e.retrieved || '')}</time>${e.retrieved ? ', ' + esc(freshSummary.ageWords(e.retrieved, TODAY)) : ''}). <span class="muted">Source links are checked weekly${FRESH.last_link_check ? ' (last run ' + esc(FRESH.last_link_check.date) + ')' : ''}; <a href="../../developers/#freshness">data freshness</a>.</span></div>${e.freshness && e.freshness.checked_at ? `<div class="box muted">Source check: last confirmed reachable and unchanged <time datetime="${esc(e.freshness.checked_at)}">${esc(e.freshness.checked_at.slice(0, 10))}</time>, good until <time datetime="${esc(e.freshness.valid_until || '')}">${esc((e.freshness.valid_until || '').slice(0, 10))}</time>${e.freshness.needs_reread ? '; <b>the source page has changed since it was read and is flagged for a re-read</b>' : ''}. <a href="../../developers/#freshness">What this means</a>.</div>` : ''}
${wdLine}<p class="muted"><a href="${esc(correctionHref(e, url))}">Report a correction</a> if this entry is wrong or out of date. It opens a prefilled GitHub issue. Work here? <a href="../../verify/?id=${encodeURIComponent(e.id)}">Verify this entry</a> instead (free, automatic, no account needed).</p>
<div class="box"><b>Share this rule</b><br>${shareRow(url, pageCopy.shareText(e, TODAY))}
${checkUrl ? `<br><a class="btn" href="${checkUrl}">Check the exact spot</a>` : ''}${L.lat != null ? `<a class="btn" href="../../#${L.lat},${L.lng},14">See it on the map</a>` : ''}</div>
<div class="box"><b>Is this your venue? Verify it.</b> Prove you control your domain with a small file or a DNS record, and this entry is marked verified by owner. Free, automatic, no account needed.
<br><a class="btn" href="../../verify/?id=${encodeURIComponent(e.id)}">Verify this place</a><a class="btn alt" href="../../sign.html?id=${encodeURIComponent(e.id)}">Make a free door sign + rules file</a></div>
<div class="box"><b>Rule status badge</b> <img src="badge.svg" alt="" style="vertical-align:middle"><pre>${esc(embed)}</pre>
<b>Live widget</b> (updates when the rule changes):<pre>${esc(`<div data-openplacerules data-id="${e.id}"></div>\n<script async src="${SITE}/embed.js"></script>`)}</pre>
<b>For apps &amp; AI agents</b>: <a href="rules.json">rules.json</a> · ${L.lat != null ? `<code>GET /api/check?lat=${L.lat}&amp;lng=${L.lng}&amp;activity=${top || 'recording'}</code> · ` : ''}MCP tool <code>check_place_rules</code></div>
${badgeBox(e)}
${widgetBox(e)}`;
  const ogAlt = `${e.name} (${cname(e.country)}): ${ACTS.map((a) => `${SHORT[a]} ${ruleOf(e, a) === 'unspecified' ? 'not stated' : displayVal(ruleOf(e, a)).replace('source: ', '')}`).join(', ')}. OpenPlaceRules share card.`;
  write(rel, page({ rel, title, desc, body, jsonld, depth: 2, ogImage: `/og/${e.id}.png`, ogAlt }));
  write(`badge/${e.id}.svg`, venueBadge.venueBadgeSvg(venueBadge.badgeStatus(e), e.name, OV(e) && OV(e).verified_at));
  write(`p/${e.id}/badge.svg`, e.status === 'proposed' ? badgeSvg(top ? LABEL[top].split(' /')[0].toLowerCase() : 'place rules', 'proposed, not in force', '#92400e')
    : badgeSvg(top ? LABEL[top].split(' /')[0].toLowerCase() : 'place rules', top ? displayVal(ruleOf(e, top)) : 'none', COLOR[top ? ruleOf(e, top) : 'unspecified']));
  const cardBanner = pageCopy.ogBanner(e, TODAY);
  const cardPill = pageCopy.statusLead(e, TODAY) || (top ? displayVal(ruleOf(e, top)) : 'no rule');
  const cardPillColor = pageCopy.statusLead(e, TODAY) ? '#92400e' : COLOR[top ? ruleOf(e, top) : 'unspecified'];
  write(`p/${e.id}/card.html`, `<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;width:1200px;height:630px;background:#111;color:#fff;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;padding:60px 70px;box-sizing:border-box;display:flex;flex-direction:column}
.k{font-size:28px;color:#9cf}.q{font-size:${q.length > 70 ? 50 : 60}px;line-height:1.08;font-weight:800;margin:18px 0 26px}.a{display:inline-block;font-size:${pageCopy.statusLead(e, TODAY) ? 36 : 56}px;font-weight:900;padding:10px 30px;border-radius:18px;text-transform:uppercase;align-self:flex-start}
.s{font-size:26px;color:#ccc;margin-top:auto}</style></head><body><div class="k">OpenPlaceRules · ${esc(cname(e.country))}${cardBanner.warn ? ' · ' + esc(cardBanner.text) : ''}</div><div class="q">${esc(q)}</div>
<div class="a" style="background:${cardPillColor}">${esc(cardPill)}</div>
<div class="s">${esc((e.source && e.source.publisher) || '')} · ${verified ? 'verified by owner' : 'source-linked, unverified by owner'} · openplacerules.org</div></body></html>`);
  write(`p/${e.id}/rules.json`, JSON.stringify(core.withNotice(Object.assign({ $schema: `${SITE}/spec/place-rules.schema.json`, registry_url: url }, e)), null, 2));
  urls.push(`/p/${e.id}/`);
}

// ---------- country pages + index ----------
const row = (e, up) => `<tr><td><a href="${up}p/${e.id}/">${esc(e.name)}</a><br><span class="muted">${esc(e.summary)}</span></td><td>${FORM_ACTS.filter((a) => e.rules[a]).map((a) => `<span class="pill ${e.rules[a]}">${SHORT[a]}: ${displayVal(e.rules[a])}</span>`).join('')}</td></tr>`;
const countries = siteStats.countriesOf(entries).countries;
for (const cc of countries) {
  const list = byCountry[cc].slice().sort((a, b) => a.name.localeCompare(b.name));
  const n = (a) => list.filter((e) => e.rules[a]).length;
  const rel = `c/${cc.toLowerCase()}/index.html`;
  const title = `Smart glasses, recording & drone rules in ${cname(cc)} (${list.length} places) · OpenPlaceRules`;
  const desc = `Where camera glasses, recording, robots and drones are banned or restricted in ${cname(cc)}: ${list.length} source-linked places, updated ${seed.generated ? String(seed.generated).slice(0, 10) : TODAY}.`;
  const body = `<h1>Where are smart glasses, recording and drones restricted in ${esc(cname(cc))}?</h1>
<p>${list.length} places in the open registry: ${ACTS.map((a) => `${n(a)} with ${SHORT[a]} rules`).filter((s) => !s.startsWith('0 ')).join(', ')}. Every entry links to its public source.</p>
<div class="box">${shareRow(SITE + '/' + rel.replace('index.html', ''), `Where smart glasses, recording & drones are restricted in ${cname(cc)}`)}</div>
<table>${list.map((e) => row(e, '../../')).join('')}</table>
<p class="muted">Missing a place? <a href="../../submit.html">Report it</a> or <a href="../../sign.html">make a sign + rules file</a> for your own venue.</p>`;
  write(rel, page({ rel, title, desc, body, depth: 2 }));
  urls.push(`/c/${cc.toLowerCase()}/`);
}
{
  const rel = 'places/index.html';
  const body = `<h1>Every place in the registry (${entries.length})</h1><p>${countries.map((cc) => `<a href="../c/${cc.toLowerCase()}/">${esc(cname(cc))} (${byCountry[cc].length})</a>`).join(' · ')}</p>
<table>${entries.slice().sort((a, b) => a.country.localeCompare(b.country) || a.name.localeCompare(b.name)).map((e) => row(e, '../')).join('')}</table>`;
  write(rel, page({ rel, title: `All ${entries.length} places with smart-glasses, recording, robot & drone rules · OpenPlaceRules`, desc: `Open, source-linked registry of ${entries.length} places in ${countries.length} jurisdictions.`, body, depth: 1 }));
}

// ---------- check.html (the share link) ----------
write('check.html', page({ rel: 'check.html', depth: 0, title: 'Can I record here? · OpenPlaceRules',
  desc: 'Look up source-linked rules for camera glasses, recording, AI capture, robots or drones at any spot.',
  body: `<h1 id="h">Can I record here?</h1><p class="muted" id="where">Pick a spot: use your location, or open a link shared with you.</p>
<p><select id="a" style="padding:8px;border-radius:8px;font:inherit">${ACTS.map((a) => `<option value="${a}">${LABEL[a]}</option>`).join('')}</select>
<button class="btn" id="me">Use my location</button></p>
<div id="out"></div><div class="box" id="share" style="display:none"></div>
<p class="muted">Your location never leaves your device: the whole registry is downloaded and checked in your browser.</p>
<script src="lib/core.js"></script><script>
const LABEL=${JSON.stringify(LABEL)},esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const P=new URLSearchParams(location.search),sel=document.getElementById('a');if(P.get('a')&&LABEL[P.get('a')])sel.value=P.get('a');
let data,pos=P.has('lat')?{lat:+P.get('lat'),lng:+P.get('lng')}:null;
fetch('data/seed.json').then(r=>r.json()).then(d=>{data=d.entries;run()});
sel.onchange=run;document.getElementById('me').onclick=()=>navigator.geolocation.getCurrentPosition(p=>{pos={lat:+p.coords.latitude.toFixed(4),lng:+p.coords.longitude.toFixed(4)};run()},()=>alert('Location unavailable'));
function run(){if(!data||!pos||!Number.isFinite(pos.lat))return;const a=sel.value,r=PlaceRulesCore.check(data,{lat:pos.lat,lng:pos.lng,activity:a});
const col={prohibited:'#c0392b',restricted:'#b9770e',allowed:'#1e8449'}[r.answer]||'#7f8c8d';
const shown={allowed:'source: permitted',restricted:'source: restricted',prohibited:'source: not permitted',unknown:'no rule found'};document.getElementById('h').textContent=(LABEL[a])+' here: '+(shown[r.answer]||r.answer);
document.getElementById('where').textContent=pos.lat+', '+pos.lng+' · confidence: '+r.confidence;
document.getElementById('out').innerHTML='<div class="box" style="border-left:6px solid '+col+'"><p>'+esc(r.explanation)+'</p>'+(r.matches.slice(0,5).map(m=>'<div>• <a href="p/'+encodeURIComponent(m.id)+'/">'+esc(m.name)+'</a>: '+esc(m.value)+' ('+esc(m.state.replace(/_/g,' '))+(m.site?', at '+esc(m.site):'')+')</div>').join(''))+((r.chains_and_operators||[]).length?'<p><b>Chains and operators with rules here</b> <span class="muted">(apply only at their own sites, not at this spot unless you are at one of them)</span></p>'+r.chains_and_operators.slice(0,8).map(m=>'<div class="muted">• <a href="p/'+encodeURIComponent(m.id)+'/">'+esc(m.name)+'</a>: '+esc(m.value||'not stated')+'</div>').join(''):'')+'<p class="muted">'+esc(r.disclaimer)+'</p></div>';
const u=location.origin+location.pathname+'?lat='+pos.lat+'&lng='+pos.lng+'&a='+a,t=LABEL[a]+' here: '+(shown[r.answer]||r.answer);
history.replaceState(null,'','?lat='+pos.lat+'&lng='+pos.lng+'&a='+a);const s=document.getElementById('share');s.style.display='block';
s.innerHTML='<b>Share this check</b><br><a class="btn alt" href="https://x.com/intent/post?text='+encodeURIComponent(t)+'&url='+encodeURIComponent(u)+'">X</a><a class="btn alt" href="https://social-plugins.line.me/lineit/share?url='+encodeURIComponent(u)+'">LINE</a><a class="btn alt" href="https://wa.me/?text='+encodeURIComponent(t+' '+u)+'">WhatsApp</a><a class="btn" href="./#'+pos.lat+','+pos.lng+',15">Map</a>';}
</script>` }));

// ---------- near/ (nearest entries to the visitor; location stays in the browser) ----------
{
  const NEAR_CSS = `<style>.near-hero{background:#fff;border:1px solid #e3e3e3;border-top:4px solid #EA580C;border-radius:10px;padding:14px 16px;margin:14px 0}
.near-go{display:block;width:100%;padding:14px 16px;border:0;border-radius:10px;background:#EA580C;color:#fff;font:inherit;font-size:17px;font-weight:700;cursor:pointer}
.near-go:hover{background:#c2410c}.near-go:disabled{opacity:.6;cursor:wait}.near-go:focus-visible,.near-btn:focus-visible{outline:3px solid #fdba74;outline-offset:2px}
.near-privacy{display:flex;gap:8px;align-items:flex-start;font-size:14px;color:#444;margin:12px 0 0}.near-privacy b{color:#1c1c1c}
.near-status{background:#fff7ed;border:1px solid #fed7aa;border-radius:10px;padding:10px 12px;margin:12px 0;font-size:14px}.near-status.warn{background:#fef2f2;border-color:#fecaca}
details.near-fb{background:#fff;border:1px solid #e3e3e3;border-radius:10px;padding:10px 14px;margin:12px 0}details.near-fb summary{cursor:pointer;font-weight:600}
.near-fb form{display:flex;gap:8px;margin:10px 0;flex-wrap:wrap}.near-fb label{display:block;width:100%;font-size:14px;font-weight:600}
.near-fb select,.near-fb input{flex:1 1 180px;min-width:0;padding:10px;border:1px solid #ccc;border-radius:8px;font:inherit;background:#fff}
.near-btn{padding:10px 14px;border-radius:8px;border:1px solid #EA580C;background:#fff;color:#c2410c;font:inherit;font-weight:600;cursor:pointer}
.near-list{list-style:none;padding:0;margin:10px 0}.near-card{background:#fff;border:1px solid #e3e3e3;border-radius:10px;padding:12px 14px;margin:10px 0}
.near-top{display:flex;justify-content:space-between;gap:10px;align-items:baseline}.near-name{font-weight:700;font-size:17px;color:#1c1c1c}
.near-dist{flex:none;font-weight:700;color:#c2410c;font-size:14px;white-space:nowrap}.near-dist.cw{color:#666;font-weight:600}
.near-sum{margin:6px 0}.near-rules{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.near-rule{border-radius:8px;padding:4px 9px;color:#fff;font-size:13px}.near-rule b{font-weight:700}
.near-unset{font-size:13px}.near-scope{font-size:13px;background:#f5f5f4;border-left:3px solid #78716c;padding:4px 8px;margin:6px 0;border-radius:4px}.near-proposed{background:#fef3c7;border-left-color:#b45309}.near-links{font-size:14px;margin-top:6px;overflow-wrap:anywhere}
#near-more{width:100%}h2{font-size:19px;margin:22px 0 4px}
@media(min-width:700px){.near-go{display:inline-block;width:auto;padding:12px 22px}}</style>`;
  const located = entries.filter((e) => e.location && e.location.lat != null).length;
  const rel = 'near/index.html';
  write(rel, page({ rel, depth: 1, title: 'Place rules near me: smart glasses, recording & drone rules nearby · OpenPlaceRules',
    desc: 'Find the nearest places with source-linked rules for camera glasses, recording, AI capture, robots and drones. Your location stays on your device.',
    body: `${NEAR_CSS}<h1>Place rules near me</h1>
<p>See the nearest places in the registry with rules for camera glasses, recording, AI capture, robots and drones, each with its source.</p>
<div class="near-hero" id="near-app" data-up="../">
<button type="button" class="near-go" id="near-go">📍 Find rules near me</button>
<p class="near-privacy"><span aria-hidden="true">🔒</span><span><b>Your location never leaves your device.</b> Your browser asks first, and only after you tap. The registry is downloaded and sorted by distance right here in your browser. Nothing is sent, stored or added to the link, and this page has no analytics or tracking.</span></p>
</div>
<details class="near-fb" id="near-fallback"><summary>No location? Pick a country or type a city</summary>
<form id="near-country-form"><label for="near-country">Country or area</label><select id="near-country"><option value="">Choose…</option>${countries.slice().sort((a, b) => cname(a).replace(/^the /, '').localeCompare(cname(b).replace(/^the /, ''))).map((cc) => `<option value="${esc(cc)}">${esc(cname(cc).replace(/^the /, ''))} (${byCountry[cc].length})</option>`).join('')}</select><button class="near-btn" type="submit">Show</button></form>
<form id="near-city-form"><label for="near-city">City or place</label><input id="near-city" type="text" placeholder="e.g. Bangkok, Tokyo, Amsterdam" autocomplete="off" maxlength="80"><button class="near-btn" type="submit">Search</button></form>
<p class="muted">The city search matches places already in the registry. It runs in your browser and uses no map or geocoding service.</p></details>
<div id="near-status" class="near-status" role="status" aria-live="polite" hidden></div>
<ul class="near-list" id="near-list"></ul>
<button type="button" class="near-btn" id="near-more" hidden>Show 20 more</button>
<div id="near-chains"></div>
<div id="near-cw"></div>
<p class="muted">${located} of ${entries.length} entries have a map point. Entries without one are shown as country-wide rules. Distances are straight-line from a representative point, so a large area may cover you even if its point is far away. <b>Informational only, not legal advice.</b> “Not stated” never means allowed; local law and on-site signs still apply. For an exact spot, use <a href="../check.html">Can I record here?</a></p>
<script src="../growth/near.js"></script>` }));
  urls.push('/near/');
}

// ---------- shared client scripts ----------
fs.mkdirSync(path.join(out, 'growth'), { recursive: true });
for (const f of fs.readdirSync(path.join(root, 'web/growth'))) fs.copyFileSync(path.join(root, 'web/growth', f), path.join(out, 'growth', f));
fs.copyFileSync(path.join(root, 'web/growth/embed.js'), path.join(out, 'embed.js'));
write('lib/validate.browser.js', `// Browser build of lib/validate.js (same code, wrapped). Exposes window.PlaceRulesValidate(doc) -> {valid, errors}.\n(function(){var module={exports:{}};\n${fs.readFileSync(path.join(root, 'lib/validate.js'), 'utf8')}\nwindow.PlaceRulesValidate=module.exports.validate;})();\n`);
const scripts = (up, extra) => `<script>window.OPR_SITE=${JSON.stringify(SITE)};window.OPR_REPO=${JSON.stringify(REPO)};</script>
<script src="${up}vendor/qrcode.js"></script><script src="${up}lib/validate.browser.js"></script><script src="${up}growth/common.js"></script>${extra.map((f) => `<script src="${up}growth/${f}"></script>`).join('')}`;
const sel = (id, label, blank = 'not stated') => `<label>${label}<select id="${id}"><option value="">${blank}</option><option>prohibited</option><option>restricted</option><option>allowed</option></select></label>`;
const FORM_CSS = `<style>.f label{display:block;font-weight:600;font-size:14px;margin-top:10px}.f input,.f select,.f textarea{padding:7px;border:1px solid #ccc;border-radius:6px;font:inherit;width:100%;box-sizing:border-box;font-weight:400}
.f textarea{min-height:64px}.g2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}.g5{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
@media(max-width:640px){.g5,.g3{grid-template-columns:1fr 1fr}}.step{font-size:13px;color:#1a5fb4;font-weight:700;text-transform:uppercase;margin-top:16px}</style>`;

// R1: generator
write('new/index.html', page({ rel: 'new/index.html', depth: 1, title: 'Create your place-rules.json: free generator for camera-glasses, recording & drone rules · OpenPlaceRules',
  desc: 'Six questions, one valid /.well-known/place-rules.json. Start from a template (Dutch AP house-rule text, café, gym, Thai temple, event, school), then print a matching door sign.',
  body: `${FORM_CSS}<h1>Make your place-rules.json</h1>
<p>Six questions. You get the file devices and AI agents read, a matching door sign, and a badge. Free, no account, nothing leaves your browser.</p>
<div class="f box"><label>Start from a template<select id="preset"><option value="">(blank)</option><option value="nl_ap">Netherlands: official Dutch AP standard house-rule text (19 Nov 2026; English is unofficial and needs native review)</option>
<option value="cafe">Café / restaurant</option><option value="gym">Gym / pool / changing rooms</option><option value="temple">Thai temple / place of worship (EN + ไทย; Thai wording needs native review)</option><option value="event">Event or conference (temporary)</option><option value="school">School</option></select></label>
<div class="step">1 · The place</div><div class="g2"><label>Name<input id="name" placeholder="Example Café"></label><label>Website domain<input id="dom" placeholder="mycafe.co.th"></label></div>
<label>Address (optional)<input id="addr"></label>
<div class="step">2 · Where it applies</div><div class="g3"><label>Latitude<input id="lat" inputmode="decimal"></label><label>Longitude<input id="lng" inputmode="decimal"></label><label>Radius (m)<input id="rad" value="50" inputmode="numeric"></label></div>
<button class="btn alt" id="me" type="button">Use my location</button> <span class="muted">Optional. Lets apps answer “can I record here?” for this exact spot.</span>
<div class="step">3 · The rules</div><div class="g5">${FORM_ACTS.map((a) => sel('r_' + a, LABEL[a])).join('')}</div>
<p class="muted">“Not stated” makes no claim, and readers never treat it as allowed.</p>
<div class="step">4 · Conditions</div><label>What does “restricted” mean here? (any language)<textarea id="cond"></textarea></label>
<div class="step">5 · Exceptions</div><label>e.g. accessibility devices (max 500 characters)<textarea id="exc"></textarea></label>
<div class="step">6 · Contact &amp; timing</div><div class="g2"><label>Contact e-mail<input id="email" type="email"></label><label>Policy page URL<input id="curl" placeholder="https://…"></label></div>
<div class="g3"><label>Temporary? Ends on<input id="exp" type="date"></label><label>Time zone<input id="tz"></label><label>Sign language<select id="lang"><option value="en">English</option><option value="th">English + ไทย (needs native review)</option><option value="nl">English + Nederlands (needs native review)</option></select></label></div>
<label>Source (your public policy page, if any)<input id="src" placeholder="https://…"></label></div>
<div class="box"><b>Your file</b> <span id="status"></span><pre id="out"></pre>
<button class="btn" id="dl">Download place-rules.json</button><a class="btn alt" id="signlink" href="../sign.html">Make the matching door sign</a></div>
<div class="box"><b>Publish it</b> at <code id="where"></code>
<ul><li><b>Any web host / cPanel / Netlify / Cloudflare Pages / GitHub Pages:</b> create a <code>.well-known</code> folder at the site root and upload the file (GitHub Pages also needs a <code>.nojekyll</code> file or an <code>include: [".well-known"]</code> line in <code>_config.yml</code>).</li>
<li><b>WordPress (self-hosted):</b> upload via your host's file manager or SFTP into <code>public_html/.well-known/</code>. On WordPress.com you need a plan that allows file uploads by SFTP.</li>
<li><b>Shopify, Squarespace, Wix:</b> these hosted builders generally don't let you place files under <code>/.well-known/</code>. Use the DNS method on the <a href="../verify/">verify page</a> to prove the domain is yours, or host the file on any domain you control.</li></ul>
Then <a href="../verify/">verify your place</a> so your file overrides anything reported about you.<br><b>Badge for your site:</b><pre id="badge"></pre></div>
${scripts('../', ['new.js'])}` }));
urls.push('/new/');

// R2: sign
write('sign.html', page({ rel: 'sign.html', depth: 0, title: 'Free printable “No camera glasses” door sign with QR (English, ไทย, Nederlands) · OpenPlaceRules',
  desc: 'Print an A4, A5 or sticker sign for camera glasses, recording, AI capture, robots and drones, with a QR code to the machine-readable rules. Free, no sign-up.',
  body: `${FORM_CSS}<style>
@media print{header,footer,.noprint{display:none!important}main{max-width:none;margin:0;padding:0}body{background:#fff}#sign{border:0!important;margin:0!important}}
@page{size:A4;margin:12mm}body[data-size=a5] #sign{max-width:520px}body[data-size=sticker] #sign{max-width:340px;padding:14px}body[data-size=sticker] .sh{font-size:22px}body[data-size=sticker] .sr{font-size:15px}
#sign{background:#fff;border:3px solid #111;border-radius:16px;padding:30px;margin:18px 0;max-width:720px;color:#111}.sh{font-size:40px;font-weight:800;line-height:1.1}.st{font-size:20px;margin:6px 0 16px;color:#333}.st small,.sl small,.sv small{font-size:.75em;font-weight:500}
.sr{display:flex;align-items:center;gap:14px;font-size:24px;padding:10px 0;border-top:1px solid #ddd}.si{font-size:34px;width:44px;text-align:center}.sl{flex:1}.sv{color:#fff;font-weight:800;padding:6px 14px;border-radius:10px;text-align:center;min-width:150px}
.sn{font-size:17px;margin:12px 0 0}.sq{display:flex;gap:14px;align-items:center;margin-top:16px;font-size:13px;color:#333}</style>
<h1 class="noprint">Free door sign</h1><p class="noprint">One sign people can read, one file machines can read, both saying the same thing. Print it, tape it by the door. Made from your <a href="new/">place-rules.json</a>, or start here.</p>
<div class="f box noprint"><div class="g2"><label>Venue name<input id="name" value="Our venue"></label><label>Your website domain (QR points to your rules file)<input id="dom" placeholder="mycafe.co.th"></label></div>
<div class="g5">${FORM_ACTS.map((a) => sel('r_' + a, LABEL[a], 'leave off sign')).join('')}</div>
<label>Note on the sign (optional)<input id="note" placeholder="Accessibility devices: please ask staff."></label>
<div class="g2"><label>Language<select id="lang"><option value="en">English</option><option value="th">English + ไทย (needs native review)</option><option value="nl">English + Nederlands (needs native review)</option></select></label>
<label>Size<select id="size"><option value="a4">A4 poster</option><option value="a5">A5 / counter card</option><option value="sticker">Sticker / door label</option></select></label></div></div>
<div id="sign"></div>
<p class="noprint"><button class="btn" id="print">Print</button> <a class="btn alt" href="new/">Make the machine-readable file</a></p>
<p class="muted noprint">For use by the venue itself. A sign made here states your own house rules; it does not create or confirm a legal rule. Thai and Dutch translations are ours and <strong>need native review</strong> before you print many copies or treat them as official wording. The Dutch AP generator template uses the official standard text from the Autoriteit Persoonsgegevens (19 Nov 2026); any English rendering of that text is unofficial and also needs native review.</p>
${scripts('', ['sign.js'])}` }));

// R4: claim + submit (static edition; the Node server in server.js does the same with a real API when hosted)
write('claim.html', page({ rel: 'claim.html', depth: 0, title: 'Claim your place: verify your domain and publish your own rules · OpenPlaceRules',
  desc: 'Prove you run a place (DNS TXT, meta tag or the well-known file) so your own place-rules.json overrides anything reported about you.',
  body: `${FORM_CSS}<h1>Claim your place</h1><p><b>Already listed?</b> Use <a href="verify/">Verify your place</a> instead: it marks your existing entry verified by owner with a file or a DNS record, checked automatically. This page is for places that want to publish a new rules file of their own.</p><p>Your own file always wins over anything we reported. Three steps, no account.</p>
<div class="f box"><label>Your domain<input id="dom" placeholder="mycafe.co.th"></label><label>Registry entry you're claiming (optional)<input id="entry" placeholder="e.g. the id in the page URL /p/&lt;id&gt;/"></label></div>
<div id="steps" style="display:none"><div class="box"><b>1 · Publish your file</b> at <code>https://<span class="d"></span>/.well-known/place-rules.json</code> (<a href="new/">make one</a>). Put this in it: <code>"verification": {"method": "well-known", "token": "<span class="t"></span>"}</code></div>
<div class="box"><b>2 · Or prove the domain another way</b> (useful on Shopify, Squarespace or Wix):<br>
DNS TXT record at <code>_place-rules.<span class="d"></span></code> with value <code>place-rules-verification=<span class="t"></span></code><br>
or in your home page's <code>&lt;head&gt;</code>: <code>&lt;meta name="place-rules-verification" content="<span class="t"></span>"&gt;</code></div>
<div class="box"><b>3 · Check and send</b><br><button class="btn" id="go">Check now</button><div id="result" style="margin:8px 0"></div><div id="send"></div>
<p class="muted">The token is kept in this browser only. A maintainer re-checks your domain server-side before your entry is marked “verified by owner”. Until the hosted registry is live, claims go through the project's public issue tracker.</p></div></div>
${scripts('', ['claim.js'])}` }));
write('submit.html', page({ rel: 'submit.html', depth: 0, title: 'Report a rule for camera glasses, recording, robots or drones · OpenPlaceRules',
  desc: 'Saw a “no smart glasses” sign or a new drone rule? Report it with a public source. Every report is checked before it is published.',
  body: `${FORM_CSS}<h1>Report a rule</h1><p>Seen a sign, a policy or a new law? Every report needs a public source and is checked before it goes in the registry.</p>
<div class="f box"><div class="g2"><label>Place or rule name<input id="name"></label><label>Country code<input id="country" maxlength="2" placeholder="TH"></label></div>
<div class="g2"><label>Latitude<input id="lat"></label><label>Longitude<input id="lng"></label></div>
<div class="g5">${FORM_ACTS.map((a) => sel('r_' + a, LABEL[a])).join('')}</div>
<label>What does the rule say?<textarea id="summary"></textarea></label><label>Public source URL<input id="src" placeholder="https://…"></label><label>Your name or handle for credit (optional)<input id="by"></label></div>
<div class="box"><span id="status"></span><div id="send" style="margin-top:8px"></div></div>
${scripts('', ['submit.js'])}` }));

// R5: embed (iframe target) + offline bundle
write('embed.html', `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>OpenPlaceRules embed</title><style>body{margin:0;font:14px/1.4 system-ui,sans-serif;color:#1c1c1c;padding:10px 12px}a{color:#1a5fb4}.v{display:inline-block;color:#fff;font-weight:700;padding:2px 9px;border-radius:8px;text-transform:capitalize}.m{color:#666;font-size:12px}</style></head><body>
<div id="o" class="m">Checking…</div><script src="lib/core.js"></script><script>
const L=${JSON.stringify(LABEL)},C=${JSON.stringify(COLOR)},P=new URLSearchParams(location.search),esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
fetch('data/seed.json').then(r=>r.json()).then(d=>{const o=document.getElementById('o');let h='';
if(P.get('id')){const e=d.entries.find(x=>x.id===P.get('id'));if(!e){o.textContent='Unknown place';return}
h='<b>'+esc(e.name)+'</b>'+(e.status==='proposed'?' <span class="m">· proposed, not in force</span>':'')+(e.applies_at==='own_sites'?' <span class="m">· applies only at its own sites</span>':'')+'<br>'+Object.keys(e.rules).map(a=>L[a]+': <span class="v" style="background:'+C[e.rules[a]]+'">'+e.rules[a]+'</span>').join(' ')+'<br><a target="_blank" rel="noopener" href="p/'+encodeURIComponent(e.id)+'/">Source &amp; details</a>';}
else{const a=L[P.get('a')]?P.get('a'):'camera_glasses',r=PlaceRulesCore.check(d.entries,{lat:+P.get('lat'),lng:+P.get('lng'),activity:a});
var shown={allowed:'source: permitted',restricted:'source: restricted',prohibited:'source: not permitted',unknown:'no rule found'};h='<b>'+L[a]+' here:</b> <span class="v" style="background:'+(C[r.answer]||'#7f8c8d')+'">'+(shown[r.answer]||r.answer)+'</span><br>'+esc(r.explanation).slice(0,180)+(r.chains_and_operators&&r.chains_and_operators.length?'<br><span class="m">'+r.chains_and_operators.length+' chain/operator rule(s) nearby apply only at their own sites.</span>':'')+'<br><a target="_blank" rel="noopener" href="check.html?lat='+r.query.lat+'&lng='+r.query.lng+'&a='+a+'">Details</a>';}
o.className='';o.innerHTML=h+' <span class="m">· <a target="_blank" rel="noopener" href="./">OpenPlaceRules</a> · not legal advice · <a target="_blank" rel="noopener" href="terms.html">Terms</a></span>';}).catch(()=>{document.getElementById('o').textContent='Rules unavailable'});
</script></body></html>`);
const stamp = String(seed.generated || TODAY).slice(0, 10);
write(`data/bundle-${stamp}.json`, JSON.stringify(Object.assign({ bundle: stamp, license: 'ODbL-1.0', attribution: 'OpenPlaceRules contributors; sources linked per entry' }, seed)));
write('data/bundle-latest.json', JSON.stringify({ latest: `data/bundle-${stamp}.json`, generated: seed.generated, count: entries.length }));

// R12: CSV + stats for journalists;  R9: adoption counter
const csvq = (v) => { const t = v == null ? '' : String(v); return /[",\n]/.test(t) ? '"' + t.replace(/"/g, '""') + '"' : t; };
write('data/places.csv', ['id,name,kind,country,region,lat,lng,' + ACTS.join(',') + ',status,expires,verification,source_type,source_url,retrieved,checked_at,valid_until,source_hash,needs_reread']
  .concat(entries.map((e) => [e.id, e.name, e.kind, e.country, e.region, e.location && e.location.lat, e.location && e.location.lng, ...ACTS.map((a) => e.rules[a] || ''),
    e.status, e.expires, e.verification, e.source && e.source.type, e.source && e.source.url, e.retrieved, e.freshness && e.freshness.checked_at, e.freshness && e.freshness.valid_until, e.freshness && e.freshness.source_hash, e.freshness && e.freshness.needs_reread].map(csvq).join(','))).join('\n') + '\n');
const ownerVerified = entries.filter((e) => /^verified/.test(e.verification || ''));
const stats = siteStats.compute(seed);
// Weekly source-link check timestamp, so API users see when sources were last checked next to the counts.
stats.link_check_run_at = FRESH.last_link_check ? FRESH.last_link_check.run_at : null;
stats.link_check_url = `${SITE}/data/freshness.json`;
write('data/stats.json', JSON.stringify(stats, null, 2));
write('api/stats.json', JSON.stringify(stats, null, 2));
// Share cards: /og/<id>.png for every entry (scripts/build_og.js, cached by content hash in .og-cache/)
require(path.join(root, 'scripts/build_og.js')).renderAll(out, entries);
// Static versioned API: /api/v1/ (lib/api_v1.js), described by the hand-written web/api/v1/openapi.json
const apiV1 = require(path.join(root, 'lib/api_v1.js')).build(out, seed, { site: SITE });
fs.copyFileSync(path.join(root, 'web/api/v1/openapi.json'), path.join(out, 'api/v1/openapi.json'));
// City packs: /api/packs/<corridor>.json (sf-bay-area, london, nyc) and /api/packs/index.json (lib/corridors.js)
require(path.join(root, 'lib/corridors.js')).buildPacks(out, seed, { site: SITE });
write('stats/index.html', page({ rel: 'stats/index.html', depth: 1, title: `Smart-glasses, recording & drone rules: ${entries.length} places, ${countries.length} jurisdictions · OpenPlaceRules`,
  desc: `Open statistics: ${entries.length} source-linked rules in ${countries.length} jurisdictions; ${ownerVerified.length} places publish their own verified file.`,
  body: `<h1>The numbers</h1><div class="rules"><div class="rule prohibited"><b>Places publishing their own file</b><span>${ownerVerified.length}</span></div>
<div class="rule allowed"><b>Source-linked rules</b><span>${entries.length}</span></div><div class="rule restricted"><b>Jurisdictions</b><span>${countries.length}</span></div><div class="rule unspecified"><b>Official sources</b><span>${stats.official_sources}</span></div></div>
<p>${ownerVerified.length ? `${ownerVerified.length} places publish and verify their own <code>place-rules.json</code>.` : 'No place has published and verified its own file yet. <a href="../new/">Be the first</a>: the first 10 are listed here by name.'}</p>
<table><tr><th>Activity</th><th>prohibited</th><th>restricted</th><th>source: permitted</th></tr>${ACTS.map((a) => `<tr><td>${LABEL[a]}</td>${['prohibited', 'restricted', 'allowed'].map((v) => `<td>${stats.by_activity[a][v]}</td>`).join('')}</tr>`).join('')}</table>
<p>By jurisdiction: ${countries.map((cc) => `<a href="../c/${cc.toLowerCase()}/">${esc(cname(cc))}</a> ${byCountry[cc].length}`).join(' · ')}</p>
<p>Download: <a href="../data/places.csv">places.csv</a> · <a href="../data/stats.json">stats.json</a> · <a href="../data/bundle-${stamp}.json">full bundle (${stamp})</a> · licence ODbL-1.0, please credit “OpenPlaceRules”.</p>` }));
urls.push('/stats/');

const year = String(seed.generated || TODAY).slice(0, 4);
const cgN = entries.filter((e) => e.rules.camera_glasses).length;
const kindTally = (act, val) => {
  const c = {};
  for (const e of entries) if (e.rules[act] === val) c[e.kind] = (c[e.kind] || 0) + 1;
  return Object.entries(c).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
};
const kindList = (rows) => rows.slice(0, 6).map(([k, n]) => `${n} ${k.replace(/_/g, ' ')}`).join(', ');
write('press/index.html', page({ rel: 'press/index.html', depth: 1,
  title: `Press · OpenPlaceRules (${entries.length} places, ${countries.length} jurisdictions)`,
  desc: `Open, source-linked registry of what public sources say about camera glasses, recording, AI capture, robots and drones at a place. ${entries.length} entries in ${countries.length} jurisdictions. Contact hello@openplacerules.org.`,
  jsonld: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Press · OpenPlaceRules', url: SITE + '/press/', description: 'Press information, statistics, citation and licence for the OpenPlaceRules registry.', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' }, email: 'hello@openplacerules.org' },
  body: `<h1>Press</h1>
<p>OpenPlaceRules is an open registry and a robots.txt-style specification for the physical world. It records what public sources say about camera glasses, recording, AI capture, robots and drones at a place, and it defines a machine-readable file that a place can publish at <code>/.well-known/place-rules.json</code>.</p>
<p>Every registry entry links to its source. Entries are reported from those sources and are unverified by the owner of the place unless marked otherwise. The registry is not legal advice. An omitted activity is unspecified and does not mean permitted.</p>
<h2 id="published-articles">Published articles</h2>
<p><a href="https://www.suasnews.com/2026/12/openplacerules-launches-open-registry-for-local-drone-flight-rules/">OpenPlaceRules Launches Open Registry for Local Drone Flight Rules</a><br>
<span class="muted">sUAS News · <time datetime="2026-12-30">30 December 2026</time></span></p>
<p>Our piece on why OpenPlaceRules started, published by sUAS News.</p>
<h2>Latest figures</h2>
<p class="muted">Taken from the published dataset (generated ${esc(stats.generated)}). These numbers are also at <a href="../data/stats.json"><code>/data/stats.json</code></a> and at the stable URL <a href="../api/stats.json"><code>/api/stats.json</code></a>.</p>
<div class="rules"><div class="rule allowed"><b>Source-linked rules</b><span>${entries.length}</span></div><div class="rule restricted"><b>Jurisdictions</b><span>${countries.length}</span></div><div class="rule unspecified"><b>Official sources</b><span>${stats.official_sources}</span></div><div class="rule prohibited"><b>Owner-verified</b><span>${ownerVerified.length}</span></div></div>
<table><tr><th>Activity</th><th>source: not permitted</th><th>source: restricted</th><th>source: permitted</th></tr>${ACTS.map((a) => `<tr><td>${LABEL[a]}</td>${['prohibited', 'restricted', 'allowed'].map((v) => `<td>${stats.by_activity[a][v]}</td>`).join('')}</tr>`).join('')}</table>
<p>By jurisdiction: ${countries.map((cc) => `<a href="../c/${cc.toLowerCase()}/">${esc(cname(cc))}</a> ${byCountry[cc].length}`).join(' · ')}</p>
<h2>Notable findings</h2>
<ul>
<li>Of ${cgN} entries that state a camera-glasses rule, <b>${stats.by_activity.camera_glasses.prohibited}</b> sources say they are not permitted, ${stats.by_activity.camera_glasses.restricted} say they are restricted, and ${stats.by_activity.camera_glasses.allowed} say they are permitted.${kindTally('camera_glasses', 'prohibited').length ? ' Places where sources say camera glasses are not permitted include ' + kindList(kindTally('camera_glasses', 'prohibited')) + '.' : ''}</li>
<li><b>${stats.by_activity.drones.prohibited}</b> entries report that drones are not permitted, and ${stats.by_activity.drones.restricted} report they are restricted.</li>
<li>${stats.by_activity.recording.prohibited} entries report that photography or recording is not permitted, and ${stats.by_activity.recording.restricted} report it is restricted.</li>
<li>${stats.official_sources} of ${entries.length} entries cite an official source. ${ownerVerified.length ? ownerVerified.length + ' ' + (ownerVerified.length === 1 ? 'place has' : 'places have') + ' published and verified ' + (ownerVerified.length === 1 ? 'its' : 'their') + ' own <code>place-rules.json</code>.' : 'No place has yet published and verified its own <code>place-rules.json</code>.'}</li>
</ul>
<p>See the <a href="../stats/">statistics page</a>, the <a href="../places/">place index</a>, or a jurisdiction page such as <a href="../c/us/">the United States</a>.</p>
<h2>How to cite</h2>
<p>Please credit “OpenPlaceRules” and link to <a href="${SITE}/">${SITE}/</a>, or to the specific place page or dataset you used.</p>
<p>Suggested citation:</p>
<pre>OpenPlaceRules (${year}). Open registry of place rules. ${SITE}/. Data available under ODbL-1.0; specification under CC-BY-4.0.</pre>
<p><a href="https://doi.org/10.5281/zenodo.24586418"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24586418.svg" alt="DOI 10.5281/zenodo.24586418"></a></p>
<pre>OpenPlaceRules (2026). OpenPlaceRules registry snapshot (2026-11-27). Zenodo. https://doi.org/10.5281/zenodo.24586418. Data available under ODbL-1.0.</pre>
<p>Dated snapshot for citation and archival reuse: <a href="https://doi.org/10.5281/zenodo.24586418">https://doi.org/10.5281/zenodo.24586418</a> · <a href="https://zenodo.org/records/24586418">Zenodo record</a> · <a href="https://github.com/openplacerules/dataset/releases/latest">Download the dataset</a> (<code>seed.json</code>, <code>places.csv</code>, attribution and the ODbL-1.0 licence). The concept DOI, which always resolves to the latest version, is <a href="https://doi.org/10.5281/zenodo.24586417">10.5281/zenodo.24586417</a>. Live figures stay at the links below.</p>
<p>Machine-readable downloads: <a href="../api/stats.json">/api/stats.json</a> · <a href="../data/stats.json">stats.json</a> · <a href="../data/places.csv">places.csv</a> · <a href="../data/seed.json">full dataset (seed.json)</a> · <a href="../data/bundle-latest.json">latest bundle</a>.</p>
<h2>Licence</h2>
<ul>
<li>Specification: <a href="../licenses/CC-BY-4.0.txt">CC-BY-4.0</a></li>
<li>Data: <a href="../licenses/ODbL-1.0.txt">ODbL-1.0</a> — please credit “OpenPlaceRules” and keep the source links on each entry.</li>
<li>Code: MIT — see the <a href="../LICENSE.txt">licence file</a> for how the three parts fit together.</li>
</ul>
<h2>Contact</h2>
<p>Email <a href="mailto:hello@openplacerules.org">hello@openplacerules.org</a>. Follow <a href="https://x.com/openplacerules" rel="me">@openplacerules on X</a>. To correct an entry or claim a place, use the links on that place’s page or open an issue in the <a href="${REPO}">public repository</a>.</p>` }));
urls.push('/press/');

function basicMd(s) {
  return s.trim().split(/\n{2,}/).map((block) => {
    const t = block.trim();
    if (!t) return '';
    if (/^# /.test(t)) return '';
    const inline = (x) => esc(x)
      .replace(/\[([^\]]+)\]\((https?:[^)]+|mailto:[^)]+)\)/g, '<a href="$2">$1</a>')
      .replace(/\n/g, '<br>');
    if (/^## /.test(t)) return '<h2>' + inline(t.replace(/^## /, '')) + '</h2>';
    return '<p>' + inline(t) + '</p>';
  }).join('\n');
}
const issuesFirst = REPO + '/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22';
const discussions = REPO + '/discussions';
write('contribute/index.html', page({ rel: 'contribute/index.html', depth: 1,
  title: 'Contribute · OpenPlaceRules',
  desc: 'Add a sourced place rule, pick a good first issue, join Discussions, or claim a venue listing on OpenPlaceRules.',
  jsonld: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Contribute · OpenPlaceRules', url: SITE + '/contribute/', description: 'How to add a sourced rule, claim a place, or pick a good first issue.', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
  body: `<h1>Contribute</h1>
<p>OpenPlaceRules is an open, free registry and file format (<code>/.well-known/place-rules.json</code>) that lets places say whether camera glasses, recording, AI capture, robots and drones are allowed. Every entry cites a public source. The rules are informational, not legal advice. An omitted activity is unspecified and never means permitted.</p>
<h2>Start here</h2>
<p>Community conversation is in <a href="${discussions}">GitHub Discussions</a>. Read the <a href="${discussions}/12">Start here</a> post, then pick a path below. Please follow our <a href="${REPO}/blob/main/CODE_OF_CONDUCT.md">Code of Conduct</a>.</p>
<ul>
<li><b>Add a sourced rule</b> for a place you know, using the <a href="../new/">generator</a>. Open an <a href="${REPO}/issues/new?template=report.md">Add a place rule (with source)</a> issue, a Discussions thread, or a pull request. Sourcing standard: link an official page, sign or document; no guesses.</li>
<li><b>Most-wanted places</b> — places people asked for that still need a source: <a href="../wanted/">see the list</a>.</li>
<li><b>Good first issues</b> — planned, self-contained tasks: <a href="${issuesFirst}">open good first issues</a>.</li>
<li><b>Correct an entry</b> — each place page has “Report a correction”, which opens a <a href="${REPO}/issues/new?template=correction.md">Report a wrong rule</a> issue.</li>
<li><b>Build an integration</b> (MCP, app or glasses SDK) and share it in <a href="${discussions}/categories/integrations">Discussions → Integrations</a>.</li>
<li><b>Run a venue?</b> <a href="../verify/">Verify your listing</a>: if you're already listed, prove you control the official domain with a file or a DNS record. The verify page walks through the accepted methods. To publish a brand-new rules file, use the <a href="../new/">generator</a>. More detail is in <a href="${REPO}/blob/main/CONTRIBUTING.md">CONTRIBUTING.md</a>.</li>
</ul>
<h2>Discussions</h2>
<ul>
<li><a href="${discussions}/categories/announcements">Announcements</a> — updates from maintainers</li>
<li><a href="${discussions}/categories/add-a-place">Add a place</a> — suggest a place, or ask about an existing entry</li>
<li><a href="${discussions}/categories/spec-ideas">Spec ideas</a> — spec and schema</li>
<li><a href="${discussions}/categories/integrations">Integrations</a> — things you have built (MCP, apps, glasses SDKs)</li>
<li><a href="${discussions}/categories/venues-owners">Venues &amp; owners</a> — for venues and owners, including help with a claim</li>
<li><a href="${discussions}/categories/polls">Polls</a> — quick community votes</li>
</ul>
<p>Please use the category that fits. Do not post the same text in more than one place.</p>
<h2>Credits</h2>
<p>Merged contributors are listed on the <a href="../credits/">credits page</a> only if they opt in. The separate <a href="../leaderboard/">contributor leaderboard</a> recognizes public GitHub contributions; email hello@openplacerules.org to be removed from it. Code is MIT, the spec CC-BY-4.0 and the data ODbL-1.0.</p>` }));
urls.push('/contribute/');

const creditsMd = fs.readFileSync(path.join(root, 'CREDITS.md'), 'utf8');
write('CREDITS.md', creditsMd);
write('credits/index.html', page({ rel: 'credits/index.html', depth: 1,
  title: 'Credits · OpenPlaceRules',
  desc: 'Opt-in credits for people who contribute to OpenPlaceRules. Names are listed only when the contributor asks.',
  jsonld: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Credits · OpenPlaceRules', url: SITE + '/credits/', description: 'Opt-in contributor credits for OpenPlaceRules.', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
  body: `<h1>Credits</h1>
${basicMd(creditsMd)}
<p class="muted">This page is built from <a href="${REPO}/blob/main/CREDITS.md">CREDITS.md</a>.</p>` }));
urls.push('/credits/');


// R8: /changes + Atom feed (built from the dataset's own dates, so it needs no runtime state)
const soon = new Date(Date.now() + 60 * 864e5).toISOString().slice(0, 10);
const inForce = (e) => (!e.expires || e.expires >= TODAY) && (!e.effective_from || e.effective_from <= TODAY) && e.status !== 'expired' && e.status !== 'ended';
const expiring = entries.filter((e) => e.expires && e.expires >= TODAY && e.expires <= soon).sort((a, b) => a.expires.localeCompare(b.expires));
const expired = entries.filter((e) => e.expires && e.expires < TODAY).sort((a, b) => b.expires.localeCompare(a.expires));
const upcoming = entries.filter((e) => e.effective_from && e.effective_from > TODAY).sort((a, b) => a.effective_from.localeCompare(b.effective_from));
const recent = entries.filter((e) => e.effective_or_reported_date && e.effective_or_reported_date <= TODAY).sort((a, b) => b.effective_or_reported_date.localeCompare(a.effective_or_reported_date)).slice(0, 40);
const datedProhibited = (needGlasses) => entries.filter((e) => inForce(e) && e.effective_or_reported_date && e.effective_or_reported_date <= TODAY && (needGlasses ? e.rules.camera_glasses === 'prohibited' : ACTS.some((a) => e.rules[a] === 'prohibited'))).sort((a, b) => b.effective_or_reported_date.localeCompare(a.effective_or_reported_date) || a.name.localeCompare(b.name));
const glassBans = datedProhibited(true), anyBans = datedProhibited(false);
const botwPool = glassBans.length ? glassBans : anyBans;
const botwDate = botwPool[0] && botwPool[0].effective_or_reported_date;
const botw = botwDate ? botwPool.filter((e) => e.effective_or_reported_date === botwDate) : [];
const botwIds = new Set(botw.map((e) => e.id));
const tagsOf = (e, bucket) => {
  const t = [];
  if (botwIds.has(e.id)) t.push('botw');
  for (const a of ACTS) if (e.rules[a]) t.push(a);
  if (bucket) t.push(bucket);
  if (e.rules.camera_glasses === 'prohibited' || e.rules.recording === 'prohibited' || e.rules.drones === 'prohibited') t.push('ban');
  return t.join(' ');
};
const li = (e, d, bucket) => `<li data-tags="${tagsOf(e, bucket)}"><a href="../p/${e.id}/">${esc(e.name)}</a> <span class="muted">(${esc(cname(e.country))}${d ? ', ' + esc(d) : ''})</span> ${botwIds.has(e.id) ? '<span class="pill botw">Ban of the Week</span> ' : ''}${ACTS.filter((a) => e.rules[a]).map((a) => `<span class="pill ${e.rules[a]}">${SHORT[a]}: ${displayVal(e.rules[a])}</span>`).join('')}</li>`;
const siteChanges = JSON.parse(fs.readFileSync(path.join(root, 'data/site-changes.json'), 'utf8')).updates
  .slice().sort((a, b) => b.date.localeCompare(a.date));
const siteLink = (u) => `<a href="..${esc(u)}">${esc(u)}</a>`;
const siteSect = siteChanges.length ? `<section data-section id="site-updates"><h2>Site and data updates</h2><ul>${siteChanges.map((c) => `<li data-tags="site" id="update-${esc(c.id)}"><b>${esc(c.date)}: ${esc(c.title)}.</b> ${esc(c.summary)}`
  + `${(c.commits || []).length ? ` <span class="muted">Commits: ${c.commits.map((h) => `<a href="${REPO}/commit/${esc(h)}"><code>${esc(h)}</code></a>`).join(', ')}.</span>` : ''}`
  + `${(c.links || []).length ? ` <span class="muted">See ${c.links.map(siteLink).join(', ')}.</span>` : ''}</li>`).join('')}</ul></section>` : '';
const sect = (h, list, f, bucket) => list.length ? `<section data-section><h2>${h}</h2><ul>${list.map((e) => li(e, f(e), bucket)).join('')}</ul></section>` : '';
const botwBox = botw.length ? `<div class="box" id="ban-of-the-week"><h2 style="margin-top:0">Ban of the Week</h2>
<p class="muted">The most recently dated in-force ${glassBans.length ? 'smart-glasses prohibition' : 'prohibition'} in the registry${botwDate ? ' (reported ' + esc(botwDate) + ')' : ''}. Source-linked, unverified by the owner, and not legal advice. Filter the list below, or <a href="?tag=botw">open this tag</a>.</p>
<ul>${botw.map((e) => li(e, e.effective_or_reported_date, 'botw')).join('')}</ul></div>` : '<div class="box" id="ban-of-the-week"><h2 style="margin-top:0">Ban of the Week</h2><p class="muted">No dated, in-force prohibition is in the registry yet.</p></div>';
const filterJs = `<script>(function(){var btns=[].slice.call(document.querySelectorAll('#chg-filters [data-filter]')),items=[].slice.call(document.querySelectorAll('#chg-list li[data-tags]')),sects=[].slice.call(document.querySelectorAll('#chg-list section[data-section]'));function apply(f){btns.forEach(function(b){b.classList.toggle('on',b.getAttribute('data-filter')===f)});items.forEach(function(li){var tags=(li.getAttribute('data-tags')||'').split(/\\s+/);li.hidden=!(f==='all'||tags.indexOf(f)!==-1)});sects.forEach(function(s){s.hidden=![].slice.call(s.querySelectorAll('li[data-tags]')).some(function(li){return !li.hidden})})}btns.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-filter');history.replaceState(null,'','?tag='+encodeURIComponent(f));apply(f)})});var q=new URLSearchParams(location.search).get('tag');apply(q&&btns.some(function(b){return b.getAttribute('data-filter')===q})?q:'all')})();</script>`;
write('changes/index.html', page({ rel: 'changes/index.html', depth: 1, title: 'Smart-glasses & drone ban tracker: new, expiring and expired rules · OpenPlaceRules',
  desc: 'Ban of the Week and a live, source-linked changelog of rules for camera glasses, recording, AI capture, robots and drones: new rules, temporary bans about to expire, and rules that ended.',
  body: `<h1>What changed</h1><p>New, expiring and ended rules, from the registry's own dates, plus dated site and data updates. Subscribe: <a href="../changes.xml">Atom/RSS feed</a>. New entries, by the date they were added, are on <a href="../recent/">Recently added</a> (<a href="../feed.xml">Atom</a>).</p>
<div class="box" id="freshness-summary"><b>Data updated ${esc(FRESH.data_updated)}.</b> ${FRESH.entries} entries; sources last read between ${esc(FRESH.source_last_read.oldest)} and ${esc(FRESH.source_last_read.newest)}${FRESH.last_link_check ? `; the weekly source-link check last ran ${esc(FRESH.last_link_check.date)}` : ''}. <a href="../developers/#freshness">Details</a>.</div>
${botwBox}
<div id="chg-filters" role="tablist" aria-label="Filter changes"><button type="button" data-filter="all">All</button><button type="button" data-filter="botw">Ban of the Week</button><button type="button" data-filter="camera_glasses">Smart glasses</button><button type="button" data-filter="drones">Drones</button><button type="button" data-filter="recording">Recording</button><button type="button" data-filter="expiring">Expiring</button><button type="button" data-filter="ban">All bans</button><button type="button" data-filter="site">Site updates</button></div>
<div id="chg-list">${siteSect}${sect('Expiring in the next 60 days', expiring, (e) => 'expires ' + e.expires, 'expiring')}${sect('Coming into force', upcoming, (e) => 'from ' + e.effective_from, 'upcoming')}
${sect('Newest rules', recent, (e) => e.effective_or_reported_date, 'new')}${sect('Ended', expired.slice(0, 20), (e) => 'ended ' + e.expires, 'ended')}</div>
${filterJs}` }));
urls.push('/changes/');
const feedItems = [...expiring.map((e) => ({ e, kind: 'Expiring', d: e.expires })), ...upcoming.map((e) => ({ e, kind: 'Coming into force', d: e.effective_from })), ...recent.map((e) => ({ e, kind: 'New', d: e.effective_or_reported_date }))];
const xml = (t) => esc(t);
write('changes.xml', `<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>OpenPlaceRules: rule changes</title><link href="${SITE}/changes/"/><link rel="self" href="${SITE}/changes.xml"/>
<id>${SITE}/changes.xml</id><updated>${new Date(seed.generated || Date.now()).toISOString()}</updated><author><name>OpenPlaceRules</name></author>
${siteChanges.map((c) => `<entry><title>${xml('Site update: ' + c.title)}</title><link href="${SITE}/changes/#update-${c.id}"/><id>${SITE}/changes/#update-${c.id}</id><updated>${c.date}T00:00:00Z</updated><summary>${xml(c.summary)}</summary></entry>`).join('\n')}
${feedItems.map(({ e, kind, d }) => `<entry><title>${xml(kind + ': ' + e.name)}</title><link href="${SITE}/p/${e.id}/"/><id>${SITE}/p/${e.id}/#${slug(kind)}-${d}</id><updated>${d}T00:00:00Z</updated><summary>${xml(e.summary)}</summary></entry>`).join('\n')}
</feed>\n`);

// Recently added: /recent/ plus Atom, RSS and JSON feeds.
// Added dates come from data/added-dates.json (scripts/build_added_dates.js), not from seed.json.
{
  const addedDates = added.loadDates(path.join(root, 'data'));
  const recentlyAdded = added.newest(entries, addedDates, { fallbackDate: TODAY, limit: added.LIMIT });
  const feedOpts = { site: SITE, cname, disclaimer: core.DISCLAIMER, updated: recentlyAdded[0] && recentlyAdded[0].added_at };
  const recentRows = recentlyAdded.map((row) => {
    const e = row.e;
    const src = e.source && e.source.url;
    const pub = (e.source && e.source.publisher) || src || 'source';
    return `<tr><td><time datetime="${esc(row.added_at)}">${esc(row.added_at)}</time></td>`
      + `<td><a href="../p/${esc(e.id)}/">${esc(e.name)}</a></td>`
      + `<td>${esc(added.jurisdictionOf(e, cname))}</td>`
      + `<td>${esc(added.statusLabel(e))}</td>`
      + `<td>${esc(e.summary || '')}</td>`
      + `<td>${src ? `<a href="${esc(src)}" rel="nofollow noopener">${esc(pub)}</a>` : ''}</td></tr>`;
  }).join('');
  write('recent/index.html', page({ rel: 'recent/index.html', depth: 1,
    title: 'Recently added place rules · OpenPlaceRules',
    desc: 'The newest source-linked entries in the OpenPlaceRules registry, by the date each was added. Atom, RSS and JSON feeds. Data is informational, not legal advice.',
    jsonld: { '@context': 'https://schema.org', '@type': 'CollectionPage', name: 'Recently added · OpenPlaceRules', url: SITE + '/recent/', description: 'The newest source-linked place rules, by the date each entry was added to the registry.', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
    body: `<h1>Recently added</h1>
<p>The newest entries in the registry, sorted by the date each was added, newest first. Each one is reported from a public source and is unverified by the owner unless its page says otherwise. Data is informational, not legal advice.</p>
<p>Subscribe: <a href="../feed.xml">Atom</a> · <a href="../rss.xml">RSS</a> · <a href="../recent.json">JSON</a>. Site updates and rules that are expiring or coming into force are on <a href="../changes/">What changed</a>.</p>
<table><thead><tr><th>Added</th><th>Place</th><th>Jurisdiction</th><th>Status</th><th>Summary</th><th>Source</th></tr></thead>
<tbody>${recentRows}</tbody></table>
<p class="muted">Showing the ${recentlyAdded.length} most recently added of ${entries.length} entries.</p>` }));
  write('feed.xml', added.atom(recentlyAdded, feedOpts));
  write('rss.xml', added.rss(recentlyAdded, feedOpts));
  write('recent.json', added.jsonFeed(recentlyAdded, feedOpts));
  urls.push('/recent/', '/feed.xml', '/rss.xml', '/recent.json');
}

// R3: badges
write('badge/published.svg', badgeSvg('place rules', 'published', '#1a5fb4'));
write('badge/verified.svg', badgeSvg('place rules', 'verified ✓', '#1e8449'));
for (const a of ACTS) for (const v of ['prohibited', 'restricted', 'allowed'])
  write(`badge/${a.replace(/_/g, '-')}-${v}.svg`, badgeSvg(LABEL[a].split(' /')[0].toLowerCase(), displayVal(v), COLOR[v]));
for (const e of ownerVerified) { // per-domain badge for owner-verified places: /badge/<domain>.svg
  const host = e.source && e.source.url ? new URL(e.source.url).host.replace(/^www\./, '') : null;
  if (host) write(`badge/${host}.svg`, badgeSvg('place rules', 'verified ✓', '#1e8449'));
}
// Venue badges explainer: /badges/
{
  write('badges/listed.svg', venueBadge.venueBadgeSvg('listed'));
  write('badges/owner-verified.svg', venueBadge.venueBadgeSvg('owner-verified'));
  write('badges/proposed.svg', venueBadge.venueBadgeSvg('proposed'));
  const ex = entries.find((e) => e.id === 'rijksmuseum') || entries.find((e) => venueBadge.badgeStatus(e) === 'listed') || entries[0];
  const sn = venueBadge.snippets(ex, SITE);
  const claimIssue = `${REPO}/issues/new?template=claim.md&labels=claim`;
  write('badges/index.html', page({ rel: 'badges/index.html', depth: 1,
    title: 'Place rules badge for your website · OpenPlaceRules',
    desc: 'A free "Place rules: OpenPlaceRules" badge for any place in the registry, with status listed or verified by owner. What it means, what it does not mean, and how a place becomes verified by owner.',
    jsonld: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Place rules badge · OpenPlaceRules', url: SITE + '/badges/', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
    body: `<h1>Place rules badge</h1>
<p>Every place in the registry has a small badge it can show on its own website. The badge links to the place's page on OpenPlaceRules, where visitors, apps and AI agents can read what sources say about camera glasses, recording, AI capture, robots and drones there.</p>
<p><img src="listed.svg" alt="Badge: Place rules: OpenPlaceRules, listed" height="20"> &nbsp; <img src="owner-verified.svg" alt="Badge: Place rules: OpenPlaceRules, verified by owner" height="20"></p>
<h2>What it means</h2>
<ul><li>The place has an entry in the open OpenPlaceRules registry, and the badge links to it.</li>
<li>The entry is source-linked: it says where each rule comes from and when it was retrieved.</li></ul>
<h2>What it does not mean</h2>
<ul><li>It is <b>not an endorsement</b> or certification of the place by OpenPlaceRules, and not a rating.</li>
<li>It is <b>not legal advice</b> and does not grant permission. Local law and the signs on site always come first. An activity that is not stated is unknown, not allowed.</li>
<li>A listed entry has not been checked by the place. It reports a public source and may be out of date. Please <a href="../contribute/">send a correction</a> if it is wrong.</li></ul>
<h2>The two statuses</h2>
<table><tr><th>Status</th><th>Meaning</th></tr>
<tr><td><img src="listed.svg" alt="listed" height="20"></td><td><b>listed</b>: reported from a public source and unverified by the owner. This is every entry until its place completes a claim.</td></tr>
<tr><td><img src="proposed.svg" alt="proposed, not in force" height="20"></td><td><b>proposed, not in force</b>: a listed entry whose official record shows the rule only under consideration (for example a council resolution to get a report), not adopted. It never decides a lookup.</td></tr>
<tr><td><img src="owner-verified.svg" alt="verified by owner" height="20"></td><td><b>verified by owner</b>: the operator proved control of the place's official domain on <a href="../verify/">/verify/</a>. A place's own badge also shows the date, for example “verified by owner ✓ 2026-12-01”. If the place also publishes a valid <code>/.well-known/place-rules.json</code>, its own rules replace the reported ones.</td></tr></table>
<p class="muted">The status is read at build time from each entry's <code>verification</code> field. An entry is verified by owner only when a committed record in <code>data/owner/</code> backs it, written by the automated check. Right now ${ownerVerified.length ? ownerVerified.length + ' place' + (ownerVerified.length === 1 ? ' is' : 's are') + ' verified by owner' : 'no place is verified by owner yet'}. The image URL and the status value <code>owner-verified</code> stay the same. The badge image updates by itself when the status changes, so you never need to change the snippet.</p>
<h2>How to become verified by owner</h2>
<ol><li>Open <a href="../verify/">Verify your place</a>, pick your entry and type your domain. The page gives you a token for that entry.</li>
<li>Publish the token on your domain: a small <code>/.well-known/place-rules.json</code> file, or a DNS TXT record at <code>_openplacerules.&lt;your domain&gt;</code>.</li>
<li>An automated check runs every day (or straight away if you ask on GitHub). When it finds the token, the entry and your badge read <b>verified by owner</b> with the date. No account and no maintainer approval are needed.</li></ol>
<p class="muted">Not listed yet? <a href="../claim.html">Claim your place</a> with your own rules file (<a href="${esc(claimIssue)}">claim issue</a>).</p>
<h2>Example</h2>
<p>The badge for <a href="../p/${esc(ex.id)}/">${esc(ex.name)}</a>:</p>
<p><a href="../p/${esc(ex.id)}/"><img src="../badge/${esc(ex.id)}.svg" alt="${esc(sn.alt)}" height="20"></a></p>
<label for="ex-html"><b>HTML</b></label> <button type="button" class="btn alt" data-copy="ex-html">Copy HTML</button>
<textarea id="ex-html" readonly rows="3" style="width:100%;font:13px ui-monospace,monospace">${esc(sn.html)}</textarea>
<label for="ex-md"><b>Markdown</b></label> <button type="button" class="btn alt" data-copy="ex-md">Copy Markdown</button>
<textarea id="ex-md" readonly rows="2" style="width:100%;font:13px ui-monospace,monospace">${esc(sn.markdown)}</textarea>
<p>To get the badge for your place, open its page from <a href="../places/">all places</a> or <a href="../near/">near me</a> and copy the snippet from the <b>Badge for your website</b> box. The image is a small self-contained SVG at <code>${esc(SITE)}/badge/&lt;id&gt;.svg</code>. It loads no fonts, scripts or trackers.</p>
<h2>Want more than a badge?</h2><p>The <a href="../widget/">place rules widget</a> shows all five rules, the source and the status on your site, with a script tag or an iframe.</p>
${copyJs}` }));
  urls.push('/badges/');
}
// /validate/ and /developers/
{
  const schemaText = fs.readFileSync(path.join(root, 'spec/place-rules.schema.json'), 'utf8');
  const validSample = JSON.parse(fs.readFileSync(path.join(root, 'spec/examples/museum-with-zones.json'), 'utf8'));
  const invalidSample = {
    spec: 'place-rules/0.1', updated: '2026-11-21T09:00:00+00:00',
    place: { name: 'Example Café', geometry: { type: 'Polygon', coordinates: [[[100.49, 13.75], [100.5, 13.75], [100.5, 13.76], [100.49, 13.76]]] } },
    rules: { camera_glasses: 'maybe', recording: 'restricted', selfies: 'allowed' },
    zones: [{ name: 'Terrace', hours: [{ days: ['weekend'], from: '25:00', to: '18:00' }], rules: { drones: 'prohibited' } }],
    contact: { email: 'not-an-email' }, opening_hours: '9-5',
  };
  const jsonTag = (id, v) => `<script type="application/json" id="${id}">${(typeof v === 'string' ? v : JSON.stringify(v)).replace(/</g, '\\u003c')}</script>`;
  const vcss = `<style>.good{border-color:#1e8449;background:#f0faf3}.bad{border-color:#c0392b;background:#fdf2f1}.errs li,.warns li{margin:4px 0}.errs code{color:#8a1c12}
textarea.src{width:100%;min-height:300px;font:13px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;padding:10px;border:1px solid #ccc;border-radius:8px;box-sizing:border-box}
.privacy{display:flex;gap:8px;align-items:flex-start;background:#eef5ff;border:1px solid #c9dcf5;border-radius:10px;padding:10px 12px}</style>`;
  write('validate/index.html', page({ rel: 'validate/index.html', depth: 1,
    title: 'Validate a place-rules.json file · OpenPlaceRules',
    desc: 'Paste or choose your /.well-known/place-rules.json and check it against the place-rules/0.1 JSON Schema, in your browser. Nothing is uploaded. Plus how to publish and verify the file.',
    jsonld: { '@context': 'https://schema.org', '@type': 'WebApplication', name: 'place-rules.json validator', url: SITE + '/validate/', applicationCategory: 'DeveloperApplication', operatingSystem: 'Any (web browser)', offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' } },
    body: `${vcss}<h1>Validate a place-rules.json file</h1>
<p class="privacy"><span aria-hidden="true">🔒</span><span><b>Nothing is uploaded.</b> The check runs in this browser tab against the <a href="../spec/place-rules.schema.json">place-rules/0.1 JSON Schema</a>, which is built into this page. Pasted text and chosen files stay on your device.</span></p>
<p><label for="file"><b>Choose a file</b></label> <input type="file" id="file" accept=".json,application/json"> or paste it below.
<br><button type="button" class="btn alt" data-sample="valid">Load a valid sample</button><button type="button" class="btn alt" data-sample="invalid">Load a sample with mistakes</button><button type="button" class="btn" id="check">Check</button></p>
<label for="src" class="muted">place-rules.json</label>
<textarea id="src" class="src" spellcheck="false" placeholder='{"spec": "place-rules/0.1", ...}'></textarea>
<div id="result" class="box" role="status" aria-live="polite"></div>
<p class="muted">The result means the file has the right shape. It does not check that the rules are correct for your place, and it is not legal advice.</p>
<h2 id="publish">How to publish your file</h2>
<ol>
<li><b>Make the file.</b> Start from the <a href="../new/">generator</a> or a sample above, then check it here.</li>
<li><b>Put it at <code>https://&lt;your-domain&gt;/.well-known/place-rules.json</code></b>, over HTTPS, on the place's own domain. Keep it under 64 KB.</li>
<li><b>Serve it as JSON:</b> <code>Content-Type: application/json</code> (UTF-8). Most hosts do this for <code>.json</code> files. Check with <code>curl -sI https://&lt;your-domain&gt;/.well-known/place-rules.json</code>.</li>
<li><b>Allow other sites to read it:</b> send <code>Access-Control-Allow-Origin: *</code> so browser apps and maps can fetch it. On GitHub Pages this is already on. On Netlify or Cloudflare Pages add it in a <code>_headers</code> file; on nginx use <code>add_header Access-Control-Allow-Origin "*";</code> in a <code>location /.well-known/</code> block.</li>
<li><b>Keep <code>updated</code> current</b> and set <code>expires</code> for temporary rules, so readers know when to fetch again.</li>
</ol>
<h2>Claim and verify your place</h2>
<ol>
<li>Get a token on the <a href="../claim.html">claim page</a>.</li>
<li>Prove you control the domain in one of three ways: put <code>"verification": {"method": "well-known", "token": "&lt;token&gt;"}</code> in the file, add <code>&lt;meta name="place-rules-verification" content="&lt;token&gt;"&gt;</code> to your home page, or add a DNS TXT record <code>_place-rules.&lt;domain&gt;</code> with <code>place-rules-verification=&lt;token&gt;</code>.</li>
<li>The claim page prefills a GitHub claim issue. An automated check reads your <code>/.well-known/place-rules.json</code>, confirms the token and opens a pull request with your owner file. Once it is merged, your file overrides any reported entry for your place.</li>
<li>Your <a href="../badges/">website badge</a> then reads <b>owner-verified</b>.</li>
</ol>
<p class="muted">Readers fetch your file and the registry with plain GETs; see the <a href="../developers/">developer guide</a> and the <a href="../spec.html">spec</a>.</p>
${jsonTag('opr-schema', schemaText)}${jsonTag('opr-samples', { valid: validSample, invalid: invalidSample })}
<script src="../lib/schema_check.js"></script><script src="../lib/place_rules_validate.js"></script><script src="../growth/validate.js"></script>` }));
  fs.mkdirSync(path.join(out, 'lib'), { recursive: true });
  fs.copyFileSync(path.join(root, 'lib/schema_check.js'), path.join(out, 'lib/schema_check.js'));
  write('lib/place_rules_validate.js', `// Browser build of lib/validate.js (same code, wrapped).\n(function(){var module={exports:{}};\n${fs.readFileSync(path.join(root, 'lib/validate.js'), 'utf8')}\nself.PlaceRulesValidate=module.exports;})();\n`);
  urls.push('/validate/');

  const B = SITE + '/api/v1';
  const exId = entries.some((e) => e.id === 'rijksmuseum') ? 'rijksmuseum' : entries[0].id;
  const curl = `# API index: version, build time, counts and the near-tile scheme
curl -s ${B}/index.json

# One place (full entry with geometry and zones)
curl -s ${B}/places/${exId}.json

# Everything in one jurisdiction (lower-case code)
curl -s ${B}/countries/th.json

# Which tiles exist: read this first, request only tiles it lists (tiles with nothing in them are 404)
curl -s ${B}/near/index.json | head -c 300

# The 1x1 degree tile around Amsterdam (lat 52.37, lng 4.89 -> 52/4). Only if the index lists "52/4";
# a 404 for a listed tile is an error, not "nothing here".
curl -sf ${B}/near/52/4.json

# CORS: GitHub Pages sends Access-Control-Allow-Origin: *
curl -sI ${B}/places.json | grep -i -E '^(access-control-allow-origin|content-type):'`;
  const js = `// Nearest entries to a point, from the tile and its 8 neighbours.
const BASE = '${B}';
const wrap = (x) => ((x + 180) % 360 + 360) % 360 - 180;

function km(a, b, c, d) {
  const r = Math.PI / 180, x = Math.sin((c - a) * r / 2) ** 2 + Math.cos(a * r) * Math.cos(c * r) * Math.sin((d - b) * r / 2) ** 2;
  return 12742 * Math.asin(Math.sqrt(x));
}

// Any failure throws: a missing file must never read as "nothing here".
async function getJson(url) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(\`\${url}: HTTP \${r.status}\`);
  return r.json();
}

async function nearest(lat, lng, n = 5) {
  // 1. The index lists every published tile. If it cannot be read, stop: request no tile.
  const listed = new Set((await getJson(\`\${BASE}/near/index.json\`)).tiles);
  const y = Math.floor(lat), x = Math.floor(lng), urls = [];
  for (const dy of [-1, 0, 1]) for (const dx of [-1, 0, 1]) {
    if (y + dy < -90 || y + dy > 89) continue;
    const key = \`\${y + dy}/\${wrap(x + dx)}\`;
    if (listed.has(key)) urls.push(\`\${BASE}/near/\${key}.json\`); // not listed = published nowhere = nothing there
  }
  // 2. A listed tile that fails to load is an error, not "nothing there".
  const tiles = await Promise.all(urls.map(getJson));
  const byId = new Map();
  for (const t of tiles) for (const p of t.places) if (p.lat != null) byId.set(p.id, p);
  return [...byId.values()]
    .map((p) => ({ ...p, km: km(lat, lng, p.lat, p.lng) }))
    .sort((a, b) => a.km - b.km)
    .slice(0, n);
}

nearest(52.3600, 4.8852).then((list) => {
  for (const p of list) console.log(p.km.toFixed(1) + ' km', p.name, JSON.stringify(p.rules));
});`;
  const py = `# Python 3, standard library only.
import json, math, urllib.request

BASE = "${B}"

def get(url):  # raises on any failure, 404 included: a missing file must never read as "nothing here"
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.load(r)

def km(a, b, c, d):
    r = math.pi / 180
    x = math.sin((c - a) * r / 2) ** 2 + math.cos(a * r) * math.cos(c * r) * math.sin((d - b) * r / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))

def nearest(lat, lng, n=5):
    listed = set(get(f"{BASE}/near/index.json")["tiles"])  # read first; if this fails, stop (no tile is requested)
    y, x = math.floor(lat), math.floor(lng)
    seen = {}
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if not -90 <= y + dy <= 89:
                continue
            key = f"{y + dy}/{(x + dx + 180) % 360 - 180}"
            if key not in listed:  # not listed = published nowhere = nothing there; do not request it
                continue
            for p in get(f"{BASE}/near/{key}.json")["places"]:  # a listed tile that fails is an error, not "nothing"
                if p["lat"] is not None:
                    seen[p["id"]] = p
    return sorted(seen.values(), key=lambda p: km(lat, lng, p["lat"], p["lng"]))[:n]

index = get(f"{BASE}/index.json")
print(index["version"], index["generated_at"], index["stats"])
place = get(f"{BASE}/places/${exId}.json")["place"]
print(place["name"], place["rules"], place["source"]["url"])
for p in nearest(13.7500, 100.4913):  # Bangkok
    print(round(km(13.75, 100.4913, p["lat"], p["lng"]), 1), "km", p["name"], p["rules"])`;
  write('developers/index.html', page({ rel: 'developers/index.html', depth: 1,
    title: 'Developers: static JSON API for place rules · OpenPlaceRules',
    desc: 'Free static JSON API (v1) for camera-glasses, recording, AI-capture, robot and drone rules: every place, one place, a jurisdiction, and 1° near tiles. OpenAPI 3.1, CORS enabled, ODbL data. Not legal advice.',
    jsonld: { '@context': 'https://schema.org', '@type': 'TechArticle', name: 'OpenPlaceRules developer guide', url: SITE + '/developers/', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
    body: `<h1>Developers</h1>
<p>The registry is published as static JSON files, rebuilt with the site. There is no key, no sign-up and no query string: every endpoint is a plain <code>GET</code> on GitHub Pages, and browsers can call it from any site (<code>Access-Control-Allow-Origin: *</code>).</p>
<p class="muted">Informational only, not legal advice or permission. Entries report what a public source says and are unverified by the owner unless marked <code>owner_verified</code>. An activity that is not listed is unspecified, never allowed. Local law and signs on site come first.</p>
<h2 id="mcp">MCP server</h2>
<p>AI agents can call the registry over stdio as <code>org.openplacerules/mcp</code>. There is no npm package yet. Run it from the public repo. The first npx run clones the repo and can take from half a minute to several minutes depending on the network, so run it once in a terminal before you add it to a client (later starts take about 10 seconds). A shallow clone is faster and more reliable: <code>git clone --depth 1 https://github.com/openplacerules/openplacerules.github.io.git</code>, then run <code>node openplacerules.github.io/mcp-server.js</code> (about 6 seconds in testing). Copy-paste configs for both, and tested snippets for the API, widget, GitHub Action and agent frameworks, are on <a href="../integrations/">Integrations</a>.</p>
<pre>npx -y github:openplacerules/openplacerules.github.io</pre>
<p>Client config (Claude Desktop, Cursor, Windsurf and other clients that read <code>mcpServers</code>):</p>
<pre>{ "mcpServers": { "openplacerules": { "command": "npx", "args": ["-y", "github:openplacerules/openplacerules.github.io"] } } }</pre>
<p>Tools: <code>check_place_rules</code>, <code>search_place_rules</code>, <code>get_place_rule</code> and <code>validate_place_rules_file</code>. For a decision at a point (circles, polygons, chains and proposed rules handled), use <code>check_place_rules</code>.</p>
<p>The same server ships as <code>docker run -i --rm ghcr.io/openplacerules/mcp:0.3.0</code>. The image uses its bundled snapshot unless you run it with <code>-e PLACE_RULES_OFFLINE=0</code> (and network) so it can fetch the live registry.</p>
<h2>Endpoints (v1)</h2>
<table><tr><th>GET</th><th>What</th></tr>
<tr><td><a href="../api/v1/index.json"><code>/api/v1/index.json</code></a></td><td>Version, <code>generated_at</code>, counts, endpoint list, the tile scheme</td></tr>
<tr><td><a href="../api/v1/openapi.json"><code>/api/v1/openapi.json</code></a></td><td>OpenAPI 3.1 description of every file and its schema</td></tr>
<tr><td><a href="../api/v1/places.json"><code>/api/v1/places.json</code></a></td><td>Every entry as a compact record without geometry (${entries.length} now, about ${Math.round(fs.statSync(path.join(out, 'api/v1/places.json')).size / 1024)} KB)</td></tr>
<tr><td><code>/api/v1/places/{id}.json</code></td><td>One full entry, with geometry and zones, e.g. <a href="../api/v1/places/${esc(exId)}.json">${esc(exId)}</a></td></tr>
<tr><td><a href="../api/v1/countries.json"><code>/api/v1/countries.json</code></a>, <code>/api/v1/countries/{cc}.json</code></td><td>Jurisdictions, and every entry in one (lower-case code, e.g. <a href="../api/v1/countries/th.json">th</a>, <a href="../api/v1/countries/eu.json">eu</a>), including nationwide rules with no map point</td></tr>
<tr><td><a href="../api/v1/near/index.json"><code>/api/v1/near/index.json</code></a>, <code>/api/v1/near/{lat}/{lng}.json</code></td><td>1°×1° tiles for nearby lookups (${apiV1.tiles} published tiles)</td></tr>
<tr><td><a href="../api/stats.json"><code>/api/stats.json</code></a>, <a href="../data/seed.json"><code>/data/seed.json</code></a>, <a href="../data/places.csv"><code>/data/places.csv</code></a></td><td>Unversioned files from before v1; they keep working</td></tr></table>
<h2 id="tiles">Near tiles</h2>
<ul><li>A tile is keyed by <code>lat = floor(latitude)</code> and <code>lng = floor(longitude)</code>, and covers <code>[lat, lat+1) × [lng, lng+1)</code>. For example, Bangkok (13.75, 100.49) is <a href="../api/v1/near/13/100.json"><code>/near/13/100.json</code></a> and Sydney (−33.87, 151.21) is <code>/near/-34/151.json</code>.</li>
<li>An entry is listed in the tile that holds its map point (<code>"match": "point"</code>) and in every tile its circle or polygon touches (<code>"match": "area"</code>). An area match means "may apply here": fetch the place file and test its geometry for an exact answer.</li>
<li>For the nearest places, read the tile and its 8 neighbours (lng wraps at ±180). Each tile lists the neighbours that exist. Empty tiles are not published and return 404. <a href="../api/v1/near/index.json"><code>near/index.json</code></a> is a small list of every published tile key (<code>"13/100"</code>, ...) plus <code>version</code>, <code>url_template</code>, <code>tile_size</code>, <code>count</code> and <code>generated_at</code>. <b>Read it first and request only tiles it lists</b>: a tile it does not list has nothing in it, and a 404 for a tile it does list is an error, never "nothing here" (see <a href="#unknown">When the answer is unknown</a>).</li>
<li>Entries with no point and no area (exam boards, nationwide rules) are in no tile; get them from <code>/countries/{cc}.json</code>.</li>
<li>Chains and operators (<code>"applies_at": "own_sites"</code>) are in a tile's <code>places</code> only where one of their listed sites lies (<code>"match": "site"</code>, with the site's <code>lat</code>/<code>lng</code> and a <code>site</code> object). If they have no listed sites, their representative point puts them in the tile's separate <code>operators</code> list. Show those as “Chains and operators with rules here” and never use them to decide what applies across an area. A tile can now have <code>"count": 0</code> when it holds only operators.</li></ul>
<h2 id="chains-and-operators">Chains, operators and the <code>applies_at</code> field (API 1.2.0)</h2>
<p>Some entries cover many sites but carry one representative point: a theatre group, a members' club, a gym chain, a court or school system, exam rooms. Their rules apply only at their own sites, not across the city around that point. Every place record now has <code>applies_at</code>: <code>"area"</code> (a venue point, a mapped circle or polygon, or an area-wide law) or <code>"own_sites"</code>, and <code>sites</code>: the sites an official page names, each <code>{name, address, lat, lng, address_source, outline}</code>. Coordinates are the ones the official page publishes where it gives them, otherwise an OpenStreetMap geocode of the printed address; the place file's <code>sites[].coordinates_source</code> says which, and its <code>site_list</code> gives the list page and retrieval date. A site with <code>"outline": true</code> (e.g. a named park) is matched by containment in its mapped outline (<code>sites[].geometry</code> in the place file, © OpenStreetMap contributors); other sites count within ${core.SITE_REACH_M} m of their point. Chains without listed sites never match a point. Right now ${entries.filter(core.isOwnSites).length} entries are <code>own_sites</code> and ${entries.filter((e) => core.isOwnSites(e) && core.sitesOf(e).length).length} of them list sites. <code>GET /api/check</code> and the MCP tool count them only at a listed site (<code>"match": "site"</code>) and list the rest under <code>chains_and_operators</code>, which never decides the answer. All fields are additions: existing fields keep their meaning.</p>
<h2 id="wikidata">Wikidata ids (added 14 Dec 2026)</h2>
<p>Where we are confident which place an entry is about, its record has <code>wikidata</code>: a Wikidata item id such as <code>"Q421084"</code> (<code>null</code> or absent when we are not sure). It is in <code>/api/v1/places/{id}.json</code>, in <code>/api/v1/places.json</code>, in each page's <code>rules.json</code> and as a small “Wikidata: Q…” link on the place page. Many OpenStreetMap objects already carry a <code>wikidata</code> tag, so a map tool can follow it to the rules here. We only set it when the name, the country and (for venues) the coordinates all agree; temporary airspace restrictions and events never get one. Wikidata data is CC0. An owner's <code>place-rules.json</code> may carry the same optional <code>place.wikidata</code>. If one is wrong, <a href="${REPO}/issues/new">tell us</a> and we will fix it. The idea came from Matt Whilden (OpenStreetMap US board).</p>
<h2 id="reach">Reach of a single venue (API 1.3.0)</h2><p>An entry for one venue that has a map point but no mapped circle or polygon counts for nearby lookups within <b>${core.DEFAULT_REACH_M.venue} m</b> of its point (it was 1 km before 30 Nov 2026). An entry reaches further only when its own source defines a larger area: then <code>location.reach_m</code> gives the reach and <code>location.reach_source</code> quotes the part of the source that defines the area and says how the reach was kept inside it (${entries.filter((e) => e.location && e.location.reach_m && e.location.reach_source).length} entries today, airports whose source names the airport premises or a flight restriction zone). Mapped circles and polygons are unchanged.</p>
<h2 id="unknown">When the answer is unknown (API 1.4.0)</h2>
<p><code>unknown</code> never means allowed. Since API 1.4.0 every client that answers a point question says <b>why</b> it is unknown, in a machine-readable <code>reason</code> (<code>null</code> when the answer is <code>allowed</code>, <code>restricted</code> or <code>prohibited</code>). The fields are additive; existing fields are unchanged.</p>
<table><tr><th><code>reason</code></th><th>Meaning</th><th><code>retryable</code></th></tr>
<tr><td><code>tile_not_listed</code></td><td><code>near/index.json</code> loaded and does not list the point's tile, so the registry has nothing there. The result carries the index <code>version</code> and <code>generated_at</code>.</td><td>false</td></tr>
<tr><td><code>lookup_error</code></td><td>A file the answer needs could not be read after 3 tries (network error, 5xx, unparseable JSON, a tile the index lists answering 404, or the index itself unreadable). <code>error</code> says what failed.</td><td>true</td></tr>
<tr><td><code>no_matching_rule</code></td><td>The tile loaded and no in-force rule covers the point. Proposed, not-yet-in-force and ended entries are in <code>ignored</code> and never decide.</td><td>false</td></tr></table>
<ul><li><b>No blind fetches.</b> Clients read <code>near/index.json</code> first and request only the tiles it lists. If the index cannot be read they request no tile at all and return <code>unknown</code> with <code>lookup_error</code>. A missing file is never read as "nothing here".</li>
<li><b>Fixture test, the same in every client.</b> Same coordinate, same HTTP 404 tile response, only the index changes: the index lists the tile, so the 404 is a <code>lookup_error</code>; the index does not list it, so <code>tile_not_listed</code> (with the index version, and no tile requested); the index is unreadable, so <code>lookup_error</code> and no tile request. Python, TypeScript, Kotlin and Swift share <a href="${REPO}/blob/main/examples/test/unknown_reason_fixtures.json"><code>examples/test/unknown_reason_fixtures.json</code></a>.</li>
<li><b>The MCP tool</b> <code>check_place_rules</code> and the hosted <code>/api/check</code> hold the whole registry, so they return <code>no_matching_rule</code> (and <code>lookup_error</code> when the MCP server could only read its bundled snapshot; the next call retries the live registry). They have no tile index and never return <code>tile_not_listed</code>.</li></ul>
<p>Result shape (Python names; TypeScript uses camelCase; Kotlin and Swift return a <code>LookupResult</code> from <code>lookup()</code>):</p>
<pre>{ "answer": "unknown",
  "reason": "tile_not_listed",          // or "lookup_error" or "no_matching_rule"; null when the answer is not unknown
  "retryable": false,                    // true only for lookup_error
  "tile": "51/-1",                       // the point's own tile
  "index": { "version": "v1", "generated_at": "2026-12-07T01:02:03.000Z" },   // null if the index could not be read
  "error": null,                         // what failed, for lookup_error
  "explanation": "...", "matches": [], "ignored": [], "source": null, "disclaimer": "..." }</pre>
<h2 id="status">Status values</h2><p><code>status</code> is one of <code>in_force</code>, <code>in_force_temporary</code>, <code>starts_soon</code> (adopted, not yet in force), <code>proposed</code> (new in API 1.2.0: the official record shows the rule under consideration, not adopted; ${entries.filter((e) => e.status === 'proposed').length} entries today) or <code>expired</code> (the <code>expires</code> date has passed; written at build time). Only in-force entries decide a lookup. Treat any other value as not in force.</p>
<h2>curl</h2><pre data-example="curl">${esc(curl)}</pre>
<h2>JavaScript (fetch)</h2><p class="muted">Works in browsers and Node 18+.</p><pre data-example="js">${esc(js)}</pre>
<h2>Python</h2><pre data-example="python">${esc(py)}</pre>
<h2 id="mobile-glasses">Mobile and glasses apps</h2>
<p>Smart-glasses and camera apps can check the registry just before the wearer starts capturing, recording or streaming, and show an advisory heads-up with the source link. The check never blocks anything: the wearer stays in control. Two single-file helpers, no key and no server of ours, read the near tiles and the place files and apply the same point rules as the MCP tool (circles, polygons, listed sites of chains, only in-force entries):</p>
<ul><li><a href="${REPO}/tree/main/examples/swift"><b>Swift</b></a> (<code>examples/swift/OpenPlaceRules.swift</code>): <code>try await OpenPlaceRules.check(lat:lon:radiusMeters:)</code>, <code>URLSession</code> + <code>Codable</code>, iOS 15+. Copy the file into your Xcode project.</li>
<li><a href="${REPO}/tree/main/examples/kotlin"><b>Kotlin</b></a> (<code>examples/kotlin/OpenPlaceRules.kt</code>): <code>OpenPlaceRules.check(lat, lon, radiusMeters)</code>, <code>HttpURLConnection</code> + <code>org.json</code> (built into Android). Call it off the main thread.</li></ul>
<p><code>check()</code> returns the list (an empty list is not "allowed"; it throws when the registry could not be read); <code>lookup()</code> returns a <code>LookupResult</code> with the list, <code>unknown</code> and the <code>reason</code> (see <a href="#unknown">When the answer is unknown</a>). Both return <code>PlaceRule</code> values with the name, the <code>camera_glasses</code>, <code>recording</code> and <code>ai_capture</code> statuses (<code>null</code> = unspecified, never allowed), the source URL, the distance in metres, and <code>appliesHere</code> (true when the point is inside the entry's area or reach, or at a listed site). Each folder has a short "before you start recording" example that only warns.</p>
<h2 id="integrations">Integrations</h2>
<p>Tested copy-paste snippets for MCP clients, curl, JavaScript, Python, the widget, the GitHub Action and LangChain/LlamaIndex tools: <a href="../integrations/">Integrations</a>. Real questions with real answers: <a href="../examples/">Examples</a>.</p>
<p>Starting points for glasses, wearables and robot software. Each is small, has no key and no server of ours, and follows the same rules as the MCP tool: <code>unknown</code> means no published rule (never "allowed"), <code>proposed</code> entries never decide an answer, and every answer carries the source link and "informational, not legal advice".</p>
<ul><li><a href="${REPO}/tree/main/examples/typescript"><b>TypeScript</b></a> (<code>examples/typescript/placeRules.ts</code>): one file, zero dependencies, <code>fetch</code> only. Browser, Bun and Node 18+. <code>checkPlaceRules({lat, lng, activity})</code>.</li>
<li><a href="${REPO}/tree/main/examples/python"><b>Python</b></a> (<code>examples/python/place_rules.py</code>): one file, standard library only. <code>check_place_rules(lat, lng, activity)</code>.</li>
<li><a href="${REPO}/tree/main/examples/mentra"><b>Mentra miniapp</b></a>: before the glasses camera takes a photo, it checks the phone's location and shows or speaks the rule and its source. The wearer stays in control.</li>
<li><a href="${REPO}/tree/main/examples/omi/place-rules-check"><b>Omi chat tool</b></a>: "can I record here?" answered from the user's shared location, with the source link. Follows Omi's plugin format.</li>
<li><a href="${REPO}/tree/main/examples/brilliant-labs"><b>Brilliant Labs Frame and Halo</b></a>: a Python host app that shows a short heads-up on the glasses and prints the full answer.</li></ul>
<p>The TypeScript and Python lookups are checked against the registry's own lookup (<code>lib/core.js</code>) for 10 points and all five activities. Not tested on hardware.</p>
<h2 id="sample-apps">Sample apps and tools</h2>
<ul><li><a href="https://github.com/openplacerules/android-sample"><b>Place Rules</b> for Android</a>: an open-source Kotlin / Jetpack Compose reference app. It reads the near tile for your position plus its 8 neighbours, caches tiles for offline use, and has no tracking. MIT licence. Releases: <a href="https://github.com/openplacerules/android-sample/releases">github.com/openplacerules/android-sample/releases</a>.</li>
<li><a href="https://github.com/openplacerules/validate-action"><b>validate-action</b></a>: a GitHub Action that checks a <code>place-rules.json</code> in your repository, like the <a href="../validate/">validate page</a> does in the browser. On <a href="https://github.com/marketplace/actions/openplacerules-validate">GitHub Marketplace</a> as “OpenPlaceRules Validate” (<code>uses: openplacerules/validate-action@v1.1.0</code>). Use v1.1.0: it accepts the optional <code>openplacerules</code> verification property from <a href="../verify/">/verify/</a>; <code>@v1</code> still has the older schema.</li></ul>
<h2 id="widget">Embeddable widget</h2><p>Show one place's rules on any website with <code>&lt;script src="${esc(SITE)}/widget/v1.js" data-place="&lt;id&gt;"&gt;&lt;/script&gt;</code> (Shadow DOM, only calls this API), or an iframe at <code>/embed/&lt;id&gt;/</code>. Preview and snippets: <a href="../widget/">/widget/</a>.</p>
<h2 id="owner-verification">Owner verification fields</h2><p>Every place record has <code>owner_verified</code> (boolean), <code>verification</code> (<code>"reported, unverified by owner"</code> or <code>"verified by owner (&lt;method&gt;, &lt;YYYY-MM-DD&gt;)"</code>) and <code>owner_verification</code>: <code>null</code>, or <code>{status: "verified"|"lapsed", domain, method: "well-known"|"dns", verified_at, last_checked, lapsed_at, note, rules_from_owner}</code>. A place verifies itself on <a href="../verify/">/verify/</a>: it publishes <code>{"openplacerules": {"id", "token"}}</code> in <code>/.well-known/place-rules.json</code> or a TXT record <code>openplacerules-verify=&lt;id&gt;:&lt;token&gt;</code> at <code>_openplacerules.&lt;domain&gt;</code>, and a daily GitHub Actions check confirms it (<a href="../spec/SPEC.md">SPEC §7.3</a>). A lapsed entry reads as reported again and carries a note.</p>
<h2>Licence and attribution</h2>
<ul><li>Data: <a href="https://opendatacommons.org/licenses/odbl/1-0/">ODbL-1.0</a>. Credit “OpenPlaceRules” with a link to ${esc(SITE)}, keep each entry's <code>source.url</code>, and share derived databases under the same licence. Boundaries and geocodes: © OpenStreetMap contributors. Details in <a href="../data/ATTRIBUTION.md">ATTRIBUTION.md</a>.</li>
<li>Spec: CC-BY-4.0. Code: MIT. Every API file carries <code>licence</code>, <code>attribution</code> and <code>terms</code> fields.</li>
<li>Please cache: the data changes at most a few times a day. Use <code>generated_at</code> to tell versions apart.</li></ul>
<h2>More</h2>
${builder.freshnessHtml(FRESH, { up: '../' })}
<p>Copy-paste snippets: <a href="../integrations/">Integrations</a> · real answers: <a href="../examples/">Examples</a></p>
<h2 id="recent">Recently added</h2>
<p>The <a href="../recent/">recently added</a> page lists the newest registry entries (up to 100), by the date each was added. Machine-readable copies: <a href="../feed.xml">Atom</a>, <a href="../rss.xml">RSS 2.0</a> and <a href="../recent.json">JSON</a> (JSON Feed 1.1). The <a href="../changes.xml">changes feed</a> covers site updates and rules that are expiring or coming into force. Data is informational, not legal advice.</p>
<p><a href="../validate/">Validate a place-rules.json</a> · <a href="../spec.html">Spec</a> · <a href="../spec/place-rules.schema.json">JSON Schema</a> · <a href="#mcp">MCP server</a> tools <code>check_place_rules</code>, <code>search_place_rules</code>, <code>get_place_rule</code> and <code>validate_place_rules_file</code> · <a href="../llms.txt">llms.txt</a> · <a href="../badges/">Badges</a></p>` }));
  urls.push('/developers/');
}
// Builder pages: /integrations/ (tested snippets), /examples/ (real answers), /data/freshness.json
for (const f of ['source-freshness.json', 'freshness-last.json']) { const src = path.join(root, 'data', f); if (fs.existsSync(src)) fs.copyFileSync(src, path.join(out, 'data', f)); }
write('data/freshness.json', JSON.stringify({ about: 'Data freshness, computed from the registry\'s own dates and the weekly source-link check summary. Nothing is estimated. Informational, not legal advice.', ...FRESH }, null, 2) + '\n');
write('integrations/index.html', page({ rel: 'integrations/index.html', depth: 1,
  title: 'Integrations: MCP, API, widget, GitHub Action and agent tools · OpenPlaceRules',
  desc: 'Tested copy-paste snippets: the MCP server for Claude Desktop and Cursor, curl, JavaScript and Python against the static API, the venue widget, the validate GitHub Action, and LangChain and LlamaIndex tools.',
  jsonld: { '@context': 'https://schema.org', '@type': 'TechArticle', name: 'OpenPlaceRules integrations', url: SITE + '/integrations/', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
  body: builder.integrationsHtml() }));
write('examples/index.html', page({ rel: 'examples/index.html', depth: 1,
  title: 'Examples: is a drone allowed here? can I wear camera glasses there? · OpenPlaceRules',
  desc: 'Real questions answered from real registry entries: drones near an airport, camera glasses in a parliament, a temporary flight restriction, a proposed rule and an unknown place. Each answer links its public source.',
  jsonld: { '@context': 'https://schema.org', '@type': 'TechArticle', name: 'OpenPlaceRules examples', url: SITE + '/examples/', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
  body: builder.examplesHtml(entries, path.join(out, 'api/v1')) }));
urls.push('/integrations/', '/examples/');
// Data stories: /stories/ and /stories/<slug>/ (lib/stories.js), rebuilt from the data at every build
{
  const st = require(path.join(root, 'lib/stories.js'));
  const OGC = require(path.join(root, 'lib/og_card.js')).COUNTRY;
  const plainName = (cc) => OGC[cc] || cname(cc).replace(/^the /, '');
  const { Resvg } = require('@resvg/resvg-js');
  const { FONTS } = require(path.join(root, 'scripts/build_og.js'));
  const dataDate = String(seed.generated || TODAY).slice(0, 10);
  const domain = (u) => { try { return new URL(u).host.replace(/^www\./, ''); } catch { return u || ''; } };
  const cards = [];
  for (const story of st.STORIES) {
    const s = st.compute(story, entries, plainName);
    const base = `stories/${story.slug}/`, url = `${SITE}/${base}`;
    const svg = st.chartSvg(story, s, seed.generated);
    write(base + 'chart.svg', svg);
    write(base + 'chart.png', new Resvg(svg, { fitTo: { mode: 'zoom', value: 2 }, font: { fontFiles: FONTS, loadSystemFonts: false, defaultFontFamily: 'DejaVu Sans' } }).render().asPng());
    const H = Number(/height="(\d+)"/.exec(svg)[1]);
    write(base + 'data.csv', ['id,name,country,' + story.activity + ',source_url,source_type,retrieved,page'].concat(s.list.map((e) => [e.id, e.name, e.country, st.valueOf(e, story.activity), e.source && e.source.url, e.source && e.source.type, e.retrieved, `${SITE}/p/${e.id}/`].map(csvq).join(','))).join('\n') + '\n');
    const alt = `${story.title}: bar chart of ${s.total} entries in ${s.jurisdictions} jurisdictions by what the source says`;
    const embed = `<a href="${url}"><img src="${url}chart.svg" alt="${esc(alt)}" width="960" height="${H}" style="max-width:100%;height:auto"></a>`;
    const cite = `OpenPlaceRules contributors (${dataDate.slice(0, 4)}). "${story.title}". OpenPlaceRules, data of ${dataDate}. ${url}. Data licence ODbL-1.0.`;
    const lede = story.lede(s);
    const table = `<table><tr><th>Place</th><th>Jurisdiction</th><th>What the source says</th><th>Source</th></tr>${s.list.map((e) => { const v = st.valueOf(e, story.activity);
      return `<tr><td><a href="../../p/${esc(e.id)}/">${esc(e.name)}</a></td><td>${esc(plainName(e.country))}</td><td><span class="pill ${v}">${st.WORD[v]}</span></td><td><a href="${esc(e.source && e.source.url)}" rel="nofollow noopener">${esc(domain(e.source && e.source.url))}</a> <span class="muted">(${esc((e.source && e.source.type) || '')}, ${esc(String(e.retrieved || '').slice(0, 10))})</span></td></tr>`; }).join('')}</table>`;
    write(base + 'index.html', page({ rel: base + 'index.html', depth: 2, title: `${story.title} · OpenPlaceRules data story`,
      desc: lede.slice(0, 290),
      jsonld: { '@context': 'https://schema.org', '@type': 'Dataset', name: story.title, description: lede, url, license: 'https://opendatacommons.org/licenses/odbl/1-0/', creator: { '@type': 'Organization', name: 'OpenPlaceRules', url: SITE + '/' }, dateModified: dataDate,
        distribution: [{ '@type': 'DataDownload', encodingFormat: 'text/csv', contentUrl: url + 'data.csv' }], isAccessibleForFree: true },
      body: `<p class="muted"><a href="../">Data stories</a> · data of ${esc(dataDate)}, rebuilt with the site</p>
<h1>${esc(story.title)}</h1>
<p style="font-size:18px">${esc(lede)}</p>
<p><img src="chart.svg" alt="${esc(alt)}" width="960" height="${H}" style="max-width:100%;height:auto;border:1px solid #e3e3e3;border-radius:8px"></p>
<p class="muted">Chart: <a href="chart.svg">SVG</a> · <a href="chart.png">PNG</a> · data: <a href="data.csv">CSV</a></p>
<h2>All ${s.total} entries</h2>${table}
<h2>Method</h2>
<p>This page lists ${esc(story.rule)} in the OpenPlaceRules registry, and what each one's public source says about ${esc(story.short.toLowerCase())}. The counts are worked out from the published dataset (<a href="../../data/seed.json">seed.json</a>) every time the site is built, so they change when entries are added or corrected. Each entry links to its own source.</p>
<h2>Caveats</h2>
<ul><li>This is what the registry holds, not a census: it covers rules we, and contributors, found in public sources, mostly in English. Many places with rules are not listed yet. <a href="../../contribute/">Add one</a>.</li>
<li>Entries are reported from those sources and are unverified by the places themselves unless marked owner-verified.</li>
${story.caveats.map((c) => `<li>${esc(c)}</li>`).join('')}
<li>"Not stated" means the source says nothing about it. It never means allowed.</li></ul>
<p class="muted">Information only, not legal advice or permission. Local law and the signs on site always come first.</p>
<div class="box"><b>Embed this chart</b><textarea id="emb-${esc(story.slug)}" readonly rows="3" style="width:100%;font:13px ui-monospace,monospace">${esc(embed)}</textarea><button type="button" class="btn alt" data-copy="emb-${esc(story.slug)}">Copy embed code</button>
<br><b>Cite</b><textarea id="cite-${esc(story.slug)}" readonly rows="2" style="width:100%;font:13px ui-monospace,monospace">${esc(cite)}</textarea><button type="button" class="btn alt" data-copy="cite-${esc(story.slug)}">Copy citation</button>
<p class="muted">Free to reuse under ODbL-1.0 with credit to “OpenPlaceRules” and a link to this page.</p></div>${copyJs}` }));
    urls.push('/' + base);
    cards.push({ story, s, base });
  }
  write('stories/index.html', page({ rel: 'stories/index.html', depth: 1, title: 'Data stories: smart glasses, drones and recording rules in numbers · OpenPlaceRules',
    desc: 'Short data stories built from the open OpenPlaceRules registry at every update: exam smart-glasses bans, drone rules near airports and recording rules in courts. Charts, tables, sources and method.',
    body: `<h1>Data stories</h1><p>Each story is rebuilt from the registry every time the site updates, with a chart, the full table of sources, the method and the caveats. Reuse them under ODbL-1.0 with credit to “OpenPlaceRules”.</p>
${cards.map(({ story, s, base }) => `<div class="box"><h2 style="margin-top:0"><a href="${base.replace('stories/', '')}">${esc(story.title)}</a></h2><p>${esc(story.lede(s))}</p><a href="${base.replace('stories/', '')}"><img src="${base.replace('stories/', '')}chart.svg" alt="" style="max-width:100%;height:auto;border:1px solid #eee;border-radius:6px"></a></div>`).join('')}
<p class="muted">Information only, not legal advice. Counts describe the registry, not every rule that exists.</p>` }));
  urls.push('/stories/');
}
// /wanted/: open place requests (lib/wanted.js), fetched at deploy time by
// scripts/fetch_wanted.js. Missing or failed fetches show an honest empty state.
{
  const wf = process.env.WANTED_JSON || path.join(root, '.wanted', 'requests.json');
  let w = null;
  try { w = JSON.parse(fs.readFileSync(wf, 'utf8')); } catch (_) { w = null; }
  const reqNew = REPO + '/issues/new?template=report.md';
  const addCat = REPO + '/discussions/categories/add-a-place';
  const items = (w && Array.isArray(w.items)) ? w.items : [];
  const loaded = !!(w && w.sources && (w.sources.issues || w.sources.discussions));
  const when = w && w.fetched_at ? String(w.fetched_at).slice(0, 16).replace('T', ' ') + ' UTC' : null;
  const srcNote = !w ? 'Requests could not be loaded when this page was built.'
    : `Loaded ${when}: request issues ${w.sources.issues ? 'included' : 'unavailable this build'}, “Add a place” discussions ${w.sources.discussions ? 'included' : 'unavailable this build'}.`;
  const cta = `<p><a class="btn" href="${reqNew}">Request a place</a><a class="btn alt" href="${addCat}">Suggest it in Discussions</a><a class="btn alt" href="../contribute/">Add it yourself</a></p>`;
  const rows = items.map((it) => `<tr><td><a href="${esc(it.url)}">${esc(it.title)}</a></td><td>${esc(it.date)}</td><td>${it.source === 'discussion' ? 'Discussion' : 'Issue'}</td><td>${it.thumbs ? esc(it.thumbs) + ' 👍' : '—'}</td><td><a href="${esc(it.url)}">Help source it</a></td></tr>`).join('');
  const body = `<h1>Most-wanted places</h1>
<p>Places people have asked us to add, taken straight from open <a href="${REPO}/issues?q=is%3Aissue+is%3Aopen+label%3Areport">request issues</a> and the <a href="${addCat}">“Add a place” discussions</a>. Each one needs a public source (an official page, sign or document) before it can be added. 👍 counts are the real reactions on GitHub; we don't estimate demand.</p>
${items.length ? `<div style="overflow-x:auto"><table><thead><tr><th>Request</th><th>Opened</th><th>Where</th><th>👍 on GitHub</th><th></th></tr></thead><tbody>${rows}</tbody></table></div>${cta}`
  : `<div class="box"><b>${loaded ? 'No open requests right now.' : 'The request list is not available right now.'}</b><p>${loaded ? 'Nobody has an open request at the moment. Know a place with rules on photos, recording, smart glasses, robots or drones? Ask for it, or add it with a source.' : 'You can still see requests on GitHub directly, or add one.'}</p>${cta}</div>`}
<p class="muted">${esc(srcNote)} This page is rebuilt with the site. Information only, not legal advice.</p>`;
  write('wanted/index.html', page({ rel: 'wanted/index.html', depth: 1, title: 'Most-wanted places · OpenPlaceRules',
    desc: 'Open requests for places to add to OpenPlaceRules, from GitHub issues and Discussions. Help source one, or request a place.', body }));
  write('wanted/requests.json', JSON.stringify(w || { fetched_at: null, sources: { issues: false, discussions: false }, notes: ['not loaded at build time'], count: 0, items: [] }, null, 2) + '\n');
  urls.push('/wanted/');
}
// /widget/v1.js (lib/widget.js + lib/widget_loader.js), /embed/<id>/ iframe pages, /widget/ explainer
{
  const strip = (src) => src.split('\n').filter((l) => !/^\s*\/\//.test(l) && !/^if \(typeof module/.test(l)).map((l) => l.trim()).join('\n');
  const js = '/*! OpenPlaceRules widget v1 · MIT · https://openplacerules.org/widget/ · no cookies, no tracking */\n(function(){\n'
    + strip(fs.readFileSync(path.join(root, 'lib/widget.js'), 'utf8')) + '\n' + strip(fs.readFileSync(path.join(root, 'lib/widget_loader.js'), 'utf8')) + '\n})();\n';
  write('widget/v1.js', js);
  const embedCss = OPRW.css('body') + 'body{margin:0;padding:4px;background:transparent}';
  for (const e of entries) {
    const rec = Object.assign({}, e, { owner_verified: core.isOwner(e), page: `${SITE}/p/${e.id}/` });
    write(`embed/${e.id}/index.html`, `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><title>Place rules for ${esc(e.name)} · OpenPlaceRules</title><base target="_blank"><style>${embedCss}</style></head><body>${OPRW.html(rec, { theme: 'auto' })}<script>var t=/[?&]theme=(light|dark)\\b/.exec(location.search);if(t)document.querySelector('.opr').setAttribute('data-theme',t[1]);</script></body></html>\n`);
  }
  const demo = entries.find((e) => e.id === 'rijksmuseum') || entries[0];
  const opts = [...entries].sort((a, b) => a.name.localeCompare(b.name)).map((e) => `<option value="${esc(e.id)}" data-h="${widgetHeight(e)}"${e.id === demo.id ? ' selected' : ''}>${esc(e.name)}</option>`).join('');
  const gz = require('zlib').gzipSync(js).length;
  const w = widgetSnippets(demo);
  write('widget/index.html', page({ rel: 'widget/index.html', depth: 1, title: 'Place rules widget for your website · OpenPlaceRules',
    desc: 'A free, embeddable widget that shows a place’s rules on camera glasses, recording, AI capture, robots and drones, with sources. Script tag or iframe; no cookies or tracking.',
    body: `<h1>Place rules widget</h1>
<p>Put your place's rules on your own website: camera glasses, recording, AI capture, robots and drones. Each one shows “not stated” when the entry doesn't cover it. The widget also shows the source, the status (listed or verified by owner), a link back to the entry, and the note that this is informational, not legal advice.</p>
<h2>Try it</h2>
<p><label for="w-place"><b>Place</b></label><br><select id="w-place" style="max-width:100%">${opts}</select></p>
<p><label for="w-theme"><b>Theme</b></label><br><select id="w-theme"><option value="auto">Auto (follows the visitor's light/dark setting)</option><option value="light">Light</option><option value="dark">Dark</option></select></p>
<div id="w-demo" aria-live="polite"></div><script src="../widget/v1.js"></script>
<h2>Script version</h2>
<p>One small file (${(gz / 1024).toFixed(1)} KB gzipped). It renders inside a Shadow DOM, so your site's CSS can't break it, and it fetches only <code>${esc(SITE)}/api/v1/places/&lt;id&gt;.json</code>. Add <code>data-theme="light"</code> or <code>"dark"</code> to fix the theme.</p>
<button type="button" class="btn alt" data-copy="w-js">Copy script</button><textarea id="w-js" readonly rows="2" style="width:100%;font:13px ui-monospace,monospace" aria-label="Script snippet">${esc(w.script)}</textarea>
<h2>Iframe version</h2>
<p>No JavaScript on your page. Add <code>?theme=light</code> or <code>?theme=dark</code> to the address to fix the theme, and change <code>height</code> if your place lists many zones.</p>
<button type="button" class="btn alt" data-copy="w-if">Copy iframe</button><textarea id="w-if" readonly rows="3" style="width:100%;font:13px ui-monospace,monospace" aria-label="Iframe snippet">${esc(w.iframe)}</textarea>
<h2>Privacy and accessibility</h2>
<ul><li>No cookies, no local storage, no analytics, no third-party requests. Requests are sent without credentials or a referrer.</li>
<li>A real heading, a labelled list of rules, visible keyboard focus, text contrast of at least 4.5:1 in both themes, and it wraps on small screens.</li>
<li>Free to use, no account needed: copy a snippet and paste it. Code MIT, data ODbL-1.0. The widget is not an endorsement and not legal advice.</li></ul>
<p class="muted">Is this your venue? <a href="../verify/">Verify it</a> so the widget shows “verified by owner”. Entry wrong or missing? <a href="../contribute/">Contribute a correction</a>. Prefer a simple image? Use the <a href="../badges/">badge</a>.</p>
${copyJs}
<script>(function(){var S=${JSON.stringify(SITE)},p=document.getElementById('w-place'),t=document.getElementById('w-theme'),d=document.getElementById('w-demo'),js=document.getElementById('w-js'),fr=document.getElementById('w-if');
var q=/[?&]id=([a-z0-9-]+)/.exec(location.search);if(q&&p.querySelector('option[value="'+q[1]+'"]'))p.value=q[1];
function up(){var id=p.value,th=t.value,name=p.options[p.selectedIndex].text.replace(/&/g,'&amp;').replace(/"/g,'&quot;');
js.value='<script src="'+S+'/widget/v1.js" data-place="'+id+'"'+(th!=='auto'?' data-theme="'+th+'"':'')+' async><'+'/script>';
fr.value='<iframe src="'+S+'/embed/'+id+'/'+(th!=='auto'?'?theme='+th:'')+'" title="Place rules for '+name+' (OpenPlaceRules)" width="100%" height="'+p.options[p.selectedIndex].getAttribute('data-h')+'" style="max-width:480px;border:0" loading="lazy"></iframe>';
d.innerHTML='';var h=document.createElement('div');d.appendChild(h);if(window.OpenPlaceRulesWidget)OpenPlaceRulesWidget.mount(h,id,{theme:th,base:'..'});}
p.addEventListener('change',up);t.addEventListener('change',up);up();})();</script>` }));
  urls.push('/widget/');
}
// /verify/: self-serve owner verification of an existing entry (lib/owner_verify.js, SPEC §7.3).
// Page copy adapted from the Growth Marketer's draft (outreach ready/19-venue-verification.md).
{
  const jsonTag = (id, v) => `<script type="application/json" id="${id}">${JSON.stringify(v).replace(/</g, '\\u003c')}</script>`;
  const OPRVsrc = fs.readFileSync(path.join(root, 'lib/owner_verify.js'), 'utf8');
  write('lib/owner_verify.js', OPRVsrc);
  const list = entries.filter((e) => !e.id.startsWith('owner-')).map((e) => ({ id: e.id, n: e.name, s: e.source && e.source.url, t: e.source && e.source.type, w: e.website || undefined, v: OV(e) && OV(e).status === 'verified' ? OV(e).verified_at : undefined }))
    .sort((a, b) => a.n.localeCompare(b.n));
  const issueBase = `${REPO}/issues/new?template=verify-owner.yml`;
  write('verify/index.html', page({ rel: 'verify/index.html', depth: 1, title: 'Verify your place · OpenPlaceRules',
    desc: 'Free, automatic owner verification for places listed on OpenPlaceRules. Prove your domain with a small file or a DNS record and your entry is marked verified by owner. No account needed.',
    jsonld: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Verify your place · OpenPlaceRules', url: SITE + '/verify/', isPartOf: { '@type': 'WebSite', name: 'OpenPlaceRules', url: SITE + '/' } },
    body: `<h1>Verify your place</h1>
<p>OpenPlaceRules is a free, open, source-linked registry of place rules on camera glasses, recording, AI capture, robots and drones. Anyone can read it. Most listings are reported from a public source. A listing becomes <b>verified by owner</b> when the organisation that runs the place proves it controls the place's official domain.</p>
<p>Verification is free. There is no fee, no waitlist, nothing to buy and no account to create. We do not sell personal data, and we do not use it for advertising.</p>
<p class="muted">This registry is information only. It is not legal advice, and it is not a permit. Your own signs, terms and the law always come first. An activity we do not list is unspecified: readers must not treat an omission as permission.</p>

<h2>Verify in three steps</h2>
<ol><li><b>Pick your place and type your domain below.</b> This page makes a token for that entry and domain, here in your browser. Nothing is sent anywhere.</li>
<li><b>Publish the token on your domain</b>, in one of two ways:
 <ul><li>a file at <code>https://&lt;your domain&gt;/.well-known/place-rules.json</code> containing <code>{"openplacerules": {"id": "&lt;entry id&gt;", "token": "&lt;token&gt;"}}</code>, or</li>
 <li>a DNS TXT record named <code>_openplacerules.&lt;your domain&gt;</code> with the value <code>openplacerules-verify=&lt;entry id&gt;:&lt;token&gt;</code>.</li></ul></li>
<li><b>Wait for the daily check</b>, or press “Ask for a check now”. When the token is found, your entry, its badge and its widget read <b>verified by owner</b> with the date. No maintainer approval is needed.</li></ol>

<div class="box" id="v-form"><b>Get your token</b>
<p><label for="v-place"><b>Your place</b> (type to search)</label><br><input id="v-place" list="v-ids" autocomplete="off" style="width:100%;max-width:520px" placeholder="Start typing your place's name"><datalist id="v-ids"></datalist></p>
<p><label for="v-domain"><b>Your domain</b></label><br><input id="v-domain" autocomplete="off" style="width:100%;max-width:520px" placeholder="yourplace.org"><br><span class="muted" id="v-hint"></span></p>
<p><button type="button" class="btn" id="v-go">Get my token</button></p>
<div id="v-out" aria-live="polite"></div></div>

<h2>What “verified by owner” means</h2>
<p>It means the place has shown that the listing comes from it, by proving control of its official domain. The entry keeps its address and its badge and widget snippets keep working; they now read “verified by owner” with the date.</p>
<p>If you only publish the token, the rules shown stay the reported ones, with their public source, and the page says so. If your <code>/.well-known/place-rules.json</code> is also a full, valid <a href="../spec.html">place-rules file</a> (<a href="../new/">free generator</a>, <a href="../validate/">checker</a>), your own rules replace the reported ones for that entry. A DNS record on its own verifies the entry, but the rules are only ever read from that file.</p>
<p>You do not have to verify a listing for it to stay on the registry. A correction is always welcome, with or without verification.</p>

<h2>What we check</h2>
<ul><li><b>The domain must be your place's official domain.</b> That is the domain of the official source the entry cites (or its official website), or a parent of it down to the main domain. Example: a source on <code>visit.museum.org.uk</code> can be verified from <code>visit.museum.org.uk</code> or <code>museum.org.uk</code>, but not from <code>org.uk</code>, a sister subdomain, or lookalikes such as <code>museurn.org.uk</code>, <code>museum-org.uk</code> or <code>museum.org.uk.example.com</code>. Shared platforms (cloud storage, social networks, document hosts) and news sources never count. If your entry cites a news report rather than your own website, <a href="${esc(REPO)}/issues/new?template=correction.md&amp;labels=correction">open an issue</a> and we will add your official source first.</li>
<li><b>The file</b> is fetched over HTTPS, at most 64 KB, and any redirect must stay on your domain.</li>
<li><b>DNS</b> is looked up over DNS-over-HTTPS, at <code>_openplacerules.&lt;domain&gt;</code> and at <code>&lt;domain&gt;</code> itself.</li>
<li><b>Every day</b> the check runs again. Keep the token in place: if it is gone on two checks in a row (timeouts don't count), the entry goes back to “listed” and says when and why.</li>
<li>The token is not a secret. It is worked out from the entry id and the domain, so anyone can calculate it. What proves ownership is that only you can publish it on your domain.</li></ul>
<p>We do <b>not</b> treat an email from your official domain, on its own, as proof. You can still write to us from that address to ask a question or request a correction.</p>

<h2>Corrections</h2>
<p>If a listing is wrong, incomplete or out of date, you do not need to verify first. Use “Report a correction” on the place's page, open a <a href="${esc(REPO)}/issues/new?template=correction.md&amp;labels=correction">correction issue</a>, or write to <a href="mailto:hello@openplacerules.org">hello@openplacerules.org</a> with the place, what is wrong, the wording you want, and a public source we can cite. We update entries from a public source. We will not quietly change a listing without one.</p>

<h2>Cost, data and accounts</h2>
<p>Verification, the widget, the badge, the generator and the registry are free. Verifying needs no account. The daily check finds your token by itself. The only optional extra is “Ask for a check now”, which opens a <b>public GitHub issue</b>: that needs a GitHub account, and your GitHub username is visible on the issue. We do not copy it, or any name or email, into the registry: the stored record holds only the domain, the entry id, the method and the dates. Details: <a href="../privacy.html">privacy policy</a> and <a href="../terms.html">terms of use</a>.</p>

<h2>Show the entry on your site</h2>
<p>If you wish, the free <a href="../widget/">widget</a> shows your listing on your own website: the rules, the source, the status and a link back. It is small, sets no cookies, loads only this site's public API, and needs no account. Or use the <a href="../badges/">badge</a>. Both are optional, not an endorsement, and not legal advice.</p>

<h2>Short FAQ</h2>
<p><b>Do I have to verify our listing?</b><br>No. Reported listings stay up. Verification is optional, and it is how a listing is marked as coming from you.</p>
<p><b>Is this legal advice?</b><br>No. The registry is information only. It is not a substitute for your own terms, signs or counsel.</p>
<p><b>We already have house rules on our website.</b><br>That is usually how the reported listing was built. Publishing the token (and, if you like, your own rules file) is what lets the registry mark the entry verified by owner.</p>
<p><b>Do I need a GitHub account?</b><br>No. The daily check is enough. GitHub is only for the optional “Ask for a check now” button.</p>
<p><b>What about the old claim page and its meta tag?</b><br>The <a href="../claim.html">claim page</a> is still there for places that want to publish a brand-new rules file; it also accepts a home-page meta tag, and a maintainer merges the result. To verify a listing that already exists, use this page: it accepts the file or DNS only, and needs no merge.</p>
<p><b>Can I just email you from our official address?</b><br>Yes, to ask a question or request a correction. An official email is not, on its own, a way to mark the entry verified by owner.</p>
<p><b>Will you sell our data?</b><br>No.</p>
<p><b>Who do I contact?</b><br><a href="mailto:hello@openplacerules.org">hello@openplacerules.org</a>. The OpenPlaceRules contributors.</p>
${jsonTag('v-data', list)}
${copyJs}
<script src="../lib/owner_verify.js"></script>
<script>(function(){var L=JSON.parse(document.getElementById('v-data').textContent),by={},dl=document.getElementById('v-ids'),pl=document.getElementById('v-place'),dm=document.getElementById('v-domain'),hint=document.getElementById('v-hint'),out=document.getElementById('v-out'),ISSUE=${JSON.stringify(issueBase)};
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
L.forEach(function(e){by[e.id]=e;var o=document.createElement('option');o.value=e.n+' ('+e.id+')';dl.appendChild(o);});
function cur(){var m=/\\(([a-z0-9-]+)\\)\\s*$/.exec(pl.value)||[0,pl.value.trim()];return by[m[1]]||null}
function ent(e){return{id:e.id,website:e.w,source:{url:e.s,type:e.t}}}
function suggest(){var e=cur();out.innerHTML='';if(!e){hint.textContent='';return}var h=OPRV.officialHosts(ent(e));
 if(e.v){hint.innerHTML='This entry is already verified by owner (since '+esc(e.v)+').';}
 else if(!h.length){hint.textContent='This entry cites a secondary source, so it cannot be verified by domain yet. Open a correction issue with your official page.';}
 else{var r=OPRV.registrable(h[0]);hint.textContent='Official domain for this entry: '+(r&&r!==h[0]?h[0]+' or '+r:h[0])+'.';if(!dm.value)dm.value=r&&OPRV.matchDomain(r,ent(e)).ok?r:h[0];}}
pl.addEventListener('change',suggest);pl.addEventListener('input',function(){if(cur())suggest()});
var q=/[?&]id=([a-z0-9-]+)/.exec(location.search);if(q&&by[q[1]]){pl.value=by[q[1]].n+' ('+q[1]+')';suggest();}
function box(id,label,val,rows){return '<p><label for="'+id+'"><b>'+label+'</b></label> <button type="button" class="btn alt" data-copy="'+id+'">Copy</button><br><textarea id="'+id+'" readonly rows="'+rows+'" style="width:100%;font:13px ui-monospace,monospace">'+esc(val)+'</textarea></p>'}
document.getElementById('v-go').addEventListener('click',function(){var e=cur();if(!e){out.innerHTML='<p><b>Pick your place from the list first.</b></p>';pl.focus();return}
 var m=OPRV.matchDomain(dm.value,ent(e));if(!m.ok){out.innerHTML='<p role="alert"><b>'+esc(m.reason)+'</b></p>';dm.focus();return}
 if(!window.crypto||!crypto.subtle){out.innerHTML='<p role="alert">This browser cannot make the token (it needs a secure https page and Web Crypto).</p>';return}
 OPRV.tokenAsync(e.id,m.domain).then(function(t){var sn=OPRV.snippets(e.id,m.domain,t);
  out.innerHTML='<p>Your token for <b>'+esc(e.n)+'</b> on <b>'+esc(m.domain)+'</b>: <code>'+esc(t)+'</code></p>'
  +'<p><b>Option A: file.</b> Publish this at <code>'+esc(sn.wellKnownUrl)+'</code>. If you already have a place-rules file there, add the <code>"openplacerules"</code> property to it.</p>'+box('v-wk','place-rules.json',sn.wellKnown,6)
  +'<p><b>Option B: DNS.</b> Add a TXT record:</p>'+box('v-txtn','Name',sn.txtName,1)+box('v-txtv','Value',sn.txtValue,1)
  +'<p><b>Then:</b> the daily check will find it (within about 24 hours, plus a few minutes for the site to rebuild). Or <a class="btn alt" href="'+esc(ISSUE+'&title='+encodeURIComponent('Verify: '+e.id)+'&entry_id='+encodeURIComponent(e.id)+'&domain='+encodeURIComponent(m.domain))+'" target="_blank" rel="noopener">Ask for a check now</a> <span class="muted">(opens a public GitHub issue; needs a GitHub account, and your username is visible there)</span>.</p>';});});
})();</script>` }));
  urls.push('/verify/');
}
// Reported entries replaced by an owner file keep a working badge and page link.
for (const old of seed.superseded || []) {
  const owner = entries.find((e) => e.id === old.superseded_by);
  if (!owner) continue;
  write(`badge/${old.id}.svg`, venueBadge.venueBadgeSvg(venueBadge.badgeStatus(owner), owner.name));
  if (!fs.existsSync(path.join(out, 'p', old.id, 'index.html'))) write(`p/${old.id}/index.html`, `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>${esc(owner.name)} · OpenPlaceRules</title><link rel="canonical" href="${SITE}/p/${owner.id}/"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../${owner.id}/"></head><body><p>This entry is now published by the place itself: <a href="../${owner.id}/">${esc(owner.name)}</a>.</p></body></html>`);
}
// Home page (copied from web/index.html by build_static): fill the visible counts and the
// meta descriptions from the same stats as /data/stats.json.
{
  const f = path.join(out, 'index.html');
  if (fs.existsSync(f)) {
    const figs = { entries: stats.entries, jurisdictions: stats.jurisdictions, owner_verified: stats.owner_verified, official_sources: stats.official_sources };
    const line = ` ${stats.entries} source-linked entries in ${stats.jurisdictions} jurisdictions.`;
    let h = fs.readFileSync(f, 'utf8').replace(/(<[a-z]+ data-stat="([a-z_]+)">)[^<]*(<\/[a-z]+>)/g, (m, open, k, close) => (k in figs ? open + figs[k] + close : m));
    h = h.replace(/(<meta name="description" content=")([^"]*)(")/g, (m, a, d, b) => a + d.replace(/ Map, API and MCP server\.$/, line + ' Map, API and MCP server.') + b);
    fs.writeFileSync(f, h);
  }
}
// R10: markdown docs for agents
write('llms-full.txt', fs.readFileSync(path.join(root, 'SPEC.md'), 'utf8'));
require(path.join(root, 'lib/community_site.js')).renderPages({ write, page, urls, repo: REPO, esc });
// ---------- generic badges, share card, sitemap, robots, llms.txt ----------
{ // merge into build_static's sitemap instead of replacing it
  const f = path.join(out, 'sitemap.xml');
  const prev = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '';
  const have = new Set([...prev.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]));
  const add = urls.map((u) => SITE + u).filter((u) => !have.has(u) && !have.has(u.replace(/\/$/, '')));
  const items = [...prev.matchAll(/\s*<url>[\s\S]*?<\/url>/g)].map((m) => m[0].trim()).concat(add.map((u) => `<url><loc>${u}</loc><lastmod>${TODAY}</lastmod></url>`));
  write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  ${items.join('\n  ')}\n</urlset>\n`);
  const r = path.join(out, 'robots.txt'), rt = fs.existsSync(r) ? fs.readFileSync(r, 'utf8') : 'User-agent: *\nAllow: /\n';
  if (!/Sitemap:/i.test(rt)) write('robots.txt', rt + `\nSitemap: ${SITE}/sitemap.xml\n`);
}
write('llms.txt', `# OpenPlaceRules

> robots.txt for the physical world. Open, machine-readable rules reporting what sources say about camera glasses, recording, AI capture, robots and drones at a place. An omitted activity is unspecified and never means allowed. Not legal advice.

Places publish https://<their-domain>/.well-known/place-rules.json. This site also keeps a registry of ${entries.length} source-linked rules in ${countries.length} jurisdictions (${ownerVerified.length} verified by the owner).

## Docs
- [Spec (markdown)](${SITE}/llms-full.txt): the full place-rules/0.1 specification
- [JSON Schema](${SITE}/spec/place-rules.schema.json) and [examples](${SITE}/spec/examples/)

## Data and lookups
- [Near me](${SITE}/near/): nearest entries to your location, sorted in the browser
- [Check a point](${SITE}/check.html?lat=13.7500&lng=100.4913&a=camera_glasses): ?lat=&lng=&a=camera_glasses|recording|ai_capture|robots|drones
- [Full dataset, ODbL](${SITE}/data/seed.json), [CSV](${SITE}/data/places.csv), [stats](${SITE}/data/stats.json) (stable copy at ${SITE}/api/stats.json)
- [Press page](${SITE}/press/): figures, citation and licence
- [Data stories](${SITE}/stories/): exam smart-glasses bans, drone rules near airports, recording rules in courts; charts, tables and sources rebuilt at every update
- [Most-wanted places](${SITE}/wanted/): open place requests from GitHub issues and Discussions ([JSON](${SITE}/wanted/requests.json))
- [Contribute](${SITE}/contribute/): discussions, good first issues, and how venues claim a place
- [Credits](${SITE}/credits/): opt-in contributor list
- [Recently added](${SITE}/recent/): newest registry entries, by the date each was added ([Atom](${SITE}/feed.xml), [RSS](${SITE}/rss.xml), [JSON](${SITE}/recent.json))
- [Changes feed](${SITE}/changes.xml): new, expiring and ended rules
- One page per place: ${SITE}/p/<id>/ (machine copy at ${SITE}/p/<id>/rules.json)
- [Static JSON API v1](${SITE}/developers/): ${SITE}/api/v1/index.json, places.json, places/<id>.json, countries/<cc>.json, near/<floor(lat)>/<floor(lng)>.json; OpenAPI 3.1 at ${SITE}/api/v1/openapi.json; CORS enabled
- [Place Rules Android sample app](https://github.com/openplacerules/android-sample): open-source Kotlin/Compose reference app using the near tiles plus 8 neighbours, offline cache, MIT, no tracking; releases at https://github.com/openplacerules/android-sample/releases
- [validate-action](https://github.com/openplacerules/validate-action): GitHub Action that validates a place-rules.json (uses: openplacerules/validate-action@v1.1.0, which accepts the optional openplacerules verification property; @v1 still has the older schema; on [GitHub Marketplace](https://github.com/marketplace/actions/openplacerules-validate))
- MCP server (stdio): check_place_rules, search_place_rules, get_place_rule, validate_place_rules_file. Run: npx -y github:openplacerules/openplacerules.github.io
- [Mobile and glasses apps](${SITE}/developers/#mobile-glasses): single-file Swift (${REPO}/tree/main/examples/swift) and Kotlin (${REPO}/tree/main/examples/kotlin) helpers, OpenPlaceRules.check(lat, lon, radiusMeters), an advisory check before capturing, recording or streaming; the wearer stays in control
- [Integrations](${SITE}/integrations/): tested copy-paste snippets for the MCP server (Claude Desktop, Cursor), curl/JavaScript/Python against the static API, the widget, the validate GitHub Action and LangChain/LlamaIndex tools; [Examples](${SITE}/examples/): real questions answered from real entries; [Data freshness](${SITE}/developers/#freshness)
- [Developer integrations](${SITE}/developers/#integrations): zero-dependency TypeScript (${REPO}/tree/main/examples/typescript) and Python (${REPO}/tree/main/examples/python) lookups; a Mentra miniapp (${REPO}/tree/main/examples/mentra) that shows or speaks the rule before the camera takes a photo; an Omi chat tool (${REPO}/tree/main/examples/omi/place-rules-check); a Brilliant Labs Frame/Halo example (${REPO}/tree/main/examples/brilliant-labs). Unknown means no published rule, never allowed; proposed entries never decide; informational, not legal advice

## Agents: try it

Nearest sourced rules to a point, via the static JSON API (no key, CORS enabled; tiles with nothing in them are 404 and are absent from near/index.json, so read the index first). This is a nearest-entries list, not a point-in-area decision. Worked examples, with outputs, are in the repository at examples/try-it/.

\`\`\`
# OpenPlaceRules try-it: nearest sourced place rules to a point (static JSON, no key).
import json, math, urllib.request
BASE = "https://openplacerules.org/api/v1"
def get(u):  # any failure raises, 404 included: a missing file must never read as "nothing here"
    with urllib.request.urlopen(u, timeout=20) as r: return json.load(r)
def km(a, b, c, d):
    r = math.pi / 180
    x = math.sin((c-a)*r/2)**2 + math.cos(a*r)*math.cos(c*r)*math.sin((d-b)*r/2)**2
    return 12742 * math.asin(math.sqrt(x))
def nearest(lat, lng, activity, n=3):
    listed = set(get(f"{BASE}/near/index.json")["tiles"])  # read first; if this fails, no tile is requested
    y, x = math.floor(lat), math.floor(lng); seen = {}
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            key = f"{y+dy}/{(x+dx+180)%360-180}"
            if key not in listed: continue   # not listed = nothing there, do not request it
            for p in get(f"{BASE}/near/{key}.json")["places"]:   # a listed tile that fails is an error, not "nothing"
                if p.get("lat") is not None and activity in (p.get("rules") or {}):
                    seen[p["id"]] = p
    return sorted(seen.values(), key=lambda p: km(lat, lng, p["lat"], p["lng"]))[:n]
for p in nearest(41.90293, 12.4544, "recording"):
    print(f"{km(41.90293,12.4544,p['lat'],p['lng']):5.2f} km  {p['name']}  recording={p['rules']['recording']}  status={p.get('status','in_force')}")
\`\`\`

For a decision at a point (circles, polygons, chains and proposed rules handled), use the MCP tool check_place_rules:

\`\`\`
npx -y github:openplacerules/openplacerules.github.io
\`\`\`

The first npx run clones the repo and can take from half a minute to several minutes (run it once in a terminal first; later starts take about 10 seconds). Faster: git clone --depth 1 https://github.com/openplacerules/openplacerules.github.io.git, then node openplacerules.github.io/mcp-server.js. The Docker image ghcr.io/openplacerules/mcp:0.3.0 uses its bundled snapshot unless run with -e PLACE_RULES_OFFLINE=0. Unknown never means allowed. Informational, not legal advice.

## For places
- [Validate a file](${SITE}/validate/): checks a place-rules.json in the browser against the JSON Schema
- [Make a file](${SITE}/new/), [print a door sign](${SITE}/sign.html), [claim your place](${SITE}/claim.html)
- [Widget](${SITE}/widget/): embed a place's rules with ${SITE}/widget/v1.js (data-place=<id>) or an iframe at ${SITE}/embed/<id>/
- [Website badge](${SITE}/badges/): ${SITE}/badge/<id>.svg, status listed or verified by owner (status value owner-verified; not an endorsement)
- [Verify your place](${SITE}/verify/): a listed place proves its official domain with {"openplacerules":{"id","token"}} in /.well-known/place-rules.json or a DNS TXT record openplacerules-verify=<id>:<token> at _openplacerules.<domain>; a daily check marks the entry verified by owner (API fields owner_verified, verification, owner_verification)

## Places by jurisdiction
${countries.map((cc) => `- [${cname(cc)}](${SITE}/c/${cc.toLowerCase()}/): ${byCountry[cc].length} places`).join('\n')}
`);
require(path.join(root, 'lib/community_site.js')).enhance({ out, entries });
require(path.join(root, 'scripts/build_front_preview.js')).built(out, entries);
console.log(`growth layer: ${entries.length} place pages, ${countries.length} country pages, ${urls.length} sitemap URLs -> ${out}`);
