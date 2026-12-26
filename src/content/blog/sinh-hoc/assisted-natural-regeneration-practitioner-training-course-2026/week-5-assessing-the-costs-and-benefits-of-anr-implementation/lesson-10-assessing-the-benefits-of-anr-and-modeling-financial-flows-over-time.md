---
title: >-
  Định giá lợi ích của ANR: dịch vụ hệ sinh thái, chiết khấu và NPV cho 1 ha
  rừng tái sinh
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - ecosystem-services
  - environmental-economics
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 5 Assessing the costs and benefits of ANR implementation
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 10 Assessing the
  benefits of ANR and modeling financial flows over time.md
url: /blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
translationUrl: /en/blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/
translationTitle: >-
  Valuing the Benefits of ANR: Ecosystem Services, Discounting and NPV for One
  Hectare
description: >-
  Cách định giá lợi ích của tái sinh tự nhiên có trợ giúp (ANR), chiết khấu dòng
  tiền và tính NPV, BCR, IRR cho 1 ha, kèm code Python chạy được.
isIndex: false
---
Lợi ích của tái sinh tự nhiên có trợ giúp (assisted natural regeneration, ANR) có thật nhưng đến muộn: rừng thứ sinh Neotropic tích được trung bình 122 Mg sinh khối mỗi ha sau 20 năm, nhưng cần trung vị 66 năm mới đạt 90% sinh khối rừng già (Poorter et al., 2016). Chi phí thì đến sớm và rơi vào chủ đất, nên phân tích chi phí – lợi ích (cost-benefit analysis, CBA) của ANR phải chiết khấu dòng tiền và tách góc nhìn tài chính của người thực hiện khỏi góc nhìn kinh tế của toàn xã hội (Pacheco et al., 2024). Trong một ví dụ dòng tiền giả định cho 1 ha, giá trị hiện tại ròng (net present value, NPV) là +268 USD ở discount rate 10% nhưng −563 USD ở 30%, tỷ suất hoàn vốn nội bộ (internal rate of return, IRR) khoảng 12,6%. Bài viết cho sinh viên và cán bộ dự án phải định giá dịch vụ hệ sinh thái và trình bày NPV, tỷ số lợi ích – chi phí (benefit-cost ratio, BCR) và IRR trong đề xuất tài trợ; code Python đi kèm để bạn thay bằng số liệu của dự án và chạy lại.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Lợi ích** của ANR gồm thu nhập (gỗ, lâm sản ngoài gỗ, chi trả dịch vụ) và các dịch vụ khó định giá (carbon, nước, đa dạng sinh học); phần lớn đến sau 5–20 năm hoặc lâu hơn.
- **Định giá** có bốn nhóm phương pháp: giá thị trường, khảo sát mức sẵn lòng trả, chi phí thay thế, và tích hợp hoặc chuyển giao lợi ích.
- **Chiết khấu** quyết định kết luận: trong ví dụ giả định 1 ha ở mục 7, NPV dương ở 5–10% và âm ở 20–50%.
- **Hệ quả**: báo cáo cả góc nhìn tài chính lẫn kinh tế, kèm độ nhạy theo discount rate; mức chi trả dịch vụ phải tính theo discount rate của người nhận.

</div>

## 1. Lợi ích của ANR gồm những gì

ANR dựa vào cây tái sinh sẵn có, nên chi phí trực tiếp thường thấp hơn trồng rừng (→ [ANR là gì](/blog/introduction-to-anr/)). Có điều, người dân chỉ tiếp tục giữ một khu tái sinh khỏi lửa, trâu bò và rìu khi chính họ nhận được lợi ích. Chương trình đào tạo người thực hành ANR coi lợi ích cho cộng đồng là yếu tố thành công, với mục tiêu tăng đồng thời vốn tự nhiên (natural capital), vốn con người (human capital) và vốn xã hội (social capital) (ANR Practitioner Training Program, 2026).

Lợi ích thường được chia thành hai nhóm. **Lợi ích vật chất** là thứ đo được bằng tiền: thu nhập từ gỗ và lâm sản ngoài gỗ (non-timber forest products, NTFP), khoản tiết kiệm nhờ giảm xói mòn và lũ, năng suất đất tăng, việc làm (làm cỏ, phòng cháy, tuần tra), và chi trả dịch vụ hệ sinh thái (payments for ecosystem services, PES). **Lợi ích phi vật chất** gồm đa dạng sinh học, giảm nhẹ biến đổi khí hậu, dịch vụ thuỷ văn, khả năng chống chịu sâu bệnh, giá trị văn hoá và tri thức bản địa (ANR Practitioner Training Program, 2026).

Phi vật chất không có nghĩa là không định giá được. Carbon có thể được định giá theo giá thị trường tự nguyện hoặc chi phí xã hội của carbon (social cost of carbon) (Naime et al., 2020). Để không bỏ sót hay đếm trùng, nên ánh xạ từng lợi ích vào khung **tổng giá trị kinh tế** (total economic value, TEV), gồm giá trị sử dụng trực tiếp, giá trị sử dụng gián tiếp, giá trị lựa chọn (option value) và giá trị không sử dụng (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021).

**Bảng 1.** Lợi ích của ANR, nhóm dịch vụ và thành phần TEV

