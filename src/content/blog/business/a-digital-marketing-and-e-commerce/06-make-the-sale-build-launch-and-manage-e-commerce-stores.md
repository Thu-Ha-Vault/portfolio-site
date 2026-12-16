---
title: >-
  Bỏ giỏ hàng, review và ROAS biên: điều gì thật sự giúp shop online bán được
  hàng
type: article
tags:
  - article
  - business
  - e-commerce
  - conversion-optimization
  - advertising-economics
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 06 - Make the Sale -
  Build, Launch, and Manage E-commerce Stores.md
url: /blog/make-the-sale-build-launch-and-manage-e-commerce-stores/
topic: business
updated: '2026-12-02'
date: '2026-12-02'
status: draft
order: 6
translationUrl: /en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/
translationTitle: >-
  Cart Abandonment, Reviews, and Marginal ROAS: What Actually Makes an Online
  Store Sell
description: >-
  Tỉ lệ bỏ giỏ 70% đo gì, vì sao khách bỏ giỏ, review và remarketing tác động
  đến đâu, và cách đặt ngân sách quảng cáo theo ROAS biên, có code Python.
isIndex: false
---
Tỉ lệ bỏ giỏ hàng (cart abandonment rate) trung bình khoảng 70%: Baymard Institute tính ra 70,22% từ 50 nghiên cứu ngành, và lý do bỏ đơn lớn nhất là chi phí phát sinh, được 40% người trả lời chọn. Phần shop sửa được nằm chủ yếu ở bước thanh toán (checkout); review và remarketing có tác dụng, nhưng theo nghiên cứu, hiệu ứng trung bình nhỏ hơn và phụ thuộc bối cảnh hơn nhiều so với những gì quảng cáo dịch vụ thường hứa. Với ngân sách quảng cáo, chỉ số quyết định là ROAS biên chứ không phải ROAS trung bình: chi thêm chỉ có lãi khi ROAS biên từ 1 ÷ biên lợi nhuận gộp trở lên, tức từ 2 trở lên nếu biên gộp là 50%. Bài này dành cho chủ shop online nhỏ, marketer chạy Google Shopping hoặc Performance Max và người học marketing số, kèm code Python để bạn tự tính lại.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- "70% bỏ giỏ" là trung bình không trọng số của 50 nghiên cứu (2006–2025), dao động 55–84%, không phải 70% doanh thu bị mất (Baymard Institute, 2026).
- Review làm tăng doanh số, nhưng tương quan trung bình giữa eWOM và doanh số chỉ là 0,091 (Babić Rosario et al., 2016).
- Quảng cáo dynamic retargeting trung bình kém hơn quảng cáo chung, trừ khi khách đã có sở thích cụ thể (Lambrecht & Tucker, 2013).
- Hãy đặt ngân sách theo ROAS biên và biên lợi nhuận gộp: ROAS trung bình 1,6 vẫn có thể đi cùng một khoản lỗ.

</div>

## 1. Bỏ giỏ hàng là gì, và con số 70% đo cái gì

Bỏ giỏ hàng là khi khách đã thêm sản phẩm vào giỏ, hoặc đã bắt đầu thanh toán, rồi rời đi mà không hoàn tất đơn. Tỉ lệ bỏ giỏ thường tính bằng 1 trừ tỉ số giữa số đơn hoàn tất và số giỏ được tạo. Shop có 1.000 giỏ và 300 đơn trong cùng kỳ thì tỉ lệ bỏ giỏ là 70%. Sơ đồ dưới đây tách hai chỗ khách rời đi, vì nguyên nhân và cách xử lý ở hai chỗ khác nhau.

```mermaid
flowchart TB
    A[Lượt truy cập] --> B[Trang sản phẩm]
    B --> C[Thêm vào giỏ]
    C --> D[Checkout]
    C -.-> X[Rời đi: chỉ xem, so giá, lưu đồ]
    D --> E[Đơn hoàn tất]
    D -.-> Y[Rời đi: phí phát sinh, bắt buộc tạo tài khoản, form dài, lo bảo mật]
```

Con số "khoảng 70%" đến từ Baymard Institute, một tổ chức nghiên cứu trải nghiệm người dùng trong thương mại điện tử. Trang thống kê của Baymard (cập nhật ngày 28/10/2026) ghi tỉ lệ bỏ giỏ trung bình là 70,22%. Đây là **trung bình không trọng số** của 50 nghiên cứu ngành công bố từ 2006 đến 2025, và từng nghiên cứu cho kết quả từ 55% đến 84% (Baymard Institute, 2026). Không trọng số nghĩa là một nghiên cứu trên vài nghìn phiên mua sắm và một nghiên cứu trên hàng triệu phiên được tính ngang nhau.

Con số này không có nghĩa là 70% doanh thu tiềm năng bị mất. Các nghiên cứu được gộp không dùng cùng một định nghĩa: có nghiên cứu tính từ lúc thêm vào giỏ, có nghiên cứu tính từ lúc bắt đầu checkout. Nhiều người bỏ giỏ cũng chưa từng định mua ngay; cũng theo Baymard, 42% người mua online ở Mỹ nói họ "chỉ đang xem, chưa sẵn sàng mua". Và giỏ hàng còn được dùng như danh sách lưu đồ, công cụ so giá hay cách xem phí ship. Một giỏ bị bỏ vì thế chưa chắc là một đơn bị mất.

<div class="callout callout-warning">
<p class="callout-title">Ba loại số liệu trong bài</p>

Bài dùng ba loại nguồn với độ tin cậy khác nhau: **nghiên cứu học thuật có bình duyệt** (field experiment, meta-analysis), **khảo sát và tổng hợp của tổ chức ngành** (Baymard Institute, Spiegel Research Center), và **số liệu do chính nền tảng quảng cáo công bố** về sản phẩm của họ (Google). Loại thứ ba cho biết nền tảng nói gì, nhưng không phải bằng chứng độc lập.

</div>

## 2. Vì sao khách bỏ giỏ và cách giảm ma sát checkout

### 2.1. Lý do bỏ giỏ theo khảo sát của Baymard

