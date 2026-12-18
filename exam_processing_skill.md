# Exam Processing Skill — Số hóa, kiểm chứng và xuất bản đề thi

Quy trình tái sử dụng để chuyển đề thi và lời giải nguồn (DOCX, PDF, Markdown, ảnh) thành Markdown và DOCX đã kiểm chứng, PDF riêng hoặc tổng hợp theo môn. Áp dụng cho mọi đề/môn mới. Kết quả kiểm chứng từng đề và lịch sử xuất bản được lưu riêng tại [log.md](log.md); chỉ tra khi cần tham khảo tiền lệ, không dùng đáp án cũ thay cho kiểm chứng độc lập.

## 1. Input, output và cấu trúc repository

Workspace chính: `/home/manhnd/workspace/SGBL/thuytrang` trên Ubuntu/Mares. Bản Windows: `D:\workspace\SGBL\thuytrang` trên masus. Chạy công cụ từ root repo. Mares là workspace chính và môi trường xuất PDF chuẩn; Windows dùng PowerShell 7/.NET/OOXML native và runtime có sẵn; không cài thêm Python, Pandoc, LibreOffice, Poppler hoặc SDK. Không chỉnh song song hai bản.

```text
thuytrang/
├── exam_processing_skill.md          # workflow tái sử dụng
├── log.md                            # nhật ký kiểm chứng, không phải workflow
├── document_style.md                 # quy chuẩn thẩm mỹ
├── scripts/                          # toàn bộ code
│   ├── config/document_style.json
│   ├── common/
│   ├── linux/
│   └── windows/
└── exams/                            # toàn bộ dữ liệu và sản phẩm theo môn
    └── <mon>/
        ├── de_<ma_de>/
        │   ├── original/             # input bất biến
        │   │   ├── 1.jpg             # trang đề 1
        │   │   ├── 2.jpg             # nếu có
        │   │   ├── <de_goc>.docx    # hoặc PDF/MD thay cho ảnh
        │   │   ├── giai.md           # lời giải gốc
        │   │   └── giai_*.jpg        # ảnh giải/bảng tính, nếu có
        │   ├── giai.md               # output lời giải đã kiểm chứng
        │   ├── de_<ma_de>.docx       # lời giải riêng hoặc đề + lời giải
        │   └── de_<ma_de>.pdf        # tùy yêu cầu
        ├── de_<ma_de_khac>/...
        └── <mon>.pdf                 # PDF tổng hợp các đề của môn (tùy yêu cầu)
```

