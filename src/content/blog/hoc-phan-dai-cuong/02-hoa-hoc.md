---
title: 'Hoá đại cương trong hệ sống: ΔG°'', Arrhenius, Henderson–Hasselbalch và Nernst'
type: article
tags:
  - article
  - university-courses
  - general-chemistry
  - biochemistry
  - bioenergetics
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 02 - Hoá học.md
url: /blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 2
translationUrl: /en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/
translationTitle: >-
  General Chemistry in Living Cells: ΔG°', Arrhenius, Henderson–Hasselbalch,
  Nernst
description: >-
  Bốn phương trình Hoá đại cương trong tế bào: ΔG°' và ΔG thực, Arrhenius với
  enzyme, pH đệm phosphate lệch 0,4 vì lực ion, Nernst và thế màng.
isIndex: false
---
ΔG = ΔH − TΔS (đi cùng ΔG° = −RT ln K), Arrhenius, Henderson–Hasselbalch và Nernst là bốn phương trình Hoá đại cương mà người học sinh học gặp lại nhiều nhất. Cả bốn vẫn dùng được trong tế bào, miễn là bạn sửa đúng giả định: đổi sang trạng thái chuẩn sinh hoá ΔG°', chỉ áp Arrhenius cho tốc độ ban đầu ở nhánh tăng của đường cong enzyme, thay nồng độ bằng hoạt độ, và nhớ rằng Nernst chỉ cho thế cân bằng của một ion. Ví dụ dễ kiểm nhất là đệm phosphate. Trộn KH₂PO₄ và Na₂HPO₄ 1/15 M thể tích bằng nhau, Henderson–Hasselbalch với pKa₂ = 7,20 dự đoán pH 7,20, còn phép đo điện hoá cho khoảng 6,82 (Bates & Acree, 1945). Bài dành cho sinh viên năm 1–3 sẽ dùng lại các công thức này ở Hoá sinh, Enzyme học và Sinh lý. Mọi con số trong bài đều tính lại được bằng đoạn code Python ở phụ lục.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Chiều phản ứng trong tế bào do ΔG thực = ΔG°' + RT ln Q quyết định. ATP thuỷ phân có ΔG°' −30,5 kJ/mol nhưng trong tế bào sống khoảng −57 kJ/mol.
- Arrhenius chỉ mô tả nhánh tăng của đường cong hoạt độ enzyme theo nhiệt độ; "nhiệt độ tối ưu" đổi theo thời gian đo.
- Henderson–Hasselbalch dùng nồng độ; với đệm phosphate 1/15 M, bỏ qua hệ số hoạt độ làm pH tính ra cao hơn thực tế 0,2–0,5 đơn vị.
- Nernst cho thế cân bằng của một ion (E_K ≈ −90 mV ở 37 °C); thế nghỉ khoảng −70 mV cần phương trình Goldman–Hodgkin–Katz.

</div>

## 1. Bốn phương trình và ba câu hỏi

Bảng 1 liệt kê bốn phương trình theo cách chúng xuất hiện trong giáo trình Hoá đại cương (Zumdahl, 2007) và chủ đề sinh học nơi chúng quay lại.

**Bảng 1.** Bốn phương trình và nơi chúng xuất hiện lại trong sinh học

| Phương trình | Dạng Hoá đại cương | Giả định chính | Quay lại ở |
| --- | --- | --- | --- |
| Gibbs | ΔG = ΔH − TΔS; ΔG° = −RT ln K | T, P không đổi; trạng thái chuẩn 1 M, 1 bar | chuyển hoá, ATP |
| Arrhenius | k = A·e^(−Ea/RT) | A, Ea không đổi; một cơ chế | enzyme, nhiệt độ |
| Henderson–Hasselbalch | pH = pKa + log([A⁻]/[HA]) | nồng độ thay hoạt độ | đệm, pI protein |
| Nernst | E = E° − (RT/nF) ln Q | cân bằng; một ion thấm | thế màng, điện cực pH |

Với mỗi phương trình, bài đặt cùng ba câu hỏi. Giả định nào đứng sau nó? Trong tế bào, giả định nào bị vi phạm? Người làm sinh học sửa lại thế nào? Hình 0 gom bốn phương trình thành hai nhóm và chỉ ra kiểu sửa chung.

```mermaid
flowchart TB
    R["Bốn phương trình Hoá đại cương"] --> N["Năng lượng và tốc độ:<br/>Gibbs (chuyển hoá, ATP)<br/>Arrhenius (enzyme, nhiệt độ)"]
    R --> M["Dung dịch và màng:<br/>Henderson–Hasselbalch (đệm, pI)<br/>Nernst (thế màng, điện cực pH)"]
    N --> E["Sửa giả định: trạng thái chuẩn,<br/>khoảng hiệu lực, hoạt độ, số ion thấm"]
    M --> E
```

*Hình 0. Bốn phương trình, hai nhóm chủ đề sinh học và kiểu sửa giả định tương ứng.*

Trong giáo trình Hoá đại cương bậc đại học, bốn phương trình này nằm rải ở các chương nhiệt động học, cân bằng, động hoá học, dung dịch và điện hoá (Zumdahl, 2007). Mỗi chương dạy công thức trong điều kiện chuẩn của phòng thí nghiệm hoá. Bài này đi tiếp ở chỗ công thức đúng tới đâu khi vào tế bào. Các chương về cấu tạo nguyên tử và liên kết chỉ cần một ý ở đây: liên kết hydrogen làm nên tính chất đặc biệt của nước, dung môi của mọi phản ứng dưới đây (xem [thành phần hoá học của tế bào](/blog/thanh-phan-hoa-hoc-cua-te-bao/)).

## 2. Gibbs: từ ΔG = ΔH − TΔS đến ΔG°' và ΔG thực trong tế bào

### 2.1. Phương trình và giả định

Nguyên lý II của nhiệt động học nói một quá trình tự xảy ra khi tổng biến thiên entropy của hệ và môi trường dương: ΔS_hệ + ΔS_mt > 0. Khi nhiệt độ và áp suất không đổi, nhiệt trao đổi với môi trường bằng −ΔH của hệ, nên ΔS_mt = −ΔH/T. Thay vào rồi nhân với −T, điều kiện trên thành ΔG = ΔH − TΔS < 0. Tiêu chuẩn "ΔG < 0 thì tự xảy ra" vì vậy chỉ đúng khi T và P không đổi. Tế bào gần như luôn thoả điều kiện này.

Phương trình thứ hai nối ΔG với cân bằng:

$$\Delta G^\circ = -RT\ln K$$

Ở đây K không có thứ nguyên: mỗi nồng độ hay áp suất được chia cho giá trị chuẩn (1 M hoặc 1 bar). Lấy logarit của một K còn mang đơn vị atm hay mol/L là sai về nguyên tắc, dù con số đôi khi trùng.

### 2.2. Ví dụ 1: thuỷ phân urea theo định luật Hess

