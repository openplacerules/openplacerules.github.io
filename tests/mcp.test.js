const test = require('node:test');
const assert = require('node:assert');
const { spawn } = require('child_process');
const path = require('path');
const { tempData } = require('./helpers');

test('MCP stdio server: initialize, list tools, call tools', async () => {
  const dir = tempData();
  const p = spawn(process.execPath, [path.join(__dirname, '..', 'mcp-server.js')], { env: { ...process.env, PLACE_RULES_DATA: dir } });
  const lines = []; let buf = '';
  p.stdout.on('data', (d) => { buf += d; let i; while ((i = buf.indexOf('\n')) >= 0) { lines.push(JSON.parse(buf.slice(0, i))); buf = buf.slice(i + 1); } });
  const send = (m) => p.stdin.write(JSON.stringify(m) + '\n');
  send({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 't', version: '0' } } });
  send({ jsonrpc: '2.0', method: 'notifications/initialized' });
  send({ jsonrpc: '2.0', id: 2, method: 'tools/list' });
  send({ jsonrpc: '2.0', id: 3, method: 'tools/call', params: { name: 'check_place_rules', arguments: { lat: 35.684, lng: 139.751, activity: 'drones' } } });
  send({ jsonrpc: '2.0', id: 4, method: 'tools/call', params: { name: 'search_place_rules', arguments: { q: 'national park', country: 'TH' } } });
  send({ jsonrpc: '2.0', id: 5, method: 'tools/call', params: { name: 'validate_place_rules_file', arguments: { document: { spec: 'x' } } } });
  send({ jsonrpc: '2.0', id: 6, method: 'tools/call', params: { name: 'check_place_rules', arguments: { lat: 'bad', lng: 0 } } });
  send({ jsonrpc: '2.0', id: 7, method: 'nope' });
  await new Promise((r) => { const t = setInterval(() => { if (lines.length >= 7) { clearInterval(t); r(); } }, 20); });
  p.kill();
  const by = Object.fromEntries(lines.map((l) => [l.id, l]));
  assert.equal(by[1].result.serverInfo.name, 'openplacerules');
  assert.deepEqual(by[2].result.tools.map((t) => t.name).sort(), ['check_place_rules', 'get_place_rule', 'search_place_rules', 'validate_place_rules_file']);
  const chk = JSON.parse(by[3].result.content[0].text); assert.equal(chk.answer, 'prohibited'); // Imperial Palace Drone Act zone
  assert.ok(JSON.parse(by[4].result.content[0].text).count >= 5);
  assert.equal(JSON.parse(by[5].result.content[0].text).valid, false);
  assert.equal(by[6].result.isError, true);
  assert.equal(by[7].error.code, -32601);
});

test('MCP live fetch retries transient 5xx, then uses the seed', async () => {
  const http = require('http');
  let hits = 0;
  const seed = { version: '0', entries: [] };
  const server = await new Promise((resolve) => {
    const s = http.createServer((req, res) => {
      hits++;
      if (hits < 3) { res.writeHead(503); return res.end('unavailable'); }
      res.writeHead(200, { 'content-type': 'application/json' });
      res.end(JSON.stringify(seed));
    });
    s.listen(0, '127.0.0.1', () => resolve(s));
  });
  const url = `http://127.0.0.1:${server.address().port}/seed.json`;
  const env = { ...process.env, PLACE_RULES_SEED_URL: url, PLACE_RULES_RETRY_MS: '0,0' };
  delete env.PLACE_RULES_DATA;
  delete env.PLACE_RULES_OFFLINE;
  const p = spawn(process.execPath, [path.join(__dirname, '..', 'mcp-server.js')], { env });
  const lines = []; let buf = '', err = '';
  p.stdout.on('data', (d) => { buf += d; let i; while ((i = buf.indexOf('\n')) >= 0) { lines.push(JSON.parse(buf.slice(0, i))); buf = buf.slice(i + 1); } });
  p.stderr.on('data', (d) => { err += d; });
  p.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 't', version: '0' } } }) + '\n');
  await new Promise((r, j) => {
    const to = setTimeout(() => j(new Error('initialize timed out')), 5000);
    const t = setInterval(() => { if (lines.length >= 1) { clearInterval(t); clearTimeout(to); r(); } }, 20);
  });
  p.kill();
  server.close();
  assert.equal(hits, 3, 'should try twice, then succeed');
  assert.ok(!/using bundled data/.test(err), err);
  assert.match(lines[0].result.instructions, new RegExp('Data: ' + url.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')));
});