| Lợi ích | Nhóm dịch vụ | Thành phần TEV | Phương pháp thường dùng |
| --- | --- | --- | --- |
| Gỗ, tre, NTFP, thức ăn gia súc | Cung cấp | Sử dụng trực tiếp | Giá thị trường |
| Giảm xói mòn, điều tiết lũ, lọc nước | Điều tiết | Sử dụng gián tiếp | Chi phí thay thế hoặc tránh được |
| Hấp thụ và lưu trữ carbon | Điều tiết | Sử dụng gián tiếp | Giá carbon, social cost of carbon |
| Du lịch sinh thái, cảnh quan | Văn hoá | Sử dụng trực tiếp | Giá thị trường |
| Đa dạng sinh học, loài quý hiếm | Hỗ trợ, văn hoá | Lựa chọn, không sử dụng | Khảo sát mức sẵn lòng trả |

Khi lập bảng, tránh đếm trùng: đã tính lọc nước bằng chi phí xử lý tránh được thì không cộng thêm "nước sạch hơn" cho cùng người dùng ở hạ lưu.

## 2. Đưa lợi ích vào thời gian: chiết khấu, NPV, BCR và IRR

### 2.1. Chiết khấu

Một khoản lợi ích $B_t$ nhận ở năm $t$ có giá trị hiện tại (present value, PV) là

$$PV = \frac{B_t}{(1+r)^t}$$

với $r$ là discount rate (tỷ lệ chiết khấu). Chiết khấu phản ánh giá trị thời gian của tiền, lạm phát và rủi ro của đầu tư dài hạn (ANR Practitioner Training Program, 2026); sách giáo khoa CBA giải thích thêm bằng chi phí cơ hội của vốn (Boardman et al., 2018). Lạm phát chỉ được xử lý một lần. Dòng tiền tính theo giá thực (đã loại lạm phát) thì đi với discount rate thực; dòng tiền theo giá danh nghĩa thì đi với discount rate danh nghĩa (Boardman et al., 2018). Ví dụ ở mục 7 dùng giá thực, nên mọi mức r trong đó là rate thực.

Với $r = 10\%$, 1 đồng nhận sau 30 năm chỉ còn $1/1{,}1^{30} \approx 0{,}057$ đồng hôm nay. Khoản gỗ 1.000 USD ở năm 30 vì thế chỉ tương đương 57 USD ở năm 0.

### 2.2. Bốn chỉ số

Gọi $B_t$, $C_t$ là lợi ích và chi phí ở năm $t$, $T$ là khung thời gian. Với ANR, khung phù hợp là 20–30 năm (ANR Practitioner Training Program, 2026).

$$NPV = \sum_{t=0}^{T} \frac{B_t - C_t}{(1+r)^t} \qquad BCR = \frac{\sum_{t=0}^{T} B_t/(1+r)^t}{\sum_{t=0}^{T} C_t/(1+r)^t}$$

BCR dùng cả tử và mẫu **đã chiết khấu**. IRR là discount rate làm NPV bằng 0. Chỉ số thứ tư, mức tăng giá trị dịch vụ hệ sinh thái (ecosystem service value gain, ESV gain), là thay đổi giá trị dịch vụ tính bằng USD/ha/năm so với trước khi phục hồi.

**Bảng 2.** Bốn chỉ số và bẫy thường gặp

| Chỉ số | Cách đọc | Bẫy thường gặp |
| --- | --- | --- |
| NPV | > 0: dự án tạo thêm giá trị ở discount rate đã chọn | Chỉ báo một mức r |
| BCR | > 1: PV lợi ích lớn hơn PV chi phí | Chia hai tổng chưa chiết khấu |
| IRR | So với discount rate của người ra quyết định | Xếp hạng dự án khác quy mô; nhiều nghiệm khi dòng tiền đổi dấu nhiều lần |
| ESV gain | Giá trị dịch vụ tăng thêm mỗi năm | Cộng thẳng vào NPV mà không chiết khấu |

BCR chưa chiết khấu thiên về dự án có lợi ích đến muộn: trong ví dụ ở mục 7, BCR chưa chiết khấu là 2,27 còn BCR ở r = 10% chỉ là 1,19. Với IRR, một dự án nhỏ có IRR 25% chưa chắc tốt hơn dự án lớn có IRR 15%; khi phải chọn giữa các phương án loại trừ nhau, NPV ở cùng một discount rate là chỉ số để so sánh (Boardman et al., 2018).

### 2.3. Financial CBA và economic CBA

Financial CBA đứng ở góc nhìn của chủ thể thực hiện: nông hộ, doanh nghiệp, tổ chức, nhà đầu tư. Nó chỉ tính tiền vào và tiền ra của chủ thể đó, không tính ngoại ứng (externalities). Economic CBA đứng ở góc nhìn toàn xã hội và thường gồm giá trị tiền của dịch vụ hệ sinh thái, theo giá thị trường nếu có, nếu không thì theo các phương pháp định giá ở mục 4 (Pacheco et al., 2024). Không phải dịch vụ nào cũng định giá được, nên economic CBA vẫn là ước tính thiếu.

Ví dụ, với một hộ khoanh nuôi rừng đầu nguồn, nước ổn định hơn cho thuỷ điện hạ lưu không phải tiền vào, trừ khi có chi trả; với xã hội, đó là lợi ích thật. Cùng một mảnh rừng có thể có NPV dương trong economic CBA và âm trong financial CBA, và khoảng cách này là lý do tồn tại của PES (Hình 1).

