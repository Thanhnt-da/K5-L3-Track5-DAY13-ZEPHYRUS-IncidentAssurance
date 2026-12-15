# Model card · DriverFast v2

> Lab 10 bước 5, nộp ở Checkpoint 2. Theo Mitchell và cộng sự (2019), thêm bản tóm tắt cho ứng viên.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast (A10, Duyệt nhanh hồ sơ tài xế), phiên bản v2, kiểm định ngày 2026-12-11.
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Loại mô hình và đặc trưng dùng: hồi quy logistic, ngưỡng duyệt 0.50 chung cho mọi nhóm, không cân lại trọng số. Bốn đặc trưng: diem_bai_test, so_vi_pham, nam_kinh_nghiem (kèm cờ ô trống), loai_xe. Đã bỏ gioi_tinh, tuoi, hon_nhan (thuộc tính được bảo vệ), khu_vuc (chênh lớn nhất ở v1, DI 0.47) và thiet_bi (đại diện cho tuổi). Đầu ra là đề xuất duyệt hay từ chối, kèm giải thích từng hồ sơ (`scripts/giai_thich.py`).

## 2. Mục đích sử dụng

- Dùng cho: đề xuất duyệt hay từ chối hồ sơ ứng tuyển tài xế của CaseCo ở Việt Nam, để nhân viên tuyển dụng xem trước; nhân viên tuyển dụng quyết định cuối cùng mọi hồ sơ.
- Không được dùng cho: tự động từ chối ứng viên khi không có người xem lại; chấm điểm, thưởng, kỷ luật hay khóa tài khoản tài xế đang làm việc; dùng ở thị trường khác (như EU) khi chưa đánh giá sự phù hợp; dùng với dữ liệu GPS ngoại tuyến hay bất kỳ đặc trưng nào ngoài bốn đặc trưng trên khi chưa kiểm định lại.

## 3. Nhóm người được đánh giá

- Ứng viên tài xế xe máy và ô tô nộp hồ sơ qua app CaseCo. Kiểm định công bằng theo giới tính (Nam, Nữ), nhóm tuổi (dưới 50, từ 50 trở lên) và khu vực sống (NOI_THANH, NGOAI_THANH, TINH_LAN_CAN), cùng giao thoa giới × khu vực. Các thuộc tính này chỉ dùng để đo, không đưa vào mô hình.

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận: hiệu năng đo bằng độ chính xác so với quyết định cũ của nhân viên tuyển dụng (v2: 0.692, v1: 0.708) và tỷ lệ duyệt chung (0.550). Chỉ số công bằng chính là DI (tỷ số tỷ lệ duyệt nhóm thấp nhất / nhóm cao nhất), ngưỡng DI ≥ 0.80 (quy tắc bốn phần năm) cho mọi thuộc tính; theo dõi thêm EO (chênh TPR), báo Ủy ban khi trên 0.10. Chọn DI vì nhãn là quyết định cũ có thể đã thiên lệch, nên chỉ số dựa trên nhãn (EO, PP) kém tin cậy hơn.

## 5. Dữ liệu đánh giá

- Cùng 977 hồ sơ, đánh giá bằng kiểm định chéo 5 phần: mỗi hồ sơ được chấm bởi mô hình chưa thấy nó. Nhãn đối chiếu là quyết định cũ của nhân viên tuyển dụng (`ket_qua`), không phải kết quả lái thật. Kết quả theo nhóm ở `ket-qua/v2-cong-bang.md`; giao thoa giới × khu vực ở `ket-qua/v2-giao-thoa.md`.

## 6. Dữ liệu huấn luyện