- **Phạm vi tài liệu:** DOCX, PDF, MD và ảnh (JPG/JPEG, PNG, WebP, BMP, TIFF, GIF). XLSX dành cho mở rộng sau, chưa hỗ trợ xử lý tự động. Không yêu cầu JSON spec, DOC cũ hay định dạng trung gian khác làm input/output tài liệu. JSON cấu hình và file code là nội bộ kỹ thuật, không phải tài liệu đề thi.
- Để thêm đề/môn mới, tạo `exams/<mon>/de_<ma_de>/original/` và đưa đề gốc DOCX/PDF/MD hoặc ảnh theo thứ tự 1, 2, ... vào đó; có thể kèm lời giải gốc ở các định dạng trên. Đặt tên nguồn lời giải có tiền tố giai/solution/loi_giai nếu có thể; nếu tên nguồn không rõ, đọc trực tiếp để phân loại, không đổi tên nguồn đã nhận. Dùng mã môn ngắn và mã đề nhất quán.
- Chỉ đọc `original/`, không đổi tên, chỉnh sửa, xóa, ghi đè hay thay thế bất kỳ byte nào của nguồn. Nếu thiếu dữ liệu, ghi rõ; không bịa nội dung.
- Mỗi thư mục đề giữ `original/`, `giai.md`, `de_<ma_de>.docx` và PDF từng đề nếu được yêu cầu. DOCX có hai chế độ: chỉ lời giải (solution-only) hoặc đề + lời giải (combined). Giữ chế độ đầu ra đã chốt cho đề/môn; không tự đổi. PDF riêng từng đề nằm cạnh DOCX, PDF tổng hợp (nếu yêu cầu) ở `exams/<mon>/<mon>.pdf`. Với môn mới, nếu chưa chỉ định, mặc định combined và PDF tổng hợp; có thể chọn solution-only và PDF riêng khi phù hợp yêu cầu.
- Bản chép đề, DOCX đề-only dùng để QA, ảnh render, file trung gian chỉ nằm trong thư mục QA riêng (Linux /tmp, Windows $env:TEMP); không đưa vào repo. Ghi chú nghiên cứu chung dạng MD có thể nằm ở thư mục môn.
- Toàn bộ dữ liệu và sản phẩm theo môn nằm trong exams/. Code, hướng dẫn kỹ thuật và tiện ích nằm trong `scripts/`; không đặt script bên cạnh đề. Không hard-code danh sách môn/đề cũ vào quy trình.
- Chỉ xử lý đề mới hoặc đề được yêu cầu sửa. Khi một đề của môn thay đổi, xuất lại PDF riêng tương ứng nếu có và PDF tổng hợp của môn nếu có; lấy đúng danh sách DOCX đã duyệt. Không tự tạo thêm loại output hoặc sửa đề khác. Giữ nguyên các PDF môn không liên quan.

## 2. Kiểm kê và đọc nguồn

1. Kiểm tra Git status, xác định phạm vi yêu cầu và danh sách đề cần xử lý. Dùng `python3 scripts/linux/list_exam_files.py` (Windows: `scripts/windows/list_exam_files.ps1`). Với đề mới, thư mục mã đề có thể chưa có giai.md và DOCX: đó là trạng thái đầu vào hợp lệ.
2. Đọc trực tiếp toàn bộ nguồn đề và lời giải. Với DOCX/MD, đọc văn bản, bảng, hình và công thức; với PDF, đọc lớp text và render các trang để kiểm tra bố cục/ảnh; với ảnh, đọc theo thứ tự số trang, xử lý EXIF và phóng to vùng chữ bằng `export_exam_photo_region`. Ảnh nhiều khung/trang phải kiểm tra đầy đủ; không tự coi khung đầu là toàn bộ tài liệu. OCR chỉ hỗ trợ, phải đối chiếu lại. Xác nhận tên môn, mã đề, ngày thi, số câu, điểm, dữ kiện, đơn vị, dòng chuyển trang và điều kiện áp dụng.
3. Lập đối chiếu từng câu/ý giữa đề và lời giải, phát hiện thiếu câu, nhầm mã đề, sai số, mâu thuẫn hoặc chữ không đọc chắc. Không mặc định lời giải gốc đúng.

## 3. Kiểm chứng chuyên môn và chuẩn lời giải

