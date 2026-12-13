#Requires -Version 7.0
[CmdletBinding()]
param([string]$Root=(Join-Path $PSScriptRoot '../../exams'))
$ErrorActionPreference='Stop'
$rootPath=(Resolve-Path -LiteralPath $Root).Path
$extensions=@('.docx','.pdf','.md','.jpg','.jpeg','.png','.webp','.bmp','.tif','.tiff','.gif')
function NaturalKey($s){[regex]::Replace(([string]$s).ToLowerInvariant(),'\d+',{param($m)$m.Value.PadLeft(12,'0')})}
function Sort-Natural($items,[string]$Property) {
 $list=[System.Collections.Generic.List[object]]::new()
 foreach($item in $items){$list.Add($item)}
 $list.Sort([System.Comparison[object]]{param($a,$b) [StringComparer]::Ordinal.Compare((NaturalKey $a.$Property),(NaturalKey $b.$Property))})
 $list.ToArray()
}
foreach($folder in (Sort-Natural @(Get-ChildItem -LiteralPath $rootPath -Directory -Recurse | Where-Object {$_.Name -like 'de_*' -and $_.FullName -notmatch '[\\/]original[\\/]'}) FullName)){
 $original=Join-Path $folder.FullName 'original'
 $source=@(if(Test-Path -LiteralPath $original){Sort-Natural @(Get-ChildItem -LiteralPath $original -File | Where-Object {!$_.Name.StartsWith('~$')}) Name})
 $working=@(Sort-Natural @(Get-ChildItem -LiteralPath $folder.FullName -File | Where-Object {!$_.Name.StartsWith('~$')}) Name)
 $supported=@($source | Where-Object {$_.Extension -in $extensions})
 [pscustomobject]@{
  exam=[IO.Path]::GetRelativePath($rootPath,$folder.FullName).Replace([char]92,[char]47)
  exam_sources=@($supported | Where-Object {$_.BaseName -notmatch '^(giai|solution|loi_giai)'} | ForEach-Object {'original/'+$_.Name})
  solution_sources=@($supported | Where-Object {$_.BaseName -match '^(giai|solution|loi_giai)'} | ForEach-Object {'original/'+$_.Name})
  working_files=@($working | Where-Object {$_.Extension -in $extensions} | ForEach-Object Name)
  unsupported=@(@($source | Where-Object {$_.Extension -notin $extensions} | ForEach-Object {'original/'+$_.Name})+@($working | Where-Object {$_.Extension -notin $extensions} | ForEach-Object Name))
 }
}
