---
title: 'Quang hợp và hô hấp ở thực vật: 30 hay 38 ATP, hô hấp sáng và C₃–C₄–CAM'
type: article
tags:
  - article
  - biology
  - plant-physiology
  - photosynthesis
  - cellular-respiration
section: Sinh học
folder: Sinh học / Kiến thức chung / G - Chuyển hoá vật chất và năng lượng
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 23 - Quang hợp và hô hấp ở
  thực vật.md
url: /blog/quang-hop-va-ho-hap-o-thuc-vat/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 23
translationUrl: /en/blog/quang-hop-va-ho-hap-o-thuc-vat/
translationTitle: >-
  Plant photosynthesis and respiration: 30 or 38 ATP, photorespiration,
  C₃–C₄–CAM
description: >-
  Hô hấp hiếu khí cho khoảng 30–32 ATP/glucose, không phải 38; O₂ quang hợp đến
  từ nước; hô hấp sáng có lợi hay hại; so sánh C₃, C₄, CAM có nguồn.
isIndex: false
---
Một phân tử glucose được hô hấp hiếu khí hoàn toàn cho khoảng 30–32 ATP, không phải 36–38, vì tỉ số P/O đo được trong ti thể là khoảng 2,5 với NADH và 1,5 với succinate (Hinkle, 2005). Con số 36–38 đến từ giả định cũ rằng mỗi NADH cho đúng 3 ATP và mỗi FADH₂ cho đúng 2 ATP; ở thực vật, alternative oxidase còn có thể kéo hiệu suất xuống thấp hơn nữa (Vanlerberghe, 2013). Bài tổng quan này đặt các ý quen thuộc về hô hấp và quang hợp ở thực vật (O₂ đến từ nước, hô hấp sáng, điểm bù CO₂, bảng C₃–C₄–CAM) cạnh thí nghiệm gốc và nghiên cứu hiện đại, kèm code Python để bạn tự tính lại số ATP. Bài dành cho học sinh chuyên Sinh, sinh viên năm đầu học Hoá sinh hay Sinh lý thực vật, và giáo viên cần cập nhật số liệu.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Hô hấp hiếu khí: khoảng **30–32 ATP/glucose** theo P/O đo được; 36–38 là giá trị lý thuyết cũ.
- Lên men: **2 ATP/glucose**, chỉ từ đường phân; mục đích chính là tái tạo NAD⁺.
- O₂ quang hợp đến từ **nước**, không từ CO₂ hay bicarbonate (thí nghiệm ¹⁸O).
- Hô hấp sáng làm mất khoảng 25% quang hợp thuần, nhưng cũng bảo vệ bộ máy quang hợp và gắn với đồng hoá nitrate.
- Bảng C₃–C₄–CAM là công cụ học tập: điểm bù CO₂ là dữ liệu chắc, còn các dòng nhiệt độ tối ưu và năng suất là đơn giản hoá.

</div>

## 1. Hô hấp hiếu khí tạo bao nhiêu ATP?

### 1.1. Phần khung không thay đổi

Phương trình tổng quát của hô hấp hiếu khí vẫn đúng:

$$C_6H_{12}O_6 + 6O_2 + 6H_2O \longrightarrow 6CO_2 + 12H_2O + \text{năng lượng (ATP + nhiệt)}$$

Đường phân (glycolysis) diễn ra ở tế bào chất; pyruvate dehydrogenase, chu trình Krebs (chu trình TCA) và chuỗi chuyền electron diễn ra trong ti thể. O₂ là chất nhận electron cuối cùng; CO₂ là sản phẩm cuối (cấu trúc ti thể: xem [bài về bào quan](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/)). Chỗ thay đổi chỉ nằm ở bước cuối: mỗi NADH và FADH₂ "đổi" được bao nhiêu ATP.

### 1.2. Con số 36–38 đến từ đâu

Cách tính cũ giả định tỉ số P/O (số ATP tạo ra trên mỗi nguyên tử oxygen bị khử, tức trên mỗi cặp electron) là số nguyên: 3 với NADH và 2 với FADH₂. Từ một glucose, đường phân cho 2 ATP và 2 NADH; pyruvate dehydrogenase cho 2 NADH; chu trình Krebs cho 6 NADH, 2 FADH₂ và 2 ATP (hoặc GTP). Cộng lại: 4 ATP trực tiếp, 10 NADH, 2 FADH₂. Với hệ số 3 và 2, tổng là 36 hoặc 38, tuỳ 2 NADH sinh ra ở tế bào chất được tính 2 hay 3 ATP.

### 1.3. P/O đo được và lý do nó không phải số nguyên

Hinkle (2005) tổng hợp các phép đo P/O từ năm 1937 và kết luận giá trị thực nghiệm là khoảng **2,5 với NADH** và **1,5 với succinate** (nguồn của FADH₂ trong chu trình Krebs). Nếu số H⁺ cần cho mỗi ATP là 10/3 thì hai giá trị này có thể chỉ còn 2,3 và 1,4.

Lý do tỉ số không tròn nằm ở cấu trúc ATP synthase. Enzyme này quay như một động cơ; vòng c (c-ring) ở phần màng có số tiểu phần c khác nhau tuỳ sinh vật, và mỗi vòng quay tạo 3 ATP. Watt et al. (2010) xác định vòng c ở ti thể bò có 8 tiểu phần, tức cần khoảng 2,7 H⁺ cho mỗi ATP; vòng c₁₀–c₁₅ ở nấm men, vi khuẩn và lục lạp cần 3,3–5 H⁺/ATP. Khi số proton bơm ra trên mỗi cặp electron chia cho số proton cần cho một ATP, kết quả gần như không bao giờ là số nguyên.