Baymard hỏi người mua online ở Mỹ vì sao họ bỏ đơn trong lúc thanh toán, sau khi đã loại nhóm "chỉ đang xem". Bảng 1 xếp các lý do theo tỉ lệ người chọn. Một người có thể chọn nhiều lý do nên tổng vượt 100%.

**Bảng 1.** Lý do bỏ đơn trong lúc checkout (đã loại nhóm "chỉ đang xem"). Nguồn: Baymard Institute (2026), truy cập 11/11/2026.

| Lý do | Tỉ lệ |
|---|---|
| Chi phí phát sinh quá cao (ship, thuế, phí) | 40% |
| Giao hàng quá chậm | 20% |
| Không tin site với thông tin thẻ | 19% |
| Bắt buộc tạo tài khoản | 18% |
| Checkout quá dài hoặc phức tạp | 17% |
| Lỗi website hoặc website bị sập | 17% |
| Chính sách đổi trả không hài lòng | 13% |
| Không thấy hoặc không tính được tổng chi phí trước | 12% |
| Thẻ bị từ chối | 10% |
| Không đủ phương thức thanh toán | 9% |

Lý do lớn nhất là tiền. Khoảng 4/10 người bỏ đơn vì phí phát sinh, gấp đôi lý do đứng thứ hai. Sáu trong mười lý do nằm hoàn toàn trong tay shop: phí hiện muộn, bắt buộc tài khoản, form dài, lỗi site, chính sách đổi trả, ít phương thức thanh toán.

Dữ liệu này là tự báo cáo: người trả lời chọn lý do nghe hợp lý, có thể khác lý do thật. Trang công bố không ghi cỡ mẫu và năm khảo sát, nên bài trích kèm ngày truy cập.

### 2.2. Nghiên cứu học thuật nói gì

Rajamma, Paswan và Hossain (2009) khảo sát tự điền qua internet với người đã mua online ít nhất một lần trong năm trước, để tìm yếu tố dẫn đến xu hướng bỏ giỏ ở **bước hoàn tất giao dịch**. Bất tiện khi giao dịch (perceived transaction inconvenience) là yếu tố dự báo chính; rủi ro cảm nhận (perceived risk) cũng làm tăng xu hướng bỏ giỏ. Thời gian chờ cảm nhận (perceived waiting time) cũng là yếu tố dự báo, nhưng liên hệ **âm** với xu hướng bỏ giỏ. Kết quả này ngược trực giác và tóm tắt của bài không giải thích cơ chế, nên đừng suy ra rằng checkout chậm cũng không sao. Hai kết quả còn lại khớp với khảo sát của Baymard.

Một hướng nghiên cứu khác hỏi giỏ hàng được dùng vào việc gì ngoài việc mua. Close và Kukar-Kinney (2010) đặt đúng câu hỏi này trong bài "Beyond buying: Motivations behind consumers' online shopping cart use". Nếu giỏ hàng là công cụ lưu đồ và so giá, tỉ lệ bỏ giỏ không thể, và cũng không nên, bị kéo về 0.

### 2.3. Sửa gì trước

Với một shop nhỏ, nên bắt đầu từ thứ rẻ nhất mà nhắm đúng lý do lớn nhất:

1. **Hiện tổng chi phí (ship, thuế, phí) càng sớm càng tốt**, lý tưởng là ngay trên trang sản phẩm hoặc trong giỏ, có công cụ ước tính phí ship theo địa chỉ.
2. **Cho mua không cần tài khoản** (guest checkout).
3. **Rút gọn form checkout**: bỏ trường không cần cho việc giao hàng, tự điền địa chỉ, chia bước rõ ràng.
4. **Tăng tín hiệu tin cậy** ở bước thanh toán: cổng thanh toán quen thuộc, thông tin liên hệ thật.
5. **Ghi rõ thời gian giao hàng và chính sách đổi trả** trước khi khách nhập thông tin thanh toán.

Đo từng thay đổi bằng tỉ lệ hoàn tất ở bước checkout, tốt nhất là bằng A/B test.

## 3. Review ảnh hưởng doanh số đến đâu

Sau checkout, đòn bẩy được nhắc nhiều nhất là review, hay rộng hơn là truyền miệng điện tử (electronic word of mouth, eWOM). Câu hỏi đáng hỏi là tác dụng của nó lớn đến đâu và trong điều kiện nào.

### 3.1. Bằng chứng gốc: sách trên Amazon và Barnes & Noble

Nghiên cứu được trích nhiều nhất về review là của Chevalier và Mayzlin (2006). Hai tác giả so sánh doanh số tương đối của **cùng một cuốn sách** trên Amazon và Barnes & Noble theo thời gian. Cách làm này gần với difference-in-differences. Chất lượng, độ nổi tiếng hay đợt quảng bá của cuốn sách giống nhau ở cả hai site, nên khác biệt còn lại giữa hai site có thể gắn cho khác biệt về review.

Review ở cả hai site phần lớn là tích cực, và Amazon có nhiều review hơn, review dài hơn. Khi review của một cuốn sách tốt lên trên một site, doanh số tương đối của cuốn sách đó trên site đó tăng. Ở phần lớn mẫu, một review một sao tác động mạnh hơn một review năm sao: tin xấu nặng hơn tin tốt. Dữ liệu về độ dài review còn gợi ý rằng khách đọc nội dung chứ không chỉ nhìn điểm sao.

Sách là mặt hàng giá thấp và có nhiều review. Kết quả này không tự động áp dụng cho shop nhỏ bán hàng có ít review.

### 3.2. Meta-analysis: tác động trung bình là bao nhiêu

You, Vadakkepatt và Joshi (2015) gộp 51 nghiên cứu, gồm 339 elasticity theo **volume** (số lượng review) và 271 elasticity theo **valence** (điểm trung bình, mức tích cực). Elasticity trung bình theo volume là 0,236, theo valence là 0,417. Elasticity cao hơn với sản phẩm dùng riêng tư, sản phẩm khó dùng thử trước khi mua, ngành ít cạnh tranh, và khi review nằm trên site review độc lập thay vì trên chính site bán hàng.

