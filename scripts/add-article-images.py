"""Add a public-domain picture to an article's infobox.

Usage (from the repo root): python3 scripts/add-article-images.py specs.json
specs.json is a list of {"id": "THG-0046", "file": "<Commons file name>", "caption": "...", "credit": "..."}.
Only files that Wikimedia Commons marks Public domain or CC0 are accepted. The picture is shrunk to 640 px wide,
saved in public/images/articles/, and recorded in src/data/article-images.json.
"""
import json, sys, time, urllib.request, urllib.parse, os
import io, re
from PIL import Image
UA = {'User-Agent': 'TheographiaBot/1.0 (https://theographia.pages.dev; article images)'}
REPO = os.getcwd()  # run from the repo root

def info(titles):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', titles='|'.join(titles),
        prop='imageinfo', iiprop='url|size|extmetadata', iiurlwidth=700, format='json'))
    d = {}
    for k in range(5):
        time.sleep(3)
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30)); break
        except Exception:
            time.sleep(12 * (k + 1))
    out = {}
    for pg in d.get('query', {}).get('pages', {}).values():
        ii = (pg.get('imageinfo') or [{}])[0]
        md = ii.get('extmetadata', {})
        out[pg['title']] = dict(lic=md.get('LicenseShortName', {}).get('value'), thumb=ii.get('thumburl'))
    return out
ALLOWED = {'public domain', 'cc0', 'pdm-owner', 'public domain mark 1.0', 'cc0 1.0'}
specs = json.load(open(sys.argv[1]))
db_path = f'{REPO}/src/data/article-images.json'
db = json.load(open(db_path))
infos = {}
all_titles = ['File:' + s['file'].replace('_', ' ') for s in specs]
for k in range(0, len(all_titles), 20):
    infos.update(info(all_titles[k:k + 20]))
for s in specs:
    title = 'File:' + s['file'].replace('_', ' ')
    i = infos.get(title)
    if not i or not i.get('thumb'):
        print('MISSING', s['id'], s['file']); continue
    lic = (i.get('lic') or '').lower()
    if lic not in ALLOWED:
        print('LICENSE', s['id'], s['file'], i.get('lic')); continue
    ext = os.path.splitext(i['thumb'].split('?')[0])[1].lower() or '.jpg'
    if ext not in ('.jpg', '.jpeg', '.png'):
        ext = '.jpg'
    name = s['id'].lower() + ext
    ok = False
    for k in range(5):
        time.sleep(4)
        try:
            data = urllib.request.urlopen(urllib.request.Request(i['thumb'], headers=UA), timeout=60).read()
            im = Image.open(io.BytesIO(data)); im.load()
            if im.width > 640:
                im = im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS)
            if name.endswith('.png') and im.mode in ('RGBA', 'P', 'LA'):
                im = im.convert('RGB'); name = name[:-4] + '.jpg'
            im.convert('RGB').save(f'{REPO}/public/images/articles/{name}', 'JPEG', quality=84, optimize=True)
            ok = True; break
        except Exception as e:
            print('retry', s['id'], str(e)[:60]); time.sleep(15 * (k + 1))
    if not ok:
        print('DOWNLOAD FAILED', s['id']); continue
    db[s['id']] = dict(file=name, caption=s['caption'], credit=s['credit'], license=i['lic'],
        source='https://commons.wikimedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'), safe=':_(),'))
    print('OK', s['id'], name, i['lic'], len(data))
json.dump(db, open(db_path, 'w'), indent='\t', ensure_ascii=False)
