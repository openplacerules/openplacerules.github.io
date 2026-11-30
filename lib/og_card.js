// 1200x630 share card for one registry entry, as SVG (rendered to /og/<id>.png by scripts/build_og.js).
// Deterministic: same entry in, same SVG out. Fonts are vendored in scripts/og-fonts/.
'use strict';
const ACTS = ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones'];
const LABEL = { camera_glasses: 'Glasses', recording: 'Recording', ai_capture: 'AI capture', robots: 'Robots', drones: 'Drones' };
// Plain words; white text on each fill is at least 4.5:1.
const STATUS = {
  prohibited: { word: 'Not permitted', lines: ['Not', 'permitted'], fill: '#B91C1C', ink: '#FFFFFF' },
  restricted: { word: 'Restricted', fill: '#B45309', ink: '#FFFFFF' },
  allowed: { word: 'Permitted', fill: '#15803D', ink: '#FFFFFF' },
  unspecified: { word: 'Not stated', lines: ['Not', 'stated'], fill: '#2A2A2A', ink: '#B8B8B8' },
};
const ORANGE = '#EA580C';
const COUNTRY = { TH: 'Thailand', JP: 'Japan', US: 'United States', GB: 'United Kingdom', SG: 'Singapore', KR: 'South Korea', NO: 'Norway', NL: 'Netherlands', AU: 'Australia',
  PK: 'Pakistan', HK: 'Hong Kong', KH: 'Cambodia', FR: 'France', DE: 'Germany', IT: 'Italy', ES: 'Spain', CA: 'Canada', VA: 'Vatican City', PE: 'Peru', IE: 'Ireland',
  NZ: 'New Zealand', IN: 'India', AE: 'United Arab Emirates', CN: 'China', TW: 'Taiwan', MY: 'Malaysia', VN: 'Vietnam', ID: 'Indonesia', PH: 'Philippines', SE: 'Sweden',
  DK: 'Denmark', FI: 'Finland', BE: 'Belgium', CH: 'Switzerland', AT: 'Austria', EU: 'European Union', MX: 'Mexico', ZA: 'South Africa', QA: 'Qatar', PL: 'Poland',
  GR: 'Greece', BR: 'Brazil', PT: 'Portugal', TR: 'Turkey', EG: 'Egypt', AR: 'Argentina', CL: 'Chile', KE: 'Kenya', SA: 'Saudi Arabia', JO: 'Jordan', CZ: 'Czechia',
  HU: 'Hungary', CO: 'Colombia', NG: 'Nigeria', IL: 'Israel', MA: 'Morocco', MO: 'Macao' };

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&apos;' }[c]));
const ruleOf = (e, a) => { const v = String((e.rules && e.rules[a]) || '').split(/\s/)[0]; return STATUS[v] ? v : 'unspecified'; };
const domainOf = (u) => { try { return new URL(u).host.replace(/^www\./, ''); } catch { return ''; } };

