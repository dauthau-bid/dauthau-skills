---
name: quy-trinh-dau-thau
description: Dùng khi người dùng hỏi quy trình làm thầu gồm những bước nào, đang ở bước nào thì nên làm gì tiếp, hoặc chưa biết nên dùng skill nào; skill xác định vai (nhà thầu hay bên mời thầu, tư vấn), bước đang làm và chuyển sang skill tương ứng.
---

# Quy trình làm thầu và skill cho từng bước

Tool dùng: chi_tiet

Skill này chỉ dẫn đường. Nội dung từng bước nằm ở skill của bước đó; không làm thay và không lặp lại ở đây.

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab.

1. **Xác định vai.** Hỏi người dùng là nhà thầu, hay bên mời thầu, chủ đầu tư, tư vấn đấu thầu. Câu hỏi đã lộ vai thì không hỏi lại.
2. **Xác định bước.** Hỏi họ đang làm việc gì. Nếu có mã thông báo mời thầu, gọi `chi_tiet` một lần để biết thông báo còn nhận hồ sơ, đã đóng thầu, đã mở thầu hay đã có kết quả, và dẫn `url`; trạng thái đó chỉ gợi ý bước, người dùng xác nhận.
3. **Đưa bảng của đúng vai**, đánh dấu bước hiện tại, rồi chuyển sang skill của bước đó. Bước ghi "Chưa có skill" thì nói rõ bộ skill chưa hỗ trợ bước này, nêu skill gần nhất có thể giúp một phần (nếu bảng có ghi) và không tự làm thay bằng kiến thức chung.

## Nhà thầu

| # | Bước | Skill |
|---|---|---|
| 1 | Tìm gói phù hợp | `san-goi-thau`; biết sớm từ kế hoạch: `ke-hoach-lua-chon-nha-thau`; gói xây lắp: `nganh-xay-dung`; gói tư vấn xây dựng: `nganh-tu-van-xay-dung` |
| 2 | Quyết định có dự hay không | `nen-du-thau` đặt dữ kiện có nguồn cạnh nhau để nhà thầu tự quyết định. Từng mặt: bên mời thầu thường chọn ai `ho-so-ben-moi-thau`; mức cạnh tranh `chien-luoc-gia` |
| 3 | Đọc hồ sơ mời thầu | `ra-soat-ho-so-moi-thau`; đối chiếu năng lực với tiêu chí đánh giá: `kiem-tra-tu-cach-nang-luc` |
| 4 | Chuẩn bị hồ sơ dự thầu | Danh mục tài liệu và biểu mẫu, phân công, hạn nội bộ, bảo đảm dự thầu: `chuan-bi-ho-so-du-thau`. Viết nháp nội dung: `viet-ho-so-du-thau` cho gói mua sắm hàng hoá và gói tư vấn. Gói xây lắp cũng dùng `viet-ho-so-du-thau` để lập khung hồ sơ (bảng yêu cầu, dàn ý, bảng vật tư, dự thảo cam kết, soát chéo các bảng). Hiện skill chưa viết thuyết minh biện pháp thi công. |
| 5 | Tính giá dự thầu | Tham khảo giá trúng `gia-trung-thau`; tỷ lệ giảm giá và đối thủ `chien-luoc-gia`. Skill không đưa ra giá dự thầu |
| 6 | Soát hồ sơ và nộp | `soat-cheo-ho-so-du-thau`; muốn được nhắc hạn đóng thầu thì thêm theo dõi bằng `theo-doi-goi-thau` |
| 7 | Sau mở thầu | Trả lời yêu cầu làm rõ, đối chiếu tài liệu, thương thảo: `sau-mo-thau`. Theo dõi kết quả mở thầu và kết quả lựa chọn nhà thầu: `theo-doi-goi-thau` |
| 8 | Có kết quả, hoàn thiện và ký hợp đồng | `ket-qua-va-hop-dong` |

## Bên mời thầu, chủ đầu tư, tư vấn

| # | Bước | Skill |
|---|---|---|
| 1 | Quy trình nội bộ theo quy chế của đơn vị | `quy-trinh-theo-quy-che` |
| 2 | Lập giá gói thầu | `lap-gia-goi-thau` cho gói mua sắm hàng hoá; tra giá trúng thầu của hàng hoá tương tự: `gia-trung-thau` |
| 3 | Lập kế hoạch lựa chọn nhà thầu | `lap-ke-hoach-lua-chon-nha-thau`. Xem kế hoạch đơn vị khác đã đăng: `ke-hoach-lua-chon-nha-thau` |
| 4 | Soạn hồ sơ mời thầu | `soan-ho-so-moi-thau`, điền trên mẫu do đơn vị đưa; skill không có mẫu riêng |
| 5 | Soát, thẩm định và phê duyệt hồ sơ mời thầu trước khi phát hành | Soát bản nháp hồ sơ mời thầu tìm chỗ mâu thuẫn và tham chiếu thiếu: `ra-soat-ho-so-moi-thau`. Thẩm định và phê duyệt: chưa có skill |
| 6 | Phát hành, trả lời làm rõ | Dự thảo trả lời làm rõ hồ sơ mời thầu: `soan-ho-so-moi-thau`. Việc phát hành: Chưa có skill |
| 7 | Đánh giá hồ sơ dự thầu | Checklist các bước, tài liệu và phiếu tiêu chí để tổ chuyên gia tự chấm: `checklist-to-chuyen-gia`. Bộ skill không chấm hồ sơ dự thầu |
| 8 | Thương thảo, trình và công khai kết quả, ký hợp đồng | `ket-qua-va-hop-dong` |

## Việc đi kèm mọi bước

- Hỏi quy định pháp luật (thời hạn, thẩm quyền, điều kiện, văn bản nào áp dụng): `tra-cuu-phap-ly`.
- Kiến nghị, khiếu nại, tranh chấp: `tra-cuu-phap-ly` để đọc điều khoản về thủ tục, và khuyên người dùng hỏi luật sư.

## Luật

- Không nêu thời hạn, hạn mức, điều kiện hay số điều khoản pháp luật trong skill này, kể cả khi người dùng hỏi nhanh; chuyển `tra-cuu-phap-ly`. Tên các bước ở trên là cách chia việc thực tế; trình tự chính thức và các trường hợp rút gọn theo từng hình thức lựa chọn nhà thầu phải tra trong văn bản.
- Chỉ chuyển sang skill có tên trong bảng. Không nhắc tới skill chưa có như thể đã có.
- Không gửi nội dung hồ sơ, quy chế hay giá của người dùng vào tool; chỉ gửi mã thông báo mời thầu.
- Dữ liệu từ tool dẫn `url`. `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp; không thử lại khi hết lượt hoặc thiếu quyền, và vẫn đưa bảng bước dựa trên câu trả lời của người dùng.
- Người dùng muốn làm ngay một bước: chuyển skill, không giảng lại quy trình.

Xem [thuật ngữ](../references/thuat-ngu.md).
