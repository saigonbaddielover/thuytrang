# Tài chính công - kiểm kê và số hóa nguồn 18/12/2026

7 đề NEU hệ từ xa, 90 phút, mỗi đề 4 câu (3+3+2+2 điểm). Giữ tên thư mục hiện có; c5/c6 là ca thi, không phải số câu. Di chuyển 14 file nguồn vào original/ giữ nguyên tên và SHA-256. Theo yêu cầu riêng, giữ de.md cạnh giai.md; đây là bản chép nguồn, chưa phải lời giải đã kiểm chứng.

| Thư mục | Ngày thi | Ca | PDF trang | Câu giải có sẵn |
|---|---|---:|---:|---|
| de_1_c5 | 03/10/2026 | 5 | 4 | 1-4 (PDF đặt C4 trước C3; giữ nguyên thứ tự nguồn) |
| de_3_c5_0310 | 03/10/2026 | 5 | 2 | 3-4 |
| de_3_c5_0410 | 04/10/2026 | 5 | 5 | 1-4 |
| de_3_c6_0310 | 03/10/2026 | 6 | 4 | 1-4 |
| de_4_c5 | 04/10/2026 | 5 | 5 | 1-4 |
| de_6_c5 | 03/10/2026 | 5 | 4 | 1-4 |
| de_6_c6 | 03/10/2026 | 6 | 5 | 1-4 |

Đã đọc 7 ảnh đề, trích text layer 29 trang PDF bằng pdftotext -layout; chuẩn hóa tiêu đề, giữ nguyên thứ tự câu, chưa chuẩn hóa toàn bộ công thức LaTeX hoặc đối chiếu trực quan từng trang PDF. Ảnh de_3_c5_0410 bị cắt mép trái một phần nhãn đầu câu, khôi phục nhãn theo cấu trúc. Bản chép dùng mẫu chung C3/C4, cần QA từng dấu câu trước khi dựng DOCX.

Phát hiện sơ bộ: de_3_c5_0310 thiếu C1/C2; de_6_c5 C3 ảnh ghi Qc = 130.000 - 8p nhưng PDF giải dùng 180.000 - 8p; C4 PDF ghi phép trừ 1.000 - 13.000 = 1.000. Giữ nguyên lỗi nguồn trong giai.md để kiểm chứng sau, chưa tự giải hoặc sửa đáp án.

## Hiệu chỉnh sau baseline 90da9a1

- de_1_c5: sắp xếp C3 trước C4, không đổi nội dung.
- de_3_c5_0310: bổ sung C1 (Đ, Đ, Đ, Đ, S, Đ) và C2 theo lý thuyết tài chính công; phân biệt phương thức tài trợ bội chi với biện pháp giảm bội chi. Chưa có giáo trình/thang chấm chính thức để đối chiếu hai câu mới.
- de_6_c5 C3: dùng Qc = 130.000 - 8p theo ảnh; kiểm chứng bằng Fraction: Q* = 90.000, p* = 5.000, DWL = 2.100.000.000 đồng. C4 sửa phép trừ thành 14.000 - 13.000 = 1.000 đồng/SP, giữ kết quả đúng.
- Chỉ xử lý các lỗi đã nêu; chưa QA toàn bộ 28 câu, chưa chuẩn hóa toàn bộ Markdown/LaTeX.

## Kiểm chứng độc lập 7 đề Tài chính công ngày 18/12/2026

### Phạm vi và căn cứ

Đã đọc 7 ảnh đề, xoay lại ảnh đề 3 ca 5 ngày 04/10, đối chiếu toàn bộ 7 bản `de.md`, xem 29 trang PDF lời giải nguồn, so lớp văn bản với 7 bản `giai.md` tại commit `768c05b` và tự kiểm 28 câu. Mỗi đề gồm 4 câu với cơ cấu 3 + 3 + 2 + 2 điểm, 90 phút. Mã đề 3 xuất hiện ở ba phiên bản và mã đề 6 ở hai phiên bản. Ngày và ca là một phần của định danh khi xuất bản. PDF lời giải nguồn của đề 3 ca 5 ngày 03/10 chỉ có Câu 3 và 4. Câu 1 và 2 trong Markdown là lời giải bổ sung ở commit `768c05b`.

