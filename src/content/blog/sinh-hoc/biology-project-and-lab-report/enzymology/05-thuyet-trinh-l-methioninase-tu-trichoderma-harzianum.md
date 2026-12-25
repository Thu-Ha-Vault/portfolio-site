---
title: >-
  L-methioninase từ nấm nội sinh: từ bảng tinh sạch đến ứng viên thuốc chống ung
  thư
type: article
tags:
  - article
  - biology
  - enzymology
  - l-methioninase
  - cancer-metabolism
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Thuyết trình
  L-methioninase từ Trichoderma harzianum.md
url: /blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 5
translationUrl: >-
  /en/blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/
translationTitle: >-
  L-methioninase from an endophytic fungus: from purification table to drug
  candidate
description: >-
  L-methioninase chống ung thư: hiệu ứng Hoffman, đơn vị U và katal, assay DTNB,
  định lượng protein và khoảng trống trước thử nghiệm lâm sàng.
isIndex: false
---
L-methioninase (methionine γ-lyase, EC 4.4.1.11) là enzyme phụ thuộc pyridoxal 5′-phosphate, cắt L-methionine thành α-ketobutyrate, ammonia và methanethiol; rút cạn methionine trong máu vì thế là một hướng trị liệu nhắm thẳng vào điểm yếu chuyển hoá của khối u. Một công trình năm 2023 phân lập enzyme này từ nấm nội sinh *Trichoderma harzianum* sống trong hai cây thuốc hoang dại, báo cáo hoạt độ riêng 71,3 U/mg theo đơn vị của chính bài báo, sau 6,6 lần tinh sạch, hiệu suất thu hồi 48,2% và IC₅₀ 5,0 µg/ml trên dòng ung thư vú MCF-7 (Ashkan et al., 2023). Bài tổng quan này dựng lại cơ sở cơ chế của liệu pháp rút cạn methionine, rồi đọc lại bốn phép đo quyết định giá trị của mọi bảng tinh sạch: đơn vị hoạt độ, độ đặc hiệu của assay, dải đo của phép định lượng protein và tiêu chí độ tinh khiết. Người đọc nhắm tới là sinh viên năm cuối và học viên cao học sinh học, công nghệ sinh học, hoá sinh và dược, những người phải tự đọc và phản biện bài báo enzyme học.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Tế bào ung thư phụ thuộc methionine không phải vì không tổng hợp được methionine, mà vì tiêu thụ SAM cho phản ứng chuyển nhóm methyl quá nhanh — hiệu ứng Hoffman.
- Quy ước quốc tế: 1 U = 1 µmol·phút⁻¹ = 16,67 nkat; katal là 1 mol·s⁻¹ (BIPM, 2019). Một định nghĩa "1 mol sản phẩm mỗi phút" sẽ vượt xa lượng cơ chất có trong ống nghiệm.
- Assay DTNB đo nhóm thiol tự do nói chung, không riêng methanethiol; đối chứng nhiệt không loại được nguồn thiol khác.
- Biuret được xây dựng cho protein ở mức mg/ml, nên số đọc ở mức 12–13 µg/ml không đủ tin cậy để làm mẫu số của hoạt độ riêng.
- Tính tới ngày 25/12/2026, ClinicalTrials.gov chỉ có hai thử nghiệm cho methioninase, cả hai ở Pha I/IIa và đều dùng vi khuẩn mang enzyme chứ không phải enzyme tinh sạch.

</div>

## 1. Một enzyme cắt methionine, và câu hỏi 71,3 U/mg

L-methioninase xúc tác phản ứng γ-elimination: một phân tử L-methionine bị tách thành α-ketobutyrate, ammonia và methanethiol, với pyridoxal 5′-phosphate (PLP) làm coenzyme gắn ở trung tâm hoạt động (Ashkan et al., 2023). Enzyme có mặt ở vi khuẩn, nấm, nấm men và một số protozoa, nhưng **không có ở động vật có vú**. Chính khoảng trống đó là nền tảng của ý tưởng trị liệu: đưa vào máu một hoạt tính xúc tác mà cơ thể người không có, để rút cạn một amino acid thiết yếu.

```mermaid
flowchart TB
    A["L-methionine<br/>C₅H₁₁NO₂S"] --> B["L-methioninase<br/>EC 4.4.1.11, cần PLP"]
    B --> C["α-ketobutyrate"]
    B --> D["NH₃"]
    B --> E["Methanethiol<br/>CH₃SH"]
```

**Hình 1.** Phản ứng γ-elimination do L-methioninase xúc tác (Ashkan et al., 2023).

Công trình của Ashkan và cộng sự (2023) đi theo lộ trình quen thuộc của enzyme học ứng dụng: sàng lọc nguồn vi sinh vật, nuôi cấy, kết tủa bằng ammonium sulfate, lọc gel, SDS-PAGE, rồi thử độc tính trên dòng tế bào ung thư.

Giá trị 71,3 U/mg chỉ có nghĩa khi biết U là gì. Trong phần phương pháp, công trình định nghĩa một đơn vị là lượng enzyme giải phóng **1 mol** methanethiol mỗi phút. Hỗn hợp phản ứng là 1 ml chứa L-methionine 20 mM, tức 2 × 10⁻⁵ mol cơ chất. Một đơn vị enzyme theo định nghĩa như vậy sẽ dùng hết toàn bộ cơ chất trong ống nghiệm sau 1,2 phần nghìn giây. Đọc theo mặt chữ, 71,3 U/mg là 71,3 mol sản phẩm mỗi phút trên mỗi miligam protein, nhiều hơn lượng cơ chất trong ống khoảng ba triệu lần.

Gần như chắc chắn đây là chỗ thiếu một chữ "µ". Nhưng chữ bị thiếu ấy không phải tiểu tiết trình bày: nó quyết định bảng số liệu có so sánh được với công trình khác hay không. Bài này vì thế có hai lớp: khoa học nền về cơ chế chọn lọc của việc rút methionine, và phản biện phương pháp về bốn phép đo mà mọi bảng tinh sạch đều dựa vào. Luận điểm xuyên suốt: phần sàng lọc nguồn nấm nội sinh là đóng góp thật và lặp lại được, còn phần định lượng thì chưa đủ để xếp hạng enzyme này cạnh các L-methioninase khác.

## 2. Vì sao rút methionine lại có tính chọn lọc: hiệu ứng Hoffman

Câu giải thích hay gặp nhất là "methionine là amino acid thiết yếu, tế bào ung thư cần nhiều methionine để tăng sinh". Câu đó đúng nhưng không giải thích được tính chọn lọc: methionine thiết yếu với *mọi* tế bào động vật, nên nếu đó là toàn bộ cơ chế thì rút methionine sẽ giết cả tế bào thường.

