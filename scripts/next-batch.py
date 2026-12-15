#!/usr/bin/env python3
"""Print the next articles to draft.

Order: the 26 fixed first articles (by Draft Order), then remaining P0, then P1, then P2;
inside a priority by Index Position. An unfinished prerequisite is always placed ahead of
the article that needs it. An article counts as done when a file in src/content/docs has
its THG ID in the front matter.

Usage: python3 scripts/next-batch.py [N]   (default 5)
"""
import csv, glob, re, sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rows = list(csv.DictReader(open('sources/article-index.csv', encoding='utf-8-sig')))
by_title = {r['Title']: r for r in rows}
done = set()
for p in glob.glob('src/content/docs/*/*.md'):
    m = re.search(r'^id: "(THG-\d{4})"', open(p, encoding='utf-8').read(), re.M)
    if m:
        done.add(m.group(1))

def key(r):
    first = r['Draft Order'].strip()
    if first.isdigit():
        return (0, int(first), 0)
    return (1 + int(r['Priority'][1]), 0, int(r['Index Position']))

queue, seen = [], set()
def add(r, stack=()):
    if r['Article ID'] in done or r['Article ID'] in seen or r['Article ID'] in stack:
        return
    for t in [x.strip() for x in r['Prerequisite Articles'].split('|') if x.strip()]:
        if t in by_title:
            add(by_title[t], stack + (r['Article ID'],))
        else:
            print(f'WARNING: prerequisite title not in index: {t!r} (for {r["Title"]})', file=sys.stderr)
    seen.add(r['Article ID'])
    queue.append(r)

for r in sorted(rows, key=key):
    add(r)
    if len(queue) >= N:
        break

FOLDER = {
    'Biblical Studies': 'biblical-studies',
    'Theology & Doctrine': 'systematic-theology (or apologetics-and-philosophy for apologetics, natural theology, faith and reason, problem of evil, philosophy of religion topics)',
    'Church History': 'church-history',
    'Key Figures': 'historical-figures-and-councils',
    'Denominations & Traditions': 'denominations-and-traditions',
}
print(f'{len(done)} articles done, {len(rows) - len(done)} to go. Next {N}:')
for r in queue[:N]:
    print(f"\n{r['Article ID']}  {r['Title']}")
    print(f"  priority: {r['Priority']}   category: {r['Category']} / {r['Subcategory']}")
    print(f"  folder: {FOLDER[r['Category']]}")
    print(f"  prerequisites: {r['Prerequisite Articles'] or '-'}")
    print(f"  related: {r['Related Articles'] or '-'}")