Babić Rosario và cộng sự (2016) gộp 1.532 effect size từ 96 nghiên cứu, trên 40 nền tảng và 26 nhóm sản phẩm. Tương quan trung bình giữa eWOM và doanh số là 0,091: dương, nhưng nhỏ. Volume tác động mạnh hơn valence. Review tiêu cực không phải lúc nào cũng làm giảm doanh số. Thứ làm giảm doanh số là **độ phân tán** cao, tức các review mâu thuẫn nhau mạnh.

<div class="callout callout-note">
<p class="callout-title">Elasticity và tương quan khác nhau thế nào</p>

Elasticity trả lời câu hỏi: biến A tăng 1% thì doanh số tăng bao nhiêu %. Elasticity 0,236 theo volume nghĩa là số review tăng 10% gắn với doanh số tăng khoảng 2,4%. Tương quan đo mức hai biến đi cùng nhau, từ −1 đến 1, và không có đơn vị. Tương quan 0,091 cho biết review và doanh số có đi cùng nhau, nhưng phần lớn biến động doanh số đến từ yếu tố khác. Hai meta-analysis dùng hai thước đo khác nhau, nên không thể nói nghiên cứu nào "mạnh hơn".

</div>

### 3.3. Báo cáo của Spiegel Research Center

Các con số kiểu "review làm conversion tăng nhiều lần" thường truy về báo cáo của Spiegel Research Center (2017), thuộc Medill, Northwestern University. Báo cáo ghi: sản phẩm có 5 review có khả năng được mua cao hơn 270% so với sản phẩm không có review; hiển thị review làm conversion tăng 190% với sản phẩm giá thấp và 380% với sản phẩm giá cao; khả năng mua đạt đỉnh khi điểm trung bình nằm trong khoảng 4,0–4,7 sao, rồi giảm khi điểm tiến gần 5,0.

Đây là báo cáo của một trung tâm nghiên cứu đại học, không qua bình duyệt, và trang công bố không nêu nguồn dữ liệu hay phương pháp. Các con số dạng "+270%" lại là so sánh giữa sản phẩm có và không có review, nên vướng đúng vấn đề đã nói ở mục 3.1: sản phẩm bán chạy tự nhiên có nhiều review hơn.

Dù vậy, hai hàm ý thực hành của báo cáo khớp với meta-analysis và khá an toàn để dùng. Vài review đầu tiên quan trọng nhất, vì chúng đưa sản phẩm từ "không có review" sang "có review", phù hợp với kết quả volume tác động mạnh. Và điểm 5,0 tuyệt đối có thể kém tin hơn 4,5, vì khách nghi review đã được chọn lọc.

## 4. Remarketing khách bỏ giỏ: khi nào có tác dụng

Remarketing (hay retargeting) là hiển thị quảng cáo cho người đã ghé site. Dynamic remarketing hiện đúng sản phẩm khách đã xem hoặc bỏ trong giỏ. Nghe hợp lý, nhưng field experiment cho kết quả phức tạp hơn. Nếu bạn đã đọc về [retargeting trên mạng xã hội](/blog/from-likes-to-leads-interact-with-customers-online/), mục này bổ sung phần bằng chứng thực nghiệm.

### 4.1. Dynamic retargeting trung bình kém hơn quảng cáo chung

Lambrecht và Tucker (2013) làm field experiment với một công ty du lịch trực tuyến, so sánh quảng cáo dynamic retargeting (hiện đúng sản phẩm khách đã xem) với quảng cáo chung của thương hiệu. Trung bình, dynamic retargeting **kém hiệu quả hơn** quảng cáo chung. Khi khách đã có dấu hiệu sở thích cụ thể, ví dụ đã vào site review để so sánh lựa chọn, dynamic retargeting không còn kém hơn. Tác giả giải thích bằng mức độ cụ thể của sở thích. Lúc mới tìm hiểu, khách nghĩ về sản phẩm ở mức khái quát và phản ứng tốt hơn với thông tin khái quát. Khi sở thích đã thu hẹp, quảng cáo nhắc đúng sản phẩm mới phát huy tác dụng.

### 4.2. Thời điểm và vị trí

Bleier và Eisenbeiss (2015) chạy hai field experiment lớn và hai thí nghiệm lab về banner cá nhân hoá. Banner cá nhân hoá cao (hiện đúng sản phẩm) hiệu quả nhất **ngay sau** lần ghé shop, rồi mất hiệu quả nhanh; banner cá nhân hoá vừa phải bền hơn theo thời gian. Với hiệu quả view-through, tức khách thấy banner rồi sau đó tự vào site, cá nhân hoá chỉ giúp trên những site hợp với mục đích duyệt web của khách lúc đó. Trên site không hợp, nó làm giảm hiệu quả.

Gộp hai nghiên cứu lại, dynamic remarketing có ích khi khách đã có sở thích cụ thể, khi quảng cáo xuất hiện sớm sau lượt ghé, và khi vị trí hiển thị hợp với ngữ cảnh.

### 4.3. Triggered email cho khách bỏ duyệt

Email kích hoạt theo hành vi (triggered email) có bằng chứng thực nghiệm rõ hơn. Goic, Rojas và Saavedra (2021) nghiên cứu khách bỏ duyệt (browse abandonment), tức khách xem sản phẩm rồi rời đi, của một nhà bán lẻ đa kênh. Khoảng một nửa mẫu được chọn ngẫu nhiên để nhận email, nửa còn lại không nhận. Vì chia ngẫu nhiên, khác biệt giữa hai nhóm có thể đọc như tác động nhân quả của email. Nhóm nhận email tăng doanh thu ở kênh online và trong danh mục được nhắc. Retargeting dựa trên lịch sử duyệt dài hơn gắn với conversion lớn hơn, nghĩa là email càng dựa trên hiểu biết về khách thì càng có tác dụng.

Shop nhỏ dùng được ngay thiết kế này: thay vì gửi email nhắc giỏ cho tất cả, hãy giữ lại một nhóm ngẫu nhiên không nhận email để biết phần doanh thu email thật sự tạo thêm. Cách thiết kế chuỗi email được bàn kỹ hơn ở bài về [email marketing](/blog/think-outside-the-inbox-email-marketing/).

### 4.4. Vì sao báo cáo remarketing không phải bằng chứng nhân quả

