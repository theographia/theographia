#!/usr/bin/env python3
"""Count the glossary terms that get a pop-up in each article (no model effort needed).

  python3 scripts/glossary-coverage.py            terms per article, fewest first
  python3 scripts/glossary-coverage.py TERM       where a term appears, in context, to check its sense
"""
import glob, json, re, statistics, sys
ENTRIES = [e for e in json.load(open('src/data/glossary.json', encoding='utf-8')) if e.get('hover') is not False]
SKIP = re.compile(r'^\s*[#>|].*$|\[\^[^\]]+\]', re.M)


def finder(case):
    """One pattern for all terms, longest first, as in GlossaryHover.astro."""
    words = {}
    for e in ENTRIES:
        if bool(e.get('cs')) != case: continue
        for f in e.get('match') or [e['term'], e['term'] + 's', e['term'] + 'es']: words[f if case else f.lower()] = e['term']
        for f in e.get('skip') or []: words[f if case else f.lower()] = None
    pattern = '|'.join(re.escape(w) for w in sorted(words, key=len, reverse=True))
    return re.compile(r'(?<!\w)(?:' + pattern + r')(?!\w)', 0 if case else re.I), words


FINDERS = [(finder(False), False), (finder(True), True)]
want = sys.argv[1] if len(sys.argv) > 1 else None
counts = {}
for f in sorted(glob.glob('src/content/docs/*/*.md')):
    if f.endswith('/index.md'): continue
    body = re.split(r'\n## Key Scripture', open(f, encoding='utf-8').read().split('\n---\n', 1)[1])[0]
    body = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', SKIP.sub(' ', body))
    seen = set()
    for (pattern, words), case in FINDERS:
        for m in pattern.finditer(body):
            term = words.get(m[0] if case else m[0].lower())
            if not term or term in seen: continue
            seen.add(term)
            if term == want: print(f"{f.split('/')[-1]}: ...{body[max(0, m.start() - 50):m.start()]}[{m[0]}]{body[m.end():m.end() + 40]}".replace('\n', ' '))
    counts[f.split('/')[-1][:-3]] = len(seen)
if not want:
    for name, n in sorted(counts.items(), key=lambda x: x[1]): print(f'{n:4}  {name}')
    print(f'{len(ENTRIES)} terms with pop-ups; median {statistics.median(counts.values())} per article')
