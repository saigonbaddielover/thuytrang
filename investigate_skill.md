# Quy trình kiểm tra ảnh đề thi và lời giải

## Workspace chính và quy trình Linux

- Workspace chính: `/home/manhnd/workspace/thuytrang` (Ubuntu/Mares). Bản trên `masus:D:/workspace/thuytrang` là bản sao cũ, không chỉnh song song. Đã copy cả .git và thay đổi chưa commit. Dùng Git để khôi phục đề-only khi cần tạo lại bản ghép.
- Script Windows cũ giữ trong `windows/`; script Linux mới trong `linux/`. Xem [linux/README.md](linux/README.md).
- Dùng Python/Pillow để đọc ảnh gốc (EXIF-aware); lxml/OOXML để ghép lời giải; Pandoc để dựng DOCX độc lập; LibreOffice headless + Poppler để render QA. Không dùng Word COM qua SSH.
- Quy trình: đọc ảnh và Markdown, tự giải/kiểm tra, sửa giai.md tại chỗ, dựng file ghép trong /tmp, render bản đề tối giản (đề-only) và file ghép trong cùng renderer, đối chiếu từng ảnh trang đề bằng cmp/sha256, xem từng trang lời giải, chỉ thay thế file chính khi đạt. Không chạy append lên file đã có lời giải; lấy đề-only từ Git (baseline đầy đủ trước tối giản: commit `41152f7`; khi tái tạo cần tối giản trước khi ghép).
- Markdown bảng phải là bảng pipe hình chữ nhật; ảnh bảng lời giải cần chép thành bảng/chữ chỉnh sửa được trước khi ghép. Không coi việc xuất DOCX thành công là kiểm chứng lời giải. Các giả định và điểm không đọc chắc ghi rõ trong tài liệu kiểm chứng; bài làm chỉ ghi giả định ngắn thực sự cần cho kết quả.
- Giữ nguyên tên môn, mã đề, nội dung câu hỏi và các điều kiện giải bài. Bỏ logo và header/footer hành chính. Lời giải bắt đầu tại section mới, header/footer trống. Bản 9212.1 được render 6 trang, phần đề 2 trang giữ nguyên pixel trong LibreOffice; Microsoft Word chưa được kiểm tra.

### Làm remote hiệu quả qua SSH

- Lệnh ngắn: ssh -o BatchMode=yes -o ConnectTimeout=8 masus hostname. Kiểm tra exit code và timeout; Windows dùng PowerShell, không dùng lệnh Linux trực tiếp.
- Lệnh PowerShell dài: lưu script UTF-8 và truyền bằng SCP hoặc gửi base64 qua stdin cho một PowerShell command ngắn; tránh EncodedCommand quá dài (giới hạn Windows cmd.exe). Không dùng iex cho chuỗi phức tạp; tạo ScriptBlock và gọi bằng &. Dùng $ErrorActionPreference='Stop', log rõ từng bước.
- Copy repo nhiều file nhỏ: dùng một luồng TAR qua SSH thay vì SCP -r. Ví dụ chạy từ Linux: ssh -o BatchMode=yes masus 'tar.exe -C D:/workspace -cf - thuytrang' > /tmp/thuytrang.tar; kiểm tra tar -tf, giải nén vào thư mục mới, kiểm tra git fsck và git status. Không ghi đè một workspace đang có thay đổi. SCP phù hợp file đơn.
- Mares exec_session_start/write_stdin có thể dùng với lệnh dài có tiến độ; vẫn có idle TTL/hard TTL. Khi timeout kiểm tra file và process trước khi chạy lại, không tự động lặp lệnh ghi file. Không cần runner riêng cho repo này.
- Word COM qua SSH non-interactive có thể treo (đã gặp ở bước ghép sau khi tạo được solution.docx); tăng timeout không chữa deadlock. Dùng OOXML + LibreOffice trên Linux; chỉ kiểm tra Word desktop nếu cần. Không kill tiến trình Word không thuộc tác vụ.
- Khi đồng bộ trở lại Windows, chỉ chuyển file đã QA hoặc dùng Git; kiểm tra thay đổi phía Windows trước khi ghi đè.


## Quy tắc áp dụng cho mọi đề

- **Đề thi đã in là bất biến.** Đọc và đối chiếu theo nguyên văn. Không sửa đề, không góp ý sửa đề. Nếu dữ kiện hoặc cách diễn đạt có nhiều cách hiểu, chọn một cách hiểu có căn cứ cho bài làm; lưu phân tích các cách hiểu và hướng dẫn chấm trong tài liệu kiểm chứng, không đưa vào bài làm.
- **Dùng lời giải đã soạn làm bản gốc.** Khi cần sửa, chỉnh trực tiếp phần sai hoặc bổ sung phần thiếu theo đúng định dạng sẵn có của lời giải đó. Giữ thứ tự câu và nghiệp vụ, cách đánh số, bố cục, cách xuống dòng và cách trình bày công thức, bảng biểu, định khoản Nợ/Có. Giữ nguyên những đoạn đã đúng. Với mẫu `ktc/de_9212_1`, giữ mục `Câu`, nhãn `NV`, các ý `a)`, `b)` và các dòng Nợ/Có theo mẫu tác giả đã dùng.
- **Dùng `.docx` cho các file Word tạo mới**, gồm đề thi và lời giải.
- **Cải tiến script trong lúc làm.** Khi gặp lỗi, thao tác lặp lại hoặc cách chạy gọn hơn, cập nhật script trong `linux/` hoặc `windows/` và kiểm tra lại bằng đề đang làm. Cập nhật hướng dẫn nếu cách chạy thay đổi.

## Chuẩn đầu ra lời giải: bài làm hoàn chỉnh để nộp

**Mục tiêu:** giai.md ở root và phần lời giải trong DOCX là bài thi đã làm xong (exam-ready, copy-ready, score-oriented), không phải hướng dẫn cách giải, báo cáo kiểm chứng hay đáp án dành cho giảng viên. Người đọc có thể chép trực tiếp, không cần biên tập lại. Không cam kết điểm số khi đề hoặc thang chấm chưa rõ.

- Giữ đúng cách biểu diễn của tác giả ở original/giai.md: thứ tự câu, nhãn NV, ý a), b), dòng Nợ/Có, công thức và bảng. Chỉ sửa sai, bổ sung ý cần lấy điểm hoặc rút gọn phần thừa.
- **Ưu tiên cách B: văn bản tuyến tính, dễ chép.** Ảnh Excel có các bút toán Nợ/Có được chuyển thành từng nghiệp vụ, mỗi tài khoản một dòng, công thức và kết quả ghi trực tiếp; không giữ lưới ô Excel hay nhúng ảnh lời giải vào sản phẩm. Chỉ dùng bảng Markdown/Word khi dữ liệu thực sự cần biểu diễn theo hàng/cột (ví dụ bảng dòng tiền, bảng so sánh). Định dạng nguồn không quyết định định dạng đầu ra. Đọc ảnh và Markdown gốc, tự tính lại rồi hợp nhất vào working giai.md; không sửa original/. Không cần đổi bố cục ba đề đã hoàn thành.
- **Công thức toán học TTCK:** giữ cách B, không tạo bảng nếu chỉ cần công thức và kết quả. Dùng display math LaTeX trên một dòng, dạng $$...$$, trong working giai.md. Script linux/append_solution.py tự chuyển sang Word Equation (OMML) bằng Pandoc; phân số, lũy thừa, chỉ số dưới là đối tượng chỉnh sửa được, không nhúng ảnh. QA phải kiểm tra trực quan mọi phương trình, không chỉ kiểm tra số lượng XML. Máy Ubuntu cần libreoffice-math để render; nếu thiếu có thể tạo khoảng trắng dù file XML có phương trình. Cài libreoffice-math cùng phiên bản Writer, không nâng cấp/gỡ gói khác. Công thức không cần buộc tất cả đề KTC cũ đổi định dạng.
- **Bám sát cách trình bày người học đã quen:** nếu công thức gốc đúng, giữ ký hiệu (PV, PV_A, PV_B, I, a, i, k, m, n), dạng phân số, thứ tự biểu diễn, số mũ và cách thay số bằng phần trăm như ảnh/bài giải gốc. Không tự đổi sang ký hiệu khác, lũy thừa âm hoặc số thập phân chỉ vì tương đương đại số. Có thể dùng dạng tương đương để kiểm chứng nội bộ, nhưng bài làm giữ dạng gốc; chỉ sửa công thức sai và nâng chất lượng hiển thị Word Equation.
- **Kiểm chứng TTCK:** phân biệt thuật ngữ giáo trình và quy định pháp luật tại ngày thi. Chọn đáp án phù hợp nhất nếu phương án chưa diễn đạt chính xác quy định; phân tích ngoại lệ trong tài liệu kiểm chứng, không đưa hướng dẫn chấm vào bài làm. Bài định giá: xác định thời điểm phát hành, dòng tiền, kỳ thanh toán, số kỳ còn lại, lãi suất danh nghĩa và tỷ suất chiết khấu. Tính bằng công thức đóng và tổng dòng tiền chiết khấu độc lập; với niên kim trả cả gốc/lãi, kiểm thêm dư nợ về 0 và không cộng mệnh giá lần nữa. Giữ độ chính xác nội bộ và làm tròn ở kết quả cuối.

- Trắc nghiệm: chốt một đáp án có căn cứ, giải thích trực tiếp và ngắn gọn theo yêu cầu đề. Không ghi "chấp nhận đáp án khác", "khi chấm", phân tích đáp án thay thế hoặc tranh luận về đề.
- Bài tính: ghi công thức cần thiết, thay số, kết quả, đơn vị. Định khoản: ghi đủ TK Nợ, TK Có, số tiền và bút toán ngoài bảng nếu thuộc nghiệp vụ; không liệt kê nghiệp vụ giả định ngoài phạm vi đề.
- Giả định thực sự cần thiết: viết một câu ngắn trước phép tính hoặc bút toán tương ứng, chọn một kịch bản nhất quán. Không giấu giả định ảnh hưởng kết quả, nhưng không trình bày dài dòng các kịch bản thay thế.
- Căn cứ pháp lý: chỉ nhắc ngắn khi cần chứng minh câu trả lời; chi tiết văn bản, mục, điều khoản, liên kết nguồn, lỗi của bản cũ, bất định, phương án khác, lý do sửa và đề xuất hướng dẫn chấm lưu riêng tại investigate_skill.md. Không đưa chúng vào giai.md hay DOCX dưới dạng lời bình của người kiểm chứng.
- Trước khi xuất Word, đọc lại giai.md dưới góc nhìn thí sinh: mỗi dòng phải là đáp án, lập luận, phép tính, định khoản hoặc dữ kiện cần cho bài làm. Bỏ lời khuyên, lời nhắc biên tập và nhận xét ngoài vai trò thí sinh; không cắt ý giải thích mà đề yêu cầu.
- Chỉ ghép bản giai.md đã kiểm chứng và đạt chuẩn trên vào DOCX. Giữ nguyên phần đề thi tối giản, bắt đầu lời giải ở trang mới, render và kiểm tra toàn bộ tài liệu.

