# QUY TRÌNH BÓC TÁCH KỊCH BẢN ĐỐI THỦ — CHUYỂN GIAO CẢM XÚC CHO AI BIÊN KỊCH
Cập nhật: 18/11/2026. Chủ trì: AI nghiên cứu đối thủ. Phạm vi: tư liệu đối thủ và chuyển giao cho AI biên kịch, KHÔNG dành cho thư mục `00_Dong_Bo_AI_Caption`.

## Mục tiêu
Không chỉ thu thập công dụng/hình ảnh; phát hiện cách quảng cáo dẫn người xem từ cảm xúc ban đầu tới quyết định chú ý hoặc tìm hiểu sản phẩm. Học **cơ chế** tạo cảm xúc, không sao chép nguyên lời đối thủ, không coi một video là bằng chứng hiệu quả bán hàng nếu không có số liệu.

## Quy trình áp dụng trên mỗi video mới
1. **Nguồn:** mã mẫu `MAU-xxx`, tên tệp/link, nền tảng, ngày nhận, thời lượng, sản phẩm, trạng thái nguồn (đã xem được video, chỉ có khung hình, có/không có âm thanh/phụ đề, dữ liệu tương tác có/không).
2. **Bóc tách mạch nói:** chia đoạn theo thời điểm; ghi **câu thoại ngắn then chốt** nếu nghe/đọc được rõ; mô tả diễn ý phần còn lại. Câu không xác minh tuyệt đối không ghi như trích dẫn; không bịa transcript. Khi chưa có khả năng phiên âm đáng tin, chỉ lập dàn ý theo hình ảnh và đánh dấu `[KHÔNG CÓ BẢN THOẠI XÁC MINH]`.
3. **Xác định hook:** nỗi đau, câu trái kỳ vọng, mâu thuẫn, bất ngờ, câu kể đáng tin, lời thú nhận, đối thoại, hài hước; hook qua hình ảnh và hook bằng tiếng nói phải phân biệt.
4. **Vẽ đường cong cảm xúc:** cảm xúc mở đầu → điểm kích thích tò mò/căng thẳng → chuyển biến/nhận ra → bằng chứng hoặc trải nghiệm → kết thúc/CTA. Đánh dấu mức độ chắc chắn: `[QUAN SÁT]` hoặc `[GIẢ THUYẾT CHIẾN LƯỢC]`.
5. **Đọc nhịp nói:** xưng hô, khẩu ngữ, độ dài cụm thoại, ngắt nhấn, đổi cường độ, biểu cảm, câu chốt, đối đáp; chỉ ghi âm thanh nếu thực sự nghe được. Nêu 1–2 **điểm ngoặt** để người viết không rơi vào lối kể đều đều.
6. **Phân tích xử lý phản đối:** đối thủ giải quyết nghi ngại nào, đưa minh chứng bằng cách nào, sản phẩm xuất hiện lúc nào, có đánh tráo lời hứa sức khỏe không, CTA có thúc đẩy/ép buộc không.
7. **Chấm khả năng chuyển thể:** giữ lại một cơ chế cảm xúc và một hành động thị giác; thay câu thoại, nhân vật, tình huống, nhãn sản phẩm. Đối chiếu brief sản phẩm gốc trước khi viết.
8. **Chuyển giao:** xuất một bản `..._Ky_Thuat_Cam_Xuc.md` vào hồ sơ sản phẩm trong `03_Chuyen_Giao_AI_Bien_Kich`, kèm nguồn và nhận xét; kỹ thuật tái sử dụng không gắn công dụng sản phẩm chuyển vào `Chien_Luoc_Quang_Cao_Chung`.

## Mẫu 10 trường / video
- **Mã, link, ngày, nền tảng, thời lượng**
- **Mức xác minh:** video/âm thanh/phụ đề/trang bán/số liệu
- **Hook ngắn (trích tối thiểu khi xác thực; còn lại diễn ý)**
- **Tình huống và nỗi đau khởi phát**
- **Điểm ngoặt cảm xúc 1 → 2 → 3**
- **Nhịp nói, thái độ, xưng hô, cử chỉ**
- **Bằng chứng thị giác, cách phản hồi nghi ngại**
- **Công dụng/lời hứa đối thủ, trạng thái kiểm chứng**
- **CTA và mồi chuyển đổi (nếu xác minh)**
- **Kỹ thuật có thể học + gợi ý sáng tạo mới (không chép lời)**

## Quy chuẩn chất lượng cho AI biên kịch
- Hook 1–3 giây đầu có xung đột/đối lập rõ hoặc tình huống lạ nhưng tự nhiên; tránh lạm dụng câu hỏi chung chung.
- Mỗi video chỉ theo **một tình huống** và một nhu cầu trung tâm; có điểm ngoặt hành động hoặc cảm xúc, không diễn đều từ đầu tới cuối.
- Thoại nói như người thật: có phản ứng, đối đáp, biến đổi nhịp, một chi tiết đời sống cụ thể; không biến thành danh sách công dụng.
- Sản phẩm là **một phần giải quyết vấn đề sử dụng thực** (tiện pha, hương vị, quy cách đúng nhãn), không có quyền năng giảm mỡ/chữa bệnh chỉ vì đối thủ nói vậy.
- Tránh trình tự máy móc `giơ hộp → xé gói → rót nước → kêu gọi mua` lặp lại giữa các video. Thay bằng tình huống có tiến triển và cử chỉ có động cơ.
- Luôn nói rõ đâu là thông tin nhãn, đâu là giả thuyết tâm lý khách hàng, đâu là công dụng đối thủ tự tuyên bố.
- Không chuyển các quy tắc riêng về thời lượng, số cảnh, công cụ dựng, nhân vật, bối cảnh từ AI nghiên cứu: AI biên kịch tuân SOP riêng.
- Không lưu toàn bộ ghi chép đối thủ, prompt hoặc kịch bản vào brief Caption. Caption chỉ nhận brief sản phẩm và brief video tại vị trí chính thức.

## Đường dẫn
- Phân tích nguồn: `/Kien_Thuc_San_Pham_Va_Doi_Thu/<San_Pham>/02_Nghien_Cuu_Doi_Thu/`.
- Handoff kỹ thuật theo sản phẩm: `/Kien_Thuc_San_Pham_Va_Doi_Thu/<San_Pham>/03_Chuyen_Giao_AI_Bien_Kich/`.
- Kỹ thuật dùng chung: `/Kien_Thuc_San_Pham_Va_Doi_Thu/Chien_Luoc_Quang_Cao_Chung/`.

## Bàn giao cho điều phối từ 19/11/2026

Chỉ mục điều phối dự án nằm tại `/conten/CHI_MUC_BO_NHO_CHUNG_2026-11-18.md`, mục 8. Khi có nguồn mới, ghi sản phẩm và phiên bản bao bì, ngày kiểm tra, dữ kiện nào thay đổi và tệp bàn giao liên quan. Chỉ đưa dữ kiện đủ căn cứ vào brief sản phẩm. Chuyển giả thuyết kể chuyện cho biên kịch để thử.