Phản ứng CO(NH₂)₂(r) + H₂O(l) → CO₂(k) + 2NH₃(k) là phản ứng mà enzyme urease xúc tác. Cho các dữ kiện:

1. CO(k) + H₂O(k) → CO₂(k) + H₂(k), ΔH°₁ = −41,13 kJ
2. CO(k) + Cl₂(k) → COCl₂(k), ΔH°₂ = −112,5 kJ
3. COCl₂(k) + 2NH₃(k) → CO(NH₂)₂(r) + 2HCl(k), ΔH°₃ = −201,0 kJ
4. H₂O(l) → H₂O(k), ΔH°₄ = +44,01 kJ
5. H₂(k) + Cl₂(k) → 2HCl(k), ΔH°₅ = 2 × (−92,30) = −184,6 kJ

Tổ hợp (1) + (4) − (2) − (3) + (5) triệt tiêu CO, H₂O(k), H₂, Cl₂, COCl₂ và HCl, cho ΔH° = −41,13 + 44,01 + 112,5 + 201,0 − 184,6 ≈ **+131,8 kJ**. Có thể kiểm chéo bằng enthalpy tạo thành chuẩn trong NIST Chemistry WebBook: urea rắn −333,11; NH₃ khí −45,94; CO₂ khí −393,51; H₂O lỏng −285,83 kJ/mol (Linstrom & Mallard, n.d.). Lấy sản phẩm trừ chất đầu được **+133,6 kJ**. Hai cách lệch nhau 1,8 kJ, nằm trong sai số của các dữ kiện đã làm tròn.

Phản ứng thu nhiệt mạnh, vậy mà urease vẫn thuỷ phân urea nhanh (xem [định tính urease](/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/)). Hai điều này không mâu thuẫn. Enzyme hạ năng lượng hoạt hoá; nó không đổi ΔH, ΔG hay K. Thêm nữa, điều kiện của bài tập (nước lỏng, NH₃ và CO₂ ở thể khí, 1 bar) khác xa điều kiện sinh lý, nơi NH₃ phần lớn ở dạng NH₄⁺ và CO₂ cân bằng với HCO₃⁻. Muốn bàn về chiều phản ứng trong cơ thể, bạn cần một trạng thái chuẩn khác.

### 2.3. Ví dụ 2: phản ứng thu nhiệt nhưng được entropy đẩy

Với SiO₂(r) + 2C(graphite) + 2Cl₂(k) → SiCl₄(k) + 2CO(k), bảng số liệu chuẩn cho ΔH° = +32,9 kJ và ΔS° = +226,5 J/K. Ở 298 K, ΔG° = 32,9 − 298 × 0,2265 ≈ **−34,6 kJ**. Phản ứng thu nhiệt nhưng vẫn tự xảy ra, vì số mol khí tăng từ 2 lên 3 và entropy tăng đủ lớn. Nếu ΔH và ΔS không đổi theo nhiệt độ, ΔG° đổi dấu ở T = ΔH/ΔS ≈ 145 K. Dưới nhiệt độ đó phản ứng không tự xảy ra. Ví dụ này nhắc rằng chỉ riêng dấu của ΔH không quyết định chiều phản ứng.

### 2.4. ΔG°': trạng thái chuẩn của nhà hoá sinh

Trạng thái chuẩn hoá học đặt mọi chất ở hoạt độ 1, kể cả H⁺, tức pH 0. Không tế bào nào làm việc ở pH 0. Vì vậy khuyến nghị IUPAC–IUBMB về nhiệt động học sinh hoá dùng **thế Gibbs chuẩn biến đổi** (standard transformed Gibbs energy), ký hiệu ΔG°', tính ở pH, pMg và lực ion xác định, thường là pH 7 (Alberty, 1994, 2003). Trong khung này, các dạng proton hoá khác nhau của ATP hay phosphate được gộp thành một "chất phản ứng" duy nhất. Đó đúng là cách nhà sinh học vẫn viết phương trình ATP → ADP + Pᵢ.

Hệ quả thực tế: một phản ứng giải phóng H⁺ có ΔG°' khác ΔG° một lượng phụ thuộc pH, vì nồng độ H⁺ đã bị cố định vào trạng thái chuẩn. Công cụ eQuilibrator tính ΔG°' theo pH, lực ion và nồng độ chất chuyển hoá từ dữ liệu nhiệt động đã công bố, nên bạn không phải tự hiệu chỉnh bằng tay (Flamholz et al., 2012).

**Bảng 2.** Ba đại lượng Gibbs

| Đại lượng | Trạng thái chuẩn | pH | Dùng để |
| --- | --- | --- | --- |
| ΔG | nồng độ thật | thật | quyết định chiều phản ứng |
| ΔG° | hoạt độ 1, kể cả H⁺ | 0 | bảng hoá lý, K nhiệt động |
| ΔG°' | hoạt độ 1, trừ H⁺ (và Mg²⁺) cố định | thường 7 | bảng hoá sinh, K' |

### 2.5. ΔG thực trong tế bào

Chiều phản ứng do ΔG thực quyết định:

$$\Delta G = \Delta G^{\circ\prime} + RT\ln Q$$

trong đó Q là tỉ số nồng độ sản phẩm trên chất phản ứng tại thời điểm xét. ATP là ví dụ kinh điển. Ở điều kiện chuẩn, thuỷ phân một mol ATP thành ADP và Pᵢ có ΔG khoảng −30,5 kJ/mol. Trong tế bào sống, giá trị này gần gấp đôi, khoảng −57 kJ/mol (Clark et al., 2018). Đặt hai con số vào phương trình ở 37 °C sẽ ra Q = [ADP][Pᵢ]/[ATP] khoảng 3 × 10⁻⁵ (đơn vị M). Nói cách khác, tế bào giữ ATP rất xa cân bằng, vì cân bằng nằm ở Q khoảng 10⁵ (Hình 1).

![ΔG của phản ứng thuỷ phân ATP ở 37 °C theo log₁₀Q, với ΔG°' = −30,5 kJ/mol](/vault-assets/bv-02-hoa-hoc-1-e8fa9bb6.webp)

*Hình 1. ΔG của phản ứng thuỷ phân ATP ở 37 °C theo log₁₀Q, với ΔG°' = −30,5 kJ/mol. Điểm đỏ: Q cần để ΔG ≈ −57 kJ/mol. Mỗi bậc mười của Q đổi ΔG 5,9 kJ/mol.*

<div class="callout callout-warning">
<p class="callout-title">Hiểu nhầm thường gặp: "ΔG°' dương thì phản ứng không chạy trong tế bào"</p>

Bước aldolase của đường phân cắt fructose 1,6-bisphosphate thành hai triose phosphate. Bước này có ΔG°' khoảng +24 kJ/mol nhưng vẫn chạy theo chiều thuận, vì sản phẩm liên tục bị bước sau dùng đi (Jakubowski & Flatt, n.d.). Tính từ ΔG°' ở 37 °C, chỉ cần Q nhỏ hơn khoảng 10⁻⁴ M là ΔG đã âm. Phản ứng có hai sản phẩm và một chất phản ứng, nên khi nồng độ ở mức micromol, Q giảm rất nhanh.

</div>

### 2.6. Van't Hoff: cầu nối sang động học

Hằng số cân bằng cũng đổi theo nhiệt độ, theo hệ thức Van't Hoff:

$$\ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)$$

