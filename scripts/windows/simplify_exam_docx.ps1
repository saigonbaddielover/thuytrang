#Requires -Version 7.0
[CmdletBinding()]
param([Parameter(Mandatory)][string]$Source,[Parameter(Mandatory)][string]$Output,[Parameter(Mandatory)][string]$Subject,[Parameter(Mandatory)][string]$Code,[switch]$TT107,[switch]$Force)
. "$PSScriptRoot/native.ps1"
[ExamNative]::Simplify((Resolve-LocalPath $Source),(Resolve-LocalPath $Output),$Subject,$Code,$TT107.IsPresent,$Force.IsPresent)
Get-Item -LiteralPath $Output
