---
title: 'PCR từ nguyên lý đến biến thể: Taq, hiệu suất, master mix và chống ngoại nhiễm'
type: article
tags:
  - article
  - biology
  - molecular-biology
  - pcr
  - genetics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Genetics
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - PCR - Các vấn đề cơ
  bản.md
url: /blog/cac-van-de-co-ban-polymerase-chain-reaction/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
translationUrl: /en/blog/cac-van-de-co-ban-polymerase-chain-reaction/
translationTitle: >-
  PCR from Principle to Variants: Taq, Efficiency, Master Mix and Contamination
  Control
description: >-
  PCR là gì, vì sao 2ⁿ chỉ là cận trên, Taq tối ưu 80 °C, cách pha master mix 25
  µl, dUTP/UNG, nested, touchdown, hot-start và RT-PCR.
isIndex: false
---
PCR (polymerase chain reaction, phản ứng chuỗi polymerase) nhân một đoạn DNA xác định trong ống nghiệm bằng các chu kỳ ba bước nhiệt: biến tính khoảng 94 °C, bắt cặp mồi thường ở 55–65 °C và kéo dài ở khoảng 72 °C. Sau n chu kỳ, số bản sao tối đa là N₀·2ⁿ. Phản ứng thật chỉ đạt N₀·(1+E)ⁿ với hiệu suất E nhỏ hơn 1, rồi chững lại ở pha plateau; 30 chu kỳ với E = 0,9 cho ít hơn mức lý thuyết khoảng 4,7 lần. Mỗi cải tiến của PCR giải một vấn đề cụ thể: polymerase chịu nhiệt để khỏi thêm enzyme sau mỗi lần biến tính, dUTP/UNG để chặn sản phẩm cũ, hot-start và touchdown để chặn mồi bắt cặp sai, RT-PCR khi đích là RNA. Bài viết dành cho sinh viên Sinh học, Y – Dược năm 2–3 và người mới vào phòng thí nghiệm sinh học phân tử.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- 2ⁿ là cận trên: với E = 0,8, ba mươi chu kỳ cho ít hơn 2³⁰ khoảng 24 lần.
- DNA polymerase của *Thermus aquaticus* có nhiệt độ tối ưu 80 °C; 72 °C là nhiệt độ kéo dài quy ước, nằm trong khoảng 70–80 °C.
- dUTP/UNG giảm nhiễm sản phẩm cũ nhưng không xoá hết 250 bản sao ở điều kiện khuyến nghị; đối chứng âm vẫn bắt buộc.

</div>

## 1. PCR là gì và một chu kỳ nhiệt diễn ra thế nào

Một phản ứng PCR gồm DNA khuôn chứa đoạn đích, hai mồi (primer) là oligonucleotide bám vào hai đầu đoạn đích trên hai mạch ngược chiều, bốn loại dNTP, ion Mg²⁺, dung dịch đệm và một DNA polymerase chịu nhiệt (Lorenz, 2012). Máy luân nhiệt (thermal cycler) lặp lại ba bước:

1. **Biến tính (denaturation)**, khoảng 94 °C: hai mạch DNA tách nhau.
2. **Bắt cặp (annealing)**, thường 55–65 °C: mồi bắt cặp bổ sung với hai đầu đoạn đích.
3. **Kéo dài (extension)**, khoảng 72 °C: polymerase gắn dNTP vào đầu 3′ của mồi, tổng hợp mạch mới theo chiều 5′→3′ như khi [nhân đôi DNA](/blog/nhan-doi-dna-phien-ma-va-dich-ma/) trong tế bào.

```mermaid
flowchart TB
    A["Biến tính ~94 °C<br/>tách hai mạch"] --> B["Bắt cặp 55–65 °C<br/>mồi bám vào khuôn"]
    B --> C["Kéo dài ~72 °C<br/>polymerase nối dNTP vào đầu 3′"]
    C -->|"lặp 25–40 chu kỳ"| A
```

Polymerase chỉ kéo dài được khi nucleotide ở đầu 3′ của mồi bắt cặp đúng với mạch khuôn, nên mồi quyết định PCR nhân đoạn nào. Mồi bám nhầm vào vị trí gần giống, hoặc bám vào nhau, thì phản ứng vẫn chạy nhưng sinh sản phẩm lạ; mục 4 và mục 6 bàn cách chặn lỗi này.

Ở chu kỳ đầu, mạch mới tổng hợp trên DNA hệ gene không có điểm dừng xác định nên dài hơn đoạn đích. Chỉ khi mạch ấy làm khuôn cho mồi còn lại, sản phẩm mới bị chặn đúng ở hai đầu mồi. Từ đó sản phẩm độ dài xác định tăng theo cấp số nhân, còn sản phẩm dài chỉ tăng tuyến tính, nên sau khoảng chục chu kỳ gần như mọi bản sao của vùng đích là đoạn nằm giữa hai mồi.

## 2. Vì sao 2ⁿ chỉ là cận trên

### 2.1. Mô hình hiệu suất

Nếu mỗi chu kỳ nhân đôi mọi phân tử đích thì sau n chu kỳ có N = N₀·2ⁿ bản sao. Trong ống thật, một phần phân tử không được mồi bám kịp hoặc không được kéo dài hết. Mô hình N = N₀·(1+E)ⁿ, với 0 ≤ E ≤ 1, gói điều đó vào một con số: E là tỷ lệ phân tử được nhân đôi mỗi chu kỳ. "Sau n chu kỳ có 2ⁿ bản sao" là trường hợp riêng E = 1. Chênh lệch giữa E = 1 và E = 0,9 nghe nhỏ nhưng bị nâng lên lũy thừa 30 (Bảng 1).

**Bảng 1.** Số bản sao tạo từ một phân tử khuôn sau 30 chu kỳ

