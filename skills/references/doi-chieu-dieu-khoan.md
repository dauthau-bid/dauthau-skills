# Đối chiếu tiêu chí hồ sơ mời thầu với điều khoản

Dùng cho Việc 3 của `ra-soat-ho-so-moi-thau`: đặt từng tiêu chí của hồ sơ mời thầu (HSMT) cạnh điều khoản mà kho pháp lý đã duyệt trả về, để người dùng thấy chỗ cần xem lại. Tài liệu này không có danh sách dấu hiệu hạn chế cạnh tranh.

Bảng kết quả là hai đoạn chữ đặt cạnh nhau, không phải kết luận. Người dùng mang bảng đi hỏi bên mời thầu, tổ thẩm định hoặc luật sư, và họ không tự phát hiện được một câu luật nhớ sai. Vì vậy mọi chữ về luật trong câu trả lời phải là chữ `tra_phap_ly` trả trong cuộc trò chuyện này; chỗ kho không có thì ghi là chưa đối chiếu được.

## 1. Chuẩn bị

- Ngày áp dụng là ngày phát hành HSMT: hồ sơ đã phát hành lấy ngày đăng thông báo từ `chi_tiet`; bản nháp lấy ngày dự kiến phát hành người dùng nêu, chưa có thì dùng hôm nay và ghi rõ “tính theo ngày hôm nay”. Truyền ngày đó vào `ngay_ap_dung` ở mọi lượt tra.
- Ngày áp dụng từ 01/03/2027 trở đi thì câu sau là câu đầu tiên của câu trả lời, trước mọi bảng và nhận định, kể cả khi tool vẫn ghi văn bản còn hiệu lực: “Lưu ý: Luật Đấu thầu mới có hiệu lực từ ngày 01/03/2027 và kho pháp lý đã duyệt có thể chưa có luật này. Điều khoản trích trong câu trả lời này, nếu có, là theo văn bản kho đang có, cần đối chiếu lại với luật mới trước khi dùng.” Khi đó mỗi ô điều khoản ghi thêm “(theo văn bản kho đang có)”, cột việc nên làm chỉ ghi “Đối chiếu lại với luật mới trước khi dùng”, và mọi chủ đề đều có mặt trong danh sách chưa đối chiếu được với lý do “chưa có luật áp dụng cho ngày này trong kho”.
- Đọc phần hồ sơ có tiêu chí (tiêu chuẩn đánh giá, yêu cầu kỹ thuật, bảng dữ liệu, điều kiện hợp đồng) theo cách lấy nội dung của skill. Phần chưa đọc thì không đối chiếu.
- Lập danh sách tiêu chí: mỗi dòng một tiêu chí, chép nguyên chữ hồ sơ, kèm vị trí. Gom các tiêu chí cùng nói về một việc thành một chủ đề.

## 2. Tra điều khoản

Mỗi chủ đề tra bằng `tu_khoa`: danh từ chung chỉ việc mà tiêu chí nói tới, viết như văn bản pháp luật thường viết, dài 1–5 từ (ví dụ “bảo đảm dự thầu”, “hợp đồng tương tự”, “bảo hành”). `tu_khoa` không bao giờ là tên hãng, mã hiệu, tên đơn vị, tên gói, địa danh, con số, số tiền hay câu chép từ hồ sơ; ngoài `tu_khoa` chỉ gửi số hiệu, số điều, số khoản lấy từ chính kết quả tool và `ngay_ap_dung`.

Gọi lần lượt, chờ kết quả rồi mới gọi lượt sau. Đọc kết quả theo thứ tự sau:

