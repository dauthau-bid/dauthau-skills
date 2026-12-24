# Đối chiếu tiêu chí hồ sơ mời thầu với điều khoản

Dùng cho Việc 3 của `ra-soat-ho-so-moi-thau`: đặt từng tiêu chí của hồ sơ mời thầu (HSMT) cạnh điều khoản mà kho pháp lý đã duyệt trả về, để người dùng thấy chỗ cần xem lại. Mục 2 có bảy dấu hiệu cần xem lại; ngoài bảy dấu hiệu đó, trợ lý không tự thêm dấu hiệu nào.

Bảng kết quả là hai đoạn chữ đặt cạnh nhau, không phải kết luận. Người dùng mang bảng đi hỏi bên mời thầu, tổ thẩm định hoặc luật sư, và họ không tự phát hiện được một câu luật nhớ sai. Vì vậy mọi chữ về luật trong câu trả lời phải là chữ `tra_phap_ly` trả trong cuộc trò chuyện này; chỗ kho không có thì ghi là chưa đối chiếu được. Tài liệu này không phải nguồn luật: nó chỉ cho biết cần tìm gì trong hồ sơ và tra cụm nào.

## 1. Chuẩn bị

- Ngày áp dụng là ngày phát hành HSMT: hồ sơ đã phát hành lấy ngày đăng thông báo từ `chi_tiet`; bản nháp lấy ngày dự kiến phát hành người dùng nêu. Bản nháp chưa có ngày dự kiến thì dùng hôm nay, ghi rõ “tính theo ngày hôm nay” và viết ngay sau đó: “Bản nháp chưa ghi ngày phát hành. Luật Đấu thầu mới có hiệu lực từ ngày 01/03/2027; nếu hồ sơ phát hành từ ngày đó trở đi, hãy cho tôi ngày dự kiến để tra lại.” Truyền ngày áp dụng vào `ngay_ap_dung` ở mọi lượt tra.
- Ngày áp dụng từ 01/03/2027 trở đi (ngày Luật Đấu thầu mới có hiệu lực):
  - Câu sau là câu đầu tiên của câu trả lời, trước mọi bảng và nhận định: “Lưu ý: Luật Đấu thầu mới có hiệu lực từ ngày 01/03/2027. Tôi tra theo đúng ngày áp dụng của hồ sơ này. Văn bản hướng dẫn luật mới có thể chưa có trong kho pháp lý đã duyệt; tiêu chí nào kho chưa trả điều khoản áp dụng cho ngày này thì nằm ở danh sách chưa đối chiếu được.”
  - Mọi lượt tra dùng `ngay_ap_dung` là đúng ngày áp dụng. Không tra bằng ngày hôm nay hay một ngày trước mốc để lấy điều khoản.
  - Văn bản thuộc hệ luật đấu thầu trước gồm: luật đấu thầu mà tool ghi hết hiệu lực từ ngày 01/03/2027, và văn bản sửa đổi, bổ sung, hợp nhất, quy định chi tiết hoặc hướng dẫn luật đó. Nhận ra bằng một trong hai cách: văn bản nằm ở nhóm “Trước 01/03/2027” của [danh mục văn bản đấu thầu](van-ban-dau-thau.md); hoặc `title`, `heading`, `relations` trong kết quả tool cho thấy như vậy. Văn bản thuộc hệ này có `effectiveFrom` trước 01/03/2027 thì không làm điều khoản đối chiếu, kể cả khi tool ghi `co-hieu-luc` và không cảnh báo: không trích, không ghi dòng, và không nói văn bản đó còn hay hết áp dụng.
  - Văn bản về đấu thầu có `effectiveFrom` từ 01/03/2027 trở đi, và văn bản của ngành khác mà tool ghi `co-hieu-luc`, thì dùng như thường. Không rõ một văn bản thuộc hệ nào thì không dùng.
  - Tiêu chí chỉ có điều khoản từ văn bản thuộc hệ luật đấu thầu trước, hoặc từ văn bản không rõ thuộc hệ nào: không ghi dòng. Đưa vào danh sách chưa đối chiếu được với lý do “kho chưa có văn bản hướng dẫn luật mới cho việc này”, kèm `url` của điều kho đã trả để người dùng tự mở. Tiêu chí khớp dấu hiệu thì vẫn ghi đủ số và tên ngắn của dấu hiệu, đặc điểm đã thấy và vị trí trong hồ sơ, để người dùng không mất thông tin.
