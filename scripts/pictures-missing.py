"""List live articles that have no picture in src/data/article-images.json."""
import glob, json, re, os
imgs = json.load(open('src/data/article-images.json'))
for f in sorted(glob.glob('src/content/docs/*/*.md')):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'^id: "(THG-\d+)"', t, re.M)
    if m and (m.group(1) not in imgs or not os.path.exists('public/images/articles/' + imgs[m.group(1)]['file'])):
        print(m.group(1), os.path.basename(f)[:-3])
