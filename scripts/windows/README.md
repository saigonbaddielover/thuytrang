# Windows / Masus - native, không cài thêm dependency

PowerShell 7, .NET đi kèm PowerShell, System.Drawing, Windows Runtime PDF và
Times New Roman có sẵn trên Masus. Không cài Python/Pandoc/LibreOffice/Poppler,
không cần .NET SDK. Add-Type biên dịch document_native.cs trong bộ nhớ bằng
compiler có sẵn của PowerShell. DOCX/OMML được tạo và sửa trực tiếp bằng ZIP/XML.
Cùng workflow và config/document_style.json v2.3 với Linux; implementation riêng.

## Các lệnh từ root repository

    $qa = Join-Path $env:TEMP ("exam-qa-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory $qa | Out-Null
    .\scripts\windows\list_exam_files.ps1 | ConvertTo-Json -Depth 5
    .\scripts\windows\export_exam_photo_region.ps1 -ImagePath SOURCE.jpg -OutputPath "$qa/crop.png" -Crop 0,0,100,100 -Scale 2

Inventory nhận DOCX/PDF/MD/JPG/JPEG/PNG/WebP/BMP/TIFF/GIF; XLSX chưa xử lý.
Crop native hỗ trợ định dạng do System.Drawing decode được (JPG/PNG/BMP/TIFF/GIF);
WebP phụ thuộc codec, nếu không decode được dùng công cụ ảnh trên Mares.
Ảnh nhiều khung/trang phải kiểm tra đầy đủ, crop dùng khung đầu.

    .\scripts\windows\build_exam_docx.ps1 -MarkdownPath "$qa/de.md" -OutputPath "$qa/de-only.docx" -Kind exam
    .\scripts\windows\normalize_docx.ps1 -Source INPUT.docx -Output "$qa/styled.docx" -Kind exam
    .\scripts\windows\simplify_exam_docx.ps1 -Source INPUT.docx -Output "$qa/simple.docx" -Subject "Tên môn" -Code 01
    .\scripts\windows\build_exam_docx.ps1 -MarkdownPath "$qa/giai.md" -OutputPath "$qa/solution.docx" -Kind solution
    .\scripts\windows\append_solution.ps1 -Exam "$qa/de-only.docx" -Markdown "$qa/giai.md" -Output "$qa/combined.docx" -Title "LỜI GIẢI - ĐỀ SỐ 01"

Chỉ dùng -TT107 khi đề yêu cầu. Bảo toàn original/, không append vào combined.
Markdown tuyến tính: heading, bold/italic/code inline cơ bản, nhãn lựa chọn,
native numbering, bảng pipe hình chữ nhật. Công thức một dòng $$...$$ được chuyển
thành OMML native: fraction, chỉ số, lũy thừa, dấu ngoặc, căn bậc hai, math roman,
ký hiệu phổ biến; đã kiểm thử tập công thức TTCK. Không nhúng ảnh lời giải hay
dùng raw TeX thay công thức; lệnh TeX không hỗ trợ sẽ báo lỗi. Với Markdown
phức tạp hoặc hình minh họa, kiểm tra nguồn và dùng Mares nếu cần.
Không ghi vào original/ hoặc trùng input; mặc định không ghi đè.

## PDF

Windows Runtime render PDF nhưng không có API merge PDF lossless. Mặc định
Windows xuất/gộp PDF chuẩn qua SSH/SCP/tar có sẵn đến Mares, host alias mares,
repo /home/manhnd/workspace/SGBL/thuytrang. Kiểm hash nguồn và PDF trả về, chỉ
dùng thư mục QA tạm, không ghi vào repo ở xa. Cần mạng và SSH đã cấu hình.
Không raster hóa PDF, không chuyển PDF sang Word để gộp.

    .\scripts\windows\export_pdf.ps1 -Sources "$qa/solution.docx" -Output "$qa/solution.pdf"
    .\scripts\windows\export_pdf.ps1 -Sources @("FIRST.docx","SECOND.docx","THIRD.docx") -Output "$qa/subject.pdf"
    .\scripts\windows\render_exam_preview.ps1 -Source "$qa/combined.docx" -OutputFolder "$qa/after" -Dpi 150
    .\scripts\windows\render_exam_preview.ps1 -PdfPath INPUT.pdf -OutputFolder "$qa/preview"

Nếu chạy trực tiếp trong desktop tương tác và Word đang đóng, có thể dùng
-Renderer Word để xuất một DOCX bằng Office đã có. Không chạy COM qua SSH,
không tuyên bố Word desktop đã được kiểm thử khi chỉ kiểm tra OOXML.
Đây không phải renderer canonical và không hỗ trợ gộp PDF.

## QA và đồng bộ

    .\scripts\windows\test_workflow.ps1
    .\scripts\windows\test_workflow.ps1 -TestPdf

Kiểm nội dung, OMML, bảng, nhãn, quy chuẩn v2.3 và preview tất cả trang.
Hai implementation không bảo đảm DOCX giống byte hay xuống dòng y hệt; chỉ
so pixel khi dùng cùng input/renderer. Bản chính duy nhất phát hành trên Mares,
đồng bộ file đã QA bằng Git để có chính xác cùng DOCX/PDF. Không tự xuất lại
bộ đề đã chốt. Xem ../../exam_processing_skill.md và ../../document_style.md.

### Giới hạn kiểm thử qua SSH
Native DOCX và preview PDF đã chạy trên Masus không cần cài dependency.
Khi export PDF qua phiên SSH lồng nhau, phiên điều khiển có thể không trả
exit status dù Mares đã render xong. Cầu nối có timeout và kiểm SHA-256;
nếu không nhận đủ trạng thái/file hợp lệ thì báo lỗi, không thay output.
Khi gặp lỗi, chạy export trên Mares rồi đồng bộ bản đã QA; không coi
Word/LibreOffice là cùng renderer hoặc tuyên bố mọi bài test PDF đã đạt.
