// Pure query logic shared by the Node server, the MCP server and the static (browser) build. No dependencies.
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.PlaceRulesCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  const ACTIVITIES = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones', 'ai_agents'];
  const VALUES = ['allowed', 'restricted', 'prohibited'];
  const RANK = { allowed: 1, restricted: 2, prohibited: 3 };
  // Fallback reach for entries that only have a point (no circle/polygon).
  // A single venue (or a venue with zones) reaches 150 m from its point. It may reach further only when its own
  // source defines a larger area: location.reach_m together with location.reach_source (the part of the source
  // that defines the area). See reachOf.
  // Jurisdiction-wide rules apply only inside their mapped boundary (or an explicitly recorded radius), never by
  // default distance from a representative point.
  // multi_site has none: a chain's or operator's representative point is not one of its sites (see appliesAt).
  const DEFAULT_REACH_M = { venue: 150, zones: 150, radius: 0, multi_site: 0, jurisdiction: 0, organization: 0 };
  // Reach around each listed site of an own-sites entry (same as a single venue point) unless the site has an
  // outline (geometry, matched by containment) or its own radius_m.
  const SITE_REACH_M = 150;
  // Separate, informational chains_and_operators list: only close chains/operators, nearest first.
  const NEARBY_OPERATORS_M = 500;
  // Entry status values. "proposed": the official record shows the rule under consideration, not adopted.
  const STATUSES = ['in_force', 'in_force_temporary', 'starts_soon', 'proposed'];

  // "own_sites": a chain, operator or system whose rule applies only at its own sites (multi-site entries with
  // one representative point, organisation-wide rules, exam rooms, school or court systems). "area": everything else.
  // The seed sets applies_at explicitly; entries without it (owner and community files) are classified here.
  function appliesAt(e) {
    if (e.applies_at === 'own_sites' || e.applies_at === 'area') return e.applies_at;
    if (e.geometry || e.kind === 'jurisdiction') return 'area';
    if (e.scope === 'multi_site' || e.scope === 'organization') return 'own_sites';
    if (e.scope === 'jurisdiction' && e.location && e.location.precision === 'representative_point') return 'own_sites';
    return 'area';
  }
  const isOwnSites = (e) => appliesAt(e) === 'own_sites';
  // Reach in metres of an entry's point when it has no geometry.
  function reachOf(e) {
    const L = e.location || {};
    if (e.scope === 'venue' || e.scope === 'zones') {
      return typeof L.reach_m === 'number' && L.reach_m > 0 && L.reach_source ? L.reach_m : DEFAULT_REACH_M[e.scope];
    }
    return L.radius_m || DEFAULT_REACH_M[e.scope] || 0;
  }
  // Does a listed site contain or reach the point? Returns the distance in metres to the site point, or null.
  function siteHit(s, lat, lng) {
    const d = haversine(lat, lng, s.lat, s.lng);
    if (s.geometry && (s.geometry.type === 'Polygon' || s.geometry.type === 'MultiPolygon')) { const g = geometryHit(s.geometry, lat, lng); return g && g.hit ? d : null; }
    return d <= (s.radius_m || SITE_REACH_M) ? d : null;
  }
  // Listed site locations (from an official source) with valid coordinates.
  function sitesOf(e) {
    return (Array.isArray(e.sites) ? e.sites : []).filter((s) => s && typeof s.lat === 'number' && typeof s.lng === 'number' && Math.abs(s.lat) <= 90 && Math.abs(s.lng) <= 180);
  }

  function haversine(lat1, lng1, lat2, lng2) {
    const R = 6371000, toR = (d) => (d * Math.PI) / 180;
    const dLat = toR(lat2 - lat1), dLng = toR(lng2 - lng1);
    const a = Math.sin(dLat / 2) ** 2 + Math.cos(toR(lat1)) * Math.cos(toR(lat2)) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(a));
  }
  // Ray casting on a GeoJSON ring of [lng, lat].
  function inRing(lng, lat, ring) {
    let inside = false;
    for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      const [xi, yi] = ring[i], [xj, yj] = ring[j];
      if ((yi > lat) !== (yj > lat) && lng < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) inside = !inside;
    }
    return inside;
  }
  function inPolygon(lng, lat, rings) { // first ring = outer, rest = holes
    if (!inRing(lng, lat, rings[0])) return false;
    for (let k = 1; k < rings.length; k++) if (inRing(lng, lat, rings[k])) return false;
    return true;
  }
  // Does geometry contain the point? Returns {hit, distance_m, method}.
  function geometryHit(geom, lat, lng) {
    if (!geom) return null;
    if (geom.type === 'circle') {
      const d = haversine(lat, lng, geom.center[0], geom.center[1]);
      return { hit: d <= geom.radius_m, distance_m: Math.round(d), method: 'circle' };
    }
    if (geom.type === 'Polygon') return { hit: inPolygon(lng, lat, geom.coordinates), distance_m: 0, method: 'polygon' };
    if (geom.type === 'MultiPolygon') return { hit: geom.coordinates.some((p) => inPolygon(lng, lat, p)), distance_m: 0, method: 'polygon' };
    return null;
  }

  function isOwner(e) { return /^verified/.test(e.verification || ''); }

  // Lifecycle state of an entry on a given date (YYYY-MM-DD).
  function lifecycle(e, today) {
    today = today || new Date().toISOString().slice(0, 10);
    if (e.stale) return 'stale';
    if (e.status === 'proposed') return 'proposed';
    if (e.expires && e.expires < today) return 'expired';
    if (e.effective_from && e.effective_from > today) return 'not_yet_in_force';
    if (e.status === 'starts_soon' && (!e.effective_from || e.effective_from > today)) return 'not_yet_in_force';
    if (e.temporary) return 'temporary';
    return 'in_force';
  }

  // Stored status to write into the published API, /data/seed.json and page copy on a UTC date
  // (same UTC YYYY-MM-DD compare as lifecycle). starts_soon becomes in_force (or
  // in_force_temporary) once effective_from arrives; in-force entries become expired once
  // expires has passed (expires is inclusive: still in force on that date). The daily Pages
  // rebuild refreshes those files, not only titles (which already use lifecycle).
  function publishedStatus(e, today) {
    today = today || new Date().toISOString().slice(0, 10);
    if (e.status === 'proposed') return e.status;
    if (e.expires && e.expires < today) return 'expired';
    if (e.status === 'starts_soon' && e.effective_from && e.effective_from <= today) {
      return e.temporary ? 'in_force_temporary' : 'in_force';
    }
    return e.status;
  }
  function withPublishedStatus(e, today) {
    const status = publishedStatus(e, today);
    return status === e.status ? e : Object.assign({}, e, { status });
  }

  function search(entries, { q = '', activity, country, value, verified, limit = 200 } = {}) {
    const terms = String(q).toLowerCase().split(/\s+/).filter(Boolean);
    return entries.filter((e) => {
      const hay = [e.id, e.name, e.summary, e.kind, e.country, e.region, e.source && e.source.publisher].join(' ').toLowerCase();
      if (!terms.every((t) => hay.includes(t))) return false;
      if (activity && !e.rules[activity]) return false;
      if (value && activity && e.rules[activity] !== value) return false;
      if (value && !activity && !Object.values(e.rules).includes(value)) return false;
      if (country && String(e.country).toLowerCase() !== String(country).toLowerCase()) return false;
      if (verified === 'true' || verified === true) { if (!isOwner(e)) return false; }
      return true;
    }).slice(0, Number(limit) || 200);
  }

  // "Can I <activity> here?" Owner-verified entries override reported ones; expired/not-yet entries are listed but don't decide.
  function check(entries, { lat, lng, activity = 'recording', date } = {}) {
    lat = Number(lat); lng = Number(lng);
    if (!Number.isFinite(lat) || !Number.isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) throw new Error('lat and lng are required numbers');
    if (!ACTIVITIES.includes(activity)) throw new Error('activity must be one of ' + ACTIVITIES.join(', '));
    const today = date || new Date().toISOString().slice(0, 10);
    const matches = [], operators = [];
    for (const e of entries) {
      if (!e.rules[activity]) continue;
      let m = geometryHit(e.geometry, lat, lng);
      let method = m && m.method;
      let site;
      if (!m && isOwnSites(e)) {
        // Chains and operators count only at listed sites; never by radius from a representative point.
        let best = null;
        for (const s of sitesOf(e)) { const d = siteHit(s, lat, lng); if (d != null && (!best || d < best.d)) best = { d, s }; }
        if (best) { m = { hit: true, distance_m: Math.round(best.d) }; method = 'site'; site = best.s; }
        else {
          const L = e.location || {};
          const sites = sitesOf(e);
          const points = sites.length ? sites : (L.lat != null && L.lng != null ? [L] : []);
          let nearest = Infinity;
          for (const p of points) nearest = Math.min(nearest, haversine(lat, lng, p.lat, p.lng));
          if (nearest <= NEARBY_OPERATORS_M) operators.push({ e, distance_m: Math.round(nearest), state: lifecycle(e, today) });
          continue;
        }
      }
      if (!m) {
        const L = e.location || {};
        if (L.lat == null) continue;
        const reach = reachOf(e);
        if ((e.scope === 'jurisdiction' || e.kind === 'jurisdiction') && !(reach > 0)) continue;
        const d = haversine(lat, lng, L.lat, L.lng);
        m = { hit: d <= reach, distance_m: Math.round(d) }; method = 'near_point';
      }
      if (!m.hit) continue;
      matches.push({ e, distance_m: m.distance_m, method, site, state: lifecycle(e, today) });
    }
    const live = matches.filter((m) => m.state === 'in_force' || m.state === 'temporary');
    const owner = live.filter((m) => isOwner(m.e));
    const deciding = owner.length ? owner : live;
    deciding.sort((a, b) => RANK[b.e.rules[activity]] - RANK[a.e.rules[activity]] || a.distance_m - b.distance_m);
    const top = deciding[0];
    const order = (m) => (isOwner(m.e) ? 0 : 1);
    matches.sort((a, b) => order(a) - order(b) || RANK[b.e.rules[activity]] - RANK[a.e.rules[activity]] || a.distance_m - b.distance_m);
    let confidence = 'none';
    if (top) confidence = isOwner(top.e) ? 'high (verified by owner)'
      : top.method === 'near_point' && top.e.scope !== 'venue' && top.e.scope !== 'zones' ? 'low (location approximate)'
      : top.method === 'near_point' ? 'medium-low (near a reported venue point)'
      : top.method === 'site' && top.site && top.site.geometry ? 'medium (inside the mapped outline of a listed site; reported, unverified by owner)'
      : top.method === 'site' ? 'medium-low (near a listed site of a chain or operator)'
      : 'medium (inside a mapped boundary; reported, unverified by owner)';
    return {
      query: { lat, lng, activity, date: today },
      answer: top ? top.e.rules[activity] : 'unknown',
      // Why the answer is unknown (null when it is allowed / restricted / prohibited). This lookup holds the whole
      // registry, so an unknown here is always "no_matching_rule"; "lookup_error" is set by callers that could not
      // read the registry (the MCP server on its bundled fallback), "tile_not_listed" by the static-API clients.
      reason: top ? null : 'no_matching_rule', retryable: false,
      decided_by: top ? (owner.length ? 'owner_verified' : 'reported') : null,
      explanation: top ? `${top.e.name}: ${top.e.summary}`
        : 'No sourced rule found in this registry for this point. This is not permission: rules may still apply, including local law and on-site signs. Unknown does not mean allowed.',
      confidence,
      matches: matches.map((m) => ({ id: m.e.id, name: m.e.name, value: m.e.rules[activity], state: m.state, match: m.method,
        distance_m: m.distance_m, scope: m.e.scope, zones: m.e.zones, source: m.e.source && m.e.source.url, verification: m.e.verification,
        superseded_by: m.e.superseded_by || undefined, applies_at: appliesAt(m.e), site: m.site ? m.site.name : undefined })),
      // Chains and operators near this point whose rules apply only at their own sites. They never decide the
      // answer here because the registry does not list the site you are at (or lists no sites for them).
      chains_and_operators: operators.sort((a, b) => a.distance_m - b.distance_m).map((o) => ({ id: o.e.id, name: o.e.name, distance_m: o.distance_m, value: o.e.rules[activity], state: o.state,
        applies_at: 'own_sites', note: 'Applies only at its own sites; the registry has no site location for it at this point.', sites_listed: sitesOf(o.e).length,
        source: o.e.source && o.e.source.url, verification: o.e.verification })),
      disclaimer: DISCLAIMER, terms: TERMS_URL,
    };
  }

  // Shown with every API / MCP answer (see legal/terms-of-use.md). Keep short: clients relay it to end users.
  const TERMS_URL = 'https://openplacerules.org/terms.html';
  const DISCLAIMER = 'Information only, not legal advice or permission. Reported entries come from public sources and are unverified by the place owner; unknown does not mean allowed. Law and on-site rules prevail. Terms: ' + TERMS_URL;
  function withNotice(obj) { return Object.assign({}, obj, { disclaimer: DISCLAIMER, terms: TERMS_URL }); }

  function stats(entries, today) {
    const by = {}; for (const a of ACTIVITIES) by[a] = entries.filter((e) => e.rules[a]).length;
    const life = {}; for (const e of entries) { const s = lifecycle(e, today); life[s] = (life[s] || 0) + 1; }
    return { count: entries.length, owner_verified: entries.filter(isOwner).length,
      with_coordinates: entries.filter((e) => e.location && e.location.lat != null).length,
      with_geometry: entries.filter((e) => e.geometry).length,
      own_sites: entries.filter(isOwnSites).length, own_sites_with_listed_sites: entries.filter((e) => isOwnSites(e) && sitesOf(e).length).length,
      countries: [...new Set(entries.map((e) => e.country))].sort(), by_activity: by, lifecycle: life };
  }
  return { ACTIVITIES, VALUES, RANK, STATUSES, DEFAULT_REACH_M, SITE_REACH_M, NEARBY_OPERATORS_M, reachOf, siteHit, appliesAt, isOwnSites, sitesOf, haversine, inPolygon, geometryHit, lifecycle, publishedStatus, withPublishedStatus, isOwner, search, check, stats, DISCLAIMER, TERMS_URL, withNotice };
});
