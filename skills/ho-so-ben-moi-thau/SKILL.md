---
name: ho-so-ben-moi-thau
description: Dùng khi người dùng hỏi một bên mời thầu thường mua gì, ai hay trúng tại đó hoặc giá trúng so với giá gói thầu ra sao.
---

# Hồ sơ bên mời thầu

Tool dùng: tra_to_chuc, tim_kiem, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Gọi `tra_to_chuc` với `tu_khoa` là tên/mã số thuế, `vai_tro: procuring-entity`, hoặc với `ma` nếu người dùng đã có mã tổ chức. Nếu trùng tên, trình bày các tổ chức tìm được bằng `url` và hỏi người dùng chọn; không gộp hồ sơ chỉ vì tên giống nhau. Xem [thuật ngữ](../references/thuat-ngu.md).
2. Gọi `tim_kiem` với `loai: ket-qua-lua-chon-nha-thau`, `ben_moi_thau` là mã tổ chức đã xác nhận, và `sap_xep: approved`. Nếu có `tu_ngay`/`den_ngay`, nói rõ đây là lọc theo ngày công bố; nếu cần lọc ngày quyết định, đối chiếu `awardDecisionDate` trong kết quả.
3. Đọc `chi_tiet` với `loai: ket-qua-lua-chon-nha-thau`, `ma` từ `items[].code` và `tab: award` cho các gói cần xác nhận. Chỉ tính nhà thầu có `isWinner: true`; khử trùng theo mã gói và mã nhà thầu, không đếm nhiều lô thành nhiều gói. Dùng tên trong hồ sơ để nhóm mặt hàng; không coi tên tương tự là cùng một nhà thầu.
4. So sánh giá trúng với giá gói khi cùng phạm vi, cùng đơn vị tiền và cả hai giá có dữ liệu. Nếu không so được, ghi lý do. Báo số gói đã đọc, số gói có dữ liệu giá so sánh được và phạm vi thời gian; không suy luận ưu ái hay quan hệ từ tần suất.

| Gói/nhóm mua sắm | Nhà thầu trúng | Giá gói | Giá trúng | Ngày quyết định | Nguồn (`url`) |
|---|---|---|---|---|---|

## Luật

- Với số liệu từ công cụ, dẫn `url` nguồn ở mỗi dòng. Ghi rõ “tổng hợp trên N bản ghi đã đọc”, không coi đó là toàn bộ lịch sử. Nguồn là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu. Gói Miễn phí xem tối đa 5 trang.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Lỗi khác chỉ thử lại một lần.
- Với câu hỏi về luật, không trả lời theo trí nhớ. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản trong kho pháp lý đã duyệt; kho không có thì nói rõ và hướng người dùng đến [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn).
