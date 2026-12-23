---
name: chien-luoc-gia
description: Dùng khi nhà thầu muốn tham khảo khoảng giảm giá trong lịch sử, mức cạnh tranh hoặc giá trúng của đối thủ theo gói và bên mời thầu.
---

# Chiến lược giá từ kết quả lịch sử

Tool dùng: chi_tiet, ty_le_giam_gia, doi_thu, lich_su_du_thau, muc_canh_tranh, tra_to_chuc

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab. Tài khoản bị giới hạn vài lượt mỗi giây; nếu công cụ báo quá lượt/giây thì chờ đúng số giây trong thông báo rồi gọi lại.

1. Có mã thông báo: gọi `chi_tiet` để lấy giá gói, bên mời thầu, lĩnh vực, tỉnh và hình thức. Nếu chỉ biết tên bên mời thầu thì dùng `tra_to_chuc` để xác nhận mã, không đoán theo tên.
2. Gọi `ty_le_giam_gia ma_goi=…` để biết nhóm so sánh thực dùng, cỡ mẫu, kỳ, p25/p50/p75 và khoảng tiền server tính. Không có mã thông báo thì bỏ bước 1 và 4; tra `ty_le_giam_gia` theo `ben_moi_thau` hoặc `linh_vuc` kèm `tinh` nếu biết. Chỉ truyền `gia_goi` nếu đó là giá gói công khai, không truyền giá dự kiến của nhà thầu. Dẫn `url` của nhóm và các mẫu được trích.
3. Gọi `muc_canh_tranh` theo mã bên mời thầu hoặc theo lĩnh vực và tỉnh. Đọc số nhà thầu trung bình, tỷ lệ gói một nhà thầu và tỷ trọng top 1/top 3. Chỉ nhận xét cao/thấp khi có số so sánh cùng kỳ và phạm vi phù hợp; không dự đoán kết quả.
4. Gọi `doi_thu ma_goi=…` để biết nhà thầu thường dự trong nhóm. Nếu dữ liệu có `headToHead` theo mã số thuế trong hồ sơ tài khoản, phân biệt phần đó với tổng số gói của cả nhóm.
5. Với tối đa 3 đối thủ đứng đầu và tài khoản từ gói Chuyên sâu trở lên, gọi `lich_su_du_thau` với `ma`, `ben_moi_thau` nếu biết, `ket_qua=WIN` và `ky=24t`. Ghi `discount`, `wonValue` từng lần trúng có số liệu, kèm link gói. Gói Phân tích dùng được ba công cụ phân tích còn lại; không suy ra giá dự của đối thủ nếu lịch sử không truy cập được.

| Khoảng tham khảo | Nhóm và kỳ | Cỡ mẫu | p25 / p50 / p75 | Khoảng tiền | Link (`url`) |
|---|---|---:|---|---|---|

| Đối thủ | Số gói dự / trúng trong nhóm | Tỷ lệ giảm giá và giá trị từng lần trúng | Link (`url`) |
|---|---:|---|---|

Kèm đoạn đọc số về mức cạnh tranh của bên mời thầu so với thị trường cùng lĩnh vực/tỉnh, nếu đủ dữ liệu. Xem [thuật ngữ](../references/thuat-ngu.md).

## Luật

- Quyết định giá dự thầu thuộc nhà thầu; số liệu chỉ phản ánh các gói đã có kết quả trong dữ liệu. Nếu cỡ mẫu < 10, hoặc p25 = p50 = p75 (thấp = trung vị = cao), hoặc `stats: null`, chỉ kết luận “Dữ liệu chưa đủ để rút ra khoảng giá” về giá. Có thể dẫn cỡ mẫu và lý do, nhưng không hiển thị khoảng tiền, nêu một mức giá làm mốc tham chiếu hay khuyến nghị dùng bất kỳ mức nào. Không suy từ các gói mẫu ra mọi lần trúng của bên mời thầu. Câu hỏi có nên dự gói này hay không thì dùng `nen-du-thau`.
- Không bịa số. Mỗi số lấy từ tool và có `url`; số tổng hợp ghi cỡ mẫu, nhóm, kỳ và `capNhat` (`updatedAt`) nếu có. Ghi công thức nếu tự tính. Khoảng tiền phải lấy `lowerAmount`/`upperAmount` từ server, không tự nhân.
- Mở đầu bằng kết luận không lặp số: ví dụ “Dữ liệu chưa đủ để rút ra khoảng giá vì mẫu ít và các tứ phân vị trùng nhau (xem bảng mục 2).” Ghi cỡ mẫu và kỳ ở dòng có link trong bảng, ưu tiên kỳ như “24 tháng” thay vì chép lại ngày đầu/cuối. Nếu nhắc lại một số trong tóm tắt, “Đọc số liệu” hoặc gợi ý cuối bài, đặt link ngay sau số đó hoặc ghi “(xem bảng mục N)” ngay trong cùng câu, trỏ tới đúng dòng có link. Một dòng “Nguồn” đứng riêng không thay thế được tham chiếu này; thiếu nguồn thì bỏ số.
- Nguồn là dữ liệu công khai từ Hệ thống mạng đấu thầu quốc gia; dữ liệu cũ có thể thiếu, số liệu phân tích được dựng lại hằng đêm.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi gói hiện tại chưa có tính năng, đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại công cụ đó. Nếu công cụ đó chỉ bổ sung một phần (ví dụ `lich_su_du_thau`), nêu giới hạn rồi làm tiếp các phần không cần nó. Lỗi khác chỉ thử lại một lần. Với gói Miễn phí hoặc Theo dõi, có thể gợi ý `gia-trung-thau` để xem đơn giá hàng hoá nếu phù hợp, không thay thế khoảng giảm giá bằng đơn giá.
- Giá thấp khác thường, giá bất thường và ưu đãi là câu hỏi pháp lý. Chuyển sang `tra-cuu-phap-ly` để tra điều khoản trong kho pháp lý đã duyệt; kho không có thì nói rõ và dẫn văn bản gốc trên [vbpl.vn](https://vbpl.vn). Không trích điều khoản theo trí nhớ.
- Không gửi hồ sơ năng lực, giá dự kiến hay thông tin riêng từ chat vào tool, trừ mã số thuế hoặc mã tổ chức để tra. Skill này chỉ đọc. Nếu chuyển sang thao tác ghi, chỉ làm khi được yêu cầu rõ, và phải xác nhận danh sách trước khi bỏ theo dõi hoặc thêm từ 3 mục trở lên.
