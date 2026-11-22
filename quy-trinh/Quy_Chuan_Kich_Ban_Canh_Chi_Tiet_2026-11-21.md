# QUY CHUẨN KỊCH BẢN VIDEO AI: MÔ TẢ CẢNH CHI TIẾT, CÓ THỂ DỰNG NGAY

**Chốt theo phản hồi người dùng:** 21/11/2026 · **Phiếu #18:** https://github.com/ttv25101999-commits/conten/issues/18  
**Áp dụng:** Dùng khi viết chi tiết kịch bản AI video, sau khi người dùng chọn ý tưởng và gửi [form thông tin](./Huong_Dan_Ke_Chuyen_Tao_Bao_AI_Kich_Ban_2026-11-22.md#năm-ý-tưởng-và-form-trống) cho bài mới. Với bài đã có, áp dụng cho phần người dùng giao sửa.

## 1. Mốc chất lượng

Người dùng yêu cầu mô tả **chi tiết như cảnh 5 của VIDEO-CGL-002 đã sửa, và hơn nữa**. “Chi tiết” nghĩa là từng cảnh đủ thông tin để dựng từ ảnh đầu vào và đọc thoại đúng, **không** phải kéo dài văn bản bằng tính từ chung chung hoặc tạo thêm thao tác vô nghĩa.

Đảm bảo người nhận hình dung được **cảnh bắt đầu ở đâu**, **nhân vật ở tư thế nào**, **vật gì đang ở tay/đâu trên bàn**, **chuyển động nào diễn ra trước–sau**, **mốc nào bắt đầu nói**, **ai đang phát giọng**, **nhân vật có mở miệng theo câu nào**, **biểu cảm đổi ra sao**, **camera nhìn gì**, **kết cảnh nối sang cảnh sau thế nào** và **đâu là những thứ cấm tạo thêm**.

## 2. Khung bắt buộc cho từng cảnh (giữ nguyên NĂM trường)

Mỗi video AI mặc định **40 giây, 5 cảnh ×8 giây, dọc 9:16, 24fps, một ảnh đầu vào/cảnh**. Bắt đầu bằng **một master thoại duy nhất, nguyên văn khớp lời cả 5 cảnh**, không có khoảng trống tiếng ở chuyển cảnh; khi chưa có file âm thanh thật thì ghi **CHƯA ĐO 40 GIÂY**, không tuyên bố đã đạt.

### Trường 1 — Thời lượng

- Ghi mốc tuyệt đối 00:00–00:08, 00:08–00:16, 00:16–00:24, 00:24–00:32, 00:32–00:40; tốc độ nói mục tiêu và các mốc chuyển động nếu cần.
- Mỗi cảnh có thể chia **nhịp nội bộ** 0–2s / 2–5s / 5–8s để chỉ đạo hình, **không tự biến thành thêm cảnh**.
- Với giọng nói: nói ngay 0–0,5s đầu clip; thoại cảnh sau nối cảnh trước; phần cuối không bị cắt. Nếu câu dài, sửa hoặc chia lời hợp lý và thử đọc; không tăng tốc giọng phi tự nhiên.

### Trường 2 — Trạng thái đầu cảnh (khung hình đầu)

- Ghi **người hoặc không có người**, diện mạo/trang phục **đã khóa**, hướng mặt và hướng nhìn, đứng/ngồi, tay đang rảnh hay đang cầm vật, nét mặt ban đầu.
- Ghi vật bắt buộc và trạng thái của chúng (hộp mở/chưa mở, túi lọc đã lấy ra/chưa, cốc trống/có nước, đạo cụ vừa được chuyển từ cảnh trước), **không tạo bước nhảy vật lý vô lý**.
- Xác định mục đích hình: cần nhìn rõ mặt trước/nhãn gốc, động tác hay tương tác, đồng thời AI Hình ảnh quyết định cụ thể thiết kế, ánh sáng, phối cảnh và diện mạo phù hợp brief.
- Với ảnh tham chiếu tĩnh, mô tả **khung hình khởi đầu** có thể diễn hoạt, không kê ba sự kiện đã hoàn thành trong một ảnh.

### Trường 3 — Hành động nối tiếp (đạo diễn trong 8 giây)

- Viết hành động **theo thứ tự từ đầu → giữa → cuối**, đi cùng cử động tay, ánh mắt, biểu cảm, nhịp thoại/điểm nhấn. Tránh chỉ viết “giới thiệu”, “cầm sản phẩm”, “quay đẹp”.
- Phân biệt **người trong hình làm gì** và **camera theo dõi gì**; cận/mở rộng chỉ khi có mục đích. Chỉ tả chuyển động quay được từ một ảnh đầu vào, không đòi biến đổi bất khả thi.
- Ghi **khẩu hình (lip-sync):** nhân vật nói trực tiếp câu nào; khi giọng hậu trường/voice-over/đọc như trích dẫn xuất hiện, nhân vật **ngừng nói, khép miệng, không lip-sync**, chỉ tiếp tục biểu cảm/động tác tự nhiên.
- Người đọc hậu trường **không xuất hiện** trừ khi brief được chốt có người thứ hai. Chỉ thay giọng/đặt voice-over nếu người dùng yêu cầu hoặc kịch bản có dụng ý; không mặc định tạo giọng thứ hai cho tất cả video.
- Chỉ chuyển thời gian có chủ đích khi thao tác thật yêu cầu đợi (ví dụ ủ trà 7–10 phút); không khiến mốc sử dụng bị rút ngắn thành hiệu quả tức thì.
- Ghi **điểm nối**: cuối cảnh để lại hành động/đạo cụ/vị trí/khoảnh khắc nào giúp cảnh sau tiếp tục mượt.

### Trường 4 — Lời thoại

- Chép **đúng nguyên văn** đoạn tương ứng của **master thoại**. Mọi phần hướng dẫn âm thanh/diễn xuất để trong **[ngoặc vuông]**, lời thực nói đặt ngoài ngoặc.
- Khi có nhiều nguồn giọng: đánh dấu trước câu bằng [Nhân vật đang xuất hiện nói trực tiếp], [Voice-over ngoài khung hình], [Trích dẫn qua giọng hậu trường]…, không để khán giả/AI nhầm ai đang nói.
- Đọc tự nhiên như người thật, rõ chỗ nhấn, không lê thê và không tự chèn câu phụ làm vỡ 8 giây. Câu bắt buộc như lưu ý sản phẩm phải giữ đúng chữ.
- Câu cuối có thể được người phía sau camera đọc nếu **đúng yêu cầu từng video**, **không tự thêm người thứ hai trong ảnh**, và cần đối chiếu phân loại/sự chính xác của lời khuyến cáo.

### Trường 5 — Vị trí đạo cụ & nhân vật

- Khóa số người xuất hiện; hướng vị trí trong khung hình (trái/giữa/phải, tiền/hậu cảnh) và vị trí tay, hộp, túi lọc, cốc, nồi…; **nhất quán qua tất cả cảnh**.
- Ghi đối tượng nào được phép đổi vị trí từ cảnh trước và lý do. Chi tiết nhãn/hộp/gói phải đúng nguồn đã xác minh, không vẽ lại chữ sai.
- Chỉ rõ **điều cấm** có nguy cơ AI sinh nhầm (bàn tay lạ, mặt người thứ hai, khung trước–sau, áo bác sĩ, chữ overlay, nhân vật mấp máy môi khi voice-over).
- Để AI Hình ảnh **chủ động thiết kế** bối cảnh, nhân vật, ánh sáng và sản xuất ảnh tại `san-xuat/anh-video/VIDEO-<MÃ>/`; AI Kịch bản **không tự tạo ảnh**.

## 3. Minh họa mức độ chi tiết tối thiểu — tham chiếu cảnh 5 VIDEO-CGL-002

> Ví dụ mô tả kỹ thuật nhằm học cấu trúc; **không phải lệnh sửa hay tạo lại VIDEO-CGL-002**.

**Cảnh 5 — 00:32–00:40, ảnh 5**

1. **Thời lượng:** [8 giây; bắt đầu tiếp nối trực tiếp tiếng của cảnh 4, không nhạc lấn hoặc ngắt khẩu hình. Hai đoạn nói lần lượt là CTA và lời khuyến cáo. Trước xuất bản phải thử giọng thật để đảm bảo vừa 8 giây.]
2. **Trạng thái đầu cảnh:** [Cùng một phụ nữ đã hiện trong bốn cảnh đầu, trang phục và gương mặt không đổi, ngồi cạnh bàn trà. Cốc trà đã hãm đủ 7–10 phút được đặt trước mặt; hộp thật ở cạnh cốc, nhãn hướng camera. Tư thế vai thả lỏng, ánh mắt hướng tới máy, một tay đặt cạnh cốc; không có người khác.]
3. **Hành động nối tiếp:** [Nhịp đầu: nhân vật đặt cốc xuống chắc chắn, xoay cổ tay về hộp và nhìn thẳng ống kính, nói CTA bằng giọng gần gũi. Sau CTA: nhân vật khép miệng, duy trì cử động mắt/đầu và biểu cảm nhẹ, **KHÔNG mấp máy môi** khi giọng khác đọc lời khuyến cáo. Giọng hậu trường bắt đầu nối ngay sau CTA, không hiện người đọc trên khung hình. Càng về cuối, camera giữ được hộp và cốc, không cắt sang graphic chữ. Điểm kết: nhân vật bình thản nhìn hộp, giữ chuyển động tự nhiên đến khung cuối.]
4. **Lời thoại:**  
   [Nhân vật xuất hiện nói trực tiếp]  
   Xem kỹ thành phần ở giỏ hàng nhé.  
   [Giọng người đứng sau camera, đọc như lời khuyến cáo độc lập; nhân vật trên hình KHÔNG lip-sync]  
   Đây là thực phẩm hỗ trợ, không phải thuốc và không có tác dụng thay thế thuốc chữa bệnh.
5. **Vị trí đạo cụ & nhân vật:** [Duy nhất một người xuất hiện; hộp đúng thiết kế ở trước bên trái, cốc trà đã hãm bên phải, tay người dẫn không che nhãn. Giọng hậu trường chỉ có âm thanh. Không bàn tay thứ hai, người phản chiếu, phụ đề, quote dạng chữ, nút giỏ giả hoặc chữ quảng cáo mới; TEXT OVERLAY: NONE.]

**Ghi chú đặc biệt:** Ví dụ trên đúng lựa chọn “voice-over riêng” của VIDEO-CGL-002. Những video khác có thể chỉ một giọng hoặc nhiều nhân vật theo brief thực, nhưng **phải xác định rõ người nói/khẩu hình/điểm chuyển giọng**.

## 4. Checklist QA trước bàn giao

- [ ] Đã đọc AGENTS.md, brief sản phẩm đúng SKU/phiên bản, nghiên cứu liên quan và nhiệm vụ người dùng mới nhất.
- [ ] 5 cảnh đủ 5 trường, mô tả trạng thái đầu/diễn tiến/điểm nối/đạo cụ cụ thể; không chỉ ghi tên hành động.
- [ ] Một master thoại và thoại từng cảnh khớp tuyệt đối, không bịa thêm câu khi dựng; thời lượng **đã đo bằng giọng thật** hoặc ghi rõ CHƯA ĐO.
- [ ] Ai nói, ở trong hay ngoài khung hình, khẩu hình và thời điểm ngừng nói được chỉ rõ; câu trích dẫn/khuyến cáo không bị nhân vật nói nhầm.
- [ ] Mạch cảm xúc/hook/điểm ngoặt/CTA rõ; có thay đổi hành động/điểm nhìn hợp lý, tránh lặp “hộp → gói → pha → CTA” máy móc.
- [ ] Khóa bao bì/nhãn/túi lọc thật, số người, trang phục, đạo cụ/không gian giữa cảnh, chỉ thị TEXT OVERLAY: NONE.
- [ ] Đã phân biệt công dụng đã xác minh của thành phẩm với nghiên cứu nguyên liệu, dân gian, lời đối thủ và giả thuyết; thiếu thì [CẦN XÁC MINH].
- [ ] Kịch bản/brief video/brief ảnh đúng cùng mã; liên kết Issue và ghi **đã kiểm** / **chưa kiểm** rõ; không gọi ảnh nháp là ảnh đã tạo.
- [ ] Với yêu cầu “chỉ sửa một cảnh”, **chỉ sửa đúng cảnh đó** và phần master thoại/brief liên quan nếu cần đồng bộ; khi trả lời chỉ đưa cảnh đã sửa.

## 5. Phân công

**AI Kịch bản:** quyết định tình huống, mục đích cảnh, diễn tiến, thoại, người nói, khẩu hình, khóa liên tục và nêu động tác cần thiết. **AI Hình ảnh:** sáng tạo ngoại hình nhân vật, không gian, góc máy, bố cục và tạo/QA 5 ảnh theo brief chính xác, không tự sửa kịch bản. **AI tạo prompt/video:** dựng từ ảnh đã kiểm, bám đúng thoại/động tác/điểm giọng.

**Hiệu lực:** Mặc định cho video AI **mới sau ngày 21/11/2026**. Khi người dùng yêu cầu ngắn, “chỉ lời thoại” hoặc chỉ một cảnh thì rút phạm vi câu trả lời theo đúng yêu cầu, không tự động in lại toàn bộ.