Cơ chế thật nằm ở chỗ khác. Nhiều dòng tế bào ung thư và khối u nguyên phát ở người có **nhu cầu tuyệt đối với methionine ngoại sinh**, trong khi tế bào thường tương đối chịu được hạn chế methionine (Cellarier et al., 2003). Điểm mấu chốt: tế bào ung thư phụ thuộc methionine **vẫn tổng hợp được** methionine nội sinh từ homocysteine, nhưng vẫn ngừng tăng sinh khi nguồn bên ngoài bị cắt. Dưới hạn chế methionine, chúng có S-adenosylmethionine (SAM) thấp, S-adenosylhomocysteine (SAH) cao và tỷ số SAM/SAH tụt, còn tế bào thường trong cùng điều kiện giữ được SAM ở mức bình thường (Hoffman, Stern, et al., 2019).

Nguyên nhân được quy cho **tốc độ transmethylation tổng thể tăng cao**: tế bào ung thư tiêu thụ SAM cho các phản ứng chuyển nhóm methyl nhanh hơn khả năng tái tạo, nên dù dòng tổng hợp vẫn chạy, bể SAM vẫn cạn. Hiện tượng này được gọi là **methionine addiction** hay **hiệu ứng Hoffman**, đặt song song với hiệu ứng Warburg về glucose (Hoffman, Stern, et al., 2019; Abo Qoura et al., 2024).

Để thấy enzyme cắt vào đâu, cần nhìn cả chu trình. Methionine được hoạt hoá thành SAM; SAM nhường nhóm methyl cho DNA, RNA, protein và nhiều cơ chất nhỏ, thành SAH; SAH thuỷ phân thành homocysteine; homocysteine hoặc được tái methyl hoá trở lại thành methionine (cần vitamin B12 và folate), hoặc đi theo nhánh transsulfuration sang cystathionine rồi cysteine (Sanderson et al., 2019).

```mermaid
flowchart TB
    M["Methionine"] --> S["SAM"]
    S -->|"nhường nhóm methyl"| H["SAH"]
    H --> C["Homocysteine"]
    C -->|"tái methyl hoá<br/>(B12, folate)"| M
    C -->|"transsulfuration"| Y["Cystathionine → cysteine"]
    L["L-methioninase<br/>cắt methionine ngoại sinh"] -.->|"rút nguồn vào"| M
```

**Hình 2.** Chu trình methionine – SAM – SAH – homocysteine và vị trí L-methioninase cắt vào (theo Sanderson et al., 2019).

Nhìn theo sơ đồ này, L-methioninase không ức chế enzyme nào trong chu trình. Nó làm việc thô hơn: phá huỷ cơ chất đầu vào ngay trong huyết tương. Tế bào thường bù lại bằng tái methyl hoá từ homocysteine; tế bào phụ thuộc methionine thì không bù kịp.

## 3. Từ tỷ số SAM/SAH tới dừng chu kỳ tế bào

Giữa "SAM thấp" và "tế bào chết" còn vài bước, và đây là chỗ các bản tóm tắt hay nhảy cóc.

**Bước thứ nhất là epigenetic.** SAM là chất cho nhóm methyl của mọi methyltransferase histone, nên bể SAM cạn sẽ chạm trực tiếp vào chương trình biểu hiện gene. Dưới hạn chế methionine tạo bởi recombinant methioninase (rMETase), mức H3K4me3 và H3K9me3 giảm mạnh ở dòng ung thư phổi và đại tràng, nhưng gần như không đổi ở nguyên bào sợi người bình thường; nguyên bào sợi bình thường cũng chịu rMETase tốt hơn khoảng mười lần (Yamamoto et al., 2020). Đây là mảnh ghép giải thích vì sao độc tính có tính chọn lọc ở mức phân tử chứ không chỉ ở mức tốc độ tăng sinh.

**Bước thứ hai là chu kỳ tế bào.** Khi thay methionine trong môi trường bằng tiền chất trực tiếp của nó là homocysteine, nguyên bào sợi người chuyển dạng bởi SV40 ngừng tăng sinh theo kiểu đảo ngược được, và flow cytometry cho thấy tế bào dồn ở pha S và G2 (Hoffman & Jacobsen, 1980). Đây là nguồn sơ cấp cho phát biểu thường gặp rằng tế bào ung thư thiếu methionine dừng ở cuối pha S–G2; phần apoptosis trong các mô tả về sau đến từ nghiên cứu khác, không nằm trong quan sát năm 1980.

**Bước thứ ba là in vivo và ở người.** Chế độ ăn hạn chế methionine làm thay đổi đáp ứng với hoá trị và xạ trị trên mô hình chuột, và thay đổi được chuyển hoá một carbon đo được ở người tình nguyện (Gao et al., 2019). Đó là mức bằng chứng cao nhất hiện có cho nguyên lý.

Hạn chế methionine toàn thân cũng không vô hại. Chuột C57BL/6 ăn chế độ thiếu methionine và choline rụng lông sau 14 ngày, và lông chỉ mọc lại khi bổ sung methionine, không mọc lại khi bổ sung homocysteine (Kubota et al., 2024). Nang lông, giống khối u, phụ thuộc vào tốc độ tăng sinh cao; "chọn lọc" vì thế không đồng nghĩa với "vô hại với mọi mô".

**Bảng 1.** Bậc thang bằng chứng cho liệu pháp hạn chế methionine

| Mức bằng chứng | Quan sát chính | Nguồn |
|---|---|---|
| Tế bào, cơ chế | SAM thấp, SAH cao, tỷ số SAM/SAH tụt ở tế bào phụ thuộc methionine | Hoffman, Stern, et al. (2019) |
| Tế bào, epigenetic | H3K4me3 và H3K9me3 mất ổn định ở tế bào ung thư, ổn định ở tế bào thường | Yamamoto et al. (2020) |
| Tế bào, chu kỳ | Dừng ở pha S và G2, đảo ngược được | Hoffman & Jacobsen (1980) |
| Động vật | Chế độ ăn methionine làm thay đổi đáp ứng điều trị | Gao et al. (2019) |
| Động vật, tác dụng không mong muốn | Rụng lông sau 14 ngày ở chuột C57BL/6 | Kubota et al. (2024) |
| Người | Thay đổi chuyển hoá một carbon ở người tình nguyện; báo cáo ca lẻ; hai thử nghiệm Pha I/IIa đang tuyển, chưa có kết quả công bố | Gao et al. (2019); Han et al. (2020); ClinicalTrials.gov (2026) |

## 4. Nấm nội sinh như một nguồn enzyme: phần mạnh nhất của công trình

Phần sàng lọc của Ashkan và cộng sự (2023) được thiết kế tốt và đáng học.

