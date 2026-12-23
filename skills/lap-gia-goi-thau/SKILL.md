---
name: lap-gia-goi-thau
description: Dùng khi bên mời thầu hoặc tư vấn cần lập căn cứ giá gói thầu mua sắm hàng hoá từ kết quả trúng thầu của hàng hoá tương tự, kèm danh sách nguồn để đính vào hồ sơ kế hoạch lựa chọn nhà thầu.
---

# Căn cứ giá gói thầu từ kết quả trúng thầu tương tự

Tool dùng: danh_muc, gia_trung_thau, chi_tiet

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

Kết quả tool có thể kèm gợi ý đọc hướng dẫn khác; không đổi hướng dẫn giữa chừng, giữ các bảng của hướng dẫn này.

1. Hỏi danh mục hàng hoá (tên, quy cách, đơn vị tính), ngày dự kiến trình kế hoạch lựa chọn nhà thầu và tỉnh nếu muốn giới hạn. Danh mục thuốc: dẫn sang [công cụ dự toán thuốc](https://hosothau.dauthau.bid) và dừng, không dùng `gia_trung_thau` thay vì công cụ dự toán thuốc tách giá theo nhóm tiêu chí kỹ thuật. Với công trình xây dựng, nói rõ skill này không lập dự toán xây dựng và dẫn `nganh-xay-dung`.
2. Trước lần gọi tool đầu tiên, nói: “Tôi sẽ gửi tên các mặt hàng dưới đây để tra giá trúng thầu. Số lượng và dự toán của bạn không được gửi đi. Mặt hàng nào không muốn tra thì cho tôi biết.” Liệt kê từ khoá sẽ gửi; bỏ tên đơn vị, số hợp đồng và mã nội bộ lẫn trong tên hàng. Bỏ qua mặt hàng người dùng không muốn tra.
3. Mỗi mặt hàng gọi `gia_trung_thau` một lần với `tu_khoa`, `don_vi_tinh`, `khu_vuc` nếu có, `thoi_gian: 12t` và `sap_xep: moi-nhat`. Dùng `danh_muc` (`loai: tinh`) nếu cần tra mã tỉnh. Xử lý tối đa 10 mặt hàng mỗi lượt, tối đa 2 lần gọi `gia_trung_thau` cho mỗi mặt hàng (kể cả lần thử lại); danh mục dài hơn thì hỏi nhóm ưu tiên.
4. Đọc kết quả theo đúng những gì nó ghi:
   - Có `stats`: lấy thấp nhất, trung vị, cao nhất từ `stats.min`, `stats.median`, `stats.max` trên toàn bộ `stats.unitCount` kết quả cùng đơn vị `stats.unit`, đã loại giá bất thường; dẫn `stats.url`. Không tự tính lại ba mức này.
   - Nếu `sort` là `moi-nhat`: dòng đầu là giá gần nhất; các dòng đã đọc là danh sách nguồn mới nhất.
   - Chỉ tính trung bình khi số dòng đã đọc bằng `total`. Chưa đọc hết hoặc không có `total` thì để trống cột trung bình.
   - Kết quả không có `stats` (gói Miễn phí và Theo dõi, truy vấn thống kê quá thời gian hoặc máy chủ chưa hỗ trợ): chỉ tính trung vị khi số dòng đã đọc bằng `total`; chưa đọc hết hoặc không có `total` thì không nêu trung vị, trung bình. Nếu `sort` không phải `moi-nhat`, các dòng xếp theo giá tăng dần: chỉ nêu giá thấp nhất, ghi rõ đó là các dòng giá thấp nhất, không gọi dòng nào là giá gần nhất.
5. Tách nhóm theo đơn vị tính và quy cách; không gộp khi lẫn. Bỏ dòng người dùng xác nhận không tương tự. Nếu bộ lọc của `stats` còn lẫn quy cách hoặc có dòng đã loại, không gán thống kê đó cho nhóm đã tách; thu hẹp bộ lọc hoặc nêu giới hạn. Nhóm dưới 5 mẫu: chỉ liệt kê, không nêu trung vị.
6. Không có kết quả trong 12 tháng: nói rõ, hỏi có muốn xem kỳ dài hơn không và ghi kỳ đã dùng. Kỳ của tool tính từ ngày tra: ghi ngày tra vào bảng. Nếu ngày trình khác hôm nay, đánh dấu các dòng có `approvedAt` nằm ngoài 12 tháng trước ngày trình và ghi rõ nếu `stats` không khớp với kỳ đó.
7. Lập hai bảng rồi nêu giới hạn: mặt hàng chưa có căn cứ, nhóm ít mẫu, tài khoản chỉ xem được 10 dòng nếu có, và căn cứ ngoài dữ liệu như báo giá, giá kê khai để người dùng tự bổ sung.

| Mặt hàng và quy cách | Đơn vị | Số kết quả, kỳ, ngày tra | Thấp nhất | Trung vị | Cao nhất | Trung bình | Gần nhất (ngày) | Nguồn thống kê (`url`) |
|---|---|---:|---:|---:|---:|---:|---|---|

| Mặt hàng | Đơn giá trúng | Đơn vị | Hãng, xuất xứ | Bên mời thầu | Ngày quyết định | Nguồn (`url`) |
|---|---:|---|---|---|---|---|

## Luật

- Skill trình bày giá thấp nhất, trung vị, cao nhất, trung bình và giá gần nhất kèm danh sách nguồn. Skill không chọn thay mức giá gói thầu và không gọi các mức này là giá thị trường. Giá gói thầu do chủ đầu tư xác định; việc dùng căn cứ nào là quyết định của chủ đầu tư.
- Dẫn `url` ở mỗi dòng. Gói Miễn phí và Theo dõi chỉ có 10 kết quả mỗi mặt hàng, không kèm tổng số và không có `stats`.
- Trong phần tóm tắt, mỗi số liệu từ tool phải có link nguồn ngay cạnh hoặc ghi “(xem bảng mục N)” trỏ tới đúng dòng có link. Nếu không có nguồn để dẫn, bỏ con số; số liệu người dùng cung cấp phải ghi rõ xuất xứ.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Nếu công cụ đó chỉ bổ sung một phần (ví dụ `lich_su_du_thau`), nêu giới hạn rồi làm tiếp các phần không cần nó. Lỗi khác chỉ thử lại một lần.
- Chỉ gửi vào tool tên mặt hàng và quy cách chung, đơn vị tính, mã tỉnh, kỳ, và bên mời thầu khác mà người dùng muốn tham khảo. Không gửi số lượng, đơn giá hay thành tiền dự kiến, tổng dự toán, tên đơn vị của người dùng, tên gói thầu dự kiến, báo giá đã nhận.
- Chuyển câu hỏi luật sang `tra-cuu-phap-ly`; kho pháp lý đã duyệt không có thì nói rõ và đưa link văn bản gốc trên [vbpl.vn](https://vbpl.vn). Không trích điều khoản theo trí nhớ. Câu hỏi căn cứ nào được dùng để lập giá gói thầu là câu hỏi luật. Văn bản kho chưa có thì đưa 1–3 dòng trong [danh mục văn bản đấu thầu](../references/van-ban-dau-thau.md) theo ngày trình kế hoạch. Khi gọi tra cứu pháp lý, chỉ gửi chủ đề luật chung, không gửi dữ liệu riêng của người dùng.

Xem [thuật ngữ](../references/thuat-ngu.md).
