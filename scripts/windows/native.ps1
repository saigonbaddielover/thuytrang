#Requires -Version 7.0
$ErrorActionPreference='Stop'
if (-not ('ExamNative' -as [type])) { Add-Type -Path "$PSScriptRoot/document_native.cs" }
[ExamNative]::Configure((Join-Path $PSScriptRoot '../config/document_style.json'))
function Resolve-LocalPath([string]$Path) { $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Path) }
