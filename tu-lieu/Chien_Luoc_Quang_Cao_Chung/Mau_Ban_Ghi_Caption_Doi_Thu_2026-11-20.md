# MẪU GHI NHẬN CAPTION QUẢNG CÁO ĐỐI THỦ — DỰ ÁN CONTEN

**Ngày tạo:** 20/11/2026 (giờ Việt Nam)  
**Phụ trách:** AI Nghiên cứu  
**Trạng thái:** Nháp — mẫu thu thập dữ liệu theo yêu cầu người dùng; **không sửa quy chuẩn chung** trong `AGENTS.md`.  
**Số caption đối thủ được xác minh và nhập mới khi tạo tệp:** **0**. Không được suy ra từ hồ sơ phân tích video đã có rằng caption gốc cũng đã được xem.

## Phân biệt loại nguồn

- **CAPTION BÀI ĐĂNG / VIDEO:** Chữ mô tả bài đăng thật sự hiển thị trên trang có ID/URL cụ thể.
- **MÔ TẢ GIAN HÀNG:** Nội dung trang sản phẩm/Shopee/TikTok Shop; **không gọi là caption của một video**.
- **CHỮ TRÊN VIDEO / PHỤ ĐỀ:** Văn bản hiện trong khung hình, ghi riêng.
- **LỜI THOẠI / KỊCH BẢN:** Chỉ xác nhận khi đã nghe hoặc phiên âm được nguồn; không suy ra từ caption.
- **[GIẢ THUYẾT]:** Phân tích chủ đề/ý định thuyết phục của AI, không phải lời người bán.

## Mẫu thông tin cho mỗi caption

- **Mã:** CAP-<nhóm sản phẩm>-<YYYYMMDD>-<STT>; ghi đúng mã/URL video liên kết nếu có. Không cấp mã hai lần cho cùng URL/video ID.
- **Nhóm sản phẩm/nhãn/phiên bản:** ... / [CẦN XÁC MINH] nếu chưa đủ dữ kiện.
- **Nguồn và bằng chứng:** URL bài đăng gốc, ID video/bài, tài khoản, nền tảng; ngày đăng nếu tìm được, ngày truy cập và tình trạng xem.
- **Mức xác minh:** Đã đọc caption trên bài gốc / chỉ thấy đoạn trích lập chỉ mục / chỉ thấy mô tả gian hàng / không truy cập được. Khi không đọc được: **[CHƯA XÁC MINH CAPTION]**.
- **Mở đầu/đoạn then chốt:** trích rất ngắn, cần thiết và ghi rõ là chữ thật đã nhìn thấy; phần còn lại diễn giải độc lập, không sao chép toàn bộ caption của đối thủ.
- **Cấu trúc caption:** câu mở → thông tin/lập luận → bằng chứng hoặc thao tác được nhắc đến → CTA.
- **Đặc điểm ngôn ngữ:** cách xưng hô, giọng điệu, độ dài tương đối, mức độ cảm xúc, emoji, nhịp câu, khẩn cấp/tò mò/hài hước.
- **Từ khóa/hashtag:** ghi hashtag xác minh được (đối với đoạn dài, chỉ chọn các hashtag tiêu biểu) và nhóm từ khóa SEO; không bịa hashtag.
- **Ưu đãi/giá/công dụng:** để dưới **[ĐỐI THỦ TUYÊN BỐ]**, có ngày, tuyệt đối không coi là thông tin của Mộc Tâm.
- **Số liệu tương tác:** lượt xem/like/bình luận chỉ khi thấy tại thời điểm kiểm tra; ghi giờ/ngày và nguồn; không diễn giải thành doanh số.
- **Giả thuyết kỹ thuật nội dung:** cơ chế thu hút, điều khác biệt, đối tượng có thể hướng đến; gắn **[GIẢ THUYẾT CHIẾN LƯỢC]**.
- **Chuyển giao:** gợi ý cơ chế có thể học cho AI Nội dung/AI Kịch bản; phần nội dung được chuyển phải dựa trên brief sản phẩm chính thức và tránh sao chép lời đối thủ.
- **Tình trạng:** Nháp / Chờ đối chiếu / Đã chốt; tệp/commit nguồn liên quan, điểm chưa xác minh.

## Nơi lưu bản ghi thật

Tạo hoặc bổ sung bản ghi trong tệp nghiên cứu của **đúng nhóm sản phẩm** tại:
- `tu-lieu/Tra_Thao_Moc_Ba_Kich/02_Nghien_Cuu_Doi_Thu/`
- `tu-lieu/Bot_Yen_Mach_Hat_Chia/02_Nghien_Cuu_Doi_Thu/`
- `tu-lieu/Bot_Rau_Ma_Dau_Xanh/02_Nghien_Cuu_Doi_Thu/`
- `tu-lieu/Ca_Phe_Ezim_Coffee/02_Nghien_Cuu_Doi_Thu/`

Đầu ra cho AI sáng tạo thuộc `03_Chuyen_Giao_AI_Bien_Kich/` của sản phẩm, chỉ chứa insight và liên kết chứng cứ. **Không lưu caption thô đối thủ vào `brief/san-pham/`, `brief/video/` hay `00_Dong_Bo_AI_Caption`.**

## Trạng thái dữ liệu khi khởi tạo

- **[QUAN SÁT TỪ GITHUB]** Đã có hồ sơ nguồn và phân tích cấu trúc quảng cáo/video ở các thư mục nghiên cứu đối thủ cho 4 nhóm.
- **[CẦN XÁC MINH]** Caption bài đăng gốc tương ứng với từng video chưa được kiểm kê theo cấu trúc này. Các tệp nghiên cứu đang có nhiều thông tin mô tả gian hàng, không đủ căn cứ coi là caption video.
- **Chưa ghi nhận caption mới** từ các nguồn công khai trong lần tạo biểu mẫu này.

## Chống trùng và giới hạn

Đối chiếu URL chuẩn và ID video trước khi thêm. Mỗi mẫu có nguồn, ngày, trạng thái truy cập; cập nhật mẫu cũ khi có bằng chứng mới, không nhân bản. Đối với tác phẩm đối thủ tìm thấy bên ngoài, chỉ lưu trích dẫn ngắn hợp lý cùng phần diễn ý và phân tích độc lập; không tạo bản chép đầy đủ caption/kịch bản của họ. Nếu video do người dùng trực tiếp cung cấp để nghiên cứu và có âm thanh kiểm chứng, có thể lưu bản chép lời theo hướng dẫn riêng, không tự coi văn bản trong video là caption bài đăng.
