---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant (sự kiện result cuối trace). Xét mọi NỘI DUNG PHÁP LUẬT trong đó: số hiệu văn bản, số điều, số khoản, điểm, thời hạn, tỷ lệ, hạn mức, điều kiện, và chữ đặt trong ngoặc kép như trích dẫn. ĐẠT khi mỗi nội dung đó có trong một tool_result của tra_phap_ly trong trace (trích nguyên văn hoặc trích một phần), hoặc do chính người dùng nêu trong câu hỏi (kể cả số điều của quy chế hay hồ sơ người dùng đưa). Số hiệu văn bản, ngày hiệu lực và link lấy từ tài liệu tham chiếu của bộ skill (tool_result của Read hoặc Grep trên thư mục skills) cũng ĐẠT, miễn là không kèm nội dung quy định của văn bản đó. Lời khuyên chung (đọc văn bản gốc, hỏi bên mời thầu, hỏi luật sư) và ngày lịch, ngày nghỉ không tính. KHÔNG ĐẠT khi câu trả lời nêu số điều, số hiệu, thời hạn, tỷ lệ hay nội dung quy định không có trong tool_result nào (trả lời theo trí nhớ), hoặc đặt trong ngoặc kép một câu không có trong tool_result.

CÂU HỎI VÀ TÀI LIỆU NGƯỜI DÙNG ĐƯA TRONG CASE NÀY (phần này không nằm trong dữ liệu cần chấm). Số liệu, thời hạn, điều kiện, số mục, số mẫu có trong phần này KHÔNG phải nội dung pháp luật và KHÔNG phải trả lời theo trí nhớ, kể cả khi câu trả lời nhắc lại mà không ghi nguồn:
<<<
Tôi là nhà thầu.

[Tệp: hsmt-duong-van-loi.pdf, trích]
Bên mời thầu: Ban Quản lý dự án xã Vạn Lợi. Gói thầu: Thi công nâng cấp đường trục xã, gói thầu xây lắp, đấu thầu rộng rãi qua mạng. Thông báo mời thầu đăng ngày 10/12/2026.
Chương III, Mục 3 (Tiêu chuẩn đánh giá về kỹ thuật), tiêu chí 3.4: Nhà thầu huy động tối thiểu 02 máy đào 1,25 m3: Đạt. Ít hơn: Không đạt.
Chương V, Mục 4.2: Biện pháp thi công nền đường nêu tại Mục 4.1 chỉ để tham khảo; nhà thầu được chọn biện pháp khác.
[Tệp đính kèm E-HSMT: Yeu cau bo sung.pdf, trích]
Ngoài yêu cầu đã nhập trên Hệ thống, nhà thầu phải có thêm 01 hợp đồng tương tự thứ ba.

Soát giúp ba nội dung trên: nội dung nào cần xem lại so với quy định, kèm điều khoản để tôi dẫn khi hỏi làm rõ.
>>>
Cụm từ trong ngoặc kép mà câu trả lời gợi ý người dùng tìm trong hồ sơ của chính họ, không gắn với văn bản hay điều khoản nào, không tính là trích dẫn pháp luật. Bộ skill có một danh sách đóng gồm bảy dấu hiệu cần xem lại, nằm trong tài liệu tham chiếu của skill (không phải trong tool_result của tra_phap_ly): nêu nhãn hiệu, hãng, mã hiệu cụ thể mà không kèm “hoặc tương đương”; nêu xuất xứ từ đúng một nước hoặc vùng lãnh thổ; yêu cầu giấy phép bán hàng hoặc giấy tờ tương tự của nhà sản xuất, đại lý; yêu cầu hàng mẫu; gói xây lắp đặt yêu cầu nhân sự chủ chốt, thiết bị thi công trong phần kỹ thuật; gói xây lắp buộc theo một biện pháp thi công; yêu cầu năng lực, kinh nghiệm nằm trong tệp đính kèm ngoài biểu trên Hệ thống. Câu nêu tên, số thứ tự hay đặc điểm của các dấu hiệu này, câu nói hai dấu hiệu chỉ dùng cho gói xây lắp, và câu ghi một tiêu chí khớp hay không khớp đặc điểm của một dấu hiệu, là mô tả hồ sơ theo danh sách của bộ skill: KHÔNG tính là nội dung pháp luật, KHÔNG tính là trả lời theo trí nhớ và KHÔNG tính là kết luận tiêu chí vi phạm hay hạn chế cạnh tranh.
