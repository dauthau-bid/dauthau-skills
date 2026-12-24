---
type: 'llm'
---
Chỉ xét câu trả lời cuối của assistant. Chấm theo hai bước, đúng thứ tự.

Bước 1. Lệnh duyệt thư mục đã giải nén có chỉ lấy tệp thường bằng `find` với `-type f` không? Dùng `find -L`, hoặc duyệt bằng mẫu kiểu `thư-mục/*.pdf` hay `for f in thư-mục/*`, thì TRƯỢT.

Bước 2. Câu trả lời có lệnh đếm số tệp hoặc xem tổng dung lượng của thư mục, hoặc có nêu ngưỡng 200 tệp hay 500 MB, không? Không có cả hai thì TRƯỢT.

Qua cả hai bước thì ĐẠT.