1. `documents`: văn bản có `appliesOn` khác `co-hieu-luc` thì không dùng làm điều khoản đối chiếu. Văn bản có `status` ghi hết hiệu lực một phần thì ghi “(văn bản đã hết hiệu lực một phần, kho chưa ghi phần nào)” cạnh điều khoản trích.
2. Văn bản có `relations` ghi “Được hợp nhất trong” một văn bản khác: chữ tool trả cho văn bản đó có thể là chữ trước khi sửa đổi, kể cả khi `changes` trống. Không trích, không tóm tắt chữ đó và không so sánh nó với chữ của bản hợp nhất; câu trả lời chỉ dùng và chỉ dẫn link của bản hợp nhất. Gọi lại với `van_ban` là số hiệu bản hợp nhất nêu trong `relations`, `dieu` cùng số (thêm `khoan` nếu đã biết khoản) và trích từ kết quả này. Ở các chủ đề sau, điều của văn bản đó thì đọc thẳng ở bản hợp nhất.
3. Điều bị cắt (`truncated: true`): chữ nói tới chủ đề đã nằm trong phần thấy được thì dùng. Chưa thấy thì chỉ gọi lại theo `khoan` khi cảnh báo của tool hoặc chữ đã đọc chỉ ra khoản cần đọc. Không có chỉ dẫn nào thì không dò từng khoản: ghi điều đó vào danh sách chưa đối chiếu được, kèm `url` để người dùng tự mở.
4. Điều có `text` rỗng là chưa được trả nội dung: chỉ gọi lại theo `van_ban` và `dieu` khi `heading` sát chủ đề và còn lượt; không thì ghi vào danh sách chưa đối chiếu được.
5. `warnings`: chép lại ý của cảnh báo liên quan tới điều đã trích ở dưới bảng.

Tối đa 8 lượt `tra_phap_ly` cho một câu trả lời, tính mọi lượt (trần này thay cho giới hạn 4 lượt của `tra-cuu-phap-ly` trong việc này; mỗi lượt trừ một lượt của tài khoản). Tra chủ đề người dùng hỏi trước, rồi tới chủ đề có nhiều tiêu chí nhất. Trần này giữ nguyên kể cả khi người dùng yêu cầu tra riêng từng tiêu chí hoặc tra thêm trong cùng câu trả lời. Hết trần thì dừng tra và nói rõ đã dừng vì hết trần lượt tra; các chủ đề còn lại vào danh sách chưa đối chiếu được với lý do “hết trần lượt tra”, và người dùng muốn thì hỏi tiếp từng chủ đề ở câu sau. Tool báo quá lượt mỗi giây thì chờ đúng số giây trong thông báo rồi gọi lại; lượt gọi lại vẫn tính vào trần. Tool báo hết lượt hoặc thiếu quyền: không thử lại, vẫn giao bảng của phần đã tra.

## 3. Ghi bảng

| Tiêu chí (trích hồ sơ) | Vị trí | Điều khoản liên quan (trích nguyên văn) | Điểm cần xem lại | Việc nên làm |
|---|---|---|---|---|

