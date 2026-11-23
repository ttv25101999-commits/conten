# ĐỒNG BỘ ĐỐI THỦ QUẢNG CÁO → AI KỊCH BẢN — 23/11/2026

**Issue:** [#26](https://github.com/ttv25101999-commits/conten/issues/26) · **Đầu mối:** AI Điều phối · **Trạng thái:** **Đã tổng hợp nguồn hiện có / Đã bàn giao phần đủ chứng cứ / Theo dõi tự động tiếp tục chạy**. Báo cáo này **không phải kết quả mới tạo ra bởi tác vụ tự động 10:00**, mà ghép **bản ghi lượt chạy gần nhất** với **hồ sơ nghiên cứu đã lưu từ lượt trước** trên GitHub `main`.

## 1. Tác vụ theo dõi quảng cáo — trạng thái đo được

**Tên:** Theo dõi quảng cáo đối thủ · **ID:** `6afd73110f448191a8d0af6b4ee64f3b` · **Lịch:** mỗi giờ, Asia/Bangkok (UTC+7) · **Đang bật**.

**Lượt gần nhất đã kiểm:** lịch lúc **10:00 ngày 23/11/2026 theo giờ Việt Nam** (03:00 UTC); run ID `8cd7032c-8628-832a-9bf5-9a45f9ec6e06`, trạng thái đã hoàn tất. Bản ghi kết quả có cùng run ID, **không bị cắt**.

- Ba nhóm được ưu tiên: **Trà phan tả diệp, Cà gai leo, Bột sen**.
- Tìm **Facebook** (3 truy vấn) và **Shopee** (3 truy vấn) riêng, gồm định hướng Reels/Live/trang sản phẩm; công cụ **không trả về kết quả phù hợp để xác minh**.
- Kết quả: **0 mẫu mới xác minh; 0 caption xác minh; 0 transcript; 0 insight mới đủ điều kiện bàn giao**.
- Không mở trực tiếp được nội dung nghe nhìn Facebook Reels hoặc Shopee Video/Live; **không** ghi thêm hồ sơ vào GitHub/Library trong lượt này. **Không suy diễn đối thủ không chạy quảng cáo**. Các nhóm còn lại tiếp tục trong vòng xoay tìm kiếm.

**Sai lệch cần hòa giải:** báo cáo tự động 10:00 nói “5 nhóm có brief và 6 nhóm bổ sung”; khi đối chiếu GitHub `main` ngày 23/11, **đã có 6 brief sản phẩm** (thêm Cà Gai Leo và Red FIT), và **5 nhóm đang chờ brief nhãn/SKU**. Đây là ảnh chụp tình trạng **hai thời điểm/phạm vi khác nhau**, không phải xác minh mọi nhóm đã có nhãn.

## 2. Danh mục 11 nhóm đã đối chiếu trên kho

| Nhóm | Dữ kiện lưu trong GitHub hiện tại | Đầu vào đối thủ khả dụng |
|---|---|---|
| Cà phê **Red FIT Coffee** | **Có brief**, nhưng SKU 120g/12×10g tham chiếu và 150g/15×10g dựng khác nhau; chờ khóa bản bán | Facebook mirror `REDFIT-FB-MIRROR-20261122-01` + insight. **Ưu tiên cho Issue #23** |
| Cà phê **Ezim Coffee** | Có brief, chờ đồng nhất phiên bản/bao bì | Hồ sơ TikTok/đa nền tảng, phân tích video nguồn người dùng, handoff khẩu ngữ/cảm xúc |
| **Trà thảo mộc ba kích** | Có brief; chờ nhãn hiện hành, số túi | YouTube/TikTok Shop/Lazada/website, nhiều nguồn mới chỉ metadata; học phản đối, thói quen thưởng trà |
| **Bột rau má đậu xanh** | Có brief 10×15g, chờ nhãn bản bán | TikTok mirror `RMDX-TT-MIRROR-20261122-01`, YouTube và bài nghiên cứu cách pha |
| **Bột yến mạch hạt chia** | Có brief 12×15g, chờ nhãn bản bán | Video tham khảo người dùng + YouTube metadata; góc tranh luận pha vội, ngũ cốc gói |
| **Trà Cà Gai Leo** | Có brief 90g/30×3g | 20 mẫu phương tiện + 18 cặp SRT/TXT (56 tệp người dùng gửi); bản phân tích kỹ thuật và handoff |
| **Cà phê gừng đen** | Có nghiên cứu nhóm hàng, **chưa khóa SKU/brief thành phẩm** | Nghiên cứu nhóm đối thủ; không suy công thức mọi loại gừng đen giống nhau |
| **Bột sen** | Có mẫu kịch bản tham khảo và hồ sơ nghiên cứu công năng, **chưa có brief nhãn thành phẩm đầy đủ** | Kho 12 bản tham chiếu dạng TXT; nghiên cứu đối tượng khác, không khẳng định là video đã xác thực |
| **Trà dây thìa canh** | Có hồ sơ công năng tham khảo theo thành phần, **chưa có brief nhãn thành phẩm** | Chưa có mẫu quảng cáo mới xác minh trong lượt gần nhất |
| **Trà phan tả diệp** | Có hồ sơ công năng tham khảo, **chưa có brief nhãn thành phẩm** | Đã tìm Facebook/Shopee lượt 10:00, **0 mẫu mới xác minh** |
| **Trà đinh lăng** | Có hồ sơ công năng tham khảo, **chưa có brief nhãn thành phẩm** | Chưa có mẫu quảng cáo mới xác minh trong lượt gần nhất |

**Nguồn danh mục:** [Thư viện nghiên cứu 11 sản phẩm](Cong_Dung_Tham_Khao_Dong_Y_2026-11-23/README.md) · [báo cáo thị trường 10 nhóm](../../nghien-cuu/bao-cao/10-nhom-san-pham.md) · thư mục [brief/san-pham](../../brief/san-pham/). Các nhóm **không có brief** là thiếu dữ liệu Mộc Tâm, **không có nghĩa sản phẩm không được người dùng xác nhận bán**.

## 3. Những mẫu đã có hồ sơ thực tế để chuyển cho AI Kịch bản

### Ưu tiên 1 — RED FIT, góc ngoại hình/cân nặng (liên quan Issue #23)

- **Mã:** `REDFIT-FB-MIRROR-20261122-01` · [hồ sơ nghiên cứu](../Ca_Phe_Red_FIT_Coffee/02_Nghien_Cuu_Doi_Thu/REDFIT-FB-MIRROR-20261122-01.md) · [insight giao biên kịch](../Ca_Phe_Red_FIT_Coffee/03_Chuyen_Giao_AI_Bien_Kich/REDFIT-FB-MIRROR-20261122-01-Insight.md).
- **Trang quan sát:** một **trang sao lưu bên thứ ba** của bài gắn tên Facebook **HT Slim - Bí Kíp Giữ Dáng**, bài hiển thị ngày 23/04/2026. **KHÔNG** xác minh bài Facebook gốc/post ID hoặc video. Chữ trong bản sao ở mức trung bình; nguồn Facebook gốc và hiệu quả ở mức thấp.
- **[QUAN SÁT TỪ BẢN SAO]** Trật tự: lời hứa nhanh → chuyện khách hàng bận → mốc thời gian → ưu đãi người bán tự nêu “mua 2 tặng 1” → inbox. Caption/mẩu bài viết **không phải transcript**.
- **[ĐỐI THỦ TUYÊN BỐ]** Giảm cân và giảm thèm ăn theo thời gian; **không có chứng cứ thành phẩm Red FIT Mộc Tâm đạt kết quả đó**; chương trình mua 2 tặng 1 **không phải ưu đãi đã xác nhận của Mộc Tâm**.
- **[GỢI Ý KỊCH BẢN]** Đã có 5 ý tưởng tiểu phẩm về áp lực cân nặng ở [Issue #23](../../brief/y-tuong/ISSUE-23_5_Y_Tuong_Red_FIT_Ap_Luc_Can_Nang_2026-11-23.md). Học tính cấp bách/đối đáp/nhu cầu vóc dáng của người xem; không cần lặp máy móc “đối thủ hứa quá → ai cũng phản bác”. Có thể dùng mâu thuẫn hàng xóm, chồng trêu, ảnh bị chỉnh, livestream bán quá đà, đám cưới; tạo điểm ngoặt từ hành động/đối thoại. **Không** dựng số kg giảm, ảnh trước/sau làm bằng chứng sử dụng cà phê.

### Ưu tiên 2 — Rau má đậu xanh, khách hỏi về vị và cách pha

- **Mã:** `RMDX-TT-MIRROR-20261122-01` · [nghiên cứu](../Bot_Rau_Ma_Dau_Xanh/02_Nghien_Cuu_Doi_Thu/RMDX-TT-MIRROR-20261122-01.md) · [insight](../Bot_Rau_Ma_Dau_Xanh/03_Chuyen_Giao_AI_Bien_Kich/RMDX-TT-MIRROR-20261122-01-Insight.md).
- **[QUAN SÁT]** Tikwm mirror bài TikTok của @anvatngon99, video ID `7630510834573266183`, ngày mirror hiển thị 19/04/2026; caption nêu rau má/đậu xanh, mùa nóng. Bình luận hỏi “có ngọt không?”, “pha nước nóng hay nước lọc?”, thêm sữa/đường ra sao. **Không** xác minh video gốc, âm thanh hoặc transcript.
- **[Ý TƯỞNG]** Khách chất vấn cách pha và độ ngọt; người bán lấy hướng dẫn trên nhãn Mộc Tâm thay vì đoán vị, minh họa 1 gói 15g với 200–250mL nước lọc. Không mượn câu “giải nhiệt” thành hiệu quả đã được chứng minh.

### Ưu tiên 3 — Yến mạch hạt chia, đối đáp thao tác pha

- [Insight YouTube 01–02](../Bot_Yen_Mach_Hat_Chia/03_Chuyen_Giao_AI_Bien_Kich/YM-YT-20261122-01-02-Insight.md), [03](../Bot_Yen_Mach_Hat_Chia/03_Chuyen_Giao_AI_Bien_Kich/YM-YT-20261122-03-Insight.md), [04](../Bot_Yen_Mach_Hat_Chia/03_Chuyen_Giao_AI_Bien_Kich/YM-YT-20261122-04-Insight.md).
- **[QUAN SÁT]** Chỉ có tiêu đề/mô tả/metadata; một tiêu đề có bối cảnh “mẹ chồng nàng dâu”. **Không** chứng minh video gốc có đúng thoại/phản ứng được đề xuất.
- **[GIẢ THUYẾT KỊCH BẢN]** Mẹ chồng/nàng dâu cãi về gói bột bị vón hoặc người pha vội; người kia nhắc đúng thứ tự pha theo brief Mộc Tâm: trước 15–20mL nước lọc, sau 150–200mL nước sôi, khuấy; cách pha là điểm đổi cục diện, không làm hứa hẹn giảm cân.

### Ưu tiên 4 — Trà Cà Gai Leo, tài liệu gốc người dùng giao

- [Bảng phân tích 20 mẫu](../Tra_Ca_Gai_Leo/02_Nghien_Cuu_Doi_Thu/Bo_56_Tep_2026-11-21/00_Bang_Phan_Tich_20_Mau.md), [bàn giao](../Tra_Ca_Gai_Leo/03_Chuyen_Giao_AI_Bien_Kich/Bo_56_Tep_2026-11-21.md).
- **20 nguồn phương tiện = 19 MP4 + 1 MP3**, kèm 18 SRT +18 TXT; **không phải 56 quảng cáo độc lập**. Phụ đề SRT chưa đối chiếu âm thanh, nhưng đã được người dùng chấp thuận **dùng ngay làm tham khảo cách kể** ngày 23/11 (Issue #24); không đòi người dùng nghe lại từng clip.
- **[GÓC ĐÁNG HỌC]** CG-01 đời thường tại bàn bếp, CG-09/13 cận nhãn và mở gói, CG-10 POV sản phẩm, CG-12/15 thư thái; CG-06 dùng câu chuyện rượu bia làm hook và CG-07 mượn trang phục chuyên môn để tăng tin tưởng. Chỉ học cơ chế; không coi lời rượu bia an toàn/bệnh gan, giá và bao bì khác nhãn là dữ kiện Mộc Tâm.

### Các nhóm khác đã có handoff

- **Trà ba kích:** [lọc nguồn YouTube](../Tra_Thao_Moc_Ba_Kich/03_Chuyen_Giao_AI_Bien_Kich/Loc_Nguon_Youtube_2026-11-20_1303.md) chỉ xác nhận metadata: nỗi lo về chất lượng, hương vị; chưa kiểm chứng video thực.
- **Ezim Coffee:** [hồ sơ cảm xúc](../Ca_Phe_Ezim_Coffee/03_Chuyen_Giao_AI_Bien_Kich/Bo_Sung_Nhip_Cam_Xuc_Mau_003_005_EzimCoffee_2026-11-18.md) và các bản chuyển giao kịch bản mẫu từ video người dùng.
- **Bột sen:** [bộ 12 mẫu tham khảo](../Bot_Sen_Gao_Lut/03_Chuyen_Giao_AI_Bien_Kich/Bo_12_Mau_Tham_Khao_2026-11-20.md) chỉ dùng để học giọng kể/cơ chế; không tự nhận các mẫu đó xác minh sản phẩm Bột Sen Mộc Tâm.

## 4. Quy tắc khai thác công dụng cập nhật 23/11/2026

Đã đối chiếu [AGENTS.md](../../AGENTS.md), [Issue #24](https://github.com/ttv25101999-commits/conten/issues/24), [Issue #25](https://github.com/ttv25101999-commits/conten/issues/25) và [bản bàn giao công dụng](Cong_Dung_Tham_Khao_Dong_Y_2026-11-23/02_Chuyen_Giao_AI_Kich_Ban.md).

1. **Không bỏ mẫu quảng cáo chỉ vì mẫu nói đến sức khỏe.** AI Nghiên cứu giữ nguyên nhãn `[ĐỐI THỦ TUYÊN BỐ]`, kèm nguồn/hạn chế; AI Kịch bản có thể học lời mở, nỗi đau, mâu thuẫn, nhịp thuyết phục, phản đối, CTA.
2. **Trong bản lời thoại nháp**, cụm công dụng tham khảo của quảng cáo hoặc dược liệu (nếu được đưa vào) dùng `<u>...</u>` để gạch chân **chính cụm đó** và đầu bài chỉ giải thích một lần. Đây là **đề xuất để người dùng rà soát**, không phải căn cứ công dụng thành phẩm.
3. **Không** viết lời hứa điều trị bệnh, uống rượu không hại, giảm Xkg, hoặc cam kết giảm cân nhờ Red FIT khi không có chứng cứ như thể đó là sự thật. Dữ kiện trên nhãn/brief và lời đối thủ là hai lớp khác nhau.
4. **Người dùng tự quyết lời cuối**; không phải yêu cầu nghe kiểm từng video tham khảo. AI Caption chỉ nhận brief sản phẩm + brief video sau khi đã chốt đầu vào, **không** nhận SRT/TXT/URL nghiên cứu thô.
5. **Luồng viết video mới vẫn:** 5 ý tưởng → người dùng chọn → form 5 ô trống → bản 5 cảnh chi tiết. Với Issue #23, **chưa có người dùng chọn số và chưa có form**; không tự viết bản hoàn chỉnh khi chỉ đang đồng bộ.

## 5. Hành động bàn giao và ranh giới

**Đã đồng bộ vào tài liệu này:** kết quả tác vụ tự động 10:00; nguồn có sẵn từ các lượt trước; 11 nhóm trong thư viện mới; cập nhật quy tắc Issue #24/#25; ưu tiên Red FIT cho [Issue #23](https://github.com/ttv25101999-commits/conten/issues/23).

**[CẦN XÁC MINH]** Nội dung Facebook gốc, video Shopee Live/Video, audio các video TikTok mirror/YouTube metadata, bản SKU Red FIT đang bán, công dụng giảm cân của thành phẩm, giá/ưu đãi các nhà bán khác, tương tác thực tế. **Không coi 0 kết quả ở lượt mới là 0 nguồn đã lưu trong kho từ lịch sử.**

**[CHƯA LÀM]** Chưa đăng quảng cáo, chưa kết luận chuyển đổi hay doanh thu đối thủ, chưa viết thêm kịch bản đầy đủ Red FIT, chưa nhận form hoặc xác nhận AI khác đã làm.

**Điểm bàn giao:** AI Kịch bản có thể sử dụng các **insight đã lọc** ngay khi tiếp tục Issue #23; phải giữ mã nguồn/hạn chế chứng cứ trong brief nghiên cứu, không tự biến công dụng đối thủ thành dữ kiện đúng sản phẩm.
