// Adds contributor recognition and quick checks across the generated static site.
'use strict';
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const Q = require('../web/growth/quick-check.js');
const L = require('../web/growth/leaderboard.js');
const leaderboardCss = "\nbody:has(#leaderboard-content){background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,\"SF Pro Text\",system-ui,sans-serif}\n.lb-hero{text-align:center;padding:32px 0 12px}.lb-hero h1{font-size:42px;line-height:1.1;letter-spacing:-.035em;margin:0 0 14px}\n.lb-hero p{max-width:560px;margin:0 auto;color:#515154;font-size:18px}\n#leaderboard-content h2{font-size:23px;letter-spacing:-.02em;margin:36px 0 12px}\n.lb-card{background:#fff;border:1px solid #e5e5ea;border-radius:18px;padding:18px 22px;box-shadow:0 1px 3px rgba(0,0,0,.03)}\n.lb-list,.lb-table{padding:4px 22px}\n#leaderboard-content table{border-collapse:collapse;width:100%;font-size:15px}\n#leaderboard-content th,#leaderboard-content td{padding:15px 6px;border-bottom:1px solid #ececf0;vertical-align:top}\n#leaderboard-content tr:last-child>*{border-bottom:0}\n#leaderboard-content thead th{font-size:12px;color:#6e6e73;font-weight:500;padding-top:12px;padding-bottom:10px}\n#leaderboard-content .lb-rank{width:42px;color:#6e6e73;padding-top:19px}\n#leaderboard-content .lb-points{text-align:right;width:68px;font-variant-numeric:tabular-nums}\n#leaderboard-content .lb-list .lb-points strong{font-size:22px}\n.lb-person{display:flex;align-items:center;gap:11px;min-height:36px;overflow-wrap:anywhere}\n.lb-avatar{display:inline-flex;align-items:center;justify-content:center;flex:0 0 36px;height:36px;border-radius:50%;background:#eaf2ff;color:#0058bd;font-weight:600}\n.lb-sub{display:block;color:#6e6e73;font-size:13px;font-weight:400;margin-top:3px}\n.lb-details{margin:4px 0 0 47px;font-size:13px}.lb-details summary{cursor:pointer;color:#0062cc;padding:3px 0;width:max-content;max-width:100%}\n.lb-details ul{padding-left:18px;margin:8px 0 0}.lb-details li{margin:8px 0;overflow-wrap:anywhere}\n#leaderboard-content .lb-table tbody th{font-weight:600}\n.lb-pending{list-style:none;padding:0;margin:0}.lb-pending li{padding:10px 0;border-bottom:1px solid #ececf0;overflow-wrap:anywhere}.lb-pending li:first-child{padding-top:0}.lb-pending li:last-child{padding-bottom:0;border:0}\n.lb-inline{color:#6e6e73;font-size:13px;margin-left:6px}\n.lb-notes{padding-left:22px;color:#515154;font-size:14px}.lb-notes li{margin:7px 0}\n.lb-actions{text-align:center;margin:20px 0}.lb-actions .btn{border-radius:980px;padding:10px 18px;min-height:24px}\n.lb-sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}\n.lb a:focus-visible,.lb summary:focus-visible{outline:3px solid #0071e3;outline-offset:3px}\n@media(max-width:480px){.lb-hero{padding-top:12px}.lb-hero h1{font-size:34px}.lb-hero p{font-size:16px}.lb-card{padding:16px}.lb-list,.lb-table{padding:2px 12px}#leaderboard-content th,#leaderboard-content td{padding:12px 4px}#leaderboard-content .lb-rank{width:27px}#leaderboard-content .lb-points{width:48px}.lb-details{margin-left:0}.lb-notes{padding-left:20px}}\n";

function renderPages({ write, page, urls, repo, esc }) {
  const file = path.join(root, 'data', 'leaderboard.json');
  const rules = require('./leaderboard-rules.json');
  const data = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) :
    { generatedAt: null, leaderboard: [], team: [], pending: [], rules, limits: {} };
  const body = '<div class="lb"><style>' + leaderboardCss + '</style>' +
    '<div class="lb-hero"><h1>Contributor leaderboard</h1><p>Thank you to everyone who helps keep OpenPlaceRules accurate and useful. Your help keeps these rules up to date.</p></div>' +
    '<div class="lb-actions"><a class="btn" href="../places/">Check a place</a><a class="btn alt" href="#lb-rules">How points work</a><a class="btn alt" href="../contribute/">Other ways to help</a></div>' +
    '<div id="leaderboard-content" data-repo="' + esc(repo) + '" data-generated="' + esc(data.generatedAt || '') + '">' + L.render(data, repo) + '</div>' +
    '<p class="lb-sub">This leaderboard is based on public GitHub contributions. Would you prefer not to appear here? Email <a href="mailto:hello@openplacerules.org?subject=Remove%20me%20from%20the%20contributor%20leaderboard">hello@openplacerules.org</a> and we will remove you. The separate <a href="../credits/">credits page</a> is for people who choose to add their own credit.</p>' +
    '<script src="../growth/leaderboard.js" defer><\/script></div>';
  write('leaderboard/index.html', page({
    rel: 'leaderboard/index.html', depth: 1,
    title: 'Contributor leaderboard · OpenPlaceRules',
    desc: 'Recognizing the people who add, check, translate and improve the open OpenPlaceRules registry.',
    body,
  }));
  urls.push('/leaderboard/');
}