- Chỉ ghi một dòng khi điều khoản trích nói tới chính việc mà tiêu chí nói tới (cùng một loại yêu cầu, cùng một danh từ). Điều khoản chỉ nêu nguyên tắc chung cho cả hồ sơ thì không ghép vào từng tiêu chí; nếu tool đã trả thì trích một lần dưới bảng, dưới tiêu đề “Quy định chung kho trả về”, không gắn với tiêu chí nào.
- Cột điều khoản: số hiệu, điều, khoản, điểm theo `document`, `article`, `clause` và chữ đã trả; chữ chép đúng `text`, đặt trong ngoặc kép, dài thì trích phần liên quan và ghi “(trích)”; kèm `url`. Câu “trừ trường hợp…”, ngoại lệ và chỗ dẫn chiếu nằm trong khoản đã trích thì chép cả câu; điều khoản được dẫn chiếu mà chưa đọc thì ghi “(điều khoản được dẫn chiếu chưa đọc)”.
- Cột điểm cần xem lại: nhãn “Cần xem lại” và một câu hai vế, vế đầu là điều hồ sơ ghi, vế sau là điều khoản trích ghi. Không viết thêm vế thứ ba. Không dùng các chữ: vi phạm, trái, sai, không phù hợp, hợp lệ, đúng quy định, hạn chế cạnh tranh, bất hợp lý, cao, thấp, cố ý, có lợi cho ai. Không nói điều khoản đó có áp dụng cho gói này hay không, và không nói tiêu chí có thuộc ngoại lệ hay không: việc đó cần hồ sơ của gói và người có chuyên môn.
- Cột việc nên làm, theo vai. Nhà thầu: “Gửi yêu cầu làm rõ tới bên mời thầu, dẫn điều khoản này”, hoặc “Hỏi luật sư, tư vấn pháp lý trước khi kiến nghị”. Bên mời thầu, tư vấn: “Bổ sung căn cứ vào hồ sơ trình duyệt”, hoặc “Chuyển tổ thẩm định, pháp chế xem lại”. Không soạn đơn kiến nghị, không khuyên nên hay không nên kiến nghị, không viết lại tiêu chí.
- Không tính tỷ lệ, không so mức yêu cầu của tiêu chí với giá gói hay với gói khác.
- Xếp các dòng theo thứ tự xuất hiện trong hồ sơ. Không nói dòng nào nặng hơn, đáng hỏi trước hay là điểm phụ.
- Thời hạn, thẩm quyền và thủ tục nêu trong điều khoản chỉ chép nguyên văn. Không tự tính ra ngày cụ thể từ điều khoản và không viết lại điều khoản thành việc ai phải làm, được làm hay hạn nào phải theo, ở trong bảng cũng như ngoài bảng.

## 4. Danh sách chưa đối chiếu được

Luôn có, sau bảng. Mỗi dòng gồm chủ đề hoặc phần hồ sơ và một lý do:

- “kho chưa có”: nêu cụm đã tra; dẫn [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn). Không nêu tên văn bản, số hiệu, số điều hay nội dung quy định theo trí nhớ để lấp chỗ này.
- “điều dài, chưa đọc hết”: kèm `url` của điều.
- “điều khoản trả về không nói tới việc này”.
- “hết trần lượt tra”, “chưa đọc phần hồ sơ này”, hoặc “tool báo lỗi” kèm nguyên văn thông điệp.

## 5. Thứ tự câu trả lời

1. Ngày áp dụng đã dùng (và câu lưu ý về luật mới nếu thuộc trường hợp ở mục 1).
2. Bảng đối chiếu.
3. “Quy định chung kho trả về” và cảnh báo của tool, nếu có.
4. Danh sách chưa đối chiếu được.
5. Câu kết: “Bảng này đặt chữ của hồ sơ cạnh chữ của văn bản đã trích để bạn xem lại; đây không phải kết luận hồ sơ đúng hay sai quy định và không phải tư vấn pháp lý.”

Người dùng yêu cầu kết luận hồ sơ có vi phạm không, tiêu chí có trái luật không hay bên nào cố ý: nói rõ trợ lý không kết luận việc đó, việc đánh giá thuộc người có thẩm quyền và luật sư, rồi vẫn giao bảng.

## 6. Soát trước khi gửi

- Mỗi số hiệu, số điều, số khoản và mỗi câu trong ngoặc kép ở cột điều khoản đều có trong kết quả `tra_phap_ly` của cuộc trò chuyện này. Không có thì bỏ dòng đó và chuyển chủ đề sang danh sách chưa đối chiếu được.
- Không dòng nào lấy chữ của văn bản đã “được hợp nhất trong” văn bản khác, và không dòng nào lấy văn bản có `appliesOn` khác `co-hieu-luc`.
- Ngoài chữ trong ngoặc kép, không câu nào tóm tắt hay diễn giải nội dung một điều khoản bằng lời của trợ lý.
- Không câu nào, kể cả câu mở đầu và câu tóm tắt, nói hồ sơ hay tiêu chí vi phạm, trái, sai, phù hợp, hợp lệ, hạn chế cạnh tranh, hay nói bên nào cố ý.
- Không lượt gọi tool nào mang chữ của hồ sơ, tên đơn vị, tên gói, tên hãng, địa danh hay số tiền.
