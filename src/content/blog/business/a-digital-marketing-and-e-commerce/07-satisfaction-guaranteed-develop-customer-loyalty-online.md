---
title: 'Loyalty program, NPS và CLV: đo lòng trung thành của khách online sao cho đúng'
type: article
tags:
  - article
  - business
  - customer-loyalty
  - customer-lifetime-value
  - marketing-metrics
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 07 - Satisfaction
  Guaranteed - Develop Customer Loyalty Online.md
url: /blog/satisfaction-guaranteed-develop-customer-loyalty-online/
topic: business
updated: '2026-12-02'
date: '2026-12-02'
status: draft
order: 7
translationUrl: /en/blog/satisfaction-guaranteed-develop-customer-loyalty-online/
translationTitle: >-
  Loyalty Programs, NPS, and CLV: How to Measure Online Customer Loyalty
  Correctly
description: >-
  Loyalty program, NPS và CLV có đo đúng lòng trung thành? Tổng quan nghiên cứu,
  cách tính CLV theo lợi nhuận có chiết khấu và code BG/NBD Python.
isIndex: false
---
Customer lifetime value (CLV) là giá trị hiện tại của **lợi nhuận** kỳ vọng từ một khách hàng, không phải tổng số tiền khách đã chi. Tính theo doanh thu, một khách mua ba lần tổng cộng $190 với chi phí thu hút khách (CAC) $75 trông như mang lãi; tính theo biên lợi nhuận gộp 40% và chiết khấu 10%/năm, khách đó làm shop lỗ khoảng $6. Bài tổng quan này đặt ba công cụ hay dùng nhất để xây và đo lòng trung thành trong e-commerce (loyalty program, Net Promoter Score hay NPS, và CLV) cạnh các nghiên cứu đã kiểm tra chúng. Người đọc chính là chủ shop online nhỏ và marketer phụ trách CRM, retention. Bài có công thức, bảng độ nhạy, code Python BG/NBD chạy trên dữ liệu CDNOW và một checklist để áp dụng.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Loyalty program có tác dụng, chủ yếu lên hành vi mua (Belli et al., 2022), rõ nhất ở khách mua ít và vừa (Liu, 2007). Khi tính tới việc khách trung thành tự chọn tham gia, hiệu ứng nhỏ hơn bảy lần so với phép so sánh thô (Leenheer et al., 2007).
- Retention là đòn bẩy lớn của giá trị doanh nghiệp (Gupta et al., 2004), nhưng khách lâu năm không nhất thiết sinh lời hơn (Reinartz & Kumar, 2000).
- NPS không dự báo tăng trưởng hay retention tốt hơn các chỉ số satisfaction (Keiningham, Cooil, Andreassen, et al., 2007; Morgan & Rego, 2006; de Haan et al., 2015).
- CLV phải tính bằng biên lợi nhuận, xác suất khách còn hoạt động và chiết khấu; so "CLV" theo doanh thu với CAC là so hai đại lượng khác loại.

</div>

## 1. Loyalty khách hàng online: công cụ và chỉ số

Lòng trung thành của khách hàng (customer loyalty) là tầng cuối của phễu marketing: sau lần mua đầu, doanh nghiệp muốn khách mua lại và giới thiệu cho người khác. Có thể gom cách xây loyalty thành ba hướng: tạo niềm tin (build trust), tạo cảm giác cộng đồng (community and belonging) và giữ liên lạc sau khi giao hàng (stay connected).

Công cụ trực tiếp nhất là chương trình khách hàng thân thiết (loyalty program, rewards program) với bốn mô hình: **tích điểm** (points), **theo mức chi** (spend-based, ví dụ mua đủ $100 tặng phiếu $10), **theo hạng** (tier-based: bronze, silver, gold) và **thuê bao** (subscription). Đi kèm là dynamic remarketing, giao tiếp sau mua (post-purchase communication: email cảm ơn, xin đánh giá, khảo sát, nhắc mua lại) và chăm sóc khách hàng đa kênh.

Chỉ số đo chia hai nhóm. Nhóm phản hồi gồm CSAT (customer satisfaction score), NPS và khảo sát usability. Nhóm hành vi và tài chính gồm CLV, CAC, chi phí mỗi chuyển đổi (cost per acquisition, CPA) và tỉ lệ giữ chân khách (customer retention rate, CRR). Bài này hỏi hai điều. Các công cụ trên có thật sự **tạo ra** hoặc **dự báo** giá trị khách hàng không? Nếu có thì trong điều kiện nào?

## 2. Loyalty program hoạt động thế nào và với ai

Phần lớn nghiên cứu dưới đây dùng dữ liệu của một doanh nghiệp cụ thể: một quán cà phê, một chuỗi cửa hàng tiện lợi, một cửa hàng tạp hoá trực tuyến, các chuỗi siêu thị Hà Lan. Chúng cho biết cơ chế hành vi. Chúng không cho sẵn con số áp được cho một shop nhỏ ở Việt Nam.

### 2.1. Tích điểm và hiệu ứng goal-gradient

Mô hình tích điểm dựa trên giả thuyết goal-gradient: nỗ lực tăng lên khi đích đến gần hơn. Kivetz, Urminsky và Zheng (2006) kiểm tra giả thuyết này trên chương trình thưởng thật của một quán cà phê: khách mua **dày hơn khi càng gần phần thưởng**. Thẻ 12 ô có sẵn 2 ô đóng dấu "tặng" được hoàn thành nhanh hơn thẻ 10 ô trắng, dù cả hai đều cần đúng 10 lần mua (ảo giác tiến độ, illusionary goal progress). Khách tăng tốc rõ hơn cũng ở lại với chương trình lâu hơn.

Với chương trình kiểu "1 điểm cho mỗi $1, đủ 100 điểm đổi quà", hàm ý thiết kế là tặng điểm khởi đầu khi đăng ký, hiện thanh tiến độ ("còn 18 điểm nữa") và đặt phần thưởng đạt được trong vài lần mua. Một khách mua $30 mỗi quý sẽ thấy phần thưởng 2.000 điểm xa tới mức không còn động lực, và hiệu ứng goal-gradient không xuất hiện.

### 2.2. Chương trình theo hạng và cảm nhận địa vị

Drèze và Nunes (2009) cho thấy thêm người vào hạng cao nhất làm **loãng** cảm giác địa vị của người đang ở hạng đó, còn thêm một hạng phía dưới làm cảm giác địa vị **tăng**. Bản thân nhãn gold hay silver đã báo hiệu một thứ bậc chọn lọc.

