# BRIEF AI HÌNH ẢNH — VIDEO-CGL-001 — HAI MẸ CON VÀ HỘP TRÀ TÚI LỌC

**Ngày:** 21/11/2026 · **Issue:** [#14](https://github.com/ttv25101999-commits/conten/issues/14)  
**Chủ đầu ra:** AI Hình ảnh · **Người viết yêu cầu nội dung:** AI Kịch bản · **Trạng thái:** **Nháp / Chờ AI Hình ảnh nhận việc và nguồn hộp/gói đầy đủ**. **KHÔNG PHẢI ẢNH ĐÃ TẠO.**

## Nguồn chuẩn và khóa bao bì

- **Sản phẩm:** Trà Cà Gai Leo Mộc Tâm, hộp 90g = 30 túi ×3g, có bốn thành phần 33/33/33/1.
- **Brief sản phẩm:** [Tra_Ca_Gai_Leo.md](../../../brief/san-pham/Tra_Ca_Gai_Leo.md).
- **Kịch bản theo cảnh:** [VIDEO-CGL-001](../../../kich-ban/VIDEO-CGL-001_Me_Cat_Noi_Tui_Loc_2026-11-21.md); [brief video](../../../brief/video/VIDEO-CGL-001_Tra_Ca_Gai_Leo_2026-11-21.md).
- **Mẫu nhãn có thể mở trên GitHub:** [mẫu nhãn trang 9](../../../tu-lieu/anh-bao-bi/tra-ca-gai-leo/nhan-trong-ho-so-trang-09.jpg).
- **[CẦN XÁC MINH]** File ảnh chụp hộp thật (mặt trước/cạnh/mã vạch), ảnh túi lọc đúng phiên bản trong kho chung chưa được xác nhận đầy đủ; không tự lấy ảnh hãng/đối thủ hoặc dựng lại nhãn từ văn bản.

## Phần AI Kịch bản cần hình ảnh để kể chuyện

**Bối cảnh/nhân vật:** Một căn bếp gia đình buổi sáng, **hai nhân vật** là mẹ và con gái trưởng thành. Mẹ chuẩn bị lấy nồi nấu trà, con chuyển sang dùng túi lọc. AI Hình ảnh tự chọn thiết kế căn bếp, ngoại hình, độ tuổi trưởng thành và phong cách hình miễn giữ nhân vật/căn bếp nhất quán giữa năm ảnh, diễn xuất tự nhiên, không mô phỏng áo blouse/bác sĩ hay khẳng định y tế.

**Yêu cầu kỹ thuật:** 5 ảnh tĩnh **9:16 riêng lẻ**, một ảnh đầu vào mỗi cảnh cho video AI 40s (5 ×8s), liên tục về nhân vật, quần áo, ánh sáng, hộp, nồi, cốc; `TEXT OVERLAY: NONE`, chỉ chữ có thật trên hộp/gói khi kiểm được. Không tự thay thiết kế hộp hay tạo logo/chứng nhận giả.

| Ảnh | Ý định hình, mốc 8s | Vật / người cần có (AI Hình ảnh triển khai chi tiết) |
|---|---|---|
| **canh-01** | 0–8s: hook hài nhẹ “sao lại bê nồi?” | Hai mẹ con, nồi nhỏ vừa được đặt lên bàn, hộp trà thật ở rìa khung |
| **canh-02** | 8–16s: đảo chiều kỳ vọng “có trà túi lọc” | Con đưa hộp, 1 túi lọc thật, mẹ ngạc nhiên; nồi vẫn ở mép bàn |
| **canh-03** | 16–24s: hỏi về thành phần | Mẹ nhìn nhãn, con chỉ vào thành phần trên đúng hộp thật; túi lọc và cốc ở gần |
| **canh-04** | 24–32s: hướng dẫn hãm | 1 túi lọc trong cốc chịu nhiệt, bình nước nóng, hộp thật; mẹ hỏi, con thao tác |
| **canh-05** | 32–40s: sau 7–10 phút, cất nồi, CTA | Tách trà đã hãm đủ thời gian, đồng hồ vật lý chỉ thời gian trôi qua, mẹ cất nồi, con chỉ nhẹ về sản phẩm |

## Bàn giao & QA chỉ khi có ảnh thật

- Tạo tệp ảnh thật trong thư mục này: `canh-01.png` ... `canh-05.png` (hoặc JPG), có thể tạo ảnh tham chiếu nhân vật nếu cần. Ảnh placeholder hoặc mô tả Markdown **không được coi là ảnh hoàn thành**.
- Kiểm từng ảnh: đúng hộp và gói, không sai chữ, giữ nguyên hai người, không đổi trang phục/tay, cốc/nồi đúng logic, nhân vật không uống trà trước khi đủ 7–10 phút hãm, 9:16, không overlay, không nhầm **cao cà gai leo** với **trà túi lọc**.
- Sau khi tạo và mở kiểm từng ảnh, AI Hình ảnh ghi `BAN_GIAO_HINH_ANH.md` kèm link thực, trạng thái và điểm chưa đối chiếu, gắn [phiếu #14](https://github.com/ttv25101999-commits/conten/issues/14).
- **Trạng thái hiện tại:** CHƯA TẠO 5 ẢNH; CHƯA XÁC NHẬN AI Hình ảnh nhận việc. Tiếp nhận bởi AI Hình ảnh sau khi Điều phối giao/AI Hình ảnh xác nhận.
