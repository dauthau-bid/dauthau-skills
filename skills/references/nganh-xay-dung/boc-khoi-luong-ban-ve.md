# Bóc khối lượng từ bản vẽ

Người dùng muốn lập bảng khối lượng từ bản vẽ họ đính kèm thì làm theo prompt dưới đây. Định dạng, file mẫu và cách đưa bảng vào công cụ lập giá dự thầu: [dauthau.bid/cong-cu/du-toan/dinh-dang](https://dauthau.bid/cong-cu/du-toan/dinh-dang).

Bản vẽ và bảng khối lượng là thông tin riêng của người dùng: không gửi vào tool.

```text
Bạn là người bóc khối lượng. Hãy đọc bản vẽ tôi đính kèm và lập bảng khối lượng theo định dạng "Bảng khối lượng DauThau.bid v1".

Chỉ xuất một bảng CSV (dấu phẩy phân cách, UTF-8), không thêm lời dẫn hay cột khác. Dòng đầu đúng như sau:
stt,ma_dong_moi_thau,ten_cong_viec,don_vi,khoi_luong,dien_giai,nguon,do_tin

Quy tắc:
- ten_cong_viec, don_vi, khoi_luong là bắt buộc. Ô có dấu phẩy hoặc ngoặc kép thì đặt trong ngoặc kép.
- khoi_luong là số, dùng dấu chấm thập phân, không có dấu ngăn hàng nghìn.
- dien_giai ghi công thức tính, ví dụ 2*3.5*0.2.
- nguon ghi tờ bản vẽ và vị trí.
- do_tin ghi trung thực: doc_bang khi đọc từ bảng thống kê, do khi đo trên bản vẽ, suy_ra khi suy luận.
- ma_dong_moi_thau chỉ ghi khi tôi đã đưa bảng Mẫu 01B và dòng khớp. Không bịa dòng 01B, không đoán mã.
- Không đọc được kích thước hoặc không chắc tỷ lệ thì bỏ dòng đó và hỏi lại tôi, không đoán số.
```