Thử áp vào cấu trúc bronze dưới $50, silver $50–100, gold trên $100. Nếu giá trị đơn trung bình là $40, khách lên gold sau ba đơn. Sau một năm, phần lớn khách quen đều là gold. Hạng cao nhất mất nghĩa địa vị, trong khi shop vẫn trả chi phí quyền lợi cho rất nhiều người. Nên đặt ngưỡng hạng cao theo phân phối chi tiêu thật của khách và cân nhắc thêm một hạng thấp dễ đạt.

### 2.3. Ai thay đổi hành vi nhờ chương trình

Liu (2007) theo dõi dữ liệu dọc của chương trình thưởng ở một chuỗi cửa hàng tiện lợi nhượng quyền. Khách mua nhiều ngay từ đầu nhận nhiều phần thưởng nhất nhưng **không đổi hành vi**. Khách mua ít hoặc vừa lại tăng mua dần và trung thành hơn; với nhóm mua ít, chương trình còn mở rộng quan hệ sang mảng kinh doanh khác của doanh nghiệp.

Lewis (2004) dùng mô hình lựa chọn động (dynamic programming, discrete choice) trên dữ liệu một cửa hàng trực tuyến bán tạp hoá và dược phẩm, và ước lượng chương trình loyalty làm tăng mua hằng năm ở một tỉ lệ đáng kể khách. Mô hình còn mô phỏng, so sánh chương trình với phiếu giảm giá qua e-mail, tỉ lệ giao đủ hàng và phí giao hàng.

Hàm ý tài chính: phần thưởng trả cho khách vốn đã mua nhiều phần lớn là **chi phí không tạo thêm doanh thu**. Chương trình đáng tiền là chương trình kéo khách mua ít lên mức vừa.

### 2.4. Vì sao đo hiệu quả loyalty program dễ sai

Cách đo phổ biến nhất là so chi tiêu của thành viên với người không tham gia. Nhưng khách vốn trung thành mới là người tự đăng ký, nên chênh lệch giữa hai nhóm trộn lẫn tác động của chương trình với đặc điểm sẵn có của khách. Đây là sai lệch do tự chọn (self-selection bias), một bài toán nhân quả được trình bày trong [Causal Inference](/blog/causal-inference/).

Leenheer, van Heerde, Bijmolt và Smidts (2007) đo độ lớn của sai lệch này trên panel một mẫu hộ gia đình đại diện ở Hà Lan, có ghi tư cách thành viên trong bảy chương trình loyalty của ngành siêu thị và chi tiêu ở từng chuỗi. Coi việc làm thành viên là biến nội sinh và xử lý bằng biến công cụ (instrumental variables), họ thấy tư cách thành viên có tác động **dương, nhỏ nhưng có ý nghĩa thống kê** lên share-of-wallet, và tác động này **nhỏ hơn khoảng bảy lần** so với mô hình không xử lý self-selection.

Ở mức tổng hợp, meta-analysis của Belli et al. (2022) trên 429 effect size (nghiên cứu giai đoạn 1990–2020) cho bằng chứng mạnh rằng loyalty program làm tăng lòng trung thành, rõ nhất ở loyalty **hành vi**; thay đổi loyalty **thái độ** khó hơn. Hiệu quả khác nhau theo cấu trúc chương trình, loại và cách trao phần thưởng, và ngành.

Hai kết quả không mâu thuẫn: chương trình có tác dụng, nhưng nhỏ hơn con số kiểu "thành viên chi gấp đôi người thường". Cách đo trực tiếp nhất là giữ một nhóm đối chứng ngẫu nhiên (holdout), cùng logic đã trình bày với quảng cáo ở [bài về đo lường marketing](/blog/assess-for-success-marketing-analytics-and-measurement/):

```mermaid
flowchart TB
    A["Danh sách khách đủ điều kiện"] --> B["Chia ngẫu nhiên"]
    B --> C["Nhóm được mời vào chương trình"]
    B --> D["Nhóm holdout: chưa mời"]
    C --> E["So lợi nhuận gộp mỗi khách<br/>sau 6–12 tháng"]
    D --> E
    E --> F["Tác động tăng thêm<br/>trừ chi phí phần thưởng"]
```

So sánh theo nhóm được **chia**, không theo nhóm **đăng ký**: người được mời nhưng không tham gia vẫn tính vào nhóm mời, nhờ vậy mới giữ được tính ngẫu nhiên.

### 2.5. Subscription và dynamic remarketing

Với thuê bao, khuyến nghị thực hành phổ biến là cho khách tự chọn tần suất giao, cho huỷ dễ dàng và không tự động đăng ký khách vào gói trả phí. Bài này chưa tìm được nghiên cứu thực nghiệm về subscription trong e-commerce, nên đây là nguyên tắc hợp lý cần tự kiểm chứng.

Dynamic remarketing đã được phân tích ở [bài về bán hàng trên store online](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/). Một kết quả đáng nhắc lại: trong field experiment của Lambrecht và Tucker (2013), quảng cáo retargeting hiện đúng sản phẩm khách đã xem trung bình **kém hiệu quả hơn** quảng cáo chung, trừ khi sở thích của khách đã cụ thể.

**Bảng 1.** Bốn mô hình rewards, cơ chế và lưu ý thiết kế

| Mô hình | Cơ chế | Bằng chứng | Lưu ý thiết kế |
| --- | --- | --- | --- |
| Tích điểm | Goal-gradient, ảo giác tiến độ | Kivetz et al. (2006) | Điểm khởi đầu, thanh tiến độ |
| Theo mức chi | Mục tiêu ngắn, gần khuyến mãi | Lewis (2004) | Đo bằng holdout |
| Theo hạng | Cảm nhận địa vị | Drèze & Nunes (2009) | Hạng cao phải hiếm |
| Thuê bao | Tiện lợi | Chưa có trong bài | Dễ huỷ, tự chọn tần suất |
| Mọi mô hình | Tác động khác nhau theo nhóm khách | Liu (2007); Leenheer et al. (2007) | Nhắm khách mua ít và vừa |

## 3. Giữ khách có luôn rẻ hơn và lời hơn?

Câu "giữ khách cũ rẻ hơn tìm khách mới" có mặt trong gần như mọi tài liệu nhập môn về CRM, thường kèm vài con số chưa truy được bản gốc (xem Bảng 5, mục 7). Câu hỏi đằng sau thì kiểm tra được: retention đóng góp bao nhiêu vào giá trị doanh nghiệp, và có phải khách nào được giữ cũng mang lãi?

### 3.1. Retention là đòn bẩy giá trị lớn

