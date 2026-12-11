# Quy trình kiểm tra ảnh đề thi và lời giải

## Quy tắc áp dụng cho mọi đề

- **Đề thi đã in là bất biến.** Đọc và đối chiếu theo nguyên văn. Không sửa đề, không góp ý sửa đề. Nếu dữ kiện hoặc cách diễn đạt có nhiều cách hiểu, xử lý trong lời giải bằng giả định có căn cứ hoặc hướng dẫn chấm phù hợp.
- **Dùng lời giải đã soạn làm bản gốc.** Khi cần sửa, chỉnh trực tiếp phần sai hoặc bổ sung phần thiếu theo đúng định dạng sẵn có của lời giải đó. Giữ thứ tự câu và nghiệp vụ, cách đánh số, bố cục, cách xuống dòng và cách trình bày công thức, bảng biểu, định khoản Nợ/Có. Giữ nguyên những đoạn đã đúng. Với mẫu `ktc/de_9212_1`, giữ mục `Câu`, nhãn `NV`, các ý `a)`, `b)` và các dòng Nợ/Có theo mẫu tác giả đã dùng.

## Phạm vi hiện tại

Thư mục `D:\workspace\thuytrang` có 8 đề, gồm 5 đề trong `ktc` và 3 đề trong `ttck`. Đã đọc và đối chiếu nội dung đề mẫu `ktc/de_9212_1`. Bảy đề sau mới được kiểm kê tệp.

| Thư mục | Ảnh đề tìm thấy | Tệp lời giải tìm thấy |
| --- | --- | --- |
| `ktc/de_9212_1` | `1.jpg`, `2.jpg` | `giai.md` |
| `ktc/de_9212_2` | `1.jpg`, `2.jpg` | `giai.md` |
| `ktc/de_10046_1` | `1.jpg` | `giai.md` |
| `ktc/de_10046_3` | `1.jpg` | `giai.md`, `giai_3_4.jpg` |
| `ktc/de_10046_4` | `1.jpg` | `giai.md`, `giai_3_4.jpg` |
| `ttck/de_3` | `1.jpg`, `2.jpg` | `giai.md`, `sheet_giai_8.jpg` |
| `ttck/de_4` | `1.jpg`, `2.jpg` | `giai.md`, `shee_giai_7.jpg`, `sheet_giai_8.jpg` |
| `ttck/de_6` | `1.jpg`, `2.jpg` | `giai.md`, `sheet_giai_8.jpg` |

## Các bước cho từng đề

1. Liệt kê tệp trong thư mục đề bằng `rg --files` hoặc `Get-ChildItem -LiteralPath`. Xem `1.jpg`, `2.jpg` theo thứ tự trang. Xác nhận qua tiêu đề, số câu và chỗ nối trang. Nếu chỉ có `1.jpg`, kiểm tra ảnh đã đến hết phần yêu cầu cuối cùng chưa rồi mới kết luận đủ hay thiếu trang.
2. Mở trực tiếp từng JPG và đọc Markdown bằng `Get-Content -Raw -Encoding UTF8 -LiteralPath <đường-dẫn>`. Phóng to vùng bảng, số liệu nhỏ hoặc chữ nghiêng khi cần. Nếu dùng OCR, đối chiếu kết quả với ảnh, ưu tiên dấu âm, dấu thập phân, phần trăm, đơn vị và số hiệu tài khoản. Ghi vị trí cụ thể của chi tiết chưa đọc chắc.
3. Lập danh sách câu và ý theo thứ tự đề, kèm trang, dữ kiện, đơn vị và yêu cầu. Ghép từng mục với dòng trong `giai.md` và vùng tương ứng trong ảnh lời giải. Với ảnh bảng tính, đọc cả nhãn hàng/cột, đầu vào, kết quả trung gian và kết quả cuối. Ghi nhận câu thiếu hoặc hai nguồn lời giải mâu thuẫn.
4. Tự giải từ dữ kiện của đề rồi so với lời giải. Với trắc nghiệm, xét mọi lựa chọn và kiểm tra câu có đúng một đáp án hay không. Với Kế toán công, kiểm tra thời điểm, nguồn kinh phí, thuế, tài khoản Nợ/Có, bút toán ngoài bảng, lô FIFO, hao mòn và kết chuyển. Với `ttck`, kiểm tra mốc thời gian, kỳ tính lãi, quy đổi lãi suất, đơn vị giá, quy tắc làm tròn và số liệu giữa các bảng.
5. Dùng chế độ kế toán hoặc quy ước ghi trên đề. Khi phải tra cứu, ghi văn bản, phụ lục hoặc điều khoản làm căn cứ. Nếu một nghiệp vụ có nhiều cách hiểu do đề thiếu dữ kiện, ghi cách hiểu dùng để tính, phương án tương ứng và điều kiện chọn phương án đó.
6. Tính lại tổng bằng máy tính hoặc mã ngắn. So Nợ/Có trong từng bút toán và tính lại các câu sau chịu ảnh hưởng từ số sửa ở câu trước. Với FIFO, kiểm lại cả số lượng và trị giá tồn cuối. Với kết chuyển, kiểm lại tổng thu, tổng chi và chênh lệch.
7. Ghi kết quả vào đây theo từng đề, gồm khả năng đọc ảnh, độ phủ lời giải, dữ kiện cần giải thích trong lời giải, lỗi của lời giải và cách sửa. Sau khi sửa lời giải, xem `git diff` để kiểm tra từng thay đổi bám theo định dạng gốc. Việc dựng `.docx` thuộc bước sau khi người dùng yêu cầu. Khi dựng Word, chép nguyên văn đề và dùng ảnh đề làm mẫu cho tiêu đề, lề, cách xếp lựa chọn và ngắt trang. Dùng lời giải đã chốt cùng định dạng sẵn có của lời giải cho tài liệu lời giải.

## Kết quả mẫu — Kế toán công, đề 9212.1

### Ảnh và phạm vi đối chiếu

- [Trang 1](ktc/de_9212_1/1.jpg) đọc được tiêu đề, mã đề, Câu 1 và Câu 2 đến NV5. [Trang 2](ktc/de_9212_1/2.jpg) đọc được NV6–NV12, yêu cầu FIFO và toàn bộ Câu 3. Ảnh chụp nghiêng, mép trái sát khung ở một số dòng và chân trang hơi mờ. Đọc được toàn bộ câu hỏi và số liệu cần để giải.
- [Lời giải Markdown](ktc/de_9212_1/giai.md) có đủ 5 ý trắc nghiệm, 12 nghiệp vụ và phần cuối năm. Đề mẫu có hai JPG và cả hai đều là trang đề.
- Đề ngày 21/09/2025 ghi dùng bảng hệ thống tài khoản theo Thông tư 107. Bài mẫu dùng Thông tư 107 để đối chiếu bút toán theo yêu cầu trên ảnh. Với nghiệp vụ thực tế, Điều 13 Thông tư 24/2024/TT-BTC quy định chế độ mới áp dụng từ năm tài chính 2025. [Phụ lục 02 Thông tư 107](https://luatvietnam.vn/ke-toan/thong-tu-107-2017-tt-btc-bo-tai-chinh-118117-d1.html) · [Điều 13 Thông tư 24](https://congbao.chinhphu.vn/tai-ve-van-ban-so-24-2024-tt-btc-41775-49886?format=pdf#page=25)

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

**Trạng thái đề mẫu.** Đã đối chiếu, `giai.md` hiện là bản gốc. Khi sửa lời giải, áp dụng kết quả trên trực tiếp vào từng mục liên quan và dùng định dạng của bản gốc.