```mermaid
flowchart TB
    A["Chi phí đến sớm<br/>rơi vào chủ đất"] --> C["Financial CBA<br/>góc nhìn nông hộ"]
    B["Lợi ích đến muộn<br/>lan ra hạ lưu, khí hậu"] --> D["Economic CBA<br/>góc nhìn xã hội"]
    C --> E["Khoảng cách giữa<br/>hai góc nhìn"]
    D --> E
    E --> F["Cầu nối: NTFP sớm,<br/>trồng bổ sung, PES"]
```

**Hình 1.** Lệch pha thời gian và lệch pha người hưởng lợi trong CBA của ANR.

## 3. Dịch vụ hệ sinh thái phục hồi theo thời gian

CBA của ANR cần 20–30 năm vì các dịch vụ không quay lại cùng lúc. Bảng 3 tóm tắt tiến trình ở rừng, wetland và grassland theo ba mốc; các mốc chỉ là gần đúng, có dịch vụ đến sớm hoặc muộn hơn (ANR Practitioner Training Program, 2026).

**Bảng 3.** Tiến trình phục hồi dịch vụ theo ba mốc

| Hệ | ~1–5 năm | ~5–20 năm | > 20 năm |
| --- | --- | --- | --- |
| Rừng | Cây con lớn, chim mang hạt tới; tăng thấm, giảm xói; NTFP | Tích luỹ carbon nhanh; vi khí hậu; khai thác gỗ | Đa dạng loài và chức năng phục hồi dần |
| Wetland | Gỡ cây xâm lấn; lắng trầm tích; rọ đá, đập nhỏ giảm xói | Chế độ thuỷ văn trở lại; trữ lũ; lọc nitrogen, phosphorus | Loài chuyên biệt quay lại; đất trữ carbon hữu cơ |
| Grassland, savanna | Bỏ chăn thả quá mức, đốt thường xuyên; thảm cỏ tăng nhanh | Cỏ lâu năm, cây rải rác; đất thấm tốt hơn | Carbon đất tầng sâu tăng qua nhiều thập kỷ |

Số liệu đo đạc cho thấy hai điều. Thứ nhất, phục hồi nhanh lúc đầu nhưng chậm về đích. Ở 45 điểm và khoảng 1.500 ô mẫu tại Neotropic, rừng thứ sinh đạt trung bình 122 Mg/ha sau 20 năm nhưng cần trung vị 66 năm để đạt 90% sinh khối rừng già; phục hồi nhanh hơn ở nơi nhiều nước (Poorter et al., 2016). Thứ hai, tốc độ khác nhau rất nhiều giữa các nơi. Từ 13.112 điểm đo, tốc độ tích luỹ carbon của rừng tái sinh tự nhiên khác nhau hơn 100 lần giữa các vùng, và hệ số mặc định của IPCC có thể thấp hơn thực tế trung bình 32% (Cook-Patton et al., 2020). Một hệ số carbon chung cho mọi địa điểm vì thế dễ sai, theo cả hai chiều.

Phục hồi cũng hiếm khi đạt 100%. Một meta-analysis 621 điểm wetland cho thấy kể cả một thế kỷ sau phục hồi, cấu trúc sinh học và chức năng sinh địa hoá vẫn thấp hơn hệ tham chiếu trung bình 26% và 23% (Moreno-Mateos et al., 2012). Giả định lợi ích đạt đủ 100% sẽ thổi phồng NPV.

Hệ quả cho người lập mô hình: mỗi dịch vụ cần một đường cong phục hồi riêng, có thể bão hoà sớm, có dạng chữ S (logistic) hoặc chỉ bắt đầu sau một ngưỡng, và trần nên thấp hơn hệ tham chiếu (Hình 2). Trong bảng tính, lấy đường cong nhân với giá trị đầy đủ của dịch vụ để ra lợi ích từng năm.

![Ba dạng đường cong phục hồi giả định](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-1-aeb7b63a.webp)

**Hình 2.** Ba dạng đường cong phục hồi giả định. Số liệu mô phỏng để minh hoạ, không phải số đo.

## 4. Bốn nhóm phương pháp định giá

Biết dịch vụ nào đến lúc nào rồi, bước tiếp theo là gán giá, với bốn nhóm phương pháp (ANR Practitioner Training Program, 2026).

**Định giá theo thị trường** (market-based) dùng giá quan sát được của gỗ, NTFP, cá, nông sản, nên hợp với dịch vụ cung cấp. Giá nên là giá tại rừng, đã trừ chi phí khai thác và vận chuyển, kèm một kịch bản giá thấp vì giá lâm sản biến động.

**Sở thích được nêu** (stated preference), gồm định giá ngẫu nhiên (contingent valuation) và thí nghiệm lựa chọn (discrete choice experiment), hỏi người dân mức sẵn lòng trả (willingness to pay) qua kịch bản giả định. Đây là nhóm duy nhất đo được giá trị không sử dụng, như giá trị của việc biết một loài vẫn còn tồn tại. Kết quả nhạy với cách đặt câu hỏi; Johnston et al. (2017) có bộ khuyến nghị thực hành cho loại nghiên cứu này.

**Dựa trên chi phí** (cost-based) ước tính giá trị bằng chi phí của giải pháp nhân tạo thay thế: nhà máy xử lý nước, đê chống lũ, kè bờ biển. Nhóm này hay dùng cho dịch vụ điều tiết. Cần thận trọng khi đọc kết quả: chi phí thay thế cho biết xã hội phải trả bao nhiêu để có dịch vụ tương đương, không trực tiếp cho biết người dùng coi trọng dịch vụ đó tới đâu.