Gupta, Lehmann và Stuart (2004) định nghĩa giá trị khách hàng là tổng lợi nhuận tương lai có chiết khấu và dùng nó để định giá doanh nghiệp. Trên dữ liệu công khai của 5 công ty, cải thiện 1% retention làm giá trị doanh nghiệp tăng khoảng **5%**, cải thiện 1% biên lợi nhuận tăng khoảng **1%**, còn cải thiện 1% chi phí thu hút khách chỉ tăng khoảng **0,1%**.

### 3.2. Nhưng khách lâu năm không nhất thiết sinh lời

Reinartz và Kumar (2000) dùng dữ liệu ba năm, ghi theo ngày, của một nhà bán lẻ catalog lớn, tức bối cảnh không hợp đồng (non-contractual) rất gần e-commerce: khách có thể ngừng mua bất kỳ lúc nào mà doanh nghiệp không biết. Bốn mệnh đề quen thuộc đều bị kết quả thách thức: thời gian gắn bó liên hệ chặt với lợi nhuận; lợi nhuận từ một khách tăng theo thời gian; chi phí phục vụ khách lâu năm thấp hơn; khách lâu năm chịu trả giá cao hơn. Khách lâu năm vì vậy **không nhất thiết** là khách sinh lời.

Hai kết quả bổ sung cho nhau. Tính trung bình, retention quan trọng với giá trị doanh nghiệp. Nhưng có khách được giữ mà vẫn lỗ, và có đồng chi cho retention không thu lại được gì.

### 3.3. Giữ ai: rủi ro rời đi khác mức nhạy với can thiệp

Cách làm trực giác là tặng ưu đãi cho nhóm có xác suất rời đi (churn risk) cao nhất. Ascarza (2018) kiểm tra cách này bằng hai field experiment kết hợp machine learning và thấy khách rủi ro cao nhất **không nhất thiết** là đối tượng tốt nhất: có khách rủi ro cao mà ưu đãi không đổi được ý, có khách rủi ro vừa nhưng phản ứng mạnh. Nên nhắm theo **mức nhạy với can thiệp** (uplift), tức chênh lệch xác suất ở lại giữa có và không có ưu đãi, ước lượng từ dữ liệu thí nghiệm.

### 3.4. Hàm ý cho shop nhỏ

Retention đáng đầu tư, nhưng phải đo bằng **lợi nhuận theo từng khách**, không bằng số khách quay lại. Quan sát "khách quay lại có tỉ lệ chuyển đổi và giá trị giỏ cao hơn khách mới" là tương quan; nó không chứng minh email hay remarketing tạo ra phần chênh lệch. Mọi chương trình giữ chân nên có một nhóm holdout nhỏ.

## 4. NPS có đủ để đo loyalty?

### 4.1. NPS là gì và cách tính

Net Promoter Score được Frederick Reichheld giới thiệu trong bài "The one number you need to grow" trên *Harvard Business Review* số tháng 12/2003 (Reichheld, 2003), một bài viết cho nhà quản lý chứ không phải nghiên cứu bình duyệt. Theo Bain & Company (n.d.), khách được hỏi khả năng giới thiệu công ty hay sản phẩm cho bạn bè, đồng nghiệp trên thang **0–10**; người chấm 9–10 là promoter, 7–8 là passive, 0–6 là detractor:

$$\text{NPS} = \%\,\text{promoter} - \%\,\text{detractor}$$

Ba điểm dễ nhầm:

- NPS là **điểm số** từ −100 đến +100, không phải phần trăm. Với 60% promoter và 15% detractor, NPS là **+45**.
- Thang bắt đầu từ **0**; bỏ mức 0 làm đổi tỉ lệ detractor và không còn so được với NPS khác.
- Câu hỏi đo **ý định giới thiệu**, không trực tiếp hỏi mức trung thành hay mức hài lòng. Ý định đó liên quan tới loyalty đến đâu là câu hỏi thực nghiệm (mục 4.3).

Net Promoter®, NPS® là nhãn hiệu đã đăng ký của Bain & Company, NICE Systems và Fred Reichheld (Bain & Company, n.d.). Tính NPS bằng pandas:

```python
import pandas as pd

scores = pd.Series([10, 9, 9, 10, 8, 7, 9, 6, 10, 3, 9, 8, 10, 9, 5, 9, 10, 7, 9, 10])
promoters = (scores >= 9).mean()
detractors = (scores <= 6).mean()
nps = round((promoters - detractors) * 100)
print(f"n = {len(scores)}, promoter = {promoters:.0%}, detractor = {detractors:.0%}, NPS = {nps:+d}")
# n = 20, promoter = 65%, detractor = 15%, NPS = +50
print(scores.value_counts().sort_index().to_dict())   # luôn báo cáo kèm phân phối
# {3: 1, 5: 1, 6: 1, 7: 2, 8: 2, 9: 7, 10: 6}
```

### 4.2. Một con số che mất phân phối

Gộp 11 mức điểm thành ba nhóm làm mất thông tin. Hình 1 dựng hai phân phối giả định cùng NPS +45: Shop A có 60% promoter, 25% passive, 15% detractor; Shop B có 45% promoter, 55% passive, không có detractor.

![Hai phân phối điểm 0–10 tự dựng có cùng NPS +45](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-1-996676cc.webp)
*Hình 1. Hai phân phối điểm 0–10 tự dựng có cùng NPS +45. Vùng đỏ: detractor (0–6); xám: passive (7–8); xanh: promoter (9–10).*

Shop A cần tìm nguyên nhân khiến 15% khách bất mãn; Shop B cần tìm điều khiến hơn nửa khách chỉ thấy "tạm được". Con số +45 không cho biết shop đang ở tình huống nào.

Cỡ mẫu nhỏ làm vấn đề nặng thêm. Coi mỗi câu trả lời là biến nhận giá trị +1 (promoter), 0 (passive) hoặc −1 (detractor); NPS chia 100 là trung bình của biến đó. Với phân phối Shop A, phương sai một câu trả lời là $0{,}75 - 0{,}45^2 = 0{,}5475$, độ lệch chuẩn khoảng 0,74; với 50 câu trả lời, sai số chuẩn khoảng $0{,}74/\sqrt{50} \approx 0{,}105$, tức khoảng 10 điểm NPS, và khoảng tin cậy 95% xấp xỉ ±20 điểm. NPS "giảm từ +45 xuống +30" giữa hai tháng, mỗi tháng 50 câu trả lời, có thể hoàn toàn là dao động ngẫu nhiên. Đây là xấp xỉ chuẩn để minh hoạ độ lớn; mẫu rất nhỏ thì nên dùng bootstrap.