Ví dụ 3: N₂O₄ ⇌ 2NO₂ có ΔH° = 57 kJ và Kp(320 K) = 0,674. Với R = 8,314 J·mol⁻¹·K⁻¹, ln(K₃₀₀/K₃₂₀) = −(57 000/8,314)(1/300 − 1/320) ≈ −1,428, nên Kp(300 K) ≈ **0,162**. Hằng số R phải cùng đơn vị năng lượng với ΔH°. Giá trị 0,082 L·atm·mol⁻¹·K⁻¹ chỉ dùng trong PV = nRT hay Kp = Kc(RT)^Δn. Phản ứng thu nhiệt, nên hạ nhiệt độ làm K giảm, đúng nguyên lý Le Chatelier. Về mặt toán, hệ thức này cùng dạng với Arrhenius: một đại lượng theo hàm mũ của −(năng lượng)/RT.

## 3. Arrhenius: vì sao enzyme không tăng tốc mãi theo nhiệt độ

### 3.1. Phương trình và giả định

$$k = A\,e^{-E_a/RT}$$

Arrhenius (1889) đưa ra phương trình này khi nghiên cứu tốc độ nghịch đảo đường mía (sucrose) dưới xúc tác của acid; Laidler (1984) tổng kết quá trình phương trình được phát triển và diễn giải. Giả định gồm hai ý. Thừa số trước hàm mũ A và năng lượng hoạt hoá Ea gần như không đổi trong khoảng nhiệt độ khảo sát, và cơ chế phản ứng không đổi. Dạng hai điểm dùng trong bài tập là:

$$\ln\frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

### 3.2. Ví dụ 4: phân huỷ AsH₃

Phân huỷ AsH₃ có k₁ = 3,8 × 10⁻³ s⁻¹ ở 25 °C và k₂ = 7,2 × 10⁻³ s⁻¹ ở 35 °C. ln(7,2/3,8) = 0,639; 1/298 − 1/308 = 1,09 × 10⁻⁴ K⁻¹; suy ra Ea ≈ **48,8 kJ/mol**. Hệ số nhiệt độ Q₁₀ là tỉ số tốc độ khi tăng 10 °C, ở đây chính là k₂/k₁ ≈ 1,9 cho khoảng 25–35 °C.

Q₁₀ không phải hằng số, kể cả khi Ea không đổi. Cùng Ea = 48,8 kJ/mol, tỉ số tốc độ giữa 45 °C và 35 °C chỉ còn khoảng 1,8, vì 1/T thay đổi chậm hơn ở nhiệt độ cao. Khi so Q₁₀ giữa hai nghiên cứu, hãy xem chúng đo ở khoảng nhiệt độ nào.

Nếu Ea giữ nguyên, ngoại suy cho k(37 °C)/k(25 °C) ≈ 2,1 và k(100 °C)/k(25 °C) ≈ 52. Với một phản ứng khí đơn giản, ngoại suy này hợp lý. Với enzyme thì không, và mục 3.3 giải thích lý do.

### 3.3. Enzyme lệch khỏi Arrhenius ở đâu

Đo tốc độ ban đầu của một enzyme ở nhiều nhiệt độ, bạn sẽ thấy hai nhánh. Nhánh tăng gần đúng Arrhenius: ln v giảm tuyến tính theo 1/T. Nhánh giảm thì không. Trên một nhiệt độ nào đó, hoạt độ sụt.

Mô hình kinh điển giải thích nhánh giảm bằng hai quá trình: phản ứng xúc tác và bất hoạt không thuận nghịch. Peterson và cộng sự (2007) chỉ ra mô hình hai quá trình không giải thích được hành vi đo được, và đề xuất **Equilibrium Model**. Theo mô hình này, dạng hoạt động của enzyme cân bằng thuận nghịch, nhanh, với một dạng không hoạt động nhưng chưa biến tính; chính dạng không hoạt động mới bị biến tính không thuận nghịch. Cân bằng được đặc trưng bởi T_eq, nhiệt độ mà hai dạng bằng nhau. Đây là một tham số nội tại của enzyme, được các tác giả ví như "Km theo nhiệt độ" (Peterson et al., 2007; Daniel & Danson, 2010).

Hai kết quả khác làm rõ phần nhánh tăng. Khảo sát dữ liệu đã công bố, Elias và cộng sự (2014) thấy enzyme ưa nhiệt, ưa ấm và ưa lạnh có sự phụ thuộc tốc độ vào nhiệt độ gần như không phân biệt được. Mọi enzyme đều mất hơn 10 lần sức tăng tốc so với phản ứng không xúc tác khi nhiệt độ tăng 25 °C. Thuyết tốc độ đại phân tử (macromolecular rate theory, MMRT) mô tả sự phụ thuộc nhiệt độ của tốc độ xúc tác, tách riêng khỏi độ bền protein, bằng biến thiên nhiệt dung hoạt hoá ΔC‡p, thường âm (Arcus et al., 2016). Khi ΔC‡p khác 0, ΔH‡ và ΔS‡ đổi theo nhiệt độ, nên đồ thị ln k theo 1/T cong chứ không thẳng. MMRT dùng điều này để giải thích nhiệt độ tối ưu mà không cần đến biến tính.

### 3.4. "Nhiệt độ tối ưu" phụ thuộc thời gian đo

Giả sử bạn ủ enzyme với cơ chất trong một thời gian cố định rồi đo lượng sản phẩm. Đỉnh của đường cong thu được không phải hằng số của enzyme. Almeida và Marana (2019) cho thấy nhiệt độ tối ưu của một β-glucosidase dịch 5 °C chỉ vì đổi thời gian đo, và còn đổi theo nồng độ enzyme. Hình 2 minh hoạ cơ chế bằng mô phỏng.

![Mô phỏng với tham số minh hoạ, không phải số đo của enzyme cụ thể](/vault-assets/bv-02-hoa-hoc-2-a2ae5f56.webp)

*Hình 2. Mô phỏng với tham số minh hoạ, không phải số đo của enzyme cụ thể. (a) Tốc độ xúc tác theo Arrhenius (đường liền) và tốc độ đo trong phút đầu khi có bất hoạt (đường đứt). (b) Lượng sản phẩm sau 3, 15 và 60 phút: đỉnh biểu kiến lùi từ 56 °C xuống 48 °C.*

Ủ càng lâu, enzyme ở nhiệt độ cao càng có thời gian bất hoạt, nên đỉnh lùi về phía lạnh. Một con số "T_opt" không kèm thời gian đo vì vậy chỉ kể được nửa câu chuyện.

### 3.5. Đọc một thí nghiệm Lugol bằng Arrhenius

