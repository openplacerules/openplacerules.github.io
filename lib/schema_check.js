// Small JSON Schema (2020-12) checker for spec/place-rules.schema.json, used by the /validate/ page in
// the browser and by the tests in Node. It supports the keywords the schema uses:
// $ref (local), type, const, enum, properties, required, additionalProperties, patternProperties,
// items, prefixItems, minItems, maxItems, minLength, maxLength, pattern, minimum, maximum,
// exclusiveMinimum, exclusiveMaximum, allOf, anyOf, oneOf, not, if/then/else. "format" is an
// annotation here, as in the Python jsonschema default; lib/validate.js checks dates, URIs and emails.
// No dependencies. Errors carry a JSON path like $.zones[0].hours[1].from and a plain-English message.
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.PlaceRulesSchema = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const kind = (v) => (v === null ? 'null' : Array.isArray(v) ? 'array' : typeof v === 'number' ? (Number.isInteger(v) ? 'integer' : 'number') : typeof v);
  const typeOk = (t, v) => { const k = kind(v); return t === k || (t === 'number' && k === 'integer'); };
  const article = (t) => ({ object: 'an object', array: 'an array', integer: 'an integer', null: 'null' }[t] || 'a ' + t);
  const show = (v) => { const s = JSON.stringify(v); return s === undefined ? String(v) : s.length > 60 ? s.slice(0, 57) + '...' : s; };
  const equal = (a, b) => {
    if (a === b) return true;
    if (kind(a) !== kind(b) && !(typeof a === 'number' && typeof b === 'number')) return false;
    if (Array.isArray(a)) return a.length === b.length && a.every((x, i) => equal(x, b[i]));
    if (a && typeof a === 'object') { const ka = Object.keys(a), kb = Object.keys(b); return ka.length === kb.length && ka.every((k) => equal(a[k], b[k])); }
    return false;
  };
  const child = (p, k) => (typeof k === 'number' ? `${p}[${k}]` : /^[A-Za-z_$][\w$]*$/.test(k) ? `${p}.${k}` : `${p}[${JSON.stringify(k)}]`);
  const len = (s) => [...s].length;
  const PATTERN_HINT = {
    '^([01][0-9]|2[0-3]):[0-5][0-9]$': 'a 24-hour time HH:MM from 00:00 to 23:59',
    '^([01][0-9]|2[0-4]):[0-5][0-9]$': 'a 24-hour time HH:MM from 00:00 to 24:00',
    '^[A-Za-z0-9_-]{16,128}$': '16 to 128 characters of A-Z, a-z, 0-9, _ or -',
  };

  function pointer(rootSchema, ref) {
    if (!ref.startsWith('#')) throw new Error('only local $ref is supported: ' + ref);
    return ref.slice(1).split('/').filter(Boolean).map((t) => decodeURIComponent(t).replace(/~1/g, '/').replace(/~0/g, '~'))
      .reduce((o, t) => { if (o == null || !(t in o)) throw new Error('unresolvable $ref ' + ref); return o[t]; }, rootSchema);
  }

  function check(schema, data) {
    const cache = new Map();
    const regex = (p) => cache.get(p) || cache.set(p, new RegExp(p, 'u')).get(p);
    function ev(s, v, path, errs) {
      if (s === true) return;
      if (s === false) { errs.push({ path, message: 'is not allowed here', keyword: 'false' }); return; }
      const err = (message, keyword, p = path) => errs.push({ path: p, message, keyword });
      if (s.$ref) ev(pointer(schema, s.$ref), v, path, errs);
      if (s.type !== undefined) {
        const ts = [].concat(s.type);
        if (!ts.some((t) => typeOk(t, v))) { err(`must be ${ts.map(article).join(' or ')} (got ${kind(v) === 'integer' ? 'number' : kind(v)})`, 'type'); return; }
      }
      if ('const' in s && !equal(s.const, v)) err(`must be ${show(s.const)}${v === undefined ? '' : ` (got ${show(v)})`}`, 'const');
      if (s.enum && !s.enum.some((x) => equal(x, v))) err(`must be one of ${s.enum.map(show).join(', ')} (got ${show(v)})`, 'enum');
      if (typeof v === 'number') {
        if (s.minimum !== undefined && v < s.minimum) err(`must be at least ${s.minimum} (got ${v})`, 'minimum');
        if (s.maximum !== undefined && v > s.maximum) err(`must be at most ${s.maximum} (got ${v})`, 'maximum');
        if (s.exclusiveMinimum !== undefined && v <= s.exclusiveMinimum) err(`must be greater than ${s.exclusiveMinimum} (got ${v})`, 'exclusiveMinimum');
        if (s.exclusiveMaximum !== undefined && v >= s.exclusiveMaximum) err(`must be less than ${s.exclusiveMaximum} (got ${v})`, 'exclusiveMaximum');
      }
      if (typeof v === 'string') {
        if (s.minLength !== undefined && len(v) < s.minLength) err(`must be at least ${s.minLength} characters`, 'minLength');
        if (s.maxLength !== undefined && len(v) > s.maxLength) err(`must be at most ${s.maxLength} characters (got ${len(v)})`, 'maxLength');
        if (s.pattern !== undefined && !regex(s.pattern).test(v)) err(PATTERN_HINT[s.pattern] ? `must be ${PATTERN_HINT[s.pattern]} (got ${show(v)})` : `${show(v)} does not match the required pattern ${s.pattern}`, 'pattern');
      }
      if (Array.isArray(v)) {
        if (s.minItems !== undefined && v.length < s.minItems) err(`must have at least ${s.minItems} item${s.minItems === 1 ? '' : 's'} (got ${v.length})`, 'minItems');
        if (s.maxItems !== undefined && v.length > s.maxItems) err(`must have at most ${s.maxItems} items (got ${v.length})`, 'maxItems');
        const pre = s.prefixItems || [];
        pre.forEach((ps, i) => { if (i < v.length) ev(ps, v[i], child(path, i), errs); });
        if (s.items !== undefined) for (let i = pre.length; i < v.length; i++) ev(s.items, v[i], child(path, i), errs);
      }
      if (v && typeof v === 'object' && !Array.isArray(v)) {
        for (const r of s.required || []) if (!(r in v)) err(`missing required property "${r}"`, 'required');
        const props = s.properties || {}, pats = Object.keys(s.patternProperties || {});
        for (const [k, x] of Object.entries(v)) {
          let known = false;
          if (Object.prototype.hasOwnProperty.call(props, k)) { known = true; ev(props[k], x, child(path, k), errs); }
          for (const p of pats) if (regex(p).test(k)) { known = true; ev(s.patternProperties[p], x, child(path, k), errs); }
          if (!known && s.additionalProperties !== undefined) {
            if (s.additionalProperties === false) err(`unknown property "${k}" (not in the place-rules/0.1 spec)`, 'additionalProperties', child(path, k));
            else ev(s.additionalProperties, x, child(path, k), errs);
          }
        }
      }
      for (const sub of s.allOf || []) ev(sub, v, path, errs);
      const branches = (list) => list.map((sub) => { const e = []; ev(sub, v, path, e); return e; });
      if (s.anyOf) { const b = branches(s.anyOf); if (!b.some((e) => !e.length)) best(b, s.anyOf).forEach((e) => errs.push(e)); }
      if (s.oneOf) {
        const b = branches(s.oneOf), ok = b.filter((e) => !e.length).length;
        if (ok === 0) best(b, s.oneOf).forEach((e) => errs.push(e));
        else if (ok > 1) err('matches more than one allowed shape', 'oneOf');
      }
      if (s.not) { const e = []; ev(s.not, v, path, e); if (!e.length) err('is not allowed here', 'not'); }
      if (s.if !== undefined) {
        const e = []; ev(s.if, v, path, e);
        if (!e.length) { if (s.then !== undefined) ev(s.then, v, path, errs); } else if (s.else !== undefined) ev(s.else, v, path, errs);
      }
    }
    // For a failed oneOf/anyOf, report the branch the data was most likely meant to be:
    // one whose "type" discriminator matches, else the one with the fewest errors.
    function best(b, list) {
      const disc = list.map((sub) => { const t = sub && sub.properties && sub.properties.type; return t && (t.const !== undefined ? [t.const] : t.enum) || null; });
      let pick = -1;
      for (let i = 0; i < b.length; i++) if (disc[i] && b[i].every((e) => !(e.keyword === 'const' || e.keyword === 'enum') || !/\.type$/.test(e.path))) { pick = i; break; }
      if (pick < 0) pick = b.reduce((m, e, i) => (e.length < b[m].length ? i : m), 0);
      return b[pick];
    }
    const errors = [];
    ev(schema, data, '$', errors);
    const seen = new Set();
    const uniq = errors.filter((e) => { const k = e.path + '|' + e.message; if (seen.has(k)) return false; seen.add(k); return true; });
    return { valid: uniq.length === 0, errors: uniq };
  }
  return { check };
});

// Combine the schema check with lib/validate.js (which also checks closed polygon rings, date-time,
// URI and email formats). Same verdict as lib/validate.js when the schema and it agree.
(function (root) {
  const api = typeof module === 'object' && module.exports ? module.exports : root.PlaceRulesSchema;
  api.full = function full(schema, doc, libValidate) {
    const s = api.check(schema, doc);
    const lib = libValidate ? libValidate(doc) : { valid: true, errors: [] };
    const errors = s.errors.map((e) => ({ path: e.path, message: e.message, from: 'schema' }));
    const related = (a, b) => a === b || a.startsWith(b + '.') || a.startsWith(b + '[') || b.startsWith(a + '.') || b.startsWith(a + '[');
    for (const line of lib.errors) {
      const i = line.indexOf(': '), path = i > 0 ? line.slice(0, i) : '$', message = i > 0 ? line.slice(i + 2) : line;
      if (!errors.some((e) => related(e.path, path))) errors.push({ path, message, from: 'spec' });
    }
    return { valid: s.valid && lib.valid, schema_valid: s.valid, spec_valid: lib.valid, errors };
  };
})(typeof self !== 'undefined' ? self : this);
