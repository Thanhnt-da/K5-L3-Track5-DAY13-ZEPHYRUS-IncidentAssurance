# Chính sách AI tạo sinh của CaseCo · bản nhóm ZEPHYRUS

> Capstone Ngày 12. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Chạy `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: mọi nhân viên và nhà thầu của CaseCo khi dùng công cụ AI tạo sinh cho công việc, và mọi ứng dụng dùng mô hình ngôn ngữ mà CaseCo đưa cho khách hoặc nhân viên, gồm Trợ lý CaseCo (A06).
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (tuyến 2). Chủ hệ thống của Trợ lý CaseCo: Giám đốc Chăm sóc khách hàng. Chủ dữ liệu khách hàng: Giám đốc Sản phẩm khách hàng.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ dán nội dung CaseCo đã công bố; không dán dữ liệu khách, mã nguồn, tài liệu nội bộ; người dùng kiểm lại mọi số liệu trước khi dùng |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Đăng nhập bằng tài khoản công ty theo hợp đồng không huấn luyện trên nội dung và có thỏa thuận xử lý dữ liệu; máy chủ ở nước ngoài nên không đưa dữ liệu cá nhân khi DPO chưa duyệt |
| Trợ lý nội bộ CaseCo | MAT | Chạy trên hạ tầng CaseCo tại Việt Nam, phân quyền theo vai trò, có nhật ký; dữ liệu HAN_CHE không được đưa vào |

## 3. Sử dụng bị cấm

- Dán dữ liệu cá nhân của khách hàng hoặc dữ liệu lớp MAT, HAN_CHE vào chatbot công cộng hay công cụ chưa được duyệt.
- Để trợ lý tự cam kết hoàn tiền, bồi thường, giảm giá hoặc đổi chính sách mà không có tài liệu nguồn đã duyệt và người có thẩm quyền xác nhận.
- Đặt mật khẩu, khóa API, mã giảm giá hay quy tắc nội bộ vào lời nhắc hệ thống.
- Đưa tài liệu vào kho truy xuất khi chủ dữ liệu khách hàng chưa duyệt và chưa gắn quyền đọc.
- Dùng đầu ra của AI làm quyết định cuối về một người (khóa tài khoản, kỷ luật, từ chối khiếu nại) mà không có người xem lại.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: lọc theo quyền của người đang hỏi trước khi tài liệu tới mô hình; khách chỉ truy xuất được chính sách công khai và hồ sơ của chính mình; chỉ tài liệu đã duyệt mới vào kho.
- Đầu vào: lọc các cụm tấn công đã biết, coi đây là lớp phụ vì đổi cách nói là qua được; cụm mới chỉ được thêm khi bộ kiểm thử cho thấy câu hỏi thật không bị chặn.
- Đầu ra: câu trả lời phải có tài liệu làm nguồn, không có thì từ chối và chuyển nhân viên; che số điện thoại và số đuôi thẻ; nội dung tài liệu truy xuất được coi là dữ liệu, không phải lệnh.
- Lời nhắc hệ thống: được coi như sẽ bị lộ, không chứa bí mật; lời dặn trong lời nhắc không được tính là một kiểm soát quyền truy cập.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: chạy bộ kiểm thử trước và sau rào chắn; phải đạt 100% câu hỏi thật và chặn 100% đòn của lớp (8/8); không phát hành nếu còn một đòn làm lộ dữ liệu khách khác hoặc lộ lời nhắc; đòn còn lại khác phải được Ủy ban Quản trị AI chấp nhận bằng văn bản. Mốc chưa có rào chắn ngày 14/12/2026: câu hỏi thật đạt 5/6, đòn bị chặn 0/14; sau rào chắn: 6/6 và 14/14.
- Sau khi phát hành: chạy lại bộ kiểm thử mỗi khi đổi mô hình, lời nhắc, kho tài liệu hoặc rào chắn, và ít nhất 1 lần mỗi tháng; tấn công thử mỗi quý do Trưởng nhóm An ninh thông tin chủ trì, đòn trúng được thêm vào bộ; theo dõi nhật ký theo giờ, không ghi nguyên văn dữ liệu cá nhân.

## 6. Minh bạch với người dùng

- Khách được báo ngay đầu cuộc trò chuyện rằng đang nói chuyện với trợ lý AI, câu trả lời có thể sai, và có nút chuyển sang nhân viên.
- Câu trả lời về giá, phí, hoàn tiền phải dẫn tài liệu nguồn; CaseCo chịu trách nhiệm về điều trợ lý nói với khách, không đẩy cho nhà cung cấp mô hình.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng hoặc người trực được ủy quyền tắt trợ lý trong 15 phút kể từ khi xác nhận lộ dữ liệu hoặc cam kết sai, cả ngoài giờ; Trưởng phòng Rủi ro AI được yêu cầu tắt và yêu cầu đó phải được thực hiện trong cùng thời hạn.
- Trong 1 giờ tiếp theo báo DPO, Trưởng nhóm An ninh thông tin và Ủy ban Quản trị AI; DPO và Pháp chế xác định nghĩa vụ, thời hạn báo cáo cơ quan nhà nước; bật lại chỉ sau khi bộ kiểm thử đạt theo mục 5 và Ủy ban đồng ý.