Một bài thực tập hoá sinh quen thuộc đặt ba ống tinh bột với α-amylase ở 4 °C, 55 °C và trong nồi nước sôi, rồi cứ 3 phút nhỏ một giọt vào Lugol. Trong một bộ số liệu như vậy, ống 4 °C giữ màu xanh đen suốt 21 phút: hoạt độ rất thấp nhưng thuận nghịch. Ống 55 °C chuyển dần qua nâu, đến vàng ở phút 21. Ống trong nồi sôi lại nâu đen ngay phút 3, sớm hơn ống 55 °C, rồi đứng ở nâu đỏ từ phút 12 đến 18.

Dạng "nhanh lúc đầu, rồi dừng" đúng là điều mô hình Arrhenius nhân bất hoạt dự đoán, nếu enzyme và tinh bột được trộn ở nhiệt độ phòng rồi mới đặt vào bể nhiệt. Khi đó phản ứng chạy mạnh trong lúc ống đang nóng dần qua vùng 30–70 °C, rồi dừng khi enzyme bất hoạt. Màu nâu đỏ phản ánh lượng tinh bột đã bị cắt trong vài phút đầu. Nó không phải bằng chứng enzyme chịu được 100 °C. Phân tích chi tiết bộ số liệu này, kể cả cách đổi màu thành điểm, nằm ở bài [ảnh hưởng của nhiệt độ, pH và ion lên amylase](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/).

<div class="callout callout-example">
<p class="callout-title">Làm lại thế nào</p>

1. Ủ riêng dung dịch cơ chất và enzyme đến nhiệt độ đích rồi mới trộn; tính giờ từ lúc trộn.
2. Dùng ít nhất 6–8 mức nhiệt độ, ví dụ 15–70 °C, có nhiệt kế trong một ống giả.
3. Đo thời gian đến điểm không màu, hoặc độ hấp thụ của phức iodine–tinh bột theo thời gian.
4. Lấy tốc độ ban đầu; vẽ ln v theo 1/T trên nhánh tăng để ước lượng Ea.
5. Muốn mô tả cả đường cong, fit đường tiến trình theo Equilibrium Model (Peterson et al., 2007).

</div>

<div class="callout callout-warning">
<p class="callout-title">Hiểu nhầm thường gặp: "T_opt là một hằng số của enzyme"</p>

Nhiệt độ tối ưu đo bằng lượng sản phẩm sau một thời gian ủ phụ thuộc thời gian ủ và nồng độ enzyme (Almeida & Marana, 2019). Hãy phân biệt hoạt độ ban đầu với lượng sản phẩm tích luỹ.

</div>

## 4. Henderson–Hasselbalch: đệm phosphate, acetate và pI của protein

### 4.1. Lịch sử và dạng phương trình

Henderson (1908) viết quan hệ giữa [H⁺] và tỉ lệ acid/muối khi tìm hiểu vì sao dung dịch acid yếu và muối của nó "giữ được trung tính". Hasselbalch (1916) chuyển sang thang pH và dạng logarit để tính pH máu từ CO₂ tự do và CO₂ liên kết. Dạng quen thuộc là:

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}$$

### 4.2. Bốn giả định

Phương trình là một phép gần đúng (Po & Senozan, 2001), dựa trên bốn giả định:

1. Nồng độ [HA] và [A⁻] lúc cân bằng bằng lượng pha vào, tức bỏ qua sự phân li của acid và sự thuỷ phân của base.
2. Dùng nồng độ thay cho hoạt độ.
3. pKa đúng với nhiệt độ của dung dịch.
4. pKa đúng với lực ion của dung dịch.

Giả định 1 hỏng khi dung dịch quá loãng, hoặc khi pH quá gần 7 so với nồng độ đệm. Giả định 2 và 4 hỏng với đệm có ion điện tích cao, rõ nhất là phosphate.

### 4.3. Ví dụ 5: đệm formate

Trộn 900 mL HCOOH 0,5 M với 100 mL NaOH 1,5 M: 0,45 mol acid phản ứng với 0,15 mol base, còn 0,30 mol HCOOH và 0,15 mol HCOO⁻ trong 1 L. Với Ka = 1,8 × 10⁻⁴, pKa = 3,74 và pH = 3,74 + log(0,15/0,30) ≈ **3,44**. Ở nồng độ 0,15–0,30 M, giả định 1 và 2 đều chấp nhận được cho mục đích bài tập.

### 4.4. Đệm phosphate: vì sao lệch 0,4 đơn vị pH

Cặp H₂PO₄⁻/HPO₄²⁻ có pK₂ = 7,1976 ở 25 °C theo các phép đo pin hydrogen không có cầu muối (Bates & Acree, 1945), làm tròn 7,20. Theo Henderson–Hasselbalch, trộn hai muối đồng mol phải cho pH 7,20. Bates và Acree đo trực tiếp các hỗn hợp đồng mol KH₂PO₄ và Na₂HPO₄, rồi tóm tắt kết quả ở 25 °C bằng công thức pH = 7,169 + 2,39c − 2,324√c, với c là nồng độ mol của mỗi muối từ 0,005 đến 0,1 M. Trộn hai dung dịch 1/15 M thể tích bằng nhau, mỗi muối còn 1/30 M, cho pH **6,82**. Bảng đệm Sørensen/Gomori 0,1 M cũng ghi pH 6,8 cho tỉ lệ 51 mL NaH₂PO₄ và 49 mL Na₂HPO₄ 0,2 M, pha loãng gấp đôi (Ruzin, 1999). Vậy khoảng chênh 0,4 không phải lỗi pha chế.

Nguồn chênh là hoạt độ. Viết đúng thì pH = pKa + log(γ_A[A⁻]/γ_HA[HA]). HPO₄²⁻ mang điện tích −2, H₂PO₄⁻ mang −1, nên hệ số hoạt độ của chúng khác nhau nhiều. Phương trình Davies (Davies, 1938), ở dạng thường dùng, ước lượng hệ số hoạt độ:

$$\log\gamma = -A z^2\left(\frac{\sqrt{I}}{1+\sqrt{I}} - 0{,}3I\right)$$

với A = 0,509 ở 25 °C và lực ion I = ½Σcᵢzᵢ².

Bảng 3 áp dụng cho một dãy bảy ống pha từ Na₂HPO₄ và KH₂PO₄ 1/15 M (tổng 5 mL). Đây là loại bảng pha dùng trong bài thực tập pH tối ưu của amylase. Cột "pH bảng" là pH ghi kèm công thức pha.

**Bảng 3.** pH dãy đệm phosphate 1/15 M: giá trị ghi trong bảng, Henderson–Hasselbalch thuần và có hiệu chỉnh Davies

| Na₂HPO₄ : KH₂PO₄ (mL) | I (M) | pH bảng | HH thuần | HH + Davies |
| --- | --- | --- | --- | --- |
| 0,1 : 4,9 | 0,07 | 5,3 | 5,51 | 5,22 |
| 0,3 : 4,7 | 0,07 | 5,6 | 6,01 | 5,71 |
| 1,0 : 4,0 | 0,09 | 6,2 | 6,60 | 6,28 |
| 2,5 : 2,5 | 0,13 | 6,8 | 7,20 | 6,85 |
| 3,5 : 1,5 | 0,16 | 7,2 | 7,57 | 7,20 |
| 4,5 : 0,5 | 0,19 | 7,7 | 8,15 | 7,78 |
| 4,9 : 0,1 | 0,20 | 8,4 | 8,89 | 8,51 |

