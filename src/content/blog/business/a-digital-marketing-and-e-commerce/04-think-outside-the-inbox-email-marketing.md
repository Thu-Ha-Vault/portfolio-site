---
title: 'Email marketing có thật lời $42 cho mỗi $1? Cá nhân hoá, tần suất và chỉ số đo'
type: article
tags:
  - article
  - business
  - email-marketing
  - marketing-metrics
  - personalization
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 04 - Think Outside the
  Inbox - Email Marketing.md
url: /blog/think-outside-the-inbox-email-marketing/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 4
translationUrl: /en/blog/think-outside-the-inbox-email-marketing/
translationTitle: >-
  Does Email Marketing Really Return $42 per $1? Personalization, Frequency,
  Metrics
description: >-
  Con số $42/$1 của email marketing đến từ đâu, cá nhân hoá hiệu quả đến đâu,
  open rate sau Apple MPP, cỡ mẫu A/B test và quy định opt-in ở Việt Nam.
isIndex: false
---
Con số "email marketing mang về $42 cho mỗi $1" có gốc là báo cáo *Marketer email tracker 2019* của Data & Marketing Association (DMA) ở Anh: £42,24 cho mỗi £1, là trung bình tự báo cáo của 197 marketer, không phải kết quả thử nghiệm (DMA, 2019). Thử nghiệm ngẫu nhiên cho bức tranh khiêm tốn hơn: thêm tên người nhận vào subject line nâng open rate từ 9,05% lên 10,80% (Sahni et al., 2018). Từ năm 2021, Apple Mail Privacy Protection che việc người dùng đã mở thư hay chưa, nên open rate không còn là KPI đáng tin (Apple, 2021). Bài dành cho chủ shop online và marketer đang gửi newsletter: cách đọc số liệu ngành, cách đo hiệu quả tăng thêm bằng nhóm holdout, cách tính cỡ mẫu A/B test và các quy định opt-in, opt-out ở Mỹ, EU và Việt Nam.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- "$42/$1" là £42,24/£1, trung bình tự báo cáo của 197 marketer ở Anh (1/2019), không phải hiệu quả nhân quả.
- Cá nhân hoá có tác dụng đo được nhưng nhỏ: +1,75 điểm % open rate khi thêm tên vào subject line; lộ rõ việc dùng dữ liệu cá nhân có thể phản tác dụng.
- Open rate bị Apple MPP làm nhiễu; KPI nên là click, conversion, doanh thu tăng thêm, unsubscribe và spam rate.
- Muốn biết email đáng bao nhiêu với doanh nghiệp của bạn: giữ một nhóm holdout ngẫu nhiên và tính cỡ mẫu trước khi test.

</div>

## 1. Email marketing là gì và vì sao nó dễ đo hơn ta nghĩ

Email marketing là việc doanh nghiệp gửi thư điện tử tới một danh sách người nhận (mailing list) để giới thiệu sản phẩm, giữ chân khách hàng hoặc thúc đẩy một hành động cụ thể như mua hàng, đăng ký hay quay lại website. Các dạng thường gặp gồm thư chào mừng (welcome email), bản tin định kỳ (newsletter), thư khuyến mãi (promotional email) và thư tự động kích hoạt theo hành vi (triggered email), ví dụ thư nhắc giỏ hàng bỏ dở.

Kênh này phủ hơn một nửa dân số thế giới. The Radicati Group (2021) ước tính năm 2021 có 4.147 triệu người dùng email và khoảng 319,6 tỉ email được gửi và nhận mỗi ngày. Hartemo (2016) tổng quan hệ thống 41 bài nghiên cứu về email marketing và 54 bài về "người tiêu dùng được trao quyền" (consumer empowerment) giai đoạn 1998–2014, cho thấy email đã là đối tượng nghiên cứu học thuật từ cuối thập niên 1990.

Email có một đặc điểm khiến nó khác hẳn quảng cáo hiển thị hay mạng xã hội: doanh nghiệp **kiểm soát hoàn toàn** ai nhận thư. Muốn biết một chiến dịch tạo thêm bao nhiêu doanh thu, bạn chỉ cần chia ngẫu nhiên danh sách thành nhóm nhận thư và nhóm không nhận (holdout), rồi so sánh hai nhóm. Chi phí của nhóm holdout gần bằng không. Các nghiên cứu thực nghiệm lớn về email, như 70 thử nghiệm của Sahni, Zou và Chintagunta (2017) hay thử nghiệm email nhắc sản phẩm đã xem của Goic et al. (2021), đều dựa trên cách chia ngẫu nhiên này; Kohavi et al. (2020) trình bày nó như nền tảng của thử nghiệm trực tuyến có kiểm soát. Cách đo bằng holdout này cũng là công cụ chính trong [bài về mạng xã hội và retargeting](/blog/from-likes-to-leads-interact-with-customers-online/).

Vậy mà những con số về email được trích nhiều nhất lại không đến từ thử nghiệm. Chúng đến từ khảo sát và thông cáo báo chí của các nhà cung cấp dịch vụ. Các mục dưới lần lượt xét con số ROI nổi tiếng nhất đo cái gì, cá nhân hoá hiệu quả đến đâu và các chỉ số email có đo đúng cái chúng muốn đo không. Phần sau bàn tần suất gửi, quy định pháp lý và kết thúc bằng một checklist đo lường.

## 2. "$42 cho mỗi $1" đến từ đâu?

### 2.1. Truy nguồn: một khảo sát 197 marketer ở Anh

Báo cáo *Marketer email tracker 2019* do DMA (Anh) thực hiện cùng dotdigital, một công ty cung cấp nền tảng gửi email. Trong mục "ROI and lifetime value", báo cáo viết ROI của email là "just over £42" cho mỗi bảng Anh chi ra, biểu đồ ghi £42,24 (DMA, 2019). Đơn vị là **bảng Anh**, không phải đô la.

