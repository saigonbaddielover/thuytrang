#!/usr/bin/env python3
"""Simplify administrative exam layout without changing questions or solutions."""
import argparse, re, tempfile, zipfile
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"common"))
from file_policy import check_output
from normalize_docx import normalize, is_solution_title, STYLE, SIZES, FONT, PAPER, PARA, cm, mm
from lxml import etree as E

W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS={'w':W}
def q(n): return '{'+W+'}'+n
def xml(x): return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
def txt(node): return ''.join(node.xpath('.//w:t/text()',namespaces=NS))
def normalized(node):
    return re.sub(r'\s+',' ',''.join(n.text or '' if n.tag==q('t') else ' ' for n in node.xpath('.//w:t|.//w:br|.//w:tab',namespaces=NS))).strip()
def new(parent,n,**attrs):
    return E.SubElement(parent,q(n),{q(k):str(v) for k,v in attrs.items()})
def heading(text,sz,bold=True,after=80):
    p=E.Element(q('p')); pp=new(p,'pPr');new(pp,'keepNext');new(pp,'spacing',before=0,after=after,line=260,lineRule='auto');new(pp,'jc',val='center')
    r=new(p,'r'); rp=new(r,'rPr');new(rp,'rFonts',ascii=FONT,hAnsi=FONT,eastAsia=FONT,cs=FONT)
    if bold:new(rp,'b')
    new(rp,'sz',val=sz);new(rp,'szCs',val=sz);new(r,'t').text=text
    return p

def simplify(source, output, subject, code, basis=None, force=False):
    check_output(output,source,force=force)
    with zipfile.ZipFile(source) as z: parts={n:z.read(n) for n in z.namelist()}
    x=E.fromstring(parts['word/document.xml']); body=x.find(q('body'))
    children=list(body)
    solution_index=next((i for i,n in enumerate(children) if is_solution_title(txt(n))),len(children)-1)
    # Preserve the solution's XML and section setup, and the entire question text.
    solution=[E.tostring(n,method='c14n') for n in children[solution_index:]]
    exam=children[:solution_index]
    if exam and txt(exam[0]).strip().upper().startswith('MÔN THI:'): raise ValueError('Already simplified')
    if exam and re.fullmatch(r'ĐỀ SỐ\s*[:]?\s*[\d.]+',txt(exam[0]).strip(),re.I):
        body.remove(exam.pop(0))
    baseline=[normalized(n) for n in exam]
    for p in exam:
        for b in p.xpath('.//w:pageBreakBefore|.//w:br[@w:type="page"]|.//w:lastRenderedPageBreak',namespaces=NS): b.getparent().remove(b)
        # Original hard wraps reflect the photographed line width, not content.
        for b in p.xpath('.//w:br[not(@w:type) or @w:type="textWrapping"]',namespaces=NS):
            t=E.Element(q('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=' ';b.getparent().replace(b,t)
        # Keep heading/point allocation with the next paragraph.
        if p.tag==q('p') and re.match(r'^(?:Câu\s+\d+\s*[:.]?\s*\(\s*\d|Phần\s+[IVX]+\.)',txt(p).strip(),re.I):
            pp=p.find(q('pPr'))
            if pp is None: pp=E.Element(q('pPr'));p.insert(0,pp)
            if pp.find(q('keepNext')) is None: pp.insert(0,E.Element(q('keepNext')))
    assert baseline==[normalized(n) for n in exam], 'Question text changed'
    # Existing final exam section may be in the last question paragraph (combined doc).
    exam_sections=[n for p in exam for n in p.xpath('.//w:sectPr',namespaces=NS)]
    if not exam_sections: exam_sections=[body[-1]]
    for sec in exam_sections:
        for n in list(sec):
            if n.tag in {q('headerReference'),q('footerReference'),q('titlePg')}:sec.remove(n)
        mar=sec.find(q('pgMar'))
        if mar is None:mar=new(sec,'pgMar')
        for k,v in {'top':1000,'bottom':1000,'header':450,'footer':450}.items():mar.set(q(k),str(v))
    for idx,p in enumerate([heading('MÔN THI: '+subject.upper(),2*SIZES['subject'],after=45),heading('ĐỀ SỐ '+code,2*SIZES['exam_code'],after=160)]+([heading('Chế độ tài khoản: Thông tư 107/2017/TT-BTC.',2*SIZES['note'],False,120)] if basis else [])):body.insert(idx,p)
    if solution_index<len(children)-1:
        assert solution==[E.tostring(n,method='c14n') for n in children[solution_index:]], 'Solution XML changed'
    # Clear unused original header/footer XML (avoid retaining administrative text).
    for n in list(parts):
        if re.fullmatch(r'word/(?:header|footer)\d+\.xml',n):
            root=E.fromstring(parts[n])
            for child in list(root):root.remove(child)
            new(root,'p');parts[n]=xml(root)
    parts['word/document.xml']=xml(x)
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.resolve().parent) as tmp:
        dest=Path(tmp)/'out.docx'
        with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
            for n,b in parts.items():z.writestr(n,b)
        normalize(dest,output,force=force)
    print(source, '->',output, 'question paragraphs verified:',len(exam),'solution content preserved:',solution_index<len(children)-1)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--subject',required=True);p.add_argument('--code',required=True);p.add_argument('--tt107',action='store_true');p.add_argument('--force',action='store_true')
    a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('Use separate output for QA')
    simplify(a.source,a.output,a.subject,a.code,a.tt107,a.force)