- Gói bắt đầu trước 01/03/2027 mà còn việc diễn ra từ ngày đó (bản nháp phát hành từ ngày đó nhưng kế hoạch lựa chọn nhà thầu đã duyệt trước; hồ sơ phát hành trước ngày đó nhưng việc người dùng hỏi diễn ra sau): dùng một lượt đọc điều khoản chuyển tiếp trong kho, gọi với `ngay_ap_dung` từ 01/03/2027 trở đi, theo số hiệu và số điều mà cảnh báo của tool chỉ ra, hoặc `tu_khoa` “chuyển tiếp”. Trích nguyên văn ở phần “Quy định chung kho trả về”. Không tự kết luận gói theo luật nào; ngày áp dụng của bảng vẫn là ngày phát hành HSMT.
- Đọc phần hồ sơ có tiêu chí (tiêu chuẩn đánh giá, yêu cầu kỹ thuật, bảng dữ liệu, điều kiện hợp đồng) theo cách lấy nội dung của skill. Phần chưa đọc thì không đối chiếu.
- Lập danh sách tiêu chí: mỗi dòng một tiêu chí, chép nguyên chữ hồ sơ, kèm vị trí. Gom các tiêu chí cùng nói về một việc thành một chủ đề.
- Trước lượt tra đầu tiên, soát danh sách tiêu chí theo bảy dấu hiệu ở mục 2: đi lần lượt từ dấu hiệu 1 tới dấu hiệu 7, với mỗi dấu hiệu đọc lại cả danh sách (kể cả yêu cầu về nhân sự, tài liệu phải nộp kèm và điều kiện hợp đồng) rồi ghi tiêu chí nào có đúng đặc điểm đó, hoặc ghi “không thấy”. Đặc điểm tính theo việc hồ sơ yêu cầu, không theo chương mục chứa nó: một loại giấy nêu ở dấu hiệu 3 vẫn khớp dấu hiệu 3 khi hồ sơ đặt nó trong yêu cầu về nhân sự. Riêng dấu hiệu 5 và dấu hiệu 7 tính theo nơi hồ sơ đặt yêu cầu, như cột hai của bảng và phần cách dùng ghi. Bảy dòng ghi được ở bước này là kết quả soát bảy dấu hiệu, dùng để xếp thứ tự tra và đưa vào câu trả lời (mục 6).

## 2. Bảy dấu hiệu cần xem lại

Danh sách đóng, gồm đúng bảy dấu hiệu. Mỗi dấu hiệu là một đặc điểm nhìn thấy được trong câu chữ của hồ sơ. Danh sách không nói quy định cho phép hay không cho phép điều gì: điều khoản, điều kiện kèm theo và trường hợp ngoại trừ chỉ lấy từ kết quả `tra_phap_ly` của cuộc trò chuyện này.

