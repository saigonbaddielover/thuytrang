#!/usr/bin/env python3
"""Apply the shared exam design system to OOXML without changing question/answer content."""
import argparse
import copy
import json
import re
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P = 'http://schemas.openxmlformats.org/package/2006/relationships'
C = 'http://schemas.openxmlformats.org/package/2006/content-types'
NS = {'w': W, 'm': M}
CONFIG = Path(__file__).resolve().parents[1] / 'config/document_style.json'
STYLE = json.loads(CONFIG.read_text(encoding='utf-8'))
SIZES = STYLE['sizes_pt']
FONT = STYLE['font_family']
PAPER = STYLE['paper']
PARA = STYLE['paragraph']
Q = lambda n: '{'+W+'}'+n
twip = lambda pt: round(pt*20)
cm = lambda v: round(v/2.54*1440)
mm = lambda v: round(v/25.4*1440)
SIZE = lambda role: str(round(SIZES[role]*2))
LINE = str(round(PARA['line_spacing']*240))
AFTER = str(twip(PARA['after_pt']))
BEFORE = str(twip(PARA['heading_before_pt']))
PP_ORDER = 'pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange'.split()
SP_ORDER = 'headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter docGrid printerSettings sectPrChange'.split()

def xml(x):
    return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)

def get(parent, name, order=None):
    found = parent.find(Q(name))
    if found is not None:
        return found
    n = E.Element(Q(name))
    if order and name in order:
        rank=order.index(name)
        for i,c in enumerate(parent):
            local=E.QName(c).localname
            if local in order and order.index(local)>rank:
                parent.insert(i,n)
                return n
    parent.append(n)
    return n

def setv(parent,name,**attrs):
    n=get(parent,name)
    n.attrib.clear()
    n.attrib.update({Q(k):str(v) for k,v in attrs.items()})
    return n

def remove(parent,name):
    for n in parent.findall(Q(name)):
        parent.remove(n)

def rprops(rp,role,bold=None,math=False):
    if not math:
        setv(rp,'rFonts',ascii=FONT,hAnsi=FONT,eastAsia=FONT,cs=FONT)
    setv(rp,'sz',val=SIZE(role));setv(rp,'szCs',val=SIZE(role))
    setv(rp,'color',val=STYLE['font_color'])
    if bold is not None:
        setv(rp,'b',val='1' if bold else '0');setv(rp,'bCs',val='1' if bold else '0')
    return rp

def paragraph_props(p):
    pp=p.find(Q('pPr'))
    if pp is None:
        pp=E.Element(Q('pPr'));p.insert(0,pp)
    return pp

def run_props(r):
    rp=r.find(Q('rPr'))
    if rp is None:
        rp=E.Element(Q('rPr'));r.insert(0,rp)
    return rp

def text(p):
    return ''.join(p.xpath('.//w:t/text()',namespaces=NS))

def classify(p, solution, kind):
    t=text(p).strip()
    if p.xpath('./m:oMathPara|./m:oMath',namespaces=NS): return 'equation',None
    if p.xpath('ancestor::w:tc',namespaces=NS): return 'table',None
    if re.match(r'^MÔN THI\s*:',t,re.I): return 'subject',None
    if re.match(r'^ĐỀ SỐ\b',t,re.I): return 'exam_code',None
    if t.startswith('LỜI GIẢI –'): return 'solution_title',None
    if re.match(r'^Chế độ tài khoản\s*:',t,re.I): return 'note',None
    if re.match(r'^Phần\s+[IVX]+\b',t,re.I): return 'section',None
    # Exam question label may share its paragraph with the question body.
    if not solution and re.match(r'^Câu\s+\d+\b',t,re.I):
        m=re.match(r'^\s*Câu\s+\d+\s*[:.]?\s*(?:\([^)]*điểm[^)]*\)\s*[:.]?\s*)?',text(p),re.I)
        if m and text(p)[m.end():].strip():
            return 'body',m.end()
        return 'question',None
    if solution and (re.match(r'^Câu\s+\d+\b',t,re.I) or re.match(r'^-?\s*NV\s*\d+\s*:',t,re.I)):
        return 'question',None
    if solution and re.match(r'^[ab]\)\s*Trái phiếu',t,re.I): return 'question',None
    if solution and re.fullmatch(r'(Lợi thế|Bất lợi|Vai trò):',t,re.I): return 'question',None
    return 'body',None

