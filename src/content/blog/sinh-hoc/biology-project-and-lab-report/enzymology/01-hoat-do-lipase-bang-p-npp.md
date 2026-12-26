---
title: 'Đo hoạt độ lipase bằng p-NPP: nguyên lý, protocol, cách tính U và nguồn sai số'
type: article
tags:
  - article
  - biology
  - enzymology
  - lipase
  - enzyme-assay
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Hoạt độ lipase bằng
  p-NPP.md
url: /blog/hoat-do-enzyme/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
translationUrl: /en/blog/hoat-do-enzyme/
translationTitle: >-
  Measuring Lipase Activity with p-NPP: Principle, Protocol, Unit Math, and
  Error Sources
description: >-
  Đo hoạt độ lipase bằng p-NPP: vì sao ε của p-nitrophenol đổi theo pH, protocol
  có đối chứng, công thức U/ml, U/mg, katal và checklist báo cáo.
isIndex: false
---
Assay p-nitrophenyl palmitate (p-NPP) đo hoạt độ lipase qua lượng p-nitrophenol màu vàng được giải phóng, đọc ở khoảng 405–410 nm; 1 U là lượng enzyme tạo ra 1 μmol p-nitrophenol mỗi phút. Phép đo rẻ và nhanh, nhưng p-nitrophenol là acid yếu có pKa 7,15 ở 25 °C, nên ở pH 7,5 chỉ khoảng 69 % sản phẩm ở dạng có màu. Dùng hệ số hấp thụ mol đo trong kiềm (18 380 L·mol⁻¹·cm⁻¹) cho mẫu đọc ở pH 7,5 thì hoạt độ bị tính thấp khoảng 31 %. Bài dành cho người làm thực hành enzyme học hoặc khoá luận về lipase: nguyên lý, protocol có đối chứng, công thức đủ thứ nguyên kèm code, và một case study đọc lại số liệu lipase *Pseudomonas brenneri*.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Dựng đường chuẩn p-nitrophenol trong đúng hỗn hợp, đúng bước sóng, cùng cách dừng phản ứng.
- Công thức U/ml cần đủ ΔA, thể tích tổng, hệ số pha loãng, ε × l, thời gian theo phút và thể tích enzyme.
- Luôn có blank cơ chất, blank enzyme, và blank phụ gia khi khảo sát phụ gia.

</div>

## 1. Assay p-NPP đo cái gì

### 1.1. Phản ứng và sản phẩm màu

Lipase (triacylglycerol lipase) thuỷ phân liên kết ester của triglyceride ở bề mặt phân cách dầu/nước, và nhiều lipase còn có hoạt tính esterase. Do đó có nhiều loại assay lipase, khác nhau về nguyên lý, cơ chất và độ nhạy (Gupta et al., 2003). Assay đo quang với ester p-nitrophenyl được dùng rộng rãi vì nhanh, rẻ, chạy được trên microplate; Gupta et al. (2002) công bố một phiên bản p-NPP đơn giản hoá cho cả lipase và esterase.

Lipase cắt liên kết ester giữa palmitic acid (C16:0) và p-nitrophenol, giải phóng palmitic acid và p-nitrophenol (pNP). p-NPP không màu; pNP ion hoá có màu vàng, nên độ hấp thụ quanh 400–410 nm tăng theo lượng sản phẩm. Đây là cùng loại phản ứng thuỷ phân ester như khi xà phòng hoá chất béo (→ [tính chất lý hoá của mỡ trung tính](/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/)), chỉ khác là gốc alcohol được chọn để tạo màu.

```mermaid
flowchart TB
    A["p-nitrophenyl palmitate<br/>(không màu, kỵ nước)"] -->|"lipase + H2O"| B["palmitic acid"]
    A -->|"lipase + H2O"| C["p-nitrophenol (pNP)<br/>dạng acid, không màu"]
    C -- "pH cao hơn pKa 7,15" --> D["p-nitrophenolate<br/>màu vàng, đỉnh ~400 nm"]
    D --> E["Đọc A405 hoặc A410<br/>→ quy ra μmol pNP"]
```

p-NPP rất kỵ nước nên phải nhũ hoá (mục 2), và sản phẩm màu là acid yếu (mục 1.2): hai đặc điểm này sinh ra phần lớn sai số.

### 1.2. pNP là acid yếu: vì sao ε phụ thuộc pH

Dạng acid (phenol) của pNP hấp thụ cực đại ở 317 nm và chiếm ưu thế khi pH dưới 4; dạng phenolate hấp thụ cực đại ở 400 nm và chiếm ưu thế khi pH trên 9; hai phổ cắt nhau tại điểm đẳng quang (isosbestic point) 347 nm (Peng et al., 2016). pKa của pNP trong nước là 7,15 ở 25 °C (Serjeant & Dempsey, 1979), nên quanh pH trung tính cả hai dạng cùng tồn tại.

Hệ số hấp thụ mol (molar absorption coefficient, ε) chuẩn của pNP là 18 380 ± 90 L·mol⁻¹·cm⁻¹ ở 401 nm, trong NaOH 10 mM, 25 °C (Bowers et al., 1980). Trong NaOH, pNP gần như ion hoá hoàn toàn, nên đây là ε của dạng phenolate. Ở pH thấp hơn, phần phenolate tính theo Henderson–Hasselbalch:

$$f_{\text{phenolate}} = \frac{1}{1 + 10^{\,\mathrm{p}K_a - \mathrm{pH}}}$$

