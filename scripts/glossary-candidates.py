#!/usr/bin/env python3
"""List terms that appear in several articles but have no Glossary entry (no model effort needed).

  python3 scripts/glossary-candidates.py [min_articles]     default 2

It is a rough list: read it, pick the real technical terms, and write a short definition for each in your
own words in src/data/glossary.json (see RUNBOOK step 3c). Ignore names of people, places and book titles.
"""
import re, glob, json, sys, collections
MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 2
gl = json.load(open('src/data/glossary.json', encoding='utf-8'))
have = set()
for e in gl:
    have.add(e['term'].lower())
    for m in e.get('match', []) or []: have.add(m.lower())
docs = {}
for f in glob.glob('src/content/docs/*/*.md'):
    if f.endswith('/index.md'): continue
    t = open(f, encoding='utf-8').read()
    body = re.split(r'\n## (?:Key Scripture References|Related Articles|Selected Bibliography)', t.split('\n---\n', 1)[-1])[0]
    body = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', body)
    body = re.sub(r'^>.*$|^\[\^.*$', '', body, flags=re.M)
    docs[f] = body
cnt = collections.defaultdict(set)
pats = [r'\*([A-Za-z\u00C0-\u024F\' -]{4,40})\*',                       # italic terms
        r'\b([A-Z][a-z]+(?:ism|ology|ianism|ation|ity)s?)\b',            # Capitalised -isms and -ologies
        r'\b([a-z]{5,}(?:ism|ology|ianism))\b']                           # lower-case -isms and -ologies
for f, b in docs.items():
    for p in pats:
        for m in re.finditer(p, b):
            w = m.group(1).strip()
            if len(w) < 5 or w.lower() in have or w.lower().rstrip('s') in have: continue
            cnt[w.lower()].add(f)
rows = sorted(((len(v), k) for k, v in cnt.items() if len(v) >= MIN), reverse=True)
print(f'{len(rows)} candidates in at least {MIN} articles:')
print('; '.join(f'{k} ({n})' for n, k in rows[:120]))