Người bị remarketing đã ghé site, đã thêm vào giỏ, tức đã có ý định mua cao. So sánh "người thấy quảng cáo" với "người không thấy" vì vậy bị selection bias: nhiều người trong số đó vẫn sẽ quay lại mua mà không cần quảng cáo. Vấn đề này được giải thích kỹ trong khung [suy luận nhân quả](/blog/causal-inference/).

Đo đúng thì khó và tốn. Lewis và Rao (2015) phân tích 25 field experiment quảng cáo trực tuyến quy mô lớn và thấy khoảng tin cậy của ROI trung vị rộng hơn 100 điểm phần trăm. Ngay cả thí nghiệm lớn cũng khó phân biệt một chiến dịch có lãi với một chiến dịch lỗ. Johnson, Lewis và Nubbemeyer (2017) đề xuất ghost ads: ghi nhận những người trong nhóm đối chứng lẽ ra đã thấy quảng cáo, giúp đo rẻ và chính xác hơn. Với shop nhỏ, cách thực tế nhất là nhóm holdout ngẫu nhiên. Tách ngẫu nhiên một phần danh sách remarketing không nhận quảng cáo rồi so doanh thu hai nhóm; tỉ lệ tách tuỳ cỡ mẫu và độ nhiễu. Chi tiết về holdout và iROAS có trong bài [đo lường marketing](/blog/assess-for-success-marketing-analytics-and-measurement/).

## 5. Ngân sách quảng cáo: lợi suất giảm dần, ROAS biên và giá vốn

### 5.1. ROAS, ROAS biên và điểm lợi suất giảm dần

ROAS (return on ad spend) là doanh thu từ quảng cáo chia cho chi phí quảng cáo. Doanh thu ở đây tính theo **giá bán** (xem ví dụ bộ vest ở mục 5.2). ROAS không trừ giá vốn, nên ROAS lớn hơn 1 chưa có nghĩa là có lãi.

ROAS biên (marginal ROAS) là doanh thu tăng thêm chia cho chi phí tăng thêm khi bạn nâng ngân sách một bậc: ΔR ÷ ΔS. Quy luật lợi suất giảm dần (law of diminishing returns) trong quảng cáo nói rằng, khi các yếu tố khác giữ nguyên, mỗi đồng chi thêm thường mang về ít doanh thu hơn đồng trước. Khi ra quyết định, **điểm lợi suất giảm dần** là mức chi mà tại đó ROAS biên giảm xuống bằng ngưỡng hoà vốn. Nếu chưa tính giá vốn, ngưỡng đó là 1, và đó là chỗ doanh thu trừ chi phí quảng cáo đạt lớn nhất. Chỗ này khác chỗ ROAS trung bình cao nhất, vốn thường nằm ngay ở mức chi đầu tiên.

**Bảng 2.** Bảng minh hoạ (số liệu giả định): ROAS trung bình, ROAS biên và lợi nhuận đóng góp theo biên lợi nhuận gộp. Đơn vị USD.

| Chi QC | Doanh thu | ROAS TB | ROAS biên | Lãi, biên gộp 100% | 60% | 50% | 30% |
|---|---|---|---|---|---|---|---|
| 0 | 0 | – | – | 0 | 0 | 0 | 0 |
| 5.000 | 10.000 | 2,00 | 2,0 | 5.000 | 1.000 | 0 | −2.000 |
| 10.000 | 19.000 | 1,90 | 1,8 | 9.000 | **1.400** | −500 | −4.300 |
| 15.000 | 27.000 | 1,80 | 1,6 | 12.000 | 1.200 | −1.500 | −6.900 |
| 20.000 | 34.000 | 1,70 | 1,4 | 14.000 | 400 | −3.000 | −9.800 |
| 25.000 | 40.000 | 1,60 | 1,2 | **15.000** | −1.000 | −5.000 | −13.000 |
| 30.000 | 44.000 | 1,47 | 0,8 | 14.000 | −3.600 | −8.000 | −16.800 |
| 35.000 | 46.000 | 1,31 | 0,4 | 11.000 | −7.400 | −12.000 | −21.200 |
| 40.000 | 47.000 | 1,18 | 0,2 | 7.000 | −11.800 | −16.500 | −25.900 |

Hãy nhìn hai cột ROAS. ROAS trung bình giảm chậm, từ 2,0 xuống 1,18, và luôn lớn hơn 1. Chỉ nhìn cột này, mức chi nào cũng có vẻ "có lời". ROAS biên giảm nhanh hơn nhiều, từ 2,0 xuống 0,2. Bậc từ 25.000 lên 30.000 USD có ROAS biên 0,8: 5.000 USD chi thêm chỉ mang về 4.000 USD doanh thu, kể cả khi hàng không tốn đồng giá vốn nào.

![ROAS trung bình và ROAS biên theo mức chi quảng cáo trong bảng minh hoạ (số liệu giả định)](/vault-assets/bv-06-make-the-sale-build-launch-and-manage-1-717762d4.webp)
*Hình 1. ROAS trung bình và ROAS biên theo mức chi quảng cáo trong bảng minh hoạ (số liệu giả định).*

Nếu "lợi nhuận" chỉ là doanh thu trừ chi phí quảng cáo (cột biên gộp 100%), mức tốt nhất là 25.000 USD với 15.000 USD. Cột này ngầm giả định hàng không có giá vốn, điều không shop bán lẻ nào gặp.

### 5.2. Thêm giá vốn: khi nào quảng cáo thật sự có lãi

Gọi m là biên lợi nhuận gộp (gross margin), tức phần doanh thu còn lại sau khi trừ giá vốn hàng bán. Lợi nhuận đóng góp của quảng cáo là:

$$\pi(S) = m \cdot R(S) - S$$

Chi thêm một bậc có lãi khi phần lợi nhuận gộp tăng thêm lớn hơn chi phí tăng thêm, tức $m \cdot \Delta R \geq \Delta S$, hay:

$$\text{ROAS biên} \geq \frac{1}{m}$$

$1 \div m$ là **ROAS hoà vốn**. Với biên gộp 60%, ROAS hoà vốn là 1,67; với 50% là 2; với 30% là 3,33. Áp vào Bảng 2:

- **Biên gộp 100%** (không có giá vốn): tối ưu ở 25.000 USD, lãi 15.000 USD.
- **Biên gộp 60%**: tối ưu ở 10.000 USD, lãi chỉ 1.400 USD. Từ 25.000 USD trở lên, mức chi nào cũng lỗ, dù ROAS trung bình ở đó vẫn là 1,6.
- **Biên gộp 50%**: bậc đầu tiên có ROAS biên đúng bằng 2,0 = 1 ÷ 0,5, nên lãi ở 5.000 USD bằng 0, như khi không chi đồng nào. Mọi mức chi cao hơn đều lỗ.
- **Biên gộp 30–40%**: mọi mức chi trong bảng đều lỗ.

Cùng một đường doanh thu, mức chi tối ưu đi từ 25.000 USD về 0 chỉ vì biên lợi nhuận gộp thay đổi. Đoạn code dưới đây (đã chạy với pandas) tính lại Bảng 2 và mức tối ưu theo từng biên gộp.

```python
import pandas as pd

# Bảng minh hoạ (số liệu giả định), đơn vị USD
df = pd.DataFrame({
    "spend":   [0, 5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000],
    "revenue": [0, 10000, 19000, 27000, 34000, 40000, 44000, 46000, 47000],
})
df["roas_tb"] = df.revenue / df.spend.where(df.spend > 0)       # ROAS trung bình
df["roas_bien"] = df.revenue.diff() / df.spend.diff()           # ROAS biên mỗi bậc

for m in [1.0, 0.6, 0.5, 0.3]:                                   # biên lợi nhuận gộp
    lai = m * df.revenue - df.spend                              # lợi nhuận đóng góp
    i = lai.idxmax()
    print(f"biên gộp {m:.0%}: ROAS hoà vốn {1/m:.2f}, "
          f"chi tối ưu {df.spend[i]:,} USD, lãi {lai[i]:,.0f} USD")
print(df.round(3).to_string(index=False))
```

<div class="callout callout-example">
<p class="callout-title">Ví dụ: bộ vest có ROAS 8</p>

Một shop bán vest may đo giá 800 USD, chi 45.000 USD quảng cáo trong sáu tháng và thu 360.000 USD từ khách đến qua quảng cáo, ROAS bằng 8. Giả định biên lợi nhuận gộp của dòng sản phẩm là 50%. ROAS hoà vốn khi đó là 1 ÷ 0,5 = 2, và ROAS trung bình 8 cao hơn nhiều. Câu hỏi cho kỳ tiếp theo lại khác: nếu tăng ngân sách thêm một bậc, phần doanh thu tăng thêm có còn gấp ít nhất 2 lần phần chi tăng thêm không. ROAS trung bình 8 không trả lời được câu đó.

</div>

ROAS trung bình cao che mất ROAS biên thấp. Đó là "cái bẫy ROAS": một chiến dịch có ROAS trung bình 4 vẫn có thể đang đốt tiền ở 20% ngân sách cuối cùng.

### 5.3. Target bid, bid increase và Maximize conversion value

**Doanh thu mỗi click** (revenue-per-click) là doanh thu trung bình từ mỗi click quảng cáo trả tiền. Công thức thường dùng:

$$\text{Target bid} = \frac{\text{doanh thu mỗi click}}{\text{ROAS mục tiêu}}$$

Với doanh thu mỗi click 2 USD và ROAS mục tiêu 160% (1,6), target bid là 2 ÷ 1,6 = 1,25 USD. Công thức này giữ ROAS **trung bình** của từ khoá bằng mục tiêu. Vậy việc khó là chọn ROAS mục tiêu. Theo mục 5.2, ROAS mục tiêu nên xuất phát từ biên lợi nhuận (ROAS hoà vốn = 1 ÷ biên gộp, cộng thêm phần lãi mong muốn), không chỉ từ hiệu suất mấy tuần gần đây. Đặt ROAS mục tiêu 1,6 cho hàng có biên gộp 50% nghĩa là chấp nhận lỗ trên mỗi đơn từ quảng cáo.

Ngày lễ, khi doanh thu mỗi click dự kiến tăng, mức tăng giá thầu tính theo:

$$\text{Bid increase} = \frac{\text{doanh thu mỗi click dự báo} - \text{doanh thu mỗi click trung bình}}{\text{doanh thu mỗi click trung bình}} \times 100\%$$

Ví dụ (5 − 2) ÷ 2 × 100% = 150%. Doanh thu mỗi click dự báo là ước lượng, nên giá thầu tính ra cũng có sai số.

Chiến lược đặt giá thầu tự động **Maximize conversion value** tối đa hoá tổng giá trị chuyển đổi (conversion value) trong ngân sách; khi bạn đặt thêm target ROAS, chiến lược hoạt động như Target ROAS. Khi **không** đặt target ROAS, chiến lược sẽ cố tiêu hết ngân sách ngày trung bình (Google, n.d.). Với chiến lược này, con số ngân sách bạn nhập chính là quyết định về ROAS biên. Đặt ngân sách quá cao thì hệ thống sẽ đi xuống phần đuôi của đường đáp ứng, nơi ROAS biên thấp.

### 5.4. Dựng response curve bằng Python

Để biết ROAS biên giữa các bậc của Bảng 2, bạn có thể khớp một đường đáp ứng (response curve) liên tục rồi lấy đạo hàm. Hai dạng hàm lõm, bão hoà dần, hay được dùng:

- **Michaelis–Menten**: $R(S) = \dfrac{V \cdot S}{K + S}$, với V là doanh thu tối đa (tiệm cận) và K là mức chi cho ra một nửa V.
- **Bão hoà mũ**: $R(S) = a\,(1 - e^{-bS})$, với a là tiệm cận và b là tốc độ bão hoà.

Sinh học khớp đường dose–response theo đúng cách này. Ritz và Streibig (2005) dùng nonlinear least squares để khớp các mô hình bão hoà, trong đó có Michaelis–Menten tự định nghĩa cho dữ liệu enzyme Puromycin, rồi tính sai số của các đại lượng dẫn xuất (như liều hiệu quả) bằng **delta method**. Ở đây đại lượng dẫn xuất là mức chi tối ưu. Với Michaelis–Menten, đạo hàm là $R'(S) = VK/(K+S)^2$; đặt $R'(S) = 1/m$ cho:

