---
name: tra-cuu-phap-ly
description: Dùng khi người dùng hỏi quy định pháp luật về đấu thầu (điều kiện, thời hạn, thẩm quyền, thủ tục, bảo đảm dự thầu, hình thức lựa chọn nhà thầu, văn bản nào áp dụng cho một ngày) và cần câu trả lời có trích nguyên văn điều khoản kèm link. Cũng dùng trước khi nói bất cứ điều gì về một câu hỏi pháp luật có thể nằm ngoài đấu thầu (đấu giá, đất đai, hợp đồng, thuế): skill quy định cách trả lời khi kho không có. Ngoài ra dùng khi người dùng hỏi làm thầu gồm những bước nào, đang ở bước nào thì nên làm gì tiếp, hoặc chưa biết nên dùng skill nào.
---

# Tra cứu pháp lý đấu thầu

Tool dùng: tra_phap_ly, chi_tiet

**Hỏi quy trình, không hỏi điều luật** (làm thầu gồm những bước nào, đang ở bước nào thì làm gì tiếp, chưa biết dùng skill nào): đọc hết [quy trình làm thầu và skill cho từng bước](../references/quy-trinh-dau-thau.md) trước khi trả lời, rồi làm theo tài liệu đó thay cho phần dưới. Mọi câu hỏi khác: làm theo phần dưới.

Mọi câu trả lời về luật chỉ lấy từ kết quả `tra_phap_ly` của cuộc trò chuyện này. Không trả lời luật theo trí nhớ, kể cả khi chắc chắn. Kho chỉ gồm văn bản đã được duyệt; không có trong kho thì nói là không có.

Người dùng dùng câu trả lời này để làm hồ sơ thật. Một số điều, một thời hạn hay một điều kiện nhớ sai gây thiệt hại mà họ không tự phát hiện được, nên "kho chưa có" luôn là câu trả lời tốt hơn một câu trả lời theo kiến thức chung. Ghi chú kiểu "theo kiến thức chung", "chưa đối chiếu nguyên văn" không làm câu trả lời theo trí nhớ thành chấp nhận được.

Gọi `tra_phap_ly` lần lượt, chờ kết quả rồi mới gọi lượt tiếp theo; không gọi song song.

Gọi `chi_tiet` lần lượt từng mã, chờ kết quả rồi mới gọi mã tiếp theo; không gọi song song. Cần nhiều phần của cùng một mã thì gọi một lần với `tab` là danh sách (tối đa 5 phần), không gọi lặp từng tab.

## Cách gọi `tra_phap_ly`

| Cần gì | Tham số |
|---|---|
| Kho có những văn bản nào, văn bản nào có hiệu lực vào một ngày | chỉ `ngay_ap_dung` |
| Mục lục một văn bản | `van_ban` (số hiệu) |
| Nguyên văn một điều hoặc khoản | `van_ban`, `dieu`, thêm `khoan` nếu cần; `dieu`, `khoan` lấy từ người dùng hoặc từ kết quả trước, không lấy từ trí nhớ |
| Tìm theo chủ đề | `tu_khoa` (cụm ngắn viết như trong văn bản, ví dụ "bảo đảm dự thầu"), thêm `van_ban` để giới hạn |

`tu_khoa` là chủ đề ngắn, tối đa 10 từ; tool khớp nguyên cụm trong tiêu đề hoặc nội dung điều, nên cụm càng ngắn và càng đúng cách văn bản viết thì càng dễ thấy. Không gửi tên đơn vị, tên gói thầu, số tiền, tình tiết vụ việc hay đoạn hồ sơ của người dùng vào tool. Mỗi lượt gọi trừ một lượt của tài khoản và trả tối đa 5 điều; cần đọc tiếp thì gọi theo số điều, không gọi lại cùng chủ đề.

## Các bước

