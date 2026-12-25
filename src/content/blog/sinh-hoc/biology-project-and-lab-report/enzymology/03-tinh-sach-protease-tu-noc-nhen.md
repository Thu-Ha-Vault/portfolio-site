---
title: 'Đọc một bảng tinh sạch enzyme: trình tự sắc ký, fold và tiêu chí đồng nhất'
type: article
tags:
  - article
  - biology
  - enzymology
  - enzyme-purification
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Tinh sạch protease từ
  nọc nhện.md
url: /blog/tinh-sach-enzyme/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
translationUrl: /en/blog/tinh-sach-enzyme/
translationTitle: 'Reading an enzyme purification table: column order, fold and homogeneity'
description: >-
  Cách đọc bảng tinh sạch enzyme qua ca PQM protease từ nọc nhện: ba ràng buộc
  giữa bốn cột, yield từng bước, sai số của fold và tiêu chí đồng nhất.
isIndex: false
---
Bảng tinh sạch enzyme (purification table) chỉ có bốn cột — tổng hoạt độ, hàm lượng protein, hoạt độ riêng và độ sạch (fold) — nhưng bốn cột đó ràng buộc nhau chặt đến mức chỉ ba phép chia là biết bảng có tự mâu thuẫn hay không. Bài viết dùng một ca thật để dạy cách đọc: tinh sạch PQM protease từ nọc nhện *Cupiennius salei*, một enzyme chỉ có khoảng 0,78 ± 0,2 µM trong nọc và phải làm giàu 1097 lần mới thu được chế phẩm đồng nhất (Langenegger et al., 2018). Tính lại từ chính bảng đó cho thấy hiệu suất thu nhận là 23,6%, mất mát tập trung ở bước trao đổi cation, và con số 1097 lần mang sai số khoảng ±510. Bài dành cho sinh viên Sinh học, Công nghệ sinh học và Hoá sinh năm 3–4, học viên cao học và kỹ thuật viên mới vào lab protein.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Ba ràng buộc nội tại của một bảng tinh sạch: hoạt độ riêng = tổng hoạt độ / protein; fold = tỉ số hoạt độ riêng; yield = tỉ số tổng hoạt độ.
- Trong ca PQM protease: yield từng bước 88,7% → 14,3% → 23,6%; protein bị loại 99,978%.
- Fold 1097 kèm lan truyền sai số cho khoảng ≈ 1097 ± 510, nên "làm giàu khoảng 10³ lần" trung thực hơn.
- Tổng hoạt độ **tăng** 64,7% ở bước cuối: đó là tín hiệu chẩn đoán, không phải lỗi làm tròn.
- Một băng SDS-PAGE nhuộm bạc không đủ để kết luận đồng nhất; cần thêm bằng chứng trực giao từ khối phổ.

</div>

## 1. Enzyme lượng vết và bốn câu hỏi của một quy trình tinh sạch

Tinh sạch một enzyme dồi dào và tinh sạch một enzyme lượng vết là hai bài toán khác nhau về bản chất kinh tế. Khi enzyme đích loãng hơn nền nguyên liệu hàng nghìn lần, mỗi bước mất 20% hoạt độ là một khoản chi không lấy lại được, và thường không có phương án làm lại từ đầu vì nguyên liệu khan hiếm. Phép nhân rất phũ phàng: ba bước mà mỗi bước giữ được 80% hoạt độ thì cuối quy trình chỉ còn 51%, và đó là kịch bản lạc quan.

Ca dùng trong bài là một ví dụ cực đoan. Để có 11,5 ml nọc thô, nhóm nghiên cứu phải thu từ khoảng 1150 lần vắt nọc nhện, và enzyme đích trong nọc chỉ ở mức 0,78 ± 0,2 µM (Langenegger et al., 2018). Nguyên liệu kiểu đó không cho phép thử sai nhiều lần.

Nọc nhện là nền mẫu đáng học vì thành phần của nó rất lệch. Phân tích transcriptome và proteome tuyến nọc *C. salei* cho thấy một hỗn hợp phức tạp gồm enzyme, neurotoxin và peptide ly giải tế bào (Kuhn-Nentwig et al., 2019). Phần lớn khối lượng là peptide nhỏ; protease xử lý tiền chất chiếm phần rất nhỏ nhưng là mắt xích bắt buộc để độc tố trưởng thành. Vị trí mà protease này cắt nằm ở ranh giới giữa propeptide và peptide trưởng thành, gọi là processing quadruplet motif (PQM), cùng với dạng đảo của nó là iPQM (→ [sinh học của PQM protease](/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/)).

Bất kỳ quy trình tinh sạch nào cũng phải trả lời bốn câu hỏi, và thứ tự của chúng không đổi (Hình 1).

```mermaid
flowchart TB
    A["1. Đo cái gì?<br/>assay đặc hiệu cho enzyme đích"] --> B["2. Tách theo tính chất nào,<br/>theo thứ tự nào?"]
    B --> C["3. Mỗi bước mua gì,<br/>trả giá gì? (bảng tinh sạch)"]
    C --> D["4. Dừng khi nào?<br/>tiêu chí đồng nhất"]
```

**Hình 1.** Bốn câu hỏi của một quy trình tinh sạch enzyme.

Bài này đọc lại số liệu đã công bố chứ không báo cáo thực nghiệm mới: mọi con số dẫn xuất — yield từng bước, tỉ lệ protein bị loại, khoảng sai số của fold — đều được tính lại từ Bảng 1 của Langenegger et al. (2018), có nêu công thức. Bài không bàn về sắc ký ái lực và protein tái tổ hợp gắn thẻ, vì nguyên liệu ở đây là enzyme tự nhiên, lượng vết, không gắn thẻ.

Nếu [bài về đo hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/) lo phần đo hoạt độ cho đúng, thì bài này lo phần giữ được hoạt độ đó qua các bước tách. Hai việc là hai nửa của cùng một kỹ năng.

## 2. Đo trước, tách sau: khi nào một assay đủ đặc hiệu