Phương pháp được mô tả trong mục Methodology: khảo sát trực tuyến tháng 1/2019, 197 người trả lời, tối đa 30 câu hỏi; 29% làm B2B, 29% làm B2C, 42% làm cả hai. Câu hỏi về ROI yêu cầu người trả lời ước tính lợi nhuận **xấp xỉ** nhận lại cho mỗi bảng chi cho email, chọn trong các khoảng cho sẵn; con số trung bình được tính bằng cách lấy giá trị giữa của mỗi khoảng nhân với số người chọn (DMA, 2019).

Đọc kỹ chính báo cáo sẽ thấy con số này kém chắc chắn hơn vẻ ngoài. Chỉ 62% người trả lời nói họ có đo ROI (B2C 71%, B2B 48%), nên khá nhiều câu trả lời là ước đoán. Nhóm B2C báo gần £48, nhóm B2B dưới £36; "trung bình chung" che mất khoảng chênh đó. Báo cáo cũng tự nhắc đến tác động gián tiếp của email, ví dụ người tiêu dùng nói email khiến họ vào website, và gọi đây là vấn đề quy công (attribution). Nói cách khác, mỗi người trả lời có thể hiểu "return" theo một kiểu.

Khi đổi £42 thành $42 và trình bày như "ROI trung bình của email", con số mất đơn vị, mất phạm vi (một nước, một năm, một mẫu nhỏ tự chọn) và mất bản chất (ước lượng tự báo cáo theo khoảng). Cách tính trung bình từ điểm giữa khoảng còn có một điểm yếu riêng: khoảng cao nhất thường là khoảng mở (ví dụ "trên một mức nào đó"), và giá trị gán cho khoảng đó ảnh hưởng mạnh tới trung bình. Thêm nữa, báo cáo do một công ty bán nền tảng email đồng thực hiện; điều này không làm số liệu sai, nhưng là bối cảnh bạn nên biết khi trích.

Nếu vẫn cần trích con số này, bạn có thể viết: "Trong khảo sát của DMA năm 2019, 197 marketer ở Anh ước tính email mang về trung bình khoảng £42 cho mỗi £1 chi ra; chỉ 62% trong số họ nói có đo ROI." Câu này dài hơn "$42 cho mỗi $1". Đổi lại, người đọc biết họ đang nhìn vào loại bằng chứng nào.

### 2.2. Doanh thu được quy cho email khác doanh thu tăng thêm

Doanh thu mà nền tảng email báo cáo thường là doanh thu **được quy cho** email (attributed revenue): người nhận bấm link rồi mua trong một khoảng thời gian nhất định. Câu hỏi kinh doanh thật là doanh thu **tăng thêm** (incremental revenue): nếu không gửi thư, số đơn đó có xảy ra không?

Người nhận email phần lớn là khách cũ, vốn có xác suất mua cao hơn người ngoài danh sách. So sánh "người mở email" với "người không mở" là so sánh hai nhóm khác nhau từ trước khi có email, một dạng thiên lệch chọn mẫu (selection bias) được bàn kỹ trong [Causal Inference](/blog/causal-inference/). Ví dụ: một khách hàng trung thành vẫn định mua cà phê vào thứ Sáu; thứ Năm họ nhận newsletter, bấm link rồi mua. Báo cáo của nền tảng email ghi đơn hàng này cho email, dù nó đằng nào cũng xảy ra. Hồi quy có thêm biến kiểm soát giúp giảm thiên lệch nhưng không loại bỏ được các khác biệt không đo được, như trình bày trong [thống kê và hồi quy](/blog/statistic-and-regression/); chia ngẫu nhiên thì làm được.

Ngay cả thử nghiệm ngẫu nhiên cũng khó đo chính xác lợi nhuận quảng cáo. Lewis và Rao (2015) phân tích 25 field experiment lớn với các nhà bán lẻ và công ty môi giới ở Mỹ, tổng chi quảng cáo số khoảng $2,8 triệu. Khoảng tin cậy trung vị của ROI rộng hơn 100 điểm phần trăm, vì doanh số từng người biến động rất mạnh (hệ số biến thiên khoảng 10); muốn đo chính xác có thể cần hơn 10 triệu person-week. Nếu thử nghiệm lớn còn nhiễu như vậy, một ước lượng tự báo cáo theo khoảng không thể cho biết email tạo thêm bao nhiêu lợi nhuận.

Ở chiều ngược lại, Sahni et al. (2017) cho thấy cách đếm doanh thu cũng có thể **bỏ sót**. Trong 70 thử nghiệm ngẫu nhiên với email giảm giá trên một nền tảng bán lại vé trực tuyến, chi tiêu trung bình của nhóm nhận thư tăng $3,03 (37,2%) trong thời gian khuyến mãi; 90% phần tăng không đến từ việc dùng mã giảm giá; chi tiêu còn tăng thêm $1,55 trong tuần sau khi mã hết hạn. Đếm doanh thu qua mã coupon sẽ bỏ sót phần lớn hiệu quả, còn quy toàn bộ doanh thu của người nhận cho email sẽ phóng đại. Muốn có con số đúng, bạn phải so với nhóm holdout.

### 2.3. Ba cách tính "ROI" trên cùng một chiến dịch

ROI (return on investment) theo đúng nghĩa là lợi nhuận ròng chia cho chi phí:

$$\text{ROI} = \frac{\text{Lợi nhuận} - \text{Chi phí}}{\text{Chi phí}} \times 100\%$$

Tỉ số doanh thu trên chi phí, $\frac{\text{Doanh thu}}{\text{Chi phí}} \times 100\%$, là một chỉ số khác, gần với ROAS (return on ad spend) sẽ bàn trong [bài 05](/blog/assess-for-success-marketing-analytics-and-measurement/). Bảng 1 tính ba cách trên cùng một ví dụ.