Nấm nội sinh (endophytic fungi) sống trong mô thực vật khoẻ mạnh mà không gây bệnh, và là nguồn hợp chất sinh học đa dạng. Để chắc rằng chủng thu được là nội sinh thật chứ không phải nấm bám bề mặt, nhóm tác giả khử trùng bề mặt nhiều bước: rửa 10 phút, cắt đoạn 1 cm, ngâm ethanol 75% một phút, natri hypochlorite 5% ba phút, ethanol 75% 30 giây, rồi tráng nước cất vô trùng. Mẫu lá và cành của hai cây thuốc *Astragalus annularis* và *Calotropis procera* cho **78 chủng nấm nội sinh thuộc 11 loài và 8 chi**, *Aspergillus* và *Trichoderma* chiếm ưu thế.

Bước sàng lọc định tính dùng môi trường lấy methionine làm nguồn nitơ, cộng phenol đỏ 0,07% làm chỉ thị pH: ammonia sinh ra từ phản ứng làm kiềm hoá môi trường, tạo quầng hồng quanh khuẩn lạc. Đây là một assay rẻ, nhanh và đúng nguyên lý. Giới hạn của nó cũng cần nói rõ: màu hồng báo **có ammonia**, không riêng cho L-methioninase. Mọi hoạt tính deaminase tác động lên methionine đều cho kết quả tương tự, nên bước định lượng phía sau mới là bước phân định. Logic này giống hệt các đĩa sàng lọc vi sinh vật sinh lipase hay protease: quầng chỉ thị nói cho bạn biết nên đo chủng nào tiếp theo, không nói chủng đó sinh bao nhiêu enzyme (→ [lipase từ *Pseudomonas brenneri*](/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/)).

Chín chủng *T. harzianum* được đưa vào vòng định lượng. Hai chủng số 4 và 8, có quầng hồng đậm nhất và sinh khối cao nhất, được chọn để tinh sạch; cả hai được định danh bằng cặp mồi ITS1/ITS4 và nộp GenBank với mã MZ675363 và MZ675362 (Ashkan et al., 2023). Vùng ITS của rDNA chính là mã vạch DNA chuẩn cho nấm (Schoch et al., 2012), nên đây là lựa chọn đúng.

Enzyme tinh sạch cũng được đặc tính hoá tương đối đầy đủ: hoạt tính trong khoảng pH 5–9 với cực đại ở pH 8 (chế phẩm thô: pH 8,5); bền trong khoảng pH 6,0–9,0 sau 24 giờ ủ; nhiệt độ tối ưu 35 °C (chế phẩm thô: 40 °C); giữ khoảng 80% hoạt tính trong 120 phút ở dưới 40 °C và mất hoàn toàn sau một giờ ở 70 °C. Với EDTA 1 mM, hoạt tính còn 95%, phù hợp với một enzyme không cần ion kim loại.

## 5. Phép đo thứ nhất: đơn vị hoạt độ, U và katal

Phần sàng lọc trả lời câu hỏi "lấy enzyme ở đâu". Bốn mục tiếp theo hỏi câu khác: những con số mô tả enzyme đó đáng tin tới mức nào. Bắt đầu bằng đơn vị, chỗ dễ sai nhất và cũng dễ kiểm nhất.

Quy ước quốc tế rất rõ. Nghị quyết 12 của Hội nghị toàn thể về Cân đo lần thứ 21 năm 1999 ghi nhận rằng "unit", ký hiệu U, là một đơn vị ngoài SI **bằng 1 µmol·phút⁻¹**, đã dùng rộng rãi trong y học và hoá sinh từ năm 1964, rồi chấp nhận tên riêng **katal** (ký hiệu kat) cho đơn vị SI mol·s⁻¹ dùng để biểu thị hoạt độ xúc tác (BIPM, 2019). Từ đó suy ra quy đổi dùng được ngay:

$$1\ \text{U} = 1\ \frac{\mu\text{mol}}{\text{phút}} = \frac{10^{-6}}{60}\ \frac{\text{mol}}{\text{s}} = 16{,}67\ \text{nkat}$$

Đây là cùng một quy ước bạn dùng khi tính hoạt độ lipase bằng p-nitrophenyl palmitate, nơi một unit là lượng enzyme giải phóng 1 µmol p-nitrophenol mỗi phút ở điều kiện assay đã định (→ [hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/)). Quy ước chỉ có ích khi được ghi đủ: cùng với con số, phải có cơ chất, nhiệt độ và pH của phép đo.

Trong công trình năm 2023, một đơn vị được định nghĩa là lượng enzyme giải phóng 1 mol methanethiol mỗi phút, lệch quy ước 10⁶ lần. Ở phần mô tả phép đo ammonia bằng thuốc thử Nessler, đơn vị lại là lượng enzyme giải phóng **một mol ammonia mỗi giờ**: hai định nghĩa trong cùng một bài báo, lệch nhau cả về bậc độ lớn lẫn mẫu số thời gian, và bảng kết quả không ghi con số U thuộc phép đo nào.

Vấn đề không nằm ở một chữ bị thiếu. Nó nằm ở chỗ **đại lượng nào còn đọc được và đại lượng nào thì không**:

- **Độ sạch (fold)** và **hiệu suất thu hồi (%)** là tỷ số giữa hai số cùng đơn vị, nên nếu một đơn vị, dù sai, được dùng nhất quán ở mọi bước thì tỷ số không đổi. Hai cột này vẫn đọc được.
- **Hoạt độ tuyệt đối** và **hoạt độ riêng** thì không: 71,3 U/mg chỉ có nghĩa khi biết U là µmol/phút hay mol/giờ.

Giả định hợp lý nhất là U ở đây vẫn mang nghĩa µmol/phút. Bảng 2 quy đổi theo giả định đó.

**Bảng 2.** Bảng tinh sạch của Ashkan et al. (2023), tính lại và quy đổi sang katal (giả định 1 U = 1 µmol·phút⁻¹)

| Bước | Chủng | Tổng hoạt độ (U) | Hoạt độ riêng (U/mg → µkat/mg) | Độ sạch (công bố → tính lại) | Thu hồi (công bố → tính lại) |
|---|---|---|---|---|---|
| Enzyme thô | 4 | 3233 | 10,1 → 0,168 | 1 → 1,00 | 100% → 100% |
| Ammonium sulfate 70% | 4 | 3100 | 13,5 → 0,225 | 1,33 → 1,34 | 95,8% → 95,9% |
| Sephadex G-200 | 4 | 1551 | 70,6 → 1,177 | 6,9 → 6,99 | 47,9% → 48,0% |
| Enzyme thô | 8 | 3303 | 10,78 → 0,180 | 1 → 1,00 | 100% → 100% |
| Ammonium sulfate 70% | 8 | 3163 | 14,1 → 0,235 | 1,30 → 1,31 | 95,7% → 95,8% |
| Sephadex G-200 | 8 | 1594 | 71,3 → 1,188 | 6,6 → 6,61 | 48,2% → 48,3% |