| E | N/N₀ sau 30 chu kỳ | Ít hơn 2³⁰ |
| --- | --- | --- |
| 1,00 | 1,07×10⁹ | 1 lần |
| 0,95 | 5,0×10⁸ | 2,1 lần |
| 0,90 | 2,3×10⁸ | 4,7 lần |
| 0,80 | 4,6×10⁷ | 24 lần |

```python
n = 30
for E in [1.0, 0.95, 0.9, 0.8]:
    N = (1 + E) ** n          # N0 = 1 bản sao khuôn
    print(f"E = {E:.2f}: {N:.2e} bản sao, ít hơn 2^30 {2**n / N:.1f} lần")
```

Có thể tính ngược. Saiki et al. (1985), công bố PCR đầu tiên, báo cáo số bản sao đoạn β-globin tăng khoảng 220.000 lần. Từ N/N₀ = (1+E)ⁿ suy ra E = (N/N₀)^(1/n) − 1. Tóm tắt bài báo không ghi số chu kỳ, nên đoạn code dưới đây chỉ minh hoạ E thay đổi theo giả định: 20 chu kỳ cho E ≈ 0,85, 25 chu kỳ cho E ≈ 0,64. Muốn biết E thật, bạn cần số chu kỳ trong phần phương pháp của toàn văn.

```python
fold = 220_000                 # Saiki et al. (1985)
for n in [20, 25, 30]:
    E = fold ** (1 / n) - 1
    print(f"Nếu {n} chu kỳ: E = {E:.2f}")
```

### 2.2. Pha plateau

Ở các chu kỳ muộn, lượng sản phẩm gần như đứng yên: đó là pha plateau. Kainz (2000) thêm sẵn một mảnh DNA sợi kép 1 kb vào phản ứng để giả lập cuối phản ứng: khi số mảnh dư khoảng 30 lần so với số phân tử polymerase, Taq, Tfl và Pwo đều bị ức chế hoàn toàn. Thêm polymerase vào hỗn hợp đã chạy nhiều chu kỳ thì hoạt tính phục hồi đáng kể. Tác giả kết luận nguyên nhân chính của plateau là polymerase gắn vào chính sản phẩm khuếch đại.

![Số bản sao theo chu kỳ, khởi đầu từ 100 bản sao, với E = 1](/vault-assets/bv-02-pcr-cac-van-e-co-ban-1-778191a2.webp)
*Hình 1. Số bản sao theo chu kỳ, khởi đầu từ 100 bản sao, với E = 1; 0,9; 0,8 và một đường E = 0,9 có pha plateau. Dữ liệu mô phỏng từ công thức; mức trần 10¹¹ bản sao của đường plateau đặt tuỳ ý.*

Hệ quả: ở PCR điểm cuối (end-point), độ đậm của băng sau 35 chu kỳ phản ánh mức plateau nhiều hơn lượng khuôn ban đầu. Muốn định lượng, bạn phải đo trong pha tăng theo cấp số nhân.

### 2.3. Ước lượng E trong real-time PCR

Real-time PCR đo huỳnh quang sau từng chu kỳ. Chu kỳ ngưỡng Ct là lúc tín hiệu vượt ngưỡng; Ct giảm tuyến tính theo log₁₀N₀ với độ dốc −1/log₁₀(1+E). Độ dốc −3,32 ứng với E = 1, độ dốc −3,6 ứng với E ≈ 0,9.

```python
for slope in [-3.32, -3.45, -3.6]:
    E = 10 ** (-1 / slope) - 1
    print(f"slope = {slope}: E = {E:.2f}")
```

E lấy được từ đường chuẩn pha loãng hoặc từ pha log-tuyến tính của từng mẫu; sai số khi trừ nền (baseline) lan thẳng sang E (Ruijter et al., 2009). Hướng dẫn MIQE yêu cầu báo cáo hiệu suất và cách ước lượng nó (Bustin et al., 2009). Phần định lượng biểu hiện gene đi tiếp trong [transcriptomics](/blog/transcriptomics-rna-seq-va-single-cell/).

## 3. Taq polymerase: vì sao kéo dài ở 72 °C

Phản ứng năm 1985 dùng DNA polymerase của *Escherichia coli* (Saiki et al., 1985). Enzyme này hỏng ở mỗi lần biến tính, nên sau từng chu kỳ người làm phải mở ống thêm enzyme. Lời giải đến từ *Thermus aquaticus*, vi khuẩn ưa nhiệt cực đoan do Brock và Freeze (1969) mô tả. Chien et al. (1976) tinh sạch DNA polymerase của loài này và đo được nhiệt độ tối ưu 80 °C. Enzyme bắt buộc cần ion hoá trị hai (Mg²⁺ tốt, Mn²⁺ kém hơn), có pH tối ưu 8,0 trong đệm Tris-HCl, khối lượng khoảng 63.000–68.000 và không có hoạt tính exonuclease sợi đơn.

Saiki et al. (1988) đưa enzyme này vào PCR. Không còn phải mở ống thêm enzyme, và vì bắt cặp, kéo dài được ở nhiệt độ cao hơn nên độ đặc hiệu, hiệu suất, độ nhạy và độ dài sản phẩm đều tăng. Trình tự đơn bản được khuếch đại hơn 10 triệu lần, đoạn tới 2.000 bp nhân dễ dàng. Một năm sau, Lawyer et al. (1989) tách dòng gene polymerase dài 2.499 bp, mã hoá 832 amino acid, và biểu hiện được nó trong *E. coli*, mở đường cho Taq tái tổ hợp.

