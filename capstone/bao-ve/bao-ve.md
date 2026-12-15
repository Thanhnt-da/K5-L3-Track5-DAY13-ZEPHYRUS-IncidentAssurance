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
| Sự cố hôm nay đã dạy gì | 1 | @hann1holic | … |
| Hiện trạng và rủi ro của CaseCo | 1 | @dungtran16042003-afk | … |
| Framework: vai trò, chính sách, kiểm soát | 2 | @thanhnt-da | … |
| Năm ưu tiên | 1 | @dungtran16042003-afk | … |
| Chi phí và chỉ số | 1 | @hann1holic | … |
| Quyết định cần lãnh đạo ký | 1 | @aialphaproduct | … |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): …
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): …
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: …
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: …
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: …

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | … | … | … |
| 2 | … | … | … |
| 3 | … | … | … |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| … | … | … |
| … | … | … |
