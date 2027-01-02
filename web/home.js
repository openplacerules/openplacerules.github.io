(function () {
  'use strict';

  var FEATURED = {
    sf:      { id: 'san-francisco-international-airport-sfo-filming-policy', activity: 'recording', label: 'San Francisco' },
    nyc:     { id: 'hudson-river-park-new-york-drones-prohibited', activity: 'drones', label: 'New York' },
    london:  { id: 'central-london-royal-parks-hyde-park-kensington-gardens-st-j', activity: 'drones', label: 'London' },
    tokyo:   { id: 'meiji-jingu', activity: 'recording', label: 'Tokyo' },
    bangkok: { id: 'suvarnabhumi-airport-9-km-drone-zone', activity: 'drones', label: 'Bangkok' },
    toronto: { id: 'toronto-sidewalks-delivery-robots-ban', activity: 'robots', label: 'Toronto' }
  };

  var entries = [];
  var selectedEntry = null;
  var activeActivity = 'recording';
  var activeSearchIndex = -1;
  var lastMatches = [];

  var $search = document.getElementById('placeSearch');
  var $clear = document.getElementById('searchClear');
  var $results = document.getElementById('searchResults');
  var $hudCard = document.getElementById('hudCard');
  var $hudContent = document.getElementById('hudContent');
  var $hudBadge = document.getElementById('hudBadge');
  var $hudCoords = document.getElementById('hudCoords');
  var $hudPlace = document.getElementById('hudPlace');
  var $hudIcon = document.getElementById('hudIcon');
  var $hudTitle = document.getElementById('hudTitle');
  var $hudSummary = document.getElementById('hudSummary');
  var $hudSource = document.getElementById('hudSource');
  var $hudMeta = document.getElementById('hudMeta');
  var $hudPageLink = document.getElementById('hudPageLink');

  var cityButtons = Array.prototype.slice.call(document.querySelectorAll('.city-chip'));
  var segButtons = Array.prototype.slice.call(document.querySelectorAll('.seg-btn'));

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function rankOf(val) {
    if (val === 'prohibited') return 3;
    if (val === 'restricted') return 2;
    if (val === 'allowed') return 1;
    return 0;
  }

  function ruleForActivity(entry, activity) {
    if (!entry || !entry.rules) return 'unknown';
    if (activity === 'recording') {
      var r = entry.rules.recording;
      var cg = entry.rules.camera_glasses;
      if (rankOf(cg) > rankOf(r)) return cg;
      if (r) return r;
      if (cg) return cg;
      return 'unknown';
    }
    return entry.rules[activity] || 'unknown';
  }

  function headlineFor(status, activity) {
    var noun = activity === 'drones' ? 'Drones'
      : activity === 'robots' ? 'Delivery robots'
      : 'Recording';
    if (status === 'prohibited') return noun + ' not permitted here';
    if (status === 'restricted') return noun + ' restricted here';
    if (status === 'allowed') return noun + ' permitted with conditions';
    return 'No ' + noun.toLowerCase() + ' rule found';
  }

  function badgeFor(status) {
    return typeof window.sourceStates === 'function' ? window.sourceStates(status) : status;
  }

  function iconFor(status) {
    if (status === 'prohibited' || status === 'restricted') return '!';
    if (status === 'allowed') return '\u2713';
    return '?';
  }

  function renderHud(entry, activity, animate) {
    if (!entry) return;
    selectedEntry = entry;
    activeActivity = activity;

    segButtons.forEach(function (btn) {
      btn.setAttribute('aria-pressed', btn.dataset.activity === activity ? 'true' : 'false');
    });

    var status = ruleForActivity(entry, activity);
    var coreNote = null;
    if (status === 'unknown' && entry.location && entry.location.lat != null && window.PlaceRulesCore) {
      var checkAct = activity === 'recording' ? 'recording' : activity;
      var res = window.PlaceRulesCore.check(entries, { lat: entry.location.lat, lng: entry.location.lng, activity: checkAct });
      if (res && res.answer && res.answer !== 'unspecified' && res.answer !== 'unknown') {
        status = res.answer;
        if (res.matches && res.matches[0]) coreNote = res.matches[0];
      }
    }

    var apply = function () {
      $hudCard.className = 'hud-card status-' + status;
      $hudBadge.textContent = badgeFor(status);
      $hudIcon.textContent = iconFor(status);
      $hudTitle.textContent = headlineFor(status, activity);

      var loc = entry.location || {};
      $hudCoords.textContent = (loc.lat != null && loc.lng != null)
        ? Number(loc.lat).toFixed(4) + ', ' + Number(loc.lng).toFixed(4)
        : (entry.country || '');

      var placeMeta = [entry.name, entry.region, entry.country].filter(Boolean).join(' · ');
      $hudPlace.textContent = placeMeta;

      if (status === 'unknown') {
        $hudSummary.textContent = 'The registry has no ' + (activity === 'drones' ? 'drone' : activity === 'robots' ? 'robot' : 'recording') + ' rule for this place. Unknown never means allowed. Local law and on-site signs still apply.';
      } else if (coreNote && coreNote.id !== entry.id) {
        $hudSummary.textContent = 'Applies via nearby rule (' + coreNote.name + '): ' + (coreNote.summary || entry.summary || '');
      } else {
        $hudSummary.textContent = entry.summary || 'See the official source for full conditions.';
      }

      var srcUrl = (coreNote && coreNote.source && coreNote.source.url) || (entry.source && entry.source.url) || '';
      var srcPub = (coreNote && coreNote.source && coreNote.source.publisher) || (entry.source && entry.source.publisher) || srcUrl;
      if (srcUrl) {
        $hudSource.href = srcUrl;
        $hudSource.textContent = srcUrl.replace(/^https?:\/\//, '');
        $hudSource.style.display = 'inline-block';
      } else {
        $hudSource.style.display = 'none';
      }

      var ver = /^verified/i.test(entry.verification || '') ? 'Verified by owner' : 'Reported, unverified by owner';
      $hudMeta.textContent = (srcPub ? srcPub + ' · ' : '') + ver;
      $hudPageLink.href = 'p/' + encodeURIComponent(entry.id) + '/';
    };

    if (animate) {
      $hudContent.classList.add('animating');
      window.setTimeout(function () {
        apply();
        $hudContent.classList.remove('animating');
      }, 130);
    } else {
      apply();
    }
  }

  function selectCity(key) {
    var cfg = FEATURED[key];
    if (!cfg) return;
    cityButtons.forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.city === key ? 'true' : 'false');
    });
    var found = entries.find(function (e) { return e.id === cfg.id; })
      || entries.find(function (e) { return e.name.toLowerCase().indexOf(cfg.label.toLowerCase()) !== -1; })
      || entries[0];
    if (found) {
      $search.value = found.name;
      $clear.classList.add('show');
      renderHud(found, cfg.activity, true);
    }
  }

  function closeSearch() {
    $results.classList.remove('open');
    $search.setAttribute('aria-expanded', 'false');
    activeSearchIndex = -1;
  }

  function updateSearch(query) {
    var q = query.trim().toLowerCase();
    $clear.classList.toggle('show', q.length > 0);
    if (!q) { closeSearch(); return; }
    var terms = q.split(/\s+/);
    lastMatches = entries.filter(function (e) {
      var hay = (e.name + ' ' + (e.region || '') + ' ' + (e.country || '') + ' ' + (e.kind || '')).toLowerCase();
      for (var i = 0; i < terms.length; i++) if (hay.indexOf(terms[i]) === -1) return false;
      return true;
    }).slice(0, 10);

    if (!lastMatches.length) {
      $results.innerHTML = '<div class="search-item" style="cursor:default;color:var(--opr-muted)">No matching place in the registry.</div>';
      $results.classList.add('open');
      $search.setAttribute('aria-expanded', 'true');
      return;
    }

    $results.innerHTML = lastMatches.map(function (e, idx) {
      return '<button type="button" class="search-item" role="option" data-idx="' + idx + '">' +
        '<span class="search-item-name">' + esc(e.name) + '</span>' +
        '<span class="search-item-meta">' + esc([e.region, e.country].filter(Boolean).join(', ')) + '</span>' +
      '</button>';
    }).join('');
    activeSearchIndex = -1;
    $results.classList.add('open');
    $search.setAttribute('aria-expanded', 'true');
  }

  function pickSearchEntry(entry) {
    if (!entry) return;
    $search.value = entry.name;
    $clear.classList.add('show');
    closeSearch();
    cityButtons.forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
    var act = activeActivity;
    if (ruleForActivity(entry, act) === 'unknown') {
      if (entry.rules.recording || entry.rules.camera_glasses) act = 'recording';
      else if (entry.rules.drones) act = 'drones';
      else if (entry.rules.robots) act = 'robots';
    }
    renderHud(entry, act, true);
  }

  $search.addEventListener('input', function () { updateSearch($search.value); });
  $search.addEventListener('keydown', function (ev) {
    var items = $results.querySelectorAll('.search-item[data-idx]');
    if (!items.length) return;
    if (ev.key === 'ArrowDown') {
      ev.preventDefault();
      activeSearchIndex = (activeSearchIndex + 1) % items.length;
    } else if (ev.key === 'ArrowUp') {
      ev.preventDefault();
      activeSearchIndex = (activeSearchIndex - 1 + items.length) % items.length;
    } else if (ev.key === 'Enter' && activeSearchIndex >= 0) {
      ev.preventDefault();
      pickSearchEntry(lastMatches[activeSearchIndex]);
      return;
    } else if (ev.key === 'Escape') {
      closeSearch();
      return;
    } else {
      return;
    }
    items.forEach(function (el, idx) { el.classList.toggle('active', idx === activeSearchIndex); });
  });

  $results.addEventListener('click', function (ev) {
    var btn = ev.target.closest('.search-item[data-idx]');
    if (!btn) return;
    pickSearchEntry(lastMatches[Number(btn.dataset.idx)]);
  });

  $clear.addEventListener('click', function () {
    $search.value = '';
    $clear.classList.remove('show');
    closeSearch();
    $search.focus();
  });

  document.addEventListener('click', function (ev) {
    if (!ev.target.closest('.search-wrap')) closeSearch();
  });

  cityButtons.forEach(function (btn) {
    btn.addEventListener('click', function () { selectCity(btn.dataset.city); });
  });

  segButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (selectedEntry) renderHud(selectedEntry, btn.dataset.activity, true);
    });
  });

  var pendingHero = null;
  document.addEventListener('opr:select-place', function (ev) {
    if (!entries.length) { pendingHero = ev.detail; return; }
    var e = entries.find(function (x) { return x.id === ev.detail.id; });
    if (!e) return;
    var requested = ev.detail.activity;
    if (requested === 'recording' || requested === 'camera_glasses') activeActivity = 'recording';
    else if (requested === 'drones' || requested === 'robots') activeActivity = requested;
    pickSearchEntry(e);
  });

  fetch('data/stats.json')
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (st) {
      if (!st) return;
      document.querySelectorAll('[data-stat="entries"]').forEach(function (el) { el.textContent = Number(st.entries).toLocaleString(); });
      document.querySelectorAll('[data-stat="jurisdictions"]').forEach(function (el) { el.textContent = Number(st.jurisdictions).toLocaleString(); });
      document.querySelectorAll('[data-stat="official_sources"]').forEach(function (el) { el.textContent = Number(st.official_sources).toLocaleString(); });
      document.querySelectorAll('[data-stat="owner_verified"]').forEach(function (el) { el.textContent = Number(st.owner_verified).toLocaleString(); });
    })
    .catch(function () {});

  window.OpenPlaceRulesSeed()
    .then(function (seed) {
      entries = (seed && seed.entries) || [];

      var initial = entries.find(function (e) { return e.id === FEATURED.sf.id; }) || entries[0];
      if (initial) {
        $search.value = initial.name;
        $clear.classList.add('show');
        renderHud(initial, 'recording', false);
      }
      if (pendingHero) { var p = pendingHero; pendingHero = null; document.dispatchEvent(new CustomEvent('opr:select-place', { detail: p })); }
    })
    .catch(function () {
      $hudTitle.textContent = 'Could not load registry data';
      $hudSummary.textContent = 'Please refresh the page to try again.';
    });
})();
