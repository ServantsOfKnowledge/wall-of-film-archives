"""Build data/world-filmarchives.json: every film archive, cinémathèque, film museum and audiovisual archive on Wikidata
with a location, plus every member of FIAF (International Federation of Film Archives).

    python3 tools/world_filmarchives.py [out]

Roots are looked up by their English label at run time (the class with the most items wins), so a wrong
hard-coded Q-id can't silently empty the map. Every subclass of a root is included. An archive with no point of its
own takes the point of its headquarters, building or town (P159, P276, P131), which is good enough for a world map.
Wikidata is CC0. Runs weekly in GitHub Actions (.github/workflows/world-filmarchives.yml); the sandbox this was
written in could not reach Wikidata, so the first run there is the first real test.
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date

# Closed, or no longer a place you can visit, though Wikidata does not say so yet. Same list in all the walls.
CLOSED = {'Q7433553',    # Science Gallery Dublin, closed 2022
          'Q124618436'}  # Science Gallery Atlanta, now pop-ups only, no gallery

UA = {'User-Agent': 'wall-of-film-archives-data/1.0 (open data project)', 'Accept': 'application/sparql-results+json'}
# English label of each root class -> the kind its subclasses default to. Order matters: a class under two roots takes the first.
ROOTS = [('cinematheque', 'cinematheque'), ('film museum', 'museum'), ('audiovisual archive', 'av'), ('sound archive', 'av'),
         ('television archive', 'av'), ('film archive', 'archive'), ('film library', 'archive')]
FIAF = 'International Federation of Film Archives'
# A class's own label beats its root's default.
KINDS = [('cinematheque', r'cin[ée]math[èe]que|cinemateca|cineteca|kinemathek|filmoteca'),
         ('museum', r'museum'),
         ('av', r'audiovisual|sound|television|broadcast|radio|phonogram'),
         ('restoration', r'foundation|restor|heritage|preservation'),
         ('institute', r'institute|school|academy|universit|research'),
         ('archive', r'archive|library')]
LABELS = 'SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,it,pt,ru,ja,zh,hi". }'
# Own point first; else headquarters, building or town. One point per item is picked in add().
POINT = '{ ?a wdt:P625 ?coord } UNION { FILTER NOT EXISTS { ?a wdt:P625 [] } ?a wdt:P159|wdt:P276|wdt:P131 ?p . ?p wdt:P625 ?coord }'


def sparql(query, tries=6):
    for attempt in range(tries):
        try:
            body = urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': query}).encode(), UA), timeout=120).read()
            return json.loads(body)['results']['bindings']
        except urllib.error.HTTPError as error:
            if error.code in (400, 500):  # 500 is usually a query timeout: the caller splits the batch
                raise
            print('retry', error, file=sys.stderr)
        except Exception as error:  # 429s, resets and client timeouts: back off
            print('retry', error, file=sys.stderr)
        time.sleep(10 * (attempt + 1))
    raise SystemExit('Wikidata did not answer')


def qid(uri):
    return uri.rsplit('/', 1)[1]


def kind_of(label, default):
    for kind, pattern in KINDS:
        if re.search(pattern, label or '', re.I):
            return kind
    return default


def by_label(labels):
    """English label -> Q-id of the item with that label that has the most instances (classes) or links."""
    values = ' '.join(f'"{label}"@en' for label in labels)
    found = {}
    for b in sparql(f'SELECT ?c ?l (COUNT(?a) AS ?n) WHERE {{ VALUES ?l {{ {values} }} ?c rdfs:label ?l . OPTIONAL {{ ?a wdt:P31|wdt:P463 ?c }} }} GROUP BY ?c ?l'):
        label, n = b['l']['value'], int(b['n']['value'])
        if n > found.get(label, ('', -1))[1]:
            found[label] = (qid(b['c']['value']), n)
    print('found', found, file=sys.stderr)
    return {label: q for label, (q, _) in found.items()}


def add(rows, kind, seen):
    """kind: a fixed kind, or a dict class -> kind looked up through ?c."""
    for b in rows:
        point = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', b['coord']['value'])
        key = qid(b['a']['value'])
        name = b.get('aLabel', {}).get('value', key)
        if not point or key in seen or key in CLOSED or re.fullmatch(r'Q\d+', name):
            continue
        k = kind.get(qid(b['c']['value']), 'archive') if isinstance(kind, dict) else kind_of(b.get('cLabel', {}).get('value', ''), 'archive')
        # 3 decimals is about 100 m, plenty for a world map, and keeps the file small.
        seen[key] = [name, round(float(point[2]), 3), round(float(point[1]), 3), b.get('countryLabel', {}).get('value', ''), key, k]


def fetch(batch, classes, seen):
    """One query for a batch of classes; on a server timeout, split the batch in two and try each half."""
    try:
        rows = sparql(f'''SELECT ?a ?aLabel ?c ?coord ?countryLabel WHERE {{ VALUES ?c {{ {' '.join('wd:' + c for c in batch)} }}
          ?a wdt:P31 ?c . {POINT} FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }} {LABELS} }}''')
    except urllib.error.HTTPError:
        if len(batch) == 1:
            print('gave up on', batch[0], file=sys.stderr); return
        half = len(batch) // 2
        fetch(batch[:half], classes, seen); fetch(batch[half:], classes, seen); return
    add(rows, classes, seen)
    time.sleep(0.5)


def main(out):
    top = by_label([label for label, _ in ROOTS] + [FIAF])
    assert 'film archive' in top, top
    classes = {}
    for label, default in ROOTS:
        if label not in top:
            continue
        for b in sparql(f'SELECT ?c ?cLabel WHERE {{ ?c wdt:P279* wd:{top[label]} . SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}'):
            c = qid(b['c']['value'])
            if c not in classes:
                classes[c] = default if c == top[label] else kind_of(b.get('cLabel', {}).get('value', ''), default)
    seen = {}
    # Specific classes first, so a place that is both "cinematheque" and "film archive" gets the more useful kind.
    roots = {top[label] for label, _ in ROOTS if label in top}
    rest = [c for c in classes if c not in roots]
    for i in range(0, len(rest), 40):
        fetch(rest[i:i + 40], classes, seen)
    for q in roots:
        fetch([q], classes, seen)
    if FIAF in top:  # FIAF members that Wikidata files under some other class (a museum, a national library, a foundation)
        add(sparql(f'''SELECT ?a ?aLabel ?c ?cLabel ?coord ?countryLabel WHERE {{ ?a wdt:P463 wd:{top[FIAF]} . OPTIONAL {{ ?a wdt:P31 ?c }} {POINT}
          FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }} {LABELS} }}'''), None, seen)
    assert len(seen) > 150, f'only {len(seen)} archives: refusing to overwrite'
    counts = {}
    for row in seen.values():
        counts[row[5]] = counts.get(row[5], 0) + 1
    json.dump({'source': 'Wikidata (CC0)', 'retrieved': date.today().isoformat(), 'count': len(seen), 'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind'],
               'filmarchives': sorted(seen.values())}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(seen), 'archives from', len(classes), 'classes', counts)


if __name__ == '__main__':
    assert [kind_of(x, 'archive') for x in ('cinémathèque', 'film museum', 'sound archive', 'film heritage foundation', 'film institute', 'national library', 'thing')] == \
        ['cinematheque', 'museum', 'av', 'restoration', 'institute', 'archive', 'archive']
    main(sys.argv[1] if len(sys.argv) > 1 else 'data/world-filmarchives.json')