**Tích hợp và chuyển giao lợi ích** ghép nhiều phương pháp với phân tích không gian và mô hình kịch bản. Chuyển giao lợi ích (benefit transfer) lấy giá trị từ một nơi đã nghiên cứu áp cho nơi tương tự. Cách này rẻ và nhanh nhưng vẫn gây tranh cãi, và cách làm trong phân tích chính sách thường lệch khỏi khuyến nghị học thuật (Johnston & Rosenberger, 2010).

**Bảng 4.** Chọn phương pháp theo dịch vụ

| Phương pháp | Hợp với | Dữ liệu cần | Điểm yếu chính |
| --- | --- | --- | --- |
| Thị trường | Gỗ, NTFP, thức ăn gia súc | Giá, sản lượng, chi phí khai thác | Bỏ sót dịch vụ không có chợ |
| Stated preference | Đa dạng sinh học, cảnh quan | Khảo sát thiết kế kỹ | Nhạy với cách hỏi |
| Chi phí thay thế | Lọc nước, chống lũ | Chi phí công trình | Không đo mức sẵn lòng trả |
| Benefit transfer | Sàng lọc nhanh | Nghiên cứu gốc tương tự | Sai lệch khi hai nơi khác nhau |

Ở Việt Nam, Báo cáo đánh giá hệ sinh thái quốc gia đã tổng hợp các nghiên cứu lượng giá dịch vụ hệ sinh thái điển hình theo khung TEV (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021), là điểm khởi đầu nếu bạn cần benefit transfer cho một dự án trong nước.

## 5. Ca nghiên cứu: rừng khô nhiệt đới Mexico

Naime et al. (2020) định giá bốn dịch vụ dọc quá trình tái sinh tự nhiên của rừng khô nhiệt đới ven biển Thái Bình Dương của Mexico. Hai dịch vụ cung cấp là lâm sản và thức ăn cho bê; hai dịch vụ điều tiết là trữ lượng carbon (carbon stock) và hấp thụ carbon (carbon sink). Bốn giai đoạn là đồng cỏ, rừng thứ sinh trẻ (0–12 năm tái sinh), rừng trung gian (12–25 năm) và rừng già (trên 25 năm hoặc rừng nguyên sinh). Dịch vụ cung cấp được định giá bằng hai cách, giá thị trường trực tiếp và contingent valuation; carbon được định giá bằng giá thị trường carbon tự nguyện và social cost of carbon.

Nghiên cứu có ba kết quả. Thứ nhất, ở giai đoạn đầu có đánh đổi rõ giữa dịch vụ điều tiết và dịch vụ cung cấp: đồng cỏ cho thức ăn gia súc, rừng trẻ cho carbon. Khi rừng già đi, dịch vụ cung cấp phục hồi và đánh đổi chuyển thành bổ trợ. Thứ hai, thứ hạng phụ thuộc phương pháp: theo giá thị trường, rừng trẻ có giá trị thấp nhất trong bốn giai đoạn; theo contingent valuation, chủ đất lại đánh giá rừng trẻ cao nhất vì có thể chuyển nó lại thành đồng cỏ. Thứ ba, chương trình PES nhằm tăng điều tiết khí hậu nên nhắm vào khả năng hấp thụ carbon của rừng trẻ và rừng trung gian, nơi tính bổ sung (additionality) và hiệu quả giảm nhẹ cao nhất (Naime et al., 2020).

Kết quả thứ hai là bài học phương pháp: hỏi chủ đất "mảnh rừng trẻ này đáng bao nhiêu" đo luôn cả giá trị của quyền phá nó đi. Chỉ dùng một phương pháp định giá thì chỉ thấy một thứ hạng. Kết quả thứ ba nối thẳng sang mục 7: rừng trẻ là nơi chủ đất dễ quay lại chăn thả nhất, nên cũng là nơi một đồng chi trả mua được nhiều carbon bổ sung nhất.

## 6. Discount rate: ai dùng mức nào

![Hệ số chiết khấu theo năm ở năm mức r](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-2-fb4fa97e.webp)

**Hình 3.** Hệ số chiết khấu theo năm ở năm mức r. Ở r = 10%, 1 đồng năm 30 còn khoảng 0,057 đồng.

Chọn r gần như là chọn kết luận: ở 3%, lợi ích năm 20 còn hơn một nửa giá trị; ở 30%, gần như bằng 0.

Với dự án công dài hạn, social discount rate thường thấp. Khảo sát hơn 200 chuyên gia của Drupp et al. (2018) cho mức khuyến nghị trung bình 2,27%, và hơn ba phần tư số chuyên gia chấp nhận mức trung vị 2%. Arrow et al. (2013) đề nghị các chính phủ cân nhắc một cách tiếp cận khác khi tương lai bất định, theo hướng discount rate giảm dần theo độ dài thời gian. Các tổng hợp dẫn trong bài dùng 2% và 8% (de Groot et al., 2013) hoặc 5% (Busch et al., 2024); economic CBA của ANR vì vậy nên chạy ở mức thấp, kèm kịch bản cao hơn.

Nông hộ thì khác. Holden et al. (1998) đo tỷ lệ ưa thích thời gian (rate of time preference) của hộ nông thôn ở Indonesia, Zambia và Ethiopia bằng câu hỏi giả định về tiêu dùng hiện tại và tương lai. Mức đo được nhìn chung rất cao; nghèo tài sản hoặc thiếu tiền mặt đi kèm mức cao hơn; và nhóm tác giả kết luận người nghèo ít có khả năng đầu tư vào bảo tồn. Ở r = 50%, lợi ích năm thứ 8 chỉ còn khoảng 4% giá trị danh nghĩa.

