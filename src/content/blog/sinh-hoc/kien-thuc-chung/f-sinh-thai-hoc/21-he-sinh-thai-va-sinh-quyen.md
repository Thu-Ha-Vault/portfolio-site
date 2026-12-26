---
title: >-
  Hệ sinh thái và sinh quyển: quy tắc 10%, tháp sinh thái và chu trình carbon,
  nitrogen
type: article
tags:
  - article
  - biology
  - ecology
  - ecosystem-energetics
  - biogeochemical-cycles
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 21 - Hệ sinh thái và sinh
  quyển.md
url: /blog/he-sinh-thai-va-sinh-quyen/
topic: biology
updated: '2026-12-07'
date: '2026-12-07'
status: draft
order: 21
translationUrl: /en/blog/he-sinh-thai-va-sinh-quyen/
translationTitle: >-
  Ecosystems and the Biosphere: The 10% Rule, Ecological Pyramids, Carbon and
  Nitrogen
description: >-
  Hệ sinh thái và sinh quyển: quy tắc 10% chỉ là trung bình, cách tính hiệu suất
  sinh thái, tháp lộn ngược, số đo CO₂ 2025 và chu trình nitrogen.
isIndex: false
---
Hệ sinh thái là quần xã sinh vật cùng sinh cảnh nơi chúng sống; sinh quyển là tập hợp mọi hệ sinh thái trên Trái Đất, nơi năng lượng chảy một chiều còn vật chất quay vòng. "Quy tắc 10%" nói mỗi bậc dinh dưỡng chỉ chuyển khoảng một phần mười năng lượng lên bậc trên. Đó là một giá trị trung bình làm tròn, còn hiệu suất đo được ở các hệ sinh thái thật dao động đáng kể (Eddy et al., 2021). Bài giải thích ngân sách năng lượng của một bậc, ba loại tháp sinh thái và hai chu trình carbon, nitrogen bằng số đo, ví dụ CO₂ toàn cầu 425,63 ppm năm 2025 (sơ bộ) so với khoảng 278 ppm năm 1750, kèm bài tập tính và code Python chạy được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Năng lượng ăn vào I = A + F (đồng hoá + phân); A = R + P (hô hấp + sản lượng).
- Hiệu suất chuyển giao = tiêu thụ × đồng hoá × sản xuất; "10%" là trung bình, không phải hằng số.
- Tháp năng lượng đo dòng chảy nên luôn đáy rộng; tháp sinh khối và tháp số lượng đo lượng tồn tại nên có thể lộn ngược.
- CO₂ khí quyển tăng từ 338,91 ppm (1980) lên 425,63 ppm (2025, sơ bộ); con người hiện tạo ra khoảng một nửa lượng nitrogen được cố định mới mỗi năm.

</div>

## 1. Hệ sinh thái và sinh quyển là gì

**Hệ sinh thái (ecosystem)** gồm quần xã sinh vật và **sinh cảnh (biotope)**, tức môi trường vô sinh nơi quần xã sống. Một ao cá, một cánh rừng hay một thửa ruộng đều là hệ sinh thái: mỗi nơi có sinh vật, có môi trường và có trao đổi giữa hai bên. Phần quần xã (thành phần loài, quan hệ giữa các loài, diễn thế) thuộc bài [Quần xã sinh vật](/blog/quan-xa-sinh-vat/). Bài này đi tiếp sang năng lượng và vật chất.

Thành phần của một hệ sinh thái chia làm hai nhóm:

- **Thành phần vô sinh**: ánh sáng, nhiệt độ, nước, đất, chất khoáng, các khí (CO₂, O₂, N₂) và chất hữu cơ chết như xác, lá rụng, mùn.
- **Thành phần hữu sinh**, gồm ba nhóm chức năng:
	- **Sinh vật sản xuất (producer)**: sinh vật tự dưỡng. Phần lớn quang hợp (thực vật, tảo, vi khuẩn lam); một số vi khuẩn lấy năng lượng từ phản ứng oxy hoá chất vô cơ, gọi là **hoá tổng hợp (chemosynthesis)**, như vi khuẩn nitrate hoá.
	- **Sinh vật tiêu thụ (consumer)**: sinh vật dị dưỡng, gồm động vật ăn thực vật, động vật ăn thịt, sinh vật kí sinh.
	- **Sinh vật phân giải (decomposer)**: vi khuẩn, nấm và một số động vật không xương sống, biến xác và chất thải thành chất vô cơ.

**Sinh quyển (biosphere)** là toàn bộ phần Trái Đất có sự sống, bao gồm mọi hệ sinh thái cùng các mối trao đổi giữa chúng với khí quyển, thuỷ quyển và thạch quyển (Odum & Barrett, 2004). Về vật chất, sinh quyển gần như kín. Về năng lượng, nó mở: nhận ánh sáng Mặt Trời và toả nhiệt ra không gian.

