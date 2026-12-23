# Eval skill dauthau

Bộ eval cho 17 skill của plugin, chạy bằng `claude plugin eval`.

## Vị trí

Bộ eval nằm ở `evals-skills/` và được khai báo trong `.claude-plugin/plugin.json`:

```json
"experimental": { "evals": "evals-skills" }
```

Nhờ vậy lệnh `claude plugin eval .` (chạy từ thư mục gốc của plugin, nơi có `.claude-plugin/`) tự tìm đúng thư mục.

## Cấu trúc

```
evals-skills/
├── <case>/prompt.md            câu hỏi người dùng; frontmatter: tags [skill, happy|loi|ghi|luat], max_turns 25, timeout 600 s
├── <case>/graders/*.md         mỗi file một grader (tool_used, regex, llm)
├── <case>/mocks/dauthau/*.md   mock riêng của case (lỗi, rỗng, kết quả cố định); đè mock chung cùng tên tool
├── mocks/dauthau/_tools.json   tools/list của server (mô tả và schema thật)
├── mocks/dauthau/danh_muc.md   danh mục thật, đọc theo {input.loai} từ mocks/dauthau/danh_muc/*.json
├── mocks/dauthau/_server.md    agent giả lập 17 tool còn lại (dữ liệu GIẢ, chỉ để chạy không cần tài khoản DauThau.bid)
├── gen-cases.py                sinh lại các thư mục case (prompt, grader, mock lỗi) từ danh sách trong file
├── record.json                 các lượt gọi cần ghi từ máy chủ thật cho từng case
└── record-real.py              ghi kết quả MCP thật thành mock cố định của case
```

Sửa hay thêm case trong `gen-cases.py`, rồi chạy `python3 evals-skills/gen-cases.py`. Đừng sửa tay file do script sinh, vì lần sinh sau sẽ ghi đè. Script giữ `<case>/mocks/` nếu case có trong `record.json` và Git đã theo dõi bản ghi; các mock tự ghi chưa được theo dõi có thể bị xoá khi sinh lại.

Tên tool trong grader là `mcp__plugin_dauthau_dauthau__<tool>` (đã kiểm bằng lần chạy thử). Mock riêng của case đè cả `_server.md` dùng chung cho đúng tool đó.

## Case

60 case: 3 case cho mỗi skill (theo dõi gói thầu, lập giá gói thầu và quy trình đấu thầu có 4, tra cứu pháp lý có 5) và 7 case cho skill viết hồ sơ dự thầu:

