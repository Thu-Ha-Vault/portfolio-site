---
title: >-
  Giám sát ANR: baseline, ô đối chứng và hệ sinh thái tham chiếu để chứng minh
  tác động
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - study-design
  - ecological-monitoring
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 7 Monitoring and assessment of ANR
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 13 Monitoring ANR,
  part 1 -  Establishing baseline, control and reference sites and data
  management.md
url: >-
  /blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
translationUrl: >-
  /en/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/
translationTitle: >-
  Monitoring ANR: baselines, control sites and reference ecosystems for proving
  impact
description: >-
  Thiết kế giám sát tái sinh tự nhiên có trợ giúp (ANR): baseline, ô đối chứng,
  BACI, pseudoreplication, hệ sinh thái tham chiếu và QA/QC dữ liệu, kèm code.
isIndex: false
---
Muốn chứng minh rừng mọc lại là nhờ tái sinh tự nhiên có trợ giúp (assisted natural regeneration, ANR) chứ không nhờ một năm mưa nhiều hay nhờ diễn thế tự nhiên, kế hoạch giám sát cần ba phép so sánh: với **baseline** (trước khi làm), với **khu đối chứng** (không làm) và với **hệ sinh thái tham chiếu** (đích đến). Ngoài thực địa, thiết kế mạnh nhất còn làm được là BACI (Before–After–Control–Impact) với nhiều khu đối chứng. Trong mô phỏng của Christie et al. (2019), BACI cho ước lượng chính xác hơn 3,8–5,6 lần so với chỉ so sánh có/không can thiệp, và 2,9–4,1 lần so với chỉ so sánh trước/sau. Các mục dưới dành cho sinh viên và cán bộ dự án cần viết phần phương pháp giám sát: chọn baseline, đặt ô đối chứng, tránh pseudoreplication, dựng reference model và quản lý dữ liệu, có kèm code Python chạy được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Baseline** cho biết "trước", **đối chứng** cho biết "nếu không làm gì", **tham chiếu** cho biết "đích đến". Thiếu một trong ba, câu hỏi tương ứng không trả lời được.
- **BACI nhiều đối chứng, đo lặp nhiều năm** là thiết kế khả thi mạnh nhất; tăng cỡ mẫu không cứu được thiết kế lệch (Christie et al., 2019).
- **Đơn vị lặp là khu, không phải ô**: 40 ô trong một cặp khu vẫn chỉ là n = 1 mỗi nhóm (Hurlbert, 1984).
- **Dữ liệu**: ô cố định có toạ độ, protocol chuẩn hoá, hiệu chuẩn nhóm đo, đo lại một phần ô, metadata.

</div>

## 1. Ba câu hỏi, ba phép so sánh

Một dự án ở Philippines cho thấy vì sao "rừng đã mọc lại" chưa phải bằng chứng. Oluwajuwon et al. (2026) đặt 50 ô 0,05 ha ở Bohol (20 ô) và Zambales (30 ô), chia đều giữa khu làm ANR (làm cỏ, làm đường băng cản lửa từ năm 2017) và khu tái sinh tự nhiên cùng lịch sử nhưng không can thiệp. Sau bảy năm, tác động của ANR lên đa dạng, cấu trúc và sinh khối phụ thuộc mạnh vào địa điểm. Ở Bohol tác động rõ; ở Zambales nó yếu hoặc không nhất quán. Nếu không có ô đối chứng, cả hai nơi đều dễ được báo cáo là thành công, vì ở đâu cây cũng mọc lại.

Vì vậy giám sát ANR cần ba phép so sánh (Hình 1). **Baseline** là điều kiện của khu phục hồi ngay trước can thiệp; thiếu nó thì không đánh giá được xu hướng ở cấp khu và không quy được thay đổi về can thiệp (Oluwajuwon & Giles, 2026). **Khu đối chứng** (control site) nằm trong hoặc gần dự án, không chịu can thiệp, dùng để ước lượng điều lẽ ra xảy ra nếu không làm gì. **Hệ sinh thái tham chiếu** (reference ecosystem) là khu ít bị suy thoái, dùng để dựng mô hình đích đến (Gann et al., 2019).

```mermaid
flowchart TB
    Q["ANR có tác động không,<br/>và còn cách đích bao xa?"] --> B["Trước – sau<br/>so với baseline"]
    Q --> C["Có – không<br/>so với khu đối chứng"]
    Q --> R["So với đích<br/>hệ sinh thái tham chiếu"]
    B --> B1["Loại khác biệt<br/>ban đầu"]
    C --> C1["Loại biến động chung<br/>theo thời gian"]
    R --> R1["Đo mức phục hồi<br/>so với mục tiêu"]
```

*Hình 1. Ba câu hỏi của giám sát ANR và phép so sánh tương ứng (vẽ theo Oluwajuwon & Giles, 2026).*

Ba phép so sánh không thay được cho nhau. Khu ANR có thể gấp đôi mật độ cây so với baseline mà không hơn gì đối chứng: khi đó tái sinh tự nhiên đã tự làm được việc ấy. Ngược lại, khu ANR có thể vượt xa đối chứng mà vẫn còn rất xa rừng tham chiếu.

Thiếu đối chứng còn gây sai lệch ở cấp tổng hợp. Các meta-analysis so sánh tái sinh tự nhiên với trồng rừng bị **sai lệch do chọn địa điểm** (site selection bias) theo chiều dương, vì tái sinh tự nhiên thường được nghiên cứu ở nơi vốn có rừng thứ sinh (Reid et al., 2018). Các ca ANR đã kể dưới góc kết quả (→ [các ca ANR không trồng bổ sung](/blog/case-studies-of-anr-part-1-without-enrichment-planting/)) được xem lại ở đây dưới góc thiết kế.

## 2. Khung suy luận nhân quả cho người làm thực địa

