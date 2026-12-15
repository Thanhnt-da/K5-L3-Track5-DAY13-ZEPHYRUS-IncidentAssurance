# Bảo vệ capstone · nhóm ZEPHYRUS

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Số hệ thống AI: Charter mục "Quản trị AI" (chép từ Ngày 7) ghi 15 hệ thống, 11 là AI, A12–A15 là shadow AI; mục "Tuân thủ pháp luật về AI" (Ngày 8) ghi "11 hệ thống AI của bảng xếp loại". Nhưng từ Ngày 9, `khung-ai/danh-muc-ai.csv` chỉ còn 11 dòng (7 là AI), A11 đổi thành FaceCheck và A12–A15 không còn; `xep-loai-rui-ro.csv` có 7 dòng. | Sửa hai mục của `van-hanh/charter-v0.md` theo danh mục hiện tại: 11 hệ thống, 7 là AI, 4 tác động CAO (A05, A08, A10, A11), 1 `TRUNG_BINH` (A06), 6 `THAP`. Bốn công cụ shadow ghi rõ là mã cũ, không còn trong danh mục, quản bằng `khung-ai/chinh-sach-genai.md` và risk register Ngày 7 (R06–R09). |
| 2 | Ba chủ khác nhau cho tập dữ liệu DriverFast (A10): mục "Vai trò" (RACI Ngày 2, Ngày 5) ghi hồ sơ tài xế thuộc Trưởng nhóm Quản lý tài xế; datasheet Ngày 7 ghi Trưởng phòng Tuyển dụng tài xế duyệt; cổng G2 Ngày 11 (`khung-ai/ma-tran-kiem-soat.csv`, mục "Vòng đời mô hình") ghi Giám đốc Vận hành ký. | Lấy mục "Vai trò" làm gốc: chủ dữ liệu là Trưởng nhóm Quản lý tài xế. Sửa datasheet trong mục "Quản trị AI" và cổng G2 trong `charter-v0.md` và `ma-tran-kiem-soat.csv`. Trưởng phòng Tuyển dụng tài xế vẫn là chủ hệ thống A10, nên người duyệt dữ liệu tách khỏi chủ hệ thống. |
| 3 | Hai chủ khác nhau cho A05 Phát hiện cuốc xe gian lận: `khung-ai/danh-muc-ai.csv` (Ngày 7–8) và `xep-loai-rui-ro.csv` ghi Trưởng phòng Quản lý rủi ro; `khung-ai/so-dang-ky-ai.csv` (Ngày 9–10) ghi Giám đốc Vận hành tài xế. Bộ phận rủi ro là tuyến 2, không được làm chủ một hệ thống tuyến 1. | Thống nhất theo sổ đăng ký: chủ và owner tuân thủ của A05 là Giám đốc Vận hành tài xế. Sửa cột `owner` trong `danh-muc-ai.csv` và `owner_tuan_thu` trong `xep-loai-rui-ro.csv`. |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | @hann1holic | TD-07 đưa cấu hình c7 lên sản xuất khi thiếu người duyệt và thiếu kiểm thử lại; trợ lý đọc hồ sơ khách khác 12 lượt, lộ dữ liệu của 10 khách, 42 giờ 28 phút trước khi bị phát hiện; framework lẽ ra chặn ở cổng quản lý thay đổi TD (`khung-ai/ma-tran-kiem-soat.csv`) và KPI "Thay đổi rào chắn thiếu phê duyệt hoặc kiểm thử" (`van-hanh/kpi.csv`). |
| Hiện trạng và rủi ro của CaseCo | 1 | @dungtran16042003-afk | CaseCo có 7 hệ thống AI, 4 hệ thống tác động cao (A05, A08, A10, A11); A05, A08, A10 là rủi ro cao theo EU AI Act nhưng `THAP` theo Luật 134; mức trưởng thành governance từ 1 (chính sách) tới 4 (chất lượng dữ liệu) theo `van-hanh/muc-truong-thanh.md`. |
| Framework: vai trò, chính sách, kiểm soát | 2 | @thanhnt-da | Mỗi khối trong `van-hanh/charter-v0.md` ghi quyết định, chức danh quyết, control, bằng chứng và chỉ số: dữ liệu (owner theo RACI), AI (Ủy ban Quản trị AI do Giám đốc Rủi ro chủ trì, năm cổng G1–G5), AI tạo sinh (bốn rào chắn và truy xuất theo quyền), sự cố (một chỉ huy có quyền dừng, thông báo trong 72 giờ). |
| Năm ưu tiên | 1 | @dungtran16042003-afk | Năm việc trong `van-hanh/lo-trinh.md`: cổng phát hành bắt buộc (Trưởng phòng Rủi ro AI, 21/01/2027), cảnh báo truy xuất hồ sơ khác chủ (Trưởng nhóm An ninh thông tin, 25/01/2027), phụ lục hợp đồng NovaLM 7 điều khoản (Trưởng phòng Pháp chế, 31/03/2027), kiểm định độc lập A05, A08, A11 (31/03/2027) và đánh giá sự phù hợp DriverFast (30/09/2027) do Trưởng phòng Rủi ro AI chịu; hai việc đầu chặn đúng lỗ hổng của sự cố. |
| Chi phí và chỉ số | 1 | @hann1holic | Năm đầu cần 6 chức danh chủ 14 việc trong lộ trình từ tháng 1 tới tháng 11/2027, Trưởng phòng Rủi ro AI chịu 6 việc (ước tính theo `van-hanh/lo-trinh.csv`); chi phí tiền chưa ước tính; đo tiến độ bằng 9 chỉ số trong `van-hanh/kpi.csv`, hai chỉ số chính là 0 thay đổi rào chắn thiếu duyệt và 0 lượt truy xuất hồ sơ khác chủ. |
| Quyết định cần lãnh đạo ký | 1 | @aialphaproduct | Xin Chủ tịch Hội đồng quản trị ký quy định: không thay đổi cấu hình hay rào chắn nào của hệ thống AI được lên sản xuất khi thiếu phê duyệt của Trưởng phòng Rủi ro AI và kết quả kiểm thử đạt trên đúng cấu hình đó, hiệu lực trước 21/01/2027. |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): [`capstone/bao-ve/slide-bao-ve-v1.pptx`](slide-bao-ve-v1.pptx), 7 slide (mở đầu và sáu phần của khung 7 phút), ghi chú người nói và file nguồn ở phần notes của mỗi slide.
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Chủ tịch Hội đồng quản trị ký quy định không thay đổi cấu hình hay rào chắn nào của hệ thống AI được lên sản xuất khi thiếu phê duyệt của Trưởng phòng Rủi ro AI và kết quả kiểm thử đạt trên đúng cấu hình đó, hiệu lực trước 21/01/2027 (hành động 1 trong `ngay-13/hanh-dong.csv`).
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng, chủ hệ thống Trợ lý CaseCo (`van-hanh/charter-v0.md`, mục "AI tạo sinh"). Control lẽ ra chặn là truy xuất theo quyền (chỉ hồ sơ của khách đang hỏi) cùng cổng quản lý thay đổi TD (`khung-ai/ma-tran-kiem-soat.csv`); TD-07 tắt truy xuất theo quyền khi thiếu duyệt và kiểm thử. KPI "Lượt truy xuất hồ sơ khác chủ" (`van-hanh/kpi.csv`) báo Giám đốc An ninh thông tin và DPO ngay từ lượt đầu.
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Chưa có số tiền. Nhóm mới ước tính phần người và thời gian từ `van-hanh/lo-trinh.csv`: 14 việc từ tháng 1 tới tháng 11/2027, do 6 chức danh chủ (Trưởng phòng Rủi ro AI 6 việc, Trưởng nhóm An ninh thông tin 2, DPO 2, Giám đốc Sản phẩm khách hàng 2, Trưởng phòng Pháp chế 1, chủ hệ thống Trợ lý 1). Chưa tính tiền cho kiểm định độc lập ba hệ thống cấp 3 và đánh giá sự phù hợp DriverFast, hai khoản có thể cần bên ngoài. Nguồn ngân sách chưa chốt. Nhóm bổ sung số tiền và nguồn ngân sách vào `van-hanh/lo-trinh.md` trước khi nộp bản cuối (23:59 ngày học).
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Không văn bản nào nhóm biết bắt buộc riêng một cổng phát hành; ưu tiên số 1 là kiểm soát nội bộ nhóm chọn vì TD-07. Nghĩa vụ pháp lý gắn trực tiếp với sự cố là Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Điều 23 (thông báo cơ quan chuyên trách chậm nhất 72 giờ kể từ khi phát hiện) và Nghị định 356/2025/NĐ-CP (nội dung thông báo); cổng phát hành là cách CaseCo giảm khả năng phải dùng tới nghĩa vụ đó. Nguồn đã kiểm: bản tóm tắt dạy học `du-lieu/tom-tat-su-co.md` mục 3, chưa đối chiếu văn bản gốc; Trưởng phòng Pháp chế đối chiếu văn bản gốc trước khi nộp bản cuối (23:59 ngày học).

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

