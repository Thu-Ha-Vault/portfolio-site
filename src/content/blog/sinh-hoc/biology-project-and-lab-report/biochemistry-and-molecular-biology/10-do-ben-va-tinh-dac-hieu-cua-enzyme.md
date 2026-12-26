---
title: 'Độ bền và tính đặc hiệu của enzyme: tối ưu không có nghĩa là bền'
type: article
tags:
  - article
  - biology
  - biochemistry
  - enzyme-stability
  - substrate-specificity
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 10 - Độ bền và tính đặc hiệu
  của enzyme.md
url: /blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 10
translationUrl: /en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/
translationTitle: 'Enzyme Stability and Specificity: Optimal Does Not Mean Stable'
description: >-
  Phân biệt nhiệt độ tối ưu với độ bền của enzyme (hoạt tính còn lại, T50, t½,
  Tm) và đọc phép thử đặc hiệu của α-amylase, urease, invertase.
isIndex: false
---
Nhiệt độ tối ưu (optimum temperature, Topt) là nhiệt độ mà enzyme chạy nhanh nhất khi được đo ngay tại nhiệt độ đó; độ bền nhiệt (thermostability) là phần hoạt tính còn lại sau khi enzyme bị ủ ở một nhiệt độ rồi được đưa về điều kiện chuẩn để đo. Hai con số này không trùng nhau: một α-amylase của vi khuẩn ưa nhiệt *Anoxybacillus* khi không có Ca²⁺ có Topt 60 °C, T50 63,5 °C và Tm 67,3 °C, còn khi có Ca²⁺ cả ba tăng khoảng 10 °C (Liao et al., 2019). Tính đặc hiệu cơ chất cũng là chuyện mức độ: urease đậu jack thuỷ phân urea với kcat 5870 s⁻¹, nhưng vẫn thuỷ phân acetamide với kcat 0,55 s⁻¹ (Dixon et al., 1980). Nếu bạn đang viết báo cáo thực hành enzyme, bài này đi qua một bộ dữ liệu α-amylase, urease và invertase: đọc kết quả thế nào, tính gì, và còn thiếu những đối chứng nào.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Tối ưu đo hoạt tính *tại* điều kiện khảo sát; độ bền đo hoạt tính *còn lại* sau khi ủ trước rồi đo ở điều kiện chuẩn.
- T50 là nhiệt độ ủ mà sau thời gian cố định còn 50 % hoạt tính; t½ là thời gian ủ ở một nhiệt độ để còn 50 %; Tm đo cấu trúc, không đo hoạt tính.
- Mất hoạt tính khi đo tại pH 5,3 nhưng hồi phục khi đưa về pH 6,5 là dấu hiệu ức chế thuận nghịch; mất sau 30 phút ở 100 °C là bất hoạt không thuận nghịch.
- Urease không đặc hiệu "tuyệt đối": kcat với acetamide thấp hơn urea khoảng 10⁴ lần, và phenolphthalein không thấy được sản phẩm của acetamide.
- Thiết kế chéo cơ chất × enzyme là đối chứng mạnh nhưng còn thiếu ống không enzyme.

</div>

## 1. Tối ưu và bền: hai câu hỏi khác nhau

### 1.1. Nhiệt độ tối ưu phụ thuộc thời gian đo

Khi bạn đo hoạt tính enzyme ở nhiều nhiệt độ, hai quá trình xảy ra cùng lúc. Tốc độ xúc tác tăng theo nhiệt độ như mọi phản ứng hoá học. Đồng thời, ở nhiệt độ cao, một phần enzyme mất cấu trúc và ngừng hoạt động theo thời gian. Đỉnh của đường cong hoạt tính theo nhiệt độ là điểm cân bằng giữa hai xu hướng ấy. Vì thế nó dịch theo thời gian đo: phép đo 10 phút cho Topt cao hơn phép đo 60 phút, vì trong 60 phút enzyme có thêm thời gian bị bất hoạt. Gọi đó là nhiệt độ tối ưu biểu kiến thì chính xác hơn.

Daniel và cộng sự (2001) chỉ ra rằng không phải mọi đỉnh nhiệt độ đều do bất hoạt. Họ đề xuất Equilibrium Model: bên cạnh dạng hoạt động và dạng biến tính, enzyme còn có một dạng không hoạt động nhưng chưa biến tính, cân bằng nhanh với dạng hoạt động. Khi nhiệt độ tăng, cân bằng lệch về dạng không hoạt động, hoạt tính giảm dù enzyme chưa hỏng. Mô hình khớp với những số liệu mà năng lượng hoạt hoá và độ bền nhiệt không giải thích được (Daniel & Danson, 2010); Peterson và cộng sự (2007) mô tả cách đo các thông số của nó.

Trong thực tế, một con số nhiệt độ tối ưu chỉ có nghĩa khi đi kèm thời gian đo, pH, cơ chất và nồng độ ion. Nếu bạn chỉ thử ba mức 4, 55 và 100 °C, thì 55 °C là mức tốt nhất trong ba mức đã thử, chưa phải Topt.

### 1.2. Hoạt tính còn lại, T50, t½ và Tm

Độ bền trả lời câu hỏi khác: sau khi chịu một điều kiện trong một khoảng thời gian, enzyme còn giữ được bao nhiêu khả năng xúc tác? Cách đo chuẩn là ủ enzyme không có cơ chất ở điều kiện khảo sát, làm lạnh nhanh, rồi đo hoạt tính ở điều kiện chuẩn. **Hoạt tính còn lại** (residual activity) là hoạt tính đó chia cho hoạt tính của mẫu không xử lý, nhân 100 %.