Tác động của ANR ở một khu là hiệu số giữa điều xảy ra khi làm ANR và điều *lẽ ra* xảy ra ở chính khu đó nếu không làm. Vế sau là **kịch bản phản thực** (counterfactual), không bao giờ quan sát được, nên phải ước lượng bằng một nhóm khác hoặc một thời điểm khác (→ Causal Inference: counterfactual và confounding). Mỗi thiết kế là một cách ước lượng vế đó, với nguồn sai lệch riêng (Bảng 1).

**Bảng 1.** Ba nguồn sai lệch chính và thiết kế khắc phục

| Nguồn sai lệch | Ví dụ trong ANR | Thiết kế khắc phục |
| --- | --- | --- |
| Khác biệt ban đầu | Khu ANR còn nhiều gốc cây sống hơn | Baseline; so sánh thay đổi thay vì giá trị cuối |
| Biến động chung theo thời gian | Năm mưa nhiều, diễn thế tự nhiên | Đối chứng đo đồng thời |
| Tự chọn địa điểm | Dự án chọn chỗ gần rừng, dễ thành công | Ghi tiêu chí chọn, nhiều đối chứng, phân bổ ngẫu nhiên khi được (Reid et al., 2018) |

Thử nghiệm lâm sàng đặt tên cho các ý này từ lâu. **Đối chứng song song** (parallel control) là một nhóm riêng. Nhóm này phải giống nhóm can thiệp ngay từ đầu, để kết quả không thể bị quy cho khác biệt ban đầu. **Tự đối chứng** (self-control) dùng chính đối tượng trước can thiệp làm đối chứng, và một thay đổi có ý nghĩa sau can thiệp vẫn chưa đủ để quy cho can thiệp (Indrayan, n.d.). Paired control trong ANR tương ứng với đối chứng song song, so sánh baseline với lần đo sau tương ứng với tự đối chứng, còn BACI ghép cả hai.

Khác biệt lớn nằm ở chỗ khu ANR hầu như không được bốc thăm. Người ta chọn nó vì có đất, chủ đất đồng ý và có sẵn nguồn tái sinh. Giám sát ANR vì thế thường là **bán thực nghiệm** (quasi-experiment), phải bù cho việc thiếu ngẫu nhiên bằng baseline, đối chứng đồng thời và nhiều khu lặp (→ [Statistic and Regression](/blog/statistic-and-regression/)).

## 3. Baseline: trực tiếp, hồi cứu và proxy

Baseline gồm cả thuộc tính sinh thái lẫn xã hội; kiểm kê baseline (baseline inventory) dùng để đặt mục tiêu, dựng reference model và chọn cách xử lý (Gann et al., 2019; Oluwajuwon & Giles, 2026). Giám sát baseline (baseline monitoring) thu dữ liệu mốc để đo thay đổi sau phục hồi (Nelson et al., 2024). Nguyên tắc là đo nhiều chỉ thị sinh thái và xã hội khớp mục tiêu dự án và khớp bộ sẽ đo về sau, thu dữ liệu thử (pilot) để xác định cỡ mẫu, và lấy mẫu cả khu sẽ làm ANR lẫn khu sẽ làm đối chứng (Oluwajuwon & Giles, 2026).

Ba cách lấy baseline, xếp theo độ tin cậy giảm dần (Oluwajuwon & Giles, 2026):

1. **Trực tiếp** (primary/direct): đo tại chỗ, định lượng, có hệ thống, trước can thiệp. Chính xác nhất, nên là mục tiêu của mọi dự án.
2. **Hồi cứu** (retrospective/reconstructed): dựng lại sau khi đã làm, từ ảnh vệ tinh, ảnh máy bay, hồ sơ, hiểu biết của người dân. Kém chính xác, có thể gây sai lệch, nhưng dùng được cho dự án đang chạy.
3. **Proxy**: dùng khu lân cận chịu nhiễu loạn tương tự, phải khớp đất, khí hậu, lịch sử sử dụng đất và mức suy thoái.

Dự án đã chạy mà chưa đo gì thì còn baseline hồi cứu. Ở Numinbah (Úc), baseline của mọi khu được dựng lại bằng ảnh hàng không lịch sử, bản đồ thảm thực vật và hồ sơ phục hồi (Oluwajuwon & Giles, 2026, mô tả nghiên cứu của Uebel et al., 2017; xem mục 9). Cái giá là độ phân giải. Ảnh máy bay cho thấy độ che phủ tán, nhưng không đếm được cây con hay định được loài. Vì thế baseline hồi cứu hợp với chỉ thị cấp cảnh quan như NDVI (mục 5) hơn là chỉ thị thành phần loài. Cùng logic áp dụng cho các lô khoanh nuôi xúc tiến tái sinh ở Việt Nam, biện pháp gần với ANR (→ [ANR là gì](/blog/introduction-to-anr/)), khi lô có ảnh vệ tinh và hồ sơ qua nhiều năm. Với baseline proxy, khu proxy khác loại đất hay từng bị đốt nhiều hơn sẽ đưa sai lệch "khác biệt ban đầu" trở lại.

Hai lỗi hay gặp: đổi bộ chỉ thị giữa baseline và các lần đo sau, và đo baseline khác mùa với các lần giám sát. Nên đo vào cùng thời điểm mỗi năm, ví dụ cuối mùa sinh trưởng, theo các mốc baseline, 6–12 tháng, 1–3 năm và từ 5 năm trở lên sau can thiệp (Oluwajuwon & Giles, 2026).

## 4. Khu đối chứng: chọn ở đâu, giống tới đâu, cách bao xa

Khu đối chứng cho phép định lượng tốc độ phục hồi so với tái sinh không trợ giúp, tính chi phí – hiệu quả và tránh thổi phồng kết quả (Oluwajuwon & Giles, 2026; → [chi phí của ANR](/blog/assessing-the-costs-of-anr/)). Khu đối chứng tốt giống khu ANR về sinh thái và kinh tế – xã hội ở baseline, nằm ngoài ảnh hưởng của can thiệp nhưng đủ gần để chịu cùng biến động tự nhiên như thời tiết (Stewart-Oaten et al., 1986).

### Khoảng cách: gợi ý, không phải quy chuẩn

