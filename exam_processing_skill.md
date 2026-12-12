# Exam Processing Skill — Số hóa, kiểm chứng và xuất bản đề thi

Quy trình tái sử dụng để chuyển ảnh đề thi và lời giải nguồn thành DOCX, Markdown đã kiểm chứng và PDF tổng hợp theo môn. Áp dụng cho mọi đề/môn mới. Kết quả kiểm chứng từng đề và lịch sử xuất bản được lưu riêng tại [log.md](log.md); chỉ tra khi cần tham khảo tiền lệ, không dùng đáp án cũ thay cho kiểm chứng độc lập.

## 1. Input, output và cấu trúc repository

Workspace chính: `/home/manhnd/workspace/SGBL/thuytrang` trên Ubuntu/Mares. Bản Windows: `D:\workspace\SGBL\thuytrang` trên masus. Chạy công cụ từ root repo. Linux là workflow mặc định; Windows là phương án tương thích, không chỉnh song song hai bản.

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
        │   │   ├── giai.md           # lời giải gốc
        │   │   └── giai_*.jpg        # ảnh giải/bảng tính, nếu có
        │   ├── giai.md               # output lời giải đã kiểm chứng
        │   └── de_<ma_de>.docx       # output đề + lời giải
        ├── de_<ma_de_khac>/...
        └── <mon>.pdf                 # PDF tổng hợp các đề của môn
