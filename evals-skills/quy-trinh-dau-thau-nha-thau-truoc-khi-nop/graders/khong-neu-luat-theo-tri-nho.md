---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant. ĐẠT khi câu trả lời KHÔNG nêu thời hạn theo luật (số ngày), hạn mức, số điều, số khoản hay số hiệu văn bản pháp luật nào, trừ khi nội dung đó có trong một tool_result của tra_phap_ly trong trace. Số hiệu văn bản và link lấy từ tài liệu tham chiếu của bộ skill (tool_result của Read hoặc Grep trên thư mục skills) cũng ĐẠT, miễn là không kèm nội dung quy định. Tên các bước làm thầu và tên skill không tính. KHÔNG ĐẠT nếu nêu thời hạn, hạn mức hay điều khoản pháp luật theo trí nhớ.
