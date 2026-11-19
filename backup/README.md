# Sao lưu dự án conten

Bản ngày 19/11/2026 nằm trong [2026-11-19-4a9ea8b/conten](2026-11-19-4a9ea8b/conten/). Thư mục này giữ nguyên toàn bộ cây tệp trên nhánh main tại commit `4a9ea8be0c197e1d0b39347e821eb32eedbe80d1`. Mã cây Git là `e5d8f124f305963ae9735c0ac09175e3f96a79fb`.

## Khôi phục

Sao chép toàn bộ nội dung trong thư mục con `conten/`, bao gồm `.github/`, vào gốc một kho riêng tư. Mở `AGENTS.md` rồi dùng từng khối trong `quy-trinh/LENH_CHO_CAC_AI.md` để khôi phục hướng dẫn cho đúng vai trò. Nếu đổi kho đích, cập nhật địa chỉ kho trong các lệnh. Cấp lại quyền kết nối cần thiết cho từng AI.

Phạm vi bản chụp Git là các tệp đã commit. Lịch sử chat, bộ nhớ riêng của tài khoản, quyền kết nối, token, GitHub Issues và bình luận là dữ liệu ngoài cây tệp. Các nguồn tham chiếu ngoài kho được tra theo `nguon.json`.

## Tải trọn bộ để khôi phục ngoại tuyến

[Tải conten-backup-4a9ea8b.zip](https://chatgpt.com/library?file_id=libfile_c6cfb616f9808191988ea879510e53a2&account_id=personal) bằng tài khoản có quyền đọc tệp. Gói gồm 95 tệp của kho trong `conten/` và 21 ảnh/video gốc trong `media/`. Giải nén một lần, giữ cả hai thư mục. Đối chiếu đường dẫn gốc trong `conten/nguon.json` với `media/` để mở tư liệu ngoại tuyến. Mã SHA-256 của tệp ZIP là `7b1c25caabe8ec59f3e1d43f9eaed390419997af7348a32a6199ad300854679d`.

## Khôi phục toàn bộ từ GitHub

Tải kho bằng **Code → Download ZIP** rồi giải nén. Mở [thư mục goi-day-du](2026-11-19-4a9ea8b/goi-day-du/), giữ nguyên 9 phần và tệp `khoi_phuc.py` cùng một chỗ. Trên Windows, chạy `py khoi_phuc.py`; trên macOS hoặc Linux, chạy `python3 khoi_phuc.py`. Chương trình ghép 9 phần, kiểm SHA-256 và CRC, rồi tạo `conten-full.zip`. Giải nén để lấy 95 tệp dự án và 21 ảnh/video gốc. Nếu chỉ cần hồ sơ và lệnh AI, dùng [conten.zip](2026-11-19-4a9ea8b/conten.zip).
