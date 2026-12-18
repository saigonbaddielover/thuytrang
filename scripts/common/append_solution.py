#!/usr/bin/env python3
import zipfile, re, copy, argparse, tempfile, os, subprocess
from lxml import etree as E
from pathlib import Path
import sys
from diagram_assets import diagram_lines, compile_diagrams
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common"))
from file_policy import check_output
from normalize_docx import normalize, is_solution_title, STYLE, SIZES, FONT, PAPER, PARA, cm, mm
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P='http://schemas.openxmlformats.org/package/2006/relationships'
C='http://schemas.openxmlformats.org/package/2006/content-types'
def q(ns,n):return '{'+ns+'}'+n
def el(n,**attrs):return E.Element(q(W,n),{q(W,k):str(v) for k,v in attrs.items()})
def add(parent,n,**attrs):
    x=el(n,**attrs); parent.append(x);return x
def xml(x):return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
parser=argparse.ArgumentParser(description='Append editable solution to an exam-only DOCX; preserve original body.')
parser.add_argument('exam',type=Path)
parser.add_argument('markdown',type=Path)
parser.add_argument('--output',required=True,type=Path)
parser.add_argument('--title')
parser.add_argument('--force',action='store_true')
args=parser.parse_args()
if args.exam.resolve()==args.output.resolve(): parser.error('Use a separate output; verify before replacing the original')
check_output(args.output,args.exam,args.markdown,force=args.force)
title=args.title or 'LỜI GIẢI - ĐỀ SỐ '+args.exam.stem.removeprefix('de_').replace('_','.')
with zipfile.ZipFile(args.exam) as z: parts={n:z.read(n) for n in z.namelist()}
x=E.fromstring(parts['word/document.xml']); body=x.find(q(W,'body')); sec=body[-1]; assert sec.tag==q(W,'sectPr')
if any(is_solution_title(''.join(t.text or '' for t in p.iter(q(W,'t')))) for p in body.findall(q(W,'p'))): parser.error('Source already contains a solution; use exam-only baseline')
if any(n.startswith('word/solution-') for n in parts): parser.error('Source already contains a solution section')
# Retain all body-level bookmark/range markers from Pandoc. The normalized
# exam-only baseline already includes a terminal paragraph after a table.
original_nodes=list(body)[:-1]
original_xml=[E.tostring(n,method='c14n') for n in original_nodes]
old=copy.deepcopy(sec); body.remove(sec)
markers={q(W,n) for n in ('bookmarkStart','bookmarkEnd','proofErr','commentRangeStart','commentRangeEnd','permStart','permEnd')}
last=next((n for n in reversed(original_nodes) if n.tag not in markers),None)
if last is None:parser.error('Exam body is empty')
if last.tag!=q(W,'p'):parser.error('Normalize and render the exam-only baseline first (terminal paragraph required after a table)')
pp=last.find(q(W,'pPr'))
created_pp=pp is None
if created_pp:pp=el('pPr');last.insert(0,pp)
if pp.find(q(W,'sectPr')) is not None:parser.error('Exam already ends in a section break')
pp.append(old)
# Separate new section, keep original exam section and explicit blank headers.
new=el('sectPr')
rels=E.fromstring(parts['word/_rels/document.xml.rels']); ct=E.fromstring(parts['[Content_Types].xml'])
for kind,tag in [('header','hdr'),('footer','ftr')]:
    rid='rIdSolution'+kind.title();name='solution-'+kind+'.xml'
    E.SubElement(rels,q(P,'Relationship'),Id=rid,Type=R+'/'+kind,Target=name)
    E.SubElement(ct,q(C,'Override'),PartName='/word/'+name,ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.'+kind+'+xml')
    blank=E.Element(q(W,tag),nsmap={'w':W});add(blank,'p');parts['word/'+name]=xml(blank)
    for typ in ('even','default','first'):
        a=add(new,kind+'Reference',type=typ);a.set(q(R,'id'),rid)
add(new,'type',val='nextPage');add(new,'pgSz',w=mm(PAPER['width_mm']),h=mm(PAPER['height_mm']))
add(new,'pgMar',**{k:cm(PAPER['margin_cm']) for k in ('top','right','bottom','left')},header=cm(PAPER['header_footer_cm']),footer=cm(PAPER['header_footer_cm']),gutter=0)
add(new,'cols',space=720)
def para(text,size=2*SIZES["body"],bold=False,italic=False,center=False,keep=False,before=0,after=0,parent=None):
    p=el('p');pr=add(p,'pPr')
    if keep:add(pr,'keepNext')
    add(pr,'spacing',before=before,after=after,line=round(PARA['line_spacing']*240),lineRule='auto')
    if center:add(pr,'jc',val='center')
    # Preserve basic inline Markdown used in approved exam solutions.
    pattern=r'(\*\*(?!\s)[^*]+?(?<!\s)\*\*|(?<!\*)\*(?![\s*])[^*]+?(?<!\s)\*(?!\*)|`[^`]+`)'
    for i,part in enumerate(re.split(pattern,text)):
        if not part:continue
        b=i%2==1 and part.startswith('**') and part.endswith('**')
        it=i%2==1 and not b and part.startswith('*') and part.endswith('*')
        code=i%2==1 and part.startswith('`') and part.endswith('`')
        value=part[2:-2] if b else part[1:-1] if it or code else part
        run=add(p,'r');rp=add(run,'rPr')
        add(rp,'rFonts',ascii=FONT,hAnsi=FONT,eastAsia=FONT,cs=FONT)
        if bold or b:add(rp,'b')
        if italic or it:add(rp,'i')
        add(rp,'sz',val=size);add(rp,'szCs',val=size);add(rp,'lang',val='vi-VN')
        tt=add(run,'t');tt.set('{http://www.w3.org/XML/1998/namespace}space','preserve');tt.text=value
    (body if parent is None else parent).append(p)
# Group lines to keep each debit/credit pair together.
lines=args.markdown.read_text(encoding='utf-8-sig').splitlines()
if not any(line.strip() for line in lines):parser.error('Solution Markdown is empty')
try:
    images=diagram_lines(lines,args.markdown)
    image_nodes=compile_diagrams(images,args.markdown,parts,rels,ct,x)
except ValueError as exc:
    parser.error(str(exc))
# Opt-in single-line display math: compile once to editable Word OMML.
MATH='http://schemas.openxmlformats.org/officeDocument/2006/math'
math_indices=[i for i,l in enumerate(lines) if re.fullmatch(r'\$\$.+\$\$',l.strip())]
if any('$$' in l and i not in math_indices for i,l in enumerate(lines)):
    parser.error('Display math must occupy a single line: $$...$$')
math_nodes={}
if math_indices:
    with tempfile.TemporaryDirectory(prefix='thuytrang-math-') as tmp:
        src=Path(tmp)/'equations.md'; dest=Path(tmp)/'equations.docx'
        src.write_text('\n\n'.join(lines[i].strip() for i in math_indices)+'\n',encoding='utf-8')
        cp=subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','docx',str(src),'-o',str(dest)],
                          capture_output=True,text=True,timeout=90,check=True)
        if cp.stderr.strip():
            parser.error('Pandoc equation conversion warning: '+cp.stderr.strip())
        with zipfile.ZipFile(dest) as z:
            mx=E.fromstring(z.read('word/document.xml'))
        nodes=mx.xpath('//m:oMathPara',namespaces={'m':MATH})
        if len(nodes)!=len(math_indices) or any(not n.xpath('.//m:oMath',namespaces={'m':MATH}) for n in nodes):
            parser.error('Equation conversion did not preserve all display math blocks')
        math_nodes=dict(zip(math_indices,nodes))
