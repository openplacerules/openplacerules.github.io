#!/usr/bin/env python3
"""Find Wikidata items (CC0) for registry entries and record the confident ones.

Wikidata search + entity API only, polite User-Agent, ~1 request per second.
A match is accepted only when ALL of these hold:
  1. the entry's cleaned name equals the item's label or alias (accents/case/punctuation ignored)
  2. the item's country (P17/P495/P297) equals the entry's country
  3. the item is the right kind of thing (not a disambiguation page, category or list; admin area for jurisdictions)
  4. coordinates: venues/landmarks within 2 km of the entry's point (parks 5 km); entries with only a
     representative point (courts, schools, hospitals) within 25 km; jurisdictions need no coordinates;
     organisations with no coordinates on Wikidata need a country match only.
  5. exactly ONE candidate passes. Two or more = ambiguous = skipped.
Temporary entries, airspace, events and exams never get a QID.

Usage: python3 scripts/wikidata_link.py [--apply]   (writes data/wikidata-link-report.json; --apply edits data/seed.json)
The HTTP cache is data/.wikidata_cache.json (not committed).
"""
import json, os, re, sys, time, math, unicodedata, urllib.request, urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SEED = os.path.join(ROOT, 'data/seed.json')
REPORT = os.path.join(ROOT, 'data/wikidata-link-report.json')
CACHE = os.path.join(ROOT, 'data/.wikidata_cache.json')
UA = 'OpenPlaceRules-wikidata-linker/0.1 (https://openplacerules.org; hello@openplacerules.org)'
API = 'https://www.wikidata.org/w/api.php'
SKIP_KINDS = {'airspace', 'event', 'exam'}
LANG = {'FR': 'fr', 'DE': 'de', 'IT': 'it', 'ES': 'es', 'NL': 'nl', 'JP': 'ja', 'KR': 'ko', 'PT': 'pt', 'TH': 'th', 'PL': 'pl', 'SE': 'sv', 'DK': 'da', 'NO': 'no', 'FI': 'fi', 'AT': 'de', 'CH': 'de', 'CN': 'zh', 'TW': 'zh', 'HK': 'zh', 'ID': 'id', 'TR': 'tr', 'CZ': 'cs', 'GR': 'el', 'BR': 'pt'}
LABEL_LANGS = 'en|fr|de|it|es|nl|ja|ko|pt|th|pl|sv|da|no|fi|zh|id|tr|cs|el|mul'
BAD_P31 = {'Q4167410', 'Q13406463', 'Q4167836', 'Q11266439', 'Q17524420'}  # disambiguation, list, category, template, aspect
ADMIN_P31 = {'Q6256', 'Q3624078', 'Q35657', 'Q515', 'Q1549591', 'Q5119', 'Q1093829', 'Q484170', 'Q15284', 'Q70208', 'Q62049', 'Q475050', 'Q1187580', 'Q123705', 'Q3957', 'Q1637706', 'Q2039348', 'Q42744322', 'Q747074', 'Q1050303', 'Q22865', 'Q1115575', 'Q7275', 'Q10864048', 'Q149621', 'Q4130', 'Q3184121', 'Q1763527', 'Q7270', 'Q16110', 'Q1500350', 'Q15642541', 'Q28575', 'Q1907114', 'Q3055118', 'Q60995', 'Q1006876', 'Q26830017', 'Q1221156', 'Q19953632', 'Q2989457', 'Q2177636', 'Q102496', 'Q10742', 'Q2755753', 'Q6465', 'Q22927291', 'Q15239622', 'Q1048835', 'Q3336843', 'Q179164', 'Q41060', 'Q12076836', 'Q13220204', 'Q3191695', 'Q1146429', 'Q9316670', 'Q1664720', 'Q1799794', 'Q2112335', 'Q1021645'}
ORG_KINDS = {'organization', 'multi_site'}
# Rejected by hand after reading every accepted match (Q-item is a different thing than the entry, or too uncertain).
MANUAL_REJECT = {
    'banff-national-park': 'Q6007840 is the improvement district, not the national park',
    'assemblee-nationale-public-attending-debates': 'Q740744 is the Paris metro station, not the chamber',
    'china-military-restricted-zones-photography-': 'Q7262427 is the term "mainland China", not a restricted-zone rule area',
    'legoland-california-resort': 'Q111393751 is the resort hotel, not the park',
    'emperor-qinshihuang-s-mausoleum-site-museum-': '1.9 km away and no description on the item: not confident',
    'allianz-stadium-sydney-football-stadium': 'Q1053447 is the demolished former stadium, not the 2022 Allianz Stadium',
    'balranald-shire-council-smart-glasses-and-re': 'Q751598 is the local government area, the entry is about the council',
}
_cache = {}
_last = [0.0]


