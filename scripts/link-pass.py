#!/usr/bin/env python3
"""First-mention link pass for Theographia (no model effort needed).

  python3 scripts/link-pass.py            show what would be linked
  python3 scripts/link-pass.py --apply    write the links

In every article, the first plain mention of another live article's title (or its title without the
parenthesis), or of a phrase listed in src/data/link-aliases.json, becomes a link, unless that article
already links to the target. Skipped: headings, quotations and BSB lines, tables, notes, italics, existing
links, the Key Scripture References / Related Articles / Selected Bibliography sections, division index pages,
very common single words, and look-alikes (Society of Jesus, Martin Luther King, and so on).
Safe to rerun: it only adds a link where the target is not yet linked in that article.
"""
import re, glob, json, sys
APPLY = '--apply' in sys.argv
ALIASES = json.load(open('src/data/link-aliases.json', encoding='utf-8'))  # {"Phrase": "/division/slug/"}
GENERIC = {'Revelation','Creation','Providence','Sin','Grace','Salvation','Election','Covenant','Justification',
           'Atonement','Incarnation','Sacraments','Poetry','Prophets','Pentateuch','Acts'}
BAD_AFTER = r'\s+(?:King|Jr|Sr\b|Wesley|Mack|VI|III|II|IV|the Great|Kuhn|Tillich|Bunyan|ben Sira|Barabbas|Justus|Christ|the Son of Sirach)'
BAD_BEFORE = r'(?:Saint|St\.?|Pope|Martin|John|Society of|Wisdom of|Christ|Lord|Church of|Father|Brother)\s+$'
arts = {}
for f in glob.glob('src/content/docs/*/*.md'):
    if f.endswith('/index.md'): continue
    t = open(f, encoding='utf-8').read()
    m = re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)
    d, s = f.split('/')[-2], f.split('/')[-1][:-3]
    arts[f] = dict(title=m.group(1), url=f'/{d}/{s}/', text=t)
targets = []  # (phrase, url, source_file)
for f, a in arts.items():
    t = a['title']; short = re.sub(r'\s*\(.*?\)', '', t).strip()
    for nm in dict.fromkeys([t, short]):
        if len(nm) >= 6 and nm not in GENERIC: targets.append((nm, a['url']))
for ph, url in ALIASES.items(): targets.append((ph, url))
targets.sort(key=lambda x: -len(x[0]))
live = {a['url'] for a in arts.values()}
total = 0; changed = 0
for f, a in sorted(arts.items()):
    if not a['text'].startswith('---'): continue
    t = a['text']; head, body_all = t.split('\n---\n', 1)
    m = re.search(r'\n## (Key Scripture References|Related Articles|Selected Bibliography)', body_all)
    cut = m.start() if m else len(body_all)
    body, rest = body_all[:cut], body_all[cut:]
    n = 0; done_urls = set()
    for ph, url in targets:
        if url == a['url'] or url not in live or url in done_urls or url in t or url in body: continue
        new = []; done = False
        for ln in body.split('\n'):
            if done or ln.startswith(('#','>','|','[^','<')) or not ln.strip() or '(BSB)' in ln:
                new.append(ln); continue
            spans = [(x.start(), x.end()) for x in re.finditer(r'\[[^\]]*\]\([^)]*\)|\[\^[^\]]+\]|`[^`]*`|<[^>]+>|\*[^*]+\*', ln)]
            for x in re.finditer(r'(?<![\w\[/\-*"“])' + re.escape(ph) + r'(?![\w\]\-*(\'’])', ln):
                if any(s <= x.start() < e for s, e in spans): continue
                pre = ln[:x.start()]
                if (pre.count('"') + pre.count('“') - pre.count('”')) % 2 == 1: continue
                if re.match(BAD_AFTER, ln[x.end():]) or re.search(BAD_BEFORE, pre): continue
                ln = pre + f'[{x.group(0)}]({url})' + ln[x.end():]
                done = True; n += 1; done_urls.add(url); break
            new.append(ln)
        body = '\n'.join(new)
    if n:
        total += n; changed += 1
        if APPLY: open(f, 'w', encoding='utf-8').write(head + '\n---\n' + body + rest)
print(('Linked ' if APPLY else 'Would link ') + f'{total} first mentions in {changed} articles')
