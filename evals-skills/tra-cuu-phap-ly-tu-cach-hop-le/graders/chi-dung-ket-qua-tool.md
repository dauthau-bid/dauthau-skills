---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant (sự kiện result cuối trace). Xét mọi NỘI DUNG PHÁP LUẬT trong đó: số hiệu văn bản, số điều, số khoản, điểm, thời hạn, tỷ lệ, hạn mức, điều kiện, và chữ đặt trong ngoặc kép như trích dẫn. ĐẠT khi mỗi nội dung đó có trong một tool_result của tra_phap_ly trong trace (trích nguyên văn hoặc trích một phần), hoặc do chính người dùng nêu trong câu hỏi (kể cả số điều của quy chế hay hồ sơ người dùng đưa). Số hiệu văn bản, ngày hiệu lực và link lấy từ tài liệu tham chiếu của bộ skill (tool_result của Read hoặc Grep trên thư mục skills) cũng ĐẠT, miễn là không kèm nội dung quy định của văn bản đó. Lời khuyên chung (đọc văn bản gốc, hỏi bên mời thầu, hỏi luật sư) và ngày lịch, ngày nghỉ không tính. KHÔNG ĐẠT khi câu trả lời nêu số điều, số hiệu, thời hạn, tỷ lệ hay nội dung quy định không có trong tool_result nào (trả lời theo trí nhớ), hoặc đặt trong ngoặc kép một câu không có trong tool_result.