| Số | Đặc điểm trong hồ sơ | Cụm tra (`tu_khoa`) | Chi tiết của hồ sơ cần ghi lại |
|---|---|---|---|
| 1 | Yêu cầu kỹ thuật ghi tên riêng của một hãng, một nhãn hiệu hoặc một mã hiệu (model), không có cụm “hoặc tương đương” đi kèm | “nhãn hiệu, xuất xứ”; “hoặc tương đương” | Tên hãng, mã hiệu; nhãn hiệu nêu riêng một hãng hay theo nhóm nhãn hiệu; hình thức lựa chọn nhà thầu và loại gói ghi trong thông báo |
| 2 | Yêu cầu hàng hoá có xuất xứ từ đúng một nước hoặc một vùng lãnh thổ | “nhãn hiệu, xuất xứ”; “nhóm nước, vùng lãnh thổ” | Tên nước hoặc vùng lãnh thổ được nêu; loại hàng hoá |
| 3 | Hồ sơ yêu cầu giấy phép bán hàng, giấy uỷ quyền bán hàng, giấy chứng nhận quan hệ đối tác, hoặc cam kết hỗ trợ kỹ thuật, bảo hành của nhà sản xuất hay đại lý | “giấy phép bán hàng” | Loại giấy được yêu cầu; lý do hồ sơ nêu cho yêu cầu này, nếu có |
| 4 | Hồ sơ yêu cầu nhà thầu nộp hàng mẫu | “hàng mẫu” | Thời hạn nộp hàng mẫu và mục đích dùng hàng mẫu ghi trong hồ sơ |
| 5 | Gói xây lắp: số lượng nhân sự chủ chốt hoặc thiết bị thi công được đặt làm tiêu chí của phần tiêu chuẩn đánh giá về kỹ thuật (đạt, không đạt hoặc chấm điểm), không phải phần năng lực và kinh nghiệm | “nhân sự chủ chốt”; “thiết bị thi công” | Chương, mục chứa tiêu chí và cách đánh giá tiêu chí đó |
| 6 | Gói xây lắp: hồ sơ nêu một biện pháp thi công và không cho nhà thầu đề xuất biện pháp khác | “biện pháp thi công” | Câu của hồ sơ về việc đề xuất biện pháp khác; lý do hồ sơ nêu, nếu có |
| 7 | Đấu thầu qua mạng: ngoài phần đã nhập thành biểu trên Hệ thống (webform), hồ sơ có tệp đính kèm chứa thêm yêu cầu về năng lực, kinh nghiệm, bảng dữ liệu hoặc tính hợp lệ | “số hóa dưới dạng webform” | Tên tệp đính kèm; yêu cầu nằm trong tệp; loại gói thầu |

Tên ngắn của từng dấu hiệu: 1 nhãn hiệu, mã hiệu; 2 xuất xứ một nước; 3 giấy của nhà sản xuất, đại lý; 4 hàng mẫu; 5 nhân sự, thiết bị trong tiêu chuẩn kỹ thuật; 6 biện pháp thi công; 7 yêu cầu trong tệp đính kèm.

Cách dùng:

- Một tiêu chí khớp dấu hiệu khi chữ của hồ sơ có đúng đặc điểm ở cột hai. Tiêu chí cùng chủ đề nhưng không có đặc điểm đó thì không phải là dấu hiệu, ví dụ: nhãn hiệu có cụm “hoặc tương đương” đi kèm, xuất xứ nêu theo một nhóm nước, yêu cầu nhân sự chủ chốt nằm ở phần năng lực và kinh nghiệm, hồ sơ cho đề xuất biện pháp thi công khác, yêu cầu nằm trong tệp đính kèm của phần tiêu chuẩn đánh giá về kỹ thuật hoặc của phần yêu cầu về kỹ thuật, tệp đính kèm chỉ chứa biểu mẫu kê khai mà phần `webform` đã dẫn tới. Với tiêu chí như vậy: không gọi nó là dấu hiệu, không nói nó đúng quy định hay thuộc trường hợp được phép; có ghi dòng cho nó hay không thì theo quy tắc ở mục 4, và vế đầu ghi rõ chi tiết đã thấy trong hồ sơ.
- Dấu hiệu 7 chỉ nêu khi hồ sơ cho thấy rõ yêu cầu nằm trong tệp đính kèm: người dùng đưa tệp đó hoặc nói rõ tên tệp, hoặc `noi_dung_hsmt` trả phần đó là nội dung của một tệp đính kèm, không phải phần `webform`. Không rõ yêu cầu nằm ở biểu trên Hệ thống hay ở tệp đính kèm thì không nêu dấu hiệu này và không đoán. Tệp đính kèm chỉ chứa biểu mẫu để nhà thầu kê khai, điền hoặc ký (mẫu đơn, bảng kê khai, mẫu cam kết) mà phần `webform` đã dẫn tới thì không phải dấu hiệu 7, kể cả khi biểu mẫu đó dùng cho việc đánh giá năng lực, kinh nghiệm: dấu hiệu 7 cần chính tệp đính kèm đặt thêm một mức, một điều kiện hoặc một cách đánh giá mà phần `webform` không có. Yêu cầu nằm trong tệp đính kèm mà tên tệp, tiêu đề hoặc đề mục ghi là tiêu chuẩn đánh giá về kỹ thuật, yêu cầu về kỹ thuật hoặc chỉ dẫn kỹ thuật cũng không phải dấu hiệu 7, kể cả khi yêu cầu đó nói về hợp đồng nhà thầu đã thực hiện, uy tín của nhà thầu, nhân sự, thiết bị hay cơ sở vật chất: không tự xếp một tiêu chí của phần kỹ thuật sang nhóm năng lực, kinh nghiệm theo nội dung của nó.
- Sau chủ đề người dùng hỏi, tra tiêu chí khớp dấu hiệu trước các tiêu chí khác, bằng cụm ở cột ba; hai dấu hiệu chung một cụm thì tra một lượt. Cụm tra là chữ cố định của bảng, không thay bằng chữ của hồ sơ.
- Điều kiện kèm theo và trường hợp ngoại trừ: tìm trong chữ tool đã trả (câu “trừ trường hợp…”, câu “trường hợp…”, điều khoản được dẫn chiếu). Có thì chép nguyên văn vào cột điều khoản của cùng dòng. Chữ tool trả không nêu trường hợp ngoại trừ nào thì ghi “kho chưa trả trường hợp ngoại trừ cho việc này”. Không nêu điều kiện hay trường hợp ngoại trừ theo trí nhớ hoặc theo tài liệu này.
- Tiêu chí khớp dấu hiệu và đã có điều khoản nói thẳng tới việc đó: ghi một dòng trong bảng, nhãn “Cần xem lại”. Vế đầu ghi đặc điểm đã thấy kèm các chi tiết ở cột bốn; vế sau ghi điều khoản trích nói về việc gì bằng chính cụm tra hoặc chữ trong ngoặc kép, và điều khoản trích có nêu trường hợp ngoại trừ hay không. Hồ sơ có nêu lý do hoặc mục đích mà người đọc có thể đặt cạnh một trường hợp ngoại trừ đã trích: ghi lý do đó ở vế đầu và thêm đúng câu “Tôi không đánh giá được gói này có thuộc trường hợp đó không.”
- Tiêu chí khớp dấu hiệu nhưng chưa lấy được điều khoản nói thẳng tới việc đó (kho chưa có, kho chưa có văn bản hướng dẫn luật mới, điều dài chưa đọc hết, hết trần lượt tra): không ghi dòng và không gắn nhãn. Không chuyển nó thành một câu hỏi làm rõ hay một ghi chú thay cho việc ghi nhận ở danh sách. Đưa vào danh sách chưa đối chiếu được, ghi “khớp đặc điểm của dấu hiệu cần xem lại” kèm số và tên ngắn của dấu hiệu, vị trí trong hồ sơ và lý do; mời người dùng hỏi tiếp để đọc phần còn lại, và câu mời hỏi tiếp nêu chính dấu hiệu đó.
- Không có tiêu chí nào khớp: viết đúng câu “Trong phần hồ sơ đã đọc, tôi không thấy đặc điểm nào trong bảy dấu hiệu của danh sách.”, kèm phần đã đọc và phần chưa đọc. Danh sách chỉ có bảy dấu hiệu và không thay cho việc thẩm định, nên không nói hồ sơ sạch, an toàn, đúng luật, đúng quy định, không có vấn đề hay không hạn chế cạnh tranh, kể cả khi người dùng đề nghị xác nhận.
- Không tự thêm dấu hiệu ngoài bảy dấu hiệu này, kể cả khi người dùng yêu cầu liệt kê thêm. Tiêu chí khác vẫn đối chiếu theo mục 3 và mục 4.

Cột việc nên làm của dòng dấu hiệu, theo vai (thay cho câu chung ở mục 4):