HH thuần cao hơn pH bảng 0,2–0,5 đơn vị ở cả bảy ống. Thêm hiệu chỉnh Davies, độ lệch còn từ −0,08 đến +0,11. Hình 3 cho thấy rõ điều đó. Các điểm bảng nằm song song bên dưới đường HH, trùng với điểm Davies, và điểm đo của Bates và Acree cho hỗn hợp 1:1 rơi đúng chỗ ấy.

![pH của dãy đệm phosphate 1/15 M theo log tỉ lệ base/acid](/vault-assets/bv-02-hoa-hoc-3-85fb97d1.webp)

*Hình 3. pH của dãy đệm phosphate 1/15 M theo log tỉ lệ base/acid. Đường xanh: Henderson–Hasselbalch với pKa₂ = 7,20. Điểm đen: pH ghi trong bảng pha. Dấu x đỏ: HH có hiệu chỉnh Davies. Hình thoi xanh lá: pH đo cho hỗn hợp 1:1 theo công thức của Bates và Acree (1945).*

Với người làm thí nghiệm, bài học là bảng pha dạng Sørensen đã ngầm chứa hiệu chỉnh lực ion. Nếu bạn tự pha đệm "pH 6,8" từ hai dung dịch 1/15 M bằng HH thuần với pKa 7,20, bạn sẽ chọn tỉ lệ Na₂HPO₄ : KH₂PO₄ khoảng 1 : 2,5. Theo hiệu chỉnh Davies, pH thật khi đó chỉ quanh 6,5. Sai số 0,3 đơn vị pH đủ để đặt một thí nghiệm "pH tối ưu" lệch khỏi đỉnh thật. Còn một chuyện nữa: khi thêm tinh bột trong NaCl và dịch enzyme vào ống đệm, thể tích và lực ion đổi, và dịch enzyme có thể mang hệ đệm riêng. pH thật của hỗn hợp phản ứng nên đo bằng máy (mục 5.5).

### 4.5. Đệm acetate và điểm đẳng điện của casein

Với acetate, điện tích nhỏ hơn và lực ion thấp, nên hiệu ứng nhỏ hơn hẳn. Một dãy năm ống dùng để tìm điểm đẳng điện (isoelectric point, pI) của casein chứa 1 mL sodium acetate 0,1 N, 1 mL casein và 0,1–8 mL CH₃COOH 0,1 N, thêm nước đến 10 mL. Với pKa của acetic acid 4,756 (National Center for Biotechnology Information [NCBI], n.d.) và lực ion khoảng 0,01 M, kết quả ở Bảng 4.

**Bảng 4.** pH dãy đệm acetate (lực ion ≈ 0,01 M)

| CH₃COOH (mL) | pH bảng | HH thuần | HH + Davies |
| --- | --- | --- | --- |
| 0,1 | 5,6 | 5,76 | 5,71 |
| 0,2 | 5,3 | 5,45 | 5,41 |
| 1,0 | 4,7 | 4,76 | 4,71 |
| 4,0 | 4,1 | 4,15 | 4,11 |
| 8,0 | 3,8 | 3,85 | 3,81 |

pH bảng ứng với pKa biểu kiến 4,6 ở hai ống đầu và 4,7 ở ba ống sau. Hiệu chỉnh Davies chỉ trừ 0,045, nên hai ống đầu vẫn lệch 0,11. Hai ống này có [HA] chỉ 0,001–0,002 M, nơi giả định "bỏ qua phân li" và sai số pha bằng pipet ảnh hưởng mạnh nhất. Casein được định nghĩa là phần protein sữa kết tủa ở pH 4,6 và 20 °C (Farrell et al., 2004). Với bước nhảy 5,3 → 4,7 giữa hai ống liền nhau, dãy này chỉ khoanh được pI trong khoảng vài phần mười đơn vị pH. Chi tiết nằm ở bài [một số tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/).

### 4.6. pKa đổi theo nhiệt độ; pI không tính bằng một phương trình

pK₂ của phosphate theo Bates và Acree (1945) là 7,23 ở 15 °C, 7,20 ở 25 °C và khoảng 7,18 ở 37 °C (tính từ công thức pK = 2073,0/T − 5,9884 + 0,020912T của họ, đúng trong khoảng 0–50 °C). Với phosphate, chuyển từ nhiệt độ phòng thí nghiệm sang thân nhiệt chỉ dịch pKa vài phần trăm đơn vị, nhỏ hơn nhiều so với hiệu ứng lực ion ở mục 4.4. Nhưng đó là đặc điểm của phosphate, không phải quy luật chung. Mỗi đệm có ΔH ion hoá riêng, và bảng của Goldberg và cộng sự (2002) tổng hợp pK và ΔH° ion hoá của 64 đệm ở 298,15 K để bạn tự hiệu chỉnh. Good và cộng sự (1966) đặt bộ tiêu chí cho đệm dùng trong nghiên cứu sinh học: pKa nằm trong vùng 6–8, ít tạo phức với ion kim loại, sự phân li ít phụ thuộc nồng độ và nhiệt độ. HEPES, MES và PIPES nằm trong nhóm đệm họ giới thiệu.

Còn pI của một protein thì không tính được bằng một phương trình HH đơn lẻ. Protein có hàng chục nhóm ion hoá với pKa khác nhau, và pI là pH mà tổng điện tích của tất cả các nhóm bằng 0. Đó cũng là nguyên lý của bước điện di đẳng điện (isoelectric focusing) trong [điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/).

<div class="callout callout-warning">
<p class="callout-title">Hiểu nhầm thường gặp: "pha loãng đệm không đổi pH"</p>

Pha loãng giữ nguyên tỉ lệ base/acid nhưng làm giảm lực ion, nên hệ số hoạt độ đổi. Bates và Acree (1945) ghi rằng pha loãng đệm phosphate gấp đôi bằng nước làm pH đổi khoảng 0,1 đơn vị. Theo công thức của họ, hỗn hợp đồng mol có pH 6,67 ở 0,1 M nhưng 7,02 ở 0,005 M.

</div>

## 5. Nernst: từ pin Galvani đến thế màng của neuron

### 5.1. Dạng Hoá đại cương

Với một pin hay một điện cực:

$$E = E^\circ - \frac{RT}{nF}\ln Q, \qquad \Delta G = -nFE$$

