#Requires -Version 7.0
[CmdletBinding(DefaultParameterSetName='Shared')]
param(
    [Parameter(Mandatory,ParameterSetName='Shared')][string]$Source,
    [Parameter(Mandatory,ParameterSetName='Shared')][Parameter(Mandatory,ParameterSetName='Native')][string]$OutputFolder,
    [Parameter(Mandatory,ParameterSetName='Native')][string]$PdfPath,
    [int]$Dpi=150,
    [int]$Width=760,
    [switch]$Force
)
$ErrorActionPreference='Stop'
if($PSCmdlet.ParameterSetName -eq 'Native'){
    & "$PSScriptRoot/render_pdf_native.ps1" -PdfPath $PdfPath -OutputFolder $OutputFolder -Width $Width -Force:$Force
    return
}
$a=@($Source,$OutputFolder,'--dpi',[string]$Dpi)
if($Force){$a+='--force'}
& "$PSScriptRoot/invoke_document_tool.ps1" -Tool render_exam_preview -Arguments $a