```python
import numpy as np

pKa = 7.15          # p-nitrophenol, 25 °C (Serjeant & Dempsey, 1979)
for pH in [6.5, 7.0, 7.5, 8.0, 9.0, 10.0]:
    f = 1 / (1 + 10 ** (pKa - pH))          # phần pNP ở dạng phenolate
    print(f"pH {pH:4.1f}: phenolate = {f:6.1%}  ->  tính thấp {1 - f:6.1%} nếu dùng ε kiềm")
```

Phần phenolate là 41,5 % ở pH 7,0; 69,1 % ở pH 7,5; 87,6 % ở pH 8,0 và 98,6 % ở pH 9,0. Đọc mẫu ở pH 7,5 rồi chia cho ε kiềm thì lượng pNP tính ra chỉ bằng 69 % lượng thật: hoạt độ bị tính thấp khoảng 31 %, ở pH 7,0 là gần 60 %. Sai số này lệch đều về một phía, nên lặp lại bao nhiêu lần cũng không lộ ra.

![Phần p-nitrophenol ở dạng phenolate và mức hoạt độ bị tính thấp khi dùng ε đo trong kiềm, theo pH lúc đọc](/vault-assets/bv-01-hoat-o-lipase-bang-p-npp-1-5d5177a2.webp)
*Hình 1. Phần p-nitrophenol ở dạng phenolate và mức hoạt độ bị tính thấp khi dùng ε đo trong kiềm, theo pH lúc đọc. Tính toán lý thuyết với pKa 7,15 (25 °C), bỏ qua phần hấp thụ nhỏ của dạng acid ở 405 nm.*

Vì pKa đổi theo nhiệt độ và lực ion, con số thật có thể lệch vài phần trăm; kết luận không đổi: ε phải đo trong đúng hỗn hợp dùng để đọc mẫu.

### 1.3. 405 nm hay 410 nm?

Cả 400, 405 và 410 nm đều nằm trên đỉnh hấp thụ rộng của phenolate; Glogauer et al. (2011) chẳng hạn đọc ở 410 nm. Chọn bước sóng nào cũng được, miễn là đường chuẩn pNP đo ở cùng bước sóng, cùng đệm, cùng thể tích và cùng cách dừng phản ứng với mẫu. Có ba cách xử lý ảnh hưởng của pH:

1. **Dừng phản ứng bằng kiềm** để đẩy gần hết pNP về dạng phenolate, rồi dùng đường chuẩn pha trong cùng hỗn hợp đã kiềm hoá.
2. **Dựng đường chuẩn pNP trong chính đệm phản ứng**, đúng pH và nhiệt độ; bắt buộc khi theo dõi liên tục. Glogauer et al. (2011) xác định ε của pNP riêng cho từng điều kiện phản ứng.
3. **Đo ở điểm đẳng quang 347 nm**, nơi độ hấp thụ không phụ thuộc pH; đổi lại độ nhạy giảm khoảng 3 lần so với 400 nm (Peng et al., 2016).

## 2. Protocol chuẩn có giải thích từng bước

Bảng 1 tóm tắt assay chuẩn của Glogauer et al. (2011), một assay liên tục trên microplate được mô tả đủ chi tiết để lặp lại. Có thể đổi thể tích hay nhiệt độ, nhưng nên giữ cấu trúc của nó.

**Bảng 1.** Protocol mẫu cho assay p-NPP liên tục trên microplate (theo Glogauer et al., 2011)

| Bước | Thành phần, điều kiện |
| --- | --- |
| Dung dịch gốc | p-NPP 20 mM trong acetonitrile/isopropanol (1:4, v/v) |
| Cơ chất làm việc | Trộn với đệm Tris-HCl pH 7,5 có CaCl₂ và Triton X-100, khuấy ở 60 °C đến khi trong |
| Hỗn hợp cuối | Tris-HCl 50 mM pH 7,5; CaCl₂ 1 mM; Triton X-100 0,3 %; p-NPP 1 mM; isopropanol 4 %; acetonitrile 1 %; 250 μL |
| Đo | 410 nm, ít nhất 30 phút, 30 °C |
| Chuẩn hoá | ε của pNP xác định ở từng điều kiện; trừ thuỷ phân không do enzyme |
| Tính toán | Vận tốc ban đầu bằng hồi quy tuyến tính; 1 U = 1 μmol pNP/phút |

**Cơ chất và chất nhũ hoá.** Không có chất nhũ hoá, p-NPP kết tủa: độ đục làm tăng độ hấp thụ biểu kiến, còn cơ chất kết tủa không đến được enzyme. Triton X-100 giúp nhũ hoá nhưng, tuỳ nồng độ, cũng có thể làm lipase biến tính (Glogauer et al., 2011), nên nồng độ phải giữ nguyên giữa các điều kiện.

**Đệm và pH.** Ghi loại đệm, nồng độ, pH và cách đo pH, như bộ hướng dẫn STRENDA yêu cầu (STRENDA Commission, 2021). pH lúc đọc lệch 0,5 đơn vị quanh 7,5 là phần phenolate đổi từ 69 % thành 42 % (pH 7,0) hoặc 88 % (pH 8,0).

**Thời gian và tuyến tính.** Assay liên tục lấy vận tốc ban đầu từ hệ số góc đoạn đầu đường tiến trình. Assay điểm cuối (end-point) đọc một lần sau thời gian cố định, nên phải chứng minh trước lượng pNP tăng tuyến tính theo thời gian và tỷ lệ với lượng enzyme, như STRENDA yêu cầu (STRENDA Commission, 2021; xem thêm Bisswanger, 2014). Kiểm tra nhanh: ống có 0,5× enzyme phải cho gần một nửa tín hiệu.

