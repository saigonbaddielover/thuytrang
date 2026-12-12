#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Source,
    [Parameter(Mandatory)][string]$Output,
    [ValidateSet('auto','exam','solution')][string]$Kind='auto',
    [switch]$Force
)
$ErrorActionPreference='Stop'
$normalizer=Join-Path (Split-Path -Parent $PSScriptRoot) 'common/normalize_docx.py'
$arguments=@($normalizer,$Source,'--output',$Output,'--kind',$Kind)
if($Force){$arguments+='--force'}
if(Get-Command py -ErrorAction SilentlyContinue){& py -3 @arguments}
elseif(Get-Command python -ErrorAction SilentlyContinue){& python @arguments}
else{throw 'Install Python 3 and lxml first.'}
if($LASTEXITCODE -ne 0){throw 'Document style normalization failed.'}
