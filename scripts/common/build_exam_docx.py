#!/usr/bin/env python3
"""Build an editable exam or standalone solution DOCX from Markdown (Pandoc)."""
import argparse,re,subprocess,tempfile
from diagram_assets import diagram_lines
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common"))
from file_policy import check_output
from normalize_docx import normalize, is_solution_title
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--markdown',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
p.add_argument('--force',action='store_true')
p.add_argument('--kind',choices=['auto','exam','solution'],default='auto')
a=p.parse_args()
check_output(a.output,a.markdown,force=a.force)
a.output.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=a.output.resolve().parent) as tmp:
    target=Path(tmp)/'solution.docx'
    source=a.markdown.resolve()
    md=source.read_text(encoding='utf-8-sig')
    if not md.strip():p.error('Markdown is empty')
    lines=md.splitlines(keepends=True)
    first=next(i for i,l in enumerate(lines) if l.strip())
    heading=re.sub(r'^#{1,6}\s+','',lines[first].strip())
    legacy=re.fullmatch(r'Đề\s+(\d+[.\d]*)',heading,re.I)
    is_solution=a.kind=='solution' or (a.kind=='auto' and (legacy or is_solution_title(heading)))
    if is_solution and legacy:
        lines[first]='# LỜI GIẢI - ĐỀ SỐ '+legacy.group(1)+'\n'
        source=Path(tmp)/'solution.md'
        source.write_text(''.join(lines),encoding='utf-8')
    if is_solution:
        try: diagram_lines(lines,a.markdown)
        except ValueError as exc: p.error(str(exc))
    subprocess.run(['pandoc','--from=markdown+hard_line_breaks-yaml_metadata_block-smart','--to=docx',
        '--resource-path='+str(a.markdown.resolve().parent),str(source),'-o',str(target)],check=True,timeout=90)
    normalize(target,a.output,kind=a.kind,force=a.force)
print(a.output)