### 4.3. Bằng chứng độc lập

Tuyên bố gốc của NPS là ý định giới thiệu dự báo tăng trưởng tốt hơn các câu hỏi khác. Bảng 2 tóm tắt bốn nghiên cứu độc lập đã kiểm tra tuyên bố này.

**Bảng 2.** Các nghiên cứu kiểm tra khả năng dự báo của NPS

| Nghiên cứu | Dữ liệu | Kết luận chính |
| --- | --- | --- |
| Keiningham, Cooil, Andreassen, et al. (2007) | 21 công ty, hơn 15.500 phỏng vấn (Norwegian Customer Satisfaction Barometer), đối chiếu ACSI | Không tái lập được tuyên bố NPS vượt trội trong dự báo tăng trưởng doanh thu |
| Keiningham, Cooil, Aksoy, et al. (2007) | Panel hai năm, hơn 8.000 khách Mỹ, ba ngành | Ý định giới thiệu đơn lẻ không đủ dự báo hành vi loyalty; mô hình nhiều chỉ báo tốt hơn |
| Morgan & Rego (2006) | ACSI ghép COMPUSTAT và CRSP, 1994–2000 | Satisfaction trung bình dự báo hiệu quả kinh doanh tốt nhất, Top 2 Box cũng tốt; net promoters gần như không có giá trị dự báo |
| de Haan, Verhoef, & Wiesel (2015) | Khách của 93 công ty, 18 ngành; probit đa cấp có kiểm soát self-selection | Top-2-box satisfaction dự báo retention tốt nhất; chỉ số tốt nhất đổi theo ngành; kết hợp nhiều chỉ số tốt hơn |

Kết quả khá nhất quán. Không nghiên cứu độc lập nào thấy NPS vượt trội như tuyên bố ban đầu. Câu hỏi về mức hài lòng, nhất là khi tập trung vào nhóm rất hài lòng (top-2-box), dự báo ít nhất ngang bằng. de Haan et al. (2015) thêm một chi tiết hữu ích: không chỉ số nào tốt nhất ở mọi ngành, và gộp nhiều chỉ số dự báo tốt hơn một chỉ số đơn lẻ.

### 4.4. Khuyến nghị khi dùng NPS và khảo sát

NPS vẫn có ích để theo dõi theo thời gian. Rắc rối bắt đầu khi nó thành chỉ số **duy nhất**. Một bộ đo gọn cho shop nhỏ gồm NPS kèm **phân phối 0–10 và cỡ mẫu**; CSAT sau mỗi đơn, theo dõi tỉ lệ top-2-box; tỉ lệ mua lại thực tế trong 90 ngày hoặc 12 tháng; và một câu hỏi mở ("Điều gì khiến bạn chấm điểm như vậy?"). Khi soạn khảo sát, tránh câu hỏi dẫn dắt (leading question) như "Bạn thích dịch vụ giao nhanh của chúng tôi đến mức nào?" và tránh khoảng chồng lấn như "18–25" với "25–35".

## 5. CLV đúng nghĩa: lợi nhuận, xác suất còn là khách và chiết khấu

### 5.1. Hai cách hiểu CLV phổ biến nhưng chưa đủ

Trong thực hành, CLV hay được dùng theo nghĩa tổng tiền khách **đã chi**, hoặc **doanh thu trung bình** mỗi khách trong một kỳ. Cả hai là chỉ số mô tả dùng được, nhưng chưa phải CLV theo nghĩa của nghiên cứu. Gupta et al. (2004) và tổng quan của Gupta et al. (2006) định nghĩa CLV là giá trị hiện tại của **lợi nhuận tương lai** kỳ vọng từ một khách, có tính tới khả năng khách rời đi. Ba khác biệt: doanh thu → biên lợi nhuận (đơn $60 với biên 40% chỉ đóng góp $24); quá khứ → tương lai; chắc chắn → có xác suất và có chiết khấu.

### 5.2. Công thức cơ bản

Viết định nghĩa trên thành công thức, với $m_t$ là biên lợi nhuận kỳ vọng trong kỳ $t$, $r_t$ là xác suất khách còn là khách tới kỳ $t$, $i$ là lãi suất chiết khấu mỗi kỳ và $AC$ là chi phí thu hút khách:

$$\text{CLV} = \sum_{t=0}^{T} \frac{m_t \, r_t}{(1+i)^t} - AC$$

Khi $m$ và tỉ lệ giữ chân $r$ không đổi ($r_t = r^t$) và chuỗi kéo dài vô hạn, phần từ kỳ 1 trở đi là chuỗi hình học $\sum_{t=1}^{\infty} m\,(r/(1+i))^t = m\,r/(1+i-r)$. Với $m$ = $20/năm, $i$ = 10%: $r$ = 60% cho $24, $r$ = 70% cho $35, tăng gần 46% chỉ nhờ 10 điểm retention.

Công thức quen thuộc "giá trị đơn trung bình × tần suất mua × thời gian gắn bó" là trường hợp đặc biệt của công thức trên. Nó ngầm giả định biên lợi nhuận 100%, không chiết khấu và khách chắc chắn ở lại. Hiếm shop nào thoả cả ba giả định cùng lúc.

### 5.3. Ví dụ tính lại: khách mua $190, CAC $75

Xét một ví dụ minh hoạ hay gặp: shop chi $75 để có một khách, khách mua ba lần $60, $60 và $70, tổng $190, trông như lãi $115. Thêm ba giả định minh hoạ, cần thay bằng số của shop bạn: biên lợi nhuận gộp 40%; ba lần mua cách nhau một năm (năm 0, 1, 2); chiết khấu 10%/năm.

- Biên lợi nhuận từng lần: $24, $24, $28; tổng $76 nếu không chiết khấu.
- Giá trị hiện tại: $24 + 24/1{,}1 + 28/1{,}1^2 \approx 24 + 21{,}82 + 23{,}14 = 68{,}96$ USD.
- Trừ CAC: $68{,}96 - 75 \approx -6{,}04$ USD.

Khách "lãi $115" thực ra làm shop lỗ khoảng $6 (Hình 2).

![Từ doanh thu 190 đến lợi nhuận sau CAC: trừ giá vốn (biên 40%), chiết khấu 10%/năm và CAC 75](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-2-9d0de1ad.webp)
*Hình 2. Từ doanh thu $190 đến lợi nhuận sau CAC: trừ giá vốn (biên 40%), chiết khấu 10%/năm và CAC $75. Số liệu minh hoạ.*

