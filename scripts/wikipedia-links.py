#!/usr/bin/env python3
"""Links from Theographia articles to English Wikipedia, for background topics only.

  python3 scripts/wikipedia-links.py --check              check new names on the approved list (--all rechecks every page, --fix follows renamed pages)
  python3 scripts/wikipedia-links.py FILE ...             show what would be linked
  python3 scripts/wikipedia-links.py --apply FILE ...     write the links
  python3 scripts/wikipedia-links.py --retire             point stand-in links to our own article once it is live
  python3 scripts/wikipedia-links.py --audit FILE ...     check the Wikipedia links already in articles

The approved list is src/data/wikipedia-links.json:
  "Edessa": {"title": "Edessa", "priority": 1, "after": "...", "before": "..."}
title = the exact Wikipedia page name; priority 1 = many readers will not know it, 2 = fairly familiar;
by_article = a different page (or "" for no link) in one article, by file name;
of = true for a name that may follow "X of" (the God of Israel, Theologians in the West);
planned = the ID of our own planned article: the Wikipedia link stands in until that article is live;
checked = the day the page was last confirmed; after / before = optional patterns for text next to the name that means something else.

A name is refused if it is a Theographia article (live or planned), a link alias, or a glossary term, because
those come first. In each article only the first mention is linked. Skipped: headings, quotations, tables, notes, italics, existing links, "X of NAME" where X is
capitalized (Council of Ephesus, Cyril of Alexandria), and everything from Key Scripture References on.
"""
import csv, glob, json, re, sys, time, urllib.error, urllib.parse, urllib.request

MAX = 80  # a safety stop, not a target
BASE = 'https://en.wikipedia.org/wiki/'
LIST = json.load(open('src/data/wikipedia-links.json', encoding='utf-8'))
args = sys.argv[1:]
flags = {a for a in args if a.startswith('--')}
files = [a for a in args if not a.startswith('--')]


def address(title):
    return BASE + urllib.parse.quote(title.replace(' ', '_'), safe="_,'-").replace("'", '%27')


def live_ids():
    """Article IDs that already have a page, with the page's address."""
    out = {}
    for f in glob.glob('src/content/docs/*/*.md'):
        m = re.search(r'^id: "(THG-\d{4})"', open(f, encoding='utf-8').read(), re.M)
        if m: out[m.group(1)] = '/' + '/'.join(f.split('/')[-2:])[:-3] + '/'
    return out


LIVE = live_ids()


def reserved():
    """Names that belong to Theographia: index titles, link aliases, glossary terms."""
    out = {}
    for r in csv.DictReader(open('sources/article-index.csv', encoding='utf-8-sig')):
        t = r['Title']
        for n in (t, re.sub(r'\s*\(.*?\)', '', t), re.sub(r'^The ', '', re.sub(r'\s*\(.*?\)', '', t))):
            out[n.lower()] = 'article ' + t
    for n in json.load(open('src/data/link-aliases.json', encoding='utf-8')):
        out[n.lower()] = 'link alias'
    for e in json.load(open('src/data/glossary.json', encoding='utf-8')):
        for n in [e['term'], *(e.get('match') or [])]:
            out[n.lower()] = 'glossary term'
    return out