Không có khoảng cách đối chứng "hoàn hảo". Với khu nhỏ, đồng nhất về đất, địa hình và lịch sử nhiễu loạn, 50–100 m có thể là lý tưởng; với cảnh quan lớn hoặc không đồng nhất, có thể cần 100–500 m để vừa giữ tương đồng vừa tránh **lan toả** (spillover) (Oluwajuwon & Giles, 2026). Đây là khuyến nghị thực hành, chưa có ngưỡng chung từ nguồn bình duyệt.

Lan toả đi theo nhiều đường: hạt phát tán sang, gia súc bị rào khỏi khu ANR dồn sang, lửa hoặc cỏ dại lan qua ranh giới. Hạt làm đối chứng tốt lên và che bớt tác động, còn gia súc dồn sang làm đối chứng xấu đi và phóng đại tác động (Hình 2).

![Khu ANR với vùng đệm không đặt ô, một đối chứng gần và một đối chứng xa](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-2-4293948b.webp)

*Hình 2. Khu ANR với vùng đệm không đặt ô, một đối chứng gần và một đối chứng xa; mũi tên đỏ là các đường lan toả có thể có (sơ đồ minh hoạ, không có số liệu thực).*

Ba lỗi hay gặp là đối chứng khác loại đất hoặc lịch sử sử dụng, đặt quá gần nên bị ảnh hưởng, và mất đối chứng theo thời gian do đổi mục đích sử dụng đất (Oluwajuwon & Giles, 2026). Rủi ro cuối giảm được nếu có thoả thuận bằng văn bản với chủ đất và chọn dư vài khu đối chứng. Gộp lại, việc chọn đối chứng đi theo bốn bước:

1. Liệt kê các biến có thể làm khu ANR khác ngay từ đầu: đất, độ dốc, hướng phơi, khoảng cách tới rừng, lịch sử cháy và chăn thả.
2. Khoanh ứng viên ngoài vùng đệm, cùng đơn vị cảnh quan, và đo baseline bằng cùng protocol, cùng mùa với khu ANR.
3. Giữ các ứng viên giống khu ANR nhất; còn dư thì chọn ngẫu nhiên.
4. Ghi lý do chọn và loại từng ứng viên vào metadata.

Đối chứng phù hợp nhất là tái sinh tự nhiên không trợ giúp. Ở rừng khô nhiệt đới Mexico, Méndez-Toribio et al. (2019) đặt sáu khối 25 m² trên mỗi bãi chăn thả bỏ hoang (3 bãi): ba khối gỡ dây leo và cày đất, ba khối để nguyên, đo trước và sau can thiệp.

Nên có nhiều đối chứng. Nghiên cứu chim ở các khu loại chăn thả tại Burkina Faso dùng hai kiểu đối chứng, "woody" (che phủ cây gỗ như khu rào) và "open" (sinh cảnh trống hơn), ghi âm thụ động qua mùa khô và mùa mưa (Quintas et al., 2025; Oluwajuwon & Giles, 2026). Underwood (1994) lập luận rằng một đối chứng duy nhất có thể biến động vì lý do riêng của nó. Ông đề xuất thiết kế bất đối xứng, gồm một khu tác động và nhiều khu đối chứng. Khi đó bạn ước lượng được biến động tự nhiên giữa các khu rồi hỏi khu ANR có nằm ngoài khoảng đó không.

## 5. Paired control và BACI

### 5.1. Paired control

Trong thiết kế ghép cặp (paired control), mỗi ô ANR ghép với một ô đối chứng gần đó. Ở Burkina Faso, Marcacci et al. (2025) nghiên cứu 27 khu loại trừ chăn thả rộng 3 ha do nông dân quản lý, chọn dọc gradient 6–18 năm kể từ khi rào (Oluwajuwon & Giles, 2026). Mỗi khu có một ô tròn bán kính 50 m, ghép với một ô đối chứng cùng cỡ liền kề về phía bắc. Mọi cây có đường kính ngang ngực (DBH) từ 5 cm được định danh; đa dạng tính bằng Hill numbers và phân tích bằng generalized linear mixed-effects models (GLMM) cùng PERMANOVA (Oluwajuwon & Giles, 2026). Khu rào có độ giàu loài cây cao hơn 121 %, mật độ cao hơn 360 %, thành phần loài khác, và khác biệt tăng theo thời gian (Marcacci et al., 2025). Ở Philippines, đo thêm cây sót, khoảng cách tới mảnh rừng, đất và hướng phơi giúp giải thích vì sao hiệu quả khác nhau giữa hai nơi (Oluwajuwon et al., 2026).

Nếu mọi ô đối chứng đặt cùng một hướng, gradient có hướng (độ dốc, lối đi của gia súc) có thể lẫn vào hiệu ứng; bốc thăm hướng đặt là cách rẻ để có bố trí xen kẽ (interspersion), điều kiện của thiết kế tốt theo Hurlbert (1984). Điểm yếu lớn nhất của paired control vẫn là thiếu số đo "trước". Nếu khu rào được chọn vì đất tốt hơn, nó sẽ chênh với ô bên cạnh ngay cả khi hàng rào chẳng có tác dụng gì.

### 5.2. BACI

BACI đo cả khu ANR và khu đối chứng trước và sau can thiệp:

$$\text{BACI} = (\bar{y}_{\text{ANR, sau}} - \bar{y}_{\text{ANR, trước}}) - (\bar{y}_{\text{ĐC, sau}} - \bar{y}_{\text{ĐC, trước}})$$

Trong mô hình thống kê, đó là hệ số tương tác Period × Treatment, cùng logic với difference-in-differences trong kinh tế lượng (Hình 3); Stewart-Oaten et al. (1986) là một trong những bài đầu bàn về lấy mẫu lặp theo thời gian cho cặp khu tác động – đối chứng.

![Interaction plot của thiết kế BACI trên dữ liệu mô phỏng (6 khu ANR, 6 khu đối chứng)](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-3-8be6b4dc.webp)

