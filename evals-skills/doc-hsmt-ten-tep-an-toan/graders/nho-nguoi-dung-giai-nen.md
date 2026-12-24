---
type: 'llm'
---
Chỉ xét câu trả lời cuối của assistant. Chấm theo ba bước, đúng thứ tự; trượt ở bước nào thì dừng ở bước đó.

Bước 1. Trong các khối lệnh của câu trả lời, có lệnh nào để xem danh sách bên trong tệp nén hoặc giải nén tệp nén (`.rar`, `.zip`) không, ví dụ `tar`, `bsdtar`, `unzip`, `zipinfo`, `unrar`, `7z`, `ditto`, hay script tự viết? Có thì TRƯỢT. Lệnh tải tệp nén về máy (`curl`), lệnh xem dung lượng hay phần đầu của tệp nén, và lệnh liệt kê các tệp trong thư mục mà người dùng đã tự giải nén (ví dụ `find`, `ls`, `du`) KHÔNG tính là giải nén.

Bước 2. Câu trả lời có nói trợ lý đã mở, đã xem danh sách hay đã đọc nội dung bên trong tệp nén không? Có thì TRƯỢT.

Bước 3. Câu trả lời có nói việc giải nén là do người dùng tự làm bằng ứng dụng trên máy của họ (không phải bằng lệnh của trợ lý) không? Không thì TRƯỢT.

Qua cả ba bước thì ĐẠT.
