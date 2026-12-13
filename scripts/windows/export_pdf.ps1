#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string[]]$Sources,
    [Parameter(Mandatory)][string]$Output,
    [int]$Dpi=150,
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@($Sources)+@('--output',$Output,'--dpi',[string]$Dpi)
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool export_pdf -Arguments $a