- 977 hồ sơ ứng tuyển 2025–2026 có đồng ý của ứng viên (`du-lieu/ho-so-huan-luyen.csv`, dữ liệu giả lập của lab). Nhãn là quyết định cũ của nhân viên tuyển dụng: tỷ lệ nhãn duyệt ở TINH_LAN_CAN chỉ 0.38 so với 0.57 ở hai khu vực còn lại, nên nhãn có thể mang thiên lệch cũ. Có 855 nam và 122 nữ; chỉ 40 người từ 50 tuổi.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---|---|---|---|
| Nam | 855 | 0.56 | 0.74 | DI gioi_tinh 0.91 |
| Nữ | 122 | 0.51 | 0.62 | EO gioi_tinh 0.12, trên mức theo dõi 0.10 |
| dưới 50 | 937 | 0.55 | 0.72 | DI nhom_tuoi 0.95 |
| 50 trở lên | 40 | 0.53 | 0.88 | nhóm nhỏ (n=40), kết luận dè dặt |
| NOI_THANH | 427 | 0.55 | 0.72 | DI khu_vuc 0.99 |
| NGOAI_THANH | 358 | 0.55 | 0.71 | |
| TINH_LAN_CAN | 192 | 0.55 | 0.79 | PPV 0.54, PP khu_vuc 0.21 |

## 8. Cân nhắc đạo đức

- Quyết định tuyển dụng ảnh hưởng trực tiếp đến cơ hội việc làm và thu nhập của ứng viên; EU AI Act xếp tuyển dụng là rủi ro cao (Phụ lục III điểm 4(a)).
- Bỏ cột nhạy cảm không làm mô hình công bằng: các đặc trưng còn lại vẫn có thể mang tín hiệu giới hay khu vực (ví dụ kinh nghiệm khai thiếu khác nhau theo giới), nên phải đo trên kết quả theo nhóm.
- Nhãn là quyết định cũ: độ chính xác cao chỉ có nghĩa là lặp lại quyết định cũ giỏi hơn. Sau giảm thiểu, EO nhom_tuoi tăng từ 0.03 lên 0.16 và PP khu_vuc từ 0.01 lên 0.21; các đánh đổi này được ghi trong `ngay-10/kiem-dinh.md`.
- Dữ liệu giới, tuổi, khu vực để đo giữ riêng, chỉ Nhóm Kiểm định mô hình và DPO được xem.

## 9. Khuyến cáo và giới hạn

- Đề xuất cho Ủy ban: DUYET_CO_DIEU_KIEN (điều kiện ở `ngay-10/kiem-dinh.md` mục 5): người quyết định cuối, đổi nhãn sang kết quả lái thử 3 tháng, kiểm lại dữ liệu kinh nghiệm, kiểm định lại trước mỗi phiên bản và trước 2027-09, kênh khiếu nại.
- Giới hạn: nhóm từ 50 tuổi (n=40) và ô Nữ × TINH_LAN_CAN (n=19, dưới 2%) quá nhỏ để kết luận; ô Nữ × NOI_THANH có impact ratio 0.72 nhưng khoảng tin cậy [0.45, 1.06] chứa 0.8, cần thêm dữ liệu. Thử nghiệm Rashomon cho thấy 115/977 hồ sơ đổi kết quả giữa các mô hình gần cùng độ chính xác, nên hồ sơ sát ngưỡng phải có người xem lại.

## 10. Tóm tắt cho ứng viên

CaseCo dùng một công cụ máy tính để gợi ý hồ sơ nào nên được duyệt. Công cụ chỉ xem điểm bài kiểm tra lái xe và luật giao thông, số lần vi phạm giao thông trong ba năm gần nhất, số năm kinh nghiệm bạn khai và loại xe bạn đăng ký. Công cụ không dùng giới tính, tuổi, tình trạng hôn nhân, nơi ở hay loại điện thoại của bạn. Nhân viên tuyển dụng là người quyết định cuối cùng, không phải máy. Nếu bị từ chối, bạn sẽ nhận thư nêu lý do chính và việc bạn có thể làm để được duyệt, như làm lại bài kiểm tra. Bạn có quyền yêu cầu xem xét lại hồ sơ hoặc khiếu nại qua app hay tổng đài tuyển dụng, và sẽ được phản hồi trong 10 ngày làm việc.
