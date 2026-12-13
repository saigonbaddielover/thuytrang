#!/usr/bin/env python3
"""Export one approved DOCX/PDF, or combine an explicit ordered list."""
import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image,ImageChops
from file_policy import check_output
from render_exam_preview import command,render

def pages(pdf):
    info=subprocess.check_output([command('pdfinfo'),str(pdf)],text=True,timeout=30)
    return int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))

def text_pages(pdf):
    data=subprocess.check_output([command('pdftotext'),'-layout',str(pdf),'-'],timeout=90)
    return [b'\n'.join(line.rstrip() for line in p.splitlines()).strip() for p in data.split(b'\f')[:-1]]

def export(sources,output,force=False,dpi=150):
    sources=[Path(p).resolve(strict=True) for p in sources]
    if not sources or len(set(sources))!=len(sources):raise ValueError('Provide a nonempty, unique, explicitly ordered source list')
    if any(p.suffix.lower() not in ('.docx','.pdf') for p in sources):raise ValueError('Only DOCX/PDF inputs')
    output=check_output(output,*sources,force=force)
    if output.suffix.lower()!='.pdf':raise ValueError('Expected PDF output')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        t=Path(tmp);pdfs=[];expected=[]
        for i,source in enumerate(sources):
            pdf,imgs=render(source,t/str(i),dpi)
            pdfs.append(pdf);expected.extend(imgs)
        merged=t/'merged.pdf'
        if len(pdfs)==1:shutil.copyfile(pdfs[0],merged)
        else:subprocess.run([command('pdfunite'),*map(str,pdfs),str(merged)],check=True,timeout=120)
        assert pages(merged)==sum(map(pages,pdfs))==len(expected),'PDF page count mismatch'
        if text_pages(merged)!=[page for pdf in pdfs for page in text_pages(pdf)]:
            raise ValueError('Merged PDF text layer differs from the sources')
        _,actual=render(merged,t/'merged-preview',dpi)
        assert len(actual)==len(expected)
        for i,(a,b) in enumerate(zip(expected,actual),1):
            with Image.open(a) as im1,Image.open(b) as im2:
                if im1.size!=im2.size or ImageChops.difference(im1.convert('RGB'),im2.convert('RGB')).getbbox():
                    raise ValueError(f'Merged PDF differs from source page {i}')
        merged.replace(output)
    print(f'{output}: {len(expected)} pages, text and rendered pixel comparison passed')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('sources',nargs='+',type=Path)
    p.add_argument('--output',required=True,type=Path);p.add_argument('--force',action='store_true')
    p.add_argument('--dpi',type=int,default=150)
    a=p.parse_args();export(a.sources,a.output,a.force,a.dpi)
