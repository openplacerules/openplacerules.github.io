// Checks the optional multilingual registry fields on published entries:
//   source_quote: { text, lang, url? }  exact wording of the official source in its original language
//   source.lang: BCP 47 tag of the language of the cited source page
// Both are optional. Entries without them stay valid. See SPEC.md section 12.
'use strict';
const BCP47 = /^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$/;
const isObj = (x) => x && typeof x === 'object' && !Array.isArray(x);

function validateRegistryFields(entry) {
  const errors = [];
  if (!isObj(entry)) return ['entry: must be an object'];
  if ('source_quote' in entry) {
    const q = entry.source_quote;
    if (!isObj(q)) errors.push('source_quote: must be an object with text and lang');
    else {
      for (const k of Object.keys(q)) if (!['text', 'lang', 'url'].includes(k)) errors.push(`source_quote: unknown property "${k}"`);
      if (typeof q.text !== 'string' || !q.text.trim()) errors.push('source_quote.text: must be a non-empty string');
      else if (q.text.length > 2000) errors.push('source_quote.text: max 2000 chars');
      if (typeof q.lang !== 'string' || !BCP47.test(q.lang)) errors.push('source_quote.lang: must be a BCP 47 language tag such as "nl" or "zh-Hans"');
      if ('url' in q) { try { const u = new URL(q.url); if (!/^https?:$/.test(u.protocol)) throw new Error(); } catch { errors.push('source_quote.url: must be an http(s) URL'); } }
    }
  }
  if (isObj(entry.source) && 'lang' in entry.source) {
    if (typeof entry.source.lang !== 'string' || !BCP47.test(entry.source.lang)) errors.push('source.lang: must be a BCP 47 language tag such as "en" or "ja"');
  }
  return errors;
}
module.exports = { validateRegistryFields };