Quyết định học tiếp cũng theo logic đó: chi phí đến ngay (học phí, thu nhập bỏ lỡ), lợi ích đến sau nhiều năm (→ [Economics of Education](/blog/economics-of-education/)).

## 7. Thực hành: mô hình dòng tiền cho 1 ha

<div class="callout callout-warning">
<p class="callout-title">Số liệu giả định</p>

Ví dụ dưới đây được dựng riêng cho bài để minh hoạ phương pháp. Số liệu là giả định, không lấy từ nghiên cứu nào.

</div>

Giả định cho 1 ha ANR có trồng bổ sung, tính bằng USD theo giá thực, khung 20 năm:
- Năm 0: chi phí thiết lập 400 (băng cản lửa, rào, làm cỏ quanh gốc, cây trồng bổ sung).
- Năm 1–5: bảo dưỡng 80/năm; năm 6–20: tuần tra và phòng cháy 30/năm (chi tiết các hạng mục: → [chi phí của ANR](/blog/assessing-the-costs-of-anr/)).
- Chi phí cơ hội (thu nhập chăn thả bị mất) 60/năm từ năm 0 đến năm 20, vì đất ngừng chăn thả ngay từ năm 0.
- Lợi ích: NTFP (quả, thức ăn gia súc) 150/năm ở năm 4–7 và 300/năm ở năm 8–20; khai thác gỗ, tre chọn lọc 600 ở năm 15 và năm 20.

```python
import numpy as np

years = np.arange(0, 21)                      # năm 0 đến năm 20
cost = np.zeros(21)
benefit = np.zeros(21)
cost[0] += 400                                # thiết lập
cost[1:6] += 80                               # bảo dưỡng năm 1–5
cost[6:] += 30                                # tuần tra, phòng cháy năm 6–20
cost += 60                                    # chi phí cơ hội năm 0–20
benefit[4:8] += 150                           # NTFP năm 4–7
benefit[8:] += 300                            # NTFP năm 8–20
benefit[[15, 20]] += 600                      # khai thác chọn lọc

def pv(x, r):
    return np.sum(x / (1 + r) ** years)

def irr(net, lo=0.0, hi=1.0):
    for _ in range(100):                      # chia đôi khoảng [lo, hi]
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(net, mid) > 0 else (lo, mid)
    return mid

for r in [0, 0.05, 0.10, 0.20, 0.30, 0.50]:
    pc, pb = pv(cost, r), pv(benefit, r)
    print(f"r={r:>4.0%}  PVC={pc:6.0f}  PVB={pb:6.0f}  NPV={pb-pc:6.0f}  BCR={pb/pc:.2f}")

net = benefit - cost
print(f"IRR = {irr(net):.1%}")
pes = np.where((years >= 1) & (years <= 10), 50.0, 0.0)
print(f"NPV ở r=30% khi có PES 50/năm: {pv(net + pes, 0.30):.0f}")
```

**Bảng 5.** Kết quả ví dụ 1 ha (USD/ha)

| Discount rate | PV chi phí | PV lợi ích | NPV | BCR |
| --- | --- | --- | --- | --- |
| 0% | 2.510 | 5.700 | 3.190 | 2,27 |
| 5% | 1.798 | 2.977 | 1.179 | 1,66 |
| 10% | 1.416 | 1.684 | 268 | 1,19 |
| 20% | 1.048 | 659 | −389 | 0,63 |
| 30% | 880 | 317 | −563 | 0,36 |
| 50% | 727 | 108 | −619 | 0,15 |

IRR khoảng 12,6%: dự án đáng làm với ai có discount rate thấp hơn mức này. Dòng tiền tích luỹ chạm đáy −880 USD ở năm 3, trở lại dương ở năm 11 nếu chưa chiết khấu, và ở năm 13 (r = 5%) hoặc năm 16 (r = 10%) nếu có chiết khấu (Hình 4). Ba năm đầu là khoảng lỗ mà hộ phải tự gánh.

![Dòng tiền ròng theo năm (cột) và dòng tiền tích luỹ chưa chiết khấu (đường) của ví dụ 1 ha](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-3-2ac3c9c9.webp)

**Hình 4.** Dòng tiền ròng theo năm (cột) và dòng tiền tích luỹ chưa chiết khấu (đường) của ví dụ 1 ha.

Chỉ một giả định nhỏ cũng làm số đổi: nếu chi phí cơ hội tính từ năm 1 thay vì năm 0, NPV ở 10% thành 328 và IRR khoảng 13,4%. Ghi rõ giả định này trong báo cáo.

Hình 5 là điểm chính của cả ví dụ: ở r = 5% của một tổ chức tài trợ, NPV gần 1.200 USD/ha; ở 30–50% của một nông hộ, cùng dự án lỗ 560–620 USD/ha. Có hai cách khép khoảng cách: dời lợi ích lên sớm, bằng NTFP nhanh hoặc trồng bổ sung loài có giá trị (→ [ANR kết hợp sản xuất](/blog/integrating-anr-with-crop-timber-or-livestock-production/)), hoặc trả tiền trong những năm đầu.

![NPV của ví dụ 1 ha theo discount rate, có và không có PES 50 USD/năm cho năm 1–10](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-4-d73499a6.webp)

