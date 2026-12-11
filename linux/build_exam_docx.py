#!/usr/bin/env python3
"""Build an editable standalone solution DOCX from Markdown (Pandoc)."""
import argparse,subprocess,tempfile
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--markdown',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
p.add_argument('--force',action='store_true')
a=p.parse_args()
if a.output.exists() and not a.force:p.error('Output exists; pass --force')
a.output.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=a.output.resolve().parent) as tmp:
    target=Path(tmp)/'solution.docx'
    subprocess.run(['pandoc','--from=markdown+hard_line_breaks-yaml_metadata_block','--to=docx',
        '--resource-path='+str(a.markdown.resolve().parent),str(a.markdown.resolve()),'-o',str(target)],check=True,timeout=90)
    target.replace(a.output)
print(a.output)