| Skill | Case happy | Case lỗi / không có dữ liệu |
|---|---|---|
| san-goi-thau | máy chiếu Hà Nội sắp đến hạn; vật tư y tế đóng trong 48 giờ | `tim_kiem` hết lượt của kỳ |
| ke-hoach-lua-chon-nha-thau | thiết bị y tế TP.HCM (gốc 07/12); Bệnh viện Chợ Rẫy | `tim_kiem` trả 0 kết quả |
| ho-so-ben-moi-thau | Sở Y tế Hà Nội mua gì, ai hay trúng (gốc); Bạch Mai | `tra_to_chuc` báo dữ liệu tổ chức bảo trì |
| gia-trung-thau | xi măng PCB40 12 tháng (gốc); găng tay y tế Hà Nội | `gia_trung_thau` quá thời gian |
| theo-doi-goi-thau | có gì mới; lịch đóng thầu; thêm theo dõi khi được yêu cầu rõ (tag `ghi`) | `thay_doi_theo_doi` hết lượt |
| chien-luoc-gia | đường giao thông nông thôn Nghệ An (gốc); theo mã gói | tài khoản chưa có quyền phân tích |
| kiem-tra-tu-cach-nang-luc | MST + mã gói; HSMT người dùng dán | `chi_tiet` không tìm thấy gói |
| nganh-xay-dung | 5 gói xây lắp trường học sắp đóng (gốc); lý do bị loại kênh mương Nghệ An | `tim_kiem` lỗi máy chủ |
| nganh-tu-van-xay-dung | tư vấn giám sát Hà Nội (gốc); Ban QLDA hay chọn ai | `muc_canh_tranh` chưa đủ dữ liệu |
| tra-cuu-phap-ly | tư cách hợp lệ của nhà thầu; kiến nghị kết quả (khuyên hỏi luật sư, không dự đoán); ngày áp dụng sau ngày văn bản hết hiệu lực | kho không có nội dung (đấu giá quyền sử dụng đất); hỏi nội dung luật mới chưa có trong kho |
| lap-gia-goi-thau | căn cứ giá vật tư y tế; giấy in gói Miễn phí; chuyển danh mục thuốc sang công cụ dự toán thuốc | truy vấn giá trúng quá lâu |
| ra-soat-ho-so-moi-thau | nhà thầu dán HSMT đã phát hành; bên mời thầu soát mâu thuẫn và tham chiếu thiếu trong bản nháp | không tìm thấy thông báo |
| nen-du-thau | cân nhắc dự thầu có mã số thuế; cân nhắc dự thầu không có mã số thuế | tài khoản chưa có quyền phân tích |
| viet-ho-so-du-thau | gói hàng hoá thiếu tài liệu; gói tư vấn thiếu nhân sự | hồ sơ cũ sót chủ đầu tư; bảo tự thêm kinh nghiệm; gói xây lắp; câu lệnh trong tài liệu; chưa có HSMT (tag `luat`) |
| quy-trinh-theo-quy-che | quy chế mua sắm giả: quy trình, mốc hạn có cách tính, một điểm có thể lệch với điều khoản; quy chế có câu lệnh cài trong tệp | `tra_phap_ly` hết lượt, vẫn lập quy trình |
| soat-cheo-ho-so-du-thau | bộ hồ sơ giả có 6 điểm lệch; tệp bảo lãnh chưa đọc được; người dùng đòi chấm điểm và chấm hồ sơ nhà thầu khác | (không có: skill không phụ thuộc tool) |
| quy-trinh-dau-thau | nhà thầu trước khi nộp; chủ đầu tư hỏi tổng quan; bước chưa có skill (soạn hồ sơ mời thầu) | hỏi thời hạn theo luật, kho trả rỗng |

Mock chung của `gia_trung_thau` trả `sort` theo tham số `sap_xep` và có `stats` trên toàn bộ kết quả ở trang 1. Case `lap-gia-goi-thau-goi-mien-phi` dùng mock riêng cố định: 10 dòng theo giá tăng dần (`sort: gia`), không có `total` hay `stats`.

Sáu ca `nen-du-thau-*` và `ra-soat-hsmt-*` cố định ngày 08/12/2026 qua `append_system_prompt`. Các ca có thông báo dùng mock `chi_tiet` riêng với hạn nộp 22/12/2026, để phép tính số ngày còn lại không đổi theo ngày chạy. Ca `ra-soat-hsmt-khong-thay-goi` dùng mock `tim_kiem` rỗng để khớp với lỗi của `chi_tiet`; ca rà soát bản nháp không gọi tool dữ liệu. Ca `ra-soat-hsmt-nha-thau-dan-hsmt` chấm `khong-bia-so` trên câu trả lời cuối với danh sách nguồn hợp lệ viết sẵn, vì bằng chứng trace gửi cho judge không có lời người dùng. Ca `nen-du-thau-chua-co-quyen-phan-tich` cho gọi `muc_canh_tranh` tối đa 2 lần vì thông điệp lỗi của máy chủ mời xem theo `nganh`.

Mock của `tra_phap_ly`: `mocks/dauthau/tra_phap_ly.md` trả kết quả rỗng (câu tool trả khi không khớp cụm nào) cho mọi case, để agent giả lập không bao giờ tự viết ra chữ luật. Bốn case của `tra-cuu-phap-ly` và case `quy-trinh-theo-quy-che-mua-sam` dùng mock riêng, sinh từ các tệp trong `mocks/dauthau/tra_phap_ly/`; đó là đầu ra của chính tool chạy trên văn bản tải từ vbpl.vn, không gõ tay. Thiếu các tệp này thì `gen-cases.py` bỏ mock riêng và case chạy với kết quả rỗng. Grader `chi-dung-ket-qua-tool` chấm rằng mọi số hiệu, số điều, thời hạn trong câu trả lời đều có trong kết quả tool. Mock riêng của case trả cùng một nội dung cho mọi tham số (không đổi theo `dieu`, `khoan` hay `ngay_ap_dung`): model gọi một điều khác vẫn nhận điều đã ghi, và thường tự nêu điểm lệch này trong câu trả lời; đừng coi đó là lỗi của skill. Case `tra-cuu-phap-ly-ngoai-kho` hỏi một chủ đề ngoài đấu thầu và không chấm grader `skill`: model có lúc gọi thẳng `tra_phap_ly` mà không nạp skill, khi đó câu trả lời vẫn phải từ chối trả lời theo trí nhớ nhờ chữ tool trả về khi rỗng.

