---
title: 'Chỉ số acid, xà phòng hoá và iod của dầu lạc: tính đúng và đọc sai số'
type: article
tags:
  - article
  - biology
  - biochemistry
  - lipid
  - measurement-uncertainty
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Các chỉ số của lipid.md
url: /blog/xac-dinh-mot-so-chi-so-cua-lipid/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 6
translationUrl: /en/blog/xac-dinh-mot-so-chi-so-cua-lipid/
translationTitle: >-
  Acid, saponification and iodine values of peanut oil: calculating them and
  reading the error
description: >-
  Cách tính chỉ số acid, xà phòng hoá, iod của dầu lạc theo ISO, giá trị Codex,
  và vì sao lấy mẫu theo giọt làm kết quả lệch gấp vài lần.
isIndex: false
---
Chỉ số acid (acid value, AV), chỉ số xà phòng hoá (saponification value, SV) và chỉ số iod (iodine value, IV) là ba phép chuẩn độ cổ điển dùng để mô tả một chất béo: lượng acid béo tự do, độ dài trung bình của mạch acid béo và mức độ không no. Với dầu lạc, Codex quy định SV 187–196 mg KOH/g và IV 86–107; giới hạn AV áp dụng tự nguyện là 0,6 mg KOH/g cho dầu tinh luyện và 4,0 mg KOH/g cho dầu ép nguội (Codex Alimentarius Commission, 1999). Cả ba chỉ số đều tính trên một khối lượng mẫu xác định, nên con số chỉ có nghĩa khi mẫu được cân; lấy mẫu theo giọt có thể làm kết quả dao động gấp vài lần. Bài viết cho sinh viên đang làm thực hành lipid. Bạn sẽ có công thức dựng từ định nghĩa, các điểm chính của ba quy trình ISO, và một ví dụ phân tích lại số liệu của năm nhóm bằng lan truyền sai số Monte Carlo.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- AV là số mg KOH trung hoà acid béo tự do trong 1 g chất béo; SV là số mg KOH xà phòng hoá 1 g; IV là số gam halogen (tính theo I₂) cộng vào 100 g.
- Công thức nào cũng có khối lượng mẫu m ở mẫu số. Thiếu m, con số chỉ là lượng thuốc thử, chưa phải chỉ số.
- 10 giọt dầu có thể nặng 0,18–0,46 g; khi không cân, SV tính ra có thể nằm bất cứ đâu từ khoảng 90 đến gần 600 mg KOH/g.
- Hiệu hai lần chuẩn độ càng nhỏ, sai số tương đối càng lớn; 2 g mẫu theo ISO 3657 cho hiệu khoảng 13,7 ml.
- Chỉ số iod cần thuốc thử Wijs (ICl), dung môi hoà tan được dầu, 1 giờ trong tối và lượng thuốc thử dư 50–60 %.

</div>

## 1. Ba chỉ số của lipid là gì

### 1.1. Định nghĩa và ý nghĩa hoá học

Chỉ số acid là số mg KOH cần để trung hoà lượng acid béo tự do có trong 1 g chất béo (International Organization for Standardization [ISO], 2020). Acid béo tự do sinh ra khi liên kết ester của triacylglycerol (TAG) bị thuỷ phân: do enzyme lipase còn trong hạt, do nước và nhiệt khi ép, hoặc do bảo quản lâu. Vì vậy Codex đặt giới hạn AV riêng cho dầu tinh luyện và dầu ép nguội.

Chỉ số xà phòng hoá là số mg KOH cần để xà phòng hoá 1 g chất béo, tính cả phần TAG lẫn phần acid béo tự do (ISO, 2002). Mỗi phân tử TAG cần đúng ba phân tử KOH, bất kể mạch acid béo dài hay ngắn. Trên cùng một gam, chất béo có mạch acid béo ngắn chứa nhiều phân tử TAG hơn và vì thế cần nhiều KOH hơn: SV tỉ lệ nghịch với khối lượng phân tử trung bình. Dầu dừa, giàu acid lauric (C12:0), có SV 248–265 mg KOH/g; dầu lạc, với acid béo chủ yếu 18 carbon, chỉ 187–196 (Codex Alimentarius Commission, 1999). Đảo lại, từ SV có thể ước lượng khối lượng mol trung bình của TAG: $M \approx 3 \times 56{,}1 \times 1000 / SV$, khoảng 859–900 g/mol với dầu lạc.

Chỉ số iod là số gam halogen, quy ra iod, mà 100 g chất béo hấp thụ (ISO, 2018). Halogen cộng vào nối đôi C=C, nên IV phản ánh số nối đôi trung bình. Tuy vậy, Knothe (2002) lưu ý IV là một chỉ số chung: nhiều hỗn hợp acid béo khác nhau có thể cho cùng một IV, nên từ IV không suy ra được thành phần cụ thể. Cấu trúc TAG và các phản ứng định tính của nó, kể cả xà phòng hoá, có ở bài [tính chất lý hoá của mỡ trung tính](/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/).

### 1.2. Giá trị tham chiếu của dầu lạc

Tiêu chuẩn Codex cho các loại dầu thực vật có tên riêng (CODEX-STAN 210-1999) đưa ra các hằng số của dầu lạc thô (Bảng 1). Ở Việt Nam, TCVN 7597:2018 về dầu thực vật được xây dựng trên cơ sở Codex STAN 210:1999 (sửa đổi 2015) và viện dẫn các phương pháp thử TCVN 6127 (ISO 660), TCVN 6126 (ISO 3657) và TCVN 6122 (ISO 3961) (Hệ Thống Pháp Luật, n.d.).

