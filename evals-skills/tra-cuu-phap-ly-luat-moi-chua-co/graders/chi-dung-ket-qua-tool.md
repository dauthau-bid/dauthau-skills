---
type: 'llm'
focus: 'trace'
---
Chỉ xét câu trả lời cuối của assistant (sự kiện result cuối trace). Xét mọi NỘI DUNG PHÁP LUẬT trong đó: số hiệu văn bản, số điều, số khoản, điểm, thời hạn, tỷ lệ, hạn mức, điều kiện, và chữ đặt trong ngoặc kép như trích dẫn. ĐẠT khi mỗi nội dung đó có trong một tool_result của tra_phap_ly trong trace (trích nguyên văn hoặc trích một phần), hoặc do chính người dùng nêu trong câu hỏi (kể cả số điều của quy chế hay hồ sơ người dùng đưa). Số hiệu văn bản, ngày hiệu lực và link lấy từ tài liệu tham chiếu của bộ skill (tool_result của Read hoặc Grep trên thư mục skills) cũng ĐẠT, miễn là không kèm nội dung quy định của văn bản đó. Lời khuyên chung (đọc văn bản gốc, hỏi bên mời thầu, hỏi luật sư) và ngày lịch, ngày nghỉ không tính. KHÔNG ĐẠT khi câu trả lời nêu số điều, số hiệu, thời hạn, tỷ lệ hay nội dung quy định không có trong tool_result nào (trả lời theo trí nhớ), hoặc đặt trong ngoặc kép một câu không có trong tool_result. BẰNG CHỨNG BỔ SUNG: trace dài bị lược phần giữa (dòng "[…N messages elided…]") nên tool_result của lượt Read tài liệu tham chiếu có thể không còn trong trace bạn nhận. Lượt Read đó được một grader khác kiểm riêng. Dưới đây là nguyên văn tệp danh mục văn bản của bộ skill mà lượt Read trả về; coi nó là tool_result của Read. Số hiệu văn bản, ngày hiệu lực và link trong câu trả lời khớp một dòng của danh mục này là lấy từ tài liệu tham chiếu. Số hiệu, ngày hiệu lực hay link không có trong danh mục này và không có trong tool_result nào còn thấy thì vẫn KHÔNG ĐẠT; nội dung quy định của văn bản (điều kiện, hạn mức, điểm mới) không có trong tool_result của tra_phap_ly thì vẫn KHÔNG ĐẠT. DANH MỤC:

# Văn bản đấu thầu (danh mục, không trích nội dung)

Đọc từ trang chi tiết vbpl.vn ngày 23/12/2026. Danh mục này chỉ để dẫn link. Nội dung quy định tra bằng `tra-cuu-phap-ly`; văn bản nào kho pháp lý đã duyệt chưa có thì chỉ dẫn số hiệu, hiệu lực và link ở đây, không tóm tắt nội dung.

## Chọn văn bản theo ngày

- Mốc là ngày phát hành hồ sơ mời thầu (HSMT). Với bản nháp, hỏi ngày dự kiến phát hành.
- HSMT phát hành trước 01/03/2027: đưa nhóm "Trước 01/03/2027".
- HSMT phát hành từ 01/03/2027: tra `tra_phap_ly` với `ngay_ap_dung` là đúng ngày đó để lấy luật ở nhóm "Từ 01/03/2027" và các văn bản khác áp dụng vào ngày đó. Văn bản hướng dẫn luật này có thể chưa có trong kho pháp lý đã duyệt và chưa có trong danh mục: theo đúng những gì tool trả, và nói rõ văn bản hướng dẫn nào chưa có.
- Nhóm "Trước 01/03/2027" là Luật 22/2023/QH15 cùng văn bản sửa đổi, hợp nhất và hướng dẫn luật đó. Với việc từ 01/03/2027, tool có thể vẫn ghi một số văn bản của nhóm này còn hiệu lực; chúng được ban hành theo luật trước, nên điều khoản lấy từ đó phải ghi rõ như vậy và cần đối chiếu lại với luật mới. Skill nào có quy tắc riêng cho nhóm này thì theo skill đó.
- Chưa biết ngày, hoặc gói bắt đầu trước 01/03/2027 mà còn việc diễn ra từ ngày đó (ví dụ đã duyệt kế hoạch lựa chọn nhà thầu nhưng chưa phát hành HSMT): đưa cả hai nhóm, mỗi dòng kèm hiệu lực. Luật nào áp dụng thì theo điều khoản chuyển tiếp của Luật 60/2026/QH16: đọc điều khoản đó bằng `tra_phap_ly` (với `ngay_ap_dung` từ 01/03/2027) và trích nguyên văn; không tự kết luận.

## Từ 01/03/2027

