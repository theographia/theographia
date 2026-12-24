#!/usr/bin/env python3
"""List the dates in the articles that need a look. It cannot tell whether a date is true: that takes reading a source.

  python3 scripts/date-check.py              dates with no footnote in their paragraph, and not dated with one elsewhere in the article
  python3 scripts/date-check.py --compare    names given with different years in brackets in different places
"""
import collections, glob, re, sys
YEAR = re.compile(r'(?<!\d)(?:\d{4}|[1-9]\d{2})(?!\d)')
REFS = re.compile(r'\((?:1700|325|451|431|381|1054)[^)]*\)\.?$|Psalms? \d+(?:-\d+)?')
LINK = re.compile(r'\[([^\]^]+)\]\((?:[^()]|\([^)]*\))*\)')
bare, names = [], collections.defaultdict(lambda: collections.defaultdict(set))
for f in sorted(glob.glob('src/content/docs/*/*.md')):
    if f.endswith('/index.md'): continue
    name = f.split('/')[-1][:-3]
    body = open(f, encoding='utf-8').read().split('\n---\n', 1)[1].split('## Related Articles')[0].split('## Selected Bibliography')[0]
    body = LINK.sub(r'\1', body).replace('*', '')
    noted, waiting = set(), []
    for par in body.split('\n'):
        if not par.strip() or par[0] in '>#': continue
        parts = re.split(r'((?:\[\^[^\]]+\])+)', par)          # text, note, text, note, ... , last text
        for text in parts[0:-1:2]: noted |= set(YEAR.findall(text))
        waiting.append(parts[-1])
        for m in re.finditer(r"([A-Z][\w'’-]+(?: (?:of |the |de |von )?[A-Z][\w'’-]+){1,3}) \((?:c\. |about |died |born )?(\d{3,4}(?:\s?[-–]\s?\d{2,4})?)\)", par):
            names[m[1]][m[2].replace('–', '-')].add(name)
    for text in waiting:
        for s in re.split(r'(?<=[.!?]) (?=[A-Z"“])', REFS.sub('', text)):
            years = set(YEAR.findall(s)) - noted
            if years: bare.append((name, sorted(years), s.strip()[:160]))
if '--compare' in sys.argv:
    for n, v in sorted(names.items()):
        if len(v) > 1: print(n, {y: sorted(a)[:4] for y, a in v.items()})
else:
    for b in bare: print(*b, sep=' | ')
    print(len(bare), 'sentences with a date that has no footnote anywhere in the article')