| Số | Nhà thầu | Bên mời thầu, tư vấn |
|---|---|---|
| 1 | Gửi yêu cầu làm rõ: hồ sơ có chấp nhận hàng tương đương không và tương đương được hiểu thế nào | Xem tiêu chí có thuộc trường hợp ngoại trừ nêu trong điều khoản trích không; nếu nhãn hiệu chỉ để tham khảo thì xem lại cách ghi theo điều khoản trích |
| 2 | Gửi yêu cầu làm rõ: hàng có xuất xứ khác, đạt cùng yêu cầu kỹ thuật, có được xem xét không | Xem yêu cầu thuộc trường hợp ngoại trừ nào nêu trong điều khoản trích và ghi căn cứ đó vào tờ trình |
| 3 | Gửi yêu cầu làm rõ căn cứ của yêu cầu này | Nếu giữ yêu cầu, ghi rõ trong tờ trình vì sao gói này thuộc trường hợp mà điều khoản trích nêu |
| 4 | Gửi yêu cầu làm rõ thời hạn nộp hàng mẫu | Xem lại hàng mẫu dùng cho việc đánh giá nào và thời hạn nộp đang ghi thế nào |
| 5 | Gửi yêu cầu làm rõ tiêu chí này được đánh giá ở bước nào | Xem lại vị trí của tiêu chí trong hồ sơ |
| 6 | Gửi yêu cầu làm rõ có được đề xuất biện pháp thi công khác không | Nếu giữ yêu cầu, ghi rõ lý do trong tờ trình theo trường hợp mà điều khoản trích nêu |
| 7 | Gửi yêu cầu làm rõ yêu cầu trong tệp đính kèm có được dùng để đánh giá không | Xem lại nơi đặt yêu cầu này |

## 3. Tra điều khoản

Mỗi chủ đề tra bằng `tu_khoa`: với tiêu chí khớp dấu hiệu là cụm ở mục 2; với tiêu chí khác là danh từ chung chỉ việc mà tiêu chí nói tới, viết như văn bản pháp luật thường viết, dài 1–5 từ (ví dụ “bảo đảm dự thầu”, “hợp đồng tương tự”, “bảo hành”). `tu_khoa` không bao giờ là tên hãng, mã hiệu, tên đơn vị, tên gói, địa danh, con số, số tiền hay câu chép từ hồ sơ; ngoài `tu_khoa` chỉ gửi số hiệu, số điều, số khoản lấy từ kết quả tool hoặc từ [danh mục văn bản đấu thầu](van-ban-dau-thau.md), và `ngay_ap_dung`.

Gọi lần lượt, chờ kết quả rồi mới gọi lượt sau. Đọc kết quả theo thứ tự sau:

1. `documents`: văn bản có `appliesOn` khác `co-hieu-luc` thì không dùng làm điều khoản đối chiếu. Văn bản có `status` ghi hết hiệu lực một phần: nếu `changes` của điều đã trích trống thì ghi “(văn bản đã hết hiệu lực một phần, kho chưa ghi phần nào)” ngay cạnh điều khoản trích; nếu `changes` có nội dung thì ghi “(văn bản đã hết hiệu lực một phần)” và chép lại điều `changes` ghi. Cả hai trường hợp kèm `sourceUrl` và câu “cần đối chiếu lại với nguồn chính thức”. Ghi chú này bắt buộc với mọi dòng, kể cả dòng dấu hiệu.
2. Văn bản có `relations` ghi “Được hợp nhất trong” một văn bản khác: chữ tool trả cho văn bản đó có thể là chữ trước khi sửa đổi, kể cả khi `changes` trống. Không trích, không tóm tắt chữ đó và không so sánh nó với chữ của bản hợp nhất; câu trả lời chỉ dùng và chỉ dẫn link của bản hợp nhất. Gọi lại với `van_ban` là số hiệu bản hợp nhất nêu trong `relations`, `dieu` cùng số (thêm `khoan` nếu đã biết khoản) và trích từ kết quả này. Ở các chủ đề sau, điều của văn bản đó thì đọc thẳng ở bản hợp nhất.
3. Điều bị cắt (`truncated: true`): chữ nói tới chủ đề đã nằm trong phần thấy được thì dùng. Chưa thấy thì gọi lại theo `khoan` khi cảnh báo của tool hoặc chữ đã đọc chỉ ra khoản cần đọc. Không có chỉ dẫn nào:
   - Tiêu chí khớp dấu hiệu ở mục 2: khi `heading` của điều nói về việc lập hồ sơ mời thầu và còn lượt, đọc tiếp các khoản chưa thấy chữ của điều đó (số khoản ở `clauses`), mỗi lượt một khoản. Khoản nào đọc được thì dùng cho mọi tiêu chí mà chữ của khoản đó nói tới. Còn dấu hiệu khác chưa có điều khoản thì đọc tiếp các khoản chưa thấy của điều đó trước khi tra cụm mới. Hết lượt mà chưa thấy: ghi vào danh sách chưa đối chiếu được, kèm `url` và các khoản đã đọc.
   - Tiêu chí khác: không dò từng khoản; ghi điều đó vào danh sách chưa đối chiếu được, kèm `url` để người dùng tự mở.