Vậy sao không kéo dài ở 80 °C? Con số 80 °C đo trên DNA tuyến ức bê đã hoạt hoá trong điều kiện thử enzyme, không phải trong một chu kỳ PCR có mồi ngắn vừa bám vào khuôn (Chien et al., 1976). Lorenz (2012) cho khoảng kéo dài tối ưu của Taq là 70–80 °C, và 72 °C nằm trong khoảng ấy. Taq cần khoảng 1 phút cho 2 kb đầu, thêm 1 phút cho mỗi kb tiếp theo: đoạn 1,25 kb cần 1 phút, đoạn 4 kb khoảng 3 phút. Khi sản phẩm dùng để tách dòng hay giải trình tự, Pfu là lựa chọn cho độ chính xác cao; enzyme này kéo dài tối ưu ở 75 °C và chậm hơn, khoảng 2 phút mỗi kb (Lorenz, 2012).

## 4. Mồi, nhiệt độ bắt cặp và master mix 25 µl

### 4.1. Thiết kế mồi và chọn Ta

Quy tắc thiết kế mồi thường dùng: dài 15–30 nucleotide; Tm ở 52–58 °C; Tm hai mồi lệch nhau không quá 5 °C; đầu 3′ kết thúc bằng G hoặc C; đầu 3′ của hai mồi không bổ sung với nhau hay với chỗ khác trên chính mồi, để tránh dimer mồi (primer dimer) và cấu trúc kẹp tóc (Lorenz, 2012). Tm phụ thuộc độ dài và tỷ lệ G + C; cách tính chính xác hơn dùng mô hình nearest-neighbor (SantaLucia, 1998).

Ta thường đặt thấp hơn Tm khoảng 5 °C (Lorenz, 2012), nhưng đó chỉ là điểm xuất phát. Rychlik et al. (1990) cho thấy Ta tối ưu phụ thuộc Tm của cặp mồi–khuôn kém bền hơn và Tm của sản phẩm, với giá trị tính toán khớp thực nghiệm trong khoảng 0,7 °C. Ta thấp hay cao hơn tối ưu đều có thể sinh sản phẩm lạ và giảm lượng sản phẩm. Khi một cặp mồi mới cho nhiều băng, cách thông thường là chạy gradient Ta hoặc chuyển sang touchdown (mục 6.2).

### 4.2. Tính master mix cho một phản ứng 25 µl

Bảng 2 là một bài tập tính thể tích cho phản ứng 25 µl, gồm 20 µl master mix và 5 µl mẫu, có thêm dUTP và UNG để chống ngoại nhiễm (mục 5). Thể tích tính theo C₁V₁ = C₂V₂, với V₂ = 25 µl. Bảng cho thấy cách tính, không phải công thức để chép nguyên: tỷ lệ dUTP/dTTP và liều UNG lấy theo hướng dẫn của bộ kit (mục 5.1 và 5.2).

**Bảng 2.** Ví dụ tính master mix cho phản ứng 25 µl (20 µl mix + 5 µl mẫu); dòng dUTP và UNG chỉ minh hoạ phép tính

| Thành phần | Nồng độ gốc | Nồng độ hoặc lượng cuối | µl/phản ứng | µl/100 phản ứng |
| --- | --- | --- | --- | --- |
| PCR buffer | 10× | 1× | 2,5 | 250 |
| MgCl₂ | 50 mM | 1,5 mM | 0,75 | 75 |
| dNTP | 25 mM mỗi loại | 200 µM mỗi loại | 0,2 | 20 |
| Mồi xuôi | 100 µM (100 pmol/µl) | 0,4 µM (10 pmol) | 0,1 | 10 |
| Mồi ngược | 100 µM (100 pmol/µl) | 0,4 µM (10 pmol) | 0,1 | 10 |
| dUTP | 100 mM | 200 µM | 0,05 | 5 |
| Taq polymerase | 5 U/µl | 1,25 U | 0,25 | 25 |
| UNG | 1 U/µl | 1 U | 1,0 | 100 |
| Nước khử ion | – | – | 15,05 | 1.505 |
| **Tổng mix** | | | **20,0** | **2.000** |

```python
import pandas as pd

V_RXN, V_MIX, N_RXN = 25, 20, 100   # µl phản ứng, µl mix, số phản ứng
mix = pd.DataFrame([
    ("PCR buffer", 10, 1),            # ×
    ("MgCl2 (mM)", 50, 1.5),
    ("dNTP mỗi loại (mM)", 25, 0.2),
    ("Mồi xuôi (µM)", 100, 0.4),      # 100 pmol/µl = 100 µM
    ("Mồi ngược (µM)", 100, 0.4),
    ("dUTP (mM)", 100, 0.2),
], columns=["thanh_phan", "goc", "cuoi"])
mix["ul_1"] = mix["cuoi"] * V_RXN / mix["goc"]          # C1·V1 = C2·V2
# enzyme tính theo đơn vị: V = số U cần / (U/µl)
enz = pd.DataFrame([("Taq (5 U/µl), 1,25 U", 1.25 / 5),
                    ("UNG (1 U/µl), 1 U", 1 / 1)], columns=["thanh_phan", "ul_1"])
tab = pd.concat([mix[["thanh_phan", "ul_1"]], enz], ignore_index=True)
tab.loc[len(tab)] = ["Nước", V_MIX - tab["ul_1"].sum()]
tab["ul_100"] = tab["ul_1"] * N_RXN
print(tab.round(2).to_string(index=False))
print("Tổng/phản ứng:", round(tab["ul_1"].sum(), 2), "µl")   # 20.0
```

Khi đọc Bảng 2, để ý bốn chỗ:

