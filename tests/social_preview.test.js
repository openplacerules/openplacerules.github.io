'use strict';
// Every built page with a social preview must use the current default or its own valid custom card.
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const preview = require('../lib/social_preview.js');
const SITE = 'https://openplacerules.org';

// Additional page-specific custom previews, keyed by the built page's relative path.
const customPreviews = {};

function attrs(tag) {
  const result = {};
  const re = /([^\s=<>/"']+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>]+))/g;
  for (const m of tag.matchAll(re)) result[m[1].toLowerCase()] = (m[2] ?? m[3] ?? m[4] ?? '').replace(/&amp;/g, '&');
  return result;
}

function validPng(file, cache) {
  if (!cache.has(file)) {
    let ok = false;
    if (fs.existsSync(file) && fs.statSync(file).isFile()) {
      const fd = fs.openSync(file, 'r');
      try {
        const b = Buffer.alloc(24);
        ok = fs.readSync(fd, b, 0, 24, 0) === 24 && b.subarray(0, 8).toString('hex') === '89504e470d0a1a0a' &&
          b.readUInt32BE(16) === 1200 && b.readUInt32BE(20) === 630;
      } finally { fs.closeSync(fd); }
    }
    cache.set(file, ok);
  }
  return cache.get(file);
}

function checkPage(out, rel, html, cache = new Map()) {
  const errors = [];
  const pageUrl = new URL(rel.replace(/(^|\/)index\.html$/, '$1'), SITE + '/');
  const place = rel.match(/^p\/([^/]+)\/index\.html$/);
  const allowed = new Set(['/' + preview.current]);
  if (place) {
    allowed.add('/og/' + place[1] + '.png');
    allowed.add('/p/' + place[1] + '/card.png');
  }
  for (const custom of customPreviews[rel] || []) allowed.add(custom);

  const clean = html.replace(/<!--[\s\S]*?-->/g, '');
  const images = [];
  for (const m of clean.matchAll(/<(meta|link)\b(?:[^>"']|"[^"]*"|'[^']*')*>/gi)) {
    const a = attrs(m[0]);
    if (m[1].toLowerCase() === 'meta') {
      const keys = [a.property, a.name, a.itemprop].filter(Boolean).map((k) => k.toLowerCase());
      const key = keys.find((k) => /^(og:image|og:image:url|og:image:secure_url|twitter:image|twitter:image:src|image|thumbnail)$/.test(k));
      if (key) images.push({ key, value: a.content ?? '' });
    } else if ((a.rel || '').toLowerCase().split(/\s+/).includes('image_src')) {
      images.push({ key: 'image_src', value: a.href ?? '' });
    }
  }

  // Embedded widgets, image-rendering templates and redirects do not declare social previews.
  const auxiliary = /^embed(?:\.html|\/)/.test(rel) || /^p\/[^/]+\/card\.html$/.test(rel) ||
    rel === 'brand/og.html' || /<meta\b[^>]*http-equiv\s*=\s*["']?refresh/i.test(clean);
  if (!auxiliary && !images.some((i) => i.key === 'og:image')) errors.push(rel + ': missing og:image');

  for (const { key, value } of images) {
    let u;
    try { u = new URL(value, pageUrl); } catch { errors.push(rel + ': invalid ' + key + ' ' + value); continue; }
    let pathname = '';
    try { pathname = decodeURIComponent(u.pathname); } catch {}
    const origin = new URL(SITE).origin;
    if (!value || u.origin !== origin || !allowed.has(pathname)) {
      errors.push(rel + ': ' + key + ' uses an unexpected preview: ' + value);
      continue;
    }
    const file = path.join(out, pathname.slice(1));
    if (!validPng(file, cache)) errors.push(rel + ': ' + key + ' preview is missing or is not a 1200x630 PNG: ' + value);
  }
  return errors;
}

function htmlFiles(dir, base = dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const f = path.join(dir, e.name);
    if (e.isDirectory()) return htmlFiles(f, base);
    return /\.html?$/i.test(e.name) ? [path.relative(base, f).split(path.sep).join('/')] : [];
  });
}

test('built pages use only the current default preview or a valid custom card', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-previews-'));
  try {
    const env = Object.assign({}, process.env, { SITE_URL: SITE });
    execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
    execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
    const cache = new Map(), errors = [];
    const files = htmlFiles(out);
    assert.ok(files.includes('index.html'));
    for (const rel of files) errors.push(...checkPage(out, rel, fs.readFileSync(path.join(out, rel), 'utf8'), cache));
    assert.deepStrictEqual(errors, []);

    const current = fs.readFileSync(path.join(out, preview.current));
    for (const legacy of preview.legacy) {
      assert.ok(fs.readFileSync(path.join(out, legacy)).equals(current), legacy + ' must publish the current preview');
      assert.ok(fs.readFileSync(path.join(root, 'web', legacy)).equals(current), 'web/' + legacy + ' must contain the current preview');
    }

    // Confirm that the checker rejects retired defaults, unknown images and mismatched or missing cards.
    const tag = (image) => '<meta content="' + image + '" property="og:image">';
    for (const bad of [...preview.legacy.map((f) => SITE + '/' + f), SITE + '/unknown.png', SITE + '/og/not-this-place.png', ''])
      assert.ok(checkPage(out, 'recent/index.html', tag(bad), cache).length > 0, bad);
    assert.deepStrictEqual(checkPage(out, 'recent/index.html', tag(SITE + '/' + preview.current), cache), []);
    const place = files.find((f) => /^p\/[^/]+\/index\.html$/.test(f));
    assert.ok(place);
    const id = place.split('/')[1];
    assert.deepStrictEqual(checkPage(out, place, tag(SITE + '/og/' + id + '.png'), cache), []);
    const card = path.join(out, 'p', id, 'card.png');
    fs.rmSync(card, { force: true });
    assert.ok(checkPage(out, place, tag(SITE + '/p/' + id + '/card.png'), new Map()).length > 0, 'missing custom card');
    fs.writeFileSync(card, current);
    assert.deepStrictEqual(checkPage(out, place, tag(SITE + '/p/' + id + '/card.png'), new Map()), []);
    const mixed = tag(SITE + '/' + preview.current) + "<meta name='twitter:image' content='" + SITE + "/og.png'>";
    assert.ok(checkPage(out, 'recent/index.html', mixed, cache).length > 0, 'Twitter preview must also be checked');
  } finally {
    fs.rmSync(out, { recursive: true, force: true });
  }
});
