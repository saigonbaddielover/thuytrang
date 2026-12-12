#Requires -Version 7.0
[CmdletBinding()]
param([string]$Root = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) "exams"))

$ErrorActionPreference = 'Stop'
$rootPath = (Resolve-Path -LiteralPath $Root).Path
$examFolders = Get-ChildItem -LiteralPath $rootPath -Directory -Recurse |
    Where-Object { $_.Name -like 'de_*' } |
    Sort-Object FullName

foreach ($folder in $examFolders) {
    $files = @(Get-ChildItem -LiteralPath $folder.FullName -File | Sort-Object Name)
    $sources = @(Get-ChildItem -LiteralPath (Join-Path $folder.FullName "original") -File | Sort-Object Name)
    [pscustomobject]@{
        Exam = [IO.Path]::GetRelativePath($rootPath, $folder.FullName)
        ExamImages = @($sources | Where-Object Name -Match '^\d+\.(jpe?g|png)$' | Sort-Object { [int]$_.BaseName } | Select-Object -ExpandProperty Name)
        SolutionFiles = @($sources | Where-Object { $_.Name -notmatch '^\d+\.' -and $_.Extension -in '.md', '.jpg', '.jpeg', '.png' } | Select-Object -ExpandProperty Name)
        WorkingMarkdown = @($files | Where-Object Extension -eq ".md" | Select-Object -ExpandProperty Name)
        WordFiles = @($files | Where-Object { $_.Extension -in '.doc', '.docx' -and !$_.Name.StartsWith('~$') } | Select-Object -ExpandProperty Name)
    }
}