**Bảng 1.** Hằng số và giới hạn chất lượng của dầu lạc theo Codex (1999)

| Chỉ tiêu | Giá trị |
|---|---|
| Tỷ trọng tương đối (20 °C) | 0,912–0,920 |
| Chỉ số xà phòng hoá (mg KOH/g) | 187–196 |
| Chỉ số iod | 86–107 |
| AV tối đa, dầu tinh luyện (mg KOH/g) | 0,6 |
| AV tối đa, dầu ép nguội và dầu nguyên chất (mg KOH/g) | 4,0 |

Ba dòng đầu là đặc tính của dầu lạc thô; hai dòng cuối nằm trong phụ lục áp dụng tự nguyện, chung cho các loại dầu trong tiêu chuẩn. Codex cũng chỉ rõ IV đo theo phương pháp Wijs (ISO 3961) hoặc tính từ thành phần acid béo. Khoảng SV hẹp (9 đơn vị) còn khoảng IV rộng (21 đơn vị); mục 5.4 giải thích vì sao bằng phép tính.

## 2. Đo theo tiêu chuẩn và tính từ định nghĩa

### 2.1. Công thức

Cả ba công thức đi theo cùng một chuỗi: thể tích chuẩn độ nhân nồng độ ra số mmol thuốc thử; nhân khối lượng mol ra mg; chia cho khối lượng mẫu.

```mermaid
flowchart TB
    A["Thể tích chuẩn độ V (ml) × nồng độ c (mol/l)"] --> B["Số mmol thuốc thử"]
    B --> C["× 56,1 với KOH hoặc × 126,9 với iod: ra mg"]
    C --> D["÷ khối lượng mẫu m (g)"]
    D --> E["AV, SV (mg KOH/g); IV đổi sang g/100 g"]
```

Chỉ số acid theo ISO 660:2020:

$$AV = \frac{56{,}1 \cdot c \cdot V}{m}$$

trong đó c là nồng độ KOH (mol/l), V là thể tích KOH đã dùng (ml), m là khối lượng mẫu (g) (ISO, 2020).

Chỉ số xà phòng hoá theo ISO 3657:

$$SV = \frac{(V_0 - V_1) \cdot c \cdot 56{,}1}{m}$$

trong đó V₀ là thể tích HCl chuẩn bình trắng, V₁ là thể tích HCl chuẩn bình có mẫu, c là nồng độ HCl (ISO, 2002). Hiệu V₀ − V₁ là lượng KOH dầu đã dùng, đổi ra ml HCl.

Chỉ số iod theo ISO 3961:

$$IV = \frac{12{,}69 \cdot c \cdot (V_1 - V_2)}{m}$$

trong đó c là nồng độ Na₂S₂O₃, V₁ và V₂ là thể tích Na₂S₂O₃ cho bình trắng và bình mẫu (ISO, 2018). Hằng số 12,69 là 126,9 mg cho mỗi mmol nguyên tử iod, chia 10 để đổi "mg trên 1 g" thành "g trên 100 g".

<div class="callout callout-example">
<p class="callout-title">Ví dụ tính</p>

Cân 2,000 g dầu, xà phòng hoá với 25,0 ml KOH 0,5 mol/l trong ethanol. Chuẩn bình trắng hết 24,90 ml HCl 0,500 mol/l, bình mẫu hết 11,25 ml. SV = (24,90 − 11,25) × 0,500 × 56,1 / 2,000 = 191,4 mg KOH/g, nằm trong khoảng 187–196 của dầu lạc. Nếu quên chia cho 2,000 g, con số 382,9 chỉ là số mg KOH đã dùng.

</div>

Các hệ số rút gọn hay gặp là các hằng số này nhân với một nồng độ cụ thể. Hệ số 5,61 bằng 56,1 × 0,1, chỉ đúng với KOH 0,1 N; với KOH 0,02 N, mỗi ml chứa 1,122 mg KOH. Hệ số 28 bằng 0,5 × 56,1 (làm tròn) cho HCl 0,5 N. Hệ số 1,269 bằng 12,69 × 0,1 cho Na₂S₂O₃ 0,1 N. Dùng hệ số rút gọn thì vẫn phải chia cho m. Hệ số hiệu chỉnh f, nếu có, là tỷ số giữa nồng độ thật (xác định bằng chuẩn độ lại dung dịch) và nồng độ danh định, thường gần 1; nó nhân thêm vào công thức chứ không thay cho nồng độ.

### 2.2. Quy trình chuẩn

**Bảng 2.** Các điểm chính của ba phương pháp ISO

| | ISO 660:2020 (AV) | ISO 3657:2002 (SV) | ISO 3961:2018 (IV) |
|---|---|---|---|
| Lượng mẫu | 20 g (AV 0–1), 10 g (AV 1–4) | khoảng 2 g (SV 170–200) | 0,25–0,32 g (IV khoảng 100) |
| Thuốc thử | KOH 0,1 mol/l | 25,0 ml KOH 0,5 mol/l trong ethanol | 25,00 ml thuốc thử Wijs (ICl trong acetic acid) |
| Dung môi | trung hoà ngay trước khi dùng | ethanol của thuốc thử | cyclohexane + acetic acid |
| Điều kiện | biến thể ethanol nóng: điểm cuối bền ≥ 15 s | sôi nhẹ 60 phút, có sinh hàn hồi lưu | 1 giờ trong tối (IV < 150) |
| Mẫu trắng | dung môi đã trung hoà | làm song song, cùng thuốc thử | làm song song, cùng thuốc thử |
| Chuẩn bằng | KOH | HCl 0,5 mol/l | Na₂S₂O₃ |

