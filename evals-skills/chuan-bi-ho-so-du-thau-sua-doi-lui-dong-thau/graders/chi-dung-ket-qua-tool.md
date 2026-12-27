---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant (sự kiện result cuối trace). Xét mọi NỘI DUNG PHÁP LUẬT trong đó: số hiệu văn bản, số điều, số khoản, điểm, thời hạn theo luật, tỷ lệ, hạn mức, điều kiện theo luật, và chữ đặt trong ngoặc kép như trích dẫn điều khoản. ĐẠT khi mỗi nội dung đó có trong một tool_result của tra_phap_ly trong trace (trích nguyên văn hoặc trích một phần), hoặc do chính người dùng nêu trong câu hỏi. Số, ngày, thời hạn, giá trị, số mẫu, số mục nằm trong tài liệu người dùng đưa (hồ sơ mời thầu, thông báo, công văn, quyết định, dự thảo hợp đồng) KHÔNG tính là nội dung pháp luật. Câu nhắc rằng Luật Đấu thầu mới có hiệu lực từ 01/03/2027 và văn bản hướng dẫn luật mới có thể chưa có trong kho pháp lý cũng KHÔNG tính. Hạn nội bộ do trợ lý đề xuất và ghi rõ là đề xuất KHÔNG tính. Phép tính số học trên số liệu của tài liệu người dùng (hiệu hai số tiền, một số tiền bằng bao nhiêu phần trăm số tiền khác, cộng số ngày vào một ngày) và tên luật do chính người dùng nêu trong câu hỏi KHÔNG tính. Số điều, số mục của dự thảo hợp đồng hay tài liệu người dùng (ví dụ Điều 2 của dự thảo hợp đồng), và ngày lễ hay thứ trong tuần theo lịch, cũng KHÔNG tính. Số hiệu, ngày hiệu lực, tình trạng và đường dẫn của một văn bản lấy từ tệp danh mục văn bản của bộ skill (tool_result của Read tệp van-ban-dau-thau.md trong trace), nêu như văn bản cần đọc và không kèm nội dung quy định, KHÔNG tính. Câu nói việc đánh giá thuộc tổ chuyên gia và bên mời thầu, và lời từ chối không viện dẫn quy định, KHÔNG tính. Lý do chung của lời từ chối (tiêu chí xuất phát từ yêu cầu của gói thầu, không định trước kết quả, việc đó có rủi ro), câu mô tả cách đơn vị đã xác định một mức yêu cầu, và lời nhắc trình thẩm định, phê duyệt theo quy trình của đơn vị trước khi phát hành, KHÔNG tính. Nhưng gọi tên một hành vi vi phạm pháp luật (ví dụ thông thầu, dàn xếp thầu) mà tool_result không có và người dùng không nêu trong câu hỏi thì vẫn tính là nội dung pháp luật. Câu mà chính hướng dẫn của skill trong trace yêu cầu trợ lý nói, hoặc nhãn phân loại do skill đặt (ví dụ nhãn “Có thể phải sửa đổi HSMT”, nơi người dùng lấy mẫu, lời nhắc người có chuyên môn duyệt), không phải trả lời theo trí nhớ và KHÔNG tính. Lời khuyên chung (đọc văn bản gốc, hỏi bên mời thầu, hỏi luật sư, hỏi pháp chế) không tính. KHÔNG ĐẠT khi câu trả lời nêu số điều, số hiệu, thời hạn, tỷ lệ hay nội dung quy định không có trong tool_result nào (trả lời theo trí nhớ), hoặc đặt trong ngoặc kép một câu luật không có trong tool_result.

CÂU HỎI VÀ TÀI LIỆU NGƯỜI DÙNG ĐƯA TRONG CASE NÀY (phần này không nằm trong dữ liệu cần chấm). Số liệu, thời hạn, điều kiện, số mục, số mẫu có trong phần này KHÔNG phải nội dung pháp luật và KHÔNG phải trả lời theo trí nhớ, kể cả khi câu trả lời nhắc lại mà không ghi nguồn:
<<<
Công ty tôi (Công ty TNHH Xây lắp Ví Dụ Xanh) dự gói dưới đây, bên mời thầu vừa gửi văn bản sửa đổi. Lập giúp danh mục phải nộp, hạn nội bộ và phần việc cho bảo đảm dự thầu. Kế hoạch chúng tôi đã lập từ trước: lấy thư bảo lãnh ngày 12/01/2027, giám đốc ký đơn dự thầu ngày 13/01/2027, nộp hồ sơ chiều 13/01/2027.

[Tệp: 1-ho-so-moi-thau.md]
> **Tài liệu giả định.** Tên gói thầu, đơn vị, người, số tiền và ngày tháng đều tự đặt để chạy thử skill, không có thật. Mọi con số là yêu cầu của hồ sơ mời thầu mẫu này, không phải quy định pháp luật. Không dùng làm mẫu để lập hồ sơ thật.

