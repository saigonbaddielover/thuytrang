#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Source,
    [Parameter(Mandatory)][string]$Output,
    [ValidateSet('auto','exam','solution')][string]$Kind='auto',
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@($Source,'--output',$Output,'--kind',$Kind)
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool normalize_docx -Arguments $a
