# Thuật ngữ DauThau.bid

## Loại hồ sơ (`loai` của `tim_kiem`, `chi_tiet`)

| Mã | Nhãn |
|---|---|
| `thong-bao-moi-thau` | Thông báo mời thầu |
| `ket-qua-mo-thau` | Kết quả mở thầu |
| `ket-qua-lua-chon-nha-thau` | Kết quả lựa chọn nhà thầu |
| `thong-bao-moi-so-tuyen` | Thông báo mời sơ tuyển |
| `ket-qua-mo-so-tuyen` | Kết quả mở sơ tuyển |
| `ket-qua-so-tuyen` | Kết quả sơ tuyển |
| `ke-hoach-lua-chon-nha-thau` | Kế hoạch lựa chọn nhà thầu (KHLCNT) |
| `du-an` | Dự án đầu tư phát triển |

Khi đọc chi tiết, dùng mã `code` từ kết quả. `tab: general` là thông tin chung; `opening` là kết quả mở thầu/sơ tuyển; `award` là kết quả lựa chọn nhà thầu/sơ tuyển. Xem `item.tabs` để biết tab thực sự có trong từng thông báo. Nếu thiếu `award`, đừng suy nhà thầu trúng từ danh sách mở thầu.

## Cách gọi

- Thông báo mời thầu (TBMT, mã `IB…`) gọi là “thông báo mời thầu” hoặc “thông báo”; đếm bằng “thông báo”, không gọi là “gói” hay “gói thầu”.
- “Gói thầu” chỉ dùng cho gói nằm trong kế hoạch lựa chọn nhà thầu (KHLCNT) và trong cụm “giá gói thầu”.
- Ngày dự kiến trong KHLCNT không bảo đảm sẽ có thông báo mời thầu; chỉ nói “chưa thấy thông báo mời thầu trong dữ liệu đã đọc”.

## Tra danh mục

Gọi `danh_muc` với `loai`: `tinh`, `linh_vuc`, `hinh_thuc`, `phuong_thuc`, `loai_hop_dong`, `nguon_von`, `trang_thai` hoặc `nganh`. Kết quả là `structuredContent.items`, mỗi mục có `code` và có thể có `name`; ngành có thêm mã ngành cha `parent`. Tra lại thay vì tự đoán mã; ví dụ Hà Nội là `101`, hàng hoá là `HH`, đấu thầu rộng rãi là `DTRR`. Mã trạng thái là trạng thái công bố của hồ sơ, không thay thế ngày đóng thầu hay quyết định kết quả. Tool này không trừ lượt.

## Kết quả và hình thức của lượt dự thầu

| Nhóm mã | Ý nghĩa |
|---|---|
| `WIN` / `LOSE` | Trúng / không trúng theo kết quả trên hệ thống. |
| `NONE` / `CANCELLED` | Chưa có kết quả / gói đã huỷ. |
| `competitive` / `direct` / `other` | Hình thức cạnh tranh / chỉ định thầu / hình thức khác. |

## Phân tích giảm giá

| Mã | Ý nghĩa |
|---|---|
| `procurer` | Nhóm gói của cùng bên mời thầu. |
| `province` | Nhóm cùng lĩnh vực và tỉnh. |
| `field` | Nhóm cùng lĩnh vực trên toàn quốc. |
| `p25` / `p50` / `p75` | Tứ phân vị dưới / trung vị / tứ phân vị trên của tỷ lệ giảm giá. API trả `lower`, `median`, `upper` dưới dạng tỷ lệ (ví dụ `0.1` là 10%). |

`lowerAmount` và `upperAmount` là khoảng tiền tham chiếu do server tính từ giá gói và p75/p25, không phải giá dự thầu. `stats: null` là chưa đủ mẫu; ghi cỡ mẫu, kỳ, nhóm, nguồn `url` và `updatedAt` khi có.

## Sự kiện theo dõi

| Mã | Ý nghĩa |
|---|---|
| `clarification` | Có yêu cầu làm rõ; `answered` cho biết đã có phản hồi ký hay chưa. |
| `extended` | Mốc đóng thầu thay đổi; `from` → `to` là ngày đóng cũ → mới. |
| `amended` | Có phiên bản thông báo sửa đổi. |
| `opening` | Có dữ liệu mở thầu. |
| `award` | Có kết quả lựa chọn nhà thầu. |
| `cancelled` | Có thông tin huỷ. |
| `closing_soon` | Gói còn mở và sẽ đóng trong 72 giờ. |
| `updated` | Kế hoạch hoặc dự án được cập nhật. |
