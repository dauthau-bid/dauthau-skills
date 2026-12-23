---
name: ke-hoach-lua-chon-nha-thau
description: Dùng khi người dùng muốn tìm kế hoạch lựa chọn nhà thầu (KHLCNT) và các gói thầu trong kế hoạch, chưa thấy thông báo mời thầu, của một đơn vị, ngành hoặc tỉnh.
---

# Kế hoạch lựa chọn nhà thầu

Tool dùng: tim_kiem, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Tìm KHLCNT bằng `tim_kiem` với `loai: ke-hoach-lua-chon-nha-thau`, `tu_khoa` là tên/mã kế hoạch hoặc từ khoá trong tên, và `tu_ngay`/`den_ngay` nếu cần lọc ngày công bố. Nếu có dự án liên quan, tìm `loai: du-an` theo tên/mã với `tinh` là mã tỉnh đã biết. Xem [thuật ngữ](../references/thuat-ngu.md).
2. Bộ lọc `ben_moi_thau`, `linh_vuc` và `tinh` không áp dụng trực tiếp cho KHLCNT. Đọc `chi_tiet` theo `loai` và `ma` có thật, rồi đối chiếu `procuringEntityName`/`investorName`, `packages[].fieldCode` và tỉnh của dự án liên kết nếu có. Với kết quả `du-an`, đọc chi tiết dự án và các kế hoạch liên quan trước khi kết luận. Nêu rõ bộ lọc nào không xác minh được; không tự nhận là đã lọc hết dữ liệu theo ngành, tỉnh hay đơn vị.
3. Trong `item.packages`, chỉ liệt kê gói thầu trong kế hoạch có `notice: null` và không có kết quả thầu. Dùng `bidStartTime` hoặc `bidStartYear`, `bidStartMonth`, `bidStartQuarter` nếu có để ghi thời gian **dự kiến**. Không biến lịch dự kiến thành hạn nộp, không khẳng định sẽ có thông báo mời thầu cho gói thầu đó.
4. Lập bảng, dùng `item.url` của KHLCNT hoặc dự án chứa gói làm nguồn; ghi rõ gói thầu “chưa thấy thông báo mời thầu trong dữ liệu đã đọc” thay vì “chưa đăng” như một kết luận tuyệt đối.

| Gói thầu trong kế hoạch | Mã KHLCNT/dự án | Bên mời thầu hoặc chủ đầu tư | Giá dự kiến | Thời gian dự kiến | Nguồn (`url`) |
|---|---|---|---|---|---|

## Luật

- Với số liệu từ công cụ, dẫn `url` nguồn ở mỗi dòng. Ghi rõ “tổng hợp trên N bản ghi đã đọc”, không nói là toàn bộ kế hoạch. Nguồn là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu. Gói Miễn phí xem tối đa 5 trang.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Lỗi khác chỉ thử lại một lần.
- Với câu hỏi về luật, không trả lời theo trí nhớ. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản trong kho pháp lý đã duyệt; kho không có thì nói rõ và hướng người dùng đến [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn).
- Bên mời thầu, chủ đầu tư muốn lập kế hoạch lựa chọn nhà thầu của chính đơn vị mình: chuyển `lap-ke-hoach-lua-chon-nha-thau`. Skill này chỉ tra kế hoạch đã đăng.