- Tự giải độc lập từng câu, kiểm tra tất cả lựa chọn trắc nghiệm, phép tính, công thức, lập luận và số liệu liên quan. **Ưu tiên giáo trình chính thức được giảng dạy, giáo trình tham khảo và đề cương học phần của trường/lớp.** Bám sát kiến thức, thuật ngữ và phương pháp đã học; không lấy luật tại ngày thi hoặc quy định mới để phủ định đáp án theo giáo trình. Khi đề chỉ định một văn bản/chế độ cụ thể, dùng đúng văn bản/chế độ đó. Nếu cần đối chiếu pháp luật ngoài phạm vi giáo trình, chỉ ghi khác biệt trong log.md, không tự đổi đáp án. Nếu thiếu giáo trình hoặc đáp án chính thức, ghi rõ giới hạn; không tuyên bố đã đối chiếu toàn văn khi chưa có. Ghi nguồn, điều khoản và bất định vào log.md; không dùng link chưa kiểm tra làm bằng chứng. Nếu đề mơ hồ, chọn một kịch bản có căn cứ, ghi giả định ngắn trong bài làm và các phương án khác trong log.md.
- Kế toán: kiểm tra chế độ tài khoản, nguồn kinh phí, thuế, số dư, Nợ/Có, bút toán ngoài bảng, FIFO, hao mòn/khấu hao, kết chuyển. Tính lại các câu phụ thuộc, đối chiếu tổng thu/chi và cân đối. Không ép chế độ của đề cũ lên môn/đề mới.
- Định giá tài chính: xác định dòng tiền, thời điểm, kỳ hạn, số kỳ còn lại, lãi suất và đơn vị. Tính bằng công thức và tổng dòng tiền chiết khấu độc lập; với niên kim kiểm dư nợ cuối kỳ bằng 0 và không cộng mệnh giá hai lần. Giữ đủ độ chính xác nội bộ, làm tròn ở kết quả cuối. Với môn mới khác, xây dựng kiểm tra chuyên môn phù hợp.
- **Đầu ra là bài làm hoàn chỉnh để nộp (exam-ready, copy-ready), không phải tutorial, lời bình kiểm chứng hay hướng dẫn chấm.** Nếu có lời giải gốc, bám sát nguồn đó; nếu không có, tự giải từ đề: giữ đúng phần đã đúng, thứ tự câu, NV, ý a)/b), dòng Nợ/Có và cách biểu diễn. Chỉ sửa sai, bổ sung ý thiếu để trả lời đủ đề và rút gọn phần thừa.
- **Giữ cách người học đã quen:** giữ ký hiệu, thứ tự biểu diễn, phân số, lũy thừa, cách viết phần trăm nếu đúng. Không thay PV bằng P, 8,5% bằng 0,085 hoặc đổi dạng lũy thừa chỉ vì tương đương. Có thể dùng dạng khác để kiểm chứng nội bộ.
- **Ưu tiên cách B:** văn bản tuyến tính dễ chép; bút toán từng tài khoản một dòng, bài tính có công thức → thay số → kết quả + đơn vị. Không tái tạo lưới Excel nếu không cần. Bảng dữ liệu thực sự cần hàng/cột (ví dụ so sánh) dùng bảng Markdown và Word Table thật. Không nhúng ảnh chụp lời giải vào sản phẩm. Cho phép đồ thị minh họa tự vẽ SVG/PNG/JPEG bằng tham chiếu Markdown một dòng riêng, ví dụ `![Mô tả](diagram.svg){width=13cm}`; dùng pipeline Linux/Mares, Windows native chưa hỗ trợ.
- Công thức cần phân số, chỉ số, số mũ dùng display math LaTeX một dòng `$$...$$`; append chuyển thành Word Equation OMML qua Pandoc. Script hiện chưa hỗ trợ inline math tùy ý; không dùng ảnh hay LaTeX thô làm thay thế. Kiểm tra hình thức hiển thị sau render.
- Trắc nghiệm chốt đáp án và giải thích trực tiếp; không đưa tranh luận chấm điểm vào bài. Lý thuyết đủ ý, không kéo dài không cần thiết. Bài làm chỉ nêu giả định ngắn thực sự cần và căn cứ giáo trình/chuẩn mực được dạy ngắn nếu giúp chứng minh đáp án. Không cam kết điểm tối đa khi chưa có đáp án/thang chấm chính thức.
- Dấu câu lời giải: chỉ dùng dấu câu QWERTY; cấm em dash, en dash, ngoặc kép/nháy đơn cong và dấu ba chấm Unicode; dùng hyphen, dấu nháy thẳng và ba dấu chấm ASCII theo document_style.md. Giữ chữ tiếng Việt, ký hiệu toán học, bullet Word và nguyên văn đề gốc. Rà Markdown và DOCX trước khi publish.
- Tiêu đề câu trong lời giải bỏ thang điểm, giữ số câu và tên nội dung nếu có. Các câu/phần nối tiếp tự nhiên, không ép ngắt trang giữa các câu; chỉ ngắt khi có lý do bố cục rõ ràng. Giữ nguyên điểm số và nội dung đề gốc.
- Soạn working giai.md tạm trong QA; đọc lại từ góc nhìn thí sinh. Chỉ đưa vào thư mục đề sau khi kiểm tra đầy đủ.

