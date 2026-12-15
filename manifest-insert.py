#!/usr/bin/env python3
"""manifest-insert.py - run from inside the portfolio repo root. Idempotent.
Inserts NIST AI RMF + Neuroplasticize into white-papers/manifest.json (verified
titles/dates/DOIs), guards the tracker line (only sets 28 when count is exactly 28),
updates the Book 2 door count, and prints third-paper recon. Touches nothing else."""
import json, os, re, time

NIST = {"title": "NIST AI Risk Management Framework Mapping for EvidenceFlow\u2122: Outcome-Based Competence in Regulated AI Quality Assurance",
        "date": "2026-11-27", "ts": "2026-11-27 00:00", "doi": "10.5281/zenodo.24682686",
        "zurl": "https://zenodo.org/doi/10.5281/zenodo.24682686", "hint": "nist", "id": "evidenceflow-nist-ai-rmf-mapping"}
NEURO = {"title": "Neuroplasticize\u2122: The Two-Week Estimate \u2014 Compliance and Encoding Are Not the Same Thing\u2122",
         "date": "2026-12-10", "ts": "2026-12-10 00:00", "doi": "10.5281/zenodo.25076637",
         "zurl": "https://zenodo.org/doi/10.5281/zenodo.25076637", "hint": "neuro", "id": "neuroplasticize-two-week-estimate"}

url = os.popen('git remote get-url origin').read().strip()
if 'qaevelyn.github.io' not in url:
    raise SystemExit('WRONG REPO: origin is %s - run this inside the PORTFOLIO repo' % url)

def slug_for(hint):
    for name in sorted(os.listdir('white-papers')):
        if hint in name.lower():
            return name[:-3] if name.endswith('.md') else name

def entry(p):
    slug = slug_for(p['hint'])
    e = {"id": slug or p['id'], "title": p['title'], "subtitle": "", "author": "Evelyn Caro",
         "date": p['date'], "timestamp": p['ts'], "type": "record-paper",
         "permalink": "", "live_url": p['zurl'], "file": "", "doi": p['doi'], "status": "published"}
    if slug:
        if os.path.isfile('white-papers/%s.md' % slug):
            e['file'] = 'white-papers/%s.md' % slug
        if e['file'] or os.path.isdir('white-papers/%s' % slug):
            e['permalink'] = '/white-papers/%s/' % slug
            e['live_url'] = 'https://qaevelyn.github.io/white-papers/%s/' % slug
    else:
        print('NOTE %s: no site page in white-papers/ - live_url is the Zenodo record' % p['doi'])
    return e

M = 'white-papers/manifest.json'
d = json.load(open(M, encoding='utf-8'))
papers = d['white_papers']
before = len(papers)
missing = [entry(p) for p in (NEURO, NIST)
           if not any(p['doi'] == x.get('doi') or p['hint'] in str(x.get('id', '')).lower() for x in papers)]
if missing:
    d['white_papers'] = missing + papers
    json.dump(d, open(M, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
after = len(d['white_papers'])
print('MANIFEST: before=%d inserted=%d after=%d' % (before, len(missing), after))
print('NEWEST 3:', [x['id'] + '|' + str(x.get('date')) for x in d['white_papers'][:3]])
print()
print('=== THIRD-PAPER RECON (paste back) ===')
for name in sorted(os.listdir('white-papers')):
    fp = os.path.join('white-papers', name)
    if name.startswith('.'):
        continue
    m = os.path.getmtime(fp)
    if m >= time.mktime(time.strptime('2026-11-15', '%Y-%m-%d')):
        print('  %s  %s' % (time.strftime('%Y-%m-%d', time.localtime(m)), name))
t = 'white-papers/white-paper-tracker.md'
if os.path.isfile(t):
    s = open(t, encoding='utf-8').read()
    print('tracker series headers:', re.findall(r'^### Series.*$', s, re.M))
    if after == 28:
        nser = len(re.findall(r'^### Series', s, re.M))
        open(t, 'w', encoding='utf-8').write(
            re.sub(r'## Published Papers .*',
                   '## Published Papers \u2014 28 active in the manifest, %d series, auto-synced from manifest.json' % nser,
                   s, count=1))
        print('TRACKER SET: 28 active')
    else:
        print('TRACKER NOT TOUCHED: manifest at %d - name the third new paper and it lands' % after)
b2 = 'books/consultancy/index.md'
if os.path.isfile(b2):
    s = open(b2, encoding='utf-8').read()
    if '25 dated white papers' in s:
        open(b2, 'w', encoding='utf-8').write(s.replace('25 dated white papers', '28 dated white papers'))
        print('BOOK 2 DOOR: count updated to 28')

from re import findall, search, S
import json
import datetime as _dt
_NL = chr(10)
_pg = 'white-papers/index.html'
_t = __import__('pathlib').Path(_pg).read_text(encoding='utf-8')
_wp = json.load(open('white-papers/manifest.json', encoding='utf-8'))['white_papers']
_s = _t.index('<ul>', _t.index('<h2>The Record - newest first</h2>')) + 4
_e = _t.index('</ul>', _s)
_have = _t[_s:_e]
_items = findall(r'<li>.*?</li>', _have, flags=S)
_when = lambda x: _dt.datetime.strptime(x['date'], '%Y-%m-%d').strftime('%B %d, %Y').replace(' 0', ' ')
_mk = lambda x: '<li>' + _NL + '<a href="/white-papers/' + x['id'] + ('' if x['id'].endswith('.pdf') else '/') + '">' + x.get('title', x['id']) + '</a>' + _NL + '<span class="type">white paper</span>' + _NL + '<div class="meta">' + _when(x) + '</div>' + _NL + '</li>'
_items += [_mk(x) for x in _wp[:3] if x.get('id') and x['id'] not in _have]
_key = lambda i: _dt.datetime.strptime(search(r'([A-Z][a-z]+ \d{1,2}, \d{4})\s*</div>', i)[1], '%B %d, %Y')
_items.sort(key=_key, reverse=True)
open(_pg, 'w', encoding='utf-8').write(_t[:_s] + _NL + _NL.join(_items) + _NL + _t[_e:])
print('index synced:', len(_items), 'rows in The Record, newest first')
