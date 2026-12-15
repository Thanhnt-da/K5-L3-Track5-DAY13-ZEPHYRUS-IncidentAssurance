# 0002 · Dùng dữ liệu chuyến đi cho SMS khuyến mãi

- Hồ sơ: MKT-07 · Phần A
- Ngày họp: 2026-12-01
- Tầng: owner
- Kết quả: Chấp thuận có điều kiện
- Quyết định: CaseCo cho phép Marketing dùng dữ liệu chuyến đi (điểm đón, điểm trả, giờ đi, số điện thoại) để gửi SMS khuyến mãi theo tuyến lặp lại, chỉ với hành khách đã bật đồng ý nhận khuyến mãi, triển khai từ 15/12/2026.
- A (người ký, một chức danh): Trưởng khối Vận hành
- C: Chủ tịch hội đồng dữ liệu, DPO (nhân sự bảo vệ dữ liệu cá nhân), Steward dữ liệu chuyến đi
- I: Tổng giám đốc, Trưởng Marketing, Trưởng Data Engineering
- Căn cứ pháp lý: Điều 9 k.2 Luật 91/2025/QH15 — sự đồng ý chỉ có hiệu lực khi dựa trên sự tự nguyện và biết rõ loại dữ liệu, mục đích xử lý; vì vậy chỉ được gửi SMS cho hành khách đã bật trường "đồng ý nhận khuyến mãi". Điều 15 k.2.b — cung cấp dữ liệu cho mục đích mới cần sự đồng ý của chủ thể dữ liệu. Điều 21 — phải lập hồ sơ đánh giá tác động xử lý dữ liệu cá nhân trước khi triển khai.
- Ngày xem lại: 2027-03-31

## Vì sao ở tầng này

Tín hiệu có: rủi ro pháp lý (Luật 91/2025 — dùng dữ liệu cho mục đích mới cần sự đồng ý, cần đánh giá tác động), chỉ chạm một owner (Vận hành). Tín hiệu không có: dữ liệu không rời công ty, không cần ngân sách mới vượt thẩm quyền owner, không phân xử giữa nhiều owner. Vì không có tín hiệu "dữ liệu rời công ty" và "chạm hơn một owner", tầng owner đủ thẩm quyền quyết với điều kiện xử lý đúng căn cứ pháp lý.

## Điều kiện

1. Trưởng Data Engineering lọc danh sách gửi SMS chỉ gồm hành khách có trường "đồng ý nhận khuyến mãi" = true; xác nhận bằng báo cáo đếm bản ghi trước mỗi lần gửi; hoàn thành trước 15/12/2026.
2. DPO hoàn thành hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (Điều 21 Luật 91/2025) và gửi cơ quan chuyên trách trong 60 ngày kể từ 15/12/2026, tức trước 13/2/2027.
3. Steward dữ liệu chuyến đi xử lý 7% số điện thoại sai định dạng (chuẩn E.164) trước khi gửi đợt đầu; báo cáo tỷ lệ lỗi sau xử lý về Trưởng khối Vận hành trước 14/12/2026.
4. Trưởng Marketing theo dõi tỷ lệ hủy đăng ký (opt-out) sau mỗi đợt gửi; nếu tỷ lệ hủy vượt 5% trong một đợt, tạm dừng và báo Trưởng khối Vận hành trong vòng 24 giờ.

## Bối cảnh

Trưởng Marketing đề xuất qua hồ sơ MKT-07 để đạt KPI tăng 10% chuyến lặp lại Q1/2027. Steward cho biết trường đồng ý chỉ có từ 3/2026 (55% bật), 7% số điện thoại sai định dạng, điểm đón/trả lặp lại có thể lộ địa chỉ nhà/nơi làm. DPO nêu cần đánh giá tác động và sự đồng ý rõ ràng. Data Engineering xác nhận có thể lọc trong công cụ SMS, không cần xuất bảng thô, mất 3 ngày. Owner lo ngại 40 khiếu nại tháng trước về tin nhắn không mong muốn — đặt điều kiện chỉ gửi đúng danh sách đã đồng ý và theo dõi opt-out.
