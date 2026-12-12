#!/usr/bin/env python3
"""Inventory immutable source files and working deliverables."""
import argparse
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]/"exams")
a=p.parse_args()
def names(files,base):
    return ', '.join(str(f.relative_to(base)) for f in files) or '-'
for folder in sorted(a.root.glob('**/de_*')):
    if not folder.is_dir() or '.git' in folder.parts: continue
    original=folder/'original'
    sources=sorted(f for f in original.iterdir() if f.is_file()) if original.is_dir() else []
    files=sorted(f for f in folder.iterdir() if f.is_file() and not f.name.startswith('~$'))
    photos=sorted((f for f in sources if f.stem.isdigit() and f.suffix.lower() in {'.jpg','.jpeg','.png'}),key=lambda f:int(f.stem))
    sol=[f for f in sources if f.stem.startswith('giai') and f.suffix.lower() in {'.md','.jpg','.jpeg','.png'}]
    working=[f for f in files if f.suffix.lower() in {'.md','.docx'}]
    print(folder.relative_to(a.root), ' | '.join(names(group,folder) for group in (photos,sol,working)),sep=' | ')
