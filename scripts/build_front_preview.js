#!/usr/bin/env node
// Generates the generic front-page social preview from data/stats.json.
//   node scripts/build_front_preview.js [outDir]   write the published image (and legacy copies) into a built site
//   node scripts/build_front_preview.js --write [outDir]   also save the committed copies in web/
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto'), zlib = require('zlib');
const root = path.join(__dirname, '..');
const preview = require('../lib/social_preview.js');

function currentData() {
  const today = process.env.TODAY || new Date().toISOString().slice(0, 10);
  const core = require('../lib/core.js');
  const seed = require('../lib/registry').loadPublished(path.join(root, 'data'));
  seed.entries = seed.entries.map((e) => core.withPublishedStatus(e, today));
  return { stats: require('../lib/site_stats.js').compute(seed), entries: seed.entries };
}

function crc32(buf) {
  if (zlib.crc32) return zlib.crc32(buf) >>> 0;
  let c = 0xffffffff;
  for (const b of buf) {
    c ^= b;
    for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (c & 1 ? 0xedb88320 : 0);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function withMetadata(png, text) {
  const body = Buffer.concat([Buffer.from('Description'), Buffer.from([0]), Buffer.from(text, 'utf8')]);
  const type = Buffer.from('tEXt');
  const len = Buffer.alloc(4), crc = Buffer.alloc(4);
  len.writeUInt32BE(body.length);
  crc.writeUInt32BE(crc32(Buffer.concat([type, body])));
  const at = 8 + 12 + png.readUInt32BE(8); // after IHDR
  return Buffer.concat([png.subarray(0, at), len, type, body, crc, png.subarray(at)]);
}

function render({ stats, entries }) {
  if (!stats || !Number.isInteger(stats.entries) || stats.entries < 0) throw new Error('stats.json has no valid entries count');
  if (!Array.isArray(entries) || entries.length !== stats.entries) throw new Error('stats.json entries do not match the published registry');
  const total = stats.entries;
  const listOnly = entries.filter((e) => e.location.lat == null).length;
  const description = 'OpenPlaceRules preview: ' + total + ' of ' + total + ' entries; ' + listOnly + ' shown in list only';
  const { Resvg } = require('@resvg/resvg-js');
  const base = fs.readFileSync(path.join(root, 'assets', 'social-preview-base.png')).toString('base64');
  const fontDir = path.join(root, 'scripts', 'og-fonts');
  const fonts = fs.readdirSync(fontDir).filter((f) => f.endsWith('.ttf')).sort().map((f) => path.join(fontDir, f));
  const line1 = total + ' of ' + total + ' entries' + ' · ' + listOnly + ' shown in list only';
  const size1 = Math.min(10, 306 / (line1.length * 0.62)).toFixed(2);
  const label = total.toLocaleString('en-US') + ' source-linked entries';
  const sub = stats.jurisdictions + ' jurisdictions · openplacerules.org';
  const svg = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630">' +
    '<image x="0" y="0" width="1200" height="630" xlink:href="data:image/png;base64,' + base + '"/>' +
    '<rect x="865" y="148" width="312" height="32" fill="#fafcfc"/>' +
    '<g font-family="DejaVu Sans" fill="#6e6e73">' +
    '<text x="867" y="160" font-size="' + size1 + '">' + line1 + '</text>' +
    '<text x="867" y="175" font-size="10">(organization/nationwide)</text>' +
    '</g>' +
    '<rect x="483" y="535" width="358" height="74" rx="12" fill="#ffffff" fill-opacity="0.97" stroke="#d9ddde"/>' +
    '<text x="500" y="566" font-family="DejaVu Sans" font-weight="700" font-size="' + Math.min(24, 325 / (label.length * 0.65)).toFixed(1) + '" fill="#1c1c1c">' + label + '</text>' +
    '<text x="500" y="592" font-family="DejaVu Sans" font-size="16" fill="#515154">' + sub + '</text>' +
    '</svg>';
  let cache = render.cache;
  if (cache && cache.svg === svg) return cache.result;
  const png = withMetadata(new Resvg(svg, { fitTo: { mode: 'original' }, font: { fontFiles: fonts, loadSystemFonts: false, defaultFontFamily: 'DejaVu Sans' } }).render().asPng(), description);
  const version = crypto.createHash('sha256').update(png).digest('hex').slice(0, 12);
  const result = { png, version, description };
  render.cache = { svg, result };
  return result;
}

function writeImages(dir, data) {
  const result = render(data);
  fs.mkdirSync(dir, { recursive: true });
  for (const f of [preview.current, ...preview.legacy]) fs.writeFileSync(path.join(dir, f), result.png);
  return result;
}

function built(out, fallbackEntries) {
  const seedFile = path.join(out, 'data', 'seed.json');
  // The growth layer can also build on its own, without the static layer's seed file.
  const entries = fs.existsSync(seedFile) ? JSON.parse(fs.readFileSync(seedFile, 'utf8')).entries : fallbackEntries;
  const result = writeImages(out, {
    stats: JSON.parse(fs.readFileSync(path.join(out, 'data', 'stats.json'), 'utf8')),
    entries,
  });
  // A changed image gets a changed URL, so link-preview crawlers do not keep an older card.
  const names = [preview.current, ...preview.legacy].map((f) => f.replace(/[.]/g, '[.]')).join('|');
  const re = new RegExp('((?:' + names + '))(?:[?]v=[a-f0-9]+)?(?=["\x27])', 'g');
  function walk(dir) {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const f = path.join(dir, e.name);
      if (e.isDirectory()) { if (e.name !== 'vendor' && e.name !== 'og') walk(f); continue; }
      if (!e.name.endsWith('.html')) continue;
      const html = fs.readFileSync(f, 'utf8');
      if (!html.includes(preview.current)) continue;
      const next = html.replace(/<meta\b[^>]*>/gi, (tag) => {
        if (!/(?:og:image|twitter:image)(?:[:](?:url|secure_url|src))?["']/.test(tag)) return tag;
        return tag.replace(re, (m, name) => name + '?v=' + result.version);
      });
      if (next !== html) fs.writeFileSync(f, next);
    }
  }
  walk(out);
  return result;
}

module.exports = { render, writeImages, built, currentData };

if (require.main === module) {
  const args = process.argv.slice(2);
  const save = args.includes('--write');
  const dir = args.find((a) => !a.startsWith('--'));
  if (save) {
    let data;
    if (dir) {
      const out = path.resolve(dir);
      data = {
        stats: JSON.parse(fs.readFileSync(path.join(out, 'data', 'stats.json'), 'utf8')),
        entries: JSON.parse(fs.readFileSync(path.join(out, 'data', 'seed.json'), 'utf8')).entries,
      };
      built(out);
    } else data = currentData();
    const r = writeImages(path.join(root, 'web'), data);
    console.log(r.description);
  } else {
    const out = path.resolve(dir || path.join(root, 'dist'));
    console.log(built(out).description);
  }
}
