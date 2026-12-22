#!/usr/bin/env python3
"""Mechanical self-audit for Theographia articles (standard v1.3).

Usage:
  python3 scripts/audit-articles.py [--verses verses.json] FILE [FILE ...]

verses.json maps a reference label as written in the article, e.g. "John 3:16" or
"1 Corinthians 15:3-5", to the exact BSB text the Bible connector returned. Every
quote block in an article ("> text", blank ">" line, "> Ref (BSB)") is compared
with it. Missing references are listed so you can fetch them and re-run.

Checks: front matter title/ID against sources/article-index.csv; no H1; the seven
sections in order; quotes; internal links resolve and are not self-links; plain-text
Related Articles titles exist in the index; sentences that point to "the article on X"
without a link. Exit code 1 if any problem is found.
"""
import csv, glob, json, os, re, sys

args = sys.argv[1:]
verses = {}
if '--verses' in args:
    i = args.index('--verses')
    verses = json.load(open(args[i + 1], encoding='utf-8'))
    del args[i:i + 2]
files = args
rows = list(csv.DictReader(open('sources/article-index.csv', encoding='utf-8-sig')))
by_id = {r['Article ID']: r for r in rows}
titles = {r['Title'] for r in rows}
norm = lambda s: re.sub(r'\s+', ' ', s).strip()

slugs = set()
for p in glob.glob('src/content/docs/**/*.md', recursive=True):
    rel = os.path.relpath(p, 'src/content/docs')[:-3]
    slugs.add('/' + rel.replace('/index', '') + '/')

SECTIONS_TAIL = ['Historical Context', 'Key Scripture References', 'Where Things Stand', 'Related Articles', 'Selected Bibliography']
problems, missing = 0, set()
for f in files:
    s = open(f, encoding='utf-8').read()
    me = '/' + os.path.relpath(f, 'src/content/docs')[:-3] + '/'
    print('==', f)
    m = re.match(r'---\ntitle: (.*)\ndescription: (.*)\nid: "(THG-\d{4})"\n---\n', s)
    if not m:
        print('  FRONT MATTER not in the form title / description / id'); problems += 1; continue
    title, aid = m.group(1).strip().strip('"'), m.group(3)
    if aid not in by_id or by_id[aid]['Title'] != title:
        print(f'  FRONT MATTER MISMATCH: {title!r} / {aid} vs index {by_id.get(aid, {}).get("Title")!r}'); problems += 1
    heads = re.findall(r'^## (.*)$', s, re.M)
    if len(heads) != 7 or heads[0] != 'Quick Summary' or heads[2:] != SECTIONS_TAIL:
        print('  SECTION ORDER PROBLEM:', heads); problems += 1
    if any(l.startswith('# ') for l in s.splitlines()):
        print('  H1 in body'); problems += 1
    import os as _os
    _imgs = json.load(open('src/data/article-images.json'))
    if aid not in _imgs or not _os.path.exists('public/images/articles/' + _imgs[aid]['file']):
        print('  NO PICTURE (required): add one with scripts/add-article-images.py'); problems += 1
    n = 0
    for block in re.findall(r'((?:^[ ]*>.*\n)+)', s, re.M):
        lines = [re.sub(r'^\s*>\s?', '', l) for l in block.strip('\n').split('\n')]
        text = norm(' '.join(l for l in lines if l.strip()))
        q = re.search(r'(.+?)\s+((?:[1-3] )?[A-Z][A-Za-z]+(?: of [A-Z][a-z]+)? \d+:\d+(?:-\d+)?) \(BSB\)$', text)
        if not q:
            print('  UNLABELED QUOTE:', text[:70]); problems += 1; continue
        quote, ref = q.group(1), q.group(2)
        if ref not in verses:
            missing.add(ref)
        elif norm(verses[ref]) != norm(quote):
            print(f'  QUOTE MISMATCH {ref}\n    article: {norm(quote)}\n    BSB:     {norm(verses[ref])}'); problems += 1
        else:
            n += 1
    print(f'  {n} quotes match')
    for link in re.findall(r'\]\((/[^)]+)\)', s):
        if link not in slugs:
            print('  BROKEN LINK', link); problems += 1
        elif link == me:
            print('  SELF LINK', link); problems += 1
    rel = s.split('## Related Articles', 1)[1].split('## Selected Bibliography', 1)[0]
    for item in re.findall(r'^- (.+)$', rel, re.M):
        plain = re.sub(r'^\[(.*)\]\(.*\)$', r'\1', item.strip())
        if plain not in titles:
            print(f'  RELATED TITLE NOT IN INDEX: {plain!r}'); problems += 1
    body = s.split('## Key Scripture References', 1)[0]
    for sent in re.findall(r'[^.]*\barticles? on [^.]*\.', body):
        tail = sent.split('article', 1)[1]
        if '[' not in tail and 'planned' not in sent and 'will ' not in sent:
            print('  WARNING (not counted): "article on" without a link; link it if the page exists, say "planned" if not:', norm(sent)[:100])

if missing:
    print('\nNo verse text supplied for:', ', '.join(sorted(missing)))
    print('Fetch each with the Bible connector (BSB), add to verses.json, and re-run.')
    problems += len(missing)
print('\nPROBLEMS:', problems)
sys.exit(1 if problems else 0)
