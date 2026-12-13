#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string]$ImagePath,

    [Parameter(Mandatory)]
    [string]$OutputPath,

    [ValidateCount(4, 4)]
    [int[]]$Crop,

    [ValidateCount(2, 2)]
    [double[]]$Levels,

    [ValidateRange(1, 4)]
    [int]$Scale = 1,

    [switch]$Grayscale,

    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $ImagePath).Path
$output = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputPath)
if ($output -match '(?i)(^|[\\/])original([\\/]|$)') { throw 'Cannot write into original/.' }
if ([IO.Path]::GetExtension($output) -ine '.png') { throw 'OutputPath must end in .png.' }
if ($source -ieq $output) { throw 'Use a separate output path to preserve the source photo.' }
if ([IO.File]::Exists($output) -and !$Force) { throw "Output already exists: $output. Use -Force to replace it." }

Add-Type -AssemblyName System.Drawing.Common
$original = [Drawing.Bitmap]::FromFile($source)
$bitmap = $null
try {
    # Use crop coordinates as seen in a photo viewer, after applying EXIF orientation.
    $orientationTag = 0x0112
    if ($orientationTag -in $original.PropertyIdList) {
        $orientation = $original.GetPropertyItem($orientationTag).Value
        $rotation = switch ([BitConverter]::ToUInt16($orientation, 0)) {
            2 { 'RotateNoneFlipX' }
            3 { 'Rotate180FlipNone' }
            4 { 'Rotate180FlipX' }
            5 { 'Rotate90FlipX' }
            6 { 'Rotate90FlipNone' }
            7 { 'Rotate270FlipX' }
            8 { 'Rotate270FlipNone' }
        }
        if ($rotation) { $original.RotateFlip([Drawing.RotateFlipType]$rotation) }
    }

    $box = [Drawing.Rectangle]::new(0, 0, $original.Width, $original.Height)
    if ($Crop) {
        $box = [Drawing.Rectangle]::new($Crop[0], $Crop[1], $Crop[2], $Crop[3])
        if ($box.Width -lt 1 -or $box.Height -lt 1 -or $box.X -lt 0 -or $box.Y -lt 0 -or
            [long]$box.X + $box.Width -gt $original.Width -or [long]$box.Y + $box.Height -gt $original.Height) {
            throw "Image crop is outside $source."
        }
    }

    $bitmap = [Drawing.Bitmap]::new($box.Width * $Scale, $box.Height * $Scale)
    $attributes = [Drawing.Imaging.ImageAttributes]::new()
    $graphics = [Drawing.Graphics]::FromImage($bitmap)
    try {
        if ($Levels -or $Grayscale) {
            $black, $white = if ($Levels) { $Levels } else { 0, 255 }
            if ($black -lt 0 -or $white -gt 255 -or $black -ge $white) { throw 'Image levels must be increasing values between 0 and 255.' }
            $gain = [single](255 / ($white - $black))
            $offset = [single](-$black / ($white - $black))
            $matrix = [Drawing.Imaging.ColorMatrix]::new()
            if ($Grayscale) {
                $matrix.Matrix00 = $matrix.Matrix01 = $matrix.Matrix02 = [single](0.299 * $gain)
                $matrix.Matrix10 = $matrix.Matrix11 = $matrix.Matrix12 = [single](0.587 * $gain)
                $matrix.Matrix20 = $matrix.Matrix21 = $matrix.Matrix22 = [single](0.114 * $gain)
            } else {
                $matrix.Matrix00 = $matrix.Matrix11 = $matrix.Matrix22 = $gain
            }
            $matrix.Matrix40 = $matrix.Matrix41 = $matrix.Matrix42 = $offset
            $attributes.SetColorMatrix($matrix)
        }
        if ($Scale -gt 1) { $graphics.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic }
        $destination = [Drawing.Rectangle]::new(0, 0, $bitmap.Width, $bitmap.Height)
        $graphics.DrawImage($original, $destination, $box.X, $box.Y, $box.Width, $box.Height, [Drawing.GraphicsUnit]::Pixel, $attributes)
    } finally {
        $graphics.Dispose()
        $attributes.Dispose()
    }
    $bitmap.Save($output, [Drawing.Imaging.ImageFormat]::Png)
    [pscustomobject]@{ File = $output; Width = $bitmap.Width; Height = $bitmap.Height }
} finally {
    if ($null -ne $bitmap) { $bitmap.Dispose() }
    $original.Dispose()
}
