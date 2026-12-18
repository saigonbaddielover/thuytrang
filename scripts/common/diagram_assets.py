"""Local standalone diagram references; import Pandoc drawings without altering exam parts."""
import re, tempfile, subprocess, zipfile, posixpath
from pathlib import Path
from lxml import etree as E

W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P='http://schemas.openxmlformats.org/package/2006/relationships'
C='http://schemas.openxmlformats.org/package/2006/content-types'
WP='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
def q(ns,n): return '{'+ns+'}'+n

def diagram_lines(lines, markdown):
    root=markdown.resolve().parent
    result={}
    for i,line in enumerate(lines):
        if '![' not in line: continue
        m=re.fullmatch(r'!\[([^\]\n]+)\]\(([^()\n]+)\)(?:\{width=([0-9]+(?:\.[0-9]+)?)cm\})?',line.strip())
        if not m: raise ValueError('Use a standalone diagram with alt text and optional {width=13cm}')
        alt,name,width=m.groups()
        path=(root/name).resolve()
        if Path(name).is_absolute() or not path.is_relative_to(root) or 'original' in path.relative_to(root).parts or path.suffix.lower() not in ('.svg','.png','.jpg','.jpeg') or not path.is_file():
            raise ValueError('Diagram must be an existing local SVG/PNG/JPEG outside original/: '+name)
        if width and not 0<float(width)<=17.5: raise ValueError('Diagram width must be within 0–17.5 cm')
        result[i]=line.strip()
    return result

def compile_diagrams(images,markdown,parts,rels,ct,document):
    if not images: return {}
    with tempfile.TemporaryDirectory(prefix='thuytrang-diagrams-') as tmp:
        src=Path(tmp)/'diagrams.md'; out=Path(tmp)/'diagrams.docx'
        src.write_text('\n\n'.join(images.values()),encoding='utf-8')
        cp=subprocess.run(['pandoc','-f','markdown-implicit_figures','-t','docx','--resource-path='+str(markdown.resolve().parent),str(src),'-o',str(out)],capture_output=True,text=True,check=True,timeout=90)
        if cp.stderr.strip(): raise ValueError('Pandoc diagram warning: '+cp.stderr.strip())
        with zipfile.ZipFile(out) as z:
            dx=E.fromstring(z.read('word/document.xml'))
            dr=E.fromstring(z.read('word/_rels/document.xml.rels'))
            dc=E.fromstring(z.read('[Content_Types].xml'))
            nodes=dx.xpath('//w:body/w:p[w:r/w:drawing]',namespaces={'w':W})
            if len(nodes)!=len(images): raise ValueError('Diagram conversion lost images')
            used={r.get('Id') for r in rels}
            mapped={}
            serial=0
            docids=[int(n.get('id')) for n in document.iter(q(WP,'docPr'))]
            nextid=max(docids,default=0)+1
            for node in nodes:
                for elem in node.iter():
                    for attr,old in list(elem.attrib.items()):
                        if not attr.startswith('{'+R+'}'): continue
                        if old not in mapped:
                            rel=next((r for r in dr if r.get('Id')==old),None)
                            if rel is None or rel.get('Type')!=R+'/image' or rel.get('TargetMode')=='External':
                                raise ValueError('Unsupported diagram relationship')
                            target=posixpath.normpath(posixpath.join('word',rel.get('Target')))
                            ext=Path(target).suffix.lower()
                            while True:
                                serial+=1; rid='rIdSolutionImage'+str(serial); name='word/media/solution-diagram-'+str(serial)+ext
                                if rid not in used and name not in parts: break
                            parts[name]=z.read(target);used.add(rid);mapped[old]=rid
                            E.SubElement(rels,q(P,'Relationship'),Id=rid,Type=R+'/image',Target=name.removeprefix('word/'))
                            mime=next((v.get('ContentType') for v in dc if v.get('PartName')=='/'+target or v.get('Extension','').lower()==ext[1:]),None)
                            if not mime: raise ValueError('Missing diagram content type')
                            E.SubElement(ct,q(C,'Override'),PartName='/'+name,ContentType=mime)
                        elem.set(attr,mapped[old])
                for prop in node.iter(q(WP,'docPr')):
                    prop.set('id',str(nextid));nextid+=1
                pr=node.find(q(W,'pPr'))
                if pr is not None: node.remove(pr)
                pr=E.Element(q(W,'pPr'));node.insert(0,pr)
                E.SubElement(pr,q(W,'jc'),{q(W,'val'):'center'})
            return dict(zip(images,nodes))