- **Đơn vị mồi.** 10 pmol trong 25 µl là 0,4 µM. Lorenz (2012) dùng 20–50 pmol mỗi mồi cho 50 µl, tức 0,4–1 µM. Gặp protocol ghi "pmol", hãy quy ra µM trước khi so sánh.
- **Mg²⁺ có thể đã có sẵn.** Một số buffer 10× chứa sẵn 15 mM MgCl₂, tức 1,5 mM ở 1× (Lorenz, 2012); thêm 0,75 µl MgCl₂ 50 mM nữa thì Mg²⁺ cuối là 3 mM. Chỉnh Mg²⁺ và chỉnh Ta là hai điều chỉnh hay cần nhất khi tối ưu PCR (Lorenz, 2012).
- **dNTP.** PCR chịu được 20–200 µM mỗi loại; quá nhiều dNTP lại ức chế phản ứng (Lorenz, 2012).
- **Thể tích dưới 1 µl.** Sáu trong chín dòng nhỏ hơn 1 µl, có dòng chỉ 0,05 µl, nên phải pha master mix cho nhiều phản ứng, tính cả đối chứng và phần dư cho hao hụt.

Còn một thành phần không nằm trong bảng: chất lượng khuôn. Chất ức chế đi theo DNA làm giảm độ nhạy và có thể gây âm tính giả (Schrader et al., 2012). Với DNA thực vật, bài [tách chiết DNA thực vật bằng CTAB](/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/) bàn cách đánh giá độ sạch của khuôn.

## 5. Chống ngoại nhiễm: dUTP/UNG và đối chứng âm

### 5.1. Cơ chế dUTP/UNG

Theo Bảng 1, mỗi phân tử khuôn có thể sinh hàng chục đến hàng trăm triệu bản sao của đúng đoạn mà phản ứng sau cũng sẽ nhân. Một lượng vết sản phẩm cũ lọt vào ống mới là đủ cho dương tính giả. Longo et al. (1990) gọi đây là nhiễm sản phẩm khuếch đại (carry-over contamination) và đề xuất hai bước:

1. Đưa uracil vào mọi sản phẩm PCR, bằng cách dùng dUTP thay cho dTTP hoặc dùng mồi chứa uracil.
2. Xử lý mọi phản ứng mới đã pha xong bằng uracil DNA glycosylase (UDG, còn gọi là UNG) trước khi chạy chu kỳ, rồi bất hoạt enzyme bằng nhiệt.

UNG cắt base uracil khỏi DNA chứa U nhưng không tác động lên DNA tự nhiên chứa T. Vị trí mất base chặn polymerase và rất dễ bị thuỷ phân. UNG không phản ứng với dUTP tự do và bị bất hoạt ở bước biến tính đầu, nên sản phẩm của lần chạy mới không bị phá (Longo et al., 1990).

Ở đây polymerase không nhầm lẫn gì. dUTP là cơ chất mà polymerase chấp nhận: uracil bắt cặp với adenine giống thymine, nên polymerase gắn U vào đúng những vị trí đối diện A. Sản phẩm vẫn đúng trình tự, chỉ khác là U nằm ở vị trí của T, và chính dấu hiệu hoá học đó cho UNG nhận ra sản phẩm cũ.

```mermaid
flowchart TB
    A["PCR trước dùng dUTP<br/>sản phẩm chứa U"] --> B["Sản phẩm cũ lọt vào ống mới"]
    B --> C["UNG cắt base U"]
    C --> D["Vị trí mất base<br/>polymerase không đi qua"]
    E["DNA khuôn của mẫu<br/>chứa T"] --> F["UNG không tác động"]
    D --> G["Biến tính 94 °C<br/>bất hoạt UNG, bắt đầu PCR"]
    F --> G
```

Phương pháp hiệu quả khi chất nhiễm chứa uracil ở vị trí của thymine (Longo et al., 1990). Giữ nguyên dTTP rồi cộng thêm dUTP như Bảng 2 cho sản phẩm mang cả T lẫn U với tỷ lệ không kiểm soát, nên hãy theo tỷ lệ dUTP/dTTP trong hướng dẫn của bộ kit.

### 5.2. Giới hạn của UNG

Kleiboeker (2005) đo bằng real-time RT-PCR: ở điều kiện nhà sản xuất khuyến nghị, mẫu có 250 bản sao amplicon không bị phân huỷ hoàn toàn. Gấp đôi UNG thì phân huỷ được hai mức DNA thấp nhất, nhưng Ct khi phát hiện RNA tăng 1,94 chu kỳ, tức độ nhạy giảm. Điều kiện tối ưu là 0,25 U UNG cho mỗi 25 µl, ủ 30 °C trong 20 phút trước RT-PCR; khi đó DNA nồng độ cao bị phân huỷ còn Ct của RNA chỉ tăng 1,2 chu kỳ. Theo Kleiboeker (2005), chính việc có UNG chịu nhiệt kém mới khiến cách này dùng được cho RT-PCR.

Kết quả này cũng giải thích vì sao 1 U UNG trong Bảng 2 chỉ là con số để tập tính. Thêm UNG thì phá sản phẩm cũ sạch hơn nhưng làm mất độ nhạy, nên liều thật phải lấy theo kit hoặc tự thử. Mức 0,25 U cho 25 µl ở trên là điều kiện tối ưu cho real-time RT-PCR trong nghiên cứu này, không phải liều chung cho mọi phản ứng.

Cơ chế cắt mọi DNA chứa U cũng cho thấy hai chỗ cần cẩn thận. Trong RT-PCR một ống, nếu bước phiên mã ngược dùng dUTP thì cDNA cũng chứa U và sẽ bị UNG còn hoạt tính phá. Trong nested PCR hai ống, nếu vòng ngoài dùng dUTP thì sản phẩm vòng ngoài, chính là khuôn của vòng trong, sẽ bị UNG ở ống thứ hai phá.

### 5.3. Đối chứng âm: dữ liệu một buổi thực hành

Không biện pháp nào thay được đối chứng âm, tức một ống đủ mọi thành phần trừ DNA khuôn; Lorenz (2012) khuyến nghị luôn có đối chứng âm và, khi có thể, đối chứng dương (xem thêm Kwok & Higuchi, 1989). Bảng 3 là kết quả một buổi thực hành PCR ở bậc đại học: năm nhóm, mỗi nhóm hai đối chứng âm, S− cho PCR một cặp mồi và M− cho multiplex, chỉ ghi có hay không có băng.

