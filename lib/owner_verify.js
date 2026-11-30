// Self-serve owner verification of a registry entry (/verify/, SPEC §7.3).
// Shared by Node (scripts/verify_owner.js, the build, tests) and the browser
// (/verify/ inlines this file). Plain ES5, no network here.
//
// 1. Token: deterministic from the entry id and the domain, so no server or
//    account is needed: "opr-" + first 24 base64url chars of
//    SHA-256("openplacerules-verify/v1\n<id>\n<domain>"). Anyone can compute it;
//    it only binds the proof to one entry. The proof itself is control of the domain.
// 2. Proof: https://<domain>/.well-known/place-rules.json with
//    {"openplacerules": {"id": "<id>", "token": "<token>"}} (or an array of those),
//    or a DNS TXT record "openplacerules-verify=<id>:<token>" at <domain> or
//    _openplacerules.<domain>.
// 3. Domain rule (matchDomain): see the comment there.
var OPRV = (function () {
  var PREFIX = 'openplacerules-verify/v1';
  var TXT_RE = /^openplacerules-verify=([a-z0-9][a-z0-9-]{0,99}):(opr-[A-Za-z0-9_-]{16,64})$/;
  var ID_RE = /^[a-z0-9][a-z0-9-]{0,99}$/;
  var TOKEN_RE = /^opr-[A-Za-z0-9_-]{16,64}$/;
  // Multi-label public suffixes we meet in the registry (subset of the Public
  // Suffix List). Anything not listed is treated as a one-label TLD.
  var SUFFIXES = ('co.uk org.uk ac.uk gov.uk ltd.uk plc.uk nhs.uk police.uk sch.uk me.uk net.uk ' +
    'com.au net.au org.au edu.au gov.au asn.au id.au nsw.gov.au vic.gov.au qld.gov.au wa.gov.au sa.gov.au tas.gov.au act.gov.au nt.gov.au ' +
    'co.nz org.nz net.nz govt.nz ac.nz school.nz co.jp or.jp ne.jp ac.jp go.jp lg.jp ed.jp com.sg edu.sg gov.sg org.sg net.sg ' +
    'com.hk org.hk gov.hk edu.hk net.hk com.cn gov.cn org.cn edu.cn net.cn com.tw gov.tw edu.tw org.tw co.kr go.kr or.kr ac.kr re.kr ' +
    'co.th go.th or.th ac.th in.th com.kh gov.kh org.kh edu.kh com.my gov.my org.my edu.my com.vn gov.vn edu.vn com.ph gov.ph edu.ph ' +
    'co.id go.id or.id ac.id co.in gov.in ac.in nic.in org.in net.in com.br gov.br org.br edu.br com.mx gob.mx org.mx edu.mx ' +
    'com.ar gob.ar org.ar co.za gov.za org.za ac.za com.tr gov.tr edu.tr org.tr co.il gov.il org.il ac.il com.eg gov.eg ' +
    'gc.ca gov.bc.ca qc.ca on.ca bc.ca ab.ca com.es gob.es org.es edu.es gouv.fr asso.fr com.pl gov.pl org.pl edu.pl gv.at ac.at co.at or.at ' +
    'gov.ie gov.it edu.it gov.pt com.pt org.pt gov.gr gov.sa com.sa gov.ae co.ae ac.ae gov.qa com.qa ' +
    'github.io gitlab.io netlify.app vercel.app pages.dev web.app firebaseapp.com herokuapp.com azurewebsites.net cloudfront.net blogspot.com wordpress.com wixsite.com squarespace.com ' +
    'ak.us al.us ar.us az.us ca.us co.us ct.us dc.us de.us fl.us ga.us hi.us ia.us id.us il.us in.us ks.us ky.us la.us ma.us md.us me.us mi.us mn.us mo.us ms.us mt.us nc.us nd.us ne.us nh.us nj.us nm.us nv.us ny.us oh.us ok.us or.us pa.us ri.us sc.us sd.us tn.us tx.us ut.us va.us vt.us wa.us wi.us wv.us wy.us').split(' ');
  var SUFFIX = {}; for (var i = 0; i < SUFFIXES.length; i++) SUFFIX[SUFFIXES[i]] = 1;
  // Shared platforms: a page hosted there says nothing about who owns a venue.
  var SHARED = ('amazonaws.com googleusercontent.com google.com googleapis.com sharepoint.com azureedge.net akamaihd.net archive.org ' +
    'x.com twitter.com facebook.com instagram.com youtube.com linkedin.com medium.com substack.com dropbox.com box.com scribd.com issuu.com yumpu.com ' +
    'github.com gitlab.com notion.site canva.site webflow.io wikipedia.org wikimedia.org tripadvisor.com reddit.com legistar.com korea.kr').split(' ');
  var SHARED_SET = {}; for (var j = 0; j < SHARED.length; j++) SHARED_SET[SHARED[j]] = 1;

  function normalizeDomain(d) {
    var s = String(d == null ? '' : d).trim().toLowerCase();
    s = s.replace(/^[a-z]+:\/\//, '').replace(/[\/?#].*$/, '').replace(/\.$/, '').replace(/^www\./, '');
    if (/[@:\s]/.test(s)) return null; // userinfo, ports, spaces
    if (!/^(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/.test(s)) return null;
    return s;
  }
  function hostOf(url) {
    var m = /^https?:\/\/([^\/?#:@]+)(?::\d+)?(?:[\/?#]|$)/i.exec(String(url || ''));
    return m ? normalizeDomain(m[1]) : null;
  }
  function publicSuffix(host) {
    var l = host.split('.');
    for (var k = Math.max(0, l.length - 3); k < l.length; k++) { var s = l.slice(k).join('.'); if (k < l.length - 1 && SUFFIX[s]) return s; }
    return l[l.length - 1];
  }
  function registrable(host) {
    var ps = publicSuffix(host);
    if (host === ps) return null;
    var rest = host.slice(0, host.length - ps.length - 1).split('.');
    return rest[rest.length - 1] + '.' + ps;
  }
  // Domains an entry may be verified from: the host of an official website field
  // (entry.website, if present) and the host of the entry's source when the
  // source is official or owner-published. Secondary sources (news, blogs) do not count.
  function officialHosts(e) {
    var out = [], src = e && e.source || {};
    var w = hostOf(e && e.website); if (w) out.push(w);
    if (src.type === 'official' || src.type === 'owner') { var h = hostOf(src.url); if (h && out.indexOf(h) < 0) out.push(h); }
    return out;
  }
  // Matching rule. The claimed domain D (lower-case, "www." dropped) must be the
  // official host H itself, or a parent of H down to H's registrable domain
  // (example: H = visit.museum.org.uk lets D be visit.museum.org.uk or museum.org.uk,
  // not org.uk and not other.museum.org.uk). Exact label matching blocks lookalikes
  // (museurn.org.uk, museum-org.uk, museum.org.uk.evil.com); punycode (xn--) is
  // accepted only when it equals H. Public suffixes and shared platforms
  // (cloud storage, social networks, document hosts) never match.
  function matchDomain(domain, e) {
    var d = normalizeDomain(domain);
    if (!d) return { ok: false, reason: 'That is not a valid domain name.' };
    var hosts = officialHosts(e);
    if (!hosts.length) return { ok: false, reason: 'This entry has no official source domain to verify against. Its source is a secondary report, so owner verification needs a maintainer: open an issue.' };
    for (var i = 0; i < hosts.length; i++) {
      var h = hosts[i], r = registrable(h);
      if (!r || SHARED_SET[r]) continue;
      if (/(^|\.)xn--/.test(d) && d !== h) continue;
      if (d === h || (h.slice(-(d.length + 1)) === '.' + d && d.length >= r.length && (d === r || d.slice(-(r.length + 1)) === '.' + r))) return { ok: true, domain: d, host: h };
    }
    var usable = hosts.filter(function (h) { var r = registrable(h); return r && !SHARED_SET[r]; });
    if (!usable.length) return { ok: false, reason: 'This entry\'s source is on a shared site (' + hosts.join(', ') + '), such as a government portal or a document host, so it cannot be verified by domain. Open an issue and we will add your own official source first.' };
    return { ok: false, reason: 'The domain must be the official domain of this entry: ' + usable.map(function (h) { return registrable(h) === h ? h : h + ' or ' + registrable(h); }).join(', ') + '.' };
  }
  function message(id, domain) { return PREFIX + '\n' + id + '\n' + domain; }
  function tokenFromDigest(bytes) {
    var bin = ''; for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    var b64 = typeof btoa === 'function' ? btoa(bin) : Buffer.from(bytes).toString('base64');
    return 'opr-' + b64.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '').slice(0, 24);
  }
  // Node: synchronous. Browser: tokenAsync (Web Crypto).
  function token(id, domain) {
    var c = require('crypto');
    return tokenFromDigest(new Uint8Array(c.createHash('sha256').update(message(id, normalizeDomain(domain)), 'utf8').digest()));
  }
  function tokenAsync(id, domain) {
    var data = new TextEncoder().encode(message(id, normalizeDomain(domain)));
    return crypto.subtle.digest('SHA-256', data).then(function (buf) { return tokenFromDigest(new Uint8Array(buf)); });
  }
  function proofsFromWellKnown(doc) {
    var o = doc && doc.openplacerules, list = Object.prototype.toString.call(o) === '[object Array]' ? o : o ? [o] : [];
    var out = [];
    for (var i = 0; i < list.length && i < 50; i++) { var p = list[i]; if (p && ID_RE.test(p.id) && TOKEN_RE.test(p.token)) out.push({ id: p.id, token: p.token }); }
    return out;
  }
  function proofsFromTxt(records) {
    var out = [];
    for (var i = 0; i < (records || []).length; i++) {
      var m = TXT_RE.exec(String(records[i]).replace(/^"|"$/g, '').trim());
      if (m) out.push({ id: m[1], token: m[2] });
    }
    return out;
  }
  function snippets(id, domain, tok) {
    return {
      wellKnownUrl: 'https://' + domain + '/.well-known/place-rules.json',
      wellKnown: JSON.stringify({ openplacerules: { id: id, token: tok } }, null, 2),
      txtName: '_openplacerules.' + domain,
      txtValue: 'openplacerules-verify=' + id + ':' + tok,
    };
  }
  return { PREFIX: PREFIX, TXT_RE: TXT_RE, ID_RE: ID_RE, TOKEN_RE: TOKEN_RE, SHARED: SHARED, normalizeDomain: normalizeDomain, hostOf: hostOf,
    publicSuffix: publicSuffix, registrable: registrable, officialHosts: officialHosts, matchDomain: matchDomain, message: message,
    tokenFromDigest: tokenFromDigest, token: token, tokenAsync: tokenAsync, proofsFromWellKnown: proofsFromWellKnown, proofsFromTxt: proofsFromTxt, snippets: snippets };
})();
if (typeof module !== 'undefined') module.exports = OPRV;
