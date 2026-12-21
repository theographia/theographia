"""Write src/data/recent.json: published articles, newest first, from git history.
Run from the repo root after adding articles (RUNBOOK step 8). Needs enough git history to see when files were added.
"""
import json, subprocess, re
out = subprocess.run(['git', 'log', '--diff-filter=A', '--name-only', '--format=@@%aI', '--', 'src/content/docs'],
                     capture_output=True, text=True, check=True).stdout
seen, rows, date = set(), [], None
for line in out.splitlines():
    if line.startswith('@@'):
        date = line[2:]
    elif re.match(r'src/content/docs/[^/]+/[^/]+\.md$', line) and line not in seen and not line.endswith('/index.md'):
        seen.add(line)
        rows.append({'file': line, 'added': date})
rows.sort(key=lambda r: r['added'], reverse=True)
json.dump(rows, open('src/data/recent.json', 'w'), indent='\t')
print(len(rows), 'articles; newest', rows[0] if rows else None)
