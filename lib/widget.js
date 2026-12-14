// OpenPlaceRules venue widget: shared render core. Plain ES5 so the same code
// runs in Node (the static /embed/<id>/ pages, tests) and in browsers (bundled
// into /widget/v1.js by scripts/build_growth.js with lib/widget_loader.js).
// Renders an API v1 place record to HTML; no network, no globals.
var OPRW = (function () {
  var ACTS = [['camera_glasses', 'Camera glasses'], ['recording', 'Recording'], ['ai_capture', 'AI capture'], ['robots', 'Robots'], ['drones', 'Drones']];
  var WORD = { prohibited: 'Not permitted', restricted: 'Restricted', allowed: 'Permitted', none: 'Not stated' };
  // [text, background] per theme and state. Every pair, and text on the card
  // background, is at least 4.5:1 (checked in tests/widget.test.js).
  var PAL = {
    light: { bg: '#ffffff', fg: '#1a1a1a', mu: '#4a4a4a', bd: '#c8c8c8', ln: '#0b57d0',
      prohibited: ['#9b1c1c', '#fdecec'], restricted: ['#7a4100', '#fff1dc'], allowed: ['#14612e', '#e6f4ea'], none: ['#4a4a4a', '#efefef'] },
    dark: { bg: '#1b1b1b', fg: '#f2f2f2', mu: '#c4c4c4', bd: '#4a4a4a', ln: '#8ab4f8',
      prohibited: ['#ffb4b4', '#3d1515'], restricted: ['#ffd08a', '#3a2a10'], allowed: ['#9be3b0', '#12301c'], none: ['#d6d6d6', '#2e2e2e'] }
  };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function httpsOnly(u) { return /^https:\/\/[^\s"'<>]+$/i.test(u || '') ? u : null; }
  function vars(p) {
    var s = '--bg:' + p.bg + ';--fg:' + p.fg + ';--mu:' + p.mu + ';--bd:' + p.bd + ';--ln:' + p.ln;
    for (var k in WORD) s += ';--' + k + ':' + p[k][0] + ';--' + k + 'b:' + p[k][1];
    return s;
  }
  // root: ':host' inside a shadow root, '.opr' in a normal page.
  function css(root) {
    return root + '{all:initial;display:block}' +
      '.opr{' + vars(PAL.light) + ';box-sizing:border-box;max-width:480px;background:var(--bg);color:var(--fg);border:1px solid var(--bd);border-radius:10px;padding:14px 16px;font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;text-align:left}' +
      '.opr[data-theme=dark]{' + vars(PAL.dark) + '}' +
      '@media (prefers-color-scheme:dark){.opr[data-theme=auto]{' + vars(PAL.dark) + '}}' +
      '.opr *{box-sizing:border-box}.opr h2{font-size:17px;line-height:1.3;margin:0 0 4px;color:var(--fg)}' +
      '.opr p{margin:6px 0}.opr .mu{color:var(--mu);font-size:13px}' +
      '.opr ul{list-style:none;margin:8px 0;padding:0}.opr .r li{display:flex;justify-content:space-between;gap:8px;padding:5px 0;border-top:1px solid var(--bd)}' +
      '.opr .r li:first-child{border-top:0}.opr .v{font-weight:600;border-radius:999px;padding:1px 10px;white-space:nowrap}' +
      '.opr .z li{font-size:13px;color:var(--mu);padding:2px 0}' +
      Object.keys(WORD).map(function (k) { return '.opr .' + k + '{color:var(--' + k + ');background:var(--' + k + 'b)}'; }).join('') +
      '.opr a{color:var(--ln);text-decoration:underline;text-underline-offset:2px}.opr a:focus-visible,.opr summary:focus-visible{outline:3px solid var(--ln);outline-offset:2px;border-radius:3px}' +
      '.opr .st{display:inline-block;font-size:12px;font-weight:600;border:1px solid var(--bd);border-radius:4px;padding:0 6px;color:var(--fg)}' +
      '.opr .pr{font-size:14px;border-left:4px solid var(--restricted);background:var(--restrictedb);color:var(--fg);padding:4px 8px;border-radius:4px}' +
      '.opr details{font-size:14px}.opr summary{cursor:pointer;color:var(--ln)}' +
      '@media (max-width:360px){.opr{padding:12px}.opr .r li{flex-wrap:wrap}}';
  }
  function status(p) { return p && p.owner_verified ? 'owner-verified' : 'listed'; }
  // p: API v1 place record. o: { theme: light|dark|auto, uid: unique suffix for ids }
  function html(p, o) {
    o = o || {};
    var th = /^(light|dark|auto)$/.test(o.theme) ? o.theme : 'auto';
    var hid = 'opr-h-' + String(o.uid || p.id).replace(/[^a-z0-9-]/gi, '');
    var rules = p.rules || {}, st = status(p), ov = p.owner_verification && p.owner_verification.status === 'verified' ? p.owner_verification : null;
    var rows = ACTS.concat(rules.ai_agents ? [['ai_agents', 'AI agents']] : []).map(function (a) {
      var v = rules[a[0]], k = WORD[v] ? v : 'none';
      return '<li><span>' + a[1] + '</span><span class="v ' + k + '">' + (WORD[v] || (v ? esc(v) : WORD.none)) + '</span></li>';
    }).join('');
    var zones = (p.zones || []).map(function (z) {
      var parts = ACTS.concat([['ai_agents', 'AI agents']]).filter(function (a) { return z[a[0]]; }).map(function (a) { return a[1] + ': ' + esc(WORD[z[a[0]]] || z[a[0]]); });
      return parts.length ? '<li>' + esc(z.zone) + ' · ' + parts.join(', ') + '</li>' : '';
    }).join('');
    var s = p.source || {}, src = httpsOnly(s.url), via = httpsOnly(s.found_via), page = httpsOnly(p.page);
    return '<div class="opr" data-theme="' + th + '" lang="en"><section aria-labelledby="' + hid + '">' +
      '<h2 id="' + hid + '">Rules for ' + esc(p.name) + '</h2>' +
      '<p><span class="st">' + (st === 'owner-verified' ? 'Verified by owner' : 'Listed') + '</span> <span class="mu">' +
      (st === 'owner-verified' ? (ov && ov.verified_at ? 'The place proved its domain on ' + esc(ov.verified_at) + '.' : 'Confirmed by the place itself.') : 'Reported from a public source, not yet confirmed by the place.') + '</span></p>' +
      (p.status === 'proposed' ? '<p class="pr"><b>Proposed, not in force.</b> The official record shows this rule under consideration, not adopted.</p>' : '') +
      (p.status === 'starts_soon' ? '<p class="pr"><b>' + (p.effective_from ? 'Starts ' + esc(p.effective_from) : 'Starts soon') + '.</b> Not yet in force.</p>' : '') +
      (p.status === 'under_review' || p.status === 'under-review' ? '<p class="pr"><b>Under review.</b> Check the official source before relying on this.</p>' : '') +
      (p.status === 'unverifiable' ? '<p class="pr"><b>Unverifiable.</b> The official source could not be confirmed.</p>' : '') +
      (p.stale ? '<p class="pr"><b>Source stale.</b> Check before relying on this.</p>' : '') +
      (p.expires && p.status !== 'proposed' && p.status !== 'starts_soon' && String(p.expires) < new Date().toISOString().slice(0, 10) ? '<p class="pr"><b>Expired' + (p.expires ? ' ' + esc(p.expires) : '') + '.</b> No longer in force.</p>' : '') +
      (p.applies_at === 'own_sites' ? '<p class="mu">Applies only at ' + esc(p.name) + '\u2019s own sites' + ((p.sites || []).length ? ': ' + p.sites.map(function (x) { return esc(x.name); }).join('; ') : '') + '.</p>' : '') +
      '<ul class="r" aria-label="Device rules">' + rows + '</ul>' +
      (zones ? '<p class="mu">Some areas differ:</p><ul class="z">' + zones + '</ul>' : '') +
      (p.summary ? '<details><summary>Details</summary><p>' + esc(p.summary) + '</p></details>' : '') +
      '<p class="mu">Source: ' + (src ? '<a href="' + esc(src) + '" rel="noopener noreferrer" target="_blank">' + esc(s.publisher || src) + '</a>' : esc(s.publisher || 'not given')) +
      (via ? ' · <a href="' + esc(via) + '" rel="noopener noreferrer" target="_blank">found via</a>' : '') + (p.retrieved ? ' · checked ' + esc(p.retrieved) : '') + '</p>' +
      '<p class="mu">Informational, not legal advice. Signs and staff on site come first.</p>' +
      (page ? '<p><a href="' + esc(page) + '" target="_blank" rel="noopener">See ' + esc(p.name) + ' on OpenPlaceRules</a></p>' : '') +
      '</section></div>';
  }
  return { ACTS: ACTS, WORD: WORD, PAL: PAL, esc: esc, css: css, html: html, status: status };
})();
if (typeof module !== 'undefined') module.exports = OPRW;
