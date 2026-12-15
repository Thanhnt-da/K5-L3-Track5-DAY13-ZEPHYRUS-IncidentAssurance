# TEAM · Track 5 · Day 13

- **Tên nhóm**: ZEPHYRUS
- **Lớp**: E305
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub           | Họ và tên           | MSSV        | Phân công |
| --: | -------------------- | ------------------- | ----------- | --------- |
|   1 | hann1holic           | Lê Huy Anh          | 2A202603786 | Trước buổi: chu trình 3 (`ngay-13/kpi.csv`) và `capstone/van-hanh/kpi.csv`. Lab 13: Kỹ thuật, Bước 2 khoanh vùng (`che-do-an-toan.txt`, `kiem_chan.py`). Công nghệ: Bài A, B |
|   2 | aialphaproduct       | Lưu Thanh Mỹ        | 2A202603532 | Việc cuối chuỗi. Lab 13: Pháp chế và Truyền thông, Bước 4 thông cáo. Sau bảo vệ: bản cuối capstone (sổ tay sửa, Charter “Bảo đảm và sự cố”, `bao-ve.md` mục 4–5, `labkit --capstone`). Công nghệ: Bài C (sau Bước 5), gom `ngay-13/cong-nghe.csv` |
|   3 | thanhnt-da           | Nguyễn Trường Thành | 2A202603512 | Trước buổi: gom `capstone/`, ba chỗ không khớp, slide v1, `bao-ve.md` mục 1–3. Lab 13: Chỉ huy sự cố, Bước 1 và Bước 5 (`hanh-dong.csv`, `lab-13.md`). Công nghệ: Bài D |
|   4 | dungtran16042003-afk | Nguyễn Tấn Dũng     | 2A202603734 | Trước buổi: `lo-trinh.csv`, `lo-trinh.md`, `so-tay-su-co.md` v0. Trên lớp: dẫn chu trình 1 và 2. Lab 13: DPO, Bước 3 thông báo. Công nghệ: Bài E |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | @dungtran16042003-afk | @aialphaproduct | @hann1holic |
| Chu trình 2 · Hợp đồng nhà cung cấp | @thanhnt-da | @dungtran16042003-afk | @aialphaproduct |
| Chu trình 3 · Ba chỉ số (trước buổi) | @hann1holic | @thanhnt-da | @dungtran16042003-afk |
| Lab 13 | @aialphaproduct | @thanhnt-da | @hann1holic |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | @thanhnt-da |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | @dungtran16042003-afk |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | @hann1holic |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | @aialphaproduct |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | @aialphaproduct |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | @hann1holic |
| Hiện trạng và rủi ro của CaseCo | 1 phút | @dungtran16042003-afk |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | @thanhnt-da |
| Năm ưu tiên | 1 phút | @dungtran16042003-afk |
| Chi phí và chỉ số | 1 phút | @hann1holic |
| Quyết định cần lãnh đạo ký | 1 phút | @aialphaproduct |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | @aialphaproduct |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @hann1holic

- Việc đã làm: Mình xây dựng ba KPI cho Ngày 13 và đưa cả ba vào bảng KPI capstone. Ở Bước 2, mình đối chiếu nhật ký để xác nhận 12 lượt lộ liên quan đến 10 khách, rồi thử chế độ `AN_TOAN`. Kết quả là 0/12 lượt còn lộ và 3/4 câu hỏi hợp lệ vẫn được trả lời. Mình cũng làm bộ đo precision/recall cho Bài A và kho che dữ liệu theo phiên cho Bài B.
- Điều học được: Che số điện thoại vẫn có thể để lọt họ tên và địa chỉ nếu trợ lý đọc nhầm hồ sơ. Mình cần kiểm tra quyền ngay ở bước truy xuất và chạy lại bộ kiểm thử trên đúng cấu hình sắp triển khai. Khi chọn biện pháp khoanh vùng, mình cũng cần đo phần chức năng hợp lệ bị ảnh hưởng.

### @thanhnt-da

- Việc đã làm: Mình gom capstone từ các repo Ngày 2–12: mỗi mục Charter nằm ở repo của ngày đó, nên mình lấy bản mới nhất của từng mục (Ngày 10, 11, 12) và chép các sản phẩm ngày vào `capstone/`. Khi đọc lại, mình tìm và sửa ba chỗ không khớp: Charter ghi 11 hệ thống AI trong khi danh mục chỉ còn 7, tập dữ liệu DriverFast có ba chủ khác nhau, và A05 có hai chủ. Mình điền `bao-ve.md` mục 1–3, làm slide v1, điền mục "Phạm vi và mục tiêu" của Charter, và gộp hai PR của Dũng (có sửa một xung đột). Mình dùng trợ lý AI để soạn nháp và đối chiếu file; số liệu lấy từ repo của nhóm.
- Điều học được: Mỗi ngày đúng một mình chưa đủ: cùng một hệ thống hay tập dữ liệu có thể mang chủ khác nhau ở các file khác nhau, và hội đồng sẽ hỏi đúng chỗ đó. Một chủ phải là một chức danh, ghi giống nhau ở mọi file. Khi chưa có số hay chưa kiểm văn bản gốc (chi phí, điều luật), ghi rõ "chưa có" kèm hạn bổ sung thay vì đoán.

### @aialphaproduct

- Việc đã làm: Mình phụ trách mục "Bảo đảm và sự cố" trong Charter (`capstone/van-hanh/charter-v0.md`). Mình chọn phân vai theo `du-lieu/vai-tro.csv`: AN_NINH chỉ huy, CHU_HT tắt trợ lý, UB_AI duyệt cho chạy lại, DPO soạn và Pháp chế rà thông báo. Mình chốt mốc khoanh vùng 30 phút, thông báo cho cơ quan và cho khách trong 72 giờ, và đưa bảy điều khoản bắt buộc với NovaLM vào Charter. Khi gộp với sổ tay của Dũng, mình sửa Charter cho khớp mốc tắt 15 phút và thêm ý lộ trình 12 tháng.
- Điều học được:
### @dungtran16042003-afk

- Việc đã làm: Mình phụ trách lộ trình 12 tháng, sổ tay sự cố và lời nói cho hai phần bảo vệ (hiện trạng và rủi ro, năm ưu tiên). Mình dùng trợ lý AI soạn nháp, số liệu lấy từ nhật ký, Charter và sổ đăng ký AI của nhóm. Khi làm sổ tay, mình thấy ba mốc khoanh vùng khác nhau giữa Ngày 4, Ngày 12 và Ngày 13 (12 giờ, 15 phút, 30 phút) nên ghi rõ mốc nào dùng khi nào.
- Điều học được: Có chính sách chưa đủ, TD-07 vẫn lên sản xuất khi chưa ai duyệt. Kiểm soát phải chặn được ngay ở bước phát hành và để lại bằng chứng. Đồng hồ 72 giờ tính từ lúc phát hiện, không phải từ lúc lộ lần đầu.
