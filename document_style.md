# Document Design System - v2.3

Quy chuẩn bắt buộc cho mọi đề thi và lời giải đã hoàn thiện, độc lập với môn học. **Source of Truth cho thông số máy đọc: [scripts/config/document_style.json](scripts/config/document_style.json)**. Tài liệu này giải thích cách áp dụng. Khi đổi thông số, cập nhật JSON, tài liệu và cơ chế chuẩn hóa. Áp dụng cho tài liệu tạo mới hoặc tài liệu được yêu cầu xuất lại; không tự động ghi đè các sản phẩm cũ.

## Typography và khổ giấy

| Thành phần | Quy chuẩn |
|---|---|
| Khổ giấy | A4 dọc (210 × 297 mm) |
| Font văn bản | Times New Roman, đủ Regular/Bold/Italic/Bold Italic |
| Màu chữ | Đen |
| Khoảng cách ký tự | Normal (0 pt), tỷ lệ chữ 100%; không kéo giãn/nén chữ |
| Tên môn / tiêu đề lời giải | 16 pt, đậm, căn giữa |
| Mã đề | 15 pt, đậm, căn giữa |
| Tiêu đề phần | 14 pt, đậm |
| Tiêu đề câu, nhãn nghiệp vụ | 13 pt, đậm, căn trái |
| Tiêu đề ý a/b hoặc cấp dưới | 12 pt, đậm, căn trái |
| **Nội dung đề và lời giải** | **11 pt** |
| Nội dung bảng | 12 pt |
| Phương trình | Word Equation (OMML), cỡ cơ sở 13 pt; font/ký hiệu toán chuyên dụng do trình render xử lý |
| Ghi chú | 11 pt |
| Số trang | 11 pt, giữa chân trang; bắt đầu từ 1 cho mỗi đề |
| Lề trên, dưới, trái, phải | 1,75 cm |
| Khoảng cách header/footer | 0,8 cm |
| Giãn dòng | 1,15 |
| Sau đoạn | 3 pt |
| Trước tiêu đề câu/phần | 6 pt |
| Trước tiêu đề ý a/b | 3 pt |

## Paragraph Formatting và danh sách

| Thành phần | Quy chuẩn |
|---|---|
| Đoạn văn thông thường | Justify (căn đều hai lề), thụt dòng đầu 0,75 cm; các dòng tiếp theo bắt đầu ở lề trái |
| Khoảng cách đoạn | Trước 0 pt, sau 3 pt; giãn dòng 1,15 |
| Tiêu đề | Căn trái, không thụt đầu dòng; tên môn, mã đề, tiêu đề lời giải căn giữa |
| Danh sách cấp 1 | Native Word List/Numbering; ký hiệu cách lề trái 0,5 cm, nội dung cách lề trái 1 cm |
| Danh sách cấp 2 trở đi | Mỗi cấp thụt thêm 0,5 cm cho cả ký hiệu và nội dung |
| Nội dung danh sách | Justify; hanging indent 0,5 cm, các dòng tiếp theo thẳng hàng với chữ đầu nội dung; sau mỗi mục 3 pt |
| Ghi chú/căn cứ | 11 pt, Justify, không thụt đầu dòng |
| Bảng | Văn bản căn trái, số liệu thuần căn phải; không thụt đầu dòng |
| Phương trình hiển thị | Căn giữa, không thụt đầu dòng |

- Không tạo bullet bằng dấu gạch nối hoặc khoảng trắng thủ công. Dùng bullet/numbering của Word, bảo toàn thứ tự và nhãn khi danh sách mang ý nghĩa chuyên môn. Nhãn câu, mã đáp án cố định, nhãn nghiệp vụ, dòng Nợ/Có, cụm số liệu, dòng có tab bố trí nhiều cột và nội dung có nhãn nhúng trong cùng dòng không tự động đánh số lại. Khi không thể chuyển an toàn, giữ nhãn nguyên văn và dùng hanging indent phù hợp.
- Không áp dụng justify/thụt dòng đầu máy móc cho tiêu đề, dòng dữ liệu ngắn, bút toán, công thức, bảng và danh sách. Không chèn tab hoặc dấu cách để giả thụt đầu dòng.
- Dùng Word paragraph styles thực sự: Title, Heading 1 (phần), Heading 2 (câu), Heading 3 (ý a/b), Body Text, List Paragraph, cùng style riêng cho mã đề, ghi chú, dữ liệu, bảng, phương trình và số trang. Giữ nguyên đậm/nghiêng có ý nghĩa; không đồng loạt in đậm phần giải thích đúng/sai.
- Bật Widow/Orphan Control cho đoạn văn; Keep with Next cho tiêu đề; Keep Lines Together cho mục danh sách ngắn và nhóm bút toán/đáp án khi phù hợp. Không ép cả câu dài hoặc cả danh sách dài vào một trang. Không để nhãn ý, tiêu đề hay dòng dẫn nhập đứng lẻ ở cuối trang.

