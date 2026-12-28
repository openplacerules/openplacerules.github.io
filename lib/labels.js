// Display labels for rule values, activity names and registry status values.
// Display only: machine values never change. See spec/i18n/README.md.
'use strict';
const LABELS = require('../spec/i18n/labels.json');
const LANGS = Object.keys(LABELS.languages);
const lowerMap = new Map(LANGS.map((l) => [l.toLowerCase(), l]));

// BCP 47 tag -> label set. Full tag, then base language (es-MX -> es), then English.
function resolveLanguage(tag) {
  if (typeof tag !== 'string' || !tag.trim()) return 'en';
  const t = tag.trim().replace(/_/g, '-').toLowerCase();
  if (lowerMap.has(t)) return lowerMap.get(t);
  const parts = t.split('-');
  const base = parts[0];
  if (base === 'zh') {
    if (parts.includes('hant') || parts.includes('tw') || parts.includes('hk') || parts.includes('mo')) return 'en';
    return 'zh-Hans';
  }
  if (lowerMap.has(base)) return lowerMap.get(base);
  return 'en';
}

// group: 'values' | 'activities' | 'status'. Unknown keys are returned unchanged.
function label(group, key, tag) {
  const lang = resolveLanguage(tag);
  const set = LABELS.languages[lang][group] || {};
  if (Object.prototype.hasOwnProperty.call(set, key)) return set[key];
  const en = LABELS.languages.en[group] || {};
  return Object.prototype.hasOwnProperty.call(en, key) ? en[key] : key;
}

module.exports = { LABELS, resolveLanguage, label };