def content_signature(x):
    """Preserve ordered body text, tabs, breaks (except rendered pagination), and math structure."""
    body=x.find(Q('body'))
    result=[]
    for p in body.xpath('.//w:p',namespaces=NS):
        tokens=[]
        for n in p.xpath('.//w:t|.//w:tab|.//w:br|.//m:t',namespaces=NS):
            tag=E.QName(n).localname
            if tag=='t':
                key='math' if E.QName(n).namespace==M else 'text'
                if tokens and tokens[-1][0]==key:tokens[-1]=(key,tokens[-1][1]+(n.text or ''))
                else:tokens.append((key,n.text or ''))
            else:tokens.append((tag,tuple(sorted(n.attrib.items()))))
        result.append(tuple(tokens))
    return result

def math_signature(x):
    def structure(n):
        if E.QName(n).namespace==W and E.QName(n).localname=='rPr': return None
        return (n.tag,tuple(sorted(n.attrib.items())),n.text or '',tuple(v for c in n if (v:=structure(c)) is not None))
    return [structure(n) for n in x.xpath('//m:oMathPara|//m:oMath[not(ancestor::m:oMathPara)]',namespaces=NS)]

def apply_paragraph(p,solution,kind):
    role,split=classify(p,solution,kind)
    pp=paragraph_props(p)
    sp=get(pp,'spacing',PP_ORDER);sp.attrib.clear()
    heading=role in ('subject','exam_code','solution_title','section','question') or split is not None
    for k,v in {'before':BEFORE if heading and role not in ('subject','exam_code','solution_title') else '0',
                'after':AFTER,'line':LINE,'lineRule':'auto'}.items():
        sp.set(Q(k),v)
    get(pp,'widowControl',PP_ORDER).set(Q('val'),'1')
    if solution and role=='section' and PARA.get('math_section_new_page') and re.match(r'^Phần\s+[IVX]+\.\s*Bài tập',text(p).strip(),re.I) and p.xpath('following-sibling::w:p[.//m:oMath]',namespaces=NS):
        get(pp,'pageBreakBefore',PP_ORDER).set(Q('val'),'1')
    if heading or text(p).strip().startswith('Nợ TK'):
        get(pp,'keepNext',PP_ORDER).set(Q('val'),'1')
    # Titles centered; ordinary text and headings align left. Keep table cell alignment if present.
    if role in ('subject','exam_code','solution_title','equation'):
        get(pp,'jc',PP_ORDER).set(Q('val'),'center')
    elif role!='table':
        get(pp,'jc',PP_ORDER).set(Q('val'),'left')
    # Explicit paragraph-mark size prevents old inherited font sizes affecting line height.
    rprops(get(pp,'rPr',PP_ORDER),role,True if heading and split is None else None,math=role=='equation')
    pos=0
    for r in list(p.xpath('.//w:r[not(ancestor::m:oMath)]',namespaces=NS)):
        if not r.xpath('./w:t|./w:tab|./w:br',namespaces=NS):continue
        rt=''.join(r.xpath('./w:t/text()',namespaces=NS))
        n=len(rt)
        # Split a simple text run only if the label and prompt have different roles.
        if split is not None and pos<split<pos+n and len(r.xpath('./w:t',namespaces=NS))==1 and all(c.tag in (Q('rPr'),Q('t')) for c in r):
            right=copy.deepcopy(r)
            leftt=r.find(Q('t'));rightt=right.find(Q('t'))
            leftt.text=rt[:split-pos];rightt.text=rt[split-pos:]
            for t in (leftt,rightt): t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
            r.addnext(right)
            rprops(run_props(r),'question',True)
            rprops(run_props(right),'body',False)
        elif split is not None:
            rprops(run_props(r),'question' if pos<split else 'body',pos<split)
        else:
            rprops(run_props(r),role,True if heading else None,math=role=='equation')
        pos+=n
    # Preserve OMML and its math font; size is explicit on each math run.
    for r in p.xpath('.//m:r',namespaces=NS):
        rp=r.find(Q('rPr'))
        if rp is None:
            rp=E.Element(Q('rPr'))
            mrp=r.find('{'+M+'}rPr')
            r.insert(1 if mrp is not None else 0,rp)
        rprops(rp,'equation',math=True)

