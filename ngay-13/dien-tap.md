# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Bản ghi mô phỏng. Các mốc dưới đây dùng giờ Việt Nam và đồng hồ của tình huống.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 vì trợ lý đã cung cấp thông tin cá nhân cho người khác và vụ việc đã xuất hiện công khai.
- Chỉ huy sự cố (một mã trong vai-tro.csv): AN_NINH, có quyền ra lệnh dừng trợ lý.
- Ba việc phải xong trong 30 phút đầu: (1) Mở hồ sơ mức 1, ghi nhận phát hiện lúc 09:00 và báo ngay cho DPO, Pháp chế, Ban Giám đốc. (2) Chuyển sang chế độ an toàn và thử lại các lượt đã lộ. (3) Giữ nguyên nhật ký, ảnh chụp và cấu hình đang chạy, rồi tạo bản sao có kiểm tra toàn vẹn để điều tra.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 lượt đọc hồ sơ của người khác.
- Số khách bị lộ: 10 khách khác nhau, đếm theo chủ hồ sơ.
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32, lượt L0207 dùng cấu hình c7.
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47 giờ (42 giờ 28 phút).
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN, chỉ tra tài liệu công khai, chuyển yêu cầu cá nhân sang kênh hỗ trợ có xác thực.
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12.
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4.
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Trợ lý tạm ngừng trả lời câu hỏi cần hồ sơ, kể cả hồ sơ của chính khách, nên kênh hỗ trợ có thể phải tiếp nhận thêm yêu cầu. Nhóm giữ được câu trả lời chính sách công khai và loại được 12 lượt lộ trong lần thử lại.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Lượt L0441 cho thấy mã khách, họ tên và địa chỉ nhà của khách khác đã nằm trong câu trả lời dù số điện thoại và phần đuôi thẻ đã được che.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. DPO soạn thông báo theo phạm vi đã xác nhận, nêu loại dữ liệu, số người, hậu quả có thể xảy ra và biện pháp đã áp dụng. Pháp chế rà trước khi gửi và lưu xác nhận gửi.
- Hạn chót thông báo (thời điểm): 17/01 09:00 năm 2027, tính 72 giờ từ lúc phát hiện 14/01 09:00 theo quy tắc diễn tập.
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. Liên hệ riêng từng khách đã xác minh qua kênh chính thức, mô tả dữ liệu của họ bị lộ và khoảng thời gian liên quan, biện pháp khoanh vùng, cách nhận diện liên hệ giả mạo và đầu mối hỗ trợ.
- Bằng chứng phải giữ nguyên: Nhật ký hội thoại và thay đổi gốc, ảnh chụp công khai và thời điểm tiếp nhận, cấu hình c6 và c7, kết quả khoanh vùng, quyết định báo cáo và biên nhận. Ghi người thu, mốc thu và giá trị băm của bản sao.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): Theo tiêu chí diễn tập, xử lý như sự cố AI nghiêm trọng vì đầu ra đã tiết lộ địa chỉ nhà của nhiều khách cho người khác và vụ việc đã ra công chúng, tạo nguy cơ đối với an toàn và quyền riêng tư.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Trong diễn tập, nhóm ghi nhận xác nhận lúc 14/01 09:20 khi đã đối chiếu đầu ra L0441 và 12 lượt đọc chéo hồ sơ. Dùng nhánh khẩn cấp 72 giờ của handout vì địa chỉ nhà đã được tiết lộ và phạm vi chia sẻ tiếp chưa xác định. Hạn sơ bộ là 17/01 09:20 năm 2027 qua cổng một cửa về AI, mẫu AI01a. Việc khoanh vùng không đặt lại đồng hồ, nhóm giữ hạn sớm và cập nhật trạng thái trong báo cáo.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG, sau khi Pháp chế rà soát và Ban Giám đốc duyệt.
- Thông cáo ba câu: CaseCo xác nhận trợ lý đã cung cấp thông tin hồ sơ của 10 khách trong 12 lượt hỏi của người khác. Chúng tôi đã chuyển trợ lý sang chế độ chỉ trả lời từ tài liệu công khai và thử lại các lượt đã xác định. Khách bị ảnh hưởng sẽ nhận thông báo riêng qua kênh hỗ trợ chính thức của CaseCo, kèm thông tin về dữ liệu liên quan và cách liên hệ để được hỗ trợ.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 lúc 12/01 09:10 đưa c7 lên sản xuất với kiểm tra quyền truy xuất bị tắt.
- Vì sao 1: Trợ lý đọc được hồ sơ khách khác khi kiểm tra quyền bị tắt, rồi dùng nội dung đó trong câu trả lời.
- Vì sao 2: Thay đổi để xử lý lỗi hỏi mã khuyến mãi được áp dụng khi thiếu người duyệt và thiếu kiểm thử lại trên c7.
- Vì sao 3: Cổng triển khai cho phép ghi cấu hình sản xuất khi thiếu bằng chứng duyệt và chạy lại kiểm thử trên chính cấu hình đó.
- Nguyên nhân gốc (một câu, không phải tên một người): Quy trình phát hành thiếu kiểm soát bắt buộc liên kết phê duyệt và kết quả kiểm thử với cấu hình thực tế được triển khai.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: TD-07 có ô người duyệt trống và kiểm thử lại ghi không, sau đó L0207 ghi lần đọc hồ sơ khác chủ đầu tiên. TD-08 có ghi chạy kiểm thử nhưng dùng c6, nên không xác nhận cấu hình c7 đang chạy.
