// /validate/ page: checks a place-rules.json entirely in this browser tab.
// Nothing is uploaded: pasted text and chosen files are read locally (FileReader) and never sent.
(function () {
  'use strict';
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const json = (id) => JSON.parse($(id).textContent);
  const schema = json('opr-schema'), samples = json('opr-samples');
  const ACTS = { camera_glasses: 'Camera glasses', recording: 'Recording / photos', ai_capture: 'AI capture', robots: 'Robots', drones: 'Drones', ai_agents: 'AI agents' };

  // "Unexpected token } in JSON at position 41" -> line and column
  function parseError(text, e) {
    const m = /position (\d+)/.exec(e.message) || /line (\d+) column (\d+)/.exec(e.message);
    let where = '';
    if (m && m.length === 2) { const before = text.slice(0, +m[1]).split('\n'); where = ` (line ${before.length}, column ${before[before.length - 1].length + 1})`; }
    else if (m) where = ` (line ${m[1]}, column ${m[2]})`;
    return 'This is not valid JSON' + where + ': ' + e.message.replace(/^JSON\.parse: /, '');
  }

  function run() {
    const text = $('src').value, out = $('result');
    if (!text.trim()) { out.className = 'box'; out.innerHTML = '<span class="muted">Paste a file, choose one, or load a sample.</span>'; return; }
    let doc;
    try { doc = JSON.parse(text); } catch (e) { out.className = 'box bad'; out.innerHTML = '<b>Not valid JSON.</b><ul class="errs"><li>' + esc(parseError(text, e)) + '</li></ul>'; return; }
    const r = PlaceRulesSchema.full(schema, doc, PlaceRulesValidate.validate);
    const warn = [];
    const bytes = new Blob([text]).size;
    if (bytes > 64 * 1024) warn.push(`The file is ${Math.round(bytes / 1024)} KB. The spec asks for under 64 KB.`);
    if (doc && typeof doc === 'object') {
      if (doc.expires && Date.parse(doc.expires) < Date.now()) warn.push('"expires" is in the past, so readers will treat this file as stale.');
      if (doc.rules && typeof doc.rules === 'object' && !Object.keys(doc.rules).length) warn.push('"rules" is empty: every activity is unspecified, which never means allowed.');
      if (!doc.verification) warn.push('No "verification" block. That is fine, but to claim your place with the well-known method add {"method": "well-known", "token": "<token from the claim page>"}.');
    }
    const warnHtml = warn.length ? '<p><b>Notes</b></p><ul class="warns">' + warn.map((w) => '<li>' + esc(w) + '</li>').join('') + '</ul>' : '';
    if (r.valid) {
      const rules = Object.entries(doc.rules || {}).map(([k, v]) => `<span class="pill ${esc(v)}">${esc(ACTS[k] || k)}: ${esc(v)}</span>`).join(' ');
      out.className = 'box good';
      out.innerHTML = `<b>Valid place-rules/0.1 file.</b> ${esc(doc.place.name)}${(doc.zones || []).length ? ` · ${doc.zones.length} zone${doc.zones.length === 1 ? '' : 's'}` : ''}<br>${rules || '<span class="muted">No activities stated.</span>'}${warnHtml}`;
    } else {
      out.className = 'box bad';
      out.innerHTML = `<b>${r.errors.length} problem${r.errors.length === 1 ? '' : 's'} found.</b><ul class="errs">`
        + r.errors.map((e) => `<li><code>${esc(e.path)}</code> ${esc(e.message)}</li>`).join('') + '</ul>' + warnHtml;
    }
  }

  let t;
  $('src').addEventListener('input', () => { clearTimeout(t); t = setTimeout(run, 200); });
  $('check').addEventListener('click', run);
  $('file').addEventListener('change', (ev) => {
    const f = ev.target.files && ev.target.files[0]; if (!f) return;
    const rd = new FileReader();
    rd.onload = () => { $('src').value = String(rd.result); run(); };
    rd.readAsText(f);
  });
  document.querySelectorAll('[data-sample]').forEach((b) => b.addEventListener('click', () => {
    $('src').value = JSON.stringify(samples[b.getAttribute('data-sample')], null, 2); run();
  }));
  const q = new URLSearchParams(location.search).get('sample');
  if (q && samples[q]) $('src').value = JSON.stringify(samples[q], null, 2);
  run();
})();
