---
name: tra-gia-va-doi-thu
description: Dùng khi người dùng hỏi giá trúng thầu của một mặt hàng; mức giảm giá, mức cạnh tranh, đối thủ hay dự của một gói hoặc một nhóm gói; một cơ quan, đơn vị thường mua gì, hay chọn công ty nào; hoặc vì sao nhà thầu bị loại ở gói xây lắp. Trả dữ kiện lịch sử có nguồn, không đưa giá dự thầu. Không dùng để lập bảng căn cứ giá gói thầu đem trình duyệt (viec-ben-moi-thau) hay lập bảng dữ kiện để quyết định có dự một gói (co-nen-du-thau).
---

# Tra giá trúng thầu, đối thủ và bên mời thầu

Skill này gồm nhiều việc. Chọn một dòng khớp nhất trong bảng, **đọc hết tài liệu ở cột bên phải trước khi gọi công cụ dữ liệu hay trả lời**, kể cả khi câu hỏi có vẻ đơn giản, rồi làm theo tài liệu đó. Mỗi việc chỉ mở một tài liệu; tài liệu đó dẫn sang tài liệu khác thì mới mở thêm. Không làm theo trí nhớ khi chưa đọc.

| Người dùng cần | Đọc |
|---|---|
| Giá trúng thầu, đơn giá của một mặt hàng, mẫu đơn giá | [gia-trung-thau.md](../references/gia-trung-thau.md) |
| Mức giảm giá, mức cạnh tranh, đối thủ hay dự, theo mã gói hoặc theo bên mời thầu | [chien-luoc-gia.md](../references/chien-luoc-gia.md) |
| Một bên mời thầu thường mua gì, ai hay trúng ở đó, giá trúng so với giá gói | [ho-so-ben-moi-thau.md](../references/ho-so-ben-moi-thau.md) |
| Gói xây lắp: lý do nhà thầu bị loại | [nganh-xay-dung.md](../references/nganh-xay-dung.md), Việc 4 |
| Gói xây lắp: mức cạnh tranh, giảm giá theo loại công trình hoặc tỉnh, không có mã gói | [nganh-xay-dung.md](../references/nganh-xay-dung.md), mục Mức cạnh tranh và giảm giá |
| Đơn vị tư vấn xây dựng hỏi bên mời thầu hay chọn ai, mức cạnh tranh của gói tư vấn | [nganh-tu-van-xay-dung.md](../references/nganh-tu-van-xay-dung.md), Việc 2 và đoạn về `muc_canh_tranh` |

Bên mời thầu cần **bảng căn cứ giá** cho nhiều mặt hàng để trình: chuyển `viec-ben-moi-thau`. Chỉ hỏi giá trúng để tham khảo thì làm ở đây, dù người hỏi là bên mời thầu.

## Luật cho mọi việc

Tài liệu của từng việc có luật chi tiết hơn; các luật dưới đây luôn áp dụng.

- Mỗi số liệu lấy từ công cụ kèm `url` nguồn. Không bịa số; thiếu thì nói thiếu. Dữ liệu là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia, có thể chưa đủ.
- Gọi `chi_tiet` lần lượt từng mã, không gọi song song; cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Hết lượt hoặc thiếu quyền thì nói rõ giới hạn, không thử lại công cụ đó.
- Không trả lời luật theo trí nhớ: chuyển `tra-cuu-phap-ly`.
- Không đề xuất giá dự thầu, không gọi số liệu trúng thầu là giá thị trường, không dự đoán kết quả. Quyết định giá dự thầu thuộc nhà thầu.
- Không gửi hồ sơ năng lực, giá dự kiến hay thông tin riêng từ chat vào công cụ, trừ mã số thuế hoặc mã tổ chức để tra.
- Skill này chỉ đọc, không gọi công cụ ghi.
