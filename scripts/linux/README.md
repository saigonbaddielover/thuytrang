# Linux / Mares

Mares là môi trường xuất bản chuẩn. Implementation Linux ở ../common; Windows có implementation native riêng. Cùng workflow và Design System v2.3 (../config/document_style.json). Không cần Word COM, JSON spec hay file DOC cũ.

## Dependencies

Ubuntu: Python 3.10+, lxml, Pillow, Pandoc, LibreOffice Writer/Math, Poppler, Times New Roman thật.

    sudo apt-get install python3 python3-lxml python3-pil pandoc libreoffice-writer libreoffice-math poppler-utils librsvg2-bin
    bash scripts/linux/install_fonts.sh

Hoặc dùng venv với scripts/requirements.txt cho Python dependencies. Không commit font, venv, ảnh preview hay file QA. Đọc ../../exam_processing_skill.md và ../../document_style.md trước khi xử lý.

SVG cần librsvg2-bin để Pandoc tạo ảnh dự phòng. Cú pháp một dòng riêng: `![Mô tả](diagram.svg){width=13cm}`. Đường dẫn tương đối với Markdown, không trỏ vào original/ hoặc URL. Dùng được cho combined và solution-only trên Linux; Windows native chưa hỗ trợ, dùng Mares để dựng bản chuẩn.

## Lệnh từ root repo

    qa=$(mktemp -d /tmp/exam-qa.XXXXXX)
    python3 scripts/linux/list_exam_files.py
    python3 scripts/linux/list_exam_files.py --root exams/ktcb --json
    python3 scripts/linux/export_exam_photo_region.py SOURCE.jpg "$qa/crop.png" --crop 0 0 100 100 --scale 2

Input tài liệu: DOCX, PDF, Markdown, JPG/JPEG/PNG/WebP/BMP/TIFF/GIF. XLSX chưa hỗ trợ. Inventory liệt kê cả nguồn DOCX/PDF/MD/ảnh, working files và định dạng chưa hỗ trợ. Tên nguồn có tiền tố giai/solution/loi_giai được phân loại là lời giải; đọc trực tiếp nếu tên không rõ. Ảnh nhiều trang/khung phải kiểm tra toàn bộ; crop thao tác trên khung đầu.

Chép đề từ nguồn vào Markdown tạm hoặc dùng DOCX gốc làm baseline đề-only sau khi đọc và QA. Tối giản chỉ khi thích hợp:

    python3 scripts/linux/build_exam_docx.py --markdown "$qa/de.md" --output "$qa/de-only.docx" --kind exam
    python3 scripts/common/normalize_docx.py INPUT.docx --output "$qa/styled.docx" --kind exam
    python3 scripts/linux/simplify_exam_docx.py INPUT.docx --output "$qa/simple.docx" --subject "Tên môn" --code 01

Chỉ dùng --tt107 nếu đề chỉ định; không chạy simplify trên bản đã tối giản. Hai chế độ output:

    python3 scripts/linux/build_exam_docx.py --markdown "$qa/giai.md" --output "$qa/solution.docx" --kind solution
    python3 scripts/linux/append_solution.py "$qa/de-only.docx" "$qa/giai.md" --output "$qa/combined.docx" --title "LỜI GIẢI - ĐỀ SỐ 01"

Chế độ combined chỉ nhận đề-only, không append lại vào file đã ghép. Giữ đúng nhãn câu, danh sách, bảng, dữ kiện, công thức và nội dung đề. Markdown lời giải dùng heading, bold/italic đơn giản, danh sách, bảng pipe hình chữ nhật và mỗi display math trên một dòng $$...$$ (OMML). Cho phép đồ thị minh họa tự vẽ SVG/PNG/JPEG nội bộ, không nhúng ảnh chụp lời giải, không dùng inline LaTeX trong append; kiểm tra văn bản đầu ra và tất cả trang.

    python3 scripts/linux/render_exam_preview.py "$qa/de-only.docx" "$qa/before" --dpi 150
    python3 scripts/linux/render_exam_preview.py "$qa/combined.docx" "$qa/after" --dpi 150
    python3 scripts/linux/export_pdf.py "$qa/solution.docx" --output "$qa/solution.pdf"
    python3 scripts/linux/export_pdf.py FIRST.docx SECOND.docx THIRD.docx --output "$qa/subject.pdf"

Xuất PDF riêng hoặc tổng hợp theo chế độ đã chốt, không tự sửa các đề khác. Export nhận danh sách DOCX/PDF đã duyệt theo thứ tự tường minh; kiểm tra số trang, lớp text và pixel trước khi thay output. Với combined so trang đề với baseline, rồi xem mọi trang lời giải; kiểm tra OMML, bảng, font thật và lớp text. Không ghi vào original/ hoặc trùng input; mặc định không ghi đè, chỉ dùng --force để thay output đã QA.

## Kiểm thử và đồng bộ

    python3 scripts/common/test_workflow.py

Chạy smoke test trên fixture tạm, không thay exams/. Sau QA mới publish, git diff --check, commit, push khi được yêu cầu. Kiểm tra working tree và commit máy đích trước khi pull --ff-only. Khi dùng SSH vào Masus, sử dụng PowerShell 7 (pwsh), không chạy Word COM. Các hướng dẫn và công cụ Windows tương ứng: ../windows/README.md.