Nếu chỉ nhớ một câu, hãy nhớ: **năng lượng đi một chiều, vật chất đi vòng**. Năng lượng ánh sáng được sinh vật sản xuất cố định, đi qua các bậc dinh dưỡng rồi thoát ra dưới dạng nhiệt và không quay lại. Carbon, nitrogen, phosphorus và nước thì được lấy từ môi trường rồi trả lại, tạo thành các **chu trình sinh địa hoá (biogeochemical cycle)**.

Hệ sinh thái chia thành hệ **tự nhiên** (rừng, sa mạc, sông hồ, rừng ngập mặn như [Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)) và hệ **nhân tạo** (đồng ruộng, ao nuôi, thành phố). Hệ nhân tạo thường ít loài, chuỗi thức ăn ngắn và cần con người bổ sung phân bón, thức ăn, nhiên liệu.

## 2. Ngân sách năng lượng của một bậc dinh dưỡng

Muốn hiểu "10%" đến từ đâu, cần xem năng lượng đi đâu bên trong **một** bậc dinh dưỡng. Ngân sách năng lượng gồm năm đại lượng, tính theo năng lượng trên diện tích trong một khoảng thời gian, ví dụ kcal/m²/năm (Odum & Barrett, 2004): năng lượng ăn vào (**ingestion, I**), phần thải qua phân vì không được hấp thu (**egestion, F**), phần được hấp thu hay đồng hoá (**assimilation, A**), phần dùng cho hô hấp tế bào rồi toả nhiệt (**respiration, R**) và sản lượng thứ cấp, tức sinh khối mới qua tăng trưởng và sinh sản (**production, P**). Hai phương trình nối chúng:

$$I = A + F \qquad A = R + P$$

```mermaid
flowchart TB
    I["Năng lượng ăn vào (I)"] --> A["Đồng hoá (A)"]
    I --> F["Thải qua phân (F)"]
    A --> R["Hô hấp (R), toả nhiệt"]
    A --> P["Sản lượng (P)"]
    P --> N["Bậc trên ăn"]
    P --> D["Xác, chất rơi rụng: chuỗi mùn bã"]
    F --> D
```

*Sơ đồ ngân sách năng lượng của một bậc dinh dưỡng. Phân và xác không biến mất mà trở thành thức ăn của sinh vật phân giải và động vật ăn mùn bã.*

Chất thải nitrogen như urea, ammonia hay uric acid khác phân. Chúng đến từ chất **đã** được hấp thu, nên thuộc phần A. Một số sách gộp chúng vào F cho đơn giản, vì vậy khi làm bài tính, bạn cần xem tài liệu đang dùng chọn cách nào.

### Ba hiệu suất và cách tính hiệu suất chuyển giao

Nhân ba hiệu suất tách từ các đại lượng trên sẽ ra **hiệu suất chuyển giao (trophic transfer efficiency, TE)**, sách phổ thông gọi là hiệu suất sinh thái:

$$TE = \frac{P_{n+1}}{P_n} = \underbrace{\frac{I_{n+1}}{P_n}}_{\text{tiêu thụ}} \times \underbrace{\frac{A_{n+1}}{I_{n+1}}}_{\text{đồng hoá}} \times \underbrace{\frac{P_{n+1}}{A_{n+1}}}_{\text{sản xuất}}$$

**Hiệu suất tiêu thụ (consumption efficiency)** là phần sản lượng của bậc dưới bị bậc trên ăn. Các hệ sinh thái khác nhau nhiều nhất ở khâu này. Tổng hợp của Cyr và Pace (1993) cho thấy động vật ăn thực vật ở thuỷ vực tiêu thụ trung bình 51% sản lượng sơ cấp hằng năm, cao gấp khoảng ba lần ở hệ trên cạn. Tảo đơn bào gần như bị ăn trọn, còn thân gỗ thì khó tiêu. Cebrian (1999) bổ sung một quy luật: thực vật càng giàu dinh dưỡng thì càng mất nhiều sản lượng cho động vật ăn thực vật và càng ít sản lượng đi vào chuỗi mùn bã.

**Hiệu suất đồng hoá (assimilation efficiency)** là phần thức ăn được hấp thu. Thịt động vật có thành phần gần với cơ thể kẻ săn mồi nên thường dễ tiêu. Thực vật chứa nhiều cellulose và lignin, nên động vật ăn thực vật thường thải qua phân một phần lớn hơn.

**Hiệu suất sản xuất (production efficiency)** là phần năng lượng đồng hoá thành sinh khối mới. Chim và thú tốn nhiều năng lượng để giữ thân nhiệt, nên phần còn lại cho tăng trưởng và sinh sản thường nhỏ hơn ở động vật biến nhiệt như côn trùng, cá. Humphreys (1979) tổng hợp quan hệ sản xuất – hô hấp ở nhiều quần thể động vật; không có một tỉ lệ hô hấp chung cho mọi loài.

### Đọc lại một sơ đồ giản lược

Khi ôn tập, bạn có thể gặp cách tóm tắt: "năng lượng của một bậc = 70% hô hấp + 10% bài tiết + 10% rơi rụng + 10% lên bậc trên". Cách này dễ nhớ, nhưng nó cộng bốn đại lượng khác loại. Bảng 1 đặt từng phần cạnh đại lượng chuẩn.