def equation(node,keep=False):
    p=el('p');pr=add(p,'pPr')
    if keep:add(pr,'keepNext')
    add(pr,'spacing',before=40,after=80,line=280,lineRule='auto')
    add(pr,'jc',val='center')
    rp=add(pr,'rPr');add(rp,'sz',val=2*SIZES['equation']);add(rp,'szCs',val=2*SIZES['equation'])
    p.append(copy.deepcopy(node));body.append(p)

def table_rows(start):
    rows=[]; j=start
    while j<len(lines) and lines[j].strip().startswith('|'):
        cells=[c.strip() for c in lines[j].strip().strip('|').split('|')]
        if not all(re.fullmatch(r':?-{3,}:?',c) for c in cells): rows.append(cells)
        j+=1
    if not rows or any(len(r)!=len(rows[0]) for r in rows): parser.error('Invalid rectangular Markdown table')
    return rows,j
def table(rows):
    tbl=el('tbl');pr=add(tbl,'tblPr');add(pr,'tblW',w=0,type='auto')
    borders=add(pr,'tblBorders')
    for side in ('top','left','bottom','right','insideH','insideV'):add(borders,side,val='single',sz=4,color='808080')
    grid=add(tbl,'tblGrid')
    width=(mm(PAPER['width_mm'])-2*cm(PAPER['margin_cm']))//len(rows[0])
    for _ in rows[0]:add(grid,'gridCol',w=width)
    for k,row in enumerate(rows):
        tr=add(tbl,'tr');trpr=add(tr,'trPr');add(trpr,'cantSplit')
        if k==0:add(trpr,'tblHeader')
        for cell in row:
            tc=add(tr,'tc');tcpr=add(tc,'tcPr');add(tcpr,'tcW',w=width,type='dxa')
            if k==0:add(tcpr,'shd',fill='E7E7E7')
            para(cell,size=2*SIZES["table"],bold=k==0,parent=tc)
    body.append(tbl)
