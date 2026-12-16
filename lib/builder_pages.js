// Builder-facing pages: /integrations/ (tested copy-paste snippets) and /examples/ (real questions, real answers),
// plus the data-freshness block shown on /developers/ and /changes/.
// The snippets are the files in examples/integrations/ (run by examples/integrations/verify.sh), embedded as they are.
// The example answers are computed at build time from the registry itself (lib/core.js), never typed in.
'use strict';
const fs = require('fs');
const path = require('path');
const core = require('./core');
const FS = require('./freshness_summary');

const root = path.join(__dirname, '..');
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const snippet = (rel) => fs.readFileSync(path.join(root, 'examples/integrations', rel), 'utf8').replace(/\n$/, '');
const pre = (rel) => `<pre>${esc(snippet(rel))}</pre>`;
const verified = () => { try { return JSON.parse(snippet('verified.json')); } catch { return null; } };

const REPO_RAW = 'https://raw.githubusercontent.com/openplacerules/openplacerules.github.io/main';
const OWNER_REPO = 'https://github.com/openplacerules/openplacerules.github.io';

// ---------- freshness ----------
function freshnessHtml(f, { up = '../', heading = 'h2', id = 'freshness' } = {}) {
  const s = f.source_last_read, lc = f.last_link_check;
  const n = (v) => Number(v).toLocaleString('en-US');
  const rows = [
    ['Data updated', `${esc(f.data_updated)} (the registry file behind this site, ${n(f.entries)} entries)`],
    ['Page built', esc(f.as_of)],
    ['Source last read', `oldest ${esc(s.oldest)}, newest ${esc(s.newest)}. ${n(s.within_7_days)} entries within 7 days, ${n(s.within_30_days)} within 30 days, ${n(s.older)} older${s.no_date ? `, ${n(s.no_date)} without a date` : ''}.`],
    ['Due for review', `${n(f.review_due)} entries have a source last read more than ${f.review_after_days} days ago. ${n(f.expired)} entries are past their own expires date.`],
    ['Weekly source-link check', lc
      ? `last run ${esc(lc.date)}: ${n(lc.source_urls_checked)} source links for ${n(lc.entries_checked)} entries; ${n(lc.ok)} answered, ${n(lc.blocked)} blocked or timed out (bot walls, never counted as dead), ${n(lc.dead)} dead after two checks; ${n(lc.entries_with_problems)} entries flagged.${lc.run_url ? ` <a href="${esc(lc.run_url)}" rel="noopener">Run log</a>.` : ''}`
      : 'no run recorded yet'],
  ];
  return `<${heading} id="${id}">Data freshness</${heading}>
<p>Every number here comes from the registry's own dates and the weekly link-check summary. Nothing is estimated. "Source last read" is the day the entry's public source page was read, not a legal review; the same date is shown as "checked" on each place page and in the widget. Machine-readable: <a href="${up}data/freshness.json"><code>/data/freshness.json</code></a>.</p>
<p>Each entry also carries a <code>freshness</code> object: <code>checked_at</code> (when its source page was last fetched and found unchanged), <code>valid_until</code> (checked_at plus 30 days) and <code>source_hash</code> (a fingerprint of the page text). If the fingerprint changes, <code>needs_reread</code> is set and a person re-reads the source. Per source page: <a href="${up}data/source-freshness.json"><code>/data/source-freshness.json</code></a>. The weekly link check lists every distinct source link with its outcome (ok, redirect, blocked-bot-wall, dead, timeout) and HTTP status in <a href="${up}data/freshness-last.json"><code>/data/freshness-last.json</code></a>. See <a href="${up}spec.html">the spec, section 11</a>.</p>
<table>${rows.map(([k, v]) => `<tr><th style="white-space:nowrap">${k}</th><td>${v}</td></tr>`).join('')}</table>`;
}

