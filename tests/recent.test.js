'use strict';
const test = require('node:test'), assert = require('node:assert');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');
const added = require('../lib/recent.js');
const root = path.join(__dirname, '..');

function fixtures() {
  return [
    { id: 'alpha', name: 'Alpha Museum', country: 'US', region: 'California', status: 'in_force',
      summary: 'Smart glasses are restricted in galleries.',
      source: { url: 'https://example.test/alpha', publisher: 'Alpha Museum' } },
    { id: 'beta', name: 'Beta Park', country: 'GB', status: 'proposed',
      summary: 'Drone flights are prohibited.',
      source: { url: 'https://example.test/beta', publisher: 'Beta Council' } },
    { id: 'gamma', name: 'Gamma Court', country: 'FR', status: 'starts_soon',
      summary: 'Recording is restricted in courtrooms.',
      source: { url: 'https://example.test/gamma', publisher: 'Gamma Court' } }
  ];
}

function parseXml(text, filename) {
  const tmp = path.join(os.tmpdir(), filename);
  fs.writeFileSync(tmp, text);
  execFileSync('python3', ['-c',
    'import sys; from xml.etree import ElementTree as ET; ET.parse(sys.argv[1])', tmp]);
}

test('added-dates.json covers every seed entry with a UTC YYYY-MM-DD', () => {
  const seed = JSON.parse(fs.readFileSync(path.join(root, 'data/seed.json'), 'utf8'));
  const dates = added.loadDates(path.join(root, 'data'));
  assert.ok(seed.entries.length > 0);
  for (const e of seed.entries) {
    assert.match(dates[e.id] || '', /^\d{4}-\d{2}-\d{2}$/, e.id);
  }
});

test('newest sorts by added date, newest first, caps the list, and is deterministic', () => {
  const entries = [
    { id: 'old', name: 'Old' },
    { id: 'new-b', name: 'New B' },
    { id: 'new-a', name: 'New A' },
    { id: 'mid', name: 'Mid' }
  ];
  const dates = { old: '2026-11-22', 'new-b': '2026-12-07', 'new-a': '2026-12-07', mid: '2026-12-01' };
  const rows = added.newest(entries, dates, { limit: 3 });
  assert.deepStrictEqual(rows.map((r) => r.e.id), ['new-a', 'new-b', 'mid']);
  assert.deepStrictEqual(added.newest(entries, dates, { limit: 3 }).map((r) => r.e.id), rows.map((r) => r.e.id));
});

test('mergeDates never overwrites an existing date and fills only missing ids', () => {
  const merged = added.mergeDates(
    { keep: '2026-11-22', also: '2026-11-25' },
    { keep: '2026-12-07', fresh: '2026-12-06' },
    ['keep', 'also', 'fresh', 'gap'],
    '2026-12-07'
  );
  assert.strictEqual(merged.keep, '2026-11-22');
  assert.strictEqual(merged.also, '2026-11-25');
  assert.strictEqual(merged.fresh, '2026-12-06');
  assert.strictEqual(merged.gap, '2026-12-07');
});

test('Atom and RSS feeds are valid XML, include the newest entries, and build deterministically', () => {
  const entries = fixtures();
  const dates = { alpha: '2026-12-07', gamma: '2026-12-07', beta: '2026-12-06' };
  const rows = added.newest(entries, dates);
  assert.deepStrictEqual(rows.map((r) => r.e.id), ['alpha', 'gamma', 'beta']);
  const opts = { site: 'https://example.test', updated: '2026-12-07' };
  const atom = added.atom(rows, opts);
  const rss = added.rss(rows, opts);
  parseXml(atom, 'opr-recent-feed.atom');
  parseXml(rss, 'opr-recent-feed.rss');
  assert.ok(atom.startsWith('<?xml') && atom.includes('<feed xmlns="http://www.w3.org/2005/Atom">'));
  assert.ok(rss.startsWith('<?xml') && rss.includes('<rss version="2.0"'));
  const atomIds = [...atom.matchAll(/<id>([^<]+)<\/id>/g)].map((m) => m[1]);
  assert.strictEqual(atomIds[0], 'https://example.test/feed.xml');
  assert.deepStrictEqual(atomIds.slice(1), [
    'https://example.test/p/alpha/',
    'https://example.test/p/gamma/',
    'https://example.test/p/beta/'
  ]);
  assert.ok(atom.includes('<link rel="related" href="https://example.test/alpha"/>'));
  assert.ok(atom.includes('Data is informational, not legal advice.'));
  assert.ok(atom.includes('<updated>2026-12-07T00:00:00Z</updated>'));
  assert.ok(rss.includes('<guid isPermaLink="true">https://example.test/p/alpha/</guid>'));
  assert.ok(rss.includes('<source url="https://example.test/alpha">Alpha Museum</source>'));
  assert.ok(rss.includes('Data is informational, not legal advice.'));
  assert.strictEqual(added.atom(rows, opts), atom);
  assert.strictEqual(added.rss(rows, opts), rss);
  const json = JSON.parse(added.jsonFeed(rows, opts));
  assert.strictEqual(json.version, 'https://jsonfeed.org/version/1.1');
  assert.strictEqual(json.feed_url, 'https://example.test/recent.json');
  assert.deepStrictEqual(json.items.map((i) => i.id), atomIds.slice(1));
  assert.strictEqual(json.items[0].external_url, 'https://example.test/alpha');
  assert.strictEqual(json.items[0].date_published, '2026-12-07T00:00:00Z');
  assert.ok(json.description.includes('not legal advice'));
  assert.strictEqual(added.jsonFeed(rows, opts), added.jsonFeed(rows, opts));
});

test('feeds escape special characters in names and summaries', () => {
  const rows = [{
    e: { id: 'amp', name: 'A & B <Hall>', summary: 'Say "no" to drones & copters', status: 'in_force',
      source: { url: 'https://example.test/a?x=1&y=2', publisher: 'A & B' } },
    added_at: '2026-12-07'
  }];
  const atom = added.atom(rows, { site: 'https://example.test', updated: '2026-12-07' });
  const rss = added.rss(rows, { site: 'https://example.test', updated: '2026-12-07' });
  parseXml(atom, 'opr-recent-esc.atom');
  parseXml(rss, 'opr-recent-esc.rss');
  assert.ok(atom.includes('A &amp; B &lt;Hall&gt;'));
  assert.ok(!atom.includes('A & B <Hall>'));
  assert.ok(atom.includes('https://example.test/a?x=1&amp;y=2'));
});
