# Linux execution

Ubuntu dependencies: `python3`, `python3-lxml`, `python3-pil`, `pandoc`, `libreoffice-writer`, `poppler-utils` and fonts supporting Vietnamese (Liberation Serif is available). Run from repository root.

- `python3 linux/list_exam_files.py`
- `python3 linux/export_exam_photo_region.py ktc/de_9212_1/original/1.jpg /tmp/exam.png --scale 2`
- `python3 linux/build_exam_docx.py --markdown ktc/de_9212_1/giai.md --output /tmp/giai.docx`
- `python3 linux/append_solution.py EXAM.docx giai.md --output /tmp/combined.docx --title "LỜI GIẢI – ĐỀ SỐ 9212.1"`
- `python3 linux/render_exam_preview.py /tmp/combined.docx /tmp/exam-review`

Append uses a separate section and explicit blank headers/footers; existing exam OOXML is preserved. Existing files are not overwritten without `--force`; the combined document must not be used as its own source. Use the exam-only version from Git for re-generation. Always render and compare the original exam pages, then visually inspect solution pages. Use editable Markdown tables for solution images before append; the append script supports rectangular pipe tables and rejects unsupported images rather than omitting them. Pandoc standalone supports Markdown images but does not reproduce the original Windows formatting exactly. Windows JSON layout specification mode has not yet been ported; all eight exam DOCX files already exist. Windows scripts remain available under `windows/`.

Each exam directory contains only the current DOCX and editable working copy giai.md at its root. All source photographs and the immutable original giai.md are stored under original/. Unreviewed working copies are not yet validated; see investigate_skill.md for the current status. Use original/ relative image paths in working Markdown.

## Minimal exam layout

Run from repository root; use a temporary output before publishing:

    python3 linux/simplify_exam_docx.py ktc/de_9212_2/de_9212_2.docx --output /tmp/exam-simple.docx --subject "Kế toán công" --code 9212.2 --tt107

This command is for an original-layout DOCX, not an already simplified document. Keep the subject, exam code, exact question text and relevant accounting basis, remove administrative header/footer and let the content reflow. The existing solution section is preserved. Render and verify every page before replacing the working DOCX. When appending a solution, use the simplified exam-only baseline and compare its rendered pages against the combined document. The older printed-layout baseline is available in commit 41152f7.

## Editable mathematical equations (TTCK)

Write one display formula per line, delimited by double dollar signs (for example, a fraction using LaTeX). The append script compiles display math through Pandoc to native Word equations (OMML). No raster images or raw LaTeX in the DOCX. Use text for the data, assumptions, and final rounded values; only use real tables when needed.

Install the math renderer on Ubuntu if missing: sudo apt-get install --no-install-recommends libreoffice-math . It must be compatible with the installed Writer. Without it, equation objects may be present in XML but invisible in the PDF. Render every page after appending, inspect equations, and verify the text and math objects against the source. Retain full precision in financial calculations; validate present values both by formula and explicit discounted cash flow sums.
