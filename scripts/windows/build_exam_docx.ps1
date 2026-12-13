#Requires -Version 7.0
[CmdletBinding()]
param([Parameter(Mandatory)][string]$MarkdownPath,[Parameter(Mandatory)][string]$OutputPath,[ValidateSet('auto','exam','solution')][string]$Kind='auto',[string]$PreviewPdf,[switch]$Force)
. "$PSScriptRoot/native.ps1"
[ExamNative]::Build((Resolve-LocalPath $MarkdownPath),(Resolve-LocalPath $OutputPath),$Kind,$Force.IsPresent)
if($PreviewPdf){& "$PSScriptRoot/export_pdf.ps1" -Sources $OutputPath -Output $PreviewPdf -Force:$Force}
Get-Item -LiteralPath $OutputPath
