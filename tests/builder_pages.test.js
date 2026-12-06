'use strict';
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process'), fs = (require('./tmp_cleanup'), require('fs')), os = require('os'), path = require('path');
const root = path.join(__dirname, '..');
const FS = require('../lib/freshness_summary');
const B = require('../lib/builder_pages');
const reg = require('../lib/registry');
const seed = reg.loadPublished(path.join(root, 'data'));
const read = (rel) => fs.readFileSync(path.join(root, rel), 'utf8');
const unesc = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');

test('freshness summary: counts come from the entries and the last-run file, nothing else', () => {
  const entries = [
    { id: 'a', retrieved: '2026-12-05', status: 'in_force' },
    { id: 'b', retrieved: '2026-11-20', status: 'in_force' },
    { id: 'c', retrieved: '2025-01-01', status: 'in_force', verification: 'reported' },
    { id: 'd', retrieved: '2026-12-06', status: 'starts_soon', effective_from: '2026-12-07', expires: '2026-12-01' },
    { id: 'e', status: 'in_force' },
  ];
  const lastRun = { run_at: '2026-11-30T04:31:16Z', run_url: 'https://example.test/run', entries_checked: 4, source_urls_checked: 3, ok: 2, blocked: 1, dead: 0, entries_with_problems: 0 };
  const f = FS.summarize(entries, { generated: '2026-12-06T03:27:23+0000', today: '2026-12-06', lastRun });
  assert.strictEqual(f.data_updated, '2026-12-06');
  assert.deepStrictEqual(f.source_last_read, { oldest: '2025-01-01', newest: '2026-12-06', within_7_days: 2, within_30_days: 1, older: 1, no_date: 1 });
  assert.strictEqual(f.review_due, 1);
  assert.strictEqual(f.expired, 1);
  assert.strictEqual(f.starts_soon, 1);
  assert.strictEqual(f.last_link_check.date, '2026-11-30');
  assert.strictEqual(f.last_link_check.dead, 0);
  assert.strictEqual(FS.summarize(entries, { generated: '2026-12-06', today: '2026-12-06' }).last_link_check, null, 'no run file means no invented run');
  assert.strictEqual(FS.ageWords('2026-12-05', '2026-12-06'), '1 day ago');
  assert.strictEqual(FS.ageWords('2026-11-26', '2026-12-06'), '10 days ago');
  assert.strictEqual(FS.ageWords('2026-12-06', '2026-12-06'), 'today');
  const html = B.freshnessHtml(f);
  assert.match(html, /Data updated/); assert.match(html, /last run 2026-11-30: 3 source links for 4 entries/);
  assert.match(B.freshnessHtml(FS.summarize(entries, { generated: '2026-12-06', today: '2026-12-06' })), /no run recorded yet/);
});

test('data/freshness-last.json is a real run summary the script format can write', () => {
  const j = JSON.parse(read('data/freshness-last.json'));
  for (const k of ['run_at', 'run_url', 'entries_checked', 'source_urls_checked', 'ok', 'blocked', 'dead', 'entries_with_problems']) assert.ok(j[k] !== undefined, k);
  assert.strictEqual(j.ok + j.blocked + j.dead, j.source_urls_checked, 'tally adds up');
  assert.match(j.run_at, /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/);
  assert.match(read('scripts/freshness.js'), /freshness-last\.json/);
  assert.match(read('.github/workflows/freshness.yml'), /git add data\/freshness-last\.json/);
});

test('examples: every answer is the registry\'s own answer (lib/core.js) and links a source', () => {
  const core = require('../lib/core');
  const html = B.examplesHtml(seed.entries, null);
  for (const ex of B.EXAMPLES) {
    assert.ok(html.includes(`id="${ex.id}"`), ex.id);
    for (const date of ex.dates || [null]) {
      const r = core.check(seed.entries, { lat: ex.lat, lng: ex.lng, activity: ex.activity, ...(date ? { date } : {}) });
      assert.ok(html.includes(`>${r.answer}</span>`), `${ex.id} ${date}: ${r.answer}`);
      for (const m of r.matches) assert.ok(html.includes(`href="../p/${m.id}/"`), `${ex.id} links ${m.id}`);
    }
  }
  const answers = B.EXAMPLES.map((ex) => core.check(seed.entries, { lat: ex.lat, lng: ex.lng, activity: ex.activity, date: (ex.dates || [])[0] }).answer);
  assert.ok(answers.includes('unknown') && answers.includes('prohibited'), 'the examples show both a decision and an unknown');
  assert.match(html, /never "allowed"/); assert.match(html, /not legal advice/);
});

