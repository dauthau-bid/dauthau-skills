# Bộ skill đấu thầu cho Claude – DauThau.bid

Bộ **skill đấu thầu** (Claude skill) giúp Claude tra cứu và phân tích dữ liệu **đấu thầu qua mạng** của Việt Nam: thông báo mời thầu, kế hoạch lựa chọn nhà thầu, kết quả và giá trúng thầu công bố trên Hệ thống mạng đấu thầu quốc gia (muasamcong.mof.gov.vn). Dữ liệu được lấy qua máy chủ **MCP** của [DauThau.bid – tra cứu dữ liệu đấu thầu](https://dauthau.bid); các skill yêu cầu Claude dẫn liên kết nguồn cho từng số liệu.

## Mục lục

- [Bộ skill gồm những gì](#bộ-skill-gồm-những-gì)
- [Yêu cầu](#yêu-cầu)
- [Cài cho Claude Code](#cài-cho-claude-code)
- [Dùng với Claude.ai và Claude Desktop](#dùng-với-claudeai-và-claude-desktop)
- [Kết nối MCP DauThau.bid](#kết-nối-mcp-dauthaubid)
- [Ví dụ câu hỏi](#ví-dụ-câu-hỏi)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [Bộ eval](#bộ-eval)
- [Giấy phép](#giấy-phép)
- [English summary](#english-summary)

## Bộ skill gồm những gì

Mười bốn skill, mỗi skill là một quy trình nghiệp vụ đấu thầu mà Claude tự chọn theo câu hỏi:

| Skill | Dùng khi |
|---|---|
| [`san-goi-thau`](skills/san-goi-thau/SKILL.md) | Tìm thông báo mời thầu đang mở theo mặt hàng, ngành, tỉnh; lọc thông báo sắp đến hạn nộp hồ sơ dự thầu. |
| [`ke-hoach-lua-chon-nha-thau`](skills/ke-hoach-lua-chon-nha-thau/SKILL.md) | Tìm kế hoạch lựa chọn nhà thầu (KHLCNT) và các gói thầu trong kế hoạch của một đơn vị, ngành hoặc tỉnh, khi chưa có thông báo mời thầu. |
| [`ho-so-ben-moi-thau`](skills/ho-so-ben-moi-thau/SKILL.md) | Xem một bên mời thầu thường mua gì, nhà thầu nào hay trúng, giá trúng so với giá gói thầu. |
| [`gia-trung-thau`](skills/gia-trung-thau/SKILL.md) | Tham khảo giá trúng thầu và đơn giá của một mặt hàng theo kỳ, khu vực. |
| [`theo-doi-goi-thau`](skills/theo-doi-goi-thau/SKILL.md) | Thêm hoặc bỏ theo dõi thông báo mời thầu, xem thay đổi mới, lên lịch các thông báo sắp đóng thầu. |
| [`chien-luoc-gia`](skills/chien-luoc-gia/SKILL.md) | Tham khảo tỷ lệ giảm giá trong lịch sử, mức cạnh tranh và giá trúng của đối thủ trước khi chào giá dự thầu. |
| [`kiem-tra-tu-cach-nang-luc`](skills/kiem-tra-tu-cach-nang-luc/SKILL.md) | Đối chiếu hồ sơ năng lực của nhà thầu với tiêu chuẩn đánh giá trong hồ sơ mời thầu (HSMT) của một gói cụ thể. |
| [`nganh-xay-dung`](skills/nganh-xay-dung/SKILL.md) | Gói xây lắp: đường, cầu, trường học, kênh mương, cấp thoát nước; năng lực theo loại và cấp công trình; lý do nhà thầu bị loại. |
| [`nganh-tu-van-xay-dung`](skills/nganh-tu-van-xay-dung/SKILL.md) | Gói tư vấn xây dựng: khảo sát, thiết kế, giám sát thi công, thẩm tra, quản lý dự án, kể cả gói chỉ định thầu. |
| [`tra-cuu-phap-ly`](skills/tra-cuu-phap-ly/SKILL.md) | Hỏi quy định pháp luật về đấu thầu: trích nguyên văn điều khoản từ kho văn bản đã duyệt kèm link, theo ngày áp dụng; kho chưa có thì nói chưa có. |
| [`lap-gia-goi-thau`](skills/lap-gia-goi-thau/SKILL.md) | Bên mời thầu, tư vấn: lập bảng căn cứ giá gói thầu mua sắm hàng hoá từ kết quả trúng thầu của hàng hoá tương tự, kèm danh sách nguồn. |
| [`ra-soat-ho-so-moi-thau`](skills/ra-soat-ho-so-moi-thau/SKILL.md) | Nhà thầu: đọc hồ sơ mời thầu (HSMT) để lập bảng yêu cầu, việc cần làm, điểm cần cân nhắc, câu hỏi làm rõ. Bên mời thầu: soát bản nháp HSMT để tìm chỗ mâu thuẫn và tham chiếu thiếu trước khi phát hành. |
| [`nen-du-thau`](skills/nen-du-thau/SKILL.md) | Nhà thầu cân nhắc dự một gói: bảng dữ kiện về hạn nộp, mức cạnh tranh, nhà thầu thường dự, khoảng giảm giá lịch sử; quyết định thuộc nhà thầu. |
| [`viet-ho-so-du-thau`](skills/viet-ho-so-du-thau/SKILL.md) | Viết nháp hồ sơ dự thầu gói mua sắm hàng hoá hoặc gói tư vấn từ hồ sơ mời thầu và tài liệu công ty do bạn đưa cho trợ lý: bảng yêu cầu, ghép bằng chứng, dàn ý, bản nháp có đánh dấu chỗ thiếu, bảng độ phủ. Chưa hỗ trợ gói xây lắp. |

Thuật ngữ và tài liệu tham chiếu dùng chung nằm ở [`skills/references/`](skills/references/).

## Yêu cầu

- Tài khoản DauThau.bid. Tính năng và hạn mức phụ thuộc gói của tài khoản; xem [hạn mức MCP theo gói](https://dauthau.bid/tai-lieu-api#ket-noi-mcp).
- Một trợ lý hỗ trợ MCP với đăng nhập OAuth: Claude Code, Claude.ai hoặc Claude Desktop.

## Cài cho Claude Code

Chạy trong Claude Code:

```text
/plugin marketplace add dauthau-bid/dauthau-skills
/plugin install dauthau@dauthau-bid
```

Hoặc một lệnh từ terminal:

```bash
claude plugin install dauthau --marketplace dauthau-bid/dauthau-skills
```

Sau khi cài, mở `/mcp`, chọn máy chủ `dauthau`, đăng nhập DauThau.bid và bấm **Cho phép**. Plugin gồm mười bốn skill và khai báo sẵn máy chủ MCP, không cần cấu hình thêm.

## Dùng với Claude.ai và Claude Desktop

1. Mở **Settings → Connectors**, tìm DauThau.bid trong danh bạ connector, hoặc thêm **Custom connector** với URL `https://dauthau.bid/mcp`.
2. Bấm **Connect**, đăng nhập DauThau.bid và bấm **Cho phép**.
3. Bật connector DauThau.bid trong cuộc trò chuyện rồi đặt câu hỏi.

Chỉ cần kết nối là dùng được: máy chủ MCP tự gửi hướng dẫn nghiệp vụ của skill phù hợp qua công cụ `huong_dan`. Nếu muốn nạp skill trực tiếp vào Claude, tải repo về, chạy lệnh dưới đây để tạo mười bốn tệp ZIP trong `dist/`, rồi tải từng ZIP lên phần **Skills** trong Settings:

```bash
bash scripts/zip-skills.sh
```

## Kết nối MCP DauThau.bid

| | |
|---|---|
| Endpoint | `https://dauthau.bid/mcp` (Streamable HTTP) |
| Đăng nhập | OAuth bằng tài khoản DauThau.bid; không dùng khoá API |

Với trợ lý khác có hỗ trợ MCP và OAuth, thêm endpoint trên. Ví dụ chỉ thêm máy chủ MCP vào Claude Code, không cài skill:

```bash
claude mcp add --transport http dauthau https://dauthau.bid/mcp
```

Xem hoặc thu hồi các ứng dụng đã cấp quyền tại trang [Kết nối trợ lý AI trong tài khoản DauThau.bid](https://dauthau.bid/tai-khoan/ket-noi). Danh sách công cụ và hạn mức có trong [tài liệu kết nối MCP của DauThau.bid](https://dauthau.bid/tai-lieu-api#ket-noi-mcp).

## Ví dụ câu hỏi

- Có gói thầu mua máy chiếu nào ở Hà Nội đang mời thầu và sắp đến hạn nộp không?
- Kế hoạch lựa chọn nhà thầu của Bệnh viện Chợ Rẫy có những gói gì?
- Sở Y tế Hà Nội thường mua gì, ai hay trúng?
- Giá trúng thầu xi măng PCB40 trong 12 tháng gần đây là bao nhiêu?
- Gói đường giao thông nông thôn ở Nghệ An mức cạnh tranh thế nào, thường giảm giá bao nhiêu?
- Tìm 5 gói xây lắp trường học sắp đóng thầu.
- Tôi làm tư vấn giám sát. Ở Hà Nội có thông báo mời thầu tư vấn giám sát công trình nào còn mở?
- Lịch đóng thầu của các gói tôi đang theo dõi thế nào?
- Đây là hồ sơ mời thầu và hồ sơ năng lực của công ty tôi. Viết giúp phần đề xuất kỹ thuật cho gói mua máy tính này.

## Câu hỏi thường gặp

**Dữ liệu lấy từ đâu?**
Từ Hệ thống mạng đấu thầu quốc gia (muasamcong.mof.gov.vn), do DauThau.bid thu thập và chuẩn hoá. Dữ liệu có thể chưa đầy đủ và không thay thế hồ sơ chính thức; hãy mở liên kết nguồn trong câu trả lời để kiểm tra.

**Có cần khoá API không?**
Không. MCP dùng đăng nhập OAuth bằng tài khoản DauThau.bid. Khoá API chỉ dành cho REST API.

**Skill có tự thay đổi danh sách theo dõi của tôi không?**
Không. Claude chỉ thêm hoặc bỏ theo dõi khi bạn yêu cầu; bỏ theo dõi, hoặc thêm từ ba mục trở lên, phải được bạn xác nhận danh sách trước.

**Skill có tư vấn pháp lý hay đề xuất giá dự thầu không?**
Không. Skill `tra-cuu-phap-ly` chỉ trích nguyên văn điều khoản từ kho văn bản pháp luật đấu thầu đã duyệt của DauThau.bid kèm link, nói rõ khi kho chưa có nội dung, và khuyên hỏi luật sư với kiến nghị, tranh chấp; đó là thông tin tham khảo, không phải tư vấn pháp lý. Các skill còn lại tổng hợp dữ liệu công khai kèm liên kết nguồn. Không skill nào kết luận nhà thầu đủ điều kiện dự thầu hay đưa ra giá dự thầu. Skill không kết luận hồ sơ mời thầu đúng hay sai quy định, không kết luận nên dự thầu hay không. Với bên mời thầu, `lap-gia-goi-thau` lập bảng giá trúng thầu của hàng hoá tương tự làm căn cứ tham khảo; giá gói thầu do chủ đầu tư quyết định.

**Tệp hồ sơ mời thầu và dự toán của tôi có được gửi tới DauThau.bid không?**
Không. Tệp bạn đính kèm do trợ lý đọc theo điều khoản của nhà cung cấp trợ lý. Skill chỉ gửi tới DauThau.bid mã thông báo mời thầu, mã số thuế, tên mặt hàng, đơn vị tính, mã tỉnh và kỳ để tra dữ liệu công khai; không gửi số lượng, giá dự kiến hay nội dung bản nháp.

**Skill rà soát hồ sơ mời thầu có chỉ ra tiêu chí hạn chế cạnh tranh không?**
Chưa. Phần này chưa có trong bộ skill. Skill chỉ ra chỗ mâu thuẫn trong hồ sơ và tham chiếu thiếu; câu hỏi về quy định thì `tra-cuu-phap-ly` trích điều khoản từ kho văn bản đã duyệt.

**Tài liệu công ty tôi đưa cho trợ lý có được gửi tới DauThau.bid không?**
Không. Hồ sơ mời thầu, hồ sơ năng lực, hợp đồng và các tệp khác bạn đính kèm do trợ lý AI bạn đang dùng xử lý, theo điều khoản của nhà cung cấp trợ lý đó. Skill viết hồ sơ dự thầu chỉ gửi mã thông báo mời thầu tới DauThau.bid để lấy danh sách tệp công khai.

**Bản nháp hồ sơ dự thầu do skill viết có nộp được ngay không?**
Không. Skill chỉ viết từ tài liệu bạn đưa, đánh dấu `[CẦN BỔ SUNG: …]` ở chỗ thiếu, không thêm kinh nghiệm, nhân sự, thông số hay cam kết mà bạn không có, và không kết luận hồ sơ đạt hay không. Người có chuyên môn đấu thầu của công ty cần đọc và đối chiếu với hồ sơ mời thầu gốc trước khi nộp.

**Dùng với trợ lý khác ngoài Claude được không?**
Máy chủ MCP dùng được với mọi trợ lý hỗ trợ MCP và OAuth. Riêng định dạng skill trong repo này dành cho Claude.

## Bộ eval

Thư mục [`evals-skills/`](evals-skills/README.md) chứa 49 ca kiểm cho mười bốn skill, chạy bằng `claude plugin eval` với dữ liệu giả lập, không cần tài khoản DauThau.bid.

## Giấy phép

Nội dung repo này phát hành theo [giấy phép MIT](LICENSE), © 2026 DauThau.bid. Dữ liệu và dịch vụ DauThau.bid được dùng theo [điều khoản sử dụng của DauThau.bid](https://dauthau.bid/dieu-khoan-su-dung).

## English summary

Vietnamese public procurement skills for Claude. This repository is a Claude Code plugin with fourteen skills that guide Claude through common bidding workflows in Vietnam: finding open tender notices, reading contractor selection plans, profiling procuring entities, checking winning prices, tracking notices, studying historical discounts and competition, checking a bidder's capacity against tender requirements, building a reference price table for a procurement package, reviewing bidding documents, laying out the facts for a bid/no-bid decision, and drafting bid proposals for goods and consulting packages from the bidder's own documents. It also includes two industry packs for construction works and construction consulting, and a legal lookup skill that quotes provisions verbatim from the reviewed procurement-law corpus with links. Data comes from Vietnam's National E-Procurement System (muasamcong.mof.gov.vn) through the [DauThau.bid procurement data](https://dauthau.bid) MCP server at `https://dauthau.bid/mcp` (OAuth sign-in with a DauThau.bid account). The skills and their answers are in Vietnamese. Released under the MIT License.

Install in Claude Code:

```text
/plugin marketplace add dauthau-bid/dauthau-skills
/plugin install dauthau@dauthau-bid
```