## 4. Số hóa đề thi và dựng DOCX

- Đề in bất biến về nội dung. Giữ nguyên câu hỏi, phương án, thứ tự, điểm số, số liệu, công thức, bảng và điều kiện giải bài; không sửa cả lỗi đánh máy nếu nó là một phần đề. Header tối giản chỉ gồm MÔN THI, ĐỀ SỐ; giữ điều kiện chuyên môn cần thiết (ví dụ TT107 nếu đề quy định). Bỏ logo, tên trường, khóa, địa điểm, giờ thi, header/footer hành chính. Ngày thi vẫn ghi trong log.md để xác định bối cảnh, không dùng ngày thi để thay thế giáo trình.
- Tuân thủ [document_style.md](document_style.md) và [scripts/config/document_style.json](scripts/config/document_style.json): A4, Times New Roman thật, nội dung 11 pt, lề 1,75 cm, giãn dòng 1,15; quy chuẩn v2.3 yêu cầu đoạn văn Justify/thụt dòng đầu 0,75 cm, danh sách Word thật với hanging indent, tiêu đề phân cấp bằng Word Styles và các ngoại lệ cho bút toán/dữ liệu/bảng/công thức. Các script dựng và ghép tự áp dụng cấu hình chung. Giữ character spacing mặc định (100%, 0 pt), kiểm tra khoảng trắng do Justify; bảng dùng padding ngang 0,15 cm/dọc 0,1 cm, giãn dòng 1,0, AutoFit và in đậm dòng tổng cộng. Không dùng font thay thế âm thầm. Kiểm tra nhãn danh sách hiển thị, căn lề, thụt dòng và các ngoại lệ; không tự động xuất lại đề cũ chỉ vì đổi quy chuẩn. Giữ tiêu đề cùng nội dung tiếp theo. Bảng/công thức trong đề phải giữ dữ liệu, biểu diễn chỉnh sửa được khi có thể. Chỉ giữ hình minh họa nếu cần để hiểu câu hỏi.
- **Nguồn đề ảnh/PDF/MD:** chép đúng nội dung vào Markdown tạm, kiểm tra lại với nguồn. Dựng DOCX đề-only bằng `build_exam_docx --kind exam`; Pandoc có thể sinh numbering, cần QA đúng nhãn phương án, công thức và bảng. Không dùng Markdown lời giải làm bản chép đề.
- **Nguồn đề DOCX:** đọc trực tiếp và sao chép bản đề-only vào QA nếu cần. Chuẩn hóa bản sao, bỏ phần hành chính bằng `simplify_exam_docx` khi phù hợp (kiểm tra mọi câu và đầu đề; không áp dụng lên bản đã tối giản). Chỉ dùng `--tt107` khi đề chỉ định. Không append vào DOCX đã chứa lời giải.
- **Chế độ solution-only:** dựng trực tiếp Markdown lời giải đã QA bằng `build_exam_docx --kind solution`, không ghép đề. **Chế độ combined:** dựng/chuẩn hóa đề-only, sau đó ghép `giai.md` bằng `append_solution`. Giữ số trang liên tục, lời giải bắt đầu trang mới; không bắt buộc ngắt trang giữa các câu lời giải. Chỉ giữ ngắt trang có lý do bố cục rõ ràng.
- Linux dùng scripts/common/ (Python/Pandoc); Windows dùng scripts/windows/ (PowerShell 7/.NET/OOXML native). Cùng cấu hình v2.3 và quy tắc nội dung, không bắt buộc chung implementation. Không dùng JSON spec làm input tài liệu. Windows hỗ trợ Markdown tuyến tính, bảng pipe và tập TeX display math được kiểm thử; cú pháp ngoài phạm vi phải báo lỗi hoặc xử lý có chủ đích từ nguồn, không silently flatten công thức. Normalizer chuẩn bị đoạn kết rỗng sau bảng cuối đề để việc ghép section không làm dịch bảng; phải duyệt baseline sau chuẩn hóa. Giữ đề-only trong QA đến khi nghiệm thu; nếu cần dựng lại sau này, lấy từ nguồn gốc hoặc Git và kiểm chứng, không coi commit cũ là baseline chung.

