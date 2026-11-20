# MẪU — NHẬN ẢNH ĐẦU VÀO VIDEO / BÀN GIAO AI HÌNH ẢNH

> **Mẫu**, không phải video đã sản xuất. Sao chép vào thư mục theo mã video và điền từ nguồn thực tế; không xóa các điểm [CẦN XÁC MINH] nếu chưa có chứng cứ.

## A. Tiếp nhận việc — AI Hình ảnh

- **Mã việc GitHub Issue:** ...
- **Mã video:** VIDEO-...
- **Sản phẩm:** ...
- **Phiên bản bao bì / ảnh hộp / ảnh gói:** đường dẫn thực + ngày xác nhận; thiếu thì **[CẦN XÁC MINH]**
- **Brief sản phẩm (đúng mã):** `brief/san-pham/...`
- **Kịch bản đã chốt phiên bản:** `kich-ban/...` + commit
- **Brief video:** `brief/video/...`
- **Nguồn tham khảo/mẫu do người dùng gửi:** tệp/đường dẫn thực; không tuyên bố đã đọc khi chưa xem
- **Trạng thái:** Nháp / Chờ đối chiếu / Đã chốt
- **Phạm vi:** [ ] Chỉ không gian/sản phẩm, KHÔNG người; [ ] Có người/nhân vật (ghi số lượng, yêu cầu nhất quán)
- **Phong cách/không gian theo brief:** ... (AI Hình ảnh quyết định chi tiết thiết kế trong phạm vi yêu cầu)
- **Cấm sinh nội dung:** `TEXT OVERLAY: NONE`, bao bì giả, công dụng mới, giá/ưu đãi tự bịa

## B. Yêu cầu tối thiểu theo cảnh (AI Kịch bản bàn giao)

| Ảnh | Thời điểm | Ý nghĩa/hành động của cảnh | Sản phẩm & đạo cụ bắt buộc | Có/không có nhân vật | Mức ảnh cần tạo |
|---|---|---|---|---|---|
| Cảnh 01 | 0–8s | ... | ... | ... | 9:16 |
| Cảnh 02 | 8–16s | ... | ... | ... | 9:16 |
| Cảnh 03 | 16–24s | ... | ... | ... | 9:16 |
| Cảnh 04 | 24–32s | ... | ... | ... | 9:16 |
| Cảnh 05 | 32–40s | ... | ... | ... | 9:16 |

**Đường dẫn ảnh dự kiến** không được coi là ảnh đã tồn tại.

## C. AI Hình ảnh tạo và kiểm

| Mục | Tệp hoặc bằng chứng thực | Trạng thái | Ghi chú/chờ xác minh |
|---|---|---|---|
| Ảnh bối cảnh chủ đạo | ... | ... | ... |
| Ảnh tham chiếu nhân vật (chỉ khi có người) | ... | ... | ... |
| Ảnh 01 (9:16) | ... | ... | ... |
| Ảnh 02 (9:16) | ... | ... | ... |
| Ảnh 03 (9:16) | ... | ... | ... |
| Ảnh 04 (9:16) | ... | ... | ... |
| Ảnh 05 (9:16) | ... | ... | ... |

**Checklist AI Hình ảnh:** đã mở kiểm ảnh thực, đúng gói/hộp phiên bản, không sai chữ/logo, đúng số sản phẩm, đúng tỷ lệ 9:16, đồng bộ không gian/nhân vật, đúng có/không có người, từng ảnh phù hợp điểm đầu cảnh, `TEXT OVERLAY: NONE`, không gợi tuyên bố sản phẩm chưa xác minh.

## D. Bàn giao

- **Đã tạo tệp:** chỉ khi có ảnh/tệp thực và liên kết.
- **Đã kiểm ảnh:** chỉ khi đã mở và đối chiếu trực quan các ảnh thực.
- **Liên kết GitHub commit + phiếu:** ...
- **Điểm còn chờ:** ...
- **Khâu nhận:** AI Điều phối → AI Kịch bản/AI tạo prompt-video; chờ xác nhận từ người nhận.
- **Giữ nguyên mã video nếu sửa ảnh cùng kịch bản.**