function enhance({ out, entries }) {
  const write = (rel, content) => {
    const f = path.join(out, rel);
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, content);
  };
  const byId = new Map(entries.map((e) => [e.id, e]));
  const compact = Object.create(null);
  for (const e of entries) compact[e.id] = [e.name, (e.source && e.source.url) || ''];
  write('data/quick-check.json', JSON.stringify(compact));
  if (fs.existsSync(path.join(root, 'data/leaderboard.json'))) {
    fs.copyFileSync(path.join(root, 'data/leaderboard.json'), path.join(out, 'data/leaderboard.json'));
  }
  write('growth/quick-check.css', Q.css + '\n');

  function walk(dir) {
    for (const d of fs.readdirSync(dir, { withFileTypes: true })) {
      const f = path.join(dir, d.name);
      if (d.isDirectory()) walk(f);
      else if (d.isFile() && d.name.endsWith('.html')) processFile(f);
    }
  }

  function processFile(f) {
    const rel = path.relative(out, f).split(path.sep).join('/');
    // Image sources and redirect pages are not interactive lists.
    if (/^p\/[^/]+\/card\.html$/.test(rel) || rel === 'brand/og.html') return;
    let h = fs.readFileSync(f, 'utf8');
    if (h.includes('<!--opr-community-->') || /http-equiv=["']refresh["']/i.test(h)) return;
    if (!/<\/body>/i.test(h)) return;

    const depth = rel.split('/').length - 1;
    const up = rel === '404.html' ? '/' : depth ? '../'.repeat(depth) : './';
    const embed = rel.match(/^embed\/([^/]+)\/index\.html$/);
    if (embed) {
      const e = byId.get(embed[1]);
      if (!e) return;
      const control = Q.html(e, false, true);
      const end = h.lastIndexOf('</section></div>');
      if (end >= 0) h = h.slice(0, end) + control + h.slice(end);
      const dark = '@media(prefers-color-scheme:dark){.opr[data-theme=auto] .opr-check{color:#f5f5f7}}' +
        '.opr[data-theme=dark] .opr-check{color:#f5f5f7}';
      h = h.replace('</head>', () => '<style>' + Q.css + dark + '</style></head>');
      h = h.replace('</body>', () => '<!--opr-community--></body>');
      fs.writeFileSync(f, h);
      return;
    }

    const place = rel.match(/^p\/([^/]+)\/index\.html$/);
    if (place && byId.has(place[1])) {
      const e = byId.get(place[1]);
      const label = String('Check ' + e.name).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      const block = '<section id="still-right" aria-label="' + label + '">' + Q.html(e, true, false) + '</section>';
      const at = h.indexOf('>Report a correction</a>');
      if (at >= 0) {
        const end = h.indexOf('</p>', at);
        h = h.slice(0, end + 4) + block + h.slice(end + 4);
      } else {
        h = h.replace('</main>', () => block + '</main>');
      }
    }

    if (rel !== 'embed.html') h = addNav(h, up);
    if (rel === 'sign.html') {
      h = h.replace(/<\/body>/i, () => '<!--opr-community--></body>');
      fs.writeFileSync(f, h);
      return;
    }
    inject(f, h, up, rel);
  }

  function addNav(h, up) {
    const target = up + 'leaderboard/';
    if (h.includes('href="' + target + '"')) return h;
    const footer = h.match(/<footer\b[^>]*>[\s\S]*?<\/footer>/i);
    const link = '<a href="' + target + '">Contributor leaderboard</a>';
    if (footer) {
      const original = footer[0];
      const contribute = /<a\b[^>]*>Contribute<\/a>/i;
      const updated = contribute.test(original)
        ? original.replace(contribute, (m) => m + ' · ' + link)
        : original.replace(/<\/footer>/i, () => '<p>' + link + '</p></footer>');
      return h.replace(original, () => updated);
    }
    const home = '<a href="contribute/">Contribute</a> · <a href="recent/">';
    if (h.includes(home)) {
      return h.replace(home, () => '<a href="contribute/">Contribute</a> · ' + link + ' · <a href="recent/">');
    }
    const nav = h.match(/<nav\b[^>]*>[\s\S]*?<\/nav>/i);
    if (nav) return h.replace(nav[0], () => nav[0].replace(/<\/nav>/i, () => link + '</nav>'));
    return h.replace(/<\/body>/i, () => '<footer class="opr-community-footer" style="padding:16px;text-align:center;font:14px system-ui,sans-serif;">' + link + '</footer></body>');
  }

  function inject(f, h, up, rel) {
    const dynamic = ['index.html', 'check.html', 'near/index.html', 'embed.html', 'validate/index.html', 'verify/index.html', 'for-venues/index.html'];
    const hasEntries = dynamic.includes(rel) || /^p\/[^/]+\/index\.html$/.test(rel) ||
      /p\/[a-z0-9-]+\//i.test(h);
    if (hasEntries) {
      const assets = '<link rel="stylesheet" href="' + up + 'growth/quick-check.css">' +
        '<script src="' + up + 'growth/quick-check.js" defer><\/script>';
      h = h.includes('</head>') ? h.replace('</head>', () => assets + '</head>') : assets + h;
    }
    h = h.replace(/<\/body>/i, () => '<!--opr-community--></body>');
    fs.writeFileSync(f, h);
  }

  walk(out);
}

module.exports = { renderPages, enhance };