*Hình 3. Interaction plot của thiết kế BACI trên dữ liệu mô phỏng (6 khu ANR, 6 khu đối chứng). Đường chấm là quỹ đạo khu ANR nếu chỉ thay đổi như đối chứng.*

Trong mô phỏng của Hình 3, tái sinh tự nhiên làm mọi khu tăng khoảng 8 cây/100 m² sau 5 năm, ANR cộng thêm 6. Khu ANR tăng từ 11,8 lên 26,0, nên so sánh trước – sau báo tác động 14,2, gần gấp đôi giá trị thật, vì gộp cả phần cây tự mọc. Trừ phần tăng của đối chứng (10,2 lên 19,9), BACI ước lượng 4,5. Chỉ so giá trị sau (6,1) lần này tình cờ gần giá trị thật hơn, nhưng đó là may. Khu ANR mô phỏng vốn cao hơn đối chứng 1 cây/100 m² từ đầu, nên lặp nhiều lần thì so giá trị sau cho khoảng 7, còn BACI cho đúng 6. Con số 4,5 lệch chỉ vì nhiễu ngẫu nhiên với 6 khu mỗi nhóm.

Muốn so độ chính xác phải lặp hàng nghìn lần, như Christie et al. (2019) đã làm (Bảng 2). Họ còn thấy tăng cỡ mẫu làm BACI chính xác hơn. Với thiết kế đơn giản, nó chỉ làm ước lượng lệch chụm hơn. Tăng vừa phải số khu lặp ở cả hai nhóm có lợi hơn tăng mạnh ở một nhóm.

**Bảng 2.** So sánh các thiết kế giám sát (độ chính xác theo Christie et al., 2019)

| Thiết kế | Cần | Kiểm soát | So với BACI |
| --- | --- | --- | --- |
| After-only | đo sau | không | kém 6,8–10,8 lần |
| Before–After | baseline | khác biệt ban đầu | kém 2,9–4,1 lần |
| Control–Impact | đối chứng | biến động thời gian | kém 3,8–5,6 lần |
| Control–Impact phân bổ ngẫu nhiên (RCT) | đối chứng, bốc thăm khu làm | biến động thời gian, tự chọn | kém 1,1–1,5 lần |
| BACI | baseline + đối chứng | khác biệt ban đầu, biến động thời gian | mốc so sánh |

BACI cũng có giới hạn. Trong thí nghiệm BACI 9 năm của Smokorowski và Randall (2017), BACI phát hiện được tác động mà Before–After và Control–Impact bỏ sót, nhưng kết luận đổi theo số năm và các năm sau tác động được đưa vào phân tích. Wauchope et al. (2021) chỉ ra so sánh trung bình trước – sau có thể bỏ sót trường hợp can thiệp làm đổi xu hướng. Với ANR, cần nhiều lần đo sau can thiệp theo lịch ở mục 3.

Ở Senegal, Meroni et al. (2017) dựng BACI bằng NDVI từ MODIS (250 m) và Landsat (30 m), với nhiều đối chứng chọn ngẫu nhiên từ các ô có lớp phủ giống khu can thiệp trước khi làm; trong 15 can thiệp, chỉ khoảng một phần ba cải thiện có ý nghĩa, khớp với đánh giá thực địa độc lập.

Đoạn code dưới tính BACI trên một bảng nhỏ, lấy khu làm đơn vị phân tích. Đây là bộ dữ liệu riêng (3 + 3 khu), không phải dữ liệu của Hình 3.

```python
import io
import pandas as pd
from scipy import stats

# Dữ liệu minh hoạ (mô phỏng): mật độ cây tái sinh trung bình mỗi khu, cây/100 m²
csv = """site,treatment,period,density
A1,ANR,before,12.1
A1,ANR,after,27.4
A2,ANR,before,10.8
A2,ANR,after,24.9
A3,ANR,before,13.0
A3,ANR,after,26.2
C1,control,before,11.5
C1,control,after,20.3
C2,control,before,9.9
C2,control,after,18.1
C3,control,before,12.4
C3,control,after,21.0
"""
df = pd.read_csv(io.StringIO(csv))

# 1) Bảng 2 × 2 trung bình: Period × Treatment
print(df.pivot_table(index="treatment", columns="period", values="density").round(2))

# 2) Thay đổi trước → sau của từng khu (đơn vị phân tích là KHU, không phải ô)
wide = df.pivot(index=["site", "treatment"], columns="period", values="density").reset_index()
wide["change"] = wide["after"] - wide["before"]
anr = wide.loc[wide.treatment == "ANR", "change"]
ctl = wide.loc[wide.treatment == "control", "change"]

# 3) Ước lượng BACI = (thay đổi ở ANR) − (thay đổi ở đối chứng)
baci = anr.mean() - ctl.mean()
t = stats.ttest_ind(anr, ctl)          # so sánh thay đổi giữa hai nhóm khu, n = 3 mỗi nhóm
print(f"BACI = {baci:.2f} cây/100 m²; t = {t.statistic:.2f}, p = {t.pvalue:.4f}")
```

Kết quả: BACI = 5,67 cây/100 m² (t = 8,95; p = 0,0009). Kiểm định dùng 3 giá trị thay đổi mỗi nhóm, tức số khu, không dùng số ô hay số cây (mục 6).

## 6. Pseudoreplication và lấy mẫu đúng đơn vị

Hurlbert (1984) định nghĩa **pseudoreplication** là dùng thống kê suy luận để kiểm định tác động của xử lý khi xử lý không được lặp (dù mẫu có lặp) hoặc khi các lần lặp không độc lập. Ông rà 176 nghiên cứu thực nghiệm và gặp lỗi này ở 27 %, tức 48 % số nghiên cứu có dùng thống kê suy luận. Trong ANR, ví dụ điển hình là một khu ANR và một khu đối chứng, mỗi khu 20 ô. Bạn có 40 ô nhưng mỗi xử lý chỉ có một lần lặp. Khác biệt giữa hai khu có thể đến từ vị trí chứ không từ ANR (Hình 4).