Thay hệ số mới vào cùng phép cộng:

| Nguồn (từ 1 glucose) | Số phân tử | Giả định cũ (3/2) | P/O đo được (2,5/1,5) |
|---|---|---|---|
| ATP/GTP trực tiếp (đường phân + Krebs) | 4 | 4 | 4 |
| NADH tế bào chất | 2 | 4 hoặc 6 | 3 hoặc 5 |
| NADH ti thể (pyruvate dehydrogenase + Krebs) | 8 | 24 | 20 |
| FADH₂ (succinate) | 2 | 4 | 3 |
| **Tổng** | | **36 hoặc 38** | **30 hoặc 32** |

*Bảng 1. Số ATP từ một glucose theo hai giả định. Phép tính do bài thực hiện từ giá trị P/O của Hinkle (2005).*

<div class="callout callout-warning">
<p class="callout-title">Hai lỗi hay gặp khi tự tính</p>

- Đường phân tạo 4 ATP nhưng tiêu 2 ATP ở các bước đầu, nên chỉ tính **2 ATP thực thu**. Cộng cả 4 sẽ ra tổng cao hơn 2 đơn vị.
- Mỗi glucose cho **2 pyruvate**, nên mọi thứ sinh ra từ pyruvate dehydrogenase và chu trình Krebs phải nhân đôi. Quên nhân đôi là lý do phổ biến khiến tổng chỉ còn khoảng một nửa.

</div>

Code dưới đây tính lại Bảng 1; đổi hệ số để xem tổng thay đổi.

```python
import pandas as pd

# Số phân tử tạo ra từ 1 glucose (đường phân + pyruvate dehydrogenase + chu trình Krebs)
sources = pd.DataFrame({
    "nguon": ["ATP/GTP trực tiếp", "NADH tế bào chất", "NADH ti thể", "FADH2 (succinate)"],
    "so_phan_tu": [4, 2, 8, 2],
})

# Bốn kịch bản: giả định cũ (P/O nguyên) và P/O đo được (Hinkle, 2005),
# mỗi loại có hai cách đưa NADH tế bào chất vào ti thể
scenarios = {
    "Cũ, NADH tbc = 2": {"NADH tế bào chất": 2.0, "NADH ti thể": 3.0, "FADH2 (succinate)": 2.0},
    "Cũ, NADH tbc = 3": {"NADH tế bào chất": 3.0, "NADH ti thể": 3.0, "FADH2 (succinate)": 2.0},
    "Đo được, NADH tbc = 1,5": {"NADH tế bào chất": 1.5, "NADH ti thể": 2.5, "FADH2 (succinate)": 1.5},
    "Đo được, NADH tbc = 2,5": {"NADH tế bào chất": 2.5, "NADH ti thể": 2.5, "FADH2 (succinate)": 1.5},
}

table = sources.set_index("nguon")
for name, po in scenarios.items():
    factor = table.index.map(lambda s: po.get(s, 1.0))  # ATP trực tiếp: hệ số 1
    table[name] = table["so_phan_tu"] * factor

print(table.to_string())
print(table.drop(columns="so_phan_tu").sum().rename("Tổng ATP/glucose"))
# Cũ: 36 và 38; đo được: 30 và 32
```

![Nguồn ATP từ một glucose theo bốn kịch bản](/vault-assets/bv-23-quang-hop-va-ho-hap-o-thuc-vat-1-9e75958c.webp)
*Hình 1. Nguồn ATP từ một glucose theo bốn kịch bản. Phần chênh lệch lớn nhất nằm ở 8 NADH ti thể (24 so với 20 ATP).*

30 hay 32 phụ thuộc vào đường đi của electron từ 2 NADH tế bào chất: màng trong ti thể không cho NADH đi qua, và các "con thoi" (shuttle) khác nhau cho hiệu suất khác nhau. Giáo trình sinh lý thực vật của Taiz và Zeiger (2010) ghi khoảng 60 ATP cho mỗi phân tử sucrose, tức khoảng 30 ATP cho mỗi hexose, khớp với cận dưới của Bảng 1.

### 1.4. Riêng ở thực vật: alternative oxidase và nhiệt

Chuỗi chuyền electron của ti thể thực vật có thêm các nhánh không có ở động vật có vú. Quan trọng nhất là alternative oxidase (AOX): enzyme này nhận electron từ ubiquinol và chuyển thẳng cho O₂, bỏ qua các phức hệ bơm proton phía sau, nên năng lượng không được bảo toàn thành ATP (Vanlerberghe, 2013). Khi một phần dòng electron đi qua AOX, số ATP trên mỗi glucose giảm xuống dưới 30. Đổi lại, AOX giúp giữ cân bằng chuyển hoá và tín hiệu khi cây gặp stress phi sinh học và sinh học (Vanlerberghe, 2013): một ti thể "kém hiệu quả" có lợi khi chuỗi chuyền bị dồn ứ electron.

Năng lượng không thành ATP thì toả ra dưới dạng nhiệt. Với phần lớn cây, lượng nhiệt này tản đi mà không làm cây ấm lên rõ rệt. Ngoại lệ nổi tiếng là cụm hoa của một số loài họ Ráy (Araceae): chúng nóng lên khi nở và giữ nhiệt độ khá ổn định bất kể nhiệt độ môi trường, nhờ dòng hô hấp đi qua AOX (Wagner et al., 2008). Vì vậy, "hô hấp sinh nhiệt để giữ ấm" đúng với những cây sinh nhiệt này, không phải mô tả chung cho thực vật.

