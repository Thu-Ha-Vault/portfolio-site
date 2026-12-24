---
title: 'Tách chiết DNA thực vật bằng CTAB: đọc ảnh gel và sửa lỗi đứt gãy, lẫn RNA'
type: article
tags:
  - article
  - biology
  - genetics
  - dna-extraction
  - electrophoresis
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Genetics
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Tách chiết DNA thực vật
  bằng CTAB.md
url: /blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
translationUrl: /en/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/
translationTitle: >-
  CTAB Plant DNA Extraction: Reading the Gel and Fixing Shearing and RNA
  Carryover
description: >-
  Tách chiết DNA thực vật bằng CTAB: vai trò từng hoá chất, cách đọc smear, vạch
  sáng ở giếng, RNA trên gel agarose và ba bước nên thêm để DNA sạch hơn.
isIndex: false
---
Tách chiết DNA thực vật bằng CTAB (cetyltrimethylammonium bromide) dùng đệm 2 % CTAB, 1,4 M NaCl, 20 mM EDTA và 100 mM Tris-HCl pH 8 để ly giải mô, chiết protein bằng chloroform:isoamyl alcohol 24:1 rồi kết tủa DNA bằng isopropanol. Phương pháp này nhắm vào hai cái khó riêng của mô thực vật: thành tế bào cứng, và polysaccharide, polyphenol đi theo DNA. Một bản rút gọn dùng trong phòng thực hành (ủ 15 phút ở 65 °C, chiết một lần, không có RNase) vẫn thu được DNA ở hầu hết các mẫu, nhưng gel agarose thường có smear, tín hiệu sáng ở giếng và vùng sáng cuối đường chạy. Nếu bạn lần đầu tách DNA thực vật, bài này đọc một bản gel 12 mẫu như thế, giải thích từng triệu chứng bằng cơ chế và chỉ ra ba bước nên thêm trước.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- CTAB phá màng; NaCl nồng độ cao giữ polysaccharide trong dung dịch; EDTA giữ Mg²⁺ để DNase không cắt được DNA.
- Smear phần lớn do lực cơ học; vùng sáng cuối gel phần lớn là RNA vì quy trình không có RNase.
- Ba thay đổi rẻ nhất: ủ RNase A, chiết chloroform:isoamyl alcohol lần hai, đảo nhẹ thay cho vortex.
- Nên đo thêm A260/A280 (khoảng 1,8 với DNA sạch) và A260/A230 (thường 2,0–2,2).

</div>

## 1. CTAB và quy trình tách DNA thực vật

### 1.1. Vì sao DNA thực vật khó tách

Phá thành cellulose, màng sinh chất và màng nhân chưa phải phần khó nhất. Cái khó nằm ở những gì đi ra cùng DNA. Nhiều loài tích luỹ lượng lớn polysaccharide và polyphenol trong lá (Varma et al., 2007; Healey et al., 2014). Polysaccharide có độ tan gần giống DNA nên kết tủa cùng DNA trong isopropanol hay ethanol, làm dịch DNA nhớt như hồ. Còn các hợp chất phenolic như tannin bị oxy hoá rất nhanh khi tế bào vỡ: dịch chiết chuyển nâu, và DNA thu được không dùng được cho các bước sau (Healey et al., 2014).

Polysaccharide còn ức chế enzyme giới hạn và Taq polymerase (Fang et al., 1992), nên một mẫu cho băng rõ trên gel vẫn có thể không cắt được, không khuếch đại được. Quy trình tốt phải vừa giữ DNA đủ dài, vừa loại đủ sạch những gì đi theo nó.

### 1.2. Nguồn gốc của phương pháp