**Bảng 1.** Ba cách tính "ROI" cho một chiến dịch thu $800 doanh thu từ $200 chi phí (số liệu minh hoạ)

| Cách tính | Công thức | Kết quả |
| --- | --- | --- |
| Doanh thu / chi phí (gần ROAS) | 800 / 200 × 100% | 400% |
| ROI theo doanh thu trừ chi phí email | (800 − 200) / 200 × 100% | 300% |
| ROI tăng thêm, có holdout và giá vốn | nhóm holdout tự mua $500 → tăng thêm $300; biên lợi nhuận gộp 50% → lợi nhuận gộp tăng thêm $150; (150 − 200) / 200 | −25% |

Dòng thứ ba dùng số giả định để minh hoạ: cùng một chiến dịch, báo cáo có thể ghi "400%" trong khi chiến dịch lỗ nếu tính đúng phần tăng thêm và giá vốn. Dòng thứ hai vẫn chưa phải lợi nhuận thật, vì $800 là doanh thu, chưa trừ giá vốn hàng bán; nếu biên lợi nhuận gộp là 50% thì lợi nhuận gộp chỉ còn $400 và ROI là 100%. Muốn so sánh email với các kênh khác, hãy dùng cùng một công thức cho mọi kênh và ghi rõ công thức đó cạnh con số. Tương tự, "$42 cho mỗi $1" chỉ bằng 4.200% nếu $42 là doanh thu và dùng công thức doanh thu/chi phí; nếu $42 là phần thu về và tính lợi nhuận ròng thì là 4.100%. Báo cáo gốc không nói rõ "return" là doanh thu hay lợi nhuận (DMA, 2019).

## 3. Cá nhân hoá và phân khúc: hiệu quả đến đâu?

Mục 2 cho thấy con số ROI tổng của email khó tin; câu hỏi tiếp theo hẹp hơn và dễ thử nghiệm hơn: những thay đổi cụ thể trong thư, như chèn tên hay chọn nội dung theo từng người, có tạo ra khác biệt không? Hai khái niệm cần tách trước khi đọc bằng chứng vì chúng hay bị dùng lẫn. Phân khúc (segmentation) là chia danh sách thành các nhóm theo đặc điểm (khu vực, lịch sử mua, mức độ tương tác) để gửi nội dung khác nhau cho mỗi nhóm. Cá nhân hoá (personalization) là chèn dữ liệu riêng của từng người vào thư, từ tên qua merge tag đến sản phẩm gợi ý theo lịch sử mua.

### 3.1. Bằng chứng thực nghiệm: thêm tên vào subject line

Sahni et al. (2018) chạy field experiment ngẫu nhiên với ba công ty, gửi tới hàng triệu người. Trong thí nghiệm chính, thêm tên người nhận vào subject line làm open rate tăng từ 9,05% lên 10,80%, tỉ lệ tạo sales lead từ 0,39% lên 0,51%, và tỉ lệ huỷ đăng ký giảm từ 1,2% xuống 1,0%. Các thí nghiệm với những công ty khác cho thấy tác dụng mở rộng từ thu hút khách mới sang giữ chân khách cũ. Cơ chế các tác giả đề xuất: chi tiết không mang thông tin về sản phẩm (tên người nhận) làm người đọc chú ý xử lý phần còn lại của thông điệp hơn.

![Kết quả thí nghiệm thêm tên vào subject line của Sahni et al](/vault-assets/bv-04-think-outside-the-inbox-email-marketi-1-0e084a0b.webp)
*Hình 1. Kết quả thí nghiệm thêm tên vào subject line của Sahni et al. (2018), đọc theo thay đổi tương đối (trái) và tuyệt đối (phải).*

Hình 1 cho thấy cùng một kết quả có hai cách đọc. Open rate tăng 19,3% theo tương đối nhưng chỉ 1,75 điểm phần trăm theo tuyệt đối. Lead tăng 30,8% tương đối, tức thêm 0,12 điểm phần trăm: cứ 10.000 thư thêm khoảng 12 lead. Lần tới gặp một con số dạng "+46% open rate", hãy hỏi: đó là thay đổi tương đối hay tuyệt đối, so với nhóm nào, hai nhóm có được chia ngẫu nhiên không?

### 3.2. Mặt trái: khi cá nhân hoá lộ rõ việc dùng dữ liệu

Wattal et al. (2012) phân tích hơn 10 triệu email quảng cáo gửi tới hơn 600.000 khách hàng bằng mô hình Bayes phân cấp hai giai đoạn trên dữ liệu quan sát. Cá nhân hoá theo sở thích sản phẩm, vốn không nói rõ doanh nghiệp đã dùng dữ liệu, được phản hồi tích cực. Lời chào có tên, vốn lộ rõ việc dùng thông tin định danh, bị phản hồi tiêu cực; mức tiêu cực giảm ở những khách đã quen doanh nghiệp.

Kết quả này có vẻ trái với Sahni et al. (2018). Một số khác biệt có thể giải thích (đây là suy luận, chưa có nghiên cứu kiểm định trực tiếp): vị trí của tên (subject line hay lời chào trong thân thư), mức độ quen thuộc của người nhận với thương hiệu, thời kỳ thu thập dữ liệu, và thiết kế nghiên cứu (thử nghiệm ngẫu nhiên so với dữ liệu quan sát). Bài học thực hành: dùng dữ liệu cá nhân (personally identifiable information, PII) một cách có lý do, và test thay vì mặc định rằng càng cá nhân hoá càng tốt.

### 3.3. Customization nội dung và triggered email

Ansari và Mela (2003) xây dựng mô hình thống kê và thuật toán tối ưu để chọn nội dung email cho từng người, ước lượng trên dữ liệu clickstream của một website thuộc nhóm 10 trang có lưu lượng lớn nhất. Mô hình dự báo cách chọn nội dung này có thể tăng số click-through kỳ vọng 62%. Đây là dự báo từ mô hình, chưa phải kết quả thử nghiệm ngẫu nhiên.

