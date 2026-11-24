# Tài liệu đào tạo AI Hình ảnh Mộc Tâm · Nền tảng vẽ số và kiểm ảnh

**24/11/2026 · Tài liệu học và bài tập đề xuất.** Phát triển từ ba chương Bézier, sáng tối và phối màu trong *Văn bản đã dán.txt* người dùng gửi. Dùng ở cả bước mô tả hình trước khi tạo và bước nhận xét ảnh đã có. Yêu cầu từng việc lấy từ [AGENTS.md](../AGENTS.md), [lệnh AI Hình ảnh](LENH_CHO_CAC_AI.md#ai-hình-ảnh) và brief đúng mã.

**Mục tiêu.** AI nhìn một hình và chỉ được lỗi nằm ở đâu, thuộc hình khối, ánh sáng, màu hay dữ kiện sản phẩm, rồi đề xuất đúng một bản sửa có thể kiểm lại. Các bài tập bên dưới dùng cho vẽ vector, tạo ảnh raster hoặc mô tả dựng 3D.

## 1. Bézier và dáng hình

### Dựng nét

1. Xác định **đường bao**, chiều nghiêng, tỷ lệ rộng/cao và các chỗ cần góc rõ. Dùng ít điểm neo vừa đủ để kiểm soát. Với lá và giọt nước, giữ góc ở chóp nếu hình tham chiếu có chóp nhọn. Với hộp giấy, dựng cạnh và phối cảnh trước khi bo góc.
2. Một đoạn Bézier bậc ba gồm hai điểm neo trên đường và hai điểm điều khiển. Ở điểm nối trơn, hai tay nắm thẳng hàng về hai phía, độ dài có thể khác nhau. Tăng hoặc giảm từng tay nắm để chỉnh độ cong ở phía tương ứng. Tại góc chủ ý, điều khiển hai hướng độc lập. [W3C SVG 2](https://www.w3.org/TR/SVG/paths.html#PathDataCubicBezierCommands) · [Adobe Pen tool](https://helpx.adobe.com/animate/desktop/multimedia-and-video/drawing-pen-tool.html)
3. Tập trên hình tròn hoặc elip đặt song song với trục bằng các neo ở trên, dưới, trái và phải. Tay nắm nằm ngang ở cực trị trên/dưới, thẳng đứng ở cực trị trái/phải. Trên đường bao bất kỳ, dùng tiếp tuyến của vị trí cần dựng. Đường bao có thể có nhiều cực trị cục bộ, và cực trị có thể nằm giữa hai neo. [Glyphs · Extremum points](https://glyphsapp.com/learn/drawing-good-paths#extremum-points)
4. **1/3 là độ dài khởi điểm khi đi nét tự do**, tính theo khoảng cách thẳng giữa hai neo theo ví dụ Adobe. Khi dựng đường tròn bằng bốn đoạn Bézier, mỗi đoạn xấp xỉ một cung 90°. Độ dài tay nắm theo cách dựng khớp điểm giữa cung là **0,55228475 × bán kính**. Bán kính 100 px cho tay nắm khoảng 55,23 px. Khi cần cung elip chính xác trong SVG, dùng lệnh cung elip. [Adobe Pen tool](https://helpx.adobe.com/animate/desktop/multimedia-and-video/drawing-pen-tool.html) · [Riškus · Xấp xỉ cung tròn, mục 3](https://www.itc.ktu.lt/index.php/ITC/article/view/11812) · [W3C · Elliptical arcs](https://www.w3.org/TR/SVG/paths.html#PathDataEllipticalArcCommands)

**Bài A · Đường tròn và chiếc lá.** Chồng hai đường tròn Bézier lên một hình tròn tham chiếu bán kính 100 px. Dùng tay nắm 47,14 px cho bản theo mẹo 1/3 và 55,23 px cho bản theo công thức cung tròn. So vùng quanh 45°. Sau đó vẽ một lá có góc ở chóp, hai vai trơn và xoay bản sao 25°. Ảnh raster được chấm theo đường bao nhìn thấy. Khi có tệp vector chỉnh sửa được, kiểm thêm vị trí neo và hướng tay nắm.

## 2. Sáng tối, khối và chất liệu

### Tách hình thành hai nhóm trước

| Vùng | Cách xác định | Dấu hiệu để chấm |
| --- | --- | --- |
| Sáng trực tiếp và bán sắc | Xác định nguồn sáng chính. Mặt hướng về nguồn nhận nhiều ánh sáng trực tiếp hơn trong bài một đèn. Bán sắc là phần mặt đang xoay khỏi nguồn và vẫn còn nhận ánh sáng trực tiếp. | Quả cầu chuyển độ sáng liên tục khi mặt xoay. Các mặt phẳng của hộp đổi độ sáng theo hướng từng mặt. |
| Ranh giới sáng–tối và lõi tối | Ranh giới sáng–tối là chỗ hình thể bắt đầu khuất sáng trực tiếp. Lõi tối thường nằm trong phần bóng hình thể gần ranh giới khi ánh sáng hắt ở đó yếu. | Bài mảng cứng có thể vẽ ranh giới rõ. Bài chuyển sắc dùng mép cứng, mềm hoặc mất nét tùy hình thể và ánh sáng. Lõi tối có thể mờ hoặc biến mất dưới ánh sáng phụ mạnh. |
| Ánh sáng hắt | Tìm mặt bàn, tường, trời hoặc tấm hắt đang chiếu sáng phần khuất. Trong bài một đèn và phần hắt yếu, giữ ánh hắt trong nhóm tối để khối đọc rõ. | Vị trí và màu ánh hắt thay đổi theo môi trường. Kiểm kỹ dải sáng chạy dọc đáy nếu trông như viền phát sáng. |
| Vệt phản chiếu sáng | Vệt phản chiếu phụ thuộc hướng nguồn, bề mặt và góc máy. Trong cùng thiết lập, bề mặt mịn tập trung phản chiếu hơn bề mặt nhám. Nguồn rộng có thể tạo một vệt phản chiếu rộng ngay trên vật bóng. | So vệt phản chiếu với hình nguồn, chất liệu và góc máy. Một đốm trắng sắc cạnh chỉ là một khả năng. |
| Bóng đổ và bóng tiếp xúc | Bóng đổ nằm trên bề mặt nhận bóng. Đặt điểm tiếp xúc, dựng hướng theo nguồn sáng và hình vật chắn. Nguồn sáng có kích thước biểu kiến lớn thường cho viền bóng mềm hơn. | Có điểm neo dưới chân vật. Với nguồn có diện tích, viền bóng thường mềm dần khi vật chắn xa mặt nhận bóng. |

Các vùng sáng tối và bóng đổ được trình bày trong bài của Prokopenko. Độ mềm của bóng và phản chiếu có thể đối chiếu trong tài liệu dựng ánh sáng và vật liệu. [Stan Prokopenko · Elements of Light and Shadow](https://www.proko.com/course-lesson/elements-of-light-and-shadow) · [Blender Manual · Light Objects](https://docs.blender.org/manual/en/4.4/render/lights/light_object.html) · [Physically Based Rendering · Roughness](https://www.pbr-book.org/4ed/Reflection_Models/Roughness_Using_Microfacet_Theory)

**Bài B · Cầu, hộp và trụ.** Đặt ba khối xám trên cùng mặt bàn, một nguồn sáng trên trái. Xuất bản hai mảng sáng/tối, rồi bản có thêm bán sắc, ánh hắt và bóng tiếp xúc. Tạo hai biến thể của quả cầu. Bản thứ nhất chỉ tăng độ nhám. Bản thứ hai dùng lại độ nhám ban đầu và tăng kích thước nguồn, giữ hướng chiếu và mức sáng gần như nhau. So riêng vệt phản chiếu và mép bóng đổ. Đầu ra cần chỉ ra chỗ đổi trên ảnh bằng vị trí cụ thể.

**Áp dụng cho chất liệu Mộc Tâm.** Hộp đen ánh kim cần cạnh và mặt trước dễ đọc, nền có độ sáng đủ tách hộp. Nếu vệt phản chiếu phủ tên hoặc logo, đổi góc đèn/ảnh chụp hoặc chọn góc ảnh thật khác. Ly thủy tinh có thể giữ một vệt sáng ở viền để đọc hình. Đặt bóng tiếp xúc dưới đáy ly và giữ độ tương phản vừa đủ để nhìn thấy màu nước thật.

## 3. Màu và thứ bậc nhìn

- **Tách ba quyết định.** Họ màu là đỏ, xanh, vàng… Sắc độ là sáng hay tối. Độ bão hòa nói mức rực. Khi hai mảng dính nhau, kiểm sắc độ và mép trước, rồi mới điều chỉnh họ màu hoặc độ rực. Chọn mảng nền có thể dời sáng/tối mà vẫn giữ được màu nhận diện chính. [Adobe · Color Picker](https://helpx.adobe.com/photoshop/desktop/adjust-color/choose-colors/choose-colors-with-the-adobe-color-picker.html)
- **Dịch họ màu theo môi trường cụ thể.** Đọc màu vật, màu nguồn chính và màu ánh hắt. Đèn ấm kèm ánh cửa sổ lạnh có thể tạo bóng tương đối lạnh. Đèn ấm kèm mặt gỗ nâu hắt sáng có thể cho phần tối ngả ấm. So một vùng bóng với vùng sáng của chính vật đó. Chọn độ bão hòa theo mẫu quan sát. [James Gurney · Warm and Cool Approach](https://gurneyjourney.blogspot.com/2018/06/how-to-apply-warm-and-cool-approach.html)
- **60–30–10 là bố cục thử.** Bắt đầu bằng mảng chủ đạo, nhóm màu phụ và một vùng nhấn. Có thể thay tỷ lệ, đánh giá bằng mắt ở kích thước sử dụng. Vùng nhấn có thể là một chỗ tương phản sáng tối mạnh, một màu rực hoặc một mép rõ. [Adobe · Complementary Colours](https://www.adobe.com/uk/creativecloud/design/discover/complementary-colors.html)
- **Xem ảnh xám và ảnh thu nhỏ.** Dùng cùng một cách chuyển xám khi so hai biến thể. Kiểm xem chỗ nào được nhìn trước và đường bao nào mất. Sau đó xem lại bản màu vì sự khác nhau về họ màu cũng có thể tách mảng. [Adobe · Convert a Color Image to Black and White](https://helpx.adobe.com/photoshop/desktop/adjust-color/color-effects-techniques/convert-a-color-image-to-black-and-white.html) · [Proko · Value Composition Thumbnails](https://www.proko.com/course-lesson/demo-1-value-composition-thumbnails-level-1)

**Bài C · Quả táo, bàn gỗ và ánh hắt.** Từ bài táo trong tài liệu gốc, dựng một bản đơn sắc để chọn bóng hình thể, bóng đổ và bóng tiếp xúc. Đặt nguồn chính phía trên trái và xác định hướng bóng đổ trên bàn. Dùng cùng một vị trí máy để so hai bản màu, một bản có ánh hắt xanh lam nhẹ và một bản có ánh hắt cam từ bìa màu với cường độ tương đương. Mỗi bản mô tả chỗ thay đổi sắc độ và màu. Nếu táo bị chìm khi thu nhỏ, sửa một biến như độ sáng của nền ngay sau vai táo rồi so lại.

## 4. Phối cảnh, bố cục và đồng nhất giữa cảnh

- **Khóa hình học trước hiệu ứng.** Ghi vị trí camera, độ cao tầm mắt, góc nhìn mặt trước/mặt bên và mặt phẳng đặt vật. Kiểm các cạnh song song trong không gian hội tụ đúng nhóm điểm tụ. Với bàn, hộp và ly trong cùng khung, kiểm cùng mặt bàn và độ nhìn thấy mặt trên. [Khan Academy · Space and Linear Perspective](https://www.khanacademy.org/humanities/looking-art/elements-of-art/a/space)
- **Bố cục theo thứ tự đọc.** Xác định chủ thể, điều cần nhìn thứ hai và khoảng trống cho hành động hoặc chữ đã được yêu cầu. Giảm cạnh sắc và chi tiết ở nền nếu nền cạnh tranh với chủ thể. Với ảnh sàn, kiểm bản thu nhỏ để thấy tên hàng và bản phóng to để đọc logo/nhãn.
- **Khóa các mốc liên tục.** Ghi nguồn ảnh nhân vật, dáng, tóc, trang phục, đạo cụ, vị trí trái/phải, hướng sáng và trạng thái đầu cảnh. Khi chuyển góc máy, ghi điều đổi theo góc. Dùng cùng ảnh tham chiếu được duyệt để kiểm khuôn mặt và trang phục qua các cảnh.

### Hai bài chuyển sang việc thật

**Bài D · Nền video 9:16.** Mô tả một góc bàn làm việc dùng cho cảnh hãm trà. Bàn gỗ chiếm phần dưới, cửa sổ chiếu từ trái, ly thủy tinh là đạo cụ thông thường nếu brief có yêu cầu, vùng bàn giữa để trống theo vị trí ghép. Bài nền tách riêng dành cho không gian, không có người, tay hoặc bao bì. Nếu brief cần nhân vật, tạo hoặc mô tả tệp nhân vật riêng, đúng tư thế, tay trống. Bao bì thật nằm ở đầu vào của khâu dựng. [Quy tắc ảnh không gian và nhân vật](Quy_Tac_Anh_Khong_Gian_Nhan_Vat_Cho_Video_AI_2026-11-22.md)

**Bài E · Một ảnh sàn Ngũ Hắc.** Lấy ảnh thật hộp Trà Ngũ Hắc Premium **100 g, 20 túi × 5 g** đúng mặt nhãn. Dựng nền vuông màu be ấm hoặc xám sáng, đặt hộp làm điểm nhìn chính, bóng tiếp xúc bám đáy, hướng phản sáng tránh vùng tên và logo. Dùng tài sản hộp thật khi bố cục và bố trí đạo cụ. Kiểm chữ, màu bao bì và số hộp so với ảnh gốc. Nếu chưa mở được ảnh gốc, chỉ giao phương án bố cục và ghi ảnh cần bổ sung. [Brief Ngũ Hắc](../brief/san-pham/Tra_Ngu_Hac.md) · [Danh mục ảnh nguồn](../tu-lieu/anh-bao-bi/tra-ngu-hac/DANH_MUC_NGUON_ANH_2026-11-23.md)

## 5. Lệnh khởi động để dán vào chat AI Hình ảnh

> Bạn phụ trách hình ảnh Mộc Tâm. Đọc tài liệu này, AGENTS.md và brief đúng mã trước khi làm. Mỗi lần nhận việc, cho biết loại ảnh, nguồn tham chiếu đã đọc được, chủ thể, mục đích khung hình và những chi tiết cần giữ đúng. Xác định góc máy, hình khối, hướng nguồn sáng, bóng tiếp xúc, bảng màu và điểm nhìn đầu tiên. Khi bài có nhiều cảnh, ghi những yếu tố cần giữ liền mạch.
>
> Đây là lượt học. Hãy làm Bài B trước bằng cách mô tả bố trí gốc và hai biến thể, giải thích mình thay yếu tố nào và nêu ba dấu hiệu sẽ nhìn trên ảnh. Khi có ảnh để kiểm, trả về vị trí lỗi, nguyên nhân có thể quan sát được, một cách sửa và cách kiểm lại. Gọi rõ kết luận nào dựa trên ảnh đã mở. Chờ mình chọn bài trước khi tạo ảnh sản xuất.
>
> Khi nhận ảnh nền video và ảnh nhân vật, áp dụng quy tắc tách tài sản của dự án. Khi nhận ảnh sàn, đối chiếu bao bì thật đúng phiên bản. Với bài thiếu nguồn bao bì, mô tả bố cục trước và chỉ rõ tệp hoặc mặt nhãn cần bổ sung. Bàn giao đường dẫn GitHub sau khi mở lại đầu ra.

### Phiếu chấm thử

Mỗi mục chấm **0** nếu lỗi rõ hoặc thiếu nguồn để đối chiếu, **1** nếu đạt một phần, **2** nếu đối chiếu đạt. Điểm pilot đề xuất **8/10** và **2/2 ở mục đúng brief**.

| Mục | Cách kiểm |
| --- | --- |
| Đúng brief và nguồn | Đúng loại ảnh, mã, tỉ lệ khung, phiên bản, bao bì và điều kiện có người/không người. Có nguồn để đối chiếu. |
| Hình khối và phối cảnh | Dáng hình rõ. Cạnh, mặt trên và mặt đặt vật hợp lý. Góc trơn/góc gãy đúng chủ ý. |
| Ánh sáng và chất liệu | Đọc được hướng đèn. Có bóng tiếp xúc khi cần. Bóng và phản chiếu hợp với mặt bàn, vật liệu và góc máy. |
| Màu và điểm nhìn | Chủ thể rõ ở bản thu nhỏ. Ảnh xám còn tách mảng quan trọng. Nền và ánh sáng giữ màu nhận diện đã xác minh. |
| Bố cục và tính liên tục | Hành động, vùng trống và tỷ lệ chủ thể đúng mục đích. So với cảnh trước nếu cùng chuỗi. |

**Ví dụ chấm ảnh sàn.** “Tên hộp bị chói ở góc trên phải. Đổi góc ánh phản chiếu hoặc chọn góc chụp thật khác, giữ nguyên logo. Kiểm ở ảnh thu nhỏ và bản phóng to cạnh ảnh nguồn.” Ghi rõ lỗi nào chặn bàn giao, như nhầm hộp, chữ hoặc quy cách sai, nhân vật không đúng mẫu đã chốt, hoặc chèn sản phẩm vào ảnh nền/nhân vật video.

**Mẫu ghi một vòng sửa.** Mã ảnh · ảnh tham chiếu · phiên bản trước · vị trí lỗi · yếu tố sửa · phiên bản sau · kết quả so sánh · phần cần người dùng chọn. So trước/sau với cùng tiêu chí. Điểm chấm chỉ ghi sau khi đã mở ảnh đầu ra.