**Dừng phản ứng.** Kanwar et al. (2005) so sánh các cách chặn hoạt tính dư của lipase trong assay p-NPP: làm lạnh trực tiếp giảm 94 %; ethanol:acetone (1:1) lạnh giảm 95 %; SDS 0,05 % (w/v) chặn hoàn toàn; PMSF 15 mM giảm 99,5 %; EDTA 200 mM giảm 100 %. Không nên dừng bằng acid, vì acid chuyển pNP về dạng không màu. Dùng dung dịch dừng nào thì pha đường chuẩn với dung dịch đó.

**Đối chứng.** Mỗi ống trong Bảng 2 trả lời một câu hỏi; bỏ một ống là chấp nhận một nguồn sai số không đo được.

**Bảng 2.** Ma trận đối chứng cho assay p-NPP

| Ống | Enzyme | Cơ chất | Trả lời câu hỏi |
| --- | --- | --- | --- |
| Blank cơ chất | không | có | pNP sinh ra không do enzyme? Dung dịch có đục? |
| Blank enzyme | có | không | Dịch enzyme có màu nền ở 405 nm? |
| Enzyme bất hoạt nhiệt | đã đun sôi | có | Tín hiệu có do xúc tác của protein? |
| Blank phụ gia | không | có, kèm phụ gia | Phụ gia có tự phá cơ chất hay đổi màu? |

Blank phụ gia quan trọng nhất với chất khử: 2-mercaptoethanol và dithiothreitol phân huỷ p-NPP, khiến phép đo màu không còn dùng được (Kanwar et al., 2005). Thiếu ống này, màu vàng do chất khử phá cơ chất bị tính thành hoạt độ enzyme.

**Đường chuẩn pNP.** Ít nhất 5–6 nồng độ, pha trong đúng hỗn hợp phản ứng kể cả dung dịch dừng, cùng thể tích cuối, đo lặp; báo cáo phương trình, R² và khoảng nồng độ. Hệ số góc (trục hoành mol/L) chính là ε × l; với microplate, quang trình phụ thuộc thể tích giếng.

## 3. Tính toán và đơn vị: từ ΔA đến U/mg và katal

### 3.1. U và katal

1 U (đôi khi viết IU) là lượng enzyme xúc tác chuyển hoá 1 μmol cơ chất mỗi phút trong điều kiện xác định (Nomenclature Committee of the International Union of Biochemistry [NC-IUB], 1979). Đơn vị SI là katal, 1 kat = 1 mol/s (Dybkær, 2001; Hofmann & Clokie, 2018), nên 1 U = 1/60 μkat ≈ 16,67 nkat.

**Bảng 3.** Quy đổi đơn vị hoạt độ

| Đại lượng | Đơn vị thường dùng | Quy đổi SI |
| --- | --- | --- |
| Hoạt độ, tổng hoạt độ | U = μmol/phút | 1 U = 16,67 nkat |
| Nồng độ hoạt độ | U/ml | 1 U/ml = 16,67 μkat/L |
| Hoạt độ riêng | U/mg protein | 1 U/mg = 16,67 μkat/g |

### 3.2. Công thức đủ thứ nguyên

Theo Beer–Lambert, $c = \Delta A / (\varepsilon \times l)$ với c tính bằng mol/L. Hoạt độ của dịch enzyme ban đầu:

$$\text{Hoạt độ (U/ml)} = \frac{\Delta A \times V_{\text{tổng}} \times D \times 10^{3}}{\varepsilon \times l \times t \times v}$$

ΔA là độ hấp thụ đã trừ blank; $V_{\text{tổng}}$ là thể tích lúc đọc (ml, tính cả dung dịch dừng); D là hệ số pha loãng dịch enzyme; ε tính bằng L·mol⁻¹·cm⁻¹; l là quang trình (cm); t là thời gian (phút); v là thể tích dịch enzyme đưa vào (ml). Hệ số 10³ đến từ (mol/L) × ml × 10⁻³ L/ml × 10⁶ μmol/mol. Thiếu đại lượng nào, kết quả sai đúng bằng hệ số đó: quên v = 0,1 ml làm kết quả nhỏ đi 10 lần, tính t theo giờ làm kết quả lớn lên 60 lần. Có đường chuẩn trong đúng hỗn hợp thì thay ε × l bằng hệ số góc của nó.

### 3.3. Bốn đại lượng hay bị nhầm

