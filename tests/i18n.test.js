'use strict';
const test = require('node:test'), assert = require('node:assert');
const fs = require('fs'), path = require('path');
const labels = require('../spec/i18n/labels.json');
const { resolveLanguage, label } = require('../lib/labels.js');
const { validateRegistryFields } = require('../lib/registry_fields.js');
const seed = require('../data/seed.json');

const LANGS = ['en', 'es', 'ja', 'zh-Hans', 'ko', 'de', 'fr'];
const KEYS = {
  values: ['allowed', 'restricted', 'prohibited', 'unspecified'],
  activities: ['camera_glasses', 'recording', 'ai_capture', 'robots', 'drones', 'ai_agents'],
  status: ['in_force', 'in_force_temporary', 'starts_soon', 'proposed'],
};

test('labels: every language has every key, and nothing extra', () => {
  assert.deepStrictEqual(Object.keys(labels.languages).sort(), LANGS.slice().sort());
  for (const lang of LANGS) {
    const set = labels.languages[lang];
    for (const [group, keys] of Object.entries(KEYS)) {
      assert.ok(set[group], lang + ' missing ' + group);
      assert.deepStrictEqual(Object.keys(set[group]).sort(), keys.slice().sort(), lang + ' ' + group);
      for (const k of keys) assert.ok(typeof set[group][k] === 'string' && set[group][k].trim(), lang + ' ' + group + '.' + k);
    }
  }
});

test('labels: English is canonical and every other language needs native review', () => {
  assert.strictEqual(labels.languages.en.review, 'canonical');
  for (const lang of LANGS.filter((l) => l !== 'en')) assert.strictEqual(labels.languages[lang].review, 'needs native review', lang);
  for (const k of KEYS.values) assert.strictEqual(labels.languages.en.values[k], k);
});

test('labels: device language, base-language fallback, then English', () => {
  assert.strictEqual(label('values', 'restricted', 'es'), 'restringido');
  assert.strictEqual(label('values', 'restricted', 'es-MX'), 'restringido');
  assert.strictEqual(label('values', 'restricted', 'ES-mx'), 'restringido');
  assert.strictEqual(resolveLanguage('de-AT'), 'de');
  assert.strictEqual(resolveLanguage('ja-JP'), 'ja');
  assert.strictEqual(resolveLanguage('ko-KR'), 'ko');
  assert.strictEqual(resolveLanguage('fr-CA'), 'fr');
  assert.strictEqual(resolveLanguage('zh'), 'zh-Hans');
  assert.strictEqual(resolveLanguage('zh-CN'), 'zh-Hans');
  assert.strictEqual(resolveLanguage('zh-Hans-CN'), 'zh-Hans');
  assert.strictEqual(resolveLanguage('zh-TW'), 'en');
  assert.strictEqual(resolveLanguage('pt-BR'), 'en');
  assert.strictEqual(resolveLanguage(''), 'en');
  assert.strictEqual(resolveLanguage(undefined), 'en');
  assert.strictEqual(label('values', 'restricted', 'pt-BR'), 'restricted');
  assert.strictEqual(label('values', 'unspecified', 'fr'), labels.languages.fr.values.unspecified);
});

test('labels: files contain no em dashes', () => {
  for (const f of ['spec/i18n/labels.json', 'spec/i18n/README.md']) {
    assert.ok(!fs.readFileSync(path.join(__dirname, '..', f), 'utf8').includes('\u2014'), f);
  }
});

test('registry fields: source_quote and source.lang are optional and checked', () => {
  assert.deepStrictEqual(validateRegistryFields({ id: 'x' }), []);
  assert.deepStrictEqual(validateRegistryFields({ source_quote: { text: 'Verboden', lang: 'nl' }, source: { url: 'https://example.org', lang: 'nl' } }), []);
  assert.deepStrictEqual(validateRegistryFields({ source_quote: { text: 'x', lang: 'zh-Hans', url: 'https://example.org/zh' } }), []);
  assert.ok(validateRegistryFields({ source_quote: { text: '', lang: 'nl' } }).length);
  assert.ok(validateRegistryFields({ source_quote: { text: 'x' } }).length);
  assert.ok(validateRegistryFields({ source_quote: { text: 'x', lang: 'not a tag!' } }).length);
  assert.ok(validateRegistryFields({ source_quote: { text: 'x', lang: 'nl', note: 'y' } }).length);
  assert.ok(validateRegistryFields({ source_quote: 'text' }).length);
  assert.ok(validateRegistryFields({ source: { lang: '' } }).length);
});

test('registry fields: every seed entry is valid, count stays 1,284, quotes are present', () => {
  assert.strictEqual(seed.entries.length, 1284);
  assert.strictEqual(seed.count, 1284);
  for (const e of seed.entries) assert.deepStrictEqual(validateRegistryFields(e), [], e.id);
  const quoted = seed.entries.filter((e) => e.source_quote);
  assert.ok(quoted.length >= 5, 'quoted entries: ' + quoted.length);
  for (const e of quoted) assert.notStrictEqual(e.source_quote.lang, undefined, e.id);
});