*Cột µkat/mg chỉ đúng nếu 1 U = 1 µmol·phút⁻¹; bài báo gốc định nghĩa U khác, xem đoạn trên.*

Các giá trị tính lại khớp với giá trị công bố trong sai số làm tròn; chênh lệch duy nhất đáng ghi là độ sạch của chủng 4, 70,6 ÷ 10,1 = 6,99 chứ không phải 6,9. Đoạn code dưới đây tái lập toàn bộ bảng:

```python
import pandas as pd

pur = pd.DataFrame({
    "step": ["Enzyme thô", "Ammonium sulfate 70%", "Sephadex G-200"],
    "U_4": [3233, 3100, 1551], "U_8": [3303, 3163, 1594],
    "sp_4": [10.1, 13.5, 70.6], "sp_8": [10.78, 14.1, 71.3],
})
for s in ("4", "8"):
    pur[f"fold_{s}"] = (pur[f"sp_{s}"] / pur[f"sp_{s}"].iloc[0]).round(2)
    pur[f"yield_{s}"] = (100 * pur[f"U_{s}"] / pur[f"U_{s}"].iloc[0]).round(1)
    pur[f"protein_mg_{s}"] = (pur[f"U_{s}"] / pur[f"sp_{s}"]).round(1)   # tổng protein suy ra
    pur[f"ukat_mg_{s}"] = (pur[f"sp_{s}"] * 1e-6 / 60 * 1e6).round(3)    # giả định U = µmol/phút
print(pur.to_string(index=False))
```

![Hoạt độ riêng (cột, trục trái) và hiệu suất thu hồi luỹ kế (đường, trục phải) qua hai bước tinh sạch, dựng từ Bảng 4 của Ashkan et al](/vault-assets/bv-05-thuyet-trinh-l-methioninase-tu-tricho-1-7b3f6726.webp)

**Hình 3.** Hoạt độ riêng (cột, trục trái) và hiệu suất thu hồi luỹ kế (đường, trục phải) qua hai bước tinh sạch, dựng từ Bảng 4 của Ashkan et al. (2023).

Hình 3 cho thấy một dạng rất quen thuộc của tinh sạch hai bước: kết tủa bằng ammonium sulfate giữ gần như toàn bộ hoạt tính nhưng làm sạch rất ít, vì nó tách protein theo độ hoà tan trong dung dịch muối nồng độ cao (→ [tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/)); bước lọc gel mới nâng hoạt độ riêng lên năm lần, đổi lại mất một nửa tổng hoạt tính.

<div class="callout callout-warning">
<p class="callout-title">Ba phép thử nhanh cho bất kỳ bảng tinh sạch nào</p>

- Chia hoạt độ riêng ở mỗi bước cho hoạt độ riêng của enzyme thô: kết quả có bằng cột độ sạch không?
- Chia tổng hoạt độ cho hoạt độ riêng: lượng protein suy ra có khớp với lượng protein đo được, và có nhỏ hơn sinh khối không?
- Đọc định nghĩa đơn vị, rồi nhân nó với lượng cơ chất có thật trong ống nghiệm: phản ứng có chạy nổi trong thời gian ủ không?

</div>

## 6. Phép đo thứ hai: assay DTNB đo cái gì

Hoạt độ trong công trình được đo theo phương pháp của Laakso và Nurmikko (1976): methanethiol sinh ra phản ứng với 5,5′-dithio-bis-2-nitrobenzoic acid (DTNB) tạo thio-nitrobenzoate màu vàng, đọc ở 420 nm, với đường chuẩn dựng bằng sodium methanethiolate.

Nguyên lý đến từ Ellman (1959), và tên bài báo gốc nói đúng phạm vi của nó: DTNB đo **nhóm sulfhydryl**, tức mọi thiol tự do trong hỗn hợp. Laakso và Nurmikko (1976) gọi phương pháp của họ là assay cho **hoạt tính demethiolating**, tức đo thiol sinh ra rồi suy ra hoạt tính, không định danh methanethiol.

```mermaid
flowchart TB
    A["Methanethiol từ<br/>L-methioninase"] --> D["DTNB"]
    B["H₂S từ hoạt tính<br/>desulfhydrase"] --> D
    C["Thiol nền: cysteine,<br/>glutathione trong dịch thô"] --> D
    D --> E["TNB²⁻ vàng, đo ở 412–420 nm"]
```

**Hình 4.** Ba nguồn thiol khác nhau cho cùng một tín hiệu màu.

Trong chế phẩm enzyme thô từ dịch nuôi cấy nấm, ít nhất ba nguồn thiol cùng tồn tại: methanethiol từ phản ứng đích; hydrogen sulfide từ hoạt tính desulfhydrase trên cysteine; và thiol tự do sẵn có trong dịch nuôi cấy. Đối chứng mà công trình dùng là dịch enzyme đã bất hoạt nhiệt ở 95 °C trong 30 phút. Đối chứng này loại được phản ứng hoá học tự phát giữa các thành phần của hỗn hợp với DTNB và loại được tín hiệu nền của ống nghiệm. Nó **không** loại được khả năng một enzyme khác, cũng kém bền nhiệt, cũng sinh thiol từ một cơ chất khác trong chế phẩm thô.

Ba đối chứng bổ sung sẽ khép kín lập luận: một ống **không cơ chất** (enzyme, đệm, DTNB) để đo nền thiol của chính chế phẩm; một ống dùng **L-cysteine thay cho methionine** để ước lượng đóng góp của hoạt tính desulfhydrase; và một phép xác nhận sản phẩm độc lập, chẳng hạn đo α-ketobutyrate bằng MBTH hoặc đo ammonia bằng thuốc thử Nessler. Công trình có mô tả cả hai phép đo thay thế này, nhưng không trình bày số liệu đối chiếu giữa chúng.

Hoá học của assay còn chạm vào một thí nghiệm khác. Khi khảo sát chất ức chế, enzyme được ủ với 2-mercaptoethanol 1 mM và cysteine 1 mM rồi đo lại bằng chính assay chuẩn; hoạt tính còn lại 56% và 57% được đọc thành bằng chứng enzyme cần liên kết disulfide. Nhưng hỗn hợp assay chuẩn chỉ chứa DTNB 0,25 mM, còn hai chất vừa thêm đều là thiol tự do ở nồng độ gấp bốn lần thuốc thử: chúng phản ứng với DTNB trước khi enzyme kịp làm gì. Số đọc ở 420 nm khi đó không còn phản ánh riêng hoạt tính enzyme, nên kết luận về liên kết disulfide cần một phép đo không lấy thiol làm chất chỉ thị.