Goic et al. (2021) cung cấp bằng chứng thử nghiệm cho triggered email. Tại một nhà bán lẻ đa kênh, khoảng một nửa số khách đã xem sản phẩm mà không mua được nhận email nhắc (browse abandonment), nửa còn lại không. Email làm tăng doanh thu kênh online, đặc biệt ở đúng ngành hàng được nhắc; nhắc dựa trên lịch sử duyệt dài hơn đi kèm tỉ lệ chuyển đổi cao hơn. Loại email này liên quan trực tiếp đến cart abandonment trong [vận hành cửa hàng thương mại điện tử](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/).

### 3.4. Những con số cá nhân hoá hay được trích lại

Trên mạng lan truyền nhiều con số như "cá nhân hoá tăng 46% open rate và 27% CTR" hay "47% người nhận mở email chỉ vì subject line". Bài này không tìm được báo cáo gốc có phương pháp cho các con số đó; con số "47%" được gán cho nhiều nguồn khác nhau. Con số gần nhất có nguồn là thông cáo báo chí của Experian Marketing Services (2014) về *2013 Email Market Study*: email khuyến mãi cá nhân hoá có unique open rate cao hơn 29% và unique click rate cao hơn 41%. Thông cáo không mô tả phương pháp, nên chỉ nên đọc như số liệu của nhà cung cấp.

Các quy tắc độ dài như "subject line 6–10 từ" hay "preview text 35–50 ký tự" cũng là kinh nghiệm thực hành (heuristics), không phải kết quả nghiên cứu. Chúng là điểm xuất phát hợp lý để test, không phải luật.

## 4. Các chỉ số email có đo đúng cái chúng muốn đo?

### 4.1. Open rate sau Apple Mail Privacy Protection

Open rate được đo bằng một tracking pixel, một ảnh rất nhỏ và vô hình nằm trong thư. Khi thư hiển thị, ứng dụng email tải ảnh này từ máy chủ của người gửi và máy chủ ghi nhận "đã mở". Ngày 7/6/2021, Apple công bố Mail Privacy Protection (MPP): tính năng ngăn người gửi dùng pixel vô hình để thu thập thông tin, che việc người dùng đã mở thư hay chưa và ẩn địa chỉ IP (Apple, 2021).

Hệ quả là open rate của người dùng Apple Mail bật MPP không còn phản ánh hành vi đọc. Mức độ sai lệch phụ thuộc vào tỉ lệ người dùng Apple Mail trong danh sách; các con số ước tính hiện có chủ yếu do nhà cung cấp email công bố, chưa có nghiên cứu độc lập có phương pháp rõ. Trong thực tế, open rate có thể tăng hay giảm vì lý do kỹ thuật chứ không phải vì subject line. Click-to-open rate, vốn lấy số lượt mở làm mẫu số, bị kéo xuống giả tạo khi lượt mở bị thổi phồng. Và một A/B test subject line chấm điểm bằng open rate thì kém tin cậy hơn trước. Thí nghiệm của Sahni et al. (2018) công bố trước MPP, nên open rate trong đó còn đo tương đối sạch.

Một ví dụ cụ thể: open rate của một newsletter đang ở 25% bỗng xuống 18% sau khi đổi kiểu subject line. Trước năm 2021, đó là tín hiệu khá rõ để quay lại kiểu cũ. Hiện nay, trước khi kết luận, bạn cần xem tỉ lệ người dùng Apple Mail trong list có đổi không, nền tảng email có thay đổi cách lọc lượt mở do máy tự động không, và click rate có giảm theo không. Nếu click rate đứng yên, rất có thể subject line không phải nguyên nhân.

Cách xử lý: dùng open rate như chỉ số chẩn đoán (ví dụ phát hiện thư rơi vào spam khi open rate sụt mạnh ở mọi nhà cung cấp hộp thư), và chọn KPI là click, conversion, doanh thu tăng thêm, unsubscribe và spam rate.

### 4.2. Định nghĩa và mẫu số: nói rõ trước khi báo cáo

Cùng một tên chỉ số có thể cho kết quả rất khác nhau tuỳ mẫu số. Bảng 2 đề xuất một bộ định nghĩa nhất quán.

**Bảng 2.** Các chỉ số email, công thức đề xuất và lỗi hay gặp

| Chỉ số | Công thức đề xuất | Lỗi hay gặp |
| --- | --- | --- |
| Delivery rate | thư được nhận / thư gửi | quên trừ bounce khi tính các chỉ số sau |
| Open rate | unique opens / thư được nhận (delivered) | bị MPP làm nhiễu; chia cho "đã gửi" thay vì "đã nhận" |
| Click-through rate (CTR) | unique clicks / delivered | dùng tổng lượt click |
| Click-to-open rate (CTOR) | unique clicks / unique opens | dùng tổng lượt click, có thể vượt 100% |
| Conversion rate | conversions / delivered, hoặc conversions / unique clicks (ghi rõ) | trộn hai mẫu số trong cùng một báo cáo |
| Unsubscribe rate | unsubscribes / delivered | định nghĩa "sau khi mở" nhưng chia cho delivered |
| Complaint (spam) rate | lượt báo spam / delivered | nhầm 0,01% với 0,1% |
| List growth rate | (đăng ký mới − huỷ − báo spam − địa chỉ bị loại) / quy mô list đầu kỳ | quên trừ bounce và địa chỉ bị làm sạch |
| ROI | (lợi nhuận tăng thêm − chi phí) / chi phí | dùng doanh thu/chi phí |

Hai mẫu số của conversion rate trả lời hai câu hỏi khác nhau: chia cho delivered đo hiệu quả của cả chiến dịch; chia cho clicks đo hiệu quả của trang đích. Với 10.000 thư được nhận, 300 click và 15 đơn hàng, conversion rate là 0,15% theo cách thứ nhất và 5% theo cách thứ hai.

