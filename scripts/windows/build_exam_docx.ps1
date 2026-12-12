#Requires -Version 7.0
[CmdletBinding(DefaultParameterSetName = 'FromSpec')]
param(
    [Parameter(Mandatory, ParameterSetName = 'FromSpec')]
    [string]$SpecPath,

    [Parameter(Mandatory, ParameterSetName = 'FromMarkdown')]
    [string]$MarkdownPath,

    [Parameter(Mandatory)]
    [string]$OutputPath,

    [string]$PreviewPdf,

    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$wordNs = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
$officeRel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
$packageRel = 'http://schemas.openxmlformats.org/package/2006/relationships'
$encoding = [Text.UTF8Encoding]::new($false)

function Escape-Xml([string]$text) {
    [Security.SecurityElement]::Escape($text)
}

function Measure-Twips([double]$points) {
    [int][Math]::Round($points * 20)
}

function New-PackageRelationship([string]$id, [string]$type, [string]$target) {
    '<Relationship Id="{0}" Type="{1}/{2}" Target="{3}"/>' -f $id, $officeRel, $type, $target
}

function Write-PackagePart([string]$partPath, [string]$xml) {
    $path = Join-Path $package $partPath
    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($path))
    [IO.File]::WriteAllText($path, '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' + $xml, $encoding)
}

function New-PictureRun($picture, [string]$part) {
    $path = $picture.image
    if (![IO.Path]::IsPathRooted($path)) { $path = Join-Path $specFolder $path }
    $imageId = 1
    foreach ($images in $pictures.Values) { $imageId += $images.Count }
    $mediaFolder = Join-Path $package 'word/media'
    [void][IO.Directory]::CreateDirectory($mediaFolder)
    $imageName = "image$imageId.png"
    $imageOptions = @{ ImagePath = $path; OutputPath = Join-Path $mediaFolder $imageName }
    if ($picture.Contains('crop')) { $imageOptions.Crop = $picture.crop }
    if ($picture.Contains('levels')) { $imageOptions.Levels = $picture.levels }
    if ($picture.grayscale) { $imageOptions.Grayscale = $true }
    $asset = & (Join-Path $PSScriptRoot 'export_exam_photo_region.ps1') @imageOptions
    $sizeX = [int](([double]($picture.width ?? 28)) * 12700)
    $sizeY = [int](([double]($picture.height ?? ($sizeX / 12700 * $asset.Height / $asset.Width))) * 12700)
    $pictures[$part].Add((New-PackageRelationship "rIdImage$imageId" 'image' "media/$imageName"))
    $alt = Escape-Xml ($picture.alt ?? 'Exam illustration')
    @"
<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"
 xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
<wp:extent cx="$sizeX" cy="$sizeY"/><wp:docPr id="$imageId" name="$alt" descr="$alt"/>
<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="0" name="$alt"/><pic:cNvPicPr/></pic:nvPicPr>
<pic:blipFill><a:blip r:embed="rIdImage$imageId"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>
<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="$sizeX" cy="$sizeY"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>
</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>
"@
}