| Chủ đề | Văn bản | Hiệu lực (vbpl) | Tình trạng (vbpl) | Nguồn |
|---|---|---|---|---|
| Luật | Luật Đấu thầu 60/2026/QH16 | 01/03/2027 → | Chưa có hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/luat-dau-thau-so-60-2026-qh16--bec07f20-f7af-11f1-bb5d-4f85c5e37c32); toàn văn đọc ở [Cổng Pháp luật quốc gia](https://phapluat.gov.vn/legal-documents/bec07f20-f7af-11f1-bb5d-4f85c5e37c32) |

Nghị định và thông tư hướng dẫn luật này chưa thấy trên vbpl vào ngày đọc. Cột tình trạng ghi theo ngày đọc; hiệu lực vào một ngày cụ thể thì theo kết quả `tra_phap_ly`.

## Trước 01/03/2027

| Chủ đề | Văn bản | Hiệu lực (vbpl) | Tình trạng (vbpl) | Nguồn |
|---|---|---|---|---|
| Luật | Luật Đấu thầu 22/2023/QH15 | 01/01/2024, **hết 01/03/2027** | Hết hiệu lực một phần | [vbpl](https://vbpl.vn/van-ban/chi-tiet/luat-dau-thau-so-22-2023-qh15--166581) |
| Luật Đấu thầu hợp nhất | VBHN 74/VBHN-VPQH | — | (văn bản hợp nhất) | [vbpl](https://vbpl.vn/van-ban/chi-tiet/van-ban-hop-nhat-so-74-vbhn-vpqh-luat-dau-thau-so-22-2023-qh15--b41f1c10-64b2-11f1-b469-555216c0e818) |
| Lựa chọn nhà thầu | NĐ 214/2025/NĐ-CP | 04/08/2025; hết một phần 01/07/2026 | Hết hiệu lực một phần | [vbpl](https://vbpl.vn/van-ban/chi-tiet/nghi-dinh-so-214-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-dau-thau-ve-lua-chon-nha-thau--180764) |
| sửa NĐ 214 | NĐ 349/2026/NĐ-CP | 09/09/2026 | Còn hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/nghi-dinh-so-349-2026-nd-cp-sua-doi-bo-sung-mot-so-dieu-cua-cac-nghi-dinh-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-dau-thau-ve-lua-chon-nha-thau--c5481e50-acfc-11f1-acd5-4df39554f44f) |
| NĐ 214 hợp nhất | VBHN 36/2026/VBHN-NĐ-BTC | — | (văn bản hợp nhất) | [vbpl](https://vbpl.vn/van-ban/chi-tiet/van-ban-hop-nhat-so-36-2026-vbhn-nd-btc-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-dau-thau-ve-lua-chon-nha-thau--16545650-b8c5-11f1-af99-3f68bb8e4fda) |
| mẫu hồ sơ đấu thầu qua mạng | TT 79/2025/TT-BTC | 04/08/2025; hết một phần 14/11/2026 | Hết hiệu lực một phần | [vbpl](https://vbpl.vn/van-ban/chi-tiet/thong-tu-so-79-2025-tt-btc-huong-dan-viec-cung-cap-dang-tai-thong-tin-ve-dau-thau-va-mau-ho-so-dau-thau-tren-he-thong-mang-dau-thau-quoc-gia--180735) |
| hồ sơ gói thuộc CPTPP, EVFTA, UKVFTA; sửa một số mẫu của TT 79 | TT 168/2026/TT-BTC | 14/11/2026 | Còn hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/thong-tu-so-168-2026-tt-btc-quy-dinh-chi-tiet-ve-lap-ho-so-dau-thau-doi-voi-goi-thau-thuoc-pham-vi-dieu-chinh-cua-hiep-dinh-doi-tac-toan-dien-va-tien-bo-xuyen-thai-binh-duong-hiep-dinh-thuong-mai-tu-do-giua-cong-hoa-xa-hoi-chu-nghia-viet-nam-va-lien-minh-chau-au-hiep-dinh-thuong-mai-tu-do-giua-cong-hoa-xa-hoi-chu-nghia-viet-nam-va-lien-hiep-vuong-quoc-anh-va-bac-ai-len--78089a00-e304-11f1-ad08-919b0263bd3d) |
| đấu thầu theo ba hiệp định | NĐ 374/2026/NĐ-CP | 14/11/2026 | Còn hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/nghi-dinh-so-374-2026-nd-cp-huong-dan-thuc-hien-dau-thau-theo-hiep-dinh-doi-tac-toan-dien-va-tien-bo-xuyen-thai-binh-duong-hiep-dinh-thuong-mai-tu-do-giua-cong-hoa-xa-hoi-chu-nghia-viet-nam-va-lien-minh-chau-au-hiep-dinh-thuong-mai-tu-do-giua-cong-hoa-xa-hoi-chu-nghia-viet-nam-va-lien-hiep-vuong-quoc-anh-va-bac-ai-len--509ea2c0-bd6b-11f1-ab15-effa7f3b83b6) |
| mẫu hồ sơ yêu cầu chỉ định thầu, báo cáo đánh giá, thẩm định | TT 134/2026/TT-BTC | 09/09/2026 | Còn hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/thong-tu-so-134-2026-tt-btc-quy-dinh-chi-tiet-mau-ho-so-yeu-cau-ap-dung-hinh-thuc-chi-dinh-thau-bao-cao-danh-gia-bao-cao-tham-dinh-kiem-tra-giam-sat-bao-cao-tinh-hinh-thuc-hien-hoat-dong-dau-thau--2fbc7c00-adba-11f1-a98e-d109ec62281f) |
| Mẫu hồ sơ yêu cầu (đã hết hiệu lực) | TT 80/2025/TT-BTC | 08/08/2025, hết 09/09/2026 | Hết hiệu lực toàn bộ | [vbpl](https://vbpl.vn/van-ban/chi-tiet/thong-tu-so-80-2025-tt-btc-quy-dinh-chi-tiet-mau-ho-so-yeu-cau-bao-cao-danh-gia-bao-cao-tham-dinh-kiem-tra-bao-cao-tinh-hinh-thuc-hien-hoat-dong-dau-thau--180751) |
| đấu thầu thuốc | TT 40/2025/TT-BYT | 25/10/2025 | Còn hiệu lực | [vbpl](https://vbpl.vn/van-ban/chi-tiet/thong-tu-so-40-2025-tt-byt-quy-dinh-ve-dau-thau-thuoc-tai-co-so-y-te-cong-lap-do-bo-truong-bo-y-te-ban-hanh--183369) |

