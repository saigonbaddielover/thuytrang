# KTCB — Ghi chú nghiên cứu nguồn gốc và nguồn giải bộ đề 01–03

Ngày nghiên cứu và kiểm tra lại: 12/12/2026.

Cập nhật 12/12/2026: Người dùng trực tiếp xác nhận cả ba đề là đề thi của Đại học Kinh tế Quốc dân (NEU). Đây là nguồn xác nhận xuất xứ bổ sung, phân biệt với bằng chứng metadata và kết quả tra cứu online trước đó.

## 1. Kết luận làm việc

- Môn: **Kiểm toán căn bản (KTCB)**; tên tiếng Anh theo đề cương 2024 là **Principles of Auditing**; một số chương trình đào tạo gọi là Basic Auditing.
- Trường: **Đại học Kinh tế Quốc dân (NEU)** — đã được người dùng xác nhận.
- Học phần tương ứng tại NEU: **KTKI1101**, 3 tín chỉ, bậc đại học, Viện Kế toán – Kiểm toán, Đại học Kinh tế Quốc dân (NEU). Catalog cũng có phiên bản gọi học phần là Nguyên lý kiểm toán.
- Ba đề là bài kiểm tra giữa kỳ, tự luận và nhận định đúng/sai có giải thích; mỗi đề 4 câu, 10 điểm, 1 trang.
- Nguồn gốc NEU đã được người dùng xác nhận; metadata và đề cương là bằng chứng hỗ trợ độc lập. Chưa có tài liệu công khai hoặc hồ sơ ban hành để xác minh độc lập bộ đề cụ thể. Mã học phần KTKI1101 là kết quả đối chiếu catalog, chưa được xác nhận trực tiếp trên mặt đề.
- Tài liệu nền: bài giảng NEU và Giáo trình Lý thuyết kiểm toán (2017) theo nhóm giáo trình chính; Giáo trình Kiểm toán căn bản (2021) theo nhóm tài liệu tham khảo, phù hợp nội dung đề. Xem phần 8–12. Sử dụng chương trình và học liệu NEU làm nền tảng; vẫn kiểm chứng độc lập từng đáp án.

## 2. Nguồn sơ cấp và metadata DOCX

Ba file Word được người dùng cung cấp trong cuộc trò chuyện ngày 12/12/2026 (các bản DOCX đã xuất hiện trong thư mục ktcb/ trong lúc nghiên cứu bổ sung; hiện chưa được Git theo dõi, không thay đổi chúng trong lượt nghiên cứu này):
- Bài kiểm tra KTCB_01_cb8986375d3dffc921465bb4a5b776bc.docx
- Bài kiểm tra KTCB_02_9d7a3795cca0562c3eed4df9fa58be14.docx
- Bài kiểm tra KTCB_03_d2d23415b855cfa061b55cb8182f7690.docx

Tiêu đề mỗi file: BÀI KIỂM TRA GIỮA KỲ - KIỂM TOÁN CĂN BẢN - ĐỀ 01/02/03. Không có tên trường, lớp, mã học phần hay ngày tổ chức thi trên mặt đề.

Đã đọc trực tiếp docProps/core.xml, docProps/app.xml và word/settings.xml trong ZIP DOCX:

| Thuộc tính | Đề 01 | Đề 02 | Đề 03 |
|---|---|---|---|
| Creator | Nguyễn Thanh Diệp | Nguyễn Thanh Diệp | Nguyễn Thanh Diệp |
| Last modified by | Phant | Phant | Phant |
| Created (UTC) | 2025-06-07 15:19 | 2025-06-07 15:19 | 2025-06-07 15:19 |
| Modified (UTC) | 2025-07-08 04:00 | 2025-07-08 03:57 | 2025-07-08 03:54 |
| Revision | 19 | 20 | 19 |
| Document ID (Word 2010) | 0517969E | 0517969E | 0517969E |
| Root revision session ID | 00426054 | 00426054 | 00426054 |
| Document ID (Word 2012) | CBBD2ECC-AA94-124E-B8E5-A4BFC896FE1E | Như đề 01 | Như đề 01 |
| Application | Microsoft Office Word | Microsoft Office Word | Microsoft Office Word |
| Pages (app.xml) | 1 | 1 | 1 |
| Company | Trống | Trống | Trống |

Các ID và ngày tạo trùng nhau là bằng chứng mạnh rằng ba file cùng dòng tài liệu/được phát triển từ một mẫu Word chung. Riêng metadata không chứng minh tác giả thực tế, đơn vị ban hành hoặc ngày thi; metadata có thể được kế thừa từ bản mẫu hoặc thay đổi. Ngày chỉnh sửa tương ứng 08/07/2025, không phải ngày thi được xác nhận.

## 3. Đối chiếu tác giả và cơ sở đào tạo

Hồ sơ khoa học chính thức của NEU xác nhận TS. Nguyễn Thị Thanh Diệp là giảng viên chính tại Viện Kế toán – Kiểm toán; đào tạo đại học, thạc sĩ và tiến sĩ chuyên ngành Kiểm toán tại NEU (tiến sĩ năm 2017). Tên bà có trong danh sách giảng viên học phần KTKI1101 và trong nhóm đồng chủ biên giáo trình 2021.