- **Activity (U/ml)**: nồng độ hoạt tính trong dịch.
- **Total activity (U)**: activity × thể tích; dùng tính hiệu suất tinh sạch.
- **Specific activity (U/mg protein)**: chỉ số độ sạch; phải nêu phương pháp đo protein.
- **Residual và relative activity (%)**: residual so với chính mẫu trước khi xử lý; relative so với giá trị cao nhất trong dãy điều kiện. Chú thích hình phải ghi rõ cách nào (→ [độ bền và tính đặc hiệu của enzyme](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

<div class="callout callout-example">
<p class="callout-title">Ví dụ tính tay (số giả định)</p>

$V_{\text{tổng}}$ = 1,0 ml, v = 0,1 ml dịch enzyme pha loãng 10 lần (D = 10), t = 30 phút ở pH 7,5, l = 1 cm, ΔA = 0,45; dịch enzyme ban đầu chứa 0,25 mg protein/ml.
- Dùng ε kiềm 18 380: 0,45 × 1,0 × 10 × 10³ / (18 380 × 1 × 30 × 0,1) = **0,0816 U/ml**.
- Dùng ε hiệu dụng ở pH 7,5 = 18 380 × 0,691 ≈ 12 700: **0,118 U/ml**, cao hơn 45 %.
- Hoạt độ riêng = 0,118 / 0,25 = **0,47 U/mg**; quy ra SI ≈ **1,97 nkat/ml**.

0,0816 bằng 69 % của 0,118: "cao hơn 45 %" và "tính thấp 31 %" là cùng một sai số.

</div>

```python
def hoat_do_U_per_ml(dA, V_tong_ml, v_enzyme_ml, t_phut, eps_l, D=1.0):
    """Hoạt độ (U/ml dịch enzyme ban đầu) từ ΔA đã trừ blank.
    eps_l: ε × l (L/mol), hoặc hệ số góc đường chuẩn khi nồng độ chuẩn tính theo mol/L."""
    umol_pNP = dA / eps_l * V_tong_ml * 1e3        # (mol/L) × ml × 10³ = μmol
    return umol_pNP / t_phut / v_enzyme_ml * D

dA = 0.45                                           # A405 mẫu − các blank (giả định)
U_kiem = hoat_do_U_per_ml(dA, 1.0, 0.1, 30, eps_l=18380 * 1.0, D=10)
U_75   = hoat_do_U_per_ml(dA, 1.0, 0.1, 30, eps_l=18380 * 0.691, D=10)
protein_mg_per_ml = 0.25                            # dịch enzyme ban đầu (giả định)

print(f"ε kiềm        : {U_kiem:.4f} U/ml")
print(f"ε hiệu dụng   : {U_75:.4f} U/ml  (chênh {U_75 / U_kiem - 1:.0%})")
print(f"Hoạt độ riêng : {U_75 / protein_mg_per_ml:.3f} U/mg")
print(f"Quy ra katal  : {U_75 / 60 * 1e3:.3f} nkat/ml")
```

## 4. Các nguồn sai số hệ thống và cách kiểm soát

Sai số hệ thống không giảm khi lặp lại, và độ lệch chuẩn nhỏ có thể che giấu nó. Bảng 4 xếp chúng theo chiều tác động.

**Bảng 4.** Sai số hệ thống trong assay p-NPP

| Nguồn sai số | Hoạt độ tính ra | Cách kiểm soát |
| --- | --- | --- |
| ε không đúng pH, bước sóng, hỗn hợp | thấp hơn thật | Đường chuẩn trong đúng hỗn hợp, hoặc dừng bằng kiềm |
| Thuỷ phân không do enzyme | cao hơn | Blank cơ chất ở từng điều kiện |
| Độ đục do p-NPP kết tủa | cao hơn | Chất nhũ hoá; blank cơ chất |
| Phụ gia phá cơ chất hoặc đổi pH | cao hoặc thấp | Blank phụ gia; đo pH hỗn hợp cuối |
| Mất tuyến tính, vượt dải đo | thấp hơn | Assay liên tục; pha loãng, ghi D |
| Esterase cũng cắt ester pNP | đúng số, sai bản chất | Assay xác nhận trên triglyceride |

**Thuỷ phân không do enzyme.** Một phần p-NPP tự thuỷ phân trong đệm, và mức này phụ thuộc hỗn hợp và điều kiện ủ; Glogauer et al. (2011) trừ nó riêng cho từng điều kiện phản ứng. Khi khảo sát pH, dùng một blank chung ở pH 7,5 cho cả dãy pH 5–10 có thể trừ sai ở mọi điểm còn lại.

**Phụ gia đổi pH.** pH hỗn hợp giảm từ 7,5 xuống 7,2 là phần phenolate giảm từ 69 % xuống 53 % (mục 1.2), dù enzyme không bị ức chế.

**Cơ chất nhân tạo.** Esterase cũng thuỷ phân ester p-nitrophenyl, nhất là ester chuỗi ngắn, nên assay p-NPP đơn lẻ không phân biệt được lipase với esterase (Gupta et al., 2003). Muốn kết luận một enzyme là lipase, cần assay xác nhận trên cơ chất tự nhiên, ví dụ chuẩn độ acid béo giải phóng từ dầu ô liu hoặc tributyrin (pH-stat), hoặc assay huỳnh quang; các tổng quan về phương pháp đo lipase so sánh ưu nhược từng nhóm (Beisson et al., 2000; Hasan et al., 2009; Stoytcheva et al., 2012).

## 5. Thiết kế thí nghiệm đặc tính hoá và thống kê

### 5.1. pH optimum khác pH stability

pH tối ưu (pH optimum) đo hoạt độ ngay trong đệm ở từng pH. Độ bền pH (pH stability) ủ enzyme ở từng pH một thời gian rồi đo bằng assay chuẩn. Hai thiết kế không thay thế nhau.

```mermaid
flowchart TB
    A["Dịch enzyme"] --> B["pH optimum:<br/>phản ứng ngay ở từng pH"]
    A --> C["pH stability:<br/>ủ ở từng pH (ví dụ 24 h)"]
    B --> D["Đường chuẩn pNP riêng cho từng pH,<br/>hoặc dừng bằng kiềm"]
    C --> E["Đưa về pH chuẩn<br/>rồi đo bằng assay chuẩn"]
    D --> F["Báo cáo: relative activity<br/>(% so với pH cao nhất)"]
    E --> G["Báo cáo: residual activity<br/>(% so với trước khi ủ)"]
```

Đo pH optimum bằng p-NPP gặp đúng vấn đề ở mục 1.2: cùng lượng pNP cho màu khác nhau ở pH 6 và pH 9, nên một đường chuẩn chung kéo đường cong pH tối ưu về phía kiềm chỉ vì màu (→ [ảnh hưởng của nhiệt độ, pH và ion lên amylase](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/)).

### 5.2. Nhiệt độ tối ưu và độ bền nhiệt

Nhiệt độ tối ưu đo hoạt độ ngay ở từng nhiệt độ; độ bền nhiệt đo hoạt độ còn lại sau khi ủ. Với bất hoạt bậc nhất:

$$A(t) = A_0\, e^{-k_d t}, \qquad t_{1/2} = \frac{\ln 2}{k_d}$$

Công thức này giúp kiểm tra chéo số liệu: thời gian bán huỷ 190 phút ở 60 °C cho $k_d$ ≈ 0,00365 phút⁻¹, và dự đoán còn khoảng 85 % hoạt độ sau 45 phút ở 60 °C. Ở nhiệt độ cao hơn, $k_d$ lớn hơn, nên hoạt độ còn lại sau cùng thời gian phải thấp hơn.

### 5.3. Ion kim loại và phụ gia

Ghi nồng độ, thời gian và nhiệt độ ủ, và phụ gia có còn trong hỗn hợp lúc đo không; nếu còn, cần blank phụ gia. EDTA làm mất hoạt độ chỉ gợi ý enzyme cần ion kim loại; gọi là metalloenzyme cần thêm bằng chứng, như hoạt độ phục hồi khi thêm lại ion (→ [một số tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/)).

### 5.4. Động học: hồi quy phi tuyến thay cho Lineweaver–Burk

Đồ thị Lineweaver–Burk (1/v theo 1/[S]) khuếch đại sai số ở nồng độ cơ chất thấp: sai lệch nhỏ của v khi v nhỏ thành sai lệch lớn của 1/v, và các điểm đó có đòn bẩy lớn nhất. Nên ước lượng Km và Vmax bằng hồi quy phi tuyến trực tiếp trên v theo [S], kèm sai số chuẩn và khoảng nồng độ cơ chất; STRENDA cũng yêu cầu nêu cách ước lượng thông số và chất lượng khớp (STRENDA Commission, 2021).

Trong mô phỏng ở Hình 2, trung vị hai phương pháp gần như nhau, nhưng 95 % ước lượng phi tuyến nằm trong 0,311–0,514 mM, còn Lineweaver–Burk trải rộng 0,280–0,628 mM. Dữ liệu thật chỉ cho một lần ước lượng, nên phương pháp ít phân tán hơn đáng tin hơn.

![Phân bố Km ước lượng từ 2 000 bộ dữ liệu mô phỏng (Km thật 0,40 mM, Vmax 5,0, S 0,2–2 mM, sai số đo cố định SD 0,15)](/vault-assets/bv-01-hoat-o-lipase-bang-p-npp-2-0313de19.webp)
*Hình 2. Phân bố Km ước lượng từ 2 000 bộ dữ liệu mô phỏng (Km thật 0,40 mM, Vmax 5,0, [S] 0,2–2 mM, sai số đo cố định SD 0,15). Dữ liệu mô phỏng, không phải số đo.*

Trong Python dùng `scipy.optimize.curve_fit`; trong R, package `drc` khớp được nhiều mô hình hồi quy phi tuyến (Ritz & Streibig, 2005). Nền tảng về hồi quy có trong bài [tương quan và hồi quy](/blog/tuong-quan-va-hoi-quy/).

```python
import numpy as np
from scipy.optimize import curve_fit
from scipy import stats

rng = np.random.default_rng(42)
S = np.array([0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0])                    # mM
v = 5.0 * S / (0.40 + S) * (1 + rng.normal(0, 0.05, S.size))           # dữ liệu mô phỏng

mm = lambda S, Vmax, Km: Vmax * S / (Km + S)
p, cov = curve_fit(mm, S, v, p0=[v.max(), np.median(S)])
se = np.sqrt(np.diag(cov))
print(f"Phi tuyến      : Vmax = {p[0]:.2f} ± {se[0]:.2f}, Km = {p[1]:.3f} ± {se[1]:.3f} mM")

lb = stats.linregress(1 / S, 1 / v)                                     # Lineweaver–Burk
print(f"Lineweaver–Burk: Vmax = {1 / lb.intercept:.2f}, Km = {lb.slope / lb.intercept:.3f} mM")
```

### 5.5. Thống kê với n = 3

Ba giếng từ cùng một dịch enzyme là lặp kỹ thuật (technical replicate); ba mẻ lên men độc lập là lặp sinh học (biological replicate). Bài viết phải nói rõ n thuộc loại nào, ghi loại thanh sai số (SD mô tả dữ liệu; SE và khoảng tin cậy 95 % dùng cho suy luận) và giá trị n (Cumming et al., 2007). Với n = 3, độ lớn hiệu ứng kèm khoảng tin cậy hữu ích hơn một giá trị p.

So nhiều phụ gia với một đối chứng bằng nhiều t-test rời làm tăng xác suất dương tính giả. Phương pháp của Dunnett (1955) so nhiều nghiệm thức với một đối chứng mà vẫn kiểm soát sai số loại I cho cả họ so sánh. Khi đối chứng được chuẩn hoá thành 100,00 ± 0,00 %, độ biến thiên của nó đã bị xoá, nên hãy kiểm định trên số liệu thô của từng lần lặp rồi mới quy ra phần trăm (→ [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/), Hypothesis Testing and p-values).

```python
import numpy as np
from scipy.stats import dunnett          # cần SciPy >= 1.11

# Hoạt độ thô (U/ml), 3 lần lặp độc lập mỗi nhóm; số mô phỏng
doi_chung = np.array([1.02, 0.97, 1.01])
CaCl2     = np.array([1.08, 1.04, 1.11])
MgCl2     = np.array([0.93, 0.95, 0.90])
FeCl3     = np.array([0.07, 0.05, 0.08])

kq = dunnett(CaCl2, MgCl2, FeCl3, control=doi_chung)
for ten, p_val in zip(["CaCl2", "MgCl2", "FeCl3"], kq.pvalue):
    print(f"{ten}: p = {p_val:.4f}")
print(kq.confidence_interval())        # khoảng tin cậy 95 % của hiệu (nhóm − đối chứng)
```

Với số mô phỏng này, cả ba nhóm khác đối chứng ở mức p < 0,05, nhưng khoảng tin cậy cho thấy CaCl₂ chỉ tăng 0,01–0,14 U/ml, còn FeCl₃ giảm 0,87–1,00 U/ml, tức còn khoảng 7 % hoạt độ đối chứng.

## 6. Case study: đọc lại số liệu lipase *Pseudomonas brenneri*

Priyanka et al. (2020) phân lập từ đất một chủng *P. brenneri* tiết lipase ngoại bào bền nhiệt và bền dung môi, tinh sạch một phần enzyme và dùng nó tổng hợp methyl ester của acid béo (FAME) từ dầu ô liu. Toàn văn được mở công khai, nên đây là bài tập tốt để áp dụng mục 1–5, với tinh thần đặt câu hỏi chứ không phủ nhận kết quả.

**Phương pháp đo.** Hoạt độ được đo bằng p-NPP ở pH 7,5, dẫn theo Winkler và Stuckmann (1979) và phương pháp của Glogauer et al. (2011) có điều chỉnh: điều kiện vận tốc ban đầu, ủ tĩnh 30 phút ở 28 °C. Phần phương pháp không nêu bước sóng, ε hay đường chuẩn, chất nhũ hoá và cách dừng phản ứng.

**Bảng tinh sạch.** Chú thích Bảng 1 của bài báo nêu hiệu suất tổng (overall yield) 56,89 %. Tính lại từ cột tổng hoạt độ cho thấy cột hiệu suất từ bước kết tủa kiềm trở đi là hiệu suất từng bước so với bước liền trước (Bảng 5).

**Bảng 5.** Bảng tinh sạch lipase *P. brenneri* tính lại (số liệu gốc từ Priyanka et al., 2020)

| Bước | Tổng hoạt độ (IU) | Protein (mg) | Hoạt độ riêng (IU/mg) | Cột "yield" (%) | Hiệu suất bước (%) | Hiệu suất tổng (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Dịch nổi không tế bào | 120,9 | 86,1 | 1,40 | 100 | — | 100 |
| Thẩm tích | 114,7 | 58,5 | 1,96 | 94,86 | 94,9 | 94,9 |
| Kết tủa kiềm | 102,8 | 51,2 | 2,01 | 89,57 | 89,6 | 85,0 |
| Trao đổi anion | 58,5 | 18,4 | 3,18 | 56,89 | 56,9 | **48,4** |

Hoạt độ riêng khớp phép chia, độ sạch sau trao đổi anion là 2,26 lần như bài báo ghi. Cột hiệu suất trong bài khớp hiệu suất từng bước (sai khác dưới 0,1 điểm phần trăm, do làm tròn), còn hiệu suất tổng là 58,5/120,9 = 48,4 %. Bảng tinh sạch nên ghi cả hai cột với tên rõ ràng (→ [tinh sạch protease từ nọc nhện](/blog/tinh-sach-enzyme/)).

```python
import pandas as pd

bang = pd.DataFrame({
    "buoc": ["Dịch nổi không tế bào", "Thẩm tích", "Kết tủa kiềm", "Sắc ký AEX"],
    "tong_hoat_do_IU": [120.9, 114.7, 102.8, 58.5],
    "protein_mg": [86.1, 58.5, 51.2, 18.4],
})
bang["hoat_do_rieng"] = bang.tong_hoat_do_IU / bang.protein_mg
bang["do_sach_lan"] = bang.hoat_do_rieng / bang.hoat_do_rieng.iloc[0]
bang["hieu_suat_tong_%"] = bang.tong_hoat_do_IU / bang.tong_hoat_do_IU.iloc[0] * 100
bang["hieu_suat_buoc_%"] = bang.tong_hoat_do_IU / bang.tong_hoat_do_IU.shift(1) * 100
print(bang.round(2).to_string(index=False))
```

**Thông số động học.** Bài báo báo cáo Vmax = 5,17 ± 0,12 mmol/phút/mg và Km = 0,37 ± 0 mM, ước lượng bằng Lineweaver–Burk với p-NPP 0,2–2 mM ở 28 °C. 5,17 mmol/phút/mg bằng 5 170 U/mg, gấp khoảng 1 600 lần hoạt độ riêng 3,18 U/mg của chính chế phẩm này. Với Km 0,37 mM, muốn hoạt độ đo được chỉ bằng 1/1 600 Vmax thì p-NPP trong assay chuẩn phải dưới 1 μM, khó xảy ra với assay đo quang. Con số phù hợp hơn với đơn vị μmol/phút/mg, nhưng cần tác giả xác nhận. Km có độ lệch chuẩn bằng 0 sau ba thí nghiệm độc lập cũng bất thường.

**pH: độ bền hay tối ưu?** Enzyme được ủ 24 h ở 28 °C trong các đệm pH 3,0–10,0 rồi đo bằng assay chuẩn, tính phần trăm so với giá trị cao nhất: đó là thiết kế độ bền pH. Kết quả cho hơn 90 % hoạt độ tương đối từ pH 5,0 đến 8,0; phần bàn luận gọi pH 6,0–8,0 là "pH tối ưu", phần tóm tắt viết enzyme hoạt động ở pH 5,0–9,0. Thực chất đây là độ bền pH sau 24 h; pH tối ưu chưa được đo trực tiếp.

**Nhiệt độ.** Enzyme còn hơn 80 % hoạt độ sau 45 phút ở 70 °C, và thời gian bán huỷ ở 60 °C là 190 phút (chỉ đo ở 60 °C). Để còn hơn 80 % sau 45 phút ở 70 °C, $k_d$ ở 70 °C phải dưới ln(1/0,8)/45 ≈ 0,0050 phút⁻¹, tức không quá khoảng 1,4 lần $k_d$ ở 60 °C. Điều này nên được kiểm tra bằng cách đo t½ ở thêm một nhiệt độ.

**Bảng phụ gia.** Phụ gia dùng ở 10 mM, ủ 24 h ở 28 °C. "4-mercaptaethanol" trong bảng không phải tên một hợp chất có thật (ethanol chỉ có hai carbon); nhiều khả năng đó là 2-mercaptoethanol, nhưng cần tác giả xác nhận. Khi đó, hoạt độ còn lại 103,10 ± 2,13 % cần đọc kèm câu hỏi: 2-mercaptoethanol còn trong hỗn hợp đo có phá p-NPP không (Kanwar et al., 2005)? Phương pháp không nhắc blank phụ gia, nên con số chưa đủ để kết luận enzyme không có cầu disulfide thiết yếu. Tên "MnCl₃" (bàn luận viết Mn³⁺) cũng cần đối chiếu với tác giả. Đối chứng ghi 100,00 ± 0,00 và so sánh bằng t-test: đúng tình huống của mục 5.5. Thêm một chỗ cần đọc chéo: phần phương pháp ghi tỷ lệ mol methanol:dầu 9:1 cho phản ứng tổng hợp FAME, phần kết quả ghi dầu ô liu:methanol 1:12.

**Điều bài báo làm tốt.** Ba lần lặp độc lập với SD ghi rõ trong chú thích; độ bền dung môi đo ở hai nhiệt độ: sau 24 h trong methanol 20 %, enzyme còn 80,02 % hoạt độ ở 28 °C và 91,55 % ở 40 °C.

## 7. Checklist báo cáo hoạt độ lipase đo bằng p-NPP

STRENDA (Standards for Reporting Enzymology Data) là bộ thông tin tối thiểu khi công bố dữ liệu enzyme (Tipton et al., 2014; Swainston et al., 2018); phiên bản 1.8 (30/11/2021) gồm Level 1A mô tả thí nghiệm và Level 1B mô tả dữ liệu hoạt độ (STRENDA Commission, 2021). Bảng 6 rút gọn chúng cho assay p-NPP.

**Bảng 6.** Checklist 10 mục khi báo cáo hoạt độ lipase bằng p-NPP

| # | Mục | Cần ghi |
| --- | --- | --- |
| 1 | Enzyme | Nguồn, mức tinh sạch, nồng độ protein và phương pháp đo protein |
| 2 | Cơ chất | Nồng độ p-NPP, dung môi, chất nhũ hoá |
| 3 | Đệm | Loại, nồng độ, pH và cách đo pH; ion thêm vào |
| 4 | Nhiệt độ, thể tích | Nhiệt độ ủ; thể tích; cuvette hay microplate |
| 5 | Tuyến tính | Liên tục hay điểm cuối; bằng chứng vận tốc ban đầu |
| 6 | Đo quang | Bước sóng; quang trình; ε và nguồn, hoặc đường chuẩn pNP |
| 7 | Dừng phản ứng | Chất dùng, nồng độ |
| 8 | Đối chứng | Các blank và cách trừ |
| 9 | Đơn vị | Định nghĩa U; công thức tính |
| 10 | Thống kê | Số lần lặp và loại lặp; thanh sai số; phép kiểm định; cách tính Km, Vmax |

Mục nào không điền được là mục người đọc phải đoán.

## 8. Câu hỏi thường gặp

**Hệ số hấp thụ mol của p-nitrophenol là bao nhiêu?** 18 380 ± 90 L·mol⁻¹·cm⁻¹ ở 401 nm trong NaOH 10 mM, 25 °C (Bowers et al., 1980); chỉ đúng khi pNP gần như ion hoá hoàn toàn.

**Nên đọc ở 405 nm hay 410 nm?** Bước sóng nào cũng được, miễn là đường chuẩn pNP đo ở cùng bước sóng và trong cùng hỗn hợp với mẫu (mục 1.3).

**Dừng phản ứng bằng gì?** SDS 0,05 % chặn hoàn toàn hoạt độ lipase còn lại, EDTA 200 mM làm giảm 100 % (Kanwar et al., 2005). Không dùng acid, vì acid làm pNP mất màu.

**1 U bằng bao nhiêu katal?** 1 U = 1 μmol/phút ≈ 16,67 nkat.

## 9. Kết luận

Assay p-NPP tốt cho sàng lọc chủng, so sánh điều kiện lên men hay theo dõi tinh sạch trong cùng một phòng thí nghiệm. Để con số U/mg có nghĩa với người khác, cần đường chuẩn pNP trong đúng hỗn hợp, bằng chứng vận tốc ban đầu, đủ ống blank và công thức đủ thứ nguyên; muốn khẳng định enzyme là lipase, thêm một assay trên triglyceride.

Bài tiếp theo trong series đi sâu vào lipase *P. brenneri* và hướng ứng dụng biodiesel (→ [lipase từ *Pseudomonas brenneri*](/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/)); bài về [hoạt độ amylase](/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/) cho thấy cùng nguyên tắc áp dụng cho một assay khác.

## Tài liệu tham khảo

Beisson, F., Tiss, A., Rivière, C., & Verger, R. (2000). Methods for lipase detection and assay: A critical review. *European Journal of Lipid Science and Technology, 102*(2), 133–153. https://doi.org/10.1002/(SICI)1438-9312(200002)102:2<133::AID-EJLT133>3.0.CO;2-X

Bisswanger, H. (2014). Enzyme assays. *Perspectives in Science, 1*(1–6), 41–55. https://doi.org/10.1016/j.pisc.2014.02.005

Bowers, G. N., Jr., McComb, R. B., Christensen, R. G., & Schaffer, R. (1980). High-purity 4-nitrophenol: Purification, characterization, and specifications for use as a spectrophotometric reference material. *Clinical Chemistry, 26*(6), 724–729. https://doi.org/10.1093/clinchem/26.6.724

Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology, 177*(1), 7–11. https://doi.org/10.1083/jcb.200611141

Dunnett, C. W. (1955). A multiple comparison procedure for comparing several treatments with a control. *Journal of the American Statistical Association, 50*(272), 1096–1121. https://doi.org/10.1080/01621459.1955.10501294

Dybkær, R. (2001). Unit "katal" for catalytic activity (IUPAC Technical Report). *Pure and Applied Chemistry, 73*(6), 927–931. https://doi.org/10.1351/pac200173060927

Glogauer, A., Martini, V. P., Faoro, H., Couto, G. H., Müller-Santos, M., Monteiro, R. A., Mitchell, D. A., de Souza, E. M., Pedrosa, F. O., & Krieger, N. (2011). Identification and characterization of a new true lipase isolated through metagenomic approach. *Microbial Cell Factories, 10*, 54. https://doi.org/10.1186/1475-2859-10-54

Gupta, N., Rathi, P., & Gupta, R. (2002). Simplified para-nitrophenyl palmitate assay for lipases and esterases. *Analytical Biochemistry, 311*(1), 98–99. https://doi.org/10.1016/S0003-2697(02)00379-2

Gupta, R., Rathi, P., Gupta, N., & Bradoo, S. (2003). Lipase assays for conventional and molecular screening: An overview. *Biotechnology and Applied Biochemistry, 37*(1), 63–71. https://doi.org/10.1042/BA20020059

Hasan, F., Shah, A. A., & Hameed, A. (2009). Methods for detection and characterization of lipases: A comprehensive review. *Biotechnology Advances, 27*(6), 782–798. https://doi.org/10.1016/j.biotechadv.2009.06.001

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Kanwar, S. S., Kaushal, R. K., Jawed, A., Gupta, R., & Chimni, S. S. (2005). Methods for inhibition of residual lipase activity in colorimetric assay: A comparative study. *Indian Journal of Biochemistry & Biophysics, 42*(4), 233–237. https://pubmed.ncbi.nlm.nih.gov/23923547/

Nomenclature Committee of the International Union of Biochemistry. (1979). Units of enzyme activity. *European Journal of Biochemistry, 97*(2), 319–320. https://doi.org/10.1111/j.1432-1033.1979.tb13116.x

Peng, Y., Fu, S., Liu, H., & Lucia, L. A. (2016). Accurately determining esterase activity via the isosbestic point of p-nitrophenol. *BioResources, 11*(4), 10099–10111. https://doi.org/10.15376/biores.11.4.10099-10111

Priyanka, P., Kinsella, G. K., Henehan, G. T., & Ryan, B. J. (2020). Isolation and characterization of a novel thermo-solvent-stable lipase from *Pseudomonas brenneri* and its application in biodiesel synthesis. *Biocatalysis and Agricultural Biotechnology, 29*, 101806. https://doi.org/10.1016/j.bcab.2020.101806 (toàn văn mở: https://arrow.tudublin.ie/schfsehart/380)

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5). https://doi.org/10.18637/jss.v012.i05

Serjeant, E. P., & Dempsey, B. (1979). *Ionisation constants of organic acids in aqueous solution* (IUPAC Chemical Data Series No. 23). Pergamon Press. Giá trị pKa của 4-nitrophenol tra qua PubChem CID 980: https://pubchem.ncbi.nlm.nih.gov/compound/980

Stoytcheva, M., Montero, G., Zlatev, R., León, J. A., & Gochev, V. (2012). Analytical methods for lipases activity determination: A review. *Current Analytical Chemistry, 8*(3), 400–407. https://doi.org/10.2174/157341112801264879

STRENDA Commission. (2021). *STRENDA Guidelines: Level 1A and Level 1B* (Version 1.8). Beilstein-Institut. https://doi.org/10.3762/strenda.18

Swainston, N., Baici, A., Bakker, B. M., Cornish-Bowden, A., Fitzpatrick, P. F., Halling, P., Leyh, T. S., O'Donovan, C., Raushel, F. M., Reschel, U., Rohwer, J. M., Schnell, S., Schomburg, D., Tipton, K. F., Tsai, M.-D., Westerhoff, H. V., Wittig, U., Wohlgemuth, R., & Kettner, C. (2018). STRENDA DB: Enabling the validation and sharing of enzyme kinetics data. *The FEBS Journal, 285*(12), 2193–2204. https://doi.org/10.1111/febs.14427

Tipton, K. F., Armstrong, R. N., Bakker, B. M., Bairoch, A., Cornish-Bowden, A., Halling, P. J., Hofmeyr, J.-H., Leyh, T. S., Kettner, C., Raushel, F. M., Rohwer, J., Schomburg, D., & Steinbeck, C. (2014). Standards for Reporting Enzyme Data: The STRENDA Consortium: What it aims to do and why it should be helpful. *Perspectives in Science, 1*(1–6), 131–137. https://doi.org/10.1016/j.pisc.2014.02.012

Winkler, U. K., & Stuckmann, M. (1979). Glycogen, hyaluronate, and some other polysaccharides greatly enhance the formation of exolipase by *Serratia marcescens*. *Journal of Bacteriology, 138*(3), 663–670. https://doi.org/10.1128/jb.138.3.663-670.1979