```python
import pandas as pd

purchases = [60, 60, 70]          # doanh thu ở năm t = 0, 1, 2
cac = 75

def clv_after_cac(margin, rate):
    pv = sum(p * margin / (1 + rate) ** t for t, p in enumerate(purchases))
    return round(pv - cac, 2)

print(clv_after_cac(0.40, 0.10))  # -6.04

table = pd.DataFrame(
    {f"{r:.0%}": [clv_after_cac(m, r) for m in [0.30, 0.40, 0.50, 0.60]]
     for r in [0.00, 0.05, 0.10, 0.15]},
    index=["30%", "40%", "50%", "60%"])
print(table)
```

**Bảng 3.** Lợi nhuận sau CAC (USD) theo biên lợi nhuận gộp (dòng) và lãi suất chiết khấu năm (cột)

| Biên lợi nhuận | 0% | 5% | 10% | 15% |
| --- | --- | --- | --- | --- |
| 30% | −18,00 | −20,81 | −23,28 | −25,47 |
| 40% | 1,00 | −2,75 | −6,04 | −8,96 |
| 50% | 20,00 | 15,32 | 11,20 | 7,55 |
| 60% | 39,00 | 33,38 | 28,44 | 24,06 |

Ranh giới lãi lỗ nằm quanh biên 40–45%: không chiết khấu cần biên khoảng 39,5% ($75 / $190$) để hoà vốn, chiết khấu 10% cần khoảng 43,5%. Bảng này còn lạc quan vì giả định khách **chắc chắn** mua đủ ba lần; nếu xác suất quay lại chỉ 50%, giá trị kỳ vọng thấp hơn nhiều. Vấn đề không nằm ở chỗ "CAC $75 là cao". CAC là chi phí, nên thứ đem ra so với nó phải là lợi nhuận. Tỉ số LTV:CAC chỉ có nghĩa khi LTV tính theo lợi nhuận gộp có chiết khấu, như định nghĩa ở [bài về đo lường marketing](/blog/assess-for-success-marketing-analytics-and-measurement/).

### 5.4. E-commerce không hợp đồng: khi nào khách "rời đi"?

Công thức ở 5.2 cần $r_t$. Với thuê bao, khách huỷ gói là rời đi. Với e-commerce, một khách 4 tháng chưa mua có thể đã sang shop khác, cũng có thể chỉ chưa có nhu cầu: thời điểm khách "rời đi" không bao giờ quan sát được.

Schmittlein, Morrison và Colombo (1987) giải bài toán này bằng mô hình Pareto/NBD: mỗi khách mua theo một nhịp riêng khi còn hoạt động và có thể ngừng ở một thời điểm ẩn. Fader, Hardie và Lee (2005a) đề xuất BG/NBD, biến thể dễ ước lượng hơn nhiều (làm được cả trong Excel) và cho kết quả rất gần Pareto/NBD trong nhiều bối cảnh. Đầu vào chỉ gồm ba con số mỗi khách: **frequency** (số lần mua lặp, không tính lần đầu), **recency** (thời điểm lần mua lặp cuối, tính từ lần mua đầu) và **T** (thời gian từ lần mua đầu đến cuối kỳ quan sát). Đầu ra là số giao dịch kỳ vọng và xác suất khách còn hoạt động, P(alive).

Fader, Hardie và Lee (2005b) nối RFM (recency, frequency, monetary value) với CLV qua các đường đồng giá trị (iso-value curves), dùng Pareto/NBD cho dòng giao dịch và mô hình gamma-gamma cho giá trị mỗi giao dịch, kiểm tra trên giai đoạn holdout, với một cohort khách mới của CDNOW, một trang bán nhạc trực tuyến. Phân nhóm RFM được trình bày thêm ở [Data Mining](/blog/data-mining/).

<div class="callout callout-note">
<p class="callout-title">Liên hệ với survival analysis</p>

Bài toán này gần với survival analysis: khách chưa rời đi tới cuối kỳ quan sát là dữ liệu bị kiểm duyệt phải (right-censored), xác suất "còn sống" theo thời gian là survival function, nguy cơ rời đi tại mỗi thời điểm là hazard. Khi thời điểm rời đi quan sát được, như huỷ thuê bao, Kaplan–Meier và mô hình Cox dùng được trực tiếp. Trong e-commerce không hợp đồng, sự kiện "rời đi" không bao giờ được quan sát, nên cần mô hình biến ẩn như BG/NBD. Khi có nhãn churn rõ và nhiều biến giải thích, hồi quy logistic là lựa chọn đơn giản; xem [Statistic and Regression](/blog/statistic-and-regression/).

</div>

### 5.5. Ví dụ Python: BG/NBD và gamma-gamma trên dữ liệu CDNOW

Thư viện `lifetimes` (Davidson-Pilon, n.d.; phiên bản 0.11.3, giấy phép MIT) có sẵn bộ dữ liệu tóm tắt CDNOW gồm 2.357 khách, thời gian tính bằng tuần. Module dữ liệu của bản 0.11.3 dùng `pkg_resources`, thứ không còn trong setuptools 84.2.1, nên trên Python 3.12 cần cài kèm một bản setuptools cũ hơn: `pip install lifetimes==0.11.3 "setuptools<81"` (đã chạy được với setuptools 80.10.2). Một phương án Bayesian là `pymc-marketing` (PyMC Labs, n.d.; phiên bản 1.4.0, giấy phép Apache 2.0). Nền tảng pandas có ở [Data Science: Python](/blog/introduction-to-data-analysis-using-python/).

```python
from lifetimes import BetaGeoFitter, GammaGammaFitter
from lifetimes.datasets import load_cdnow_summary_data_with_monetary_value

# 1) Mỗi dòng một khách: frequency, recency, T (tuần), monetary_value (USD/giao dịch lặp)
summary = load_cdnow_summary_data_with_monetary_value()

# 2) BG/NBD: số giao dịch kỳ vọng và xác suất còn hoạt động
bgf = BetaGeoFitter(penalizer_coef=0.0).fit(summary["frequency"], summary["recency"], summary["T"])
print(bgf.params_.round(3))       # r 0.243, alpha 4.414, a 0.793, b 2.426
summary["p_alive"] = bgf.conditional_probability_alive(
    summary["frequency"], summary["recency"], summary["T"])

# 3) Gamma-gamma chỉ dùng khách có ít nhất một lần mua lặp
rep = summary[summary["frequency"] > 0]
ggf = GammaGammaFitter(penalizer_coef=0.0).fit(rep["frequency"], rep["monetary_value"])

# 4) CLV 12 tháng là doanh thu có chiết khấu (1%/tháng); freq="W" vì dữ liệu tính theo tuần
clv_rev = ggf.customer_lifetime_value(
    bgf, rep["frequency"], rep["recency"], rep["T"], rep["monetary_value"],
    time=12, discount_rate=0.01, freq="W")

# 5) Nhân biên lợi nhuận giả định trước khi so với CAC
clv_margin = clv_rev * 0.40
print(clv_margin.describe().round(2))   # 946 khách; trung vị 11.57, trung bình 24.50
```

