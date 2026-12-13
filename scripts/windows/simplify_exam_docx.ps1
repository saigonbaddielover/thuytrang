#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Source,
    [Parameter(Mandatory)][string]$Output,
    [Parameter(Mandatory)][string]$Subject,
    [Parameter(Mandatory)][string]$Code,
    [switch]$TT107,
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@($Source,'--output',$Output,'--subject',$Subject,'--code',$Code)
if($TT107){$a+='--tt107'}
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool simplify_exam_docx -Arguments $a