Tên Creator trong cả ba file là Nguyễn Thanh Diệp, thiếu chữ đệm Thị so với tên giảng viên. Đây là manh mối liên hệ, không phải bằng chứng định danh tuyệt đối. Chưa xác minh được Phant là ai hoặc ai trực tiếp soạn từng câu. Không gán hành vi trong các tình huống giả định của đề cho cá nhân/doanh nghiệp ngoài đời.

Đề cương KTKI1101 và hồ sơ giảng viên khớp tên môn, lĩnh vực chuyên môn và giáo trình. Các thuật ngữ như khung khái niệm kiểm toán, vai trò/mục tiêu xã hội của kiểm toán và xét đoán nghề nghiệp phù hợp hướng tiếp cận giáo trình này, nhưng không riêng có ở NEU.

## 4. Ma trận nội dung ba đề

| Câu | Điểm | Đề 01 | Đề 02 | Đề 03 |
|---|---:|---|---|---|
| 1 | 3 | Người thân là kế toán trưởng khách hàng, KTV phụ trách doanh thu; nguyên tắc đạo đức và biện pháp bảo vệ | Đang tư vấn thuế cho khách hàng mới; độc lập và chấp nhận hợp đồng | Khách hàng đề nghị điều chỉnh chi phí, hứa tăng phí kỳ sau; nguy cơ đạo đức và ứng xử |
| 2 | 2 | 4 nhận định về chủ thể kiểm toán tài chính, mục tiêu xã hội, thử nghiệm cơ bản, rủi ro kiểm soát | 4 nhận định về mô hình rủi ro, nhu cầu kiểm toán, độc lập, chất lượng bằng chứng | 4 nhận định về thử nghiệm, khung khái niệm, trọng yếu thực hiện, rủi ro tiềm tàng |
| 3 | 3 | Chênh lệch tồn kho, biên bản kiểm kê sau khóa sổ 15 ngày; xét đoán và bằng chứng bổ sung | Xe tải bán đầu 01/2025 vẫn nằm trong số dư cuối 2024; xét đoán và trọng yếu | Hóa đơn photo, bảng kê khách hàng, chưa xác nhận công nợ cuối năm; tính thích hợp và thủ tục bổ sung |
| 4 | 2 | DN thực phẩm, phân phối nhiều vùng, kế toán tập trung; lập kế hoạch | DN thiết bị giáo dục, hợp đồng và sản xuất tăng cuối năm; đánh giá rủi ro | DN bán lẻ trên 100 cửa hàng, khuyến mãi và phần mềm tích hợp; đánh giá rủi ro và lập kế hoạch |
| Tổng | 10 | | | |

Câu 1, 3, 4 mỗi câu có hai ý a/b; câu 2 có bốn nhận định cần kết luận đúng/sai và giải thích. Các đề có ma trận tương đồng, khác tình huống. Đây là phân tích nội dung, không phải đáp án hoặc ma trận chính thức.

Lưu ý khi giải sau này: Đề 02 câu 3 có tiền đề cần kiểm tra. Việc xe bán đầu tháng 01/2025 vẫn nằm trong số dư cuối 2024 không tự động là sai sót; cần xác minh thời điểm chuyển giao và điều kiện ghi nhận. Không sửa nguyên văn đề hoặc mặc định có sai sót chỉ vì câu hỏi gọi đó là sai sót.

## 5. Giáo trình và phạm vi kiến thức

- Tên: Giáo trình Kiểm toán căn bản.
- Đồng chủ biên: Phan Trung Kiên, Nguyễn Thị Thanh Diệp, Đoàn Thanh Nga.
- NXB Tài chính, 2021.
- ISBN: 9786047926831 (theo thư viện Đại học Thủy lợi).
- 10 chương. Catalog NEU liệt kê giáo trình này trong học liệu KTKI1101.

Đối chiếu theo mô tả giáo trình của thư viện (không phải mục lục nguyên văn):

| Chương | Chủ đề | Mức xuất hiện trong đề |
|---|---|---|
| 1 | Vai trò xã hội và tổng quan kiểm toán | Có |
| 2 | Khung khái niệm và nguyên lý | Có |
| 3 | Nguyên tắc, chuẩn mực đạo đức | Có |
| 4 | Quy trình và quản lý hoạt động kiểm toán | Có liên hệ |
| 5 | Chấp nhận khách hàng | Có |
| 6 | Lập kế hoạch kiểm toán | Có |
| 7–9 | Kỹ thuật thu thập bằng chứng | Có một phần |
| 10 | Kết thúc kiểm toán, phát hành báo cáo | Không thấy câu hỏi trực tiếp |

Phạm vi ôn tập ưu tiên: đạo đức và tính độc lập; tổng quan, khung khái niệm; rủi ro và trọng yếu; xét đoán nghề nghiệp; bằng chứng và thử nghiệm kiểm toán; chấp nhận khách hàng và lập kế hoạch. Chưa có toàn văn giáo trình 2021 hay đáp án/thang điểm riêng của bộ đề. Đã tìm được đề cương và rubric chung, xem phần 8.

## 6. Nguồn tham khảo online

Các nguồn kiểm tra lại ngày 12/12/2026:

1. NEU — Catalog KTKI1101 (K68): https://courses.neu.edu.vn/syllabus/K68/vi/KTKI1101 — mã học phần, tên Basic Auditing, đơn vị phụ trách; bản nội dung được lập chỉ mục tìm kiếm có tên Nguyên lý kiểm toán, danh sách giảng viên và giáo trình 2021. Trang mở trực tiếp từng chỉ hiện khung catalog; lượt bổ sung lấy được nội dung các mục quan trọng qua chỉ mục tìm kiếm, xem phần 8.
2. NEU — Catalog KTKI1101 (K63): https://courses.neu.edu.vn/syllabus/K63/vi/KTKI1101 — đối chiếu tên/mã học phần theo khóa.
3. NEU — Chương trình đào tạo ngành Kiểm toán K63: https://saa.neu.edu.vn/images/ckeditor/files/Kiemtoan63.pdf — kết quả lập chỉ mục tại trang 6 ghi Basic Auditing, KTKI1101, 3 tín chỉ. Chưa đọc toàn bộ PDF.
4. NEU — Hồ sơ khoa học TS. Nguyễn Thị Thanh Diệp: https://nhakhoahoc.neu.edu.vn/HoSo/LyLichKhoaHoc/ThongTin/009ae641-424a-4974-bf5f-06bb77199d97 — xác nhận tên, học vị, đơn vị, công trình giáo trình.
5. Thư viện Đại học Thủy lợi — thông tin giáo trình: https://lib.tlu.edu.vn/Chi-ti%E1%BA%BFt-s%C3%A1ch/bookid/220 — xác nhận đồng chủ biên, ISBN, 10 chương và phạm vi nội dung.
6. Thư mục giáo trình bổ trợ: https://giaotrinh.edu.vn/detail/giao-trinh-kiem-toan-can-ban-ha-noi — thông tin xuất bản 2021.
7. Link danh sách giảng viên được nêu trong nghiên cứu ban đầu: https://saa.neu.edu.vn/doi-ngu-giang-vien/ — đã tìm lại được trong lượt bổ sung (12/12/2026).
8. Link thư viện số được nêu ban đầu: https://tailieuso.tlu.edu.vn/handle/DHTL/10971 — lượt đầu không mở được; lượt bổ sung tìm được trang hồ sơ tại https://tailieuso.tlu.edu.vn/handle/DHTL/10971?locale=vi, yêu cầu đăng nhập để đọc/tải.

Tìm kiếm nguyên văn/cụm từ đặc trưng, gồm các cặp tên Lan Anh – Hoàng Việt, Nam Phong – Thiên Minh, Bán lẻ Ngân Anh, không tìm thấy bản công khai trùng khớp với ba đề. Nghiên cứu trước đó cũng ghi nhận chưa thấy bản trùng trên Studocu/Scribd. Kết quả âm tính không chứng minh tài liệu chưa từng được đăng hoặc không tồn tại trong LMS/kho nội bộ.

## 7. Mức độ xác nhận và nguyên tắc sử dụng

| Nhận định | Mức độ |
|---|---|
| Tên môn Kiểm toán căn bản, kiểm tra giữa kỳ | Xác nhận trực tiếp trên 3 đề |
| Bộ ba đề có chung dòng tài liệu | Rất cao, từ metadata và cấu trúc |
| NEU có học phần KTKI1101 tương ứng, 3 tín chỉ | Có căn cứ từ catalog/chương trình đào tạo |
| Nguồn gốc NEU | Đã được người dùng trực tiếp xác nhận ngày 12/12/2026; có bằng chứng hỗ trợ từ metadata và catalog |
| Liên hệ Creator với TS. Nguyễn Thị Thanh Diệp | Có căn cứ nhưng chưa xác minh danh tính |
| TS. Nguyễn Thị Thanh Diệp trực tiếp soạn đề | Chưa xác minh |
| Hồ sơ ban hành chính thức của bộ đề, ngày thi, lớp, học kỳ, khóa | Chưa xác minh độc lập |
| Mã học phần của chính bộ đề | KTKI1101 là mã tương ứng trong catalog NEU; chưa có mã in trên đề |

Khi xử lý môn KTCB, ưu tiên đề cương, bài giảng và cả hai giáo trình NEU năm 2017, 2021 làm nền học thuật; kiểm chứng độc lập từng ý bằng chuẩn mực kiểm toán Việt Nam, quy định đạo đức nghề nghiệp và pháp luật có hiệu lực tại thời điểm phù hợp với đề. Không coi ghi chú này là đáp án, không coi ngày sửa file là ngày thi. Xuất xứ NEU được chốt theo xác nhận của người dùng; không suy diễn rằng người ra đề, mã học phần cụ thể hoặc thông tin tổ chức thi cũng đã được xác nhận. Nếu tìm được đề cương đầy đủ, đề gốc có thông tin trường hoặc đáp án chính thức, cập nhật kết luận dựa trên chứng cứ mới.

## 8. Nghiên cứu học liệu NEU bổ sung (12/12/2026)

### 8.1. Đề cương và phân loại học liệu