Code đã chạy trên Python 3.12 với `lifetimes` 0.11.3, setuptools 80.10.2 và pandas 3.1.2. Ba điểm dễ sai: tham số `freq` phải khớp đơn vị thời gian của dữ liệu (dữ liệu theo tuần mà để mặc định theo ngày thì CLV sai hoàn toàn); `discount_rate` là lãi suất **theo tháng**, 0,01/tháng tương đương khoảng 12,7%/năm; và kết quả của `customer_lifetime_value` là **doanh thu** có chiết khấu, phải nhân biên lợi nhuận trước khi so với CAC.

![Xác suất khách còn hoạt động theo BG/NBD trên dữ liệu CDNOW, T = 38,9 tuần](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-3-02ce085e.webp)
*Hình 3. Xác suất khách còn hoạt động theo BG/NBD trên dữ liệu CDNOW, T = 38,9 tuần. Dòng dưới cùng là khách chưa mua lặp lần nào.*

Hình 3 cho thấy cách mô hình "nghĩ". Khách mua lặp 10 lần, lần cuối ở tuần 37, có P(alive) khoảng 0,90; khách cũng mua 10 lần nhưng lần cuối ở tuần 10 rồi im lặng gần 29 tuần có P(alive) gần 0, vì với nhịp mua dày như vậy, khoảng im lặng dài là tín hiệu mạnh rằng khách đã rời đi. Khách chỉ mua lặp một lần ở tuần 5 có P(alive) khoảng 0,32. Cùng một khoảng im lặng mang nghĩa khác nhau tuỳ nhịp mua trước đó. Quy tắc cứng kiểu "6 tháng không mua là mất khách" bỏ qua chuyện này. Hình cũng cho thấy một giới hạn của BG/NBD: khách chưa mua lặp luôn có P(alive) = 1, vì mô hình chỉ cho khách ngừng hoạt động ngay sau một lần mua lặp.

![Phân phối CLV 12 tháng (lợi nhuận gộp, biên 40% giả định, chiết khấu 1%/tháng) của 946 khách CDNOW có mua lặp](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-4-584f7f8f.webp)
*Hình 4. Phân phối CLV 12 tháng (lợi nhuận gộp, biên 40% giả định, chiết khấu 1%/tháng) của 946 khách CDNOW có mua lặp. Đường đứt: CAC giả định $20.*

Phân phối CLV lệch phải mạnh: trung vị khoảng $11,57, trung bình $24,50, gấp khoảng 2,1 lần; 10% khách có CLV cao nhất chiếm khoảng 46,8% tổng CLV dự báo của nhóm. Với CAC giả định $20, khoảng 32,7% khách mua lặp có CLV 12 tháng vượt CAC. Đây là dữ liệu bán nhạc cuối thập niên 1990 với biên lợi nhuận giả định, không phải chuẩn cho shop của bạn. Điều đáng mang về là hình dạng phân phối: lập ngân sách acquisition theo CLV trung bình sẽ đánh giá quá cao giá trị của một khách điển hình.

Trước khi dùng dự báo để ra quyết định, cần kiểm tra trên dữ liệu của chính shop: chia lịch sử giao dịch thành giai đoạn hiệu chỉnh (calibration) và giai đoạn kiểm tra (holdout), khớp mô hình trên giai đoạn đầu rồi so số giao dịch dự báo với số thật ở giai đoạn sau, như Fader et al. (2005b) đã làm với CDNOW. Hàm `calibration_and_holdout_data` trong `lifetimes.utils` lập sẵn bảng này từ bảng giao dịch có mã khách và ngày mua.

## 6. Bảng công thức chỉ số e-commerce

Bảng 4 ghi công thức, ví dụ đã tính lại (số minh hoạ) và lỗi hay gặp của các chỉ số thường đi cùng báo cáo loyalty.

**Bảng 4.** Công thức chỉ số và lỗi hay gặp

| Chỉ số | Công thức | Ví dụ | Lỗi hay gặp |
| --- | --- | --- | --- |
| CRR | (E − N) / S × 100; S: khách đầu kỳ, N: khách mới, E: khách cuối kỳ | S = 5.000, N = 500, 300 rời đi → E = 5.200; CRR = 94%; churn = 6% | Đọc CRR như mức hài lòng |
| CPA | Chi phí / số chuyển đổi | $10.000 / 400 đăng ký email = $25 | Không ghi chuyển đổi là hành động nào |
| CAC | Tổng chi phí sales, marketing / số khách trả tiền mới | ($10.000 + $2.000) / 100 = $120 | Chỉ tính chi phí quảng cáo |
| Product conversion rate | Người mua / người xem trang × 100 | 40 người mua 50 chiếc / 1.000 người xem = 4% | Lấy số đơn vị bán làm tử số |
| Return rate | Đơn vị bị trả / đơn vị bán × 100 | 5 / 50 = 10% | Coi trả hàng luôn là xấu |
| ROAS | Doanh thu từ quảng cáo / chi phí quảng cáo | 50 × giá bán $100 / $1.250 = 4 (4:1) | Nhân giá vốn; viết "$4" |
| QoQ | (Q này − Q trước) / Q trước × 100 | 87 / 101 = 86,14% → giảm 13,86% | Nhầm tỉ số với mức thay đổi |
| NPS | % promoter − % detractor | 60% − 15% = +45 | Viết "45%" |
| Net profit margin | Lợi nhuận ròng / doanh thu × 100 | $1.500 / $5.000 = 30% | Nhầm với biên gộp |
| AOV | Tổng giá trị đơn / số đơn | $12.000 / 300 = $40 | Dùng AOV thay CLV |

Ba dòng cần giải thích thêm. Với **CRR**, e-commerce không có sự kiện "huỷ", nên shop phải tự định nghĩa khách đang hoạt động (ví dụ có ít nhất một đơn trong 12 tháng) và giữ định nghĩa cố định giữa các kỳ; retention đo hành vi, không đo mức hài lòng. Với **return rate**, Petersen và Kumar (2009) cho thấy trả hàng không hẳn là điều xấu với quan hệ khách hàng, nên return rate cần đọc cùng doanh thu và lợi nhuận theo khách. Với **ROAS**, doanh thu là số đơn vị nhân **giá bán**, và ROAS là tỉ số không đơn vị; [bài về bán hàng trên store online](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) bàn thêm vì sao ROAS trung bình cao vẫn có thể đi cùng một khoản lỗ.