**Hình 5.** NPV của ví dụ 1 ha theo discount rate, có và không có PES 50 USD/năm cho năm 1–10. Vùng tô màu là khoảng 20–50%.

Thêm PES 50 USD/năm cho năm 1–10 thì NPV ở r = 10% tăng lên khoảng 575 và IRR lên khoảng 16,3%, nhưng ở r = 30% NPV vẫn âm (khoảng −409). Để hoà vốn ở 30% cần khoảng 182 USD/năm trong 10 năm đầu, tức 563 chia cho hệ số niên kim 10 năm ở 30% (khoảng 3,09). Mức chi trả phải tính theo discount rate của người nhận, không theo discount rate của nhà tài trợ.

Bài tập mở rộng: thêm giá trị carbon để chuyển sang economic CBA, với hai kịch bản giá như Naime et al. (2020) và đường cong logistic ở Hình 2 thay cho lượng carbon cố định.

<div class="callout callout-warning">
<p class="callout-title">Tính NPV trong Excel hoặc Google Sheets</p>

Hàm `NPV` coi giá trị đầu tiên trong vùng chọn nằm ở cuối năm 1. Với năm 0 ở ô B2 và năm 1–20 ở B3:B22, viết `=B2 + NPV(0.1, B3:B22)`; viết `=NPV(0.1, B2:B22)` sẽ chiết khấu thừa một năm. `IRR(B2:B22)` thì nhận cả năm 0.

</div>

## 8. Kiểm tra nhanh tính nhất quán của NPV, BCR và chi phí

Đọc báo cáo tài chính của một mô hình phục hồi, bạn có thể kiểm tra trong một phút xem các con số có khớp nhau không. Từ hai định nghĩa ở mục 2.2 suy ra

$$PV_C = \frac{NPV}{BCR - 1}, \qquad PV_B = BCR \cdot PV_C$$

Ngoài ra, nếu mọi khoản chi đều không âm, nằm trong năm 0 đến năm $T$, và $r > 0$, thì mỗi hệ số chiết khấu đều không nhỏ hơn $1/(1+r)^T$, nên $PV_C \ge \text{tổng chi phí danh nghĩa}/(1+r)^T$.

<div class="callout callout-example">
<p class="callout-title">Ví dụ giả định</p>

Một báo cáo ghi NPV = 1.000 USD, BCR = 3, tổng chi phí 20.000 USD trong 30 năm, r = 10%. Từ NPV và BCR suy ra PV chi phí = 1.000/2 = 500 USD. Nhưng cận dưới là 20.000 × 0,057 ≈ 1.146 USD. Ba con số không thể cùng đúng nếu cùng đơn vị (USD, mỗi ha, cùng cách chiết khấu).

</div>

Giải thích thường gặp là khác đơn vị (mỗi trang trại và mỗi ha, nội tệ và USD), BCR tính trên tổng chưa chiết khấu, hoặc "tổng chi phí" là một đại lượng khác. Chưa xem được bảng dòng tiền gốc thì chưa nên trích dẫn.

## 9. Cost-effectiveness: tái sinh tự nhiên hay rừng trồng

CBA hỏi "có đáng làm không"; phân tích hiệu quả chi phí (cost-effectiveness) hỏi "cách nào rẻ nhất để đạt cùng một mục tiêu". Busch et al. (2024) ước tính chi phí giảm phát thải (USD/tCO2) của tái sinh tự nhiên và rừng trồng ở 138 nước thu nhập thấp và trung bình. Mô hình tính chi phí thực hiện, chi phí cơ hội của đất và carbon lưu trong sản phẩm gỗ, cộng dồn 30 năm và chiết khấu 5%/năm, theo USD năm 2020.

Kết quả: tái sinh tự nhiên rẻ hơn trên 46% của 593 triệu ha phù hợp cho trồng lại rừng, rừng trồng rẻ hơn trên 54% còn lại. Tái sinh tự nhiên có lợi rõ ở tây Mexico, vùng Andes, Tây và Trung Phi, Ấn Độ, nam Trung Quốc, Malaysia và Indonesia; rừng trồng có lợi hơn ở Trung Mỹ, Brazil, bắc Trung Quốc, **Đông Nam Á lục địa** và Philippines. Chọn phương pháp rẻ hơn ở từng nơi cho tiềm năng giảm 31,4 GtCO2 với giá dưới 50 USD/tCO2, nhiều hơn 44% so với chỉ dùng tái sinh tự nhiên (Busch et al., 2024).

Con số 46% là tỷ lệ diện tích phù hợp nơi tái sinh tự nhiên có chi phí trên mỗi tấn CO2 thấp hơn, không phải mức giảm chi phí, cũng không phải 46% tổng diện tích 138 nước. Mỗi phương pháp thắng ở khoảng một nửa diện tích, nên câu "tái sinh tự nhiên luôn hiệu quả chi phí hơn" không đứng được. Nghiên cứu xét tái sinh tự nhiên nói chung, không riêng ANR. ANR có thêm chi phí can thiệp và nhằm tăng tốc phục hồi, nên kết quả không chuyển thẳng sang được. Với người làm dự án ở Việt Nam, việc Đông Nam Á lục địa nằm trong nhóm nghiêng về rừng trồng là lý do để tính toán theo địa điểm thay vì mặc định.

