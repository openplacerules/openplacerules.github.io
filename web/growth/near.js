// "Near me" page logic (/near/). Pure helpers are exported for Node tests; in a browser the page wires itself up.
// Privacy: the position from navigator.geolocation is only used in memory, in this tab. It is never sent, stored or put in the URL.
// The only request this page makes is for the site's own static data file (../data/seed.json).
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.OPRNear = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones'];
  const LABEL = { camera_glasses: 'Camera glasses', recording: 'Recording / photos', ai_capture: 'AI capture', robots: 'Robots', drones: 'Drones', ai_agents: 'AI agents' };
  // EU-wide entries also apply in member states.
  const EU = new Set(['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE']);

  function haversineKm(lat1, lng1, lat2, lng2) {
    const R = 6371.0088, toR = (d) => (d * Math.PI) / 180;
    const dLat = toR(lat2 - lat1), dLng = toR(lng2 - lng1);
    const a = Math.sin(dLat / 2) ** 2 + Math.cos(toR(lat1)) * Math.cos(toR(lat2)) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.min(1, Math.sqrt(a)));
  }
  const validPoint = (lat, lng) => typeof lat === 'number' && typeof lng === 'number' && Number.isFinite(lat) && Number.isFinite(lng) && Math.abs(lat) <= 90 && Math.abs(lng) <= 180;
  // The entry's map point: location first, then a circle geometry's centre. null when the entry has no coordinates.
  function pointOf(e) {
    const L = (e && e.location) || {};
    if (validPoint(L.lat, L.lng)) return { lat: L.lat, lng: L.lng };
    const g = e && e.geometry;
    if (g && g.type === 'circle' && Array.isArray(g.center) && validPoint(g.center[0], g.center[1])) return { lat: g.center[0], lng: g.center[1] };
    return null;
  }
  // Chains, operators and systems whose rule applies only at their own sites (same rule as PlaceRulesCore.appliesAt).
  function isOwnSites(e) {
    if (!e) return false;
    if (e.applies_at === 'own_sites' || e.applies_at === 'area') return e.applies_at === 'own_sites';
    if (e.geometry || e.kind === 'jurisdiction') return false;
    if (e.scope === 'multi_site' || e.scope === 'organization') return true;
    return e.scope === 'jurisdiction' && !!e.location && e.location.precision === 'representative_point';
  }
  const sitesOf = (e) => (Array.isArray(e && e.sites) ? e.sites : []).filter((s) => s && validPoint(s.lat, s.lng));
  const isEnded = (e, today) => !!(e.expires && e.expires < today);
  const todayStr = () => new Date().toISOString().slice(0, 10);
  // Entries with coordinates, nearest first (ties by name). Ended (expired) rules are left out.
  // A chain or operator is listed here only through its listed sites (distance to the nearest one, with
  // x.site set); its representative point never counts. See chainsNear() for the rest.
  function nearest(entries, lat, lng, opts) {
    opts = opts || {};
    if (!validPoint(lat, lng)) throw new Error('lat and lng must be valid numbers');
    const today = opts.today || todayStr();
    const out = [];
    for (const e of entries || []) {
      if (isEnded(e, today)) continue;
      if (isOwnSites(e)) {
        let best = null;
        for (const s of sitesOf(e)) { const km = haversineKm(lat, lng, s.lat, s.lng); if (!best || km < best.km) best = { e, km, site: s }; }
        if (best) out.push(best);
        continue;
      }
      const p = pointOf(e);
      if (!p) continue;
      out.push({ e, km: haversineKm(lat, lng, p.lat, p.lng) });
    }
    out.sort((a, b) => a.km - b.km || String(a.e.name).localeCompare(String(b.e.name)));
    return opts.limit ? out.slice(0, opts.limit) : out;
  }
  // Chains and operators with rules here: own-sites entries whose representative point is within opts.km
  // (default 50 km) and that have no listed site nearer than that. They apply only at their own sites.
  function chainsNear(entries, lat, lng, opts) {
    opts = opts || {};
    if (!validPoint(lat, lng)) throw new Error('lat and lng must be valid numbers');
    const today = opts.today || todayStr(), maxKm = opts.km || 50, out = [];
    for (const e of entries || []) {
      if (isEnded(e, today) || !isOwnSites(e)) continue;
      if (sitesOf(e).some((s) => haversineKm(lat, lng, s.lat, s.lng) <= maxKm)) continue; // shown in the main list at its site
      const p = pointOf(e);
      if (!p) continue;
      const km = haversineKm(lat, lng, p.lat, p.lng);
      if (km <= maxKm) out.push({ e, km });
    }
    out.sort((a, b) => a.km - b.km || String(a.e.name).localeCompare(String(b.e.name)));
    return out;
  }
  const inCountry = (e, cc) => { cc = String(cc || '').toUpperCase(); return e.country === cc || (e.country === 'EU' && EU.has(cc)); };
  // Rules with no map point that still apply in a country (country-level fallback).
  function countryWide(entries, cc, opts) {
    const today = (opts && opts.today) || todayStr();
    return (entries || []).filter((e) => !pointOf(e) && !isEnded(e, today) && inCountry(e, cc)).sort((a, b) => String(a.name).localeCompare(String(b.name)));
  }
  // Every live entry in a country, alphabetical (manual country pick).
  function inCountryList(entries, cc, opts) {
    const today = (opts && opts.today) || todayStr();
    return (entries || []).filter((e) => !isEnded(e, today) && inCountry(e, cc)).sort((a, b) => String(a.name).localeCompare(String(b.name)));
  }
  // The country of the nearest located entry (used to pick country-wide rules after a geolocation lookup).
  function likelyCountry(sorted) { const top = sorted && sorted[0]; return top && top.km <= 300 ? top.e.country : null; }
  // Manual "city or place" fallback, done locally against the data (no geocoding service).
  // Returns {lat, lng, label} for the best matching entry point, or null.
  function findPlace(entries, query) {
    const q = String(query || '').trim().toLowerCase();
    if (q.length < 2) return null;
    let best = null;
    for (const e of entries || []) {
      const p = pointOf(e);
      if (!p) continue;
      const gq = String((e.location && e.location.geocode_query) || '').toLowerCase();
      const fields = [[gq.split(',')[0].trim(), 0], [String(e.region || '').toLowerCase(), 1], [gq, 2], [String(e.name || '').toLowerCase(), 3]];
      for (const [f, rank] of fields) {
        if (!f) continue;
        const score = f === q ? rank * 2 : f.includes(q) ? rank * 2 + 1 : null;
        if (score == null) continue;
        if (!best || score < best.score) best = { score, lat: p.lat, lng: p.lng, label: rank === 3 ? e.name : (rank === 1 ? e.region : (e.location.geocode_query || e.name)) };
        break;
      }
    }
    return best ? { lat: best.lat, lng: best.lng, label: best.label } : null;
  }
  function formatDistance(km) {
    if (!Number.isFinite(km)) return '';
    if (km < 1) return Math.max(10, Math.round(km * 100) * 10) + ' m';
    if (km < 10) return km.toFixed(1) + ' km';
    return Math.round(km).toLocaleString('en-US') + ' km';
  }
  const ruleClass = (v) => { const b = String(v || '').trim().split(/\s/)[0].toLowerCase(); return ['allowed', 'restricted', 'prohibited'].includes(b) ? b : 'unspecified'; };
  // Display copy must never sound like OpenPlaceRules is granting permission (same wording as the place pages).
  const displayVal = (v) => ({ allowed: 'source: permitted', restricted: 'source: restricted', prohibited: 'source: not permitted', unspecified: 'not stated' }[ruleClass(v)]);
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const safeUrl = (u) => /^https?:\/\//i.test(String(u || '')) ? String(u) : '';

  // km: a number shows the distance; null marks a country-wide rule; undefined shows no badge.
  // opts.site: the listed site the distance is measured to; opts.chain: card in the chains list.
  function cardHtml(e, km, up, opts) {
    up = up || '../'; opts = opts || {};
    const own = isOwnSites(e), n = sitesOf(e).length;
    const scopeLine = own ? '<div class="near-scope">' + (opts.site ? 'Chain or operator: this distance is to its listed site <b>' + esc(opts.site.name) + '</b>. The rule applies only at its own sites.'
      : 'Applies only at ' + esc(e.name) + '’s own sites' + (n ? ' (' + n + ' listed, none this close)' : ', not across this area. The registry has no site locations for it') + '.') + '</div>' : '';
    const proposed = e.status === 'proposed' ? '<div class="near-scope near-proposed"><b>Proposed, not in force.</b> The official record shows this rule under consideration, not adopted.</div>' : '';
    // ai_agents is optional and self-declared: shown only where it is stated.
    const set = ACTS.concat(e.rules && e.rules.ai_agents ? ['ai_agents'] : []).filter((a) => e.rules && e.rules[a]);
    const unset = ACTS.filter((a) => !(e.rules && e.rules[a]));
    const src = e.source || {};
    const href = safeUrl(src.url);
    return '<li class="near-card">'
      + '<div class="near-top"><a class="near-name" href="' + up + 'p/' + encodeURIComponent(e.id) + '/">' + esc(e.name) + '</a>'
      + (opts.chain ? '<span class="near-dist cw">own sites only</span>' : typeof km === 'number' ? '<span class="near-dist">' + esc(formatDistance(km)) + '</span>' : km === null ? '<span class="near-dist cw">' + (own ? 'own sites only' : 'country-wide') + '</span>' : '') + '</div>'
      + '<div class="muted">' + esc([e.region, e.country].filter(Boolean).join(', ')) + ' · ' + esc(String(e.kind || '').replace(/_/g, ' ')) + (/^verified/.test(e.verification || '') ? ' · verified by owner' : ' · reported, unverified by owner') + '</div>'
      + proposed + scopeLine
      + (e.summary ? '<p class="near-sum">' + esc(e.summary) + '</p>' : '')
      + '<div class="near-rules">' + set.map((a) => '<span class="near-rule ' + ruleClass(e.rules[a]) + '"><b>' + esc(LABEL[a]) + '</b> ' + esc(displayVal(e.rules[a])) + '</span>').join('') + '</div>'
      + (unset.length ? '<div class="muted near-unset">Not stated: ' + esc(unset.map((a) => LABEL[a]).join(', ')) + ' (not stated never means allowed)</div>' : '')
      + '<div class="near-links">' + (href ? 'Source: <a href="' + esc(href) + '" rel="nofollow noopener">' + esc(src.publisher || href) + '</a>' : 'Source: not linked')
      + ' · <a href="' + up + 'p/' + encodeURIComponent(e.id) + '/">Entry page</a></div></li>';
  }

  // ---------- browser wiring ----------
  function init(doc) {
    const $ = (id) => doc.getElementById(id);
    const app = $('near-app');
    if (!app) return;
    const up = app.getAttribute('data-up') || '../';
    const status = $('near-status'), list = $('near-list'), cw = $('near-cw'), more = $('near-more'), fallback = $('near-fallback'), btn = $('near-go'), ch = $('near-chains');
    let data = null, shown = 20, current = [];
    const say = (html, kind) => { status.innerHTML = html; status.className = 'near-status' + (kind ? ' ' + kind : ''); status.hidden = !html; };
    const load = () => data ? Promise.resolve(data) : fetch(up + 'data/seed.json', { credentials: 'omit' }).then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }).then((d) => (data = d.entries || []));
    function renderList() {
      list.innerHTML = current.slice(0, shown).map((x) => cardHtml(x.e, x.km, up, { site: x.site })).join('');
      more.hidden = current.length <= shown;
    }
    function renderCountryWide(cc, skipIds) {
      const rows = cc ? countryWide(data, cc).filter((e) => !skipIds || !skipIds.has(e.id)) : [];
      cw.innerHTML = rows.length ? '<h2>Rules without a map point that apply in this country</h2><ul class="near-list">' + rows.map((e) => cardHtml(e, null, up)).join('') + '</ul>' : '';
    }
    function renderChains(rows) {
      if (!ch) return;
      ch.innerHTML = rows.length ? '<h2>Chains and operators with rules here</h2><p class="muted">These apply only at their own sites (their branches, buildings or exam rooms), not across this area. Each is drawn at one representative point, which is not the site near you.</p><ul class="near-list">'
        + rows.map((x) => cardHtml(x.e, x.km, up, { chain: true })).join('') + '</ul>' : '';
    }
    function showFrom(lat, lng, label) {
      current = nearest(data, lat, lng); shown = 20;
      const total = data.length, located = data.filter((e) => isOwnSites(e) ? sitesOf(e).length : pointOf(e)).length;
      say((label ? 'Nearest to <b>' + esc(label) + '</b>. ' : 'Nearest to you. ') + 'Showing the closest entries out of ' + located + ' with a real map location (chains and operators count only at their listed sites; ' + (total - located) + ' entries are listed under chains and operators or by country instead).');
      renderList();
      renderChains(chainsNear(data, lat, lng));
      renderCountryWide(likelyCountry(current));
    }
    btn.addEventListener('click', () => {
      if (!('geolocation' in navigator) || !navigator.geolocation) {
        say('Your browser does not support location. Pick a country or type a city below instead.', 'warn'); fallback.open = true; return;
      }
      btn.disabled = true; say('Asking your browser for your location…');
      navigator.geolocation.getCurrentPosition((p) => {
        load().then(() => { btn.disabled = false; showFrom(p.coords.latitude, p.coords.longitude, null); })
          .catch(() => { btn.disabled = false; say('Could not load the registry data. Check your connection and try again.', 'warn'); });
      }, (err) => {
        btn.disabled = false; fallback.open = true;
        const msg = err && err.code === 1 ? 'Location permission was denied, so nothing was looked up. You can allow it in your browser settings, or pick a country or type a city below.'
          : err && err.code === 3 ? 'Finding your location took too long. Try again, or pick a country or type a city below.'
          : 'Your location is not available right now. Pick a country or type a city below instead.';
        say(msg, 'warn');
      }, { enableHighAccuracy: false, timeout: 15000, maximumAge: 300000 });
    });
    more.addEventListener('click', () => { shown += 20; renderList(); });
    $('near-country-form').addEventListener('submit', (ev) => {
      ev.preventDefault();
      const cc = $('near-country').value;
      if (!cc) return;
      load().then(() => {
        const rows = inCountryList(data, cc);
        current = rows.map((e) => ({ e, km: pointOf(e) ? undefined : null })); shown = 20;
        const name = $('near-country').selectedOptions[0].textContent.replace(/ \(\d+\)$/, '');
        say(rows.length ? 'All ' + rows.length + ' entries for <b>' + esc(name) + '</b>, A to Z.' : 'No entries for ' + esc(name) + ' yet.');
        renderList(); cw.innerHTML = ''; if (ch) ch.innerHTML = '';
      }).catch(() => say('Could not load the registry data. Check your connection and try again.', 'warn'));
    });
    $('near-city-form').addEventListener('submit', (ev) => {
      ev.preventDefault();
      const q = $('near-city').value;
      load().then(() => {
        const hit = findPlace(data, q);
        if (!hit) { say('No place in the registry matches “' + esc(q) + '”. Try a nearby big city, or pick a country.', 'warn'); list.innerHTML = ''; cw.innerHTML = ''; if (ch) ch.innerHTML = ''; more.hidden = true; return; }
        showFrom(hit.lat, hit.lng, hit.label);
      }).catch(() => say('Could not load the registry data. Check your connection and try again.', 'warn'));
    });
  }
  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => init(document)); else init(document);
  }
  return { ACTS, LABEL, haversineKm, pointOf, isOwnSites, sitesOf, nearest, chainsNear, countryWide, inCountryList, likelyCountry, findPlace, formatDistance, ruleClass, displayVal, cardHtml, esc };
});
