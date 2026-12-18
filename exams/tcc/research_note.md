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