Nguồn A1: [Đề cương KTKI1101, catalog K68](https://courses.neu.edu.vn/syllabus/K68/vi/KTKI1101). Nội dung đầy đủ hơn đã truy xuất được qua chỉ mục tìm kiếm trong lượt nghiên cứu bổ sung (trang có thể hiển thị khung động khi truy cập trực tiếp). Đề cương kèm Quyết định 628/QĐ-ĐHKTQD ngày 18/06/2024. Mục 1 ghi tên tiếng Anh Principles of Auditing, 3 tín chỉ, 45 tiết lý thuyết, 105 tiết tự học, tiên quyết KTKE1101. Mục 4 phân loại học liệu:

- A2: Bài giảng học phần Nguyên lý kiểm toán (học liệu chính, phân phối trên LMS; chưa tiếp cận trọn bộ).
- A3: Nguyễn Quang Quynh, Nguyễn Thị Phương Hoa (2017), Giáo trình Lý thuyết kiểm toán, NXB Đại học Kinh tế Quốc dân (giáo trình chính). [Thư mục Học viện Báo chí và Tuyên truyền](https://lib.ajc.edu.vn/Opac/DmdInfo.aspx?dmd_id=23177&mnuid=141&search_field=SUBJECT&search_id=2474); [bản xem trước của thư viện HaUI](https://lib.haui.edu.vn/Trailer/148.KT.T.pdf) (đã xem ảnh bìa xác nhận 2017 và mục lục, chưa có toàn văn). Các mục hữu ích: 2.1–2.4, bắt đầu tr.31, 38, 42, 46; 3.2–3.3, tr.63, 69; 5.1–5.3, tr.126, 131, 141; chương 8 về tổ chức kiểm toán. Đây là trang bắt đầu theo mục lục, không phải trích dẫn nội dung đã đọc.
- A4: Phan Trung Kiên, Nguyễn Thị Thanh Diệp, Đoàn Thanh Nga (2021), Giáo trình Kiểm toán căn bản, NXB Tài chính (tài liệu tham khảo theo mục 4.2, rất sát cách đặt vấn đề trong bộ đề). [Thư mục](https://lib.tlu.edu.vn/Chi-ti%E1%BA%BFt-s%C3%A1ch/bookid/220); [bản số D10971](https://tailieuso.tlu.edu.vn/handle/DHTL/10971?locale=vi) tìm thấy trang hồ sơ, yêu cầu tài khoản TLU để đọc/tải. Chưa kiểm chứng toàn văn và số trang/chương cụ thể; không vượt giới hạn truy cập.
- A5: Hayes, Wallage, Gortemaker (2014), Principles of Auditing, ấn bản 3, Pearson (tài liệu tham khảo quốc tế; không dùng để thay VSA Việt Nam).

Đính chính quan trọng: giáo trình 2021 là tài liệu tham khảo trong đề cương 2024, không phải giáo trình chính duy nhất. Đề cương sử dụng tên bài học khác với tên chương của từng sách; không đồng nhất số bài và số chương.

[Danh mục học phần của Viện](https://courses.neu.edu.vn/faculty/vien-ke-toan-kiem-toan) còn có KTKI1102 (2 tín chỉ), KTKI1101E (3 tín chỉ) và KTKI1201 (3 tín chỉ) mang tên Kiểm toán căn bản. Do đề không in mã học phần, KTKI1101 là đề cương tham chiếu rất phù hợp, không phải mã đã được xác nhận duy nhất. Không cần xác định chính xác mã để bắt đầu giải.

### 8.2. Phạm vi giữa kỳ và rubric

Tổng hợp mục 7, 8 của A1 (diễn giải, không phải sao chép đề cương):

| Bài | Phạm vi | Tuần | CLO |
|---|---|---|---|
| 1 | Bản chất, nhu cầu, phân loại, dịch vụ đảm bảo | 1 | 1.1 |
| 2 | Mục đích, khuôn khổ khái niệm, ngoại kiểm | 2 | 1.2 |
| 3 | Luật, phẩm chất nghề nghiệp, trách nhiệm pháp lý | 4 | 1.3 |
| 4 | Rủi ro, xét đoán, trọng yếu, bằng chứng, thử nghiệm | 4 | 1.4 |
| 5 | Quy trình, phân tích, lập kế hoạch | 6 | 1.5 |
| 6 | Thử nghiệm kiểm toán, trong đó có thử nghiệm cơ bản | 7 | 1.6 |

Tuần 3, 5, 8 là thảo luận; kiểm tra giữa kỳ tuần 9, trọng số 20% theo bảng đánh giá, CLO 1.1–1.6. Dòng tuần 9 của kế hoạch liệt kê CLO 1.1–1.5; ghi nhận khác biệt, không tự sửa đề cương. Phạm vi thực tế cả ba đề phù hợp Bài 1–6. Rubric 2/Phụ lục 2 cung cấp tiêu chí chung về giải thích lý thuyết, vận dụng nguyên tắc, nhận diện vấn đề và đề xuất giải pháp thuyết phục; không phải đáp án hay thang điểm từng ý của ba đề.

### 8.3. Học liệu bổ trợ đã tìm thấy

| ID | Nguồn | Tình trạng/giá trị |
|---|---|---|
| B1 | [Bài giảng số 4](https://www.studocu.vn/vn/document/dai-hoc-kinh-te-quoc-dan/kiem-toan-can-ban/bai-giang-4-nhung-khai-niem-co-ban-trong-kiem-toan/125812395) | Xem được phần preview, bao quát rủi ro, trọng yếu, bằng chứng, xét đoán; chưa xác thực tác giả/phiên bản |
| B2 | [Ghi chú bài giảng KTCB](https://www.studocu.vn/vn/document/dai-hoc-kinh-te-quoc-dan/kiem-toan-can-ban/ktcb-ghi-chu-bai-giang-ve-kiem-toan-can-ban/171987291) | Ghi chép sinh viên, hữu ích với nhu cầu và bản chất kiểm toán |
| B3 | [Bài giảng bản chất, chức năng, ý nghĩa kiểm toán](https://www.studocu.vn/vn/document/dai-hoc-kinh-te-quoc-dan/kiem-toan-can-ban/bai-giang-kiem-toan-can-ban-bai-1-ban-chat-chuc-nang-va-y-nghia-cua-kiem-toan-1340347/79252632) | Preview học liệu có mã TXKTKI03; phiên bản khác, chỉ bổ trợ |
| B4 | [Đề giữa kỳ tương tự 2024–2025](https://www.studocu.vn/vn/document/dai-hoc-kinh-te-quoc-dan/kiem-toan-can-ban/ktcb-de-kiem-tra-giua-ky-kiem-toan-can-ban/123486679) | Người học tải lên, trắc nghiệm, không trùng bộ đề |
| B5 | [Đề kiểm tra 2023](https://www.studocu.vn/vn/document/dai-hoc-kinh-te-quoc-dan/kiem-toan-can-ban/de-kiem-tra-kiem-toan-can-ban/87211681) | Có đúng/sai và tự luận; không trùng bộ đề |
| B6 | [Kho quiz NEU](https://eduquiz.vn/truong-dai-hoc/neu/mon-hoc/kiem-toan-can-ban) | Nguồn luyện tập không chính thức, chưa kiểm chứng đáp án |

Studocu gắn một số tài liệu mã KTKE1101, trong khi A1 xác định KTKE1101 là Nguyên lý kế toán, không dùng nhãn của Studocu để xác định mã môn. Không coi tài liệu tải lên là bài giảng được NEU phê duyệt. Chưa tìm thấy toàn văn hợp pháp của hai giáo trình đúng ấn bản, trọn bộ slide LMS, hay đáp án/hướng dẫn chấm đúng ba đề. Không sao chép sách hoặc slide có bản quyền vào repo public.

## 9. Danh mục nguồn chuẩn mực và pháp luật (dùng cho bối cảnh 2024–2025)

Chọn phiên bản có hiệu lực trong kỳ kế toán 2024 và tại thời điểm thực hiện kiểm toán 2025; ngày thi thực tế chưa rõ. Không áp dụng hồi tố sửa đổi ban hành sau kỳ liên quan. Khi giải chính thức kiểm tra lại điều khoản, hiệu lực và văn bản chuyển tiếp. Các ID N và V dùng trong ma trận phần 10.

| ID | Văn bản | URL |
|---|---|---|
| N1 | TT 70/2015/TT-BTC, chuẩn mực đạo đức (hiệu lực 01/01/2016) | [Công báo](https://congbao.chinhphu.vn/van-ban/thong-tu-so-70-2015-tt-btc-17345.htm); [toàn văn HTML](https://thuvienphapluat.vn/van-ban/ke-toan-kiem-toan/Thong-tu-70-2015-TT-BTC-Chuan-muc-dao-duc-nghe-nghiep-ke-toan-kiem-toan-290066.aspx) |
| N2 | Luật Kiểm toán độc lập 67/2011/QH12, sửa đổi 2015 và 56/2024/QH15 (sửa đổi 2024 có hiệu lực từ 01/01/2025) | [Lược đồ pháp lý](https://vbpl.moj.gov.vn/TW/pages/vbpq-luocdo.aspx?ItemID=26750&Keyword=); [17/VBHN-VPQH năm 2025](https://thuvienphapluat.vn/van-ban/Ke-toan-Kiem-toan/Van-ban-hop-nhat-17-VBHN-VPQH-2025-Luat-Kiem-toan-doc-lap-651009.aspx) |
| N3 | TT 214/2012/TT-BTC, hệ thống 37 VSA (hiệu lực 01/01/2014) | [Công báo](https://congbao.chinhphu.vn/van-ban/thong-tu-so-214-2012-tt-btc-2556.htm); [CSDL quốc gia](https://vbpl.moj.gov.vn/nganhangnhanuoc/Pages/vbpq-toanvan.aspx?ItemID=30478&Keyword=) |
| N4 | QĐ 149/2001/QĐ-BTC: VAS 02, 03, 14 | [CSDL quốc gia](https://vbpl.moj.gov.vn/botaichinh/Pages/vbpq-toanvan.aspx?ItemID=22028) (mở trực tiếp lỗi trong lượt này); [toàn văn HTML](https://m.thuvienphapluat.vn/van-ban/Ke-toan-Kiem-toan/Quyet-dinh-149-2001-QD-BTC-bon-04-chuan-muc-ke-toan-Viet-Nam-dot-1-Hang-ton-khoTai-san-co-dinh-huu-hinh-vo-hinh-Doanh-thu-nhap-khac-48964.aspx) |
| N5 | QĐ 12/2005/QĐ-BTC: VAS 23 | [Toàn văn HTML](https://thuvienphapluat.vn/van-ban/Ke-toan-Kiem-toan/Quyet-dinh-12-2005-QD-BTC-sau-06-chuan-muc-ke-toan-Viet-Nam-dot-4-52863.aspx) |

Nguồn đọc từng VSA: bản đăng lại của Khoa Kế toán – Kiểm toán, Trường ĐH Kinh tế – Luật (UEL), [danh mục](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa). Ưu tiên đối chiếu bản ban hành theo N3 nếu có khác biệt. Số đoạn dưới đây là chỉ dẫn tra cứu; không tuyên bố đã đọc toàn bộ mọi đoạn.

| Chuẩn mực | Đoạn cần tra | Link toàn văn |
|---|---|---|
| V200 | 11, 13, 14–17; A19–A27 (hoài nghi, xét đoán); A28–A44 (bằng chứng, rủi ro) | [VSA 200](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-200) |
| V210 | 3, 6–10: điều kiện và điều khoản hợp đồng | [VSA 210](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-210) |
| V240 | 12–14, 26–27, 32–33, 40–43: gian lận, doanh thu, trao đổi | [VSA 240](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-240) |
| V300 | 5–12: tham gia lập kế hoạch, hoạt động ban đầu, chiến lược, kế hoạch, cập nhật và hồ sơ | [VSA 300](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-300) |
| V315 | 5–6, 11–24, 25–31: thủ tục đánh giá rủi ro, đơn vị/môi trường, KSNB, đánh giá rủi ro | [VSA 315](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-315) |
| V320 | 2–6, 9–14, A12: trọng yếu và trọng yếu thực hiện | [VSA 320](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-320) |
| V330 | 4, 6–8, 18–23: loại thử nghiệm và phản ứng rủi ro | [VSA 330](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-330) |
| V450 | 5–11, 15, A16: tổng hợp sai sót, đề nghị điều chỉnh, định tính | [VSA 450](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-450) |
| V500 | 5–11, A8–A9, A31: chất lượng, số lượng, nguồn và dạng bằng chứng | [VSA 500](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-500) |
| V501 | 4–8, A9–A14: kiểm kê và thủ tục thay thế | [VSA 501](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-501) |
| V505 | 7, 8–12, 14–16: xác nhận, kiểm soát gửi/nhận, không phản hồi | [VSA 505](https://ktkt.uel.edu.vn/ArticleId/d973cd52-0bc5-4e67-b0d8-e2bf3bc70ecb/chuan-muc-kiem-toan-so-505) |
| V520 | 4–7: phân tích cơ bản và tổng thể cuối kỳ; xem thêm V315.6 cho phân tích khi lập kế hoạch | [VSA 520](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-520) |
| V560 | 5–9: sự kiện sau kỳ kế toán và thủ tục kiểm toán liên quan | [VSA 560](https://ktkt.uel.edu.vn/chuan-muc-kiem-toan-viet-nam-vsa/chuan-muc-kiem-toan-so-560) |

Điểm pháp lý cần lưu ý: N1 đoạn 100.5, 100.12–13 phân biệt nguyên tắc đạo đức và nguy cơ; 110 về tính chính trực, 120 về tính khách quan; 290.6–10 về độc lập và xử lý nguy cơ; 290.126–130 về gia đình; 290.178–191 về thuế, nhất là 290.184–187. N2 điều 19 (cá nhân), điều 30 khoản 1 (doanh nghiệp), điều 29 khoản 13–14 (nghĩa vụ từ chối), điều 13 (hành vi bị cấm). Không đánh đồng độc lập là một trong năm nguyên tắc đạo đức cơ bản được liệt kê tại N1.100.5; đây là yêu cầu bổ sung bắt buộc đối với dịch vụ kiểm toán/soát xét.

## 10. Ma trận nguồn theo từng ý của cả 3 đề

Các định hướng sau là ghi chú nghiên cứu, không phải lời giải hoàn chỉnh, không phải đáp án của trường. Phải tự giải, đối chiếu nguyên văn chuẩn mực và điểm số khi sản xuất bài làm.

| Đề/ý | Nội dung | Bài NEU (A1) | Nguồn tra cứu |
|---|---|---|---|
| 01/1a | Độc lập, khách quan khi có người thân ở vị trí kế toán trưởng | 3 | N1 100.5, 100.12, 120, 290.6–7, 290.126–130; N2 điều 19 |
| 01/1b | Biện pháp bảo vệ thích hợp | 3 | N1 290.127–129; N2 điều 19, 30 (phân biệt vai trò) |
| 01/2a | Chủ thể kiểm toán tài chính | 1 | A3 mục 3.2–3.3; A4 chương 1; N2 điều 5 |
| 01/2b | Vai trò xã hội của kiểm toán | 1–2 | A1 bài 1–2; A3 mục 2.2–2.3; A4 chương 1–2; V200.3 |
| 01/2c | Thử nghiệm cơ bản | 4, 6 | V330.4(a); V520; A1 bài 6 |
| 01/2d | Rủi ro kiểm soát | 4 | V200.13(n)(ii) |
| 01/3a | Xét đoán bằng chứng kiểm kê | 4, 6 | V200.15–17; V500.5–11; V501.4–5 |
| 01/3b | Chấp nhận có điều kiện, kiểm tra biến động 15 ngày | 4, 6 | V501.4–7, A9–A14; V500.11 |
| 01/4a | Công việc lập kế hoạch | 5 | V300.5–12; V315.5–6, 11–24; V320.10–11 |
| 01/4b | Mô hình phân phối vùng, hệ kế toán tập trung | 5 | V315.11, 12–24, 25–31; V300.7–9; V330.6–7 |
| 02/1a | Nguy cơ tự kiểm tra do tư vấn thuế | 3 | N1 100.12, 290.178–191, nhất là 290.185; N2 điều 30.1(b) |
| 02/1b | Đánh giá trước khi nhận khách hàng | 3, 5 | N1 210, 290.7–10, 290.184–187; N2 điều 29.13, 30.1(b); V210.6–10; V300.6 |
| 02/2a | Mô hình AR = IR × CR × DR | 4 | V200.13(c), (e), (n), A32–A44; A1 bài 4.1; A3 mục 5.2 |
| 02/2b | Nhu cầu xác minh thông tin độc lập | 1 | A1 bài 1.2; A3 mục 2.3; A4 chương 1; V200.3 |
| 02/2c | Độc lập về tư tưởng và hình thức | 3 | N1 290.6 |
| 02/2d | Số lượng và chất lượng bằng chứng | 4 | V500.5–7; V200.A28–A31 |
| 02/3a | Xác định có sai sót TSCĐ hay không; xét đoán | 4 | N4 VAS03 phần thanh lý/nhượng bán; N5 VAS23 đoạn 3, 6–9, 19–20 (tra lại số đoạn); V560.6–9; V200.16 |
| 02/3b | Trọng yếu và yêu cầu điều chỉnh nếu có sai sót | 4 | V320.2–6, 9–11; V450.5–11, A16 |
| 02/4a | Đánh giá rủi ro doanh thu cuối năm | 5 | V300.6–9; V315.5–6, 11, 25–31; V240.26–27; V320 |
| 02/4b | Ảnh hưởng đến nội dung, lịch trình, phạm vi | 5–6 | V330.6–7, 18–23; V240.26–27; N4 VAS14 đoạn 10 |
| 03/1a | Nguy cơ tư lợi, sức ép, chính trực | 3 | N1 100.5, 100.12, 110, 120, 290.7; V240 |
| 03/1b | Từ chối thao túng số liệu, báo cấp có thẩm quyền và xem xét tiếp tục hợp đồng | 3 | N1 110, 120, 290.7–10; N2 điều 13, 29.13–14; V240.40–43 |
| 03/2a | Thử nghiệm kiểm toán và thử nghiệm cơ bản | 4, 6 | V330.4(a)–(b); A1 bài 4.3 và bài 6 |
| 03/2b | Khuôn khổ khái niệm, tiên đề, mối liên hệ | 2 | A1 mục 3, bài 2.2; A4 chương 2; A3 mục 2.4 |
| 03/2c | Trọng yếu thực hiện thấp hơn trọng yếu tổng thể | 4 | V320.9–11, A12 |
| 03/2d | Rủi ro tiềm tàng, khả năng đánh giá | 4 | V200.13(n)(i), A38–A40; V315.25–31 |
| 03/3a | Tính thích hợp của hóa đơn photo, bảng kê | 4 | V500.5–11, A31; V200.15–17 |
| 03/3b | Xác nhận, hồ sơ gốc/điện tử, giao hàng, thu tiền sau kỳ | 4, 6 | V505.7–16; V500.6–11; V330.18–23; N4 VAS14.10 |
| 03/4a | Tìm hiểu hoạt động bán lẻ và hệ thống thông tin | 5 | V315.5–6, 11–24, 25–31; V300.7–9 |
| 03/4b | Nhiều điểm bán và khuyến mãi: thiết kế kế hoạch | 5–6 | V315.11, 18–24; V330.6–8, 18–23; V501.A3; V240.26–27; V320; N4 VAS14 |

## 11. Những điểm cần xử lý có điều kiện khi giải

1. Đề 01 câu 1: người thân chưa xác định cụ thể. N1.290.127 yêu cầu đưa ra khỏi nhóm nếu quan hệ gia đình trực tiếp và vị trí ảnh hưởng đáng kể đến sổ/BCTC. N1.290.129 xử lý quan hệ gia đình gần gũi theo đánh giá nguy cơ. N2 điều 19 quy định trường hợp cấm đối với KTV hành nghề. Biện pháp an toàn nhất trên dữ kiện đề là rút KTV khỏi nhóm, không mặc định chỉ đổi phần hành doanh thu là đủ. Không suy diễn phải từ chối cả hợp đồng trong mọi trường hợp.
2. Đề 01 câu 3: V501.5 yêu cầu kiểm tra biến động giữa ngày kiểm kê và ngày kết thúc kỳ. Có thể sử dụng biên bản như một phần bằng chứng, không chấp nhận làm căn cứ duy nhất khi còn chênh lệch chưa giải thích; kiểm tra chứng từ nhập/xuất, cut-off, đối chiếu ngược số lượng, kiểm kê/quan sát nếu phù hợp và xác định nguyên nhân chênh lệch.
3. Đề 02 câu 1: N1.290.184–187 trực tiếp nói tới tư vấn thuế. Tùy tính chất, ảnh hưởng tới BCTC, đơn vị có lợi ích công chúng hay không và khả năng bảo vệ độc lập; không mặc định mọi dịch vụ thuế đều bị cấm. Tách nhóm, soát xét độc lập nếu được phép; từ chối nếu thuộc trường hợp cấm hoặc không thể giảm nguy cơ.
4. Đề 02 câu 3: trước tiên xác định giao dịch bán thực sự thuộc 2024 hay 2025. Bán sau kỳ không tự động tạo sai sót cuối kỳ. VAS23 phân biệt sự kiện cung cấp bằng chứng về điều kiện đã tồn tại tại ngày kết thúc kỳ với điều kiện mới phát sinh. Nếu bán thực sự tháng 01/2025 và đủ điều kiện ghi nhận TSCĐ tại 31/12/2024 thì không xóa tài sản khỏi số dư 2024 chỉ vì giao dịch sau kỳ; xem xét thuyết minh nếu sự kiện không điều chỉnh trọng yếu. Nếu có sai sót thực tế, V450 yêu cầu tổng hợp trừ sai sót không đáng kể rõ ràng, trao đổi và yêu cầu điều chỉnh; không coi mọi sai sót dưới trọng yếu là tự động được bỏ qua. Đề không có số liệu giá trị xe, không tính ngưỡng giả định.
5. Đề 03 câu 2a: câu nói thử nghiệm kiểm toán bao gồm phân tích và chi tiết không khẳng định chỉ có hai loại. Hai thủ tục này thuộc thử nghiệm cơ bản theo V330.4(a); toàn bộ thử nghiệm còn có thử nghiệm kiểm soát. Định hướng đọc theo nghĩa bao hàm là đúng, giải thích phân loại để tránh nhập nhằng. Chưa có đáp án trường; đối chiếu bài giảng nếu tiếp cận được.
6. Đề 03 câu 2b: dùng cách tiếp cận tiên đề/khái niệm/chuẩn mực của A1 mục 3, bài 2.2 thay vì tự bịa danh sách cấu phần hoặc nhầm với khuôn khổ lập BCTC. Chưa có toàn văn chương 2 của A4 nên không khẳng định trích đúng định nghĩa từng chữ.
7. Đề 03 câu 2d: IR phản ánh tính dễ sai sót trước khi xét các kiểm soát; kiểm toán viên đánh giá IR chứ không trực tiếp làm giảm IR của đơn vị bằng thủ tục kiểm toán. Phân biệt với DR. Không biến nhận định thành khẳng định IR bất biến theo thời gian.
8. Đề 03 câu 3: hóa đơn photo không tự động vô giá trị; chất lượng phụ thuộc nguồn, khả năng kiểm tra tính xác thực và cơ sở dẫn liệu. Xác nhận bên ngoài có thể hỗ trợ nhưng không phải luôn bắt buộc cho mọi khoản; nếu không phản hồi, thực hiện thủ tục thay thế thích hợp, không xem im lặng là xác nhận. Không coi thu tiền sau kỳ là bằng chứng duy nhất về đúng kỳ ghi nhận doanh thu.
9. Câu 4 cả ba đề: phân biệt rủi ro có sai sót trọng yếu (đơn vị, giao dịch, cơ sở dẫn liệu) và rủi ro kiểm toán tổng thể; kết nối đặc điểm tình huống với thủ tục cụ thể. Doanh thu cuối năm tăng, mạng lưới nhiều điểm bán hoặc khuyến mãi chỉ là chỉ báo đánh giá rủi ro, không phải bằng chứng đã có gian lận.

## 12. Trạng thái sẵn sàng và phạm vi cô lập

- Đủ nguồn công khai để bắt đầu tự giải và kiểm chứng chuyên môn 30 ý/nhận định của ba đề; không cần trì hoãn vì thiếu danh tính người soạn hoặc mã môn chính xác.
- Có đề cương NEU (nội dung lập chỉ mục), rubric chung, bản xem trước giáo trình 2017, thư mục giáo trình 2021, tài liệu sinh viên, và nguồn pháp lý/chuẩn mực theo từng chủ đề. Không có toàn văn giáo trình đúng ấn bản, trọn bộ slide LMS hoặc đáp án chính thức của đúng ba đề; không cam kết khớp từng chữ hay tối đa điểm. Ưu tiên bổ sung nếu người dùng có quyền truy cập.
- Tài liệu này là bản đồ nguồn, không phải lời giải đã QA. Khi soạn lời giải phải đọc chính xác đoạn chuẩn mực tương ứng và xử lý dữ kiện thiếu theo điều kiện. Học liệu NEU dùng cho khái niệm, thuật ngữ và cách tiếp cận; pháp luật/chuẩn mực thời kỳ liên quan quyết định tính đúng chuyên môn; không dùng bài giải sinh viên để lấn át nguồn chính thức.
- Mọi ghi chú chuyên biệt KTCB giữ trong exams/ktcb/. Không cập nhật exam_processing_skill.md hay log chung cho riêng lượt nghiên cứu này. Không thay đổi các môn khác; ba DOCX gốc đã xuất hiện trong ktcb/ trong lúc nghiên cứu, chưa được Git theo dõi; không chỉnh sửa, di chuyển hoặc commit chúng trong lượt này và chưa tạo lời giải. Chỉ lưu đường dẫn và diễn giải, không đưa tài liệu có bản quyền nguyên bản vào repo.
