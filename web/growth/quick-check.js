(function () {
  'use strict';
  var REPO = 'https://github.com/openplacerules/openplacerules.github.io';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function oneLine(s) { return String(s == null ? '' : s).replace(/[\r\n]+/g, ' ').trim(); }

  function issueUrl(e, kind) {
    var changed = kind === 'changed';
    var source = e.source && typeof e.source === 'object' ? e.source.url : e.source;
    var body = [
      'Check: ' + (changed ? 'changed' : 'confirmed'),
      'Entry id: ' + oneLine(e.id),
      'Place: ' + oneLine(e.name),
      'Source URL: ' + (oneLine(source) || 'No source listed'),
      'Page: https://openplacerules.org/p/' + encodeURIComponent(e.id) + '/',
      '',
      changed ? 'Something changed. What changed (optional):' :
        'Yes, still right. I checked this entry and it matches the current source or the place.'
    ];
    if (changed) body.push('', '', 'New public source (optional):');
    var params = [
      ['template', changed ? 'check-changed.md' : 'check-confirmed.md'],
      ['title', (changed ? 'Something changed: ' : 'Still right: ') + oneLine(e.name) + ' (' + e.id + ')'],
      ['labels', changed ? 'check:changed' : 'check:confirmed'],
      ['body', body.join('\n')]
    ];
    return REPO + '/issues/new?' + params.map(function (p) {
      return p[0] + '=' + encodeURIComponent(p[1]);
    }).join('&');
  }

  function html(e, full, newTab) {
    function link(kind, text, cls) {
      var attrs = "<a class=\"opr-check-btn " + cls + "\" href=\"" + esc(issueUrl(e, kind)) + "\" rel=\"nofollow noopener\"";
      if (newTab) attrs += " target=\"_blank\"";
      return attrs + " aria-label=\"" + esc(text + ': ' + e.name + ' (opens a GitHub issue)') + "\">" + text + "</a>";
    }
    return '<span class="opr-check ' + (full ? 'opr-check-full' : 'opr-check-compact') +
      '" data-opr-check="' + esc(e.id) + '" role="group" aria-label="' + esc('Still right? Check ' + e.name) + '">' +
      '<span class="opr-check-title">Still right?</span>' +
      '<span class="opr-check-actions">' + link('confirmed', 'Yes, still right', 'opr-check-yes') +
      link('changed', 'Something changed', 'opr-check-no') + '</span>' +
      (full ? '<span class="opr-check-note">Know this place? One quick check helps keep its rules current. Each choice opens a prefilled GitHub issue that you only need to submit (a GitHub account is required).</span>' : '') +
      '</span>';
  }

  var css =
    '.opr-check{box-sizing:border-box;display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin:8px 0 2px;font:400 13px/1.4 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;letter-spacing:normal;text-align:left;color:#3a3a3c}' +
    '.opr-check *{box-sizing:border-box}' +
    '.opr-check .opr-check-title{font-weight:600;margin-right:2px}' +
    '.opr-check .opr-check-actions{display:inline-flex;flex-wrap:wrap;gap:6px}' +
    '.opr-check a.opr-check-btn{display:inline-flex;align-items:center;justify-content:center;min-height:32px;padding:4px 11px;margin:0;border:1px solid #d2d2d7;border-radius:980px;background:#fff;color:#0062cc;text-decoration:none;font:500 12.5px/1.25 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;cursor:pointer;white-space:normal}' +
    '.opr-check a.opr-check-btn:hover{background:#f0f5fc;border-color:#a8bdd8}' +
    '.opr-check a.opr-check-btn:focus-visible{outline:3px solid #0071e3;outline-offset:2px}' +
    '.opr-check.opr-check-full{display:grid;gap:10px;margin:18px 0;padding:18px 20px;background:#fff;border:1px solid #e5e5ea;border-radius:18px;box-shadow:0 1px 3px rgba(0,0,0,.04);color:#1d1d1f}' +
    '.opr-check-full .opr-check-title{font-size:19px;letter-spacing:-.02em}' +
    '.opr-check.opr-check-full .opr-check-actions{gap:8px}' +
    '.opr-check.opr-check-full a.opr-check-btn{min-height:44px;padding:9px 18px;font-size:14px}' +
    '.opr-check.opr-check-full a.opr-check-yes{background:#0066d6;border-color:#0066d6;color:#fff}' +
    '.opr-check.opr-check-full a.opr-check-yes:hover{background:#0054b3;border-color:#0054b3}' +
    '.opr-check .opr-check-note{font-size:12.5px;color:#6e6e73}' +
    '@media(max-width:480px){.opr-check a.opr-check-btn{min-height:40px}.opr-check.opr-check-full{padding:16px}.opr-check.opr-check-full .opr-check-actions{display:grid;grid-template-columns:1fr 1fr}.opr-check.opr-check-full a.opr-check-btn{padding:8px 6px;text-align:center}}' +
    '@media(max-width:800px){.leaflet-popup-content:has(.opr-check){max-height:320px;overflow-y:auto;overflow-x:hidden;overscroll-behavior:contain}}' +
    '@media print{.opr-check{display:none!important}}';

  var api = { issueUrl: issueUrl, html: html, css: css };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof window === 'undefined' || typeof document === 'undefined') return;
  window.OpenPlaceRulesQuickCheck = api;

  var current = document.currentScript;
  if (!current || !current.src) return;
  var base = new URL('../', current.src);
  var dataPromise = null;
  var data = null;
  var pending = false;

  function entryFromLink(a) {
    var href = a.getAttribute('href');
    if (!href || href.indexOf('p/') === -1) return null;
    try {
      var u = new URL(href, location.href);
      var rest = null;
      var full = u.origin + u.pathname;
      if (full.indexOf(base.origin + base.pathname + 'p/') === 0) rest = full.slice((base.origin + base.pathname + 'p/').length);
      else if (u.origin === 'https://openplacerules.org' && u.pathname.indexOf('/p/') === 0) rest = u.pathname.slice(3);
      if (rest === null) return null;
      var m = rest.match(/^([^/]+)\/(?:index\.html)?$/);
      return m ? decodeURIComponent(m[1]) : null;
    } catch (err) { return null; }
  }

  function load() {
    if (!dataPromise) {
      dataPromise = fetch(new URL('data/quick-check.json', base).href)
        .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
        .then(function (d) { data = d; return d; });
    }
    return dataPromise;
  }

  function collect(root, maps) {
    if (!root) return;
    if (root.nodeType !== 1 && root.nodeType !== 9 && root.nodeType !== 11) return;
    var marked = [];
    if (root.nodeType === 1 && root.matches('#list .item[data-id],[data-opr-entry]')) marked.push(root);
    Array.prototype.push.apply(marked, root.querySelectorAll('#list .item[data-id],[data-opr-entry]'));
    var links = [];
    if (root.nodeType === 1 && root.matches('a[href]')) links.push(root);
    Array.prototype.push.apply(links, root.querySelectorAll('a[href]'));

    marked.forEach(function (el) {
      if (el.hasAttribute('data-opr-seen')) return;
      var id = el.getAttribute('data-opr-entry') || el.getAttribute('data-id');
      maps.markers.push({ el: el, id: id });
    });
    links.forEach(function (a) {
      if (a.hasAttribute('data-opr-seen')) return;
      if (a.closest('.opr-check,pre,code,footer,header,nav,textarea,script,select,.opr,.leaflet-tooltip')) return;
      var id = entryFromLink(a);
      if (id) maps.links.push({ el: a, id: id });
    });
  }

  function hasControl(container, id) {
    var nodes = container.querySelectorAll('[data-opr-check]');
    for (var i = 0; i < nodes.length; i++) if (nodes[i].getAttribute('data-opr-check') === id) return true;
    return false;
  }

  function make(id) {
    var d = data[id];
    var t = document.createElement('template');
    t.innerHTML = html({ id: id, name: d[0], source: d[1] }, false, window.self !== window.top);
    return t.content.firstElementChild;
  }

  function scan(root) {
    var maps = { markers: [], links: [] };
    collect(root, maps);
    if (!maps.markers.length && !maps.links.length) return;

    maps.markers.concat(maps.links).forEach(function (x) { x.el.setAttribute('data-opr-seen', ''); });
    load().then(function () {
      var popups = [];
      maps.markers.forEach(function (x) {
        if (!x.el.isConnected || !Object.prototype.hasOwnProperty.call(data, x.id)) return;
        if (x.el.classList.contains('item')) {
          if (!hasControl(x.el, x.id)) x.el.appendChild(make(x.id));
        } else {
          x.el.replaceWith(make(x.id));
          var popup = document.querySelector('.leaflet-popup-content');
          if (popup) popups.push(popup);
        }
      });

      var processed = [];
      maps.links.forEach(function (x) {
        var a = x.el, id = x.id;
        if (!a.isConnected || !Object.prototype.hasOwnProperty.call(data, id)) return;
        var place = location.pathname.slice(base.pathname.length).match(/^p\/([^/]+)\//);
        // Badge previews on a place page link back to that same place.
        if (place && decodeURIComponent(place[1]) === id && document.getElementById('still-right')) return;

        var container = a.closest('li,td,th,article') || a.parentElement;
        if (!container) return;
        if (container === document.body || container.tagName === 'MAIN') return;
        if (hasControl(container, id)) return;

        var ids = {};
        Array.prototype.forEach.call(container.querySelectorAll('a[href]'), function (b) {
          if (b.closest('.opr-check')) return;
          var other = entryFromLink(b);
          if (other) ids[other] = true;
        });
        var control = make(id);
        if (Object.keys(ids).length > 1) {
          var next = a.nextSibling;
          while (next && !(next.nodeType === 1 && (next.tagName === 'BR' || (next.tagName === 'A' && entryFromLink(next))))) next = next.nextSibling;
          if (next && next.parentNode) next.parentNode.insertBefore(control, next);
          else a.parentNode.insertBefore(control, a.nextSibling);
        } else {
          container.appendChild(control);
        }
        processed.push(control);
      });
      if (popups.length) document.dispatchEvent(new CustomEvent('opr:quickcheck'));
    }).catch(function () {
      // The original links remain usable if the extra check data cannot load.
    });
  }

  document.addEventListener('click', function (ev) {
    if (ev.target && ev.target.closest && ev.target.closest('.opr-check')) ev.stopPropagation();
  }, true);

  function start() {
    scan(document.body);
    var queue = [];
    var observer = new MutationObserver(function (records) {
      records.forEach(function (r) {
        Array.prototype.forEach.call(r.addedNodes, function (n) {
          if (n.nodeType === 1 && !n.matches('.opr-check') && !n.closest('.opr-check')) queue.push(n);
        });
      });
      if (!queue.length || pending) return;
      pending = true;
      requestAnimationFrame(function () {
        pending = false;
        var batch = queue; queue = [];
        var set = new Set(batch);
        batch.forEach(function (n) {
          if (!n.isConnected) return;
          for (var p = n.parentNode; p; p = p.parentNode) if (set.has(p)) return;
          scan(n);
        });
      });
    });
    observer.observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