## 2. Lên men: 2 ATP và bài toán NAD⁺

Khi thiếu O₂, chuỗi chuyền electron dừng, chu trình Krebs cũng dừng theo vì không còn NAD⁺ và FAD được tái tạo. Tế bào chỉ còn đường phân, cho **2 ATP mỗi glucose**. Lên men (fermentation) không tạo thêm ATP; vai trò của nó là chuyển electron từ NADH sang pyruvate hoặc acetaldehyde để tái tạo NAD⁺, nhờ đó đường phân tiếp tục chạy (Taiz & Zeiger, 2010). Ở thực vật, sản phẩm thường là ethanol hoặc lactate.

Rễ cây bị ngập úng là trường hợp điển hình. Nước chiếm chỗ không khí trong đất, O₂ khuếch tán chậm, và rễ buộc phải tạo ATP và tái tạo NAD⁺ bằng chuyển hoá kị khí. Bailey-Serres và Voesenek (2008) tổng quan các phản ứng thích nghi đi kèm, từ thay đổi chuyển hoá đến thay đổi cấu trúc tế bào và cơ quan. Phép so sánh đơn giản cho thấy cái giá: để có 30 ATP, hô hấp hiếu khí cần 1 glucose, còn lên men cần 15 glucose. Rễ ngập lâu vì vậy cạn đường dự trữ rất nhanh, trong khi ethanol hoặc lactate tích tụ; lên men chỉ giúp cây vượt qua thiếu O₂ tạm thời.

Các kiểu lên men ethanol, lactic và acetic ở vi sinh vật có thể quan sát trực tiếp qua các thí nghiệm trong [Thí nghiệm vi sinh vật học](/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/).

## 3. Hô hấp không chỉ để đốt: chất trung gian là khung carbon

CO₂ là sản phẩm cuối của hô hấp. Nhưng nếu chỉ nhìn hô hấp như một lò đốt glucose để lấy ATP, bạn sẽ bỏ sót vai trò thứ hai: các chất trung gian của đường phân và chu trình Krebs là **khung carbon** (carbon skeleton) cho sinh tổng hợp. 2-oxoglutarate là điểm vào của nitrogen để tạo glutamate; oxaloacetate dẫn tới aspartate; citrate có thể được đưa ra khỏi ti thể cho các con đường khác.

Sweetlove et al. (2010) chỉ ra rằng chu trình TCA ở thực vật không phải lúc nào cũng chạy thành vòng khép kín. Trong một số điều kiện cụ thể, như ở lá khi có ánh sáng, ở một số hạt dầu đang phát triển, hay khi thiếu oxygen, dòng chuyển hoá đi theo các kiểu không vòng: một phần chu trình chạy để cung cấp chất trung gian, phần khác chạy ít hoặc đảo chiều. Taiz và Zeiger (2010) cũng nhấn mạnh hô hấp nối chặt với các con đường chuyển hoá khác.

Vì vậy, "sản phẩm trung gian của hô hấp là nguyên liệu tổng hợp các chất hữu cơ khác" là ý đáng ghi nhớ không kém con số ATP. Carbon cho những con đường đó rốt cuộc đến từ quang hợp, chủ đề của các mục tiếp theo.

## 4. O₂ đến từ nước: thí nghiệm ¹⁸O

Phương trình quang hợp thường được viết:

$$6CO_2 + 12H_2O \xrightarrow{\text{ánh sáng, diệp lục}} C_6H_{12}O_6 + 6O_2 + 6H_2O$$

Viết 12H₂O ở vế trái và 6H₂O ở vế phải thay vì gộp thành 6H₂O là có chủ ý. 6 phân tử O₂ chứa 12 nguyên tử oxygen, và cả 12 nguyên tử đều đến từ 12 phân tử nước. Oxygen của CO₂ đi vào glucose và vào nước mới tạo ra. Cách viết gộp vẫn cân bằng nhưng che mất nguồn gốc của O₂.

Bằng chứng kinh điển là thí nghiệm của Ruben et al. (1941). Nhóm tác giả dùng đồng vị nặng ¹⁸O làm chất đánh dấu: khi đánh dấu nước, hoặc đánh dấu carbonate và bicarbonate (nguồn CO₂ trong môi trường), rồi đo tỉ lệ ¹⁸O trong O₂ thoát ra. Thành phần đồng vị của O₂ đi theo nước, không đi theo nguồn carbon.

Hơn ba thập kỷ sau, câu hỏi về bicarbonate được kiểm tra trực tiếp. Bicarbonate kích thích phản ứng Hill (lục lạp tách rời giải phóng O₂ khi có chất nhận electron nhân tạo), nên từng có giả thuyết nó là nguồn O₂. Stemler và Radmer (1975) cho bicarbonate chứa ¹⁸O vào phản ứng Hill được bicarbonate kích thích và thấy O₂ thoát ra chỉ chứa ¹⁶O. Bicarbonate có vai trò điều hoà, nhưng không phải nguồn O₂.

Ở mức phân tử, nước bị oxi hoá tại photosystem II (Taiz & Zeiger, 2010):

$$2H_2O \longrightarrow 4H^+ + 4e^- + O_2$$

Electron từ nước bù cho diệp lục trung tâm phản ứng; H⁺ góp vào gradient proton để tạo ATP. Nước mà rễ hút lên qua mạch gỗ (xem [bài về trao đổi nước và khoáng](/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/)) vì vậy vừa là nguồn electron vừa là nguồn O₂.