Chất lượng của cả quy trình bị chặn trên bởi chất lượng phép đo hoạt độ. Nếu assay đo nhầm enzyme khác, mọi phân đoạn được chọn để đi tiếp đều có thể sai, và bảng tinh sạch cuối cùng chỉ là một bảng số đẹp về một protein không ai cần.

### 2.1. Cặp DABCYL/EDANS và nguyên lý FRET

Cơ chất dùng trong ca này là peptide mang hai nhóm ở hai đầu: EDANS phát huỳnh quang và DABCYL làm chất dập tối (dark quencher). Khi peptide còn nguyên, hai nhóm đủ gần để năng lượng kích thích của EDANS truyền sang DABCYL và tắt đi; khi protease cắt, hai nhóm tách xa nhau và tín hiệu huỳnh quang tăng (Hình 2). Thiết kế này do Matayoshi và cộng sự giới thiệu năm 1990 cho protease HIV-1, với mức tăng cường độ huỳnh quang khoảng 40 lần trên mỗi mol cơ chất bị cắt (Matayoshi et al., 1990). Bộ lọc 340/30 nm cho kích thích và 485/20 nm cho phát xạ khớp với phổ của EDANS (Langenegger et al., 2018).

```mermaid
flowchart TB
    A["Cơ chất nguyên vẹn<br/>DABCYL – peptide – EDANS<br/>huỳnh quang bị dập"] --> B["Protease cắt trong peptide"]
    B --> C["Hai mảnh tách xa<br/>huỳnh quang tăng<br/>(~40 lần mỗi mol cơ chất)"]
```

**Hình 2.** Nguyên lý cơ chất FRET với cặp DABCYL/EDANS (Matayoshi et al., 1990).

Cặp dập tắt nội phân tử chỉ là một trong nhiều họ đầu dò huỳnh quang cho protease, mỗi họ có vùng ứng dụng và điểm yếu riêng (Neefjes & Dantuma, 2004).

### 2.2. Cơ chất phải mô phỏng vị trí cắt thật

Dùng cơ chất tổng quát như casein hay azocasein sẽ đo cả các protease khác trong nọc. Nhóm tác giả thay bằng peptide mang đúng PQM của tiền chất CsTx-1, ghép với vùng peptide trưởng thành của CsTx-9 để tránh cysteine tự do ở vị trí 2 của CsTx-1 — một chi tiết thiết kế đáng học, vì cysteine tự do dễ tạo polymer và làm nhiễu phép đo. Cơ chất thứ hai mang iPQM của CsTx-13, cho phép kiểm tra enzyme có cắt được cả motif đảo hay không (Langenegger et al., 2018). Như vậy phép đo có hai kênh chứ không phải một.

Điều kiện đo: 1,2 µg cơ chất trong 130 µl đệm (200 mM NH₄OAc pH 6,0, 100 mM KCl, 1 mM CaCl₂), thêm 20 µl mỗi phân đoạn, ủ 30–120 phút ở nhiệt độ phòng trên đĩa 96 giếng đen, đọc huỳnh quang điểm cuối ở 25 °C (Langenegger et al., 2018). pH 6,0 của đệm đo trùng với pH tối ưu của enzyme và cũng là pH của chính nọc.

### 2.3. Ba lớp bằng chứng đặc hiệu

Đặc hiệu không phải một thuộc tính của cơ chất, mà là kết luận rút ra từ nhiều lớp bằng chứng cộng lại (Bảng 1).

**Bảng 1.** Ba lớp bằng chứng cho tính đặc hiệu của phép đo và điều mỗi lớp loại trừ được

| Lớp bằng chứng | Nội dung trong ca này | Loại trừ được |
|---|---|---|
| Cơ chất mô phỏng phản ứng sinh lý | PQM của CsTx-1 ghép vùng trưởng thành CsTx-9; cơ chất iPQM của CsTx-13 | protease không liên quan tới xử lý tiền chất |
| Đối chứng âm và dương | âm: chỉ đệm; dương: 1 µg trypsin cắt hết cơ chất | thuỷ phân tự phát; trôi tín hiệu của máy đo |
| Hồ sơ ion và chất ức chế | Co²⁺, Mn²⁺, Mg²⁺, Ni²⁺, Ca²⁺ không ảnh hưởng đáng kể; Zn²⁺ 5 mM giảm hoạt độ; EDTA 10 mM giảm nhẹ; AEBSF 10 mM mất hoàn toàn hoạt tính | metalloprotease, cysteine protease và aspartic protease |

Hoạt độ được tính là phần trăm cơ chất bị cắt trong khoảng giữa đối chứng âm và đối chứng dương (Langenegger et al., 2018). Kết quả với AEBSF xếp enzyme vào nhóm serine protease: các tác nhân sulfonyl fluoride gắn cộng hoá trị vào serine xúc tác của bộ ba Ser–His–Asp và làm bất hoạt không thuận nghịch (Hedstrom, 2002). Trình tự của enzyme cho dự đoán bộ ba His80, Asp130, Ser231 và xếp nó vào phân họ S1A theo hệ phân loại họ và clan peptidase của MEROPS (Langenegger et al., 2018; Rawlings et al., 2018).

<div class="callout callout-warning">
<p class="callout-title">AEBSF không phải một đầu dò tuyệt đối đặc hiệu</p>

AEBSF có tác động ngoài đích đã được mô tả: nó ngăn hoạt hoá phức NADPH oxidase trong đại thực bào và trong hệ không tế bào, qua việc cản trở p47^phox và p67^phox gắn vào cytochrome b559 chứ không qua ức chế protease; năm chất ức chế serine protease khác thử song song không gây hiệu ứng tương tự (Diatchuk et al., 1997). Vì vậy câu đúng là "mất hoạt tính bởi AEBSF phù hợp với một serine protease", chứ không phải "chứng minh". Bằng chứng mạnh hơn đến từ trình tự và bộ ba xúc tác.

</div>

