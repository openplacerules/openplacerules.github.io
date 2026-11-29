// Network side of owner verification (scripts/verify_owner.js). Fetches
// https://<domain>/.well-known/place-rules.json and looks up DNS TXT records
// over DNS-over-HTTPS. Every call takes opts so tests can mock both:
//   opts.fetchImpl(url, init)  -> fetch-like Response (defaults to global fetch)
//   opts.baseUrl(domain)       -> base URL override (tests only; production is https://<domain>)
//   opts.doh(name)             -> { state: 'ok'|'nxdomain'|'error', txt: [...] }
'use strict';
const V = require('./owner_verify');
const { validate } = require('./validate');

const MAX_BYTES = 64 * 1024;
const TIMEOUT_MS = 15000;
const UA = 'OpenPlaceRules-owner-check/1 (+https://openplacerules.org/verify/)';
const DOH = ['https://cloudflare-dns.com/dns-query', 'https://dns.google/resolve'];

// Redirects are followed by hand (max 3) and must stay on https and on the
// claimed domain or one of its subdomains, so a redirect to another site cannot
// stand in for the venue.
async function getWellKnown(domain, opts = {}) {
  const f = opts.fetchImpl || fetch;
  let url = (opts.baseUrl ? opts.baseUrl(domain) : 'https://' + domain) + '/.well-known/place-rules.json';
  for (let hop = 0; hop < 4; hop++) {
    let res;
    try {
      res = await f(url, { redirect: 'manual', headers: { 'user-agent': UA, accept: 'application/json' }, signal: AbortSignal.timeout(opts.timeoutMs || TIMEOUT_MS) });
    } catch (e) { return { state: 'error', url, detail: String(e.cause && e.cause.code || e.name || e.message) }; }
    if (res.status >= 300 && res.status < 400 && res.headers.get('location')) {
      const next = new URL(res.headers.get('location'), url);
      const h = next.hostname.toLowerCase();
      if (!opts.baseUrl && (next.protocol !== 'https:' || !(h === domain || h.endsWith('.' + domain)))) return { state: 'absent', url, detail: `redirects off the domain to ${next.origin}` };
      url = next.href; continue;
    }
    if (res.status === 404 || res.status === 410) return { state: 'absent', url, detail: `HTTP ${res.status}` };
    if (res.status !== 200) return { state: 'error', url, detail: `HTTP ${res.status}` };
    const buf = Buffer.from(await res.arrayBuffer());
    if (buf.length > MAX_BYTES) return { state: 'absent', url, detail: 'file larger than 64 KB' };
    let doc;
    try { doc = JSON.parse(buf.toString('utf8')); } catch { return { state: 'absent', url, detail: 'not valid JSON' }; }
    const proofs = V.proofsFromWellKnown(doc);
    // The owner's rules are imported only when the whole file is a valid place-rules/0.1 document.
    const v = doc && doc.spec ? validate(doc) : { valid: false, errors: [] };
    return { state: proofs.length ? 'ok' : 'absent', url, proofs, detail: proofs.length ? `${proofs.length} proof(s)` : 'no "openplacerules" block', rules: v.valid ? doc : null, rules_errors: doc && doc.spec && !v.valid ? v.errors.slice(0, 5) : [] };
  }
  return { state: 'absent', url, detail: 'too many redirects' };
}

async function dohTxt(name, opts = {}) {
  if (opts.doh) return opts.doh(name);
  const f = opts.fetchImpl || fetch;
  let last = 'no resolver answered';
  for (const base of DOH) {
    try {
      const r = await f(`${base}?name=${encodeURIComponent(name)}&type=TXT`, { headers: { accept: 'application/dns-json', 'user-agent': UA }, signal: AbortSignal.timeout(10000) });
      if (!r.ok) { last = `${base}: HTTP ${r.status}`; continue; }
      const j = await r.json();
      if (j.Status === 3) return { state: 'nxdomain', txt: [] };
      if (j.Status !== 0) { last = `${base}: DNS status ${j.Status}`; continue; }
      const txt = (j.Answer || []).filter((a) => a.type === 16).map((a) => String(a.data).replace(/" "/g, '').replace(/^"|"$/g, ''));
      return { state: 'ok', txt };
    } catch (e) { last = `${base}: ${e.name || e.message}`; }
  }
  return { state: 'error', txt: [], detail: last };
}

// Every proof published on one domain, with how definite the answer was.
async function checkDomain(domain, opts = {}) {
  const wk = await getWellKnown(domain, opts);
  const d1 = await dohTxt(domain, opts), d2 = await dohTxt('_openplacerules.' + domain, opts);
  const proofs = [];
  for (const p of wk.proofs || []) proofs.push({ ...p, method: 'well-known' });
  for (const p of V.proofsFromTxt([...(d1.txt || []), ...(d2.txt || [])])) if (!proofs.some((q) => q.id === p.id && q.token === p.token)) proofs.push({ ...p, method: 'dns' });
  // definite: every method gave a real answer (no timeouts or server errors), so a
  // missing proof really is missing and may count towards a downgrade.
  const definite = wk.state !== 'error' && d1.state !== 'error' && d2.state !== 'error';
  return { domain, proofs, definite, wellKnown: { state: wk.state, url: wk.url, detail: wk.detail }, dns: { apex: d1.state, sub: d2.state }, rules: wk.rules || null, rules_url: wk.rules ? wk.url : null, rules_errors: wk.rules_errors || [] };
}

// Does this domain prove this entry? Returns the matching method or null.
function proves(check, entryId, domain) {
  const tok = V.token(entryId, domain);
  const hit = check.proofs.filter((p) => p.id === entryId && p.token === tok);
  if (!hit.length) return null;
  return hit.some((p) => p.method === 'well-known') ? 'well-known' : 'dns';
}

module.exports = { getWellKnown, dohTxt, checkDomain, proves, MAX_BYTES };
