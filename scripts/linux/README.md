# Linux execution

Ubuntu dependencies: `python3`, `python3-lxml`, `python3-pil`, `pandoc`, `libreoffice-writer`, `libreoffice-math`, `poppler-utils` and genuine Times New Roman (run scripts/linux/install_fonts.sh). Run from repository root.

- `python3 scripts/linux/list_exam_files.py`
- `python3 scripts/linux/export_exam_photo_region.py exams/ktc/de_9212_1/original/1.jpg /tmp/exam.png --scale 2`
- `python3 scripts/linux/build_exam_docx.py --markdown exams/ktc/de_9212_1/giai.md --output /tmp/giai.docx`
- `python3 scripts/linux/append_solution.py EXAM.docx giai.md --output /tmp/combined.docx --title "LỜI GIẢI – ĐỀ SỐ 9212.1"`
- `python3 scripts/linux/render_exam_preview.py /tmp/combined.docx /tmp/exam-review`

Append uses a separate section and blank administrative headers and centered page numbers; exam content is preserved and shared document styling applied. Existing files are not overwritten without `--force`; the combined document must not be used as its own source. Use the exam-only version from Git when available, otherwise reconstruct it from the immutable source images and verify. Always normalize the exam-only baseline using the shared style first, then render and compare the exam pages, then visually inspect solution pages. Use editable Markdown tables for solution images before append; the append script supports rectangular pipe tables and rejects unsupported images rather than omitting them. Pandoc standalone supports Markdown images but does not reproduce the original Windows formatting exactly. Windows JSON layout specification mode has not yet been ported. For a new exam, manually transcribe the source images into temporary Markdown, build an exam-only DOCX, then apply the minimal layout and verify against the photographs. Windows scripts remain available under `scripts/windows/`.

Each exam directory contains only the current DOCX and editable working copy giai.md at its root. All source photographs and the immutable original giai.md are stored under original/. For a new exam, only create working deliverables after verification; see ../../exam_processing_log.md for the review history. Working Markdown for append must contain no image references; transcribe source solution images into editable text or tables.

## Minimal exam layout

Run from repository root; use a temporary output before publishing:

    python3 scripts/linux/simplify_exam_docx.py exams/ktc/de_9212_2/de_9212_2.docx --output /tmp/exam-simple.docx --subject "Kế toán công" --code 9212.2 --tt107

This command is for an original-layout DOCX, not an already simplified document. Keep the subject, exam code, exact question text and relevant accounting basis, remove administrative header/footer and let the content reflow. The existing solution section is preserved. Render and verify every page before replacing the working DOCX. When appending a solution, use the simplified exam-only baseline and compare its rendered pages against the combined document. For the original batch only, the older printed-layout baseline is available in commit 41152f7.

## Editable mathematical equations (TTCK)

Write one display formula per line, delimited by double dollar signs (for example, a fraction using LaTeX). The append script compiles display math through Pandoc to native Word equations (OMML). No raster images or raw LaTeX in the DOCX. Use text for the data, assumptions, and final rounded values; only use real tables when needed.

Install the math renderer on Ubuntu if missing: sudo apt-get install --no-install-recommends libreoffice-math . It must be compatible with the installed Writer. Without it, equation objects may be present in XML but invisible in the PDF. Render every page after appending, inspect equations, and verify the text and math objects against the source. Retain full precision in financial calculations; validate present values both by formula and explicit discounted cash flow sums.

## Làm remote hiệu quả qua SSH

- Lệnh ngắn: ssh -o BatchMode=yes -o ConnectTimeout=8 masus hostname. Kiểm tra exit code và timeout; Windows dùng PowerShell, không dùng lệnh Linux trực tiếp.
- Lệnh PowerShell dài: lưu script UTF-8 và truyền bằng SCP hoặc gửi base64 qua stdin cho một PowerShell command ngắn; tránh EncodedCommand quá dài (giới hạn Windows cmd.exe). Không dùng iex cho chuỗi phức tạp; tạo ScriptBlock và gọi bằng &. Dùng $ErrorActionPreference='Stop', log rõ từng bước.
- Copy repo nhiều file nhỏ: dùng một luồng TAR qua SSH thay vì SCP -r. Ví dụ chạy từ Linux: ssh -o BatchMode=yes masus 'tar.exe -C D:/workspace -cf - thuytrang' > /tmp/thuytrang.tar; kiểm tra tar -tf, giải nén vào thư mục mới, kiểm tra git fsck và git status. Không ghi đè một workspace đang có thay đổi. SCP phù hợp file đơn.
- Mares exec_session_start/write_stdin có thể dùng với lệnh dài có tiến độ; vẫn có idle TTL/hard TTL. Khi timeout kiểm tra file và process trước khi chạy lại, không tự động lặp lệnh ghi file. Không cần runner riêng cho repo này.
- Word COM qua SSH non-interactive có thể treo (đã gặp ở bước ghép sau khi tạo được solution.docx); tăng timeout không chữa deadlock. Dùng OOXML + LibreOffice trên Linux; chỉ kiểm tra Word desktop nếu cần. Không kill tiến trình Word không thuộc tác vụ.
- Khi đồng bộ trở lại Windows, chỉ chuyển file đã QA hoặc dùng Git; kiểm tra thay đổi phía Windows trước khi ghi đè.

## Shared document style

All maintained Linux DOCX builders apply scripts/config/document_style.json through scripts/common/normalize_docx.py. For an existing document, normalize to a separate temporary output, verify text, equations and all rendered pages, then publish. See ../../document_style.md. Run scripts/linux/install_fonts.sh to install genuine Times New Roman locally; the renderer refuses silent substitution for ordinary text.