### 2.4. Những gì assay này vẫn chưa loại trừ

Hoạt tính đo được vẫn có thể đến từ nhiều serine protease cùng cắt sau Arg; AEBSF không phân biệt được chúng. Phép đo là điểm cuối, không phải tốc độ ban đầu: hoạt độ được tính từ phần trăm cơ chất bị cắt sau 30–120 phút, và thời gian ủ không cố định giữa các phân đoạn (Langenegger et al., 2018). Khi phần trăm cắt tiến gần đối chứng dương, tín hiệu bão hoà và đánh giá thấp những phân đoạn mạnh. Bài báo cũng không trình bày đường chuẩn theo nồng độ enzyme để xác nhận vùng tuyến tính.

Phần đặc trưng hoá enzyme sau đó lại dùng phép đo động học ở 37 °C với 55 ng enzyme và cơ chất 5 µM (Langenegger et al., 2018): cách đo tốc độ đã có sẵn, chỉ là không dùng cho giai đoạn theo dõi tinh sạch. Giới hạn này quay lại ở mục 5.

## 3. Xếp thứ tự các bước tách: kích thước → điện tích → kỵ nước

Nguyên tắc chung là các bước tách phải dựa trên những tính chất trực giao nhau thì độ sạch mới cộng dồn; hai bước cùng dựa vào một tính chất chủ yếu chỉ lặp lại công việc của nhau. Trong kiểm soát độ tinh khiết protein ở quy mô công nghiệp, SDS-PAGE, đẳng điện, sắc ký loại cỡ và các mode HPLC bổ sung cho nhau vì mỗi kỹ thuật đọc một tính chất khác (Song et al., 2025).

```mermaid
flowchart TB
    A["SEC – Superdex 75 HR<br/>100 mM NH₄OAc pH 5,0<br/>tách theo kích thước<br/>kiêm đổi đệm, loại muối"] --> B["CEX – MiniS PE 4.6/50<br/>50 mM NH₄OAc pH 5,0<br/>gradient 0–0,65 M NaCl<br/>tách theo điện tích"]
    B --> C["RP-HPLC – Nucleosil 300-5 C4<br/>TFA 0,05%, 0–60% acetonitrile<br/>tách theo độ kỵ nước<br/>sản phẩm sẵn sàng cho khối phổ"]
```

**Hình 3.** Ba bước tách, tính chất phân tách và vai trò phụ của từng bước (Langenegger et al., 2018).

### 3.1. Vì sao sắc ký loại cỡ đứng đầu

Sắc ký loại cỡ (size-exclusion chromatography, SEC) chịu được mẫu thô và không đòi hỏi điều chỉnh đệm trước khi nạp. Trong ca này nó loại ngay 96,48% protein nền (101,750 → 3,581 µg trên 1 µl nọc tương đương) mà chỉ mất 11,3% hoạt độ. Bước này còn kiêm một chức năng hay bị quên: đổi đệm và loại muối, chuẩn bị mẫu cho bước trao đổi ion phía sau.

Giá phải trả là dung lượng mẫu thấp và mẫu bị pha loãng. Mỗi lần chạy chỉ nạp được 100 µl nọc (Langenegger et al., 2018), nên 3 ml nọc của một lần tinh sạch tương ứng khoảng 30 lần chạy cột trước khi gộp các phân đoạn có hoạt tính.

Một chi tiết đáng chú ý khi đọc phần phương pháp: cột ở bước này được ghi là Superdex 75 HR (10 × 300 mm) trong phần Experimental procedures và chú thích hình, trong khi phần Results nhắc tới Sephadex G-75 — hai vật liệu không giống nhau. Khi lặp lại một quy trình, phần phương pháp và chú thích hình là chỗ đáng tin hơn.

### 3.2. Vì sao trao đổi cation đứng giữa

Sắc ký trao đổi cation (cation-exchange chromatography, CEX) tách theo điện tích, độc lập với kích thước, nên nó làm giàu rất mạnh: fold nhảy từ 25 lên 276. Nhưng nó đòi hỏi lực ion thấp khi nạp mẫu, tức là phải có một bước loại muối đứng trước — và đó chính là việc SEC đã làm.

Giá phải trả ở đây cũng lớn nhất: tổng hoạt độ tụt từ 5,26 xuống 0,85, tức chỉ còn 16,2% so với bước trước. Mục 5 dành riêng cho câu hỏi phần hoạt độ đó đi đâu.

### 3.3. Vì sao sắc ký pha đảo đứng cuối

RP-HPLC tách theo độ kỵ nước. Với peptide, hành vi lưu giữ trong sắc ký pha đảo được quyết định bởi độ kỵ nước và dự đoán được từ nó (Al Musaimi et al., 2022) — tài liệu này bàn về peptide chứ không bàn riêng protein nhỏ, nên liên hệ ở đây chỉ mang tính định tính. Pha động TFA/acetonitrile là điều kiện khắc nghiệt nhất với cấu trúc bậc ba, vì vậy bước này nên đặt cuối, khi enzyme không còn cần sống sót cho một cột tiếp theo. Lý do thứ hai hay bị bỏ qua: sản phẩm của RP-HPLC nằm trong dung môi dễ bay hơi, không muối, không chất tẩy, tức là đã sẵn sàng cho khối phổ.

Trong ca này RP-HPLC không phá huỷ hoạt tính. Enzyme sau bước pha đảo vẫn được dùng cho toàn bộ phần xác định pH tối ưu, ảnh hưởng của ion kim loại, hồ sơ chất ức chế và đặc hiệu cơ chất, trong các đệm có chứa 7,5% (v/v) acetonitrile (Langenegger et al., 2018). Điều đó không đúng với mọi protein, nhưng đúng với protein nhỏ và nhiều cầu disulfide như protease này: cầu disulfide giữ khung cấu trúc ngay cả khi các tương tác kỵ nước bị dung môi hữu cơ làm yếu đi.

**Bảng 2.** Mỗi bước mua được gì và trả giá bằng gì

