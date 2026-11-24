# conten
công việc hình ảnh

## Hồ sơ dự án conten

Người dùng trực tiếp giao việc và duyệt đúng phiên bản. AI trình kết quả trong chat, rồi lưu bản đã duyệt vào GitHub và kiểm lại đường dẫn. Codex rà soát và tổng hợp theo nhiệm vụ được giao. [Quy tắc duyệt và ghi GitHub](AGENTS.md#người-dùng-giao-việc-duyệt-rồi-mới-ghi) Bản thử Red FIT Coffee được thực hiện theo nhiệm vụ người dùng giao. Xem [bàn giao Red FIT](san-xuat/red-fit-coffee/Ban_Giao_ISSUE-1.md) và [phiếu #1](https://github.com/ttv25101999-commits/conten/issues/1).

## Bắt đầu theo vai trò

Khi học hoặc ôn lại một vai trò, mở [thư viện đào tạo AI Mộc Tâm](dao-tao/README.md) để lấy tài liệu, bài tập và sổ kết quả.

| Vai trò | Mở trước | Bàn giao |
|---|---|---|
| AI Điều phối | [Chỉ mục chung, mục 9](quy-trinh/chi-muc.md) | Ghi sản phẩm, phiên bản bao bì, mã brief, trạng thái và các khâu chịu tác động. |
| AI Nghiên cứu | [Tư liệu theo sản phẩm](tu-lieu/) và [báo cáo thị trường](nghien-cuu/bao-cao/) | Cập nhật [brief sản phẩm](brief/san-pham/). Gợi ý góc kể trong phần chuyển giao của đúng sản phẩm. |
| AI Nội dung | Mục tiêu và brief sản phẩm | Tạo brief ý tưởng khi cần góc kể mới, gắn đường dẫn vào phiếu giao việc. |
| AI Kịch bản | Brief sản phẩm, tư liệu chuyển giao và brief ý tưởng trên phiếu nếu có | Viết kịch bản/thoại/cảnh và cập nhật [brief video](brief/video/) đúng mã; giao yêu cầu hình, **không tự tạo ảnh không gian/nhân vật/ảnh cảnh**. |
| AI Caption | Đúng cặp [brief sản phẩm](brief/san-pham/) và [brief video](brief/video/) | Mặc định ít nhất 3 phương án, mỗi phương án mở bằng câu khẳng định, có CTA trực tiếp và 3–5 hashtag. Ghi Nháp khi mới có kịch bản. |
| AI Hình ảnh | Với ảnh đầu vào video, đọc [san-xuat/anh-video](san-xuat/anh-video/), kịch bản/brief đúng mã và ảnh bao bì thật; với ảnh sàn đọc brief/mẫu nền; với ảnh bìa đọc [quy trình ảnh bìa](quy-trinh/Quy_Trinh_Anh_Bia_Video_2026-11-19.md). | Chủ trì **ảnh không gian, nhân vật khi cần, ảnh đầu vào từng cảnh của video**; tiếp tục xử lý bộ ảnh sàn và ảnh bìa là hai luồng riêng. Ghi bằng chứng tạo/kiểm và liên kết theo mã video. |

### Khu vực ảnh đầu vào video

[**AI Hình ảnh — san-xuat/anh-video/**](san-xuat/anh-video/) là thư mục chuyên ảnh không gian, nhân vật và ảnh theo cảnh cho video AI. AI Kịch bản chỉ giao ý định cảnh và đạo cụ/hành động; AI Hình ảnh tạo và kiểm theo brief, rồi trình ảnh để người dùng duyệt trước khi lưu theo mã và gắn phiếu. [Giáo trình v2](quy-trinh/Tai_Lieu_Dao_Tao_AI_Hinh_Anh_Nen_Tang_Ve_So_2026-11-24.md) Đây không phải thư mục ảnh sàn hay ảnh bìa. [Quyết định #9](https://github.com/ttv25101999-commits/conten/issues/9).

## Cách sử dụng dữ liệu

[Danh mục ảnh bao bì Mộc Tâm](tu-lieu/anh-bao-bi/README.md) ghi mẫu ảnh, quy cách nhìn thấy, liên kết tệp và trạng thái đối chiếu theo sản phẩm.

Dùng hồ sơ trong `brief/san-pham/` cho dữ kiện thành phẩm. Thư mục có brief cho Ezim Coffee, rau má đậu xanh, yến mạch hạt chia, trà thảo mộc ba kích và Red FIT Coffee. Hồ sơ cà phê gừng đen và hai báo cáo thị trường phục vụ nghiên cứu. Các nhóm chỉ xuất hiện trong báo cáo cần đối chiếu nhãn trước khi lập brief. Mỗi brief video ghi trạng thái riêng của kịch bản và bản dựng.

Các chỉ dẫn chuyên môn nằm trong [quy-trinh](quy-trinh/). Mục 9 của chỉ mục chung được ưu tiên khi tài liệu cũ khác quy định. Hai bản tổng hợp cũ được giữ trong [lich-su](lich-su/) để tra cứu. Các phân tích, mẫu, ghi chú bàn giao và chiến lược theo sản phẩm nằm trong [tu-lieu](tu-lieu/). Tài liệu nhập giữ nội dung gốc nên có thể ghi đường dẫn của hệ thống trước đây. Tra [bảng đường dẫn](DANH_MUC.md) để tìm đúng vị trí mới. Tệp trùng tên ở hai vai trò có thể có nội dung khác nhau.

## Cập nhật từ thời điểm chuyển giao

GitHub là nơi cập nhật chính. Sửa đúng file theo vai trò, ghi rõ nguồn và ngày thay đổi. Khi hai nguồn lệch phiên bản, đánh dấu [CẦN XÁC MINH] trước khi bàn giao. Các cải tiến ở [NHÁP_ĐỀ_XUẤT] đến khi người dùng chốt. Lịch sử thay đổi tiếp theo nằm trong các commit.


Bắt đầu bằng [AGENTS.md](AGENTS.md) và [lệnh của từng AI](quy-trinh/LENH_CHO_CAC_AI.md). Xem [quy tắc bàn giao](AGENTS.md#phiếu-giao-việc-và-brief-ý-tưởng) và [mẫu phiếu GitHub](.github/ISSUE_TEMPLATE/giao-viec.md).

## Bổ sung sản phẩm 23/11/2026

- **Trà Ngũ Hắc Premium:** [brief hộp 100g/20×5g](brief/san-pham/Tra_Ngu_Hac.md), [hồ sơ thành phần, quảng cáo và bàn giao](tu-lieu/Tra_Ngu_Hac/README.md). Ảnh hộp thực tế mang TCB 02/SUNRISE/2025, PDF Mộc Tâm mang TCB 11/MỘC TÂM/2026. Đã đưa vào tác vụ theo dõi quảng cáo hàng giờ. Thư viện công dụng hiện có **12 nhóm sản phẩm**.