Ví dụ lệnh (chạy từ root, thay đường dẫn và mã thực tế):

```bash
qa=$(mktemp -d /tmp/exam-qa.XXXXXX)
# Sau khi chép đề từ ảnh vào "$qa/de.md", chưa kèm lời giải:
python3 scripts/linux/build_exam_docx.py --markdown "$qa/de.md" --output "$qa/de-only.docx" --kind exam
# Chỉnh/kiểm tra bố cục đề-only tối giản trước khi tiếp tục.
# Soạn lời giải đã kiểm chứng tại "$qa/giai.md".
python3 scripts/linux/append_solution.py "$qa/de-only.docx" "$qa/giai.md" \
  --output "$qa/combined.docx" --title "LỜI GIẢI - ĐỀ SỐ <ma_de>"
python3 scripts/linux/render_exam_preview.py "$qa/de-only.docx" "$qa/before" --dpi 150
python3 scripts/linux/render_exam_preview.py "$qa/combined.docx" "$qa/after" --dpi 150
# Hoặc với chế độ chỉ lời giải:
python3 scripts/linux/build_exam_docx.py --markdown "$qa/giai.md" --output "$qa/solution.docx" --kind solution
```

## 5. QA bắt buộc trước khi publish

- Đối chiếu toàn bộ văn bản đề-only (nếu có) với đề gốc DOCX/PDF/MD/ảnh, bao gồm nhãn, đơn vị và số liệu; đối chiếu lời giải với Markdown đã chốt. Kiểm tra nội dung bảng từng ô và phương trình OMML (không chỉ đếm số lượng).
- Với combined, render đề-only đã áp dụng document style và DOCX ghép bằng cùng LibreOffice/Poppler, cùng DPI (150 mặc định QA). So từng trang đề bằng pixel/sha256 để xác nhận không đổi. Với cả hai chế độ, xem trực quan mọi trang lời giải: font tiếng Việt, công thức đủ phân số/chỉ số, bảng không tràn, không mất dòng, không trang trắng ngoài ý muốn. Kiểm tra công thức hiển thị bằng libreoffice-math tương thích với Writer; thiếu math renderer có thể gây khoảng trắng dù XML đủ phương trình.
- Kiểm tra DOCX hợp lệ (ZIP/OOXML), cỡ chữ theo JSON, Times New Roman thật trong PDF (pdffonts; ngoại trừ ký hiệu toán), PDF đọc được và có văn bản có thể tìm kiếm; đối chiếu văn bản và trang render sau export. Không tuyên bố đã kiểm tra Word desktop nếu chỉ dùng LibreOffice. Khi lỗi, sửa bản tạm, render lại, không publish bản chưa đạt.
- **Tương đương liên nền tảng:** kiểm văn bản và nhãn danh sách, cấu trúc OMML, nội dung từng ô bảng, font/cỡ/lề/giãn dòng/semantic styles theo cấu hình chung. Render bằng cùng engine khi so pixel. Hai builder độc lập có thể khác byte và cách xuống dòng; không tuyên bố pixel-identical nếu chưa kiểm. Bản phát hành duy nhất là bản đã QA trên Mares; nếu cần bản y hệt, đồng bộ chính DOCX/PDF đã duyệt bằng Git/SSH và đối chiếu hash.
- Chỉ sau QA mới thay `exams/<mon>/de_<ma_de>/giai.md` và `de_<ma_de>.docx`. So hash nguồn original trước/sau, đảm bảo không đụng các đề ngoài phạm vi.