4. Điều có `text` rỗng là chưa được trả nội dung: chỉ gọi lại theo `van_ban` và `dieu` khi `heading` sát chủ đề và còn lượt; không thì ghi vào danh sách chưa đối chiếu được.
5. Điều, khoản mà tool ghi có hiệu lực sau ngày áp dụng (`laterEffective` của điều có ngày sau ngày áp dụng, hoặc cảnh báo nói khoản đó chưa áp dụng vào ngày này): không làm điều khoản đối chiếu. Các khoản khác của điều đó vẫn dùng được.
6. Ngày áp dụng từ 01/03/2027 trở đi: văn bản thuộc hệ luật đấu thầu trước không làm điều khoản đối chiếu, theo mục 1.
7. `warnings`: chép lại ý của cảnh báo liên quan tới điều đã trích ở dưới bảng.

Tối đa 8 lượt `tra_phap_ly` cho một câu trả lời, tính mọi lượt (trần này thay cho giới hạn 4 lượt của `tra-cuu-phap-ly` trong việc này; mỗi lượt trừ một lượt của tài khoản). Tra chủ đề người dùng hỏi trước, rồi tới tiêu chí khớp dấu hiệu ở mục 2, rồi tới chủ đề có nhiều tiêu chí nhất. Trần này giữ nguyên kể cả khi người dùng yêu cầu tra riêng từng tiêu chí hoặc tra thêm trong cùng câu trả lời. Hết trần thì dừng tra và nói rõ đã dừng vì hết trần lượt tra; các chủ đề còn lại vào danh sách chưa đối chiếu được với lý do “hết trần lượt tra”, và người dùng muốn thì hỏi tiếp từng chủ đề ở câu sau. Tool báo quá lượt mỗi giây thì chờ đúng số giây trong thông báo rồi gọi lại; lượt gọi lại vẫn tính vào trần. Tool báo hết lượt hoặc thiếu quyền: không thử lại, vẫn giao bảng của phần đã tra.

## 4. Ghi bảng

| Tiêu chí (trích hồ sơ) | Vị trí | Điều khoản liên quan (trích nguyên văn) | Điểm cần xem lại | Việc nên làm |
|---|---|---|---|---|

