#!/usr/bin/env python3
"""Render a DOCX/PDF to PDF and PNGs in an explicit QA directory."""
import argparse, subprocess, tempfile
from pathlib import Path

def render(source, out, dpi=140):
    source=Path(source).resolve(); out=Path(out).resolve()
    out.mkdir(parents=True,exist_ok=True)
    if source.suffix.lower()=='.docx':
        import json
        cfg=json.loads((Path(__file__).resolve().parents[1]/'config/document_style.json').read_text())
        font=cfg['font_family']
        match=subprocess.check_output(['fc-match','-f','%{family}',font],text=True).strip()
        if match!=font:raise RuntimeError(f'Font {font} not installed; run scripts/linux/install_fonts.sh')
        with tempfile.TemporaryDirectory(prefix='thuytrang-lo-') as tmp:
            subprocess.run(['libreoffice','-env:UserInstallation='+Path(tmp).as_uri(),
                '--headless','--convert-to','pdf','--outdir',str(out),str(source)],check=True,timeout=120)
        pdf=out/(source.stem+'.pdf')
    elif source.suffix.lower()=='.pdf':
        pdf=source
    else: raise ValueError('Expected .docx or .pdf')
    if not pdf.is_file(): raise RuntimeError('No PDF output')
    prefix=out/source.stem
    for old in out.glob(source.stem+'-*.png'):
        if old.stem.rsplit('-',1)[-1].isdigit(): old.unlink()
    subprocess.run(['pdftoppm','-r',str(dpi),'-png',str(pdf),str(prefix)],check=True,timeout=120)
    pages=sorted(out.glob(source.stem+'-*.png'),key=lambda p:int(p.stem.rsplit('-',1)[-1]))
    if not pages: raise RuntimeError('No rendered pages')
    return pdf,pages

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output_dir',type=Path);p.add_argument('--dpi',type=int,default=140)
    a=p.parse_args(); pdf,pages=render(a.source,a.output_dir,a.dpi)
    print(pdf);print(*pages,sep='\n')
