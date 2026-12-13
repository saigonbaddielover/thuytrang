#!/usr/bin/env python3
"""EXIF-aware image crop and resize for reading exam photos."""
import argparse
from pathlib import Path
from PIL import Image,ImageOps
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common"))
from file_policy import check_output, IMAGE_EXTENSIONS
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('source',type=Path);p.add_argument('output',type=Path)
p.add_argument('--crop',nargs=4,type=int,metavar=('X','Y','W','H'));p.add_argument('--scale',type=float,default=1)
p.add_argument('--grayscale',action='store_true');p.add_argument('--levels',nargs=2,type=int,metavar=('BLACK','WHITE'))
p.add_argument('--force',action='store_true')
a=p.parse_args()
check_output(a.output,a.source,force=a.force)
if a.source.suffix.lower() not in IMAGE_EXTENSIONS or a.output.suffix.lower()!='.png':p.error('Supported image source and PNG output required')
if a.scale<=0:p.error('Scale must be positive')
with Image.open(a.source) as src:
    im=ImageOps.exif_transpose(src).convert('RGB')
    if a.crop:
        x,y,w,h=a.crop
        if min(x,y)<0 or min(w,h)<=0 or x+w>im.width or y+h>im.height:p.error('Crop outside source')
        im=im.crop((x,y,x+w,y+h))
    if a.grayscale:im=ImageOps.grayscale(im)
    if a.levels:
        lo,hi=a.levels
        if not 0<=lo<hi<=255:p.error('Invalid levels')
        im=im.point([max(0,min(255,round((i-lo)*255/(hi-lo)))) for i in range(256)]*len(im.getbands()))
    if a.scale!=1:im=im.resize((max(1,round(im.width*a.scale)),max(1,round(im.height*a.scale))),Image.Resampling.LANCZOS)
    a.output.parent.mkdir(parents=True,exist_ok=True);im.save(a.output);print(a.output,im.size)
