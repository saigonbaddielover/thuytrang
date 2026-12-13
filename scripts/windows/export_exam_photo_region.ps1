#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$ImagePath,
    [Parameter(Mandatory)][string]$OutputPath,
    [ValidateCount(4,4)][int[]]$Crop,
    [ValidateCount(2,2)][int[]]$Levels,
    [double]$Scale=1,
    [switch]$Grayscale,
    [switch]$Force
)
$ErrorActionPreference='Stop'
$a=@($ImagePath,$OutputPath,'--scale',$Scale.ToString([Globalization.CultureInfo]::InvariantCulture))
if($Crop){$a+=@('--crop')+@($Crop|ForEach-Object{[string]$_})}
if($Levels){$a+=@('--levels')+@($Levels|ForEach-Object{[string]$_})}
if($Grayscale){$a+='--grayscale'}
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool export_exam_photo_region -Arguments $a
