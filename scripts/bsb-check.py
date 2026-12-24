#!/usr/bin/env python3
"""Check Bible quotations and references against the full Berean Standard Bible.

Get the text once:  curl -sL https://bereanbible.com/bsb.txt -o /tmp/bsb.txt
Run:                python3 scripts/bsb-check.py /tmp/bsb.txt

Reports (1) set-off quotations labelled (BSB) whose words are not in the verses
named, (2) quotations in running text, next to a reference, that differ from it,
and (3) references to verses that do not exist. Items under (2) need reading:
some are other translations or are not meant as Scripture.
"""
import glob, json, re, sys, unicodedata

if len(sys.argv) < 2:
    sys.exit(__doc__)
B = {}
for line in open(sys.argv[1], encoding='utf-8-sig'):
    p = line.rstrip('\n').split('\t')
    if len(p) > 1 and re.search(r' \d+:\d+$', p[0]):
        k = 'Psalms ' + p[0][6:] if p[0].startswith('Psalm ') else p[0]
        B[k] = p[1].strip()
ALIAS = {'Psalm': 'Psalms', 'Song of Songs': 'Song of Solomon'}
NAMES = sorted({k.rsplit(' ', 1)[0] for k in B} | set(ALIAS), key=len, reverse=True)
REF = re.compile(r'(?<![\w])((?:' + '|'.join(NAMES) + r')) (\d+):(\d+(?:[-–](?:\d+:)?\d+)?(?:, ?\d+(?:[-–]\d+)?(?![\d:]))*)')


def words(s):
    s = unicodedata.normalize('NFKC', s)
    s = re.sub(r'\[\^[^\]]+\]', '', re.sub(r"[‘’'`´]", '', s))
    return re.sub(r'\W+', ' ', re.sub(r'[—–-]+', ' ', s)).lower().split()


def passage(book, ch, spec):
    """Return (text, missing references)."""
    book, out, bad = ALIAS.get(book, book), [], []
    for part in re.split(r',\s*', spec):
        m = re.match(r'(\d+)(?:[-–](?:(\d+):)?(\d+))?', part.strip())
        c, v = ch, int(m[1])
        c2, e = int(m[2] or ch), int(m[3] or m[1])
        for end in ((c, v), (c2, e)):
            if f'{book} {end[0]}:{end[1]}' not in B:
                bad.append(f'{book} {end[0]}:{end[1]}')
        while (c, v) <= (c2, e):
            k = f'{book} {c}:{v}'
            if k in B:
                out.append(B[k]); v += 1
            else:
                c, v = c + 1, 1
    return ' '.join(out), bad


def plain(t):
    return re.sub(r'\[([^\]^]+)\]\((?:[^()]|\([^)]*\))*\)', r'\1', t)


n = {'set-off': 0, 'inline': 0, 'references': 0}
found = 0


def report(kind, where, ref, text=''):
    global found
    found += 1
    print(f'{kind} | {where} | {ref} | {text[:200]}')


def holds(quote, text):
    t = ' '.join(words(text))
    parts = [' '.join(words(s)) for s in re.split(r'\.\.\.|…|\[[^\]]*\]', quote)]
    return all(s in t for s in parts if s)


for f in sorted(glob.glob('src/content/docs/*/*.md')):
    a = f.split('/')[-1][:-3]
    t = plain(open(f, encoding='utf-8').read().split('\n---\n', 1)[1])
    for m in REF.finditer(t):
        n['references'] += 1
        for b in passage(m[1], int(m[2]), m[3])[1]:
            report('NO SUCH VERSE', a, b)
    for m in re.finditer(r'(?m)(?:^>.*\n?)+', t):
        lines = [l.lstrip('> ') for l in m[0].strip().split('\n')]
        r = REF.search(lines[-1])
        if r and 'BSB' in lines[-1]:
            n['set-off'] += 1
            if not holds(' '.join(lines[:-1]), passage(r[1], int(r[2]), r[3])[0]):
                report('SET-OFF DIFFERS', a, r[0], ' '.join(lines[:-1]))
    for p in re.sub(r'\[\^[^\]]+\]', '', t).split('\n'):
        if not p or p[0] in '>#':
            continue
        q = [i for i, c in enumerate(p) if c == '"']
        for s, e in zip(q[::2], q[1::2]):
            r = REF.search(p[e + 1:e + 70].split('"')[0])
            if r and len(words(p[s:e])) > 2:
                n['inline'] += 1
                if not holds(p[s + 1:e], passage(r[1], int(r[2]), r[3])[0]):
                    report('INLINE DIFFERS', a, r[0], p[s:e + 1])
for g in json.load(open('src/data/glossary.json', encoding='utf-8')):
    for m in REF.finditer(g['definition']):
        n['references'] += 1
        for b in passage(m[1], int(m[2]), m[3])[1]:
            report('NO SUCH VERSE', 'glossary: ' + g['term'], b)
print(n, '| to look at:', found)
