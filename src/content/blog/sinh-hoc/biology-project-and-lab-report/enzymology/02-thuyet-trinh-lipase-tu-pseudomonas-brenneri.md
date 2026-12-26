---
title: 'Lipase bền nhiệt, bền dung môi từ Pseudomonas brenneri và tiềm năng biodiesel'
type: article
tags:
  - article
  - biology
  - enzymology
  - lipase
  - biodiesel
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Thuyết trình lipase từ
  Pseudomonas brenneri.md
url: >-
  /blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
translationUrl: >-
  /en/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/
translationTitle: >-
  A Thermo- and Solvent-Stable Lipase from Pseudomonas brenneri and Its
  Biodiesel Potential
description: >-
  Lipase Pseudomonas brenneri bền 70 °C và hoạt hoá trong hexane: đọc lại số
  liệu gốc, quy tắc log P, tranh luận metalloenzyme và khoảng cách tới EN 14214.
isIndex: false
---
Lipase ngoại bào của *Pseudomonas brenneri* H3, phân lập từ đất rừng ở Wicklow (Ireland), giữ hơn 80 % hoạt độ sau 45 phút ở 70 °C và được hoạt hoá trong dung môi có log P ≥ 2,0 (Priyanka et al., 2020). Trong n-hexane 50 % v/v, chế phẩm còn 131,02 % hoạt độ so với mẫu ủ trong đệm, nên nó được thử làm xúc tác tổng hợp methyl ester của acid béo (fatty acid methyl ester, FAME), tức biodiesel, từ dầu ô liu và methanol. Hiệu suất thô trung bình là 85 % (± 5 %) sau 72 giờ ở 40 °C với tỉ lệ mol dầu : methanol 1 : 12, trong khi tiêu chuẩn EN 14214 đòi hàm lượng ester ≥ 96,5 % m/m. Khoảng cách giữa hai con số đó là chỗ đáng đọc kỹ nếu bạn đang cân nhắc một đề tài lipase – biodiesel.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Dữ liệu đặc tính đủ tốt cho một bài sàng lọc: bền pH 5,0–8,0 sau 24 giờ, hơn 80 % hoạt độ sau 45 phút ở 70 °C, hoạt độ tăng trong dung môi log P cao.
- Chế phẩm mới tinh sạch 2,26 lần và chưa có trình tự gene, nên mọi phát biểu về "enzyme này" thực chất nói về một hỗn hợp protein.
- Nhãn "metalloenzyme" dựa trên một dữ kiện duy nhất: EDTA 10 mM làm mất hoạt độ.
- 85 % FAME là proof-of-concept; khoảng cách tới EN 14214 nằm ở định lượng, tinh chế và tái sử dụng enzyme.

</div>

## 1. Lipase bền dung môi và bài toán biodiesel

### 1.1. Lipase làm gì, và vì sao dung môi lại quan trọng

Lipase (triacylglycerol acylhydrolase, EC 3.1.1.3) thuỷ phân liên kết ester của triacylglycerol tại bề mặt phân cách giữa pha dầu và pha nước. Về mặt hoá học, lipase là serine hydrolase: bộ ba xúc tác Ser–His–Asp/Glu tấn công carbon carbonyl của liên kết ester, không có ion kim loại nào trong cơ chế. Lipase vi khuẩn phần lớn được tiết ra ngoài tế bào, nên thu hồi từ dịch lên men là xong. Chúng chạy được trên dải pH và nhiệt độ rộng, và nổi tiếng bền trong dung môi hữu cơ (Gupta et al., 2004). Riêng nhóm bền dung môi đã đủ đông để có tổng quan dành riêng (Salihu & Alam, 2015).