## 7. Phép đo thứ ba: định lượng protein bằng Biuret ở mức microgram

Hoạt độ riêng là một phân số. Mục 5 bàn về tử số; mục này bàn về mẫu số.

Nồng độ protein trong công trình được đo bằng thuốc thử Biuret, đọc ở 540 nm, với đường chuẩn albumin huyết thanh bò. Phản ứng Biuret dựa trên phức của liên kết peptide với Cu²⁺ trong môi trường kiềm, cùng họ với các phản ứng màu quen thuộc khi định tính protein (→ [định tính amino acid và protein](/blog/phan-tich-dinh-tinh-amino-acid-va-protein/)). Công bố gốc của Gornall, Bardawill và David (1949) xây dựng phương pháp cho **protein huyết thanh**, tức ở mức miligam trên mililit. Đó là dải mà phản ứng cho tín hiệu tuyến tính.

Số liệu công bố: protein của chế phẩm tinh sạch là 12,23 µg/ml ở chủng 4 và 12,13 µg/ml ở chủng 8, còn chế phẩm thô là 13,36 và 12,75 µg/ml. Hai nhận xét.

**Thứ nhất, mức µg/ml nằm dưới dải làm việc của Biuret khoảng hai đến ba bậc độ lớn.** Ở nồng độ đó, độ hấp thụ gần như không tách khỏi nền và sai số tương đối rất lớn. Hai phương pháp phù hợp đã có từ lâu: Bradford (1976), dựa trên liên kết protein với Coomassie Brilliant Blue G-250 và thiết kế đúng cho lượng protein cỡ microgram; và BCA của Smith et al. (1985), nhạy tương đương, ít bị nhiễu bởi chất tẩy rửa hơn. Phần phương pháp còn dẫn đường chuẩn albumin theo Smith et al. (1985) trong khi phép đo lại là Biuret. Hai hoá học khác hẳn nhau, hai dải đo cũng vậy.

**Thứ hai, con số protein đó không khớp với chính cột hoạt độ riêng trong cùng bài báo.** Hoạt độ riêng bằng hoạt độ chia cho lượng protein, nên chia ngược lại sẽ ra lượng protein mà cột đó ngụ ý. Với chủng 8: 282,9 U/ml ÷ 10,78 U/mg = 26,2 mg/ml. So với 12,75 µg/ml đo bằng Biuret, hai con số lệch nhau khoảng 2.000 lần. Phép thử tương tự trên cả chín chủng trong bảng sàng lọc cho một mâu thuẫn thứ hai, dễ thấy hơn. Lượng protein suy ra nằm trong khoảng 26–41 mg/ml, còn **sinh khối khô** của cùng mẻ nuôi chỉ 3,35–5,30 mg/ml. Chia theo từng chủng, tỷ số protein suy ra trên sinh khối khô là 5,0–9,9 lần. Dịch nuôi không thể chứa lượng protein ngoại bào gấp ngần ấy lần toàn bộ sinh khối sinh ra nó.

![Sinh khối khô đo được so với lượng protein suy ra từ hoạt độ chia hoạt độ riêng, chín chủng T](/vault-assets/bv-05-thuyet-trinh-l-methioninase-tu-tricho-2-3a9d0b06.webp)

**Hình 5.** Sinh khối khô đo được so với lượng protein suy ra từ hoạt độ chia hoạt độ riêng, chín chủng *T. harzianum*; trục dọc log. Dữ liệu từ Bảng 2 của Ashkan et al. (2023), phép chia do bài này thực hiện.

Mâu thuẫn này có thể đọc theo vài cách: hai cột dùng hai mẫu số khác nhau mà bảng thiếu chú thích, hai cột đo ở các độ pha loãng khác nhau, hoặc đơn giản là lỗi chép. Dữ liệu đã công bố không đủ để phân định, và đó chính là vấn đề.

**Bảng 3.** Ba phương pháp định lượng protein thường dùng

| Phương pháp | Nguyên lý | Dải làm việc điển hình | Điểm cần lưu ý | Nguồn |
|---|---|---|---|---|
| Biuret, 540 nm | Phức Cu²⁺ với liên kết peptide trong kiềm | miligam trên mililit | Xây dựng cho protein huyết thanh; ít nhiễu nhưng kém nhạy | Gornall et al. (1949) |
| Bradford, 595 nm | Coomassie Brilliant Blue G-250 gắn protein | microgram | Thiết kế cho lượng protein cỡ microgram; nhiễu bởi chất tẩy rửa | Bradford (1976) |
| BCA, 562 nm | Khử Cu²⁺ thành Cu⁺ rồi tạo phức với bicinchoninic acid | microgram | Nhạy, dung nạp chất tẩy rửa tốt hơn | Smith et al. (1985) |

Hai lỗi của mục 5 và mục 7 cộng dồn chứ không bù nhau: tử số có đơn vị chưa xác định, mẫu số đo ngoài dải tin cậy. Hoạt độ riêng, và mọi so sánh dựa trên nó, vì thế mang sai số không xác định được.

## 8. Phép đo thứ tư: "một băng 48 kDa" có chứng minh được độ tinh khiết không

Sau lọc gel, SDS-PAGE nhuộm Coomassie cho một băng duy nhất ở khoảng 48 kDa, và kết quả này được dùng làm bằng chứng enzyme đã tinh sạch hoàn toàn. Một băng là điều kiện cần, nhưng ba lý do khiến nó không phải điều kiện đủ. Thứ nhất, nhuộm Coomassie có ngưỡng phát hiện hữu hạn; tạp chất dưới ngưỡng vẫn có mặt mà không hiện băng. Thứ hai, hai protein khác nhau có thể đồng di chuyển ở cùng khối lượng biểu kiến. Thứ ba, SDS-PAGE biến tính không nói gì về trạng thái oligomer của enzyme ở điều kiện gốc: L-methionine γ-lyase của *Pseudomonas putida* là homotetramer đã có cấu trúc tinh thể (Motoshima et al., 2000), và dạng tái tổ hợp của enzyme đó được mô tả là homotetramer khoảng 172 kDa, tức tiểu đơn vị khoảng 43 kDa (Tan et al., 1998). Một băng 48 kDa vì thế **nhất quán** với giả thuyết enzyme là tetramer, nhưng không chứng minh được điều đó.