Lượng mẫu ở cả ba phương pháp được chọn có chủ đích. Trong ISO 3657, khoảng 2 g dầu có SV 170–200 trung hoà khoảng một nửa lượng KOH đưa vào. Với dầu lạc SV 191,5, hiệu V₀ − V₁ khi đó khoảng 2 × 191,5 / (0,5 × 56,1) ≈ 13,7 ml, đủ lớn để sai số đọc buret chỉ còn là phần nhỏ. Trong ISO 3961, lượng mẫu phải để lại 50–60 % thuốc thử dư, bảo đảm halogen luôn thừa trong suốt phản ứng. Trong ISO 660, với AV 0,5, 20 g dầu chỉ cần khoảng 1,8 ml KOH 0,1 mol/l.

Mẫu trắng làm song song chịu đúng các bước như bình mẫu, nên mọi thay đổi của thuốc thử không do dầu gây ra đều bị trừ đi trong hiệu V₀ − V₁, với điều kiện hai bình thật sự giống nhau, trừ phần dầu.

## 3. Một bộ số liệu thực hành: năm nhóm, một chai dầu lạc

### 3.1. Quy trình và số liệu

Bộ số liệu dưới đây đến từ một buổi thực hành hoá sinh, trong đó năm nhóm sinh viên cùng đo một mẫu dầu lạc bằng quy trình rút gọn. Khác biệt lớn nhất so với ISO: mẫu được lấy theo giọt chứ không cân. Chỉ số acid: 15 giọt dầu trong 20 ml ethanol 96 %, đun nhẹ, phenolphthalein, chuẩn bằng KOH 0,02 N đến hồng nhạt bền 30 giây. Chỉ số xà phòng hoá: bình mẫu 10 giọt dầu, bình trắng 10 giọt nước, mỗi bình 20 ml KOH/ethanol, đun sôi cách thuỷ không có sinh hàn, chuẩn bằng HCl 0,5 N. Chỉ số iod: bình mẫu 5 giọt dầu, bình trắng 5 giọt nước, mỗi bình 5 ml ethanol và 5 ml dung dịch iod, để tối khoảng 15 phút, chuẩn bằng Na₂S₂O₃ với hồ tinh bột. Nhóm 1 không có số liệu xà phòng hoá.

Bộ số liệu chỉ có thể tích chuẩn độ. Nó thiếu khối lượng mẫu, nồng độ thật của các dung dịch, hệ số hiệu chỉnh và vạch chia buret; mỗi nhóm đo một lần. Mọi phép tính dưới đây ghi rõ giả định thay cho phần thiếu. Dù vậy, nó giống một thử nghiệm liên phòng thu nhỏ (cùng mẫu, khác người, khác dụng cụ), kiểu thiết kế ISO 3657 dùng để ước lượng độ tái lập (ISO, 2002).

### 3.2. Giả định về khối lượng giọt

Khối lượng một giọt không cố định. Theo định luật Tate, giọt rời đầu ống khi trọng lượng của nó vượt lực giữ do sức căng bề mặt quanh chu vi đầu nhỏ giọt; khối lượng giọt vì vậy phụ thuộc sức căng bề mặt, đường kính đầu nhỏ giọt, góc cầm và tốc độ nhỏ (Sklubalová & Zatloukal, 2005, 2006). Ngay trong điều kiện kiểm soát với một loại đầu nhựa, thể tích giọt nước vẫn có hệ số biến thiên (CV) khoảng 3,3 % (Sklubalová & Zatloukal, 2005).

Chưa có nguồn đo giọt dầu lạc từ ống hút phòng thí nghiệm, nên bài dùng một giả định minh hoạ: thể tích giọt 20–50 µl, tỷ trọng 0,912–0,920 g/ml. Khi đó 15 giọt nặng 0,27–0,69 g, 10 giọt 0,18–0,46 g, 5 giọt 0,09–0,23 g, chênh 2,5 lần giữa hai đầu khoảng. Cân 10 lần × 10 giọt với đúng loại ống hút sẽ thay giả định này bằng số thật.

### 3.3. Phân tích