Lớp không tổ chức phiên bảo vệ trước hội đồng, nên nhóm không có câu hỏi của hội đồng hay nhóm phản biện để ghi. Ba dòng dưới là ba câu hỏi chung mà hội đồng hỏi mọi nhóm (`docs/handouts/32-bao-ve-capstone.md`, mục "Ba câu hỏi chung"); nhóm tự trả lời, không phải câu hỏi thật của hội đồng.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | Trách nhiệm: nếu trợ lý làm lộ dữ liệu lần nữa vào tháng sau, chức danh nào chịu trách nhiệm, và control nào lẽ ra phải chặn? | Không có phiên hỏi đáp. Câu trả lời chuẩn bị ở mục 3: Giám đốc Chăm sóc khách hàng, chủ hệ thống Trợ lý CaseCo; control là truy xuất theo quyền và cổng quản lý thay đổi TD. | Giữ câu trả lời. Bổ sung: Charter mục "Bảo đảm và sự cố" và `van-hanh/so-tay-su-co.md` mục 2 nay ghi cùng một lệnh tắt: Giám đốc Chăm sóc khách hàng hoặc người trực tắt trợ lý trong 15 phút, chỉ huy sự cố và Trưởng phòng Rủi ro AI được yêu cầu tắt. |
| 2 | Chi phí: năm đầu framework tốn bao nhiêu (người, tiền, thời gian), lấy từ ngân sách nào? | Không có phiên hỏi đáp. Câu trả lời chuẩn bị ở mục 3: chỉ có phần người và thời gian, chưa có số tiền. | Phần người và thời gian đã ghi ở `van-hanh/lo-trinh.md` mục "Chi phí năm đầu": 14 việc (Q1 6, Q2 4, Q3 2, Q4 2), 6 chức danh chủ. **Chưa trả lời được phần tiền và nguồn ngân sách**: thiếu đơn giá người-ngày nội bộ và báo giá bên ngoài cho kiểm định độc lập A05, A08, A11 và đánh giá sự phù hợp DriverFast. |
| 3 | Pháp lý: văn bản nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào? | Không có phiên hỏi đáp. Câu trả lời chuẩn bị ở mục 3: không văn bản nào nhóm biết bắt buộc riêng cổng phát hành; nghĩa vụ gắn với sự cố là Luật 91/2025/QH15 Điều 23 và Nghị định 356/2025/NĐ-CP. | Giữ câu trả lời. **Vẫn chưa đối chiếu văn bản gốc**: nguồn duy nhất nhóm đã đọc là bản tóm tắt dạy học `du-lieu/tom-tat-su-co.md` mục 3, nên số điều chỉ dùng như bản tóm tắt ghi. |