**Bảng 1.** Sơ đồ giản lược và đại lượng chuẩn tương ứng

| Phần trong sơ đồ giản lược | Đại lượng chuẩn | Cần lưu ý |
|---|---|---|
| 70% hô hấp | R | R thường tính trên A, không phải trên toàn bộ năng lượng của bậc; tỉ lệ khác nhau giữa động vật hằng nhiệt và biến nhiệt |
| 10% bài tiết | F (phân) và chất thải nitrogen | Phân là phần chưa hấp thu; urea, ammonia là phần đã hấp thu rồi thải ra. Hai dòng khác nhau |
| 10% rơi rụng | Một phần P (lá rụng, lông, xác) | Không mất khỏi hệ: đi vào chuỗi thức ăn mùn bã |
| 10% lên bậc trên | TE = P₍ₙ₊₁₎ / Pₙ | Là tỉ số giữa hai bậc, không phải một phần ngang hàng với ba phần còn lại |

Hãy đọc "70/10/10/10" như **một ví dụ minh hoạ** cho dễ nhớ, không phải quy luật đo được.

### Bài tập: cùng 10%, nhiều con đường

Đoạn code dưới đây nhân ba hiệu suất **giả định** (chỉ để luyện tính) để thấy TE có thể ra 5%, 10% hay 20% tuỳ tổ hợp.

```python
# Hiệu suất chuyển giao = hiệu suất tiêu thụ × hiệu suất đồng hoá × hiệu suất sản xuất
# Các giá trị dưới đây là GIẢ ĐỊNH để minh hoạ, không đo từ hệ sinh thái thật.
to_hop = {
    "A": (0.25, 0.80, 0.25),
    "B": (0.50, 0.50, 0.40),
    "C": (0.50, 0.80, 0.50),
    "D": (0.10, 0.50, 0.10),
}
for ten, (ce, ae, pe) in to_hop.items():
    te = ce * ae * pe
    print(f"Tổ hợp {ten}: CE={ce:.0%}, AE={ae:.0%}, PE={pe:.0%} -> TE={te:.1%}")

# Năng lượng tới bậc 5 khi bậc 1 có 1 000 000 kcal/m²/năm
for te in (0.05, 0.10, 0.15, 0.20):
    print(f"TE={te:.0%}: bậc 5 nhận {1_000_000 * te**4:,.0f} kcal/m²/năm")
```

Kết quả: A cho 5,0%, B cho 10,0%, C cho 20,0%, D chỉ 0,5%. Tổ hợp A đồng hoá tới 80% mà vẫn chỉ ra 5%, vì phần bị ăn và phần thành sinh khối đều thấp. Khâu nào thấp cũng kéo cả tích xuống. Hai lỗi hay gặp: cộng các hiệu suất thay vì nhân, và lấy năng lượng ăn vào của hai bậc chia cho nhau.

## 3. "Quy tắc 10%" trước dữ liệu

### Từ hồ Cedar Bog đến con số làm tròn

Năm 1942, tạp chí *Ecology* đăng bài "The trophic-dynamic aspect of ecology" của Raymond Lindeman. Bài dựa trên nhiều năm nghiên cứu hồ Cedar Bog, một hồ nông ở Minnesota (Mỹ). Lindeman (1942) đề xuất nhìn hệ sinh thái như các **ngăn năng lượng** xếp theo bậc dinh dưỡng, rồi so sản lượng của mỗi bậc với bậc ngay dưới nó. Tỉ số đó ngày nay gọi là hiệu suất Lindeman, tiền thân của TE ở mục 2.

"10%" không phải hằng số Lindeman tìm ra. Nó là giá trị trung bình được làm tròn qua nhiều nghiên cứu về sau. Pauly và Christensen (1995) gán bậc dinh dưỡng cho các nhóm cá đánh bắt dựa trên 48 mô hình dinh dưỡng đã công bố của các hệ thuỷ sinh, ước lại từ đó hiệu suất chuyển giao trung bình 10%, rồi tính ngược lượng sản lượng sơ cấp cần có để nuôi sản lượng cá đánh bắt. Kết quả: vùng nước trồi, thềm lục địa và nước ngọt cần một phần sản lượng sơ cấp lớn hơn nhiều so với đại dương mở. Ở đây 10% là **giá trị trung bình để ước lượng ở quy mô lớn**, không phải hiệu suất của từng hệ.

### Dữ liệu nói gì về biến thiên

Bài tổng quan của Eddy et al. (2021) về dòng năng lượng qua hệ sinh thái biển đi tới kết luận ngược với hình ảnh "hằng số": hiệu suất chuyển giao rất biến thiên. Các tác giả nêu ba điểm:

1. TE khó đo trực tiếp vì là thuộc tính nổi lên (emergent property) của cả lưới thức ăn.
2. TE thay đổi giữa các vùng sinh thái (biome), bị đánh bắt làm thay đổi và có thể giảm khi khí hậu nóng lên.
3. Sai khác nhỏ ở mỗi bậc được nhân lên qua nhiều bậc, ảnh hưởng lớn tới thức ăn cho kẻ săn mồi đầu bảng và nghề cá.

Điểm thứ ba có thể kiểm ngay bằng phép tính. Nếu bậc 1 có 1 000 000 kcal/m²/năm và hiệu suất giữ nguyên qua bốn lần chuyển giao, bậc 5 nhận 1 000 000 × TE⁴.

**Bảng 2.** Năng lượng tới bậc 5 theo hiệu suất chuyển giao (phép tính minh hoạ)

| Hiệu suất mỗi bậc | Phần tới bậc 5 | Năng lượng tới bậc 5 (kcal/m²/năm) |
|---|---|---|
| 5% | 0,000625% | 6 |
| 10% | 0,01% | 100 |
| 15% | 0,0506% | 506 |
| 20% | 0,16% | 1 600 |

Hiệu suất chỉ tăng gấp đôi từ 5% lên 10%, nhưng năng lượng tới bậc 5 tăng gấp 16 lần. Từ 10% lên 20% lại thêm 16 lần nữa. Hình 1 vẽ cùng phép tính trên thang log.

![Phần năng lượng của sinh vật sản xuất tới được từng bậc với bốn mức hiệu suất cố định](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-1-b83e160d.webp)
*Hình 1. Phần năng lượng của sinh vật sản xuất tới được từng bậc với bốn mức hiệu suất cố định. Đây là phép tính minh hoạ, không phải số đo của một hệ cụ thể.*

### Hệ quả của việc năng lượng hao hụt nhanh

Phép nhân này kéo theo ba hệ quả. Thứ nhất, **chuỗi thức ăn thường ngắn**, ít khi quá 4–5 bậc, vì bậc cao còn quá ít năng lượng. Thứ hai, **ăn ở bậc thấp cần ít sản lượng sơ cấp hơn**: ăn ngũ cốc tốn ít sản lượng thực vật hơn ăn thịt của động vật nuôi bằng ngũ cốc. Thứ ba, **nguồn cá nhạy với hiệu suất**. Nếu TE ở biển giảm khi khí hậu thay đổi, lượng cá khai thác được cũng giảm dù sản lượng sơ cấp không đổi (Eddy et al., 2021).

Vậy câu "mỗi bậc chỉ nhận 10% năng lượng của bậc dưới" nên viết lại là: **hiệu suất chuyển giao giữa hai bậc trung bình khoảng 10%, dao động đáng kể giữa các hệ sinh thái và nhóm sinh vật**.

## 4. Tháp sinh thái: vì sao chỉ tháp năng lượng luôn đứng thẳng

Tháp sinh thái (ecological pyramid) xếp các bậc dinh dưỡng chồng lên nhau, sinh vật sản xuất ở đáy, độ rộng mỗi tầng tỉ lệ với một đại lượng. Có ba loại, và chỗ khác nhau quan trọng nhất là **đơn vị**:

| Loại tháp | Đo cái gì | Đơn vị ví dụ | Có thể lộn ngược? |
|---|---|---|---|
| Tháp số lượng | Số cá thể tại một thời điểm | cá thể/ha | Có |
| Tháp sinh khối | Khối lượng chất sống tại một thời điểm (lượng tồn tại, standing stock) | g/m² chất khô | Có |
| Tháp năng lượng | Năng lượng đi qua mỗi bậc trong một khoảng thời gian (dòng chảy) | kcal/m²/năm | Không, trừ khi hệ nhận năng lượng từ bên ngoài |

Đơn vị tháp năng lượng phải có **cả diện tích và thời gian**. Ghi "calo" mà không kèm "/m²/năm" thì chỉ còn là năng lượng tích trữ tại một lúc, về bản chất gần với tháp sinh khối.

### Tháp số lượng lộn ngược

Ý tưởng "kim tự tháp số lượng" được Elton (1927) đưa ra khi mô tả quần xã động vật: con mồi thường nhỏ và nhiều, kẻ săn mồi lớn và ít. Nhưng đếm cá thể thì bỏ qua kích thước. Một cây cổ thụ nuôi hàng nghìn con sâu, nên tháp có đáy hẹp, giữa rộng. Chuỗi kí sinh còn đảo ngược rõ hơn, vì một vật chủ nuôi nhiều kí sinh trùng.

### Tháp sinh khối lộn ngược ở biển

Gasol et al. (1997) tổng hợp dữ liệu sinh khối của sinh vật phù du biển. Ở vùng biển nghèo dinh dưỡng, sinh khối dị dưỡng (vi khuẩn, động vật nguyên sinh, động vật phù du) có thể lớn hơn sinh khối tự dưỡng, tạo tháp lộn ngược; ở vùng giàu dinh dưỡng, tháp đứng thẳng. Điều này không vi phạm quy luật năng lượng. Phytoplankton nhỏ, sinh sản nhanh và bị ăn gần như ngay khi sinh ra, nên lượng tồn tại tại một thời điểm thấp. Tổng sản lượng chúng tạo ra trong một năm vẫn lớn hơn nhu cầu của bậc trên.