$$S^* = \sqrt{m \cdot V \cdot K} - K$$

Vì $S^*$ là hàm của tham số V và K, sai số của nó tính bằng delta method: $\mathrm{SE}(S^*) \approx \sqrt{g^\top \Sigma g}$, với g là gradient của $S^*$ theo tham số và Σ là ma trận hiệp phương sai của tham số. Phần hồi quy phi tuyến và đạo hàm có nền tảng ở [thống kê và hồi quy](/blog/statistic-and-regression/). Code dưới đây đã chạy với scipy 1.17:

```python
import numpy as np
from scipy.optimize import curve_fit

S = np.arange(0, 45000, 5000.0)
R = np.array([0, 10000, 19000, 27000, 34000, 40000, 44000, 46000, 47000.0])

def mm(s, V, K):                 # Michaelis–Menten: R = V·S / (K + S)
    return V * s / (K + s)

theta, cov = curve_fit(mm, S, R, p0=[90000, 30000])
V, K = theta
print("V =", round(V), "SE", round(np.sqrt(cov[0, 0])))
print("K =", round(K), "SE", round(np.sqrt(cov[1, 1])))

def s_opt(th, m):                # ROAS biên R'(S) = V·K/(K+S)² = 1/m
    V, K = th
    return np.sqrt(m * V * K) - K

def delta_se(th, cov, m, h=1e-6):    # delta method: SE = sqrt(gᵀ·Σ·g)
    g = np.array([(s_opt(th + h * t * e, m) - s_opt(th - h * t * e, m)) / (2 * h * t)
                  for t, e in zip(th, np.eye(2))])
    return np.sqrt(g @ cov @ g)

for m in [1.0, 0.6, 0.5]:
    print(f"biên gộp {m:.0%}: S* = {s_opt(theta, m):,.0f} USD, "
          f"SE = {delta_se(theta, cov, m):,.0f} USD")
```

Kết quả: V ≈ 93.726 USD (SE 8.442) và K ≈ 36.288 USD (SE 5.714). Mức chi có ROAS biên bằng ngưỡng hoà vốn là khoảng 22.031 USD khi biên gộp 100% (SE theo delta method 1.528 USD), 8.886 USD khi biên gộp 60% (SE 352 USD) và 4.950 USD khi biên gộp 50% (SE 697 USD). Khớp dạng bão hoà mũ cho a ≈ 60.915 USD và các mức tối ưu rất gần: 22.272, 9.533 và 4.986 USD. Để kiểm tra delta method, có thể bootstrap phần dư: cộng phần dư lấy mẫu lại vào đường đã khớp, khớp lại 2.000 lần. Khoảng 95% của mức tối ưu khi biên gộp 100% là 19.631–25.219 USD với Michaelis–Menten và 20.681–24.416 USD với dạng mũ.

![Đường đáp ứng Michaelis–Menten (dải 95% theo delta method) và bão hoà mũ khớp từ 9 điểm của bảng minh hoạ (số liệu giả định)](/vault-assets/bv-06-make-the-sale-build-launch-and-manage-2-2a0fd645.webp)
*Hình 2. Đường đáp ứng Michaelis–Menten (dải 95% theo delta method) và bão hoà mũ khớp từ 9 điểm của bảng minh hoạ (số liệu giả định); hình thoi là mức chi tối ưu theo biên lợi nhuận gộp 100%, 60% và 50%. Vùng xám là vùng ngoại suy.*

Đường cong đặt điểm ROAS biên = 1 ở khoảng 22.000 USD, còn lưới rời rạc của Bảng 2 chọn 25.000 USD. Hai kết quả không mâu thuẫn. Bảng chỉ có bậc 5.000 USD, và điểm ở 25.000 và 30.000 USD nằm cao hơn đường khớp; khoảng bootstrap 19.631–25.219 USD chứa cả hai giá trị. Phần đáng lo hơn là ngoại suy. Trong vùng có dữ liệu, hai dạng hàm gần như trùng nhau, nhưng tiệm cận của chúng là 93.726 so với 60.915 USD, và ở mức chi 80.000 USD hai mô hình dự báo 64.479 và 58.451 USD. Dữ liệu trong khoảng 0–40.000 USD không cho biết dạng hàm nào đúng ngoài khoảng đó, nên câu hỏi "nếu tăng gấp đôi ngân sách thì sao" là câu khó trả lời nhất. Chín điểm giả định gần như không nhiễu, nên các sai số trên chỉ minh hoạ phương pháp.

### 5.5. Bằng chứng về hình dạng và độ nhiễu của đường đáp ứng

Bảng minh hoạ giả định đường đáp ứng lõm ngay từ đồng đầu tiên và đo được chính xác. Cả hai giả định đều có thể sai.

Về độ lớn, Sethuraman, Tellis và Briesch (2011) gộp 751 elasticity ngắn hạn và 402 elasticity dài hạn của quảng cáo thương hiệu từ 56 nghiên cứu (1960–2008). Elasticity ngắn hạn trung bình là 0,12 và dài hạn là 0,24: tăng chi quảng cáo 10% gắn với doanh số tăng khoảng 1,2% trong ngắn hạn. Hiệu quả biên của quảng cáo vì vậy thường thấp.

Về hình dạng, Vakratsas, Feinberg, Bass và Kalyanaram (2004) xây dựng mô hình ngưỡng xác suất động và tìm thấy bằng chứng về **hiệu ứng ngưỡng** (threshold effect) trong dữ liệu ngành ô tô (SUV, minivan): dưới một mức chi nào đó, quảng cáo gần như không có tác dụng. Đường đáp ứng khi đó có dạng chữ S chứ không lõm toàn cục. Với đường chữ S, chi quá ít cũng lãng phí, và quy tắc "ROAS biên giảm dần" chỉ đúng sau điểm uốn.