Bộ bằng chứng đủ cho một tuyên bố tinh sạch gồm ba mảnh: khối phổ (peptide mass fingerprint hoặc LC-MS/MS) để định danh protein trong băng (→ [proteomics và cấu trúc protein](/blog/proteomics-va-cau-truc-protein/)); lọc gel phân tích hoặc SEC-MALS để xác định khối lượng ở trạng thái gốc; và phổ hấp thụ ở 280 và 420 nm để xác nhận PLP đã gắn, tức chế phẩm là holoenzyme chứ không phải apoenzyme, đúng cách El-Sayed và cộng sự (2012) đã làm cho L-methioninase của *Aspergillus flavipes*. Một ví dụ ngược hoàn chỉnh là quy trình tinh sạch protease PQM từ nọc nhện, nơi MALDI-TOF-MS và LC-MS được dùng để định danh đúng protein trong băng trước khi gọi nó là enzyme đích (→ [protease PQM từ nọc nhện](/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/)). Khi hai protein nghi đồng di chuyển, điện di hai chiều tách thêm theo điểm đẳng điện cũng là một bước rẻ trước khi nghĩ tới khối phổ (→ [điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/)).

Độ sạch 6,6–6,9 lần cũng đáng đọc kỹ. Con số này thấp so với nhiều quy trình tinh sạch enzyme, và có hai cách giải thích trái ngược: hoặc chế phẩm thô vốn đã giàu enzyme đích, điều hợp lý với một enzyme ngoại bào được cảm ứng bằng methionine; hoặc phép đo protein ở mẫu số đã nén giá trị fold lại.

Ở phần thảo luận, công trình kết luận enzyme của *T. harzianum* có hoạt độ riêng cao nhất so với các nghiên cứu khác, rồi dẫn ba mốc: *A. flavipes* tinh sạch 12,1 lần với hiệu suất 39,8% và hoạt độ riêng 14,6 U/mg; *Candida tropicalis* 43,19 lần với thu hồi 27,985%; và *P. putida* 270 lần với hiệu suất 8,4%. Chỉ mốc đầu là hoạt độ riêng; hai mốc còn lại là **độ sạch**, một đại lượng khác hẳn. Xét theo độ sạch, 6,6 lần là thấp nhất trong nhóm. Ngoài ra, hoạt độ riêng chỉ so sánh được khi hai bên cùng định nghĩa U, cùng cơ chất, cùng pH và nhiệt độ; điều kiện đó chưa được thiết lập ở đây.

## 9. Độc tính trên MCF-7: số đã có và số còn thiếu

Phần thử nghiệm tế bào cho kết quả rõ: chế phẩm thô ức chế 60% và chế phẩm tinh sạch ức chế 80% sự phát triển của dòng ung thư vú MCF-7; IC₅₀ của chế phẩm thô là 12,6 µg/ml (chủng 8) và 17,4 µg/ml (chủng 4), của chế phẩm tinh sạch là 5,0 và 15,2 µg/ml. Tinh sạch làm IC₅₀ của chủng 8 giảm khoảng 2,5 lần, tức hoạt lực tăng, đúng hướng kỳ vọng.

Nhưng hai thông tin còn thiếu khiến kết quả này chưa nói được gì về tính chọn lọc, vốn là lý do tồn tại của cả hướng trị liệu. Không có dòng tế bào thường làm đối chứng thì không tính được chỉ số chọn lọc. Và trục liều tính bằng µg protein trên mililit, nên nó kế thừa toàn bộ sai số của phép định lượng protein ở mục 7; một IC₅₀ tính theo đơn vị hoạt độ, kèm số đo methionine còn lại trong môi trường nuôi, sẽ vững hơn nhiều.

## 10. Bài học từ L-asparaginase: những rào cản đã biết trước

Liệu pháp rút cạn amino acid không phải ý tưởng mới và đã có đúng một tiền lệ thành công: L-asparaginase trong bạch cầu cấp dòng lympho (ALL). Pegaspargase, dạng PEG hoá của enzyme này, đã được phê duyệt ở Mỹ và châu Âu và nằm trong phác đồ đa thuốc chuẩn (Heo et al., 2019). Nửa thế kỷ dùng thuốc ấy đã phơi ra những rào cản mà bất kỳ enzyme trị liệu nào cũng sẽ gặp.

**Tính sinh miễn dịch** đứng đầu: khoảng 25–30% bệnh nhân gặp độc tính giới hạn liều hoặc giới hạn điều trị, nổi bật là phản ứng quá mẫn, và việc phải ngừng thuốc hoặc để nồng độ xuống dưới ngưỡng điều trị đi kèm với sống không bệnh kém hơn (Bender et al., 2021). Lớp thuốc này còn có phổ độc tính riêng: viêm tuỵ, huyết khối, rối loạn chức năng gan, hoại tử xương và rối loạn lipid.

Lộ trình của methioninase lặp lại gần như từng bước. **PEG hoá** rMETase từ *P. putida* kéo bán huỷ huyết thanh ở chuột cống từ khoảng 80 phút lên khoảng 160 phút, giữ khoảng 70% hoạt tính, và duy trì methionine huyết thanh dưới 0,1 µM trong khoảng 8 giờ thay vì 2 giờ (Tan et al., 1998). **PLP là yếu tố hạn chế riêng của enzyme này**: truyền pyridoxal 5′-phosphate song song kéo dài đáng kể thời gian holoenzyme còn hoạt động (Hoffman, Tan, et al., 2019). Ở **linh trưởng**, bức tranh khác hẳn: với khỉ *Macaca fascicularis*, liều 4000 U/kg tĩnh mạch rút methionine huyết tương xuống dưới ngưỡng phát hiện (<0,5 µM) trong 8 giờ với độc tính biểu hiện tối thiểu, **nhưng** tái dùng liều ở ngày 28 gây sốc phản vệ và tử vong ở một cá thể, kèm hiệu giá IgG tăng dần qua các lần dùng (Yang et al., 2004).

Nguồn nấm cũng không miễn nhiễm: L-methioninase của *A. flavipes* làm hiệu giá IgG ở thỏ tăng khoảng 1,66 lần sau 25 ngày (El-Sayed et al., 2012). "Enzyme nấm ít sinh miễn dịch hơn enzyme vi khuẩn" vì thế là so sánh mức độ, không phải khẳng định an toàn.

**Bảng 4.** L-asparaginase và L-methioninase, đối chiếu theo sáu tiêu chí

| Tiêu chí | L-asparaginase | L-methioninase |
|---|---|---|
| Cơ chất rút cạn | L-asparagine | L-methionine |
| Trạng thái pháp lý | Pegaspargase đã được phê duyệt tại Mỹ và EU (Heo et al., 2019) | Chưa có chế phẩm nào được phê duyệt |
| Mức bằng chứng cao nhất | Phác đồ chuẩn cho ALL | Pha I/IIa đang tuyển bệnh nhân |
| Độc tính chính | Quá mẫn, viêm tuỵ, huyết khối, rối loạn gan và lipid (Bender et al., 2021) | Sốc phản vệ khi tái dùng liều ở linh trưởng (Yang et al., 2004) |
| Biện pháp kéo dài tác dụng | PEG hoá | PEG hoá; truyền PLP song song (Tan et al., 1998; Hoffman, Tan, et al., 2019) |
| Rào cản nổi bật | Kháng thể làm mất hoạt tính | Bán huỷ ngắn, phụ thuộc PLP, sinh miễn dịch |

