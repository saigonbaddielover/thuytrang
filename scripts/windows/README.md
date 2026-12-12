# Windows execution — quy trình tương thích cũ

### Script dùng lại (Windows, quy trình cũ)

Các lệnh Windows cũ dưới đây chạy từ thư mục repo trên Windows bằng PowerShell 7; đây là hướng dẫn lưu lại để tương thích ngược, không dùng làm tiêu chuẩn bố cục hiện hành. Workflow mặc định hiện tại là Linux; xem ../../exam_processing_skill.md. Script dựng và chuyển Word dùng Microsoft Word bản desktop để lưu và mở lại tài liệu.

```powershell
.\scripts\windows\list_exam_files.ps1 | Format-Table -AutoSize

.\scripts\windows\export_exam_photo_region.ps1 `
  -ImagePath .\exams\ktc\de_10046_1\original\1.jpg `
  -OutputPath "$env:TEMP\de_10046_1-dau-trang.png" `
  -Crop 0,0,963,150 -Scale 2

.\scripts\windows\build_exam_docx.ps1 `
  -SpecPath "$env:TEMP\ban-chep.json" `
  -OutputPath "$env:TEMP\de_9212_2.docx" `
  -PreviewPdf "$env:TEMP\de_9212_2-preview.pdf"

.\scripts\windows\render_exam_preview.ps1 -PdfPath "$env:TEMP\de_9212_2-preview.pdf"

.\scripts\windows\build_exam_docx.ps1 `
  -MarkdownPath .\exams\ktc\de_9212_1\giai.md `
  -OutputPath "$env:TEMP\giai.docx"
```

`list_exam_files.ps1` liệt kê ảnh đề, tệp lời giải và file Word trong từng thư mục đề. Có thể dùng `-Root` để kiểm kê riêng một môn.

`export_exam_photo_region.ps1` trích và phóng to vùng nhỏ để đọc chữ. Script tự xoay ảnh theo thông tin EXIF trước khi cắt, nên tọa độ `-Crop` lấy theo ảnh hiển thị đúng chiều. Để xem cả ảnh, bỏ `-Crop`. Có thể dùng `-Grayscale` với logo từ ảnh ám màu. Script dựng DOCX dùng cùng thao tác này khi nhúng logo.

`render_exam_preview.ps1` xuất từng trang PDF thành ảnh PNG để đối chiếu với ảnh gốc. Ảnh mặc định nằm cạnh PDF. Dùng `-OutputFolder` để chọn thư mục có sẵn hoặc `-Force` để chủ động ghi đè ảnh xem trước.

Với `-MarkdownPath`, script xuất theo thứ tự và cách trình bày của lời giải hiện có, gồm tiêu đề, nhãn như `NV1`, các ý `a)`, `b)`, xuống dòng định khoản và bảng Markdown. Ảnh được nhúng ở vị trí tham chiếu trong Markdown, chẳng hạn `![Bảng tính](original/giai_8.jpg)`. Với ảnh lời giải cần chỉnh sửa nội dung trong Word, chép nội dung ảnh thành văn bản hoặc bảng trong Markdown trước khi xuất.

Với `-SpecPath`, chép đề từ ảnh vào file JSON UTF-8 trước khi chạy script. Mỗi phần tử `pages` là một trang, gồm `blocks` theo thứ tự in. Ví dụ dưới đây minh họa cấu trúc dữ liệu, khi làm thật điền đủ nội dung từ ảnh.

```json
{
  "font": "Times New Roman",
  "fontSize": 13,
  "lineSpacing": 17.85,
  "pages": [
    {"blocks": [
      {"text": "ĐỀ SỐ 9212.1", "align": "center", "size": 16, "bold": true},
      {"runs": [{"text": "CÂU 1 ", "bold": true}, "Nội dung theo ảnh đề"],
       "after": 2},
      {"text": "A. Phương án A\tB. Phương án B", "tabs": [230]}
    ]},
    {"blocks": ["Dòng bắt đầu trang 2 theo ảnh đề"]}
  ]
}
```

- Các thông số lề, khổ giấy và khoảng cách dùng đơn vị point. Có thể ghi đè trong `paper` bằng các trường `width`, `height`, `left`, `right`, `top`, `bottom`, `header` và `footer`. Giá trị mặc định theo mẫu A4 9212.1.
- `header` và `footer` dùng danh sách khối tương tự `blocks`. Khi đề có đầu hoặc chân trang riêng ở trang 1, khai báo `firstPage.header` và `firstPage.footer`. Phần bỏ trống trong `firstPage` sẽ để trắng ở trang 1. Ví dụ các đề `ttck` có đầu trang riêng ở trang 1 và chân trang mặc định hiện ở trang 2.
- Bảng dùng `widths` cho độ rộng từng cột và `rows` cho các hàng. Mỗi ô có thể là văn bản hoặc danh sách đoạn. `rule` nhận `top`, `bottom` hoặc `grid` để đặt đường kẻ. Có thể dùng `indent` để dịch khung mã đề hoặc thụt dòng phương án. Đoạn văn còn hỗ trợ `firstLineIndent` để căn dòng đầu.
- Khối ảnh dùng `image` là đường dẫn tuyệt đối hoặc tương đối với file JSON, `crop` là `[x, y, rộng, cao]` tính bằng pixel và `width` là độ rộng in. Có thể thêm `grayscale: true` để chuyển logo sang thang xám và `levels: [đen, trắng]` theo thang 0–255 để chỉnh độ tương phản. Dùng `align`, `line`, `before`, `after`, `size`, `bold`, `italic` và `underline` để căn từng đoạn. Đặt `verticalAlign: "subscript"` hoặc `"superscript"` trên một phần tử của `runs` để tạo chỉ số thật trong Word. `\n` ngắt dòng và `\t` đưa nội dung tới vị trí khai báo trong `tabs`.
- Script mở lại file sau khi lưu và kiểm tra số trang, vị trí bắt đầu trang, văn bản và ảnh trong Word. Với `-SpecPath`, script còn so văn bản thân đề, đầu trang và chân trang với bản chép JSON. `-PreviewPdf` tạo bản in để so với ảnh. Dùng `-Force` khi chủ động ghi đè bản xuất đã có.

## Chuẩn hóa bản cuối

Các lệnh dựng spec/Markdown cũ tạo bản thô; không phải output chuẩn thẩm mỹ. Chạy scripts/windows/normalize_docx.ps1 -Source INPUT.docx -Output OUTPUT.docx sau khi dựng và trước khi duyệt bản cuối (Python 3 + lxml). Wrapper dùng cùng scripts/common/normalize_docx.py và scripts/config/document_style.json như Linux. Xem ../../document_style.md. Không phát hành PDF từ bản thô; dùng renderer chuẩn Linux và kiểm tra mọi trang.
