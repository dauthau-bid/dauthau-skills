---
name: gia-trung-thau
description: Dùng khi người dùng hỏi giá trúng thầu của một mặt hàng, tìm mẫu đơn giá hoặc muốn tham khảo khoảng giá mua sắm.
---

# Giá trúng thầu tham khảo

Tool dùng: gia_trung_thau, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Xác nhận tên hàng và quy cách để tránh trộn mặt hàng. Gọi `gia_trung_thau` với `tu_khoa`; thêm `khu_vuc` (mã tỉnh), `thoi_gian` (`3t`, `6t`, `12t`, `24t`, `tat-ca`), `don_vi_tinh` và `ben_moi_thau` nếu có yêu cầu. `trang` bắt đầu từ 1. Gói Miễn phí và Theo dõi chỉ có 10 kết quả ở trang đầu, không kèm tổng số; không coi số mẫu đọc được là tổng số kết quả.
2. Dùng `items[].price`, `unit`, `brand` và `approvedAt` để chọn mẫu có thể so sánh. Tách nhóm theo đơn vị tính và quy cách; không chuyển đổi hay gộp đơn giá khi thiếu hệ số. Cảnh báo nếu còn lẫn đơn vị hoặc một nhóm có dưới 5 mẫu.
3. Tính khoảng thấp nhất–cao nhất và trung vị theo từng nhóm trên **các mẫu đã đọc**. Với nhóm có số mẫu chẵn, trung vị là trung bình của hai giá ở giữa sau khi sắp xếp theo số. Không gọi đây là giá thị trường hay mức chào dự thầu đề xuất.
4. Khi cần xác nhận gói nguồn, lấy loại hồ sơ và mã từ `url` chi tiết, rồi gọi `chi_tiet` với `loai`, `ma`, `tab: award`; không gọi nếu `url` chỉ trỏ về trang tìm giá và không có mã. Xem [thuật ngữ](../references/thuat-ngu.md).

| Mặt hàng và quy cách | Đơn vị | Đơn giá trúng | Ngày quyết định | Nguồn (`url`) |
|---|---|---|---|---|

## Luật

- Với số liệu từ công cụ, dẫn `url` nguồn ở mỗi dòng. Ghi rõ “tổng hợp trên N bản ghi đã đọc”, kèm khoảng giá, trung vị và cỡ mẫu của từng nhóm. Nguồn là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu. Gói Miễn phí chỉ xem tối đa 5 trang nói chung; riêng giá trúng thầu, gói Miễn phí và Theo dõi chỉ xem 1 trang 10 kết quả.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Lỗi khác chỉ thử lại một lần.
- Với câu hỏi về luật, không trả lời theo trí nhớ. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản trong kho pháp lý đã duyệt; kho không có thì nói rõ và hướng người dùng đến [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn).