def load_cache():
    global _cache
    if os.path.exists(CACHE):
        _cache = json.load(open(CACHE))


def save_cache():
    json.dump(_cache, open(CACHE, 'w'))


def api(params):
    key = urllib.parse.urlencode(sorted(params.items()))
    if key in _cache:
        return _cache[key]
    wait = 1.1 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    url = API + '?' + key + '&format=json&origin=*'
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
            _last[0] = time.time()
            with urllib.request.urlopen(req, timeout=40) as r:
                data = json.load(r)
            _cache[key] = data
            return data
        except Exception as ex:  # 429/5xx: back off, never hammer
            time.sleep(5 * (attempt + 1))
            err = ex
    raise err


def norm(s):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c)).casefold()
    s = s.replace('&', ' and ').replace('\u2019', "'")
    s = re.sub(r"[^\w]+", ' ', s)
    s = re.sub(r'^(the|le|la|les|el|de|het)\s+', '', s.strip())
    return re.sub(r'\s+', ' ', s).strip()


def hav(a, b, c, d):
    p = math.pi / 180
    x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742000 * math.asin(math.sqrt(x))


def clean_names(e):
    """Names to look up. Only mechanical cleaning of the registry's descriptive suffixes."""
    n = e['name'].strip()
    out = []

    def add(x):
        x = x.strip(' ,;:-\u2013\u2014')
        if len(x) >= 3 and x not in out:
            out.append(x)
    add(n)
    base = re.sub(r'\s*\([^)]*\)', '', n)
    add(base)
    for sep in (' \u2014 ', ' \u2013 ', ': ', ', '):
        if sep in base:
            add(base.split(sep)[0])
    # leading "(...)": none. Trailing descriptors specific to this registry.
    b2 = re.sub(r'\s+(public sidewalks|sidewalks and cycle tracks|sidewalks|premises|facilities|public rights-of-way)$', '', base, flags=re.I)
    add(b2)
    if e['kind'] == 'jurisdiction' or e['kind'] == 'local_government':
        pass
    # "X, City" -> X handled by comma split; "A and B" combined entries are never split (ambiguous).
    return out


def is_combined(e):
    n = e['name']
    return bool(re.search(r'\band\b|\+|/|&', re.sub(r'\([^)]*\)', '', n))) and e['kind'] not in ('jurisdiction',) and not re.search(r'(Tower|Square|Palace|Marina)', n) and ' and ' in n


def claims_ids(ent, prop):
    out = []
    for c in ent.get('claims', {}).get(prop, []):
        try:
            if c['mainsnak']['snaktype'] == 'value':
                out.append(c['mainsnak']['datavalue']['value'].get('id'))
        except Exception:
            pass
    return [x for x in out if x]


def claim_vals(ent, prop):
    out = []
    for c in ent.get('claims', {}).get(prop, []):
        try:
            if c['mainsnak']['snaktype'] == 'value':
                out.append(c['mainsnak']['datavalue']['value'])
        except Exception:
            pass
    return out


def coord(ent):
    v = claim_vals(ent, 'P625')
    return (v[0]['latitude'], v[0]['longitude']) if v else None


def names_of(ent):
    s = set()
    for l in ent.get('labels', {}).values():
        s.add(norm(l['value']))
    for al in ent.get('aliases', {}).values():
        for a in al:
            s.add(norm(a['value']))
    return s


def get_entities(ids, full=True):
    ids = [i for i in ids if i]
    res = {}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        p = {'action': 'wbgetentities', 'ids': '|'.join(chunk), 'props': 'labels|aliases|claims|descriptions' if full else 'claims', 'languages': LABEL_LANGS}
        d = api(p)
        for k, v in d.get('entities', {}).items():
            if 'missing' not in v:
                res[k] = v
                res[v.get('id', k)] = v
    return res


def country_iso(ent_cache, ent):
    """ISO codes of the countries an item is in (P17, P495, via P159's country)."""
    qs = set(claims_ids(ent, 'P17') + claims_ids(ent, 'P495'))
    isos = set()
    for v in claim_vals(ent, 'P297'):
        isos.add(v)
    need = [q for q in qs if q not in ent_cache]
    if need:
        ent_cache.update(get_entities(need, full=False))
    for q in qs:
        c = ent_cache.get(q)
        if c:
            for v in claim_vals(c, 'P297'):
                isos.add(v)
    return isos