function New-ExamParagraph($block, [string]$part, [bool]$pageBreak = $false) {
    if ($block -is [string]) { $block = @{ text = $block } }
    $defaultSize = [double]($block.size ?? $spec.fontSize ?? 13)
    $before = Measure-Twips ($block.before ?? 0)
    $after = Measure-Twips ($block.after ?? 0)
    $line = Measure-Twips ($block.line ?? $spec.lineSpacing ?? 17.85)
    $align = Escape-Xml ($block.align ?? 'left')
    $break = if ($pageBreak) { '<w:pageBreakBefore/>' }
    $indent = if ($block.indent -or $block.firstLineIndent) {
        $leftIndent = Measure-Twips ($block.indent ?? 0)
        $firstIndent = Measure-Twips ($block.firstLineIndent ?? 0)
        $firstAttribute = if ($firstIndent -lt 0) { 'w:hanging="' + (-$firstIndent) + '"' } else { 'w:firstLine="' + $firstIndent + '"' }
        '<w:ind w:left="{0}" {1}/>' -f $leftIndent, $firstAttribute
    }
    $tabs = if ($block.tabs) {
        $stops = foreach ($position in $block.tabs) { '<w:tab w:val="left" w:pos="{0}"/>' -f (Measure-Twips $position) }
        '<w:tabs>' + ($stops -join '') + '</w:tabs>'
    }

    $runs = if ($block.image) {
        New-PictureRun $block $part
    } else {
        $items = $block.runs ?? @(@{ text = $block.text })
        foreach ($item in $items) {
            if ($item -is [string]) { $item = @{ text = $item } }
            $size = [int]([double]($item.size ?? $defaultSize) * 2)
            $bold = if ($item.bold ?? $block.bold) { '<w:b/>' }
            $italic = if ($item.italic ?? $block.italic) { '<w:i/>' }
            $underline = if ($item.underline ?? $block.underline) { '<w:u w:val="single"/>' }
            $script = if ($item.verticalAlign) {
                if ($item.verticalAlign -cnotin 'subscript', 'superscript') { throw 'verticalAlign must be subscript or superscript.' }
                '<w:vertAlign w:val="{0}"/>' -f $item.verticalAlign
            }
            $textRuns = foreach ($token in ([string]$item.text -split '(\r\n|\r|\n|\t)')) {
                if ($token -eq [string][char]9) { '<w:tab/>' }
                elseif ($token -match '^[\r\n]+$') { '<w:br/>' }
                elseif ($token) { '<w:t xml:space="preserve">{0}</w:t>' -f (Escape-Xml $token) }
            }
            '<w:r><w:rPr>{0}{1}<w:sz w:val="{2}"/><w:szCs w:val="{2}"/>{3}{4}</w:rPr>{5}</w:r>' -f $bold, $italic, $size, $underline, $script, ($textRuns -join '')
        }
    }
    '<w:p><w:pPr>{0}{1}<w:spacing w:before="{2}" w:after="{3}" w:line="{4}" w:lineRule="exact"/>{5}<w:jc w:val="{6}"/></w:pPr>{7}</w:p>' -f $break, $tabs, $before, $after, $line, $indent, $align, ($runs -join '')
}

function New-ExamTable($table, [string]$part) {
    $widths = foreach ($width in $table.widths) { Measure-Twips $width }
    $total = ($widths | Measure-Object -Sum).Sum
    $indent = Measure-Twips ($table.indent ?? 0)
    if ($total -le 0 -or $indent -lt -$left -or $total + $indent -gt $textWidth + 1) { throw "Table in $part extends beyond the available page width." }
    $borders = if ($table.rule) {
        $edges = if ($table.rule -eq 'grid') { 'top', 'left', 'bottom', 'right', 'insideH', 'insideV' } else { @($table.rule) }
        $lines = foreach ($edge in $edges) {
            if ($edge -notin 'top','left','bottom','right','insideH','insideV') { throw "Invalid table rule: $edge" }
            '<w:{0} w:val="single" w:sz="5" w:color="454545"/>' -f $edge
        }
        '<w:tblBorders>' + ($lines -join '') + '</w:tblBorders>'
    }
    $vertical = Measure-Twips ($table.paddingY ?? 0)
    $horizontal = Measure-Twips ($table.paddingX ?? 0)
    $grid = $widths | ForEach-Object { '<w:gridCol w:w="{0}"/>' -f $_ }
    $rows = foreach ($row in $table.rows) {
        if ($row.Count -ne $widths.Count) { throw "Table in $part has a row with the wrong number of cells." }
        $cells = for ($i = 0; $i -lt $widths.Count; $i++) {
            $paragraphs = foreach ($entry in $row[$i]) { New-ExamParagraph $entry $part }
            if (!$paragraphs) { $paragraphs = '<w:p/>' }
            '<w:tc><w:tcPr><w:tcW w:w="{0}" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>{1}</w:tc>' -f $widths[$i], ($paragraphs -join '')
        }
        '<w:tr>' + ($cells -join '') + '</w:tr>'
    }
    @"
<w:tbl><w:tblPr><w:tblW w:w="$total" w:type="dxa"/><w:jc w:val="left"/><w:tblInd w:w="$indent" w:type="dxa"/>$borders<w:tblLayout w:type="fixed"/>
<w:tblCellMar><w:top w:w="$vertical" w:type="dxa"/><w:left w:w="$horizontal" w:type="dxa"/>
<w:bottom w:w="$vertical" w:type="dxa"/><w:right w:w="$horizontal" w:type="dxa"/></w:tblCellMar></w:tblPr>
<w:tblGrid>$($grid -join '')</w:tblGrid>$($rows -join '')</w:tbl>
"@
}