Từ hoạt tính còn lại có hai đại lượng tóm tắt. **T50** là nhiệt độ ủ mà sau một thời gian cố định (thường 10–30 phút) enzyme còn 50 % hoạt tính. **t½** (thời gian bán huỷ) là thời gian ủ ở một nhiệt độ cố định để còn 50 %. Nếu bất hoạt theo bậc nhất, $A(t) = A_0 e^{-kt}$ và $t_{1/2} = \ln 2 / k$. **Tm** (nhiệt độ nóng chảy) lại đo cấu trúc: nhiệt độ mà một nửa phân tử ở dạng gấp cuộn và một nửa ở dạng duỗi, xác định bằng nhiệt lượng kế quét vi sai (DSC) hoặc phổ lưỡng sắc tròn (CD).

Liao và cộng sự (2019) đo đủ bốn đại lượng trên cùng một α-amylase (AGXA, từ *Anoxybacillus* sp. GXS-BL), với và không có Ca²⁺:

| Đại lượng | Cách đo trong nghiên cứu | Không Ca²⁺ | Có Ca²⁺ |
|---|---|---|---|
| Topt | hoạt tính trong 10 phút ở 40–80 °C, pH 8,0 | 60 °C | 70 °C |
| T50 | hoạt tính còn lại sau 30 phút ủ ở 60–80 °C | 63,5 °C | 73,8 °C |
| Tm | DSC | 67,3 °C | 77,8 °C |
| Sống sót ở 70 °C | hoạt tính còn lại theo thời gian ủ | mất hết sau 4 phút | còn trên 90 % sau 200 phút |

Ba con số nhiệt độ của cùng một enzyme cách nhau vài độ, và thứ tự Topt < T50 < Tm ở đây không phải quy luật chung. Khác biệt lớn nằm ở dòng cuối. Nếu chỉ đo Topt bằng phép thử 10 phút, bạn thấy hai dạng enzyme chênh nhau 10 °C và bỏ lỡ khác biệt giữa 4 phút và hơn 200 phút sống sót ở 70 °C.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp khi viết báo cáo</p>

- Viết "enzyme bền ở 80 °C" khi chỉ đo hoạt tính tại 80 °C trong vài phút. Đó là hoạt tính, không phải độ bền.
- Báo Topt mà không ghi thời gian đo, pH và nồng độ ion.
- Coi không đổi màu là hoạt tính bằng 0, trong khi kết luận đúng là hoạt tính dưới ngưỡng phát hiện trong thời gian thử.

</div>

### 1.3. Bất hoạt thuận nghịch và không thuận nghịch

Mất hoạt tính có thể hồi phục được hoặc không. Với α-amylase *Bacillus licheniformis*, Violet và Meunier (1989) cho thấy bất hoạt nhiệt không thuận nghịch đi qua hai bước, có một dạng trung gian phụ thuộc nhiệt độ. Khung Lumry–Eyring mô tả trường hợp chung: protein duỗi ra thuận nghịch, rồi dạng duỗi chịu một bước không thuận nghịch như kết tụ (Sanchez-Ruiz, 1992). Feller và cộng sự (1999) ghi nhận các α-amylase ưa ấm từ tuỵ lợn, tuyến nước bọt người, *B. amyloliquefaciens* và *B. licheniformis* đều duỗi không thuận nghịch khi đun.

Với α-amylase, Ca²⁺ là chất ổn định chính. Thẩm tách với chất tạo phức làm α-amylase *B. licheniformis* mất hoạt tính, nhưng mất thuận nghịch; khi có 5 mM CaCl₂, enzyme bền hoàn toàn dưới 75 °C (Violet & Meunier, 1989). Ở các α-amylase tương đồng, chiều cao rào năng lượng duỗi tỉ lệ với số ion Ca²⁺ gắn (Kumari et al., 2010). Công nghiệp tăng độ bền bằng cố định enzyme, chất ổn định và cải biến protein (Bommarius & Paye, 2013). Nhìn từ phía protein, biến tính do nhiệt và pH là cùng một hiện tượng mà bài [tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/) mô tả.

```mermaid
flowchart TB
    subgraph A["Đo tại chỗ (tối ưu)"]
        A1["Enzyme + cơ chất"] --> A2["Ủ ở nhiệt độ hoặc pH khảo sát"] --> A3["Đo sản phẩm"]
    end
    subgraph B["Ủ trước rồi đo (độ bền)"]
        B1["Enzyme, chưa có cơ chất"] --> B2["Ủ ở nhiệt độ hoặc pH khảo sát"] --> B3["Đưa về điều kiện chuẩn"] --> B4["Thêm cơ chất, đo hoạt tính còn lại"]
    end
```
*Hình 1. Hai cách đo trả lời hai câu hỏi. Đo tại chỗ cho biết enzyme chạy nhanh đến đâu trong điều kiện đó; ủ trước rồi đo cho biết enzyme còn lại bao nhiêu sau khi chịu điều kiện đó.*

## 2. Bốn thí nghiệm và cách mã hoá màu

Bộ dữ liệu dùng trong bài đến từ một buổi thực hành hoá sinh bậc đại học, mỗi điều kiện một ống, đọc màu bằng mắt. Thí nghiệm 1 (TN1) ủ 1 ml dung dịch α-amylase trong 30 phút ở 4 °C (thùng đá), 80 °C (nồi ổn nhiệt) và 100 °C (bếp đun), làm nguội, thêm 3 ml tinh bột 1 %, ủ ở 55 °C, thử Lugol trên bản sứ ở phút 0, 3, 6, 7 và 8,5, rồi thử cả ống khi dừng. TN2 trộn 0,1 ml α-amylase với 0,9 ml đệm pH 5,3, 6,5 hoặc 8,4, để 10 phút ở nhiệt độ phòng, thêm 5 ml đệm pH 6,5 và 1 ml tinh bột, ủ 55 °C và đọc sau 3 phút. TN3 cho 1 ml urease vào 4 ml urea 5 % hoặc acetamide 5 % có phenolphthalein. TN4 là thiết kế chéo: tinh bột và sucrose, mỗi cơ chất với α-amylase 1 % và với invertase nấm men; tinh bột đọc bằng Lugol, sucrose đọc bằng Fehling.