![Ba dạng tháp: tháp năng lượng (dòng chảy), tháp sinh khối đứng thẳng và tháp sinh khối lộn ngược kiểu biển nghèo dinh dưỡng](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-2-0a564fcd.webp)
*Hình 2. Ba dạng tháp: tháp năng lượng (dòng chảy), tháp sinh khối đứng thẳng và tháp sinh khối lộn ngược kiểu biển nghèo dinh dưỡng. Hình minh hoạ, không theo tỉ lệ.*

### Kích thước cơ thể và quy luật mũ 3/4

Trebilco et al. (2013) dùng khung phân bố theo kích thước cơ thể (size spectra) để giải thích hình dạng tháp. Năng lượng hao hụt qua mỗi bậc, và kẻ săn mồi thường lớn hơn con mồi, nên tháp **đáy rộng** phải chiếm ưu thế. Gặp tháp "đỉnh nặng", các tác giả gợi ý xem lại: sinh khối kẻ săn mồi có bị ước quá mức không, hay hệ nhận năng lượng bổ sung từ bên ngoài (subsidy).

Hatton et al. (2015) tổng hợp dữ liệu từ 2260 quần xã, từ thú lớn tới động vật không xương sống, thực vật và sinh vật phù du. Sinh khối kẻ săn mồi tăng chậm hơn sinh khối con mồi theo một quy luật lũy thừa với số mũ gần 3/4. Nếu sinh khối con mồi tăng 10 lần, sinh khối kẻ săn mồi chỉ tăng khoảng 10^0,75 ≈ 5,6 lần. Hệ càng giàu sinh khối thì tháp càng "nặng đáy", cả trên cạn lẫn dưới nước.

## 5. Chu trình carbon bằng số đo

Chu trình carbon có năm dòng chính. **Quang hợp** đưa CO₂ vào chất hữu cơ (xem [Quang hợp và hô hấp ở thực vật](/blog/quang-hop-va-ho-hap-o-thuc-vat/)). **Hô hấp** và **phân giải** trả CO₂ lại môi trường. Một phần carbon bị **chôn vùi** qua thời gian địa chất thành than đá, dầu mỏ, khí đốt, đá vôi. Cuối cùng là **trao đổi khí quyển – đại dương**, khi CO₂ hoà tan vào nước biển rồi thoát ra. Con người thêm dòng thứ sáu: **đốt nhiên liệu hoá thạch và thay đổi sử dụng đất**, đưa carbon bị chôn vùi hàng triệu năm trở lại khí quyển trong vài thế kỷ.

### Quy mô của quang hợp toàn cầu

Field et al. (1998) ghép mô hình sản lượng trên cạn và dưới biển, ước lượng **sản lượng sơ cấp ròng (net primary production, NPP)** của toàn sinh quyển khoảng 104,9 Pg C/năm (1 Pg = 10¹⁵ g = 1 tỉ tấn), với phần đóng góp của đất liền và đại dương gần ngang nhau.

### Nồng độ CO₂ khí quyển

Theo chuỗi trung bình năm toàn cầu của NOAA Global Monitoring Laboratory (2026), nồng độ CO₂ là 338,91 ppm năm 1980, 422,79 ppm năm 2024 và 425,63 ppm năm 2025 (số sơ bộ, có thể được hiệu chỉnh). Báo cáo Global Carbon Budget 2025 cho số khớp với chuỗi này (422,8 ppm năm 2024; 425,6 ppm năm 2025) và cho biết mức năm 2025 cao hơn khoảng 53% so với mức tiền công nghiệp khoảng 278 ppm năm 1750 (Friedlingstein et al., 2026).

![Nồng độ CO₂ trung bình năm toàn cầu 1979–2025, vẽ từ file co2_annmean_gl.txt của NOAA GML (tải ngày 7/12/2026)](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-3-2166ffb6.webp)
*Hình 3. Nồng độ CO₂ trung bình năm toàn cầu 1979–2025, vẽ từ file co2_annmean_gl.txt của NOAA GML (tải ngày 7/12/2026). Giá trị năm 2025 là số sơ bộ.*

Bạn có thể tự tải và tính lại bằng pandas (dòng chú thích trong file bắt đầu bằng `#`):

```python
import pandas as pd

url = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"
co2 = pd.read_csv(url, comment="#", sep=r"\s+", names=["year", "ppm", "unc"])

dau, cuoi = co2.iloc[0], co2.iloc[-1]
print(f"{int(dau.year)}: {dau.ppm:.2f} ppm | {int(cuoi.year)}: {cuoi.ppm:.2f} ppm")
print(f"Tăng {cuoi.ppm - dau.ppm:.2f} ppm trong {int(cuoi.year - dau.year)} năm")

# Mức tăng trung bình mỗi năm theo thập niên
# (bỏ dòng thập niên 1970: chỉ có năm 1979 nên chưa tính được mức tăng)
co2["tang"] = co2.ppm.diff()
co2["thap_nien"] = (co2.year // 10) * 10
print(co2.groupby("thap_nien").tang.mean().dropna().round(2))
```

