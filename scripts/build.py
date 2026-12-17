from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'registry.json').read_text(encoding='utf-8'))
ids=[p['id'] for p in data['resources']]
assert len(ids)==len(set(ids)), 'duplicate resource id'
for p in data['resources']:
    assert (root/p['document']).is_file(), p['document']
    assert any(c['id']==p['category'] and p['subcategory'] in c['subcategories'] for c in data['categories']), p['id']
page=(root/'templates/index.html').read_text(encoding='utf-8')
(root/'index.html').write_text(page.replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c')),encoding='utf-8')