# Emit the title once, even when Markdown starts with blank lines or a
# heading. Never consume the first real question or formula.
para(title,size=2*SIZES["solution_title"],bold=True,center=True,keep=True,after=140)
first=next((i for i,l in enumerate(lines) if l.strip() and l.strip()!='---'),None)
skip_title=None
if first is not None:
    candidate=re.sub(r'^#{1,6}\s+','',lines[first].strip())
    if candidate.casefold()=='lời giải' or is_solution_title(candidate) or re.fullmatch(r'Đề\s+\d+[.\d]*',candidate,re.I):
        skip_title=first
skip_until=0
for i,raw in enumerate(lines):
    if i<skip_until or i==skip_title: continue
    line=raw.strip()
    if not line or line=='---':continue
    if i in image_nodes:
        body.append(image_nodes[i]);continue
    if i in math_nodes:
        nxt=next((j for j in range(i+1,len(lines)) if lines[j].strip()),-1)
        equation(math_nodes[i],keep=nxt in math_nodes);continue
    if line.startswith('|'):
        rows,skip_until=table_rows(i);table(rows);continue
    if line.startswith('#') and re.match(r'^#{1,6} ',line):
        level=len(line)-len(line.lstrip('#'))
        para(line.lstrip('#').strip(),size=2*SIZES["section"] if level==1 else 2*SIZES["question"],bold=True,keep=True,before=160 if level==1 else 100,after=60);continue
    if re.match(r'^\*Câu \d+\.\d+\*',line):
        para(line.replace('*',''),bold=True,keep=True,before=100);continue
    if re.match(r'^- .NV\d+.',line):
        para(line.replace(chr(96),''),bold=True,keep=True,before=120);continue
    if re.fullmatch(r'[a-z]\)',line):
        para(line,keep=True);continue
    nxt=next((j for j in range(i+1,len(lines)) if lines[j].strip()),-1)
    para(line,keep=line.startswith('Nợ TK') or (line.endswith(':') and nxt in math_nodes),italic=line.startswith('(Giả định'))
body.append(new)
parts['word/document.xml']=xml(x);parts['word/_rels/document.xml.rels']=xml(rels);parts['[Content_Types].xml']=xml(ct)
# Verify all original nodes, excluding only the added section break.
pp.remove(old)
if created_pp:last.remove(pp)
assert original_xml==[E.tostring(n,method='c14n') for n in original_nodes], 'Exam XML changed'
# Serialized document above contains the section break; the following
# normalizer preserves the content while applying the common style.
args.output.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=args.output.resolve().parent) as tmp:
    dest=Path(tmp)/'combined.docx'
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        for n,b in parts.items():z.writestr(n,b)
    normalize(dest,args.output,force=args.force)
print('Original exam text verified; styled merged DOCX generated:',args.output)