Ở quy mô cảnh quan, chọn đúng chỗ cho tái sinh thì lợi rõ: ở Atlantic Forest (Brazil), nhắm tái sinh tự nhiên và có trợ giúp vào nơi có tiềm năng có thể giảm chi phí thực hiện 90,6 tỷ USD (77%) so với trồng cây (Crouzeilles et al., 2020); một cách tiếp cận cảnh quan khác tiết kiệm 20,9–38,4% tuỳ cảnh quan và cách tính chi phí (Molin et al., 2018). Dự án FAO tại Philippines kết luận chi phí ANR khoảng một nửa trồng cây thông thường (FAO, 2019, tr. 8).

Về lợi ích ròng, de Groot et al. (2013) giả định lợi ích chỉ đạt 75% hệ tham chiếu sau 20 năm và tính được BCR từ khoảng 0,05:1 (rạn san hô và ven biển, kịch bản xấu nhất) đến 35:1 (grassland, kịch bản tốt nhất) ở 9 biome. Gasparinetti et al. (2022) phân tích 12 mô hình phục hồi ở Brazil, Peru, Campuchia và Indonesia: chi phí khởi đầu 104–7.736 USD/ha; 9 mô hình có mục tiêu kinh tế có NPV trung vị 1.548 USD/ha và IRR trung vị 22% ở r = 10%; phục hồi thuần sinh thái rẻ hơn trung bình 42% so với nông lâm kết hợp nhưng có NPV âm vì không có thu nhập NTFP. Rẻ chưa có nghĩa là có lãi với người làm.

## 10. Bối cảnh Việt Nam và checklist cho người thực hành

Việt Nam đã có một kênh để khép khoảng cách giữa financial CBA và economic CBA: chi trả dịch vụ môi trường rừng (DVMTR), bắt đầu theo Nghị định 99/2010/NĐ-CP, nay theo Luật Lâm nghiệp 2017 và Nghị định 156/2018/NĐ-CP. Từ 2010, tổng thu đạt 16.746 tỷ đồng; đến hết năm 2020, mới chi trả cho 3 trong 5 loại dịch vụ, chưa có dịch vụ lưu trữ và hấp thụ carbon (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021, dẫn số liệu của Quỹ Bảo vệ và Phát triển rừng Việt Nam). Pham et al. (2013) mô tả thể chế, cơ chế chia sẻ lợi ích và giám sát của DVMTR ở giai đoạn đầu. Nếu dịch vụ carbon được đưa vào chi trả, ca Mexico ở mục 5 gợi ý nên ưu tiên rừng tái sinh trẻ và trung gian.

Người thực hành không cần tự làm phân tích chiết khấu, nhưng cần ghi đủ dữ liệu cho chuyên gia, hỏi cộng đồng về lợi ích họ ưu tiên và chia sẻ lợi ích công bằng (ANR Practitioner Training Program, 2026). Checklist gom các ý trong bài:

1. Ghi rõ góc nhìn: nông hộ, tổ chức thực hiện hay xã hội.
2. Ghi **năm** của từng khoản chi và thu, không chỉ tổng.
3. Tính chi phí cơ hội từ năm ngừng sử dụng đất cũ.
4. Mỗi dịch vụ một đường cong phục hồi, trần thấp hơn hệ tham chiếu.
5. Báo cáo NPV ở nhiều discount rate (ví dụ 3%, 5%, 10%, 30%) và IRR.
6. Tính BCR trên giá trị đã chiết khấu; kiểm tra NPV, BCR, chi phí khớp nhau.
7. Ghi phương pháp định giá cho từng dịch vụ và nguồn của mọi giá.
8. Tính mức chi trả theo discount rate của người nhận, dồn vào những năm đầu.

## 11. Kết luận

Lợi ích của ANR đến muộn và lan ra hạ lưu, ra khí quyển. Chi phí đến sớm và nằm trên mảnh đất của một hộ. Một con số NPV duy nhất che mất cả hai điều đó.

Nếu bạn đang chuẩn bị đề xuất cho một khu ANR, có thể bắt đầu từ code ở mục 7: thay chi phí, chi phí cơ hội và lợi ích bằng số của địa điểm, giữ nguyên năm phát sinh của từng khoản. Sau đó đặt góc nhìn tài chính và góc nhìn kinh tế cạnh nhau, vẽ đường NPV theo discount rate thay cho một điểm, và cho mỗi dịch vụ một đường cong phục hồi có trần thấp hơn hệ tham chiếu. Khi trích dẫn kết quả của người khác, kiểm tra trước xem NPV, BCR và chi phí có khớp nhau, và đọc kỹ đơn vị của một tỷ lệ như "46%". Còn khi bàn chính sách, câu hỏi cần trả lời không phải là dự án có lãi không, mà là có lãi với ai, từ năm nào, và ai trả phần chênh lệch.

## Tài liệu tham khảo

ANR Practitioner Training Program. (2026). *Lesson 10: Assessing the benefits of ANR and modeling financial flows* [Slide bài giảng]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-10-English-.pdf

Arrow, K., Cropper, M., Gollier, C., Groom, B., Heal, G., Newell, R., Nordhaus, W., Pindyck, R., Pizer, W., Portney, P., Sterner, T., Tol, R. S. J., & Weitzman, M. (2013). Determining benefits and costs for future generations. *Science, 341*(6144), 349–350. https://doi.org/10.1126/science.1235665

Boardman, A. E., Greenberg, D. H., Vining, A. R., & Weimer, D. L. (2018). *Cost-benefit analysis: Concepts and practice* (5th ed.). Cambridge University Press. https://doi.org/10.1017/9781108235594

