"""Inventory all exam source files, including non-image originals."""
import argparse
import json
import re
from pathlib import Path
from file_policy import SUPPORTED_EXTENSIONS, IMAGE_EXTENSIONS

def natural(value):
    return tuple((0, int(p)) if p.isdigit() else (1, p.casefold()) for p in re.split(r'(\d+)', str(value)))

def inventory(root):
    root = Path(root).resolve(strict=True)
    for folder in sorted(root.glob('**/de_*'), key=natural):
        if not folder.is_dir() or 'original' in folder.relative_to(root).parts:
            continue
        original = folder / 'original'
        sources = sorted((f for f in original.iterdir() if f.is_file() and not f.name.startswith('~$')), key=natural) if original.is_dir() else []
        working = sorted((f for f in folder.iterdir() if f.is_file() and not f.name.startswith('~$')), key=natural)
        supported = [f for f in sources if f.suffix.lower() in SUPPORTED_EXTENSIONS]
        solutions = [f for f in supported if f.stem.casefold().startswith(('giai', 'solution', 'loi_giai'))]
        names = lambda fs: [f.relative_to(folder).as_posix() for f in fs]
        yield dict(exam=folder.relative_to(root).as_posix(),
                   exam_sources=names(f for f in supported if f not in solutions),
                   solution_sources=names(solutions),
                   working_files=names(f for f in working if f.suffix.lower() in SUPPORTED_EXTENSIONS),
                   unsupported=names(f for f in sources+working if f.suffix.lower() not in SUPPORTED_EXTENSIONS))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]/'exams')
    p.add_argument('--json',action='store_true',help='Machine-readable stdout, not an input file')
    a=p.parse_args()
    rows=list(inventory(a.root))
    if a.json:
        print(json.dumps(rows,ensure_ascii=True,indent=2))
    else:
        for row in rows:
            print(row['exam'], *(', '.join(row[k]) or '-' for k in ('exam_sources','solution_sources','working_files','unsupported')),sep=' | ')

if __name__=='__main__':main()