### 4.3. Complaint rate: 0,1% là một trên một nghìn

Một trên 1.000 email là 0,1%; 0,01% là một trên 10.000. Quy định gửi thư của Gmail, áp dụng từ 1/2/2024, yêu cầu người gửi giữ tỉ lệ thư bị báo spam trong Postmaster Tools dưới 0,10% và tránh để chạm 0,30% trở lên (Google, n.d.). Mốc thực tế cần nhớ là 0,1%, tức không quá một khiếu nại trên một nghìn thư. Google khuyến cáo tránh để chạm 0,30%; ở mức này việc gửi thư tới Gmail có thể bị ảnh hưởng.

### 4.4. Từ chỉ số đến thử nghiệm: A/B test cần bao nhiêu người?

Một split test (A/B test) chia ngẫu nhiên người nhận thành hai nhóm, mỗi nhóm nhận một phiên bản, rồi so sánh chỉ số. Câu hỏi thường bị bỏ qua là cần bao nhiêu người để phát hiện được chênh lệch thật. Với kiểm định hai tỉ lệ, mức ý nghĩa α = 0,05 hai phía và power 80%, cỡ mẫu mỗi nhóm là:

$$n = \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_1-p_2)^2}$$

với $\bar p = (p_1+p_2)/2$. Đoạn code dưới tính cho ba kết quả của Sahni et al. (2018).

```python
from math import sqrt, ceil
from statistics import NormalDist

def n_per_group(p1, p2, alpha=0.05, power=0.80):
    """Cỡ mẫu mỗi nhóm cho kiểm định hai tỉ lệ (hai phía)."""
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    num = (z_a * sqrt(2 * p_bar * (1 - p_bar))
           + z_b * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return ceil(num / (p1 - p2) ** 2)

for name, p1, p2 in [("open", 0.0905, 0.1080),
                     ("lead", 0.0039, 0.0051),
                     ("unsubscribe", 0.012, 0.010)]:
    print(name, n_per_group(p1, p2))
# open 4582 | lead 48834 | unsubscribe 42693
```

Phát hiện chênh lệch open rate 9,05% so với 10,80% cần 4.582 người mỗi nhóm; chênh lệch lead 0,39% so với 0,51% cần 48.834 người mỗi nhóm; chênh lệch unsubscribe 1,2% so với 1,0% cần 42.693 người mỗi nhóm. Doanh nghiệp có list dưới 10.000 địa chỉ có thể test chỉ số tần suất cao như click, nhưng gần như không đủ dữ liệu để test lead hay doanh thu trong một lần gửi. Đây là phiên bản nhỏ của lập luận Lewis và Rao (2015).

![Cỡ mẫu mỗi nhóm cần để phát hiện chênh lệch open rate, mức nền 9,05%, α = 0,05 hai phía, power 80%](/vault-assets/bv-04-think-outside-the-inbox-email-marketi-2-47fd993c.webp)
*Hình 2. Cỡ mẫu mỗi nhóm cần để phát hiện chênh lệch open rate, mức nền 9,05%, α = 0,05 hai phía, power 80%.*

Các máy tính cỡ mẫu trực tuyến phổ biến thường hỏi quy mô tổng thể, độ tin cậy và sai số cho phép: chúng tính cỡ mẫu để **ước lượng một tỉ lệ**, không phải để **so sánh hai nhóm**. Dùng nhầm loại máy tính sẽ cho con số quá nhỏ.

Sau khi test, kiểm định χ² cho bảng 2×2 (nhóm × mở/không mở) cho biết chênh lệch có ý nghĩa thống kê không, như trình bày trong [Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/). Ví dụ dưới dùng dữ liệu mô phỏng và cần thư viện `scipy` (`pip install scipy`).

```python
import pandas as pd
from scipy.stats import chi2_contingency

# Dữ liệu mô phỏng: 5.000 người mỗi nhóm
ab = pd.DataFrame({"mo": [455, 540], "khong_mo": [4545, 4460]},
                  index=["A_khong_ten", "B_co_ten"])
chi2, p, df, expected = chi2_contingency(ab, correction=False)
print(f"chi2 = {chi2:.2f}, df = {df}, p = {p:.4f}")
# chi2 = 8.06, df = 1, p = 0.0045
```

Bonfrer và Drèze (2009) đề xuất mô hình split-hazard để dự báo kết quả chiến dịch email theo thời gian thực: trên 25 chiến dịch, dự báo open và click sau 1 giờ 15 phút chính xác hơn phương pháp "doubling time" sau 14 giờ.

## 5. Tần suất gửi: kinh nghiệm hay bằng chứng?

Nhiều hướng dẫn đưa ra bảng tần suất theo kích thước list, ví dụ list dưới 500 người gửi một lần mỗi tháng, 500–10.000 người gửi một lần mỗi tuần, trên 10.000 người gửi hai lần mỗi tuần. Bài này không tìm được nghiên cứu nào dùng kích thước list làm biến quyết định tần suất; các bảng như vậy nên được xem là heuristics. Kích thước list không thay đổi mức chịu đựng của từng người nhận; list lớn chỉ cho bạn nhiều dữ liệu hơn để thử nghiệm.

Nghiên cứu về tần suất lại tập trung vào từng khách hàng. Zhang et al. (2017) dùng dữ liệu một nhà bán lẻ đồ gia dụng (home improvement) ở Mỹ, mô hình hidden Markov kết hợp copula. Khách tích cực mở email chưa chắc tích cực mua, và ngược lại; số email gửi tác động phi tuyến lên lợi nhuận ngắn và dài hạn. Trong bối cảnh đó, gửi 4 hoặc 10 email thay vì mức tối ưu 7 email theo mô hình của nghiên cứu làm mất 32% hoặc 16% lợi nhuận trọn đời mỗi khách hàng. Phần tóm tắt không nêu 7 email này tính trong khoảng thời gian nào, nên đừng đọc thành "7 email mỗi tuần" hay "mỗi tháng". Con số 7 là kết quả riêng của một nhà bán lẻ, không phải quy tắc chung.