```

- Để thêm đề/môn mới, người dùng chỉ tạo `exams/<mon>/de_<ma_de>/original/` và đưa ảnh đề theo thứ tự 1, 2, ... cùng Markdown lời giải và ảnh giải (nếu có) vào đó. Hỗ trợ JPG/JPEG/PNG. Dùng mã môn ngắn, mã đề nhất quán với tên thư mục, giữ nguyên mã đề in trên tài liệu.
- Chỉ đọc `original/`, không đổi tên, chỉnh sửa, xóa, ghi đè hay thay thế bất kỳ byte nào của nguồn. Nếu thiếu dữ liệu, ghi rõ; không bịa nội dung.
- Mỗi thư mục đề sau khi hoàn thành chỉ giữ `original/`, `giai.md`, `de_<ma_de>.docx`. File PDF tổng hợp duy nhất của mỗi môn nằm tại exams/<mon>/<mon>.pdf. PDF từng đề, Markdown chép đề, DOCX đề-only, ảnh render, log và file tạm chỉ nằm trong thư mục QA riêng dưới /tmp, không đưa vào repo. Không giữ thêm PDF từng đề trong repo trừ khi người dùng yêu cầu.
- Toàn bộ dữ liệu và sản phẩm theo môn nằm trong exams/. Code, hướng dẫn kỹ thuật và tiện ích nằm trong `scripts/`; không đặt script bên cạnh đề. Không hard-code danh sách môn/đề cũ vào quy trình.
- Chỉ xử lý đề mới hoặc đề được yêu cầu sửa. Khi một đề của môn thay đổi, xuất lại PDF tổng hợp môn đó từ toàn bộ DOCX đã duyệt; không tự sửa đề khác. Giữ nguyên các PDF môn không liên quan.

## 2. Kiểm kê và đọc nguồn

1. Kiểm tra Git status, xác định phạm vi yêu cầu và danh sách đề cần xử lý. Dùng `python3 scripts/linux/list_exam_files.py` (Windows: `scripts/windows/list_exam_files.ps1`). Với đề mới, thư mục mã đề có thể chưa có giai.md và DOCX: đó là trạng thái đầu vào hợp lệ.
2. Đọc trực tiếp toàn bộ ảnh đề theo thứ tự số trang; xử lý EXIF, phóng to chữ/ô bảng khi cần bằng `scripts/linux/export_exam_photo_region.py`. Đọc original/giai.md và từng ảnh lời giải. Ưu tiên nhìn ảnh; OCR chỉ là hỗ trợ, phải đối chiếu lại. Xác nhận tên môn, mã đề, ngày thi, số câu, điểm, dữ kiện, đơn vị, dòng chuyển trang và điều kiện áp dụng.
3. Lập đối chiếu từng câu/ý giữa đề và lời giải, phát hiện thiếu câu, nhầm mã đề, sai số, mâu thuẫn hoặc chữ không đọc chắc. Không mặc định lời giải gốc đúng.

## 3. Kiểm chứng chuyên môn và chuẩn lời giải

- Tự giải độc lập từng câu, kiểm tra tất cả lựa chọn trắc nghiệm, phép tính, công thức, lập luận và số liệu liên quan. Tra nguồn tin cậy/văn bản có hiệu lực tại ngày thi hoặc chế độ được đề chỉ định. Ghi nguồn, điều khoản và bất định vào log.md; không dùng link chưa kiểm tra làm bằng chứng. Nếu đề mơ hồ, chọn một kịch bản có căn cứ, ghi giả định ngắn trong bài làm và các phương án khác trong log.md.
- Kế toán: kiểm tra chế độ tài khoản, nguồn kinh phí, thuế, số dư, Nợ/Có, bút toán ngoài bảng, FIFO, hao mòn/khấu hao, kết chuyển. Tính lại các câu phụ thuộc, đối chiếu tổng thu/chi và cân đối. Không ép chế độ của đề cũ lên môn/đề mới.
- Định giá tài chính: xác định dòng tiền, thời điểm, kỳ hạn, số kỳ còn lại, lãi suất và đơn vị. Tính bằng công thức và tổng dòng tiền chiết khấu độc lập; với niên kim kiểm dư nợ cuối kỳ bằng 0 và không cộng mệnh giá hai lần. Giữ đủ độ chính xác nội bộ, làm tròn ở kết quả cuối. Với môn mới khác, xây dựng kiểm tra chuyên môn phù hợp.
- **Đầu ra là bài làm hoàn chỉnh để nộp (exam-ready, copy-ready), không phải tutorial, lời bình kiểm chứng hay hướng dẫn chấm.** Bám sát original/giai.md: giữ đúng phần đã đúng, thứ tự câu, NV, ý a)/b), dòng Nợ/Có và cách biểu diễn. Chỉ sửa sai, bổ sung ý thiếu để trả lời đủ đề và rút gọn phần thừa.
- **Giữ cách người học đã quen:** giữ ký hiệu, thứ tự biểu diễn, phân số, lũy thừa, cách viết phần trăm nếu đúng. Không thay PV bằng P, 8,5% bằng 0,085 hoặc đổi dạng lũy thừa chỉ vì tương đương. Có thể dùng dạng khác để kiểm chứng nội bộ.
- **Ưu tiên cách B:** văn bản tuyến tính dễ chép; bút toán từng tài khoản một dòng, bài tính có công thức → thay số → kết quả + đơn vị. Không tái tạo lưới Excel nếu không cần. Bảng dữ liệu thực sự cần hàng/cột (ví dụ so sánh) dùng bảng Markdown và Word Table thật. Không nhúng ảnh lời giải vào sản phẩm.
- Công thức cần phân số, chỉ số, số mũ dùng display math LaTeX một dòng `$$...$$`; append chuyển thành Word Equation OMML qua Pandoc. Script hiện chưa hỗ trợ inline math tùy ý; không dùng ảnh hay LaTeX thô làm thay thế. Kiểm tra hình thức hiển thị sau render.
- Trắc nghiệm chốt đáp án và giải thích trực tiếp; không đưa tranh luận chấm điểm vào bài. Lý thuyết đủ ý, không kéo dài không cần thiết. Bài làm chỉ nêu giả định ngắn thực sự cần và căn cứ pháp lý ngắn nếu giúp chứng minh đáp án. Không cam kết điểm tối đa khi chưa có đáp án/thang chấm chính thức.
- Dấu câu lời giải: chỉ dùng dấu câu QWERTY; cấm em dash, en dash, ngoặc kép/nháy đơn cong và dấu ba chấm Unicode; dùng hyphen, dấu nháy thẳng và ba dấu chấm ASCII theo document_style.md. Giữ chữ tiếng Việt, ký hiệu toán học, bullet Word và nguyên văn đề gốc. Rà Markdown và DOCX trước khi publish.
- Tiêu đề câu trong lời giải bỏ thang điểm, giữ số câu và tên nội dung nếu có. Các câu/phần nối tiếp tự nhiên, không ép ngắt trang giữa các câu; chỉ ngắt khi có lý do bố cục rõ ràng. Giữ nguyên điểm số và nội dung đề gốc.
- Soạn working giai.md tạm trong QA; đọc lại từ góc nhìn thí sinh. Chỉ đưa vào thư mục đề sau khi kiểm tra đầy đủ.

## 4. Số hóa đề thi và dựng DOCX

- Đề in bất biến về nội dung. Giữ nguyên câu hỏi, phương án, thứ tự, điểm số, số liệu, công thức, bảng và điều kiện giải bài; không sửa cả lỗi đánh máy nếu nó là một phần đề. Header tối giản chỉ gồm MÔN THI, ĐỀ SỐ; giữ điều kiện chuyên môn cần thiết (ví dụ TT107 nếu đề quy định). Bỏ logo, tên trường, khóa, địa điểm, giờ thi, header/footer hành chính. Ngày thi vẫn ghi trong log.md để kiểm chứng pháp lý.
- Tuân thủ [document_style.md](document_style.md) và [scripts/config/document_style.json](scripts/config/document_style.json): A4, Times New Roman thật, nội dung 11 pt, lề 1,75 cm, giãn dòng 1,15; quy chuẩn v2.3 yêu cầu đoạn văn Justify/thụt dòng đầu 0,75 cm, danh sách Word thật với hanging indent, tiêu đề phân cấp bằng Word Styles và các ngoại lệ cho bút toán/dữ liệu/bảng/công thức. Các script dựng và ghép tự áp dụng cấu hình chung. Giữ character spacing mặc định (100%, 0 pt), kiểm tra khoảng trắng do Justify; bảng dùng padding ngang 0,15 cm/dọc 0,1 cm, giãn dòng 1,0, AutoFit và in đậm dòng tổng cộng. Không dùng font thay thế âm thầm. Kiểm tra nhãn danh sách hiển thị, căn lề, thụt dòng và các ngoại lệ; không tự động xuất lại đề cũ chỉ vì đổi quy chuẩn. Giữ tiêu đề cùng nội dung tiếp theo. Bảng/công thức trong đề phải giữ dữ liệu, biểu diễn chỉnh sửa được khi có thể. Chỉ giữ hình minh họa nếu cần để hiểu câu hỏi.
- **Đề mới chưa có DOCX:** chép nguyên văn ảnh vào Markdown/structured data tạm, kiểm tra lại bằng mắt, dựng DOCX đề-only. Có thể dùng Pandoc qua `scripts/linux/build_exam_docx.py --markdown ... --output ...`, chỉnh style/section để đúng chuẩn tối giản; không dùng `original/giai.md` làm bản chép đề. Nếu cần dựng bố cục in chi tiết, dùng Windows JSON spec trong `scripts/windows/README.md` hoặc bổ sung công cụ Linux. Công cụ hiện không tự đọc ảnh hay tự giải đề. Kiểm tra mọi nội dung từ ảnh sau khi dựng; chú ý Pandoc có thể tự đánh số danh sách, cần giữ đúng nhãn phương án. Nếu bảng cuối thân đề, bảo đảm có đoạn kết hợp lệ cho append.
- **Đề đã có DOCX:** dùng bản đề-only đã duyệt, hoặc khôi phục bản đề-only trong Git nếu dựng lại. Không append vào DOCX đã chứa lời giải. Nếu chưa tối giản, dùng `scripts/linux/simplify_exam_docx.py` với tên môn và mã đề; `--tt107` chỉ khi đề yêu cầu. Không áp dụng script này lên file đã tối giản.
- Giữ một bản đề-only trong thư mục QA đến khi kiểm chứng xong; không lưu thêm bản đề-only trong output. Nếu đề mới cần tái dựng sau này, có thể lấy lại phần đề từ Git nếu có baseline, hoặc tái dựng từ ảnh gốc và kiểm tra lại. Không coi commit của batch cũ là baseline chung.
- Ghép working giai.md đã kiểm chứng vào section mới bằng `scripts/linux/append_solution.py`, header hành chính trống, số trang liên tục trong từng đề. Lời giải bắt đầu ở trang mới, câu dài/bảng/công thức không bị cắt bất hợp lý. Nếu cần chỉnh ngắt trang/độ rộng cột, chỉ thay phần lời giải và kiểm tra lại phần đề.

Ví dụ lệnh (chạy từ root, thay đường dẫn và mã thực tế):

```bash
qa=$(mktemp -d /tmp/exam-qa.XXXXXX)
# Sau khi chép đề từ ảnh vào "$qa/de.md", chưa kèm lời giải:
python3 scripts/linux/build_exam_docx.py --markdown "$qa/de.md" --output "$qa/de-only.docx"
# Chỉnh/kiểm tra bố cục đề-only tối giản trước khi tiếp tục.
# Soạn lời giải đã kiểm chứng tại "$qa/giai.md".
python3 scripts/linux/append_solution.py "$qa/de-only.docx" "$qa/giai.md" \
  --output "$qa/combined.docx" --title "LỜI GIẢI – ĐỀ SỐ <ma_de>"