def keep_exam_choices(body):
    """Keep short MCQ prompts and option groups together rather than orphan an answer."""
    ps=[]
    for block in body:
        if block.tag!=Q('p'):continue
        if text(block).strip().startswith('LỜI GIẢI –'):break
        ps.append(block)
    option=lambda p: bool(re.match(r'^\s*[A-H]\s*[.)]',text(p)))
    i=0
    while i<len(ps):
        if not option(ps[i]):i+=1;continue
        j=i+1
        while j<len(ps) and option(ps[j]):j+=1
        start=i
        if j-i>=2:
            # A short group can stay intact; don't force an entire long problem to one page.
            for k in range(i-1,max(-1,i-4),-1):
                t=text(ps[k]).strip()
                if option(ps[k]) or re.match(r'^Phần\s+[IVX]+',t,re.I):break
                start=k
                if re.match(r'^Câu\s+\d+',t,re.I):break
            group=ps[start:j]
            if len(group)<=10 and sum(len(text(p)) for p in group)<=1600:
                for p in group[:-1]:
                    get(paragraph_props(p),'keepNext',PP_ORDER).set(Q('val'),'1')
                get(paragraph_props(group[-1]),'keepNext',PP_ORDER).set(Q('val'),'0')
                for p in ps[i:j]:get(paragraph_props(p),'keepLines',PP_ORDER).set(Q('val'),'1')
        i=j

def apply_tables(body):
    width=mm(PAPER['width_mm'])-2*cm(PAPER['margin_cm'])
    for tbl in body.xpath('.//w:tbl',namespaces=NS):
        pr=tbl.find(Q('tblPr'))
        if pr is None:pr=E.Element(Q('tblPr'));tbl.insert(0,pr)
        setv(pr,'tblW',w=width,type='dxa')
        setv(pr,'tblLayout',type='fixed')
        borders=get(pr,'tblBorders')
        for side in ('top','left','bottom','right','insideH','insideV'):
            setv(borders,side,val='single',sz=4,color=STYLE['table']['border_color'])
        cols=tbl.xpath('./w:tblGrid/w:gridCol',namespaces=NS)
        if not cols:continue
        old=[max(1,int(c.get(Q('w'),'1'))) for c in cols]
        widths=[round(width*v/sum(old)) for v in old]
        widths[-1]+=width-sum(widths)
        for c,v in zip(cols,widths):c.set(Q('w'),str(v))
        for i,row in enumerate(tbl.xpath('./w:tr',namespaces=NS)):
            trpr=row.find(Q('trPr'))
            if trpr is None:trpr=E.Element(Q('trPr'));row.insert(0,trpr)
            setv(trpr,'cantSplit',val=1)
            if i==0:setv(trpr,'tblHeader',val=1)
            col=0
            for cell in row.xpath('./w:tc',namespaces=NS):
                tcpr=cell.find(Q('tcPr'))
                if tcpr is None:tcpr=E.Element(Q('tcPr'));cell.insert(0,tcpr)
                span=tcpr.find(Q('gridSpan'));count=int(span.get(Q('val'))) if span is not None else 1
                setv(tcpr,'tcW',w=sum(widths[col:col+count]),type='dxa');col+=count
                if i==0:
                    setv(tcpr,'shd',fill=STYLE['table']['header_fill'])
                    for r in cell.xpath('.//w:r[w:t]',namespaces=NS):rprops(run_props(r),'table',True)

