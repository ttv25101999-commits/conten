# BÀN GIAO BỐ CỤC HÌNH ẢNH — VIDEO-YMHC-005

**Ngày:** 20/11/2026 • **Vai trò:** AI Hình ảnh • **Phiếu video:** [#8](https://github.com/ttv25101999-commits/conten/issues/8) • **Phiếu phân vai:** [#9](https://github.com/ttv25101999-commits/conten/issues/9)  
**Sản phẩm:** Bột Yến Mạch Hạt Chia Mộc Tâm • **Quy cách trong brief:** 12 gói × 15g = 180g/hộp  
**Mã video:** `VIDEO-YMHC-005` • **Trạng thái:** **Nháp / Chờ đối chiếu bao bì**.

## Phạm vi đã thực hiện

AI Hình ảnh đã đọc `AGENTS.md` trên `main`, [kịch bản đúng mã](../../../kich-ban/VIDEO-YMHC-005_Chi_San_Pham_Khong_Nguoi_2026-11-20.md), [brief video](../../../brief/video/VIDEO-YMHC-005_Chi_San_Pham_Khong_Nguoi_2026-11-20.md), [brief sản phẩm](../../../brief/san-pham/Bot_Yen_Mach_Hat_Chia.md) và [brief hình ảnh do AI Kịch bản giao](./BRIEF_HINH_ANH.md).

Đã làm **5 sơ đồ bố cục dọc tỷ lệ 9:16 dạng SVG tách biệt**, đồng bộ không gian bếp sáng và vị trí hộp/gói/đạo cụ để chuẩn bị tạo ảnh thật theo cảnh. SVG **chỉ là sơ đồ với vùng giữ chỗ, KHÔNG PHẢI các file `canh-01.png` … `canh-05.png` có thể dùng trực tiếp làm đầu vào video**.

**Do chưa có tệp `yenmach3d.jpg` và ảnh stick gốc được phép sử dụng, không tạo/hallucinate mặt trước hoặc gói có nhãn giả.** Các vùng chữ `HỘP GỐC` / `GÓI THẬT` trong SVG chỉ là **ký hiệu placeholder của bản thiết kế**, không xuất hiện trong video sau này. Chuẩn ảnh đầu vào video cuối vẫn **TEXT OVERLAY: NONE**.

## 5 sơ đồ bố cục đã lưu

| Ảnh sơ đồ | Thời đoạn | Bố cục và mục đích hình | Tệp thực trên main |
|---|---|---|---|
| 01 | 00–08s | Buổi sáng vội: hộp giữa, đồng hồ trái, ly trống phải, nắng ban mai | [bo-cuc-01.svg](./bo-cuc-01.svg) |
| 02 | 08–16s | Giới thiệu dạng gói: hộp ở giữa trên mặt bàn, các gói phía trước, túi kín ở bên trái | [bo-cuc-02.svg](./bo-cuc-02.svg) |
| 03 | 16–24s | Thành phần: hộp phải, sáu bát nhỏ minh họa yến mạch, gạo lứt đỏ, hạt chia, táo đỏ, óc chó, hạt điều; không ngụ ý tỷ lệ | [bo-cuc-03.svg](./bo-cuc-03.svg) |
| 04 | 24–32s | Pha hai bước: ly giữa, hộp/gói bên trái, bình nước bên phải; giữ cảnh cắt nhịp, không tay | [bo-cuc-04.svg](./bo-cuc-04.svg) |
| 05 | 32–40s | Hero shot: hộp giữa, gói trước bên trái, ly đã pha bên phải, cùng bếp | [bo-cuc-05.svg](./bo-cuc-05.svg) |

## Kiểm tra đã thực hiện

- **[ĐÃ KIỂM NGUỒN]** Đúng Issue #8, mã `VIDEO-YMHC-005`, tên Bột Yến Mạch Hạt Chia, brief 12 × 15g; dùng đúng kịch bản không có người.
- **[ĐÃ KIỂM FILE]** Đã đọc lại **5 SVG trên GitHub main** sau khi tạo. Mỗi SVG có chiều rộng 1080, cao 1920, có vùng placeholder, có nhãn nhắc không sử dụng trực tiếp làm khung video.
- **[ĐÃ KIỂM LOGIC]** 5 thứ tự theo kịch bản: sáng vội → gói tiện lợi → thành phần → pha hai bước → hero shot. Không thêm lời thoại, hiệu quả giảm cân, giá, cam kết, ưu đãi hoặc review.
- **[CHƯA KIỂM ẢNH CHỐT]** Chưa có ảnh sản phẩm thật được ghép nên chưa thể kiểm mặt nhãn, chính tả trên hộp, màu gói hoặc ảnh xuất cuối. Chưa khẳng định video đã sản xuất.
- **[CHỜ KIỂM THỊ GIÁC TRÊN GITHUB]** Đã đọc được dữ liệu XML SVG, nhưng chưa xác minh bản render của GitHub trên mọi trình duyệt; ảnh PNG xem nhanh dựng cục bộ chỉ phục vụ người dùng xem bố cục, không phải tệp video đầu vào trên GitHub.

## [CẦN XÁC MINH] để chuyển sang 5 ảnh đầu vào video

1. **Nguồn `yenmach3d.jpg` hoặc ảnh hộp thật đúng phiên bản**: đưa tệp gốc vào nơi có đường dẫn truy cập; không lấy ảnh quảng cáo AI tạo trước làm bằng chứng nhãn thật.
2. **Ảnh gói stick** khớp với hộp, tối thiểu mặt trước và thông tin cần giữ đúng.
3. **Nhãn hướng dẫn pha hiện hành**: brief ghi 15–20ml nước lọc khuấy trước, sau đó 150–200ml nước sôi, cần AI Nghiên cứu đối chiếu khi làm cảnh 04.
4. **Giỏ hàng/CTA bán hàng**: do Điều phối/Caption rà, không phải nội dung tự chèn lên ảnh đầu vào.
5. Khi đủ ảnh thật, AI Hình ảnh thay placeholder bằng cutout sản phẩm, tạo 5 PNG 9:16 đúng `canh-01.png` đến `canh-05.png`, kiểm trực quan từng ảnh, cập nhật **cùng mã video**, liên kết Issue #8. Đó mới là mốc “đã tạo/đã kiểm ảnh đầu vào video”.

## Bàn giao nội bộ

**Khâu nhận:** AI Điều phối → AI Kịch bản/khâu tạo prompt video.  
**Đầu ra hiện tại:** 5 **sơ đồ bố cục**, chưa phải 5 ảnh tĩnh để đưa vào Veo/TN Solve.  
**Trạng thái:** Nháp / Chờ đối chiếu. Không thay đổi hồ sơ, kịch bản hoặc luật chung.

