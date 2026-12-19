"""Read-only inventory of a complete checkout; never removes files."""
from pathlib import Path
from collections import defaultdict, Counter
from hashlib import sha256
import json,sys
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
by_hash=defaultdict(list);count=Counter();total=0
for p in sorted(root.rglob('*')):
 if not p.is_file() or any(x in ('.git','node_modules','__pycache__','output') for x in p.relative_to(root).parts):continue
 rel=str(p.relative_to(root)).replace('\\','/');b=p.read_bytes();total+=len(b);count[p.suffix.lower()]+=1;by_hash[sha256(b).hexdigest()].append(rel)
report={'root':str(root),'files':sum(count.values()),'bytes':total,'by_extension':dict(count),'identical_files':[v for v in by_hash.values() if len(v)>1],'warning':'Duplicate bytes are not proof that a path is unused. Check dynamic JS/CSS references and saved records before deletion. This tool is read-only.'}
print(json.dumps(report,indent=2,ensure_ascii=False))
