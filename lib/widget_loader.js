// Browser loader for /widget/v1.js. Finds <script data-place="<id>"> tags and
// renders each place into a Shadow DOM right after its tag. Talks only to the
// API next to this file (/api/v1/places/<id>.json): no cookies, no tracking.
var doc = document, me = doc.currentScript, n = 0;
var BASE = me && me.src ? me.src.replace(/\/widget\/v1(\.min)?\.js(\?.*)?$/, '') : '';
function mount(el, id, opt) {
  opt = opt || {};
  if (!/^[a-z0-9][a-z0-9-]*$/.test(id || '')) return;
  var root = el.attachShadow ? (el.shadowRoot || el.attachShadow({ mode: 'open' })) : el;
  var sh = '<style>' + OPRW.css(el.attachShadow ? ':host' : '.opr-host') + '</style>';
  var th = opt.theme || 'auto', uid = id + '-' + (++n);
  if (!el.attachShadow) el.className += ' opr-host';
  root.innerHTML = sh + '<div class="opr" data-theme="' + OPRW.esc(th) + '" aria-busy="true"><p>Loading place rules…</p></div>';
  fetch((opt.base || BASE) + '/api/v1/places/' + id + '.json', { credentials: 'omit', referrerPolicy: 'no-referrer' })
    .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
    .then(function (j) { root.innerHTML = sh + OPRW.html(j.place, { theme: th, uid: uid }); })
    .catch(function () {
      root.innerHTML = sh + '<div class="opr" data-theme="' + OPRW.esc(th) + '"><p>Place rules could not be loaded. <a href="' + OPRW.esc((opt.base || BASE) + '/p/' + id + '/') + '" target="_blank" rel="noopener">See them on OpenPlaceRules</a>.</p></div>';
    });
}
function scan() {
  var s = doc.querySelectorAll('script[data-place]');
  for (var i = 0; i < s.length; i++) {
    if (s[i].getAttribute('data-opr-done')) continue;
    s[i].setAttribute('data-opr-done', '1');
    var host = doc.createElement('div');
    host.setAttribute('data-openplacerules', s[i].getAttribute('data-place'));
    s[i].parentNode.insertBefore(host, s[i].nextSibling);
    mount(host, s[i].getAttribute('data-place'), { theme: s[i].getAttribute('data-theme') });
  }
}
window.OpenPlaceRulesWidget = { mount: mount, scan: scan, version: '1' };
if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', scan); else scan();