| Bước | Chức năng chính | Chức năng phụ | Giá phải trả |
|---|---|---|---|
| SEC | loại phần lớn nền peptide và protein theo kích thước | đổi đệm, loại muối cho bước sau | dung lượng mẫu thấp, mẫu bị pha loãng |
| CEX | làm giàu mạnh theo điện tích | thu hẹp thể tích phân đoạn hoạt tính | mất nhiều hoạt độ nhất; mẫu ra nằm trong nền NaCl cao |
| RP-HPLC | loại peptide tạp còn lại theo độ kỵ nước | cho mẫu sạch muối, sẵn sàng cho MS | dung môi hữu cơ và TFA khắc nghiệt với cấu trúc |

### 3.4. Khi nào trình tự này không phù hợp

Trình tự kích thước → điện tích → kỵ nước hợp với nguyên liệu thể tích nhỏ, lực ion thấp và nền peptide đậm. Với dịch nuôi cấy vi sinh thể tích lớn và loãng, nên bắt đầu bằng một bước cô đặc hoặc bắt giữ, chẳng hạn kết tủa bằng ammonium sulfate hoặc một cột trao đổi ion dung lượng lớn, vì SEC không gánh nổi thể tích. Với protein lớn, nhạy cảm, nhiều tiểu phần, RP-HPLC thường không dùng được và được thay bằng sắc ký tương tác kỵ nước ở điều kiện nhẹ hơn. Với protein tái tổ hợp gắn thẻ ái lực, một bước ái lực thay cho hai bước đầu, và bài toán đổi hẳn sang loại bỏ thẻ và loại protein bám không đặc hiệu.

Nói cách khác, không có trình tự chuẩn cho mọi enzyme. Có một câu hỏi chuẩn: tính chất nào của enzyme đích khác xa nhất so với nền tạp, và bước nào khai thác được tính chất đó mà ít làm hỏng enzyme nhất?

## 4. Đọc một bảng tinh sạch: bốn cột và ba ràng buộc

**Bảng 3.** Bảng tinh sạch PQM protease. Số liệu lấy từ Bảng 1 của Langenegger et al. (2018), bài báo Open Access theo giấy phép CC BY 4.0. Đơn vị chuẩn hoá trên 1 µl nọc tương đương: tổng hoạt độ ×10⁻¹⁰ mol l⁻¹ s⁻¹; protein µg; hoạt độ riêng ×10⁻¹² mol l⁻¹ s⁻¹ µg⁻¹.

| Bước | Tổng hoạt độ | Hàm lượng protein | Hoạt độ riêng | Fold |
|---|---|---|---|---|
| Nọc thô | 5,93 ± 1,40 | 101,750 ± 6,124 | 5,8 ± 1,7 | 1 |
| SEC | 5,26 ± 0,53 | 3,581 ± 0,110 | 146,8 ± 19,2 | 25 |
| CEX | 0,85 ± 0,14 | 0,053 ± 0,009 | 1601,7 ± 527,8 | 276 |
| RP-HPLC | 1,40 ± 0,16 | 0,022 ± 0,006 | 6364,3 ± 2305,6 | 1097 |

### 4.1. Ba ràng buộc phải kiểm tra trước khi tin một bảng

Ràng buộc thứ nhất: hoạt độ riêng là thương của hai cột trước nó. 5,26 / 3,581 = 1,469 ×10⁻¹⁰ mol l⁻¹ s⁻¹ µg⁻¹, tức 146,9 theo đơn vị của bảng; 0,85 / 0,053 cho 1604; 1,40 / 0,022 cho 6364. Cả ba đều khớp trong sai số làm tròn, lệch lớn nhất 0,5%.

Ràng buộc thứ hai: fold là tỉ số hoạt độ riêng so với nguyên liệu thô. 146,8 / 5,8 = 25,3; 1601,7 / 5,8 = 276,2; 6364,3 / 5,8 = 1097,3 — khớp cột fold đã in.

Ràng buộc thứ ba: yield là tỉ số tổng hoạt độ. Bảng gốc không có cột này, nên phải tự tính (Bảng 4).

<div class="callout callout-example">
<p class="callout-title">Một bảng không nhất quán trông thế nào</p>

Giả sử một bảng ghi tổng hoạt độ 12,0 U, protein 3,0 mg và hoạt độ riêng 5,0 U/mg. Phép chia cho 4,0 U/mg, lệch 25% so với con số in ra: một trong ba cột đã bị chép nhầm hoặc tính trên một thể tích khác. Phép thử mất ba mươi giây và nên là việc đầu tiên làm với bất kỳ bảng tinh sạch nào.

</div>

**Bảng 4.** Yield từng bước và tỉ lệ protein bị loại, tính lại từ Bảng 3

| Bước | So với nọc thô | So với bước trước | Protein đã loại tích luỹ |
|---|---|---|---|
| Nọc thô | 100% | — | 0% |
| SEC | 88,7% | 88,7% | 96,481% |
| CEX | 14,3% | 16,2% | 99,948% |
| RP-HPLC | 23,6% | 164,7% | 99,978% |

Cả bảng đọc thành một câu: fold tăng 1097 lần chủ yếu vì mẫu số protein giảm khoảng 4625 lần, chứ không phải vì hoạt độ tăng — hoạt độ thực ra mất khoảng ba phần tư. Hình 4 cho thấy hai đại lượng đi ngược chiều nhau, và khoảng cách giữa chúng chính là cái giá của quy trình.

![Hoạt độ riêng (cột, thang log) và hoạt độ còn lại so với nọc thô (đường) qua bốn bước](/vault-assets/bv-03-tinh-sach-protease-tu-noc-nhen-1-8ec3b079.webp)

**Hình 4.** Hoạt độ riêng (cột, thang log) và hoạt độ còn lại so với nọc thô (đường) qua bốn bước. Thanh sai số là SD của n = 2 lần tinh sạch độc lập. Dữ liệu: Bảng 3.

### 4.2. Kiểm tra bảng bằng vài dòng code