def check():
    bad = 0
    res = reserved()
    for n in LIST:
        if n.lower() in res and not LIST[n].get('planned'):
            print(f'  NOT ALLOWED {n!r}: {res[n.lower()]}'); bad += 1
    titles = sorted({t for v in LIST.values() if '--all' in flags or not v.get('checked')
                     for t in (v['title'], *v.get('by_article', {}).values()) if t})
    for i in range(0, len(titles), 50):
        q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'formatversion': 2, 'redirects': 1,
                                    'prop': 'description|pageprops', 'ppprop': 'disambiguation',
                                    'titles': '|'.join(titles[i:i + 50])})
        req = urllib.request.Request('https://en.wikipedia.org/w/api.php?' + q,
                                     headers={'User-Agent': 'TheographiaLinkCheck/1.0 (https://theographia.pages.dev)'})
        for attempt in range(12):
            try:
                data = json.load(urllib.request.urlopen(req, timeout=30))['query']; break
            except urllib.error.HTTPError as e:
                if e.code != 429: raise
                # Wait as long as Wikipedia asks, and a little longer each time.
                time.sleep(int(e.headers.get('Retry-After') or 5) + 3 * attempt)
        else:
            sys.exit('Wikipedia is limiting requests. Pages confirmed so far are saved; run --check again later.')
        for r in data.get('redirects', []):
            if '--fix' in flags:
                for v in LIST.values():
                    if v['title'] == r['from']: v['title'] = r['to']
                print(f"  RENAMED {r['from']!r} to {r['to']!r}" + (f" (a section: {r['tofragment']})" if r.get('tofragment') else ''))
            else:
                print(f"  RENAMED {r['from']!r} is now {r['to']!r}: update the list, or run with --fix"); bad += 1
        for p in data['pages']:
            if p.get('missing') or 'disambiguation' in p.get('pageprops', {}):
                print(f"  {'NO SUCH PAGE' if p.get('missing') else 'AMBIGUOUS PAGE'} {p['title']!r}"); bad += 1
            else:
                print(f"  {p['title']}: {p.get('description', '')}")
                for v in LIST.values():
                    if p['title'] in (v['title'], *(v.get('by_article', {}).values() if not v['title'] else ())): v['checked'] = time.strftime('%Y-%m-%d')
        json.dump(LIST, open('src/data/wikipedia-links.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(5)
    print(f'{len(LIST)} names, {len(titles)} pages looked up. PROBLEMS: {bad}')
    return bad


SPAN = re.compile(r'\[[^\]]*\]\([^)]*\)|\[\^[^\]]+\]|`[^`]*`|<[^>]+>|(?<!\*)\*[^*\s][^*]*\*(?!\*)')


def split(text):
    head, body = text.split('\n---\n', 1)
    m = re.search(r'\n## (Key Scripture References|Where Things Stand|Related Articles|Selected Bibliography)', body)
    cut = m.start() if m else len(body)
    return head, body[:cut], body[cut:]


def first_mention(name, rule, body):
    """The first usable mention of a name, or None."""
    pos = 0
    for ln in body.split('\n'):
        start, pos = pos, pos + len(ln) + 1
        if ln.lstrip().startswith(('#', '>', '|', '[^', '<')) or '(BSB)' in ln:
            continue
        spans = [(x.start(), x.end()) for x in SPAN.finditer(ln)]
        for x in re.finditer(r"(?<![\w\[/\-\"“])" + re.escape(name) + r"(?![\w\]\-(])(?!['’]s?\w)", ln):
            pre, post = ln[:x.start()], ln[x.end():]
            if any(a <= x.start() < b for a, b in spans): continue
            # "a planned article on X" names our own future page, not Wikipedia's.
            if re.search(r'(?:[Pp]lanned|article on|[Ss]ee|articles? (?:treats?|covers?))\b[^.]*$', pre): continue
            if (pre.count('"') + pre.count('“') - pre.count('”')) % 2 == 1: continue
            if not rule.get('of') and re.search(r"\b[A-Z][\w'’]+ (?:of|at|in) (?:the )?$", pre): continue
            # A city standing for a church council: "the councils of Nicaea, Constantinople ...", "Ephesus (431)".
            if re.search(r'[Cc]ouncils? (?:of|at|in) (?:[\[\]*]|[A-Z][\w-]*|\(?\d{3,4}\)?|and|in|the|,| )*$', re.sub(r'\]\([^)]*\)', ']', pre)) or re.match(r'\s*\((?:325|381|431|449|451|553|787)', post): continue
            if rule.get('after') and re.match(rule['after'], post): continue
            if rule.get('before') and re.search(rule['before'], pre): continue
            # A one-word name inside a longer one: Westminster Confession, Geneva Bible, Heidelberg Catechism.
            if ' ' not in name and re.match(r' [A-Z]', post): continue
            # Part of a longer listed name (Roman Empire inside Holy Roman Empire).
            if any(name != o and name in o and re.search(re.escape(o), ln[max(0, x.start() - len(o)):x.end() + len(o)]) for o in LIST): continue
            return start + x.start()
    return None


def link(f):
    text = open(f, encoding='utf-8').read()
    head, body, rest = split(text)
    have = set(re.findall(re.escape(BASE) + r'[^\s)]+', body))
    res = reserved()
    found, seen = [], set(have)
    slug = f.split('/')[-1][:-3]
    for name, rule in LIST.items():
        title = rule.get('by_article', {}).get(slug, rule['title'])
        if rule.get('planned') in LIVE: continue
        if (name.lower() in res and not rule.get('planned')) or not rule.get('checked') or not title: continue
        at = first_mention(name, rule, body)
        if at is not None: found.append((rule['priority'], at, name, address(title)))
    picks = []
    for p, at, name, url in sorted(found):
        if url in seen or len(have) + len(picks) >= MAX: continue
        seen.add(url); picks.append((at, name, url))
    for at, name, url in sorted(picks, reverse=True):
        body = body[:at] + f'[{name}]({url} "{name} on Wikipedia")' + body[at + len(name):]
    print(f'{f}: {len(picks)} new, {len(have) + len(picks)} in all')
    for at, name, url in sorted(picks):
        i = body.find(f'[{name}]({url} ')
        before = re.sub(r'\s+', ' ', SPAN.sub(lambda m: re.sub(r'\]\(.*', '', m.group(0)).strip('['), body[max(0, i - 90):i]))[-60:]
        print(f'   {name} -> {url[len(BASE):]}   ...{before}[{name}]')
    if '--apply' in flags and picks: open(f, 'w', encoding='utf-8').write(head + '\n---\n' + body + rest)


def retire(f):
    """Point stand-in links to our own page once that article is live."""
    text = open(f, encoding='utf-8').read()
    me = '/' + '/'.join(f.split('/')[-2:])[:-3] + '/'
    n = 0
    for name, rule in LIST.items():
        ours = LIVE.get(rule.get('planned'))
        if not ours: continue
        def swap(m):
            # Plain text on the article's own page, or where our page is already linked in the main text.
            return m.group(1) if ours == me or f']({ours})' in split(text)[1] else f'[{m.group(1)}]({ours})'
        pattern = r'\[([^\]]+)\]\(' + re.escape(address(rule['title'])) + r'(?: "[^"]*")?\)'
        while re.search(pattern, text):
            text = re.sub(pattern, swap, text, count=1); n += 1
    if n:
        open(f, 'w', encoding='utf-8').write(text)
        print(f'{f}: {n} now point to our own pages')
    return n


def audit(f):
    text = open(f, encoding='utf-8').read()
    _, body, rest = split(text)
    allowed = {address(t) for v in LIST.values() for t in (v['title'], *v.get('by_article', {}).values()) if t}
    bad = []
    if 'wikipedia.org' in rest: bad.append('Wikipedia link after the main text (sources, notes or lists)')
    links = re.findall(r'\]\((https?://[^\s)]*wikipedia\.org[^\s)]*)', body)
    if len(links) > MAX: bad.append(f'{len(links)} Wikipedia links (at most {MAX})')
    for u in {x for x in links if links.count(x) > 1}: bad.append('linked twice: ' + u)
    for u in links:
        if u not in allowed: bad.append('not on the approved list: ' + u)
    for ln in body.split('\n'):
        if 'wikipedia.org' in ln and ln.lstrip().startswith(('#', '>', '[^')): bad.append('in a heading, quotation or note: ' + ln[:70])
    old = {address(v['title']): k for k, v in LIST.items() if v.get('planned') in LIVE}
    for u in links:
        if u in old: bad.append(f'{old[u]} now has its own article: run --retire')
    for b in bad: print(f'  {f}: {b}')
    return len(bad)


if __name__ == '__main__':
    if '--check' in flags: sys.exit(1 if check() else 0)
    if '--audit' in flags:
        n = sum(audit(f) for f in files or sorted(glob.glob('src/content/docs/*/*.md')))
        print('WIKIPEDIA LINK PROBLEMS:', n); sys.exit(1 if n else 0)
    if '--retire' in flags:
        print('Stand-in links replaced:', sum(retire(f) for f in files or sorted(glob.glob('src/content/docs/*/*.md')))); sys.exit()
    if not files: sys.exit(__doc__)
    for f in files: link(f)