def apply_sections(parts,x):
    sections=x.xpath('//w:sectPr',namespaces=NS)
    if not sections:return
    rels=E.fromstring(parts['word/_rels/document.xml.rels'])
    ct=E.fromstring(parts['[Content_Types].xml'])
    name='style-page-footer.xml'
    target=name
    rel=next((r for r in rels if r.get('Target')==target and r.get('Type')==R+'/footer'),None)
    if rel is None:
        used={r.get('Id') for r in rels};rid='rIdStylePageFooter'
        if rid in used:raise ValueError('Footer relationship name collision')
        rel=E.SubElement(rels,'{'+P+'}Relationship',Id=rid,Type=R+'/footer',Target=target)
    rid=rel.get('Id')
    if not any(n.get('PartName')=='/word/'+name for n in ct):
        E.SubElement(ct,'{'+C+'}Override',PartName='/word/'+name,ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml')
    footer=E.Element(Q('ftr'),nsmap={'w':W})
    p=E.SubElement(footer,Q('p'));pp=E.SubElement(p,Q('pPr'))
    setv(pp,'spacing',before=0,after=0,line=240,lineRule='auto')
    setv(pp,'jc',val=STYLE['page_number']['alignment'])
    rprops(get(pp,'rPr'), 'page_number')
    fld=E.SubElement(p,Q('fldSimple'),{Q('instr'):'PAGE'})
    r=E.SubElement(fld,Q('r'));rprops(run_props(r),'page_number')
    E.SubElement(r,Q('t')).text='1'
    parts['word/'+name]=xml(footer)
    for i,sec in enumerate(sections):
        remove(sec,'footerReference')
        for typ in ('default','even','first'):
            n=E.Element(Q('footerReference'),{Q('type'):typ,'{'+R+'}id':rid})
            sec.insert(len(sec.findall(Q('headerReference'))),n)
        sz=get(sec,'pgSz',SP_ORDER);sz.attrib.clear()
        sz.set(Q('w'),str(mm(PAPER['width_mm'])));sz.set(Q('h'),str(mm(PAPER['height_mm'])))
        mar=get(sec,'pgMar',SP_ORDER);mar.attrib.clear()
        for k in ('left','right','top','bottom'):mar.set(Q(k),str(cm(PAPER['margin_cm'])))
        for k in ('header','footer'):mar.set(Q(k),str(cm(PAPER['header_footer_cm'])))
        mar.set(Q('gutter'),'0')
        remove(sec,'pgNumType')
        if i==0 and STYLE['page_number']['restart_per_exam']:
            get(sec,'pgNumType',SP_ORDER).set(Q('start'),'1')
    parts['word/_rels/document.xml.rels']=xml(rels)
    parts['[Content_Types].xml']=xml(ct)

def normalize(source,output,kind='auto',force=False):
    source,output=Path(source),Path(output)
    if source.resolve()==output.resolve():raise ValueError('Use a separate output for QA')
    if output.exists() and not force:raise FileExistsError(output)
    with ZipFile(source) as z:
        if z.testzip() is not None:raise ValueError('Invalid source DOCX')
        parts={n:z.read(n) for n in z.namelist()}
    x=E.fromstring(parts['word/document.xml']);body=x.find(Q('body'))
    baseline=content_signature(x);math=math_signature(x)
    solution=kind=='solution'
    if kind=='auto':
        first=next((text(p).strip() for p in body.findall(Q('p')) if text(p).strip()),'')
        solution=bool(re.match(r'^Đề\s+\d',first,re.I))
    for block in body:
        if block.tag==Q('p') and text(block).strip().startswith('LỜI GIẢI –'):solution=True
        ps=[block] if block.tag==Q('p') else block.xpath('.//w:p',namespaces=NS)
        for p in ps:apply_paragraph(p,solution,kind)
    if kind!='solution':keep_exam_choices(body)
    apply_tables(body);apply_sections(parts,x)
    assert baseline==content_signature(x),'Body content changed'
    assert math==math_signature(x),'Equation structure changed'
    parts['word/document.xml']=xml(x)
    # Set document defaults and paragraph styles so any subsequently typed text uses the same font.
    if 'word/styles.xml' in parts:
        styles=E.fromstring(parts['word/styles.xml'])
        defaults=get(styles,'docDefaults');rdef=get(get(defaults,'rPrDefault'),'rPr');rprops(rdef,'body')
        pdef=get(get(defaults,'pPrDefault'),'pPr')
        setv(pdef,'spacing',after=AFTER,line=LINE,lineRule='auto')
        for st in styles.xpath('./w:style[@w:type="paragraph"]',namespaces=NS):
            if st.get(Q('styleId')) in ('Normal','BodyText','FirstParagraph','Compact'):
                rprops(get(st,'rPr'),'body')
        parts['word/styles.xml']=xml(styles)
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.resolve().parent) as tmp:
        dst=Path(tmp)/'styled.docx'
        with ZipFile(dst,'w',ZIP_DEFLATED) as z:
            for n,v in parts.items():z.writestr(n,v)
        with ZipFile(dst) as z:assert z.testzip() is None
        dst.replace(output)
    print('Style applied:',source,'->',output,'paragraphs',len(baseline),'equations',len(math))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--kind',choices=['auto','exam','solution'],default='auto');p.add_argument('--force',action='store_true')
    a=p.parse_args();normalize(a.source,a.output,a.kind,a.force)
