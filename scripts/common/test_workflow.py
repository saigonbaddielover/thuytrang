#!/usr/bin/env python3
"""Regression smoke test for the shared workflow. Writes only temporary files."""
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from PIL import Image,ImageChops

from inventory import inventory
from file_policy import check_output
from render_exam_preview import render
from export_pdf import export,pages

ROOT=Path(__file__).resolve().parent
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
def call(tool,*args,ok=True):
    r=subprocess.run([sys.executable,str(ROOT/(tool+'.py')),*map(str,args)],capture_output=True,text=True,encoding='utf-8',errors='replace',env={**os.environ,'PYTHONUTF8':'1'},timeout=180)
    if (r.returncode==0)!=ok:raise AssertionError(f'{tool}: exit={r.returncode}\n{r.stdout}\n{r.stderr}')
    return r.stdout

def xml(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        return E.fromstring(z.read('word/document.xml'))

def paragraphs(x):
    return [''.join(p.xpath('.//w:t/text()',namespaces=NS)) for p in x.xpath('//w:body//w:p',namespaces=NS)]

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(a,b):
    with Image.open(a) as x,Image.open(b) as y:
        return x.size==y.size and ImageChops.difference(x.convert('RGB'),y.convert('RGB')).getbbox() is None

class Workflow(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='thuytrang-test-')
        self.addCleanup(self.tmp.cleanup)
        self.q=Path(self.tmp.name)
    def test_inventory_and_safety(self):
        root=self.q/'exams';d=root/'m'/'de_2';o=d/'original';o.mkdir(parents=True)
        for n in ('10.jpg','2.png','Bài thi.docx','Đề.pdf','giai.md','giai_1.webp','pending.xlsx'):
            (o/n).write_bytes(b'source')
        (d/'de_2.pdf').write_bytes(b'pdf')
        (d/'giai.md').write_text('test',encoding='utf-8')
        (root/'m'/'de_10').mkdir()
        rows=list(inventory(root));self.assertEqual([r['exam'] for r in rows],['m/de_2','m/de_10'])
        r=rows[0];self.assertIn('original/Bài thi.docx',r['exam_sources']);self.assertIn('original/Đề.pdf',r['exam_sources']);self.assertLess(r['exam_sources'].index('original/2.png'),r['exam_sources'].index('original/10.jpg'))
        self.assertIn('original/giai_1.webp',r['solution_sources']);self.assertIn('de_2.pdf',r['working_files']);self.assertIn('original/pending.xlsx',r['unsupported'])
        with self.assertRaises(ValueError):check_output(o/'new.docx',force=True)
        with self.assertRaises(ValueError):check_output(d/'giai.md',d/'giai.md',force=True)
        with self.assertRaises(FileExistsError):check_output(d/'giai.md')
    def test_images(self):
        for ext in ('jpg','png','webp','bmp','tiff','gif'):
            src=self.q/('source.'+ext);out=self.q/(ext+'.png')
            Image.new('RGB',(100,80),'white').save(src)
            h=digest(src)
            call('export_exam_photo_region',src,out,'--crop',0,0,40,30,'--scale',2)
            with Image.open(out) as im:self.assertEqual(im.size,(80,60))
            self.assertEqual(h,digest(src))
            call('export_exam_photo_region',src,out,ok=False)
            call('export_exam_photo_region',src,src,'--force',ok=False)
    def test_docx_pdf_pipeline(self):
        q=self.q
        exam=q/'đề.md';sol=q/'giải.md'
        exam.write_text('# MÔN THI: KIỂM THỬ\n\n## ĐỀ SỐ 99\n\n### Câu 1 (2 điểm)\n\nNội dung kiểm thử — giữ dấu gốc.\n\nD. Một\n\nE. Hai\n',encoding='utf-8')
        sol.write_text('\n# LỜI GIẢI - ĐỀ 99\n\n## Câu 1 (2 điểm)\n\n**a) Ý chính**\n\nVăn bản — có dấu câu. **Đúng.** AR = IR * CR * DR.\n\n- Mục một\n- Mục hai\n\n| Chỉ tiêu | Giá trị |\n| --- | --- |\n| Tổng cộng | 100 |\n\n$$x=\\frac{100}{2}=50$$\n',encoding='utf-8')
        ed,sd,cd=q/'exam.docx',q/'solution.docx',q/'combined.docx'
        call('build_exam_docx','--markdown',exam,'--output',ed,'--kind','exam')
        call('build_exam_docx','--markdown',sol,'--output',sd,'--kind','solution')
        h=digest(ed)
        call('append_solution',ed,sol,'--output',cd,'--title','LỜI GIẢI - ĐỀ SỐ 99')
        self.assertEqual(h,digest(ed))
        x=xml(cd);ps=paragraphs(x)
        self.assertEqual(sum(p.startswith('LỜI GIẢI') for p in ps),1)
        self.assertIn('Câu 1 (2 điểm)',ps);self.assertIn('Câu 1',ps)
        self.assertIn('Nội dung kiểm thử — giữ dấu gốc.',ps)
        self.assertIn('Văn bản - có dấu câu. Đúng. AR = IR * CR * DR.',ps)
        self.assertIn('a) Ý chính',ps)
        self.assertEqual(len(x.xpath('//m:oMath',namespaces=NS)),1)
        self.assertEqual(len(x.xpath('//w:tbl',namespaces=NS)),1)
        self.assertTrue(x.xpath('//w:pPr/w:numPr',namespaces=NS))
        self.assertFalse(any(p.startswith('Câu 1 (2 điểm)') for p in paragraphs(xml(sd))))
        legacy=q/'legacy.md'
        legacy.write_text('Đề 3\n\n## Câu 1\n\nGiải.\n',encoding='utf-8')
        call('build_exam_docx','--markdown',legacy,'--output',q/'legacy.docx','--kind','solution')
        self.assertEqual(paragraphs(xml(q/'legacy.docx'))[0],'LỜI GIẢI - ĐỀ SỐ 3')
        call('append_solution',cd,sol,'--output',q/'invalid.docx',ok=False)
        call('normalize_docx',ed,'--output',ed,'--force',ok=False)
        call('build_exam_docx','--markdown',sol,'--output',sd,'--kind','solution',ok=False)
        if SKIP_PDF:return
        _,before=render(ed,q/'before',110);_,after=render(cd,q/'after',110)
        self.assertGreater(len(after),len(before))
        self.assertTrue(all(compare(a,b) for a,b in zip(before,after)))
        from export_pdf import text_pages
        self.assertIn(b'D. ',text_pages(q/'before'/'exam.pdf')[0]);self.assertIn(b'E. ',text_pages(q/'before'/'exam.pdf')[0])
        one=q/'one.pdf';combined=q/'all.pdf'
        export([sd],one,dpi=90)
        export([cd,one],combined,dpi=90)
        self.assertEqual(pages(combined),len(after)+pages(one))
        with self.assertRaises(ValueError):export([one],one,force=True)
        with self.assertRaises(ValueError):export([one,one],q/'duplicate.pdf')
        with self.assertRaises(FileExistsError):export([sd],one)
        with self.assertRaises(FileExistsError):render(cd,q/'after',110)
    def test_diagram_append(self):
        q=self.q
        svg=q/'diagram.svg'
        svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="100"><rect width="200" height="100" fill="red"/></svg>')
        md=q/'exam.md';md.write_text('# MÔN THI: TEST\n\n## ĐỀ SỐ 01\n\n![Exam diagram](diagram.svg){width=5cm}\n\nEnd.\n')
        sol=q/'giai.md';sol.write_text('## Câu 1\n\n![Solution diagram](diagram.svg){width=5cm}\n\n$$x=2$$\n\n![Repeated diagram](diagram.svg){width=5cm}\n')
        a,b=q/'a.docx',q/'b.docx'
        call('build_exam_docx','--markdown',md,'--output',a,'--kind','exam')
        h=digest(a)
        call('append_solution',a,sol,'--output',b)
        call('build_exam_docx','--markdown',sol,'--output',q/'standalone.docx','--kind','solution')
        self.assertEqual(h,digest(a))
        self.assertEqual(len(xml(b).xpath('//w:drawing',namespaces=NS)),3)
        self.assertEqual(len(xml(b).xpath('//m:oMath',namespaces=NS)),1)
        with ZipFile(b) as z:
            self.assertIsNone(z.testzip())
            self.assertTrue(any(n.startswith('word/media/solution-diagram-') for n in z.namelist()))
        sol.write_text('![Missing](missing.svg)\n')
        call('append_solution',a,sol,'--output',q/'missing.docx',ok=False)
        sol.write_text('![Remote](https://example.com/image.svg)\n')
        call('append_solution',a,sol,'--output',q/'remote.docx',ok=False)
        if not SKIP_PDF:
            _,before=render(a,q/'before',90);_,after=render(b,q/'after',90)
            self.assertTrue(all(compare(x,y) for x,y in zip(before,after)))

    def test_append_table_at_end(self):
        q=self.q
        md=q/'exam.md';md.write_text('# MÔN THI: TEST\n\n## ĐỀ SỐ 01\n\n| A | B |\n|---|---|\n|1|2|\n',encoding='utf-8')
        sol=q/'giai.md';sol.write_text('## Câu 1\n\nĐáp án.\n',encoding='utf-8')
        a,b=q/'a.docx',q/'b.docx'
        call('build_exam_docx','--markdown',md,'--output',a,'--kind','exam')
        call('append_solution',a,sol,'--output',b,'--title','LỜI GIẢI - ĐỀ SỐ 01')
        self.assertIn('Đáp án.',paragraphs(xml(b)))
        self.assertEqual(len(xml(b).xpath('//w:tbl',namespaces=NS)),1)
        if not SKIP_PDF:
            _,before=render(a,q/'before',90);_,after=render(b,q/'after',90)
            self.assertTrue(all(compare(x,y) for x,y in zip(before,after)))
    def test_simplify(self):
        q=self.q
        md=q/'exam.md';md.write_text('# ĐỀ SỐ 01\n\nCâu 1: Nội dung.\n',encoding='utf-8')
        a,b=q/'a.docx',q/'b.docx'
        call('build_exam_docx','--markdown',md,'--output',a,'--kind','exam')
        call('simplify_exam_docx',a,'--output',b,'--subject','Kiểm thử','--code','01')
        ps=paragraphs(xml(b));self.assertIn('MÔN THI: KIỂM THỬ',ps);self.assertIn('Câu 1: Nội dung.',ps)
        call('simplify_exam_docx',a,'--output',b,'--subject','Kiểm thử','--code','01',ok=False)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--skip-pdf',action='store_true',help='Test document tools without LibreOffice/Poppler; not full end-to-end')
    SKIP_PDF=p.parse_args().skip_pdf
    unittest.main(argv=[sys.argv[0]],verbosity=2)
