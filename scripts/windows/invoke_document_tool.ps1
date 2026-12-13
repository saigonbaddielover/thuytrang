#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Tool,
    [string[]]$Arguments=@()
)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$toolPath=Join-Path $root "common/$Tool.py"
if (!(Test-Path -LiteralPath $toolPath -PathType Leaf)) {throw "Unknown tool: $Tool"}
$venv=Join-Path $root '.venv/Scripts/python.exe'
$pythonArgs=@()
if (Test-Path -LiteralPath $venv) {$python=$venv}
elseif (Get-Command py -ErrorAction SilentlyContinue) {$python='py';$pythonArgs=@('-3')}
elseif (Get-Command python -ErrorAction SilentlyContinue) {$python='python'}
else {throw 'Python 3 is missing. Run setup.ps1 first.'}
& $python @pythonArgs -c 'import sys; assert sys.version_info >= (3,10)'
if ($LASTEXITCODE -ne 0) {throw 'Python 3.10+ is required. Run setup.ps1 first.'}
# Python writes JSON using escaped Unicode; preserve UTF-8 for text output.
$env:PYTHONUTF8='1'
[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false)
& $python @pythonArgs $toolPath @Arguments
if ($LASTEXITCODE -ne 0) {throw "Document tool failed: $Tool (exit $LASTEXITCODE)"}
