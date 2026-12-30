#!/usr/bin/env python3
"""First-mention link pass for Theographia (no model effort needed).

  python3 scripts/link-pass.py            show what would be linked
  python3 scripts/link-pass.py --apply    write the links

In every article, the first plain mention of another live article's title (or its title without the
parenthesis), or of a phrase listed in src/data/link-aliases.json, becomes a link, unless that article
already links to the target. Skipped: headings, quotations and BSB lines, tables, notes, italics, existing
links, the Key Scripture References / Related Articles / Selected Bibliography sections, division index pages,
very common single words, and look-alikes (Society of Jesus, Martin Luther King, and so on).
A sentence that points to an article by its title ("See X", "the article on X") always gets its link.
Safe to rerun: it only adds a link where the target is not yet linked in that article.
"""
import re, glob, json, sys
APPLY = '--apply' in sys.argv
ALIASES = json.load(open('src/data/link-aliases.json', encoding='utf-8'))  # {"Phrase": "/division/slug/"}
GENERIC = {'Revelation','Creation','Providence','Sin','Grace','Salvation','Election','Covenant','Justification',
           'Atonement','Incarnation','Sacraments','Poetry','Prophets','Pentateuch','Acts',
           'Nicene Creed'}  # in most sentences this means the longer creed used in worship; see link-aliases.json
BAD_AFTER = r'\s+(?:King|Jr|Sr\b|Wesley|Mack|VI|III|II|IV|the Great|Kuhn|Tillich|Sabatier|Bunyan|ben Sira|Barabbas|Justus|the Son of Sirach)'
BAD_BEFORE = r'(?:Saint|St\.?|Pope|Martin|John|Society of|Wisdom of|Christ|Lord|Church of|Father|Brother)\s+$'
arts = {}
for f in glob.glob('src/content/docs/*/*.md'):
    if f.endswith('/index.md'): continue
    t = open(f, encoding='utf-8').read()
    m = re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)
    d, s = f.split('/')[-2], f.split('/')[-1][:-3]
    arts[f] = dict(title=m.group(1), url=f'/{d}/{s}/', text=t)
targets = {}  # url -> list of (phrase, skip_after_regex)
for f, a in arts.items():
    t = a['title']; short = re.sub(r'\s*\(.*?\)', '', t).strip()
    for nm in dict.fromkeys([t, short]):
        if len(nm) >= 6 and nm not in GENERIC: targets.setdefault(a['url'], []).append((nm, None, None))
for ph, v in ALIASES.items():
    url, skip, skipb = (v, None, None) if isinstance(v, str) else (v[0], v[1], v[2] if len(v) > 2 else None)
    targets.setdefault(url, []).append((ph, skip, skipb))
live = {a['url'] for a in arts.values()}
# a 4th alias item lists articles (file names) where that name means someone else, e.g. Mary in john-knox
NOT_IN = {}
for v in ALIASES.values():
    if not isinstance(v, str) and len(v) > 3:
        for s in v[3]: NOT_IN.setdefault(s, set()).add(v[0])
CUE = r'(?:\b[Ss]ee(?= $| also| the (?:article|planned)| \[| [A-Z])|\b[Aa]rticles? on|\bbuilds on|\brelated to|\bfollows the article)\b'
SPANS = r'\[[^\]]*\]\([^)]*(?:\([^)]*\))?[^)]*\)|\[\^[^\]]+\]|`[^`]*`|<[^>]+>|(?<!\*)\*[^*\s][^*]*\*(?!\*)'
titles = sorted(((t, a['url']) for a in arts.values() for t in {a['title'], re.sub(r'\s*\(.*?\)', '', a['title']).strip()}),
                key=lambda x: -len(x[0]))  # longest first