| TN | Câu hỏi | Biến | Đối chứng có sẵn | Đối chứng thiếu |
|---|---|---|---|---|
| 1 | Độ bền nhiệt | 4 / 80 / 100 °C, 30 phút | ống 4 °C làm tham chiếu | mẫu không xử lý ở nhiệt độ phòng; lặp lại |
| 2 | Độ bền pH | đệm pH 5,3 / 6,5 / 8,4, 10 phút | ống pH 6,5 | ống 0 phút ủ ở mỗi pH |
| 3 | Đặc hiệu urease | urea / acetamide | cặp cơ chất | không enzyme; enzyme không cơ chất |
| 4 | Đặc hiệu amylase, invertase | 2 cơ chất × 2 enzyme | mỗi enzyme làm đối chứng cho enzyme kia | cơ chất không enzyme |

Để so sánh các ống, màu Lugol được đổi sang thang thứ bậc: xanh đen = 0, đen = 1, đen nâu hoặc nâu đất = 2, nâu đỏ = 3, cam hoặc vàng cam = 4, vàng = 5. Từ 2 lên 3 không chắc bằng từ 4 lên 5, nên không tính trung bình mã màu. Đại lượng dùng được là thời điểm đạt màu vàng, gọi là điểm không màu (achromic point); hoạt tính tương đối tỉ lệ nghịch với thời gian đó, một ước lượng thô. Ống chưa vàng lúc dừng là dữ liệu bị kiểm duyệt phải: bạn chỉ biết thời gian đạt vàng dài hơn 8,5 phút. Cách iod cho màu theo độ dài chuỗi glucan được trình bày ở bài [định tính polysaccharide](/blog/cac-phan-ung-dinh-tinh-polysaccharide/).

## 3. Độ bền nhiệt: 80 °C còn, 100 °C mất

### 3.1. Đọc dữ liệu

![Mã màu Lugol theo thời gian ủ ở 55 °C của ba ống α-amylase đã xử lý 30 phút ở 4, 80 và 100 °C](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-1-849f0987.webp)
*Hình 2. Mã màu Lugol theo thời gian ủ ở 55 °C của ba ống α-amylase đã xử lý 30 phút ở 4, 80 và 100 °C. Một ống mỗi điều kiện; dữ liệu thực hành.*

Ống xử lý 80 °C đạt vàng ở phút 8,5. Ống 4 °C dừng ở đen nâu (mã 2), và khi nhỏ Lugol vào cả ống thì ra nâu đỏ đậm. Ống 100 °C giữ xanh đen suốt 8,5 phút.

Theo khung ở mục 1, ống 4 °C là mẫu tham chiếu: enzyme không chịu nhiệt, nên hoạt tính của nó là 100 %. Hoạt tính còn lại của ống 80 °C vì thế phải nhỏ hơn hoặc bằng 100 %. Dữ liệu lại cho ống 80 °C chạy nhanh hơn, tức là trên 100 %, điều mà mô hình đơn giản không cho phép. Chỗ này cần được giải thích. Nó không phải bằng chứng enzyme mạnh lên sau khi đun.

Ống 100 °C không đổi màu trong 8,5 phút: hoạt tính còn lại dưới ngưỡng phát hiện, chưa chắc bằng 0 %.

### 3.2. Nguồn enzyme quyết định cách đọc

Dữ liệu chỉ cho biết enzyme là dung dịch α-amylase 1 %, không cho biết loài nguồn. Mà α-amylase khác nhau rất xa về độ bền. α-Amylase *B. licheniformis* có nhiệt độ tối ưu 93 °C trong một nghiên cứu biểu hiện gene nhân dòng (Ortlepp et al., 1983) và 76 °C, pH tối ưu 5–7 ở một chủng khác (Bose & Das, 1996). Cấu trúc tinh thể của nó gồm ba miền với lõi (β/α)₈; độ bền nhiệt được gắn với các tương tác ion và cách đóng gói bên trong phân tử (Hwang et al., 1997). α-Amylase *Bacillus* bền nhiệt là enzyme chủ lực của công nghiệp chế biến tinh bột (Pandey et al., 2000).

Câu quen thuộc rằng đa số enzyme mất hoạt tính trên 70 °C đúng cho enzyme của sinh vật ưa ấm, nhưng không đúng cho enzyme vi khuẩn bền nhiệt. Kết quả còn hoạt tính sau 30 phút ở 80 °C phù hợp với một α-amylase vi khuẩn bền nhiệt hơn là với amylase nước bọt, nhưng chưa chứng minh được điều đó khi chưa biết nhãn chế phẩm.

Hai phép thử rẻ kiểm được giả thuyết này. Đo hoạt tính tại 55, 70 và 80 °C: nếu enzyme là α-amylase *Bacillus* bền nhiệt, hoạt tính ở 70–80 °C sẽ cao hơn ở 55 °C. Ủ enzyme 30 phút ở 80 °C có và không có EDTA: vì độ bền của α-amylase *B. licheniformis* phụ thuộc Ca²⁺ (Violet & Meunier, 1989), EDTA sẽ làm hoạt tính còn lại giảm rõ.