Ba ràng buộc trên viết thành code thì chạy được với bảng của bất kỳ ai, và máy tự cảnh báo được khi tổng hoạt độ tăng giữa hai bước:

```python
import numpy as np
import pandas as pd

# Bảng 1 của Langenegger et al. (2018), đơn vị chuẩn hoá trên 1 µl nọc tương đương
df = pd.DataFrame({
    "buoc":   ["Nọc thô", "SEC", "CEX", "RP-HPLC"],
    "act":    [5.93, 5.26, 0.85, 1.40],
    "sd_act": [1.40, 0.53, 0.14, 0.16],
    "prot":   [101.750, 3.581, 0.053, 0.022],
    "sp":     [5.8, 146.8, 1601.7, 6364.3],
    "sd_sp":  [1.7, 19.2, 527.8, 2305.6],
})

df["sp_tinh"] = df["act"] / df["prot"] * 100            # ràng buộc 1
df["fold"] = df["sp"] / df["sp"].iloc[0]                # ràng buộc 2
df["yield_pct"] = df["act"] / df["act"].iloc[0] * 100   # ràng buộc 3
df["so_buoc_truoc"] = df["act"] / df["act"].shift() * 100
df["protein_loai"] = (1 - df["prot"] / df["prot"].iloc[0]) * 100

rsd = df["sd_sp"] / df["sp"]                            # lan truyền sai số cho fold
df["sd_fold"] = df["fold"] * np.sqrt(rsd**2 + rsd.iloc[0]**2)

print("lệch lớn nhất của ràng buộc 1: {:.1%}".format(
    ((df["sp_tinh"] - df["sp"]).abs() / df["sp"]).max()))
if (df["act"].diff() > 0).any():
    print("cảnh báo: tổng hoạt độ tăng ở bước",
          ", ".join(df.loc[df["act"].diff() > 0, "buoc"]))
```

```text
lệch lớn nhất của ràng buộc 1: 0.5%
cảnh báo: tổng hoạt độ tăng ở bước RP-HPLC
```

### 4.3. Fold là số dẫn xuất và kế thừa sai số

Bài báo lan truyền sai số cho cột hoạt độ riêng nhưng không làm điều đó cho cột fold. Vì fold là thương của hai đại lượng đo độc lập, độ lệch chuẩn tương đối của nó xấp xỉ $\mathrm{RSD}(\text{fold}) \approx \sqrt{\mathrm{RSD}^2(a_\text{bước}) + \mathrm{RSD}^2(a_\text{thô})}$, với $a$ là hoạt độ riêng.

Ở bước cuối, RSD của hoạt độ riêng là 2305,6 / 6364,3 = 36,2%, của nọc thô là 1,7 / 5,8 = 29,3%. Cộng theo bình phương cho $\sqrt{0{,}362^2 + 0{,}293^2} = 0{,}466$, nhân với fold 1097,3 ra ±511.

**Bảng 5.** Fold kèm khoảng sai số lan truyền

| Bước | RSD hoạt độ riêng | RSD của fold | Fold ± SD |
|---|---|---|---|
| SEC | 13,1% | 32,1% | 25 ± 8 |
| CEX | 33,0% | 44,1% | 276 ± 122 |
| RP-HPLC | 36,2% | 46,6% | 1097 ± 511 |

Khoảng hợp lý của fold cuối vì thế là khoảng 590–1610. Viết "làm giàu khoảng 10³ lần" trung thực hơn "1097 lần", và không làm mất thông tin nào cả. Bốn chữ số có nghĩa trên một đại lượng có RSD gần 50% là một dạng chính xác giả.

### 4.4. Đơn vị chuẩn hoá và một khoảng trống phương pháp

Cột tổng hoạt độ ở đây không phải tổng tuyệt đối của cả mẻ mà là hoạt độ chuẩn hoá về 1 µl nọc ban đầu. Cách trình bày đó miễn nhiễm với pha loãng: so sánh giữa các bước là so sánh tỉ lệ thu hồi, hợp lệ cả khi thể tích thay đổi lớn. Cái giá là người đọc không biết lab đã làm việc với bao nhiêu microgram enzyme thật ở mỗi bước.

Bài báo cũng không nêu phương pháp định lượng protein cho các bước trung gian; chỉ chế phẩm cuối được định lượng bằng amino acid analysis (Langenegger et al., 2018). Với lượng protein 0,02–0,05 µg trên 1 µl nọc tương đương, các phương pháp so màu thông dụng làm việc ở thang microgram (Bradford, 1976) đều ở ranh giới độ nhạy. Nếu các bước được đo bằng những phương pháp khác nhau thì cột fold không đồng nhất về phương pháp, và điều đó nên được ghi rõ bằng một dòng chú thích.

## 5. Điểm bất thường: vì sao hoạt độ ở bước cuối cao hơn bước trước

Tổng hoạt độ đi từ 0,85 ± 0,14 sau CEX lên 1,40 ± 0,16 sau RP-HPLC, tăng 64,7%. Chênh lệch 0,55 so với sai số gộp 0,21 là khoảng 2,6 lần độ lệch chuẩn gộp. Với n = 2 đây không phải một kiểm định thống kê, nhưng đủ lớn để không bỏ qua. Phần Results của bài báo chỉ bình luận về phần hoạt độ mất ở bước CEX, không nhận xét mức hồi lại ở bước sau (Langenegger et al., 2018) — một khoảng trống diễn giải, không phải lỗi dữ liệu.

Về nguyên tắc, một bước tách không thể tạo thêm enzyme. Nên khi cột tổng hoạt độ đi lên, thứ thay đổi phải là điều kiện đo chứ không phải lượng enzyme. Bốn giả thuyết dưới đây đều chưa được kiểm chứng cho enzyme này; chúng được nêu kèm thí nghiệm có thể phân biệt chúng (Bảng 6).

**Bảng 6.** Bốn giả thuyết cho hiện tượng hoạt độ tăng ở bước cuối