## 5. Ánh sáng, sắc tố và phản ứng carbon

### 5.1. Cây dùng ánh sáng màu nào

Diệp lục hấp thụ mạnh ánh sáng đỏ và xanh tím, nên phổ tác dụng (action spectrum) của quang hợp có hai vùng cao ở đó. Phép đo kinh điển trên lá cây trồng là của McCree (1971). Ánh sáng lục không vô dụng. Terashima et al. (2009) cho thấy ánh sáng lục đi sâu vào trong lá hơn ánh sáng đỏ hay xanh lam; ở lá hướng dương dưới ánh sáng trắng mạnh, phần ánh sáng lục được thêm vào làm tăng quang hợp nhiều hơn phần ánh sáng đỏ tương ứng, vì nó tới được các lục lạp ở lớp dưới.

Emerson và Lewis (1943) đo hiệu suất lượng tử quang hợp của tảo *Chlorella* theo bước sóng và thấy hiệu suất giảm ở vùng đỏ xa, hiện tượng sau này gọi là "red drop". Quan sát này là một mắt xích dẫn tới khái niệm hai hệ quang hoá (photosystem I và II) phối hợp với nhau.

### 5.2. Chuỗi sắc tố và nơi diễn ra phản ứng

Năng lượng ánh sáng truyền theo hướng carotenoid → diệp lục b → diệp lục a → diệp lục a ở trung tâm phản ứng. Carotenoid còn có vai trò bảo vệ: chúng giúp tiêu tán năng lượng thừa khi ánh sáng quá mạnh (Taiz & Zeiger, 2010).

Quang hợp gồm hai nhóm phản ứng ở hai vị trí khác nhau trong lục lạp. Pha sáng (phản ứng phụ thuộc ánh sáng) diễn ra ở **màng thylakoid**, tạo ATP, NADPH và O₂. Chu trình Calvin cố định CO₂ diễn ra ở **chất nền (stroma)**. Tên "pha tối" dễ gây hiểu nhầm rằng chu trình Calvin chạy trong bóng tối; thực tế nó được ánh sáng điều hoà, chẳng hạn hoạt tính rubisco tăng khi có sáng và hệ ferredoxin–thioredoxin bật các enzyme của chu trình (Taiz & Zeiger, 2010). Vì vậy, các giáo trình hiện đại gọi đây là "phản ứng carbon" (carbon reactions).

### 5.3. Quang hợp và năng suất

Phần lớn chất khô của cây là hợp chất carbon từ CO₂ được cố định trong quang hợp; phần còn lại là nguyên tố khoáng hút từ đất. Ba đòn bẩy năng suất quen thuộc là tăng diện tích lá, tăng cường độ quang hợp và tăng hệ số kinh tế (tỉ lệ chất khô ở bộ phận thu hoạch). Đòn bẩy thứ hai đang được thử bằng cách giảm chi phí hô hấp sáng.

## 6. Hô hấp sáng: lãng phí, bảo vệ hay mắt xích chuyển hoá nitrogen?

### 6.1. Cơ chế

Rubisco, enzyme cố định CO₂ của chu trình Calvin, cũng có thể gắn O₂ vào ribulose-1,5-bisphosphate (RuBP). Phản ứng oxy hoá này tạo ra một phân tử 3-phosphoglycerate (APG) và một phân tử **2-phosphoglycolate** (Wingler et al., 2000). 2-phosphoglycolate được khử phosphate thành glycolate rồi đi qua ba bào quan để thu hồi một phần carbon (Bauwe et al., 2010; Taiz & Zeiger, 2010):

```mermaid
flowchart TB
    A["Lục lạp<br>RuBP + O₂ → APG + 2-phosphoglycolate<br>→ glycolate"] --> B["Peroxisome<br>glycolate → glyoxylate → glycine"]
    B --> C["Ti thể<br>2 glycine → serine + CO₂ + NH₃"]
    C --> D["Peroxisome<br>serine → glycerate"]
    D --> E["Lục lạp<br>glycerate → APG, quay lại chu trình Calvin"]
```

*Hình 2. Dòng carbon của hô hấp sáng qua lục lạp, peroxisome và ti thể (vẽ lại theo Bauwe et al., 2010 và Taiz & Zeiger, 2010).*

Hô hấp sáng không tạo ATP mà tiêu tốn ATP và chất khử, giải phóng CO₂ đã cố định và NH₃ cần tái đồng hoá (Wingler et al., 2000). Walker et al. (2016) gọi 2-phosphoglycolate là chất độc, và hô hấp sáng là con đường tái chế nó.

### 6.2. Chi phí

Rachmilevitch et al. (2004) ước tính hô hấp sáng làm giảm quang hợp thuần khoảng 25% ở phần lớn cây. Ở quy mô sản xuất, mô hình cấp vùng của Walker et al. (2016) cho thấy hô hấp sáng làm giảm năng suất đậu tương khoảng 36% và lúa mì khoảng 20% ở Mỹ. Cùng tổng quan đó nêu các mô hình cho thấy nếu không có hô hấp sáng, quang hợp gộp có thể cao hơn 12–55%, kể cả trong các kịch bản khí hậu có CO₂ khí quyển tăng mạnh nhất. CO₂ tăng làm giảm hô hấp sáng nhưng không xoá được chi phí này.

### 6.3. Vai trò bảo vệ và vai trò trong chuyển hoá nitrogen