Pin nồng độ là trường hợp đặc biệt. Hai điện cực giống nhau, chỉ khác nồng độ, nên E° = 0 và sức điện động đến hoàn toàn từ tỉ lệ nồng độ. Ví dụ, hai điện cực bạc nhúng trong AgNO₃ 0,001 M và 0,1 M ở 25 °C cho E = 0,0592 × log(0,1/0,001) ≈ 0,118 V. Với n = 1, ΔG = −nFE ≈ −11,4 kJ/mol, đúng bằng −RT ln 100. Màng tế bào ngăn hai dung dịch khác nồng độ ion cũng là một pin nồng độ. Chỗ khác là "dây dẫn" giữa hai bên là các kênh ion chọn lọc.

### 5.2. Dạng sinh lý

Với một ion X điện tích z, thế cân bằng (equilibrium potential) qua màng là:

$$E_X = \frac{RT}{zF}\ln\frac{[X]_o}{[X]_i}$$

Đổi sang logarit thập phân, hệ số 2,303RT/F bằng 59,2 mV ở 25 °C và 61,5 mV ở 37 °C. Như vậy mỗi bậc mười chênh lệch nồng độ của một ion hoá trị một tạo ra khoảng 60 mV. Giả định đi kèm: chỉ ion X thấm qua màng, hệ ở cân bằng (dòng ion thực bằng 0), và đúng ra phải dùng hoạt độ.

### 5.3. Ví dụ 6: thế cân bằng của bốn ion

Bảng 5 dùng nồng độ ion điển hình của tế bào động vật có vú. Giá trị cụ thể thay đổi giữa các loại tế bào và giữa các loài (Neurotext, n.d.).

**Bảng 5.** Thế cân bằng Nernst ở 37 °C

| Ion | Trong (mM) | Ngoài (mM) | E_X (mV) |
| --- | --- | --- | --- |
| K⁺ | 130 | 4,5 | −90 |
| Na⁺ | 15 | 140 | +60 |
| Cl⁻ | 7 | 116 | −75 |
| Ca²⁺ | 0,0001 | 1 | +123 |

### 5.4. Khi nhiều ion cùng thấm

Thế nghỉ của neuron khoảng −70 mV (Betts et al., 2022), gần E_K nhưng không bằng. Kênh rò cho Na⁺ đi vào và K⁺ đi ra chậm, còn bơm Na⁺/K⁺ bù lại (Betts et al., 2022). Khi nhiều ion cùng thấm, thế màng là bình quân có trọng số của các thế cân bằng, với trọng số là độ thấm. Goldman (1943) đưa ra phương trình dựa trên giả định điện trường không đổi trong màng. Hodgkin và Katz (1949) dùng nó cho sợi trục khổng lồ của mực ống, và từ đó có phương trình Goldman–Hodgkin–Katz (GHK):

$$V_m = \frac{RT}{F}\ln\frac{P_K[K^+]_o + P_{Na}[Na^+]_o + P_{Cl}[Cl^-]_i}{P_K[K^+]_i + P_{Na}[Na^+]_i + P_{Cl}[Cl^-]_o}$$

Với nồng độ ở Bảng 5 và tỉ lệ thấm giả định P_K : P_Na : P_Cl = 1 : 0,04 : 0,45, phương trình cho khoảng −70 mV. Ba năm sau, Hodgkin và Huxley (1952) mô tả định lượng các dòng ion qua màng sợi trục và giải thích sự hình thành điện thế hoạt động.

Hiệu V_m − E_X là lực đẩy điện hoá (driving force) của từng ion. Ở −70 mV, K⁺ có lực đẩy +20 mV hướng ra ngoài, Na⁺ có −130 mV hướng vào trong. Không ion nào ở cân bằng, nên cả hai rò liên tục và bơm Na⁺/K⁺ phải tiêu tốn ATP để giữ gradient. Hai nửa của bài gặp nhau ở đây: thế màng ổn định được là nhờ ΔG âm của phản ứng thuỷ phân ATP ở mục 2.5.

### 5.5. Một thí nghiệm dạy học và máy đo pH

Moran và cộng sự (1999) gắn một mảnh màng thẩm tách giữa hai nửa buồng kiểu Ussing. Khi [K⁺] phía "bào tương" cao, thế màng âm, với độ dốc khoảng −45 mV mỗi bậc mười [K⁺], thấp hơn mức Nernst 59 mV. Lý do là ion đối H₂PO₄⁻ cũng thấm một phần qua lỗ màng. Độ dốc chỉ đạt mức Nernst khi độ thấm của ion đối bằng 0. Sinh viên còn dùng điện dung màng để tính số ion cần đi qua màng. Con số này rất nhỏ so với lượng ion trong dung dịch, nên hai dung dịch vẫn trung hoà điện. Màng như một tụ điện được bàn kỹ trong [Điện và Quang](/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/) và [màng tế bào](/blog/mang-te-bao-va-trao-doi-chat-qua-mang/).

Máy đo pH cũng là một điện cực Nernst. Điện cực thuỷ tinh tạo thế tỉ lệ với log hoạt độ H⁺, khoảng 59 mV mỗi đơn vị pH ở 25 °C. Máy đo hoạt độ chứ không đo nồng độ, nên pH đo được chính là đại lượng mà phương trình Davies ở mục 4.4 cố gắng tính.

<div class="callout callout-warning">
<p class="callout-title">Hiểu nhầm thường gặp: "thế nghỉ bằng E_K"</p>

Thế nghỉ chỉ gần E_K vì màng nghỉ thấm K⁺ nhiều nhất, nhưng vẫn thấm một phần Na⁺ và Cl⁻ (Goldman, 1943; Hodgkin & Katz, 1949). Với số liệu ở Bảng 5, E_K ≈ −90 mV trong khi thế nghỉ khoảng −70 mV.

</div>

## 6. Tổng hợp: giả định, vi phạm và cách sửa

Bảng 6 gom bốn mục trên vào một chỗ để bạn tra lại. Cột "Nếu quên" dùng đúng các con số đã tính trong bài.

**Bảng 6.** Bốn phương trình trong tế bào

| Phương trình | Giả định | Trong tế bào | Nếu quên | Cách sửa |
| --- | --- | --- | --- | --- |
| Gibbs | chuẩn 1 M, 1 bar, pH 0 | pH 7, nồng độ µM–mM | ATP lệch ≈ 27 kJ/mol | ΔG°' + RT ln Q; eQuilibrator |
| Arrhenius | A, Ea không đổi | enzyme bất hoạt | T_opt lệch vài độ | tốc độ ban đầu; Equilibrium Model |
| Henderson–Hasselbalch | nồng độ = hoạt độ | I 0,1–0,2 M | pH lệch 0,2–0,5 | Davies; đo bằng máy |
| Nernst | một ion thấm | nhiều ion, có bơm | thế nghỉ lệch 20 mV | GHK, Hodgkin–Huxley |

Bốn hàng có một điểm chung. Phương trình Hoá đại cương không bị thay thế, chỉ được bổ sung một số hạng hay một điều kiện. ΔG°' vẫn là Gibbs, Davies vẫn là Henderson–Hasselbalch, và GHK trở về Nernst khi chỉ còn một ion thấm.

## 7. Kết luận

