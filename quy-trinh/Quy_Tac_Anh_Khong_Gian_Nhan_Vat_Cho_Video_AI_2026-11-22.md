# Quy tắc khóa — AI Hình ảnh: Chỉ tạo bối cảnh và nhân vật cho video AI

**Nguồn chốt:** Người dùng trực tiếp, 22/11/2026, phản hồi ở `VIDEO-CGL-004`: “tôi không muốn bạn thêm ảnh sản phẩm vào đó là nguyên tắc cốt lõi. chỉ cần tạo bối cảnh không gian và nhân vật thôt”.

**Trạng thái:** **ĐÃ CHỐT theo người dùng.** Áp dụng cho **ảnh bố cục/không gian và ảnh nhân vật đầu vào video**; **không thay đổi** quy trình 9 ảnh sản phẩm + 3 combo trên sàn thương mại điện tử, nơi sản phẩm là chủ thể bắt buộc.

## Quy tắc bắt buộc

1. **Ảnh nền không gian:** chỉ tạo bối cảnh/ánh sáng/phòng/bàn/đạo cụ thông thường phù hợp kịch bản; **không tạo bất kỳ sản phẩm bán hàng nào** (hộp, gói, chai, túi có nhãn hoặc hình ảnh bao bì), kể cả hình có chữ giả. Không có nhân vật nếu người dùng yêu cầu ảnh nền riêng.
2. **Ảnh nhân vật:** tạo nhân vật đúng giới tính, trang phục, độ tuổi, thái độ, tư thế theo kịch bản; **không cầm, đặt cạnh, giới thiệu hay chèn sản phẩm nào**. Ưu tiên ảnh nền trong suốt để ghép với bối cảnh khi cần. Không tự động thay đổi nhân vật giữa các cảnh.
3. **Sản phẩm chỉ liên kết/ghép khi dựng video** từ tài sản sản phẩm thật đúng phiên bản do khâu dựng được cung cấp. AI Hình ảnh không tự biến công đoạn đó thành vẽ bao bì hoặc chèn hình sản phẩm vào ảnh nền/nhân vật.
4. Không tạo logo, bảng quảng cáo, chữ chạy, phụ đề hoặc nhãn sai. **TEXT OVERLAY: NONE** cho ảnh đầu vào video. Cho phép đạo cụ đời thường như cốc trống, bình nước, bàn trà nếu phù hợp; **đạo cụ không được có hình/nhãn sản phẩm bán hàng**.
5. Khi kịch bản yêu cầu “cầm hộp/đưa mặt nhãn” thì ở bước ảnh nhân vật **chỉ diễn tả cử chỉ tay/vị trí chừa chỗ ghép**; **không chèn hộp giả**. Ghi rõ cách ghép cho khâu tạo video nếu cần.
6. **QA bắt buộc:** kiểm không có hộp/gói/nhãn/ảnh sản phẩm, kiểm giới tính/biểu cảm, kiểm định dạng 9:16, tính liên tục không gian và nhân vật. Ảnh nào còn sản phẩm phải **loại khỏi kết quả**, không sử dụng làm chuẩn và không giao cho video.

## Minh chứng VIDEO-CGL-004

- Phiếu: [Issue #20](https://github.com/ttv25101999-commits/conten/issues/20); người dùng gửi kịch bản nguyên văn “một người đàn ông Việt Nam trưởng thành” xuyên 5 cảnh.
- Sai sót trước sửa: nhiều ảnh nhân vật nam tự sinh hộp cà gai leo màu xanh–trắng **sai bao bì**, không được dùng.
- Ảnh nền đã tạo riêng trong vùng ChatGPT: `/mnt/data/VIDEO-CGL-004/01-nen-boi-canh-khong-nguoi.png` (941×1672, RGB).
- Ảnh nhân vật nam đã tạo riêng trong vùng ChatGPT: `/mnt/data/VIDEO-CGL-004/02-nhan-vat-nam-khong-san-pham.png` (941×1672, RGBA, alpha trong suốt).
- **Trạng thái:** 02 PNG tạo và kiểm trong phiên ChatGPT. **Chưa phải đã upload file PNG lên GitHub.** Không coi các ảnh nam cầm hộp AI tự tạo trước đó là mẫu đã duyệt.

**Khâu nhận:** AI Điều phối → AI Prompt/video; nhận 2 ảnh tách biệt từ chat và bổ sung tài sản sản phẩm thật ở bước dựng video khi có.