### 3.3. Ba giải thích cho chuyện ống 4 °C chậm hơn

**(a) Chênh nhiệt độ lúc bắt đầu.** Trộn 1 ml enzyme ở 4 °C với 3 ml tinh bột, giả sử ở 25 °C và có nhiệt dung như nước, hỗn hợp bắt đầu ở khoảng (1 × 4 + 3 × 25)/4 ≈ 20 °C. Ống 80 °C nếu chưa nguội hẳn có thể bắt đầu trên 55 °C. Nhưng ống nghiệm 4 ml trong nồi 55 °C thường cân bằng nhiệt sau vài phút, nên riêng giải thích này khó đủ cho khoảng chênh kéo dài suốt 8,5 phút.

**(b) Enzyme có Topt cao hơn 55 °C.** Nếu enzyme là α-amylase *Bacillus* bền nhiệt, ống 80 °C còn ấm sẽ chạy nhanh hơn nhiều trong vài phút đầu. (a) và (b) cộng hưởng, nhưng (b) chỉ đứng được khi enzyme đúng là loại bền nhiệt.

**(c) Biến thiên ngẫu nhiên hoặc thao tác.** Mỗi điều kiện một ống, giọt lấy ở những thời điểm hơi khác nhau; với một lần lặp, không loại trừ được khả năng này.

Cách kiểm: đặt nhiệt kế trong ống, cân bằng cả hai ống 5 phút ở 55 °C trước khi thêm tinh bột, thêm một mẫu không xử lý ở nhiệt độ phòng, lặp ba lần. Nếu sau khi cân bằng nhiệt hai ống đổi màu gần như cùng lúc, giải thích (a) đúng.

Đặt cạnh phép đo tại chỗ trong bài [ảnh hưởng của nhiệt độ, pH và ion lên amylase](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/), ống giữ ở 4 °C trong suốt 21 phút không thuỷ phân tinh bột, còn enzyme bảo quản ở 4 °C rồi đưa lên 55 °C vẫn chạy. Nhiệt độ thấp làm chậm phản ứng một cách thuận nghịch, dù cần nhớ hai phép đo có thể dùng hai nguồn enzyme khác nhau.

## 4. Độ bền pH: phép thử rõ nhất cho chuyện tối ưu khác bền

Với pH, so sánh giữa đo tại chỗ và ủ trước cho kết quả sạch hơn. Sau 3 phút ở 55 °C, ống ủ trước ở pH 6,5 vàng; ống pH 5,3 nâu đất trên bản sứ và vàng cam khi nhỏ Lugol vào cả ống; ống pH 8,4 xanh đen. Hoạt tính còn lại xếp theo thứ tự pH 6,5 > pH 5,3 ≫ pH 8,4. Ở pH 5,3 phần lớn hoạt tính còn lại; một lần đọc sau 3 phút không đủ để định lượng phần mất.

| pH | Đo tại chỗ (amylase nước bọt, 17 phút) | Ủ trước 10 phút, đo ở pH 6,5 (3 phút) | Diễn giải |
|---|---|---|---|
| 5,3 | xanh đen suốt 17 phút | nâu đất / vàng cam | phần lớn thuận nghịch |
| 6,5 – 6,8 | vàng ở phút 17 (pH 6,8) | vàng | vùng hoạt động tốt |
| 8,4 | xanh đen suốt 17 phút | xanh đen | không hồi phục trong phép thử |

Cột đo tại chỗ lấy từ một phép đo riêng với amylase nước bọt, còn mục 3.2 đã nói nguồn enzyme của bộ dữ liệu ủ trước chưa rõ. Hai cột vì thế có thể là hai enzyme khác nhau, và bảng chỉ cho thấy xu hướng, không cho phép so từng ô.

Trước hết, 0,9 ml đệm xử lý trộn với 5 ml đệm pH 6,5 chưa chắc cho pH 6,5. Nếu ba đệm cùng là hệ phosphate 1/15 M và pKa biểu kiến là 6,8 (đệm pha 2,5 ml Na₂HPO₄ + 2,5 ml KH₂PO₄ cho pH 6,8), có thể tính:

```python
import math

PKA2 = 6.8  # pKa' biểu kiến của H2PO4-/HPO4^2- trong đệm 1/15 M

def base_fraction(ph, pka=PKA2):
    """Tỉ lệ phosphate ở dạng HPO4^2- tại một pH."""
    r = 10 ** (ph - pka)
    return r / (1 + r)

def mix_ph(parts, pka=PKA2):
    """parts: danh sách (thể tích ml, pH) của các đệm cùng nồng độ phosphate."""
    base = sum(v * base_fraction(ph, pka) for v, ph in parts)
    acid = sum(v * (1 - base_fraction(ph, pka)) for v, ph in parts)
    return pka + math.log10(base / acid)

for ph_xu_ly in (5.3, 6.5, 8.4):
    ph_cuoi = mix_ph([(0.9, ph_xu_ly), (5.0, 6.5)])
    print(f"Ủ ở pH {ph_xu_ly}: pH lúc đo ≈ {ph_cuoi:.2f}")
# Ủ ở pH 5.3: pH lúc đo ≈ 6.41
# Ủ ở pH 6.5: pH lúc đo ≈ 6.50
# Ủ ở pH 8.4: pH lúc đo ≈ 6.68
```

Ống pH 8,4 đo ở khoảng pH 6,7, ống pH 5,3 ở khoảng 6,4, cả hai đều trong vùng enzyme hoạt động tốt. Vậy màu xanh đen của ống 8,4 không do pH lúc đo mà do enzyme đã mất hoạt tính trong 10 phút ủ, với điều kiện giả định về đệm là đúng. Giả định này có chỗ yếu: pH 8,4 cách pKa 6,8 hơn 1,5 đơn vị, nơi phosphate đệm kém, nên đệm pH 8,4 rất có thể là một hệ khác.