## 6. Xuất PDF riêng hoặc tổng hợp

1. Giữ đúng loại PDF đã chốt (riêng từng đề, tổng hợp môn, cả hai hoặc không xuất nếu người dùng yêu cầu). Chọn danh sách DOCX đã QA theo thứ tự người dùng chỉ định hoặc mã đề theo thứ tự tự nhiên. Không tự bỏ sót đề, không ghép trùng PDF với DOCX của cùng một đề. Nếu môn chưa hoàn tất, ghi rõ phạm vi.
2. Dùng `export_pdf` với danh sách DOCX/PDF đã duyệt, theo thứ tự tường minh. Công cụ chuyển DOCX sang PDF bằng LibreOffice headless/profile riêng, gộp PDF bằng Poppler; so số trang, lớp text và từng pixel với bản nguồn trước khi ghi output. Windows dùng SSH/SCP sẵn có tới Mares để export/gộp PDF chuẩn (kiểm SHA-256 nguồn và output, thư mục QA tách biệt). Windows Runtime render PDF để xem; Word có thể xuất một DOCX trong desktop tương tác, không dùng COM qua SSH. Không có API Windows Runtime gộp PDF lossless; không raster hóa hay chuyển PDF qua Word để gộp.
3. Chạy thử trong QA, xem toàn bộ trang, kiểm tra văn bản có thể tìm kiếm, font thật, bảng/công thức và thứ tự trang. Chỉ publish PDF vào đường dẫn được chốt sau QA. Không tự đổi chế độ output.
4. Chuyển file đã QA/Git sang máy khác khi được yêu cầu; đối chiếu SHA-256 và không ghi đè thay đổi ngoài phạm vi.

## 7. Nhật ký, code và Git

- Sau mỗi đề, thêm một mục trong log.md: ngày kiểm chứng, nguồn đã đọc, đáp án/kết quả gốc và mới, lỗi đã sửa, căn cứ/giả định và bất định, tính lại độc lập, kiểm tra DOCX/PDF, giới hạn kiểm tra. Chỉ ghi điều đã thực hiện, không dựng nguồn hoặc kết quả giả.
- Cập nhật script khi gặp lỗi hoặc thao tác lặp có thể tái sử dụng; kiểm thử với dữ liệu đang làm hoặc fixture tạm, ghi hướng dẫn kỹ thuật ở `scripts/linux/README.md` hoặc `scripts/windows/README.md`. Không buộc đề đã hoàn thành thay định dạng chỉ vì cải tiến code.
- Dùng Git để xem thay đổi, bảo toàn original, kiểm tra diff/check, commit đầy đủ các thay đổi thuộc yêu cầu, kiểm tra status và integrity. Không tự khôi phục file người dùng đã chủ động xóa. Push repo GitHub public hiện tại và đồng bộ máy khác chỉ khi được yêu cầu; kiểm tra local/remote và không làm mất thay đổi cục bộ.
- Công cụ Linux: Python 3 + lxml/Pillow, Pandoc, librsvg2-bin, LibreOffice Writer/Math, Poppler. Cài font bằng scripts/linux/install_fonts.sh; không đưa font độc quyền vào repo public. Chi tiết cài đặt và lệnh xem trong [scripts/linux/README.md](scripts/linux/README.md). Windows PowerShell 7 + .NET tích hợp, System.Drawing, Windows Runtime PDF, Office đã có nếu cần xuất Word; SSH/SCP/tar sẵn có cho renderer chuẩn Mares. Xem [scripts/windows/README.md](scripts/windows/README.md). Không cài dependency mới trên Masus. Không dùng Word COM trong pipeline dựng DOCX.