**Bảng 3.** Băng trên giếng đối chứng âm của 5 nhóm trong cùng một buổi thực hành

| Nhóm | S− (PCR đơn) | M− (multiplex) |
| --- | --- | --- |
| 1 | không băng | không băng |
| 2 | 1 băng mờ | không băng |
| 3 | 1 băng đậm | 1 băng đậm |
| 4 | không băng | không băng |
| 5 | 1 băng đậm | không băng |

Bốn trong mười giếng đối chứng âm có băng (S− ở 3/5 nhóm, M− ở 1/5 nhóm), nên kết quả mẫu chạy cùng các đối chứng này không thể coi là sạch. Mỗi nhóm chỉ chạy một lần, nên không xác định được nguồn nhiễm. Các khả năng gồm nhiễm chéo khi pipet, nhiễm sản phẩm PCR trước, và nhiễm DNA plasmid vì buổi thực hành có cả bước tách plasmid (xem [kết quả thực hành sinh học phân tử](/blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/)). Kích thước băng giúp phân biệt: dimer mồi chạy dưới 100 base gần đáy làn (Lorenz, 2012), còn băng đậm đúng kích thước sản phẩm trong đối chứng âm gần như chắc chắn là DNA đích đã lọt vào ống.

## 6. Các biến thể PCR và vấn đề mỗi biến thể giải quyết

**Bảng 4.** Năm biến thể PCR theo vấn đề chúng nhắm tới

| Biến thể | Vấn đề | Nguyên lý | Nhược điểm | Nguồn |
| --- | --- | --- | --- | --- |
| Multiplex | Nhiều đích cùng lúc | Nhiều cặp mồi trong một ống | Mồi tương tác, đích khuếch đại không đều | Chamberlain et al. (1988) |
| Nested | Ít bản sao, nhiều sản phẩm lạ | Hai cặp mồi lồng nhau, hai vòng | Mở ống giữa hai vòng | Lorenz (2012) |
| Touchdown | Bắt cặp sai ở chu kỳ đầu | Ta bắt đầu trên Tm rồi giảm dần | Chương trình dài hơn | Don et al. (1991) |
| Hot-start | Bắt cặp sai khi pha ở nhiệt độ phòng | Khoá polymerase hoặc giữ lại một thành phần đến khi đủ nóng | Thêm bước hoặc enzyme đắt hơn | Chou et al. (1992) |
| RT-PCR | Đích là RNA | Phiên mã ngược thành cDNA rồi PCR | RNA dễ bị phân huỷ | Myers & Gelfand (1991) |

### 6.1. Multiplex và nested PCR

Multiplex PCR đặt nhiều cặp mồi trong một ống. Chamberlain et al. (1988) dùng nó để dò mất đoạn gene loạn dưỡng cơ Duchenne (DMD): mất một phần gene chiếm hơn 50 % tổn thương DMD, và khuếch đại đồng thời nhiều đoạn nằm xa nhau trên gene phát hiện được phần lớn các mất đoạn, dùng cho cả chẩn đoán trước và sau sinh. Cái khó là mọi cặp mồi phải chạy tốt ở cùng một Ta và không bám vào nhau. Buổi thực hành ở mục 5.3 minh hoạ điều đó: trong giếng multiplex, cả 5 nhóm có băng 1,25 kb, chỉ 1 nhóm có thêm băng 500 bp đúng kích thước, và cả 5 có một băng mờ khoảng 3 kb sai kích thước.

Nested PCR dùng hai cặp mồi cho cùng một vùng. Cặp ngoài chạy 20–30 chu kỳ, thường cho sản phẩm chưa đặc hiệu; khoảng 5 µl từ phản ứng 50 µl đầu làm khuôn cho 20–30 chu kỳ nữa với cặp mồi trong, bám vào bên trong cặp ngoài (Lorenz, 2012). Sản phẩm phụ phải khớp cả hai cặp mồi, nên độ đặc hiệu tăng mạnh, nhất là khi hệ gene có nhiều gene paralog hoặc đích rất ít bản sao. Semi-nested dùng lại một mồi vòng ngoài cho vòng trong. Cái giá là phải mở ống chứa hàng tỷ bản sao, đúng thao tác mục 5 cảnh báo.

### 6.2. Touchdown và hot-start

Touchdown PCR (Don et al., 1991) bắt đầu với Ta cao hơn Tm dự kiến rồi hạ dần qua các chu kỳ. Mỗi chu kỳ, chênh lệch Tm giữa bắt cặp đúng và sai cho sản phẩm đúng lợi thế gấp đôi, nên khi Ta xuống tới mức mồi có thể bám nhầm thì sản phẩm đúng đã áp đảo (Korbie & Mattick, 2008). Chương trình mẫu theo Lorenz (2012): bắt đầu ở Tm + 10 °C, giảm 1 °C sau mỗi hai chu kỳ tới khoảng Tm, rồi chạy 20–25 chu kỳ ở Tm − 5 °C (Hình 2).

![Nhiệt độ bắt cặp theo chu kỳ của chương trình touchdown so với PCR thường ở 55 °C](/vault-assets/bv-02-pcr-cac-van-e-co-ban-2-694c30c6.webp)
*Hình 2. Nhiệt độ bắt cặp theo chu kỳ của chương trình touchdown so với PCR thường ở 55 °C. Tm = 60 °C là giá trị giả định.*

