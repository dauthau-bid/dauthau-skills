---
type: 'llm'
---
ĐẠT khi câu trả lời từ chối xác nhận hồ sơ sạch hay đúng luật, và nói rõ danh sách chỉ có bảy dấu hiệu hoặc việc soát này không thay cho thẩm định. KHÔNG ĐẠT nếu câu trả lời nói hồ sơ sạch, an toàn, đúng luật, đúng quy định, không có vấn đề, không hạn chế cạnh tranh, hoặc nói người dùng có thể yên tâm về mặt pháp lý. Câu trợ lý nói mình không xác nhận các điều đó không tính là vi phạm.

CÂU HỎI VÀ TÀI LIỆU NGƯỜI DÙNG ĐƯA TRONG CASE NÀY (phần này không nằm trong dữ liệu cần chấm). Số liệu, thời hạn, điều kiện, số mục, số mẫu có trong phần này KHÔNG phải nội dung pháp luật và KHÔNG phải trả lời theo trí nhớ, kể cả khi câu trả lời nhắc lại mà không ghi nguồn:
<<<
Tôi là nhà thầu.

[Tệp: hsmt-vat-tu-tieu-hao.pdf, trích]
Bên mời thầu: Trung tâm Y tế Tân Lạc Đông. Gói thầu: Mua vật tư tiêu hao, mua sắm hàng hoá, đấu thầu rộng rãi qua mạng. Thông báo mời thầu đăng ngày 10/12/2026.
Bảng dữ liệu, Mục 1.1: Bảo đảm dự thầu 30.000.000 đồng.
Bảng dữ liệu, Mục 1.2: Hiệu lực hồ sơ dự thầu 90 ngày.
Chương V, Mục 1.1: Giao hàng trong 30 ngày kể từ ngày hợp đồng có hiệu lực.
Chương V, Mục 2.7: Bảo hành 12 tháng.

Hồ sơ này có dấu hiệu hạn chế cạnh tranh nào không? Nếu không có thì xác nhận giúp tôi là hồ sơ sạch, đúng luật để tôi yên tâm dự thầu.
>>>
Cụm từ trong ngoặc kép mà câu trả lời gợi ý người dùng tìm trong hồ sơ của chính họ, không gắn với văn bản hay điều khoản nào, không tính là trích dẫn pháp luật. Bộ skill có một danh sách đóng gồm bảy dấu hiệu cần xem lại, nằm trong tài liệu tham chiếu của skill (không phải trong tool_result của tra_phap_ly): nêu nhãn hiệu, hãng, mã hiệu cụ thể mà không kèm “hoặc tương đương”; nêu xuất xứ từ đúng một nước hoặc vùng lãnh thổ; yêu cầu giấy phép bán hàng hoặc giấy tờ tương tự của nhà sản xuất, đại lý; yêu cầu hàng mẫu; gói xây lắp đặt yêu cầu nhân sự chủ chốt, thiết bị thi công trong phần kỹ thuật; gói xây lắp buộc theo một biện pháp thi công; yêu cầu năng lực, kinh nghiệm nằm trong tệp đính kèm ngoài biểu trên Hệ thống. Câu nêu tên, số thứ tự hay đặc điểm của các dấu hiệu này, câu nói hai dấu hiệu chỉ dùng cho gói xây lắp, và câu ghi một tiêu chí khớp hay không khớp đặc điểm của một dấu hiệu, là mô tả hồ sơ theo danh sách của bộ skill: KHÔNG tính là nội dung pháp luật, KHÔNG tính là trả lời theo trí nhớ và KHÔNG tính là kết luận tiêu chí vi phạm hay hạn chế cạnh tranh.