Busch, J., Bukoski, J. J., Cook-Patton, S. C., Griscom, B., Kaczan, D., Potts, M. D., Yi, Y., & Vincent, J. R. (2024). Cost-effectiveness of natural forest regeneration and plantations for climate mitigation. *Nature Climate Change, 14*(9), 996–1002. https://doi.org/10.1038/s41558-024-02068-1

Cook-Patton, S. C., Leavitt, S. M., Gibbs, D., Harris, N. L., Lister, K., Anderson-Teixeira, K. J., Briggs, R. D., Chazdon, R. L., Crowther, T. W., Ellis, P. W., Griscom, H. P., Herrmann, V., Holl, K. D., Houghton, R. A., Larrosa, C., Lomax, G., Lucas, R., Madsen, P., Malhi, Y., … Griscom, B. W. (2020). Mapping carbon accumulation potential from global natural forest regrowth. *Nature, 585*(7826), 545–550. https://doi.org/10.1038/s41586-020-2686-x

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

de Groot, R. S., Blignaut, J., van der Ploeg, S., Aronson, J., Elmqvist, T., & Farley, J. (2013). Benefits of investing in ecosystem restoration. *Conservation Biology, 27*(6), 1286–1293. https://doi.org/10.1111/cobi.12158

Drupp, M. A., Freeman, M. C., Groom, B., & Nesje, F. (2018). Discounting disentangled. *American Economic Journal: Economic Policy, 10*(4), 109–134. https://doi.org/10.1257/pol.20160240

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR): A practical manual*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/ca4191en/ca4191en.pdf

Gasparinetti, P., Brandão, D. O., Maningo, E. V., Khan, A., Cabanillas, F., Farfan, J., Román-Dañobeytia, F., Bahri, A. D., Ponlork, D., Lentini, M., Alexandre, N., & Araújo, V. da S. (2022). Economic feasibility of tropical forest restoration models based on non-timber forest products in Brazil, Cambodia, Indonesia, and Peru. *Forests, 13*(11), 1878. https://doi.org/10.3390/f13111878

Holden, S. T., Shiferaw, B., & Wik, M. (1998). Poverty, market imperfections and time preferences: Of relevance for environmental policy? *Environment and Development Economics, 3*(1), 105–130. https://doi.org/10.1017/S1355770X98000060

Johnston, R. J., Boyle, K. J., Adamowicz, W., Bennett, J., Brouwer, R., Cameron, T. A., Hanemann, W. M., Hanley, N., Ryan, M., Scarpa, R., Tourangeau, R., & Vossler, C. A. (2017). Contemporary guidance for stated preference studies. *Journal of the Association of Environmental and Resource Economists, 4*(2), 319–405. https://doi.org/10.1086/691697

Johnston, R. J., & Rosenberger, R. S. (2010). Methods, trends and controversies in contemporary benefit transfer. *Journal of Economic Surveys, 24*(3), 479–510. https://doi.org/10.1111/j.1467-6419.2009.00592.x

Molin, P. G., Chazdon, R., Frosini de Barros Ferraz, S., & Brancalion, P. H. S. (2018). A landscape approach for cost-effective large-scale forest restoration. *Journal of Applied Ecology, 55*(6), 2767–2778. https://doi.org/10.1111/1365-2664.13263

Moreno-Mateos, D., Power, M. E., Comín, F. A., & Yockteng, R. (2012). Structural and functional loss in restored wetland ecosystems. *PLoS Biology, 10*(1), e1001247. https://doi.org/10.1371/journal.pbio.1001247

Naime, J., Mora, F., Sánchez-Martínez, M., Arreola, F., & Balvanera, P. (2020). Economic valuation of ecosystem services from secondary tropical forests: Trade-offs and implications for policy making. *Forest Ecology and Management, 473*, 118294. https://doi.org/10.1016/j.foreco.2020.118294

Pacheco, P., Beatty, C., & Patel, J. (2024). An economic view on the costs and benefits of forest restoration. In P. Katila, C. J. Pierce Colfer, W. de Jong, G. Galloway, P. Pacheco, & G. Winkel (Eds.), *Restoring forests and trees for sustainable development* (pp. 238–260). Oxford University Press. https://doi.org/10.1093/9780197683958.003.0009

Pham, T. T., Bennett, K., Vu, T. P., Brunner, J., Le, N. D., & Nguyen, D. T. (2013). *Payments for forest environmental services in Vietnam: From policy to practice* (CIFOR Occasional Paper). Center for International Forestry Research. https://doi.org/10.17528/cifor/004247

Poorter, L., Bongers, F., Aide, T. M., Almeyda Zambrano, A. M., Balvanera, P., Becknell, J. M., Boukili, V., Brancalion, P. H. S., Broadbent, E. N., Chazdon, R. L., Craven, D., de Almeida-Cortez, J. S., Cabral, G. A. L., de Jong, B. H. J., Denslow, J. S., Dent, D. H., DeWalt, S. J., Dupuy, J. M., Durán, S. M., … Rozendaal, D. M. A. (2016). Biomass resilience of Neotropical secondary forests. *Nature, 530*(7589), 211–214. https://doi.org/10.1038/nature16512

Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường. (2021). *Báo cáo đánh giá hệ sinh thái quốc gia* (sáng kiến BES-Net). Hà Nội. https://files.ipbes.net/ipbes-web-prod-public-files/webform/impact_tracking_database/62518/202244%20Vietnams%20National%20Ecosystem%20Assessment.pdf