Với file tải ngày 7/12/2026, code in ra mức tăng 88,78 ppm từ 1979 (336,85 ppm) đến 2025. Mức tăng trung bình mỗi năm là 1,59 ppm ở thập niên 1980, 1,50 ở thập niên 1990, 1,87 ở thập niên 2000, 2,36 ở thập niên 2010 và 2,59 ppm trong 2020–2025. CO₂ tăng ngày càng nhanh. Khi bạn tải lại, số năm cuối có thể khác vì NOAA hiệu chỉnh dữ liệu sơ bộ.

### Ngân sách carbon: CO₂ phát thải đi đâu

Global Carbon Budget theo dõi hằng năm lượng carbon con người thải ra và nơi nó đến. Bảng 3 lấy số năm 2024.

**Bảng 3.** Ngân sách carbon toàn cầu năm 2024 (Friedlingstein et al., 2026)

| Thành phần | GtC/năm |
|---|---|
| Phát thải từ nhiên liệu hoá thạch | 10,3 |
| Phát thải từ thay đổi sử dụng đất | 1,3 |
| Tăng thêm trong khí quyển | 7,9 |
| Đại dương hấp thụ | 3,4 |
| Đất liền hấp thụ | 1,9 |
| Mất cân bằng ngân sách | −1,7 |

Tổng phát thải là 11,6 GtC. Khí quyển giữ 7,9 GtC; đại dương và đất liền hấp thụ 5,3 GtC. Mất cân bằng ngân sách là phần các ước lượng độc lập chưa khớp nhau, nghĩa là các số này có sai số. Tính ra, đại dương hấp thụ gần 30% tổng phát thải năm 2024 (3,4 trên 11,6 GtC). Báo cáo cũng ước tính phát thải từ nhiên liệu hoá thạch năm 2025 tăng khoảng 1,0% so với 2024.

Vì sinh quyển hút lại một phần đáng kể CO₂ phát thải, phục hồi rừng được xem là một cách tăng lưu trữ carbon (xem [tái sinh tự nhiên có hỗ trợ (ANR)](/blog/introduction-to-anr/)).

## 6. Chu trình nitrogen: vi sinh vật là người gác cổng

Nitrogen là thành phần của amino acid, protein và nucleic acid. Kho nitrogen lớn nhất là khí N₂ trong khí quyển, nhưng hầu hết sinh vật không dùng được N₂ trực tiếp. Chúng cần dạng dễ dùng hơn như ammonium (NH₄⁺) và nitrate (NO₃⁻) (Kuypers et al., 2018). Phá liên kết ba bền vững của N₂ là việc chỉ một số vi sinh vật làm được.

### Cố định nitrogen

Các vi sinh vật **cố định nitrogen** có enzyme **nitrogenase**, khử N₂ thành NH₃ (Kuypers et al., 2018). Ba nhóm hay được nhắc tới:

- **Rhizobium** cộng sinh trong nốt sần rễ cây họ Đậu.
- **Frankia**, một xạ khuẩn, cộng sinh với một số cây không thuộc họ Đậu, tạo nốt sần kiểu actinorhiza.
- **Vi khuẩn sống tự do** trong đất và nước, cùng vi khuẩn lam ở ruộng lúa và đại dương.

### Mạng chuyển hoá nitrogen

Kuypers et al. (2018) mô tả chuyển hoá nitrogen như **một mạng phản ứng** do nhiều nhóm vi sinh vật thực hiện, chứ không phải một vòng tròn đơn giản. Các bước chính:

1. **Cố định**: N₂ → NH₃/NH₄⁺.
2. **Nitrate hoá (nitrification)**: NH₄⁺ → NO₂⁻ → NO₃⁻, do vi khuẩn và archaea hoá tổng hợp thực hiện.
3. **Đồng hoá**: thực vật hấp thụ NH₄⁺ và NO₃⁻ để tổng hợp amino acid (xem [Trao đổi nước và khoáng ở thực vật](/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/)).
4. **Amon hoá**: sinh vật phân giải biến nitrogen hữu cơ trong xác và chất thải trở lại NH₄⁺.
5. **Phản nitrate hoá (denitrification)**: trong điều kiện thiếu oxy, NO₃⁻ bị khử thành N₂O và N₂, trả nitrogen về khí quyển.
6. **Anammox**: NH₄⁺ phản ứng với NO₂⁻ tạo N₂ trong môi trường thiếu oxy.

```mermaid
flowchart TB
    N2["N₂ khí quyển"] -->|"Cố định: Rhizobium, Frankia, vi khuẩn lam"| NH4["NH₄⁺"]
    NH4 -->|"Nitrate hoá: vi khuẩn, archaea"| NO3["NO₂⁻ → NO₃⁻"]
    NH4 --> ORG["N hữu cơ trong sinh vật"]
    NO3 -->|"Đồng hoá ở thực vật"| ORG
    ORG -->|"Amon hoá: sinh vật phân giải"| NH4
    NO3 -->|"Phản nitrate hoá, anammox"| N2
```

