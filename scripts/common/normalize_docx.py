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
CHARACTER = STYLE['character']
TABLE = STYLE['table']
LIST = STYLE['list']
SEMANTIC = STYLE['semantic_styles']
Q = lambda n: '{'+W+'}'+n
twip = lambda pt: round(pt*20)
cm = lambda v: round(v/2.54*1440)
mm = lambda v: round(v/25.4*1440)
SIZE = lambda role: str(round(SIZES.get(role,SIZES['body'])*2))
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
        setv(rp,'spacing',val=twip(CHARACTER['spacing_pt']))
        setv(rp,'w',val=CHARACTER['scale_percent'])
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

def is_solution_title(t):
    return bool(re.match(r'^LỜI GIẢI(?:\s*[-–—]\s*|\s+)(?:ĐỀ\b|\d)',t.strip(),re.I))

def all_bold(p):
    runs=p.xpath('.//w:r[w:t]',namespaces=NS)
    return bool(runs) and all(r.xpath('./w:rPr/w:b[not(@w:val="0" or @w:val="false" or @w:val="off")]',namespaces=NS) for r in runs if text(r).strip())

def list_level(p):
    num=p.find(Q('pPr'))
    if num is None:return None
    num=num.find(Q('numPr'))
    if num is None:return None
    nid=num.find(Q('numId'))
    if nid is None or nid.get(Q('val'))=='0':return None
    lev=num.find(Q('ilvl'))
    return int(lev.get(Q('val'),'0')) if lev is not None else 0

def literal_marker(p):
    # Avoid automatic renumbering of multi-column prompts or embedded line breaks.
    if p.xpath('.//w:tab[not(ancestor::w:pPr)]|.//w:br|.//w:drawing|.//m:oMath',namespaces=NS):return None
    t=text(p)
    m=re.match(r'^([ \t]*)([-•+])\s+(?=\S)',t)
    if m:return ('bullet',1,LIST['bullet_character'],m.end())
    m=re.match(r'^\s*(\d{1,3}|[A-Za-z])([.)])(?:\s+|(?<=[.)])(?=[A-ZÀ-Ỹ]))(?=\S)',t)
    if not m:return None
    label,sep=m.group(1),m.group(2)
    fmt='decimal' if label.isdigit() else ('upperLetter' if label.isupper() else 'lowerLetter')
    start=int(label) if label.isdigit() else ord(label.lower())-96
    # Do not change a leading-zero label (e.g. 01.) or a zero identifier.
    if start<1 or (label.isdigit() and str(start)!=label):return None
    return (fmt,start,'%1'+sep,m.end())

def strip_marker(p,n):
    before=text(p); remaining=n
    for node in p.xpath('.//w:t',namespaces=NS):
        t=node.text or '';k=min(remaining,len(t))
        if k:
            node.text=t[k:]
            node.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
        remaining-=k
        if remaining==0:break
    assert remaining==0 and text(p)==before[n:],'List conversion changed content'

def list_indent(level):
    return cm(LIST['text_cm']+level*LIST['level_step_cm']),cm(LIST['text_cm']-LIST['marker_cm'])

def set_list_layout(pp,level):
    left,hanging=list_indent(level)
    ind=get(pp,'ind',PP_ORDER);ind.attrib.clear()
    ind.set(Q('left'),str(left));ind.set(Q('hanging'),str(hanging))
    tabs=get(pp,'tabs',PP_ORDER)
    for c in list(tabs):tabs.remove(c)
    E.SubElement(tabs,Q('tab'),{Q('val'):'num',Q('pos'):str(left)})