function New-ExamBlocks($blocks, [string]$part, [bool]$pageBreak = $false) {
    foreach ($block in $blocks) {
        if ($block -is [System.Collections.IDictionary] -and $block.rows) {
            if ($pageBreak) { New-ExamParagraph @{ line = 1 } $part $true }
            New-ExamTable $block $part
        } else {
            New-ExamParagraph $block $part $pageBreak
        }
        $pageBreak = $false
    }
}

function Convert-SolutionToHtml([string]$path, [Collections.Generic.List[object]]$attachments) {
    $sourceFolder = [IO.Path]::GetDirectoryName($path)
    $lines = [IO.File]::ReadAllLines($path, $encoding)
    $marker = [Guid]::NewGuid().ToString('N')
    $insideFence = $false
    $markdown = foreach ($line in $lines) {
        if ($line -match '^\s*(?:`{3,}|~{3,})') {
            $insideFence = !$insideFence
            $line
        } elseif ($insideFence -or $line -match '^\s*\|.*\|\s*$') {
            $line
        } elseif ($line -match '^\s*$') {
            '<p class="spacer">&#160;</p>'
            ''
        } elseif ($line -match '^\s*(?:#{1,6}\s|[-*_]{3,}\s*$)') {
            $line
            ''
        } else {
            # Preserve the author's list labels and accounting line breaks as written.
            $indent = [regex]::Match($line, '^\s*').Value.Replace([string][char]9, '    ')
            $marker + ' ' + ('&nbsp;' * $indent.Length) + $line.TrimStart()
            ''
        }
    }
    $html = (ConvertFrom-Markdown -InputObject ($markdown -join "`n")).Html.Replace($marker + ' ', '')
    $images = [regex]::new('<img\b[^>]*?\bsrc="(?<src>[^"]+)"[^>]*>', [Text.RegularExpressions.RegexOptions]::IgnoreCase)
    $html = $images.Replace($html, [Text.RegularExpressions.MatchEvaluator]{
        param($match)
        $imageRef = [Net.WebUtility]::HtmlDecode($match.Groups['src'].Value)
        if ([Uri]::IsWellFormedUriString($imageRef, [UriKind]::Absolute)) {
            $imageUri = [Uri]::new($imageRef)
            if (!$imageUri.IsFile) { throw "Use a local image file in the solution: $imageRef" }
            $imagePath = $imageUri.LocalPath
        } else {
            $imagePath = [Uri]::UnescapeDataString($imageRef)
            if (![IO.Path]::IsPathRooted($imagePath)) { $imagePath = Join-Path $sourceFolder $imagePath }
        }
        $imagePath = (Resolve-Path -LiteralPath $imagePath).Path
        $placeholder = [Guid]::NewGuid().ToString('N')
        $alt = [regex]::Match($match.Value, '\balt="([^"]*)"').Groups[1].Value
        $attachments.Add([pscustomobject]@{ Marker = $placeholder; Path = $imagePath; Alt = [Net.WebUtility]::HtmlDecode($alt) })
        $placeholder
    })
    @"
<!doctype html>
<html lang="vi"><head><meta charset="utf-8"/>
<style>
@page { size: 595.3pt 841.9pt; margin: 55pt 45pt; }
body, p, th, td { font-family: "Times New Roman", serif; font-size: 13pt; }
p { margin: 0; line-height: 16pt; }
p.spacer { font-size: 6pt; line-height: 7pt; }
h1, h2, h3, h4, h5, h6 { font-family: "Times New Roman", serif; margin: 3pt 0; }
h1 { font-size: 17pt; } h2 { font-size: 15pt; } h3 { font-size: 14pt; }
table { border-collapse: collapse; }
th, td { border: 0.5pt solid #454545; padding: 3pt 5pt; }
pre, code { font-family: Consolas, monospace; font-size: 11pt; }
</style></head><body>$html</body></html>
"@
}

function Normalize-PrintText([string]$text) {
    ($text -replace '[\s\u0001\u0007]+', ' ').Trim()
}

function Get-ExamSpecText($blocks) {
    $paragraphs = foreach ($block in $blocks) {
        if ($block -is [string]) {
            $block
        } elseif ($block.rows) {
            foreach ($row in $block.rows) {
                foreach ($cell in $row) { Get-ExamSpecText $cell }
            }
        } elseif (!$block.image) {
            $runs = foreach ($run in ($block.runs ?? @(@{ text = $block.text }))) {
                if ($run -is [string]) { $run } else { $run.text }
            }
            $runs -join ''
        }
    }
    Normalize-PrintText ($paragraphs -join ' ')
}

function Get-WordStoryText($range) {
    # Ignore Word's non-text placeholder for each inline picture.
    $cursor = $range.Start
    $text = [Text.StringBuilder]::new()
    foreach ($image in $range.InlineShapes) {
        $piece = $range.Duplicate
        $piece.SetRange($cursor, $image.Range.Start)
        [void]$text.Append($piece.Text)
        $cursor = $image.Range.End
    }
    $last = $range.Duplicate
    $last.SetRange($cursor, $range.End)
    [void]$text.Append($last.Text)
    Normalize-PrintText ($text.ToString())
}

function Get-WordPrintInfo($document) {
    $document.Repaginate()
    $pages = $document.ComputeStatistics(2)
    $starts = for ($page = 1; $page -le $pages; $page++) {
        $document.GoTo(1, 1, $page).Start
    }
    $stories = foreach ($section in $document.Sections) {
        $types = @(1)
        if ($section.PageSetup.DifferentFirstPageHeaderFooter -ne 0) { $types += 2 }
        if ($section.PageSetup.OddAndEvenPagesHeaderFooter -ne 0) { $types += 3 }
        foreach ($type in $types) {
            foreach ($story in $section.Headers.Item($type), $section.Footers.Item($type)) {
                [pscustomobject]@{ Text = Get-WordStoryText $story.Range; Images = $story.Range.InlineShapes.Count }
            }
        }
    }
    [pscustomobject]@{
        Pages = $pages
        Starts = $starts -join ','
        Body = Get-WordStoryText $document.Content
        Stories = ConvertTo-Json -InputObject @($stories) -Compress
        MainImages = $document.Content.InlineShapes.Count
    }
}

$output = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputPath)
if ([IO.Path]::GetExtension($output) -ine '.docx') { throw 'OutputPath must end in .docx.' }
$preview = if ($PreviewPdf) { $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($PreviewPdf) }
if ($preview -and [IO.Path]::GetExtension($preview) -ine '.pdf') { throw 'PreviewPdf must end in .pdf.' }
foreach ($target in @($output, $preview) | Where-Object { $_ }) {
    if (![IO.Directory]::Exists([IO.Path]::GetDirectoryName($target))) { throw "Output folder does not exist: $target" }
    if ([IO.File]::Exists($target) -and !$Force) { throw "Output already exists: $target. Use -Force to replace it." }
}

