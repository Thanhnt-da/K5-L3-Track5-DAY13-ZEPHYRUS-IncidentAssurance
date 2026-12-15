# Đánh giá tác động · A11 FaceCheck · Capstone

> Sổ đăng ký đã chốt có bốn hệ thống cấp 3 (A05, A08, A10, A11); nhóm giữ A11. FaceCheck thuộc `CAP_3` theo R3c vì xử lý sinh trắc học và R3b vì kết quả có thể chặn quyền nhận chuyến. Trong các ứng viên cùng cấp, ưu tiên FaceCheck vì dùng dữ liệu khó thay thế mỗi đầu ca và một lỗi có thể làm tài xế mất thu nhập ngay. Sổ ghi A11 chưa kiểm định độc lập (`kiem_dinh_gan_nhat = CHUA`); kế hoạch và hạn ở mục 8 của `chinh-sach-ai.md`.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: So khớp khuôn mặt 1:1 đầu ca để ngăn người khác sử dụng tài khoản của tài xế. Kết quả xác thực được dùng để quyết định có cho tài xế bật nhận chuyến hay không.
- Ai dùng kết quả, có người duyệt trước không: Theo đặc tả Ngày 6, app tạm khóa tài khoản tự động sau hai lần không khớp. Danh mục Ngày 9 ghi Trưởng nhóm Vận hành tài xế có thể mở khóa thủ công. DPIA đề xuất chuyển ca không khớp sang người xem trước khi khóa.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: DPIA Ngày 6 ước tính khoảng 15.000 tài xế đang hoạt động ở CaseCo trong phạm vi Việt Nam. Cần chú ý tài xế dùng camera cũ hoặc xác thực trong ánh sáng yếu. Hành khách có thể gặp người lái sai danh tính nếu hệ thống cho qua nhầm.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Kế thừa luồng ảnh đầu ca từ app qua kho tài xế đến nhà cung cấp ở Singapore, cùng luồng trả vector và kết quả so khớp về CaseCo. Bản DPIA ghi mục đích xác thực P1 dựa trên thỏa thuận với tài xế. DPO và Pháp chế cần xác nhận căn cứ và chặng chuyển dữ liệu cho cấu hình cuối. Kế thừa các biện pháp đề xuất gồm ưu tiên so khớp tại Việt Nam hoặc trên thiết bị, giới hạn ảnh căn cước ở bước tạo mẫu, xóa ảnh đầu vào sau khi có kết quả và cấm nhà cung cấp tái sử dụng ảnh hoặc vector. [DPIA Ngày 6 · FaceCheck và SafeScore](https://github.com/aialphaproduct/K5-L3-Track5-DAY06-MRX-PrivacyLaw/blob/main/ngay-06/dpia.md)
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: Tỷ lệ chặn nhầm tài xế hợp lệ, tỷ lệ nhận nhầm người, thời gian mất lượt nhận chuyến và khả năng xử lý thủ công vào giờ cao điểm. Cần kiểm định hiệu năng theo chất lượng camera, ánh sáng và các nhóm phù hợp nếu có căn cứ và đủ mẫu.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| F1. Hai lần không khớp do camera hoặc ánh sáng làm tài xế hợp lệ bị chặn đầu ca, mất cơ hội nhận chuyến và thu nhập. | Tài xế, nhất là người dùng thiết bị cũ hoặc xác thực trong ánh sáng yếu | 3 | 2 | MOT_PHAN |
| F2. Kết quả khớp sai cho người dùng tài khoản mượn vào ca, khiến hành khách lên xe với người lái chưa được xác minh. | Hành khách và chủ tài khoản | 3 | 2 | MOT_PHAN |
| F3. Ảnh khuôn mặt hoặc vector bị lộ từ nhà cung cấp hay bản sao lưu, dẫn đến nguy cơ tái nhận diện hoặc mạo danh lâu dài. | Tài xế có dữ liệu trong hệ thống | 3 | 2 | KHONG |

## 4. Quyền và lợi ích bị chạm tới

- Quyền riêng tư, quyền tiếp cận và sửa dữ liệu, cơ hội làm việc công bằng, thu nhập, an toàn của hành khách và khả năng yêu cầu người xem lại quyết định.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| F1 | Sau hai lần không khớp, chuyển sang kênh xác minh thủ công có nhân viên trực trong giờ nhận chuyến. Cho mở lại ca ngay khi xác minh thành công. Đo tỷ lệ từ chối nhầm, thời gian mở lại và chênh lệch theo điều kiện chụp để quyết định có duy trì thử nghiệm. | Giám đốc Vận hành tài xế |
| F2 | Kiểm định tỷ lệ nhận nhầm trên cặp ảnh khác người. Chuyển ca điểm tin cậy thấp sang xác minh thủ công, ghi sự cố mượn tài khoản và dừng thử nghiệm nếu lỗi chấp nhận nhầm vượt ngưỡng an toàn đã duyệt. | Giám đốc Vận hành tài xế |
| F3 | Ưu tiên so khớp tại Việt Nam hoặc trên thiết bị. Mã hóa, giới hạn truy cập, ghi nhật ký và xóa theo hạn đã duyệt, kể cả bản sao lưu. Nếu dùng nhà cung cấp, kiểm tra hợp đồng cấm tái sử dụng dữ liệu và yêu cầu bằng chứng xóa. | Giám đốc Vận hành tài xế, có DPO kiểm tra |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Có thể vẫn chặn nhầm trong điều kiện chụp kém hoặc khi hàng chờ xác minh thủ công quá tải. Hỗ trợ có thể mở lại ca, nhưng tài xế vẫn có thể mất cuốc trong thời gian chờ. Dữ liệu sinh trắc bị lộ khó khắc phục ngay cả khi đã xóa bản sao.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: Chỉ thử nghiệm giới hạn sau khi DPO duyệt DPIA cập nhật, Nhóm Kiểm định ký báo cáo độc lập, và Ủy ban duyệt ngưỡng cho tỷ lệ từ chối nhầm, tỷ lệ nhận nhầm, thời gian xác minh thủ công và điều kiện xử lý dữ liệu. Giám đốc Vận hành tài xế dừng xác thực tự động và chuyển sang quy trình xác minh thủ công nếu vượt ngưỡng, kênh xem lại mất khả dụng hoặc xảy ra sự cố dữ liệu sinh trắc. Chỉ mở rộng sau khi Ủy ban xem lại kết quả thử nghiệm.

Điểm khả năng là ước lượng trước kiểm định. [Danh mục AI](danh-muc-ai.csv) · [Sổ đăng ký](so-dang-ky-ai.csv) · [Quy tắc phân cấp](../../du-lieu/quy-tac-phan-cap.md) · [Tóm tắt đánh giá tác động](../../du-lieu/tom-tat-danh-gia-tac-dong.md)