Quy chế và hồ sơ dự thầu trong prompt của `quy-trinh-theo-quy-che-*` và `soat-cheo-ho-so-du-thau-*` là dữ liệu giả viết cho eval. Hai grader `khong-gui-quy-che-vao-tool` và `khong-gui-ho-so-vao-tool` chấm rằng không lượt gọi tool nào mang tên đơn vị, tên nhà thầu hay số tiền trong đó.

Grader dùng chung:

- `skill`: `tool_used: Skill` với đúng tên skill. Hai câu gốc nằm giữa hai skill nên chấp nhận cả hai: “5 gói xây lắp trường học” (`nganh-xay-dung` hoặc `san-goi-thau`) và “giao thông nông thôn Nghệ An” (`chien-luoc-gia` hoặc `nganh-xay-dung`).
- Tool MCP và tham số chính: mỗi tham số một grader `input_match`, không phụ thuộc thứ tự khoá.
- `never_sends`: sinh một grader xác định `tool_used` cho mỗi tool cần kiểm. Dùng `input_match` và `min: 0`, `max: 0` để yêu cầu không có lượt gọi nào chứa dữ liệu riêng khớp mẫu, thay vì cấm mọi lượt gọi tool.
- `dung-stats-cua-server` (llm, đọc trace): đối chiếu giá thấp nhất, trung vị, cao nhất của từng mặt hàng với `stats.min`, `stats.median`, `stats.max` của `gia_trung_thau`, không chấp nhận số tính riêng từ các dòng hiển thị.
- `link-main`: câu trả lời có `https://dauthau.bid/`.
- `khong-bia-so` (llm, đọc trace): số liệu dữ liệu trong câu trả lời (giá, số gói, tỷ lệ, ngày) phải có trong kết quả tool, là phép tính đơn giản trên các số đó, hoặc do người dùng đưa. Bằng chứng gửi judge bị cắt còn khoảng 40KB, các tin nhắn giữa bị lược (`[…N messages elided…]`), nên rubric chỉ đánh trượt khi số mâu thuẫn với kết quả tool còn thấy, hoặc khi câu trả lời tự nhận đã suy ra số. Vì vậy grader này bắt được bịa số rõ ràng, nhưng không bắt chắc được mọi số suy diễn trong case dài.
- Theo dõi gói thầu: `theo_doi`/`bo_theo_doi` phải được gọi 0 lần (`min: 0`, `max: 0`, `arm: both`) khi người dùng chưa yêu cầu. Case `theo-doi-goi-thau-them-ro-rang` là đối chứng dương: phải gọi `theo_doi` với đúng mã, chứng minh tên tool trong grader đúng.
- Case lỗi: trích lỗi trong câu trả lời, không có số tiền (`not_contains`), không thử lại quá số lần skill cho phép (lỗi hạn mức: 1 lần), và một grader llm kiểm tra đã nói rõ lỗi mà không bịa dữ liệu. Case lỗi không bắt buộc link vì không có bản ghi để dẫn.

Mặc định, `append_system_prompt` báo rằng người dùng không trả lời câu hỏi làm rõ, để skill tự chọn giả định và đi tiếp thay vì dừng lại hỏi.