Kết quả pH 8,4 bất ngờ nhất và cần lặp lại. Vài giả thuyết kiểm được: pha loãng enzyme 10 lần trong đệm có thể làm mất Ca²⁺ gắn yếu, và chất tạo phức làm α-amylase *B. licheniformis* mất hoạt tính (Violet & Meunier, 1989); nếu đệm pH 8,4 có chất tạo phức Ca²⁺, đó là ứng viên đầu tiên. Lượng enzyme sau pha loãng thấp cũng làm phép thử 3 phút kém nhạy, và khả năng nhầm ống không loại trừ được.

Thiết kế còn thiếu một ống quan trọng: ở mỗi pH, một ống thêm đệm pH 6,5 ngay lập tức (0 phút ủ). Không có ống này, bạn không tách được ảnh hưởng tức thời của đệm với bất hoạt theo thời gian. Một dãy thời gian ủ 0, 10, 30 và 60 phút ở mỗi pH còn tốt hơn: nếu hoạt tính còn lại ở pH 5,3 gần như không đổi theo thời gian, ức chế ở pH đó là thuận nghịch; nếu nó giảm dần, enzyme đang bị biến tính chậm.

## 5. Urease: đặc hiệu rất cao, chưa phải tuyệt đối

Hai thí nghiệm còn lại không hỏi enzyme còn bao nhiêu nữa, mà hỏi enzyme chọn cơ chất nào. Ở TN3, ống urea chuyển hồng, ống acetamide không đổi màu. Urease thường được nêu làm ví dụ của đặc hiệu tuyệt đối, nhưng số liệu động học kể một chuyện khác. Dixon và cộng sự (1980) lần đầu cho thấy acetamide và N-methylurea là cơ chất của urease đậu jack; ở pH 7,0 và 38 °C, kcat là 5870 s⁻¹ với urea, 85 với formamide, 0,55 với acetamide và 0,075 với N-methylurea. Thiourea thì không bị thuỷ phân ở mức phát hiện được.

![kcat của urease đậu jack với bốn cơ chất, thang log](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-2-933e00fd.webp)
*Hình 3. kcat của urease đậu jack với bốn cơ chất, thang log. Vẽ lại từ số liệu của Dixon et al. (1980).*

Tỉ số kcat urea/acetamide là 5870/0,55 ≈ 10⁴. Gọi urease là enzyme đặc hiệu rất cao thì đúng hơn đặc hiệu tuyệt đối. Lượng sản phẩm enzyme tạo ra từ urea trong một giây, với acetamide ở nồng độ bão hoà cần khoảng ba giờ (5870/0,55 ≈ 10 700 giây); trong 10 phút ở lớp học, phần acetamide bị thuỷ phân nhỏ hơn ngưỡng phát hiện nhiều bậc. kcat chỉ là tốc độ tối đa; thước đo đặc hiệu đầy đủ hơn là kcat/Km, mà bài này không có số liệu cho acetamide.

Lý do thứ hai nằm ở chỉ thị: phenolphthalein không nhìn thấy sản phẩm của acetamide. Urease thuỷ phân urea thành NH₃ và carbamate, carbamate tự phân huỷ thành NH₃ thứ hai và carbonic acid; trong nước, sản phẩm là ammonium và hydrogen carbonate (International Union of Biochemistry and Molecular Biology [IUBMB], n.d.-c). Hai NH₃ trên một carbonic acid làm dung dịch kiềm, và phenolphthalein đổi màu trong vùng pH 8,2–9,8 (National Center for Biotechnology Information [NCBI], n.d.-c). Acetamide thuỷ phân cho acetic acid và NH₃ theo tỉ lệ 1:1, tức ammonium acetate:

```python
pka_acetic = 4.76            # acetic acid, 25 °C
pka_nh4 = 14 - 4.751         # từ pKb của NH3 ở 25 °C
print(f"pKa NH4+ = {pka_nh4:.2f}")
print(f"pH ammonium acetate ≈ {(pka_acetic + pka_nh4) / 2:.1f}")
# pKa NH4+ = 9.25
# pH ammonium acetate ≈ 7.0
```

Với pKa của acetic acid 4,76 và pKb của NH₃ 4,751 ở 25 °C (NCBI, n.d.-a, n.d.-b), dung dịch ammonium acetate có pH khoảng 7,0, thấp hơn ngưỡng đổi màu. Ngay cả khi acetamide có bị thuỷ phân, phenolphthalein vẫn không hồng. Muốn biết urease có thuỷ phân acetamide hay không, phải đo NH₄⁺ (thuốc thử Nessler hoặc phản ứng Berthelot) với thời gian ủ dài và lượng enzyme lớn.

TN3 cũng thiếu ba đối chứng: urea không enzyme, urease không cơ chất (chế phẩm có thể chứa đệm kiềm), và urea + acetamide + urease (kiểm tra acetamide không ức chế và chỉ thị vẫn đổi màu trong nền acetamide).

Về cấu trúc, trung tâm hoạt động của urease có hai nguyên tử Ni đặt sát nhau (Mazzei et al., 2020). Cơ chế do Dixon và cộng sự (1980) đề xuất ban đầu bắt đầu bằng phức urea gắn qua nguyên tử O vào một ion Ni²⁺; các bước tiếp theo là chủ đề của một cuộc tranh luận dài (Mazzei et al., 2020). Urease cũng có vị trí đặc biệt trong lịch sử: Sumner (1926) kết tinh urease từ đậu jack, mốc lần đầu cho thấy enzyme là protein và có thể kết tinh (IUBMB, n.d.-c).