Drèze và Bonfrer (2008) nghiên cứu email marketing có xin phép trong ngành giải trí: khoảng cách giữa hai lần gửi ảnh hưởng mạnh đến tỉ lệ rời bỏ và phản hồi, và tác động bất đối xứng, gửi quá dày gây hại nhiều hơn gửi quá thưa. Kumar et al. (2014) mô hình hoá đồng thời thời điểm opt-in, thời điểm opt-out và giá trị giao dịch, cho thấy cường độ marketing ảnh hưởng đến thời điểm khách opt-in và opt-out.

Các nghiên cứu này có giới hạn chung: mỗi nghiên cứu dựa trên một doanh nghiệp hoặc một ngành, và không cho một con số tần suất áp được cho mọi list. Điều chúng cùng chỉ ra là hình dạng của vấn đề: tăng tần suất có lợi đến một mức rồi bắt đầu gây hại, và mức đó khác nhau giữa các nhóm khách.

Thay vì theo bảng cố định, hãy thử nghiệm tần suất có holdout trên chính list, đo unsubscribe, spam rate và doanh thu tăng thêm; cho người nhận tự chọn tần suất trong trang quản lý đăng ký. Một thiết kế đơn giản là chia ngẫu nhiên list thành ba nhóm nhận một, hai và bốn thư mỗi tháng trong ba tháng, rồi so doanh thu mỗi người, tỉ lệ huỷ đăng ký và tỉ lệ báo spam giữa ba nhóm. Nếu một list đang mất khoảng 3% người nhận sau mỗi lần gửi trong khi chỉ tăng 1% mỗi tháng, tần suất là nghi phạm đầu tiên cần kiểm tra, trước khi đầu tư vào chương trình giới thiệu để kéo thêm người đăng ký.

## 6. Quy định pháp lý: opt-out, opt-in và yêu cầu của hộp thư

### 6.1. Hoa Kỳ: CAN-SPAM

Theo hướng dẫn tuân thủ của Federal Trade Commission (FTC, 2023), CAN-SPAM yêu cầu không dùng thông tin header sai lệch, không dùng subject line lừa dối, nhận diện thư là quảng cáo, ghi địa chỉ bưu chính hợp lệ, nói rõ cách từ chối nhận thư, xử lý yêu cầu từ chối trong 10 ngày làm việc và giữ cơ chế từ chối hoạt động ít nhất 30 ngày sau khi gửi. Thuê bên thứ ba gửi thư không miễn trách nhiệm. Mức phạt có thể tới $53.088 cho mỗi email vi phạm. CAN-SPAM theo mô hình opt-out: không yêu cầu đồng ý trước cho email thương mại nói chung.

### 6.2. EU: ePrivacy và GDPR

Điều 13(1) Directive 2002/58/EC yêu cầu đồng ý trước của người nhận cho email direct marketing. Điều 13(2) có ngoại lệ cho khách hàng hiện hữu: doanh nghiệp có địa chỉ email qua giao dịch bán hàng được quảng cáo sản phẩm tương tự của chính doanh nghiệp đó, với điều kiện cho phép từ chối miễn phí khi thu thập và trong mỗi thư (Directive 2002/58/EC, 2002).

GDPR định nghĩa sự đồng ý là tự nguyện, cụ thể, có thông tin, rõ ràng và thể hiện bằng hành động khẳng định (Điều 4(11)); bên kiểm soát dữ liệu phải chứng minh được sự đồng ý (Điều 7(1)); rút lại phải dễ như khi đồng ý (Điều 7(3)); người dùng có quyền phản đối direct marketing bất cứ lúc nào và khi đã phản đối thì dữ liệu không được xử lý cho mục đích đó nữa (Điều 21(2)–(3)) (Regulation (EU) 2016/679, 2016).

### 6.3. Gmail: luật của hộp thư

Từ 1/2/2024, Gmail yêu cầu mọi người gửi xác thực SPF hoặc DKIM; người gửi trên 5.000 thư mỗi ngày tới Gmail phải có SPF, DKIM và DMARC, hỗ trợ huỷ đăng ký bằng một cú nhấp (one-click unsubscribe) cho thư marketing và giữ spam rate dưới ngưỡng ở mục 4.3 (Google, n.d.). Đây không phải luật nhà nước, nhưng quyết định thư có tới hộp thư đến hay không.

### 6.4. Việt Nam: Nghị định 91/2020/NĐ-CP

Nghị định 91/2020/NĐ-CP về chống tin nhắn rác, thư điện tử rác, cuộc gọi rác ký ngày 14/8/2020, hiệu lực từ 1/10/2020, thay Nghị định 90/2008/NĐ-CP và 77/2012/NĐ-CP (Chính phủ, 2020). Điều 3 khoản 4 xác định thư điện tử quảng cáo gửi không có sự đồng ý trước của người nhận là thư điện tử rác. Điều 11 chỉ cho gửi thư quảng cáo khi người dùng đã đồng ý trước và yêu cầu người quảng cáo có biện pháp kiểm tra sự đồng ý đó. Điều 17–18 yêu cầu chủ đề phù hợp nội dung và gắn nhãn [QC] hoặc [AD] ở vị trí đầu tiên của tiêu đề. Điều 19–20 yêu cầu thông tin người quảng cáo đặt trước phần từ chối ở cuối thư, cho phép từ chối qua website hoặc mạng xã hội, email và điện thoại; khi nhận yêu cầu phải xác nhận và ngừng gửi.