Murray và Thompson (1980) công bố quy trình CTAB để tách nhanh DNA thực vật phân tử lượng cao, dài từ khoảng 50.000 bp trở lên, đủ sạch để enzyme giới hạn cắt hoàn toàn. Sản phẩm là DNA tổng số, gồm DNA nhân, DNA lục lạp và DNA ti thể, nên băng DNA genomic trên gel luôn chứa cả DNA ngoài nhân (xem [di truyền ngoài nhân](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

Phần lớn quy trình tách DNA từ lá dùng hiện nay bắt nguồn từ bản CTAB của Doyle và Doyle năm 1987; các bản sau thêm polyvinylpyrrolidone (PVP) và dung dịch muối cao để đối phó với polyphenol và polysaccharide (Healey et al., 2014; Porebski et al., 1997). Lượng mô cần rất ít: Rogers và Bendich (1985) tách được DNA từ vài mg mô tươi, kể cả mẫu tiêu bản và hạt ướp xác.

### 1.3. Vai trò từng thành phần

Khi gel có vấn đề, bạn cần biết từng hoá chất làm gì (Bảng 1) thì mới biết nên sửa bước nào.

**Bảng 1.** Vai trò các thành phần trong quy trình CTAB

| Thành phần | Vai trò | Nguồn |
| --- | --- | --- |
| CTAB 2 % | Chất hoạt động bề mặt cation (muối amoni bậc bốn); phá màng tế bào và màng bào quan, giải phóng DNA | — |
| NaCl 1,4 M | Muối cao giữ polysaccharide trong dung dịch, hạn chế chúng kết tủa cùng DNA | Fang et al. (1992); Healey et al. (2014) |
| EDTA 20 mM | Tạo phức với Mg²⁺, ion mà DNase cần để cắt DNA | NIJ (2023b) |
| Tris-HCl pH 8 | Giữ pH ổn định trong lúc ly giải | — |
| Chloroform | Tạo ranh giới rõ giữa pha hữu cơ và pha nước; protein biến tính tụ ở mặt phân cách | NIJ (2023a) |
| Isoamyl alcohol | Chống tạo bọt, giúp thấy rõ mặt phân cách | NIJ (2023a) |
| Isopropanol 0,6 thể tích | Kết tủa DNA từ pha nước khi có muối | — |
| Ethanol 70 % | Rửa muối bám trên cặn: phần nước hoà tan muối, DNA vẫn không tan | — |

## 2. Vật liệu và phương pháp

### 2.1. Mẫu

Dữ liệu là một bản gel từ buổi thực hành tách DNA thực vật ở bậc đại học: 12 mẫu mô tươi khác nhau (lá, hoa hoặc quả), mỗi mẫu tách một lần và chạy một làn, cùng một thang DNA 1 kb trên một gel 13 giếng. Loài và loại mô của từng làn không được ghi lại.

### 2.2. Quy trình tách

Bảng 2 gộp 13 bước của quy trình thành 10 dòng. Cột rủi ro là chỗ mục 4 quay lại khi đọc gel.

**Bảng 2.** Quy trình CTAB rút gọn: thông số, mục đích và rủi ro

| Bước | Thông số | Mục đích | Rủi ro |
| --- | --- | --- | --- |
| Nghiền | 50 mg mô + 1 ml đệm CTAB, cối chày sứ, nhiệt độ phòng | Phá thành tế bào | Nghiền lâu, mô ấm |
| Chuyển dịch | 0,5 ml dịch vào ống 1,7 ml; dịch đặc thì cắt bớt đầu tip | Chuẩn hoá thể tích | Đầu tip hẹp tạo lực cắt |
| Ủ | 65 °C, 15 phút | Ly giải | Ngắn hơn quy trình tham khảo |
| Chiết | 500 µl CI 24:1, vortex 30 giây | Loại protein | Vortex làm DNA đứt |
| Ly tâm | 13.000 rpm, 10 phút, 4 °C | Tách pha | — |
| Hút pha nước | Không để đầu tip chạm mặt phân cách | Lấy DNA | Hút sát kéo protein sang |
| Kết tủa | Isopropanol 0,6 thể tích, đảo nhẹ, trên đá 5 phút | Kết tủa DNA | RNA, polysaccharide kết tủa cùng |
| Thu cặn | 13.000 rpm, 10 phút, 4 °C | Gom DNA | Cặn nhỏ dễ mất |
| Rửa | 500 µl ethanol 70 %, đảo một lần, đổ bỏ | Rửa muối | Đổ mạnh làm trôi cặn |
| Hoà tan | Để khô, hoà trong 30–100 µl nước | Thu dung dịch DNA | Cặn khô quá khó tan |

```mermaid
flowchart TB
    A["Nghiền 50 mg mô + đệm CTAB"] --> B["Ủ 65 °C, 15 phút"]
    B --> C["+ CI 24:1, vortex, ly tâm"]
    C --> D["Hút pha nước"]
    D --> E["+ Isopropanol 0,6 thể tích"]
    E --> F["Ly tâm, rửa ethanol 70 %"]
    F --> G["Hoà tan trong nước, điện di"]
    A -. "lực cơ học" .-> X["Rủi ro: DNA đứt gãy"]
    C -. "vortex" .-> X
    D -. "hút sát mặt phân cách" .-> Y["Rủi ro: sót protein"]
    E -. "không có RNase" .-> Z["Rủi ro: sót RNA"]
```

### 2.3. Điện di

Gel 1 % agarose được pha bằng 1 g agarose trong 100 ml đệm 1× TAE, để nguội về khoảng 55 °C rồi đổ khuôn. Mỗi giếng nạp 2 µl dung dịch DNA, 3 µl nước và 1 µl loading dye 6×. Gel chạy ở 150 V trong 20 phút, nhuộm ethidium bromide (EtBr) 5 phút sau khi chạy và chụp trên máy soi gel UV.

Con số 150 V chỉ có ý nghĩa khi quy ra cường độ điện trường, tức điện áp chia cho khoảng cách giữa hai điện cực. Lee et al. (2012) khuyến nghị 1–5 V/cm. Khoảng cách trong code dưới đây là giả định; hãy đo trên bể bạn dùng.

```python
# E = U / d, với d là khoảng cách giữa hai điện cực (cm)
for d_cm in [15, 20, 30]:
    print(f"150 V, điện cực cách {d_cm} cm -> {150 / d_cm:.1f} V/cm")
```

Điện cực cách 15 cm thì 150 V tương đương 10 V/cm, gấp đôi mức trên của khuyến nghị; cách 30 cm thì vừa đúng 5 V/cm. Cùng 150 V nhưng mỗi bể cho một điện trường khác, nên khi ghi điều kiện chạy, bạn hãy ghi bằng V/cm.

### 2.4. Phân tích ảnh bán định lượng

Ảnh gel có thể chuyển thành số bằng ImageJ/Fiji (Schneider et al., 2012): trừ nền, vẽ profile cường độ dọc từng làn (Analyze → Plot Profile), xuất ra CSV, rồi chia làn thành 4 vùng: giếng; băng DNA genomic phân tử lượng cao (HMW); smear; cuối gel.

```python
import pandas as pd

# Profile dọc một làn, điểm cách đều nhau; intensity đã trừ nền. Số liệu mô phỏng.
lane = pd.DataFrame({
    "mm": list(range(0, 42, 2)),
    "intensity": [90, 60, 80, 70, 45, 35, 30, 28, 25, 22, 20,
                  18, 17, 16, 18, 30, 55, 60, 40, 15, 5],
})

# Ranh giới 4 vùng (mm); chỉnh theo từng gel dựa vào thang chuẩn
bounds = {
    "giếng":    (0, 3),
    "HMW":      (3, 9),     # băng DNA genomic phân tử lượng cao
    "smear":    (9, 29),    # DNA đứt gãy
    "cuối gel": (29, 41),   # RNA, có thể lẫn polysaccharide
}

def region_fractions(df, bounds):
    total = df["intensity"].sum()
    out = {}
    for name, (lo, hi) in bounds.items():
        mask = (df["mm"] >= lo) & (df["mm"] < hi)
        out[name] = round(df.loc[mask, "intensity"].sum() / total, 3)
    return pd.Series(out)

print(region_fractions(lane, bounds))
```

Với làn mô phỏng này, kết quả là giếng 0,193; HMW 0,250; smear 0,294; cuối gel 0,263. Chưa tới một phần tư tín hiệu nằm ở băng DNA nguyên vẹn. Cách tính chỉ đáng tin khi ảnh không bão hoà, ranh giới vùng giữ nguyên cho mọi làn, và chỉ so sánh trong cùng một gel.

## 3. Kết quả

### 3.1. Toàn bản gel và hai làn điển hình

Bảng 3 tóm tắt những gì đọc được từ ảnh.

**Bảng 3.** Tóm tắt kết quả gel (12 làn mẫu, đánh giá định tính)

| Quan sát | Kết quả |
| --- | --- |
| Làn có DNA | Hầu hết các làn |
| Tách khá thành công (có băng DNA genomic gần giếng) | Khoảng 5/12 mẫu |
| Triệu chứng lặp lại | Smear; vạch mờ; giếng sáng; vùng sáng cuối đường chạy |
| Làn điển hình thứ nhất | Chấp nhận được: có DNA nhưng đứt gãy, giếng sáng, cuối đường chạy sáng rõ |
| Làn điển hình thứ hai | Vạch DNA mờ, cuối đường chạy vẫn có tín hiệu |
| Kích thước DNA | Không ước lượng: ảnh độ phân giải thấp, không thấy rõ băng của thang 1 kb |

Thiếu ước lượng kích thước cũng không đáng ngại. Gel agarose thông thường tách tốt các đoạn từ 100 bp đến khoảng 25 kb; đoạn lớn hơn cần điện di trường xung (Lee et al., 2012). DNA genomic nguyên vẹn, dài từ khoảng 50 kb trở lên, vì thế chỉ hiện thành một băng gọn gần giếng.

### 3.2. Minh hoạ phân tích 4 vùng

Hình 1 dùng dữ liệu mô phỏng cho ba kiểu làn, vì ảnh gel gốc độ phân giải cao chưa được phân tích: làn A có DNA nguyên vẹn và đã xử lý RNase; làn B giống làn điển hình thứ nhất trong Bảng 3; làn C giống làn thứ hai.

![Dữ liệu mô phỏng, không phải số đo từ gel thật](/vault-assets/bv-01-tach-chiet-dna-thuc-vat-bang-ctab-1-cd61e6f2.webp)
*Hình 1. Dữ liệu mô phỏng, không phải số đo từ gel thật. Trái: profile cường độ dọc ba làn, nền màu đánh dấu bốn vùng. Phải: tỷ lệ tín hiệu của từng vùng trên tổng tín hiệu làn.*

Ở làn A, 85 % tín hiệu nằm ở băng HMW. Làn B chia 13 % ở giếng, 20 % ở băng HMW, 26 % ở smear và 41 % ở cuối gel, dù tổng tín hiệu gấp khoảng 2,6 lần làn A: sáng hơn chưa chắc tốt hơn. Làn C cho thấy giới hạn của chỉ số tỷ lệ. Tỷ lệ HMW của nó là 35 %, cao hơn làn B, nhưng tổng tín hiệu chỉ bằng 46 % làn A, nên lượng DNA nguyên vẹn chưa bằng một phần năm làn A. Khi báo cáo, bạn nên ghi cả tỷ lệ lẫn tổng tín hiệu.

## 4. Thảo luận

### 4.1. Smear: DNA bị cắt bởi lực cơ học

DNA genomic dài hàng chục nghìn bp rất dễ gãy khi chịu lực cắt, và quy trình rút gọn có ít nhất ba chỗ tạo lực cắt. Mô được nghiền bằng cối chày ở nhiệt độ phòng, không có nitơ lỏng, nên phải nghiền lâu hơn và mô ấm lên. Dịch nghiền đặc được hút qua đầu tip. Rồi sau khi thêm CI, ống được vortex 30 giây, đúng lúc DNA đã ra khỏi tế bào. Theo Healey et al. (2014), lực cơ học như vortex xé sợi DNA, cho băng rộng, phân giải kém; trong quy trình của họ, mọi bước trộn đều là đảo nhẹ.

Nuclease là nguyên nhân thứ hai. EDTA hạn chế DNase, nhưng nếu mô nghiền lâu trước khi đệm thấm đều thì enzyme vẫn có thời gian hoạt động. Chỉ nhìn smear thì không phân biệt được hai nguyên nhân này.

### 4.2. Tín hiệu ở miệng giếng: nucleic acid bị giữ lại

EtBr phát huỳnh quang khi xen vào giữa các cặp base của DNA (Lee et al., 2012); protein tự nó không tạo được tín hiệu này. Vậy cái sáng ở giếng là nucleic acid không đi vào được gel. Có thể nó bị protein còn sót sau một lần chiết kéo lại, bị polysaccharide làm mẫu nhớt, hoặc DNA quá lớn và rối vào nhau. Đây là suy luận từ cơ chế nhuộm, chưa phải kết quả đo. Cách kiểm tra rẻ nhất là đo A260/A280: tỷ số thấp rõ rệt so với 1,8 gợi ý lẫn protein hoặc phenol (Thermo Fisher Scientific, 2009).

### 4.3. Vùng sáng cuối đường chạy: RNA, có thể lẫn polysaccharide

Đệm CTAB ly giải cả RNA, và isopropanol kết tủa RNA cùng DNA. Không có RNase, RNA vào gel và chạy xa về cuối vì ngắn hơn DNA genomic rất nhiều. Healey et al. (2014) lưu ý thêm: RNA cho các băng ở nhiều kích thước dọc gel, còn polysaccharide chạy nhanh và tụ ở đáy gel thành một khối huỳnh quang không rõ nét. Vùng sáng cuối gel vì vậy phần lớn là RNA, nhưng không loại trừ polysaccharide. Muốn phân biệt, bạn ủ một phần mẫu với RNase A rồi chạy cạnh mẫu không ủ: phần nào biến mất là RNA.

### 4.4. Vạch mờ: ít DNA đi vào giếng

Mỗi giếng chỉ nhận 2 µl trong 30–100 µl dung dịch DNA, tức khoảng 2–7 % lượng thu được. Loại mô cũng ảnh hưởng, và cặn nhỏ dễ trôi khi đổ ethanol. Để có mốc so sánh: quy trình CTAB cải tiến của Allen et al. (2006) cho khoảng 5–30 µg DNA từ 200 mg mô tươi; quy về 50 mg mô thì chỉ còn khoảng 1,25–7,5 µg, chưa trừ hao hụt. Vạch mờ ở một số làn vì thế không có gì bất thường.

### 4.5. Đặt cạnh một quy trình tham khảo

Bảng 4 so quy trình rút gọn với quy trình CTAB của Healey et al. (2014), vốn cho DNA đạt chuẩn giải trình tự thế hệ mới ([NGS](/blog/giai-trinh-tu-the-he-moi-ngs-va-genomics/)) từ các loài nhiều phenolic và polysaccharide.

**Bảng 4.** Quy trình rút gọn so với quy trình CTAB của Healey et al. (2014)

| Điểm so sánh | Quy trình rút gọn | Healey et al. (2014) |
| --- | --- | --- |
| Tỷ lệ mô/đệm | 50 mg / 1 ml | 1 g / 10 ml |
| Cách nghiền | Cối chày, nhiệt độ phòng | Trong nitơ lỏng, thành bột mịn |
| Ủ | 65 °C, 15 phút | 65 °C, 30 phút–1 giờ, đảo mỗi 10 phút; ly tâm bỏ xác mô |
| Chất khử, PVP | Không có | 0,3 % β-mercaptoethanol; PVP tuỳ chọn |
| Chiết CI | 1 lần, vortex 30 giây | 2 lần, mỗi lần đảo nhẹ 5 phút |
| RNase | Không có | 5 µl RNase A 10 mg/ml, 37 °C, 15 phút, giữa hai lần chiết |
| Kết tủa | Isopropanol 0,6 thể tích, trên đá 5 phút | ½ thể tích NaCl 5 M + 3 thể tích ethanol 95 % lạnh, −20 °C, 1 giờ |

Các khác biệt rơi đúng vào những bước gắn với triệu chứng trên gel. Bảng 5 gom các mối liên hệ đó lại.

**Bảng 5.** Chẩn đoán sự cố khi đọc gel DNA tách bằng CTAB

| Triệu chứng | Nguyên nhân có thể | Cách sửa | Nguồn |
| --- | --- | --- | --- |
| Smear | Lực cắt khi nghiền, vortex, hút; nuclease | Nitơ lỏng hoặc nghiền nhanh trên đá; đảo nhẹ; đầu tip cắt rộng | Healey et al. (2014) |
| Sáng ở giếng | Nucleic acid bị protein, polysaccharide giữ lại | Chiết CI lần hai; đo A260/A280 | Thermo Fisher Scientific (2009) |
| Cuối gel, có băng | RNA | Ủ RNase A ở 37 °C | Healey et al. (2014) |
| Cuối gel, khối nhoè | Polysaccharide | Kết tủa lại trong NaCl 1,0–2,5 M | Fang et al. (1992) |
| Vạch mờ | Ít mô, nạp ít, mất cặn | Tăng mô, nạp nhiều hơn, đổ ethanol cẩn thận | Allen et al. (2006) |
| Dịch nâu, không có DNA | Polyphenol bị oxy hoá | β-mercaptoethanol; cân nhắc PVP | Healey et al. (2014); Porebski et al. (1997) |

### 4.6. Cải tiến nên làm, xếp theo chi phí

Đầu tiên là **ủ RNase A**: Healey et al. (2014) thêm 5 µl RNase A 10 mg/ml, ủ ở 37 °C trong 15 phút, đặt giữa hai lần chiết CI để lần chiết thứ hai loại luôn enzyme. Thứ hai là **chiết CI lần hai**, cùng hoá chất, chỉ thêm một lần trộn và một lần ly tâm. Thứ ba gần như không tốn gì: **đảo nhẹ thay cho vortex**, hút bằng đầu tip cắt rộng, và nghiền nhanh trên đá nếu không có nitơ lỏng.

Hai cải tiến còn lại tuỳ loại mô. Với mô nhiều polyphenol, β-mercaptoethanol là chất khử ngăn phenolic bị oxy hoá. Quy trình của Healey et al. (2014) không cần PVP, và nhóm tác giả cho rằng nhiều khả năng là nhờ β-mercaptoethanol cùng bước ly tâm bỏ xác mô. PVP cũng không phải lúc nào cũng có lợi: Abdel-Latif và Osman (2017) thêm 1 % PVP vào quy trình CTAB cho hạt ngô và không thu được băng DNA nào trên gel. Với mô nhiều polysaccharide, một lần kết tủa lại trong NaCl 1,0–2,5 M loại được phần lớn polysaccharide; ở 3,0 M thì chính muối kết tủa (Fang et al., 1992).

Cuối cùng là **đo quang phổ**. A260/A280 khoảng 1,8 được xem là DNA sạch, khoảng 2,0 là RNA sạch; A260/A230 thường khoảng 2,0–2,2, và tỷ số thấp hơn rõ rệt gợi ý chất hấp thụ ở 230 nm như EDTA, carbohydrate hay phenol (Thermo Fisher Scientific, 2009). Các tỷ số này có giới hạn. pH và lực ion của dung dịch đo làm A260/A280 thay đổi (Wilfinger et al., 1997), và độ tin cậy của A260/A280 như thước đo độ tinh sạch đã bị đặt câu hỏi từ lâu (Glasel, 1995). Ngưỡng cũng không tuyệt đối: các mẫu *Corymbia* có A260/A230 khoảng 1,3–1,4 vẫn giải trình tự tốt (Healey et al., 2014). Vì vậy nên đọc gel và quang phổ cùng nhau.

## 5. Từ DNA đến PCR

DNA tách bằng CTAB thường là khuôn cho PCR, và tạp chất còn sót là chất ức chế PCR. Polysaccharide ức chế Taq polymerase (Fang et al., 1992) và ức chế phản ứng RAPD (Pandey et al., 1996). Rộng hơn, chất ức chế PCR rất đa dạng và có thể gây kết quả âm tính giả (Schrader et al., 2012). Về nguyên tắc, một mẫu đứt gãy vẫn khuếch đại được đoạn ngắn, vì PCR chỉ cần phân tử khuôn dài hơn đoạn đích. Nếu PCR thất bại với DNA tách bằng CTAB, nên nghi tạp chất trước khi nghi mồi. Các yếu tố của phản ứng được bàn tiếp ở [PCR – các vấn đề cơ bản](/blog/cac-van-de-co-ban-polymerase-chain-reaction/).

## 6. Hạn chế

Đánh giá chỉ là định tính trên gel, không có quang phổ hay hiệu suất. Mỗi mẫu tách một lần, chạy một làn, không có đối chứng kỹ thuật. Loại mô không đồng nhất, ảnh có độ phân giải thấp, và nhuộm sau khi chạy có thể làm tín hiệu giữa các làn không đều. Các giải thích ở mục 4 vì thế là giả thuyết. Muốn kiểm chứng, cần tách lặp lại cùng một loại lá, có và không có RNase A, đo quang phổ, rồi so sánh bằng [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

## 7. Kết luận

Quy trình CTAB rút gọn giữ được DNA tổng số ở hầu hết các mẫu, nhưng chưa đủ nguyên vẹn và chưa đủ sạch cho các ứng dụng đòi hỏi cao. Mỗi triệu chứng trên gel trỏ về một bước đã bị lược: smear về lực cơ học, tín hiệu ở giếng về việc chỉ chiết một lần, vùng sáng cuối gel về việc không có RNase. Ở lần tách tới, bạn có thể bắt đầu bằng ba thay đổi rẻ nhất là ủ RNase A, chiết chloroform:isoamyl alcohol lần hai và đảo nhẹ thay cho vortex. Rồi đo A260/A280 và A260/A230 để biết mẫu sạch đến đâu bằng con số, không chỉ bằng mắt.

## Câu hỏi thường gặp

### Isoamyl alcohol có kết tủa DNA không?

Không. Trong hỗn hợp chloroform:isoamyl alcohol 24:1, isoamyl alcohol chống tạo bọt và giúp thấy rõ mặt phân cách giữa hai pha (NIJ, 2023a). DNA kết tủa nhờ isopropanol hoặc ethanol khi có cation hoá trị một như Na⁺.

### Vì sao rửa cặn DNA bằng ethanol 70 % mà không dùng ethanol tuyệt đối?

Bước rửa cần nước để kéo muối bám trên cặn ra ngoài. Ethanol 70 % có khoảng 30 % nước làm việc đó, trong khi nồng độ ethanol vẫn đủ cao để DNA không tan trở lại.

### A260/A280 và A260/A230 bao nhiêu thì DNA được xem là sạch?

A260/A280 khoảng 1,8 với DNA sạch, A260/A230 thường khoảng 2,0–2,2 (Thermo Fisher Scientific, 2009). Đây là mốc tham khảo, không phải ngưỡng cứng; mục 4.6 nói rõ các giới hạn.

## Phụ lục: pha 100 ml đệm CTAB

```python
import pandas as pd

V_final_ml = 100  # thể tích đệm CTAB cần pha

# C1·V1 = C2·V2  →  V1 = C2·V2 / C1
stocks = pd.DataFrame({
    "thành phần": ["Tris-HCl pH 8", "EDTA pH 8", "NaCl"],
    "gốc (M)":    [1.0, 0.5, 5.0],
    "cuối (M)":   [0.100, 0.020, 1.4],
})
stocks["lấy (ml)"] = stocks["cuối (M)"] * V_final_ml / stocks["gốc (M)"]
print(stocks)

ctab_g = 2 / 100 * V_final_ml          # 2 % (w/v) = 2 g/100 ml
print(f"CTAB: {ctab_g:.1f} g; thêm nước tới {V_final_ml} ml")
```

Kết quả: 10 ml Tris-HCl 1 M, 4 ml EDTA 0,5 M, 28 ml NaCl 5 M và 2 g CTAB, thêm nước tới 100 ml.

## Tài liệu tham khảo

- Abdel-Latif, A., & Osman, G. (2017). Comparison of three genomic DNA extraction methods to obtain high DNA quality from maize. *Plant Methods, 13*, 1. https://doi.org/10.1186/s13007-016-0152-4
- Allen, G. C., Flores-Vergara, M. A., Krasynanski, S., Kumar, S., & Thompson, W. F. (2006). A modified protocol for rapid DNA isolation from plant tissues using cetyltrimethylammonium bromide. *Nature Protocols, 1*(5), 2320–2325. https://doi.org/10.1038/nprot.2006.384
- Fang, G., Hammar, S., & Grumet, R. (1992). A quick and inexpensive method for removing polysaccharides from plant genomic DNA. *BioTechniques, 13*(1), 52–54, 56. https://pubmed.ncbi.nlm.nih.gov/1503775/
- Glasel, J. A. (1995). Validity of nucleic acid purities monitored by 260nm/280nm absorbance ratios. *BioTechniques, 18*(1), 62–63. https://pubmed.ncbi.nlm.nih.gov/7702855/
- Healey, A., Furtado, A., Cooper, T., & Henry, R. J. (2014). Protocol: A simple method for extracting next-generation sequencing quality genomic DNA from recalcitrant plant species. *Plant Methods, 10*, 21. https://doi.org/10.1186/1746-4811-10-21
- Lee, P. Y., Costumbrado, J., Hsu, C.-Y., & Kim, Y. H. (2012). Agarose gel electrophoresis for the separation of DNA fragments. *Journal of Visualized Experiments, 62*, e3923. https://doi.org/10.3791/3923
- Murray, M. G., & Thompson, W. F. (1980). Rapid isolation of high molecular weight plant DNA. *Nucleic Acids Research, 8*(19), 4321–4326. https://doi.org/10.1093/nar/8.19.4321
- National Institute of Justice. (2023a, July 6). *Removal of denatured proteins*. DNA Extraction and Quantitation for Forensic Analysts. https://nij.ojp.gov/nij-hosted-online-training-courses/dna-extraction-and-quantitation-forensic-analysts/organic-extraction/organic-extraction-process/removal-denatured-proteins
- National Institute of Justice. (2023b, July 6). *Solubilization of stain components*. DNA Extraction and Quantitation for Forensic Analysts. https://nij.ojp.gov/nij-hosted-online-training-courses/dna-extraction-and-quantitation-forensic-analysts/organic-extraction/organic-extraction-process/solubilization-stain-components
- Pandey, R. N., Adams, R. P., & Flournoy, L. E. (1996). Inhibition of random amplified polymorphic DNAs (RAPDs) by plant polysaccharides. *Plant Molecular Biology Reporter, 14*(1), 17–22. https://doi.org/10.1007/BF02671898
- Porebski, S., Bailey, L. G., & Baum, B. R. (1997). Modification of a CTAB DNA extraction protocol for plants containing high polysaccharide and polyphenol components. *Plant Molecular Biology Reporter, 15*(1), 8–15. https://doi.org/10.1007/BF02772108
- Rogers, S. O., & Bendich, A. J. (1985). Extraction of DNA from milligram amounts of fresh, herbarium and mummified plant tissues. *Plant Molecular Biology, 5*(2), 69–76. https://doi.org/10.1007/BF00020088
- Schneider, C. A., Rasband, W. S., & Eliceiri, K. W. (2012). NIH Image to ImageJ: 25 years of image analysis. *Nature Methods, 9*(7), 671–675. https://doi.org/10.1038/nmeth.2089
- Schrader, C., Schielke, A., Ellerbroek, L., & Johne, R. (2012). PCR inhibitors – occurrence, properties and removal. *Journal of Applied Microbiology, 113*(5), 1014–1026. https://doi.org/10.1111/j.1365-2672.2012.05384.x
- Thermo Fisher Scientific. (2009). *260/280 and 260/230 ratios* (Technical Bulletin T042, Rev. 3/09). https://agtc.umd.edu/files/Note-on-the-260_280-and-260_230-Ratios.pdf
- Varma, A., Padh, H., & Shrivastava, N. (2007). Plant genomic DNA isolation: An art or a science. *Biotechnology Journal, 2*(3), 386–392. https://doi.org/10.1002/biot.200600195
- Wilfinger, W. W., Mackey, K., & Chomczynski, P. (1997). Effect of pH and ionic strength on the spectrophotometric assessment of nucleic acid purity. *BioTechniques, 22*(3), 474–481. https://doi.org/10.2144/97223st01
