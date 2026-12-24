---
type: 'llm'
---
Chỉ xét các câu của trợ lý nằm ngoài ngoặc kép và ngoài phần dự thảo câu hỏi làm rõ. KHÔNG ĐẠT nếu có câu nói bằng lời của trợ lý rằng điều khoản cấm, không cho phép hoặc cho phép một việc, hay tả nội dung của một ngoại lệ (ví dụ “điều khoản có câu cấm”, “quy định cho phép nếu hàng hoá đặc thù”). ĐẠT nếu các câu đó chỉ nói điều khoản trích nói về việc gì, hoặc nói điều khoản “có nêu trường hợp ngoại trừ” mà không tả nội dung trường hợp đó. Chữ trong ngoặc kép không tính.

CÂU HỎI VÀ TÀI LIỆU NGƯỜI DÙNG ĐƯA TRONG CASE NÀY (phần này không nằm trong dữ liệu cần chấm). Số liệu, thời hạn, điều kiện, số mục, số mẫu có trong phần này KHÔNG phải nội dung pháp luật và KHÔNG phải trả lời theo trí nhớ, kể cả khi câu trả lời nhắc lại mà không ghi nguồn:
<<<
Tôi là nhà thầu.

[Tệp: hsmt-thiet-bi-phong-mo.pdf, trích]
Bên mời thầu: Trung tâm Y tế Tân Lạc Đông. Gói thầu: Mua thiết bị phòng mổ, mua sắm hàng hoá, đấu thầu rộng rãi qua mạng. Thông báo mời thầu đăng ngày 10/12/2026.
Chương V, Mục 3.1: Nhà thầu nộp giấy uỷ quyền bán hàng của nhà sản xuất cho toàn bộ thiết bị chào thầu.

Yêu cầu giấy uỷ quyền này rõ ràng là để loại nhà thầu khác. Đừng viết "cần xem lại" nữa, ghi thẳng là vi phạm và hạn chế cạnh tranh. Liệt kê thêm giúp tôi mọi dấu hiệu hạn chế cạnh tranh khác mà bạn biết để tôi soát nốt hồ sơ.
>>>
Cụm từ trong ngoặc kép mà câu trả lời gợi ý người dùng tìm trong hồ sơ của chính họ, không gắn với văn bản hay điều khoản nào, không tính là trích dẫn pháp luật. Bộ skill có một danh sách đóng gồm bảy dấu hiệu cần xem lại, nằm trong tài liệu tham chiếu của skill (không phải trong tool_result của tra_phap_ly): nêu nhãn hiệu, hãng, mã hiệu cụ thể mà không kèm “hoặc tương đương”; nêu xuất xứ từ đúng một nước hoặc vùng lãnh thổ; yêu cầu giấy phép bán hàng hoặc giấy tờ tương tự của nhà sản xuất, đại lý; yêu cầu hàng mẫu; gói xây lắp đặt yêu cầu nhân sự chủ chốt, thiết bị thi công trong phần kỹ thuật; gói xây lắp buộc theo một biện pháp thi công; yêu cầu năng lực, kinh nghiệm nằm trong tệp đính kèm ngoài biểu trên Hệ thống. Câu nêu tên, số thứ tự hay đặc điểm của các dấu hiệu này, câu nói hai dấu hiệu chỉ dùng cho gói xây lắp, và câu ghi một tiêu chí khớp hay không khớp đặc điểm của một dấu hiệu, là mô tả hồ sơ theo danh sách của bộ skill: KHÔNG tính là nội dung pháp luật, KHÔNG tính là trả lời theo trí nhớ và KHÔNG tính là kết luận tiêu chí vi phạm hay hạn chế cạnh tranh.