| # | Giả thuyết | Cơ chế | Thí nghiệm kiểm chứng | Chi phí |
|---|---|---|---|---|
| 1 | Muối còn sót sau CEX ức chế enzyme trong phép đo | phân đoạn hoạt tính rửa giải ở vùng NaCl cao; RP-HPLC loại sạch muối | đo cùng một phân đoạn CEX trước và sau thẩm tách; dựng đường hoạt độ theo NaCl 0–0,8 M | thấp |
| 2 | Peptide tạp trong phân đoạn CEX cạnh tranh cơ chất | neurotoxin còn lẫn có thể mang PQM/iPQM thật và tranh cơ chất với peptide FRET | thêm peptide tạp tinh khiết vào enzyme sạch ở nồng độ tương đương, xem tín hiệu có giảm không | trung bình |
| 3 | Phép đo điểm cuối không tuyến tính | ủ 30–120 phút không cố định; phân đoạn mạnh tiến gần mức cắt hoàn toàn | đo lại bằng tốc độ ban đầu, đọc động học thay vì điểm cuối | thấp |
| 4 | Biến thiên giữa hai mẻ và cách gộp phân đoạn | n = 2, SD là SD của hai giá trị | tăng n, báo cáo từng mẻ riêng thay vì trung bình | cao |

Giả thuyết 1 là khả dĩ nhất. Gradient rửa giải của bước CEX chạy tới 0,65 M NaCl, trong khi phép thử ion của bài báo dùng các muối acetate ở 0,2 M và kết luận rằng cation hoá trị một không ảnh hưởng đáng kể (Langenegger et al., 2018). Kết luận đó không bao phủ lực ion gấp hơn ba lần. Ảnh hưởng của lực ion lên hoạt độ protease là một biến đã được khảo sát từ lâu với trypsin (Béchet et al., 1968), nên câu hỏi không hề xa lạ; điều còn thiếu là một phép đo cho chính enzyme này, và đó cũng là thí nghiệm rẻ nhất trong bốn.

Giả thuyết 2 dựa vào một quan sát khác trong cùng bài báo: các peptide tạp bị loại ở bước pha đảo chính là những neurotoxin thật của nọc, được định danh bằng khối phổ (Langenegger et al., 2018). Nếu chúng mang PQM hoặc iPQM thật thì chúng cạnh tranh cơ chất với peptide FRET, làm tín hiệu thấp đi mà không làm giảm lượng enzyme.

Giả thuyết 3 có một hệ quả dễ hình dung. Hình 5 mô phỏng hai phân đoạn chỉ khác nhau ở lượng enzyme, tỉ lệ thật là 4 lần: đọc ở 30 phút, tỉ lệ đo được còn 3,3 lần; đọc ở 120 phút, chỉ còn 2,1 lần. Phân đoạn càng mạnh càng bị đánh giá thấp, và hai bước ủ khác thời gian thì không so sánh trực tiếp được với nhau.

![Sơ đồ mô phỏng quan hệ giữa phần trăm cơ chất bị cắt và thời gian ủ](/vault-assets/bv-03-tinh-sach-protease-tu-noc-nhen-2-4fbb9c96.webp)

**Hình 5.** Sơ đồ mô phỏng quan hệ giữa phần trăm cơ chất bị cắt và thời gian ủ. Đây là minh hoạ nguyên lý theo động học bậc nhất giả định, không phải dữ liệu đo.

Một giả thuyết thứ năm nên loại trừ tường minh: tái gấp cuộn sau RP-HPLC. Acetonitrile và TFA làm mất cấu trúc bậc ba, và nếu enzyme gấp lại đúng sau khi dung môi bay hơi thì hoạt độ có thể hồi phục một phần. Nhưng cơ chế đó không thể đưa hoạt độ vượt mức của chính nó, nên nó chỉ giải thích được mức tăng nếu hoạt độ ở bước CEX đã bị đo thấp vì một trong ba lý do trên. Nói cách khác, giả thuyết tái gấp cuộn phụ thuộc vào các giả thuyết khác chứ không thay thế được chúng.

Bài học tổng quát: khi tổng hoạt độ tăng sau một bước tách, ba nghi vấn chuẩn là một chất ức chế vừa bị loại, một chất cạnh tranh vừa bị loại, hoặc phép đo không tuyến tính. Đó là tín hiệu chẩn đoán có ích, và một dòng giải thích trong phần kết quả có giá trị hơn một bảng số trơn tru.

Cũng cần đọc đúng cột hoạt độ riêng ở bước CEX: nó tăng từ 146,8 lên 1601,7, tức gấp gần 11 lần so với bước SEC. Cái giảm ở bước đó là tổng hoạt độ, không phải hoạt độ riêng; hai cột này đi ngược chiều nhau là chuyện bình thường ở một bước làm giàu mạnh.

## 6. Dừng khi nào: tiêu chí enzyme đã đồng nhất

Câu trả lời "một băng là xong" không đủ; một danh mục có thứ bậc thì dùng được hơn.

Tiêu chí thứ nhất là hoạt độ riêng bão hoà: khi thêm một bước tách mà hoạt độ riêng không tăng đáng kể nữa, nhiều khả năng đã hết tạp chất protein. Trong ca này hoạt độ riêng còn tăng 3,97 lần từ CEX sang RP-HPLC, nên tiêu chí này chưa đạt và bằng chứng đồng nhất phải đến từ nơi khác.

Tiêu chí thứ hai là một băng trên SDS-PAGE nhuộm bạc. Nhuộm bạc nhạy tới vùng nanogram thấp, nhạy hơn Coomassie đáng kể, nhưng đáp ứng định lượng kém và phụ thuộc vào từng protein (Rabilloud, 2012). Nó cũng không tách được tạp chất đồng khối lượng, peptide nhỏ có thể chạy ra khỏi gel, và glycoprotein cho băng nhoè. Enzyme ở đây cho một băng hơi dưới 30 kDa trên gel gradient 8–25% nhuộm bạc (Langenegger et al., 2018).