Bốn phương trình không sai trong sinh học. Chúng cho kết quả sai khi người dùng quên trạng thái chuẩn, khoảng hiệu lực và đại lượng thật sự được đo: hoạt độ chứ không phải nồng độ, tốc độ ban đầu chứ không phải lượng sản phẩm tích luỹ sau một thời gian ủ cố định, thế cân bằng của một ion chứ không phải thế nghỉ của cả màng.

Lần tới khi pha đệm phosphate, hãy tra bảng Sørensen thay vì tự tính tỉ lệ bằng HH thuần, rồi đo pH của hỗn hợp phản ứng sau cùng bằng máy. Khi đo ảnh hưởng của nhiệt độ lên enzyme, ủ riêng cơ chất và enzyme rồi mới trộn, và ghi kèm thời gian đo bên cạnh mọi "nhiệt độ tối ưu". Muốn đọc tiếp, bạn có thể bắt đầu từ dạng chuẩn của bốn phương trình trong một giáo trình Hoá đại cương như Zumdahl (2007), sang một giáo trình hoá sinh cho ΔG°' và đệm sinh lý, rồi đọc các bài gốc: Po và Senozan (2001), Peterson và cộng sự (2007), Hodgkin và Huxley (1952). Bài trước trong loạt là [Toán học](/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/); bài sau là [Vật lý](/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/).

## Câu hỏi thường gặp

**ΔG°' khác ΔG° thế nào?** ΔG° đặt mọi chất, kể cả H⁺, ở hoạt độ 1 (pH 0). ΔG°' cố định pH (thường là 7), pMg và lực ion, rồi gộp các dạng proton hoá thành một chất phản ứng (Alberty, 1994). Bảng hoá sinh dùng ΔG°'; chiều phản ứng trong tế bào do ΔG = ΔG°' + RT ln Q quyết định.

**Vì sao pH đệm pha theo bảng thấp hơn pH tính bằng Henderson–Hasselbalch?** Vì phương trình dùng nồng độ, còn pH phụ thuộc hoạt độ. Với phosphate, ion HPO₄²⁻ mang điện tích −2 nên hệ số hoạt độ nhỏ; đệm 1/15 M thấp hơn giá trị HH 0,2–0,5 đơn vị. Hiệu chỉnh Davies đưa sai số về khoảng 0,1.

**Phương trình Nernst có cho thế nghỉ không?** Không. Nernst cho thế cân bằng của một ion, ví dụ E_K ≈ −90 mV. Thế nghỉ khoảng −70 mV là kết quả của nhiều ion cùng thấm, tính bằng phương trình Goldman–Hodgkin–Katz.

## Phụ lục: mã Python

Mã dưới đây tính Bảng 3, pH đo theo công thức của Bates và Acree (1945), ví dụ Hess và NIST, Ea và Q₁₀ của AsH₃, Bảng 5 và thế GHK (Python 3, pandas). Hình 1–3 vẽ bằng matplotlib từ cùng công thức; Hình 2 là mô phỏng.

```python
import math
import pandas as pd

R, F = 8.314, 96485.0          # J/(mol·K), C/mol

def log_gamma(z, I, A=0.509):
    """Phương trình Davies (dạng hệ số 0,3), A = 0,509 ở 25 °C."""
    s = math.sqrt(I)
    return -A * z**2 * (s / (1 + s) - 0.3 * I)

# 1) Đệm phosphate: Na2HPO4 và KH2PO4 cùng 1/15 M, tổng 5 mL
C, pK2 = 1 / 15, 7.20
ong = pd.DataFrame({
    "Na2HPO4_mL": [0.1, 0.3, 1.0, 2.5, 3.5, 4.5, 4.9],
    "KH2PO4_mL":  [4.9, 4.7, 4.0, 2.5, 1.5, 0.5, 0.1],
    "pH_bang":    [5.3, 5.6, 6.2, 6.8, 7.2, 7.7, 8.4],
})
base = C * ong.Na2HPO4_mL / 5            # [HPO4 2-]
acid = C * ong.KH2PO4_mL / 5             # [H2PO4 -]
I = 0.5 * (2 * acid + 2 * base + 4 * base)   # K+, H2PO4-, 2 Na+, HPO4 2-
ong["HH"] = pK2 + (base / acid).apply(math.log10)
ong["HH_Davies"] = [hh + log_gamma(2, i) - log_gamma(1, i) for hh, i in zip(ong.HH, I)]
ong["I"] = I
print(ong.round(2).to_string(index=False))

# 2) Công thức thực nghiệm của Bates & Acree (1945), hỗn hợp đồng mol, c mỗi muối (M)
c = 1 / 30
print("pH đo (1:1, 1/30 M):", round(7.169 + 2.39 * c - 2.324 * math.sqrt(c), 2))

# 3) Hess và NIST cho urea + H2O -> CO2 + 2 NH3 (kJ)
print("Hess:", round(-41.13 + 44.01 + 112.5 + 201.0 - 184.6, 1),
      "| NIST:", round(-393.51 + 2 * -45.94 + 333.11 + 285.83, 1))

# 4) Arrhenius hai điểm (AsH3) và Q10
k1, k2, T1, T2 = 3.8e-3, 7.2e-3, 298.0, 308.0
Ea = R * math.log(k2 / k1) / (1 / T1 - 1 / T2)
print("Ea =", round(Ea / 1000, 1), "kJ/mol; Q10 =", round(k2 / k1, 2),
      "; k100/k25 =", round(math.exp(-Ea / R * (1 / 373 - 1 / 298)), 0))

# 5) Thế cân bằng Nernst ở 37 °C, nồng độ ngoài/trong (mM)
T = 310.15
ion = {"K+": (1, 4.5, 130), "Na+": (1, 140, 15), "Cl-": (-1, 116, 7), "Ca2+": (2, 1, 0.0001)}
for ten, (z, ngoai, trong) in ion.items():
    print(ten, round(1000 * R * T / (z * F) * math.log(ngoai / trong), 1), "mV")

# 6) Goldman–Hodgkin–Katz với tỉ lệ thấm giả định PK : PNa : PCl = 1 : 0,04 : 0,45
pK, pNa, pCl = 1, 0.04, 0.45
V = 1000 * R * T / F * math.log((pK * 4.5 + pNa * 140 + pCl * 7) / (pK * 130 + pNa * 15 + pCl * 116))
print("V_GHK =", round(V, 1), "mV")
```

Kết quả: HH thuần 5,51 → 8,89 và HH + Davies 5,22 → 8,51 cho bảy ống; pH đo 6,82; Hess 131,8 và NIST 133,6 kJ; Ea 48,8 kJ/mol, Q₁₀ 1,89, k₁₀₀/k₂₅ ≈ 52; E_K −89,9, E_Na +59,7, E_Cl −75,0, E_Ca +123,1 mV; V_GHK −70,1 mV.

## Tài liệu tham khảo

Alberty, R. A. (1994). Recommendations for nomenclature and tables in biochemical thermodynamics (IUPAC Recommendations 1994). *Pure and Applied Chemistry, 66*(8), 1641–1666. https://doi.org/10.1351/pac199466081641

