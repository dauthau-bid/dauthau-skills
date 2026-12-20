---
name: theo-doi-goi-thau
description: Dùng khi người dùng muốn thêm hoặc bỏ theo dõi thông báo mời thầu, xem thay đổi mới hoặc lên lịch cho các thông báo sắp đóng thầu.
---

# Theo dõi thông báo mời thầu

Tool dùng: danh_sach_theo_doi, theo_doi, bo_theo_doi, thay_doi_theo_doi, tim_kiem, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Nếu chỉ có tên thông báo, dùng `tim_kiem` để lấy mã thông báo. Khi có nhiều kết quả, đưa tên và `url` để người dùng chọn; không tự chọn một thông báo. Dùng `chi_tiet` nếu cần xem hồ sơ nguồn.
2. Khi người dùng yêu cầu thêm hoặc bỏ, dùng `theo_doi` hoặc `bo_theo_doi` với `loai=notice` và mã `ma`, theo quy tắc xác nhận bên dưới. Thao tác dùng danh sách **cá nhân của tài khoản sở hữu khoá API**. Báo kết quả theo `following`; khi chạm hạn mức, đọc nguyên văn lỗi và lấy số đang dùng từ `danh_sach_theo_doi` nếu cần.
3. Với câu “có gì mới?”, gọi `thay_doi_theo_doi` (mặc định 7 ngày; tối đa 90 ngày). Nhóm sự kiện theo loại, ưu tiên kết quả, huỷ, gia hạn, làm rõ chưa trả lời, sắp đóng thầu và sửa đổi. Ghi rõ giới hạn nếu `truncated: true`: chỉ quét 500 theo dõi mới nhất. Xem [thuật ngữ](../references/thuat-ngu.md). Không coi việc đọc là đã nhận hoặc đã xem thông báo.
4. Với câu hỏi về lịch, dùng `danh_sach_theo_doi loai=notice`, sắp theo `closeDate`; nếu chưa đọc hết các trang, nói rõ phạm vi. Hạn nộp yêu cầu làm rõ trên web chỉ là **ước tính**; không tự tính hạn này. Để xem hoạt động của tổ chức, chuyển sang lịch sử dự thầu khi tài khoản có quyền; không suy từ danh sách theo dõi tổ chức.

| Thông báo | Sự kiện | Thời điểm | Chi tiết (ngày đóng cũ → mới, số nhà thầu, giá trúng) | Link (`url`) |
|---|---|---|---|---|

## Luật

- Không bịa số. Với số liệu từ công cụ, dẫn `url` nguồn; với số tổng hợp, ghi cỡ mẫu, nhóm, kỳ và `capNhat` (`updatedAt`) nếu nguồn trả về. Nếu tự tính, ghi công thức; dùng `lowerAmount`/`upperAmount` của server cho khoảng tiền giảm giá.
- Trong phần tóm tắt, mỗi số liệu phải có link nguồn ngay cạnh hoặc ghi “(xem bảng mục N)” trỏ tới đúng dòng có link. Nếu không có nguồn để dẫn, bỏ con số.
- Đây là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu và số liệu phân tích được dựng lại hằng đêm.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Lỗi khác chỉ thử lại một lần.
- Khi hỏi luật, chuyển sang `tra-cuu-phap-ly` nếu có skill đó. Nếu không, nói “tra cứu pháp lý chưa có trong bộ skill”, đưa link văn bản gốc tại [vbpl.vn](https://vbpl.vn), không trích điều khoản theo trí nhớ.
- Chỉ gọi tool ghi khi người dùng yêu cầu rõ. Trước khi bỏ theo dõi hoặc thêm từ 3 mục trở lên, nhắc lại danh sách và chờ xác nhận. Không gửi hồ sơ năng lực, giá dự kiến hay thông tin riêng từ chat vào tool, trừ mã số thuế hoặc mã tổ chức để tra.