python3 scripts/linux/render_exam_preview.py "$qa/de-only.docx" "$qa/before" --dpi 150
python3 scripts/linux/render_exam_preview.py "$qa/combined.docx" "$qa/after" --dpi 150
```

## 5. QA bắt buộc trước khi publish

- Đối chiếu toàn bộ văn bản đề-only với ảnh gốc, bao gồm nhãn, đơn vị và số liệu; đối chiếu lời giải với Markdown đã chốt. Kiểm tra nội dung bảng từng ô và phương trình OMML (không chỉ đếm số lượng).
- Render đề-only đã áp dụng document style và DOCX ghép bằng cùng LibreOffice/Poppler, cùng DPI (150 mặc định QA). So từng trang đề bằng pixel/sha256 để xác nhận không đổi. Xem trực quan mọi trang lời giải: font tiếng Việt, công thức đủ phân số/chỉ số, bảng không tràn, không mất dòng, không trang trắng ngoài ý muốn. Kiểm tra công thức hiển thị bằng libreoffice-math tương thích với Writer; thiếu math renderer có thể gây khoảng trắng dù XML đủ phương trình.
- Kiểm tra DOCX hợp lệ (ZIP/OOXML), cỡ chữ theo JSON, Times New Roman thật trong PDF (pdffonts; ngoại trừ ký hiệu toán), PDF đọc được và có văn bản có thể tìm kiếm; đối chiếu văn bản và trang render sau export. Không tuyên bố đã kiểm tra Word desktop nếu chỉ dùng LibreOffice. Khi lỗi, sửa bản tạm, render lại, không publish bản chưa đạt.
- Chỉ sau QA mới thay `exams/<mon>/de_<ma_de>/giai.md` và `de_<ma_de>.docx`. So hash nguồn original trước/sau, đảm bảo không đụng các đề ngoài phạm vi.

## 6. Xuất PDF tổng hợp theo môn

1. Lấy danh sách DOCX hoàn chỉnh của môn, mỗi đề đúng một file đã QA. Xác định thứ tự mã đề rõ ràng (thứ tự người dùng chỉ định, nếu không thì thứ tự số tự nhiên). Không tự bỏ qua đề chưa kiểm chứng; ghi rõ phạm vi PDF nếu môn chưa hoàn tất.
2. Xuất từng DOCX sang PDF tạm bằng LibreOffice headless, profile riêng, không chỉnh source; ví dụ `libreoffice -env:UserInstallation=file:///tmp/lo-profile-unique --headless --convert-to pdf --outdir "$qa" <docx>`. Mỗi profile dùng riêng; không dùng chung cho các tiến trình đồng thời. So số trang, text và render với bản QA.
3. Gộp theo thứ tự đã chốt bằng `pdfunite <pdf-tam-1> <pdf-tam-2> ... "$qa/<mon>.pdf"` (nếu chỉ có một đề, copy PDF tạm). Kiểm tra tổng số trang, văn bản và toàn bộ trang gộp khớp PDF từng đề. Chỉ publish `exams/<mon>/<mon>.pdf` sau khi đạt. Không giữ PDF riêng trong repo.
4. Nếu cần gửi sang máy khác, chuyển file đã QA và đối chiếu SHA-256. Không ghi đè dữ liệu không thuộc phạm vi yêu cầu.

