#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$MarkdownPath,
    [Parameter(Mandatory)][string]$OutputPath,
    [ValidateSet('auto','exam','solution')][string]$Kind='auto',
    [string]$PreviewPdf,
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@('--markdown',$MarkdownPath,'--output',$OutputPath,'--kind',$Kind)
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool build_exam_docx -Arguments $a
if($PreviewPdf){
    $a=@($OutputPath,'--output',$PreviewPdf)
    if($Force){$a+='--force'}
    & "$PSScriptRoot/invoke_document_tool.ps1" -Tool export_pdf -Arguments $a
}
