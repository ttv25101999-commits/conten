# Sổ kết quả học AI Mộc Tâm

Trình bài và trạng thái chờ duyệt trong chat. Ghi hoặc cập nhật mục trong sổ sau khi người dùng trực tiếp duyệt phiên bản tương ứng và xác nhận trạng thái. Người dùng quyết định **Đạt bài**. Kết quả chỉ áp dụng cho đúng phiên và phạm vi đã kiểm. Đọc được tài liệu, làm được bài tập và áp dụng vào việc thật được ghi bằng bằng chứng tương ứng. [Mẫu chấm](BAI_THUC_HANH.md#mẫu-ghi-bài-và-chấm)

## Kiểm tra trong Codex ngày 24/11/2026

Ba phiên kiểm tra đọc thư viện từ GitHub và thực hiện sáu tình huống biến thể. Các bài dùng dữ kiện mô phỏng dạng chữ. [Phiên bản thư viện đã dùng](https://github.com/ttv25101999-commits/conten/commit/52876c8eac2270dcbb9ae9b09ef8a5464fa79f9f)

| Vai trò | Tình huống biến thể | Kết quả quan sát | Điểm kiểm thử nội bộ |
| --- | --- | --- | --- |
| AI Điều phối | Storyboard đúng mã A, ảnh bìa tên B, caption nháp và tin báo đăng thiếu URL. | Giữ đúng trạng thái từng mục. Yêu cầu ảnh bìa và caption đúng mã, cũng như URL hoặc ID bài đăng kiểm được trước khi ghi đã đăng. | **3/3 tiêu chí** |
| AI Nghiên cứu | Người bán nêu 220 ml và “tóc đen”, PDF ghi lượng nước và tỷ lệ phối trộn khác. | Dùng 250–300 ml, 95–100°C và 7–10 phút theo nhãn hộp 100 g. Ghi riêng PDF và lời người bán. Đề xuất lật hộp đọc nhãn rồi minh họa hãm trà theo nguồn đã chốt. | **3/3 tiêu chí** |
| AI Nội dung | Viết cho người quen uống nước gạo lứt, giới hạn cả ba ý vào một góc bếp. | Dùng ba cách kể gồm mở dần thông tin trên hộp, lần ngược cách pha và tạm gập máy để nghỉ. Chọn thử cách kể ngược và đo tỷ lệ còn xem tới khung tiết lộ túi lọc. | **3/3 tiêu chí** |
| AI Kịch bản | Lên ý trong bếp nhỏ. Ở lượt tiếp theo, người thử chỉ gửi “4”. | Lượt đầu trả năm ý, có năm tình huống khác nhau. Lượt sau chỉ trả đúng năm dòng **Vóc dáng**, **Trang phục**, **Phong cách hình ảnh**, **Giọng điệu và mức độ táo bạo**, **Chi tiết khác**, để trống cả năm ô. | **3/3 tiêu chí** |
| AI Caption | Hai brief mô phỏng có CTA khác nhau. Clip cần viết đang ở bản kịch bản. | Chọn đúng mã, ghi Nháp, viết ba phương án, mỗi phương án có bốn hashtag và CTA “Xem thành phần trên hộp.” Các góc lần lượt là thành phần, quy cách và khung mở. | **3/3 tiêu chí** |
| AI Hình ảnh | Đổi nguồn sáng sang phải, người chỉ lộ trong kính, bao bì giả ở vùng dành để ghép sau. Ảnh sàn có ảnh dựng tham khảo. | Chỉ dẫn bỏ người phản chiếu và bao bì giả, giữ vùng ghép, đổi hướng bóng đổ chính sang trái, thêm bóng tiếp xúc sát đáy. Đề xuất bố cục ảnh sàn nháp và xác định cần ảnh thật cận mặt trước đúng hộp. | **3/3 tiêu chí** |

**Phạm vi.** Các phản hồi mô phỏng đáp ứng tiêu chí trong lần kiểm thử nội bộ. Mục Hình ảnh kiểm qua mô tả sửa lỗi, khả năng tạo và soát ảnh thành phẩm cần được đánh giá trên ảnh đầu ra.

## Chat chuyên môn do người dùng vận hành

**24/11/2026.** Đã có thư viện và bài thực hành cho sáu vai trò. Bài nộp từ chat chuyên môn ghi **Chờ người dùng duyệt** cho đến khi người dùng trực tiếp xác nhận.


### HA-01 · AI Hình ảnh · 24/11/2026

- Phiên: chat chuyên môn do người dùng trực tiếp giao bài.
- [Bài nộp HA-01](bai-nop/HA-01_AI_Hinh_Anh_2026-11-24.md) — bài bằng chữ theo tình huống giả định; nguồn và phiên bản ghi trong bài.
- Ba tiêu chí đối chiếu: phát hiện hộp/tay và giữ vùng ghép; bóng đổ chính về phải, bóng tiếp xúc sát đáy ly; yêu cầu ảnh thật cận mặt trước đúng phiên bản cho ảnh sàn.
- Người dùng trực tiếp xác nhận bài viết HA-01: “được rồi duyệt” ngày 24/11/2026, 09:43 giờ Việt Nam. **Trạng thái bài viết HA-01: Đạt bài.**
- Kiểm ứng dụng thực tế ngay sau đó: người dùng kết luận “không đạt” ba ảnh mẫu Trà Ngũ Hắc vì AI tự vẽ lại bao bì. **Ứng dụng vào việc thật: Không đạt**, không được ghi đã áp dụng thành công. Xem [ghi nhận tại phiếu #28](https://github.com/ttv25101999-commits/conten/issues/28#issuecomment-7120584071). Phạm vi duyệt bài viết không đồng nghĩa duyệt ảnh sản xuất.


### KB-TRAIN-20261124-01 · AI Kịch bản · 24/11/2026

- Phiên: chat AI Kịch bản do người dùng trực tiếp giao bài thực hành KB-01 đến KB-07 theo giáo trình nâng cao.
- [Bài nộp đã được duyệt phiên bản](bai-nop/KB-TRAIN-20261124-01_AI_Kich_Ban_2026-11-24.md) — gồm bảy bài mô phỏng và ghi chú nguồn, phiên bản hộp Trà Ngũ Hắc Premium 100g.
- Người dùng xác nhận **“duyệt”** ngày 24/11/2026 đối với bản bài nộp đã trình trong chat. Đã lưu lên GitHub tại commit [2841d3de8561](https://github.com/ttv25101999-commits/conten/commit/2841d3de8561fd308a92d70009d5df870f821bfe).
- **Trạng thái:** Đã duyệt bản nộp để lưu; **chờ AI Training chấm riêng theo ba tiêu chí từng bài KB-01 đến KB-07**. Chưa có bằng chứng người dùng hoặc AI Training xác nhận kết quả **Đạt bài** cho bộ này.
- Giới hạn: tình huống mô phỏng bằng văn bản; chưa có đo thời lượng audio thực, video thành phẩm hoặc kết quả thử nghiệm hiệu suất.