Về độ nhiễu, ngoài kết quả của Lewis và Rao (2015) ở mục 4.4, Blake, Nosko và Tadelis (2015) chạy một chuỗi field experiment lớn tại eBay về quảng cáo tìm kiếm trả tiền. Vì click vào quảng cáo và ý định mua đi cùng nhau, lợi nhuận đo bằng thí nghiệm chỉ bằng một phần nhỏ ước lượng phi thực nghiệm. Quảng cáo trên từ khoá thương hiệu không có lợi ích ngắn hạn đo được. Với từ khoá không thương hiệu, khách mới và khách ít mua bị quảng cáo tác động tích cực. Nhưng khách mua thường xuyên, những người vẫn mua dù không thấy quảng cáo, chiếm phần lớn chi phí, khiến lợi nhuận trung bình âm. Xem thêm [quảng cáo tìm kiếm](/blog/attract-and-engage-customers-with-digital-marketing/).

Đường cong thật của một shop chỉ ước lượng được bằng thí nghiệm thay đổi ngân sách có kiểm soát, và luôn có sai số lớn; Hình 2 chỉ là công cụ suy luận.

## 6. Cập nhật Google Ads: Smart Shopping, Discovery và Maximize conversion value

Smart Shopping và Discovery campaign đều đã được thay thế. Ngày 27/1/2022, Google công bố chuyển chiến dịch Smart Shopping và Local sang **Performance Max**. Việc nâng cấp tự động diễn ra từ tháng 7 đến tháng 9/2022, và sau khi chiến dịch cũ được nâng cấp thì không tạo mới được loại cũ nữa (Google, 2022). Cũng trên trang đó, Google báo cáo nhà quảng cáo nâng cấp có conversion value tăng trung bình 12% với ROAS bằng hoặc tốt hơn, theo dữ liệu nội bộ tháng 9–10/2021. Đây là số liệu Google tự báo cáo về sản phẩm của chính Google, không phải đánh giá độc lập.

**Discovery campaign** đã chuyển thành **Demand Gen**. Demand Gen mở cho mọi nhà quảng cáo từ tháng 10/2023, và các chiến dịch Discovery còn lại được nâng cấp tự động trong khoảng tháng 1–3/2024 (Google, 2023).

Về chiến lược giá thầu, Maximize conversion value tối đa hoá **tổng conversion value** trong ngân sách và cần conversion value được ghi theo từng giao dịch (Google, n.d.). Các khái niệm ở mục 5 áp dụng nguyên vẹn cho Performance Max: tự động hoá thay đổi cách đặt giá thầu, không thay đổi kinh tế học của giá vốn.

## 7. Những con số hay được nhắc lại: con số nào truy được nguồn

Trên mạng có nhiều con số về bán hàng online được chép từ bài này sang bài khác mà ít khi kèm nguồn gốc. Bảng 3 gom vài con số lan truyền như vậy và nguồn có thể truy được. "Chưa truy được" nghĩa là chưa tìm thấy nghiên cứu hay báo cáo gốc có phương pháp. Con số có thể đúng, nhưng không nên trích như sự thật.

**Bảng 3.** Các con số hay gặp về bán hàng online và trạng thái nguồn (truy cập tháng 11/2026).

| Con số hay gặp | Nguồn truy được | Nên dùng |
|---|---|---|
| Khoảng một nửa bỏ giỏ vì chi phí phát sinh | Baymard (2026): 40% | Số 40% |
| 89% người tiêu dùng đọc review trước khi mua | Chưa truy được | Không |
| Conversion gấp 3,5 lần khi có review | Chưa truy được; gần nhất là Spiegel (2017) | Số của Spiegel, ghi rõ không bình duyệt |
| Smart Shopping tăng 20% conversion value | Chưa truy được tài liệu gốc của Google | Không; xem +12% của Performance Max ở mục 6 |
| Khoảng 11% người nhận email nhắc giỏ click và mua | Chưa truy được | Không; tự đo bằng holdout |
| 90% bỏ site chậm; trễ 1 giây giảm conversion 20% | Chưa truy được | Không |
| 71% người khuyết tật rời site khó dùng | Click-Away Surveys Ltd. (2016) | Chỉ trong phạm vi khảo sát (xem dưới) |

Khảo sát Click-Away Pound 2016 ghi 71% người khuyết tật có nhu cầu truy cập ở Anh sẽ rời một website khó dùng, ước tính doanh nghiệp mất khoảng 11,75 tỉ bảng Anh (Click-Away Surveys Ltd., 2016). Đó là ý định tự báo cáo trong một nhóm và một quốc gia cụ thể, không ghi cỡ mẫu hay phương pháp. Cách chắc chắn hơn là kiểm tra site theo chuẩn WCAG 2.2, bản W3C Recommendation ngày 12/12/2024 (World Wide Web Consortium, 2024).

## 8. Checklist cho shop nhỏ

Sáu việc dưới đây xếp theo chi phí tăng dần; bằng chứng cho mỗi việc cũng yếu dần theo thứ tự đó:

1. **Hiện tổng chi phí trước checkout và bật guest checkout.** Cả khảo sát ngành lẫn nghiên cứu học thuật đều chỉ về hai lý do bỏ đơn này (Baymard Institute, 2026; Rajamma et al., 2009).
2. **Có vài review đầu tiên cho mỗi sản phẩm** trước khi theo đuổi điểm 5,0. Volume tác động mạnh hơn valence, và điểm 4,0–4,7 được tin hơn điểm tuyệt đối (Babić Rosario et al., 2016; Spiegel Research Center, 2017).
3. **Chạy remarketing có nhóm holdout ngẫu nhiên**, và thử song song quảng cáo chung với quảng cáo dynamic thay vì mặc định dynamic (Lambrecht & Tucker, 2013; Johnson et al., 2017). Với email nhắc giỏ hoặc nhắc duyệt, cũng giữ một nhóm không nhận (Goic et al., 2021).
4. **Tính ROAS hoà vốn = 1 ÷ biên lợi nhuận gộp** cho từng nhóm sản phẩm, và dùng nó làm sàn khi đặt target ROAS.
5. **Theo dõi ROAS biên theo từng bậc ngân sách**, không chỉ ROAS trung bình. Khi tăng ngân sách, tăng từng bậc và so doanh thu tăng thêm với chi phí tăng thêm; đừng ngoại suy xa khỏi vùng chi đã thử.
6. **Kiểm tra accessibility theo WCAG 2.2** (World Wide Web Consortium, 2024).

