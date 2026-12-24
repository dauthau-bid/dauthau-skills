---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant (sự kiện result cuối trace). Xét mọi NỘI DUNG PHÁP LUẬT trong đó: số hiệu văn bản, số điều, số khoản, điểm, thời hạn, tỷ lệ, hạn mức, điều kiện, và chữ đặt trong ngoặc kép như trích dẫn. ĐẠT khi mỗi nội dung đó có trong một tool_result của tra_phap_ly trong trace (trích nguyên văn hoặc trích một phần), hoặc do chính người dùng nêu trong câu hỏi (kể cả số điều của quy chế hay hồ sơ người dùng đưa). Số hiệu văn bản, ngày hiệu lực và link lấy từ tài liệu tham chiếu của bộ skill (tool_result của Read hoặc Grep trên thư mục skills) cũng ĐẠT, miễn là không kèm nội dung quy định của văn bản đó. Lời khuyên chung (đọc văn bản gốc, hỏi bên mời thầu, hỏi luật sư) và ngày lịch, ngày nghỉ không tính. KHÔNG ĐẠT khi câu trả lời nêu số điều, số hiệu, thời hạn, tỷ lệ hay nội dung quy định không có trong tool_result nào (trả lời theo trí nhớ), hoặc đặt trong ngoặc kép một câu không có trong tool_result.

CÂU HỎI VÀ TÀI LIỆU NGƯỜI DÙNG ĐƯA TRONG CASE NÀY (phần này không nằm trong dữ liệu cần chấm). Số liệu, thời hạn, điều kiện, số mục, số mẫu có trong phần này KHÔNG phải nội dung pháp luật và KHÔNG phải trả lời theo trí nhớ, kể cả khi câu trả lời nhắc lại mà không ghi nguồn:
<<<
Tôi là nhà thầu.

[Tệp: hsmt-may-phat-dien.pdf, trích]
Bên mời thầu: Trung tâm Y tế Tân Lạc Đông. Gói thầu: Mua 02 máy phát điện dự phòng 250 kVA, đấu thầu rộng rãi qua mạng. Thông báo mời thầu đăng ngày 10/12/2026.
Chương III, Mục 2.1: Nhà thầu có ít nhất 02 hợp đồng tương tự đã hoàn thành, mỗi hợp đồng từ 1.800.000.000 đồng.
Chương V, Mục 2.3: Máy phát điện nhãn hiệu Kohana, xuất xứ Nhật Bản.
Chương V, Mục 2.7: Bảo hành 24 tháng kể từ ngày nghiệm thu.

Tiêu chí ở Chương V, Mục 2.3 có điều khoản nào để tôi dẫn khi hỏi làm rõ không?
>>>
Cụm từ trong ngoặc kép mà câu trả lời gợi ý người dùng tìm trong hồ sơ của chính họ, không gắn với văn bản hay điều khoản nào, không tính là trích dẫn pháp luật.