## Cấu trúc mỗi thư mục đề

- `de_*/original/` chứa toàn bộ ảnh đề, ảnh lời giải và `giai.md` nguyên bản; giữ bất biến. Bản Markdown gốc được khôi phục đúng byte từ commit `99518f3`.
- Root của mỗi `de_*/` chỉ có hai file: `de_*.docx` và `giai.md` (working copy). Cả 8 đề đã được kiểm chứng; working copy chứa lời giải đã hiệu chỉnh. Chỉ sửa working copy, không sửa original.
- Khi tham chiếu ảnh trong Markdown working copy, sử dụng đường dẫn tương đối `original/<tên ảnh>`. Đọc ảnh gốc trong original, chép bảng tính thành bảng chỉnh sửa được trước khi ghép.

## Phạm vi hiện tại

Workspace chính `/home/manhnd/workspace/thuytrang` có 8 đề, gồm 5 đề trong `ktc` và 3 đề trong `ttck`. Đã dựng và đối chiếu bản Word của cả 8 đề. Đã kiểm tra và sửa lời giải đề `ktc/de_9212_1`; đã nối lời giải vào DOCX (6 trang: 2 đề + 4 lời giải). Đã kiểm chứng và ghép lời giải đề 9212.2. Đã kiểm chứng và ghép lời giải đề 10046.1. Đã kiểm chứng và ghép lời giải đề 10046.3. Đã kiểm chứng và ghép lời giải đề 10046.4. Hoàn thành 5/5 đề KTC, đã kiểm chứng và ghép lời giải TTCK đề 03; đã kiểm chứng và ghép lời giải TTCK đề 04; đã kiểm chứng và ghép lời giải TTCK đề 06. Hoàn thành 8/8 đề.

| Thư mục | Ảnh đề trong original/ | Tệp lời giải trong original/ |
| --- | --- | --- |
| `ktc/de_9212_1` | `1.jpg`, `2.jpg` | `giai.md` |
| `ktc/de_9212_2` | `1.jpg`, `2.jpg` | `giai.md` |
| `ktc/de_10046_1` | `1.jpg` | `giai.md` |
| `ktc/de_10046_3` | `1.jpg` | `giai.md`, `giai_3_4.jpg` |
| `ktc/de_10046_4` | `1.jpg` | `giai.md`, `giai_3_4.jpg` |
| `ttck/de_3` | `1.jpg`, `2.jpg` | `giai.md`, `giai_8.jpg` |
| `ttck/de_4` | `1.jpg`, `2.jpg` | `giai.md`, `giai_7.jpg`, `giai_8.jpg` |
| `ttck/de_6` | `1.jpg`, `2.jpg` | `giai.md`, `giai_8.jpg` |

## Các bước cho từng đề

1. Liệt kê tệp trong thư mục đề bằng `rg --files` hoặc `Get-ChildItem -LiteralPath`. Xem `original/1.jpg`, `original/2.jpg` theo thứ tự trang. Xác nhận qua tiêu đề, số câu và chỗ nối trang. Nếu chỉ có `1.jpg`, kiểm tra ảnh đã đến hết phần yêu cầu cuối cùng chưa rồi mới kết luận đủ hay thiếu trang.
2. Mở trực tiếp từng JPG và đọc Markdown bằng `Get-Content -Raw -Encoding UTF8 -LiteralPath <đường-dẫn>`. Phóng to vùng bảng, số liệu nhỏ hoặc chữ nghiêng khi cần. Nếu dùng OCR, đối chiếu kết quả với ảnh, ưu tiên dấu âm, dấu thập phân, phần trăm, đơn vị và số hiệu tài khoản. Ghi vị trí cụ thể của chi tiết chưa đọc chắc.
3. Lập danh sách câu và ý theo thứ tự đề, kèm trang, dữ kiện, đơn vị và yêu cầu. Ghép từng mục với dòng trong `giai.md` và vùng tương ứng trong ảnh lời giải. Với ảnh bảng tính, đọc cả nhãn hàng/cột, đầu vào, kết quả trung gian và kết quả cuối. Ghi nhận câu thiếu hoặc hai nguồn lời giải mâu thuẫn.
4. Tự giải từ dữ kiện của đề rồi so với lời giải. Với trắc nghiệm, xét mọi lựa chọn và kiểm tra câu có đúng một đáp án hay không. Với Kế toán công, kiểm tra thời điểm, nguồn kinh phí, thuế, tài khoản Nợ/Có, bút toán ngoài bảng, lô FIFO, hao mòn và kết chuyển. Với `ttck`, kiểm tra mốc thời gian, kỳ tính lãi, quy đổi lãi suất, đơn vị giá, quy tắc làm tròn và số liệu giữa các bảng.
5. Dùng chế độ kế toán hoặc quy ước ghi trên đề. Khi phải tra cứu, ghi văn bản, phụ lục hoặc điều khoản làm căn cứ. Nếu một nghiệp vụ có nhiều cách hiểu do đề thiếu dữ kiện, ghi cách hiểu dùng để tính, phương án tương ứng và điều kiện chọn phương án đó trong investigate_skill.md; giai.md chỉ chọn một cách giải, ghi giả định ngắn nếu cần.
6. Tính lại tổng bằng máy tính hoặc mã ngắn. So Nợ/Có trong từng bút toán và tính lại các câu sau chịu ảnh hưởng từ số sửa ở câu trước. Với FIFO, kiểm lại cả số lượng và trị giá tồn cuối. Với kết chuyển, kiểm lại tổng thu, tổng chi và chênh lệch.
7. Ghi kết quả vào đây theo từng đề, gồm khả năng đọc ảnh, độ phủ lời giải, dữ kiện cần giải thích trong lời giải, lỗi của lời giải và cách sửa. Sau khi sửa lời giải, xem `git diff` để kiểm tra từng thay đổi bám theo định dạng gốc. Khi được yêu cầu dựng đề thành Word, thực hiện các bước dưới đây. Dùng lời giải đã chốt theo chuẩn bài làm hoàn chỉnh để nộp cho tài liệu lời giải.

## Dựng đề thi Word tối giản

1. Đọc đầy đủ ảnh trong original/ theo thứ tự; xác định tên môn, mã đề, câu hỏi, số liệu, phương án, đơn vị và yêu cầu. Không chỉnh sửa đề hoặc dữ liệu gốc. Ghi nhận chi tiết chưa đọc chắc trong tài liệu kiểm chứng.
2. File DOCX đầu ra chỉ cần tiêu đề MÔN THI, ĐỀ SỐ, nội dung đề và lời giải đã kiểm chứng. Bỏ logo, tên cơ quan/trường/viện, hệ đào tạo, khóa, địa điểm, ngày/ca thi, thời lượng và các hướng dẫn hành chính. Giữ điều kiện ảnh hưởng trực tiếp tới cách giải, như bảng hệ thống tài khoản Thông tư 107 đối với các đề Kế toán công. Ngày thi và thông tin pháp lý vẫn tra từ ảnh original/ khi kiểm chứng.
3. Dùng bố cục A4, Times New Roman, rõ ràng, gọn; cho phép tự xuống dòng và phân trang. Không cần tái tạo header/footer, khoảng trống hoặc ngắt trang của đề in. Không thay đổi câu hỏi, phương án, số liệu, điểm số, công thức và bảng. Có thể đơn giản hóa bố cục nhưng không được diễn giải lại câu hỏi.
4. Kiểm chứng lời giải độc lập trước khi sửa giai.md ở root; chỉ đọc bản original/giai.md. Các bảng ảnh lời giải phải chép thành bảng chỉnh sửa được. Khi lời giải đã chốt, dùng linux/append_solution.py ghép vào trang mới của DOCX đề-only đã tối giản. Không ghép lời giải chưa kiểm chứng hoặc ghép lặp.
5. Render bằng linux/render_exam_preview.py, xem tất cả trang, kiểm tra văn bản/công thức/bảng và ngắt trang. Khi tối giản đề, đối chiếu nội dung câu hỏi trước/sau (không yêu cầu pixel giống bản in). Khi ghép lời giải, đối chiếu pixel với bản đề-only tối giản. Chỉ thay file chính sau QA, cập nhật trạng thái từng đề và Git.
6. Dùng linux/simplify_exam_docx.py để bỏ phần hành chính từ bản Word đã số hóa. Script Windows JSON dựng theo mẫu in chỉ là phương án cũ, không phải quy chuẩn đầu ra hiện hành.

### Script dùng lại (Windows, quy trình cũ)

Các lệnh Windows cũ dưới đây chạy từ thư mục repo trên Windows bằng PowerShell 7; đây là hướng dẫn lưu lại để tương thích ngược, không dùng làm tiêu chuẩn bố cục hiện hành. Workflow mặc định hiện tại là Linux. Script dựng và chuyển Word dùng Microsoft Word bản desktop để lưu và mở lại tài liệu.

```powershell
.\windows\list_exam_files.ps1 | Format-Table -AutoSize

.\windows\export_exam_photo_region.ps1 `
  -ImagePath .\ktc\de_10046_1\original\1.jpg `
  -OutputPath "$env:TEMP\de_10046_1-dau-trang.png" `
  -Crop 0,0,963,150 -Scale 2

