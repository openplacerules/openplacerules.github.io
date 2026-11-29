// Data stories: small pages rebuilt from the registry at every build (/stories/<slug>/).
// Each story is a selection rule over the published entries plus one activity to chart.
'use strict';
const VALUES = ['prohibited', 'restricted', 'allowed', 'unspecified'];
const WORD = { prohibited: 'Not permitted', restricted: 'Restricted', allowed: 'Permitted', unspecified: 'Not stated' };
const FILL = { prohibited: '#B91C1C', restricted: '#B45309', allowed: '#15803D', unspecified: '#9CA3AF' };
const verb = (n, one, many) => `${n} ${n === 1 ? one : many}`;
const valueOf = (e, a) => { const v = String((e.rules && e.rules[a]) || '').split(/\s/)[0]; return VALUES.includes(v) ? v : 'unspecified'; };
const isAirportRule = (e) => !!(e.rules && e.rules.drones) && (e.kind === 'airport' || (/\b(airports?|aerodromes?)\b/i.test(e.name) && ['airspace', 'jurisdiction'].includes(e.kind)));

const STORIES = [
  { slug: 'smart-glasses-in-exams', activity: 'camera_glasses', short: 'Glasses',
    title: 'Where smart glasses are banned in exams',
    select: (e) => e.kind === 'exam',
    rule: 'entries whose kind is "exam" (exam boards, test centres and exam rooms)',
    lede: (s) => `${s.total} exam rules in the registry come from ${s.jurisdictions} jurisdictions. ${s.by.prohibited === s.total ? 'All of them say' : verb(s.by.prohibited, 'says', 'say')} camera or smart glasses are not permitted in the exam room${s.by.restricted ? `, ${verb(s.by.restricted, 'restricts', 'restrict')} them` : ''}${s.by.unspecified ? `, and ${verb(s.by.unspecified, 'does', 'do')} not mention them` : ''}.`,
    caveats: ['Exam rules usually ban all personal electronics; the source may not name smart glasses separately. We record what the source states.', 'Some boards run exams in many countries; each entry is listed under the country of its source.'] },
  { slug: 'drone-rules-near-airports', activity: 'drones', short: 'Drones',
    title: 'Drone rules near airports, by country',
    select: isAirportRule,
    rule: 'entries with a drone rule whose kind is "airport", or airspace and national rules whose name names an airport or aerodrome',
    lede: (s) => `${s.total} airport drone rules in the registry cover ${s.jurisdictions} jurisdictions. ${verb(s.by.prohibited, 'says', 'say')} flying is not permitted in the airport zone${s.by.restricted ? ` and ${verb(s.by.restricted, 'says', 'say')} it is restricted (for example, only with permission)` : ''}.`,
    caveats: ['Airport zones are drawn from the official radius or polygon where the source gives one, otherwise from a centre point. The map is a guide, not an aviation chart.', 'Some countries are represented by one national rule, others by one entry per airport, so per-country counts reflect how the rule is published, not how many airports exist.'] },
  { slug: 'recording-rules-in-courts', activity: 'recording', short: 'Recording',
    title: 'Recording rules in courts',
    select: (e) => e.kind === 'court',
    rule: 'entries whose kind is "court" (court buildings, court systems and judicial districts)',
    lede: (s) => `${s.total} court rules in the registry come from ${s.jurisdictions} jurisdictions. ${verb(s.by.prohibited, 'says', 'say')} photography or recording is not permitted${s.by.restricted ? `, ${verb(s.by.restricted, 'restricts', 'restrict')} it` : ''}${s.by.unspecified ? `, and ${verb(s.by.unspecified, 'states', 'state')} a rule for other devices, such as smart glasses, but not for recording` : ''}.`,
    caveats: ['Courts often allow recording with a judge\'s permission or in public areas only; "not permitted" summarises the default the source states.', 'US federal and state courts are over-represented because their rules are easy to find online.'] },
];

function compute(story, entries, cname = (c) => c) {
  const list = entries.filter(story.select).slice().sort((a, b) => cname(a.country).localeCompare(cname(b.country)) || a.name.localeCompare(b.name));
  const by = Object.fromEntries(VALUES.map((v) => [v, 0]));
  const countries = {};
  for (const e of list) {
    const v = valueOf(e, story.activity); by[v]++;
    const c = (countries[e.country] = countries[e.country] || Object.fromEntries(VALUES.map((x) => [x, 0])));
    c[v]++;
  }
  const rows = Object.entries(countries).map(([cc, c]) => ({ cc, name: cname(cc), counts: c, total: VALUES.reduce((n, v) => n + c[v], 0) }))
    .sort((a, b) => b.total - a.total || a.name.localeCompare(b.name));
  return { list, by, rows, total: list.length, jurisdictions: rows.length };
}

const xmlEsc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&apos;' }[c]));

// Horizontal stacked bars, one row per jurisdiction. Self-contained SVG (no external fonts or images).
function chartSvg(story, s, generated) {
  const W = 960, left = 210, right = 60, top = 92, rowH = 30, gap = 8;
  const H = top + s.rows.length * (rowH + gap) + 70;
  const max = Math.max(1, ...s.rows.map((r) => r.total));
  const unit = (W - left - right) / max;
  const present = VALUES.filter((v) => s.by[v]);
  let legendX = 24;
  const legend = present.map((v) => { const x = legendX; legendX += 30 + WORD[v].length * 9 + 26; return `<rect x="${x}" y="58" width="18" height="18" rx="3" fill="${FILL[v]}"/><text x="${x + 26}" y="72" font-size="15" fill="#333">${WORD[v]} (${s.by[v]})</text>`; }).join('');
  const bars = s.rows.map((r, i) => {
    const y = top + i * (rowH + gap); let x = left;
    const segs = present.map((v) => { const w = r.counts[v] * unit; const seg = w ? `<rect x="${x.toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="${rowH}" fill="${FILL[v]}"><title>${xmlEsc(r.name)}: ${r.counts[v]} ${WORD[v].toLowerCase()}</title></rect>` : ''; x += w; return seg; }).join('');
    return `<text x="${left - 10}" y="${y + 20}" font-size="15" fill="#222" text-anchor="end">${xmlEsc(r.name)}</text>${segs}<text x="${(x + 8).toFixed(1)}" y="${y + 20}" font-size="15" font-weight="bold" fill="#222">${r.total}</text>`;
  }).join('');
  const label = `${story.title}: ${s.total} entries in ${s.jurisdictions} jurisdictions`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${xmlEsc(label)}" font-family="DejaVu Sans, Verdana, sans-serif">`
    + `<title>${xmlEsc(label)}</title><rect width="${W}" height="${H}" fill="#FFFFFF"/><rect width="${W}" height="6" fill="#EA580C"/>`
    + `<text x="24" y="40" font-size="22" font-weight="bold" fill="#111">${xmlEsc(story.title)}</text>${legend}${bars}`
    + `<text x="24" y="${H - 22}" font-size="13" fill="#666">OpenPlaceRules · ${story.short}: what each source says · ${s.total} entries · data ${xmlEsc(String(generated || '').slice(0, 10))} · openplacerules.org · ODbL-1.0 · not legal advice</text></svg>\n`;
}

module.exports = { STORIES, VALUES, WORD, FILL, valueOf, compute, chartSvg, isAirportRule };