Rút ra cho mọi công trình công bố một L-methioninase mới: ba phép đo quyết định việc dùng được chữ "ứng viên thuốc" là bán huỷ in vivo, đáp ứng kháng thể, và mức methionine huyết tương đạt được. Không phép đo nào trong ba phép đo đó nằm trong công trình năm 2023.

## 11. Tình trạng lâm sàng: tra, không đoán

Phần triển vọng của các bài báo enzyme trị liệu thường được viết bằng suy đoán. Có cách tốt hơn và mất vài phút: tra thẳng cơ sở dữ liệu thử nghiệm lâm sàng. Truy vấn từ khoá `methioninase` trên ClinicalTrials.gov qua REST API v2 ngày 25/12/2026 trả về **đúng hai nghiên cứu**, cả hai cho **SGN1** và cùng một nhà tài trợ. SGN1 là một chủng *Salmonella typhimurium* biến đổi mang L-methioninase: vi khuẩn làm phương tiện đưa enzyme tới khối u.

**Bảng 5.** Thử nghiệm lâm sàng liên quan tới methioninase (ClinicalTrials.gov, tra ngày 25/12/2026)

| Mã NCT | Chế phẩm | Pha | Đường dùng | Trạng thái | Ngày bắt đầu | Nhà tài trợ |
|---|---|---|---|---|---|---|
| NCT05038150 | SGN1 | I/IIa | Truyền tĩnh mạch | Đang tuyển | 16/01/2023 | Guangzhou Sinogen Pharmaceutical |
| NCT05103345 | SGN1 | I/IIa | Tiêm trực tiếp vào khối u | Đang tuyển | 19/04/2023 | Guangzhou Sinogen Pharmaceutical |

Hai điều đọc được từ bảng này. Nguyên lý rút cạn methionine **đã tới giường bệnh**, nhưng mới ở Pha I/IIa và qua một con đường khác hẳn enzyme tinh sạch tiêm trực tiếp: vi khuẩn mang enzyme. Và sau gần nửa thế kỷ kể từ các quan sát đầu tiên về methionine dependence, **chưa có thử nghiệm Pha III nào** cho methioninase.

Ngoài khung thử nghiệm đăng ký còn các **báo cáo ca** dùng rMETase đường uống: methionine tuần hoàn giảm 50% trong 4 giờ ở một bệnh nhân ung thư buồng trứng giai đoạn muộn và PSA giảm khoảng 70% sau ba tháng ở một bệnh nhân ung thư tiền liệt tuyến di căn xương (Han et al., 2020); một bệnh nhân ung thư trực tràng đạt ổn định bệnh kéo dài khi kết hợp rMETase uống với chế độ ăn ít methionine (Kubota et al., 2022). Đây là báo cáo ca đơn lẻ, không đối chứng, phần lớn từ cùng một nhóm nghiên cứu: đủ để biện minh cho việc thử nghiệm tiếp, không đủ để kết luận về hiệu quả.

## 12. Khoảng trống và kết luận

Từ những gì đã đọc, một chương trình nghiên cứu tiếp theo cho L-methioninase của *T. harzianum* có thể viết thành năm nhóm việc.

**Về đo đạc:** công bố định nghĩa đơn vị rõ ràng, kèm quy đổi katal; thay Biuret bằng Bradford hoặc BCA ở dải microgram; bổ sung đối chứng không cơ chất và đối chứng cysteine cho assay DTNB; và đo lại thí nghiệm chất ức chế bằng một phương pháp không dùng thiol làm chất chỉ thị.

**Về định danh:** khối phổ cho băng 48 kDa; xác định khối lượng ở trạng thái gốc; phổ 280 và 420 nm để xác nhận PLP; so sánh trình tự với các methionine γ-lyase đã biết.

**Về đặc tính xúc tác:** K_M và k_cat vẫn còn thiếu. Không có hai con số này thì không xếp hạng được enzyme với bất kỳ công trình nào khác, bất kể đơn vị có đúng hay không.

**Về tiền lâm sàng:** IC₅₀ trên nhiều dòng ung thư *và* trên tế bào thường đối chứng để có chỉ số chọn lọc; mức methionine trong môi trường nuôi; bán huỷ và đáp ứng kháng thể in vivo.

**Về công bố:** đưa đủ dữ liệu thô để người đọc tính lại được bảng tinh sạch. Phần lớn mâu thuẫn nêu trong bài này lộ ra chỉ bằng vài phép chia.

Phần sàng lọc nguồn nấm nội sinh là đóng góp thật: hai chủng *T. harzianum* sinh L-methioninase ngoại bào, được định danh bằng ITS và nộp GenBank, với đặc tính pH và nhiệt độ đã được khảo sát. Phần định lượng thì chưa dùng được để xếp hạng enzyme này cạnh các L-methioninase đã công bố. Và ngay cả khi mọi con số đều đúng, khoảng cách tới một hồ sơ thuốc vẫn được quyết định bởi những thứ mà công trình không đo: bán huỷ huyết tương, tính sinh miễn dịch, chỉ số chọn lọc.

Phản biện phương pháp không phải là bác bỏ kết quả. Đó là cách duy nhất để biết kết quả nào dùng được vào việc gì. Với một bảng tinh sạch, câu hỏi luôn là: nếu bạn tự chia lại các cột, chúng có khớp không?

## Tài liệu tham khảo

Abo Qoura, L., Balakin, K. V., Hoffman, R. M., & Pokrovsky, V. S. (2024). The potential of methioninase for cancer treatment. *Biochimica et Biophysica Acta – Reviews on Cancer, 1879*(4), 189122. https://doi.org/10.1016/j.bbcan.2024.189122

Ashkan, M. F., Younis, S. A., & Elazab, N. T. (2023). Isolation and characterization of *Trichoderma harzianum* L-methioninase with promising a powerful anticancer. *Saudi Journal of Biological Sciences, 30*(12), 103870. https://doi.org/10.1016/j.sjbs.2023.103870

Bender, C., Maese, L., Carter-Febres, M., & Verma, A. (2021). Clinical utility of pegaspargase in children, adolescents and young adult patients with acute lymphoblastic leukemia: A review. *Blood and Lymphatic Cancer: Targets and Therapy, 11*, 25–40. https://doi.org/10.2147/BLCTT.S245210

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Bureau International des Poids et Mesures. (2019). *The International System of Units (SI)* (9th ed.). https://www.bipm.org/en/publications/si-brochure