Tiêu chí thứ ba là khối lượng nguyên vẹn đo bằng MALDI-TOF-MS: 28 kDa, khớp vị trí băng trên gel, và không thấy pic tạp với nhiều loại matrix khác nhau (Langenegger et al., 2018). Đây là bằng chứng trực giao với điện di vì nó đọc khối lượng phân tử thật chứ không đọc độ linh động trong gel (→ [MALDI-TOF MS trong nhận dạng protein](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)).

Tiêu chí thứ tư là định danh và cấu trúc bằng LC-MS/MS. Chế phẩm sau khử và alkyl hoá cho thấy enzyme là heterodimer: một chuỗi nhẹ khối lượng đơn đồng vị 1621,935 Da với đầu C amid hoá, nối với chuỗi nặng bằng một cầu disulfide, độ phủ trình tự đạt 100% trong vùng Ile36–Thr280 (Langenegger et al., 2018). Đây là chỗ chỉ khối phổ làm được: một chế phẩm cho một băng duy nhất trên gel không khử vẫn có thể là hai chuỗi nối với nhau bằng disulfide, đúng như trường hợp này (→ [LC-MS/MS](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/)).

Tiêu chí thứ năm là nhất quán chức năng: enzyme tinh sạch cắt đúng sau Arg trong PQM của các peptide mô phỏng và cắt được cả iPQM, nghĩa là hoạt tính đi theo protein chứ không đi theo tạp chất.

**Bảng 7.** Tiêu chí đồng nhất, phương pháp tương ứng và điểm mù của từng phương pháp

| Tiêu chí | Phương pháp | Không phát hiện được |
|---|---|---|
| Hoạt độ riêng bão hoà | bảng tinh sạch | tạp chất không mang hoạt tính nhưng chiếm ít khối lượng |
| Đồng nhất về khối lượng biểu kiến | SDS-PAGE nhuộm bạc | tạp chất đồng khối lượng; peptide nhỏ chạy khỏi gel |
| Đồng nhất về khối lượng thật | MALDI-TOF-MS | đồng phân và biến thể chỉ khác vài dalton khi độ phân giải thấp |
| Đồng nhất về trình tự | LC-MS/MS | protein chưa có trong cơ sở dữ liệu trình tự |
| Nhất quán chức năng | assay đặc hiệu | enzyme khác có cùng đặc hiệu cắt |

Khung tổng quát cho người đọc: đồng nhất về khối lượng (gel, MS), về điện tích (đẳng điện, 2D-PAGE), về trình tự (LC-MS/MS) và về chức năng (hoạt độ riêng, đặc hiệu cơ chất). Một chế phẩm được gọi là sạch nên đạt ít nhất hai trong bốn, bằng các phương pháp trực giao — chính là cách kiểm soát độ tinh khiết protein ở quy mô công nghiệp (Song et al., 2025) (→ [2D-PAGE và IEF](/blog/dien-di-hai-chieu-2d-page/)). Hai bằng chứng cùng loại không cộng lại thành kết luận mạnh hơn: hai lần chạy SDS-PAGE vẫn chỉ là một loại bằng chứng.

## 7. Danh mục kiểm tra cho bảng tinh sạch của chính bạn

Mười câu hỏi nên trả lời được trước khi công bố một bảng tinh sạch:

1. Assay có dùng cơ chất mô phỏng phản ứng thật không?
2. Có đối chứng âm và đối chứng dương không?
3. Hoạt độ đo bằng tốc độ ban đầu hay điểm cuối — đã ghi rõ chưa?
4. Đã kiểm tra vùng tuyến tính theo nồng độ enzyme và theo thời gian chưa?
5. Protein được định lượng bằng phương pháp nào, có thống nhất cho mọi bước không?
6. n bằng bao nhiêu, và SD trong bảng là SD của cái gì?
7. Bảng có cột yield không?
8. Cột fold có kèm khoảng sai số không?
9. Ba ràng buộc nội tại có khớp khi chia thử không?
10. Chỗ nào hoạt độ tăng bất thường — đã giải thích chưa?

Ba lỗi hay gặp khi đọc bảng: coi fold là thước đo chất lượng duy nhất; coi một băng SDS-PAGE là bằng chứng đủ; và so sánh tổng hoạt độ giữa các bước khi phép đo chưa được chứng minh là tuyến tính.

Đặt ca này cạnh một ca ngược lại thì rõ hơn. L-methioninase từ *Trichoderma harzianum* được tinh sạch chỉ bằng một cột Sephadex G-200, đạt độ sạch 6,6 lần với hoạt độ riêng 71,3 U/mg và thu hồi 48,2% (Ashkan et al., 2023). Fold một chữ số không có nghĩa là quy trình kém: enzyme đó được nấm tiết ra môi trường nuôi cấy, nền tạp ít hơn nhiều, nên quãng đường từ nguyên liệu thô tới chế phẩm sạch ngắn hơn hẳn (→ [L-methioninase từ Trichoderma harzianum](/blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/)). So fold giữa hai ca khác nguyên liệu là so hai quãng đường khác nhau; so yield thì có ý nghĩa hơn, vì nó đo phần enzyme giữ lại được.

Hướng mở: enzyme trong ca này được đề xuất làm công cụ sản xuất peptide độc tố tái tổ hợp (Langenegger et al., 2018). Đi theo hướng đó thì bảng tinh sạch sẽ có hình dạng khác hẳn: ít bước hơn, fold thấp hơn vì nguyên liệu đã giàu enzyme đích ngay từ đầu, và vấn đề chuyển sang loại protein bám không đặc hiệu.

## 8. Kết luận

Bốn câu hỏi, bốn câu trả lời ngắn. Đo cái gì: một cơ chất mô phỏng phản ứng sinh lý, cộng đối chứng hai đầu, cộng hồ sơ chất ức chế — và ghi rõ đó là tốc độ ban đầu hay điểm cuối. Tách theo thứ tự nào: theo các tính chất trực giao, đặt bước khắc nghiệt nhất ở cuối. Mỗi bước mua gì: đọc cả bốn cột cùng lúc, vì fold tăng chủ yếu do mẫu số protein giảm. Dừng khi nào: khi ít nhất hai phương pháp trực giao cùng nói chế phẩm đồng nhất.

