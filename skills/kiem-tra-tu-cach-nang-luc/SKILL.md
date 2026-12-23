---
name: kiem-tra-tu-cach-nang-luc
description: Dùng khi nhà thầu muốn đối chiếu hồ sơ năng lực và bằng chứng công khai với tiêu chí đánh giá của một thông báo mời thầu cụ thể.
---

# Đối chiếu tư cách và năng lực dự thầu

Tool dùng: chi_tiet, tra_to_chuc, lich_su_du_thau

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Gọi `chi_tiet` một lần theo mã thông báo mời thầu với `tab: [general, lots, documents]`; tab nào có thật xem `item.tabs`. Lấy tên gói thầu, giá gói thầu, lĩnh vực, loại hợp đồng, thời gian thực hiện, bảo đảm dự thầu và danh sách file hồ sơ mời thầu (HSMT). Dẫn link hồ sơ hoặc file theo nguồn trả về.
2. Hỏi người dùng dán phần **tiêu chuẩn đánh giá** của HSMT nếu chưa có. Liệt kê các file HSMT để họ tìm đúng chương. API chưa trả nội dung HSMT; không suy ra yêu cầu năng lực từ giá gói hay từ trí nhớ. Cần đọc cả bộ HSMT thì dùng `ra-soat-ho-so-moi-thau`. Đề nghị cung cấp phần hồ sơ năng lực cần đối chiếu: hợp đồng tương tự, doanh thu bình quân, nhân sự chủ chốt và thiết bị.
3. Nếu có mã số thuế, dùng `tra_to_chuc` để lấy mã tổ chức. Khi tài khoản từ gói Chuyên sâu trở lên, gọi `lich_su_du_thau` với `ma`, `ket_qua=WIN`, `linh_vuc` theo gói và `ky=tat-ca`. Chỉ lọc các gói cùng lĩnh vực có giá trị trúng từ ngưỡng người dùng hoặc HSMT nêu; không tự đặt ngưỡng. Trúng thầu trên hệ thống không đồng nghĩa hợp đồng đã hoàn thành/nghiệm thu. Ghi câu này ngay cạnh bằng chứng từ lịch sử và hỏi thêm hợp đồng, biên bản nghiệm thu khi cần.
4. Đối chiếu từng tiêu chí từ HSMT với thông tin người dùng đưa và bằng chứng có link. Thiếu tiêu chí hoặc bằng chứng thì đánh dấu “Thiếu thông tin”, không kết luận “đủ điều kiện dự thầu”. Gói dưới Chuyên sâu có thể tiếp tục đối chiếu HSMT với bằng chứng người dùng cung cấp, nhưng không thay lịch sử dự thầu bằng suy đoán.
5. Với tư cách hợp lệ, đưa mục cần tự kiểm theo HSMT và văn bản gốc, như đăng ký hoạt động, tình trạng cấm dự thầu, điều kiện độc lập và nội dung liên danh nếu có. Không suy ra điều kiện pháp lý từ danh sách này và không trích luật theo trí nhớ. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản; văn bản gốc để người dùng tự đọc:
   - [Luật Đấu thầu, VBHN 74/VBHN-VPQH](https://vbpl.vn/van-ban/chi-tiet/van-ban-hop-nhat-so-74-vbhn-vpqh-luat-dau-thau-so-22-2023-qh15--b41f1c10-64b2-11f1-b469-555216c0e818)
   - [Nghị định lựa chọn nhà thầu, VBHN 36/2026/VBHN-NĐ-BTC](https://vbpl.vn/van-ban/chi-tiet/van-ban-hop-nhat-so-36-2026-vbhn-nd-btc-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-dau-thau-ve-lua-chon-nha-thau--16545650-b8c5-11f1-af99-3f68bb8e4fda)

| Tiêu chí (trích HSMT người dùng dán) | Yêu cầu | Hồ sơ của bạn | Đáp ứng / Chưa đáp ứng / Thiếu thông tin | Bằng chứng (`url` hoặc “do người dùng cung cấp”) |
|---|---|---|---|---|

Xem [thuật ngữ](../references/thuat-ngu.md).

## Luật

- Không bịa số. Dẫn `url` cho dữ liệu từ tool, tách rõ số liệu do người dùng cung cấp; số tổng hợp ghi cỡ mẫu, nhóm, kỳ và `capNhat` (`updatedAt`) nếu có. Ghi công thức khi tự tính. Nếu cần khoảng tiền từ giảm giá, dùng `lowerAmount`/`upperAmount` của server, không tự nhân.
- Trong phần tóm tắt, mỗi số liệu từ tool phải có link nguồn ngay cạnh hoặc ghi “(xem bảng mục N)” trỏ tới đúng dòng có link. Nếu không có nguồn để dẫn, bỏ con số; số liệu người dùng cung cấp phải ghi rõ xuất xứ.
- Nguồn công khai là Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu, số liệu phân tích được dựng lại hằng đêm. Không đưa kết luận pháp lý hoặc kết luận đủ điều kiện dự thầu; chỉ chỉ ra tiêu chí đáp ứng/chưa đáp ứng theo bằng chứng đang có.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Nếu công cụ đó chỉ bổ sung một phần (ví dụ `lich_su_du_thau`), nêu giới hạn rồi làm tiếp các phần không cần nó. Lỗi khác chỉ thử lại một lần.
- Chuyển câu hỏi luật sang `tra-cuu-phap-ly`; kho pháp lý đã duyệt không có thì nói rõ và đưa link văn bản gốc trên [vbpl.vn](https://vbpl.vn). Không trích điều khoản theo trí nhớ.
- Không gửi hồ sơ năng lực, giá dự kiến hay thông tin riêng từ chat vào tool, trừ mã số thuế hoặc mã tổ chức để tra. Skill này chỉ đọc. Nếu chuyển sang thao tác ghi, chỉ làm khi được yêu cầu rõ, và phải xác nhận danh sách trước khi bỏ theo dõi hoặc thêm từ 3 mục trở lên.