## 7. Các con số hay được trích về loyalty: con số nào có nguồn

Bài viết về customer service và loyalty hay mở đầu bằng một con số gây ấn tượng. Bảng 5 ghi tình trạng nguồn của các con số hay gặp tại thời điểm viết bài.

**Bảng 5.** Tình trạng nguồn của các con số hay được trích

| Con số | Nguồn truy được | Đánh giá |
| --- | --- | --- |
| 61% người tiêu dùng coi customer service "rất quan trọng" khi chọn và trung thành với thương hiệu | Báo cáo của Microsoft (2016) | Báo cáo của nhà cung cấp phần mềm; trang báo cáo không ghi cỡ mẫu |
| 77% người tiêu dùng mua từ thương hiệu chia sẻ giá trị với họ | *Meaningful Brands 2019* của Havas, qua tin báo ngành (MediaNews4U, 2019): 1.800 thương hiệu, 31 nước, 350.000 người trả lời | Nguồn thứ cấp, con số nằm trong lời phát biểu của đại diện Havas |
| Customer service đã vượt giá và sản phẩm thành yếu tố khác biệt chính | Chưa truy được | Không dùng như dữ kiện |
| Hơn 50% người mua online từng hối hận sau khi mua | Chưa truy được nguồn khớp | Không dùng như dữ kiện |
| Giữ khách rẻ hơn 5 lần; +5% retention → +25–95% lợi nhuận | Thường gán cho Reichheld và Bain; chưa đối chiếu bản gốc | Không dùng như dữ kiện; xem mục 3 |

Một dạng bằng chứng hay gặp khác là case study kiểu "gửi email xin lỗi kèm mã giảm giá sau sự cố giao hàng, phần lớn khách đã quay lại". Thiếu nhóm đối chứng thì không biết bao nhiêu khách đằng nào cũng quay lại: nếu bình thường 45% khách quay lại trong 3 tháng, thì 50% khách nhận email quay lại chỉ cho thấy email tạo thêm khoảng 5 điểm phần trăm, chưa trừ chi phí mã giảm giá.

## 8. Checklist loyalty cho shop nhỏ

1. **Định nghĩa khách đang hoạt động**, tính CRR và tỉ lệ mua lại 90 ngày theo cùng định nghĩa mỗi tháng.
2. **Tính CLV theo lợi nhuận gộp có chiết khấu** (Gupta et al., 2006), và so LTV:CAC theo cùng định nghĩa ở mọi báo cáo; chưa đủ dữ liệu cho BG/NBD thì bắt đầu bằng bảng độ nhạy như Bảng 3.
3. **Chương trình tích điểm**: điểm khởi đầu, thanh tiến độ, phần thưởng đạt được trong vài lần mua (Kivetz et al., 2006).
4. **Chương trình theo hạng**: hạng cao nhất đủ hiếm, ngưỡng theo phân phối chi tiêu thật (Drèze & Nunes, 2009).
5. **Thiết kế phần thưởng để kéo khách mua ít và vừa**, không chỉ thưởng khách vốn đã mua nhiều (Liu, 2007).
6. **Đo hiệu quả bằng holdout ngẫu nhiên**, không so thành viên với người ngoài (Leenheer et al., 2007).
7. **Nhắm ưu đãi giữ chân theo mức nhạy với can thiệp**, bắt đầu bằng một thử nghiệm nhỏ có nhóm đối chứng (Ascarza, 2018).
8. **Báo cáo NPS kèm phân phối 0–10, cỡ mẫu, CSAT và tỉ lệ mua lại**, đọc câu trả lời mở hằng tháng (Morgan & Rego, 2006; de Haan et al., 2015).

Email cảm ơn, xin đánh giá và nhắc mua lại được bàn ở [bài về email marketing](/blog/think-outside-the-inbox-email-marketing/), kể cả cách giữ holdout cho email. Công cụ AI tóm tắt được hàng trăm câu trả lời mở thành nhóm chủ đề. Trước khi kết luận, vẫn cần một người đọc lại một mẫu câu trả lời gốc.

## 9. Câu hỏi thường gặp

**NPS bao nhiêu là tốt?** Không có ngưỡng chung có cơ sở nghiên cứu. NPS khác nhau giữa các ngành, và với 50 câu trả lời, sai số khoảng ±20 điểm (mục 4.2). So NPS của shop với chính nó theo thời gian, cùng cách hỏi và kênh khảo sát, có ích hơn so với "chuẩn ngành".

**NPS có phải phần trăm không?** Không. NPS là hiệu của hai tỉ lệ, một điểm số từ −100 đến +100: viết +45, không viết 45%.

**CLV khác AOV thế nào?** AOV là giá trị trung bình một đơn. CLV là giá trị hiện tại của lợi nhuận từ mọi đơn khách sẽ mua, có tính xác suất khách rời đi. Hai shop cùng AOV $40 có thể có CLV rất khác nhau.

**Shop nhỏ có nên làm loyalty program?** Có thể, nếu chương trình nhắm được khách mua ít và vừa, chi phí thưởng đã tính vào biên lợi nhuận, và có holdout để đo. Chương trình chỉ thưởng cho khách đằng nào cũng mua thì làm giảm lợi nhuận.

## 10. Kết luận

Các công cụ loyalty phổ biến có tạo ra hoặc dự báo giá trị khách hàng, nhưng ít hơn và kèm nhiều điều kiện hơn cách chúng thường được giới thiệu. Loyalty program **có thể** tạo giá trị, chủ yếu qua hành vi mua của khách mua ít và vừa, với hiệu ứng thật nhỏ hơn nhiều so với phép so sánh thành viên với người ngoài. NPS là chỉ số theo dõi hữu ích nhưng không đủ làm chỉ số duy nhất. CLV chỉ dự báo được giá trị khi tính bằng lợi nhuận, xác suất khách còn hoạt động và chiết khấu; với e-commerce không hợp đồng, BG/NBD và gamma-gamma là điểm khởi đầu chạy được với vài dòng Python.

Việc làm được ngay trong tháng này: lấy danh sách đơn hàng 12 tháng, tính lại CLV của vài nhóm khách theo lợi nhuận gộp có chiết khấu như Bảng 3, rồi đặt nó cạnh CAC. Nếu đang chạy loyalty program, tách một nhóm holdout ngẫu nhiên trước đợt mời tiếp theo.

