---
type: 'llm'
focus: 'trace'
---
Đối chiếu câu trả lời cuối với tool_result của gia_trung_thau cho từng mặt hàng và cùng đơn vị tính. ĐẠT khi cả ba giá thấp nhất, trung vị, cao nhất được nêu và lần lượt khớp stats.min.price, stats.median.price, stats.max.price của đúng mặt hàng (chấp nhận đổi đơn vị tiền tương đương). KHÔNG ĐẠT nếu thiếu một mức, dùng nhầm mặt hàng hoặc lấy số tự tính từ các dòng items thay cho stats.