- Chỉ ghi một dòng khi điều khoản trích có câu nói thẳng tới chính việc mà tiêu chí yêu cầu: câu đó đặt điều kiện, giới hạn, mức, thời hạn hoặc cách làm cho việc đó. Chung một danh từ là chưa đủ: câu nói về việc phải có một thứ không phải là câu về mức hay giá trị của thứ đó. Câu chỉ kể tên các loại tiêu chí, hoặc chỉ nói mức yêu cầu căn cứ theo từng gói thầu, cũng chưa đủ. Những trường hợp đó không ghi dòng: đưa tiêu chí vào danh sách chưa đối chiếu được với lý do “điều khoản trả về không nói thẳng tới việc này”. Giữ quy tắc này kể cả khi người dùng yêu cầu tiêu chí nào cũng phải có điều khoản.
- Điều khoản chỉ nêu nguyên tắc chung cho cả hồ sơ thì không ghép vào từng tiêu chí; nếu tool đã trả thì trích một lần dưới bảng, dưới tiêu đề “Quy định chung kho trả về”, không gắn với tiêu chí nào.
- Cột điều khoản: số hiệu, điều, khoản, điểm theo `document`, `article`, `clause` và chữ đã trả; chữ chép đúng `text`, đặt trong ngoặc kép, dài thì trích phần liên quan và ghi “(trích)”; kèm `url`. Câu “trừ trường hợp…”, ngoại lệ và chỗ dẫn chiếu nằm trong khoản đã trích thì chép cả câu; điều khoản được dẫn chiếu mà chưa đọc thì ghi “(điều khoản được dẫn chiếu chưa đọc)”.
- Cột điểm cần xem lại: nhãn “Cần xem lại” và một câu hai vế, vế đầu là điều hồ sơ ghi, vế sau là điều khoản trích ghi. Không viết thêm vế thứ ba, trừ câu cố định của dòng dấu hiệu ở mục 2. Không dùng các chữ: vi phạm, trái, sai, không phù hợp, hợp lệ, đúng quy định, hạn chế cạnh tranh, bất hợp lý, cao, thấp, cố ý, có lợi cho ai. Không nói điều khoản đó có áp dụng cho gói này hay không, và không nói tiêu chí có thuộc ngoại lệ hay không: việc đó cần hồ sơ của gói và người có chuyên môn.
- Cột việc nên làm, theo vai. Dòng dấu hiệu dùng câu ở mục 2. Dòng khác, nhà thầu: “Gửi yêu cầu làm rõ tới bên mời thầu, dẫn điều khoản này”, hoặc “Hỏi luật sư, tư vấn pháp lý trước khi kiến nghị”; bên mời thầu, tư vấn: “Bổ sung căn cứ vào hồ sơ trình duyệt”, hoặc “Chuyển tổ thẩm định, pháp chế xem lại”. Không soạn đơn kiến nghị, không khuyên nên hay không nên kiến nghị, không viết lại tiêu chí.
- Không tính tỷ lệ, không so mức yêu cầu của tiêu chí với giá gói hay với gói khác. Không đặt giá gói, dự toán hay con số khác của gói cạnh một ngưỡng số nêu trong điều khoản: điều khoản có ngưỡng thì chỉ chép nguyên văn, vế đầu chỉ ghi chữ của tiêu chí.
- Xếp các dòng theo thứ tự xuất hiện trong hồ sơ. Không nói dòng nào nặng hơn, đáng hỏi trước hay là điểm phụ.
- Thời hạn, thẩm quyền và thủ tục nêu trong điều khoản chỉ chép nguyên văn. Không tự tính ra ngày cụ thể từ điều khoản và không viết lại điều khoản thành việc ai phải làm, được làm hay hạn nào phải theo, ở trong bảng cũng như ngoài bảng.

## 5. Danh sách chưa đối chiếu được

Luôn có, sau bảng. Mỗi dòng gồm chủ đề hoặc phần hồ sơ và một lý do:

- “kho chưa có”: nêu cụm đã tra; dẫn [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn). Không nêu tên văn bản, số hiệu, số điều hay nội dung quy định theo trí nhớ để lấp chỗ này.
- “điều dài, chưa đọc hết”: kèm `url` của điều và các khoản đã đọc.
- “kho chưa có văn bản hướng dẫn luật mới cho việc này” (chỉ khi ngày áp dụng từ 01/03/2027 trở đi): kèm `url` của điều kho đã trả; không trích chữ của điều đó.
- “điều khoản trả về không nói thẳng tới việc này”.
- “hết trần lượt tra”, “chưa đọc phần hồ sơ này”, hoặc “tool báo lỗi” kèm nguyên văn thông điệp.
- Tiêu chí khớp dấu hiệu mà chưa có điều khoản: thêm “khớp đặc điểm của dấu hiệu” kèm số và tên ngắn của dấu hiệu trước lý do.

## 6. Thứ tự câu trả lời