## 5. Việc đã sửa sau bảo vệ

Không có phiên bảo vệ, nên góp ý dưới đây lấy từ diễn tập Lab 13 và từ lần nhóm tự rà capstone sau diễn tập.

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| Diễn tập Bước 5: nguyên nhân gốc là quy trình phát hành không gắn phê duyệt và kết quả kiểm thử với cấu hình thật được triển khai (TD-07). | `van-hanh/lo-trinh.csv` (việc Q1 "Cổng phát hành bắt buộc"), `van-hanh/kpi.csv` (chỉ số "Thay đổi rào chắn thiếu phê duyệt hoặc kiểm thử"), `ngay-13/hanh-dong.csv` hành động 1. | Đã sửa. |
| Tự rà sau diễn tập: sổ tay sự cố và Charter ghi khác nhau ai gửi thông báo và ai được tắt trợ lý. | `van-hanh/so-tay-su-co.md` mục 2 và 4, khớp với `van-hanh/charter-v0.md` mục "Bảo đảm và sự cố" (PR #11). | Đã sửa. |
| Tự rà: Charter còn khối hướng dẫn của mẫu, mục "Phạm vi và mục tiêu" còn trống và hai link Ngày 12 hỏng. | `van-hanh/charter-v0.md` (commit e44c9bb). | Đã sửa. |
| Tự rà: chi phí năm đầu chưa có số tiền và nguồn ngân sách. | `van-hanh/lo-trinh.md` mục "Chi phí năm đầu" (phần người và thời gian). | Chưa sửa phần tiền: thiếu đơn giá người-ngày nội bộ, báo giá bên ngoài và quyết định nguồn ngân sách; mục này ghi rõ ai cung cấp từng thứ. |