test('integrations: the page embeds the tested snippet files, and they say what the page says', () => {
  const html = B.integrationsHtml();
  for (const f of ['mcp/claude_desktop_config.json', 'mcp/config-from-clone.json', 'mcp/client.mjs', 'api/curl.sh', 'api/check.ts', 'api/check.py', 'agents/langchain_tool.py', 'agents/llamaindex_tool.py', 'widget/embed.html', 'actions/place-rules.yml']) {
    const body = read('examples/integrations/' + f).replace(/\n$/, '');
    const esc = body.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
    assert.ok(html.includes(esc), f + ' is on the page as written');
  }
  const cfg = JSON.parse(read('examples/integrations/mcp/claude_desktop_config.json')).mcpServers.openplacerules;
  assert.strictEqual(cfg.command, 'npx'); assert.deepStrictEqual(cfg.args, ['-y', 'github:openplacerules/openplacerules.github.io']);
  assert.ok(JSON.parse(read('examples/integrations/mcp/config-from-clone.json')).mcpServers.openplacerules.args[0].endsWith('/mcp-server.js'));
  assert.match(read('examples/integrations/actions/place-rules.yml'), /openplacerules\/validate-action@v1\.1\.0/);
  assert.ok(!/validate-action@v1\b(?!\.)/.test(html), 'never recommend the old @v1 tag');
  assert.match(html, /not legal advice/);
  assert.ok(!/token|crypto|airdrop|presale|Ravin/i.test(html.replace(/ghp|GITHUB_TOKEN/g, '')), 'no token or crypto talk, no owner name');
  assert.ok(fs.statSync(path.join(root, 'examples/integrations/verify.sh')).mode & 0o100, 'verify.sh is executable');
  assert.ok(B.verified() && /^\d{4}-\d{2}-\d{2}$/.test(B.verified().date));
});

test('integrations: the local pieces of the snippets run (MCP client against the local server, curl.sh syntax, python syntax)', () => {
  const out = execFileSync('node', [path.join(root, 'examples/integrations/mcp/client.mjs'), 'node', path.join(root, 'mcp-server.js')], { encoding: 'utf8', env: { ...process.env, PLACE_RULES_OFFLINE: '1' } });
  assert.match(out, /^tools: check_place_rules, search_place_rules, get_place_rule, validate_place_rules_file/m);
  assert.match(out, /^prohibited \| Sistine Chapel \| https:\/\/www\.museivaticani\.va\//m);
  execFileSync('bash', ['-n', path.join(root, 'examples/integrations/api/curl.sh')]);
  execFileSync('bash', ['-n', path.join(root, 'examples/integrations/verify.sh')]);
  for (const f of ['api/check.py', 'agents/langchain_tool.py', 'agents/llamaindex_tool.py']) execFileSync('python3', ['-c', `import ast,sys; ast.parse(open(sys.argv[1]).read())`, path.join(root, 'examples/integrations', f)]);
});

test('site build: freshness stamp, per-place "source last read", /integrations/, /examples/, /data/freshness.json', () => {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), 'pr-builder-'));
  const env = Object.assign({}, process.env, { SITE_URL: 'https://example.test' });
  execFileSync('node', [path.join(root, 'scripts/build_static.js'), out], { env });
  execFileSync('node', [path.join(root, 'scripts/build_growth.js'), out], { env });
  const f = JSON.parse(fs.readFileSync(path.join(out, 'data/freshness.json'), 'utf8'));
  assert.strictEqual(f.entries, seed.entries.length); assert.ok(f.last_link_check && f.last_link_check.date);
  assert.strictEqual(f.data_updated, String(seed.generated).slice(0, 10));
  const place = seed.entries.find((e) => e.id === 'rijksmuseum') || seed.entries[0];
  const p = fs.readFileSync(path.join(out, 'p', place.id, 'index.html'), 'utf8');
  assert.match(p, new RegExp(`source last read <time datetime="${place.retrieved}">${place.retrieved}</time>`));
  assert.match(p, /Data updated \d{4}-\d{2}-\d{2} · \d+ entries/);
  for (const rel of ['changes/index.html', 'developers/index.html']) {
    const h = fs.readFileSync(path.join(out, rel), 'utf8');
    assert.match(h, /Data updated|Data freshness/, rel);
  }
  const dev = fs.readFileSync(path.join(out, 'developers/index.html'), 'utf8');
  assert.ok(dev.includes('id="freshness"') && dev.includes('href="../integrations/"') && dev.includes('/data/freshness.json'));
  for (const rel of ['integrations/index.html', 'examples/index.html']) assert.ok(fs.existsSync(path.join(out, rel)), rel);
  const sm = fs.readFileSync(path.join(out, 'sitemap.xml'), 'utf8');
  assert.ok(sm.includes('https://example.test/integrations/') && sm.includes('https://example.test/examples/'));
  assert.match(fs.readFileSync(path.join(out, 'llms.txt'), 'utf8'), /\/integrations\/\)/);
});
