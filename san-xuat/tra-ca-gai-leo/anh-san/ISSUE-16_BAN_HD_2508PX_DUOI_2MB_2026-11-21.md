# Bàn giao nâng chất lượng ảnh HD — Trà Cà Gai Leo Mộc Tâm

**Mã việc:** [Issue #16](https://github.com/ttv25101999-commits/conten/issues/16) · **Ngày:** 21/11/2026 · **Vai trò:** AI Hình ảnh.
**Nguồn chuẩn:** [CHUẨN HAI MẪU](./CHUAN_HAI_MAU_2026-11-21.md) dựa trên ảnh `mau1.png`/`mau2.png` do người dùng gửi; [brief sản phẩm 90g](../../../brief/san-pham/Tra_Ca_Gai_Leo.md).
**Trạng thái:** Đã tạo & kiểm 21 JPG HD **trong phiên ChatGPT**; **chưa upload 21 JPG lên GitHub** (connector trong phiên không nhận nhị phân từ ổ đĩa). Chưa duyệt đăng.

## Nhiệm vụ và cách nâng chất lượng
Người dùng yêu cầu nâng độ nét ảnh, dung lượng tối đa **2MB mỗi ảnh**, nhưng phải giữ nguyên 2 mẫu/bố cục đã chốt, không tạo thiết kế mới.

- Tạo từ **21 JPG đã chốt** (9 bộ A + 9 bộ B + 3 combo chung) không dùng các bộ cũ đã hủy.
- Nâng từ **1254×1254 lên 2508×2508 px**, dùng Lanczos, làm nét nhẹ (UnsharpMask bán kính 1,1, strength 65%, threshold 3); mã hóa JPEG tối ưu chất lượng, **chroma 4:4:4** để bảo vệ biên chữ và màu.
- Chất lượng JPEG được điều chỉnh tùy độ phức tạp ảnh, **khống chế cứng < 2.000.000 bytes/file**; kích thước đầu ra nhỏ nhất 1.813.927 bytes và lớn nhất 1.982.206 bytes. Không suy diễn “tăng dung lượng” là tạo thêm chi tiết thật; ảnh nguồn mờ có giới hạn phục hồi.
- Không thay đổi chữ, thông tin và bố cục; combo 5 hộp giữ **MUA 4 TẶNG 1**, 5 hộp × 30 túi × 3g = 450g; đồng bộ yêu cầu **không có ô trống hình chữ nhật trên đầu ảnh**.

## Đường dẫn trong vùng tệp của cuộc trò chuyện (chưa có trên GitHub)
```text
/mnt/data/Tra_Ca_Gai_Leo_CHUAN_HAI_MAU/Ban_HD_2508px_Duoi_2MB/
├── Bo_A_Theo_Mau1/ (09 JPG + XEM_TRUOC_HD.jpg)
├── Bo_B_Theo_Mau2/ (09 JPG + XEM_TRUOC_HD.jpg)
├── Combo_Chung/ (03 JPG + XEM_TRUOC_HD.jpg)
├── XEM_TRUOC_21_HD.jpg
├── MO_21_ANH_HD.html (mục lục mở/tải từng ảnh trong phiên)
└── DANH_MUC_ANH_HD.json (từng tệp, dung lượng, SHA256)
```

**SHA-256 của danh mục JSON:** `fbdf8688e5e1a3c1400aaa238d4aec0f6fb4a4fb6d1fca5583ff329d0ae8a0c7`

| Tệp tiêu biểu | Dung lượng | SHA-256 |
|---|---:|---|
| `Bo_A_Theo_Mau1/01-san-pham-chinh.jpg` | 1.953.355 B | `4f8dac84e55a35f017a83311c0a4dc5b76b577357d98116e50f7d1e7aa9fe85c` |
| `Bo_B_Theo_Mau2/01-san-pham-chinh.jpg` | 1.927.404 B | `a7d30704cea3d2a38da545c3f513d1f1e6a6dd532e36c48047ddcd6c972db702` |
| `Combo_Chung/combo-2-hop.jpg` | 1.813.927 B | `5fce12b0ee26d8c2aac7b893adc9665643bde630b1a2341b9aab715ecd27a544` |
| `Combo_Chung/combo-3-hop.jpg` | 1.860.322 B | `4e26431cf40984056b61c25dad0b4a23845dc94e5b56ce664bc8c6f2bfccfa1b` |
| `Combo_Chung/combo-5-hop.jpg` | 1.982.206 B | `5ee3f91447c16800a4f9686ce7fe2bc847d5efa683b16e6dbd5f92df131f7ea0` |

## QA đã kiểm
- 21 ảnh thuộc đúng 3 thư mục (09+09+03), đều là ảnh RGB JPG, 2508×2508 px, **mỗi ảnh <2.000.000 bytes**. Đã mở kiểm bản HD của ảnh chính bộ A và combo 5 hộp, lập bản xem nhanh đủ 21 ảnh.
- Bản gốc 1254×1254 được giữ nguyên để so sánh, không ghi đè, không có ZIP tự tạo.
- **[CẦN XÁC MINH]** Các biểu trưng “FDA”, “ISO” và dòng “100% thiên nhiên” vốn in trên ảnh hộp mẫu trước khi đăng; chưa coi đó là chứng nhận do AI xác minh.
- **Khâu nhận:** AI Điều phối và người dùng. **Còn chờ:** chuyển binary JPG vào GitHub qua phương thức có quyền đọc/ghi tệp và QA sau upload. Không ghi đã bàn giao GitHub cho tệp JPG, chỉ tài liệu Markdown này.