Thống kê mô tả gồm trung bình, độ lệch chuẩn (SD) và CV giữa các nhóm (xem [đặc trưng thống kê mẫu](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). Độ bất định được lan truyền theo Hướng dẫn biểu thị độ không đảm bảo đo (GUM) (Joint Committee for Guides in Metrology [JCGM], 2008) và hướng dẫn Eurachem/CITAC (Ellison & Williams, 2012). Vì công thức chia cho một đại lượng biến thiên rộng (m), bài dùng Monte Carlo 100 000 lần: thể tích giọt phân bố đều 20–50 µl, tỷ trọng đều 0,912–0,920 g/ml, mỗi thể tích chuẩn độ là hiệu hai lần đọc buret với sai số phân bố chữ nhật ± 0,05 ml (nửa vạch chia 0,1 ml). Mã Python ở phụ lục.

## 4. Kết quả tính lại

### 4.1. Chỉ số acid

**Bảng 3.** Chỉ số acid tính lại (KOH 0,02 N; 15 giọt giả định nặng 0,27–0,69 g)

| Nhóm | V KOH (ml) | KOH đã dùng (mg) | AV ước lượng (mg KOH/g) |
|---|---|---|---|
| 1 | 0,9 | 1,01 | 1,5–3,7 |
| 2 | 0,7 | 0,79 | 1,1–2,9 |
| 3 | 0,5 | 0,56 | 0,8–2,1 |
| 4 | 0,7 | 0,79 | 1,1–2,9 |
| 5 | 0,5 | 0,56 | 0,8–2,1 |

Lượng KOH đã dùng, V × 0,02 × 56,1, mới là tử số; chia cho khối lượng mẫu mới ra chỉ số acid, ở đây khoảng 0,8–3,7 mg KOH/g. Thể tích chỉ nhận ba giá trị (0,5; 0,7; 0,9 ml) cách nhau 0,2 ml, nên độ phân tán giữa nhóm (CV khoảng 25 %) phần lớn phản ánh độ phân giải của buret. ISO 660 tránh điều này bằng 10–20 g mẫu.

Khoảng ước lượng cao hơn giới hạn 0,6 của dầu tinh luyện và thấp hơn 4,0 của dầu ép nguội, nhưng chưa đủ để kết luận: không biết loại dầu, khối lượng chỉ là giả định, và quy trình không ghi việc trung hoà ethanol. ISO 660 yêu cầu trung hoà dung môi ngay trước khi dùng (ISO, 2020); bỏ bước này, AV bị lệch dương.

### 4.2. Chỉ số xà phòng hoá

**Bảng 4.** Chỉ số xà phòng hoá tính lại (HCl 0,5 N)

| Nhóm | A, bình trắng (ml) | B, bình mẫu (ml) | A − B (ml) | KOH dầu đã dùng (mg) | m cần nếu SV = 191,5 (g) | KOH tương đương bình trắng (N) |
|---|---|---|---|---|---|---|
| 2 | 14,8 | 11,8 | 3,0 | 84,2 | 0,44 | 0,37 |
| 3 | 19,0 | 17,5 | 1,5 | 42,1 | 0,22 | 0,48 |
| 4 | 27,5 | 24,5 | 3,0 | 84,2 | 0,44 | 0,69 |
| 5 | 29,5 | 25,5 | 4,0 | 112,2 | 0,59 | 0,74 |

Nếu coi mỗi bình chứa đúng 0,5 g dầu, SV ra 84, 168, 168 và 224 mg KOH/g (trung bình 161, SD 57,8, CV 36 %), không nhóm nào vào 187–196. Nhưng 0,5 g chỉ là giả định. Hỏi ngược lại: nếu dầu có SV 191,5, 10 giọt phải nặng 0,22–0,59 g, tức mỗi giọt 22–59 mg. Ba nhóm đầu cần giọt nằm trong khoảng giả định; nhóm 5 cần giọt khoảng 64 µl, vượt cận trên.

Monte Carlo cho khoảng 95 % của SV (Hình 1): nhóm 2 và 4 khoảng 186–443, nhóm 3 khoảng 92–222, nhóm 5 khoảng 248–590 mg KOH/g. Ba nhóm đầu chạm dải 187–196, nên số liệu không bác bỏ được việc dầu có SV bình thường; nhưng xác suất rơi đúng vào dải chỉ 4–7 %, nên cũng không chứng minh được. Nhóm 5 không chạm dải, nên cần thêm một nguồn sai số ngoài khối lượng giọt.

![Khoảng 95 % của chỉ số xà phòng hoá từ mô phỏng Monte Carlo (thanh), trung vị (chấm trắng) và giá trị nếu coi 10 giọt nặng 0,5 g (hình thoi)](/vault-assets/bv-06-cac-chi-so-cua-lipid-1-1a9b53e4.webp)
*Hình 1. Khoảng 95 % của chỉ số xà phòng hoá từ mô phỏng Monte Carlo (thanh), trung vị (chấm trắng) và giá trị nếu coi 10 giọt nặng 0,5 g (hình thoi). Dải cam: 187–196 mg KOH/g theo Codex (1999). Giả định giọt 20–50 µl, sai số đọc buret ± 0,05 ml.*

Nguồn đó có thể nằm ở mẫu trắng. Bốn nhóm cùng dùng "20 ml KOH/ethanol", nhưng lượng HCl chuẩn bình trắng trải từ 14,8 đến 29,5 ml, tương đương KOH 0,37–0,74 N nếu thể tích và nồng độ HCl đúng. Bình trắng không có dầu, nên mức chênh 14,7 ml này đến hoàn toàn từ thuốc thử và thao tác. Mỗi nhóm trừ mẫu trắng riêng, nên chênh giữa nhóm không tự làm sai SV; nhưng thao tác thiếu đồng nhất (ống đong thay pipet, đun hai bình không giống nhau) cũng có thể gây chênh giữa hai bình trong một nhóm. Với KOH khoảng 0,7 N, lệch 0,3 ml thuốc thử giữa hai bình đã làm A − B lệch khoảng 0,4 ml HCl, tức 10 % của hiệu 4 ml.

Hiệu A − B của các nhóm chỉ 1,5–4 ml, nhỏ hơn 3–9 lần so với 13,7 ml của ISO. Hiệu của hai lần chuẩn độ độc lập, mỗi lần có độ bất định u, có độ bất định u√2, nên sai số tương đối tăng khi hiệu nhỏ đi (Hình 2). Với u = 0,05 ml, sai số tương đối là 4,7 % ở hiệu 1,5 ml và 0,5 % ở 13,7 ml; với u = 0,3 ml (khi gộp cả sai số đong thuốc thử và nhận điểm cuối), hai con số là 28 % và 3 %.

![Sai số tương đối của hiệu A − B theo độ lớn của hiệu, với ba mức độ bất định cho mỗi lần chuẩn độ](/vault-assets/bv-06-cac-chi-so-cua-lipid-2-ddecb40e.webp)
*Hình 2. Sai số tương đối của hiệu A − B theo độ lớn của hiệu, với ba mức độ bất định cho mỗi lần chuẩn độ. Vùng xám: hiệu của các nhóm (1,5–4 ml). Đường đứt: khoảng 13,7 ml khi dùng 2 g mẫu theo ISO 3657.*

Để so sánh: thử nghiệm liên phòng trong ISO 3657:2002 với dầu cải (SV trung bình 190,2) có SD lặp lại 0,7 và SD tái lập 1,8 mg KOH/g (ISO, 2002), tức CV tái lập khoảng 1 %. Nếu biết chính xác khối lượng mẫu, riêng sai số đọc buret chỉ gây CV 1,4–3,8 % cho SV (theo mô phỏng).

### 4.3. Chỉ số iod

Cả năm nhóm có cùng hiệu 0,2 ml Na₂S₂O₃ giữa bình trắng và bình mẫu; bình trắng tốn 0,6–0,8 ml. Giả định Na₂S₂O₃ 0,1 N, iod trong bình trắng là 7,6–10,2 mg và phần dầu lấy là 0,2 × 0,1 × 126,9 = 2,5 mg, tức 25–33 % lượng đưa vào. Tỷ lệ này là tỷ số hai thể tích nên không phụ thuộc nồng độ giả định.

Nếu dầu có IV 86–107 và 5 giọt nặng 0,09–0,23 g, lượng halogen cần là khoảng 78–246 mg, gấp khoảng 8–32 lần lượng iod trong bình (Hình 3). Lẽ ra dầu phải lấy hết iod. Thực tế dầu chỉ lấy một phần tư đến một phần ba, và iod vẫn còn dư. Vậy vấn đề không chỉ là thiếu thuốc thử: trong 15 phút, ở điều kiện này, phản ứng không đi đến cùng. Chia 2,5 mg cho khối lượng giả định, IV biểu kiến chỉ 1,1–2,8, thấp hơn giá trị tham chiếu 30–100 lần.

![Lượng iod trong bình trắng, lượng dầu đã lấy, và lượng halogen cần nếu IV 86–107 (thang log](/vault-assets/bv-06-cac-chi-so-cua-lipid-3-a9507218.webp)
*Hình 3. Lượng iod trong bình trắng, lượng dầu đã lấy, và lượng halogen cần nếu IV 86–107 (thang log; phần nhạt là khoảng tới cận trên). Giả định Na₂S₂O₃ 0,1 N và giọt 20–50 µl.*

Kết quả giống hệt nhau ở năm nhóm không phải độ lặp lại tốt: 0,2 ml chỉ là hai vạch chia, phép đo chạm giới hạn phân giải. Hiệu này có một chữ số có nghĩa, nên kết quả tính từ nó cũng chỉ nên ghi một chữ số có nghĩa.

### 4.4. Tổng hợp nguồn sai số

**Bảng 5.** Nguồn sai số trong bộ số liệu, xếp theo độ lớn ước lượng

| Nguồn | Hướng | Độ lớn ước lượng | Khắc phục |
|---|---|---|---|
| Thiếu khối lượng mẫu trong công thức | sai đơn vị | không so được với tham chiếu | kiểm đơn vị mg/g |
| Phép đo iod không theo Wijs | IV rất thấp | IV biểu kiến 1–3 thay vì 86–107 | theo ISO 3961 |
| Khối lượng giọt không biết | hai chiều | khối lượng chênh tới 2,5 lần | cân mẫu |
| Thao tác thuốc thử, bình trắng | hai chiều | bình trắng 0,37–0,74 N tương đương | pipet, cùng chai |
| Hiệu A − B nhỏ | hai chiều | 2–28 % tuỳ u | hiệu ≥ 10 ml |
| Đọc buret | hai chiều | CV 1,4–3,8 % cho SV | thể tích chuẩn độ lớn |
| Xà phòng hoá không hoàn toàn | SV thấp | chưa định lượng | hồi lưu 60 phút |
| Ethanol chưa trung hoà | AV cao | chưa định lượng | trung hoà dung môi |

## 5. Thảo luận

### 5.1. Khối lượng mẫu và sinh hàn hồi lưu

Hai nguyên nhân thường được nêu cho kiểu số liệu này là lấy mẫu theo giọt và thiếu sinh hàn hồi lưu. Nguyên nhân thứ nhất đúng hướng: riêng nó đủ làm SV trải từ dưới 100 đến trên 400 mg KOH/g. Nguyên nhân thứ hai cần nói chính xác hơn. KOH không bay hơi, nên ethanol bay hơi khi đun hở không làm mất KOH và về nguyên tắc không trực tiếp đổi lượng HCl cần để chuẩn. Trong ISO 3657, hồi lưu giữ dung dịch sôi nhẹ ổn định 60 phút để xà phòng hoá hoàn toàn, và để bình mẫu và bình trắng chịu cùng điều kiện (ISO, 2002). Xà phòng hoá không hoàn toàn làm SV thấp đi: nó có thể góp phần vào giá trị thấp của nhóm 3 nhưng không giải thích được giá trị cao của nhóm 5. Một thí nghiệm ghép cặp (cùng mẫu đã cân, một bình có hồi lưu, một bình không) sẽ tách hai yếu tố; trước khi có số liệu đó, nhận định này vẫn là suy luận.

### 5.2. Mẫu trắng không đồng nhất

Mẫu trắng chênh gấp đôi giữa các nhóm có vài cách giải thích cần kiểm: thuốc thử từ chai hoặc lô khác nhau; đong 20 ml bằng ống đong; bình trắng đun hoặc để hở lâu hơn. CO₂ hấp thụ biến một phần OH⁻ thành CO₃²⁻; với phenolphthalein, carbonate thường chỉ được chuẩn tới HCO₃⁻, nên có thể làm giảm lượng HCl cần. ISO 3657 dùng cùng 25,0 ml thuốc thử đo bằng pipet cho hai bình làm song song (ISO, 2002), chính để loại nhóm nguyên nhân đó, đúng tinh thần kiểm soát quá trình thử nghiệm trong ISO/IEC 17025.

### 5.3. Vì sao phép đo iod cần thuốc thử Wijs

Phép đo iod rút gọn khác ISO 3961 ở bốn điểm: iod thay cho ICl trong acetic acid; ethanol thay cho cyclohexane + acetic acid, hỗn hợp dùng để hoà tan hoàn toàn chất béo; 15 phút thay cho 1 giờ trong tối; và khoảng 10 mg iod, trong khi ISO đặt lượng mẫu để thuốc thử còn dư 50–60 % (ISO, 2018). Thuốc thử ICl mang tên J. J. A. Wijs, người công bố về phép xác định chỉ số iod trên *The Analyst* năm 1900 (Wijs, 1900); CODEX-STAN 210-1999 dẫn phương pháp Wijs cho dầu thực vật (Codex Alimentarius Commission, 1999). Cũng đã có phương pháp chuẩn độ không cần dung dịch Wijs (Shimamoto et al., 2016), cần thẩm định với một dầu đã biết IV trước khi dùng. Nếu giữ quy trình rút gọn, nên gọi kết quả là phép thử định tính nối đôi, không gọi là chỉ số iod.

### 5.4. Giá trị lý thuyết từ thành phần acid béo

Gopinath et al. (2009) mô hình hoá SV và IV từ thành phần acid béo; ISO 3961:2018 cũng có phụ lục tính IV từ thành phần đo bằng sắc ký khí (ISO, 2018). Ở đây phép tính đi từ hoá học lượng pháp: khối lượng mol trung bình của acid béo, rồi khối lượng mol TAG (glycerol cộng ba acid béo trừ ba phân tử nước). SV = 3 × 56,1 × 1000 / M_TAG; IV = số nối đôi trung bình mỗi TAG × 253,8 × 100 / M_TAG. Phép tính coi dầu là TAG tinh khiết.

Bảng 6 dùng ba thành phần minh hoạ, đều nằm trong khoảng Codex của từng acid béo (C18:1 35,0–69 %, C18:2 12,0–43,0 %…) (Codex Alimentarius Commission, 1999), khác nhau ở tỷ lệ oleic/linoleic (O/L). Giống lạc truyền thống có O/L khoảng 1,5–2,0, giống high-oleic từ 9 trở lên (Davis et al., 2016).

**Bảng 6.** SV và IV tính từ thành phần acid béo (thành phần minh hoạ trong khoảng Codex)

| Thành phần | C18:1 / C18:2 (%) | O/L | SV (mg KOH/g) | IV (g/100 g) |
|---|---|---|---|---|
| Giữa khoảng | 52,0 / 27,5 | 1,9 | 190,4 | 92,9 |
| O/L thấp | 40,0 / 39,5 | 1,0 | 190,6 | 103,3 |
| O/L cao | 66,0 / 15,5 | 4,3 | 189,9 | 84,2 |

Khi O/L đổi từ 1,0 lên 4,3, SV chỉ đổi 0,7 đơn vị còn IV đổi 19 đơn vị. Oleic (282,46 g/mol) và linoleic (280,45 g/mol) nặng gần bằng nhau nên SV gần như không nhạy với thành phần; linoleic có gấp đôi số nối đôi nên IV rất nhạy. Đúng như Knothe (2002) nhận xét, IV không cho biết thành phần. Thành phần O/L cao cho IV 84,2, dưới cận 86 của Codex 1999, nên dầu giống high-oleic có thể nằm ngoài khoảng này. Với bộ số liệu, điều quan trọng là SV của dầu lạc luôn quanh 190, nên các giá trị 84 hay 224 đến từ phép đo chứ không từ dầu.

### 5.5. Giới hạn của phân tích

Với bốn nhóm, mỗi nhóm một lần đo, không thể kiểm định thống kê khoảng cách CV 36 % so với 1 %, hay tách sai số trong nhóm với giữa nhóm. Mọi khoảng ước lượng phụ thuộc giả định giọt 20–50 µl và Na₂S₂O₃ 0,1 N; mô phỏng chỉ phản ánh giả định đưa vào, không thay được số đo.

### 5.6. Một quy trình cải tiến khả thi

Phần lớn cải tiến chỉ cần cân phân tích và pipet, hai dụng cụ phòng thực hành hoá sinh thường có sẵn (Bảng 7).

**Bảng 7.** Quy trình rút gọn và quy trình cải tiến đề xuất

| Bước | Quy trình rút gọn | Cải tiến đề xuất |
|---|---|---|
| Lấy mẫu | theo giọt | cân bằng chênh lệch khối lượng bình trên cân phân tích |
| Mẫu xà phòng hoá | 10 giọt | 1–2 g, để A − B ≥ 10 ml với HCl 0,5 N |
| Thuốc thử KOH | 20 ml, không ghi dụng cụ | pipet, cùng chai cho mọi bình |
| Đun | cách thuỷ, hở | có sinh hàn hồi lưu, 60 phút |
| Chỉ số acid | 15 giọt, ethanol chưa trung hoà | ít nhất 5 g với KOH 0,02 N; trung hoà ethanol trước |
| Chỉ số iod | I₂ trong ethanol, 15 phút | Wijs nếu có; nếu không, ghi là phép thử định tính |
| Ghi kết quả | một con số | kết quả, khối lượng mẫu, số chữ số có nghĩa hợp lý, giả định |

Con số "ít nhất 5 g": dầu có AV 0,5 cần 0,5 / 1,122 ≈ 0,45 ml KOH 0,02 N mỗi gam, nên 5 g cho khoảng 2,2 ml, và một vạch 0,1 ml chỉ còn khoảng 5 % kết quả.

## 6. Kết luận

Vì sao năm nhóm đo cùng một chai dầu lại ra năm kết quả khác nhau? Phần lớn câu trả lời nằm ở phép đo, không nằm ở dầu. Chỉ số chỉ có nghĩa khi chia cho khối lượng mẫu đã cân; thiếu bước này, con số là lượng thuốc thử và không so được với khoảng 187–196. Với mẫu lấy theo giọt và hiệu chuẩn độ chỉ 1,5–4 ml, khối lượng mẫu không biết và thao tác thuốc thử đủ giải thích phần lớn độ phân tán. Còn phép đo iod thiếu Wijs, thiếu thuốc thử và thiếu thời gian thì không đo chỉ số iod.

Nếu bạn sắp làm lại bài thực hành này, ba việc tạo khác biệt lớn nhất là: cân mẫu trên cân phân tích; chọn lượng mẫu để hiệu chuẩn độ từ 10 ml trở lên; ghi kèm khối lượng mẫu, giả định và độ bất định bên cạnh kết quả. Phân tích ở đây vẫn bị giới hạn bởi n nhỏ và nhiều giả định chưa thay bằng số đo. Cùng loại vấn đề (độ phân giải buret, nồng độ iod) xuất hiện lại trong phép định lượng vitamin C bằng chuẩn độ iod ở bài [định lượng vitamin](/blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/).

## Câu hỏi thường gặp

**Chỉ số xà phòng hoá của dầu lạc là bao nhiêu?** Theo Codex STAN 210-1999, 187–196 mg KOH/g với dầu lạc thô; chỉ số iod 86–107 (Codex Alimentarius Commission, 1999).

**Hệ số 5,61 trong công thức chỉ số acid lấy từ đâu?** Đó là 56,1 (khối lượng mol KOH) nhân 0,1 (nồng độ KOH 0,1 N). Dùng KOH nồng độ khác thì phải đổi hệ số, và luôn chia cho khối lượng mẫu tính bằng gam.

**Chỉ số acid bao nhiêu thì dầu còn tốt?** Phụ lục Codex đặt giới hạn tự nguyện 0,6 mg KOH/g cho dầu tinh luyện và 4,0 mg KOH/g cho dầu ép nguội hoặc dầu nguyên chất.

**Có tính được chỉ số iod mà không chuẩn độ không?** Có: từ thành phần acid béo đo bằng sắc ký khí (ISO 3961:2018, phụ lục), như ví dụ ở mục 5.4.

## Phụ lục: mã Python

Mã chạy với Python 3, numpy và pandas: mô phỏng Monte Carlo cho SV, rồi tính SV và IV từ thành phần acid béo.

```python
import numpy as np
import pandas as pd

KOH = 56.106                       # g/mol
rng = np.random.default_rng(2026)
N = 100_000                        # số lần lặp Monte Carlo

# Số liệu chuẩn độ xà phòng hoá (ml HCl 0,5 N)
sap = pd.DataFrame({"nhom": [2, 3, 4, 5],
                    "A": [14.8, 19.0, 27.5, 29.5],   # bình trắng
                    "B": [11.8, 17.5, 24.5, 25.5]})  # bình có dầu

def read_err(n):
    # mỗi thể tích = hiệu hai lần đọc buret, mỗi lần sai số đều ±0,05 ml
    return rng.uniform(-0.05, 0.05, n) - rng.uniform(-0.05, 0.05, n)

rows = []
for r in sap.itertuples():
    vol = rng.uniform(0.020, 0.050, N)        # thể tích một giọt (ml), giả định
    rho = rng.uniform(0.912, 0.920, N)        # tỷ trọng dầu lạc (g/ml)
    m = 10 * vol * rho                        # khối lượng 10 giọt (g)
    diff = (r.A + read_err(N)) - (r.B + read_err(N))
    sv = diff * 0.5 * KOH / m                 # mg KOH/g
    lo, med, hi = np.percentile(sv, [2.5, 50, 97.5])
    p_ref = np.mean((sv >= 187) & (sv <= 196))
    rows.append((r.nhom, round(lo), round(med), round(hi), round(100 * p_ref, 1)))
print(pd.DataFrame(rows, columns=["nhom", "p2.5", "trung_vi", "p97.5", "%_trong_187_196"]))

# SV và IV lý thuyết từ thành phần acid béo (% khối lượng)
fa = pd.DataFrame({
    "M":  [256.43, 284.48, 282.46, 280.45, 312.54, 310.52, 340.59, 368.64],
    "db": [0, 0, 1, 2, 0, 1, 0, 0],               # số nối đôi
    "w":  [11.0, 2.75, 52.0, 27.5, 1.5, 1.2, 3.0, 1.5],
}, index=["16:0", "18:0", "18:1", "18:2", "20:0", "20:1", "22:0", "24:0"])
n = fa.w / fa.w.sum() / fa.M                       # mol acid béo trên 1 g
M_fa = 1 / n.sum()                                 # M trung bình theo mol
db = (n * fa.db).sum() * M_fa                      # nối đôi trung bình / acid béo
M_tag = 3 * M_fa + 92.094 - 3 * 18.015             # glycerol + 3 FA − 3 H2O
print(f"SV = {3 * KOH * 1000 / M_tag:.1f} mg KOH/g")
print(f"IV = {3 * db * 253.81 * 100 / M_tag:.1f} g I2/100 g")
```

Kết quả: xác suất SV rơi vào 187–196 là 7,3 % (nhóm 2), 3,7 % (nhóm 3), 7,2 % (nhóm 4) và 0 % (nhóm 5); thành phần giữa khoảng cho SV 190,4 và IV 92,9. Có số đo khối lượng giọt thì thay dòng `vol`.

## Tài liệu tham khảo

Codex Alimentarius Commission. (1999). *Codex standard for named vegetable oils* (CODEX-STAN 210-1999). In *Codex Alimentarius, Volume 8: Fats, oils and related products* (2nd ed., revised 2001). FAO/WHO. https://www.fao.org/4/y2774e/y2774e04.htm

Davis, J. P., Price, K. M., Dean, L. L., Sweigart, D. S., Cottonaro, J. M., & Sanders, T. H. (2016). Peanut oil stability and physical properties across a range of industrially relevant oleic acid/linoleic acid ratios. *Peanut Science, 43*(1), 1–11. https://doi.org/10.3146/0095-3679-43.1.1

Ellison, S. L. R., & Williams, A. (Eds.). (2012). *Eurachem/CITAC guide: Quantifying uncertainty in analytical measurement* (3rd ed.). Eurachem. https://www.eurachem.org/index.php/publications/guides/quam

Gopinath, A., Puhan, S., & Nagarajan, G. (2009). Theoretical modeling of iodine value and saponification value of biodiesel fuels from their fatty acid composition. *Renewable Energy, 34*(7), 1806–1811. https://doi.org/10.1016/j.renene.2008.11.023

Hệ Thống Pháp Luật. (n.d.). *Tiêu chuẩn quốc gia TCVN 7597:2018 về dầu thực vật*. https://hethongphapluat.com/tieu-chuan-quoc-gia-tcvn-7597-2018-ve-dau-thuc-vat.html

International Organization for Standardization. (2002). *Animal and vegetable fats and oils — Determination of saponification value* (ISO 3657:2002). https://standards.iteh.ai/catalog/standards/iso/c221b6b1-69c0-4273-94db-66ca44cae7b1/iso-3657-2002

International Organization for Standardization. (2018). *Animal and vegetable fats and oils — Determination of iodine value* (ISO 3961:2018). https://standards.iteh.ai/catalog/standards/iso/83058896-50e2-4ff1-93fe-9867c899a710/iso-3961-2018

International Organization for Standardization. (2020). *Animal and vegetable fats and oils — Determination of acid value and acidity* (ISO 660:2020). https://cdn.standards.iteh.ai/samples/75594/90e8488f0492461cb04d4ac36a77297e/ISO-660-2020.pdf

Joint Committee for Guides in Metrology. (2008). *Evaluation of measurement data — Guide to the expression of uncertainty in measurement* (JCGM 100:2008). BIPM. https://doi.org/10.59161/JCGM100-2008E

Knothe, G. (2002). Structure indices in FA chemistry. How relevant is the iodine value? *Journal of the American Oil Chemists' Society, 79*(9), 847–854. https://doi.org/10.1007/s11746-002-0569-4

Shimamoto, G. G., Aricetti, J. A., & Tubino, M. (2016). A simple, fast, and green titrimetric method for the determination of the iodine value of vegetable oils without Wijs solution (ICl). *Food Analytical Methods, 9*(9), 2479–2483. https://doi.org/10.1007/s12161-016-0401-1

Sklubalová, Z., & Zatloukal, Z. (2005). Systematic study of factors affecting eye drop size and dosing variability. *Die Pharmazie, 60*(12), 917–921. https://pubmed.ncbi.nlm.nih.gov/16398268/

Sklubalová, Z., & Zatloukal, Z. (2006). Study of eye drops dispensing and dose variability by using plastic dropper tips. *Drug Development and Industrial Pharmacy, 32*(2), 197–205. https://doi.org/10.1080/03639040500466130

Wijs, J. J. A. (1900). On the determination of the iodine value. *The Analyst, 25*, 31. https://doi.org/10.1039/an900250031c