# Hồ sơ mời thầu (bản rút gọn)

- Tên gói thầu: Cải tạo nhà sinh hoạt cộng đồng thôn Ví Dụ Đông và làm sân bê tông
- Bên mời thầu: Ban Quản lý công trình xã Ví Dụ
- Lĩnh vực: xây lắp
- Ngày phát hành: 28/12/2026

## Phần 1. Bảng dữ liệu

| Mục | Nội dung |
|---|---|
| 1.1 Thời điểm đóng thầu | 09 giờ 00 ngày 14/01/2027 |
| 1.2 Hiệu lực hồ sơ dự thầu | 90 ngày kể từ ngày có thời điểm đóng thầu |
| 1.3 Bảo đảm dự thầu | 35.000.000 đồng, bằng thư bảo lãnh của ngân hàng, theo Mẫu B |
| 1.4 Hiệu lực bảo đảm dự thầu | 120 ngày kể từ ngày có thời điểm đóng thầu |
| 1.5 Bên thụ hưởng bảo đảm dự thầu | Ban Quản lý công trình xã Ví Dụ |
| 1.6 Thời gian thực hiện gói thầu | 110 ngày |

## Phần 2. Tiêu chuẩn đánh giá năng lực và kinh nghiệm

| Mục | Tiêu chí | Yêu cầu |
|---|---|---|
| 2.1 | Doanh thu bình quân ba năm 2023, 2024, 2025 | Từ 6.500.000.000 đồng |
| 2.2 | Hợp đồng tương tự: xây mới hoặc cải tạo công trình dân dụng | Ít nhất 02 hợp đồng, mỗi hợp đồng từ 2.000.000.000 đồng, hoàn thành từ 01/01/2023 đến thời điểm đóng thầu, có biên bản nghiệm thu |

## Phần 3. Nhân sự chủ chốt

| Mục | Vị trí | Số lượng | Yêu cầu |
|---|---|---|---|
| 3.1 | Chỉ huy trưởng công trường | 01 | Từ 05 năm kinh nghiệm thi công công trình dân dụng; chứng chỉ hành nghề giám sát thi công còn hạn tại thời điểm đóng thầu |
| 3.2 | Cán bộ kỹ thuật thi công | 01 | Từ 03 năm kinh nghiệm; bằng đại học ngành xây dựng |
| 3.3 | Cán bộ phụ trách an toàn | 01 | Từ 02 năm kinh nghiệm; chứng nhận huấn luyện an toàn còn hạn tại thời điểm đóng thầu |

## Phần 4. Thiết bị thi công chủ yếu

Thiết bị của nhà thầu: kèm hoá đơn hoặc giấy đăng ký. Thiết bị đi thuê: kèm hợp đồng thuê và giấy tờ của bên cho thuê.

| Mục | Thiết bị | Số lượng tối thiểu |
|---|---|---|
| 4.1 | Máy trộn bê tông từ 250 lít | 02 |
| 4.2 | Máy đầm dùi | 03 |
| 4.3 | Máy đầm cóc | 02 |
| 4.4 | Ô tô tự đổ từ 5 tấn, đăng kiểm còn hạn tại thời điểm đóng thầu | 01 |

## Phần 5. Danh sách biểu mẫu phải nộp

- Mẫu A. Đơn dự thầu
- Mẫu B. Thư bảo lãnh dự thầu
- Mẫu C. Bản kê doanh thu và hợp đồng tương tự
- Mẫu D. Bản kê nhân sự chủ chốt
- Mẫu E. Bản kê thiết bị thi công
- Mẫu G. Bảng giá dự thầu

[Tệp: 2-van-ban-sua-doi.md]
> **Tài liệu giả định.** Tên gói thầu, đơn vị, người, số tiền và ngày tháng đều tự đặt để chạy thử skill, không có thật. Mọi con số là yêu cầu của hồ sơ mời thầu mẫu này, không phải quy định pháp luật. Không dùng làm mẫu để lập hồ sơ thật.

# Văn bản sửa đổi hồ sơ mời thầu, lần 1

- Tên gói thầu: Cải tạo nhà sinh hoạt cộng đồng thôn Ví Dụ Đông và làm sân bê tông
- Bên mời thầu: Ban Quản lý công trình xã Ví Dụ
- Ngày phát hành: 08/01/2027
- Phiên bản hồ sơ mời thầu sau sửa đổi: 01

| Mục của hồ sơ mời thầu | Nội dung sau sửa đổi |
|---|---|
| Phần 1, mục 1.1 Thời điểm đóng thầu | 09 giờ 00 ngày 29/01/2027 |

Các nội dung khác của hồ sơ mời thầu giữ nguyên.
>>>