def evaluate(e, qid, ent, ent_cache, names, tag):
    """Return (ok, reason)."""
    p31 = set(claims_ids(ent, 'P31'))
    if p31 & BAD_P31:
        return False, 'disambiguation/list/category'
    if not (names_of(ent) & {norm(x) for x in names}):
        return False, 'name'
    iso = country_iso(ent_cache, ent)
    cc = e['country']
    if cc == 'EU':
        if 'Q458' != qid:
            return False, 'eu'
        return True, 'EU itself'
    if cc not in iso:
        return False, 'country %s vs %s' % (cc, sorted(iso))
    kind = e['kind']
    L = e.get('location') or {}
    prec = L.get('precision')
    xy = coord(ent)
    if kind == 'jurisdiction' or kind == 'local_government' and e['scope'] == 'jurisdiction':
        if not (p31 & ADMIN_P31):
            return False, 'not an admin area (%s)' % sorted(p31)[:4]
        return True, 'admin area'
    if e['scope'] in ORG_KINDS or kind == 'local_government':
        if xy and L.get('lat') is not None and prec not in (None, 'none'):
            d = hav(L['lat'], L['lng'], xy[0], xy[1])
            if d > 25000:
                return False, 'org coord %.0f km' % (d / 1000)
        return True, 'organisation: exact name + country'
    if xy is None:
        return False, 'no coordinates on Wikidata'
    if L.get('lat') is None:
        return False, 'entry has no coordinates'
    d = hav(L['lat'], L['lng'], xy[0], xy[1])
    if prec in ('landmark', 'official_coordinates', 'point', 'geocoded'):
        lim = 5000 if kind == 'park' else 2000
    else:
        lim = 25000
    if d > lim:
        return False, 'coords %.1f km > %d km' % (d / 1000, lim // 1000)
    return True, 'coords %.2f km' % (d / 1000)


def main():
    apply = '--apply' in sys.argv or '--apply-only' in sys.argv
    load_cache()
    seed = json.load(open(SEED))
    entries = seed['entries']
    cand = [e for e in entries if e['kind'] not in SKIP_KINDS and not e.get('temporary') and e.get('status') != 'expired']
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    if only:
        cand = [e for e in cand if e['id'] in only]
    ent_cache = {}
    report = {'accepted': {}, 'skipped': {}}
    if '--apply-only' in sys.argv:
        report = json.load(open(REPORT))
        cand = []
    for n, e in enumerate(cand):
        if e.get('wikidata'):
            report['accepted'][e['id']] = {'qid': e['wikidata'], 'why': 'already set'}
            continue
        names = clean_names(e)
        if is_combined(e):
            report['skipped'][e['id']] = 'entry covers several places'
            continue
        qids = []
        langs = ['en'] + ([LANG[e['country']]] if e['country'] in LANG else [])
        for nm in names[:3]:
            for lg in langs:
                d = api({'action': 'wbsearchentities', 'search': nm, 'language': lg, 'uselang': lg, 'type': 'item', 'limit': '8'})
                for s in d.get('search', []):
                    if s['id'] not in qids:
                        qids.append(s['id'])
        qids = qids[:24]
        if not qids:
            report['skipped'][e['id']] = 'no search hit'
            continue
        ents = get_entities(qids)
        passed, why_not = [], []
        for q in qids:
            ent = ents.get(q)
            if not ent:
                continue
            real = ent.get('id', q)
            ok, why = evaluate(e, real, ent, ent_cache, names, 'x')
            if ok:
                if real not in [p[0] for p in passed]:
                    passed.append((real, why))
            else:
                why_not.append(why)
        if len(passed) == 1:
            report['accepted'][e['id']] = {'qid': passed[0][0], 'why': passed[0][1], 'name': e['name']}
        elif len(passed) > 1:
            report['skipped'][e['id']] = 'ambiguous: ' + ', '.join(p[0] for p in passed)
        else:
            top = sorted(set(why_not))[:3]
            report['skipped'][e['id']] = 'no confident match (' + '; '.join(top) + ')'
        if n % 25 == 0:
            save_cache()
            print(n, len(cand), len(report['accepted']), file=sys.stderr, flush=True)
    save_cache()
    for k, why in MANUAL_REJECT.items():
        ids = [i for i in report['accepted'] if i.startswith(k)]
        for i in ids:
            report['accepted'].pop(i)
            report['skipped'][i] = 'rejected on review: ' + why
    json.dump(report, open(REPORT, 'w'), indent=1, ensure_ascii=False)
    print('accepted', len(report['accepted']), 'skipped', len(report['skipped']))
    if apply:
        acc = {k: v['qid'] for k, v in report['accepted'].items()}
        for e in entries:
            if e['id'] in acc and re.fullmatch(r'Q[1-9]\d*', acc[e['id']]):
                e['wikidata'] = acc[e['id']]
        open(SEED, 'w').write(json.dumps(seed, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