*Sơ đồ rút gọn chu trình nitrogen. Mũi tên anammox thực tế dùng cả NH₄⁺ và NO₂⁻.*

### Con người và dòng nitrogen toàn cầu

Fowler et al. (2013) ước lượng tổng lượng nitrogen được cố định mỗi năm trên toàn cầu khoảng 413 Tg N, trong đó khoảng 210 Tg N, tức gần một nửa, do hoạt động của con người. Riêng cố định sinh học ở biển khoảng 140 Tg N/năm. Galloway et al. (2008) gọi đây là sự biến đổi chu trình nitrogen với tốc độ chưa từng có. Nó kéo theo nhiều vấn đề môi trường, trong khi nhiều vùng trên thế giới vẫn thiếu phân đạm cho cây trồng. Canfield et al. (2010) đặt thay đổi này vào lịch sử tiến hoá lâu dài của chu trình nitrogen, vốn do vi sinh vật định hình.

### Chu trình khí và chu trình lắng đọng

Chu trình sinh địa hoá thường chia làm hai kiểu (Odum & Barrett, 2004). **Chu trình khí** như carbon, nitrogen có kho chính trong khí quyển hoặc đại dương nên quay vòng tương đối nhanh. **Chu trình lắng đọng** như phosphorus có kho chính trong đá và trầm tích, gần như không có pha khí. Phosphorus đã lắng xuống đáy biển phải qua thời gian địa chất mới trở lại đất liền. Chu trình nước nối các chu trình này, vì nước mang chất hoà tan đi khắp sinh quyển.

## 7. Tài nguyên thiên nhiên và phục hồi hệ sinh thái

**Bảng 4.** Ba dạng tài nguyên thiên nhiên, chia theo khả năng tự phục hồi

| Dạng tài nguyên | Ví dụ | Cách sử dụng hợp lý |
|---|---|---|
| Không tái sinh | Nhiên liệu hoá thạch, kim loại, khoáng sản | Hạn chế, khai thác có kế hoạch, tái chế |
| Tái sinh | Nước sạch, đất, rừng, nguồn cá | Khai thác chậm hơn tốc độ phục hồi |
| Vĩnh cửu | Năng lượng mặt trời, gió, thuỷ triều | Ưu tiên dùng thay nhiên liệu hoá thạch, tính cả đất và vật liệu để khai thác |

Tài nguyên "tái sinh" chỉ tái sinh khi bị khai thác chậm hơn tốc độ phục hồi: nguồn cá bị đánh bắt quá mức hay rừng bị chặt trắng có thể không tự hồi phục.

Phục hồi hệ sinh thái đưa tài nguyên tái sinh trở lại trạng thái tự duy trì. Hướng dẫn tái sinh tự nhiên có hỗ trợ của Learning for Nature (2026) nhấn mạnh rằng nhiều hệ suy thoái vẫn tự phục hồi được nếu gỡ bỏ rào cản tái sinh, với mục tiêu khôi phục cấu trúc, chức năng và đa dạng loài ở quy mô cảnh quan (xem [ANR và phục hồi hệ sinh thái](/blog/integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/)). Rừng ngập mặn ven biển là ví dụ gần gũi ở Việt Nam ([Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)).

## 8. Kết luận: học "10%" thế nào cho đúng

Ba ý nên mang theo:

1. **10% là trung bình, không phải hằng số.** Dùng để ước lượng nhanh thì hợp lý; so hai hệ thì cần số đo của từng hệ.
2. **Tháp năng lượng là dòng chảy, tháp sinh khối là lượng tồn tại**, nên chỉ tháp sinh khối và số lượng có thể lộn ngược.
3. **Chu trình carbon và nitrogen nên học kèm số đo và vi sinh vật**, vì con người đang thay đổi cả hai ở quy mô toàn cầu.

Lần tới gặp bài tập về hiệu suất sinh thái, hãy viết rõ ba hiệu suất rồi nhân, và kiểm tra đơn vị của tháp trước khi kết luận nó "đứng" hay "lộn".

Bài tiếp theo chuyển từ quy mô sinh quyển xuống quy mô một cây: cây hút nước, NH₄⁺ và NO₃⁻ như thế nào, trong [Trao đổi nước và khoáng ở thực vật](/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/).

## Câu hỏi thường gặp

**Vì sao chuỗi thức ăn thường chỉ có 4–5 bậc?** Vì năng lượng giảm theo cấp số nhân. Với hiệu suất 10%, bậc 5 chỉ nhận 0,01% năng lượng của sinh vật sản xuất, không đủ nuôi thêm một quần thể ở bậc trên.

**Nồng độ CO₂ hiện nay là bao nhiêu?** Trung bình toàn cầu năm 2025 là 425,63 ppm (NOAA, số sơ bộ), tăng từ 338,91 ppm năm 1980.

## Tài liệu tham khảo