## 7. Nhật ký, code và Git

- Sau mỗi đề, thêm một mục trong log.md: ngày kiểm chứng, nguồn đã đọc, đáp án/kết quả gốc và mới, lỗi đã sửa, căn cứ/giả định và bất định, tính lại độc lập, kiểm tra DOCX/PDF, giới hạn kiểm tra. Chỉ ghi điều đã thực hiện, không dựng nguồn hoặc kết quả giả.
- Cập nhật script khi gặp lỗi hoặc thao tác lặp có thể tái sử dụng; kiểm thử với dữ liệu đang làm hoặc fixture tạm, ghi hướng dẫn kỹ thuật ở `scripts/linux/README.md` hoặc `scripts/windows/README.md`. Không buộc đề đã hoàn thành thay định dạng chỉ vì cải tiến code.
- Dùng Git để xem thay đổi, bảo toàn original, kiểm tra diff/check, commit đầy đủ các thay đổi thuộc yêu cầu, kiểm tra status và integrity. Không tự khôi phục file người dùng đã chủ động xóa. Push repo private và đồng bộ máy khác chỉ khi được yêu cầu; kiểm tra local/remote và không làm mất thay đổi cục bộ.
- Công cụ Linux: Python 3 + lxml/Pillow, Pandoc, LibreOffice Writer/Math, Poppler. Cài font bằng scripts/linux/install_fonts.sh; không đưa font độc quyền vào repo public. Chi tiết cài đặt và lệnh xem trong [scripts/linux/README.md](scripts/linux/README.md). Windows PowerShell/Word: [scripts/windows/README.md](scripts/windows/README.md); Word COM qua SSH có thể treo, ưu tiên Linux.