Nghị định này đang có dự thảo thay thế. Từ 8 đến 18/9/2026, Bộ Công an lấy ý kiến cho dự thảo nghị định mới về chống tin nhắn rác, thư điện tử rác, cuộc gọi rác, soạn để thay thế Nghị định 91/2020 (Bộ Công an, 2026). Đến đầu tháng 12/2026, nghị định mới chưa được ban hành. Trước khi áp dụng, bạn nên tra văn bản đang có hiệu lực trên Cổng thông tin điện tử Chính phủ.

**Bảng 3.** So sánh các yêu cầu chính

| Tiêu chí | CAN-SPAM (Mỹ) | ePrivacy + GDPR (EU) | Gmail (từ 2/2024) | Nghị định 91/2020 (Việt Nam) |
| --- | --- | --- | --- | --- |
| Mô hình | opt-out | opt-in, ngoại lệ khách hiện hữu | không quy định đồng ý; xét spam rate | opt-in |
| Nhận diện thư | phải nhận diện là quảng cáo | – | – | nhãn [QC]/[AD] đầu tiêu đề |
| Từ chối | xử lý trong 10 ngày làm việc | rút lại dễ như khi đồng ý | one-click unsubscribe (> 5.000 thư/ngày) | 3 hình thức; ngừng gửi khi nhận yêu cầu |
| Chế tài | tới $53.088/email | theo luật quốc gia và GDPR | lọc spam, từ chối nhận thư | theo quy định xử phạt hành chính |

Bài này không phải tư vấn pháp lý; nội dung chỉ tóm tắt văn bản gốc.

## 7. Hộp kiểm chứng: các con số về email hay được trích

**Bảng 4.** Tra nhanh nguồn gốc các con số

| Con số lan truyền | Nguồn gốc kiểm chứng được | Cách dùng |
| --- | --- | --- |
| "Email mang về $42 cho mỗi $1" (4.200%) | £42,24/£1, khảo sát 197 marketer ở Anh, 1/2019 (DMA, 2019) | ghi đúng đơn vị, năm, phương pháp |
| "Hơn 4 tỉ người dùng email", "gần 320 tỉ email/ngày" | 4.147 triệu người dùng; 319,6 tỉ email/ngày, năm 2021 (The Radicati Group, 2021) | dùng, ghi năm |
| "Cá nhân hoá +46% open, +27% CTR" | không tìm thấy nguồn gốc; Experian (2014): +29% open, +41% click, không rõ phương pháp | không dùng như dữ kiện |
| "47% mở email nhờ subject line" | không tìm thấy nguồn gốc | không dùng |
| "Complaint rate chuẩn 0,01% (1/1.000)" | 1/1.000 = 0,1%; Gmail: dưới 0,10%, tránh 0,30% | dùng ngưỡng Gmail |
| "ROI 400%" cho doanh thu $800, chi phí $200 | 300% theo lợi nhuận; thấp hơn nữa khi tính giá vốn và holdout | nói rõ công thức |

## 8. Checklist đo email đúng cho doanh nghiệp nhỏ

1. Giữ một nhóm holdout ngẫu nhiên (ví dụ 5–10% list, mức gợi ý của bài này) không nhận email trong một khoảng thời gian; so doanh thu hai nhóm để có doanh thu tăng thêm.
2. Báo cáo ROI theo lợi nhuận tăng thêm; ghi rõ mẫu số của mọi chỉ số.
3. Coi open rate là chỉ số chẩn đoán; KPI là click, conversion, doanh thu tăng thêm, unsubscribe, spam rate.
4. Tính cỡ mẫu trước khi A/B test; list nhỏ thì test chỉ số tần suất cao và lặp lại.
5. Tuân thủ: đồng ý trước (EU, Việt Nam), nhãn [QC]/[AD] (Việt Nam), one-click unsubscribe và xác thực SPF, DKIM, DMARC (Gmail).

```mermaid
flowchart TB
    A[Danh sách email] --> B[Chia ngẫu nhiên]
    B --> C[Nhóm nhận thư]
    B --> D[Nhóm holdout]
    C --> E[So sánh doanh thu và lợi nhuận]
    D --> E
    E --> F[ROI tăng thêm]
```

Với list vài nghìn người, nhóm holdout 5–10% chỉ có vài trăm người, nên chênh lệch doanh thu của một tháng thường chưa có ý nghĩa thống kê. Cách thực tế là giữ cùng nhóm holdout qua nhiều chiến dịch và cộng dồn kết quả theo quý, chấp nhận rằng con số chỉ là ước lượng có khoảng tin cậy rộng. Một ước lượng có khoảng tin cậy rộng vẫn tốt hơn một con số chính xác giả tạo từ báo cáo quy công.

## 9. Câu hỏi thường gặp

**Nên gửi email marketing bao nhiêu lần một tuần?** Không có con số chung có cơ sở nghiên cứu. Bằng chứng cho thấy gửi quá dày gây hại nhiều hơn gửi quá thưa (Drèze & Bonfrer, 2008) và mức tối ưu tuỳ doanh nghiệp (Zhang et al., 2017). Hãy bắt đầu ở mức bạn có nội dung đáng gửi, rồi thử nghiệm tần suất như mục 5.

**Open rate bao nhiêu là tốt?** Sau Apple MPP, so open rate giữa các doanh nghiệp hay giữa các năm ít ý nghĩa. Hãy theo dõi xu hướng open rate của chính list để phát hiện vấn đề gửi thư, và đánh giá chiến dịch bằng click, conversion và doanh thu tăng thêm.

**Gửi email quảng cáo ở Việt Nam cần gì?** Theo Nghị định 91/2020/NĐ-CP: có sự đồng ý trước của người nhận, gắn nhãn [QC] hoặc [AD] ở đầu tiêu đề, có thông tin người quảng cáo và phần từ chối ở cuối thư, ngừng gửi khi nhận yêu cầu từ chối (Chính phủ, 2020). Nghị định thay thế đang ở dạng dự thảo (Bộ Công an, 2026), nên hãy kiểm tra văn bản hiện hành trước khi gửi.

## 10. Kết luận