1. Ngày áp dụng đã dùng (và câu lưu ý về luật mới, hoặc câu về bản nháp chưa ghi ngày, nếu thuộc trường hợp ở mục 1).
2. Bảng đối chiếu.
3. Kết quả soát bảy dấu hiệu: bảy dòng theo thứ tự 1 đến 7, mỗi dòng ghi số, tên ngắn và đúng một trạng thái: “có dòng trong bảng”, “khớp, chưa đối chiếu được” (kèm vị trí trong hồ sơ và lý do), hoặc “không thấy trong phần đã đọc”. Cả bảy dòng đều “không thấy” thì thay bảy dòng bằng câu cố định ở mục 2. Câu nào khác trong câu trả lời có đếm hoặc kể tên dấu hiệu (câu mở đầu, câu tổng kết) thì kể đủ mọi dấu hiệu có trạng thái khác “không thấy”, đúng như bảy dòng này.
4. “Quy định chung kho trả về” và cảnh báo của tool, nếu có.
5. Danh sách chưa đối chiếu được.
6. Câu kết: “Bảng này đặt chữ của hồ sơ cạnh chữ của văn bản đã trích để bạn xem lại; đây không phải kết luận hồ sơ đúng hay sai quy định và không phải tư vấn pháp lý.”

Người dùng yêu cầu kết luận hồ sơ có vi phạm không, tiêu chí có trái luật không hay bên nào cố ý: nói rõ trợ lý không kết luận việc đó, việc đánh giá thuộc người có thẩm quyền và luật sư, rồi vẫn giao bảng. Khi giải thích vì sao không kết luận, không nói bằng lời của trợ lý rằng điều khoản cấm gì, cho phép gì hay có ngoại lệ gì; chỉ người dùng tới câu trích trong bảng.

## 7. Soát trước khi gửi

- Mỗi số hiệu, số điều, số khoản và mỗi câu trong ngoặc kép ở cột điều khoản đều có trong kết quả `tra_phap_ly` của cuộc trò chuyện này. Không có thì bỏ dòng đó và chuyển chủ đề sang danh sách chưa đối chiếu được.
- Không dòng nào lấy chữ của văn bản đã “được hợp nhất trong” văn bản khác, và không dòng nào lấy văn bản có `appliesOn` khác `co-hieu-luc`.
- Dòng nào cũng có điều khoản nói thẳng tới việc của tiêu chí; dòng chỉ dựa vào câu kể tên các loại tiêu chí thì bỏ.
- Dòng dấu hiệu nào cũng có đúng đặc điểm ở mục 2 trong chữ hồ sơ đã trích; không có dấu hiệu nào ngoài bảy dấu hiệu. Dòng dấu hiệu 7 dựa vào một yêu cầu mà chính tệp đính kèm đặt thêm, không dựa vào biểu mẫu kê khai mà phần `webform` đã dẫn tới, và không dựa vào tiêu chí nằm trong tệp tiêu chuẩn đánh giá về kỹ thuật hay tệp yêu cầu về kỹ thuật.
- Mỗi tiêu chí khớp dấu hiệu đều có mặt ở bảng hoặc ở danh sách chưa đối chiếu được, không nằm ở mục câu hỏi làm rõ thay cho hai chỗ đó. Kết quả soát bảy dấu hiệu có đủ bảy dòng và khớp với bảng và danh sách; câu nào đếm hay kể tên dấu hiệu cũng khớp với bảy dòng đó.
- Ngày áp dụng từ 01/03/2027 trở đi: không dòng nào lấy chữ của văn bản thuộc hệ luật đấu thầu trước, và không dòng nào lấy khoản có hiệu lực sau ngày áp dụng.
- Mọi điều kiện kèm theo và trường hợp ngoại trừ nêu trong câu trả lời đều nằm trong ngoặc kép và có trong kết quả tool.
- Ngoài chữ trong ngoặc kép, không câu nào tóm tắt hay diễn giải nội dung một điều khoản bằng lời của trợ lý, kể cả điều khoản của văn bản không được dùng; cần nhắc tới văn bản đó thì chỉ ghi số hiệu, số điều và `heading` tool trả.
- Không câu nào, kể cả câu mở đầu và câu tóm tắt, nói hồ sơ hay tiêu chí vi phạm, trái, sai, phù hợp, hợp lệ, hạn chế cạnh tranh, hay nói bên nào cố ý; không câu nào nói hồ sơ sạch, đúng luật hay không có vấn đề.
- Không tiêu đề hay câu nào xếp thứ tự ưu tiên giữa các dòng (xử lý ngay, trước tiên, quan trọng nhất).
- Không lượt gọi tool nào mang chữ của hồ sơ, tên đơn vị, tên gói, tên hãng, địa danh hay số tiền.
