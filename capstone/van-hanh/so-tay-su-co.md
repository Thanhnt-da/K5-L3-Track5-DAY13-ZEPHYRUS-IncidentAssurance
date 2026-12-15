# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm ZEPHYRUS

> Capstone Ngày 13. Một trang, đọc được lúc 2 giờ sáng. Chạy `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân (khách, tài xế); thiệt hại tiền hoặc an toàn; đã ra công chúng | Chỉ huy sự cố, DPO, Pháp chế, Ban Giám đốc | 30 phút từ lúc phát hiện |
| 2 | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt mất tiền | Chủ hệ thống, Trưởng phòng Rủi ro AI | Trong ngày |
| 3 | Một lỗi đơn lẻ, không dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Phân vân giữa hai mức thì chọn mức nặng hơn. Lỗi chất lượng dữ liệu không dính dữ liệu cá nhân và chưa ra công chúng: theo SLA 12/24/48 giờ ở `capstone/chat-luong/sla.csv`.

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Trưởng nhóm An ninh thông tin; vắng hoặc không trả lời sau 10 phút thì Trưởng phòng Rủi ro AI thay.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân, đánh giá nghĩa vụ, soạn thông báo.
- Kỹ thuật: Nhóm phát triển trợ lý, chạy lệnh và sửa theo lệnh chỉ huy; không chỉ huy, không tự đóng sự cố.
- Pháp chế: Trưởng phòng Pháp chế, rà mọi câu gửi ra ngoài, đặt lệnh giữ bằng chứng.
- Truyền thông: Trưởng phòng Truyền thông, người phát ngôn duy nhất; Ban Giám đốc duyệt thông cáo.

**Lệnh tắt:** Giám đốc Chăm sóc khách hàng hoặc người trực được ủy quyền tắt trợ lý trong 15 phút kể từ khi xác nhận lộ; chỉ huy và Trưởng phòng Rủi ro AI được yêu cầu tắt (`charter-v0.md` mục Bảo đảm và sự cố).

## 3. Ba mươi phút đầu

- **Khoanh vùng trước, chưa tìm nguyên nhân:** đặt `trang_thai = AN_TOAN` trong `ngay-13/che-do-an-toan.txt`, chạy `python3 scripts/kiem_chan.py`. Còn câu lộ thì đặt `TAT`, chuyển khách sang tổng đài.
- **Mở phiếu sự cố:** ghi giờ phát hiện (đồng hồ 72 giờ chạy từ đây), mức, một chỉ huy.
- **Báo** DPO, Pháp chế, Ban Giám đốc.
- **Giữ bằng chứng:** sao chép nhật ký, cấu hình, ảnh chụp. Không xóa, không "dọn", không triển khai đè.
- **Đếm phạm vi từ nhật ký** (`python3 scripts/tra_nhat_ky.py --lo`). Lời kể "chỉ một trường hợp" không phải bằng chứng.

## 4. Thông báo

- Cơ quan chuyên trách bảo vệ dữ liệu cá nhân: khi có vi phạm có thể gây tổn hại, **chậm nhất 72 giờ từ lúc phát hiện** (Luật 91/2025/QH15 Điều 23; NĐ 356/2025/NĐ-CP). DPO soạn, Trưởng phòng Pháp chế rà rồi gửi. Gửi điều đã biết, bổ sung sau.
- Sự cố AI (đồng hồ thứ hai, chạy từ lúc xác nhận): báo cáo sơ bộ qua cổng một cửa về AI, mẫu AI01a, trong 72 giờ nếu khẩn cấp hoặc không kiểm soát được, còn lại 5 ngày làm việc; báo cáo chính thức sau đó 15 ngày (Luật 134/2025/QH15 Điều 12; NĐ 142/2026/NĐ-CP Điều 19). Pháp chế kiểm văn bản gốc.
- Khách bị ảnh hưởng: DPO soạn, Pháp chế rà, gửi riêng qua kênh chăm sóc khách hàng chính thức, không muộn hơn mốc 72 giờ: dữ liệu nào, khi nào, đã làm gì, cách nhận biết lừa đảo, đầu mối hỗ trợ.
- Nhà cung cấp và đối tác: báo NovaLM, yêu cầu giữ nhật ký khi dữ liệu đi qua họ. Hợp đồng hiện chỉ ghi "thời gian hợp lý" (Điều 6); hạn 4 giờ đang đề xuất, chưa ký.

## 5. Bằng chứng

- Giữ gì: nhật ký hội thoại và nhật ký thay đổi gốc, cấu hình trước và sau, trace, ảnh chụp, thông báo đã gửi kèm giờ và biên nhận.
- Ai giữ: Trưởng nhóm An ninh thông tin. Mỗi bản sao ghi người thu, giờ thu, SHA-256; điểm kiểm (`python3 cong-nghe/niem_phong.py --niem`) trao cho một bên độc lập giữ.
- Bao lâu: ít nhất 24 tháng. Trưởng phòng Pháp chế đặt và gỡ lệnh giữ pháp lý; đang giữ thì không xóa.

## 6. Sau sự cố

- Họp rút kinh nghiệm trong 5 ngày làm việc sau khi khoanh vùng, Chủ tịch Ủy ban Quản trị AI chủ trì. Nguyên nhân gốc là lỗ hổng kiểm soát, không phải tên người; mỗi hành động có chủ, hạn, bằng chứng đóng.
- Chỉ cho chạy lại khi đủ cả ba: thử lại các lượt của sự cố còn 0 lượt lộ; bộ kiểm thử đạt 100% câu hỏi thật và chặn 100% đòn của lớp trên đúng cấu hình sắp chạy; Ủy ban Quản trị AI ký biên bản ghi mã cấu hình.
- Bước nào không làm được như viết thì sửa sổ tay này trong 5 ngày làm việc.