$tempParent = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd([IO.Path]::DirectorySeparatorChar)
$working = Join-Path $tempParent ('thuytrang-exam-' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($working)
$checkedDocx = Join-Path $working 'checked.docx'
$checkedPdf = Join-Path $working 'preview.pdf'
$doc = $null
$word = $null
$ownWord = $false
$spec = $null
$solutionImages = [Collections.Generic.List[object]]::new()
try {
    if ($PSCmdlet.ParameterSetName -eq 'FromMarkdown') {
        $solution = (Resolve-Path -LiteralPath $MarkdownPath).Path
        if ([IO.Path]::GetExtension($solution) -ine '.md') { throw 'MarkdownPath must end in .md.' }
        $inputDocument = Join-Path $working 'solution.html'
        [IO.File]::WriteAllText($inputDocument, (Convert-SolutionToHtml $solution $solutionImages), [Text.UTF8Encoding]::new($true))
    } else {
        $resolvedSpec = (Resolve-Path -LiteralPath $SpecPath).Path
        $specFolder = [IO.Path]::GetDirectoryName($resolvedSpec)
        $spec = Get-Content -Raw -Encoding UTF8 -LiteralPath $resolvedSpec | ConvertFrom-Json -AsHashtable -Depth 64
        if (!$spec.pages -or ($spec.pages | Where-Object { !$_.blocks })) { throw 'The spec needs a nonempty blocks list for each page.' }
        $package = Join-Path $working 'package'
        $pictures = @{ document = [Collections.Generic.List[string]]::new() }
        $types = [ordered]@{ document = 'document.main'; styles = 'styles'; settings = 'settings' }
        $paper = $spec.paper ?? @{}
        $width = Measure-Twips ($paper.width ?? 595.3)
        $height = Measure-Twips ($paper.height ?? 841.9)
        $orientation = if ($width -gt $height) { ' w:orient="landscape"' }
        $left = Measure-Twips ($paper.left ?? 32.25)
        $right = Measure-Twips ($paper.right ?? 32.25)
        $top = Measure-Twips ($paper.top ?? 98)
        $bottom = Measure-Twips ($paper.bottom ?? 54.5)
        $headDistance = Measure-Twips ($paper.header ?? 18.8)
        $footDistance = Measure-Twips ($paper.footer ?? 23.25)
        $textWidth = $width - $left - $right
        $wordRelationships = [Collections.Generic.List[string]]::new()
        $wordRelationships.Add((New-PackageRelationship 'rIdStyles' 'styles' 'styles.xml'))
        $wordRelationships.Add((New-PackageRelationship 'rIdSettings' 'settings' 'settings.xml'))
        $layouts = @(@{ Content = $spec; Type = 'default'; Suffix = 1 })
        if ($null -ne $spec.firstPage) { $layouts += @{ Content = $spec.firstPage; Type = 'first'; Suffix = 2 } }
        $sectionRefs = foreach ($layout in $layouts) {
            foreach ($side in 'header', 'footer') {
                if (!$layout.Content[$side]) { continue }
                $part = $side + $layout.Suffix
                $tag = if ($side -eq 'header') { 'hdr' } else { 'ftr' }
                $pictures[$part] = [Collections.Generic.List[string]]::new()
                $types[$part] = $side
                $blocks = @(New-ExamBlocks $layout.Content[$side] $part)
                if ($blocks[-1].TrimEnd().EndsWith('</w:tbl>')) { $blocks += New-ExamParagraph @{ line = 1 } $part }
                Write-PackagePart "word/$part.xml" ('<w:{0} xmlns:w="{1}" xmlns:r="{2}">{3}</w:{0}>' -f $tag, $wordNs, $officeRel, ($blocks -join ''))
                $wordRelationships.Add((New-PackageRelationship "rId$part" $side "$part.xml"))
                '<w:{0}Reference w:type="{1}" r:id="rId{2}"/>' -f $side, $layout.Type, $part
            }
        }
        $firstPage = if ($null -ne $spec.firstPage) { '<w:titlePg/>' }
        $body = for ($i = 0; $i -lt $spec.pages.Count; $i++) {
            New-ExamBlocks $spec.pages[$i].blocks 'document' ($i -gt 0)
        }
        $font = Escape-Xml ($spec.font ?? 'Times New Roman')
        $size = [int]([double]($spec.fontSize ?? 13) * 2)
        Write-PackagePart 'word/document.xml' @"
<w:document xmlns:w="$wordNs" xmlns:r="$officeRel"><w:body>$($body -join '')<w:sectPr>$($sectionRefs -join '')
<w:pgSz w:w="$width" w:h="$height"$orientation/><w:pgMar w:top="$top" w:right="$right" w:bottom="$bottom" w:left="$left" w:header="$headDistance" w:footer="$footDistance" w:gutter="0"/>$firstPage
</w:sectPr></w:body></w:document>
"@
        Write-PackagePart 'word/styles.xml' @"
<w:styles xmlns:w="$wordNs"><w:docDefaults><w:rPrDefault><w:rPr>
<w:rFonts w:ascii="$font" w:hAnsi="$font" w:eastAsia="$font" w:cs="$font"/><w:sz w:val="$size"/><w:szCs w:val="$size"/><w:lang w:val="vi-VN"/>
</w:rPr></w:rPrDefault></w:docDefaults></w:styles>
"@
        Write-PackagePart 'word/settings.xml' ('<w:settings xmlns:w="{0}"><w:autoHyphenation w:val="0"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>' -f $wordNs)
        Write-PackagePart '_rels/.rels' ('<Relationships xmlns="{0}">{1}</Relationships>' -f $packageRel, (New-PackageRelationship 'rId1' 'officeDocument' 'word/document.xml'))
        $wordRelationships.AddRange($pictures.document)
        Write-PackagePart 'word/_rels/document.xml.rels' ('<Relationships xmlns="{0}">{1}</Relationships>' -f $packageRel, ($wordRelationships -join ''))
        foreach ($part in $pictures.Keys) {
            if ($part -ne 'document' -and $pictures[$part].Count) {
                Write-PackagePart "word/_rels/$part.xml.rels" ('<Relationships xmlns="{0}">{1}</Relationships>' -f $packageRel, ($pictures[$part] -join ''))
            }
        }
        $overrides = foreach ($name in $types.Keys) {
            '<Override PartName="/word/{0}.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.{1}+xml"/>' -f $name, $types[$name]
        }
        Write-PackagePart '[Content_Types].xml' @"
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>
<Default Extension="png" ContentType="image/png"/>$($overrides -join '')</Types>
"@
        $inputDocument = Join-Path $working 'input.docx'
        [IO.Compression.ZipFile]::CreateFromDirectory($package, $inputDocument)
    }

    $word = New-Object -ComObject Word.Application
    if ($word.Documents.Count -ne 0) { throw 'The Word automation instance already has open documents.' }
    $ownWord = $true
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($inputDocument, $false, $true)
    if ($solutionImages.Count) {
        $pageSetup = $doc.PageSetup
        $usableWidth = $pageSetup.PageWidth - $pageSetup.LeftMargin - $pageSetup.RightMargin
        $usableHeight = $pageSetup.PageHeight - $pageSetup.TopMargin - $pageSetup.BottomMargin - 15
        foreach ($attachment in $solutionImages) {
            $anchor = $doc.Content.Duplicate
            $anchor.Find.ClearFormatting()
            $anchor.Find.MatchWildcards = $false
            if (!$anchor.Find.Execute($attachment.Marker)) { throw "Image position is missing: $($attachment.Path)" }
            $anchor.Text = ''
            $anchor.Collapse(1)
            $image = $doc.InlineShapes.AddPicture($attachment.Path, $false, $true, $anchor)
            $image.AlternativeText = $attachment.Alt
            $image.LockAspectRatio = -1
            if ($image.Width -gt $usableWidth) { $image.Width = $usableWidth }
            if ($image.Height -gt $usableHeight) { $image.Height = $usableHeight }
        }
    }
    $before = Get-WordPrintInfo $doc
    $doc.SaveAs2($checkedDocx, 12)
    if ($doc.CompatibilityMode -lt 15) {
        $doc.SetCompatibilityMode(15)
        $doc.Save()
    }
    $doc.Close(0)
    $doc = $null
    $doc = $word.Documents.Open($checkedDocx, $false, $true)
    $after = Get-WordPrintInfo $doc
    if ($doc.SaveFormat -notin 12, 16 -or $after.Pages -ne $before.Pages -or $after.Starts -cne $before.Starts -or
        $after.Body -cne $before.Body -or $after.Stories -cne $before.Stories -or $after.MainImages -ne $before.MainImages) {
        throw 'Word format, page breaks, text or images changed during save.'
    }
    if ($spec) {
        if ($after.Pages -ne $spec.pages.Count) { throw "Word rendered $($after.Pages) pages. The spec contains $($spec.pages.Count)." }
        $bodyBlocks = foreach ($page in $spec.pages) { $page.blocks }
        if ($after.Body -cne (Get-ExamSpecText $bodyBlocks)) { throw 'The Word body text differs from the spec.' }
        $stories = $after.Stories | ConvertFrom-Json
        for ($layoutIndex = 0; $layoutIndex -lt $layouts.Count; $layoutIndex++) {
            $layout = $layouts[$layoutIndex]
            if ($stories[2 * $layoutIndex].Text -cne (Get-ExamSpecText $layout.Content.header)) { throw "The $($layout.Type) Word header text differs from the spec." }
            if ($stories[2 * $layoutIndex + 1].Text -cne (Get-ExamSpecText $layout.Content.footer)) { throw "The $($layout.Type) Word footer text differs from the spec." }
        }
    }
    if ($preview) { $doc.ExportAsFixedFormat($checkedPdf, 17) }
    $format = $doc.SaveFormat
    $doc.Close(0)
    $doc = $null
    [IO.File]::Copy($checkedDocx, $output, $Force.IsPresent)
    if ($preview) { [IO.File]::Copy($checkedPdf, $preview, $Force.IsPresent) }
    [pscustomobject]@{ File = $output; Pages = $after.Pages; WordFormat = $format; PreviewPdf = $preview }
} finally {
    if ($null -ne $doc) { $doc.Close(0) }
    if ($null -ne $word) {
        if ($ownWord -and $word.Documents.Count -eq 0) { $word.Quit() }
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word)
    }
    $resolvedWorking = (Resolve-Path -LiteralPath $working).Path
    if ([IO.Path]::GetDirectoryName($resolvedWorking) -eq $tempParent -and [IO.Path]::GetFileName($resolvedWorking).StartsWith('thuytrang-exam-')) {
        Remove-Item -LiteralPath $resolvedWorking -Recurse -Force
    }
}