## 6. α-Amylase và invertase: thiết kế chéo 2×2

![Kết quả thiết kế chéo cơ chất × enzyme](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-3-9691d858.webp)
*Hình 4. Kết quả thiết kế chéo cơ chất × enzyme. Ô xanh: có thuỷ phân; ô xám: không. Dữ liệu thực hành, một ống mỗi ô.*

Tinh bột với α-amylase cho màu vàng với Lugol (hết tinh bột); tinh bột với invertase cho xanh đậm (còn tinh bột). Sucrose với α-amylase cho Fehling xanh nhạt (không có đường khử); sucrose với invertase cho tủa đỏ gạch Cu₂O. Kết quả dương nằm trên đường chéo, âm nằm ngoài đường chéo.

Mỗi enzyme là đối chứng âm cho enzyme kia, mỗi cơ chất là đối chứng âm cho cơ chất kia. Nhờ vậy không thể giải thích kết quả chéo bằng enzyme hỏng hay thuốc thử hỏng.

Lý do đặc hiệu nằm ở liên kết bị cắt. α-Amylase (EC 3.2.1.1) cắt nội mạch các liên kết (1→4)-α-D-glucoside trong polysaccharide có từ ba đơn vị glucose nối α-1,4 trở lên (IUBMB, n.d.-a). Sucrose là α-glucose(1→2)β-fructose, không có liên kết α-1,4 nào. Invertase, tên hệ thống là β-fructofuranosidase (EC 3.2.1.26), thuỷ phân gốc β-D-fructofuranoside ở đầu không khử; nó nhận ra phía fructose của sucrose và ít kén chọn phía còn lại, và một số invertase còn tác dụng lên các fructooligosaccharide ngắn như raffinose (IUBMB, n.d.-b). Đó là đặc hiệu nhóm, không phải tuyệt đối. Cấu trúc invertase *Saccharomyces* có miền xúc tác β-propeller của họ GH32; các monomer ghép thành dimer, và cách ghép này hạn chế oligosaccharide dài hơn bốn đơn vị đi vào trung tâm hoạt động (Sainz-Polo et al., 2013).

Hai mô hình lịch sử thường được dùng để giải thích đặc hiệu là ổ khoá và chìa khoá (lock-and-key) của Fischer (1894) và khớp cảm ứng (induced fit) của Koshland (1958). Mô hình thứ nhất coi trung tâm hoạt động là một khuôn cứng vừa khít cơ chất; mô hình thứ hai cho rằng enzyme đổi hình dạng khi cơ chất gắn vào. Chúng hữu ích như hình ảnh, nhưng cấu trúc thật cho thấy đặc hiệu còn đến từ những phần ở xa trung tâm hoạt động, như các miền không xúc tác của invertase. Ở α-amylase *B. licheniformis*, ba gốc xúc tác Asp231, Glu261 và Asp328 nằm trong lõi (β/α)₈ (Hwang et al., 1997).

Ống 4 dương tính với Fehling vì cả glucose và fructose đều là đường khử. Fructose là ketose, nhưng trong kiềm nó đồng phân hoá qua chất trung gian enediol (chuyển vị Lobry de Bruyn–Alberda van Ekenstein) và bản thân nó khử Cu²⁺ (Speck, 1958; Delidovich & Palkovits, 2016); chi tiết ở bài [phản ứng định tính monosaccharide](/blog/cac-phan-ung-dinh-tinh-monosaccharide/).

Thiết kế vẫn có điểm yếu: không có ống cơ chất không enzyme; ống tinh bột không được thử Fehling (maltose và dextrin cũng khử Fehling); nhiệt độ ủ gắn với enzyme (amylase 55 °C, invertase nhiệt độ phòng) nên hai yếu tố bị gộp.

Thiết kế đề xuất là 3 × 2 ống, đọc bằng cả hai thuốc thử, ủ cùng một nhiệt độ, lặp ba lần. Bảng dưới ghi kết quả mong đợi nếu cả hai enzyme đặc hiệu như lý thuyết:

| Enzyme | Tinh bột: Lugol / Fehling | Sucrose: Lugol / Fehling |
|---|---|---|
| Không enzyme | xanh đen / âm | không đổi màu / âm |
| α-Amylase | vàng / dương | không đổi màu / âm |
| Invertase | xanh đen / âm | không đổi màu / dương |

Hàng không enzyme là thước đo nền: nếu sucrose không có enzyme đã cho Fehling dương (ví dụ do lẫn đường khử), kết quả của ống invertase mất ý nghĩa.

## 7. Quy trình đo độ bền làm được trong phòng thực hành

Gom các đề xuất trên lại, một buổi đo độ bền đúng nghĩa với dụng cụ thông thường có thể làm như sau. Liao và cộng sự (2019) làm gần như vậy: ủ 30 phút, làm lạnh 10 phút ở 4 °C, rồi đo hoạt tính còn lại ở điều kiện chuẩn.

1. Ủ enzyme không có cơ chất ở sáu nhiệt độ (ví dụ 25, 60, 70, 80, 90, 100 °C) trong ba thời gian (10, 30, 60 phút).
2. Làm lạnh nhanh trong đá, rồi cân bằng 5 phút ở nhiệt độ đo trước khi thêm cơ chất.
3. Đo hoạt tính bằng phép định lượng (đường khử bằng DNS hoặc iod–tinh bột đo quang) thay vì đọc màu bằng mắt.
4. Tính hoạt tính còn lại so với mẫu không xử lý, rồi tính k, t½ và T50 (code dưới).
5. Lặp lại có và không có Ca²⁺, có và không có EDTA.