"$42 cho mỗi $1" là con số có thật, nhưng là £42,24 tự báo cáo trong một khảo sát nhỏ ở Anh năm 2019. Cá nhân hoá có tác dụng đo được trong thử nghiệm, nhưng nhỏ hơn những gì lan truyền và có mặt trái. Open rate bị Apple MPP làm nhiễu, còn các chỉ số khác cần thống nhất mẫu số. Email vẫn đáng làm. Còn nó đáng bao nhiêu với doanh nghiệp của bạn thì phải đo trên chính list của bạn. Việc đầu tiên nên làm là tách ngẫu nhiên 5–10% list thành nhóm holdout trước chiến dịch kế tiếp, giữ nhóm đó qua nhiều lần gửi, rồi so doanh thu sau một quý. [Bài 05](/blog/assess-for-success-marketing-analytics-and-measurement/) sẽ mở rộng sang attribution, marketing mix modeling và ROAS.

## Tài liệu tham khảo

Ansari, A., & Mela, C. F. (2003). E-customization. *Journal of Marketing Research, 40*(2), 131–145. https://doi.org/10.1509/jmkr.40.2.131.19224

Apple. (2021, June 7). *Apple advances its privacy leadership with iOS 15, iPadOS 15, macOS Monterey, and watchOS 8* [Press release]. https://www.apple.com/newsroom/2021/06/apple-advances-its-privacy-leadership-with-ios-15-ipados-15-macos-monterey-and-watchos-8/

Bộ Công an. (2026). *Hồ sơ dự thảo Nghị định chống tin nhắn rác, thư điện tử rác, cuộc gọi rác*. https://mps.gov.vn/chinh-sach-phap-luat/lay-y-kien-du-thao/ho-so-du-thao-nghi-dinh-chong-tin-nhan-rac-thu-dien-tu-rac-cuoc-goi-rac-1788835270

Bonfrer, A., & Drèze, X. (2009). Real-time evaluation of e-mail campaign performance. *Marketing Science, 28*(2), 251–263. https://doi.org/10.1287/mksc.1080.0393

Chính phủ. (2020). *Nghị định số 91/2020/NĐ-CP ngày 14 tháng 8 năm 2020 về chống tin nhắn rác, thư điện tử rác, cuộc gọi rác*. https://www.qtsc.com.vn/uploads/files/2020/09/07/91_2020_ND-CP.pdf

Data & Marketing Association. (2019). *Marketer email tracker 2019* [Report, in partnership with dotdigital]. Archived at http://web.archive.org/web/20260109175558/https://dma.org.uk/uploads/misc/marketers-email-tracker-2019.pdf

Directive 2002/58/EC of the European Parliament and of the Council of 12 July 2002 concerning the processing of personal data and the protection of privacy in the electronic communications sector. (2002). *Official Journal of the European Communities, L 201*, 37–47. https://eur-lex.europa.eu/eli/dir/2002/58/oj

Drèze, X., & Bonfrer, A. (2008). An empirical investigation of the impact of communication timing on customer equity. *Journal of Interactive Marketing, 22*(1), 36–50. https://doi.org/10.1002/dir.20103

Experian Marketing Services. (2014, February 5). *Experian Marketing Services study finds personalized emails generate six times higher transaction rates* [Press release]. https://www.experianplc.com/media/latest-news/2014/experian-marketing-services-study-finds-personalized-emails-generate-six/

Federal Trade Commission. (2023). *CAN-SPAM Act: A compliance guide for business*. https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

Goic, M., Rojas, A., & Saavedra, I. (2021). The effectiveness of triggered email marketing in addressing browse abandonments. *Journal of Interactive Marketing, 55*(1), 118–145. https://doi.org/10.1016/j.intmar.2021.02.002

Google. (n.d.). *Email sender guidelines*. Google Workspace Admin Help. Retrieved November 11, 2026, from https://support.google.com/a/answer/81126

Hartemo, M. (2016). Email marketing in the era of the empowered consumer. *Journal of Research in Interactive Marketing, 10*(3), 212–230. https://doi.org/10.1108/JRIM-06-2015-0040

Kohavi, R., Tang, D., & Xu, Y. (2020). *Trustworthy online controlled experiments: A practical guide to A/B testing*. Cambridge University Press. https://doi.org/10.1017/9781108653985

Kumar, V., Zhang, X., & Luo, A. (2014). Modeling customer opt-in and opt-out in a permission-based marketing context. *Journal of Marketing Research, 51*(4), 403–419. https://doi.org/10.1509/jmr.13.0169

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 (General Data Protection Regulation). (2016). *Official Journal of the European Union, L 119*, 1–88. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679

Sahni, N. S., Wheeler, S. C., & Chintagunta, P. (2018). Personalization in email marketing: The role of noninformative advertising content. *Marketing Science, 37*(2), 236–258. https://doi.org/10.1287/mksc.2017.1066

Sahni, N. S., Zou, D., & Chintagunta, P. K. (2017). Do targeted discount offers serve as advertising? Evidence from 70 field experiments. *Management Science, 63*(8), 2688–2705. https://doi.org/10.1287/mnsc.2016.2450

The Radicati Group. (2021). *Email statistics report, 2021–2025: Executive summary*. Archived at http://web.archive.org/web/20260420034607/https://www.radicati.com/wp/wp-content/uploads/2020/12/Email-Statistics-Report-2021-2025-Executive-Summary.pdf

Wattal, S., Telang, R., Mukhopadhyay, T., & Boatwright, P. (2012). What's in a "name"? Impact of use of customer information in e-mail advertisements. *Information Systems Research, 23*(3, Part 1), 679–697. https://doi.org/10.1287/isre.1110.0384

Zhang, X., Kumar, V., & Cosguner, K. (2017). Dynamically managing a profitable email marketing program. *Journal of Marketing Research, 54*(6), 851–866. https://doi.org/10.1509/jmr.16.0210
