[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string]$PdfPath,

    [string]$OutputFolder,
    [ValidateRange(200, 4000)]
    [int]$Width = 760,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$pdfFile = Get-Item -LiteralPath $PdfPath
if ($pdfFile.PSIsContainer -or $pdfFile.Extension -ine '.pdf') { throw 'PdfPath must be a PDF file.' }
if (!$OutputFolder) { throw 'Specify a separate QA output folder.' }
$outputDirectory = Get-Item -LiteralPath $OutputFolder
if (!$outputDirectory.PSIsContainer) { throw 'OutputFolder must be a directory.' }
if ($outputDirectory.FullName -match '(?i)(^|[\\/])original([\\/]|$)') { throw 'Cannot write previews into original/.' }

# Use Windows PowerShell for the Windows Runtime PDF renderer.
if ($PSEdition -eq 'Core') {
    $options = @('-NoProfile', '-File', $PSCommandPath, '-PdfPath', $pdfFile.FullName,
        '-OutputFolder', $outputDirectory.FullName, '-Width', $Width)
    if ($Force) { $options += '-Force' }
    & (Join-Path $env:SystemRoot 'System32/WindowsPowerShell/v1.0/powershell.exe') @options
    if ($LASTEXITCODE -ne 0) { throw 'Could not render the PDF preview.' }
    return
}

Add-Type -AssemblyName System.Runtime.WindowsRuntime
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Pdf.PdfPageRenderOptions, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapEncoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
$methods = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1
}
$asOperation = $methods | Where-Object {
    $_.IsGenericMethod -and $_.GetParameters()[0].ParameterType.Name -like 'IAsyncOperation*'
} | Select-Object -First 1
$asAction = $methods | Where-Object { !$_.IsGenericMethod } | Select-Object -First 1

function Get-AsyncResult($operation, [type]$resultType) {
    $task = $asOperation.MakeGenericMethod($resultType).Invoke($null, @($operation))
    $task.GetAwaiter().GetResult()
}

$storageFile = Get-AsyncResult ([Windows.Storage.StorageFile]::GetFileFromPathAsync($pdfFile.FullName)) ([Windows.Storage.StorageFile])
$pdf = Get-AsyncResult ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($storageFile)) ([Windows.Data.Pdf.PdfDocument])
$baseName = [IO.Path]::GetFileNameWithoutExtension($pdfFile.Name)
$pages = @(for ($number = 1; $number -le $pdf.PageCount; $number++) {
    $path = Join-Path $outputDirectory.FullName ("${baseName}-page-$number.png")
    if (!$Force -and [IO.File]::Exists($path)) { throw "Preview already exists: $path. Use -Force to replace it." }
    $path
})
$mode = if ($Force) { [IO.FileMode]::Create } else { [IO.FileMode]::CreateNew }
for ($index = 0; $index -lt $pages.Count; $index++) {
    $page = $pdf.GetPage($index)
    $stream = [Windows.Storage.Streams.InMemoryRandomAccessStream]::new()
    try {
        $options = [Windows.Data.Pdf.PdfPageRenderOptions]::new()
        $options.DestinationWidth = $Width
        $options.BitmapEncoderId = [Windows.Graphics.Imaging.BitmapEncoder]::PngEncoderId
        $render = $page.RenderToStreamAsync($stream, $options)
        [void]$asAction.Invoke($null, @($render)).GetAwaiter().GetResult()
        $stream.Seek(0)
        $pageStream = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($stream)
        try {
            $output = [IO.File]::Open($pages[$index], $mode, [IO.FileAccess]::Write)
            try { $pageStream.CopyTo($output) } finally { $output.Dispose() }
        } finally {
            $pageStream.Dispose()
        }
    } finally {
        $stream.Dispose()
        $page.Dispose()
    }
    $pages[$index]
}
