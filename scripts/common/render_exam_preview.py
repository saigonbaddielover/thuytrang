#!/usr/bin/env python3
"""DOCX/PDF preview with LibreOffice and Poppler on either OS."""
import argparse
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from file_policy import check_output

def command(name):
    path=shutil.which(name)
    if not path and name=='libreoffice':
        path=shutil.which('soffice')
        if not path and os.name=='nt':
            for base in (os.environ.get('ProgramFiles'),os.environ.get('ProgramFiles(x86)')):
                candidate=Path(base or 'C:/Program Files')/'LibreOffice/program/soffice.com'
                if candidate.is_file():path=str(candidate);break
    if not path:raise RuntimeError(f'Missing executable: {name}. See platform README.')
    return path

def check_font():
    font=json.loads((Path(__file__).resolve().parents[1]/'config/document_style.json').read_text())['font_family']
    if os.name=='nt':
        fonts=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
        if font!='Times New Roman' or not all((fonts/n).is_file() for n in ('times.ttf','timesbd.ttf','timesi.ttf','timesbi.ttf')):
            raise RuntimeError(f'Install genuine {font} before rendering')
    else:
        match=subprocess.check_output([command('fc-match'),'-f','%{family}',font],text=True).strip()
        if match!=font:raise RuntimeError(f'Font {font} not installed; run scripts/linux/install_fonts.sh')

def convert_docx(source, output, force=False):
    source=Path(source).resolve(strict=True)
    output=check_output(output,source,force=force)
    if source.suffix.lower()!='.docx' or output.suffix.lower()!='.pdf':
        raise ValueError('Expected DOCX input and PDF output')
    check_font()
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='thuytrang-lo-') as tmp:
        t=Path(tmp); profile=t/'profile'; dest=t/'output'; dest.mkdir()
        subprocess.run([command('libreoffice'),'-env:UserInstallation='+profile.as_uri(),
                        '--headless','--convert-to','pdf','--outdir',str(dest),str(source)],check=True,timeout=120)
        pdf=dest/(source.stem+'.pdf')
        if not pdf.is_file() or pdf.stat().st_size==0:raise RuntimeError('No fresh PDF output')
        subprocess.run([command('pdfinfo'),str(pdf)],check=True,stdout=subprocess.DEVNULL,timeout=30)
        # Publish only after successful conversion and PDF validation.
        with tempfile.TemporaryDirectory(dir=output.parent) as stage:
            copy=Path(stage)/output.name;shutil.copyfile(pdf,copy);copy.replace(output)
    return output

def render(source,out,dpi=150,force=False):
    source=Path(source).resolve(strict=True);out=Path(out).resolve()
    if 'original' in (p.casefold() for p in out.parts):raise ValueError('Cannot render inside original/')
    if dpi<=0:raise ValueError('DPI must be positive')
    out.mkdir(parents=True,exist_ok=True)
    existing=[p for p in out.glob(source.stem+'-*.png') if p.stem.rsplit('-',1)[-1].isdigit()]
    if existing and not force:raise FileExistsError('Preview already exists; pass --force')
    if source.suffix.lower()=='.docx':
        pdf=convert_docx(source,out/(source.stem+'.pdf'),force=force)
    elif source.suffix.lower()=='.pdf':pdf=source
    else:raise ValueError('Expected .docx or .pdf')
    with tempfile.TemporaryDirectory(dir=out) as stage:
        prefix=Path(stage)/source.stem
        subprocess.run([command('pdftoppm'),'-r',str(dpi),'-png',str(pdf),str(prefix)],check=True,timeout=120)
        pages=sorted(Path(stage).glob(source.stem+'-*.png'),key=lambda p:int(p.stem.rsplit('-',1)[-1]))
        if not pages:raise RuntimeError('No rendered pages')
        for old in existing:old.unlink()
        results=[]
        for page in pages:
            target=out/page.name;page.replace(target);results.append(target)
    return pdf,results

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output_dir',type=Path)
    p.add_argument('--dpi',type=int,default=150);p.add_argument('--force',action='store_true')
    a=p.parse_args();pdf,pages=render(a.source,a.output_dir,a.dpi,a.force)
    print(pdf);print(*pages,sep='\n')