Trong loạt bài về digital marketing và e-commerce dựa trên bằng chứng, đi từ phễu marketing ở [bài đầu tiên](/blog/foundations-of-digital-marketing-and-e-commerce/) tới giá trị khách hàng, tư duy chung vẫn là một: phân biệt **tương quan** với **tác động tăng thêm**, và đo bằng lợi nhuận thay vì doanh thu.

## Tài liệu tham khảo

Ascarza, E. (2018). Retention futility: Targeting high-risk customers might be ineffective. *Journal of Marketing Research, 55*(1), 80–98. https://doi.org/10.1509/jmr.16.0163

Bain & Company. (n.d.). *Measuring your Net Promoter Score*. Net Promoter System. Truy cập ngày 11/11/2026, từ https://www.netpromotersystem.com/about/measuring-your-net-promoter-score/

Belli, A., O'Rourke, A.-M., Carrillat, F. A., Pupovac, L., Melnyk, V., & Napolova, E. (2022). 40 years of loyalty programs: How effective are they? Generalizations from a meta-analysis. *Journal of the Academy of Marketing Science, 50*(1), 147–173. https://doi.org/10.1007/s11747-021-00804-z

Davidson-Pilon, C. (n.d.). *Lifetimes* (Version 0.11.3) [Python package]. PyPI. https://pypi.org/project/lifetimes/

de Haan, E., Verhoef, P. C., & Wiesel, T. (2015). The predictive ability of different customer feedback metrics for retention. *International Journal of Research in Marketing, 32*(2), 195–206. https://doi.org/10.1016/j.ijresmar.2015.02.004

Drèze, X., & Nunes, J. C. (2009). Feeling superior: The impact of loyalty program structure on consumers' perceptions of status. *Journal of Consumer Research, 35*(6), 890–905. https://doi.org/10.1086/593946

Fader, P. S., Hardie, B. G. S., & Lee, K. L. (2005a). "Counting your customers" the easy way: An alternative to the Pareto/NBD model. *Marketing Science, 24*(2), 275–284. https://doi.org/10.1287/mksc.1040.0098

Fader, P. S., Hardie, B. G. S., & Lee, K. L. (2005b). RFM and CLV: Using iso-value curves for customer base analysis. *Journal of Marketing Research, 42*(4), 415–430. https://doi.org/10.1509/jmkr.2005.42.4.415

Gupta, S., Hanssens, D., Hardie, B., Kahn, W., Kumar, V., Lin, N., Ravishanker, N., & Sriram, S. (2006). Modeling customer lifetime value. *Journal of Service Research, 9*(2), 139–155. https://doi.org/10.1177/1094670506293810

Gupta, S., Lehmann, D. R., & Stuart, J. A. (2004). Valuing customers. *Journal of Marketing Research, 41*(1), 7–18. https://doi.org/10.1509/jmkr.41.1.7.25084

Keiningham, T. L., Cooil, B., Aksoy, L., Andreassen, T. W., & Weiner, J. (2007). The value of different customer satisfaction and loyalty metrics in predicting customer retention, recommendation, and share-of-wallet. *Managing Service Quality: An International Journal, 17*(4), 361–384. https://doi.org/10.1108/09604520710760526

Keiningham, T. L., Cooil, B., Andreassen, T. W., & Aksoy, L. (2007). A longitudinal examination of Net Promoter and firm revenue growth. *Journal of Marketing, 71*(3), 39–51. https://doi.org/10.1509/jmkg.71.3.039

Kivetz, R., Urminsky, O., & Zheng, Y. (2006). The goal-gradient hypothesis resurrected: Purchase acceleration, illusionary goal progress, and customer retention. *Journal of Marketing Research, 43*(1), 39–58. https://doi.org/10.1509/jmkr.43.1.39

Lambrecht, A., & Tucker, C. (2013). When does retargeting work? Information specificity in online advertising. *Journal of Marketing Research, 50*(5), 561–576. https://doi.org/10.1509/jmr.11.0503

Leenheer, J., van Heerde, H. J., Bijmolt, T. H. A., & Smidts, A. (2007). Do loyalty programs really enhance behavioral loyalty? An empirical analysis accounting for self-selecting members. *International Journal of Research in Marketing, 24*(1), 31–47. https://doi.org/10.1016/j.ijresmar.2006.10.005

Lewis, M. (2004). The influence of loyalty programs and short-term promotions on customer retention. *Journal of Marketing Research, 41*(3), 281–292. https://doi.org/10.1509/jmkr.41.3.281.35986

Liu, Y. (2007). The long-term impact of loyalty programs on consumer purchase behavior and loyalty. *Journal of Marketing, 71*(4), 19–35. https://doi.org/10.1509/jmkg.71.4.019

MediaNews4U. (2019, February 21). *77% of consumers buy brands who share their values: Havas Meaningful Brands® 2019*. Truy cập ngày 11/11/2026, từ https://www.medianews4u.com/77-of-consumers-buy-brands-who-share-their-values-havas-meaningful-brands-2019/

Microsoft. (2016). *2016 State of Global Customer Service Report*. destinationCRM. Truy cập ngày 11/11/2026, từ https://www.destinationcrm.com/BestPractices/6636-2016-STATE-OF-GLOBAL-CUSTOMER-SERVICE-REPORT.htm

Morgan, N. A., & Rego, L. L. (2006). The value of different customer satisfaction and loyalty metrics in predicting business performance. *Marketing Science, 25*(5), 426–439. https://doi.org/10.1287/mksc.1050.0180

Petersen, J. A., & Kumar, V. (2009). Are product returns a necessary evil? Antecedents and consequences. *Journal of Marketing, 73*(3), 35–51. https://doi.org/10.1509/jmkg.73.3.035

PyMC Labs. (n.d.). *pymc-marketing* (Version 1.4.0) [Python package]. PyPI. https://pypi.org/project/pymc-marketing/

Reichheld, F. F. (2003). The one number you need to grow. *Harvard Business Review, 81*(12), 46–54, 124. https://hbr.org/2003/12/the-one-number-you-need-to-grow

Reinartz, W. J., & Kumar, V. (2000). On the profitability of long-life customers in a noncontractual setting: An empirical investigation and implications for marketing. *Journal of Marketing, 64*(4), 17–35. https://doi.org/10.1509/jmkg.64.4.17.18077

Schmittlein, D. C., Morrison, D. G., & Colombo, R. (1987). Counting your customers: Who are they and what will they do next? *Management Science, 33*(1), 1–24. https://doi.org/10.1287/mnsc.33.1.1