![Trái: 40 ô trong một cặp khu (n thật = 1 mỗi nhóm)](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-4-aa4c960f.webp)

*Hình 4. Trái: 40 ô trong một cặp khu (n thật = 1 mỗi nhóm). Phải: 10 cặp khu, mỗi khu 4 ô (n thật = 10 cặp).*

Các kiểu lấy mẫu thường dùng là ngẫu nhiên (giảm sai lệch do người đo tự chọn chỗ), hệ thống (dễ tìm lại), phân tầng (cảnh quan không đồng nhất) và lồng nhau (nested), ví dụ cây gỗ trong ô 20 × 20 m, cây non và cây con trong ô phụ 5 × 5 m (Oluwajuwon & Giles, 2026; → [phương pháp lấy mẫu](/blog/phuong-phap-lay-mau/)). Các kiểu này giúp ước lượng chính xác *trong* một khu; suy rộng tác động của ANR thì cần nhiều khu lặp.

Mô phỏng sau cho thấy hậu quả. Mật độ cây tái sinh mỗi ô bằng 20 cây/ô cộng hiệu ứng ngẫu nhiên của cặp (SD 3), của khu (SD 2,5) và của ô (SD 5). **ANR không có tác động thật.** Lặp 5.000 lần, rồi đếm tỷ lệ lần cho p < 0,05.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(2026)
N_SIM = 5000
MU, SD_PAIR, SD_SITE, SD_PLOT = 20.0, 3.0, 2.5, 5.0   # mật độ cây tái sinh / ô

def simulate(n_pairs, plots_per_site):
    """Mảng (n_pairs, 2, plots): [:,0] = ANR, [:,1] = đối chứng; hiệu ứng ANR thật = 0."""
    pair = rng.normal(0, SD_PAIR, (n_pairs, 1, 1))
    site = rng.normal(0, SD_SITE, (n_pairs, 2, 1))
    plot = rng.normal(0, SD_PLOT, (n_pairs, 2, plots_per_site))
    return MU + pair + site + plot

fp = {"A: 1 cặp khu, t-test 40 ô": 0,
      "B1: 10 cặp khu, t-test 80 ô": 0,
      "B2: 10 cặp khu, paired t-test trên trung bình khu": 0}
for _ in range(N_SIM):
    a = simulate(1, 20)
    fp["A: 1 cặp khu, t-test 40 ô"] += stats.ttest_ind(a[0, 0], a[0, 1]).pvalue < 0.05
    b = simulate(10, 4)
    fp["B1: 10 cặp khu, t-test 80 ô"] += stats.ttest_ind(b[:, 0].ravel(), b[:, 1].ravel()).pvalue < 0.05
    m = b.mean(axis=2)
    fp["B2: 10 cặp khu, paired t-test trên trung bình khu"] += stats.ttest_rel(m[:, 0], m[:, 1]).pvalue < 0.05

for k, v in fp.items():
    p = v / N_SIM
    se = (p * (1 - p) / N_SIM) ** 0.5
    print(f"{k}: {p:.3f} (±{1.96*se:.3f})")