Tính bền đó mở ra nhóm ứng dụng đáng giá nhất. Trong nước, cân bằng của phản ứng ester nghiêng về phía thuỷ phân. Khi lượng nước xuống rất thấp, cân bằng đảo chiều và lipase thành xúc tác tổng hợp ester, miễn là nó sống được trong môi trường mà phần lớn protein bị biến tính (→ [độ bền và tính đặc hiệu của enzyme](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

### 1.2. Biodiesel là FAME, và FAME sinh ra qua ba bước

Biodiesel là hỗn hợp alkyl ester của acid béo, gần như luôn là methyl ester vì methanol rẻ và sẵn. Phản ứng tạo ra chúng là transesterification: mỗi triacylglycerol nhường lần lượt ba gốc acyl cho methanol, đi qua diacylglycerol rồi monoacylglycerol, cuối cùng để lại glycerol (→ [tính chất lý hoá của mỡ trung tính](/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/)).

```mermaid
flowchart TB
    A["Triacylglycerol (TAG)<br/>+ methanol"] --> B["Diacylglycerol (DAG)<br/>+ 1 FAME"]
    B --> C["Monoacylglycerol (MAG)<br/>+ 1 FAME"]
    C --> D["Glycerol<br/>+ 1 FAME"]
    D --> E["Tổng: 1 TAG + 3 methanol<br/>→ 3 FAME + 1 glycerol"]
```

Mỗi bước đều thuận nghịch, nên người ta không dùng tỉ lệ mol hoá học 1 : 3 mà dùng dư methanol để đẩy cân bằng về phía sản phẩm. Công nghiệp hiện nay chủ yếu chạy xúc tác kiềm. Cách đó nhanh, rẻ và chuyển hoá cao, nhưng kén nguyên liệu vì acid béo tự do tạo xà phòng. Xúc tác enzyme cho sản phẩm tinh khiết hơn trong điều kiện êm hơn, và rào cản lớn nhất vẫn là giá enzyme (Ranganathan et al., 2008).

### 1.3. Methanol: vừa là cơ chất, vừa là chất bất hoạt

Nghịch lý trung tâm của biodiesel enzyme nằm ở methanol. Nó là cơ chất bắt buộc, nhưng ở nồng độ cao cũng là dung môi phân cực mạnh, lấy đi lớp nước bám quanh protein. Glycerol sinh ra thì bám lên chất mang và che hoạt điểm của enzyme cố định. Ba cách giảm nhẹ đã thành kinh điển: dùng tert-butanol làm dung môi, tách glycerol liên tục, và thêm methanol thành nhiều bước (Ranganathan et al., 2008). Ngay với các chế phẩm được dùng nhiều nhất ở quy mô lớn, bất hoạt bởi alcohol mạch ngắn vẫn chưa được giải quyết xong (Tan et al., 2010). Thành ra một lipase tự nhiên chịu được methanol, lại chạy tốt hơn trong dung môi không phân cực, luôn được chú ý.

## 2. Đọc một bộ dữ liệu đặc tính enzyme như thế nào

Một bảng đặc tính enzyme chỉ có nghĩa cùng với điều kiện tạo ra nó. Bốn câu hỏi sau quyết định phần lớn cách diễn giải.

**Đo độ bền hay đo tối ưu?** Ủ enzyme trong đệm pH 8,0 suốt 24 giờ rồi mới đo ở assay chuẩn pH 7,5 là đo *độ bền pH*; đo hoạt độ ngay trong đệm pH 8,0 mới là đo *pH tối ưu*. Tương tự, *thermostability* khác hẳn *thermophilicity*.

**Chế phẩm sạch đến đâu?** "Tinh sạch một phần" nghĩa là mẫu vẫn chứa nhiều protein khác, nên phát biểu chặt chẽ là "chế phẩm này có tính chất X".

**Có đối chứng đúng không?** Phụ gia có thể tác động lên enzyme, lên cơ chất, lên nhũ tương, hoặc lên chính phép đo quang; phân biệt bốn khả năng đó cần ống blank riêng (→ [đo hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/)).

**Thống kê có khớp thiết kế không?** So nhiều điều kiện với cùng một đối chứng bằng các t-test rời rạc làm tăng xác suất dương tính giả (→ p-value).

## 3. Bộ dữ liệu lipase *P. brenneri* H3

### 3.1. Phân lập và tối ưu sản xuất

Đất rừng ở dãy Wicklow, Ireland cho hai chủng vi khuẩn phân giải lipid. Mẫu đất được ủ 72 giờ ở 28 °C, lắc 200 vòng/phút, trong môi trường làm giàu lấy dầu ô liu làm nguồn carbon. Cả hai chủng sống được khi phủ cyclohexane, ethanol, n-hexane, heptane hoặc methanol lên đĩa thạch. Giải trình tự 16S rRNA xếp một chủng vào loài *Pseudomonas reinekei*, đối tượng của một công bố riêng trước đó (Priyanka et al., 2019). Chủng còn lại là *Pseudomonas brenneri*, ký hiệu H3, và chỉ riêng nó được mô tả trong nghiên cứu năm 2020 (Priyanka et al., 2020). Hoạt tính lipase được sàng lọc trên thạch Rhodamine B, nơi cơ chất bị thuỷ phân tạo quầng huỳnh quang cam dưới tia UV (Kouker & Jaeger, 1987).

Tối ưu sản xuất làm theo kiểu một yếu tố mỗi lần (one-factor-at-a-time): tỉ lệ cấy 2,5 % v/v và lên men hai ngày cho hoạt độ cao nhất, peptone 1 % w/v cho 0,91 IU/mL (p ≤ 0,05 so với các nguồn nitơ khác). Cách này rẻ nhưng bỏ sót tương tác giữa các yếu tố.

### 3.2. Tinh sạch: hai con số hiệu suất khác nhau

Sau khi ly tâm bỏ tế bào: thẩm tích qua màng ngưỡng 14 kDa, kết tủa kiềm ở pH 9,0, rồi sắc ký trao đổi anion trên Q-Sepharose HP ở pH 8,5, rửa giải bằng 750 mM NaCl. Chế phẩm cuối có hoạt độ riêng 3,18 IU/mg, tức độ sạch 2,26 lần (→ [tinh sạch protease từ nọc nhện](/blog/tinh-sach-enzyme/)).

**Bảng 1.** Bảng tinh sạch lipase *P. brenneri* H3, bổ sung cột hiệu suất tổng tính lại (số liệu gốc: Priyanka et al., 2020, Bảng 1)

| Bước | Tổng hoạt độ (IU) | Protein (mg) | Hoạt độ riêng (IU/mg) | Độ sạch (lần) | Cột "yield" trong bài (%) | Hiệu suất tổng tính lại (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Dịch nổi không tế bào | 120,9 | 86,1 | 1,40 | 1,00 | 100 | 100 |
| Thẩm tích | 114,7 | 58,5 | 1,96 | 1,40 | 94,86 | 94,9 |
| Kết tủa kiềm | 102,8 | 51,2 | 2,01 | 1,43 | 89,57 | 85,0 |
| Sắc ký trao đổi anion | 58,5 | 18,4 | 3,18 | 2,26 | 56,89 | **48,4** |

Chú thích bảng gốc gọi 56,89 % là hiệu suất tổng (overall yield). Tính lại từ cột tổng hoạt độ thì 58,5/120,9 = 48,4 %, còn 56,89 % đúng bằng 58,5/102,8, tức hiệu suất riêng của bước sắc ký. Cả hai cách tính đều hợp lệ, miễn là gọi tên rõ ràng.

```python
import pandas as pd

bang = pd.DataFrame({
    "buoc": ["Dịch nổi không tế bào", "Thẩm tích", "Kết tủa kiềm", "Sắc ký AEX"],
    "tong_hoat_do_IU": [120.9, 114.7, 102.8, 58.5],
    "protein_mg": [86.1, 58.5, 51.2, 18.4],
})
bang["hoat_do_rieng"] = bang.tong_hoat_do_IU / bang.protein_mg
bang["do_sach_lan"] = bang.hoat_do_rieng / bang.hoat_do_rieng.iloc[0]
bang["hieu_suat_buoc_%"] = bang.tong_hoat_do_IU / bang.tong_hoat_do_IU.shift(1) * 100
bang["hieu_suat_tong_%"] = bang.tong_hoat_do_IU / bang.tong_hoat_do_IU.iloc[0] * 100
print(bang.round(2).to_string(index=False))
# hieu_suat_buoc_% cua buoc AEX = 56.91; hieu_suat_tong_% = 48.39
```

Mức độ tinh sạch còn đáng nói hơn hiệu suất. Tăng 2,26 lần nghĩa là phần lớn protein trong mẫu vẫn không phải lipase quan tâm. Không có SDS-PAGE kèm zymogram, cũng không có khối lượng phân tử công bố, nên chưa loại trừ được khả năng nhiều enzyme phân giải lipid cùng góp vào hoạt độ. Mọi kết quả dưới đây vì vậy mô tả *chế phẩm*.

### 3.3. pH: đây là độ bền, không phải tối ưu

Enzyme được ủ 24 giờ ở 28 °C trong tám hệ đệm phủ dải pH 3,0–10,0, sau đó mới đo hoạt độ bằng assay chuẩn: hơn 90 % hoạt độ tương đối trong khoảng pH 5,0–8,0, mất hoạt độ có ý nghĩa ở pH 3,0, 4,0 và 10,0 (Priyanka et al., 2020).

Thiết kế này đo độ bền pH chứ không đo pH tối ưu, vì mọi phép đo đều chạy ở assay chuẩn pH 7,5. Bài báo có nêu pH tối ưu 6,0–8,0, nhưng con số đó cũng rút ra từ chính thí nghiệm ủ 24 giờ rồi đo ở pH 7,5, nên vẫn là dữ liệu độ bền. Khoảng pH 5,0–9,0 trong phần tóm tắt cũng vậy: đó là khoảng enzyme còn sống sót. Muốn biết pH cho tốc độ cao nhất thì phải đo tốc độ ban đầu ngay trong từng đệm.

### 3.4. Nhiệt độ: một ràng buộc thú vị giữa hai con số

Độ bền nhiệt được khảo sát bằng cách ủ enzyme 45 phút ở 4, 20, 30, 40, 50, 60, 70 và 80 °C rồi đo hoạt độ còn lại: hơn 80 % sau 45 phút ở 70 °C. Một thí nghiệm riêng ủ enzyme 4 giờ ở 60 °C cho thời gian bán huỷ 190 phút theo mô hình bất hoạt bậc nhất; bài báo ghi rõ t½ không đo ở nhiệt độ nào khác (Priyanka et al., 2020).

Đặt cạnh nhau, hai con số tạo một ràng buộc đáng suy nghĩ. Với mô hình bậc nhất, $k_{60} = \ln 2 / 190 \approx 0{,}00365$ phút⁻¹; muốn còn hơn 80 % sau 45 phút ở 70 °C thì $k_{70} < \ln(1/0{,}80)/45 \approx 0{,}00496$ phút⁻¹.

```python
import math

k60 = math.log(2) / 190              # t1/2 = 190 phút ở 60 °C
k70_max = math.log(1 / 0.80) / 45    # >80 % còn lại sau 45 phút ở 70 °C
print(round(k60, 5), round(k70_max, 5), round(k70_max / k60, 2))
# 0.00365 0.00496 1.36  -> tăng 10 °C, tốc độ bất hoạt tăng tối đa 1,36 lần
```

Nghĩa là tăng 10 °C chỉ làm tốc độ bất hoạt tăng nhiều nhất 1,36 lần, trong khi bất hoạt nhiệt của protein thường có năng lượng hoạt hoá rất lớn. Ba cách giải thích đều hợp lý: enzyme bền bất thường trong khoảng này; bất hoạt không tuân động học bậc nhất đơn giản; hoặc điểm 70 °C là điểm đơn với sai số lớn.

![Đường bất hoạt bậc nhất ở 60 °C dựng từ t½ = 190 phút, so với đường 70 °C ứng với hằng số bất hoạt lớn nhất còn phù hợp với dữ liệu "hơn 80 % hoạt độ sau 45…](/vault-assets/bv-02-thuyet-trinh-lipase-tu-pseudomonas-br-2-703e84b5.webp)
*Hình 1. Đường bất hoạt bậc nhất ở 60 °C dựng từ t½ = 190 phút, so với đường 70 °C ứng với hằng số bất hoạt lớn nhất còn phù hợp với dữ liệu "hơn 80 % hoạt độ sau 45 phút". Chỉ dữ liệu ở 60 °C là đo trực tiếp; đường 70 °C là ràng buộc suy ra. Số liệu gốc: Priyanka et al. (2020).*

### 3.5. Ion kim loại và phụ gia

Mỗi phụ gia được thử ở 10 mM, ủ 24 giờ ở 28 °C, so với mẫu enzyme không có phụ gia.

**Bảng 2.** Hoạt độ còn lại của chế phẩm lipase sau 24 giờ với phụ gia 10 mM (Priyanka et al., 2020, Bảng 2; n = 3, trung bình ± SD; tên phụ gia giữ nguyên theo bài báo)

| Phụ gia | Hoạt độ còn lại (%) | Khác biệt có ý nghĩa |
| --- | --- | --- |
| Đối chứng (không phụ gia) | 100,00 ± 0,00 | — |
| CaCl₂ | 106,03 ± 2,76 | không |
| MgCl₂ | 93,52 ± 2,32 | không |
| KCl | 103,12 ± 2,24 | không |
| NaCl | 99,84 ± 2,18 | không |
| CoCl₂ | 91,14 ± 2,92 | không |
| MnCl₃ | 94,55 ± 2,13 | không |
| FeCl₃ | 6,68 ± 1,86 | p < 0,0001 |
| ZnSO₄ | 0,00 | p < 0,0001 |
| EDTA | 0,00 | p < 0,0001 |
| 4-mercaptaethanol | 103,10 ± 2,13 | không |
| Poly-80 | 98,29 ± 2,11 | không |
| Triton X-100 | 89,94 ± 2,75 | không |
| SDS | 59,70 ± 1,46 | p ≤ 0,01 |

Bức tranh khá rõ. Ion kim loại kiềm, kiềm thổ và vài kim loại chuyển tiếp không làm hoạt độ xê dịch một cách có ý nghĩa, còn Fe³⁺, Zn²⁺ và EDTA xoá gần hết hoạt độ. Bài báo đọc việc mất hoạt độ do EDTA là dấu hiệu enzyme *có thể* là metalloenzyme (Priyanka et al., 2020); mục 4.3 quay lại chỗ này. Về chất tẩy, hai chất không ion là Triton X-100 và Poly-80 chỉ lấy đi khoảng 2–10 % hoạt độ, còn SDS ion lấy hơn 40 %, đúng khác biệt kinh điển giữa hai nhóm.

Một dòng dễ bị bỏ qua là chất khử nhóm thiol, ghi trong bảng gốc là 4-mercaptaethanol (tức 2-mercaptoethanol): 10 mM trong 24 giờ vẫn để lại 103,10 % hoạt độ. Đó là một điểm đo duy nhất ở dạng tự nhiên, nên kết luận an toàn là chế phẩm không phụ thuộc cầu disulfide nào dễ bị khử trong điều kiện này; cầu disulfide nằm sâu trong lõi protein vẫn có thể tồn tại.

### 3.6. Dung môi: chỗ enzyme này thật sự nổi bật

Độ bền dung môi được đo ở hai nhiệt độ (28 °C, 40 °C) và hai mốc thời gian (1 giờ, 24 giờ), so với mẫu đệm cùng nhiệt độ không có dung môi.

![Hoạt độ còn lại của chế phẩm lipase P](/vault-assets/bv-02-thuyet-trinh-lipase-tu-pseudomonas-br-1-1ae339ec.webp)
*Hình 2. Hoạt độ còn lại của chế phẩm lipase P. brenneri H3 sau 24 giờ trong các dung môi hữu cơ, ủ ở 28 °C và 40 °C. Số liệu: Priyanka et al. (2020), Bảng 3; giá trị log P là XLogP tra trên PubChem (National Center for Biotechnology Information, 2026).*

Ba quan sát chính:

- **Alcohol nồng độ thấp thì chịu được.** Methanol 10 % v/v gần như không ảnh hưởng; methanol 20 % v/v còn 80,02 ± 2,59 % ở 28 °C và 91,55 ± 2,40 % ở 40 °C sau 24 giờ.
- **Có ngưỡng rõ rệt.** Ethanol 20 % v/v chỉ còn 16,60 ± 1,99 % ở 28 °C, methanol 30 % v/v ở 40 °C rớt xuống 6,10 ± 0,12 %. Giữa chịu được và chết đôi khi chỉ cách nhau 10 điểm phần trăm nồng độ.
- **Dung môi không phân cực làm tăng hoạt độ.** Ở 50 % v/v sau 24 giờ tại 28 °C: cyclohexane 122,48 %, n-hexane 131,02 %, n-heptane 128,80 %.

Con số trên 100 % là chỗ dễ đọc sai nhất. Nó chỉ nghĩa là chế phẩm ủ trong hệ hai pha thuỷ phân cơ chất nhanh hơn chế phẩm ủ trong đệm, chứ không phải dung môi làm sinh thêm enzyme.

### 3.7. Cơ chất và động học

Chế phẩm thuỷ phân p-nitrophenyl ester của acid béo từ C8:0 đến C16:0, mạnh nhất với C12:0 (p-NP dodecanoate), và gần như không đụng tới ester chuỗi rất ngắn C2:0. Ưu tiên mạch trung bình đến mạch dài là hành vi của lipase thực thụ, và là tín hiệu tốt cho mục tiêu biodiesel vì acid béo trong dầu thực vật chủ yếu là C16–C18 (→ [các chỉ số của lipid](/blog/xac-dinh-mot-so-chi-so-cua-lipid/)).

Thông số động học ước lượng từ đồ thị Lineweaver–Burk với p-NPP 0,2–2 mM ở 28 °C: Km = 0,37 ± 0 mM và Vmax = 5,17 ± 0,12 mmol/phút/mg (Priyanka et al., 2020). Vmax đó tương đương 5 170 IU/mg, gấp khoảng 1 600 lần hoạt độ riêng 3,18 IU/mg của chính chế phẩm; cách đọc khả dĩ nhất là đơn vị thực ra ở thang µmol/phút/mg, khi đó Vmax ≈ 5,17 IU/mg và cùng bậc với hoạt độ riêng. Phép nghịch đảo của Lineweaver–Burk còn khuếch đại sai số ở nồng độ cơ chất thấp, nên hồi quy phi tuyến theo Michaelis–Menten cho ước lượng đáng tin hơn.

## 4. Thảo luận

### 4.1. log P và lớp nước thiết yếu

Quy tắc kinh điển về dung môi cho xúc tác sinh học đến từ Laane et al. (1987). Log P là logarithm hệ số phân bố của dung môi giữa n-octanol và nước, tức thước đo độ kỵ nước: hoạt độ thấp khi log P < 2, trung bình khi log P nằm giữa 2 và 4, cao khi log P > 4. Tương quan này song song với khả năng dung môi kéo đi lớp nước thiết yếu vốn ổn định enzyme.

Cơ chế thường được giải thích thế này: protein cần một lượng nước liên kết trên bề mặt để giữ độ linh động cấu hình, nên trong môi trường gần khan nó bị cứng lại, và dung môi kỵ nước ít kéo lớp nước đó đi hơn dung môi ưa nước (Kumar et al., 2016). Dữ liệu của chế phẩm H3 khớp với mô tả đó. Methanol và ethanol (log P âm) gây mất hoạt độ khi vượt ngưỡng nồng độ, còn cyclohexane, n-hexane và n-heptane (log P 3,4–4,4) làm hoạt độ tăng. Bài báo gói lại thành một câu: enzyme được hoạt hoá trong dung môi có log P > 2,0 (Priyanka et al., 2020).

Có ba chỗ nên nói thẳng để khỏi đọc quá lên.

Thứ nhất, log P là quy tắc thực nghiệm chứ không phải định luật. Hoạt độ còn chịu ảnh hưởng của hằng số điện môi, moment lưỡng cực, khả năng tạo liên kết hydro và độ phân cực hoá, và không tham số đơn lẻ nào dự đoán đáng tin (Kumar et al., 2016).

Thứ hai, dung môi 50 % v/v ở đây không trộn lẫn với nước, nên hệ là hai pha chứ không phải môi trường gần khan: enzyme ở pha nước và chỉ gặp dung môi qua bề mặt phân cách. Lipase vốn có nắp (lid) che hoạt điểm và được hoạt hoá bởi bề mặt kỵ nước, nên hoạt độ tăng có thể chỉ phản ánh nhiều phân tử enzyme ở dạng mở hơn, không phải protein bền hơn.

Thứ ba, trong methanol 20 % v/v, hoạt độ còn lại sau 24 giờ ở 40 °C (91,55 %) lại cao hơn ở 28 °C (80,02 %), ngược với kỳ vọng thông thường. Nhưng ở mốc 1 giờ thứ tự đảo lại đúng chiều quen thuộc: 92,49 ± 2,45 % ở 28 °C so với 78,90 ± 2,65 % ở 40 °C. Trong hai giá trị 24 giờ cũng chỉ 80,02 % được đánh dấu khác biệt có ý nghĩa (p ≤ 0,05). Nghịch lý này nhiều khả năng nằm trong dao động của phép đo, chưa cần tới một cơ chế mới.

### 4.2. Họ lipase và vai trò của Ca²⁺

Muốn đoán một lipase vi khuẩn sẽ cư xử ra sao, bước đầu tiên là xếp nó vào họ. Hệ phân loại tám họ của Arpigny và Jaeger (1999), dựng từ trình tự protein và nucleotide, cho phép dự đoán residue tạo hoạt điểm, cầu disulfide, kiểu tiết protein và nhu cầu foldase chuyên biệt. Lipase thật của *Pseudomonas* nằm trong họ I.

Ở phân họ I.3, cấu trúc lipase từ *Pseudomonas* sp. MIS38 (ký hiệu PML) đã được giải ở cả hai trạng thái. Enzyme có hai nắp: lid1 được neo bởi một ion Ca²⁺ (gọi là Ca1) khi ở dạng mở, còn ở dạng đóng thì vị trí Ca1 không hình thành và lid1 đổi hẳn cấu trúc lẫn vị trí; lid2 cuộn thành kẹp tóc xoắn ở dạng mở và phủ hoạt điểm ở dạng đóng (Angkawidjaja et al., 2007). Kết hợp tinh thể học tia X với mô phỏng động lực phân tử, Ca1 được mô tả như một cái móc: ổn định lid1 ở dạng mở hoàn toàn và khởi động việc mở tiếp lid2 (Angkawidjaja et al., 2010).

```mermaid
flowchart TB
    A["Dạng đóng<br/>lid2 phủ hoạt điểm<br/>không có vị trí Ca1"] --> B["Tiếp xúc bề mặt kỵ nước<br/>(giọt dầu, micelle)"]
    B --> C["Ca²⁺ gắn vào vị trí Ca1<br/>neo lid1 ở dạng mở"]
    C --> D["lid2 mở theo<br/>hoạt điểm Ser–His–Asp lộ ra"]
```

Thí nghiệm đột biến làm rõ vai trò của ba vị trí Ca²⁺ trong vùng xúc tác N của PML: loại Ca1 cho một protein bền như kiểu dại nhưng gần như mất hoàn toàn hoạt tính lipase; loại Ca2 hoặc Ca3 làm T½ giảm khoảng 5 °C, trong đó mất Ca2 kèm giảm hoạt độ còn mất Ca3 thì hoạt độ vẫn đầy đủ (Kuwahara et al., 2008). Ở họ lipase này, Ca²⁺ vừa tham gia cơ chế mở nắp vừa ổn định cấu trúc, nhưng không phải ion xúc tác.

Lipase của *P. brenneri* H3 thì chưa có trình tự gene lẫn dữ liệu khối phổ, nên chưa xếp được vào họ nào, và mọi liên hệ với cơ chế Ca²⁺ của họ I.3 vẫn là giả thuyết. Thứ rút ra được chỉ là một mệnh đề phủ định: một lipase mất hoạt độ khi có EDTA hoàn toàn có thể chỉ phụ thuộc Ca²⁺ về mặt cấu trúc, chứ không dùng kim loại để xúc tác.

### 4.3. "Metalloenzyme": bằng chứng tới đâu

Metalloenzyme, hiểu chặt chẽ, là enzyme có ion kim loại gắn chặt và thiết yếu cho xúc tác. Enzyme chỉ được kim loại làm bền, hoặc cần kim loại để chuyển sang cấu hình hoạt động, không thuộc nhóm đó. Lipase lại là serine hydrolase (Gupta et al., 2004), nên khả năng một ion kim loại thay vai trò của serine nucleophile rất thấp.

Bằng chứng hiện có gồm đúng ba dữ kiện trong Bảng 2, và dữ kiện nào cũng có hơn một cách giải thích.

**EDTA.** Giải thích đơn giản nhất là EDTA chelate Ca²⁺ cấu trúc, đúng kịch bản ở mục 4.2; nhưng ở 10 mM, EDTA cũng có thể tác động lên nhũ tương cơ chất. Bộ thí nghiệm phân biệt gồm ba phần: khảo sát theo dải nồng độ thay vì một điểm, tái bổ sung Ca²⁺ dư sau khi ủ với EDTA, và định lượng kim loại gắn trên protein bằng ICP-MS. Nếu hoạt độ phục hồi, kết luận đúng là "phụ thuộc Ca²⁺", một tính chất hẹp hơn nhãn metalloenzyme.

**Zn²⁺ và Fe³⁺ ở 10 mM.** Hai muối này đặt ra một vấn đề kỹ thuật ngoài sinh hoá. Fe³⁺ thuỷ phân mạnh ở pH trung tính và tạo kết tủa hydroxide có màu; cả hai ion đều có thể tạo muối ít tan với acid béo giải phóng, mà kết tủa và màu đều can thiệp vào phép đo quang ở 405–410 nm. Đó mới là giả thuyết, chưa có nghiên cứu nào đo trực tiếp mức nhiễu này trong assay p-nitrophenyl ester; cách kiểm là thêm đối chứng không enzyme.

**Điều bài báo không tuyên bố.** Bài báo chỉ nói enzyme "có thể" là metalloenzyme, và chính Bảng 2 ủng hộ cách nói dè dặt đó: CaCl₂ cho 106,03 %, hơn đối chứng khoảng 6 điểm phần trăm và không được đánh dấu có ý nghĩa. Nếu Ca²⁺ thật sự cần cho hoạt độ thì nhiều khả năng các vị trí gắn đã bão hoà sẵn từ môi trường nuôi cấy. Bảng 2 cũng so 13 phụ gia với cùng một đối chứng bằng các t-test riêng lẻ, trong khi thiết kế đó cần ANOVA kèm hậu kiểm Dunnett.

Dữ liệu hiện có đủ cho phát biểu "hoạt độ của chế phẩm phụ thuộc ion kim loại, nhiều khả năng là Ca²⁺", chưa đủ cho phát biểu "enzyme này là metalloenzyme".

### 4.4. Từ 85 % FAME tới nhiên liệu đạt chuẩn

Phần ứng dụng được mô tả gọn: 500 IU lipase (hoạt độ riêng 3,18 IU/mg, tức khoảng 157 mg chế phẩm đông khô) cho 1 g dầu ô liu, lắc 120 vòng/phút ở 40 °C trong 72 giờ, rồi ly tâm tách lớp chứa FAME. Sản phẩm được nhận diện bằng TLC và GC, đối chiếu thời gian lưu với hỗn hợp chuẩn 37 thành phần. Hiệu suất trung bình năm mẻ là 85 % (± 5 %) (Priyanka et al., 2020).

**Tỉ lệ methanol.** Phần phương pháp ghi tỉ lệ mol methanol : dầu là 9 : 1, phần kết quả ghi dầu ô liu : methanol là 1 : 12. Hai con số không khớp nhau, nên ai muốn lặp lại đều phải hỏi tác giả. Lấy con số nào thì lượng methanol cũng vượt xa mức đã kiểm độ bền:

```python
M_dau, d_dau = 885.0, 0.91     # triolein ≈ 885 g/mol; khối lượng riêng dầu ô liu ≈ 0,91 g/mL
M_meoh, d_meoh = 32.04, 0.792

v_dau = M_dau / d_dau          # thể tích 1 mol dầu, mL
v_meoh = 12 * M_meoh / d_meoh  # thể tích 12 mol methanol, mL
print(round(v_meoh / (v_dau + v_meoh) * 100, 1))   # 33.3 % thể tích
```

Ở tỉ lệ mol 1 : 12, methanol chiếm khoảng một phần ba thể tích hỗn hợp, trong khi thí nghiệm độ bền dừng ở 20 % v/v tại 28 °C và 30 % v/v tại 40 °C, nơi hoạt độ còn lại sau 24 giờ chỉ 6,10 %. Vậy mà enzyme vẫn cho 85 % sau 72 giờ trong điều kiện khắc nghiệt hơn mọi điều kiện đã khảo sát. Hoặc phản ứng xong phần lớn trước khi enzyme chết, hoặc pha dầu che chắn enzyme khỏi methanol; không có đường cong theo thời gian nên chưa trả lời được.

**So sánh với chuẩn thương mại.** Bài báo đặt 85 % cạnh Novozym 435 (> 90 %) và *Candida* sp. 99-125 (87 %), nhưng hai con số sau trích từ một tổng quan khác (Tan et al., 2010) với nguyên liệu, lượng enzyme và thời gian khác. Đó là tham chiếu, không phải thí nghiệm song song. Bản thân Novozym 435, lipase B của *Candida antarctica* trên nhựa acrylic, cũng có cả ưu lẫn nhược điểm riêng (Ortiz et al., 2019).

**Bảng 3.** Lipase *Pseudomonas* dùng cho tổng hợp biodiesel: bốn nghiên cứu, bốn mức trưởng thành

| Enzyme | Dạng dùng | Nguyên liệu | Điều kiện | Hiệu suất báo cáo | Tái sử dụng |
| --- | --- | --- | --- | --- | --- |
| *P. brenneri* H3 (Priyanka et al., 2020) | tự do, tinh sạch một phần | dầu ô liu, tỉ lệ mol 1 : 12 | 40 °C, 72 h | 85 ± 5 % (FAME thô) | chưa khảo sát |
| Pflip1a tái tổ hợp từ *P. fluorescens* Pf0-1 (Liu et al., 2017) | cố định trên hạt nano từ tính | hệ không dung môi | 70 °C, 24 h | 80,5 % | còn 82 % hoạt độ sau 10 chu kỳ |
| Amano L-AK từ *P. fluorescens* (Bartha-Vári et al., 2020) | cố định cộng hoá trị trên ống nano carbon | dầu hướng dương | điều kiện tối ưu, 4 h | chuyển hoá > 99 % | giữ > 99 % hoạt độ sau nhiều chu kỳ |
| Lipase *P. cepacia* (Martínez Gil et al., 2022) | cố định trên khung kim loại – hữu cơ biến tính | dầu cọ | — | > 90 % | — |

Bảng này không nói enzyme H3 kém hơn. Nó cho thấy ba nghiên cứu kia đã đi thêm hai bước: cố định hoá và đo tái sử dụng. Enzyme tự do khó thu hồi, mà giá enzyme chi phối giá thành (Ranganathan et al., 2008), nên số chu kỳ tái sử dụng thường đáng hỏi hơn hiệu suất mẻ đầu.

**Tiêu chuẩn nhiên liệu.** Theo bảng tóm tắt EN 14214, biodiesel thương phẩm phải có hàm lượng ester ≥ 96,5 % m/m (phương pháp EN 14103), glycerol tổng ≤ 0,25 % m/m và methanol dư ≤ 0,20 % m/m (DieselNet, 2024). Con số 85 % của sản phẩm thô còn cách ngưỡng đó khá xa, và có một khác biệt quan trọng hơn: EN 14103 là phương pháp GC có chuẩn nội để *định lượng*, còn nghiên cứu H3 dùng GC để *nhận diện* thành phần theo thời gian lưu. Nhận diện không cho ra phần trăm khối lượng.

**Một dấu hỏi trong bảng thành phần.** Bảng thành phần FAME của sản phẩm liệt kê linoleic acid C18:2n6c chiếm 40,41 % diện tích pic và nervonic acid C24:1n9 chiếm 38,97 %, trong khi không pic nào được gán cho oleic acid C18:1. Theo tiêu chuẩn Codex, oleic acid chiếm 55,0–83,0 % tổng methyl ester của dầu ô liu, linoleic acid 3,5–21,0 %, và bảng tiêu chuẩn không có dòng nào cho C24:1 (FAO/WHO Codex Alimentarius, 1981/1989). Thành phần sản phẩm như vậy không khớp với nguyên liệu, và cách giải thích khả dĩ nhất là nhận diện pic chỉ bằng thời gian lưu trên một cột thì chưa đủ tin. Ai lặp lại thí nghiệm này nên tính tới GC-MS ngay từ đầu.

## 5. Khoảng trống và những thí nghiệm nên làm tiếp

Phần phê bình trên chuyển thành danh sách việc, mỗi dòng vừa tầm một khoá luận.

**Bảng 4.** Khoảng trống, thí nghiệm đề xuất và kết quả mong đợi

| Khoảng trống | Thí nghiệm | Kết luận rút ra được |
| --- | --- | --- |
| Chưa biết trình tự và họ lipase | PCR gene lipase và giải trình tự, hoặc LC-MS/MS | xếp họ theo Arpigny & Jaeger (1999) |
| Độ sạch mới 2,26 lần | sắc ký kỵ nước hoặc lọc gel; SDS-PAGE kèm zymogram | hoạt độ đến từ một hay nhiều protein |
| "Metalloenzyme" dựa trên một điểm EDTA | dải nồng độ EDTA; tái bổ sung Ca²⁺; ICP-MS | phân biệt phụ thuộc Ca²⁺ với kim loại xúc tác |
| Nhiễu có thể có của Zn²⁺ và Fe³⁺ | đối chứng không enzyme; đối chứng p-nitrophenol chuẩn | ức chế thật hay nhiễu đo quang |
| t½ mới đo ở một nhiệt độ | đường cong bất hoạt ở 50, 60, 65 và 70 °C | kiểm mô hình bậc nhất |
| Độ bền methanol chưa đo ở tỉ lệ phản ứng | ủ ở đúng tỉ lệ của phản ứng FAME; thêm methanol từng bước | enzyme sống được bao lâu trong điều kiện thật |
| FAME chưa định lượng theo chuẩn | GC có chuẩn nội theo EN 14103; đường cong theo thời gian | so được với ngưỡng 96,5 % m/m |
| Chưa cố định hoá, chưa tái sử dụng | cố định trên chất mang xốp; đo qua ít nhất 5 chu kỳ | chi phí enzyme trên mỗi kg biodiesel |

Trên bậc thang từ sàng lọc định tính tới thử pilot, lipase *P. brenneri* H3 mới qua bậc proof-of-concept quy mô gam: vị trí bình thường của một bài báo mô tả enzyme mới.

## 6. Câu hỏi thường gặp

**log P bao nhiêu thì dung môi an toàn cho enzyme?** Theo quy tắc của Laane et al. (1987), log P < 2 thường làm xúc tác sinh học kém, 2–4 là vùng khó đoán, > 4 thường tốt. Đây là quy tắc kinh nghiệm, không thay được thí nghiệm trên chính enzyme của bạn.

**Biodiesel enzyme khác biodiesel xúc tác kiềm ở điểm nào?** Xúc tác kiềm nhanh, rẻ, chuyển hoá cao, nhưng acid béo tự do trong nguyên liệu tạo xà phòng nên nó kén dầu sạch. Lipase chạy ở nhiệt độ thấp hơn, chịu được nguyên liệu nhiều acid béo tự do và cho glycerol sạch hơn. Cái giá là tiền enzyme và tốc độ: phản ứng tính bằng giờ đến ngày thay vì phút (Ranganathan et al., 2008).

**Hiệu suất FAME 85 % đã là biodiesel chưa?** Chưa. EN 14214 yêu cầu hàm lượng ester ≥ 96,5 % m/m đo theo EN 14103, cùng giới hạn về glycerol tổng và methanol dư (DieselNet, 2024); sản phẩm thô cần tinh chế và định lượng lại trước khi so với tiêu chuẩn.

**Vì sao phải cố định enzyme trước khi tính chuyện dùng thật?** Enzyme tự do nằm lẫn trong hỗn hợp phản ứng, thu hồi tốn kém, nên thực tế chỉ dùng được một lần. Khi giá enzyme chi phối giá thành biodiesel, con số đáng hỏi là số chu kỳ tái sử dụng chứ không phải hiệu suất mẻ đầu: lipase của *P. fluorescens* Pf0-1 cố định trên hạt nano từ tính còn giữ 82 % hoạt độ sau 10 chu kỳ (Liu et al., 2017).

**Muốn bắt đầu một đề tài lipase – biodiesel thì nên đo gì trước?** Đo t½ ở vài nhiệt độ và độ bền trong methanol ở đúng tỉ lệ của phản ứng; hai phép đo đó rẻ hơn nhiều một chuỗi thí nghiệm transesterification.

## 7. Kết luận

Lipase ngoại bào của *Pseudomonas brenneri* H3 có hồ sơ đặc tính đáng nghiên cứu tiếp: bền pH rộng sau 24 giờ, hơn 80 % hoạt độ sau 45 phút ở 70 °C, chịu methanol tới 20 % v/v, tăng hoạt độ trong dung môi log P cao, tất cả với ba lần lặp và độ lệch chuẩn ghi rõ.

Khoảng cách nằm ở chỗ khác. Chế phẩm mới tinh sạch 2,26 lần nên chưa rõ hoạt độ đến từ đâu; chưa có trình tự nên không xếp được họ lipase; nhãn metalloenzyme dựa trên một thiết kế chưa phân biệt được kim loại xúc tác với Ca²⁺ cấu trúc; và 85 % FAME là kết quả nhận diện chứ chưa phải định lượng theo tiêu chuẩn, trên enzyme tự do chưa từng được tái sử dụng.

Ba câu hỏi này dùng lại được cho bất kỳ enzyme mới nào. Con số vừa đọc là dữ liệu đo được, suy luận hay giả thuyết? Nó đo trong điều kiện nào, so với đối chứng nào? Và nó đứng ở đâu so với tiêu chuẩn sản phẩm, chứ không phải so với một con số trong bài báo khác? Khoảng cách giữa 85 % và 96,5 % chính là phần việc còn lại.

## Tài liệu tham khảo

Angkawidjaja, C., Matsumura, H., Koga, Y., Takano, K., & Kanaya, S. (2010). X-ray crystallographic and MD simulation studies on the mechanism of interfacial activation of a family I.3 lipase with two lids. *Journal of Molecular Biology, 400*(1), 82–95. https://doi.org/10.1016/j.jmb.2010.04.051

Angkawidjaja, C., You, D.-J., Matsumura, H., Kuwahara, K., Koga, Y., Takano, K., & Kanaya, S. (2007). Crystal structure of a family I.3 lipase from *Pseudomonas* sp. MIS38 in a closed conformation. *FEBS Letters, 581*(26), 5060–5064. https://doi.org/10.1016/j.febslet.2007.09.048

Arpigny, J. L., & Jaeger, K.-E. (1999). Bacterial lipolytic enzymes: Classification and properties. *Biochemical Journal, 343*(1), 177–183. https://doi.org/10.1042/bj3430177

Bartha-Vári, J. H., Moisă, M. E., Bencze, L. C., Irimie, F. D., Paizs, C., & Toșa, M. I. (2020). Efficient biodiesel production catalyzed by nanobioconjugate of lipase from *Pseudomonas fluorescens*. *Molecules, 25*(3), 651. https://doi.org/10.3390/molecules25030651

DieselNet. (2024). *EU: Fuels — Biodiesel (EN 14214)*. https://dieselnet.com/standards/eu/fuel_biodiesel.php

FAO/WHO Codex Alimentarius. (1989). *Codex standard for olive oil, virgin and refined, and for refined olive-pomace oil* (CODEX STAN 33-1981, Rev. 1-1989). https://www.fao.org/4/y2774e/y2774e04.htm

Gupta, R., Gupta, N., & Rathi, P. (2004). Bacterial lipases: An overview of production, purification and biochemical properties. *Applied Microbiology and Biotechnology, 64*(6), 763–781. https://doi.org/10.1007/s00253-004-1568-8

Kouker, G., & Jaeger, K.-E. (1987). Specific and sensitive plate assay for bacterial lipases. *Applied and Environmental Microbiology, 53*(1), 211–213. https://doi.org/10.1128/aem.53.1.211-213.1987

Kumar, A., Dhar, K., Kanwar, S. S., & Arora, P. K. (2016). Lipase catalysis in organic solvents: Advantages and applications. *Biological Procedures Online, 18*, 2. https://doi.org/10.1186/s12575-016-0033-2

Kuwahara, K., Angkawidjaja, C., Matsumura, H., Koga, Y., Takano, K., & Kanaya, S. (2008). Importance of the Ca²⁺-binding sites in the N-catalytic domain of a family I.3 lipase for activity and stability. *Protein Engineering, Design & Selection, 21*(12), 737–744. https://doi.org/10.1093/protein/gzn057

Laane, C., Boeren, S., Vos, K., & Veeger, C. (1987). Rules for optimization of biocatalysis in organic solvents. *Biotechnology and Bioengineering, 30*(1), 81–87. https://doi.org/10.1002/bit.260300112

Liu, W., Li, M., & Yan, Y. (2017). Heterologous expression and characterization of a new lipase from *Pseudomonas fluorescens* Pf0-1 and used for biodiesel production. *Scientific Reports, 7*, 15711. https://doi.org/10.1038/s41598-017-16036-7

Martínez Gil, J. M., Reyes, R. V., Bastidas-Barranco, M., Giraldo, L., & Moreno-Piraján, J. C. (2022). Biodiesel production from transesterification with lipase from *Pseudomonas cepacia* immobilized on modified structured metal organic materials. *ACS Omega, 7*(46), 41882–41896. https://doi.org/10.1021/acsomega.2c02873

National Center for Biotechnology Information. (2026). *PubChem compound summaries*: methanol (CID 887), ethanol (CID 702), cyclohexane (CID 8078), hexane (CID 8058), heptane (CID 8900). https://pubchem.ncbi.nlm.nih.gov/

Ortiz, C., Ferreira, M. L., Barbosa, O., dos Santos, J. C. S., Rodrigues, R. C., Berenguer-Murcia, Á., Briand, L. E., & Fernandez-Lafuente, R. (2019). Novozym 435: The "perfect" lipase immobilized biocatalyst? *Catalysis Science & Technology, 9*(10), 2380–2420. https://doi.org/10.1039/C9CY00415G

Priyanka, P., Kinsella, G., Henehan, G. T., & Ryan, B. J. (2019). Isolation, purification and characterization of a novel solvent stable lipase from *Pseudomonas reinekei*. *Protein Expression and Purification, 153*, 121–130. https://doi.org/10.1016/j.pep.2018.08.007

Priyanka, P., Kinsella, G. K., Henehan, G. T., & Ryan, B. J. (2020). Isolation and characterization of a novel thermo-solvent-stable lipase from *Pseudomonas brenneri* and its application in biodiesel synthesis. *Biocatalysis and Agricultural Biotechnology, 29*, 101806. https://doi.org/10.1016/j.bcab.2020.101806 (toàn văn mở: https://arrow.tudublin.ie/schfsehart/380)

Ranganathan, S. V., Narasimhan, S. L., & Muthukumar, K. (2008). An overview of enzymatic production of biodiesel. *Bioresource Technology, 99*(10), 3975–3981. https://doi.org/10.1016/j.biortech.2007.04.060

Salihu, A., & Alam, M. Z. (2015). Solvent tolerant lipases: A review. *Process Biochemistry, 50*(1), 86–96. https://doi.org/10.1016/j.procbio.2014.10.019

Tan, T., Lu, J., Nie, K., Deng, L., & Wang, F. (2010). Biodiesel production with immobilized lipase: A review. *Biotechnology Advances, 28*(5), 628–634. https://doi.org/10.1016/j.biotechadv.2010.05.012