// ---------- examples ----------
const EXAMPLES = [
  { id: 'drone-bangkok-airport', q: 'Is a drone allowed near Suvarnabhumi Airport?', place: 'Suvarnabhumi Airport, Bangkok', lat: 13.685833, lng: 100.748889, activity: 'drones',
    note: 'Two in-force entries cover the point: the airport zone and the national rules. The strictest one decides, and both are returned.' },
  { id: 'glasses-parliament', q: 'Can I wear camera glasses in the UK Parliament estate?', place: 'Palace of Westminster, London', lat: 51.4995, lng: -0.1248, activity: 'camera_glasses', dates: ['2026-12-06', '2026-12-07'],
    note: 'The rule has a start date, so the same point gives different answers on different days. Pass `date` to ask about a specific day.' },
  { id: 'drone-miami-g20', q: 'Can I fly a drone over downtown Miami during the G20 summit?', place: 'Downtown Miami', lat: 25.7617, lng: -80.1918, activity: 'drones', dates: ['2026-12-12', '2026-12-17'],
    note: 'A temporary FAA restriction decides while it runs; afterwards only the general rule is left.' },
  { id: 'recording-sistine', q: 'Can I record video in the Sistine Chapel?', place: 'Sistine Chapel, Vatican City', lat: 41.90293, lng: 12.4544, activity: 'recording',
    note: 'A single in-force entry from the museums\' own visitor page.' },
  { id: 'robots-culver-city', q: 'Can I run a delivery robot on Culver City sidewalks?', place: 'Culver City, California', lat: 34.02112, lng: -118.39647, activity: 'robots',
    note: 'The only entry here is a proposed rule. Proposed rules are shown for context and never decide, so the answer is unknown.' },
  { id: 'drone-mid-pacific', q: 'Can I fly a drone in the middle of the Pacific?', place: 'Mid-Pacific (0, -160)', lat: 0, lng: -160, activity: 'drones',
    note: 'No entry covers the point. Unknown means no published rule was found. It never means allowed.' },
];

function runExample(entries, ex, apiDir) {
  const dates = ex.dates || [undefined];
  const results = dates.map((date) => {
    const r = core.check(entries, { lat: ex.lat, lng: ex.lng, activity: ex.activity, ...(date ? { date } : {}) });
    const live = r.matches.filter((m) => m.state === 'in_force' || m.state === 'temporary');
    return { date, r, top: live[0] || null };
  });
  const first = results.map((x) => x.top).find(Boolean) || (results[0].r.matches[0] || null);
  const pickId = first;
  let record = null;
  const rid = pickId && pickId.id;
  if (rid && apiDir && fs.existsSync(path.join(apiDir, 'places', rid + '.json'))) {
    const p = JSON.parse(fs.readFileSync(path.join(apiDir, 'places', rid + '.json'), 'utf8')).place;
    record = { id: p.id, name: p.name, status: p.status, effective_from: p.effective_from, expires: p.expires, rules: p.rules, source: p.source && p.source.url, retrieved: p.retrieved };
  }
  return { results, record, recordId: rid };
}

