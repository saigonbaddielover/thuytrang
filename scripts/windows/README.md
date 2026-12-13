# Windows / Masus

PowerShell 7 gọi cùng implementation Python/Pandoc/OOXML trong ../common như Linux. Không còn Word COM hay JSON spec. Mares vẫn là môi trường phát hành PDF chuẩn để tránh sai khác phiên bản renderer và font giữa OS.

## Cài đặt một lần

Cần Python 3.10+, Pandoc, Times New Roman thật; để dựng/ghép PDF và preview chuẩn cần LibreOffice Writer/Math và Poppler (pdfinfo, pdftoppm, pdftotext, pdfunite). Cài Python từ python.org hoặc dùng lệnh cài có chủ đích:

    .\scripts\windows\setup.ps1 -InstallPython

Mở PowerShell mới, tạo venv cục bộ và cài lxml/Pillow:

    .\scripts\windows\setup.ps1

Cài Pandoc và LibreOffice từ nguồn chính thức hoặc winget; cài Poppler cho Windows, thêm thư mục bin vào PATH. Kiểm tra Get-Command pandoc,pdfinfo,pdftoppm,pdftotext,pdfunite. LibreOffice được tìm từ PATH hoặc thư mục cài đặt chuẩn. Không dùng alias Python Microsoft Store thay cho Python thực. Venv scripts/.venv/ đã được ignore.

## Lệnh từ root repo

    $qa = Join-Path $env:TEMP ("exam-qa-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory $qa | Out-Null
    .\scripts\windows\list_exam_files.ps1 | ConvertTo-Json -Depth 4
    .\scripts\windows\export_exam_photo_region.ps1 -ImagePath SOURCE.jpg -OutputPath "$qa/crop.png" -Crop 0,0,100,100 -Scale 2

Input tài liệu: DOCX, PDF, Markdown, JPG/JPEG/PNG/WebP/BMP/TIFF/GIF. XLSX chưa hỗ trợ. Phân loại nguồn như Linux. Đọc toàn bộ trang/khung của nguồn; crop dùng khung đầu.

    .\scripts\windows\build_exam_docx.ps1 -MarkdownPath "$qa/de.md" -OutputPath "$qa/de-only.docx" -Kind exam
    .\scripts\windows\normalize_docx.ps1 -Source INPUT.docx -Output "$qa/styled.docx" -Kind exam
    .\scripts\windows\simplify_exam_docx.ps1 -Source INPUT.docx -Output "$qa/simple.docx" -Subject "Tên môn" -Code 01
    .\scripts\windows\build_exam_docx.ps1 -MarkdownPath "$qa/giai.md" -OutputPath "$qa/solution.docx" -Kind solution
    .\scripts\windows\append_solution.ps1 -Exam "$qa/de-only.docx" -Markdown "$qa/giai.md" -Output "$qa/combined.docx" -Title "LỜI GIẢI - ĐỀ SỐ 01"

Chỉ dùng -TT107 khi đề yêu cầu. Bảo toàn source; không append vào combined; không dùng ảnh thay lời giải. Quy tắc Markdown, bảng, OMML và QA giống Linux.

    .\scripts\windows\render_exam_preview.ps1 -Source "$qa/combined.docx" -OutputFolder "$qa/after" -Dpi 150
    .\scripts\windows\export_pdf.ps1 -Sources "$qa/solution.docx" -Output "$qa/solution.pdf"
    .\scripts\windows\export_pdf.ps1 -Sources @("FIRST.docx","SECOND.docx","THIRD.docx") -Output "$qa/subject.pdf"

Dùng -Force chỉ khi cần thay output; không ghi vào original/ hoặc trùng source. Nếu chỉ cần xem PDF hiện có mà chưa cài Poppler, có thể dùng preview Windows Runtime, không dùng nó làm baseline pixel của renderer Linux:

    .\scripts\windows\render_exam_preview.ps1 -PdfPath INPUT.pdf -OutputFolder $qa

## Kiểm thử

    .\scripts\windows\invoke_document_tool.ps1 -Tool test_workflow

Kiểm tra source và output bằng workflow ../../exam_processing_skill.md, design ../../document_style.md. Script test dùng thư mục tạm và không đổi exams/. Không tuyên bố Word desktop đã được kiểm thử chỉ vì OOXML và LibreOffice đạt. Đồng bộ bằng Git sau khi kiểm tra working tree; chỉ publish từ bản đã duyệt trên Mares.