Canfield, D. E., Glazer, A. N., & Falkowski, P. G. (2010). The evolution and future of Earth's nitrogen cycle. *Science, 330*(6001), 192–196. https://doi.org/10.1126/science.1186120

Cebrian, J. (1999). Patterns in the fate of production in plant communities. *The American Naturalist, 154*(4), 449–468. https://doi.org/10.1086/303244

Cyr, H., & Pace, M. L. (1993). Magnitude and patterns of herbivory in aquatic and terrestrial ecosystems. *Nature, 361*(6408), 148–150. https://doi.org/10.1038/361148a0

Eddy, T. D., Bernhardt, J. R., Blanchard, J. L., Cheung, W. W. L., Colléter, M., du Pontavice, H., Fulton, E. A., Gascuel, D., Kearney, K. A., Petrik, C. M., Roy, T., Rykaczewski, R. R., Selden, R., Stock, C. A., Wabnitz, C. C. C., & Watson, R. A. (2021). Energy flow through marine ecosystems: Confronting transfer efficiency. *Trends in Ecology & Evolution, 36*(1), 76–86. https://doi.org/10.1016/j.tree.2020.09.006

Elton, C. S. (1927). *Animal ecology*. Sidgwick & Jackson.

Field, C. B., Behrenfeld, M. J., Randerson, J. T., & Falkowski, P. (1998). Primary production of the biosphere: Integrating terrestrial and oceanic components. *Science, 281*(5374), 237–240. https://doi.org/10.1126/science.281.5374.237

Fowler, D., Coyle, M., Skiba, U., Sutton, M. A., Cape, J. N., Reis, S., Sheppard, L. J., Jenkins, A., Grizzetti, B., Galloway, J. N., Vitousek, P., Leach, A., Bouwman, A. F., Butterbach-Bahl, K., Dentener, F., Stevenson, D., Amann, M., & Voss, M. (2013). The global nitrogen cycle in the twenty-first century. *Philosophical Transactions of the Royal Society B: Biological Sciences, 368*(1621), 20130164. https://doi.org/10.1098/rstb.2013.0164

Friedlingstein, P., O'Sullivan, M., Jones, M. W., Andrew, R. M., Bakker, D. C. E., Hauck, J., Landschützer, P., Le Quéré, C., Li, H., Luijkx, I. T., Peters, G. P., Peters, W., Pongratz, J., Schwingshackl, C., Sitch, S., Canadell, J. G., Ciais, P., Aas, K., Alin, S. R., . . . Zeng, J. (2026). Global Carbon Budget 2025. *Earth System Science Data, 18*(5), 3211–3288. https://doi.org/10.5194/essd-18-3211-2026

Galloway, J. N., Townsend, A. R., Erisman, J. W., Bekunda, M., Cai, Z., Freney, J. R., Martinelli, L. A., Seitzinger, S. P., & Sutton, M. A. (2008). Transformation of the nitrogen cycle: Recent trends, questions, and potential solutions. *Science, 320*(5878), 889–892. https://doi.org/10.1126/science.1136674

Gasol, J. M., del Giorgio, P. A., & Duarte, C. M. (1997). Biomass distribution in marine planktonic communities. *Limnology and Oceanography, 42*(6), 1353–1363. https://doi.org/10.4319/lo.1997.42.6.1353

Hatton, I. A., McCann, K. S., Fryxell, J. M., Davies, T. J., Smerlak, M., Sinclair, A. R. E., & Loreau, M. (2015). The predator-prey power law: Biomass scaling across terrestrial and aquatic biomes. *Science, 349*(6252), aac6284. https://doi.org/10.1126/science.aac6284

Humphreys, W. F. (1979). Production and respiration in animal populations. *Journal of Animal Ecology, 48*(2), 427–453. https://doi.org/10.2307/4171

Kuypers, M. M. M., Marchant, H. K., & Kartal, B. (2018). The microbial nitrogen-cycling network. *Nature Reviews Microbiology, 16*(5), 263–276. https://doi.org/10.1038/nrmicro.2018.9

Learning for Nature. (2026). *Lesson 12: Integrating ANR with ecosystem restoration and biodiversity conservation*. https://www.learningfornature.org/en/topic/lesson-12-integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

NOAA Global Monitoring Laboratory. (2026). *Global annual mean CO₂* [Data set, file co2_annmean_gl.txt, tạo ngày 19/11/2026, tải ngày 7/12/2026]. https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt

Odum, E. P., & Barrett, G. W. (2004). *Fundamentals of ecology* (5th ed.). Brooks Cole.

Pauly, D., & Christensen, V. (1995). Primary production required to sustain global fisheries. *Nature, 374*(6519), 255–257. https://doi.org/10.1038/374255a0

Trebilco, R., Baum, J. K., Salomon, A. K., & Dulvy, N. K. (2013). Ecosystem ecology: Size-based constraints on the pyramids of life. *Trends in Ecology & Evolution, 28*(7), 423–431. https://doi.org/10.1016/j.tree.2013.03.008