// Rough advance width for DejaVu Sans Bold (em units); used only to wrap and shrink the title.
function emWidth(s) {
  let w = 0;
  for (const ch of s) w += /[iljtfrI.,:;'!|()\[\] ]/.test(ch) ? 0.36 : /[mwMW@]/.test(ch) ? 0.98 : /[A-Z0-9]/.test(ch) ? 0.74 : /[\u0E00-\u0E7F]/.test(ch) ? (/[\u0E31\u0E34-\u0E3A\u0E47-\u0E4E]/.test(ch) ? 0 : 0.6) : 0.66;
  return w;
}
function wrap(text, size, maxW, maxLines) {
  const words = String(text).split(/\s+/).filter(Boolean), lines = [];
  let cur = '';
  for (const w of words) {
    const t = cur ? cur + ' ' + w : w;
    if (emWidth(t) * size <= maxW || !cur) cur = t; else { lines.push(cur); cur = w; }
  }
  if (cur) lines.push(cur);
  if (lines.length > maxLines) {
    const keep = lines.slice(0, maxLines);
    let last = keep[maxLines - 1] + ' ' + lines.slice(maxLines).join(' ');
    while (emWidth(last + '…') * size > maxW && last.length > 1) last = last.slice(0, -1);
    keep[maxLines - 1] = last.replace(/[\s,;:–—-]+$/, '') + '…';
    return keep;
  }
  return lines.map((l) => { let x = l; while (emWidth(x) * size > maxW && x.length > 1) x = x.slice(0, -1); return x === l ? l : x + '…'; });
}
function titleLayout(name) {
  for (const [size, lines] of [[64, 2], [56, 2], [50, 3], [44, 3]]) {
    const l = wrap(name, size, 1080, lines);
    if (!l[l.length - 1].endsWith('…') || size === 44) return { size, lines: l };
  }
}

const ICON = { // 40x40 line icons, stroke = currentColor-like param
  camera_glasses: (c) => `<g fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round"><circle cx="11" cy="22" r="7.5"/><circle cx="29" cy="22" r="7.5"/><path d="M18.5 21.5q1.5-2 3 0M3.5 20l-2-6M36.5 20l2-6"/></g><circle cx="11" cy="22" r="2.2" fill="${c}"/>`,
  recording: (c) => `<g fill="none" stroke="${c}" stroke-width="3.2" stroke-linejoin="round"><rect x="3" y="11" width="34" height="23" rx="4"/><path d="M13 11l3-5h8l3 5"/><circle cx="20" cy="22.5" r="6.5"/></g>`,
  ai_capture: (c) => `<path fill="${c}" d="M20 3l3.6 11.4L35 18l-11.4 3.6L20 33l-3.6-11.4L5 18l11.4-3.6z"/><path fill="${c}" d="M33 28l1.5 4.5L39 34l-4.5 1.5L33 40l-1.5-4.5L27 34l4.5-1.5z"/>`,
  robots: (c) => `<g fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round"><rect x="6" y="12" width="28" height="22" rx="5"/><path d="M20 12V6M2 21v6M38 21v6"/></g><circle cx="20" cy="5" r="2.6" fill="${c}"/><circle cx="14" cy="22" r="3" fill="${c}"/><circle cx="26" cy="22" r="3" fill="${c}"/><rect x="14" y="28" width="12" height="2.6" rx="1.3" fill="${c}"/>`,
  drones: (c) => `<g fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round"><path d="M10 10l20 20M30 10L10 30"/><circle cx="8" cy="8" r="6"/><circle cx="32" cy="8" r="6"/><circle cx="8" cy="32" r="6"/><circle cx="32" cy="32" r="6"/></g><rect x="15" y="15" width="10" height="10" rx="2" fill="${c}"/>`,
};
const PIN = `<path fill="${ORANGE}" d="M32 3.5c-10.7 0-19.4 8.4-19.4 18.8 0 14.8 19.4 37.2 19.4 37.2S51.4 37.1 51.4 22.3C51.4 11.9 42.7 3.5 32 3.5z"/><circle cx="32" cy="23.2" r="10.2" fill="none" stroke="#fff" stroke-width="3.2"/><circle cx="32" cy="23.2" r="4.8" fill="none" stroke="#fff" stroke-width="3.2"/><path d="M24.4 15.6l15.2 15.2" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>`;

function cardSvg(e) {
  const owner = /^verified/.test(e.verification || '');
  const country = COUNTRY[e.country] || e.country || '';
  const kind = String(e.kind || '').replace(/_/g, ' ');
  const t = titleLayout(e.name || e.id);
  const titleTop = 196, lh = Math.round(t.size * 1.12);
  const title = t.lines.map((l, i) => `<text x="60" y="${titleTop + i * lh}" font-size="${t.size}" font-weight="bold" fill="#FFFFFF">${esc(l)}</text>`).join('');
  const rowY = 378, tw = 208, gap = 12;
  const tiles = ACTS.map((a, i) => {
    const st = STATUS[ruleOf(e, a)], x = 60 + i * (tw + gap);
    return `<g transform="translate(${x},${rowY})"><rect width="${tw}" height="150" rx="14" fill="${st.fill}"/>`
      + `<g transform="translate(16,16)">${ICON[a](st.ink)}</g>`
      + `<text x="66" y="44" font-size="23" font-weight="bold" fill="${st.ink}">${esc(LABEL[a])}</text>`
      + (st.lines ? st.lines.map((l, j) => `<text x="16" y="${100 + j * 32}" font-size="28" font-weight="bold" fill="${st.ink}">${esc(l)}</text>`).join('')
        : `<text x="16" y="116" font-size="28" font-weight="bold" fill="${st.ink}">${esc(st.word)}</text>`) + `</g>`;
  }).join('');
  const dom = domainOf(e.source && e.source.url) || (e.source && e.source.publisher) || '';
  const foot = `${dom ? 'Source: ' + dom + ' · ' : ''}${owner ? 'Published by the place owner' : 'Reported, unverified by owner'} · Not legal advice`;
  const footSize = emWidth(foot) * 22 > 1080 ? 18 : 22;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" font-family="DejaVu Sans, Noto Sans Thai">`
    + `<rect width="1200" height="630" fill="#111111"/><rect width="1200" height="10" fill="${ORANGE}"/>`
    + `<g transform="translate(52,34) scale(0.9)">${PIN}</g>`
    + `<text x="118" y="76" font-size="30" font-weight="bold" fill="#FFFFFF">OpenPlaceRules</text>`
    + `<text x="1140" y="76" font-size="26" font-weight="bold" fill="${ORANGE}" text-anchor="end">openplacerules.org</text>`
    + `<text x="60" y="${titleTop - t.size - 14}" font-size="26" fill="#C7C7C7">${esc(country)}${kind ? ' · ' + esc(kind) : ''}</text>`
    + title
    + (e.status === 'proposed' ? `<text x="60" y="${rowY - 16}" font-size="22" font-weight="bold" fill="#FBBF24">Proposed, not in force · what the proposal says</text>`
      : `<text x="60" y="${rowY - 16}" font-size="22" fill="#9A9A9A">What the source says${e.applies_at === 'own_sites' ? ' · applies only at its own sites' : ''}</text>`)
    + tiles
    + `<text x="60" y="584" font-size="${footSize}" fill="#B8B8B8">${esc(foot)}</text>`
    + `</svg>`;
}

module.exports = { COUNTRY, cardSvg, STATUS, ACTS, LABEL, ruleOf, domainOf, ORANGE };
