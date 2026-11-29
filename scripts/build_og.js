#!/usr/bin/env node
// Renders /og/<id>.png (1200x630) for every published entry with @resvg/resvg-js and the vendored fonts.
// PNGs are cached by content hash in .og-cache/ (restored by actions/cache in CI), so unchanged
// cards are copied, not re-rendered.   node scripts/build_og.js [outDir]
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const root = path.join(__dirname, '..');
const { cardSvg } = require(path.join(root, 'lib/og_card.js'));

const FONT_DIR = path.join(root, 'scripts/og-fonts');
const FONTS = fs.readdirSync(FONT_DIR).filter((f) => f.endsWith('.ttf')).sort().map((f) => path.join(FONT_DIR, f));
const RENDER_VERSION = 'og-1'; // bump to invalidate the cache when rendering changes outside the SVG

function fontHash() {
  const h = crypto.createHash('sha256');
  for (const f of FONTS) h.update(path.basename(f)).update(fs.readFileSync(f));
  return h.digest('hex').slice(0, 16);
}

function renderAll(out, entries, { cacheDir = path.join(root, '.og-cache'), log = console.log } = {}) {
  const { Resvg } = require('@resvg/resvg-js');
  fs.mkdirSync(path.join(out, 'og'), { recursive: true });
  fs.mkdirSync(cacheDir, { recursive: true });
  const fh = fontHash();
  let rendered = 0, cached = 0;
  const t0 = Date.now();
  for (const e of entries) {
    const svg = cardSvg(e);
    const key = crypto.createHash('sha256').update(RENDER_VERSION).update(fh).update(svg).digest('hex');
    const c = path.join(cacheDir, key + '.png'), dest = path.join(out, 'og', e.id + '.png');
    if (fs.existsSync(c)) { fs.copyFileSync(c, dest); cached++; continue; }
    const png = new Resvg(svg, { fitTo: { mode: 'original' }, font: { fontFiles: FONTS, loadSystemFonts: false, defaultFontFamily: 'DejaVu Sans' } }).render().asPng();
    const tmp = c + '.' + process.pid + '.tmp'; fs.writeFileSync(tmp, png); fs.renameSync(tmp, c); // atomic: tests build in parallel
    fs.writeFileSync(dest, png); rendered++;
  }
  if (process.env.OG_PRUNE === '1') { // CI only: drop cache files this build did not use
    const used = new Set(entries.map((e) => crypto.createHash('sha256').update(RENDER_VERSION).update(fh).update(cardSvg(e)).digest('hex') + '.png'));
    for (const f of fs.readdirSync(cacheDir)) if (!used.has(f)) fs.rmSync(path.join(cacheDir, f), { force: true });
  }
  log(`og cards: ${entries.length} (${rendered} rendered, ${cached} from cache) in ${Date.now() - t0} ms -> ${path.join(out, 'og')}`);
  return { rendered, cached };
}

module.exports = { renderAll, FONTS };
if (require.main === module) {
  const out = path.resolve(process.argv[2] || path.join(root, 'dist'));
  renderAll(out, require(path.join(root, 'lib/registry')).loadPublished(path.join(root, 'data')).entries);
}
