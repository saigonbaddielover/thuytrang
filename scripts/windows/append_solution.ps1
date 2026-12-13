#Requires -Version 7.0
[CmdletBinding()]
param([Parameter(Mandatory)][string]$Exam,[Parameter(Mandatory)][string]$Markdown,[Parameter(Mandatory)][string]$Output,[string]$Title,[switch]$Force)
. "$PSScriptRoot/native.ps1"
[ExamNative]::Append((Resolve-LocalPath $Exam),(Resolve-LocalPath $Markdown),(Resolve-LocalPath $Output),$Title,$Force.IsPresent)
Get-Item -LiteralPath $Output