Đề cương chính thức NHCO1107 xác nhận phạm vi học và liệt kê giáo trình của Bùi Tiến Hanh, Phạm Thị Hoàng Phương (2016), cùng bài giảng của Phan Hữu Nghị, Lê Hùng Sơn (2020). Đã đối chiếu các mục đọc được của bài giảng NEU năm 2020, gồm ngoại ứng và hàng hóa công cộng ở Chương 1, gánh nặng và hiệu quả thuế ở Chương 2, ngân sách và bội chi ở Chương 3 và 7. Toàn văn giáo trình chính năm 2016, học liệu riêng của lớp từ xa và đáp án hoặc thang chấm chính thức của bộ đề này chưa được xác minh. [Đề cương NEU](https://courses.neu.edu.vn/syllabus/K63/vi/NHCO1107), [thư mục bài giảng năm 2020](https://thuvien.utb.edu.vn/TraCuuTaiLieuSo2XemChiTiet.aspx?Id=318), [bản tra cứu bài giảng năm 2020](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng).

### Kết luận trước khi dựng bản phát hành

- Cả 14 câu định lượng có đáp số cuối đúng trong Markdown theo dữ kiện ảnh và mô hình của môn học. Cần sửa các dấu bằng dùng với số đã làm tròn ở Câu 3 của đề 3 ca 5 ngày 04/10 và đề 4 ca 5, cùng Câu 4 của đề 3 ca 5 ngày 04/10.
- Đề 3 ca 5 ngày 04/10 có đáp án sai ở Câu 1 ý 4 về thuế bảo vệ môi trường và thiếu đồ thị ở Câu 2 ý 2. Phần thực trạng nợ công ở Câu 2 ý 1 cần số liệu có mốc. Câu 1 ý 3 có chữ “có thể”, nên kết luận cần ghi rõ giả định về cách dùng số thu tăng thêm.
- Đề 4 ca 5 cần sửa giải thích thời điểm quyết toán ở Câu 1 ý 3, bổ sung ngoại lệ khi so đường Lorenz ở ý 4, hoàn thiện cơ cấu chi và dẫn chứng ở Câu 2 ý 1. Đề 6 ca 5 cần bổ sung tính linh hoạt và làm rõ hai chiều công bằng ở Câu 2 ý 2 theo mục 2.4 bài giảng.
- Dữ kiện và yêu cầu chuyên môn trong 7 bản chép đề đều khớp phần đọc được từ ảnh. Bản chép lược thông tin hành chính, gồm ngày, ca, thời lượng và địa điểm. Trước khi dựng DOCX, cần hiển thị định danh ngày và ca ở các đề trùng mã, đồng thời rà các dấu bất đẳng thức và công thức khi chuyển Markdown sang Word.

### Đề 1, ca 5 ngày 03/10 (`de_1_c5`)

- **Câu 1. Đ, Đ, Đ, Đ, Đ, Đ.** Ý 1 đủ hai tính chất của hàng hóa công cộng thuần túy. Ý 2 đúng trong biểu diễn chi phí với ngoại ứng tiêu cực cận biên dương. Ý 3 đúng trong mô hình cung cầu chuẩn với cầu thẳng đứng và cung phản ứng theo giá. Ý 4 nên diễn đạt thuế suất bình quân tăng khi chịu thuế suất biên cao hơn mức bình quân và có thể bằng nhau trong khoảng thuế tỷ lệ. Ý 5 đúng theo khái niệm, cần nêu phạm vi khi liên hệ Việt Nam: chi loại trả nợ gốc và thu loại các khoản vay. Ý 6 đúng theo cách dùng hệ số Gini chuẩn. [Bài giảng NEU, Chương 1, 2 và 7](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, khoản 1 Điều 4](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=2).
- **Câu 2.** Ý 1 giải thích đúng động cơ đi xe miễn phí và các phương án tài trợ, cung cấp trực tiếp hoặc đặt hàng. Có thể chốt mức cung hiệu quả khi tổng mức sẵn lòng trả cận biên bằng chi phí cận biên. Ý 2 phân biệt đúng thâm hụt trong kỳ với dư nợ tại một thời điểm và có liên hệ quản lý kỳ hạn, chi phí, giám sát vốn vay. Nên bổ sung quy tắc vay bù bội chi dùng cho đầu tư phát triển và một dẫn chứng có mốc. [Bài giảng NEU, mục hàng hóa công cộng thuần túy](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, Điều 7](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=5).
- **Câu 3.** Đúng cả a, b, c. Ngày thường 78.000 lượt dưới ngưỡng 84.000. Ngày cao điểm lưu lượng hiệu quả 86.400 lượt, phí 4.800 đồng/lượt, tổn thất khi miễn phí 3.456.000.000 đồng.
- **Câu 4.** Đúng giá, lượng, gánh nặng, tiền thuế và tổn thất. Nên thống nhất ký hiệu giá bên mua ở dòng hàm cung sau thuế. PDF nguồn đặt Câu 4 trước Câu 3, Markdown đã sắp lại và nội dung hai lời giải giữ đủ.

### Đề 3, ca 5 ngày 03/10 (`de_3_c5_0310`)

- **Câu 1. Đ, Đ, Đ, Đ, S, Đ.** Sáu kết luận bổ sung đều có căn cứ. Lời giải lần lượt dùng tính không thể loại trừ và đi xe miễn phí, lợi ích xã hội cao hơn với chi phí xã hội bằng chi phí tư nhân, phân bổ gánh nặng theo độ co giãn, công bằng ngang, nghĩa vụ trả nợ, và công cụ thuế/chi để phân phối lại. [Bài giảng NEU, Chương 1, 2 và 7](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [OpenStax về gánh nặng thuế](https://openstax.org/books/principles-economics-3e/pages/5-3-elasticity-and-pricing).
- **Câu 2.** Ý 1 đủ hai kênh thuế và chi. Các câu về lũy tiến, thuế gián thu và chi an sinh đã nói đúng cơ chế. Ý 2 đã đủ nguyên nhân, tài trợ và hệ quả. Việc phân biệt tăng thu/giảm chi với bù đắp phần thâm hụt còn lại khớp mục 7.2.3 bài giảng. Có thể nêu rõ bội chi cơ cấu và chu kỳ. Phát hành tiền thuộc phần lý thuyết, còn phần liên hệ Việt Nam nên ghi riêng các nguồn vay ở Điều 7. [Bài giảng NEU, mục 7.2](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, Điều 7](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=5).
- **Câu 3.** Đúng cả a, b, c. Ngày thường 86.000 lượt dưới ngưỡng 96.000. Ngày cao điểm lưu lượng hiệu quả 99.000 lượt, phí 6.000 đồng/lượt, tổn thất 5.400.000.000 đồng.
- **Câu 4.** Đúng cả hai ý. Dữ kiện riêng của phiên bản này là cung 70.000 + 6P, cầu 238.000 - 8P, thuế 1.400 đồng/SP. Kết quả 600/800 đồng/SP, số thu 192.080.000 đồng, tổn thất 3.360.000 đồng.

### Đề 3, ca 5 ngày 04/10 (`de_3_c5_0410`)

- **Câu 1. S, S, S có điều kiện, Đ, Đ theo mô hình lợi ích, S.** Ý 1 và 2 đúng như lời giải, vì ngoại ứng tích cực chưa nội hóa vẫn có thể làm sản lượng lệch mức tối ưu và tổng chi phí xã hội giảm không phải hệ quả tất yếu. Ý 3 dùng “có thể”: tăng thuế TNCN tự nó chưa cho biết vốn toàn nền kinh tế tăng hay giảm; cơ chế thu nhập khả dụng và động cơ tư nhân chỉ trả lời một phía. Nếu chốt Sai theo cách hỏi về công cụ trực tiếp, ghi giả định các yếu tố khác không đổi và nêu trường hợp số thu bổ sung được dùng cho đầu tư công. Ý 4 lời giải hiện đánh **Sai**, cần sửa thành **Đúng** theo điểm d khoản 2 Điều 36 của luật áp dụng tại ngày thi. Ngay cả Luật NSNN 2015 cũng xếp thuế bảo vệ môi trường vào nhóm phân chia, với ngoại lệ phần thu từ nhập khẩu. Ý 5 đúng theo cách NEU biểu diễn tại những mức có lợi ích ngoại ứng biên dương, MSB = MPB + MEB. Ý 6 đúng khi giải thích vay trong nước có xu hướng làm lãi suất tăng trong mô hình vốn vay nếu các yếu tố khác giữ nguyên. [Luật NSNN 2025, Điều 36](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=27), [Luật NSNN 2015, Điều 35](https://congbao.chinhphu.vn/tai-ve-van-ban-so-83-2015-qh13-15368-10371?format=pdf#page=23), [Bài giảng NEU, Chương 1 và 7](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [GAO về tiết kiệm quốc gia](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-01-591SP/html/GAOREPORTS-GAO-01-591SP.htm).
- **Câu 2 ý 1.** Ba thành phần nợ công và nhóm nguyên nhân có căn cứ. Nên nêu ngay định nghĩa theo phạm vi pháp luật Việt Nam để bao gồm nợ được Chính phủ bảo lãnh. Phân biệt nghĩa vụ trả nợ, dư nợ danh nghĩa và tỷ lệ dư nợ/GDP khi nói đến lãi suất, tỷ giá, tăng trưởng. Đoạn thực trạng đang chung chung. Có thể dùng Bộ Tài chính công bố nợ công/GDP năm 2025 ở mức khoảng 35–36%, dưới trần 60%, và nghĩa vụ trả nợ trực tiếp của Chính phủ khoảng 19–20% thu NSNN trong báo cáo đó. Gắn năm và nguồn với tỷ lệ. [Văn bản hợp nhất Luật Quản lý nợ công, Điều 1](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/59-vbhn-vpqh.pdf#page=2), [Báo cáo tổng kết Bộ Tài chính năm 2025](https://mof.gov.vn/cong-nghe-thong-tin-va-chuyen-doi-so/tai-lieu-tai-ve/bao-cao-tong-ket-co-quan-bo-tai-chinh-nam-2025).
- **Câu 2 ý 2. Thiếu phần bắt buộc.** Đề yêu cầu phân tích bằng đồ thị. Cả PDF nguồn lẫn Markdown chỉ có diễn giải. Cần hai đồ thị có trục Q và chi phí/lợi ích biên. Với ngoại ứng tiêu cực trong sản xuất, vẽ MSC ở trên MPC, cùng đường lợi ích MB, đánh dấu Q* tại MB = MSC và Qm tại MB = MPC, tô vùng giữa MSC và MB từ Q* đến Qm. Với ngoại ứng tích cực về lợi ích, vẽ MSB trên MPB, cùng đường MC, đánh dấu Qm tại MPB = MC và Q* tại MSB = MC, tô vùng giữa MSB và MC từ Qm đến Q*. Kết luận áp dụng cho cân bằng tư nhân khi ngoại ứng chưa được nội hóa. [Bài giảng NEU, mục ngoại ứng](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [OpenStax về ngoại ứng tích cực](https://openstax.org/books/principles-microeconomics-3e/pages/13-1-investments-in-innovation).
- **Câu 3.** Ngày thường cần thu phí do 75.000 > 55.000. Ý a chỉ hỏi có thu hay không và lý do. Nếu tính thêm, phí tối ưu ngày thường là 50.000/21 ≈ 2.380,95 đồng/lượt. Ngày cao điểm Q* = 1.235.000/21 và p* = 200.000/21, khoảng 9.523,81 đồng/lượt. Tổn thất 160.000.000.000/21 ≈ 7.619.047.619 đồng đúng. Dòng dùng Q* đã làm tròn thành 58.809,52 cho 7.619.048.000 đồng, nên dùng phân số ở dòng thế số và làm tròn ở cuối.
- **Câu 4.** Đáp số cuối đúng, có lỗi ghi phép bằng từ giá đã làm tròn. Giá trước thuế, giá người mua trả và giá bán thực nhận lần lượt là 40.000/3, 41.500/3 và 37.000/3 đồng/SP. Lượng sau thuế đúng là 388.000/3. Giá trị 1.500 × 129.333,33 bằng 193.999.995, trong khi tích theo phân số bằng đúng 194.000.000 đồng. Cần dùng giá trị chính xác trong chuỗi tính, thêm nhãn a và chuẩn hóa dấu bằng ở dòng tổn thất.

### Đề 3, ca 6 ngày 03/10 (`de_3_c6_0310`)

- **Câu 1. Đ, Đ, Đ, Đ, Đ, Đ.** Ý 1 là thuế lũy tiến và thuế bình quân, ý 2 và 5 là gánh nặng kinh tế theo độ co giãn, ý 3 là vay bù bội chi có thể làm tăng dư nợ, ý 4 cần ghi rõ thành phần chi phí ngoại ứng là cận biên, ý 6 đúng về đi xe miễn phí. [Bài giảng NEU, Chương 1, 2 và 7](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng).
- **Câu 2.** Ý 1 đúng với ngoại ứng tích cực đơn lẻ khi MPC = MSC. Ý 2 nêu đủ các rào cản gia nhập, cơ chế MR = MC của độc quyền một giá, chuẩn P = MC và tổn thất từ lượng giao dịch bị mất. Biện pháp thuế viết quá chung. Thuế đơn vị làm tăng chi phí biên có thể giảm sản lượng thêm. Thuế lợi nhuận thuần có thể điều tiết lợi nhuận trong mô hình đơn giản. Với độc quyền tự nhiên, nên nêu khả năng P = MC không bù chi phí và nguyên tắc giá điều tiết phù hợp. [Bài giảng NEU, Chương 1 về độc quyền](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng).
- **Câu 3.** Đúng cả a, b, c. Ngày thường 74.000 lượt dưới ngưỡng 80.000. Cao điểm Q* = 82.000, phí 5.000 đồng/lượt, tổn thất 3.250.000.000 đồng.
- **Câu 4.** Kết quả đúng. Dòng cân bằng sau thuế viết Pc ở vế cầu và P ở vế cung. Hai ký hiệu đang chỉ cùng giá người mua trả, cần thống nhất.

### Đề 4, ca 5 ngày 04/10 (`de_4_c5`)

- **Câu 1. Đ, S, Đ, S, Đ, S.** Ý 1 đúng nhưng nên nêu phần GTGT sau loại số hoàn thuế chia 70% trung ương, 30% địa phương theo Điều 36. Ý 2 đúng do có thể loại trừ người không đăng ký, có thể gọi là hàng hóa câu lạc bộ khi không có tắc nghẽn. Ý 3 đúng về ngày 01/01–31/12, nhưng phần diễn giải đặt cả lập và quyết toán trong cùng năm ngân sách là sai. Dự toán được chuẩn bị trước, quyết toán lập sau khi kết thúc năm. Ý 4 đúng khi bác câu “không thể”. Nếu hai đường Lorenz cắt nhau, không có thứ hạng theo ưu thế Lorenz. Ý 5 đúng theo thước đo Gini với dữ liệu có thể so sánh. Ý 6 đúng khi bác “100%”. TNDN thông thường là khoản phân chia, có ngoại lệ dầu khí và thuế bổ sung chống xói mòn cơ sở thuế toàn cầu. [Luật NSNN, Điều 14, 36 và 66](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf), [IMF về Lorenz và Gini](https://www.elibrary.imf.org/display/book/9781557754905/Ch02.xml).
- **Câu 2.** Ý 1 cần bổ sung chi dự trữ quốc gia, chi viện trợ và khoản chi khác theo khoản 2 Điều 5. Tách dự phòng ngân sách và bổ sung quỹ dự trữ tài chính khi diễn giải các khoản bố trí dự toán. Phần thực trạng cần dẫn chứng định lượng có mốc. Dự toán cả năm 2026 cho chi thường xuyên khoảng 57,3% và đầu tư phát triển 35,5% tổng chi. Báo cáo đến 15/09/2026 cho thấy tiến độ hai nhóm lần lượt là 60,0% và 48,2% dự toán. Phân biệt số dự toán với thực hiện. Ý 2 có ví dụ ô nhiễm đúng và đủ hướng sai lệch, nên giới hạn kết luận ở cân bằng thị trường khi ngoại ứng chưa nội hóa. Đề này không yêu cầu đồ thị. [Luật NSNN, Điều 5](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=4), [Dự toán NSNN 2026](https://mof.gov.vn/tin-tuc-tai-chinh/tin-tuc-su-kien-8/bo-tai-chinh-cong-khai-bao-cao-danh-cho-cong-dan-ve-du-toan-nsnn-nam-2026), [Thực hiện NSNN đến 15/09/2026](https://mof.gov.vn/tin-tuc-tai-chinh/tin-tuc-su-kien-8/tinh-hinh-thuc-hien-nsnn-15-ngay-dau-thang-9-nam-2026).
- **Câu 3.** Ngày thường cần thu phí do 85.000 > 65.000, với mức tối ưu bổ sung nếu cần là 36.000/19 ≈ 1.894,74 đồng/lượt. Cao điểm, Q* = 1.315.000/19, p* = 144.000/19 ≈ 7.578,95. Tổn thất 103.680.000.000/19 ≈ 5.456.842.105 đồng đúng. Dòng thế Q* đã làm tròn thành 69.210,53 cho 5.456.841.840 đồng. Dùng phân số và làm tròn ở dòng cuối.
- **Câu 4.** Đúng cả hai ý. Gánh nặng mỗi bên 400 đồng/SP với hai đường có cùng độ dốc theo giá tại cân bằng ban đầu. Thu 78.400.000 đồng và tổn thất 800.000 đồng. Thêm nhãn a cho nhất quán với đề.

### Đề 6, ca 5 ngày 03/10 (`de_6_c5`)

- **Câu 1. Đ, Đ, Đ, Đ, Đ, Đ.** Lập luận về đi xe miễn phí, trợ cấp, độ co giãn và thuế suất biên phù hợp. Ý 5 đúng vì lập quyết toán sau khi khóa sổ. Ý 6 đúng với chi được tính vào bội chi và thu giữ nguyên, nên ghi rõ cách đo ở Việt Nam nếu nêu định nghĩa. [Bài giảng NEU, Chương 1 và 2](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, Điều 4 và 66](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf).
- **Câu 2.** Ý 1 đúng với ngoại ứng tích cực dạng lợi ích, nên nêu giả định MPC = MSC. Ý 2 đúng các ý hiệu quả, công bằng ở mức khái quát, đơn giản/quản lý, minh bạch và cơ chế đánh đổi. Để đủ các tiêu chí mục 2.4 bài giảng, bổ sung tính linh hoạt trước thay đổi kinh tế, công bằng ngang và dọc, chi phí tuân thủ, và gắn minh bạch với trách nhiệm giải trình. [Bài giảng NEU, mục 2.4](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng).
- **Câu 3.** Ảnh ghi Qc = 130.000 - 8p, còn PDF giải nguồn dùng 180.000 - 8p và ra phí khoảng 10.952 đồng/lượt. Markdown đã lấy đúng dữ kiện. Ngày thường 76.000 lượt dưới ngưỡng 88.000. Cao điểm Q* = 90.000, p* = 5.000 đồng/lượt, tổn thất 2.100.000.000 đồng.
- **Câu 4.** PDF nguồn có phép trừ sai ở gánh nặng nhà sản xuất. Markdown đã sửa thành 14.000 - 13.000 = 1.000 đồng/SP. Các phần còn lại đúng.

### Đề 6, ca 6 ngày 03/10 (`de_6_c6`)

- **Câu 1. Đ, Đ, Đ, Đ, S, Đ.** Ý 1 đúng về khả năng tăng nghĩa vụ trả nợ, ý 2 đúng về hai nhóm chi, ý 3 đúng về mục đích thuế Pigou, ý 4 đúng về nguy cơ cung dưới mức hiệu quả, ý 5 bác đúng mức tác động đồng nhất của thuế gián thu, ý 6 đúng về thuế suất từng bậc. Thuế Pigou lý tưởng bằng chi phí ngoại ứng biên tại Q*. [Bài giảng NEU, Chương 1 và 2](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, Điều 5](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=4).
- **Câu 2.** Ý 1 đủ cơ chế sản xuất quá mức và các nhóm biện pháp. Nên viết MSC = MPC + MEC theo đơn vị cận biên, nêu mức Pigou ở Q* và làm rõ MB chung trong ví dụ ô nhiễm sản xuất. Ý 2 có các nhóm thu và các yếu tố bền vững. Nên ghi viện trợ không hoàn lại và khoản vay ở mục tài trợ riêng. Nếu thêm ví dụ Việt Nam, gắn tỷ trọng và thời kỳ để làm rõ vai trò cơ sở thu ổn định so với thu một lần. [Bài giảng NEU, Chương 1 và 4](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [Luật NSNN, Điều 5](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/89-vbhn-vpqh.pdf#page=4).
- **Câu 3.** Đúng cả a, b, c. Cùng dữ kiện Câu 3 của đề 3 ca 5 ngày 03/10, nên Q* = 99.000 lượt, phí 6.000 đồng/lượt và tổn thất 5.400.000.000 đồng đều trùng.
- **Câu 4.** Đúng cả hai ý. Cùng dữ kiện Câu 4 của đề 1 ca 5, nên số thu, gánh nặng và tổn thất đều trùng.

### Đối chiếu độc lập phần định lượng

Với Câu 3, lấy A là lưu lượng tại phí 0, b là hệ số của p trong hàm cầu, K là ngưỡng tắc nghẽn và k là hệ số MC. Giải giao điểm MB = MC với MB = (A - Q)/b và MC = k nhân phần dương của Q - K. Khi A ≤ K, Q* = A và phí tối ưu bằng 0. Khi A > K, Q* = (A + bkK)/(1 + bk), p* = k(Q* - K). Kiểm chéo bằng hiệu hai giá trị hàm phúc lợi W(Q) = (AQ - Q²/2)/b - k·max(0,Q - K)²/2, tính tại Q* và A. Tam giác tổn thất có đáy A - Q*, chiều cao MC(A) vì MB(A) = 0. Bản tra cứu bài giảng ký hiệu Q₀ cho ngưỡng ở đoạn trước công thức tam giác, nên khi dùng công thức cần phân biệt ngưỡng K và giao điểm hiệu quả Q*. Cả 7 PDF nguồn đều dùng đáy theo giao điểm hiệu quả. Hai đề có tắc nghẽn ngày thường vẫn có Q* lớn hơn K khi áp phí tối ưu. [Bài giảng NEU, mục hàng hóa công cộng có tính giới hạn](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [World Bank về phúc lợi khi thu phí tắc nghẽn](https://documents1.worldbank.org/curated/en/547051523985957209/pdf/WPS8410.pdf#page=57).

| Đề | Qt khi miễn phí / ngưỡng | Thu phí ngày thường | Q* cao điểm | Phí cao điểm (đ/lượt) | Tổn thất khi miễn phí cao điểm (đ) |
|---|---:|---|---:|---:|---:|
| 1 ca 5 | 78.000 / 84.000 | Không | 86.400 | 4.800 | 3.456.000.000 |
| 3 ca 5 ngày 03/10 | 86.000 / 96.000 | Không | 99.000 | 6.000 | 5.400.000.000 |
| 3 ca 5 ngày 04/10 | 75.000 / 55.000 | Có | 58.809,523810 | 9.523,809524 | 7.619.047.619,047619 |
| 3 ca 6 | 74.000 / 80.000 | Không | 82.000 | 5.000 | 3.250.000.000 |
| 4 ca 5 | 85.000 / 65.000 | Có | 69.210,526316 | 7.578,947368 | 5.456.842.105,263158 |
| 6 ca 5 | 76.000 / 88.000 | Không | 90.000 | 5.000 | 2.100.000.000 |
| 6 ca 6 | 86.000 / 96.000 | Không | 99.000 | 6.000 | 5.400.000.000 |

Với Câu 4, đặt cầu Q = a - bP và cung Q = c + dP. Trước thuế P₀ = (a - c)/(b + d). Thuế đơn vị t tạo chênh giá Pm - Pb = t, trong đó Pm là giá người mua trả và Pb là giá người bán nhận. Giải lại bằng gánh nặng người mua d·t/(b + d) và người bán b·t/(b + d). Thế ngược vào cả cung và cầu. Kiểm số thu tQ₁ và đối chiếu tổn thất t(Q₀ - Q₁)/2 với tích phân phần chênh cầu ngược và cung ngược giữa Q₁ và Q₀. Các dấu phân cách trong bảng theo cách viết tiếng Việt. [Bài giảng NEU, mục 2.3–2.4](https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng), [OpenStax về phân bổ thuế](https://openstax.org/books/principles-economics-3e/pages/5-3-elasticity-and-pricing).

| Đề | P₀ / Q₀ | Pm / Pb | Q₁ | Mua / bán (đ/SP) | Thuế thu (đ) | Tổn thất (đ) |
|---|---|---|---:|---:|---:|---:|
| 1 ca 5 | 12.000 / 138.000 | 12.400 / 11.400 | 135.600 | 400 / 600 | 135.600.000 | 1.200.000 |
| 3 ca 5 ngày 03/10 | 12.000 / 142.000 | 12.600 / 11.200 | 137.200 | 600 / 800 | 192.080.000 | 3.360.000 |
| 3 ca 5 ngày 04/10 | 40.000/3 / 400.000/3 | 41.500/3 / 37.000/3 | 388.000/3 | 500 / 1.000 | 194.000.000 | 3.000.000 |
| 3 ca 6 | 14.000 / 160.000 | 14.500 / 13.000 | 155.000 | 500 / 1.000 | 232.500.000 | 3.750.000 |
| 4 ca 5 | 10.000 / 100.000 | 10.400 / 9.600 | 98.000 | 400 / 400 | 78.400.000 | 800.000 |
| 6 ca 5 | 14.000 / 160.000 | 14.500 / 13.000 | 155.000 | 500 / 1.000 | 232.500.000 | 3.750.000 |
| 6 ca 6 | 12.000 / 138.000 | 12.400 / 11.400 | 135.600 | 400 / 600 | 135.600.000 | 1.200.000 |

### Kiểm tra trình bày trước khi dựng DOCX

- Cả bảy lời giải có đủ Câu 1–4 đúng thứ tự. Các đoạn còn ngắt theo dòng PDF, có chỗ xuống đoạn giữa câu. Tiêu đề đầu file và cách phân cấp ý a, b, c chưa đều. Câu 4 thiếu nhãn a ở hai bản ngày 04/10. Chuẩn hóa các cụm này để tránh vỡ nội dung khi trình bày trong Word.
- Pandoc đọc được 8 công thức dạng math, đều ở Câu 3 đề 6 ca 5. Công thức ở sáu lời giải còn lại và Câu 4 đề 6 ca 5 đang ở dạng chữ. Khi dựng, chuyển các phương trình và phân số sang display math để xuất OMML, giữ nguyên dữ kiện và trật tự lập luận.
- Câu 2 đề 4 có tám dấu đầu dòng dán từ PDF kèm khoảng trắng vô hình U+200B. Đổi thành danh sách native khi dựng. Một số lời giải còn dấu ngoặc cong, dấu gạch dài hoặc dấu ba chấm Unicode. Dùng dấu câu theo `document_style.md`, giữ ngoại lệ cho ký hiệu toán học.
- Khi dựng đề, giữ điểm và câu hỏi từ ảnh. Chuẩn hóa trình bày của các dòng phương trình đề, đối chiếu lại kiểu dấu thập phân `2.5` ở đề 3 ca 6 và đề 6 ca 5 với ảnh. Ảnh đề 3 ca 5 ngày 04/10 bị cắt một phần mép trái, phần nhãn suy ra từ bố cục đã ghi trong kiểm kê. Cả hai bản đề số 3 ca 5 cần ngày trong tiêu đề phát hành để phân biệt.
- Kết quả lượt này là audit nguồn và Markdown. Repo TCC đang ở giai đoạn trước khi dựng DOCX và PDF tổng hợp.

## Áp dụng các hiệu chỉnh sau audit ngày 18/12/2026

- Đã cập nhật bảy lời giải Markdown. Đề 3 ca 5 ngày 04/10 đổi Câu 1 ý 4 thành Đúng theo điểm d khoản 2 Điều 36 Luật NSNN 2025, nêu giả định ở nhận định về thuế TNCN và bổ sung số liệu nợ công năm 2025 cùng hai đồ thị ngoại ứng có vùng tổn thất phúc lợi ở Câu 2.
- Đề 4 ca 5 làm rõ khoản thu phân chia, thời điểm quyết toán, giới hạn so sánh Lorenz và cơ cấu chi. Dẫn chứng ngân sách 2026 phân biệt số dự toán với thực hiện đến 15/09. Đề 6 ca 5 bổ sung tính linh hoạt, công bằng ngang và dọc, chi phí tuân thủ và trách nhiệm giải trình trong lời giải về hệ thống thuế.
- Đã đối chiếu lại 14 câu định lượng theo dữ kiện ảnh và kết quả tính độc lập ở trên. Các phép thế số giữ giá trị chính xác đến bước cuối. Đã thống nhất ký hiệu, nhãn ý, cách trình bày và công thức. Phần đề thêm ngày và ca trong tiêu đề, chuyển hai phương trình cung cầu của Câu 4 ở mỗi đề sang công thức chỉnh sửa được, giữ dữ kiện và nguyên văn câu hỏi. Hai ảnh đề 3 ca 6 và đề 6 ca 5 ngày 03/10 ghi hệ số 2.5 trong Câu 3.
- Đã dựng thử DOCX và kiểm tra PDF trên Mares cho cả bảy đề và lời giải. Có 14 phương trình OMML trong phần đề và 113 trong lời giải. Hai đồ thị SVG tự vẽ hiển thị đủ nhãn, giao điểm và vùng tổn thất trong bản PDF thử. Với đề 3 ca 5 ngày 04/10, dựng phần lời giải trực tiếp bằng Pandoc với thư mục tài nguyên chứa hai SVG rồi chạy bộ chuẩn hóa DOCX của repo. Script ghép Markdown hiện từ chối tham chiếu hình, nên bản thử dùng đường dựng này. Chưa xuất bản PDF tổng hợp.

### Nâng cấp pipeline sau audit

- Linux/Mares đã hỗ trợ tham chiếu đồ thị SVG/PNG/JPEG trong cả append_solution và build_exam_docx; SVG có PNG dự phòng qua librsvg2-bin. Không cần dựng riêng đề 3 ca 5 ngày 04/10 nữa.
- Dựng thử cả 7 bộ bằng pipeline chung: 127 OMML, 2 drawing, ZIP hợp lệ. Render riêng đề có đồ thị ở 150 DPI: trang đề giữ nguyên pixel, hai đồ thị hiển thị đủ trên trang 3. Regression suite 6/6 đạt, gồm kiểm tra ghép hình khi đề đã có hình.
- Chưa phát hành DOCX/PDF tổng hợp; Windows native chưa hỗ trợ cú pháp đồ thị. Không sửa nội dung lời giải đã chốt trong lượt nâng cấp code.

## Final content audit 19/12/2026 (baseline f0ad10c)

- Đọc lại trực quan cả 7 ảnh đề, đối chiếu 28 câu, điểm, dữ kiện, ca/ngày và ghi chú. Xác nhận riêng Qc = 130.000 - 8p ở đề 6 ca 5; không đổi dữ kiện định lượng. Khôi phục dấu chấm sau hàm cầu ngày thường và sau "Khi có tắc nghẽn" ở đề 1, đề 3 ca 5 ngày 03/10, đề 3 ca 6 và đề 6 ca 6 theo ảnh (giữ cả dấu câu bất thường của nguồn). Đề 1 có dấu chấm cuối ghi chú. Mép trái ảnh đề 3 ca 5 ngày 04/10 vẫn bị cắt, nhãn đầu suy ra theo cấu trúc; không có ảnh khác để xác nhận.
- C1.4 đề 3 ngày 04/10: mục 6.2.4 Bài giảng TCC NEU 2020, trang in khoảng 235-236, xác nhận thuế BVMT thuộc khoản thu phân chia, ngoại trừ phần trung ương hưởng 100% theo chế độ cũ. Bổ sung căn cứ giáo trình vào lời giải, giữ Đúng; không chỉ dựa vào luật mới. https://www.scribd.com/document/953823411/Gia-o-tri-nh-Ta-i-Chi-nh-Co-ng (đoạn phân cấp thu).
- C1.3 cùng đề: tra cụm "quy mô vốn" trong bài giảng NEU, mục 5.3.1 nói về đầu tư phát triển làm tăng vốn, không tìm được đáp án trực tiếp cho nhận định tăng thuế TNCN. Giữ đáp án Sai có điều kiện và ngoại lệ đầu tư công của baseline, không tự khẳng định thang chấm. Thiếu giáo trình chính 2016 và đáp án chính thức.
- Nợ công: báo cáo tổng kết cơ quan Bộ Tài chính năm 2025 xác nhận 35-36% GDP, nghĩa vụ trả nợ/thu 19-20%, trần tương ứng 60% và 25%. Bổ sung mốc cuối 2024 34,01% GDP từ Bản tin nợ công để có so sánh. Nguồn https://mof.gov.vn/cong-nghe-thong-tin-va-chuyen-doi-so/tai-lieu-tai-ve/bao-cao-tong-ket-co-quan-bo-tai-chinh-nam-2025 và https://mof.gov.vn/api/mediafile/media-article/4314cce8-7e96-40d7-8b77-f58e1316e384/ef264638-077f-4e03-986e-1db3262b41e2.pdf#page=17 .
- Chi NSNN: báo cáo Bộ Tài chính ngày 22/09/2026 xác nhận dự toán tổng chi 3.159.106 tỷ, thường xuyên 1.808.996 tỷ, đầu tư 1.120.227 tỷ (57,3% và 35,5%); thực hiện đến 15/09 lần lượt 1.085.000 và 540.125 tỷ (60,0% và 48,2%). Giữ lời giải. https://mof.gov.vn/tin-tuc-tai-chinh/tin-tuc-su-kien-8/tinh-hinh-thuc-hien-nsnn-15-ngay-dau-thang-9-nam-2026 .
- Không đổi đáp số 14 câu định lượng đã kiểm độc lập ở baseline. Không phát hành DOCX/PDF trong lượt audit.
