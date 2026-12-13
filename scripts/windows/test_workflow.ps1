#Requires -Version 7.0
[CmdletBinding()]
param([switch]$TestPdf)
. "$PSScriptRoot/native.ps1"
$repo=(Resolve-Path "$PSScriptRoot/../..").Path
$qa=Join-Path ([IO.Path]::GetTempPath()) ('thuytrang-native-test-'+[guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($qa)
$w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
$m='http://schemas.openxmlformats.org/officeDocument/2006/math'
function Assert([bool]$Condition,[string]$Message){if(!$Condition){throw $Message}}
function Expect-Failure([scriptblock]$Action,[string]$Message){$failed=$false;try{& $Action | Out-Null}catch{$failed=$true};Assert $failed $Message}
function Get-Part([string]$Path,[string]$Name='word/document.xml'){
 $zip=[IO.Compression.ZipFile]::OpenRead($Path)
 try{
  $entry=$zip.GetEntry($Name);if($null -eq $entry){throw "Missing part $Name"}
  $reader=[IO.StreamReader]::new($entry.Open())
  try{[xml]$x=$reader.ReadToEnd();$x}finally{$reader.Dispose()}
 }finally{$zip.Dispose()}
}
function Get-NS($x){$n=[Xml.XmlNamespaceManager]::new($x.NameTable);$n.AddNamespace('w',$w);$n.AddNamespace('m',$m);return ,$n}
function Get-Paragraphs($x){$n=Get-NS $x;@($x.SelectNodes('//w:body//w:p',$n)|ForEach-Object {($_.SelectNodes('.//w:t',$n)|ForEach-Object InnerText)-join ''})}
function Get-MathSignature($node){
 if($node.NamespaceURI -eq $w -and $node.LocalName -eq 'rPr'){return ''}
 $attrs=@($node.Attributes|Where-Object {$_.NamespaceURI -ne 'http://www.w3.org/2000/xmlns/' -and $_.NamespaceURI -ne 'http://www.w3.org/XML/1998/namespace'} |Sort-Object NamespaceURI,LocalName|ForEach-Object {$_.NamespaceURI+':'+$_.LocalName+'='+$_.Value})
 $children=@($node.ChildNodes|Where-Object {$_.NodeType -eq [Xml.XmlNodeType]::Element}|ForEach-Object {Get-MathSignature $_})
 $value=if($children.Count -eq 0){$node.InnerText}else{''}
 "($($node.NamespaceURI):$($node.LocalName)|$($attrs -join ';')|$value|$($children -join ''))"
}
function Get-FormulaSignatures($x){$n=Get-NS $x;@($x.SelectNodes('//m:oMath',$n)|ForEach-Object {Get-MathSignature $_})}
function Verify-Styles($x){
 $n=Get-NS $x
 foreach($p in $x.SelectNodes('//w:body//w:p',$n)){
  $style=$p.SelectSingleNode('w:pPr/w:pStyle',$n)
  Assert ($null -ne $style) 'Missing paragraph style'
  foreach($r in $p.SelectNodes('.//w:r[w:t][not(ancestor::m:oMath)]',$n)){
   Assert ($r.SelectSingleNode('w:rPr/w:rFonts',$n).GetAttribute('ascii',$w) -eq 'Times New Roman') 'Font mismatch'
   Assert ($r.SelectSingleNode('w:rPr/w:spacing',$n).GetAttribute('val',$w) -eq '0') 'Character spacing mismatch'
   Assert ($r.SelectSingleNode('w:rPr/w:w',$n).GetAttribute('val',$w) -eq '100') 'Character scale mismatch'
  }
 }
 foreach($s in $x.SelectNodes('//w:sectPr',$n)){
  $mar=$s.SelectSingleNode('w:pgMar',$n)
  foreach($side in @('top','bottom','left','right')){Assert ($mar.GetAttribute($side,$w) -eq '992') 'Margin mismatch'}
 }
}
try {
 $rows=@(& "$PSScriptRoot/list_exam_files.ps1" -Root "$repo/exams")
 Assert ($rows.Count -ge 6) 'Missing exam directories'
 Assert (@($rows|Where-Object {$_.exam -like 'ktcb/*' -and $_.exam_sources.Count -ge 1}).Count -eq 3) 'Missing KTCB source DOCX'
 'PASS inventory'
 $exam=Join-Path $qa 'exam.md';$sol=Join-Path $qa 'solution.md'
 @'
# MÔN THI: KIỂM THỬ

## ĐỀ SỐ 99

### Câu 1 (2 điểm)

Nội dung đề — nguyên văn.

D. Một

E. Hai

| Chỉ tiêu | Giá trị |
| --- | --- |
| Tổng cộng | 100 |
'@ | Set-Content -Encoding utf8 $exam
 @'
# LỜI GIẢI - ĐỀ 99

## Câu 1 (2 điểm)

**a) Ý chính**

Nội dung — kiểm thử. **Đúng.** AR = IR * CR * DR.

- Mục một
- Mục hai

$$x=\frac{100}{2}=50$$
'@ | Set-Content -Encoding utf8 $sol
 $ed=Join-Path $qa 'exam.docx';$sd=Join-Path $qa 'solution.docx';$cd=Join-Path $qa 'combined.docx'
 & "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath $exam -OutputPath $ed -Kind exam | Out-Null
 & "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath $sol -OutputPath $sd -Kind solution | Out-Null
 $hash=(Get-FileHash $ed).Hash
 & "$PSScriptRoot/append_solution.ps1" -Exam $ed -Markdown $sol -Output $cd -Title 'LỜI GIẢI - ĐỀ SỐ 99' | Out-Null
 Assert ((Get-FileHash $ed).Hash -eq $hash) 'Exam modified'
 $x=Get-Part $cd;$n=Get-NS $x;$p=@(Get-Paragraphs $x)
 Assert (@($p|Where-Object {$_ -like 'LỜI GIẢI*'}).Count -eq 1) 'Duplicate solution title'
 Assert ($p -ccontains 'Câu 1 (2 điểm)' -and $p -ccontains 'Câu 1') 'Question points wrong'
 Assert ($p -ccontains 'Nội dung đề — nguyên văn.' -and $p -ccontains 'Nội dung - kiểm thử. Đúng. AR = IR * CR * DR.') 'Unexpected text change'
 Assert ($x.SelectNodes('//m:oMath',$n).Count -eq 1 -and $x.SelectNodes('//w:tbl',$n).Count -eq 1) 'Table or math missing'
 $nums=Get-Part $cd 'word/numbering.xml';$nn=Get-NS $nums
 foreach($start in @('4','5')){Assert ($nums.SelectNodes("//w:lvl[w:start/@w:val='$start' and w:numFmt/@w:val='upperLetter']",$nn).Count -ge 1) 'Choice label changed'}
 Verify-Styles $x
 Expect-Failure {& "$PSScriptRoot/append_solution.ps1" -Exam $cd -Markdown $sol -Output "$qa/invalid.docx"} 'Duplicate append accepted'
 Expect-Failure {& "$PSScriptRoot/normalize_docx.ps1" -Source $ed -Output $ed -Force} 'Overwrite of source accepted'
 $orig=Join-Path $qa 'original';[void][IO.Directory]::CreateDirectory($orig)
 Expect-Failure {& "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath $exam -OutputPath "$orig/bad.docx" -Kind exam} 'Write into original accepted'
 Expect-Failure {& "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath $sol -OutputPath $sd -Kind solution} 'Unapproved overwrite accepted'
 'PASS synthetic document, table, numbering, math, source guards'
 & "$PSScriptRoot/export_exam_photo_region.ps1" -ImagePath "$repo/exams/ttck/de_3/original/1.jpg" -OutputPath "$qa/crop.png" -Crop 0,0,100,100 -Scale 2 | Out-Null
 Assert (Test-Path "$qa/crop.png") 'Crop failed'
 'PASS image crop'
 foreach($i in @('01','02','03')){
  $folder="$repo/exams/ktcb/de_$i";$actual="$qa/ktcb$i.docx"
  & "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath "$folder/giai.md" -OutputPath $actual -Kind solution | Out-Null
  $a=Get-Part "$folder/de_$i.docx";$b=Get-Part $actual
  Assert (((Get-Paragraphs $a)-join '') -ceq ((Get-Paragraphs $b)-join '')) "KTCB $i text mismatch"
  Verify-Styles $b
 }
 'PASS KTCB 3/3 solution text and style'
 foreach($i in @('3','4','6')){
  $folder="$repo/exams/ttck/de_$i";$actual="$qa/ttck$i.docx"
  & "$PSScriptRoot/build_exam_docx.ps1" -MarkdownPath "$folder/giai.md" -OutputPath $actual -Kind solution | Out-Null
  $a=Get-Part "$folder/de_$i.docx";$b=Get-Part $actual
  $ap=@(Get-Paragraphs $a);$bp=@(Get-Paragraphs $b)
  $index=0;while($index -lt $ap.Count -and $ap[$index] -notlike 'LỜI GIẢI*'){$index++}
  Assert ($index -lt $ap.Count) 'Solution boundary not found'
  Assert ((($ap|Select-Object -Skip ($index+1))-join '') -ceq (($bp|Select-Object -Skip 1)-join '')) "TTCK $i text mismatch"
  $am=@(Get-FormulaSignatures $a);$bm=@(Get-FormulaSignatures $b)
  Assert ($am.Count -eq 7 -and ($am -join "`n") -ceq ($bm -join "`n")) "TTCK $i math structure mismatch"
  Verify-Styles $b
  & "$PSScriptRoot/normalize_docx.ps1" -Source "$folder/de_$i.docx" -Output "$qa/norm$i.docx" | Out-Null
  $norm=Get-Part "$qa/norm$i.docx"
  Assert (((Get-Paragraphs $norm)-join "`n") -ceq ($ap -join "`n")) "TTCK $i normalize changed text"
  Assert (((Get-FormulaSignatures $norm)-join "`n") -ceq ($am -join "`n")) "TTCK $i normalize changed math"
 }
 'PASS TTCK 3/3 prose and 21/21 OMML structures'
 & "$PSScriptRoot/render_exam_preview.ps1" -PdfPath "$repo/exams/ktcb/de_01/de_01.pdf" -OutputFolder "$qa/preview" | Out-Null
 Assert (@(Get-ChildItem "$qa/preview" -Filter '*.png').Count -eq 2) 'Native PDF preview count mismatch'
 'PASS native PDF preview'
 if($TestPdf){
  & "$PSScriptRoot/export_pdf.ps1" -Sources $sd -Output "$qa/single.pdf" -Dpi 90 | Out-Null
  & "$PSScriptRoot/export_pdf.ps1" -Sources @($cd,"$qa/single.pdf") -Output "$qa/merged.pdf" -Dpi 90 | Out-Null
  Assert (Test-Path "$qa/merged.pdf") 'Canonical PDF merge failed'
  'PASS canonical PDF export and merge'
 }else{'SKIP canonical PDF export/merge (use -TestPdf)'}
 'PASS native workflow'
}finally{Remove-Item -LiteralPath $qa -Recurse -Force}