Chính Walker et al. (2016) mở đầu bằng nhận định hô hấp sáng là thiết yếu với cây C₃, dù rất tốn kém. Lý do nằm ở hai vai trò khác ngoài cân bằng carbon. Kozaki và Takeba (1996) dùng cây thuốc lá có hoạt tính glutamine synthetase lục lạp thay đổi và cho thấy hô hấp sáng bảo vệ cây C₃ khỏi quang oxy hoá. Theo Wingler et al. (2000), khi ánh sáng thừa mà CO₂ thiếu (ví dụ khí khổng đóng do hạn), hô hấp sáng tiêu thụ ATP và NADPH, giúp chuỗi chuyền electron không bị khử quá mức và hạn chế quang ức chế.

Hô hấp sáng còn gắn với nitrogen. Rachmilevitch et al. (2004) thấy các điều kiện ức chế hô hấp sáng cũng ức chế đồng hoá nitrate ở chồi lúa mì và *Arabidopsis*. Bloom et al. (2010) cho thấy làm giàu CO₂ ức chế đồng hoá nitrate ở hai loài này. Bản thân con đường cũng cung cấp glycine và serine, hai amino acid tham gia nhiều con đường sinh tổng hợp (Wingler et al., 2000; Bauwe et al., 2010).

### 6.4. Kỹ thuật hoá: giảm chi phí, không xoá bỏ

South et al. (2019) đưa vào cây thuốc lá các con đường chuyển hoá glycolate tổng hợp, xử lý glycolate ngay trong lục lạp. Trong thí nghiệm ngoài đồng ruộng, cây chuyển gen tăng hiệu suất lượng tử khoảng 20% và sinh khối hơn 40%. Giảm chi phí hô hấp sáng có lợi, nhưng điều đó không biến con đường gốc thành vô dụng: cây vẫn phải xử lý 2-phosphoglycolate.

Vậy hô hấp sáng có hại không? Nó **tiêu hao carbon và năng lượng**, nhưng cũng bảo vệ bộ máy quang hợp và nối với chuyển hoá nitrogen. Chữ "hại" chỉ đúng khi tính riêng cân bằng carbon.

## 7. C₄: giải phẫu Kranz, điểm bù CO₂ và tiến hoá

### 7.1. Phát hiện và cơ chế

Hatch và Slack (1966) nghiên cứu lá mía và tìm ra một phản ứng carboxyl hoá mới: sản phẩm ổn định đầu tiên của cố định CO₂ là acid 4 carbon, không phải APG 3 carbon. Từ đó có tên "thực vật C₄".

Cơ chế C₄ là một máy bơm CO₂ chia việc giữa hai loại tế bào (Taiz & Zeiger, 2010):

```mermaid
flowchart TB
    A["Tế bào thịt lá<br>PEP carboxylase: HCO₃⁻ + PEP → oxaloacetate (4C)"] --> B["Oxaloacetate → malate hoặc aspartate"]
    B --> C["Tế bào bao bó mạch<br>khử carboxyl → CO₂ đậm đặc"]
    C --> D["Rubisco + chu trình Calvin<br>trong môi trường giàu CO₂"]
    C --> E["Acid 3C quay lại thịt lá<br>→ tái tạo PEP (tốn ATP)"]
```

*Hình 3. Con đường C₄ giữa tế bào thịt lá và tế bào bao bó mạch.*

PEP carboxylase không gắn O₂, nên bước cố định đầu tiên không bị cạnh tranh. CO₂ được dồn vào tế bào bao bó mạch, nơi rubisco làm việc. Vì vậy hô hấp sáng ở C₄ (và CAM) thấp hơn nhiều so với C₃ (Nobel, 1991). Thấp hơn nhiều không có nghĩa là bằng 0: rubisco trong bao bó mạch vẫn có thể gắn O₂, chỉ là tỉ lệ rất nhỏ.

Máy bơm này không miễn phí. Theo Nobel (1991), để cố định một CO₂, cây C₃ cần 3 ATP và 2 NADPH, cây C₄ cần 4–5 ATP và 2 NADPH, còn cây CAM cần 5,5–6,5 ATP và 2 NADPH. C₄ chỉ có lợi khi phần tiết kiệm được từ hô hấp sáng lớn hơn phần ATP trả thêm, điều thường xảy ra ở nơi nóng, sáng và khô.

### 7.2. Điểm bù CO₂: một khác biệt có dữ liệu

Điểm bù CO₂ là nồng độ CO₂ tại đó quang hợp vừa bằng hô hấp (cả hô hấp sáng). Krenzer et al. (1975) đo điểm bù của vài trăm loài thực vật có hoa và thấy chúng chia thành hai nhóm rõ: nhóm cao (≥ 40 µl/l) và nhóm thấp (≤ 10 µl/l). Nhóm thấp là các loài C₄, nhờ CO₂ được cô đặc và hô hấp sáng rất thấp. "Điểm bù CO₂ của C₃ cao hơn C₄" vì vậy là một khẳng định có dữ liệu thực nghiệm chắc chắn.

### 7.3. C₄ tiến hoá nhiều lần

C₄ không có một nguồn gốc duy nhất. Sage (2004) ước tính C₄ tiến hoá độc lập hơn 45 lần trong 19 họ thực vật hạt kín. Đến năm 2012, con số được nâng lên ít nhất 66 nguồn gốc độc lập, và các loài trung gian C₃–C₄ thường có "quang hợp C₂", một cơ chế dùng chính hô hấp sáng để dồn CO₂ (Sage et al., 2012). Con số tăng theo dữ liệu phát sinh chủng loại, nên khi trích cần ghi năm.

### 7.4. Muốn thấy Kranz trên lát cắt thì cần gì