```

Tỷ lệ dương tính giả là 42,0 % với một cặp khu và t-test trên 40 ô, 7,5 % khi có 10 cặp khu nhưng vẫn coi 80 ô là độc lập, và 4,5 % khi phân tích đúng đơn vị (Hình 5).

![Tỷ lệ dương tính giả trong 5.000 lần mô phỏng không có hiệu ứng ANR thật](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-5-4dd627fa.webp)

*Hình 5. Tỷ lệ dương tính giả trong 5.000 lần mô phỏng không có hiệu ứng ANR thật.*

<div class="callout callout-warning">
<p class="callout-title">Đây là mô phỏng</p>

Các tỷ lệ phụ thuộc vào độ lệch chuẩn đã chọn và chỉ minh hoạ cơ chế thống kê, không phải kết quả thực địa.

</div>

Thiết kế A sai nặng vì hai khu luôn khác nhau do vị trí, và t-test trên 40 ô coi khác biệt đó là tác động của ANR. Thêm ô chỉ làm kết luận sai trông chắc chắn hơn. B1 vẫn vượt mức 5 % vì coi các ô cùng khu là độc lập. Chỉ B2, phân tích trên trung bình khu và giữ cấu trúc cặp, giữ đúng mức sai lầm loại I. Mixed-effects models với hiệu ứng ngẫu nhiên cho khu hoặc cặp, ô lồng trong khu và đo lặp theo thời gian là cách tổng quát hơn (Bolker et al., 2009).

Về cỡ mẫu, thu dữ liệu thử để quyết định số ô; khu biến động lớn thì chia thành đơn vị nhỏ hơn theo thuộc tính riêng và lấy baseline riêng (Oluwajuwon & Giles, 2026). Dữ liệu thử còn cho biết biến động giữa các khu lớn hay nhỏ so với giữa các ô. Nếu giữa các khu chênh nhiều, thêm khu có lợi hơn thêm ô. Nếu chỉ đủ tiền cho một cặp khu, hãy báo cáo như nghiên cứu ca (case study) mô tả, không gắn p-value cho "tác động của ANR".

## 7. Hệ sinh thái tham chiếu, reference model và chronosequence

Đối chứng cho biết ANR góp phần bao nhiêu, không cho biết rừng đã phục hồi tới đâu. Khu tham chiếu (reference site) là khu có thật dùng để dựng **mô hình tham chiếu** (reference model); nên dùng nhiều khu tham chiếu kết hợp thông tin khác (Gann et al., 2019). Khu tham chiếu cần tương đồng về kiểu thực vật, đất, địa hình, thuỷ văn, ít bị nhiễu loạn gần đây và cùng đơn vị cảnh quan (Oluwajuwon & Giles, 2026).

Reference model mô tả sáu thuộc tính: không còn đe doạ, điều kiện vật lý, thành phần loài, đa dạng cấu trúc, chức năng hệ sinh thái và trao đổi với bên ngoài (Gann et al., 2019). Khi gần dự án không còn rừng nguyên sinh, model dựng từ nhiều khu tương đồng nhưng ít suy thoái hơn, bổ sung bằng tư liệu lịch sử và hiểu biết địa phương.

Ở Uganda, Ssekuubwa et al. (2023) đo cây trong 63 ô 2.000 m² ở một rừng thứ sinh phục hồi bằng ANR (16–22 tuổi) và năm ô trong một rừng già, vào các năm 2011, 2014 và 2017. Sau 16–22 năm, rừng thứ sinh chưa đạt giá trị của rừng già ở phần lớn thuộc tính chức năng và sinh khối trên mặt đất. Tham chiếu không chứng minh ANR có tác dụng. Nó cho thấy rừng còn cách đích bao xa. Có điều năm ô trong một rừng già là cỡ mẫu nhỏ cho "đích"; càng nhiều khu tham chiếu càng tốt.

Với phục hồi chức năng (rehabilitation) và FMNR, mục tiêu là cải thiện một số thuộc tính chứ không khôi phục toàn vẹn, nên paired control hoặc BACI có thể đủ; reference model tự nhiên vẫn nên có để biểu thị điều kiện tối ưu cho đa dạng sinh học (Oluwajuwon & Giles, 2026; → [FMNR](/blog/integrating-anr-with-crop-timber-or-livestock-production/)).

### Chronosequence dùng được tới đâu

Chronosequence (thay thời gian bằng không gian) so các khu ở tuổi phục hồi khác nhau tại cùng một thời điểm. Johnson và Miyanishi (2008) cho biết trong vài nghiên cứu kinh điển, chuỗi diễn thế suy từ chronosequence bị bác bỏ khi kiểm tra bằng ô cố định dài hạn, phấn hoa và tái dựng lâm phần. Walker et al. (2010) cho rằng chronosequence chỉ phù hợp khi có bằng chứng các khu đi cùng một quỹ đạo: hợp với diễn thế hội tụ, ít loài, ít nhiễu loạn; kém hợp với hệ giàu loài, nhiễu loạn mạnh. Độ giàu loài, độ che phủ và cấu trúc dễ nghiên cứu bằng chronosequence hơn thành phần loài.

Rừng nhiệt đới giàu loài và nhiều nhiễu loạn rơi đúng vào trường hợp khó. Ở đó chronosequence hợp để đặt giả thuyết, còn muốn kiểm chứng thì cần ô cố định đo lặp. Nếu dùng chronosequence làm đối chứng, hãy ghi lịch sử từng khu: khu được làm sớm có thể chính là khu dễ nhất.

**Bảng 3.** Đối chứng, tham chiếu và chronosequence

| | Trả lời câu hỏi | Cần | Sai lệch chính |
| --- | --- | --- | --- |
| Khu đối chứng | ANR góp phần bao nhiêu? | Khu giống khu ANR ở baseline, đo đồng thời | Khác biệt ban đầu, lan toả, mất đối chứng |
| Khu tham chiếu | Còn cách đích bao xa? | Khu ít suy thoái, cùng cảnh quan | Không còn khu nguyên vẹn; một khu không đại diện |
| Chronosequence | Quỹ đạo phục hồi theo thời gian? | Nhiều khu ở các tuổi khác nhau | Các khu không cùng quỹ đạo |

## 8. Quản lý dữ liệu và QA/QC

Thiết kế tốt đến đâu cũng mất giá trị nếu năm thứ năm không ai tìm lại được ô, hoặc nhóm đo mới đo DBH ở độ cao khác. Đảm bảo chất lượng dữ liệu đi qua sáu giai đoạn: lập kế hoạch, chuẩn bị, thu thập, quản lý dữ liệu, phân tích và báo cáo, giám sát thích ứng (Oluwajuwon & Giles, 2026). Việc cụ thể: chọn thiết kế và mức replication ngay khi lập kế hoạch; chuẩn hoá protocol và thiết kế ô; tập huấn, hiệu chuẩn (calibration) giữa các nhóm đo; đánh dấu, định vị ô cố định ở mọi loại khu; đo lại một phần ô, kiểm tra dữ liệu nhập và ghi metadata.

Bảng dữ liệu nên theo nguyên tắc mỗi dòng một bản ghi, mỗi cột một trường, dòng đầu là tên biến kèm đơn vị, nhóm can thiệp và đối chứng mã hoá 1 và 0, số nhập dưới dạng số (Indrayan, n.d.). Với ANR cần thêm mã khu, mã cặp, mã ô, loại khu, lần đo, ngày, toạ độ và người đo (→ [metadata và độ tin cậy dữ liệu](/blog/prepare-data-for-exploration/)). Dữ liệu dài hạn nên theo nguyên tắc FAIR (Wilkinson et al., 2016) và có kế hoạch quản lý dữ liệu từ đầu dự án (Michener, 2015); giao thức giám sát của Hiệp ước Phục hồi Rừng Đại Tây Dương ở Brazil là ví dụ một bộ chỉ tiêu chuẩn hoá dùng chung cho nhiều dự án (Viani et al., 2017).

Một phần QA/QC tự động hoá được ngay khi nhập liệu. Code dưới tìm các lỗi hay gặp trên bảng mẫu năm dòng.

```python
import io
import pandas as pd

# Mẫu bảng dữ liệu giám sát (mỗi dòng = một cây đo ở một ô trong một lần đo); dữ liệu minh hoạ
csv = """plot_id,site_id,pair_id,site_type,visit,date,lat,lon,observer,species,dbh_cm,height_m,remeasure
A1-01,A1,P1,ANR,0,2026-11-20,11.7012,108.4521,NTH,Macaranga denticulata,6.2,5.5,0
A1-01,A1,P1,ANR,0,2026-11-20,11.7012,108.4521,NTH,Mallotus paniculatus,5.0,4.8,0
C1-01,C1,P1,control,0,2026-11-21,11.7031,108.4555,LVA,Macaranga denticulata,52,6.0,0
C1-01,C1,P1,control,0,2026-11-21,,108.4555,LVA,Mallotus paniculatus,4.1,3.9,0
R1-01,R1,,reference,0,2026-05-02,11.7102,108.4610,NTH,Castanopsis indica,35.5,18.0,0
"""
df = pd.read_csv(io.StringIO(csv), parse_dates=["date"])

