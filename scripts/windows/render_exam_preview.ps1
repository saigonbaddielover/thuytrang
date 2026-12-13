#Requires -Version 7.0
[CmdletBinding(DefaultParameterSetName='Shared')]
param(
 [Parameter(Mandatory,ParameterSetName='Shared')][string]$Source,
 [Parameter(Mandatory,ParameterSetName='Native')][string]$PdfPath,
 [Parameter(Mandatory)][string]$OutputFolder,
 [int]$Dpi=150,
 [int]$Width=760,
 [ValidateSet('Mares','Word')][string]$Renderer='Mares',
 [switch]$Force
)
$ErrorActionPreference='Stop'
$inputPath=if($PdfPath){$PdfPath}else{$Source}
$folder=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputFolder)
if($folder -match '(?i)(^|[\\/])original([\\/]|$)'){throw 'Cannot render inside original/.'}
[void][IO.Directory]::CreateDirectory($folder)
if([IO.Path]::GetExtension($inputPath) -ieq '.docx'){
 $pdf=Join-Path $folder ([IO.Path]::GetFileNameWithoutExtension($inputPath)+'.pdf')
 & "$PSScriptRoot/export_pdf.ps1" -Sources $inputPath -Output $pdf -Renderer $Renderer -Dpi $Dpi -Force:$Force | Out-Null
}else{$pdf=$inputPath}
if(!$PdfPath){$Width=[int][Math]::Round($Dpi*210/25.4)}
& "$PSScriptRoot/render_pdf_native.ps1" -PdfPath $pdf -OutputFolder $folder -Width $Width -Force:$Force
