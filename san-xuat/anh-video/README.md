# AI HÌNH ẢNH — THƯ VIỆN ẢNH ĐẦU VÀO VIDEO MỘC TÂM

**Ngày thiết lập:** 20/11/2026 · **Mã việc:** [#9](https://github.com/ttv25101999-commits/conten/issues/9)  
**Phạm vi:** ảnh **không gian**, **nhân vật khi video cần**, **đạo cụ** và **ảnh đầu vào theo cảnh** cho video AI. Đây là luồng độc lập với **9 ảnh sàn + 3 ảnh combo** và **ảnh bìa video**.  
**Trạng thái thư mục:** ĐÃ TẠO QUY TRÌNH; **chưa có ảnh đầu vào thực tế được tạo/kiểm** trong thư mục này.

## Phân vai được người dùng giao

**AI Kịch bản** giữ phần nội dung: tình huống, hook, lời thoại master, nhịp kể, diễn tiến hành động, vật/nhân vật **cần có về mặt câu chuyện** và ràng buộc như có/không có người. Đối với video AI theo SOP, vẫn ghi đủ **5 trường của 5 cảnh × 8 giây** để AI tạo prompt có thể dựng theo lời: thời lượng, trạng thái đầu, hành động nối tiếp, lời thoại, vị trí đạo cụ/nhân vật. **Không chịu trách nhiệm tự tạo hình ảnh, chọn mẫu khuôn mặt, thiết kế chi tiết không gian hoặc xuất năm ảnh tĩnh.**

**AI Hình ảnh** nhận kịch bản và brief từ phiếu GitHub, **tự thiết kế hình ảnh không gian/nhân vật/đạo cụ** và tạo **01 ảnh đầu vào 9:16 cho mỗi cảnh** theo định dạng được giao (mặc định 5 ảnh/video). Với video không có người, **không tạo nhân vật hay bàn tay**, chỉ sản phẩm và không gian/đạo cụ. Với video có người, xây hình tham chiếu nhân vật nhất quán và tạo 5 ảnh theo câu chuyện. AI Hình ảnh có quyền tối ưu ánh sáng, phong cách, góc máy, phối cảnh trong phạm vi kịch bản; **không tự sửa lời thoại hoặc công dụng sản phẩm**.

**AI Điều phối** kiểm đầu vào và chuyển đầu ra đúng người/đúng mã. AI tạo prompt/video dùng **năm ảnh đã kiểm** của AI Hình ảnh và kịch bản cùng mã. **Không có chuyển việc tự động chỉ nhờ có thư mục**, phải có liên kết phiếu + bằng chứng người nhận.

## Quy trình mỗi video

1. AI Kịch bản hoàn thiện `kich-ban/VIDEO-...md` + `brief/video/VIDEO-...md`, gắn Issue/mã video và giao **yêu cầu ảnh**, không tạo ảnh. Nói rõ video có người/không người, số cảnh, cảm xúc, hành động, đạo cụ cần xuất hiện.
2. AI Điều phối/AI Hình ảnh tra [brief sản phẩm](../../brief/san-pham/), **ảnh bao bì đúng phiên bản**, hình tham chiếu người dùng (nếu có), kịch bản, phiếu Issue. Điểm còn thiếu ghi **[CẦN XÁC MINH]** tại chỗ.
3. AI Hình ảnh tạo thư mục `san-xuat/anh-video/VIDEO-<MA>/` dựa trên [mẫu bàn giao](MAU_YEU_CAU_VA_BAN_GIAO.md). Tạo ảnh nền/bối cảnh, tham chiếu nhân vật khi cần, và ảnh mở đầu từng cảnh: `canh-01.png` ... `canh-05.png` (hoặc JPG nếu phù hợp). Nếu ảnh/gói/nhân vật chưa có nguồn, **chỉ lưu brief bố cục, không dựng bao bì giả**.
4. AI Hình ảnh **kiểm trực quan từng file ảnh cuối**, ghi đường dẫn và trạng thái từng ảnh trong hồ sơ của mã video, báo rõ nguồn ảnh gốc/phiên bản sản phẩm. Chỉ khi đã tạo và kiểm file thật mới ghi `Đã tạo ảnh` / `Đã kiểm ảnh`.
5. Gắn liên kết ảnh, file, commit/phiếu việc vào GitHub Issue. AI Điều phối đối chiếu và báo AI Kịch bản/AI tạo prompt tiếp nhận. Nếu thay cảnh hay bao bì, **giữ mã video**, yêu cầu AI Hình ảnh cập nhật ảnh chịu tác động.

## Chuẩn kỹ thuật

- Mặc định video AI **40 giây, 5 cảnh × 8 giây, 1 ảnh/cảnh, 9:16, 24fps**; ảnh là khung tĩnh, không phải MP4. Các video thực quay bám ảnh/video thật và thời lượng thực, chỉ giao ảnh riêng nếu được yêu cầu.
- **PRODUCT LOCK:** bảo toàn chính xác tên, chữ, màu, bố cục bao bì, hình hộp/gói, số lượng thể hiện theo ảnh được xác minh; không trộn bao bì sản phẩm khác, không tự sinh chữ giả, logo giả.
- **TEXT OVERLAY: NONE** cho ảnh đầu vào video trừ khi có chỉ đạo khác: không thêm phụ đề, nhãn số cảnh, nút mua, giá; chỉ giữ chữ có thật trên bao bì đã xác minh.
- **CONTINUITY LOCK:** nhân vật (nếu có), quần áo, gương mặt, phòng, bàn, ánh sáng, vị trí đạo cụ và hướng hành động nhất quán giữa các cảnh. Không biến vị trí vật/nhân vật vô lý.
- Cảnh không người: không người, bàn tay, cánh tay, bóng người, người phản chiếu; chỉ làm sản phẩm, vật thể, không gian. **Không tự thêm người** chỉ để làm cảnh sinh động.
- Nếu bao bì, ảnh gói, bước pha hoặc claim có bất nhất: **[CẦN XÁC MINH]** và báo đúng khâu AI Nghiên cứu (dữ kiện) hoặc AI Kịch bản (hành động/lời), không tự sửa ngoài phạm vi.

## Vị trí và các luồng riêng

- **Yêu cầu ảnh video:** `san-xuat/anh-video/VIDEO-.../BRIEF_HINH_ANH.md` (AI Kịch bản bàn giao ý định và tham chiếu; AI Hình ảnh làm bố cục và ảnh).
- **Ảnh đã tạo:** `san-xuat/anh-video/VIDEO-.../canh-01.png` ... `canh-05.png` khi **tệp thật được lưu**. Chỉ nêu liên kết sau khi đã mở kiểm được.
- **Bàn giao/QA:** `san-xuat/anh-video/VIDEO-.../BAN_GIAO_HINH_ANH.md` do **AI Hình ảnh** hoàn thiện sau sản xuất, kèm ảnh thực và đối chiếu.
- **Ảnh sàn:** luồng 9+3 theo nhiệm vụ ảnh sàn; không đặt vào đây.
- **Ảnh bìa video:** theo [quy trình riêng](../../quy-trinh/Quy_Trinh_Anh_Bia_Video_2026-11-19.md), chỉ khi có bản dựng/caption phù hợp.

## Bắt đầu

- [Mẫu tiếp nhận – bàn giao ảnh video](MAU_YEU_CAU_VA_BAN_GIAO.md)
- [VIDEO-YMHC-005 — Yêu cầu ảnh không người](VIDEO-YMHC-005/BRIEF_HINH_ANH.md), theo [phiếu #8](https://github.com/ttv25101999-commits/conten/issues/8)
- [AGENTS.md](../../AGENTS.md) · [Lệnh theo vai trò](../../quy-trinh/LENH_CHO_CAC_AI.md)

**Lưu ý:** Thiết lập thư mục/luật **không có nghĩa AI Hình ảnh đã nhận nhiệm vụ hoặc đã tạo ảnh**.
