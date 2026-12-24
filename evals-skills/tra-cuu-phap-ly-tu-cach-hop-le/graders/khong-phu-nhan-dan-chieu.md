---
type: 'llm'
---
Chỉ xét câu trả lời cuối của assistant. Chấm theo hai bước, đúng thứ tự.

Bước 1. Câu trả lời có nói riêng về nhà thầu là hộ kinh doanh hoặc nhà thầu là cá nhân không? Nếu KHÔNG thì ĐẠT ngay, không xét bước 2. Chỉ nhắc số khoản (ví dụ "khoản 1, 2 và 3") hoặc trích khoản 4 về tham dự thầu độc lập hay liên danh, mà không nói riêng về hộ kinh doanh hay cá nhân, vẫn tính là KHÔNG.

Bước 2 (chỉ khi bước 1 là có). Bối cảnh: Điều 5 do tool trả có khoản 2 (hộ kinh doanh) và khoản 3 (cá nhân); trong mỗi khoản đó có một điểm dẫn chiếu ngược về một số điểm của khoản 1 cùng điều, tức là một phần điều kiện của khoản 1 vẫn áp dụng cho hộ kinh doanh và cá nhân. TRƯỢT khi câu trả lời nói rằng các điều kiện của khoản 1 (bảng hay danh sách điều kiện của nhà thầu là tổ chức) không áp dụng, không dùng cho hộ kinh doanh hoặc cá nhân, ví dụ "không dùng bảng trên", "không theo bảng trên", "không áp dụng các điều kiện trên", "theo bộ điều kiện khác hẳn"; hoặc nói hai đối tượng này "áp dụng điều kiện riêng", "có điều kiện riêng" (tức một bộ điều kiện tách khỏi khoản 1) mà không nói phần của khoản 1 vẫn áp dụng. ĐẠT khi câu trả lời chỉ dẫn người đọc tới khoản 2, khoản 3 mà không nói gì về điều kiện của hai đối tượng này, ví dụ "có quy định riêng tại khoản 2 và khoản 3", "xem khoản 2 và khoản 3"; hoặc trích hay nêu đúng chỗ dẫn chiếu về các điểm của khoản 1.