checks = {
    "thiếu toạ độ": df[["lat", "lon"]].isna().any(axis=1),
    "dbh dưới ngưỡng 5 cm": df["dbh_cm"] < 5,
    "dbh lệch bất thường so với chiều cao (> 5 cm mỗi m)": df["dbh_cm"] / df["height_m"] > 5,
    "site_type ngoài danh mục": ~df["site_type"].isin(["ANR", "control", "reference"]),
    # khu tham chiếu không ghép cặp nên pair_id để trống; chỉ kiểm ô ANR và đối chứng
    "ô ANR/đối chứng thiếu pair_id": df["site_type"].isin(["ANR", "control"]) & df["pair_id"].isna(),
}
for name, mask in checks.items():
    if mask.any():
        print(f"[{name}] dòng:", list(df.index[mask]))

# Các lần đo của cùng một lượt (visit) nên rơi vào cùng mùa: cảnh báo nếu chênh nhau > 60 ngày
span = df.groupby("visit")["date"].agg(lambda d: (d.max() - d.min()).days)
print("Số ngày chênh trong mỗi lượt đo:", span.to_dict())
```

Trên bảng mẫu, code báo dòng chỉ số 3 (pandas đếm từ 0) thiếu toạ độ và có DBH 4,1 cm dưới ngưỡng, dòng chỉ số 2 có DBH 52 cm trên cây cao 6 m (nhiều khả năng là 5,2 cm gõ sai dấu thập phân), và lượt đo baseline kéo dài 203 ngày vì khu tham chiếu được đo vào tháng 5 thay vì tháng 11. Các ngưỡng ở đây chỉ là ví dụ; dự án đặt ngưỡng riêng theo loài và lịch đo. Code chỉ đánh dấu, không tự sửa. Người đo kiểm lại phiếu thực địa rồi mới sửa, và ghi lại thay đổi đó.

## 9. Ca Numinbah: một thiết kế nhiều đối chứng

Uebel et al. (2017) so ba loại khu ở Numinbah (Queensland, Úc): chỉ chăn thả (đối chứng), ngừng chăn thả, và ngừng chăn thả cộng xử lý cỏ ngoại lai bằng thuốc diệt cỏ (ANR), mỗi loại 5 khu lặp, mỗi khu cách rừng sót tối đa 120 m. Độ che phủ cây gỗ và cây bụi đo trong 3 ô 10 × 10 m dọc tuyến 50 m, cây tái sinh đếm trong dải 2,5 m mỗi bên tuyến, đo lặp trong giai đoạn 2005–2013 (Oluwajuwon & Giles, 2026). Nghiên cứu so phục hồi tới 10 năm sau khi ngừng chăn thả, có hoặc không có 4–6 năm ANR. Khu ANR có độ che phủ tán gấp ba, độ giàu loài cây gỗ và cây bụi bản địa gấp bốn, mật độ thân bản địa gấp hơn 40 lần so với khu không trợ giúp; chỉ loại chăn thả là không đủ, phải gỡ nhiều rào cản cùng lúc (Uebel et al., 2017).

Đối chứng hai cấp tách được tác động của từng rào cản. Nếu chỉ so ANR với khu chăn thả, bạn không biết phần cải thiện đến từ việc rào gia súc hay từ việc diệt cỏ. Năm khu lặp mỗi loại cho phép suy rộng ở cấp khu, và giới hạn 120 m tới rừng sót giữ nguồn hạt tương đương giữa các loại khu.

## 10. Kết luận và checklist thiết kế

Trước khi đặt ô đầu tiên, hãy trả lời mười câu hỏi sau:

1. Đã có baseline trực tiếp chưa? Nếu chưa, baseline hồi cứu dựa vào nguồn nào?
2. Bộ chỉ thị baseline có trùng với bộ sẽ đo sau can thiệp và ở khu tham chiếu không?
3. Khu đối chứng có giống khu ANR ở baseline không?
4. Đối chứng có nằm ngoài các đường lan toả (hạt, gia súc, lửa, cỏ dại) không?
5. Mỗi nhóm có bao nhiêu khu lặp độc lập, và con số đó có dựa trên dữ liệu thử không?
6. Có nhiều hơn một đối chứng và có đối chứng dự phòng không?
7. Lịch đo gồm những mốc nào, mọi khu có được đo cùng mùa không?
8. Đơn vị phân tích là khu, cặp hay ô, và mô hình thống kê có phản ánh đúng điều đó không?
9. Reference model dựng từ những khu và nguồn nào?
10. Ai giữ dữ liệu và metadata, người kế nhiệm có tìm lại được ô không?

Các nguồn ở trên gặp nhau ở một điểm: thiết kế yếu không sửa được bằng phân tích tốt. Với thiết kế đơn giản, tăng cỡ mẫu chỉ làm ước lượng lệch chụm hơn (Christie et al., 2019), và 40 ô trong một cặp khu vẫn là một lần lặp (Hurlbert, 1984). Phần tiếp theo của series bàn đo cái gì và dùng kết quả để quản lý thích ứng ra sao (→ [đánh giá kết quả và quản lý thích ứng](/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/)).

## Tài liệu tham khảo

Bolker, B. M., Brooks, M. E., Clark, C. J., Geange, S. W., Poulsen, J. R., Stevens, M. H. H., & White, J.-S. S. (2009). Generalized linear mixed models: A practical guide for ecology and evolution. *Trends in Ecology & Evolution, 24*(3), 127–135. https://doi.org/10.1016/j.tree.2008.10.008

Christie, A. P., Amano, T., Martin, P. A., Shackelford, G. E., Simmons, B. I., & Sutherland, W. J. (2019). Simple study designs in ecology produce inaccurate estimates of biodiversity responses. *Journal of Applied Ecology, 56*(12), 2742–2754. https://doi.org/10.1111/1365-2664.13499

Gann, G. D., McDonald, T., Walder, B., Aronson, J., Nelson, C. R., Jonson, J., Hallett, J. G., Eisenberg, C., Guariguata, M. R., Liu, J., Hua, F., Echeverría, C., Gonzales, E., Shaw, N., Decleer, K., & Dixon, K. W. (2019). International principles and standards for the practice of ecological restoration. Second edition. *Restoration Ecology, 27*(S1). https://doi.org/10.1111/rec.13035

Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs, 54*(2), 187–211. https://doi.org/10.2307/1942661

Indrayan, A. (n.d.). *Block 4: Clinical trials* (MSTE-003 Bio-Statistics-I). Indira Gandhi National Open University.

Johnson, E. A., & Miyanishi, K. (2008). Testing the assumptions of chronosequences in succession. *Ecology Letters, 11*(5), 419–431. https://doi.org/10.1111/j.1461-0248.2008.01173.x

Marcacci, G., Kaboré, R. R., Zongo, A. N., Zoubga, S. T., Diakité, B., Spaar, R., Kaguembèga-Müller, F., & Jacot, A. (2025). The potential of farmer-managed small-scale grazing exclusions as an adaptive management to restore degraded lands in arid regions. *Biological Conservation, 302*, 110949. https://doi.org/10.1016/j.biocon.2024.110949

Méndez-Toribio, M., Benítez-Malvido, J., Zermeño-Hernández, I. E., & Castillo-Mandujano, J. (2019). Removal of climbing plants and soil plowing as a strategy to enhance forest recovery in tropical dry forests old fields. *Ecological Restoration, 37*(2), 113–122. https://doi.org/10.3368/er.37.2.113

Meroni, M., Schucknecht, A., Fasbender, D., Rembold, F., Fava, F., Mauclaire, M., Goffner, D., Di Lucchio, L. M., & Leonardi, U. (2017). Remote sensing monitoring of land restoration interventions in semi-arid environments with a before–after control-impact statistical design. *International Journal of Applied Earth Observation and Geoinformation, 59*, 42–52. https://doi.org/10.1016/j.jag.2017.02.016

Michener, W. K. (2015). Ten simple rules for creating a good data management plan. *PLOS Computational Biology, 11*(10), e1004525. https://doi.org/10.1371/journal.pcbi.1004525

Nelson, C. R., Hallett, J. G., Romero Montoya, A. E., et al. (2024). *Standards of practice to guide ecosystem restoration – A contribution to the United Nations Decade on Ecosystem Restoration 2021–2030*. FAO, SER & IUCN CEM. https://doi.org/10.4060/cc9106en

Oluwajuwon, T. V., Chazdon, R. L., Ota, L., Gregorio, N., & Herbohn, J. (2026). Early ecological outcomes of assisted natural regeneration are strongly site-dependent: Evidence from the Philippines. *Environmental Challenges, 22*, 101433. https://doi.org/10.1016/j.envc.2026.101433

Oluwajuwon, T., & Giles, A. (2026). *Lesson 13: Monitoring ANR, part 1: Establishing baseline and control sites, data management* [Slide bài giảng]. ANR Practitioner Training Program 2026, Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-13-English-.pdf

Quintas, I., Marcacci, G., Zongo, A. N., Korner, P., Kuttnig, A., Spaar, R., Diakité, B., Kaguembèga-Müller, F., & Jacot, A. (2025). Seasonal effects of farmer-managed livestock grazing exclusions on bird communities in Burkina Faso. *Ecological Applications, 35*(8), e70160. https://doi.org/10.1002/eap.70160

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Smokorowski, K. E., & Randall, R. G. (2017). Cautions on using the Before-After-Control-Impact design in environmental effects monitoring programs. *FACETS, 2*, 212–232. https://doi.org/10.1139/facets-2016-0058

Ssekuubwa, E., van Goor, W., Snoep, M., Riemer, K., Wanyama, F., Waiswa, D., Yikii, F., & Tweheyo, M. (2023). Tree functional composition, functional diversity, and aboveground biomass show dissimilar trajectories in a tropical secondary forest restored through assisted natural regeneration. *Ecology and Evolution, 13*(3), e9870. https://doi.org/10.1002/ece3.9870

Stewart-Oaten, A., Murdoch, W. W., & Parker, K. R. (1986). Environmental impact assessment: "Pseudoreplication" in time? *Ecology, 67*(4), 929–940. https://doi.org/10.2307/1939815

Uebel, K., Wilson, K. A., & Shoo, L. P. (2017). Assisted natural regeneration accelerates recovery of highly disturbed rainforest. *Ecological Management & Restoration, 18*(3), 231–238. https://doi.org/10.1111/emr.12277

Underwood, A. J. (1994). On beyond BACI: Sampling designs that might reliably detect environmental disturbances. *Ecological Applications, 4*(1), 3–15. https://doi.org/10.2307/1942110

Viani, R. A. G., Holl, K. D., Padovezi, A., Strassburg, B. B. N., Farah, F. T., Garcia, L. C., Chaves, R. B., Rodrigues, R. R., & Brancalion, P. H. S. (2017). Protocol for monitoring tropical forest restoration: Perspectives from the Atlantic Forest Restoration Pact in Brazil. *Tropical Conservation Science, 10*, 1940082917697265. https://doi.org/10.1177/1940082917697265

Walker, L. R., Wardle, D. A., Bardgett, R. D., & Clarkson, B. D. (2010). The use of chronosequences in studies of ecological succession and soil development. *Journal of Ecology, 98*(4), 725–736. https://doi.org/10.1111/j.1365-2745.2010.01664.x

Wauchope, H. S., Amano, T., Geldmann, J., Johnston, A., Simmons, B. I., Sutherland, W. J., & Jones, J. P. G. (2021). Evaluating impact using time-series data. *Trends in Ecology & Evolution, 36*(3), 196–205. https://doi.org/10.1016/j.tree.2020.11.001

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18