test('MCP live fetch falls back to bundled data after 3 transient failures', async () => {
  const http = require('http');
  let hits = 0;
  const server = await new Promise((resolve) => {
    const s = http.createServer((req, res) => { hits++; res.writeHead(503); res.end('unavailable'); });
    s.listen(0, '127.0.0.1', () => resolve(s));
  });
  const url = `http://127.0.0.1:${server.address().port}/seed.json`;
  const env = { ...process.env, PLACE_RULES_SEED_URL: url, PLACE_RULES_RETRY_MS: '0,0' };
  delete env.PLACE_RULES_DATA;
  delete env.PLACE_RULES_OFFLINE;
  const p = spawn(process.execPath, [path.join(__dirname, '..', 'mcp-server.js')], { env });
  const lines = []; let buf = '', err = '';
  p.stdout.on('data', (d) => { buf += d; let i; while ((i = buf.indexOf('\n')) >= 0) { lines.push(JSON.parse(buf.slice(0, i))); buf = buf.slice(i + 1); } });
  p.stderr.on('data', (d) => { err += d; });
  p.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 't', version: '0' } } }) + '\n');
  await new Promise((r, j) => {
    const to = setTimeout(() => j(new Error('initialize timed out')), 5000);
    const t = setInterval(() => { if (lines.length >= 1) { clearInterval(t); clearTimeout(to); r(); } }, 20);
  });
  p.kill();
  server.close();
  assert.equal(hits, 3);
  assert.match(err, /live seed unavailable \(HTTP 503 /);
  assert.match(lines[0].result.instructions, /Data: bundled-fallback \(HTTP 503 /);
});

// Unknown carries a reason. Same coordinate (open ocean, covered by no entry), only the registry the server could read changes:
// live registry readable -> no_matching_rule; live registry unreadable (bundled snapshot) -> lookup_error, retryable;
// once the live registry is back, the retry on the next call -> no_matching_rule again.
test('MCP check_place_rules: unknown has a reason (no_matching_rule / lookup_error, retried on the next call)', async () => {
  const http = require('http');
  let up = false;
  const seed = { version: '9.9.9', generated: '2026-12-07T00:00:00+0000', entries: [] };
  const server = await new Promise((resolve) => {
    const s = http.createServer((req, res) => {
      if (!up) { res.writeHead(503); return res.end('unavailable'); }
      res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(seed));
    });
    s.listen(0, '127.0.0.1', () => resolve(s));
  });
  const url = `http://127.0.0.1:${server.address().port}/seed.json`;
  const env = { ...process.env, PLACE_RULES_SEED_URL: url, PLACE_RULES_RETRY_MS: '0,0', PLACE_RULES_REFRESH_MS: '0' };
  delete env.PLACE_RULES_DATA; delete env.PLACE_RULES_OFFLINE;
  const p = spawn(process.execPath, [path.join(__dirname, '..', 'mcp-server.js')], { env });
  const lines = []; let buf = '';
  p.stdout.on('data', (d) => { buf += d; let i; while ((i = buf.indexOf('\n')) >= 0) { lines.push(JSON.parse(buf.slice(0, i))); buf = buf.slice(i + 1); } });
  let id = 0;
  const call = async (args) => {
    const n = ++id;
    p.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: n, method: 'tools/call', params: { name: 'check_place_rules', arguments: args } }) + '\n');
    await new Promise((r, j) => { const to = setTimeout(() => j(new Error('timed out')), 5000); const t = setInterval(() => { if (lines.some((l) => l.id === n)) { clearInterval(t); clearTimeout(to); r(); } }, 10); });
    return JSON.parse(lines.find((l) => l.id === n).result.content[0].text);
  };
  const ocean = { lat: 0, lng: -160, activity: 'drones' };
  try {
    const down = await call(ocean); // live registry unreadable at start: bundled snapshot answers
    assert.strictEqual(down.answer, 'unknown'); assert.strictEqual(down.reason, 'lookup_error'); assert.strictEqual(down.retryable, true);
    assert.match(down.error, /live registry unreadable: HTTP 503/); assert.match(down.explanation, /does not mean allowed/i);
    assert.match(down.index.source, /^bundled-fallback/);
    const known = await call({ lat: 41.90293, lng: 12.4544, activity: 'recording' }); // the snapshot still decides what it covers
    assert.strictEqual(known.answer, 'prohibited'); assert.strictEqual(known.reason, null); assert.strictEqual(known.retryable, false);
    up = true; // the registry is back: the next call retries it
    const back = await call(ocean);
    assert.strictEqual(back.answer, 'unknown'); assert.strictEqual(back.reason, 'no_matching_rule'); assert.strictEqual(back.retryable, false);
    assert.strictEqual(back.error, null);
    assert.deepStrictEqual({ version: back.index.version, generated_at: back.index.generated_at, source: back.index.source }, { version: '9.9.9', generated_at: '2026-12-07T00:00:00+0000', source: url });
  } finally { p.kill(); server.close(); }
});

test('MCP check_place_rules: tool description and output document the reasons', async () => {
  const src = require('fs').readFileSync(path.join(__dirname, '..', 'mcp-server.js'), 'utf8');
  for (const w of ['no_matching_rule', 'lookup_error', 'tile_not_listed', 'retryable']) assert.ok(src.includes(w), w);
});
