"""Structural checks for the TRACE 0.7.55 published edition. Standard library."""
from pathlib import Path
import hashlib,re,json
from collections import Counter
assert __debug__
root=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
for row in (root/'SHA256SUMS-0.7.55.txt').read_text().splitlines():
 digest,name=row.split('  ',1)
 assert sha((root/name).read_bytes())==digest,name
files={f.name:f.read_text(encoding='utf8') for f in root.glob('*-0.7.55.md')}
t,s,c=(files[name+'-0.7.55.md'] for name in ['TRACE','Spine','Core'])
reg=json.loads((root/'Sources-0.7.55.json').read_text(encoding='utf8'))
assert reg['sha256']==sha(t.encode()) and len(t.encode())==reg['bytes']
assert reg['sha256'] in s and reg['sha256'] in files['Guide-0.7.55.md']
def plain(x):return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',x).strip()
assert plain(c.split('\n',1)[1])==plain('\n'.join(s.splitlines()[2:17]))==plain('\n'.join(t.splitlines()[3148:3163]))
size=len(c.replace('\n','\r\n').encode('utf-8-sig'))
assert size<=4096
print('Matching Core in all three readings. Core LF and CRLF with BOM',len(c.encode()),size)
l=0;aux=0
for name,x in files.items():
 ids=re.findall('<a id="([^"]+)"',x)
 assert len(ids)==len(set(ids))
 for link in re.findall(r'\]\(([^)]+)\)',x):
  if ':' in link:continue
  f,_,anchor=link.partition('#')
  assert (root/(f or name)).is_file(),link
  if anchor:assert ('id="'+anchor+'"') in files[f or name],link
  if name.split('-')[0] in ['TRACE','Spine','Core']:
   assert not f or f.split('-')[0] in ['TRACE','Spine','Core']
   l+=1
  else:aux+=1
print('Local links verified in the primary texts and companions',l,aux)
lines=t.splitlines()
ranges=re.findall(r'\[L(\d+)–(\d+)\]\(TRACE-0.7.55.md#([^)]*)\)',s)
assert len(ranges)==177 and len(lines)==4435
covered=Counter()
for a,b,key in ranges:
 assert 'id="'+key+'"' in lines[int(a)-1]
 covered.update(range(int(a),int(b)+1))
assert covered==Counter(range(1,len(lines)+1))
for ln in re.findall(r'@L(\d+)',s):assert lines[int(ln)-1].startswith('|')
for ln in re.findall(r'^L(\d+) ↓',s,re.M):assert lines[int(ln)-1].startswith(('$$','~~~','```'))
print('177 Spine ranges partition all 4,435 source lines. Table and block pointers checked.')
for pat,expected in [(r'^\$\$\n([\s\S]*?)^\$\$',42),(r'^```(?:application/)?json\n([\s\S]*?)^```',14)]:
 a,b=[re.findall(pat,x,re.M) for x in [t,s]]
 assert len(a)==expected and Counter(a)==Counter(b)
 if expected==14:
  for block in a:json.loads(block)
print('42 display equations and 14 JSON blocks match across readings.')