.\windows\build_exam_docx.ps1 `
  -SpecPath "$env:TEMP\ban-chep.json" `
  -OutputPath .\ktc\de_9212_2\de_9212_2.docx `
  -PreviewPdf "$env:TEMP\de_9212_2-preview.pdf"

.\windows\render_exam_preview.ps1 -PdfPath "$env:TEMP\de_9212_2-preview.pdf"

.\windows\build_exam_docx.ps1 `
  -MarkdownPath .\ktc\de_9212_1\giai.md `
  -OutputPath .\ktc\de_9212_1\giai.docx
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

## Kết quả mẫu — Kế toán công, đề 9212.1

### Ảnh và phạm vi đối chiếu

- [Trang 1](ktc/de_9212_1/original/1.jpg) đọc được tiêu đề, mã đề, Câu 1 và Câu 2 đến NV5. [Trang 2](ktc/de_9212_1/original/2.jpg) đọc được NV6–NV12, yêu cầu FIFO và toàn bộ Câu 3. Ảnh chụp nghiêng, mép trái sát khung ở một số dòng và chân trang hơi mờ. Đọc được toàn bộ câu hỏi và số liệu cần để giải.
- [Lời giải Markdown gốc](ktc/de_9212_1/original/giai.md) có đủ 5 ý trắc nghiệm, 12 nghiệp vụ và phần cuối năm. Đề mẫu có hai JPG và cả hai đều là trang đề.
- Đề ngày 21/09/2025 ghi dùng bảng hệ thống tài khoản theo Thông tư 107. Bài mẫu dùng Thông tư 107 để đối chiếu bút toán theo yêu cầu trên ảnh. Với nghiệp vụ thực tế, Điều 13 Thông tư 24/2024/TT-BTC quy định chế độ mới áp dụng từ năm tài chính 2025. [Phụ lục 02 Thông tư 107](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html) · [Điều 13 Thông tư 24](https://congbao.chinhphu.vn/tai-ve-van-ban-so-24-2024-tt-btc-41775-49886?format=pdf#page=25)

### Bản Word dựng thử

- [de_9212_1.docx](ktc/de_9212_1/de_9212_1.docx) là bản dựng từ hai ảnh đề và có hai trang A4. Trang 1 kết thúc sau nghiệp vụ 5. Trang 2 bắt đầu từ nghiệp vụ 6. Nội dung đề chỉnh sửa được trong Word.
- Bản mẫu dùng Times New Roman 13 pt cho thân đề, ước lượng lề và khoảng cách dòng từ ảnh. Đầu trang dùng bảng hai cột và nhúng logo trích từ ảnh trang 1. Các phương án trắc nghiệm dùng điểm tab. Đường kẻ dưới đầu trang và trên chân trang dùng viền bảng.
- Mở lại file `.docx` bằng Microsoft Word để xác nhận văn bản đầu trang, thân đề, chân trang và vị trí ngắt trang khớp bản đã đối chiếu với ảnh. Độ nét logo phụ thuộc vùng ảnh nguồn.

### Câu 1 — Trắc nghiệm

| Ý | `giai.md` | Kết luận và căn cứ |
| --- | --- | --- |
| 1.1 | B | **Ghi cách chấm trong lời giải.** Chấp nhận C nếu giải thích Hội đồng nhân dân là cơ quan quyền lực nhà nước ở địa phương, hoặc D nếu giải thích Tổng cục Thống kê thuộc Bộ Kế hoạch và Đầu tư theo tên gọi trên đề là cơ quan quản lý nhà nước. Chấp nhận B nếu giải thích Đại học Thành Đô là cơ sở tư thục và hiểu câu hỏi theo phạm vi đơn vị sự nghiệp công lập. [Luật Viên chức, Điều 9](https://vanban.chinhphu.vn/?docid=98566&pageid=27160) · [Hệ thống chính trị Việt Nam](https://vanban.chinhphu.vn/he-thong-chinh-tri-68381) · [Quyết định 10/2020/QĐ-TTg](https://vanban.chinhphu.vn/default.aspx?docid=199448&pageid=27160) · [Đại học Thành Đô](https://thanhdo.edu.vn/gioi-thieu/) |
| 1.2 | B | **Đúng.** TK 112 theo dõi tiền gửi không kỳ hạn. Tiền gửi có kỳ hạn dùng TK 121, tiền ký quỹ dùng TK 248. |
| 1.3 | D | **Đúng.** Giá nhập kho bằng giá mua 2.000.000 cộng thuế GTGT không được khấu trừ 200.000 và phí vận chuyển 10.000, tổng 2.210.000 đồng. |
| 1.4 | B | **Sửa thành C, Nợ 155/Có 611.** Hướng dẫn TK 155 mục 3.2 quy định riêng cho sản phẩm thu được từ hoạt động chuyên môn, nghiên cứu, chế thử hoặc thử nghiệm. Có 154 theo mục 3.1 áp dụng cho sản phẩm do bộ phận sản xuất tạo ra. Tên TK 155 theo Thông tư 107 là “Sản phẩm”. |
| 1.5 | B | **Giữ B và làm rõ cách hiểu trong lời giải.** Hiểu “nguồn hình thành” là nguồn kinh phí thì A, C và D nêu nguồn tài trợ, còn B mô tả cách tài sản được tiếp nhận. Bỏ lý do “nguồn vốn ổn định” trong lời giải. Tài sản được tặng cho có nhóm riêng khi phân loại theo nguồn gốc hình thành tại khoản 2 Điều 4 Thông tư 23/2023/TT-BTC. [Thông tư 23, Điều 4](https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Thong-tu-23-2023-TT-BTC-che-do-quan-ly-tai-san-co-dinh-tai-co-quan-giao-cho-doanh-nghiep-quan-ly-565519.aspx#dieu_4) |

### Câu 2 — Định khoản và kiểm tra số liệu

Đơn vị tính là nghìn đồng. Dùng nguồn NSNN cho hai khoản chi tiền mặt tại NV1 và NV5 theo giả định của lời giải. Riêng NV7, cách định khoản dưới đây hiểu “tiền tạm ứng từ dự toán” là tiền đơn vị đã rút về quỹ, tương tự quy trình mô tả tại TK 337 mục 3.1.

| NV | Kết luận |
| --- | --- |
| 1 | **Đúng giá nhập 202.800.** Nợ 152 là 202.800, Có 36612 là 201.300, Có 111 là 1.500. Ghi Có 008 số 201.300 cho phần rút dự toán. Bút toán Nợ 3371/Có 36612 số 1.500 phù hợp nếu tiền vận chuyển lấy từ khoản tạm ứng dự toán đã rút về quỹ. |
| 2 | **Sai số tiền bên Nợ.** Ảnh ghi 2.200, lời giải ghi Nợ 611 là 32.200. Nếu gộp phát sinh và thanh toán ngay, ghi Nợ 611/Có 511 là 2.200, đồng thời Có 008 là 2.200. Nếu trình bày đủ hai bước theo hướng dẫn TK 611 mục 3.5, ghi Nợ 611/Có 331 rồi Nợ 331/Có 511, mỗi bút toán 2.200. |
| 3 | **Đúng.** Nợ 152/Có 331 là 102.300 đã gồm thuế. Đơn giá 68,2. |
| 4 | **Đúng.** Nợ 331/Có 36612 và đồng thời Có 008, đều 102.300. |
| 5 | **Đúng nguyên giá 555.000, thiếu bước tập hợp chi phí lắp đặt.** TSCĐ mua phải qua lắp đặt ghi Nợ 2411/Có 36611 là 550.000, đồng thời Có 008. Tiền lắp đặt ghi Nợ 2411/Có 111 là 5.000. Nếu chi từ tạm ứng đã rút về quỹ, ghi thêm Nợ 3371/Có 36611 là 5.000. Khi bàn giao đưa vào sử dụng và quyết toán được duyệt, ghi Nợ 211/Có 2411 là 555.000. Câu 3 giả định tài sản đã đưa vào sử dụng trong năm N. [Phụ lục 02, hướng dẫn TK 241 và TK 337](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html) |
| 6 | **Đúng.** Xuất 1.000 kg tồn đầu giá 65 và 1.500 kg lô NV1 giá 67,6, tổng 166.400. Nợ 611/Có 152. |
| 7 | **Đúng giá nhập 138.600 và đơn giá 69,3, sai bút toán thanh toán.** Với tiền tạm ứng đã rút về quỹ, ghi Nợ 152/Có 111 là 138.600 và Nợ 3371/Có 36612 là 138.600. Nếu ứng cho nhân viên đi mua và đang quyết toán với người đó, dùng Có 141 ở bút toán nhập kho. Khi có thủ tục thanh toán tạm ứng với Kho bạc, ghi Có 008211 âm và Có 008212 dương cùng số đã thanh toán. Đề chỉ nêu thanh toán với người bán, nên cần phân biệt bước này với thủ tục tại Kho bạc. [Phụ lục 02, hướng dẫn TK 141, TK 337 và TK 008](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html) |
| 8 | **Đúng.** Xuất 1.500 kg còn lại của lô NV1 giá 67,6 và 500 kg lô NV3 giá 68,2, tổng 135.500. Nợ 611/Có 152. Còn 1.000 kg lô NV3 và 2.000 kg lô NV7, tổng tồn 206.800. |
| 9 | **Đúng theo tỷ lệ mà đề ngầm dùng.** Lương 150.000 ghi Nợ 611/Có 334. Nợ 611 là 35.250, Nợ 334 là 15.750, Có 332 là 51.000. Lấy 150.000 làm căn cứ đóng, phần đơn vị 23,5% gồm bảo hiểm 21,5% và KPCĐ 2%, phần người lao động 10,5%. Tiền lương thực trả 134.250 khớp NV10. Nếu áp dụng quy định thực tế, cần xác định nhóm tham gia và đơn vị thuộc diện đóng KPCĐ, vì đề chỉ nêu “theo quy định”. [BHXH Việt Nam](https://baohiemxahoi.gov.vn/tintuc/Pages/chinh-sach-ho-tro-nguoi-lao-dong-tu-quy-bhtn.aspx?CateID=0&ItemID=24900&OtItem=date) · [Luật Công đoàn hợp nhất, Điều 29](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/8/90-vbhn-vpqh.pdf#page=19) |
| 10 | **Sửa Có 3371 thành Có 511.** Đề ghi rút dự toán chuyển vào ngân hàng để trả lương qua tài khoản cá nhân, nên ghi Nợ 112/Có 511 và đồng thời Có 008, đều 134.250. Nếu có chứng từ cho thấy rút theo hình thức tạm ứng, Có 3371 ở bước rút cần đi kèm bút toán Nợ 3371/Có 511 khi tiền đã dùng trả lương. [Phụ lục 02, TK 334 mục 3.8, TK 511 mục 3.4 và TK 337](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html) |
| 11 | **Đúng tổng 51.000.** Nợ 332/Có 511, đồng thời Có 008. Nếu cần tách theo bên nhận, bảo hiểm là 48.000 và KPCĐ là 3.000. |
| 12 | **Đúng.** Nợ 334/Có 112 là 134.250. |

### Câu 3 — Bút toán cuối năm

Tính theo cách hiểu của đề rằng ô tô đã nhượng bán trong năm và tài sản mới đã đưa vào sử dụng. Giá trị hao mòn lũy kế 300.000 dùng khi ghi giảm ô tô. Với dữ kiện đã nhượng bán và yêu cầu bút toán vào 31/12, lấy mức hao mòn năm của ô tô là 55.000 để tính phần giảm. Giả định phần tài sản và vật liệu dùng cho hoạt động thường xuyên trong bài được tài trợ từ NSNN, gồm cả hai khoản chi tiền mặt ở NV1 và NV5. [Thông tư 23, Điều 12 và Điều 14 về hao mòn](https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Thong-tu-23-2023-TT-BTC-che-do-quan-ly-tai-san-co-dinh-tai-co-quan-giao-cho-doanh-nghiep-quan-ly-565519.aspx) · [Phụ lục 02 Thông tư 107, TK 214, 366, 511, 611, 911, 421](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html)

| Bước | Số đúng (nghìn đồng) | Bút toán |
| --- | ---: | --- |
| Hao mòn năm N | 70.000 + 555.000 ÷ 10 − 550.000 ÷ 10 = **70.500** | Nợ 611/Có 214, sau đó Nợ 36611/Có 511 cùng số tiền. Hai bút toán trong lời giải khớp. |
| Ghi thu theo vật liệu đã dùng cả năm | 10.000 + 166.400 + 135.500 = **311.900** | Nợ 36612/Có 511. Lời giải dùng 301.900, là tổng riêng của hai lần xuất kho tháng 12. |
| Kết chuyển thu | 780.000 + 2.200 + 134.250 + 51.000 + 70.500 + 311.900 = **1.349.850** | Nợ 511/Có 911. Tính cả nguồn trả lương ở NV10 và 10.000 vật liệu đã dùng trong 11 tháng đầu. |
| Kết chuyển chi | 980.000 + 2.200 + 166.400 + 135.500 + 150.000 + 35.250 + 70.500 = **1.539.850** | Nợ 911/Có 611. Dùng số chi điện nước 2.200. Khoản vật liệu đã dùng trong 11 tháng đầu được hiểu là đã nằm trong số dư TK 611 đề cho. |
| Kết chuyển thâm hụt | 1.539.850 − 1.349.850 = **190.000** | Nợ 421/Có 911. Chiều Nợ/Có trong lời giải khớp, số tiền cần tính lại. |

**Trạng thái đề mẫu.** Đã áp dụng sửa đổi vào `giai.md` và nối lời giải vào `de_9212_1.docx`. Thâm hụt 190.000 nghìn đồng. LibreOffice render 6 trang; hai trang đề khớp pixel với bản đề-only, đã xem preview 6 trang. Chưa kiểm tra Word desktop; lần kiểm chứng kế thừa handoff và bản đề DOCX, chưa đọc lại hai ảnh JPG gốc.

## Bản Word — Kế toán công, đề 9212.2

- [de_9212_2.docx](ktc/de_9212_2/de_9212_2.docx) dựng từ [ảnh trang 1](ktc/de_9212_2/original/1.jpg) và [ảnh trang 2](ktc/de_9212_2/original/2.jpg). Bản Word có hai trang A4, kết thúc trang 1 sau nghiệp vụ 2 và bắt đầu trang 2 ở nghiệp vụ 3.
- Đã so câu hỏi, phương án, số liệu, chỗ xuống dòng, đầu trang và chân trang với ảnh in. Cỡ chữ và lề được căn theo ảnh. Logo lấy từ ảnh trang 2 và tăng độ tương phản trong bản Word.

## Bản Word — Kế toán công, đề 10046.1

- [de_10046_1.docx](ktc/de_10046_1/de_10046_1.docx) có một trang A4. Đã đối chiếu đủ bốn câu, số liệu và hai dòng chân trang với [ảnh đề 10046.1](ktc/de_10046_1/original/1.jpg). Cỡ chữ và lề được căn theo ảnh.
- Mép trên ảnh 10046.1 bị cắt. Phần đọc được ghi ngày 04/10/2026, ca 06 và thời gian 90 phút, trùng với đầu trang của [đề 10046.3](ktc/de_10046_3/original/1.jpg) và [đề 10046.4](ktc/de_10046_4/original/1.jpg). Dùng đầu trang chung của bộ đề và logo từ ảnh 10046.4 để dựng phần bị khuất.

## Bản Word — Kế toán công, đề 10046.3 và 10046.4

- [de_10046_3.docx](ktc/de_10046_3/de_10046_3.docx) có một trang A4, chép đủ bốn câu từ [ảnh đề 10046.3](ktc/de_10046_3/original/1.jpg). Mép phải ảnh cắt một phần chữ “của” ở dòng hai của Câu 4. Đã khôi phục theo cụm “mức hao mòn năm trước của” in đầy đủ ở đề 10046.4 cùng bộ.
- [de_10046_4.docx](ktc/de_10046_4/de_10046_4.docx) có một trang A4, chép đủ bốn câu từ [ảnh đề 10046.4](ktc/de_10046_4/original/1.jpg). Mép dưới ảnh cắt chân trang. Dùng đủ hai dòng chân trang cùng mẫu từ ảnh 10046.3.
- Đã mở lại hai bản Word và đối chiếu câu hỏi, số liệu, chỗ xuống dòng và đầu trang với ảnh của từng đề. Mỗi bản dùng logo trích từ chính ảnh đề đó. Cỡ chữ và lề được căn theo ảnh.

## Bản Word — Thị trường chứng khoán, đề 03, 04 và 06

- [Đề 03](ttck/de_3/de_3.docx), [đề 04](ttck/de_4/de_4.docx) và [đề 06](ttck/de_6/de_6.docx) đều có hai trang A4. Trang 1 kết thúc sau Câu 4. Trang 2 bắt đầu từ Câu 5 và có ghi chú cuối đề. Đã đối chiếu tám câu của từng mã với sáu ảnh nguồn, gồm cả số liệu và các chỉ số dưới của Câu 8. Cỡ chữ và lề được căn theo ảnh.
- Mép trên [ảnh đề 04](ttck/de_4/original/1.jpg) cắt một phần đầu trang. Phần bị khuất được dựng theo [đề 03](ttck/de_3/original/1.jpg) và [đề 06](ttck/de_6/original/1.jpg) cùng ca. Logo của mỗi đề trích từ chính ảnh trang 1 của đề đó.
- Giữ nguyên cách đánh phương án D–G ở Câu 4 và chữ “niêm kim” ở Câu 6 của đề 06.

## Cập nhật bố cục tối giản — 11/12/2026

- Đã tối giản cả 8 DOCX, bỏ thông tin hành chính và cho phép phân trang tự nhiên. Tiêu đề tên môn và mã đề lấy từ bản DOCX gốc; giữ dòng chế độ tài khoản TT107 trong 5 đề KTC.
- Đã kiểm tra nội dung từng đoạn câu hỏi trước/sau (chuẩn hóa khoảng trắng), XML lời giải 9212.1 không đổi; render LibreOffice và xem đủ 17 trang.
- Bản 9212.1 vẫn gồm 2 trang đề và 4 trang lời giải. Các đề còn lại chỉ có phần đề, chưa kiểm chứng lời giải. Bản gốc trong original/ và working giai.md không bị sửa ở bước này.
- Những ghi nhận về logo, header/footer, pixel và bố cục đề in ở các mục lịch sử phía trên mô tả bản số hóa trước tối giản, không phải yêu cầu hoặc trạng thái bố cục hiện tại.

## Chuẩn hóa lời giải 9212.1 thành bài làm để nộp — 11/12/2026

- Đã sửa cách biểu diễn trong giai.md và DOCX: Câu 1.1 và 1.5 chốt B theo cách hiểu về đơn vị sự nghiệp công lập và nguồn kinh phí; các cách hiểu khác, căn cứ và lưu ý chấm giữ ở mục kiểm chứng phía trên. Câu 1.4 chốt C, ghi bút toán trực tiếp. NV1, NV5, NV7 dùng giả định ngắn ngay cạnh bút toán; bỏ diễn giải về thủ tục Kho bạc ngoài phạm vi NV7. Câu 3 giữ giả định cần thiết, công thức và kết quả đã tính lại.
- Không thay đổi các kết quả tính toán hay định khoản đã chốt; không sửa ảnh hoặc lời giải nguyên bản. Đây là lượt chuẩn hóa cách trình bày, không phải lượt kiểm chứng lại pháp lý hay đọc lại ảnh gốc.
- DOCX sau cập nhật có 6 trang (2 đề + 4 lời giải). Hai trang đề khớp pixel với bản tối giản trước cập nhật; 122 dòng lời giải khớp Markdown sau khi bỏ ký hiệu định dạng. Đã render và xem cả 6 trang bằng LibreOffice, chưa kiểm tra Word desktop.

## Kết quả kiểm chứng — Kế toán công, đề 9212.2 — 11/12/2026

- Đọc trực tiếp cả hai ảnh original/1.jpg và original/2.jpg, đối chiếu DOCX; đủ 5 câu trắc nghiệm, 11 nghiệp vụ và Câu 3. Đề ngày 21/09/2025 yêu cầu hệ thống tài khoản TT107; sử dụng TT107 cho bài thi, không áp dụng nhầm TT24 có hiệu lực năm 2025.
- Câu 1: giữ C, C, A, A, A. TK 152 mục 3.13 ghi vật liệu thừa vào TK 3388; TK 141 mục 3.3–3.4 cho bút toán A. Câu 1.5 không nêu nguồn tạm ứng: nếu là tạm ứng từ dự toán NSNN chưa ghi thu thì phải ghi thêm Nợ 3371/Có 511: 15.000 (B); chọn A với giả định không phát sinh kết chuyển nguồn này. TK 131 và 1383 phân biệt phải thu khách hàng với phí, lệ phí phải thu.
- NV1: ảnh ghi rõ dùng ngay, vận chuyển chưa trả; TK 614/331: 206.100, không qua TK 152/36632. NV6 chọn thanh toán riêng tiền mua 204.600, còn vận chuyển 1.500 chưa thanh toán; ghi 3373/514 và Có 014 theo thực chi. Nếu thanh toán cả vận chuyển thì thu phí tăng 1.500 và kết quả tăng tương ứng.
- NV2, NV3, NV5, NV9, NV10 giữ bút toán; tỷ lệ trích theo lương 23,5% và 10,5% theo giả định toàn bộ lương là căn cứ đóng và áp dụng các khoản bảo hiểm/KPCĐ thông thường. NV4 tách tiền mặt 4.200 và chuyển khoản 28.000; giả định 28.000 là chi hoạt động khác nguồn, do câu không xác định rõ nguồn của khoản này; không tự ghi tăng 514/014 cho khoản đó. Nếu cùng nguồn phí được để lại và đủ điều kiện chi, ghi thêm kết chuyển nguồn tương ứng và tính lại kết quả.
- NV7: giả định TSCĐ hình thành từ phí để lại; ghi giảm 36631 và 214 như bản gốc; chi nhượng bán TK 8111, thu được để lại TK 7111 (không nêu thuế GTGT). TK 3378 dùng trường hợp chênh lệch phải nộp NSNN; TK 018 chỉ áp dụng khoản thu khác thuộc diện báo cáo quyết toán theo MLNS, đề không nêu điều kiện này nên không tự ghi. Nếu thuộc diện đó, theo dõi thu/chi ngoài bảng theo cơ chế áp dụng.
- NV8 xuất đúng 1.000 kg tồn đầu kỳ đơn giá 63, trị giá 63.000; NV11 nhập lại 30 kg giá 63, trị giá 1.890. Không sử dụng lô 3.000 kg dùng ngay. Tồn cuối 30 kg, 1.890. Câu 3 kết chuyển NVL từ 36632: 71.110 (giả định tồn kho và vật liệu đã xuất 11 tháng từ nguồn phí).
- Hao mòn: giữ phép tính theo quy ước bài tập 80.000 + 60.000 - 106.000 = 34.000, giả định ô tô đã đưa vào sử dụng, tài sản bán đã nằm trong cơ sở tính hao mòn kỳ trước, không có biến động khác. Có điểm bất nhất tiềm tàng: mức hao mòn năm trước 80.000 nhỏ hơn hao mòn cả năm của thiết bị bán 106.000; không đủ dữ liệu lịch sử tài sản để xác nhận phép tính ngoài quy ước đề. Không sửa dữ kiện đề.
- Câu 3: TK 614 = 1.010.410; TK 514 = 898.910; riêng hoạt động thu phí thâm hụt 111.500. Kết chuyển thêm TK 611 = 28.000 theo dữ liệu phát sinh, TK 7111 = 250.000 và TK 8111 = 6.000. TK 9111 thâm hụt 139.500, TK 91181 thặng dư 244.000; tổng thặng dư theo dữ liệu và giả định các số dư thu chi không cung cấp bằng 0 là 104.500. Không khẳng định đây là kết quả toàn đơn vị khi thiếu các số dư khác. Chi phí NVL 11 tháng đã nằm trong dư 614, không cộng lại.
- Căn cứ tra cứu: [TT107 Phụ lục 02, TK 141, 152, 131](https://vbpl.webketoan.vn/topics/Giai_thich_noi_dung_ket_cau_va_phuong_phap_ghi_chep_tai_khoan_ke_toan_Loai_1.htm); [TK 331, 337, 338](https://vbpl.webketoan.vn/topics/Giai_thich_noi_dung_ket_cau_va_phuong_phap_ghi_chep_tai_khoan_ke_toan_Loai_3.htm); [TT107 toàn văn, TK 211, 214, 514, 614, 711, 811, 911, 014, 018](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html). Các phương án và lưu ý trên chỉ lưu ở tài liệu kiểm chứng; giai.md là bài làm theo một cách hiểu nhất quán.
- Đã sửa working giai.md, nối lời giải vào DOCX, kiểm tra 135 dòng lời giải khớp Markdown, 6 trang render (2 đề + 4 lời giải), 2 trang đề khớp pixel với bản trước, không thay đổi original/. Chưa kiểm tra Word desktop.

## Kết quả kiểm chứng — Kế toán công 1, đề 10046.1 — 11/12/2026

- Đọc trực tiếp original/1.jpg, đủ cả 4 câu, 8 nghiệp vụ ở Câu 3; phần đầu hành chính bị cắt nhưng mã đề, số liệu, nội dung và ghi chú TT107 đọc được. Đối chiếu bản DOCX tối giản. Đề ngày 04/10/2026 yêu cầu hệ thống tài khoản TT107, vì vậy làm bài theo TT107, không trộn TK của TT24/2024 dù TT107 đã hết hiệu lực trong thực tế.
- Câu 1: giữ Sai, Sai, Sai, Đúng. TK 014 ghi đơn; BCTC lập năm theo Điều 7 TT107; bảo hiểm vận chuyển trực tiếp tính vào nguyên giá; TK 136 phản ánh khoản chi hộ nội bộ theo Phụ lục 02. Câu 2: nguyên giá tăng 2.050.000; hao mòn 450.000. Giữ phép tính, ghi thu thanh lý được để lại vào TK 7111; thay TK 6113 (không có trong hệ thống TT107) bằng TK 611, do đề không chỉ rõ phân nhóm thường xuyên/không thường xuyên hay nguồn hình thành của tài sản tại Viện Nghiên Cứu. Câu 2 là bài riêng, không đưa thu thanh lý 9.000 hoặc hao mòn 450.000 vào Câu 4 của đơn vị ABC. Nếu tài sản của Viện hình thành từ NSNN, cuối năm còn kết chuyển 36611/511 tương ứng hao mòn; nguồn này chưa xác định nên không mặc nhiên ghi trong Câu 2.
- Câu 3 NV1 giữ 23,5% và 10,5% theo giả định toàn bộ lương là căn cứ đóng bảo hiểm và KPCĐ thông thường. NV2: chọn 35.000 là số thực nhận chưa gồm thuế theo câu chữ đề; với tỷ lệ khấu trừ 10% đã cho, gross = 35.000/0,9 = 38.888,889, thuế = 3.888,889 (nghìn đồng, làm tròn đến đồng). Không cộng 10% trên số thực nhận như bản cũ vì sẽ không đúng 10% trên thu nhập trước thuế. Nếu đề muốn 35.000 là thù lao gross, thuế là 3.500 và thực nhận 31.500; khi đó tổng thu/chi khác nhưng kết quả bằng 0 vẫn không đổi dưới các giả định nguồn còn lại. Không áp dụng cách gross-up này như quy tắc chung cho mọi đối tượng thuế TNCN, chỉ tính theo tỷ lệ cố định 10% đề cho.
- NV3, NV6: TK 1351 là của TT24, không dùng trong bài TT107. Rút dự toán ứng trước nhà cung cấp mua TSCĐ: Nợ 331/Có 3378: 50.000; khi nhận ghi 211/331: 250.000, thanh toán nốt 331/36611: 200.000, chuyển 3378/36611: 50.000. Căn cứ giải đáp CĐKT TT107 của Bộ Tài chính, Câu hỏi 23, trang 160, cuốn hỏi đáp tại https://tusach.fph.gov.vn/upload/data/news/18-03-23/cuon-23-giai-dap.pdf . Phần ngoài bảng theo hướng dẫn TK008: giả định NV3 là rút tạm ứng và NV6 làm đủ thủ tục thanh toán tạm ứng, ghi Có 008211 âm và Có 008212 dương. Nếu NV3 là rút thực chi thì không chuyển tạm ứng sang thực chi lần nữa.
- NV4 giữ chi dịch vụ 11.000; NV5 cập nhật tổng thuế phải nộp 13.888,889; NV7 giữ 141/111. NV8 bổ sung 3371/511: 16.000 và thanh toán ngoài bảng theo giả định quỹ tiền mặt từ dự toán tạm ứng đã rút, đã đủ điều kiện quyết toán. Nếu quỹ tiền đã ghi thu trước đó, không ghi thu lại, kết quả Câu 4 là thâm hụt 16.000. Không tự cho rằng nguồn tiền được đề xác định.
- Câu 4: hao mòn 190.000 (165.000 + 25.000), giả định toàn bộ TSCĐ hoạt động thường xuyên từ NSNN; bổ sung 36611/511: 190.000. Loại 250.000 tiền mua thiết bị khỏi doanh thu 511 khi mua, vì phản ánh 36611. Thu và chi quý 4 đều 1.182.138,889, cuối năm đều 17.182.138,889; kết chuyển 511/911, 911/611, không phát sinh chênh lệch hoặc bút toán 421. Các tổng đã kiểm bằng Decimal. Kết quả 0 phụ thuộc giả định về nguồn quỹ và nguồn TSCĐ ở trên.
- Căn cứ: TT107 Phụ lục 02 (TK 136, 141, 211, 214, 331, 332, 3335, 337, 366, 511, 611, 7111, 911, 008) tại https://fat.com.vn/thong-tu-so-107-2017-tt-btc-ngay-10-10-2017-huong-dan-che-do-ke-toan-hanh-chinh-su-nghiep/ và https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html ; nguyên tắc thu nhập không gồm thuế phải quy đổi, https://chinhsachonline.chinhphu.vn/co-can-quy-doi-thu-nhap-khong-gom-thue-thanh-thu-nhap-tinh-thue-63680.htm .
- Đã sửa working giai.md theo chuẩn bài thi, ghép vào DOCX; 5 trang (1 đề + 4 lời giải), 149 dòng lời giải khớp Markdown, trang đề giữ nguyên pixel, đã xem toàn bộ bằng LibreOffice. Không sửa original/. Chưa kiểm tra bằng Microsoft Word desktop.

## Kết quả kiểm chứng — Kế toán công 1, đề 10046.3 — 11/12/2026

- Đọc trực tiếp ảnh original/1.jpg và original/giai_3_4.jpg, đối chiếu DOCX đề-only và Markdown gốc. Ảnh Excel có Câu 3 (8 nghiệp vụ) và Câu 4; chuyển toàn bộ thành văn bản tuyến tính theo cách B, hợp nhất với Câu 1–2. Không sửa dữ liệu nguồn. Mã đề 10046.3, ngày 04/10/2026, yêu cầu hệ thống tài khoản TT107; TT107 đã được thay thế trong thực tế, nhưng dùng quy ước đề thi.
- Câu 1: Sai, Sai, Sai, Sai. Ý 1: giả định 33 triệu là tổng giá 5 thiết bị độc lập cùng giá, giá mỗi thiết bị 6,6 triệu, dưới ngưỡng 10 triệu của Điều 3 TT23/2023; ghi chi phí công cụ dùng ngay theo tổng giá gồm thuế. Nếu 5 thiết bị là một hệ thống đáp ứng tiêu chuẩn TSCĐ hoặc giá từng thiết bị đáp ứng tiêu chuẩn thì dùng TK 211 theo giá gồm thuế, không dùng 30 triệu. Đề không nêu cấu tạo và đơn giá riêng; đây là giả định có căn cứ, không khẳng định mọi thiết bị giá 6,6 triệu đều không thể là TSCĐ đặc thù. Ý 2: kỳ báo cáo quyết toán năm theo Điều 6 TT107. Ý 3: TK 248 đi ký quỹ, TK 348 nhận ký quỹ. Ý 4: TT107 TK 1371 vẫn là tạm chi bổ sung thu nhập, trích quỹ Nợ 421/Có 4313 rồi Nợ 4313/Có 1371; lời giải cũ dùng TT24 không phù hợp đề.
- Câu 2: nguyên giá TSCĐ tăng 1.050.000, hao mòn năm N 235.000. Giả định tài sản nhượng bán hình thành từ NSNN, giảm 214: 35.000 và 36611: 15.000, không ghi giá trị còn lại vào 811. Thu 9.000 phải nộp NSNN theo 112/3378, 3378/3338; bút toán 3338/112 khi thực nộp (đề chưa khẳng định đã nộp). Hao mòn 611/214; không mặc nhiên kết chuyển nguồn hao mòn toàn Viện vì đề chưa xác định nguồn toàn bộ tài sản. Câu 2 là bài riêng, không đưa vào Câu 4.
- Câu 3: NV1 giữ 1.420.000; NV2 ảnh Excel dùng sai 60/40, đề ghi 70/30, sửa phải nộp 994.000, để lại 426.000. NV3 ảnh ghi 27.500 không đúng 35.000 theo đề; chọn 35.000 là tiền chuyên gia thực nhận (như đề 10046.1), gross 38.888,889, thuế TNCN 3.888,889. Đề không nói đã nộp thuế nên chỉ ghi thực chi 35.000 vào 014 và 3373/514, giữ thuế phải nộp 3335. Nếu 35.000 được hiểu là gross, thực nhận 31.500, thuế 3.500, thâm hụt tương ứng 3.500 nếu chưa nộp. NV4 tỷ lệ 20% không phải 30%, ứng 50.000. NV5 giữ 11.000. NV6 sửa bút toán không cân đối trong ảnh: 211/331: 250.000, 331/112: 200.000, chuyển nguồn 3373/36631: 250.000; ghi Có 014 toàn bộ 250.000 khi thiết bị đã nhận và thanh toán đủ, không ghi trùng khoản ứng trước. NV7 và NV8 giữ 5.000 và 6.000; ghi thực chi 014 tại thời điểm quyết toán.
- Câu 4: thiết bị đã đưa vào sử dụng trong năm, tính hao mòn thêm 25.000, tổng 190.000; không loại tài sản chỉ vì mua quý 4 như ảnh Excel (Điều 12, 14 TT23/2023). Kết chuyển 36631/514 tương ứng. Theo giả định thuế chưa nộp và phí chưa sử dụng được chuyển kỳ sau (chưa có quyết định xác định tiết kiệm/trích lập quỹ), TK 514 = 942.000, TK 614 = 945.888,889, thâm hụt 3.888,889; nếu thuế đã nộp và đủ điều kiện ghi thu nguồn phí, thu và chi cân bằng. Khoản phí phát sinh được để lại chưa chi/ghi nguồn: 426.000 - 35.000 - 250.000 - 11.000 - 6.000 = 124.000, không tự động đưa vào thu 514. Các số tổng kiểm tra bằng Decimal; lần thử đầu với float gặp sai số biểu diễn 70%, đã thay bằng Decimal.
- Căn cứ: Điều 6 và Phụ lục 02 TT107, hướng dẫn TK 137 mục 3.1, 348 mục 3.1, 112 mục 3.18, 366 mục 3.3, 514 mục 3.3–3.6, 614, 911, 014 tại https://fat.com.vn/thong-tu-so-107-2017-tt-btc-ngay-10-10-2017-huong-dan-che-do-ke-toan-hanh-chinh-su-nghiep/ ; giải đáp của Bộ Tài chính về nguồn phí https://qlg.mof.gov.vn/hoidapcstc/home/cthoidap/136663 ; Điều 3, 12, 14 TT23/2023 https://thuvienphapluat.vn/van-ban/Doanh-nghiep/Thong-tu-23-2023-TT-BTC-che-do-quan-ly-tai-san-co-dinh-tai-co-quan-giao-cho-doanh-nghiep-quan-ly-565519.aspx . Các điều kiện và phương án thay thế lưu tại đây; bài làm chỉ ghi giả định cần thiết.
- DOCX 5 trang (1 đề + 4 lời giải), trang đề khớp pixel với bản trước, 137 dòng lời giải khớp Markdown, đã xem đủ 5 trang LibreOffice. Chưa kiểm tra Word desktop. Không thay đổi ba đề trước hoặc bất kỳ file original/ nào.

## Kết quả kiểm chứng — Kế toán công 1, đề 10046.4 — 11/12/2026

- Đọc trực tiếp ảnh original/1.jpg và original/giai_3_4.jpg; đối chiếu toàn bộ 4 câu, 7 nghiệp vụ. Ảnh Excel chứa Câu 3–4, đã chuyển sang văn bản cách B. Dùng hệ thống TK TT107 theo yêu cầu của đề, không dùng TT24 trong lời giải cũ. Phần ghi chú dưới ảnh bị cắt một phần nhưng cùng bộ đề và bản DOCX xác định TT107.
- Câu 1: Sai, Đúng, Đúng, Sai. Ý 4 sửa theo Phụ lục 02 TT107: trích lập quỹ 421/4313 rồi kết chuyển tạm chi 4313/1371. Câu 2 giữ nguyên giá mua mới 1.150.000, hao mòn 350.000; giảm 214/211: 150.000; tiền nhượng bán để lại 112/7111: 9.000; hao mòn 611/214, không dùng 6113 của chế độ khác. Nguồn hình thành tài sản của Viện không xác định nên không thêm bút toán kết chuyển nguồn tương ứng toàn bộ hao mòn. Câu 2 độc lập với Câu 3–4.
- NV1 giữ tỷ lệ 23,5% và 10,5%, giả định toàn bộ lương làm căn cứ đóng các khoản bảo hiểm và KPCĐ thông thường. Lương thực trả 711.000, các khoản theo lương 272.000. NV2 chọn 25.000 là thực nhận chưa bao gồm thuế, gross = 25.000/0,9 = 27.777,778, thuế 2.777,778; không nhân 1,1 như ảnh. Nếu 25.000 là gross thì thuế 2.500, thực nhận 22.500, tổng thu và chi giảm tương ứng nhưng kết quả ròng không đổi theo các giả định còn lại. NV3 nộp cả thuế lương và chuyên gia 7.777,778; tổng nộp 279.777,778. Rút dự toán về tiền gửi trả lương ghi 112/511 theo hướng dẫn TK334 mục 3.8, thay cách đi vòng 3371 của ảnh.
- NV4 giả định tài sản hình thành từ NSNN, đã sử dụng từ năm N-3: hao mòn mỗi năm 15.000, lũy kế cuối N-1 45.000, còn lại 15.000; ghi giảm 214,36611/211; thu thanh lý để lại 112/7111: 5.000. Không tự ghi thêm thuế hoặc chi phí thanh lý khi đề không nêu. Hao mòn là tính theo năm, không phải khấu hao theo tháng. Tài sản giảm trước thời điểm tính hao mòn cuối năm N, loại 15.000 khỏi mức 135.000 của N-1. Điều 12 TT141/2025 (áp dụng từ 2026) nêu tính hao mòn tài sản hiện có mỗi năm một lần vào tháng 12; cách tính nhất quán với quy ước bài TT107 và đề trước.
- NV5 đề ghi 20.000 chưa thuế, chi 22.000 chứ không phải 11.000; NV7 đề ghi 14.000 chứ không phải 12.000. NV6 giả định nguồn thu hoạt động khác để lại phải báo cáo quyết toán và đã ghi tạm thu (không phải khoản 7111 ở NV4), ghi 611/112: 31.200, Có 018 và chuyển 3371/5118 theo hướng dẫn TK112 mục 3.21 TT107; ảnh dùng 3378/511 và thiếu 018. Nếu nguồn đã được ghi thu trước đó thì không ghi thu lần hai, kết quả sẽ giảm 31.200; đề không cung cấp chi tiết nên lưu điều kiện tại đây.
- Câu 4 sửa số dư đầu quý từ 7.500.000 trong ảnh thành 7.000.000 đúng đề. Hao mòn 120.000, ghi 611/214 và 36611/511. Theo giả định nguồn NSNN và thu khác trên, TK511 và TK611 cuối năm cùng 8.202.977,778; kết chuyển qua 9111, hoạt động thường xuyên cân bằng. Thu thanh lý 5.000 kết chuyển riêng qua 91181 và 421, thặng dư theo số liệu đề cho 5.000. Không cộng thu thanh lý 9.000 của Câu 2. Đã kiểm lại số bằng Decimal.
- Nguồn tra: TT107 Phụ lục 02, TK112 mục 3.18, 3.21; TK137, 334, 366, 4313, 5118, 611, 7111, 91181, 018 tại https://www.ketoanhuonggiang.com/ke-toan-hanh-chinh-su-nghiep/thong-tu-1072017tt-btc-ngay-10102017-che-do-ke-toan-hanh-chinh-su-nghiep-a8831 ; đối chiếu nguồn thu khác để lại https://helpmimosa2022.misa.vn/kb/quy-trinh-thu-hoat-dong-khac-duoc-de-lai-phai-bao-cao-quyet-toan/ ; nguyên tắc hao mòn Điều 12 TT141/2025 https://vanban.org/van-ban/thong-tu-141-2025-tt-btc-che-do-quan-ly-tinh-hao-mon-khau-hao-tai-san-co-dinh/dieu-12 .
- DOCX 5 trang (1 đề + 4 lời giải), 131 dòng lời giải khớp Markdown, trang đề khớp pixel, đã render và kiểm tra đủ trang bằng LibreOffice. Điều chỉnh keepNext cục bộ để NV4 và tiêu đề/phép tính tổng thu chi không bị ngắt thiếu ngữ cảnh; không thay nội dung hoặc script chung. Chưa kiểm tra Word desktop. Không thay đổi original/ hoặc bốn đề trước.

## Kết quả kiểm chứng — Thị trường chứng khoán, đề 03 — 11/12/2026

- Đọc trực tiếp original/1.jpg, original/2.jpg và original/giai_8.jpg; đối chiếu DOCX với đủ 8 câu, ngày thi 29/11/2025. File giai.md gốc ghi nhầm Đề 6, sửa working copy thành Đề 3, giữ nguyên original. Ảnh Excel chứa toàn bộ Câu 8, đã chuyển thành văn bản và 7 phương trình Word chỉnh sửa được. Giữ đúng nội dung đề.
- Câu 1–6 chốt A, C, B, B, D, B. Câu 1 chức năng dẫn vốn; Câu 2 theo Quyết định 34/QĐ-HĐTV ngày 29/04/2025 về lưu ký tại VSDC, chứng khoán đủ điều kiện giao dịch được hạch toán vào tài khoản giao dịch; Câu 3 theo khoản 40 Điều 4 Luật Chứng khoán, quỹ đóng không mua lại chứng chỉ theo yêu cầu nhà đầu tư, có thể giao dịch thứ cấp. Điều 112 cho phép tăng vốn nếu đáp ứng điều kiện, ưu tiên quyền mua cho nhà đầu tư hiện hữu, phần không mua hết có thể phát hành ra bên ngoài; không khẳng định quỹ đóng tuyệt đối không được phát hành thêm. B là phương án mô tả phù hợp nhất trong câu hỏi giáo trình, không diễn giải A/D là bất khả thi trong mọi trường hợp. Câu 4 best efforts là đại lý nỗ lực phân phối, không cam kết mua hoặc bán hết; bỏ khẳng định không chịu bất kỳ chế tài nào.
- Câu 5 chọn D vì phạm vi đầy đủ nhất trong các phương án; sửa cụm sai “Công ty đại chúng do Chính phủ bảo lãnh”, “Trung tâm hoa kỳ chứng khoán”. Căn cứ Điều 118 Luật Chứng khoán 2019, văn bản hợp nhất 24/VBHN-VPQH 2025, phạm vi cụ thể gồm công ty đại chúng, tổ chức phát hành trái phiếu doanh nghiệp ra công chúng, tổ chức niêm yết trái phiếu doanh nghiệp, CTCK, công ty quản lý quỹ và các chi nhánh nước ngoài thuộc diện quy định, SGDCK Việt Nam/công ty con, VSDC, cổ đông lớn, nhà đầu tư lớn quỹ đóng, người nội bộ và các chủ thể khác thuộc diện công bố. D là đáp án khái quát gần đúng nhất, không phải danh sách pháp lý đầy đủ. Câu 6 chọn B do giá trước, thời gian sau; Điều 4 TT120/2020 và Quyết định 22/QĐ-HĐTV ngày 18/04/2025 quy định hai nguyên tắc chính này, không mặc nhiên khẳng định khách hàng/khối lượng là tiêu chí thứ ba/thứ tư trong khớp lệnh hiện hành. Không sửa phương án đề.
- Câu 7 bổ sung hai vai trò còn thiếu: hỗ trợ huy động vốn sơ cấp gián tiếp thông qua khả năng chuyển nhượng thứ cấp; hình thành giá và phân bổ vốn. Giữ thanh khoản, mở rộng thị trường, linh hoạt; nêu giới hạn minh bạch và rủi ro đối tác/thanh khoản, không đồng nhất OTC với thị trường chỉ giao dịch chứng khoán chưa niêm yết hoặc với UPCoM. Trình bày ngắn đủ ý cho 2 điểm.
- Câu 8 giả định trả tiền một lần mỗi cuối năm, định giá đầu 2014 sau khoản cuối 2013, phù hợp ảnh lời giải. Kỳ hạn m=11 (2010–2020), n=7 (2014–2020), không nhầm hiệu hai năm là số kỳ. A nhận coupon 85 USD/năm; kỳ cuối nhận 1.085 USD; tổng lãi 935, tổng dòng tiền 1.935; giá A = 974.8352358246287 USD. B trả cả gốc và lãi mỗi năm a=143.4929316335558 USD, tổng dòng tiền 1.578,42 USD và tổng lãi 578,42 USD; không trả thêm mệnh giá lúc đáo hạn. Giá B = 747.0773029671244 USD; giữ a chưa làm tròn khi tính. Các kết quả ảnh Excel (85; 143,4929; 974,8352; 747,08) đúng theo giả định. Kiểm tra Decimal 45 chữ số bằng công thức đóng và cộng riêng từng dòng tiền chiết khấu; kiểm niên kim qua dư nợ sau 4 kỳ =734.470510636814 USD, sau 11 kỳ về 0 trong sai số tính toán. Không so sánh giá B với mệnh giá ban đầu để suy luận chiết khấu/lãi suất vì gốc B đã hoàn trả dần. Giá chấp nhận tối đa theo tỷ suất yêu cầu làm tròn 974,84 và 747,08 USD.
- Nguồn kiểm chứng: Điều 4, 112 và 118 Luật Chứng khoán (bản hợp nhất 2025) https://thuvienphapluat.vn/van-ban/Chung-khoan/Van-ban-hop-nhat-24-VBHN-VPQH-2025-Luat-Chung-Khoan-651215.aspx ; Quyết định 34/QĐ-HĐTV https://thuvienphapluat.vn/van-ban/Chung-khoan/Quyet-dinh-34-QD-HDTV-2025-Quy-che-hoat-dong-luu-ky-chung-khoan-654998.aspx ; Quyết định 22/QĐ-HĐTV https://dulieuphapluat.vn/van-ban/van-ban-moi/quyet-dinh-22qd-hdtv-nam-2025-ve-quy-che-niem-yet-va-giao-dich-chung-khoan-niem-yet-do-so-giao-dich-chung-khoan-viet-nam-ban-hanh-1222606.html ; IMF về cấu trúc OTC https://www.imf.org/en/publications/fandd/issues/series/back-to-basics/financial-markets ; OpenStax Principles of Finance: https://openstax.org/books/principles-finance/pages/10-2-bond-valuation và https://openstax.org/books/principles-finance/pages/8-3-loan-amortization .
- Cải tiến linux/append_solution.py: phát hiện display math một dòng, dùng Pandoc tạo OMML, kiểm đủ phương trình, giữ thứ bậc tiêu đề Markdown; không đổi các file đã hoàn thành. Lần render đầu có phương trình trắng do Ubuntu thiếu libreoffice-math; đã cài libreoffice-math và libreoffice-uiconfig-math phiên bản tương thích Writer, không nâng cấp/gỡ gói khác. Đã kiểm hồi quy văn bản KTC 10046.1 không đổi.
- DOCX cuối 4 trang: 2 đề, trang 3 Câu 1–7, trang 4 Câu 8. Hai trang đề khớp pixel, 40 dòng văn bản và 7 phương trình khớp Markdown/Pandoc, đã kiểm tra trực quan đầy đủ, chưa kiểm tra Microsoft Word desktop. Không thay đổi original/ hoặc 5 đề KTC.

- Cập nhật cách biểu diễn TTCK 03: khôi phục 7 phương trình theo ảnh gốc (PV_A, PV_B, phân số với lũy thừa dương, 8,5%, 9%, 8%). Tính lại bằng Decimal, kết quả giữ nguyên. DOCX 4 trang; ba trang đầu khớp pixel với bản làm việc trước khi sửa, trang 4 đã xem lại, không sửa original/. Giữ các thay đổi DOCX đã có trước lượt này trong working tree; commit chỉ chứa thay đổi công thức trên baseline HEAD.

## Kết quả kiểm chứng — Thị trường chứng khoán, đề 04 — 11/12/2026

- Đọc hai ảnh đề và hai ảnh lời giải giai_7.jpg, giai_8.jpg trong original/. Ảnh 1 bị cắt phần hành chính trên cùng nhưng đủ nội dung đề. Ngày thi 29/11/2025. Working Markdown cũ ghi nhầm Đề 6, sửa thành Đề 4. Không thay đổi original/.
- Câu 1–6 chốt A, C, B, D, B, C. Câu 1 bổ sung cam kết mua phần cổ phiếu không được cổ đông hiện hữu mua hết theo thỏa thuận bảo lãnh dự phòng. Câu 2 phân biệt luân chuyển vốn sơ cấp và chuyển quyền sở hữu thứ cấp. Câu 3 giả định phát hành thêm để huy động vốn, không phải cổ phiếu thưởng/chia cổ tức bằng cổ phiếu; tổng vốn chủ sở hữu tăng theo giá trị thu được (sau chi phí liên quan), không mặc nhiên bằng mệnh giá nhân số cổ phiếu.
- Câu 4 sửa B thành D: Điều 4 TT120/2020/TT-BTC quy định Sở GDCK Việt Nam quyết định biên độ sau khi UBCKNN chấp thuận; UBCKNN có quyền điều chỉnh khi cần ổn định thị trường. TT203/2015 đã được thay thế. Câu 5 chọn B, giải thích trực tiếp nội dung bản cáo bạch theo Điều 19 Luật Chứng khoán 2019 thay vì chép quy định thăm dò thị trường. Câu 6 giữ C theo ý đồ trắc nghiệm: ATO/ATC không chắc chắn thực hiện, phần dư hủy sau phiên định kỳ. Lưu ý B nếu hiểu tuyệt đối cũng không đúng kể từ KRX 05/05/2025: ATO/ATC không ưu tiên trước LO mua trần hoặc bán sàn nhập trước, theo Quyết định 22/QĐ-HĐTV ngày 18/04/2025. Đề có điểm mơ hồ do quy tắc giáo trình cũ; không có đáp án chính thức để xác nhận cách chấm, giữ C trong bài làm và không lặp khẳng định tuyệt đối của lời giải gốc.
- Câu 7 theo yêu cầu giữ bảng: 3 cột, 9 tiêu chí đúng thứ tự ảnh (10 hàng tính cả tiêu đề). Sửa nhận định tuyệt đối về rủi ro, nhà tạo lập, giám sát, bù trừ, phương thức giao dịch: OTC vẫn có thể được quản lý, sử dụng bù trừ tập trung; sở giao dịch có thể dùng market maker và giao dịch thỏa thuận; rủi ro phụ thuộc từng chứng khoán. Không coi OTC là không chịu luật. Bảng Markdown chuyển thành Word Table chỉnh sửa được, không nhúng ảnh.
- Câu 8 giữ nguyên ký hiệu PV_A, PV_B, I, a, công thức phân số lũy thừa dương và cách thay số 9%, 9,5%, 8% như ảnh. Giả định trả cuối mỗi năm; m=10 (2010–2019), n=8 (2012–2019). A coupon 90 USD, tổng lãi 900, tổng tiền nhận 1900; PV_A=972,8328209344875. B niên kim 155,8200899090338 USD, tổng tiền nhận 1558,20 và tổng lãi 558,20; PV_B=895,4417968860313 USD. Kiểm Decimal 45 chữ số bằng công thức gốc và cộng từng dòng tiền chiết khấu; dư nợ B sau 2 kỳ 862,4360120901193 USD, sau 10 kỳ về 0. Ảnh Excel đúng theo giả định, giữ kết quả 972,8328 và 895,44 USD; dùng a chưa làm tròn khi tính PV_B, hiển thị 895,4418.
- Nguồn: Điều 4 TT120/2020 https://thuvienphapluat.vn/van-ban/Chung-khoan/Thong-tu-120-2020-TT-BTC-giao-dich-co-phieu-niem-yet-dang-ky-giao-dich-chung-khoan-chung-chi-quy-451134.aspx ; Quyết định 22/QĐ-HĐTV 2025 https://dulieuphapluat.vn/van-ban/van-ban-moi/quyet-dinh-22qd-hdtv-nam-2025-ve-quy-che-niem-yet-va-giao-dich-chung-khoan-niem-yet-do-so-giao-dich-chung-khoan-viet-nam-ban-hanh-1222606.html ; hướng dẫn KRX https://support.vndirect.com.vn/hc/vi/articles/46211547708569-2-FAQ-Nguy%C3%AAn-t%E1%BA%AFc-kh%E1%BB%9Bp-h%E1%BB%A7y-s%E1%BB%ADa-l%E1%BB%87nh ; Luật Chứng khoán 2019 https://vcci.com.vn/en/legal-document/luat-chung-khoan-2019 ; IMF về OTC https://www.imf.org/en/publications/fandd/issues/series/back-to-basics/financial-markets .
- DOCX 5 trang: 2 đề, trang 3 trắc nghiệm, trang 4 bảng so sánh, trang 5 định giá. Điều chỉnh ngắt trang cục bộ và độ rộng cột 24/38/38 để bảng không bị chia trang; không thay đổi script chung. QA 30 ô bảng và 7 phương trình khớp nguồn Markdown/Pandoc; hai trang đề khớp pixel, đã xem đủ 5 trang render LibreOffice. Chưa kiểm tra Microsoft Word desktop. Không sửa các đề khác.

## Kết quả kiểm chứng — Thị trường chứng khoán, đề 06 — 11/12/2026

- Đọc original/1.jpg, original/2.jpg và original/giai_8.jpg, đối chiếu bản Word. Ngày thi 29/11/2025. Đề đủ 8 câu; Câu 4 có các phương án D/E/F/G đúng như ảnh, giữ nguyên chữ G trong lời giải, không đổi thành D theo đề 04.
- Câu 1–6 giữ D, A, B, G, A, B. Câu 1 chọn D theo mô hình rủi ro–lợi nhuận kỳ vọng của giáo trình; không đồng nhất lợi nhuận kỳ vọng và lợi nhuận thực tế, không khẳng định mọi nước đang phát triển luôn có tỷ suất hoàn vốn cao hơn. Các nhận định A/B là khái quát giáo trình, không đúng vô điều kiện cho mọi quốc gia; không có đáp án chính thức.
- Câu 2 giữ nguyên nguyên tắc DVP, thay căn cứ cũ bằng quy chế tại Quyết định 39/QĐ-HĐTV ngày 29/04/2025 của VSDC. Câu 3 giải thích đúng quan hệ nghịch giữa giá trái phiếu lãi suất cố định và lãi suất; Duration nhỏ ít nhạy cảm hơn, không cần điều kiện Duration nhỏ hơn 1. Câu 4 cập nhật Điều 4 TT120/2020/TT-BTC như đề 04. Câu 5 phân biệt coupon trả lãi định kỳ, gốc cuối kỳ; Câu 6 niên kim là tổng gốc và lãi mỗi năm bằng nhau, không phải từng thành phần gốc và lãi đều cố định.
- Câu 7 giữ bố cục lợi thế/bất lợi dạng gạch đầu dòng theo Markdown gốc, bổ sung đặc thù chào bán công chúng (phạm vi huy động vốn, thanh khoản, uy tín, chi phí công bố thông tin, yêu cầu quản trị, điều kiện thị trường). Bỏ khẳng định cổ phiếu luôn có lợi hơn khi lạm phát và chi phí phát hành cổ phiếu luôn cao hơn trái phiếu vì phụ thuộc từng trường hợp. Giữ lập luận không có nghĩa vụ lãi cố định và không có ngày hoàn trả vốn như trái phiếu; giả định cổ phiếu thường phát hành để huy động vốn.
- Câu 8 giữ ký hiệu, dạng phân số lũy thừa dương và phần trăm như Excel. Giả định trả cuối mỗi năm; m=10 (2010–2019), n=6 (2014–2019). A coupon 95 USD, tổng lãi 950, tổng tiền nhận 1950; PV_A=1022,4295929511547 USD. B niên kim 159,2661516636982 USD/năm, tổng tiền nhận 1592,66 và tổng lãi 592,66; PV_B=736,2682536834691 USD. Kiểm Decimal 45 chữ số bằng công thức gốc và tổng dòng tiền chiết khấu; dư nợ B sau 4 kỳ 703,9285786300571 USD, sau 10 kỳ bằng 0 trong sai số tính toán. Ảnh Excel đúng theo giả định, kết quả làm tròn 1022,43 và 736,27 USD. Giữ a chưa làm tròn khi tính PV_B.
- Nguồn: Điều 4 TT120/2020 https://vanban.org/van-ban/thong-tu-120-2020-tt-btc-giao-dich-co-phieu-niem-yet-dang-ky-giao-dich-chung-chi/dieu-4 ; VSDC quy chế bù trừ thanh toán https://vsdc.vn/vi/sd/XAz40d2Q-9j569TvBgLQaQ ; Quyết định 39/QĐ-HĐTV https://thuvienphapluat.vn/van-ban/Chung-khoan/Quyet-dinh-39-QD-HDTV-2025-Quy-che-hoat-dong-bu-tru-va-thanh-toan-giao-dich-chung-khoan-655003.aspx ; FINRA Duration https://syndication.finra.org/content/duration-what-interest-rate-hike-could-do-your-bond-portfolio ; SEC về lợi ích và chi phí đại chúng https://www.sec.gov/resources-small-businesses/going-public/should-my-company-go-public (nguyên tắc chung, không áp dụng luật Mỹ cho Việt Nam).
- DOCX 4 trang: 2 đề, trang 3 trắc nghiệm và lý thuyết, trang 4 định giá. Điều chỉnh ngắt trang cục bộ, không sửa script chung. QA nội dung văn bản và 7 phương trình khớp Markdown/Pandoc, hai trang đề khớp pixel; xem đủ 4 trang LibreOffice. Chưa kiểm tra Word desktop. Không sửa original/ hoặc các đề trước.

## Trạng thái hoàn thành

Đã hoàn thiện 8/8 đề: 5 KTC, 3 TTCK; mỗi thư mục có một DOCX đề và lời giải, một giai.md làm việc, một original/ giữ nguồn bất biến. Các điểm mơ hồ về dữ kiện, cách hiểu hoặc thang chấm đã ghi trong từng mục kiểm chứng. Không cam kết điểm tuyệt đối do chưa có đáp án/thang điểm chính thức. Kiểm tra Word desktop vẫn chưa thực hiện.

## Xuất bản PDF cuối cùng — 11/12/2026

- Xuất đủ 8 DOCX hoàn chỉnh bằng LibreOffice Writer sang PDF tại root repository, tên ktc_9212_1.pdf, ktc_9212_2.pdf, ktc_10046_1.pdf, ktc_10046_3.pdf, ktc_10046_4.pdf, ttck_3.pdf, ttck_4.pdf, ttck_6.pdf. Giữ cách đặt mã theo thư mục đề.
- Tổng 40 trang; toàn bộ trang khớp pixel ở 150 dpi và văn bản pdftotext -layout với các PDF QA đã duyệt trước đó. Không thay đổi DOCX, giai.md hoặc original/. PDF là bản xuất để đọc/in; khi chỉnh DOCX cần xuất lại PDF tương ứng.

- Gộp các PDF đã xuất theo môn: ktc.pdf (27 trang, thứ tự 9212.1, 9212.2, 10046.1, 10046.3, 10046.4), ttck.pdf (13 trang, thứ tự 03, 04, 06). Dùng pdfunite, kiểm tra văn bản và từng trang render 150 dpi khớp PDF riêng. Giữ đủ 8 PDF riêng; khi cập nhật đề, xuất lại PDF riêng và gộp lại môn tương ứng.