## Bổ sung định dạng tối thiểu (v2.1)

- Ký tự: dùng khoảng cách chữ mặc định và tỷ lệ 100%. Loại bỏ dấu cách ASCII thừa trong văn xuôi thông thường; không sửa khoảng trắng có ý nghĩa trong số liệu, công thức, dữ liệu có cấu trúc hoặc bố cục đề gốc. Khi duyệt bản render, kiểm tra khoảng trắng giữa các từ do Justify; xử lý ngắt dòng/bố cục nếu bất thường, không nén hay kéo giãn chữ để ép vừa dòng.
- Bảng: padding trái/phải 0,15 cm, trên/dưới 0,1 cm; giãn dòng 1,0; cột tự điều chỉnh theo nội dung trong vùng in (AutoFit); giữ số liệu và ô gộp, kiểm tra cột dài hoặc rộng bất thường khi render. Dòng có nhãn tổng cộng rõ ràng in đậm toàn hàng. Các quy tắc bảng v2 khác giữ nguyên.

## Dấu câu trong lời giải (v2.2)

- Chỉ dùng dấu câu thông thường có trên bàn phím QWERTY trong phần lời giải, bao gồm tiêu đề, đoạn văn, bảng, chú thích và căn cứ. Không hạn chế chữ tiếng Việt có dấu.
- Thay em dash (U+2014) và en dash (U+2013) bằng hyphen ASCII `-`; ngoặc kép cong (U+201C, U+201D) bằng `"`; nháy đơn cong (U+2018, U+2019) bằng `'`; dấu ba chấm Unicode (U+2026) bằng `...`.
- Ngoại lệ: ký hiệu toán học có ý nghĩa chuyên môn, công thức OMML, bullet/numbering Word và nguyên văn đề gốc. Không áp dụng việc chuyển dấu câu lên phần đề hoặc file nguồn.
- Soát Markdown lời giải trước khi dựng; normalizer dùng bảng thay thế trong JSON cho text lời giải DOCX ngoài công thức. QA rà lại các ký tự dấu câu không thuộc QWERTY; nếu gặp ký hiệu khác, xác định ngoại lệ chuyên môn hoặc sửa ở nguồn, không thay thế mù toàn bộ Unicode.

## Bố cục

- Header nội dung tối giản: tên môn, mã đề, điều kiện chuyên môn nếu đề có. Không thêm logo hay thông tin hành chính. Đề và lời giải dùng cùng hệ thống định dạng; khi ghép chung, lời giải bắt đầu trang mới. Chế độ chỉ lời giải không có trang đề.
- Câu hỏi có nội dung trên cùng dòng: chỉ nhãn câu ở cỡ tiêu đề, phần nội dung 11 pt. Giữ nguyên các ký hiệu, đơn vị, chỉ số trên/dưới và nhấn mạnh có ý nghĩa; không sửa đáp án, số liệu hay công thức khi chuẩn hóa.
- Giữ tiêu đề cùng nội dung theo sau, nhóm câu trắc nghiệm ngắn cùng lựa chọn; nhóm Nợ/Có, nhãn nghiệp vụ và phép tính không bị cắt bất hợp lý. Các câu và phần trong lời giải nối tiếp tự nhiên, kể cả bài tập có phương trình; không mặc định mỗi câu/phần bắt đầu ở trang mới. Chỉ giữ tiêu đề với nội dung ngay sau, không khóa nguyên câu dài vào một trang. Chỉ ngắt trang thủ công khi có yêu cầu cụ thể hoặc thật sự cần để tránh lỗi bố cục, không để khoảng trắng lớn vô lý.
- Bảng dùng Word Table thật, đường kẻ mảnh màu xám, tiêu đề xám nhạt đậm, cột vừa vùng in. Hàng không bị chia trang; lặp tiêu đề khi cần. Công thức căn giữa, có thể chỉnh sửa. Không raster hóa lời giải.
- Giữ khoảng trắng có chủ đích, không ép font nhỏ hơn quy chuẩn chỉ để giảm số trang.
- Tiêu đề câu trong lời giải chỉ ghi số câu và tên nội dung (nếu có), bỏ phần ghi điểm như `Câu 1 (3 điểm)` thành `Câu 1`. Không bỏ điểm số hoặc thay đổi nội dung ở đề gốc.
- QA v2.3: kiểm tra lời giải không còn điểm số trong tiêu đề câu và không có ngắt trang cưỡng bức gây khoảng trắng bất hợp lý; giữ ranh giới đề/lời giải nếu ghép chung.