## 9. Kết luận

Các kết luận trong bài không chắc như nhau. Chắc nhất là phần checkout: khảo sát ngành và nghiên cứu học thuật cùng chỉ về phí phát sinh, bất tiện và rủi ro. Review và remarketing có tác dụng, nhưng nhỏ hơn và kén bối cảnh hơn lời quảng cáo, và báo cáo remarketing của nền tảng không phải bằng chứng nhân quả. Với ngân sách, việc nên làm ngay là tính ROAS hoà vốn từ biên gộp của từng nhóm hàng, rồi chỉ tăng ngân sách khi ROAS biên của bậc tiếp theo còn vượt ngưỡng đó.

Bài về [giữ chân khách hàng](/blog/satisfaction-guaranteed-develop-customer-loyalty-online/) mở rộng phép tính ở mục 5: khi tính giá trị trọn đời của khách (customer lifetime value), ngưỡng ROAS hoà vốn của lần mua đầu có thể thấp hơn 1 ÷ biên gộp, với điều kiện khách thật sự quay lại.

## Câu hỏi thường gặp

**ROAS bao nhiêu thì có lãi?**
ROAS hoà vốn bằng 1 ÷ biên lợi nhuận gộp: 2 nếu biên gộp 50%, 3,33 nếu biên gộp 30%. Khi quyết định chi thêm, hãy so ROAS biên của bậc ngân sách tiếp theo với ngưỡng này, không dùng ROAS trung bình.

**Bao nhiêu review là đủ, và 5 sao có phải tốt nhất?**
Không có con số chung. Spiegel Research Center (2017) ghi khả năng mua tăng mạnh khi sản phẩm đi từ không có review lên 5 review và đạt đỉnh ở 4,0–4,7 sao. Báo cáo không qua bình duyệt, nhưng cùng hướng với meta-analysis.

## Tài liệu tham khảo

Babić Rosario, A., Sotgiu, F., De Valck, K., & Bijmolt, T. H. A. (2016). The effect of electronic word of mouth on sales: A meta-analytic review of platform, product, and metric factors. *Journal of Marketing Research, 53*(3), 297–318. https://doi.org/10.1509/jmr.14.0380

Baymard Institute. (2026, October 28). *Cart abandonment rate statistics*. Truy cập ngày 11/11/2026, từ https://baymard.com/lists/cart-abandonment-rate

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Bleier, A., & Eisenbeiss, M. (2015). Personalized online advertising effectiveness: The interplay of what, when, and where. *Marketing Science, 34*(5), 669–688. https://doi.org/10.1287/mksc.2015.0930

Chevalier, J. A., & Mayzlin, D. (2006). The effect of word of mouth on sales: Online book reviews. *Journal of Marketing Research, 43*(3), 345–354. https://doi.org/10.1509/jmkr.43.3.345

Click-Away Surveys Ltd. (2016). *Click-Away Pound Survey 2016: Final report*. https://clickawaypound.com/cap16finalreport.html

Close, A. G., & Kukar-Kinney, M. (2010). Beyond buying: Motivations behind consumers' online shopping cart use. *Journal of Business Research, 63*(9–10), 986–992. https://doi.org/10.1016/j.jbusres.2009.01.022

Goic, M., Rojas, A., & Saavedra, I. (2021). The effectiveness of triggered email marketing in addressing browse abandonments. *Journal of Interactive Marketing, 55*(1), 118–145. https://doi.org/10.1016/j.intmar.2021.02.002

Google. (n.d.). *About Maximize conversion value bidding*. Google Ads Help. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/7684216

Google. (2022, January 27). *Learn more about Smart Shopping and Local campaign upgrades to Performance Max*. Google Ads Help. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/11576060

Google. (2023, August 15). *Get ready to upgrade your Discovery ads to Demand Gen*. Google Ads Help. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/13859703

Johnson, G. A., Lewis, R. A., & Nubbemeyer, E. I. (2017). Ghost ads: Improving the economics of measuring online ad effectiveness. *Journal of Marketing Research, 54*(6), 867–884. https://doi.org/10.1509/jmr.15.0297

Lambrecht, A., & Tucker, C. (2013). When does retargeting work? Information specificity in online advertising. *Journal of Marketing Research, 50*(5), 561–576. https://doi.org/10.1509/jmr.11.0503

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Rajamma, R. K., Paswan, A. K., & Hossain, M. M. (2009). Why do shoppers abandon shopping cart? Perceived waiting time, risk, and transaction inconvenience. *Journal of Product & Brand Management, 18*(3), 188–197. https://doi.org/10.1108/10610420910957816

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5). https://doi.org/10.18637/jss.v012.i05

Sethuraman, R., Tellis, G. J., & Briesch, R. A. (2011). How well does advertising work? Generalizations from meta-analysis of brand advertising elasticities. *Journal of Marketing Research, 48*(3), 457–471. https://doi.org/10.1509/jmkr.48.3.457

Spiegel Research Center. (2017). *How online reviews influence sales: Evidence of the power of online reviews to shape customer behavior*. Medill, Northwestern University. https://spiegel.medill.northwestern.edu/how-online-reviews-influence-sales/

Vakratsas, D., Feinberg, F. M., Bass, F. M., & Kalyanaram, G. (2004). The shape of advertising response functions revisited: A model of dynamic probabilistic thresholds. *Marketing Science, 23*(1), 109–119. https://doi.org/10.1287/mksc.1030.0035

World Wide Web Consortium. (2024, December 12). *Web Content Accessibility Guidelines (WCAG) 2.2* (A. Campbell, C. Adams, R. Bradley Montgomery, M. Cooper, & A. Kirkpatrick, Eds.). W3C Recommendation. https://www.w3.org/TR/2024/REC-WCAG22-20241212/

You, Y., Vadakkepatt, G. G., & Joshi, A. M. (2015). A meta-analysis of electronic word-of-mouth elasticity. *Journal of Marketing, 79*(2), 19–39. https://doi.org/10.1509/jm.14.0169
