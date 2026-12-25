---
name: tim-goi-thau
description: Dùng khi người dùng muốn tìm gói thầu để tham gia, gồm thông báo mời thầu đang mở theo mặt hàng, ngành, tỉnh hoặc sắp hết hạn nộp; kế hoạch lựa chọn nhà thầu mà các đơn vị đã đăng, để biết sớm nơi nào định mua gì; thêm, bỏ hoặc xem thay đổi, lịch đóng thầu của các gói đang theo dõi. Nhận cả gói xây lắp (đường, cầu, trường học, kênh mương…) và gói tư vấn xây dựng (khảo sát, thiết kế, giám sát). Không dùng để lập kế hoạch lựa chọn nhà thầu của chính đơn vị mình (viec-ben-moi-thau).
---

# Tìm và theo dõi gói thầu

Skill này gồm nhiều việc. Chọn một dòng khớp nhất trong bảng, **đọc hết tài liệu ở cột bên phải trước khi gọi công cụ dữ liệu hay trả lời**, kể cả khi câu hỏi có vẻ đơn giản, rồi làm theo tài liệu đó. Mỗi việc chỉ mở một tài liệu; tài liệu đó dẫn sang tài liệu khác thì mới mở thêm. Không làm theo trí nhớ khi chưa đọc.

| Người dùng cần | Đọc |
|---|---|
| Tìm thông báo mời thầu đang mở, lọc gói sắp hết hạn nộp | [san-goi-thau.md](../references/san-goi-thau.md) |
| Tìm, xem kế hoạch lựa chọn nhà thầu (KHLCNT) các đơn vị đã đăng; muốn biết sớm nơi nào định mua gì | [ke-hoach-lua-chon-nha-thau.md](../references/ke-hoach-lua-chon-nha-thau.md) |
| Thêm, bỏ theo dõi; xem thay đổi hoặc lịch đóng thầu của các gói đang theo dõi | [theo-doi-goi-thau.md](../references/theo-doi-goi-thau.md) |
| Gói xây lắp: nhà thầu thi công tìm gói làm đường, cầu, trường học, kênh mương, cấp thoát nước…, đang mời thầu hay trong kế hoạch | [nganh-xay-dung.md](../references/nganh-xay-dung.md), Việc 1 |
| Gói tư vấn xây dựng: đơn vị tư vấn tìm gói khảo sát, thiết kế, giám sát, thẩm tra, lập báo cáo kinh tế kỹ thuật, quản lý dự án, kể cả gói chỉ định thầu và gói trong kế hoạch | [nganh-tu-van-xay-dung.md](../references/nganh-tu-van-xay-dung.md), Việc 1 |

Người dùng muốn **lập** kế hoạch lựa chọn nhà thầu cho đơn vị của họ: chuyển `viec-ben-moi-thau`. Đã chọn được một gói và cân nhắc có dự hay không: chuyển `co-nen-du-thau`.

## Luật cho mọi việc

Tài liệu của từng việc có luật chi tiết hơn; các luật dưới đây luôn áp dụng.

- Mỗi số liệu lấy từ công cụ kèm `url` nguồn. Không bịa số; thiếu thì nói thiếu. Dữ liệu là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia, có thể chưa đủ.
- Gọi `chi_tiet` lần lượt từng mã, không gọi song song; cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Hết lượt hoặc thiếu quyền thì nói rõ giới hạn, không thử lại công cụ đó.
- Không trả lời luật theo trí nhớ: chuyển `tra-cuu-phap-ly`.
- Chỉ gọi công cụ ghi (`theo_doi`, `bo_theo_doi`, `luu_bo_loc`, `xoa_bo_loc`) khi người dùng yêu cầu rõ. Trước khi bỏ theo dõi hoặc thêm từ 3 mục trở lên, nhắc lại danh sách và chờ xác nhận.
- Không gửi hồ sơ năng lực, giá dự kiến hay thông tin riêng từ chat vào công cụ, trừ mã số thuế hoặc mã tổ chức để tra.
