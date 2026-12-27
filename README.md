# Bộ skill đấu thầu cho Claude – DauThau.bid

Bộ **skill đấu thầu** (Claude skill) giúp Claude tra cứu và phân tích dữ liệu **đấu thầu qua mạng** của Việt Nam: thông báo mời thầu, kế hoạch lựa chọn nhà thầu, kết quả và giá trúng thầu công bố trên Hệ thống mạng đấu thầu quốc gia (muasamcong.mof.gov.vn). Dữ liệu được lấy qua máy chủ **MCP** của [DauThau.bid – tra cứu dữ liệu đấu thầu](https://dauthau.bid); các skill yêu cầu Claude dẫn liên kết nguồn cho từng số liệu.

## Mục lục

- [Bộ skill gồm những gì](#bộ-skill-gồm-những-gì)
- [Quy trình làm thầu và skill tương ứng](#quy-trình-làm-thầu-và-skill-tương-ứng)
- [Yêu cầu](#yêu-cầu)
- [Cài cho Claude Code](#cài-cho-claude-code)
- [Dùng với Claude.ai và Claude Desktop](#dùng-với-claudeai-và-claude-desktop)
- [Tên cũ và skill dùng thay](#tên-cũ-và-skill-dùng-thay)
- [Kết nối MCP DauThau.bid](#kết-nối-mcp-dauthaubid)
- [Đọc hồ sơ mời thầu](#đọc-hồ-sơ-mời-thầu)
- [Chạy thử với hồ sơ mẫu](#chạy-thử-với-hồ-sơ-mẫu)
- [Ví dụ câu hỏi](#ví-dụ-câu-hỏi)
- [Câu hỏi thường gặp](#câu-hỏi-thường-gặp)
- [Giấy phép](#giấy-phép)
- [English summary](#english-summary)

## Bộ skill gồm những gì

Tám skill giúp Claude làm từng việc đấu thầu. Bạn cứ hỏi bằng lời thường, Claude tự chọn skill phù hợp.

| Skill | Giúp việc gì | Hỏi thử |
|---|---|---|
| [`tim-goi-thau`](skills/tim-goi-thau/SKILL.md) | Tìm thông báo đang mở hoặc sắp đóng thầu theo mặt hàng, ngành, tỉnh, kể cả gói xây lắp và tư vấn xây dựng. Xem kế hoạch lựa chọn nhà thầu đã đăng. Thêm hoặc bỏ theo dõi, xem thay đổi và lên lịch. | Tuần này ở Hà Nội có gói mua máy in nào còn hạn nộp không? |
| [`tra-gia-va-doi-thu`](skills/tra-gia-va-doi-thu/SKILL.md) | Tra giá trúng và đơn giá theo thời gian, khu vực. Xem tỷ lệ giảm giá, mức cạnh tranh, lý do bị loại ở gói xây lắp và bên mời thầu thường mua gì, chọn ai. | Máy in laser A4 dạo này các nơi trúng thầu bao nhiêu tiền một cái? |
| [`co-nen-du-thau`](skills/co-nen-du-thau/SKILL.md) | Xem mục lục hồ sơ mời thầu, hạn nộp và dữ kiện cạnh tranh để bạn tự quyết định có dự hay không. Khi cần, đọc tiêu chuẩn trong hồ sơ mời thầu qua `noi_dung_hsmt` và đối chiếu với hồ sơ năng lực, kể cả gói xây lắp và tư vấn xây dựng. | Công ty tôi đang phân vân có dự gói này không, cho xem các dữ kiện để tự quyết. |
| [`ra-soat-ho-so-moi-thau`](skills/ra-soat-ho-so-moi-thau/SKILL.md) | Nhà thầu: đọc hồ sơ mời thầu (HSMT) qua `noi_dung_hsmt` khi cần, lập bảng yêu cầu, việc cần làm và câu hỏi làm rõ. Bên mời thầu: soát bản nháp để tìm chỗ mâu thuẫn hoặc dẫn chiếu thiếu. Cả hai phía: đặt từng tiêu chí cạnh điều khoản trong kho pháp lý đã duyệt và liệt kê phần chưa đối chiếu được. Soát bảy dấu hiệu cần xem lại. Với gói xây lắp: kiểm bảng khối lượng, dự toán hoặc bóc khối lượng từ bản vẽ. | Đọc giúp hồ sơ mời thầu này, có chỗ nào cần hỏi lại bên mời thầu không? |
| [`lam-ho-so-du-thau`](skills/lam-ho-so-du-thau/SKILL.md) | Lập danh mục giấy tờ, biểu mẫu, phân công, hạn nội bộ và việc cần làm cho bảo đảm dự thầu. Với gói hàng hoá hoặc tư vấn, dùng tài liệu bạn đưa để lập bảng yêu cầu, ghép bằng chứng, lên dàn ý, viết nháp có đánh dấu chỗ thiếu và lập bảng chỉ ra yêu cầu nào đã có nội dung trong bản nháp. Với gói xây lắp, lập khung hồ sơ: bảng yêu cầu, dàn ý, bảng vật tư, dự thảo cam kết và soát chéo các bảng; chưa viết thuyết minh biện pháp thi công. Trước khi nộp, tìm chỗ lệch giữa các tệp dự thầu và với hồ sơ mời thầu, ghi hai vị trí cho mỗi điểm lệch. Cả ba việc đều đọc hồ sơ mời thầu qua `noi_dung_hsmt` khi cần. | Mai nộp thầu rồi, kiểm giúp đơn dự thầu, bảng giá và bảo lãnh có số nào lệch nhau không? |
| [`sau-nop-thau`](skills/sau-nop-thau/SKILL.md) | Sau mở thầu, dự thảo trả lời làm rõ và chuẩn bị đối chiếu tài liệu, thương thảo. Khi có kết quả, liệt kê việc cần làm cho cả hai phía, kể cả khi nhận thông báo không trúng thầu, và đối chiếu dự thảo hợp đồng. | Bên mời thầu gửi văn bản yêu cầu làm rõ hồ sơ, soạn giúp thư trả lời. |
| [`viec-ben-moi-thau`](skills/viec-ben-moi-thau/SKILL.md) | Lập quy trình theo quy chế, căn cứ giá gói mua sắm hàng hoá và kế hoạch lựa chọn nhà thầu. Soạn hồ sơ mời thầu trên mẫu của đơn vị và dự thảo trả lời làm rõ. Lập danh sách kiểm tra để tổ chuyên gia tự chấm. Chuẩn bị thương thảo, trình duyệt, công khai kết quả và đối chiếu dự thảo hợp đồng. | Trường tôi vừa được duyệt dự toán mua máy tính, giúp tôi lập kế hoạch lựa chọn nhà thầu. |
| [`tra-cuu-phap-ly`](skills/tra-cuu-phap-ly/SKILL.md) | Trích nguyên văn điều khoản đấu thầu từ kho văn bản đã duyệt, kèm link và theo ngày áp dụng. Kho chưa có thì nói rõ. Nếu bạn chưa biết đang ở bước nào hoặc nên dùng skill nào, giúp xác định vai và bước để chọn skill phù hợp. | Từ lúc phát hành hồ sơ mời thầu đến lúc đóng thầu tối thiểu mấy ngày? |

Thuật ngữ và tài liệu tham chiếu dùng chung nằm ở [`skills/references/`](skills/references/), gồm cả [cách đối chiếu tiêu chí HSMT với điều khoản](skills/references/doi-chieu-dieu-khoan.md).

## Quy trình làm thầu và skill tương ứng

Sơ đồ dưới đây đi theo các bước làm thầu thông thường của hai phía. Mỗi bước đã có ít nhất một skill; phần nào của bước chưa được hỗ trợ thì bảng dưới sơ đồ ghi rõ. Chưa biết bắt đầu từ đâu thì hỏi Claude "tôi đang ở bước … thì dùng skill nào", skill [`tra-cuu-phap-ly`](skills/tra-cuu-phap-ly/SKILL.md) sẽ dẫn đường.

```mermaid
flowchart TB
  subgraph NT["Nhà thầu"]
    direction TB
    A1["1. Tìm gói<br/>tim-goi-thau"]
    A2["2. Quyết định có dự không<br/>co-nen-du-thau · tra-gia-va-doi-thu"]
    A3["3. Đọc hồ sơ mời thầu<br/>ra-soat-ho-so-moi-thau · co-nen-du-thau<br/>Nội dung qua noi_dung_hsmt<br/>Tệp scan: tải về máy theo hướng dẫn Đọc hồ sơ mời thầu<br/>Tệp nén: người dùng tự giải nén"]
    A4["4. Chuẩn bị hồ sơ dự thầu<br/>lam-ho-so-du-thau (chuẩn bị, viết nháp hàng hoá và tư vấn, lập khung xây lắp)"]
    A5["5. Tính giá dự thầu<br/>tra-gia-va-doi-thu"]
    A6["6. Soát hồ sơ và nộp<br/>lam-ho-so-du-thau (soát chéo) · tim-goi-thau (nhắc hạn)"]
    A7["7. Sau mở thầu<br/>sau-nop-thau · tim-goi-thau"]
    A8["8. Kết quả, ký hợp đồng<br/>sau-nop-thau"]
    A1 --> A2 --> A3 --> A4 --> A5 --> A6 --> A7 --> A8
  end
  subgraph BMT["Bên mời thầu, chủ đầu tư, tư vấn"]
    direction TB
    B1["1. Quy trình nội bộ theo quy chế<br/>viec-ben-moi-thau"]
    B2["2. Lập giá gói thầu<br/>viec-ben-moi-thau (gói hàng hoá)<br/>tra-gia-va-doi-thu (tra giá trúng)"]
    B3["3. Lập kế hoạch lựa chọn nhà thầu<br/>viec-ben-moi-thau<br/>tim-goi-thau (tham khảo kế hoạch đã đăng)"]
    B4["4. Soạn hồ sơ mời thầu<br/>viec-ben-moi-thau (trên mẫu của đơn vị)"]
    B5["5. Soát, thẩm định, phê duyệt hồ sơ mời thầu<br/>ra-soat-ho-so-moi-thau (soát bản nháp)"]
    B6["6. Phát hành, trả lời làm rõ<br/>viec-ben-moi-thau (dự thảo trả lời)"]
    B7["7. Đánh giá hồ sơ dự thầu<br/>viec-ben-moi-thau (tổ chuyên gia tự chấm)"]
    B8["8. Thương thảo, kết quả, hợp đồng<br/>viec-ben-moi-thau"]
    B1 --> B2 --> B3 --> B4 --> B5 --> B6 --> B7 --> B8
  end
  L["Mọi bước: hỏi quy định pháp luật<br/>tra-cuu-phap-ly"]
  NT -.-> L
  BMT -.-> L
```

| Vai | Bước | Skill |
|---|---|---|
| Nhà thầu | 1. Tìm gói | `tim-goi-thau`: tìm thông báo đang mở và xem kế hoạch đã đăng, kể cả gói xây lắp và tư vấn xây dựng. |
| Nhà thầu | 2. Quyết định có dự không | `co-nen-du-thau` lập bảng dữ kiện để nhà thầu tự quyết định. Skill không kết luận nên dự hay không. Từng mặt: `tra-gia-va-doi-thu` cho biết bên mời thầu thường chọn ai và mức cạnh tranh. |
| Nhà thầu | 3. Đọc hồ sơ mời thầu | Đọc hồ sơ và đối chiếu tiêu chí với điều khoản và soát bảy dấu hiệu cần xem lại: `ra-soat-ho-so-moi-thau`; đối chiếu năng lực: `co-nen-du-thau`. Lấy nội dung bằng `noi_dung_hsmt`; tệp scan cần đọc thì tải về máy theo [hướng dẫn](skills/references/doc-ho-so-moi-thau.md); tệp nén thì trợ lý không tự giải nén, nhờ người dùng giải nén rồi đưa đường dẫn thư mục. |
| Nhà thầu | 4. Chuẩn bị hồ sơ dự thầu | `lam-ho-so-du-thau`: lập danh mục, phân công, đặt hạn nội bộ, chuẩn bị bảo đảm dự thầu và viết nháp cho gói hàng hoá, tư vấn. Với gói xây lắp, lập khung hồ sơ (bảng yêu cầu, dàn ý, bảng vật tư, dự thảo cam kết, soát chéo các bảng); chưa viết thuyết minh biện pháp thi công. |
| Nhà thầu | 5. Tính giá dự thầu | `tra-gia-va-doi-thu` (tham khảo; không đưa giá) |
| Nhà thầu | 6. Soát hồ sơ và nộp | Soát chéo trước khi nộp: `lam-ho-so-du-thau`; nhắc hạn: `tim-goi-thau` |
| Nhà thầu | 7. Sau mở thầu | Làm rõ, đối chiếu tài liệu, thương thảo: `sau-nop-thau`; theo dõi kết quả: `tim-goi-thau` |
| Nhà thầu | 8. Kết quả, ký hợp đồng | `sau-nop-thau` |
| Bên mời thầu | 1. Quy trình nội bộ | `viec-ben-moi-thau` |
| Bên mời thầu | 2. Lập giá gói thầu | `viec-ben-moi-thau` (gói mua sắm hàng hoá); tra giá trúng: `tra-gia-va-doi-thu` |
| Bên mời thầu | 3. Lập kế hoạch lựa chọn nhà thầu | `viec-ben-moi-thau`; tham khảo kế hoạch đã đăng: `tim-goi-thau` |
| Bên mời thầu | 4. Soạn hồ sơ mời thầu | `viec-ben-moi-thau` (trên mẫu của đơn vị) |
| Bên mời thầu | 5. Soát, thẩm định, phê duyệt hồ sơ mời thầu | Soát bản nháp tìm chỗ mâu thuẫn và tham chiếu thiếu, đối chiếu tiêu chí với điều khoản và soát bảy dấu hiệu cần xem lại: `ra-soat-ho-so-moi-thau`. Thẩm định, phê duyệt: chưa có |
| Bên mời thầu | 6. Phát hành, trả lời làm rõ | Dự thảo trả lời làm rõ: `viec-ben-moi-thau`. Phát hành: chưa có |
| Bên mời thầu | 7. Đánh giá hồ sơ dự thầu | Checklist để tổ chuyên gia tự chấm: `viec-ben-moi-thau`. Bộ skill không chấm |
| Bên mời thầu | 8. Thương thảo, kết quả, hợp đồng | `viec-ben-moi-thau` |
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

Sau khi cài, mở `/mcp`, chọn máy chủ `dauthau`, đăng nhập DauThau.bid và bấm **Cho phép**. Plugin gồm tám skill và khai báo sẵn máy chủ MCP, không cần cấu hình thêm.

### Cập nhật lên bản mới

Chạy hai lệnh sau trong terminal, rồi khởi động lại Claude Code:

```bash
claude plugin marketplace update dauthau-bid
claude plugin update dauthau@dauthau-bid
```

## Dùng với Claude.ai và Claude Desktop

1. Mở **Settings → Connectors**, tìm DauThau.bid trong danh bạ connector, hoặc thêm **Custom connector** với URL `https://dauthau.bid/mcp`.
2. Bấm **Connect**, đăng nhập DauThau.bid và bấm **Cho phép**.
3. Bật connector DauThau.bid trong cuộc trò chuyện rồi đặt câu hỏi.

Chỉ cần kết nối là dùng được: máy chủ MCP tự gửi hướng dẫn phù hợp qua công cụ `huong_dan`. Nếu chỉ kết nối MCP, bạn không cần làm gì khi bộ skill đổi.

Nếu muốn nạp skill trực tiếp vào Claude, tải kho mã về và chạy lệnh sau để tạo tám tệp ZIP trong `dist/`:

```bash
bash scripts/zip-skills.sh
```

Trong **Settings → Skills**, xoá các skill cũ nếu bạn đã tự tải lên trước đó. Sau đó tải lên từng tệp trong tám tệp ZIP mới.

## Tên cũ và skill dùng thay

Qua hai bản 0.8 và 0.9, các skill làm những việc liên quan được gom lại theo bảng dưới đây. Lệnh gọi trực tiếp bằng tên cũ không còn dùng được; bạn cứ hỏi bằng lời thường để Claude chọn skill phù hợp.

| Tên cũ | Skill dùng thay |
|---|---|
| `san-goi-thau` | `tim-goi-thau` |
| `ke-hoach-lua-chon-nha-thau` | `tim-goi-thau` |
| `theo-doi-goi-thau` | `tim-goi-thau` |
| `gia-trung-thau` | `tra-gia-va-doi-thu` |
| `chien-luoc-gia` | `tra-gia-va-doi-thu` |
| `ho-so-ben-moi-thau` | `tra-gia-va-doi-thu` |
| `nen-du-thau` | `co-nen-du-thau` |
| `kiem-tra-tu-cach-nang-luc` | `co-nen-du-thau` |
| `nganh-xay-dung` | `tim-goi-thau` (tìm gói), `co-nen-du-thau` (năng lực), `ra-soat-ho-so-moi-thau` (khối lượng, dự toán, bản vẽ), `tra-gia-va-doi-thu` (cạnh tranh, lý do bị loại) |
| `nganh-tu-van-xay-dung` | `tim-goi-thau` (tìm gói), `tra-gia-va-doi-thu` (bên mời thầu thường chọn ai), `co-nen-du-thau` (năng lực) |
| `sau-mo-thau` | `sau-nop-thau` |
| `ket-qua-va-hop-dong` | `sau-nop-thau` (cả hai phía) hoặc `viec-ben-moi-thau` (bên mời thầu) |
| `lap-ke-hoach-lua-chon-nha-thau` | `viec-ben-moi-thau` |
| `lap-gia-goi-thau` | `viec-ben-moi-thau` |
| `soan-ho-so-moi-thau` | `viec-ben-moi-thau` |
| `checklist-to-chuyen-gia` | `viec-ben-moi-thau` |
| `quy-trinh-theo-quy-che` | `viec-ben-moi-thau` |
| `quy-trinh-dau-thau` | `tra-cuu-phap-ly` |
| `chuan-bi-ho-so-du-thau` | `lam-ho-so-du-thau` (lập danh mục, phân công, đặt hạn) |
| `viet-ho-so-du-thau` | `lam-ho-so-du-thau` (viết nháp, lập khung gói xây lắp; chưa viết thuyết minh biện pháp thi công) |
| `soat-cheo-ho-so-du-thau` | `lam-ho-so-du-thau` (soát chéo trước khi nộp) |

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

## Chạy thử với hồ sơ mẫu

Thư mục [`ho-so-mau/`](ho-so-mau/) có hồ sơ của một gói xây lắp nhỏ: hồ sơ mời thầu rút gọn, văn bản sửa đổi, hồ sơ năng lực và dự thảo thư bảo lãnh dự thầu. Tên, số tiền và ngày tháng đều là giả định, không phải quy định pháp luật. Trong hồ sơ có vài lỗi cài sẵn để bạn xem Claude bắt được lỗi nào.

1. Tải bốn tệp có số ở đầu tên và đính kèm vào cuộc trò chuyện. Chưa đính kèm `dap-an.md`.
2. Gõ một trong hai câu dưới đây. Câu hỏi đặt sẵn ngày vì hồ sơ mẫu dùng các mốc trong tháng 01/2027.

   ```text
   Coi hôm nay là 11/01/2027. Chúng tôi sắp nộp thầu. Soát chéo giúp bộ hồ sơ này với hồ sơ mời thầu, có chỗ nào lệch, thiếu hoặc hết hạn không?
   ```

   ```text
   Coi hôm nay là 11/01/2027. Đối chiếu giúp năng lực tài chính, hợp đồng tương tự, nhân sự và thiết bị của công ty với hồ sơ mời thầu, từng tiêu chí một.
   ```

3. So câu trả lời với [đáp án](ho-so-mau/dap-an.md).

Kết quả mong đợi:

| Câu hỏi | Claude cần chỉ ra |
|---|---|
| Soát chéo | Thời điểm đóng thầu đã sửa đổi. Thư bảo lãnh thiếu hiệu lực so với mốc mới, sai tên gói thầu, kèm bản nháp đề nghị ngân hàng sửa. Chứng chỉ của chỉ huy trưởng hết hạn trước đóng thầu. Thiếu một máy đầm dùi, chưa có hợp đồng thuê máy đầm cóc. |
| Đối chiếu năng lực | Mỗi tiêu chí là đạt, không đạt hoặc cần bổ sung. Doanh thu bình quân đạt nhưng sát ngưỡng. Mỗi tiêu chí không đạt có vài hướng khắc phục để bạn chọn. |

Câu chữ mỗi lần chạy có thể khác. Claude sót lỗi nào thì hỏi tiếp về đúng mục đó.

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
Không. Khi hỏi quy định, skill `tra-cuu-phap-ly` chỉ trích nguyên văn điều khoản từ kho văn bản pháp luật đấu thầu đã duyệt của DauThau.bid kèm link, nói rõ khi kho chưa có nội dung, và khuyên hỏi luật sư với kiến nghị, tranh chấp; đó là thông tin tham khảo, không phải tư vấn pháp lý. Các skill còn lại tổng hợp dữ liệu công khai kèm liên kết nguồn. Không skill nào kết luận nhà thầu đủ điều kiện dự thầu, kết luận một quy chế hay hồ sơ là vi phạm, chấm hồ sơ dự thầu hay đưa ra giá dự thầu. Skill không kết luận hồ sơ mời thầu đúng hay sai quy định, không kết luận nên dự thầu hay không. Với bên mời thầu, `viec-ben-moi-thau` lập bảng giá trúng thầu của hàng hoá tương tự làm căn cứ tham khảo; giá gói thầu do chủ đầu tư quyết định.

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

## Giấy phép

Nội dung repo này phát hành theo [giấy phép MIT](LICENSE), © 2026 DauThau.bid. Dữ liệu và dịch vụ DauThau.bid được dùng theo [điều khoản sử dụng của DauThau.bid](https://dauthau.bid/dieu-khoan-su-dung).

## English summary

Vietnamese public procurement skills for Claude. This Claude Code plugin has eight skills: finding and tracking tenders, researching winning prices and competition, comparing bidder capacity with tender requirements, reviewing tender documents, preparing and cross-checking bids, handling post-submission tasks, helping procuring entities with their workflow, and looking up procurement rules. The bid preparation skill drafts goods and consulting bids and outlines construction bids, but does not write construction method statements. The skills do not decide whether you should bid, determine eligibility, or suggest a bid price. The legal lookup skill can also guide you to the right skill for each step. Data comes from Vietnam's National E-Procurement System (muasamcong.mof.gov.vn) through the [DauThau.bid procurement data](https://dauthau.bid) MCP server at `https://dauthau.bid/mcp` (OAuth sign-in with a DauThau.bid account). The skills and their answers are in Vietnamese. Released under the MIT License.

Install in Claude Code:

```text
/plugin marketplace add dauthau-bid/dauthau-skills
/plugin install dauthau@dauthau-bid
```