class NativeLists:
    def __init__(self,parts):
        self.parts=parts
        self.root=E.fromstring(parts['word/numbering.xml']) if 'word/numbering.xml' in parts else E.Element(Q('numbering'),nsmap={'w':W})
        self.aid=max([int(n.get(Q('abstractNumId'))) for n in self.root.findall(Q('abstractNum'))]+[-1])+1
        self.nid=max([int(n.get(Q('numId'))) for n in self.root.findall(Q('num'))]+[0])+1
        self.defs={}
        self.previous=None
        # Preserve existing format/start/sequence; standardize only glyph and indentation.
        for lvl in self.root.xpath('.//w:lvl',namespaces=NS):
            fmt=lvl.find(Q('numFmt'))
            if fmt is not None and fmt.get(Q('val'))=='bullet':
                setv(lvl,'lvlText',val=LIST['bullet_character'])
            if fmt is not None:
                rp=get(lvl,'rPr');setv(rp,'rFonts',ascii=FONT,hAnsi=FONT,eastAsia=FONT,cs=FONT)
            level=int(lvl.get(Q('ilvl'),'0'))
            set_list_layout(get(lvl,'pPr'),level)

    def reset(self):self.previous=None

    def add(self,p,marker):
        fmt,start,pattern,length=marker
        key=(fmt,pattern)
        if key not in self.defs:
            aid=self.aid;self.aid+=1;self.defs[key]=aid
            a=E.Element(Q('abstractNum'),{Q('abstractNumId'):str(aid)})
            setv(a,'multiLevelType',val='singleLevel')
            lvl=E.SubElement(a,Q('lvl'),{Q('ilvl'):'0'})
            setv(lvl,'start',val=1);setv(lvl,'numFmt',val=fmt)
            setv(lvl,'suff',val='tab');setv(lvl,'lvlText',val=pattern);setv(lvl,'lvlJc',val='left')
            set_list_layout(get(lvl,'pPr'),0)
            rp=get(lvl,'rPr');setv(rp,'rFonts',ascii=FONT,hAnsi=FONT,eastAsia=FONT,cs=FONT)
            first=self.root.find(Q('num'))
            if first is None:self.root.append(a)
            else:first.addprevious(a)
        if self.previous and self.previous[0]==key and (fmt=='bullet' or self.previous[1]+1==start):
            nid=self.previous[2]
        else:
            nid=self.nid;self.nid+=1
            n=E.SubElement(self.root,Q('num'),{Q('numId'):str(nid)})
            setv(n,'abstractNumId',val=self.defs[key])
            if fmt!='bullet':
                o=E.SubElement(n,Q('lvlOverride'),{Q('ilvl'):'0'})
                setv(o,'startOverride',val=start)
        np=get(paragraph_props(p),'numPr',PP_ORDER)
        setv(np,'ilvl',val=0);setv(np,'numId',val=nid)
        strip_marker(p,length)
        self.previous=(key,start,nid)

    def save(self):
        if not self.root.findall(Q('num')) and 'word/numbering.xml' not in self.parts:return
        self.parts['word/numbering.xml']=xml(self.root)
        rels=E.fromstring(self.parts['word/_rels/document.xml.rels'])
        if not any(n.get('Type')==R+'/numbering' for n in rels):
            rid='rIdStyleNumbering'
            assert not any(n.get('Id')==rid for n in rels)
            E.SubElement(rels,'{'+P+'}Relationship',Id=rid,Type=R+'/numbering',Target='numbering.xml')
        self.parts['word/_rels/document.xml.rels']=xml(rels)
        ct=E.fromstring(self.parts['[Content_Types].xml'])
        if not any(n.get('PartName')=='/word/numbering.xml' for n in ct):
            E.SubElement(ct,'{'+C+'}Override',PartName='/word/numbering.xml',ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml')
        self.parts['[Content_Types].xml']=xml(ct)

def apply_style_definitions(parts):
    if 'word/styles.xml' not in parts:return
    styles=E.fromstring(parts['word/styles.xml'])
    defaults=get(styles,'docDefaults');rdef=get(get(defaults,'rPrDefault'),'rPr');rprops(rdef,'body')
    pdef=get(get(defaults,'pPrDefault'),'pPr')
    setv(pdef,'spacing',before=0,after=AFTER,line=LINE,lineRule='auto')
    for role,sid in SEMANTIC.items():
        if role=='solution_title':continue
        st=next((n for n in styles.findall(Q('style')) if n.get(Q('styleId'))==sid),None)
        if st is None:
            st=E.SubElement(styles,Q('style'),{Q('type'):'paragraph',Q('styleId'):sid})
            setv(st,'name',val={'Heading1':'heading 1','Heading2':'heading 2','Heading3':'heading 3','BodyText':'Body Text','ListParagraph':'List Paragraph'}.get(sid,sid))
            setv(st,'basedOn',val='Normal')
        heading=role in ('subject','exam_code','section','question','subheading')
        if heading:setv(st,'next',val='BodyText');get(st,'qFormat')
        pp=get(st,'pPr')
        for k in ('numPr','tabs','ind','jc','spacing','keepNext','keepLines','widowControl','outlineLvl'):remove(pp,k)
        setv(pp,'spacing',before=twip(PARA['subheading_before_pt']) if role=='subheading' else (BEFORE if role in ('section','question') else 0),after=AFTER,line=round(TABLE['line_spacing']*240) if role=='table' else LINE,lineRule='auto')
        if role in ('section','question','subheading'):
            get(pp,'outlineLvl',PP_ORDER).set(Q('val'),str({'section':0,'question':1,'subheading':2}[role]))
        if heading:get(pp,'keepNext',PP_ORDER).set(Q('val'),'1')
        get(pp,'widowControl',PP_ORDER).set(Q('val'),'1')
        if role=='body':
            get(pp,'ind',PP_ORDER).set(Q('firstLine'),str(cm(PARA['first_line_cm'])))
        align='center' if role in ('subject','exam_code','equation','page_number') else (PARA['body_alignment'] if role in ('body','list','note') else 'left')
        get(pp,'jc',PP_ORDER).set(Q('val'),align)
        rprops(get(st,'rPr'),role,heading)
    parts['word/styles.xml']=xml(styles)

def classify(p, solution, kind):
    t=text(p).strip()
    if p.xpath('./m:oMathPara|./m:oMath',namespaces=NS): return 'equation',None
    if p.xpath('ancestor::w:tc',namespaces=NS): return 'table',None
    if re.match(r'^MÔN THI\s*:',t,re.I): return 'subject',None
    if re.match(r'^ĐỀ SỐ\b',t,re.I): return 'exam_code',None
    if is_solution_title(t): return 'solution_title',None
    if re.match(r'^(?:Chế độ tài khoản|Căn cứ|Ghi chú)\s*:',t,re.I): return 'note',None
    if re.match(r'^Phần\s+[IVX]+\b',t,re.I): return 'section',None
    # Exam question label may share its paragraph with the question body.
    if not solution and re.match(r'^Câu\s+\d+\b',t,re.I):
        m=re.match(r'^\s*Câu\s+\d+\s*[:.]?\s*(?:\([^)]*điểm[^)]*\)\s*[:.]?\s*)?',text(p),re.I)
        if m and text(p)[m.end():].strip():
            return 'body',m.end()
        return 'question',None
    if solution and (re.match(r'^Câu\s+\d+\b',t,re.I) or re.match(r'^-?\s*NV\s*\d+\s*:',t,re.I)):
        return 'question',None
    if re.match(r'^[a-z]\)\s*Trái phiếu',t,re.I): return 'subheading',None
    if solution and re.fullmatch(r'(Lợi thế|Bất lợi|Vai trò):',t,re.I): return 'subheading',None
    if re.match(r'^[a-z]\)\s+\S',t) and not re.match(r'^[a-z]\)\s*(Đúng|Sai)\b',t,re.I) and (all_bold(p) or p.xpath('./w:pPr/w:pStyle[@w:val="Heading3"]',namespaces=NS)):
        return 'subheading',None
    if t in ('Yêu cầu','Yêu cầu:'):return 'subheading',None
    if list_level(p) is not None:return 'list',None
    if p.xpath('.//w:tab[not(ancestor::w:pPr)]|.//w:br[not(@w:type="page")]',namespaces=NS) or re.match(r'^(?:[- ]*TK\s+\d|Nợ\s+TK|Có\s+TK|Đồng thời\s*:|Đồng thời\s+(?:Nợ|Có)|ĐVT\b|Đơn vị tính\b)',t,re.I):
        return 'data',None
    if re.fullmatch(r'[a-z]\)',t):return 'subheading',None
    if literal_marker(p) is not None:return 'list',None
    if len(t)<=90 and (t.endswith(':') or re.match(r'^[=≈]|^[\d,.]+(?:\s*[+*/−–-]\s*[\d,.]+)+',t)):
        return 'data',None
    if not t:return 'data',None
    return 'body',None

def content_signature(x):
    """Preserve ordered body text, tabs, breaks (except rendered pagination), and math structure."""
    body=x.find(Q('body'))
    result=[]
    for p in body.xpath('.//w:p',namespaces=NS):
        tokens=[]
        for n in p.xpath('.//w:t|.//w:tab[not(ancestor::w:pPr)]|.//w:br|.//m:t',namespaces=NS):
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

def omit_solution_question_points(p):
    """Remove a question's point allocation only from solution headings."""
    before=text(p)
    match=re.match(r'^\s*Câu\s+\d+(?:\.\d+)?[.:]?([ \t]*\(\s*\d+(?:[.,]\d+)?\s*điểm\s*\))',before,re.I)
    if not match:return
    a,b=match.span(1)
    if not before[b:].strip():b=len(before)
    pos=0
    for n in p.xpath('.//w:t',namespaces=NS):
        t=n.text or '';end=pos+len(t)
        lo=max(0,a-pos);hi=min(len(t),b-pos)
        if lo<hi:n.text=t[:lo]+t[hi:]
        pos=end
    assert text(p)==before[:a]+before[b:],'Unexpected question heading change'

def normalize_solution_punctuation(p):
    """Replace only the configured punctuation in solution text, not OMML or source exams."""
    replacements=str.maketrans(CHARACTER['solution_punctuation_replacements'])
    for n in p.xpath('.//w:t[not(ancestor::m:oMath) and not(ancestor::m:oMathPara)]',namespaces=NS):
        if n.text:n.text=n.text.translate(replacements)

def clean_prose_spaces(p):
    """Collapse only redundant ASCII spaces in plain prose, preserving all other characters."""
    if p.xpath('.//w:tab[not(ancestor::w:pPr)]|.//w:br|.//m:oMath|.//w:fldChar|.//w:instrText|.//w:drawing',namespaces=NS):
        return
    nodes=p.xpath('.//w:t',namespaces=NS)
    before=''.join(n.text or '' for n in nodes)
    # Avoid rewriting whitespace in paragraphs with layout-like numeric columns.
    if re.search(r'\d {2,}\d',before):return
    expected=re.sub(r' {2,}',' ',before).strip(' ')
    if expected==before:return
    at_start=True
    prior_space=False
    for n in nodes:
        out=[]
        for c in n.text or '':
            if c==' ':
                if at_start or prior_space:continue
                prior_space=True
            else:
                at_start=False
                prior_space=False
            out.append(c)
        n.text=''.join(out)
        n.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    for n in reversed(nodes):
        if n.text:
            n.text=n.text.rstrip(' ')
            break
    assert ''.join(n.text or '' for n in nodes)==expected,'Unexpected prose whitespace change'

def apply_paragraph(p,solution,kind,role_split=None):
    role,split=role_split or classify(p,solution,kind)
    pp=paragraph_props(p)
    sp=get(pp,'spacing',PP_ORDER);sp.attrib.clear()
    heading=role in ('subject','exam_code','solution_title','section','question','subheading') or split is not None
    get(pp,'pStyle',PP_ORDER).set(Q('val'),SEMANTIC['question' if split is not None else role])
    for k,v in {'before':str(twip(PARA['subheading_before_pt'])) if role=='subheading' else (BEFORE if heading and role not in ('subject','exam_code','solution_title') else str(twip(PARA['before_pt']))),
                'after':str(twip(LIST['after_pt'])) if role=='list' else AFTER,'line':str(round(TABLE['line_spacing']*240)) if role=='table' else LINE,'lineRule':'auto'}.items():
        sp.set(Q(k),v)
    get(pp,'widowControl',PP_ORDER).set(Q('val'),'1' if PARA['widow_control'] else '0')
    if solution and role!='solution_title' and PARA.get('solution_continuous_flow'):
        remove(pp,'pageBreakBefore')
    if solution and role=='section' and PARA.get('math_section_new_page') and re.match(r'^Phần\s+[IVX]+\.\s*Bài tập',text(p).strip(),re.I) and p.xpath('following-sibling::w:p[.//m:oMath]',namespaces=NS):
        get(pp,'pageBreakBefore',PP_ORDER).set(Q('val'),'1')
    if (heading and PARA['keep_heading_with_next']) or text(p).strip().startswith('Nợ TK'):
        get(pp,'keepNext',PP_ORDER).set(Q('val'),'1')
    # Explicit alignment and indents prevent legacy paragraph styles from leaking.
    alignment='center' if role in ('subject','exam_code','solution_title','equation') else PARA['heading_alignment']
    if role=='body' and split is None:alignment=PARA['body_alignment']
    if role=='note':alignment=PARA['note_alignment']
    if role=='list':alignment=LIST['alignment']
    if role=='table':
        alignment=STYLE['table']['numeric_alignment'] if re.fullmatch(r'[+−-]?[0-9][0-9., %]*',text(p).strip()) else STYLE['table']['text_alignment']
    get(pp,'jc',PP_ORDER).set(Q('val'),alignment)
    if role=='list':
        level=list_level(p) or 0
        set_list_layout(pp,level)
        if LIST['keep_short_item_together'] and len(text(p))<=500:get(pp,'keepLines',PP_ORDER).set(Q('val'),'1')
    elif role!='data' or not p.xpath('.//w:tab[not(ancestor::w:pPr)]',namespaces=NS):
        ind=get(pp,'ind',PP_ORDER);ind.attrib.clear()
        ind.set(Q('left'),'0');ind.set(Q('right'),'0')
        ind.set(Q('firstLine'),str(cm(PARA['first_line_cm'])) if role=='body' and split is None else '0')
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
        if is_solution_title(text(block)):break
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
        setv(pr,'tblLayout',type=TABLE['column_width_mode'])
        margins=get(pr,'tblCellMar')
        for side in ('left','right','top','bottom'):
            setv(margins,side,w=cm(TABLE['padding_horizontal_cm'] if side in ('left','right') else TABLE['padding_vertical_cm']),type='dxa')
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
            cells=row.xpath('./w:tc',namespaces=NS)
            is_total=TABLE['bold_total_row'] and any(re.fullmatch(r'(?:Tổng cộng|Cộng|Tổng số|Total|Grand total)\s*[:.]?',text(c).strip(),re.I) for c in cells)
            for cell in cells:
                tcpr=cell.find(Q('tcPr'))
                if tcpr is None:tcpr=E.Element(Q('tcPr'));cell.insert(0,tcpr)
                span=tcpr.find(Q('gridSpan'));count=int(span.get(Q('val'))) if span is not None else 1
                setv(tcpr,'tcW',w=sum(widths[col:col+count]),type='dxa');col+=count
                # Cell-specific margins must not override the shared table padding.
                remove(tcpr,'tcMar')
                if i==0:setv(tcpr,'shd',fill=TABLE['header_fill'])
                if i==0 or is_total:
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
    setv(pp,'pStyle',val=SEMANTIC['page_number'])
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

from file_policy import check_output

def normalize(source,output,kind='auto',force=False):
    source,output=Path(source),Path(output)
    check_output(output,source,force=force)
    with ZipFile(source) as z:
        if z.testzip() is not None:raise ValueError('Invalid source DOCX')
        parts={n:z.read(n) for n in z.namelist()}
    x=E.fromstring(parts['word/document.xml']);body=x.find(Q('body'))
    # Word section breaks live in paragraph properties. Prepare an exam-only
    # baseline ending with a table before its first render, so appending a
    # solution later cannot shift the table solely by adding a paragraph.
    titles=[p for p in body.findall(Q('p')) if text(p).strip()]
    first=text(titles[0]).strip() if titles else ''
    is_exam_only=(kind=='exam' or (kind=='auto' and not is_solution_title(first) and not re.match(r'^Đề\s+\d',first,re.I))) and not any(is_solution_title(text(p)) for p in titles)
    markers={Q(n) for n in ('sectPr','bookmarkStart','bookmarkEnd','proofErr','commentRangeStart','commentRangeEnd','permStart','permEnd')}
    last=next((n for n in reversed(body) if n.tag not in markers),None)
    if is_exam_only and last is not None and last.tag==Q('tbl'):
        body.insert(len(body)-1,E.Element(Q('p')))
    baseline=content_signature(x);math=math_signature(x)
    solution=kind=='solution'
    if kind=='auto':
        first=next((text(p).strip() for p in body.findall(Q('p')) if text(p).strip()),'')
        solution=is_solution_title(first) or bool(re.match(r'^Đề\s+\d',first,re.I))
    if kind!='solution':keep_exam_choices(body)
    native=NativeLists(parts)
    roles=[]
    for block in body:
        if block.tag==Q('p') and is_solution_title(text(block)):solution=True
        ps=[block] if block.tag==Q('p') else block.xpath('.//w:p',namespaces=NS)
        for p in ps:
            role_split=classify(p,solution,kind)
            if role_split[0]=='list' and list_level(p) is None:
                marker=literal_marker(p)
                if marker is not None and LIST['native']:native.add(p,marker)
                else:native.reset()
            else:native.reset()
            roles.append((p,solution,role_split))
    native.save()
    # Marker conversion checks each removed prefix; all remaining body tokens
    # and equation structures must be unchanged by styling.
    for p,solution,rs in roles:
        if solution:
            normalize_solution_punctuation(p)
            if rs[0]=='question' and PARA.get('omit_solution_question_points'):omit_solution_question_points(p)
    if CHARACTER['trim_redundant_prose_spaces']:
        for p,solution,rs in roles:
            if solution and rs==('body',None):clean_prose_spaces(p)
    content_after_markers=content_signature(x)
    assert len(baseline)==len(content_after_markers), 'Paragraph count changed'
    for p,solution,rs in roles:apply_paragraph(p,solution,kind,rs)
    apply_tables(body);apply_sections(parts,x)
    assert content_after_markers==content_signature(x),'Body content changed'
    assert math==math_signature(x),'Equation structure changed'
    parts['word/document.xml']=xml(x)
    apply_style_definitions(parts)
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