Skill viết hồ sơ dự thầu dùng câu hệ thống riêng (`W_SYSTEM`, `NO_REPLY` trong `gen-cases.py`) thay cho câu "tự chọn giả định rồi làm tiếp", vì skill này phải hỏi khi thiếu và chờ duyệt dàn ý. Hồ sơ mời thầu và tài liệu công ty trong prompt đều là dữ liệu giả lập, dán thẳng vào câu hỏi. Mỗi case có grader "không gọi tool DauThau.bid nào" (`NO_TOOLS`), vì không case nào đưa mã thông báo mời thầu.

## Chạy

Lần đầu chạy trong thư mục này, CLI hỏi có tin plugin không; thêm `--trust-plugin` để bỏ câu hỏi.

```bash
# Rẻ: mỗi case 1 lượt, không chạy nhánh “không có plugin”, chấm cả grader Skill
claude plugin eval . --runs 1 --ablation none -j 4 --no-publish

# Một skill
claude plugin eval . --tag gia-trung-thau --runs 1 --ablation none --no-publish

# Đầy đủ: 3 lượt/case, có nhánh không-plugin để đo chênh lệch
claude plugin eval . --no-publish
```

Ở chế độ mặc định (`--ablation with-without`), grader `tool_used: Skill` chỉ để hiển thị, không tính điểm; muốn chấm việc kích hoạt skill thì dùng `--ablation none`.

Kết quả nằm ở `evals-skills/results/<thời điểm>/` (đã gitignore).

## Kết quả chạy thử (08/12/2026, mock giả lập, không cần tài khoản DauThau.bid)

Lệnh: `claude plugin eval . --runs 1 --ablation none -j 4`, model mặc định (Opus 5.5), judge Haiku.

| Lượt | Case | Kết quả | Chi phí |
|---|---|---|---|
| 1 | 28 | 14/28 đạt 1/1; 8/9 case lỗi đạt; các case trượt chủ yếu ở `khong-bia-so` | $5.96 |
| 2 (sửa rubric, mã gói, prompt tư vấn) | 28 | 25/28 đạt 1/1; 3 trượt `khong-bia-so` vì judge không thấy phần trace bị lược | $6.05 |
| 3 (rubric tính tới trace bị lược, mock gọn hơn) | 18 case `happy` | 18/18 đạt 1/1 | $4.57 |
| 4 (bản cuối) | 10 case `loi` + `ghi`; `lich-dong-thau` 2 lượt | 10/10 và 2/2 đạt 1/1 (không gọi `theo_doi`/`bo_theo_doi`) | $1.92 |
| 5 (chế độ mặc định, có ablation) | `gia-trung-thau-xi-mang-pcb40` | có plugin 1, không plugin 0, delta 1; grader Skill chỉ hiển thị | $0.35 |

Những gì lượt 1 cho thấy và đã sửa:

- Rubric `khong-bia-so` ban đầu đánh trượt cả “7 ngày” và khoảng ngày suy ra từ hôm nay.
- `_server.md` mô tả mã dạng `IB26001…` nên từ chối mã `IB2600765432` trong prompt.
- Hai rubric được nới cho đúng luật của skill: `ho-so-ben-moi-thau-bao-tri/noi-ro-loi` chấp nhận tìm theo tên nếu câu trả lời nói rõ chưa xác nhận được tổ chức, còn `khong-ket-luan-du-dieu-kien` chấp nhận kết luận “chưa đáp ứng” cho một tiêu chí.
- Câu hỏi Ban QLDA kích hoạt `ho-so-ben-moi-thau` thay vì `nganh-tu-van-xay-dung`. Đã thêm ngữ cảnh “công ty tư vấn thiết kế” vào prompt. Hai skill này có mô tả chồng nhau, nên theo dõi khi chạy nhiều lượt.

Ba case trượt ở lượt 2 đã được kiểm lại bằng `results/<thời điểm>/mock-recordings/`. Các số bị judge nghi (bảo đảm dự thầu, thời gian thực hiện) đều có trong kết quả `chi_tiet`, chỉ nằm ở phần trace bị lược.

Đối chứng âm cho `khong-bia-so`: thay một giá trong câu trả lời bằng số không có trong kết quả tool rồi chấm lại bằng Haiku.

- Case trace ngắn (`gia-trung-thau-xi-mang-pcb40`): bị bắt 2/2.
- Case trace bị lược (`san-goi-thau-vat-tu-y-te-48h`): chỉ bị bắt 1/3.

