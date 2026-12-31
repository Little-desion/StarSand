"""Assemble only media linked from this revision for standalone playback and rerender."""
import re,hashlib,json,sys,subprocess
from pathlib import Path
root=Path(sys.argv[1]);dest=Path('edit')
v=json.loads(Path('reviews/pinned.json').read_text())
def hashfile(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
sources=['index.html','compositions/memory.html']
copy=['hyperframes.json']
for sub in sources:
    a,b=[(d/sub).read_text() for d in (root,dest)]
    assert a.strip()==b.strip()
    (dest/sub).write_text(a)
    copy+=re.findall(r'"(assets/[a-zA-Z._0-9/-]+)"',a)
for filename in sorted(set(copy)):
    item=Path(filename)
    if item.suffix=='.otf':copy.append(str(item.with_suffix('.license.txt')))
for filename in sorted(set(copy)):
    item=Path(filename)
    a,b=root/item,dest/item
    assert a.exists() and root.resolve() in a.resolve().parents
    b.parent.mkdir(exist_ok=True,parents=True)
    if not b.exists():subprocess.check_call(['cp','-c',str(a),str(b)])
    digest=hashfile(b)
    for asset in v['assets']:
        if asset['path']==str(item):assert digest==asset['sha256']
    print(digest,str(b))