## Thực thi và QA

- Linux: các script dựng, tối giản và ghép DOCX dùng chung bộ chuẩn hóa `scripts/common/normalize_docx.py`. Khi cập nhật file cũ, chạy `python3 scripts/common/normalize_docx.py INPUT.docx --output /tmp/styled.docx`. Không ghi đè trực tiếp đầu vào.
- Windows: PowerShell 7 + .NET/OOXML native trong scripts/windows/ đọc cùng JSON quy chuẩn v2.3, không cần Python hay cài thêm dependency. Có thể chuẩn hóa riêng qua `scripts/windows/normalize_docx.ps1 -Source INPUT.docx -Output OUTPUT.docx`. Mares/LibreOffice/Poppler là renderer phát hành PDF chuẩn; Windows gọi qua SSH/SCP nếu cần xuất/gộp PDF. Word desktop chỉ là renderer thay thế cho một DOCX, không dùng Word COM để dựng tài liệu. Hai builder phải tương đương về nội dung và quy chuẩn, không bảo đảm byte/pagination giống hệt nếu chưa đối chiếu.
- Trước khi ghép, chuẩn hóa và duyệt đề-only. Sau khi ghép, so nội dung và trang đề với đề-only đã chuẩn hóa. Khi được yêu cầu áp dụng quy chuẩn mới lên tài liệu cũ, chấp nhận reflow; đối chiếu toàn bộ text/OMML/bảng, kể cả nhãn danh sách được sinh từ numbering.xml, và xem lại tất cả trang.
- QA v2.2: rà dấu câu trong lời giải Markdown và DOCX; không sửa nguyên văn đề, giữ ngoại lệ toán học và bullet Word.
- QA v2.1: kiểm tra thêm khoảng cách ký tự, dấu cách thừa trong văn xuôi, khoảng trắng do Justify, padding/giãn dòng bảng, chiều rộng cột và dòng tổng cộng.
- QA v2: kiểm tra paragraph styles, alignment, first-line/hanging indent, native numbering, nhãn danh sách hiển thị, phân cấp tiêu đề, căn số liệu, ngắt trang và toàn bộ nội dung. Không đánh giá chỉ bằng font/cỡ chữ.
- Kiểm tra font thật bằng fontconfig trên Linux và pdffonts trên PDF. Không dùng font thay thế âm thầm cho nội dung thường. Phương trình có thể dùng font toán chuyên dụng. PDF nhúng subset font theo quyền embedding; không nhúng bộ font đầy đủ vào repo.

## Cài đặt font

Ubuntu/Mares: chạy `bash scripts/linux/install_fonts.sh` để cài Microsoft Core Fonts qua package ttf-mscorefonts-installer (installer có thể yêu cầu chấp nhận điều khoản). Không commit file .ttf/.otf của Microsoft vào GitHub public. Microsoft giải thích quyền phân phối font và ngoại lệ document embedding tại https://learn.microsoft.com/en-us/typography/fonts/font-faq . Masus dùng Times New Roman được cài hợp lệ trong Windows. Nếu thiếu font, cài từ nguồn hợp lệ trước khi tạo PDF.