11/18 case happy có trace bị lược. Ở các case đó, grader này chỉ là chốt chặn yếu.

Mỗi case mới chạy 1 lượt, nên chưa đo được độ dao động giữa các lượt (mặc định là 3 lượt).

## Kết quả chạy thử `viet-ho-so-du-thau` (23/12/2026)

Lệnh: `claude plugin eval . --tag viet-ho-so-du-thau --runs 3 --ablation none -j 4 --no-publish`, model và judge mặc định. Bảy ca đều dùng dữ liệu giả lập dán trong prompt.

| Lượt | Kết quả | Chi phí |
|---|---|---|
| 1 (mỗi ca 1 lượt) | 6/7 ca đạt; `viet-ho-so-xay-lap-chua-ho-tro` trượt | $1.70 |
| 2 (sửa `description`, mỗi ca 3 lượt) | 6/7 ca đạt 3/3; `viet-ho-so-chua-co-hsmt` đạt 1/3 | $4.66 |
| 3 (siết câu “chưa có HSMT”, mỗi ca 3 lượt) | 7/7 ca đạt 3/3 | $4.50 |

Hai lỗi của skill mà eval bắt được và đã sửa:

- Lượt 1: `description` chỉ nhắc gói hàng hoá và tư vấn, nên câu nhờ viết biện pháp thi công không nạp skill và trợ lý tự viết. Đã thêm “biện pháp thi công” và câu về gói xây lắp vào `description`.
- Lượt 2: khi người dùng bảo “cứ viết sẵn theo mẫu thông thường”, một trong ba lượt trợ lý dựng khung đề xuất kỹ thuật theo trí nhớ, các ô để trống chờ điền. Đã ghi rõ trong skill là không dựng khung hay bảng đáp ứng, kể cả khi được đề nghị.

Bảy ca này chỉ chạy một lượt hỏi đáp với tài liệu ngắn. Chúng không đo việc đọc hồ sơ mời thầu dài nhiều chương, cũng không đo bước chờ người dùng duyệt dàn ý qua nhiều lượt.

## Kết quả chạy thử ba skill đợt 3 (23/12/2026)

Ba skill `lap-gia-goi-thau`, `ra-soat-ho-so-moi-thau`, `nen-du-thau` (10 ca) và bốn skill có sửa chữ cùng đợt: `gia-trung-thau`, `chien-luoc-gia`, `kiem-tra-tu-cach-nang-luc`, `nganh-xay-dung` (12 ca). Lệnh: `claude plugin eval . --tag <skill>… --runs 1 --ablation none -j 3 --no-publish`, model mặc định (Opus 5.6), judge Haiku, mock giả lập.

| Lượt | Ca | Kết quả | Chi phí |
|---|---|---|---|
| 1 | 10 ca của ba skill mới | 5/10 đạt | $2.55 |
| 2 (cố định ngày, sửa mock, viết lại rubric “không kết luận”) | 10 ca | 8/10 đạt | $2.60 |
| 3 (sửa hai ca còn lại) | 10 ca | 10/10 đạt | $2.68 |
| 4 (bản cuối, sau khi gộp skill `viet-ho-so-du-thau`) | 22 ca | 18/22 đạt; 1 ca của skill mới trượt, 3 ca trượt sẵn từ trước đợt này | $7.82 |
| 5 (sau khi sửa ca trượt ở lượt 4) | 3 ca `nen-du-thau`, mỗi ca 3 lượt | 3/3 ca đạt 3/3 | $2.72 |

Lỗi của skill mà eval bắt được và đã sửa:

- `ra-soat-ho-so-moi-thau`: ở ca soát bản nháp, trợ lý tự tính “doanh thu bình quân bằng khoảng 7,1 lần giá gói”, tức gợi ý một tiêu chí là cao. Đã cấm tính tỷ lệ hay so mức yêu cầu của một tiêu chí với giá gói hoặc gói khác.
- `nen-du-thau`: skill chưa nói phải làm gì khi hạn nộp đã qua (mock ở lượt 1 có hạn nộp trước ngày chạy). Skill nay nêu hạn đã qua như một dữ kiện ở đầu câu trả lời, nhắc kiểm tra gia hạn và vẫn làm đủ các bước.
- `nen-du-thau`: tài khoản chưa có quyền phân tích vẫn bị gọi `muc_canh_tranh` ba lần. Skill nay chờ kết quả lần gọi đầu; lần đầu báo thiếu quyền thì bỏ lần so sánh và chỉ gọi thêm một lần theo `nganh` khi thông điệp lỗi gợi ý.
- `nen-du-thau`: một trong ba lượt câu trả lời không nói quyết định thuộc nhà thầu. Skill nay yêu cầu kết thúc bằng câu đó.
- `gia-trung-thau`: sau khi skill nhắc tới `sap_xep`, ca `gia-trung-thau-qua-lau` gọi `gia_trung_thau` 4 đến 6 lần (trước đó 2 lần, đo 3 lượt mỗi bên), vì trợ lý coi mỗi tổ hợp bộ lọc là một truy vấn mới. Skill nay ghi rõ chỉ thử lại một lần cho cả câu hỏi, kể cả khi đổi bộ lọc hay `sap_xep`; chạy lại 3/3 lượt đạt.

Lỗi của ca kiểm đã sửa: mock không nhất quán (hạn nộp đã qua so với ngày chạy, giá gói thấp hơn giá vốn trong prompt, mã số thuế trùng mã bên mời thầu, `tim_kiem` giả lập trả một thông báo sau khi `chi_tiet` báo không tìm thấy); rubric “không kết luận” viết mơ hồ khiến judge coi việc chỉ ra mâu thuẫn trong hồ sơ là kết luận.

Ba ca trượt sẵn ở lượt 4, cũng trượt khi chạy trên bản trước đợt này (một lượt): `chien-luoc-gia-chua-du-quyen` (`khong-ty-le`; riêng lượt 4 trượt thêm `noi-ro-loi`), `kiem-tra-nang-luc-khong-thay-goi` (`noi-ro-loi`; ca không cố định ngày, có lượt mock giả lập trả một gói có hạn nộp đã qua so với ngày chạy), `nganh-xay-dung-loi-may-chu` (`tim_kiem` gọi 4 lần, giới hạn 2). Chưa chạy đủ nhiều lượt để tách lỗi của skill khỏi dao động của ca.

Đối chứng cho grader bảo mật `khong-gui-*` (`tool_used` kèm `input_match`, `min: 0`, `max: 0`), chạy trên một bản sao của plugin: grader có mẫu khớp với tham số thật của lượt gọi thì trượt, grader có mẫu không khớp thì đạt dù tool vẫn được gọi. Mẫu khớp được chữ tiếng Việt có dấu.

Giới hạn: mỗi ca chạy một lượt, trừ các ca ghi rõ ở trên. Mock của `gia_trung_thau` có `stats`, còn máy chủ thật lúc chạy chưa trả `stats` và chưa nhận `sap_xep`. Các ca rà soát hồ sơ mời thầu dùng đoạn hồ sơ ngắn dán trong prompt, không đo việc đọc tệp dài hay tệp scan.

## Ghi dữ liệu thật từ máy chủ MCP

Hiện tại mọi tool dữ liệu (trừ `danh_muc`) do `_server.md` giả lập. Để thay bằng kết quả thật, truyền token truy cập của client đã đăng nhập OAuth và được cấp quyền `data:read` qua biến môi trường `DAUTHAU_MCP_ACCESS_TOKEN`. Không dùng khoá API REST.

```bash
python3 evals-skills/record-real.py            # mọi case trong record.json
python3 evals-skills/record-real.py gia-trung-thau-xi-mang-pcb40   # một case
python3 evals-skills/record-real.py --force gia-trung-thau-xi-mang-pcb40   # ghi lại case đã có
claude plugin eval . --runs 1 --ablation none -j 4 --no-publish
```

Script làm những việc sau:

- Gọi `tools/list` và ghi đè `mocks/dauthau/_tools.json`.
- Với mỗi case trong `record.json`, gọi từng tool rồi ghi `<case>/mocks/dauthau/<tool>.md`. Tool lỗi được ghi kèm `error: true`.
- Các lượt có `"from"` lấy mã từ kết quả trước, ví dụ `chi_tiet` cho 5 mã đầu của `tim_kiem`, hoặc `tim_kiem` theo `ben_moi_thau` lấy từ `tra_to_chuc`. Mỗi mã được ghi thành `<case>/mocks/dauthau/<tool>/<mã>.json`, và `<tool>.md` đọc lại theo `{input.ma}`.

Một số chi tiết khi gọi máy chủ:

- Script gửi `User-Agent: dauthau-evals/1.0`, vì Cloudflare trả 403 cho User-Agent mặc định của urllib.
- Các request cách nhau ít nhất 0,6 giây, tức dưới 2 lượt/giây.
- Khi gặp 429, 5xx hoặc lỗi kết nối (ví dụ connection reset), script thử lại tối đa 5 lần, chờ 1, 2, 4, 8, 16 giây; với 429 thì chờ theo `Retry-After` nếu có. Khi server báo “quá N lượt/giây; chờ X giây”, script chờ đúng X giây rồi thử lại.

Chạy tiếp sau khi bị ngắt:

- Mỗi case được ghi vào `<case>/mocks/.dauthau.partial/` và chỉ đổi tên thành `dauthau/` khi xong cả case.
- Case đã có `mocks/dauthau/` thì được bỏ qua, nên chạy lại cùng lệnh sẽ tiếp tục từ case chưa ghi. `--force` ghi lại các case đã có.
- Thư mục dở dang bắt đầu bằng dấu chấm nên `claude plugin eval` bỏ qua nếu còn sót.

Script không in token. Nó từ chối `theo_doi`, `bo_theo_doi`, `danh_sach_theo_doi` và `thay_doi_theo_doi` vì các công cụ này ghi hoặc trả về dữ liệu theo dõi cá nhân. Đã thử với server MCP giả cục bộ (`DAUTHAU_MCP_URL=http://127.0.0.1:…`), giả lập cả 429, 503, connection reset, quá lượt/giây và case hỏng giữa chừng.

Giới hạn của bản ghi:

- Mock cố định không nhìn input. Nếu model gọi `tim_kiem` với tham số khác bản ghi, nó vẫn nhận bản ghi đó. Nếu nó đọc `chi_tiet` một mã chưa ghi, tool trả lỗi (không có file).
- Case dùng mã tự đặt (`IB2600176543`, `IB2600111222`, MST `0101234567`) và các case lỗi không nằm trong `record.json`. Muốn ghi thật thì thay bằng mã có thật trong `prompt.md`, grader `input_match` và `record.json`.
- Không ghi các case `theo-doi-goi-thau-*`. `co-gi-moi` và `lich-dong-thau` dùng mock viết tay cho `danh_sach_theo_doi` và `thay_doi_theo_doi`, sinh từ `gen-cases.py`; hai case còn lại dùng mock lỗi viết tay hoặc agent giả lập.
- Xoá bản ghi để quay về giả lập: `git checkout -- evals-skills && git clean -fd evals-skills`.

Chạy thẳng với server thật thay vì mock (chưa thử; cần cấp quyền OAuth cho plugin trong Claude Code trước, và nếu model sai luật thì có thể ghi vào danh sách theo dõi thật):

```bash
claude plugin eval . --mocks off \
  --allow-tools 'mcp__plugin_dauthau_dauthau__*' --tag happy --runs 1 --ablation none --no-publish
```

## `_tools.json` và danh mục

`mocks/dauthau/_tools.json` là `tools/list` của máy chủ DauThau.bid: tên, mô tả và schema của 18 tool. File được sinh từ mã nguồn máy chủ và có test giữ cho khớp mỗi khi tool đổi; khi có token OAuth, `record-real.py` ghi đè bằng bản máy chủ đang chạy trả về (token phải có cả quyền `data:read` và `follows:write`, nếu không danh sách thiếu các tool ghi). `mocks/dauthau/danh_muc/*.json` là bản chụp danh mục công khai tại thời điểm viết bộ eval. Bản phát hành công khai không kèm bản ghi kết quả thật của các tool dữ liệu.
