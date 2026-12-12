# Document Design System

Quy chuẩn bắt buộc cho mọi đề thi và lời giải đã hoàn thiện, độc lập với môn học. **Source of Truth cho thông số máy đọc: [scripts/config/document_style.json](scripts/config/document_style.json)**. Tài liệu này giải thích cách áp dụng. Khi đổi thông số, cập nhật JSON, tài liệu, render và kiểm chứng lại các sản phẩm bị ảnh hưởng.

## Typography và khổ giấy

| Thành phần | Quy chuẩn |
|---|---|
| Khổ giấy | A4 dọc (210 × 297 mm) |
| Font văn bản | Times New Roman, đủ Regular/Bold/Italic/Bold Italic |
| Màu chữ | Đen |
| Tên môn / tiêu đề lời giải | 16 pt, đậm, căn giữa |
| Mã đề | 15 pt, đậm, căn giữa |
| Tiêu đề phần | 14 pt, đậm |
| Tiêu đề câu, nhãn nghiệp vụ | 13 pt, đậm |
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

## Bố cục

- Header nội dung tối giản: tên môn, mã đề, điều kiện chuyên môn nếu đề có. Không thêm logo hay thông tin hành chính. Đề và lời giải dùng cùng hệ thống định dạng; lời giải bắt đầu trang mới.
- Câu hỏi có nội dung trên cùng dòng: chỉ nhãn câu ở cỡ tiêu đề, phần nội dung 11 pt. Giữ nguyên các ký hiệu, đơn vị, chỉ số trên/dưới và nhấn mạnh có ý nghĩa; không sửa đáp án, số liệu hay công thức khi chuẩn hóa.
- Giữ tiêu đề cùng nội dung theo sau, nhóm câu trắc nghiệm ngắn cùng lựa chọn; nhóm Nợ/Có, nhãn nghiệp vụ và phép tính không bị cắt bất hợp lý. Bài tập định giá dài có phương trình bắt đầu ở trang mới; cân nhắc ngắt trang để giữ bảng so sánh trên một trang.
- Bảng dùng Word Table thật, đường kẻ mảnh màu xám, tiêu đề xám nhạt đậm, cột vừa vùng in. Hàng không bị chia trang; lặp tiêu đề khi cần. Công thức căn giữa, có thể chỉnh sửa. Không raster hóa lời giải.
- Giữ khoảng trắng có chủ đích, không ép font nhỏ hơn quy chuẩn chỉ để giảm số trang.

## Thực thi và QA

- Linux: các script dựng, tối giản và ghép DOCX dùng chung bộ chuẩn hóa `scripts/common/normalize_docx.py`. Khi cập nhật file cũ, chạy `python3 scripts/common/normalize_docx.py INPUT.docx --output /tmp/styled.docx`. Không ghi đè trực tiếp đầu vào.
- Windows: script tương thích cũ dùng để dựng bản thô. Chuẩn hóa đầu ra qua `scripts/windows/normalize_docx.ps1 -Source INPUT.docx -Output OUTPUT.docx` (Python 3 + lxml), hoặc chạy chung normalizer trên Linux. Linux/LibreOffice là môi trường xuất PDF chuẩn để tránh khác biệt pagination giữa renderer.
- Trước khi ghép, chuẩn hóa và duyệt đề-only. Sau khi ghép, so nội dung và trang đề với đề-only đã chuẩn hóa. Khi thay đổi chính quy chuẩn, chấp nhận reflow; phải đối chiếu toàn bộ text/OMML/bảng và xem lại tất cả trang.
- Kiểm tra font thật bằng fontconfig trên Linux và pdffonts trên PDF. Không dùng font thay thế âm thầm cho nội dung thường. Phương trình có thể dùng font toán chuyên dụng. PDF nhúng subset font theo quyền embedding; không nhúng bộ font đầy đủ vào repo.

## Cài đặt font

Ubuntu/Mares: chạy `bash scripts/linux/install_fonts.sh` để cài Microsoft Core Fonts qua package ttf-mscorefonts-installer (installer có thể yêu cầu chấp nhận điều khoản). Không commit file .ttf/.otf của Microsoft vào GitHub public. Microsoft giải thích quyền phân phối font và ngoại lệ document embedding tại https://learn.microsoft.com/en-us/typography/fonts/font-faq . Masus dùng Times New Roman được cài hợp lệ trong Windows. Nếu thiếu font, cài từ nguồn hợp lệ trước khi tạo PDF.
