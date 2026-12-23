---
name: san-goi-thau
description: Dùng khi người dùng hỏi tìm thông báo mời thầu đang mở, có thông báo nào về một mặt hàng hoặc ngành, hay thông báo nào sắp đến hạn nộp.
---

# Săn thông báo mời thầu

Tool dùng: danh_muc, tim_kiem, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Xác định từ khoá, tỉnh, lĩnh vực, khoảng giá và khoảng thời gian còn lại mà người dùng quan tâm. Dùng `danh_muc` với `loai: tinh`, `linh_vuc` hoặc `hinh_thuc` để đối chiếu mã; quy mô bằng `gia_tu` và `gia_den` theo đồng Việt Nam, không tự đặt ngưỡng. Xem [thuật ngữ](../references/thuat-ngu.md).
2. Gọi `tim_kiem` với `loai: thong-bao-moi-thau`, `sap_xep: close`, và các bộ lọc đã xác nhận (`tu_khoa`, `tinh`, `linh_vuc`, `gia_tu`, `gia_den`, `hinh_thuc`). Dùng `dong_trong_gio: 48` hoặc `72` nếu đúng khoảng người dùng muốn; với khoảng khác, đối chiếu `closeDate` của các bản ghi đã đọc. Không đưa thông báo đã đóng vào danh sách đang mở.
3. Gọi `chi_tiet` với `loai: thong-bao-moi-thau`, `ma` từ `items[].code` và `tab: general` cho tối đa 5 thông báo đầu phù hợp. Lấy bảo đảm dự thầu và đơn vị từ hồ sơ; ghi “không có dữ liệu” nếu thiếu. Không suy ra bảo đảm từ giá gói.
4. Trả bảng theo hạn nộp, ghi múi giờ Việt Nam và số thông báo đã đọc. Khi kết quả có `totalCapped`, đề nghị thu hẹp bộ lọc thay vì trình bày tổng là chính xác.

| Thông báo mời thầu | Bên mời thầu | Giá gói thầu và đơn vị | Hạn nộp | Bảo đảm dự thầu | Hình thức | Nguồn (`url`) |
|---|---|---|---|---|---|---|

## Luật

- Với số liệu từ công cụ, dẫn `url` bản ghi ở mỗi dòng. Ghi rõ “tổng hợp trên N bản ghi đã đọc”, không nói là toàn bộ thị trường. Nguồn là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu. Gói Miễn phí xem tối đa 5 trang.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Lỗi khác chỉ thử lại một lần.
- Với câu hỏi về luật, không trả lời theo trí nhớ. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản trong kho pháp lý đã duyệt; kho không có thì nói rõ và hướng người dùng đến [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn).