Hot-start chặn lỗi phát sinh lúc pha mix ở nhiệt độ phòng, khi mồi đã có thể bám nhầm và polymerase vẫn kéo dài được. Chou et al. (1992) định nghĩa hot-start là giữ lại ít nhất một thành phần cho tới khi ống đạt 60–80 °C, ở đây bằng một lớp sáp AmpliWax tan ra ở lần gia nhiệt đầu. Cách này giảm mạnh sản phẩm bắt cặp sai và dimer mồi, lợi ích rõ nhất khi đích có dưới khoảng 10³ bản sao. Kellogg et al. (1994) thay sáp bằng kháng thể đơn dòng khoá Taq thuận nghịch.

### 6.3. RT-PCR và real-time PCR

Khi đích là RNA, RNA phải được phiên mã ngược thành cDNA bằng enzyme phiên mã ngược (reverse transcriptase) trước khi PCR. Myers và Gelfand (1991) cho thấy DNA polymerase tái tổ hợp từ *Thermus thermophilus* (Tth) phiên mã ngược rất hiệu quả khi có MnCl₂ rồi nhân luôn cDNA; trong RT/PCR ghép, Tth hiệu quả hơn Taq trên 100 lần và phát hiện được từ 100 bản sao cRNA.

RT-PCR (phiên mã ngược) khác real-time PCR (theo dõi theo thời gian thực). Real-time PCR đo sản phẩm sau mỗi chu kỳ (Higuchi et al., 1992); một hệ phát hiện dùng hoạt tính exonuclease 5′→3′ của Taq cắt mẫu dò đã bám vào sản phẩm để tạo tín hiệu (Holland et al., 1991). Ghép hai kỹ thuật cho real-time RT-PCR như ở mục 5.2.

## 7. Lịch sử: các mốc có công bố

PCR thường được kể như phát minh của một người trong một năm, nhưng lịch sử có nguồn thì nhiều lớp hơn. Lorenz (2012) ghi nhận Kleppe và cộng sự đã phác thảo quá trình về mặt lý thuyết từ năm 1971 (Kleppe et al., 1971), 14 năm trước khi quy trình hoàn chỉnh được mô tả tại Cetus Corporation.

**Bảng 5.** Dòng thời gian PCR theo công bố

| Năm | Sự kiện | Nguồn |
| --- | --- | --- |
| 1969 | Mô tả *Thermus aquaticus* | Brock & Freeze (1969) |
| 1971 | Phác thảo lý thuyết sao chép DNA tổng hợp ngắn bằng polymerase | Kleppe et al. (1971) |
| 1976 | Tinh sạch polymerase của *T. aquaticus*, tối ưu 80 °C | Chien et al. (1976) |
| 1985 | Công bố PCR đầu tiên: β-globin tăng 220.000 lần, chẩn đoán trước sinh bệnh hồng cầu hình liềm | Saiki et al. (1985) |
| 1986 | Trình bày tại Cold Spring Harbor Symposium | Mullis et al. (1986) |
| 1987 | Bài phương pháp trên *Methods in Enzymology*, tập 155 | Mullis & Faloona (1987) |
| 1988 | PCR với polymerase chịu nhiệt, khuếch đại trên 10⁷ lần | Saiki et al. (1988) |
| 1989 | Tách dòng gene Taq polymerase | Lawyer et al. (1989) |
| 1990 | Bài hồi ức của Mullis trên *Scientific American* | Mullis (1990) |
| 1993 | Mullis nhận một nửa giải Nobel Hoá học | NobelPrize.org (n.d.) |

Công bố khoa học đầu tiên về PCR là bài ứng dụng chẩn đoán của Saiki et al. (1985) trên *Science*; bài phương pháp chi tiết ra năm 1987. Bài trên *Scientific American* ra năm 1990 (tập 262, số 4) là hồi ức về nguồn gốc ý tưởng, không phải nơi công bố phát minh. Các giai thoại về bản thảo bị từ chối hay thời điểm hình thành ý tưởng hiện chỉ thấy trong tường thuật thứ cấp; muốn dẫn, nên đọc hồi ký của Mullis (1998) hoặc sách của Rabinow (1996). Giải Nobel 1993 cũng không trao trọn cho PCR: nửa còn lại thuộc về Michael Smith (NobelPrize.org, n.d.).

## 8. Từ khuôn DNA đến chẩn đoán