Alberty, R. A. (2003). *Thermodynamics of biochemical reactions*. Wiley. https://doi.org/10.1002/0471332607

Almeida, V. M., & Marana, S. R. (2019). Optimum temperature may be a misleading parameter in enzyme characterization and application. *PLoS ONE, 14*(2), e0212977. https://doi.org/10.1371/journal.pone.0212977

Arcus, V. L., Prentice, E. J., Hobbs, J. K., Mulholland, A. J., Van der Kamp, M. W., Pudney, C. R., Parker, E. J., & Schipper, L. A. (2016). On the temperature dependence of enzyme-catalyzed rates. *Biochemistry, 55*(12), 1681–1688. https://doi.org/10.1021/acs.biochem.5b01094

Arrhenius, S. (1889). Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren. *Zeitschrift für Physikalische Chemie, 4U*(1), 226–248. https://doi.org/10.1515/zpch-1889-0416

Bates, R. G., & Acree, S. F. (1945). pH of aqueous mixtures of potassium dihydrogen phosphate and disodium hydrogen phosphate at 0° to 60° C. *Journal of Research of the National Bureau of Standards, 34*(4), 373–394. https://doi.org/10.6028/jres.034.020

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology* (2nd ed.). OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology* (2nd ed.). OpenStax. https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate

Daniel, R. M., & Danson, M. J. (2010). A new understanding of how temperature affects the catalytic activity of enzymes. *Trends in Biochemical Sciences, 35*(10), 584–591. https://doi.org/10.1016/j.tibs.2010.05.001

Davies, C. W. (1938). The extent of dissociation of salts in water. Part VIII. An equation for the mean ionic activity coefficient of an electrolyte in water, and a revision of the dissociation constants of some sulphates. *Journal of the Chemical Society (Resumed)*, 2093. https://doi.org/10.1039/JR9380002093

Elias, M., Wieczorek, G., Rosenne, S., & Tawfik, D. S. (2014). The universality of enzymatic rate–temperature dependency. *Trends in Biochemical Sciences, 39*(1), 1–7. https://doi.org/10.1016/j.tibs.2013.11.001

Farrell, H. M., Jr., Jimenez-Flores, R., Bleck, G. T., Brown, E. M., Butler, J. E., Creamer, L. K., Hicks, C. L., Hollar, C. M., Ng-Kwai-Hang, K. F., & Swaisgood, H. E. (2004). Nomenclature of the proteins of cows' milk—Sixth revision. *Journal of Dairy Science, 87*(6), 1641–1674. https://doi.org/10.3168/jds.S0022-0302(04)73319-6

Flamholz, A., Noor, E., Bar-Even, A., & Milo, R. (2012). eQuilibrator—the biochemical thermodynamics calculator. *Nucleic Acids Research, 40*(D1), D770–D775. https://doi.org/10.1093/nar/gkr874

Goldberg, R. N., Kishore, N., & Lennen, R. M. (2002). Thermodynamic quantities for the ionization reactions of buffers. *Journal of Physical and Chemical Reference Data, 31*(2), 231–370. https://doi.org/10.1063/1.1416902

Goldman, D. E. (1943). Potential, impedance, and rectification in membranes. *Journal of General Physiology, 27*(1), 37–60. https://doi.org/10.1085/jgp.27.1.37

Good, N. E., Winget, G. D., Winter, W., Connolly, T. N., Izawa, S., & Singh, R. M. M. (1966). Hydrogen ion buffers for biological research. *Biochemistry, 5*(2), 467–477. https://doi.org/10.1021/bi00866a011

Hasselbalch, K. A. (1916). Die Berechnung der Wasserstoffzahl des Blutes aus der freien und gebundenen Kohlensäure desselben, und die Sauerstoffbindung des Blutes als Funktion der Wasserstoffzahl. *Biochemische Zeitschrift, 78*, 112–144. https://archive.org/details/biochemische-zeitschrift-78.1916

Henderson, L. J. (1908). Concerning the relationship between the strength of acids and their capacity to preserve neutrality. *American Journal of Physiology, 21*(2), 173–179. https://doi.org/10.1152/ajplegacy.1908.21.2.173

Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology, 117*(4), 500–544. https://doi.org/10.1113/jphysiol.1952.sp004764

Hodgkin, A. L., & Katz, B. (1949). The effect of sodium ions on the electrical activity of the giant axon of the squid. *The Journal of Physiology, 108*(1), 37–77. https://doi.org/10.1113/jphysiol.1949.sp004310

Jakubowski, H., & Flatt, P. (n.d.). 13.1: Glycolysis. In *Fundamentals of biochemistry*. LibreTexts. Truy cập ngày 26/12/2026, từ https://bio.libretexts.org/Bookshelves/Biochemistry/Fundamentals_of_Biochemistry_(Jakubowski_and_Flatt)/02%3A_Unit_II-_Bioenergetics_and_Metabolism/13%3A_Glycolysis_Gluconeogenesis_and_the_Pentose_Phosphate_Pathway/13.01%3A_Glycolysis

Laidler, K. J. (1984). The development of the Arrhenius equation. *Journal of Chemical Education, 61*(6), 494. https://doi.org/10.1021/ed061p494

Linstrom, P. J., & Mallard, W. G. (Eds.). (n.d.). *NIST Chemistry WebBook, NIST Standard Reference Database Number 69*. National Institute of Standards and Technology. Truy cập ngày 26/12/2026. https://doi.org/10.18434/T4D303

Moran, W. M., Denton, J., Wilson, K., Williams, M., & Runge, S. W. (1999). A simple, inexpensive method for teaching how membrane potentials are generated. *Advances in Physiology Education, 277*(6), S51–S59. https://doi.org/10.1152/advances.1999.277.6.S51

National Center for Biotechnology Information. (n.d.). *PubChem compound summary for CID 176, acetic acid*. Truy cập ngày 26/12/2026, từ https://pubchem.ncbi.nlm.nih.gov/compound/176

Neurotext. (n.d.). Membrane transport. In *Cellular neurophysiology*. Stony Brook University Libraries. Truy cập ngày 26/12/2026, từ https://neurotext.library.stonybrook.edu/C1/C1_5/C1_5.html

Peterson, M. E., Daniel, R. M., Danson, M. J., & Eisenthal, R. (2007). The dependence of enzyme activity on temperature: Determination and validation of parameters. *Biochemical Journal, 402*(2), 331–337. https://doi.org/10.1042/BJ20061143

Po, H. N., & Senozan, N. M. (2001). The Henderson–Hasselbalch equation: Its history and limitations. *Journal of Chemical Education, 78*(11), 1499. https://doi.org/10.1021/ed078p1499

Ruzin, S. E. (1999). *Plant microtechnique and microscopy*. Oxford University Press. Bảng đệm phosphate Sørensen/Gomori trích tại https://microscopy.berkeley.edu/buffers-and-buffer-tables

Zumdahl, S. S. (2007). *Chemistry* (7th ed.). Houghton Mifflin.
