"""Check news.json before it is pushed. Run: python3 validate.py"""
import json, re, sys
j = json.load(open('news.json', encoding='utf-8'))
err = []
if not isinstance(j.get('updated'), str) or not j['updated']: err.append('updated missing')
items = j.get('items')
if not isinstance(items, list) or not 3 <= len(items) <= 12: err.append('need 3-12 items')
for i, n in enumerate(items or []):
    for k in ('d', 'src', 'url'):
        if not isinstance(n.get(k), str) or not n[k].strip(): err.append(f'item {i}: {k} missing')
    if not re.match(r'^https://', n.get('url', '')): err.append(f'item {i}: url must start with https://')
    for l in ('en', 'hi'):
        x = n.get(l) or {}
        for k in ('h', 's', 'why'):
            if not isinstance(x.get(k), str) or not x[k].strip(): err.append(f'item {i}: {l}.{k} missing')
        if len(x.get('h', '')) > 110: err.append(f'item {i}: {l}.h too long')
        if len(x.get('s', '')) > 420: err.append(f'item {i}: {l}.s too long')
        if re.search(r'<[a-z/]', json.dumps(x)): err.append(f'item {i}: {l} contains HTML')
    if not re.search(r'[\u0900-\u097F]', (n.get('hi') or {}).get('h', '')): err.append(f'item {i}: hi.h not in Hindi')
if err: print('\n'.join(err)); sys.exit(1)
print(f'OK: {len(items)} items, updated {j["updated"]}')
