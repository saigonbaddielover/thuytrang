#!/usr/bin/env python3
"""Inventory exam photographs, solution files and Word documents."""
import argparse
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
a=p.parse_args()
for folder in sorted(a.root.glob('**/de_*')):
    if not folder.is_dir() or '.git' in folder.parts: continue
    files=sorted(f for f in folder.iterdir() if f.is_file() and not f.name.startswith('~$'))
    photos=sorted((f for f in files if f.stem.isdigit() and f.suffix.lower() in {'.jpg','.jpeg','.png'}),key=lambda f:int(f.stem))
    sol=[f for f in files if f.stem.startswith('giai') and f.suffix.lower() in {'.md','.jpg','.jpeg','.png'}]
    word=[f for f in files if f.suffix.lower() in {'.doc','.docx'}]
    print(folder.relative_to(a.root), ' | '.join(', '.join(f.name for f in group) or '-' for group in (photos,sol,word)),sep=' | ')