Giải phẫu Kranz (từ tiếng Đức, nghĩa là "vòng hoa") là dấu hiệu hình thái của phần lớn cây C₄: mỗi bó mạch được bao bởi một vòng tế bào bao bó mạch lớn, giàu lục lạp, bên ngoài là tế bào thịt lá xếp toả tròn. Các bó mạch nằm gần nhau, nên giữa hai bó mạch liền kề chỉ có ít tế bào thịt lá. Dự án đưa C₄ vào lúa cũng coi việc tăng mật độ gân lá là bước cần thiết để có lúa C₄ hiệu quả cao (Ermakova et al., 2020).

Để thấy các đặc điểm này, lát cắt ngang lá Ngô cần mỏng, không nhuộm (giữ màu lục lạp), chụp ở 10× (khoảng cách gân) và 40× (vòng bao bó mạch); giải phẫu lá Ngô và lá Lúa ở mức tổng quát có trong [bài về giải phẫu lá, thân, rễ](/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/). Muốn biến quan sát thành số liệu, bạn có thể đếm số tế bào thịt lá giữa hai bó mạch liền kề, khoảng 10 cặp bó mạch mỗi lá, ở Ngô (C₄) và Lúa (C₃), rồi so sánh hai nhóm bằng Mann–Whitney U hoặc t-test (xem [Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

## 8. Bảng C₃–C₄–CAM: dòng nào là dữ liệu, dòng nào là đơn giản hoá

Bảng so sánh ba nhóm là công cụ học tập tốt, nhưng các dòng không chắc chắn như nhau (Bảng 2).

| Tiêu chí | C₃ | C₄ | CAM | Mức độ chắc chắn |
|---|---|---|---|---|
| Ví dụ | Lúa, lúa mì, đậu tương, phần lớn cây gỗ | Mía, ngô, cao lương, kê, rau dền | Xương rồng, dứa, thanh long, *Agave* | Chắc |
| Chất nhận CO₂ đầu tiên | RuBP | PEP | PEP | Chắc |
| Sản phẩm ổn định đầu tiên | APG (3C) | Oxaloacetate (4C) | Oxaloacetate (4C) | Chắc |
| Tổ chức không gian/thời gian | Một loại tế bào | Thịt lá + bao bó mạch | Đêm cố định, ngày khử carboxyl | Chắc |
| Hô hấp sáng | Có, đáng kể | Rất thấp | Rất thấp | Chắc (không bằng 0) |
| Điểm bù CO₂ | ≥ 40 µl/l | ≤ 10 µl/l | — | Chắc (dữ liệu vài trăm loài) |
| Nhiệt độ tối ưu | Thấp hơn C₄ | Cao hơn C₃ | Pha ngày và đêm điều chỉnh riêng | Đơn giản hoá: tối ưu dịch chuyển theo điều kiện sinh trưởng |
| ATP cho mỗi CO₂ cố định | 3 | 4–5 | 5,5–6,5 | Chắc (tính toán năng lượng) |
| Hiệu quả sử dụng nước | Thấp hơn | Cao hơn C₃ | Cao, lợi thế khi hạn | Chắc về chiều hướng |
| Năng suất | Từ thấp tới rất cao | Thường cao | Thường thấp ở loài hoang dại; một số cây trồng rất cao | Đơn giản hoá |

*Bảng 2. So sánh C₃–C₄–CAM có cột mức độ chắc chắn. Nguồn: Hatch & Slack (1966), Krenzer et al. (1975), Nobel (1991), Yamori et al. (2014), Walker et al. (2016), Ermakova et al. (2020), Taiz & Zeiger (2010).*

**Đối tượng C₃.** Phần lớn cây lương thực chính là C₃: lúa mì và đậu tương (Walker et al., 2016), và cả lúa, vì vậy mới có dự án quốc tế đưa con đường C₄ vào lúa (Ermakova et al., 2020).

**CAM.** CAM không chạy nguyên một chu trình C₄ vào ban đêm. Ban đêm khí khổng mở, PEP carboxylase cố định CO₂ (dạng HCO₃⁻) thành oxaloacetate rồi malate, trữ trong không bào dưới dạng malic acid; ban ngày khí khổng đóng để giữ nước, malate được khử carboxyl và CO₂ vào chu trình Calvin (Taiz & Zeiger, 2010). C₄ tách hai bước theo không gian, CAM tách theo thời gian.

**Nhiệt độ.** Nhiệt độ tối ưu của quang hợp không phải một khoảng cố định cho từng nhóm. Yamori et al. (2014) tổng quan rằng nó dịch chuyển theo nhiệt độ sinh trưởng: C₃ có khả năng thích nghi rộng, C₄ thích nghi với môi trường ấm, còn CAM điều chỉnh pha ngày và pha đêm theo cách khác nhau. Cách viết an toàn là "C₄ thường có nhiệt độ tối ưu cao hơn C₃".

**Nước.** Lợi thế của C₄ là **hiệu quả sử dụng nước** cao hơn: cố định được nhiều CO₂ hơn trên mỗi đơn vị nước mất qua khí khổng (Taiz & Zeiger, 2010).

**Năng suất CAM.** Nobel (1991) phân tích một số loài *Agave* và platyopuntia (xương rồng tai thỏ) đạt năng suất chất khô trên mặt đất trung bình khoảng 43 Mg ha⁻¹ năm⁻¹, ngang các cây C₃ và C₄ năng suất cao: trung bình của sáu cây trồng C₄ năng suất nhất là 49, của sáu cây trồng C₃ là 35 và của sáu loài cây gỗ C₃ là 39 Mg ha⁻¹ năm⁻¹. Cùng tài liệu nhận xét lượng CO₂ hấp thu ròng tính trên 24 giờ của ba nhóm tương đương nhau, và hiệu quả sử dụng nước cao của CAM là lợi thế khi hạn. Yang et al. (2015) đặt *Agave* và *Opuntia* vào vai trò cây trồng CAM cho lương thực và năng lượng sinh học trong một thế giới nóng và khô hơn. "Năng suất CAM thấp" chỉ đúng với phần lớn loài hoang dại.

## 9. Kết luận

| Khẳng định | Trạng thái | Nguồn chính |
|---|---|---|
| 36–38 ATP/glucose | Lỗi thời; khoảng 30–32 theo P/O đo được, có thể thấp hơn ở thực vật | Hinkle (2005); Vanlerberghe (2013) |
| Lên men 2 ATP/glucose | Đúng | Taiz & Zeiger (2010) |
| O₂ quang hợp đến từ nước | Đúng, có bằng chứng đồng vị | Ruben et al. (1941); Stemler & Radmer (1975) |
| Hô hấp sáng "có hại" | Đúng một nửa: tốn kém nhưng có vai trò bảo vệ và chuyển hoá N | Walker et al. (2016); Kozaki & Takeba (1996) |
| Điểm bù CO₂ C₃ > C₄ | Đúng, có dữ liệu vài trăm loài | Krenzer et al. (1975) |
| Nhiệt độ tối ưu C₃/C₄/CAM là khoảng cố định | Đơn giản hoá: tối ưu dịch chuyển theo điều kiện sinh trưởng; chỉ chắc chiều hướng C₄ cao hơn C₃ | Yamori et al. (2014) |
| "CAM năng suất thấp" | Đúng với phần lớn loài hoang dại; một số cây CAM đạt năng suất ngang C₃/C₄ | Nobel (1991); Yang et al. (2015) |
| C₄ "không có" hô hấp sáng | Đơn giản hoá: rất thấp, không bằng 0 | Nobel (1991) |

*Bảng 3. Tổng kết các khẳng định chính.*

Mỗi con số trong giáo trình đi kèm một giả định: 38 ATP đúng nếu P/O là số nguyên, chữ "hại" đúng nếu chỉ tính cân bằng carbon. Biết giả định là gì thì biết con số đúng tới đâu.

Muốn tự kiểm, hãy đổi hệ số trong code ở mục 1.3 thành 2,3 và 1,4 (giá trị Hinkle, 2005, nêu cho trường hợp 10/3 H⁺/ATP): tổng tụt xuống dưới 30. Phía động vật được bàn trong [bài về tiêu hoá và hô hấp ở động vật](/blog/tieu-hoa-va-ho-hap-o-dong-vat/), nơi vòng c₈ của ATP synthase ti thể động vật (Watt et al., 2010) áp dụng trực tiếp.

## Câu hỏi thường gặp

**"Pha tối" có diễn ra vào ban đêm không?** Không. Chu trình Calvin cần ATP và NADPH từ pha sáng, và nhiều enzyme của nó chỉ được bật khi có ánh sáng (Taiz & Zeiger, 2010).

**Cây có hô hấp vào ban ngày không?** Có. Hô hấp chạy cả ngày lẫn đêm; ban ngày nó bị che bởi quang hợp mạnh hơn, và chu trình TCA ở lá có sáng vẫn hoạt động theo các kiểu dòng riêng (Sweetlove et al., 2010).

**Lúa là cây C₃ hay C₄?** C₃, nên mới có dự án quốc tế đưa con đường C₄ vào lúa (Ermakova et al., 2020).

## Tài liệu tham khảo

Bailey-Serres, J., & Voesenek, L. A. C. J. (2008). Flooding stress: Acclimations and genetic diversity. *Annual Review of Plant Biology, 59*, 313–339. https://doi.org/10.1146/annurev.arplant.59.032607.092752

Bauwe, H., Hagemann, M., & Fernie, A. R. (2010). Photorespiration: Players, partners and origin. *Trends in Plant Science, 15*(6), 330–336. https://doi.org/10.1016/j.tplants.2010.03.006

Bloom, A. J., Burger, M., Rubio Asensio, J. S., & Cousins, A. B. (2010). Carbon dioxide enrichment inhibits nitrate assimilation in wheat and *Arabidopsis*. *Science, 328*(5980), 899–903. https://doi.org/10.1126/science.1186440

Emerson, R., & Lewis, C. M. (1943). The dependence of the quantum yield of *Chlorella* photosynthesis on wave length of light. *American Journal of Botany, 30*(3), 165–178. https://doi.org/10.1002/j.1537-2197.1943.tb14744.x

Ermakova, M., Danila, F. R., Furbank, R. T., & von Caemmerer, S. (2020). On the road to C₄ rice: Advances and perspectives. *The Plant Journal, 101*(4), 940–950. https://doi.org/10.1111/tpj.14562

Hatch, M. D., & Slack, C. R. (1966). Photosynthesis by sugar-cane leaves. A new carboxylation reaction and the pathway of sugar formation. *Biochemical Journal, 101*(1), 103–111. https://doi.org/10.1042/bj1010103

Hinkle, P. C. (2005). P/O ratios of mitochondrial oxidative phosphorylation. *Biochimica et Biophysica Acta (BBA) – Bioenergetics, 1706*(1–2), 1–11. https://doi.org/10.1016/j.bbabio.2004.09.004

Kozaki, A., & Takeba, G. (1996). Photorespiration protects C3 plants from photooxidation. *Nature, 384*(6609), 557–560. https://doi.org/10.1038/384557a0

Krenzer, E. G., Moss, D. N., & Crookston, R. K. (1975). Carbon dioxide compensation points of flowering plants. *Plant Physiology, 56*(2), 194–206. https://doi.org/10.1104/pp.56.2.194

McCree, K. J. (1971). The action spectrum, absorptance and quantum yield of photosynthesis in crop plants. *Agricultural Meteorology, 9*, 191–216. https://doi.org/10.1016/0002-1571(71)90022-7

Nobel, P. S. (1991). Achievable productivities of certain CAM plants: Basis for high values compared with C3 and C4 plants. *New Phytologist, 119*(2), 183–205. https://doi.org/10.1111/j.1469-8137.1991.tb01022.x

Rachmilevitch, S., Cousins, A. B., & Bloom, A. J. (2004). Nitrate assimilation in plant shoots depends on photorespiration. *Proceedings of the National Academy of Sciences, 101*(31), 11506–11510. https://doi.org/10.1073/pnas.0404388101

Ruben, S., Randall, M., Kamen, M., & Hyde, J. L. (1941). Heavy oxygen (O¹⁸) as a tracer in the study of photosynthesis. *Journal of the American Chemical Society, 63*(3), 877–879. https://doi.org/10.1021/ja01848a512

Sage, R. F. (2004). The evolution of C₄ photosynthesis. *New Phytologist, 161*(2), 341–370. https://doi.org/10.1111/j.1469-8137.2004.00974.x

Sage, R. F., Sage, T. L., & Kocacinar, F. (2012). Photorespiration and the evolution of C₄ photosynthesis. *Annual Review of Plant Biology, 63*, 19–47. https://doi.org/10.1146/annurev-arplant-042811-105511

South, P. F., Cavanagh, A. P., Liu, H. W., & Ort, D. R. (2019). Synthetic glycolate metabolism pathways stimulate crop growth and productivity in the field. *Science, 363*(6422), eaat9077. https://doi.org/10.1126/science.aat9077

Stemler, A., & Radmer, R. (1975). Source of photosynthetic oxygen in bicarbonate-stimulated Hill reaction. *Science, 190*(4213), 457–458. https://doi.org/10.1126/science.190.4213.457

Sweetlove, L. J., Beard, K. F. M., Nunes-Nesi, A., Fernie, A. R., & Ratcliffe, R. G. (2010). Not just a circle: Flux modes in the plant TCA cycle. *Trends in Plant Science, 15*(8), 462–470. https://doi.org/10.1016/j.tplants.2010.05.006

Taiz, L., & Zeiger, E. (2010). *Plant physiology* (5th ed.). Sinauer Associates.

Terashima, I., Fujita, T., Inoue, T., Chow, W. S., & Oguchi, R. (2009). Green light drives leaf photosynthesis more efficiently than red light in strong white light: Revisiting the enigmatic question of why leaves are green. *Plant and Cell Physiology, 50*(4), 684–697. https://doi.org/10.1093/pcp/pcp034

Vanlerberghe, G. C. (2013). Alternative oxidase: A mitochondrial respiratory pathway to maintain metabolic and signaling homeostasis during abiotic and biotic stress in plants. *International Journal of Molecular Sciences, 14*(4), 6805–6847. https://doi.org/10.3390/ijms14046805

Wagner, A. M., Krab, K., Wagner, M. J., & Moore, A. L. (2008). Regulation of thermogenesis in flowering Araceae: The role of the alternative oxidase. *Biochimica et Biophysica Acta (BBA) – Bioenergetics, 1777*(7–8), 993–1000. https://doi.org/10.1016/j.bbabio.2008.04.001

Walker, B. J., VanLoocke, A., Bernacchi, C. J., & Ort, D. R. (2016). The costs of photorespiration to food production now and in the future. *Annual Review of Plant Biology, 67*, 107–129. https://doi.org/10.1146/annurev-arplant-043015-111709

Watt, I. N., Montgomery, M. G., Runswick, M. J., Leslie, A. G. W., & Walker, J. E. (2010). Bioenergetic cost of making an adenosine triphosphate molecule in animal mitochondria. *Proceedings of the National Academy of Sciences, 107*(39), 16823–16827. https://doi.org/10.1073/pnas.1011099107

Wingler, A., Lea, P. J., Quick, W. P., & Leegood, R. C. (2000). Photorespiration: Metabolic pathways and their role in stress protection. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences, 355*(1402), 1517–1529. https://doi.org/10.1098/rstb.2000.0712

Yamori, W., Hikosaka, K., & Way, D. A. (2014). Temperature response of photosynthesis in C3, C4, and CAM plants: Temperature acclimation and temperature adaptation. *Photosynthesis Research, 119*(1–2), 101–117. https://doi.org/10.1007/s11120-013-9874-6

Yang, X., Cushman, J. C., Borland, A. M., Edwards, E. J., Wullschleger, S. D., Tuskan, G. A., Owen, N. A., Griffiths, H., Smith, J. A. C., De Paoli, H. C., Weston, D. J., Cottingham, R., Hartwell, J., Davis, S. C., Silvera, K., Ming, R., Schlauch, K., Abraham, P., Stewart, J. R., … Holtum, J. A. M. (2015). A roadmap for research on crassulacean acid metabolism (CAM) to enhance sustainable food and bioenergy production in a hotter, drier world. *New Phytologist, 207*(3), 491–504. https://doi.org/10.1111/nph.13393