Cellarier, E., Durando, X., Vasson, M. P., Farges, M. C., Demiden, A., Maurizis, J. C., Madelmont, J. C., & Chollet, P. (2003). Methionine dependency and cancer treatment. *Cancer Treatment Reviews, 29*(6), 489–499. https://doi.org/10.1016/S0305-7372(03)00118-X

ClinicalTrials.gov. (2026). *Search results for "methioninase"*. U.S. National Library of Medicine. Tra cứu ngày 25/12/2026, từ https://clinicaltrials.gov/search?term=methioninase

Ellman, G. L. (1959). Tissue sulfhydryl groups. *Archives of Biochemistry and Biophysics, 82*(1), 70–77. https://doi.org/10.1016/0003-9861(59)90090-6

El-Sayed, A. S., Shouman, S. A., & Nassrat, H. M. (2012). Pharmacokinetics, immunogenicity and anticancer efficiency of *Aspergillus flavipes* L-methioninase. *Enzyme and Microbial Technology, 51*(4), 200–210. https://doi.org/10.1016/j.enzmictec.2012.06.004

Gao, X., Sanderson, S. M., Dai, Z., Reid, M. A., Cooper, D. E., Lu, M., Richie, J. P., Ciccarella, A., Calcagnotto, A., Mikhael, P. G., Mentch, S. J., Liu, J., Ables, G., Kirsch, D. G., Hsu, D. S., Nichenametla, S. N., & Locasale, J. W. (2019). Dietary methionine influences therapy in mouse cancer models and alters human metabolism. *Nature, 572*(7769), 397–401. https://doi.org/10.1038/s41586-019-1437-3

Gornall, A. G., Bardawill, C. J., & David, M. M. (1949). Determination of serum proteins by means of the biuret reaction. *Journal of Biological Chemistry, 177*(2), 751–766. https://doi.org/10.1016/S0021-9258(18)57021-6

Han, Q., Tan, Y., & Hoffman, R. M. (2020). Oral dosing of recombinant methioninase is associated with a 70% drop in PSA in a patient with bone-metastatic prostate cancer and 50% reduction in circulating methionine in a high-stage ovarian cancer patient. *Anticancer Research, 40*(5), 2813–2819. https://doi.org/10.21873/anticanres.14254

Heo, Y.-A., Syed, Y. Y., & Keam, S. J. (2019). Pegaspargase: A review in acute lymphoblastic leukaemia. *Drugs, 79*(7), 767–777. https://doi.org/10.1007/s40265-019-01120-1

Hoffman, R. M., & Jacobsen, S. J. (1980). Reversible growth arrest in simian virus 40-transformed human fibroblasts. *Proceedings of the National Academy of Sciences, 77*(12), 7306–7310. https://doi.org/10.1073/pnas.77.12.7306

Hoffman, R. M., Stern, P. H., Coalson, D. W., Wallace, C. D., & Erbe, R. W. (2019). Altered methionine metabolism in cancer cells. *Methods in Molecular Biology, 1866*, 13–26. https://doi.org/10.1007/978-1-4939-8796-2_2

Hoffman, R. M., Tan, Y., Li, S., Han, Q., Yagi, S., Takakura, T., Takimoto, A., Inagaki, K., & Kudou, D. (2019). Development of recombinant methioninase for cancer treatment. *Methods in Molecular Biology, 1866*, 107–131. https://doi.org/10.1007/978-1-4939-8796-2_10

Kubota, Y., Han, Q., Hamada, K., Aoki, Y., Masaki, N., Obara, K., Tsunoda, T., & Hoffman, R. M. (2022). Long-term stable disease in a rectal-cancer patient treated by methionine restriction with oral recombinant methioninase and a low-methionine diet. *Anticancer Research, 42*(8), 3857–3861. https://doi.org/10.21873/anticanres.15877

Kubota, Y., Varshney, N., Kobayashi, K., Tsunoda, T., & Hoffman, R. M. (2024). Methionine dependence of hair maintenance in C57BL/6 mice. *In Vivo, 38*(3), 1199–1202. https://doi.org/10.21873/invivo.13555

Laakso, S., & Nurmikko, V. (1976). A spectrophotometric assay for demethiolating activity. *Analytical Biochemistry, 72*(1–2), 600–605. https://doi.org/10.1016/0003-2697(76)90572-8

Motoshima, H., Inagaki, K., Kumasaka, T., Furuichi, M., Inoue, H., Tamura, T., Esaki, N., Soda, K., Tanaka, N., Yamamoto, M., & Tanaka, H. (2000). Crystal structure of the pyridoxal 5′-phosphate dependent L-methionine γ-lyase from *Pseudomonas putida*. *Journal of Biochemistry, 128*(3), 349–354. https://doi.org/10.1093/oxfordjournals.jbchem.a022760

Sanderson, S. M., Gao, X., Dai, Z., & Locasale, J. W. (2019). Methionine metabolism in health and cancer: A nexus of diet and precision medicine. *Nature Reviews Cancer, 19*(11), 625–637. https://doi.org/10.1038/s41568-019-0187-8

Schoch, C. L., Seifert, K. A., Huhndorf, S., Robert, V., Spouge, J. L., Levesque, C. A., Chen, W., & Fungal Barcoding Consortium. (2012). Nuclear ribosomal internal transcribed spacer (ITS) region as a universal DNA barcode marker for Fungi. *Proceedings of the National Academy of Sciences, 109*(16), 6241–6246. https://doi.org/10.1073/pnas.1117018109

Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using bicinchoninic acid. *Analytical Biochemistry, 150*(1), 76–85. https://doi.org/10.1016/0003-2697(85)90442-7

Tan, Y., Sun, X., Xu, M., An, Z., Tan, X., Han, Q., Miljkovic, D. A., Yang, M., & Hoffman, R. M. (1998). Polyethylene glycol conjugation of recombinant methioninase for cancer therapy. *Protein Expression and Purification, 12*(1), 45–52. https://doi.org/10.1006/prep.1997.0805

Yamamoto, J., Han, Q., Inubushi, S., Sugisawa, N., Hamada, K., Nishino, H., Miyake, K., Kumamoto, T., Matsuyama, R., Bouvet, M., Endo, I., & Hoffman, R. M. (2020). Histone methylation status of H3K4me3 and H3K9me3 under methionine restriction is unstable in methionine-addicted cancer cells, but stable in normal cells. *Biochemical and Biophysical Research Communications, 533*(4), 1034–1038. https://doi.org/10.1016/j.bbrc.2020.09.108

Yang, Z., Wang, J., Yoshioka, T., Li, B., Lu, Q., Li, S., Sun, X., Tan, Y., Yagi, S., Frenkel, E. P., & Hoffman, R. M. (2004). Pharmacokinetics, methionine depletion, and antigenicity of recombinant methioninase in primates. *Clinical Cancer Research, 10*(6), 2131–2138. https://doi.org/10.1158/1078-0432.CCR-03-0068
