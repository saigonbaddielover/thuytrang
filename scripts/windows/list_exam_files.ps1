#Requires -Version 7.0
[CmdletBinding()]
param([string]$Root = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'exams'))
$ErrorActionPreference='Stop'
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool inventory -Arguments @('--root',$Root,'--json') | Out-String | ConvertFrom-Json