function examplesHtml(entries, apiDir) {
  const blocks = EXAMPLES.map((ex) => {
    const { results, record, recordId } = runExample(entries, ex, apiDir);
    const call = (date) => `check_place_rules(${ex.lat}, ${ex.lng}, "${ex.activity}"${date ? `, date="${date}"` : ''})`;
    const answers = results.map(({ date, r, top }) => `<tr><td>${date ? `<code>${esc(date)}</code>` : 'today'}</td><td><span class="pill ${r.answer === 'unknown' ? '' : r.answer}">${esc(r.answer)}</span></td>`
      + `<td>${r.matches.length ? r.matches.map((m) => `<a href="../p/${esc(m.id)}/">${esc(m.name)}</a> <span class="muted">(${esc(m.state.replace(/_/g, ' '))}, ${esc(m.value)})</span>`).join('<br>') : '<span class="muted">no entry covers this point</span>'}</td>`
      + `<td>${top && top.source ? `<a href="${esc(top.source)}" rel="nofollow noopener">source</a>` : '<span class="muted">none</span>'}</td></tr>`).join('');
    const json = JSON.stringify({ lat: ex.lat, lng: ex.lng, activity: ex.activity, ...(ex.dates ? { date: ex.dates[0] } : {}) });
    return `<section id="${ex.id}" class="box"><h2 style="margin-top:0">${esc(ex.q)}</h2>
<p class="muted">${esc(ex.place)} · ${ex.lat}, ${ex.lng} · activity <code>${ex.activity}</code></p>
<p><b>Ask</b> (Python, <a href="../integrations/#api">snippet</a>): <code>${esc(call(ex.dates && ex.dates[0]))}</code><br>
<b>Or over MCP</b>: tool <code>check_place_rules</code> with <code>${esc(json)}</code></p>
<table><tr><th>Date</th><th>Answer</th><th>Entries that apply</th><th>Source</th></tr>${answers}</table>
<p>${esc(ex.note).replace(/`([^`]+)`/g, '<code>$1</code>')}</p>
${record ? `<p><b>The API record behind it</b>, <a href="../api/v1/places/${esc(recordId)}.json"><code>GET /api/v1/places/${esc(recordId)}.json</code></a> (trimmed):</p><pre>${esc(JSON.stringify(record, null, 2))}</pre>` : ''}</section>`;
  }).join('\n');
  return `<h1>Examples: real questions, real answers</h1>
<p>Each answer below is computed from the registry when this page is built, with the same rules as the MCP tool <code>check_place_rules</code> and the <a href="../integrations/#api">Python and TypeScript lookups</a>. Every entry links to its public source. The registry reports what a source says. It is informational, not legal advice or permission.</p>
<p class="muted">How to read an answer: <code>prohibited</code>, <code>restricted</code> or <code>allowed</code> come from an in-force entry that covers the point; the strictest one wins. <code>unknown</code> means no in-force entry covers the point. It is never "allowed". Proposed and not-yet-started rules are listed, but never decide. Law and signs on site come first.</p>
${blocks}
<h2 id="agent">What an agent should say</h2>
<p>Relay the answer, the source and the caveat together: <i>"The Thai government's drone guidance lists a 9 km drone zone around Suvarnabhumi Airport, so flying here is prohibited (source: thailand.go.th). This is information from a public source, not legal advice; check local law and signs on site."</i> For <code>unknown</code>, say "no published rule found", and keep the same caveat.</p>
<p><a href="../integrations/">Integrations (copy-paste snippets)</a> · <a href="../developers/">Developers</a> · <a href="../near/">Near me</a></p>`;
}

// ---------- integrations ----------
function integrationsHtml() {
  const v = verified();
  const stamp = v
    ? `<p class="box"><b>Tested ${esc(v.date)}.</b> Every snippet on this page is a file in <a href="${OWNER_REPO}/tree/main/examples/integrations"><code>examples/integrations</code></a>, run against this site by <a href="${OWNER_REPO}/blob/main/examples/integrations/verify.sh"><code>verify.sh</code></a> (${esc(v.versions)}). ${esc(v.not_covered)}</p>`
    : '';
  return `<h1>Integrations</h1>
<p>Copy-paste ways to ask "what are the rules here?" from an AI agent, an app, a web page or a CI job. No key and no sign-up. Informational only, not legal advice; <code>unknown</code> means no published rule was found (or the lookup could not read the registry), never allowed; every unknown carries a <code>reason</code> (<code>tile_not_listed</code>, <code>lookup_error</code>, <code>no_matching_rule</code>), see <a href="../developers/#unknown">When the answer is unknown</a>.</p>
${stamp}
<p>Jump to: <a href="#mcp">MCP server</a> · <a href="#api">curl, JavaScript, Python</a> · <a href="#agents">LangChain and LlamaIndex</a> · <a href="#widget">Widget</a> · <a href="#action">GitHub Action</a> · <a href="../examples/">Examples</a></p>

<h2 id="mcp">MCP server (Claude Desktop, Cursor, Windsurf, Claude Code)</h2>
<p>Four tools over stdio, no dependencies: <code>check_place_rules(lat, lng, activity?, date?)</code>, <code>search_place_rules(q, activity, value, country, verified, limit)</code>, <code>get_place_rule(id)</code> and <code>validate_place_rules_file(document)</code>. The npm package is not published yet, so the server runs from the public repo.</p>
<p><b>Fastest and most reliable: a shallow clone.</b> It took about 6 seconds in testing, needs Node 20+, and the server starts instantly:</p>
<pre>git clone --depth 1 https://github.com/openplacerules/openplacerules.github.io.git
node openplacerules.github.io/mcp-server.js   # waits for a client on stdin</pre>
<p>Client config (<code>claude_desktop_config.json</code> for Claude Desktop, <code>.cursor/mcp.json</code> for Cursor, the same <code>mcpServers</code> shape in Windsurf):</p>
${pre('mcp/config-from-clone.json')}
<p><b>No clone: npx.</b> Same server, fetched by npx. The first start clones the whole repo and varies a lot with the network: from about half a minute to several minutes (one test run took 4 min 43 s), and some clients give up on a server that is slow to start. Run it once in a terminal first so the cache is warm; later starts took about 10 seconds:</p>
<pre>npx -y github:openplacerules/openplacerules.github.io &lt; /dev/null</pre>
${pre('mcp/claude_desktop_config.json')}
<p>Claude Code: <code>claude mcp add openplacerules -- npx -y github:openplacerules/openplacerules.github.io</code>. VS Code uses <code>"servers"</code> in <code>.vscode/mcp.json</code> with the same command and args.</p>
<p>The server fetches the live registry at start and falls back to a bundled snapshot. <code>PLACE_RULES_OFFLINE=1</code> forces the snapshot. See the <a href="${OWNER_REPO}/blob/main/packages/mcp/README.md">MCP README</a> for the Docker image and options.</p>
<p><b>Call it from your own code.</b> A zero-dependency Node client that lists the tools and asks about the Sistine Chapel (<code>node client.mjs node openplacerules.github.io/mcp-server.js</code>):</p>
${pre('mcp/client.mjs')}

<h2 id="api">Static API: curl, JavaScript, Python</h2>
<p>The API is plain JSON files on GitHub Pages (<code>/api/v1/</code>), with <code>Access-Control-Allow-Origin: *</code>. For a lookup at a point, use the single-file clients below: they read the 1° near tiles and each candidate's place file, and apply the same point rules as the MCP tool (circles and polygons, 150 m default reach, chains only at their listed sites, in-force entries only). Full reference: <a href="../developers/">Developers</a> and <a href="../api/v1/openapi.json">OpenAPI</a>.</p>
<h3>curl</h3>
${pre('api/curl.sh')}
<h3>JavaScript / TypeScript (Node 22.18+, Bun, or <code>npx tsx</code>; no dependencies)</h3>
<pre>curl -O ${REPO_RAW}/examples/typescript/placeRules.ts</pre>
${pre('api/check.ts')}
<h3>Python 3.8+ (standard library only)</h3>
<pre>curl -O ${REPO_RAW}/examples/python/place_rules.py</pre>
${pre('api/check.py')}
<p>Both clients return <code>answer</code>, <code>source</code>, <code>matches</code> (strictest first), <code>ignored</code> (proposed or not-yet-in-force entries, context only) and <code>disclaimer</code>. Keep the disclaimer with the answer. More: <a href="${OWNER_REPO}/tree/main/examples/typescript">TypeScript README</a>, <a href="${OWNER_REPO}/tree/main/examples/python">Python README</a>. For a browser page with no build step, the near-tile <code>nearest()</code> function in <a href="../developers/">Developers</a> works as is.</p>

<h2 id="agents">LangChain and LlamaIndex tools</h2>
<p>Each wrapper is one function around <code>place_rules.py</code> (download it as above and keep it next to the file). Tested by calling the tool directly; no model is involved. Pass the tool to your agent the way your framework expects.</p>
<h3>LangChain (<code>pip install langchain-core</code>)</h3>
${pre('agents/langchain_tool.py')}
<h3>LlamaIndex (<code>pip install llama-index-core</code>)</h3>
${pre('agents/llamaindex_tool.py')}

<h2 id="widget">Widget for a venue's website</h2>
<p>Venues can show their rules on their own site: a script tag or an iframe. The script is one small file, renders inside a Shadow DOM and fetches only <code>/api/v1/places/&lt;id&gt;.json</code>. Pick your place id on the <a href="../widget/">widget page</a>, which also has theme options.</p>
${pre('widget/embed.html')}

<h2 id="action">GitHub Action: validate a place-rules.json</h2>
<p>Check a venue's <code>.well-known/place-rules.json</code> in CI, with annotations on the right line. Pin <code>@v1.1.0</code>: the <code>@v1</code> tag still points at an older schema. Inputs: <code>path</code>, <code>url</code> (validate a live file instead) and <code>fail-on-warnings</code>. Outputs: <code>valid</code>, <code>error-count</code>, <code>warning-count</code>. In a browser instead? Use <a href="../validate/">/validate/</a>.</p>
${pre('actions/place-rules.yml')}
<p>Source and README: <a href="https://github.com/openplacerules/validate-action">openplacerules/validate-action</a>.</p>

<h2>More</h2>
<ul><li><a href="../examples/">Examples</a>: real questions with real answers, including dated rules and proposed rules.</li>
<li><a href="../developers/#integrations">Developers: integrations</a>: Mentra, Omi and Brilliant Labs examples, Swift and Kotlin lookups.</li>
<li><a href="../developers/#freshness">Data freshness</a>: how current the data is.</li></ul>`;
}

module.exports = { freshnessHtml, examplesHtml, integrationsHtml, EXAMPLES, runExample, verified };