```python
import numpy as np
import pandas as pd

# Dữ liệu MÔ PHỎNG (không phải số đo thật): hoạt tính sau ủ ở 70 °C
ti = pd.DataFrame({
    "phut": [0, 10, 20, 30, 45, 60],
    "hoat_tinh": [1.20, 0.95, 0.74, 0.60, 0.42, 0.31],
})
ti["con_lai_pct"] = 100 * ti["hoat_tinh"] / ti.loc[0, "hoat_tinh"]
x = ti["phut"].to_numpy()
y = np.log(ti["con_lai_pct"] / 100).to_numpy()
k = -(x @ y) / (x @ x)          # ln(A/A0) = -k t, hồi quy qua gốc
print(f"k = {k:.4f} /phút; t½ = {np.log(2) / k:.1f} phút")

# Dữ liệu MÔ PHỎNG: hoạt tính còn lại sau 30 phút ở từng nhiệt độ
td = pd.DataFrame({"nhiet_do": [25, 60, 70, 80, 90, 100],
                   "con_lai_pct": [100, 97, 85, 58, 21, 2]})
tren = td[td["con_lai_pct"] >= 50].iloc[-1]
duoi = td[td["con_lai_pct"] < 50].iloc[0]
t50 = tren.nhiet_do + (tren.con_lai_pct - 50) * (duoi.nhiet_do - tren.nhiet_do) / (
    tren.con_lai_pct - duoi.con_lai_pct)
print(f"T50 (30 phút) ≈ {t50:.1f} °C")
# k = 0.0230 /phút; t½ = 30.2 phút
# T50 (30 phút) ≈ 82.2 °C
```

Với số đo thật, cần để ý hai điểm. Nếu đồ thị ln(hoạt tính còn lại) theo thời gian cong, bất hoạt không theo bậc nhất, và mô hình hai bước (Violet & Meunier, 1989) phù hợp hơn một hằng số k. T50 nội suy chỉ đáng tin khi có điểm đo sát hai phía mức 50 %; Liao và cộng sự (2019) dùng bước 2 °C quanh vùng chuyển.

Phép đo hoạt độ định lượng được trình bày ở bài [định tính enzyme và hoạt độ amylase](/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/). Bài [lipase từ Pseudomonas brenneri](/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/) là một ví dụ nghiên cứu báo cáo độ bền bằng hoạt tính còn lại.

## 8. Câu hỏi thường gặp

**Vì sao Ca²⁺ làm α-amylase bền hơn?** Ở các α-amylase tương đồng, rào năng lượng của quá trình duỗi cao dần theo số ion Ca²⁺ gắn (Kumari et al., 2010); với AGXA, mô hình cấu trúc đặt tới 4 ion Ca²⁺ ở vùng trong và giữa các miền (Liao et al., 2019).

**Urease có đặc hiệu tuyệt đối không?** Không hẳn. Urease đậu jack thuỷ phân cả formamide, acetamide và N-methylurea, nhưng với kcat thấp hơn urea từ khoảng 70 đến gần 80 000 lần (Dixon et al., 1980). Trong điều kiện thực hành, nó hành xử gần như đặc hiệu tuyệt đối.

## 9. Kết luận

Một báo cáo enzyme tốt nói rõ đang đo tối ưu hay đo độ bền. Ghép phép đo tại chỗ với phép đo ủ trước, bộ dữ liệu này cho thấy 4 °C làm chậm enzyme một cách thuận nghịch, pH 5,3 có dấu hiệu ức chế phần lớn thuận nghịch, còn 30 phút ở 100 °C (và có thể 10 phút ở pH 8,4) gây mất hoạt tính không hồi phục. Câu α-amylase bền ở 80 °C là kết luận về một chế phẩm cụ thể, phù hợp với amylase vi khuẩn bền nhiệt, chưa phải về α-amylase nói chung.

Urease và invertase đặc hiệu rất cao trong điều kiện thực hành. Gọi là tuyệt đối thì nói quá, và chính giới hạn của chỉ thị góp phần tạo ra vẻ tuyệt đối đó.

Khi làm lại, hãy bắt đầu từ ba việc rẻ nhất: ống cơ chất không enzyme cho mỗi thuốc thử, ống 0 phút ủ ở mỗi pH, và nhãn nguồn của chế phẩm α-amylase. Ống không enzyme là ống rẻ nhất trong giá, và thường là ống quyết định bạn được phép kết luận đến đâu.

## Tài liệu tham khảo

Bommarius, A. S., & Paye, M. F. (2013). Stabilizing biocatalysts. *Chemical Society Reviews, 42*(15), 6534–6565. https://doi.org/10.1039/c3cs60137d

Bose, K., & Das, D. (1996). Thermostable alpha-amylase production using *Bacillus licheniformis* NRRL B14368. *Indian Journal of Experimental Biology, 34*(12), 1279–1282. https://pubmed.ncbi.nlm.nih.gov/9246926/

Daniel, R. M., & Danson, M. J. (2010). A new understanding of how temperature affects the catalytic activity of enzymes. *Trends in Biochemical Sciences, 35*(10), 584–591. https://doi.org/10.1016/j.tibs.2010.05.001

Daniel, R. M., Danson, M. J., & Eisenthal, R. (2001). The temperature optima of enzymes: A new perspective on an old phenomenon. *Trends in Biochemical Sciences, 26*(4), 223–225. https://doi.org/10.1016/s0968-0004(01)01803-5

Delidovich, I., & Palkovits, R. (2016). Catalytic isomerization of biomass-derived aldoses: A review. *ChemSusChem, 9*(6), 547–561. https://doi.org/10.1002/cssc.201501577