total = 0; changed = 0
for f, a in sorted(arts.items()):
    if not a['text'].startswith('---'): continue
    t = a['text']; head, body_all = t.split('\n---\n', 1)
    m = re.search(r'\n## (Key Scripture References|Related Articles|Selected Bibliography)', body_all)
    cut = m.start() if m else len(body_all)
    body, rest = body_all[:cut], body_all[cut:]
    n = 0
    for url, phrases in targets.items():
        if url == a['url'] or url not in live: continue
        if url in NOT_IN.get(f.split('/')[-1][:-3], ()): continue
        if url in body:
            # Already linked somewhere. If the link sits at a later mention than the first plain mention of the same
            # name, move it: unlink the later one and link the earlier one (first-mention rule).
            lm = re.search(r'\[([^\]]+)\]\(' + re.escape(url) + r'\)', body)
            if not lm or lm.group(1) not in [ph for ph, _, _ in phrases]: continue
            # A pointer that names the article ("See Doctrine of God") keeps its own link; it is added back below.
            head_part = body[:lm.start()]
            best = None
            for ph, skip, skipb in phrases:
                for x in re.finditer(r'(?<![\w\[/\-"“])' + re.escape(ph) + r'(?![\w\]\-(\'’])', head_part):
                    ls = head_part.rfind('\n', 0, x.start()) + 1
                    ln = head_part[ls:head_part.find('\n', x.start()) if head_part.find('\n', x.start()) != -1 else len(head_part)]
                    if ln.lstrip().startswith(('#','>','|','[^','<')) or '(BSB)' in ln: continue
                    off = x.start() - ls
                    spans = [(y.start(), y.end()) for y in re.finditer(r'\[[^\]]*\]\([^)]*\)|\[\^[^\]]+\]|`[^`]*`|<[^>]+>|(?<!\*)\*[^*\s][^*]*\*(?!\*)', ln)]
                    if any(s_ <= off < e for s_, e in spans): continue
                    pre = ln[:off]
                    if (pre.count('"') + pre.count('“') - pre.count('”')) % 2 == 1: continue
                    if re.match(BAD_AFTER, head_part[x.end():x.end()+40]) or re.search(BAD_BEFORE, pre): continue
                    if skip and re.match(skip, body[x.end():x.end()+40]): continue
                    if skipb and re.search(skipb, pre): continue
                    if best is None or x.start() < best.start() or (x.start() == best.start() and len(x.group(0)) > len(best.group(0))): best = x
                    break
            if best:
                body = body[:best.start()] + f'[{best.group(0)}]({url})' + body[best.end():lm.start()] + lm.group(1) + body[lm.end():]
                n += 1
            continue
        done = False; new = []
        for ln in body.split('\n'):
            if done or ln.lstrip().startswith(('#','>','|','[^','<')) or not ln.strip() or '(BSB)' in ln:
                new.append(ln); continue
            spans = [(x.start(), x.end()) for x in re.finditer(r'\[[^\]]*\]\([^)]*\)|\[\^[^\]]+\]|`[^`]*`|<[^>]+>|(?<!\*)\*[^*\s][^*]*\*(?!\*)', ln)]
            best = None
            for ph, skip, skipb in phrases:
                for x in re.finditer(r'(?<![\w\[/\-"“])' + re.escape(ph) + r'(?![\w\]\-(\'’])', ln):
                    if any(s_ <= x.start() < e for s_, e in spans): continue
                    pre = ln[:x.start()]
                    if (pre.count('"') + pre.count('“') - pre.count('”')) % 2 == 1: continue
                    if re.match(BAD_AFTER, ln[x.end():]) or re.search(BAD_BEFORE, pre): continue
                    if skip and re.match(skip, ln[x.end():]): continue
                    if skipb and re.search(skipb, pre): continue
                    if best is None or x.start() < best.start() or (x.start() == best.start() and len(x.group(0)) > len(best.group(0))): best = x
                    break
            if best:
                ln = ln[:best.start()] + f'[{best.group(0)}]({url})' + ln[best.end():]
                done = True; n += 1
            new.append(ln)
        body = '\n'.join(new)
    # Pointers: where a sentence sends the reader to an article by its title ("See X and Y", "the article on X",
    # "It builds on X"), the title is always a link, even if the same article is linked earlier on the page.
    lines = body.split('\n')
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith(('#','>','|','[^','<')) or not re.search(CUE, ln): continue
        for title, url in titles:
            if url == a['url']: continue
            pos = 0
            while True:
                x = re.compile(r'(?<![\w\[/\-"“])' + re.escape(title) + r'(?![\w\]\-(\'’]|\s+(?:Army|\())').search(ln, pos)
                if not x: break
                pos = x.end()
                spans = [(y.start(), y.end()) for y in re.finditer(SPANS, ln)]
                if any(s_ <= x.start() < e for s_, e in spans): continue
                # Text of links kept, addresses and notes dropped, so that a full stop ends the sentence.
                pre = re.sub(r'\[\^[^\]]+\]', '', re.sub(r'\]\([^)]*(?:\([^)]*\))?[^)]*\)', ']', ln[:x.start()]))
                if not re.search(CUE + r'[^.;:]*$', pre) or re.search(r'planned[^.;]*$', pre): continue
                ln = ln[:x.start()] + f'[{title}]({url})' + ln[x.end():]
                pos = x.start() + len(title) + len(url) + 4; n += 1
        lines[i] = ln
    body = '\n'.join(lines)
    if n:
        total += n; changed += 1
        if APPLY: open(f, 'w', encoding='utf-8').write(head + '\n---\n' + body + rest)
print(('Linked ' if APPLY else 'Would link ') + f'{total} first mentions in {changed} articles')
