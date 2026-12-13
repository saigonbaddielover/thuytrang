#Requires -Version 7.0
[CmdletBinding()]
param([switch]$InstallPython)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
if($InstallPython){
    if(!(Get-Command winget -ErrorAction SilentlyContinue)){throw 'winget is unavailable; install Python 3.12 from python.org.'}
    winget install --id Python.Python.3.12 --exact --scope user --accept-package-agreements --accept-source-agreements
    if($LASTEXITCODE -ne 0){throw 'Python installation did not complete.'}
    Write-Output 'Open a new PowerShell session and rerun setup.ps1 without -InstallPython.'
    return
}
$venv=Join-Path $root '.venv'
$exe=Join-Path $venv 'Scripts/python.exe'
if(!(Test-Path $exe)){
    if(Get-Command py -ErrorAction SilentlyContinue){& py -3 -m venv $venv}
    elseif(Get-Command python -ErrorAction SilentlyContinue){& python -m venv $venv}
    else{throw 'Install Python 3.10+ first (setup.ps1 -InstallPython).'}
    if($LASTEXITCODE -ne 0){throw 'Unable to create Python virtual environment.'}
}
& $exe -m pip install -r (Join-Path $root 'requirements.txt')
if($LASTEXITCODE -ne 0){throw 'Installing Python dependencies failed.'}
& $exe -c 'import lxml,PIL; print("Python dependencies OK")'
if($LASTEXITCODE -ne 0){throw 'Dependency verification failed.'}
foreach($command in @('pandoc','pdfinfo','pdftoppm','pdftotext','pdfunite')){
    if(!(Get-Command $command -ErrorAction SilentlyContinue)){Write-Warning "Missing $command; see Windows README."}
}