Dixon, N. E., Riddles, P. W., Gazzola, C., Blakeley, R. L., & Zerner, B. (1980). Jack bean urease (EC 3.5.1.5). V. On the mechanism of action of urease on urea, formamide, acetamide, N-methylurea, and related compounds. *Canadian Journal of Biochemistry, 58*(12), 1335–1344. https://doi.org/10.1139/o80-181

Feller, G., d'Amico, D., & Gerday, C. (1999). Thermodynamic stability of a cold-active α-amylase from the Antarctic bacterium *Alteromonas haloplanctis*. *Biochemistry, 38*(14), 4613–4619. https://doi.org/10.1021/bi982650+

Fischer, E. (1894). Einfluss der Configuration auf die Wirkung der Enzyme. *Berichte der deutschen chemischen Gesellschaft, 27*(3), 2985–2993. https://doi.org/10.1002/cber.18940270364

Hwang, K. Y., Song, H. K., Chang, C., Lee, J., Lee, S. Y., Kim, K. K., Choe, S., Sweet, R. M., & Suh, S. W. (1997). Crystal structure of thermostable alpha-amylase from *Bacillus licheniformis* refined at 1.7 Å resolution. *Molecules and Cells, 7*(2), 251–258. https://pubmed.ncbi.nlm.nih.gov/9163741/

International Union of Biochemistry and Molecular Biology. (n.d.-a). *EC 3.2.1.1: α-amylase*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.2.1.1

International Union of Biochemistry and Molecular Biology. (n.d.-b). *EC 3.2.1.26: β-fructofuranosidase*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.2.1.26

International Union of Biochemistry and Molecular Biology. (n.d.-c). *EC 3.5.1.5: urease*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.5.1.5

Koshland, D. E. (1958). Application of a theory of enzyme specificity to protein synthesis. *Proceedings of the National Academy of Sciences, 44*(2), 98–104. https://doi.org/10.1073/pnas.44.2.98

Kumari, A., Rosenkranz, T., Kayastha, A. M., & Fitter, J. (2010). The effect of calcium binding on the unfolding barrier: A kinetic study on homologous alpha-amylases. *Biophysical Chemistry, 151*(1–2), 54–60. https://doi.org/10.1016/j.bpc.2010.05.005

Liao, S.-M., Liang, G., Zhu, J., Lu, B., Peng, L.-X., Wang, Q.-Y., Wei, Y.-T., Zhou, G.-P., & Huang, R.-B. (2019). Influence of calcium ions on the thermal characteristics of α-amylase from thermophilic *Anoxybacillus* sp. GXS-BL. *Protein and Peptide Letters, 26*(2), 148–157. https://doi.org/10.2174/0929866526666190116162958

Mazzei, L., Musiani, F., & Ciurli, S. (2020). The structure-based reaction mechanism of urease, a nickel dependent enzyme: Tale of a long debate. *Journal of Biological Inorganic Chemistry, 25*(6), 829–845. https://doi.org/10.1007/s00775-020-01808-w

National Center for Biotechnology Information. (n.d.-a). *PubChem compound summary for CID 176, Acetic acid*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/176

National Center for Biotechnology Information. (n.d.-b). *PubChem compound summary for CID 222, Ammonia*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/222

National Center for Biotechnology Information. (n.d.-c). *PubChem compound summary for CID 4764, Phenolphthalein*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/4764

Ortlepp, S. A., Ollington, J. F., & McConnell, D. J. (1983). Molecular cloning in *Bacillus subtilis* of a *Bacillus licheniformis* gene encoding a thermostable alpha amylase. *Gene, 23*(3), 267–276. https://doi.org/10.1016/0378-1119(83)90017-3

Pandey, A., Nigam, P., Soccol, C. R., Soccol, V. T., Singh, D., & Mohan, R. (2000). Advances in microbial amylases. *Biotechnology and Applied Biochemistry, 31*(2), 135–152. https://doi.org/10.1042/BA19990073

Peterson, M. E., Daniel, R. M., Danson, M. J., & Eisenthal, R. (2007). The dependence of enzyme activity on temperature: Determination and validation of parameters. *Biochemical Journal, 402*(2), 331–337. https://doi.org/10.1042/BJ20061143

Sainz-Polo, M. A., Ramírez-Escudero, M., Lafraya, A., González, B., Marín-Navarro, J., Polaina, J., & Sanz-Aparicio, J. (2013). Three-dimensional structure of *Saccharomyces* invertase: Role of a non-catalytic domain in oligomerization and substrate specificity. *Journal of Biological Chemistry, 288*(14), 9755–9766. https://doi.org/10.1074/jbc.M112.446435

Sanchez-Ruiz, J. M. (1992). Theoretical analysis of Lumry–Eyring models in differential scanning calorimetry. *Biophysical Journal, 61*(4), 921–935. https://doi.org/10.1016/S0006-3495(92)81899-4

Speck, J. C. (1958). The Lobry de Bruyn–Alberda van Ekenstein transformation. *Advances in Carbohydrate Chemistry, 13*, 63–103. https://doi.org/10.1016/S0096-5332(08)60352-5

Sumner, J. B. (1926). The isolation and crystallization of the enzyme urease. *Journal of Biological Chemistry, 69*(2), 435–441. https://doi.org/10.1016/S0021-9258(18)84560-4

Violet, M., & Meunier, J. C. (1989). Kinetic study of the irreversible thermal denaturation of *Bacillus licheniformis* alpha-amylase. *Biochemical Journal, 263*(3), 665–670. https://doi.org/10.1042/bj2630665
