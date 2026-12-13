#Requires -Version 7.0
[CmdletBinding()]
param([Parameter(Mandatory)][string]$Source,[Parameter(Mandatory)][string]$Output,[ValidateSet('auto','exam','solution')][string]$Kind='auto',[switch]$Force)
. "$PSScriptRoot/native.ps1"
[ExamNative]::NormalizeFile((Resolve-LocalPath $Source),(Resolve-LocalPath $Output),$Kind,$Force.IsPresent)
Get-Item -LiteralPath $Output