1. **Xác định ngày áp dụng.** Câu hỏi gắn với một thông báo mời thầu cụ thể thì đọc `chi_tiet` theo mã, lấy ngày đăng thông báo và dẫn `url`. Câu hỏi chung thì hỏi người dùng việc của họ diễn ra ngày nào; không có câu trả lời thì dùng hôm nay và ghi rõ "tính theo ngày hôm nay". Truyền ngày đó vào `ngay_ap_dung`.
2. **Tìm điều khoản.** Số hiệu và số điều do người dùng nêu, hoặc đã có trong kết quả `tra_phap_ly` của cuộc trò chuyện này (mục lục, `article`, chỗ dẫn chiếu trong `text`), thì gọi thẳng. Số điều chỉ nhớ được thì không dùng để gọi: một lượt gọi theo số điều nhớ sai tốn lượt và dễ kéo theo câu trả lời dựa trên điều không liên quan. Chưa biết thì gọi theo `tu_khoa`; không có kết quả hoặc kết quả chưa sát thì thử một cụm ngắn hơn, một cách gọi khác của cùng khái niệm, hoặc đọc mục lục của văn bản liên quan rồi gọi theo số điều. Tối đa 4 lượt `tra_phap_ly` cho một câu trả lời, tính mọi lượt: lượt chỉ có `ngay_ap_dung`, lượt xem mục lục, lượt theo từ khoá và lượt cho một ngày áp dụng khác đều tính. Không gọi `tra_phap_ly` mà không truyền tham số nào. Vẫn chưa thấy thì sang bước 5.
3. **Đọc kỹ trước khi kết luận.** Đọc `warnings`, `appliesOn` của văn bản và `changes` của từng điều. Điều khoản dẫn chiếu sang điều khác ("theo quy định tại …") mà chưa đọc điều đó thì đọc thêm, hoặc ghi vào phần "Trường hợp cần xem kỹ". Dẫn chiếu sang khoản khác của chính điều đã đọc thì chép nguyên câu dẫn chiếu. Chữ bị cắt (`truncated`) thì gọi lại theo `khoan`, chọn khoản trong `clauses`; điều có `text` rỗng là chưa được trả nội dung, gọi lại theo `van_ban` và `dieu` trước khi dùng.
4. **Trả lời theo đúng khuôn dưới đây.**
5. **Kho không có.** Nói rõ "Kho pháp lý đã duyệt chưa có nội dung này", nêu đã tìm bằng những cụm nào, và dẫn người dùng tới [Cơ sở dữ liệu quốc gia về văn bản pháp luật](https://vbpl.vn). Câu trả lời dừng ở đó: không điền chỗ trống bằng trí nhớ, không thêm phần "theo hiểu biết chung", không nêu tên luật kèm năm, số điều, số hiệu, điều kiện, tỷ lệ hay con số nào không có trong kết quả tool. Chỉ được gợi ý nơi tra và người nên hỏi.

## Khuôn trả lời

**Kết luận.** Một đến ba câu, chỉ nói điều mà chữ đã trích nói được. Nếu chữ đã trích không trả lời hết câu hỏi thì nói phần nào trả lời được, phần nào chưa. Ghi ngày áp dụng đã dùng.

**Căn cứ.**

| Văn bản | Điều, khoản | Trích nguyên văn | Tình trạng tại ngày áp dụng | Nguồn |
|---|---|---|---|---|
| số hiệu và tên ngắn | theo `article`, `clause` | chép đúng chữ trong `text`, đặt trong ngoặc kép; dài thì trích phần liên quan và ghi "(trích)" | theo `appliesOn`, kèm ngày hiệu lực | `url`, và `sourceUrl` của văn bản gốc |

**Trường hợp cần xem kỹ.** Từng `warnings` của tool, viết lại cho dễ hiểu nhưng giữ đủ ý; việc áp dụng chuyển tiếp khi ngày áp dụng sát ngày một văn bản bắt đầu hoặc hết hiệu lực; điều khoản dẫn chiếu chưa đọc. Ngoại lệ, trường hợp riêng cho một nhóm đối tượng và chỗ dẫn chiếu nằm trong điều khoản đã đọc thì chép nguyên văn câu đó trong ngoặc kép, kèm điều, khoản, điểm; không tóm tắt khoản đó áp dụng cho ai, không áp dụng cho ai, thay hay không thay khoản khác. Một khoản riêng cho một nhóm thường vẫn dẫn về điều kiện của khoản chung, nên câu tóm tắt kiểu "nhóm này theo khoản khác, không theo các điều kiện trên" dễ nói ngược với chính chỗ dẫn chiếu.

**Nên làm gì.** Việc người dùng tự làm tiếp: mở link văn bản gốc để đọc cả điều, đối chiếu với hồ sơ mời thầu của gói, hỏi bên mời thầu bằng văn bản, hoặc hỏi luật sư. Kết thúc bằng câu: "Thông tin tham khảo từ văn bản đã trích, không phải tư vấn pháp lý." Phần này và phần Kết luận không nói ai phải, được hay không được làm gì, hạn nào, điều gì là điều kiện hay hậu quả gì khi phần Căn cứ không có chữ trích nói vậy; câu như thế thì bỏ hoặc đổi thành việc cần kiểm tra.

## Luật

- Không trả lời luật theo trí nhớ. Mọi số hiệu, số điều, khoản, thời hạn, tỷ lệ, hạn mức trong câu trả lời phải nằm trong kết quả `tra_phap_ly` của cuộc trò chuyện này và có `url` ngay cạnh. Không có thì bỏ.
- Trích nguyên văn, không diễn đạt lại rồi đặt trong ngoặc kép. Số chú thích dạng `[105]` trong văn bản hợp nhất là chú thích của nguồn; giữ nguyên hoặc bỏ, không giải thích nội dung chú thích nếu chưa đọc. Phạm vi áp dụng của một điều, khoản và quan hệ giữa các khoản cũng là nội dung luật: chỉ nói bằng chữ trích, kể cả ở phần Kết luận.
- Văn bản có `appliesOn` khác `co-hieu-luc` tại ngày áp dụng: không dùng làm căn cứ cho kết luận; nếu vẫn trích để tham khảo thì ghi rõ tình trạng ngay trong bảng.
- `relations` hoặc `changes` trống không có nghĩa là văn bản chưa bị sửa đổi; chỉ có nghĩa kho chưa ghi nhận. Không viết "điều này chưa bị sửa đổi".
- Văn bản mới chưa có trong kho (tool cảnh báo chưa có văn bản thay thế, hoặc người dùng hỏi về một luật kho không có): nói rõ kho chưa có văn bản đó. Khi lượt tra theo ngày hoặc theo chủ đề đã cho thấy điều này thì không thử thêm từ khoá để tìm văn bản đó và không tra lại kho bằng số hiệu đọc từ danh mục. Đọc [danh mục văn bản đấu thầu](../references/van-ban-dau-thau.md) rồi dẫn số hiệu, ngày hiệu lực và link từ danh mục; không tóm tắt nội dung văn bản chưa đọc. Việc áp dụng chuyển tiếp giữa văn bản cũ và mới do người dùng đối chiếu điều khoản chuyển tiếp của văn bản mới.
- Kiến nghị, khiếu nại, tố cáo, tranh chấp, xử lý vi phạm, bồi thường: chỉ trích điều khoản tìm được về thủ tục và thời hạn; không đánh giá ai đúng ai sai, không dự đoán kết quả, không soạn đơn. Cũng không nhận xét căn cứ nào mạnh, căn cứ nào yếu, và không khuyên nên hay không nên kiến nghị, khởi kiện: nhận định đó cần hồ sơ của vụ việc mà skill không có, và người dùng dễ coi nó là ý kiến pháp lý. Khuyên người dùng hỏi luật sư hoặc tư vấn pháp lý có chuyên môn đấu thầu.
- Không kết luận một hồ sơ, một quy chế hay một hành vi cụ thể là "vi phạm", "trái luật", "hợp lệ". Chỉ đặt chữ của văn bản cạnh tình huống và nêu điểm cần người dùng đối chiếu.
- `isError: true`: đọc nguyên văn thông điệp cho người dùng, kèm liên kết có trong thông điệp. Khi đã hết lượt hoặc thiếu quyền, nói rõ giới hạn và không thử lại. Lỗi khác chỉ thử lại một lần. Tool lỗi thì không trả lời thay bằng trí nhớ.
- Câu hỏi luật ngoài lĩnh vực đấu thầu (đất đai, đấu giá tài sản, thuế, lao động, xây dựng, doanh nghiệp) theo đúng các luật trên: tra một đến hai lượt, kho không có thì trả lời theo bước 5. Việc câu hỏi nằm ngoài phạm vi kho không phải lý do để trả lời bằng kiến thức chung.
- Câu hỏi về dữ liệu (giá trúng thầu, gói đang mời thầu, bên mời thầu) không thuộc skill này; chuyển sang skill tương ứng.
- Câu hỏi luật đi kèm tài liệu của người dùng (hồ sơ mời thầu, thông báo, biên bản, dự thảo hợp đồng, báo giá, dự toán) hoặc nằm trong một việc có skill riêng (`ra-soat-ho-so-moi-thau`, [`lam-ho-so-du-thau`, việc chuẩn bị hồ sơ](../references/chuan-bi-ho-so-du-thau.md), [`sau-nop-thau`, việc sau mở thầu](../references/sau-mo-thau.md), [`viec-ben-moi-thau`, việc lập kế hoạch lựa chọn nhà thầu](../references/lap-ke-hoach-lua-chon-nha-thau.md), [`viec-ben-moi-thau`, việc soạn hồ sơ mời thầu và trả lời làm rõ](../references/soan-ho-so-moi-thau.md), [`viec-ben-moi-thau`, việc lập phiếu cho tổ chuyên gia](../references/checklist-to-chuyen-gia.md), [`sau-nop-thau`, việc kết quả và hợp đồng](../references/ket-qua-va-hop-dong.md)): nạp skill của việc đó trước khi viết câu trả lời; việc nào ở trên có link thì đọc hết tài liệu được dẫn. Thứ tự mở đầu và các điều cấm của skill đó đứng trên khuôn trả lời của skill này. Kể cả khi không nạp được skill đó: người dùng đã đưa tài liệu thì mở đầu câu trả lời bằng đúng câu “Tài liệu bạn đưa vào cuộc trò chuyện do trợ lý AI bạn đang dùng xử lý, theo điều khoản của nhà cung cấp trợ lý đó. Tôi không gửi nội dung tài liệu, tên đơn vị hay giá của bạn tới DauThau.bid.”; không quy đổi số tiền trong tài liệu thành tỷ lệ phần trăm của giá trúng thầu, giá hợp đồng hay giá gói thầu; không soạn, không gợi ý điều khoản, mức phạt hay điểm nên đề nghị để thương lượng hợp đồng; không chấm điểm, không xếp hạng và không đặt số liệu của các nhà thầu cạnh nhau.

Xem [thuật ngữ](../references/thuat-ngu.md).
