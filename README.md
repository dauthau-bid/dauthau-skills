# Bộ skill đấu thầu cho Claude – DauThau.bid

Bộ **skill đấu thầu** (Claude skill) giúp Claude tra cứu và phân tích dữ liệu **đấu thầu qua mạng** của Việt Nam: thông báo mời thầu, kế hoạch lựa chọn nhà thầu, kết quả và giá trúng thầu công bố trên Hệ thống mạng đấu thầu quốc gia (muasamcong.mof.gov.vn). Dữ liệu được lấy qua máy chủ **MCP** của [DauThau.bid – tra cứu dữ liệu đấu thầu](https://dauthau.bid); các skill yêu cầu Claude dẫn liên kết nguồn cho từng số liệu.

## Mục lục

- [Bộ skill gồm những gì](#bộ-skill-gồm-những-gì)
- [Quy trình làm thầu và skill tương ứng](#quy-trình-làm-thầu-và-skill-tương-ứng)
- [Yêu cầu](#yêu-cầu)
- [Cài cho Claude Code](#cài-cho-claude-code)
- [Dùng với Claude.ai và Claude Desktop](#dùng-với-claudeai-và-claude-desktop)
- [Kết nối MCP DauThau.bid](#kết-nối-mcp-dauthaubid)
- [Đọc hồ sơ mời thầu](#đọc-hồ-sơ-mời-thầu)
- [Ví dụ câu hỏi](#ví-dụ-câu-hỏi)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [Bộ eval](#bộ-eval)
- [Giấy phép](#giấy-phép)
- [English summary](#english-summary)

## Bộ skill gồm những gì

Hai mươi ba skill, mỗi skill là một quy trình nghiệp vụ đấu thầu mà Claude tự chọn theo câu hỏi:

| Skill | Dùng khi |
|---|---|
| [`san-goi-thau`](skills/san-goi-thau/SKILL.md) | Tìm thông báo mời thầu đang mở theo mặt hàng, ngành, tỉnh; lọc thông báo sắp đến hạn nộp hồ sơ dự thầu. |
| [`ke-hoach-lua-chon-nha-thau`](skills/ke-hoach-lua-chon-nha-thau/SKILL.md) | Tìm kế hoạch lựa chọn nhà thầu (KHLCNT) và các gói thầu trong kế hoạch của một đơn vị, ngành hoặc tỉnh, khi chưa có thông báo mời thầu. |
| [`ho-so-ben-moi-thau`](skills/ho-so-ben-moi-thau/SKILL.md) | Xem một bên mời thầu thường mua gì, nhà thầu nào hay trúng, giá trúng so với giá gói thầu. |
| [`gia-trung-thau`](skills/gia-trung-thau/SKILL.md) | Tham khảo giá trúng thầu và đơn giá của một mặt hàng theo kỳ, khu vực. |
| [`theo-doi-goi-thau`](skills/theo-doi-goi-thau/SKILL.md) | Thêm hoặc bỏ theo dõi thông báo mời thầu, xem thay đổi mới, lên lịch các thông báo sắp đóng thầu. |
| [`chien-luoc-gia`](skills/chien-luoc-gia/SKILL.md) | Tham khảo tỷ lệ giảm giá trong lịch sử, mức cạnh tranh và giá trúng của đối thủ trước khi chào giá dự thầu. |
| [`kiem-tra-tu-cach-nang-luc`](skills/kiem-tra-tu-cach-nang-luc/SKILL.md) | Đọc tiêu chuẩn đánh giá trong HSMT qua `noi_dung_hsmt` khi cần và đối chiếu với hồ sơ năng lực. |
| [`nganh-xay-dung`](skills/nganh-xay-dung/SKILL.md) | Tìm gói xây lắp, đọc tiêu chuẩn HSMT qua `noi_dung_hsmt`, đối chiếu năng lực theo loại và cấp công trình, xem lý do bị loại. |
| [`nganh-tu-van-xay-dung`](skills/nganh-tu-van-xay-dung/SKILL.md) | Tìm gói tư vấn xây dựng, kể cả chỉ định thầu; đọc tiêu chuẩn HSMT qua `noi_dung_hsmt` để đối chiếu năng lực. |
| [`tra-cuu-phap-ly`](skills/tra-cuu-phap-ly/SKILL.md) | Hỏi quy định pháp luật về đấu thầu: trích nguyên văn điều khoản từ kho văn bản đã duyệt kèm link, theo ngày áp dụng; kho chưa có thì nói chưa có. |
| [`lap-gia-goi-thau`](skills/lap-gia-goi-thau/SKILL.md) | Bên mời thầu, tư vấn: lập bảng căn cứ giá gói thầu mua sắm hàng hoá từ kết quả trúng thầu của hàng hoá tương tự, kèm danh sách nguồn. |
| [`ra-soat-ho-so-moi-thau`](skills/ra-soat-ho-so-moi-thau/SKILL.md) | Nhà thầu: đọc hồ sơ mời thầu (HSMT) qua `noi_dung_hsmt` khi cần, lập bảng yêu cầu, việc cần làm và câu hỏi làm rõ. Bên mời thầu: soát bản nháp để tìm mâu thuẫn và tham chiếu thiếu. Cả hai vai: đặt từng tiêu chí cạnh điều khoản trong kho pháp lý đã duyệt, có danh sách phần chưa đối chiếu được. Có danh sách bảy dấu hiệu cần xem lại. |
| [`nen-du-thau`](skills/nen-du-thau/SKILL.md) | Xem mục lục HSMT qua `noi_dung_hsmt` và dữ kiện về hạn nộp, cạnh tranh, nhà thầu thường dự, giảm giá lịch sử. Quyết định thuộc nhà thầu. |
| [`viet-ho-so-du-thau`](skills/viet-ho-so-du-thau/SKILL.md) | Viết nháp hồ sơ dự thầu gói hàng hoá hoặc tư vấn từ HSMT (đọc qua `noi_dung_hsmt` khi cần) và tài liệu công ty bạn đưa. Có bảng yêu cầu, ghép bằng chứng, dàn ý, bản nháp đánh dấu chỗ thiếu và bảng độ phủ. Với gói xây lắp, lập khung hồ sơ (bảng yêu cầu, dàn ý, bảng vật tư, dự thảo cam kết, soát chéo các bảng). Hiện skill chưa viết thuyết minh biện pháp thi công. |
| [`quy-trinh-theo-quy-che`](skills/quy-trinh-theo-quy-che/SKILL.md) | Cơ quan đưa quy chế nội bộ: lập quy trình từng bước, người phụ trách, hồ sơ, checklist và mốc hạn theo đúng quy chế, mỗi dòng ghi vị trí trong quy chế; đối chiếu với điều khoản trích từ kho và chỉ ra chỗ có thể lệch. |
| [`soat-cheo-ho-so-du-thau`](skills/soat-cheo-ho-so-du-thau/SKILL.md) | Tìm chỗ lệch giữa các tệp dự thầu và với HSMT (đọc qua `noi_dung_hsmt` khi cần). Mỗi điểm lệch ghi hai vị trí. |
| [`quy-trinh-dau-thau`](skills/quy-trinh-dau-thau/SKILL.md) | Chưa biết đang ở bước nào hoặc nên dùng skill nào: xác định vai, bước đang làm và dẫn sang skill tương ứng. |
| [`chuan-bi-ho-so-du-thau`](skills/chuan-bi-ho-so-du-thau/SKILL.md) | Lập danh mục tài liệu, biểu mẫu, phân công, hạn nội bộ và việc cần làm cho bảo đảm dự thầu theo HSMT. Đọc HSMT qua `noi_dung_hsmt` khi cần. |
| [`sau-mo-thau`](skills/sau-mo-thau/SKILL.md) | Nhà thầu sau mở thầu: soạn dự thảo trả lời yêu cầu làm rõ hồ sơ dự thầu, chuẩn bị đối chiếu tài liệu và thương thảo hợp đồng từ tài liệu của chính mình; không dự đoán kết quả. |
| [`lap-ke-hoach-lua-chon-nha-thau`](skills/lap-ke-hoach-lua-chon-nha-thau/SKILL.md) | Bên mời thầu, chủ đầu tư lập kế hoạch lựa chọn nhà thầu của đơn vị mình từ quyết định phê duyệt dự án hoặc dự toán: bảng căn cứ, dự thảo từng gói, checklist trình duyệt. |
| [`soan-ho-so-moi-thau`](skills/soan-ho-so-moi-thau/SKILL.md) | Bên mời thầu soạn hồ sơ mời thầu trên mẫu do chính họ đưa và soạn dự thảo trả lời làm rõ hồ sơ mời thầu; không tự đặt tiêu chí hay ngưỡng. |
| [`checklist-to-chuyen-gia`](skills/checklist-to-chuyen-gia/SKILL.md) | Tổ chuyên gia cần checklist các bước, tài liệu và phiếu tiêu chí lấy từ hồ sơ mời thầu để tự chấm; skill không chấm điểm, không xếp hạng, không kết luận đạt hay không đạt. |
| [`ket-qua-va-hop-dong`](skills/ket-qua-va-hop-dong/SKILL.md) | Giai đoạn kết quả và hợp đồng của cả hai phía: checklist thương thảo, trình duyệt và công khai kết quả; việc phải làm khi nhận thông báo trúng hoặc không trúng thầu; đối chiếu dự thảo hợp đồng. |

Thuật ngữ và tài liệu tham chiếu dùng chung nằm ở [`skills/references/`](skills/references/), gồm cả [cách đối chiếu tiêu chí HSMT với điều khoản](skills/references/doi-chieu-dieu-khoan.md).

## Quy trình làm thầu và skill tương ứng

Sơ đồ dưới đây đi theo các bước làm thầu thông thường của hai phía. Mỗi bước đã có ít nhất một skill; phần nào của bước chưa được hỗ trợ thì bảng dưới sơ đồ ghi rõ. Chưa biết bắt đầu từ đâu thì hỏi Claude "tôi đang ở bước … thì dùng skill nào", skill [`quy-trinh-dau-thau`](skills/quy-trinh-dau-thau/SKILL.md) sẽ dẫn đường.

```mermaid
flowchart TB
  subgraph NT["Nhà thầu"]
    direction TB
    A1["1. Tìm gói<br/>san-goi-thau · ke-hoach-lua-chon-nha-thau<br/>nganh-xay-dung · nganh-tu-van-xay-dung"]
    A2["2. Quyết định có dự không<br/>nen-du-thau<br/>ho-so-ben-moi-thau · chien-luoc-gia"]
    A3["3. Đọc hồ sơ mời thầu<br/>ra-soat-ho-so-moi-thau · kiem-tra-tu-cach-nang-luc<br/>Nội dung qua noi_dung_hsmt<br/>Tệp scan: tải về máy theo hướng dẫn Đọc hồ sơ mời thầu<br/>Tệp nén: người dùng tự giải nén"]
    A4["4. Chuẩn bị hồ sơ dự thầu<br/>chuan-bi-ho-so-du-thau (danh mục, phân công, hạn)<br/>viet-ho-so-du-thau (hàng hoá, tư vấn, khung hồ sơ xây lắp)"]
    A5["5. Tính giá dự thầu<br/>gia-trung-thau · chien-luoc-gia"]
    A6["6. Soát hồ sơ và nộp<br/>soat-cheo-ho-so-du-thau · theo-doi-goi-thau"]
    A7["7. Sau mở thầu<br/>sau-mo-thau · theo-doi-goi-thau"]
    A8["8. Kết quả, ký hợp đồng<br/>ket-qua-va-hop-dong"]
    A1 --> A2 --> A3 --> A4 --> A5 --> A6 --> A7 --> A8
  end
  subgraph BMT["Bên mời thầu, chủ đầu tư, tư vấn"]
    direction TB
    B1["1. Quy trình nội bộ theo quy chế<br/>quy-trinh-theo-quy-che"]
    B2["2. Lập giá gói thầu<br/>lap-gia-goi-thau (gói hàng hoá)<br/>gia-trung-thau (tra giá trúng)"]
    B3["3. Lập kế hoạch lựa chọn nhà thầu<br/>lap-ke-hoach-lua-chon-nha-thau<br/>ke-hoach-lua-chon-nha-thau (tham khảo kế hoạch đã đăng)"]
    B4["4. Soạn hồ sơ mời thầu<br/>soan-ho-so-moi-thau (trên mẫu của đơn vị)"]
    B5["5. Soát, thẩm định, phê duyệt hồ sơ mời thầu<br/>ra-soat-ho-so-moi-thau (soát bản nháp)"]
    B6["6. Phát hành, trả lời làm rõ<br/>soan-ho-so-moi-thau (dự thảo trả lời)"]
    B7["7. Đánh giá hồ sơ dự thầu<br/>checklist-to-chuyen-gia (tổ chuyên gia tự chấm)"]
    B8["8. Thương thảo, kết quả, hợp đồng<br/>ket-qua-va-hop-dong"]
    B1 --> B2 --> B3 --> B4 --> B5 --> B6 --> B7 --> B8
  end
  L["Mọi bước: hỏi quy định pháp luật<br/>tra-cuu-phap-ly"]
  NT -.-> L
  BMT -.-> L
```

| Vai | Bước | Skill |
|---|---|---|
| Nhà thầu | 1. Tìm gói | `san-goi-thau`, `ke-hoach-lua-chon-nha-thau`, `nganh-xay-dung`, `nganh-tu-van-xay-dung` |
| Nhà thầu | 2. Quyết định có dự không | `nen-du-thau` lập bảng dữ kiện để nhà thầu tự quyết định. Skill không kết luận nên dự hay không. Từng mặt: `ho-so-ben-moi-thau`, `chien-luoc-gia` |
| Nhà thầu | 3. Đọc hồ sơ mời thầu | Đọc hồ sơ và đối chiếu tiêu chí với điều khoản và soát bảy dấu hiệu cần xem lại: `ra-soat-ho-so-moi-thau`; đối chiếu năng lực: `kiem-tra-tu-cach-nang-luc`. Lấy nội dung bằng `noi_dung_hsmt`; tệp scan cần đọc thì tải về máy theo [hướng dẫn](skills/references/doc-ho-so-moi-thau.md); tệp nén thì trợ lý không tự giải nén, nhờ người dùng giải nén rồi đưa đường dẫn thư mục. |
| Nhà thầu | 4. Chuẩn bị hồ sơ dự thầu | Danh mục, phân công, hạn nội bộ, bảo đảm dự thầu: `chuan-bi-ho-so-du-thau`. Viết nháp nội dung gói hàng hoá và tư vấn: `viet-ho-so-du-thau`. Gói xây lắp cũng dùng `viet-ho-so-du-thau` để lập khung hồ sơ (bảng yêu cầu, dàn ý, bảng vật tư, dự thảo cam kết, soát chéo các bảng). Hiện skill chưa viết thuyết minh biện pháp thi công. |
| Nhà thầu | 5. Tính giá dự thầu | `gia-trung-thau`, `chien-luoc-gia` (tham khảo; không đưa giá) |
| Nhà thầu | 6. Soát hồ sơ và nộp | `soat-cheo-ho-so-du-thau`; nhắc hạn: `theo-doi-goi-thau` |
| Nhà thầu | 7. Sau mở thầu | Làm rõ, đối chiếu tài liệu, thương thảo: `sau-mo-thau`; theo dõi kết quả: `theo-doi-goi-thau` |
| Nhà thầu | 8. Kết quả, ký hợp đồng | `ket-qua-va-hop-dong` |
| Bên mời thầu | 1. Quy trình nội bộ | `quy-trinh-theo-quy-che` |
| Bên mời thầu | 2. Lập giá gói thầu | `lap-gia-goi-thau` (gói mua sắm hàng hoá); tra giá trúng: `gia-trung-thau` |
| Bên mời thầu | 3. Lập kế hoạch lựa chọn nhà thầu | `lap-ke-hoach-lua-chon-nha-thau`; tham khảo kế hoạch đã đăng: `ke-hoach-lua-chon-nha-thau` |
| Bên mời thầu | 4. Soạn hồ sơ mời thầu | `soan-ho-so-moi-thau` (trên mẫu của đơn vị) |
| Bên mời thầu | 5. Soát, thẩm định, phê duyệt hồ sơ mời thầu | Soát bản nháp tìm chỗ mâu thuẫn và tham chiếu thiếu, đối chiếu tiêu chí với điều khoản và soát bảy dấu hiệu cần xem lại: `ra-soat-ho-so-moi-thau`. Thẩm định, phê duyệt: chưa có |
| Bên mời thầu | 6. Phát hành, trả lời làm rõ | Dự thảo trả lời làm rõ: `soan-ho-so-moi-thau`. Phát hành: chưa có |
| Bên mời thầu | 7. Đánh giá hồ sơ dự thầu | Checklist để tổ chuyên gia tự chấm: `checklist-to-chuyen-gia`. Bộ skill không chấm |
| Bên mời thầu | 8. Thương thảo, kết quả, hợp đồng | `ket-qua-va-hop-dong` |
| Cả hai | Hỏi quy định pháp luật ở bất kỳ bước nào | `tra-cuu-phap-ly` |

Các ô "chưa có skill" là phần bộ skill chưa hỗ trợ; Claude sẽ nói rõ như vậy thay vì tự làm thay.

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

Sau khi cài, mở `/mcp`, chọn máy chủ `dauthau`, đăng nhập DauThau.bid và bấm **Cho phép**. Plugin gồm hai mươi ba skill và khai báo sẵn máy chủ MCP, không cần cấu hình thêm.

## Dùng với Claude.ai và Claude Desktop

1. Mở **Settings → Connectors**, tìm DauThau.bid trong danh bạ connector, hoặc thêm **Custom connector** với URL `https://dauthau.bid/mcp`.
2. Bấm **Connect**, đăng nhập DauThau.bid và bấm **Cho phép**.
3. Bật connector DauThau.bid trong cuộc trò chuyện rồi đặt câu hỏi.

Chỉ cần kết nối là dùng được: máy chủ MCP tự gửi hướng dẫn nghiệp vụ của skill phù hợp qua công cụ `huong_dan`. Nếu muốn nạp skill trực tiếp vào Claude, tải repo về, chạy lệnh dưới đây để tạo hai mươi ba tệp ZIP trong `dist/`, rồi tải từng ZIP lên phần **Skills** trong Settings:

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

Xem hoặc thu hồi các ứng dụng đã cấp quyền tại trang [Kết nối trợ lý AI trong tài khoản DauThau.bid](https://dauthau.bid/tai-khoan/ket-noi). Danh sách 20 công cụ và hạn mức có trong [tài liệu kết nối MCP của DauThau.bid](https://dauthau.bid/tai-lieu-api#ket-noi-mcp).

## Đọc hồ sơ mời thầu

Trợ lý dùng tệp hoặc nội dung bạn đã đưa trước. Nếu chỉ có mã thông báo, trợ lý dùng `noi_dung_hsmt` để xem mục lục và chỉ đọc phần cần thiết. Phần cần đọc mà công cụ không có chữ thì mới tải tệp. DauThau.bid không lưu các tệp gốc; trợ lý tải từ Hệ thống mạng đấu thầu quốc gia về máy bạn.

Nếu cần cài công cụ để đọc tệp scan hoặc `.doc`, trợ lý phải hỏi bạn trước. Trợ lý trên trình duyệt không tải được thì sẽ đưa link và nhờ bạn đính kèm tệp. Xem [cách tải và đọc hồ sơ mời thầu](skills/references/doc-ho-so-moi-thau.md). Lệnh Windows và Linux trong tài liệu chưa được thử.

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
Không. Skill `tra-cuu-phap-ly` chỉ trích nguyên văn điều khoản từ kho văn bản pháp luật đấu thầu đã duyệt của DauThau.bid kèm link, nói rõ khi kho chưa có nội dung, và khuyên hỏi luật sư với kiến nghị, tranh chấp; đó là thông tin tham khảo, không phải tư vấn pháp lý. Các skill còn lại tổng hợp dữ liệu công khai kèm liên kết nguồn. Không skill nào kết luận nhà thầu đủ điều kiện dự thầu, kết luận một quy chế hay hồ sơ là vi phạm, chấm hồ sơ dự thầu hay đưa ra giá dự thầu. Skill không kết luận hồ sơ mời thầu đúng hay sai quy định, không kết luận nên dự thầu hay không. Với bên mời thầu, `lap-gia-goi-thau` lập bảng giá trúng thầu của hàng hoá tương tự làm căn cứ tham khảo; giá gói thầu do chủ đầu tư quyết định.

**Tệp hồ sơ mời thầu và dự toán của tôi có được gửi tới DauThau.bid không?**
Không. Tệp bạn đính kèm do trợ lý đọc theo điều khoản của nhà cung cấp trợ lý. Skill chỉ gửi tới DauThau.bid mã thông báo mời thầu, mã số thuế, tên mặt hàng, đơn vị tính, mã tỉnh và kỳ để tra dữ liệu công khai; không gửi số lượng, giá dự kiến hay nội dung bản nháp.

**Skill rà soát hồ sơ mời thầu có chỉ ra tiêu chí hạn chế cạnh tranh không?**
Skill không kết luận tiêu chí nào hạn chế cạnh tranh hay vi phạm. Skill có một danh sách đóng gồm bảy dấu hiệu cần xem lại: nêu nhãn hiệu, hãng, mã hiệu cụ thể; nêu xuất xứ cụ thể; yêu cầu giấy phép bán hàng; yêu cầu hàng mẫu; gói xây lắp đặt yêu cầu nhân sự chủ chốt, thiết bị thi công trong phần kỹ thuật; gói xây lắp buộc theo một biện pháp thi công; yêu cầu năng lực, kinh nghiệm nằm trong tệp đính kèm ngoài biểu trên Hệ thống. Thấy dấu hiệu thì skill đặt tiêu chí cạnh điều khoản mà kho văn bản đã duyệt trả về dưới nhãn “Cần xem lại”; phần kho không có thì ghi là chưa đối chiếu được. Không thấy dấu hiệu nào không có nghĩa là hồ sơ đúng quy định.

**Tài liệu công ty tôi đưa cho trợ lý có được gửi tới DauThau.bid không?**
Không. Hồ sơ mời thầu, hồ sơ năng lực, hợp đồng và các tệp khác bạn đính kèm do trợ lý AI bạn đang dùng xử lý, theo điều khoản của nhà cung cấp trợ lý đó. Skill viết hồ sơ dự thầu chỉ gửi mã thông báo mời thầu tới DauThau.bid để lấy danh sách tệp và nội dung hồ sơ công khai cần đọc.

**Bản nháp hồ sơ dự thầu do skill viết có nộp được ngay không?**
Không. Skill chỉ viết từ tài liệu bạn đưa, đánh dấu `[CẦN BỔ SUNG: …]` ở chỗ thiếu, không thêm kinh nghiệm, nhân sự, thông số hay cam kết mà bạn không có, và không kết luận hồ sơ đạt hay không. Người có chuyên môn đấu thầu của công ty cần đọc và đối chiếu với hồ sơ mời thầu gốc trước khi nộp.

**Dùng với trợ lý khác ngoài Claude được không?**
Máy chủ MCP dùng được với mọi trợ lý hỗ trợ MCP và OAuth. Riêng định dạng skill trong repo này dành cho Claude.

## Bộ eval

Thư mục [`evals-skills/`](evals-skills/README.md) chứa 101 ca kiểm cho hai mươi ba skill, chạy bằng `claude plugin eval` với dữ liệu giả lập, không cần tài khoản DauThau.bid.

## Giấy phép

Nội dung repo này phát hành theo [giấy phép MIT](LICENSE), © 2026 DauThau.bid. Dữ liệu và dịch vụ DauThau.bid được dùng theo [điều khoản sử dụng của DauThau.bid](https://dauthau.bid/dieu-khoan-su-dung).

## English summary

Vietnamese public procurement skills for Claude. This repository is a Claude Code plugin with twenty-three skills that guide Claude through common bidding workflows in Vietnam: finding open tender notices, reading contractor selection plans, profiling procuring entities, checking winning prices, tracking notices, studying historical discounts and competition, checking a bidder's capacity against tender requirements, building a reference price table for a procurement package, reviewing bidding documents, laying out the facts for a bid/no-bid decision, and drafting bid proposals for goods and consulting packages from the bidder's own documents. It also includes two industry packs for construction works and construction consulting, a legal lookup skill that quotes provisions verbatim from the reviewed procurement-law corpus with links, a checklist builder that follows an agency's own internal regulation, a pre-submission cross-check of a bidder's own bid files, and a router that maps each step of the bidding process to the matching skill. Six of them cover the document workflow on both sides: preparing a bid package, responding after bid opening, drafting a contractor selection plan, filling in bidding documents from the user's own template, building a blank evaluation checklist for the expert panel (the skills never score or rank bidders), and the award and contract stage. Data comes from Vietnam's National E-Procurement System (muasamcong.mof.gov.vn) through the [DauThau.bid procurement data](https://dauthau.bid) MCP server at `https://dauthau.bid/mcp` (OAuth sign-in with a DauThau.bid account). The skills and their answers are in Vietnamese. Released under the MIT License.

Install in Claude Code:

```text
/plugin marketplace add dauthau-bid/dauthau-skills
/plugin install dauthau@dauthau-bid
```