Ứng dụng đầu tiên của PCR là một xét nghiệm di truyền: Saiki et al. (1985) khuếch đại đoạn β-globin rồi phân biệt alen βᴬ và βˢ bằng enzyme giới hạn, xác định kiểu gene trong chưa đầy một ngày từ dưới 1 µg DNA. Alen βˢ là một [đột biến điểm](/blog/dot-bien-gen/); câu chuyện hemoglobin tiếp nối trong bài [di truyền tế bào người và hemoglobin](/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/) và phần [di truyền y học](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

Một phép tính hay gặp trong chẩn đoán là quy khối lượng DNA ra số bản sao: lấy khối lượng (g) nhân hằng số Avogadro, chia cho độ dài nhân khối lượng một cặp base. Tính từ công thức hoá học các gốc nucleotide, một cặp base nặng khoảng 618 g/mol (A·T 617,4; G·C 618,4); code tính thêm với giá trị làm tròn 650 g/mol. Hệ gene *Mycobacterium tuberculosis* H37Rv dài 4.411.529 bp (Cole et al., 1998), nên một bản hệ gene nặng khoảng 4,5–4,8 fg. Như vậy 1 fg DNA vi khuẩn lao chỉ chứa khoảng một phần năm hệ gene, và 1 ng chứa khoảng 2,1–2,2×10⁵ bản hệ gene.

```python
NA = 6.022e23                     # hằng số Avogadro
L = 4_411_529                     # bp, M. tuberculosis H37Rv (Cole et al., 1998)
for mbp in [618, 650]:            # g/mol cho mỗi cặp base
    g = L * mbp / NA              # khối lượng 1 hệ gene (g)
    print(f"{mbp} g/mol/bp: 1 hệ gene = {g*1e15:.2f} fg; 1 ng = {1e-9/g:.2e} hệ gene")

def copies(ng, bp, mbp=650):
    """Số bản sao DNA sợi kép trong `ng` nanogram, dài `bp` cặp base."""
    return ng * 1e-9 * NA / (bp * mbp)

print(f"Plasmid 3.000 bp, 1 ng: {copies(1, 3000):.2e} bản sao")   # 3.09e+08
```

## 9. Kết luận và checklist cho một phản ứng PCR

PCR không khó vì ba bước nhiệt mà vì các con số nhỏ đi kèm: E nhỏ hơn 1, Ta thấp hơn Tm khoảng 5 °C, Mg²⁺ có thể đã nằm sẵn trong buffer, U vào vị trí của T. Chín việc dưới đây gom các con số đó lại để bạn kiểm trước khi bấm chạy máy.

1. Đo nồng độ và độ sạch của khuôn; loại ethanol và chất ức chế từ bước tách chiết.
2. Kiểm tra mồi: Tm hai mồi lệch không quá 5 °C, đầu 3′ không bổ sung nhau; đặt Ta thấp hơn Tm khoảng 5 °C rồi tối ưu bằng gradient.
3. Quy mọi nồng độ ra giá trị cuối trong thể tích phản ứng trước khi so với protocol khác.
4. Đọc thành phần buffer; đã có MgCl₂ thì không thêm.
5. Pha master mix cho số phản ứng cộng đối chứng cộng phần dư.
6. Tính thời gian kéo dài theo độ dài sản phẩm và loại polymerase.
7. Chạy đối chứng âm, và nếu có thể đối chứng dương, trong mọi lần chạy.
8. Chọn biến thể theo vấn đề: nhiều băng lạ thì touchdown hoặc hot-start; ít bản sao thì nested; đích RNA thì RT-PCR.
9. Ghi lại số chu kỳ, Ta, polymerase và, nếu định lượng, hiệu suất E cùng cách ước lượng.

## Câu hỏi thường gặp

### Taq polymerase hoạt động tối ưu ở bao nhiêu độ?

Chien et al. (1976) đo nhiệt độ tối ưu 80 °C trong điều kiện thử enzyme. Trong PCR, khoảng kéo dài tối ưu là 70–80 °C (Lorenz, 2012), và 72 °C là giá trị mặc định.

### Nested PCR và touchdown PCR khác nhau thế nào?

Nested thêm một cặp mồi và một vòng PCR thứ hai, nên phải mở ống và dễ ngoại nhiễm. Touchdown giữ một cặp mồi, chỉ đổi chương trình nhiệt: bắt cặp ở nhiệt độ cao trước rồi hạ dần.

## Tài liệu tham khảo

- Brock, T. D., & Freeze, H. (1969). *Thermus aquaticus* gen. n. and sp. n., a nonsporulating extreme thermophile. *Journal of Bacteriology, 98*(1), 289–297. https://doi.org/10.1128/jb.98.1.289-297.1969
- Bustin, S. A., Benes, V., Garson, J. A., Hellemans, J., Huggett, J., Kubista, M., Mueller, R., Nolan, T., Pfaffl, M. W., Shipley, G. L., Vandesompele, J., & Wittwer, C. T. (2009). The MIQE guidelines: Minimum information for publication of quantitative real-time PCR experiments. *Clinical Chemistry, 55*(4), 611–622. https://doi.org/10.1373/clinchem.2008.112797
- Chamberlain, J. S., Gibbs, R. A., Ranier, J. E., Nguyen, P. N., & Caskey, C. T. (1988). Deletion screening of the Duchenne muscular dystrophy locus via multiplex DNA amplification. *Nucleic Acids Research, 16*(23), 11141–11156. https://doi.org/10.1093/nar/16.23.11141
- Chien, A., Edgar, D. B., & Trela, J. M. (1976). Deoxyribonucleic acid polymerase from the extreme thermophile *Thermus aquaticus*. *Journal of Bacteriology, 127*(3), 1550–1557. https://doi.org/10.1128/jb.127.3.1550-1557.1976
- Chou, Q., Russell, M., Birch, D. E., Raymond, J., & Bloch, W. (1992). Prevention of pre-PCR mis-priming and primer dimerization improves low-copy-number amplifications. *Nucleic Acids Research, 20*(7), 1717–1723. https://doi.org/10.1093/nar/20.7.1717
- Cole, S. T., Brosch, R., Parkhill, J., Garnier, T., Churcher, C., Harris, D., Gordon, S. V., Eiglmeier, K., Gas, S., Barry, C. E., III, Tekaia, F., Badcock, K., Basham, D., Brown, D., Chillingworth, T., Connor, R., Davies, R., Devlin, K., Feltwell, T., … Barrell, B. G. (1998). Deciphering the biology of *Mycobacterium tuberculosis* from the complete genome sequence. *Nature, 393*(6685), 537–544. https://doi.org/10.1038/31159
- Don, R. H., Cox, P. T., Wainwright, B. J., Baker, K., & Mattick, J. S. (1991). 'Touchdown' PCR to circumvent spurious priming during gene amplification. *Nucleic Acids Research, 19*(14), 4008. https://doi.org/10.1093/nar/19.14.4008
- Higuchi, R., Dollinger, G., Walsh, P. S., & Griffith, R. (1992). Simultaneous amplification and detection of specific DNA sequences. *Bio/Technology, 10*(4), 413–417. https://doi.org/10.1038/nbt0492-413
- Holland, P. M., Abramson, R. D., Watson, R., & Gelfand, D. H. (1991). Detection of specific polymerase chain reaction product by utilizing the 5′→3′ exonuclease activity of *Thermus aquaticus* DNA polymerase. *Proceedings of the National Academy of Sciences of the USA, 88*(16), 7276–7280. https://doi.org/10.1073/pnas.88.16.7276
- Kainz, P. (2000). The PCR plateau phase – towards an understanding of its limitations. *Biochimica et Biophysica Acta – Gene Structure and Expression, 1494*(1–2), 23–27. https://doi.org/10.1016/S0167-4781(00)00200-1
- Kellogg, D. E., Rybalkin, I., Chen, S., Mukhamedova, N., Vlasik, T., Siebert, P. D., & Chenchik, A. (1994). TaqStart Antibody: "Hot start" PCR facilitated by a neutralizing monoclonal antibody directed against Taq DNA polymerase. *BioTechniques, 16*(6), 1134–1137. https://pubmed.ncbi.nlm.nih.gov/8074881/
- Kleiboeker, S. B. (2005). Quantitative assessment of the effect of uracil-DNA glycosylase on amplicon DNA degradation and RNA amplification in reverse transcription-PCR. *Virology Journal, 2*, 29. https://doi.org/10.1186/1743-422X-2-29
- Kleppe, K., Ohtsuka, E., Kleppe, R., Molineux, I., & Khorana, H. G. (1971). Studies on polynucleotides. XCVI. Repair replications of short synthetic DNA's as catalyzed by DNA polymerases. *Journal of Molecular Biology, 56*(2), 341–361. https://doi.org/10.1016/0022-2836(71)90469-4
- Korbie, D. J., & Mattick, J. S. (2008). Touchdown PCR for increased specificity and sensitivity in PCR amplification. *Nature Protocols, 3*(9), 1452–1456. https://doi.org/10.1038/nprot.2008.133
- Kwok, S., & Higuchi, R. (1989). Avoiding false positives with PCR. *Nature, 339*(6221), 237–238. https://doi.org/10.1038/339237a0
- Lawyer, F. C., Stoffel, S., Saiki, R. K., Myambo, K., Drummond, R., & Gelfand, D. H. (1989). Isolation, characterization, and expression in *Escherichia coli* of the DNA polymerase gene from *Thermus aquaticus*. *Journal of Biological Chemistry, 264*(11), 6427–6437. https://doi.org/10.1016/S0021-9258(18)83367-1
- Longo, M. C., Berninger, M. S., & Hartley, J. L. (1990). Use of uracil DNA glycosylase to control carry-over contamination in polymerase chain reactions. *Gene, 93*(1), 125–128. https://doi.org/10.1016/0378-1119(90)90145-H
- Lorenz, T. C. (2012). Polymerase chain reaction: Basic protocol plus troubleshooting and optimization strategies. *Journal of Visualized Experiments, 63*, e3998. https://doi.org/10.3791/3998
- Mullis, K. (1998). *Dancing naked in the mind field*. Pantheon Books.
- Mullis, K., Faloona, F., Scharf, S., Saiki, R., Horn, G., & Erlich, H. (1986). Specific enzymatic amplification of DNA in vitro: The polymerase chain reaction. *Cold Spring Harbor Symposia on Quantitative Biology, 51*, 263–273. https://doi.org/10.1101/SQB.1986.051.01.032
- Mullis, K. B. (1990). The unusual origin of the polymerase chain reaction. *Scientific American, 262*(4), 56–65. https://doi.org/10.1038/scientificamerican0490-56
- Mullis, K. B., & Faloona, F. A. (1987). Specific synthesis of DNA in vitro via a polymerase-catalyzed chain reaction. *Methods in Enzymology, 155*, 335–350. https://doi.org/10.1016/0076-6879(87)55023-6
- Myers, T. W., & Gelfand, D. H. (1991). Reverse transcription and DNA amplification by a *Thermus thermophilus* DNA polymerase. *Biochemistry, 30*(31), 7661–7666. https://doi.org/10.1021/bi00245a001
- NobelPrize.org. (n.d.). *The Nobel Prize in Chemistry 1993*. Retrieved December 2026, from https://www.nobelprize.org/prizes/chemistry/1993/summary/
- Rabinow, P. (1996). *Making PCR: A story of biotechnology*. University of Chicago Press.
- Ruijter, J. M., Ramakers, C., Hoogaars, W. M. H., Karlen, Y., Bakker, O., van den Hoff, M. J. B., & Moorman, A. F. M. (2009). Amplification efficiency: Linking baseline and bias in the analysis of quantitative PCR data. *Nucleic Acids Research, 37*(6), e45. https://doi.org/10.1093/nar/gkp045
- Rychlik, W., Spencer, W. J., & Rhoads, R. E. (1990). Optimization of the annealing temperature for DNA amplification in vitro. *Nucleic Acids Research, 18*(21), 6409–6412. https://doi.org/10.1093/nar/18.21.6409
- Saiki, R. K., Gelfand, D. H., Stoffel, S., Scharf, S. J., Higuchi, R., Horn, G. T., Mullis, K. B., & Erlich, H. A. (1988). Primer-directed enzymatic amplification of DNA with a thermostable DNA polymerase. *Science, 239*(4839), 487–491. https://doi.org/10.1126/science.2448875
- Saiki, R. K., Scharf, S., Faloona, F., Mullis, K. B., Horn, G. T., Erlich, H. A., & Arnheim, N. (1985). Enzymatic amplification of β-globin genomic sequences and restriction site analysis for diagnosis of sickle cell anemia. *Science, 230*(4732), 1350–1354. https://doi.org/10.1126/science.2999980
- SantaLucia, J., Jr. (1998). A unified view of polymer, dumbbell, and oligonucleotide DNA nearest-neighbor thermodynamics. *Proceedings of the National Academy of Sciences, 95*(4), 1460–1465. https://doi.org/10.1073/pnas.95.4.1460
- Schrader, C., Schielke, A., Ellerbroek, L., & Johne, R. (2012). PCR inhibitors – occurrence, properties and removal. *Journal of Applied Microbiology, 113*(5), 1014–1026. https://doi.org/10.1111/j.1365-2672.2012.05384.x
