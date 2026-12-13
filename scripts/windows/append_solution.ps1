#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Exam,
    [Parameter(Mandatory)][string]$Markdown,
    [Parameter(Mandatory)][string]$Output,
    [string]$Title,
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@($Exam,$Markdown,'--output',$Output)
if($Title){$a+=@('--title',$Title)}
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool append_solution -Arguments $a