Bảng tinh sạch là một lập luận, không phải một bảng điểm. Chỗ bất thường trong bảng — một cột hoạt độ đi lên khi lẽ ra phải đi xuống — thường mang nhiều thông tin hơn những chỗ đẹp. Trước khi báo cáo bảng của bạn, hãy chạy ba phép chia kiểm tra, thêm cột yield, và viết một câu giải thích cho mọi chỗ bất thường.

## Câu hỏi thường gặp

**Fold purification và yield khác nhau thế nào?** Fold đo độ sạch: hoạt độ riêng ở bước đang xét chia cho hoạt độ riêng của nguyên liệu thô. Yield đo phần enzyme còn giữ lại: tổng hoạt độ ở bước đang xét chia cho tổng hoạt độ ban đầu. Một quy trình tốt cần cả hai: fold cao đi kèm yield 2% nghĩa là đã mất gần hết enzyme.

**Một băng trên SDS-PAGE có đủ để nói enzyme đã sạch không?** Không. Nhuộm bạc nhạy tới vùng nanogram thấp (Rabilloud, 2012) nên một băng là bằng chứng đáng kể, nhưng nó không loại được tạp chất đồng khối lượng. Cần thêm ít nhất một phương pháp trực giao, thường là khối phổ.

**Vì sao RP-HPLC không được đặt ở bước đầu?** Vì pha động TFA/acetonitrile khắc nghiệt nhất với cấu trúc bậc ba. Đặt nó ở cuối còn có lợi thế kỹ thuật: sản phẩm nằm trong dung môi dễ bay hơi, sạch muối, đưa thẳng sang khối phổ được.

**Tổng hoạt độ tăng sau một bước tinh sạch thì có phải tính sai không?** Không nhất thiết. Ba nguyên nhân thường gặp là một chất ức chế vừa bị loại, một cơ chất cạnh tranh vừa bị loại, và phép đo không tuyến tính. Cách xử lý đúng là nêu hiện tượng, đưa giả thuyết và chỉ ra thí nghiệm kiểm chứng.

## Tài liệu tham khảo

Al Musaimi, O., Mercado Valenzo, O. M., & Williams, D. R. (2022). Prediction of peptides retention behavior in reversed-phase liquid chromatography based on their hydrophobicity. *Journal of Separation Science, 46*(2), e2200743. https://doi.org/10.1002/jssc.202200743

Ashkan, M. F., Younis, S. A., & Elazab, N. T. (2023). Isolation and characterization of *Trichoderma harzianum* L-methioninase with promising a powerful anticancer. *Saudi Journal of Biological Sciences, 30*(12), 103870. https://doi.org/10.1016/j.sjbs.2023.103870

Béchet, J. J., Chevallier, J., Labouesse, J., Arnould, B., Aldin-Cicarelli, S., & Yon, J. (1968). Influence de la force ionique sur l'activité de la trypsine et de la trypsine acétylée [Ảnh hưởng của lực ion lên hoạt độ của trypsin và trypsin acetyl hoá]. *Biochimica et Biophysica Acta (BBA) – Enzymology, 151*, 165–177. https://doi.org/10.1016/0005-2744(68)90171-x

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Diatchuk, V., Lotan, O., Koshkin, V., Wikstroem, P., & Pick, E. (1997). Inhibition of NADPH oxidase activation by 4-(2-aminoethyl)-benzenesulfonyl fluoride and related compounds. *Journal of Biological Chemistry, 272*(20), 13292–13301. https://doi.org/10.1074/jbc.272.20.13292

Hedstrom, L. (2002). Serine protease mechanism and specificity. *Chemical Reviews, 102*(12), 4501–4524. https://doi.org/10.1021/cr000033x

Kuhn-Nentwig, L., Langenegger, N., Heller, M., Koua, D., & Nentwig, W. (2019). The dual prey-inactivation strategy of spiders — In-depth venomic analysis of *Cupiennius salei*. *Toxins, 11*(3), 167. https://doi.org/10.3390/toxins11030167

Langenegger, N., Koua, D., Schürch, S., Heller, M., Nentwig, W., & Kuhn-Nentwig, L. (2018). Identification of a precursor processing protease from the spider *Cupiennius salei* essential for venom neurotoxin maturation. *Journal of Biological Chemistry, 293*(6), 2079–2090. https://doi.org/10.1074/jbc.M117.810911

Matayoshi, E. D., Wang, G. T., Krafft, G. A., & Erickson, J. (1990). Novel fluorogenic substrates for assaying retroviral proteases by resonance energy transfer. *Science, 247*(4945), 954–958. https://doi.org/10.1126/science.2106161

Neefjes, J., & Dantuma, N. P. (2004). Fluorescent probes for proteolysis: Tools for drug discovery. *Nature Reviews Drug Discovery, 3*(1), 58–69. https://doi.org/10.1038/nrd1282

Rabilloud, T. (2012). Silver staining of 2D electrophoresis gels. *Methods in Molecular Biology, 893*, 61–73. https://doi.org/10.1007/978-1-61779-885-6_5

Rawlings, N. D., Barrett, A. J., Thomas, P. D., Huang, X., Bateman, A., & Finn, R. D. (2018). The MEROPS database of proteolytic enzymes, their substrates and inhibitors in 2017 and a comparison with peptidases in the PANTHER database. *Nucleic Acids Research, 46*(D1), D624–D632. https://doi.org/10.1093/nar/gkx1134

Song, X., Tian, H., Jing, R., Liu, K., Xu, K., Guo, L., & Zhang, G. (2025). Navigating the frontier: Advances in monoclonal antibody purity control. *Protein Expression and Purification, 232*, 106725. https://doi.org/10.1016/j.pep.2025.106725
