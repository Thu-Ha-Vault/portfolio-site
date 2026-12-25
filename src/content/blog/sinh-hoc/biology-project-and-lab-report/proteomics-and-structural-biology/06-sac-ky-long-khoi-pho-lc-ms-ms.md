---
title: >-
  Sắc ký lỏng hai chiều SCX–RP ghép MALDI-TOF/TOF: đọc hiểu một hệ LC-MS/MS
  proteomics
type: article
tags:
  - article
  - biology
  - proteomics
  - mass-spectrometry
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Sắc ký lỏng - khối phổ
  LC-MS-MS.md
url: /blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 6
translationUrl: /en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/
translationTitle: 'SCX–RP 2D-LC with MALDI-TOF/TOF: How a Proteomics LC-MS/MS System Works'
description: >-
  Sắc ký lỏng hai chiều SCX–RP ghép MALDI-TOF/TOF: nguyên lý trực giao, cột loại
  muối, ba chương trình chạy 396 phút, ion b/y, FDR và code Python.
isIndex: false
---
Sắc ký lỏng hai chiều SCX–RP ghép MALDI-TOF/TOF là cách tách hỗn hợp peptide tryptic theo điện tích rồi theo độ kỵ nước trước khi đo khối phổ, để máy chọn và phân mảnh được nhiều peptide hơn. Hệ mẫu trong bài dùng cột trao đổi cation mạnh 50 × 1 mm, sáu cột loại muối CapTrap và cột C18 100 × 0,3 mm, chạy ba chương trình phối hợp trong 396 phút rồi nhỏ từng phân đoạn lên đĩa MALDI. Gradient chính tăng khoảng 1,25 % acetonitrile mỗi phút, và phổ được hiệu chuẩn bằng hai peptide tự cắt của trypsin lợn ở m/z 842,509 và 2211,104. Bài dành cho sinh viên và kỹ thuật viên proteomics cần hiểu vì sao bảng chương trình HPLC được viết như vậy, kèm code tính toán và bảng so sánh với một quy trình nano-LC-ESI-MS/MS đã công bố.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- SCX tách peptide theo điện tích, RP tách theo độ kỵ nước; hai chiều gần trực giao nên ghép lại thì tách được nhiều hơn.
- Muối dùng để rửa giải chiều 1 phải được loại trên cột CapTrap trước khi peptide vào chiều 2 và máy khối phổ.
- Sáu phân đoạn SCX, mỗi phân đoạn một vòng RP 60 phút; các vòng cách nhau 60,5 phút, tổng 396 phút.
- MALDI cho ion chủ yếu mang một điện tích, ESI cho ion đa điện tích; hai cách cho tập protein chồng lấp 63 %.
- Danh sách ion mẹ và ion con chỉ là đầu vào; kết luận về protein cần tìm kiếm cơ sở dữ liệu kèm kiểm soát FDR.

</div>

## 1. LC-MALDI hai chiều là gì, và vì sao phải tách peptide trước khối phổ

Proteomics dựa trên khối phổ phần lớn đi theo kiểu bottom-up: protein bị cắt bằng trypsin thành peptide, máy đo peptide, rồi phần mềm suy ngược ra protein (Aebersold & Mann, 2003). Michalski et al. (2011) đếm được hơn 100.000 đặc điểm peptide rửa giải trong một lần chạy shotgun, nhưng chế độ thu nhận phụ thuộc dữ liệu (data-dependent acquisition, DDA) chỉ chọn khoảng 16 % trong số đó để phân mảnh. Tách peptide trước khi vào máy là cách giảm số peptide tranh nhau trong cùng một lần quét.

Với huyết tương, bài toán còn khó hơn. Nồng độ protein trải hơn 10 bậc độ lớn, từ albumin đến các protein hiếm nhất đang được đo trên lâm sàng (Anderson & Anderson, 2002), nên peptide của vài protein nhiều nhất dễ lấn át phần còn lại.

Có hai con đường tách (Hình 1). Con đường gel tách protein nguyên vẹn trên [gel hai chiều](/blog/dien-di-hai-chieu-2d-page/), cắt spot, [thuỷ phân trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/) rồi đo; Shevchenko et al. (1996) đã giải trình tự được protein từ gel nhuộm bạc bằng khối phổ theo cách này. Con đường shotgun cắt cả hỗn hợp protein trước, rồi tách peptide bằng sắc ký lỏng. Bài này đi theo con đường thứ hai.

```mermaid
flowchart TB
    A["Hỗn hợp protein"] --> B["Gel 2D: tách protein"]
    A --> C["Thuỷ phân cả hỗn hợp bằng trypsin"]
    B --> D["Cắt spot, thuỷ phân trong gel"]
    C --> E["2D-LC: tách peptide, SCX rồi RP"]
    D --> F["MALDI-TOF: dấu vân tay khối lượng peptide"]
    E --> G["MS/MS: phổ ion con, tìm kiếm cơ sở dữ liệu"]
```
*Hình 1. Hai con đường proteomics: tách protein trên gel và tách peptide bằng sắc ký (shotgun).*

Cái tên "LC-MS/MS" thường gợi đến cột sắc ký nối thẳng với nguồn phun điện tử (electrospray ionization, ESI). Hệ trong bài khác: dòng ra khỏi cột pha đảo được nhỏ thành giọt lên một đĩa thép, rồi cả đĩa được đưa sang máy MALDI-TOF/TOF. Kiểu ghép này gọi là LC-MALDI ngoại tuyến (offline). Zhang et al. (2013) ghi nhận rằng nanoelectrospray thường được ghép với sắc ký pha đảo, còn MALDI thường đi với tách bằng gel; LC-MALDI là trường hợp đưa MALDI ra sau sắc ký: ion hoá diễn ra trên đĩa, sau khi phân đoạn đã khô cùng chất nền, chứ không ở cuối cột.

## 2. Nguyên lý: hai chiều tách gần trực giao

**Chiều 1: trao đổi cation mạnh (strong cation exchange, SCX).** Pha tĩnh PolySULFOETHYL A mang nhóm sulfoethyl tích điện âm. Nhóm sulfonate vẫn tích điện ở pH thấp, nên gọi là trao đổi cation "mạnh". Pha động A là ammonium formate 10 mM, pH khoảng 3,8. Ở pH acid, nhóm amino đầu N và chuỗi bên Lys hoặc Arg ở đầu C của peptide tryptic đều bị proton hoá; Zhang et al. (2013) ghi rằng ở pH 2,7 peptide tryptic thường mang điện tích thực +2. pH 3,8 của hệ mẫu cao hơn một chút nên điện tích thực có thể thấp hơn giá trị đó, nhưng các nhóm base vẫn mang điện dương. Peptide có thêm His hoặc bị cắt sót mang điện tích cao hơn và bám chặt hơn. Khi tăng nồng độ muối (ammonium sulfate trong dung dịch B), cation của muối cạnh tranh chỗ bám và đẩy peptide ra, peptide điện tích thấp ra trước. Với MudPIT, Wolters et al. (2001) mô tả peptide rời pha SCX theo pI tăng dần.

**Chiều 2: pha đảo (reversed phase, RP) C18.** Chuỗi alkyl 18 carbon giữ peptide bằng tương tác kỵ nước. Dung dịch C (formic acid 0,1 %, acetonitrile 5 %) cho peptide bám lên cột; dung dịch D (formic acid 0,1 %, acetonitrile 80 %) rửa giải. Peptide càng nhiều gốc kỵ nước (Leu, Ile, Phe, Trp) càng cần nhiều acetonitrile mới ra.

**Trực giao.** Hai chiều được gọi là trực giao (orthogonal) khi thời gian lưu ở chiều này không đoán được từ chiều kia. Nếu hai chiều tương quan mạnh, peptide ra cùng lúc ở chiều 1 cũng ra cùng lúc ở chiều 2, và chiều thứ hai gần như vô ích. Gilar et al. (2005) so sánh các tổ hợp SCX–RP, HILIC–RP và RP–RP; cả ba đều đủ trực giao để dùng, và RP–RP ở hai pH rất khác nhau cho dung lượng pic thực tế cao nhất trong các hệ họ khảo sát. SCX–RP vẫn là cặp kinh điển và dễ hiểu nhất để học nguyên lý.

Ví dụ: hai peptide cùng điện tích +2 ra chung một phân đoạn SCX, nhưng một peptide giàu Leu và Phe, peptide kia chủ yếu là Ser, Gly, Asp. Ở chiều RP, peptide thứ hai ra sớm, peptide thứ nhất ra muộn: chiều 2 tách được cái mà chiều 1 gộp lại.

**Tương thích giữa hai chiều.** Hướng dẫn pha động cho LC-MS của Shimadzu (n.d.) khuyên dùng đệm bay hơi như ammonium formate hoặc ammonium acetate ở nồng độ không quá 10 mM, và cảnh báo rằng muối không bay hơi có thể kết tủa ở nguồn ion và làm giảm độ nhạy. Với ESI, ngay cả vài mM của một số muối kim loại cũng gây ức chế ion và làm giãn pic (Flick et al., 2012). Ammonium formate 10 mM của dung dịch A nằm đúng giới hạn đó; ammonium sulfate trong dung dịch B thì không thuộc danh sách đệm bay hơi, và lên tới 100 mM. Vì vậy hệ cần CapTrap: cột nhỏ giữ peptide lại, để muối chảy qua và được rửa bằng formic acid 0,1 %, rồi mới đẩy peptide sang cột phân tích. MudPIT đặt SCX và RP trong cùng một cột hai pha ghép thẳng với ESI (Wolters et al., 2001); hệ mẫu thì tách hai chiều ra hai cột riêng và chèn CapTrap vào giữa.

## 3. Hệ mẫu: cột, dung dịch và dòng chảy

Hệ mẫu là một hệ 2D micro-HPLC của Shimadzu điều khiển bằng phần mềm LabSolution, ghép ngoại tuyến với máy MALDI-TOF/TOF của Kratos (Shimadzu). Bảng 1 liệt kê cột và dung dịch; tên dung dịch xuất hiện lại trong bảng chương trình ở mục 4.

**Bảng 1.** Cột và dung dịch của hệ mẫu

| Thành phần | Thông số | Vai trò |
|---|---|---|
| Cột SCX PolyLC PolySULFOETHYL A | 50 × 1 mm, hạt 5 µm, lỗ 200 Å | Chiều 1, tách theo điện tích |
| 6 cột Peptide CapTrap | 2 × 0,5 mm | Giữ từng phân đoạn, loại muối |
| Cột RP Keystone BetaBasic C18 | 100 × 0,3 mm, hạt 5 µm, lỗ 150 Å | Chiều 2, tách theo độ kỵ nước |
| A | ammonium formate 10 mM, pH ~3,8 | Pha động SCX |
| B | A + ammonium sulfate 100 mM | Rửa giải SCX theo bậc muối |
| C | formic acid 0,1 %, acetonitrile 5 % | Pha động RP |
| D | formic acid 0,1 %, acetonitrile 80 % | Rửa giải RP |
| CD | formic acid 0,1 % | Rửa muối trên CapTrap |
| E | dung dịch hoạt hoá | Hoạt hoá cột SCX |
| F | methanol 100 % | Hoạt hoá cột RP |

Dòng chảy đi như Hình 2: mỗi bậc muối đẩy ra một phân đoạn SCX, van chuyển phân đoạn đó vào một CapTrap riêng; sau khi rửa muối, một van khác lần lượt nối từng CapTrap vào đầu cột C18, và dòng ra khỏi C18 được nhỏ thành dãy giọt trên đĩa MALDI.

```mermaid
flowchart TB
    A["Mẫu peptide"] --> B["Cột SCX 50 × 1 mm, bậc muối"]
    B --> C["Van chia 6 phân đoạn"]
    C --> D["6 CapTrap: giữ peptide, rửa muối bằng CD"]
    D --> E["Van nối từng CapTrap vào RP"]
    E --> F["Cột C18 100 × 0,3 mm, gradient ACN"]
    F --> G["Bộ thu phân đoạn, nhỏ lên đĩa MALDI"]
```
*Hình 2. Kiến trúc dòng chảy của hệ 2D-LC mẫu.*

Muốn đọc bảng chương trình, hãy bắt đầu từ kiến trúc "một SCX, sáu CapTrap, một RP". Cột SCX chỉ cần khoảng 30 phút để chia mẫu thành sáu phần, nhưng mỗi phần cần một giờ trên cột RP. Sáu CapTrap làm hàng chờ: phân đoạn nào chưa đến lượt thì nằm yên trên CapTrap của nó.

Tính từ kích thước, thể tích cột rỗng là khoảng 39 µl với cột SCX và 7 µl với cột RP (code ở mục 4; thể tích thật nhỏ hơn vì hạt chiếm chỗ), nên cột RP chạy ở lưu lượng thấp hơn: 10 so với 40 µl/phút.

**Chuẩn bị hệ thống.** Đường ống được bảo quản trong acetonitrile 50 %. Trước khi đổi sang đệm, hệ được chuyển qua nước khử ion để dung môi hữu cơ không gặp thẳng dung dịch muối; sau đó loại bọt khí, hoạt hoá cột SCX bằng dung dịch E và cột RP bằng methanol (F), rồi cân bằng từng cột. Bọt khí làm bơm cấp dung môi không đều, nên lưu lượng và áp suất dao động theo.

## 4. Ba chương trình chạy và lịch 396 phút

Hệ được điều khiển bằng ba chương trình chạy song song (Bảng 2).

**Bảng 2.** Ba chương trình của hệ mẫu

| Chương trình | Vai trò | Thông số chính |
|---|---|---|
| 1 | SCX, điều khiển van và khởi động | 0,040 ml/phút; P.MAX 15 MPa; lò cột 40 °C; 0–396 phút |
| 2 | Chuẩn bị RP, rửa CapTrap | 0,010 ml/phút; dừng phút 29,6; bơm CD 0,040 ml/phút |
| 3 | RP phân tích, lặp 6 vòng | 0,010 ml/phút; 60 phút mỗi vòng |

**Chương trình 1: chia mẫu và giữ nhịp.** P.MAX 15 MPa là giới hạn áp suất trên của bơm SCX. Từ phút 0 đến phút 5, dung dịch B ở 0 %: phần peptide không bám SCX đi thẳng vào CapTrap 1. Phút 4,99 nồng độ B lên 10 %, và phút 5,00 van chuyển dòng sang CapTrap 2. Các bậc sau theo cùng nhịp khoảng 5 phút, nồng độ B tăng dần, và đến phút 25,00 dòng chuyển sang CapTrap 6. Phút 29,99 nồng độ B lên 100 % để đẩy nốt peptide bám chặt nhất. Phút 30,02 chương trình 1 khởi động vòng RP đầu tiên; các vòng sau được khởi động ở 90,52; 151,02; 211,52; 272,02 và 332,52 phút, cách nhau đúng 60,5 phút. Vòng cuối xong ở phút 392,52, và chương trình 1 kết thúc ở phút 396.

Mỗi bậc 5 phút ở 40 µl/phút đưa khoảng 200 µl qua một CapTrap, gấp năm lần thể tích cột SCX rỗng. Dung dịch B chứa 100 mM ammonium sulfate, nên 10 % B tương ứng khoảng 10 mM.

**Chương trình 2: chuẩn bị chiều 2.** Trong 30 phút đầu, khi SCX đang chia mẫu, chương trình 2 chạy một gradient rỗng 10 % → 80 % D ở phút 16 rồi về 10 % trên cột RP, đồng thời bơm CD 40 µl/phút. Cách hiểu hợp lý là gradient rỗng rửa sạch và cân bằng cột C18 trước vòng đầu tiên, còn dòng formic acid 0,1 % rửa muối khỏi các CapTrap.

Quy trình yêu cầu mở chương trình 2 trước chương trình 1. Chương trình 1 phát tín hiệu sự kiện (EVENT) để khởi động hai chương trình kia, nên chúng phải sẵn sàng nhận tín hiệu trước. Đây là diễn giải từ bảng sự kiện; khi vận hành máy cụ thể, bạn nên đối chiếu với tài liệu LabSolution của hệ đó. Nếu cách hiểu này đúng, mở sai thứ tự thì peptide có thể nằm lại trên CapTrap vì không vòng RP nào được khởi động.

**Chương trình 3: một vòng RP cho một CapTrap.** Mỗi vòng dài 60 phút; bộ thu phân đoạn bắt đầu nhỏ giọt ở phút 2,98. D giữ 10 % đến phút 6 để peptide từ CapTrap bám lên đầu cột C18, rồi tăng tuyến tính lên 60 % ở phút 36 và 80 % ở phút 41, giữ đến phút 46, về 10 % và cân bằng đến phút 60.

Peptide ra theo nồng độ acetonitrile thực. Nếu giả định bơm còn lại cấp dung dịch C, phần trăm acetonitrile bằng $5 + 0{,}75 \times \%D$, vì C chứa 5 % và D chứa 80 % acetonitrile. Khi đó 10 % D tương ứng khoảng 12,5 % acetonitrile, 60 % D khoảng 50 %, và 80 % D khoảng 65 %. Gradient chính từ phút 6 đến phút 36 tăng khoảng 1,25 % acetonitrile mỗi phút (Hình 4). Đoạn 80 % D rửa nốt peptide kỵ nước nhất. Lưu ý: "60 % D" không phải 60 % acetonitrile. Theo giả định trên, hai giá trị lệch nhau 10 điểm phần trăm.

Hình 3 ghép tất cả lại: ai làm gì ở phút nào. Phân đoạn 1 chờ trên CapTrap ngắn nhất (phút 5 đến 30), phân đoạn 6 chờ lâu nhất (phút 30 đến 332,5).

![Lịch chạy 0–396 phút của hệ mẫu](/vault-assets/bv-06-sac-ky-long-khoi-pho-lc-ms-ms-1-e6257631.webp)
*Hình 3. Lịch chạy 0–396 phút của hệ mẫu. Mốc thời gian lấy từ ba chương trình; vị trí chương trình 2 bắt đầu ở phút 0 là suy luận.*

![%D theo chương trình 3 (đường liền) và %acetonitrile tính được (đường đứt) trong một vòng RP](/vault-assets/bv-06-sac-ky-long-khoi-pho-lc-ms-ms-2-ae7a9b5f.webp)
*Hình 4. %D theo chương trình 3 (đường liền) và %acetonitrile tính được (đường đứt) trong một vòng RP. Bước về 10 % D được vẽ ngay sau phút 46.*

Code dưới đây (chỉ dùng thư viện chuẩn Python) tính lại các con số của mục 3–4 và các giá trị m/z ở mục 5–6.

```python
import math

# 1) Quy đổi %D sang %acetonitrile (giả định: phần còn lại là dung dịch C)
ACN_C, ACN_D = 5.0, 80.0          # % ACN trong dung dịch C và D

def acn(pct_d):
    return ACN_C + (ACN_D - ACN_C) * pct_d / 100

for d in (10, 60, 80):
    print(f"D {d:>2}% -> ACN {acn(d):.1f}%")
print(f"Độ dốc 6-36 phút: {(acn(60) - acn(10)) / 30:.2f}% ACN/phút")

# 2) Lưu lượng, thể tích cột rỗng và vận tốc tuyến tính danh định
cols = {  # tên: (đường kính trong mm, dài mm, lưu lượng µl/phút)
    "SCX 1 mm x 50 mm":       (1.0,   50, 40),
    "RP 0,3 mm x 100 mm":     (0.3,  100, 10),
    "nano 75 µm x 100 mm":    (0.075, 100, 0.3),
}
for name, (d, L, q) in cols.items():
    area = math.pi * (d / 2) ** 2            # mm2
    vol = area * L                           # mm3 = µl
    u = q / area                             # mm/phút (1 µl = 1 mm3)
    print(f"{name:22s} V = {vol:6.2f} µl  u = {u:6.1f} mm/phút")
print(f"Tỷ lệ lưu lượng RP/nano: {10 / 0.3:.1f}")
print(f"Thể tích một phân đoạn SCX: {5 * 40} µl")

# 3) Peptide nội chuẩn, ion b/y và m/z theo điện tích
mono = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276,
        "V": 99.06841, "T": 101.04768, "L": 113.08406, "I": 113.08406,
        "N": 114.04293, "D": 115.02694, "Q": 128.05858, "K": 128.09496,
        "E": 129.04259, "H": 137.05891, "F": 147.06841, "R": 156.10111}
H2O, PROTON = 18.010565, 1.007276

def mass(seq):                     # khối lượng đơn đồng vị trung hoà M
    return sum(mono[a] for a in seq) + H2O

def mz(seq, z):                    # m/z của ion [M+zH]z+
    return (mass(seq) + z * PROTON) / z

for pep in ("VATVSLPR", "LGEHNIDVLEGNEQFINAAK"):
    print(pep, " ".join(f"{z}+: {mz(pep, z):.4f}" for z in (1, 2, 3)))

pep = "VATVSLPR"
for i in range(1, len(pep)):
    b = sum(mono[a] for a in pep[:i]) + PROTON
    y = sum(mono[a] for a in pep[-i:]) + H2O + PROTON
    print(f"b{i} {pep[:i]:8s} {b:9.4f}   y{i} {pep[-i:]:8s} {y:9.4f}")
```

Kết quả chạy khớp các số trong bài; riêng vận tốc tuyến tính danh định là 50,9 mm/phút (SCX), 141,5 mm/phút (RP) và 67,9 mm/phút (cột nano 75 µm, dùng ở mục 9).

## 5. Từ phân đoạn đến phổ: MALDI-TOF/TOF trên đĩa

Sau 396 phút, phần sắc ký để lại một đĩa thép mang sáu dãy giọt: mỗi dãy là một phân đoạn SCX, mỗi giọt là một khoảng thời gian trên cột RP.

**MALDI.** Trong MALDI (matrix-assisted laser desorption/ionization), peptide được đồng kết tinh với một chất nền hấp thụ ánh sáng laser. Xung laser làm chất nền bay hơi, kéo peptide vào pha khí ở dạng ion. Karas và Hillenkamp (1988) dùng cách này cho protein trên 10.000 Da. Hệ mẫu dùng chất nền α-cyano-4-hydroxycinnamic acid (CHCA). Cách đưa chất nền vào giếng mẫu tuỳ thiết kế của từng hệ: Bodnar et al. (2003) trộn dòng ra khỏi cột với dung dịch chất nền ngay trước khi nhỏ lên đĩa.

**Hiệu chuẩn.** Máy TOF đo thời gian bay rồi đổi sang m/z, nên cần hiệu chuẩn. Với hiệu chuẩn ngoài, chất chuẩn được trộn với CHCA theo tỷ lệ 1:1, nhỏ 1–2 µl vào các giếng chuẩn rải đều trên đĩa và để khô; năng lượng laser được tối ưu bằng hỗn hợp peptide chuẩn.

Hiệu chuẩn nội dùng chính các peptide có sẵn trong mẫu. Trypsin tự cắt chính nó trong lúc thuỷ phân, nên mẫu thuỷ phân bằng trypsin lợn thường có sẵn peptide tự cắt với khối lượng biết trước. Hệ mẫu dùng hai đỉnh ở m/z 842,509 và 2211,104 [M+H]⁺. Hai giá trị này khớp với peptide VATVSLPR và LGEHNIDVLEGNEQFINAAK, cả hai nằm trong trình tự trypsin lợn (UniProt Consortium, n.d.); tính từ khối lượng đơn đồng vị được 842,5094 và 2211,1040 (code ở mục 4). Hai đỉnh cách xa nhau trên trục m/z, nên dùng cả hai thì hiệu chỉnh được cho cả vùng nằm giữa chúng.

**TOF/TOF.** Từ phổ MS, máy chọn một ion mẹ (precursor), cho nó va chạm với khí để phân mảnh, rồi đo các ion con (fragment) trong ống bay thứ hai. Medzihradszky et al. (2000) cho thấy máy MALDI-TOF/TOF thu được phổ ion con đầy đủ trong một lần đo, với va chạm năng lượng cao (collision-induced dissociation, CID). Hình 5 tóm tắt các bước trên hệ mẫu, kết thúc bằng một danh sách khối lượng ion mẹ kèm ion con.

```mermaid
flowchart TB
    A["Giếng mẫu: peptide + CHCA"] --> B["Laser: ion hoá, chủ yếu [M+H]+"]
    B --> C["TOF thứ nhất: phổ MS, chọn ion mẹ"]
    C --> D["Buồng va chạm: phân mảnh"]
    D --> E["TOF thứ hai: phổ ion con"]
    E --> F["Danh sách ion mẹ và ion con"]
```
*Hình 5. Các bước đo MALDI-TOF/TOF trên một giếng phân đoạn.*

**Ion b và y.** Khi peptide gãy ở liên kết peptide, mảnh giữ điện tích ở phía đầu N gọi là ion b, mảnh giữ điện tích ở phía đầu C gọi là ion y; đây là hai loại ion phổ biến nhất (Zhang et al., 2013). Hai ion b (hoặc y) liên tiếp hơn kém nhau đúng một gốc amino acid, nên một dãy ion đủ dài cho phép đọc trình tự. Bảng 3 là giá trị tính cho VATVSLPR, không phải phổ đo.

**Bảng 3.** Ion b và y lý thuyết (1+) của VATVSLPR

| i | Mảnh b | m/z | Mảnh y | m/z |
|---|---|---|---|---|
| 1 | V | 100,0757 | R | 175,1190 |
| 2 | VA | 171,1128 | PR | 272,1717 |
| 3 | VAT | 272,1605 | LPR | 385,2558 |
| 4 | VATV | 371,2289 | SLPR | 472,2878 |
| 5 | VATVS | 458,2609 | VSLPR | 571,3562 |
| 6 | VATVSL | 571,3450 | TVSLPR | 672,4039 |
| 7 | VATVSLP | 668,3977 | ATVSLPR | 743,4410 |

Lấy y3 trừ y2 được 113,0841, đúng khối lượng gốc Leu (hoặc Ile, cùng khối lượng). Bảng cũng có một cái bẫy: b6 (571,3450) và y5 (571,3562) chỉ cách nhau 0,011, nên máy có độ phân giải thấp sẽ thấy chúng như một đỉnh.

**Lợi thế của ngoại tuyến.** Vì tách và đo là hai bước độc lập, đĩa có thể được đo lại để chọn thêm ion mẹ hoặc đo MS/MS những đỉnh bị bỏ sót. Với LC-ESI trực tuyến, peptide đã ra khỏi cột là mất.

## 6. MALDI và ESI: ion đơn và ion đa điện tích

Theo tổng quan của DeLaney et al. (2022), MALDI có xu hướng tạo ra chủ yếu ion mang một điện tích, vì vậy phân mảnh trong MS/MS kém hiệu quả hơn so với ESI-MS/MS. ESI, kỹ thuật mà Fenn et al. (1989) đưa vào phân tích phân tử sinh học lớn, cho phép ghép sắc ký lỏng trực tiếp với máy và tạo ra ion đa điện tích (DeLaney et al., 2022).

Điện tích quyết định vị trí ion trên trục m/z. Một peptide có khối lượng trung hoà $M$, mang $z$ proton, có $m/z = (M + z \times 1{,}00728)/z$. Với VATVSLPR, ion 1+ ở 842,51 còn ion 2+ ở 421,76. Với LGEHNIDVLEGNEQFINAAK, ion 1+ ở 2211,10, ion 2+ ở 1106,06 và ion 3+ ở 737,71. ESI kéo peptide dài về vùng m/z thấp hơn. Hệ quả thực tế: Dong et al. (2022) quét phổ MS trong khoảng 300–1800 m/z, nên ion 1+ ở 2211 của peptide trypsin nằm ngoài dải quét, còn ion 2+ ở 1106 thì nằm trong. Chuyển từ MALDI sang ESI thì dải quét phải tính lại theo điện tích.

Trên thực tế, hai kỹ thuật bù cho nhau. Bodnar et al. (2003) chia dòng ra khỏi một cột nano-LC: 20 % đi sang ESI trực tuyến, 80 % được trộn chất nền và nhỏ lên đĩa MALDI. Hai tập dữ liệu chung nhau 63 % số protein, và mỗi cách đều tìm được peptide và protein mà cách kia bỏ sót. Bảng 4 tóm tắt các điểm khác nhau.

**Bảng 4.** LC-MALDI ngoại tuyến và LC-ESI trực tuyến

| Đặc điểm | LC-MALDI ngoại tuyến | LC-ESI trực tuyến | Nguồn |
|---|---|---|---|
| Trạng thái điện tích chủ yếu | 1+ | đa điện tích | DeLaney et al. (2022) |
| Hiệu quả phân mảnh MS/MS | thấp hơn | cao hơn | DeLaney et al. (2022) |
| Cách ghép với LC | qua đĩa, sau khi thu phân đoạn | trực tiếp từ cột vào nguồn | DeLaney et al. (2022); Bodnar et al. (2003) |
| Đo lại mẫu | được, đĩa còn nguyên | không | Bodnar et al. (2003) |
| Độ nhạy | nguồn không so sánh | phụ thuộc nồng độ | Bodnar et al. (2003) |
| Tập protein tìm được | chung 63 %, mỗi cách có phần riêng | chung 63 %, mỗi cách có phần riêng | Bodnar et al. (2003) |

## 7. Từ phổ đến protein: tìm kiếm cơ sở dữ liệu và FDR

Danh sách ion của mục 5 mới chỉ là đầu vào cho phần mềm tìm kiếm. Có hai kiểu tra cứu.

Dấu vân tay khối lượng peptide (peptide mass fingerprinting, PMF) chỉ dùng khối lượng peptide trong phổ MS, hợp với một spot gel chứa một hoặc vài protein (xem [MALDI-TOF và nhận dạng protein](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)). Tìm kiếm ion MS/MS dùng thêm ion con của từng ion mẹ, nên mỗi phổ cho bằng chứng về trình tự một peptide; hỗn hợp shotgun cần kiểu này. Mascot dùng mô hình xác suất cho cả hai kiểu tra cứu (Perkins et al., 1999); SEQUEST là thuật toán tương quan phổ MS/MS với trình tự trong cơ sở dữ liệu, ra đời sớm hơn (Eng et al., 1994).

Một phổ MS/MS luôn khớp với một peptide nào đó, kể cả khi khớp nhầm. Chiến lược target-decoy giải quyết việc này: tìm kiếm đồng thời trên cơ sở dữ liệu thật và một cơ sở dữ liệu giả (trình tự đảo hoặc xáo trộn), rồi dùng số kết quả khớp vào trình tự giả để ước lượng tỷ lệ phát hiện sai (false discovery rate, FDR) (Elias & Gygi, 2007). Peng et al. (2003) đã dùng cơ sở dữ liệu nấm men đảo ngược để đưa dương tính giả xuống dưới 1 %. Dong et al. (2022) lọc FDR ở mức dưới 1 % cho cả peptide lẫn protein trong MaxQuant.

Cách chọn ion mẹ cũng ảnh hưởng đến kết quả. DDA quét ion mẹ rồi chọn những ion mạnh nhất để phân mảnh (Zhang et al., 2013), nên peptide yếu dễ bị bỏ qua. Điều này góp phần giải thích vì sao chỉ khoảng 16 % đặc điểm peptide được chọn phân mảnh (Michalski et al., 2011); tốc độ quét và số peptide rửa giải cùng lúc cũng ảnh hưởng đến tỷ lệ đó. Thu nhận không phụ thuộc dữ liệu (data-independent acquisition, DIA) lần lượt cô lập và phân mảnh mọi ion trong từng cửa sổ m/z định sẵn (Zhang et al., 2013); cách trích dữ liệu từ phổ DIA và quy trình SWATH-MS được mô tả trong Gillet et al. (2012) và Ludwig et al. (2018). Tách nhiều chiều giảm số peptide đến cùng lúc; DIA bỏ hẳn bước chọn. Hai hướng cùng nhắm vào một vấn đề. Về thống kê và công cụ phân tích dữ liệu, xem thêm [proteomics và cấu trúc protein](/blog/proteomics-va-cau-truc-protein/).

## 8. Lịch sử ngắn: từ Link và cộng sự 1999 đến SCX–RP ngoại tuyến

SCX–RP là phương pháp đã được chứng minh từ cuối thập niên 1990 (Bảng 5). Link et al. (1999) dùng sắc ký lỏng nhiều chiều ghép MS/MS để phân tích trực tiếp phức hợp protein và tìm ra một thành phần mới của tiểu đơn vị 40S ribosome nấm men. Washburn et al. (2001) đặt tên MudPIT (multidimensional protein identification technology) và nhận dạng được cả yếu tố phiên mã, protein kinase vốn rất ít. Peng et al. (2003) chuyển SCX ra ngoại tuyến với 1 mg protein nấm men chia thành 80 phân đoạn.

**Bảng 5.** Các mốc của sắc ký nhiều chiều ghép MS/MS

| Năm | Nhóm | Kiểu ghép | Kết quả theo bài báo |
|---|---|---|---|
| 1999 | Link et al. | LC nhiều chiều + MS/MS, phức hợp protein | có khả năng nhận dạng >100 protein mỗi lần chạy; một thành phần mới của tiểu đơn vị 40S |
| 2001 | Washburn et al. | MudPIT | 1.484 protein nấm men |
| 2001 | Wolters et al. | MudPIT tự động, cột hai pha SCX + RP, ESI-MS/MS | peptide rời SCX theo pI tăng dần |
| 2003 | Peng et al. | SCX ngoại tuyến 80 phân đoạn + RP-LC-MS/MS | 1.504 protein; cơ sở dữ liệu đảo để ước lượng dương tính giả |

Trên phổ đó, hệ mẫu nằm ở nhánh ngoại tuyến có cột trung gian: sáu phân đoạn thay vì 80, sáu CapTrap thay cho cột hai pha, và MALDI thay cho ESI. Ít phân đoạn hơn thì mỗi phân đoạn phức tạp hơn, đổi lại cả hệ chạy tự động trong một lần nạp mẫu.

## 9. Hệ mẫu cạnh một quy trình nghiên cứu: Dong và cộng sự 2022

Dong et al. (2022) phân tích proteomics túi ngoại bào nhỏ từ huyết tương bệnh nhân ung thư biểu mô tế bào gan, dùng nano-LC một chiều ghép ESI. Bảng 6 đặt hai thiết kế cạnh nhau.

**Bảng 6.** Hệ mẫu và quy trình của Dong et al. (2022)

| Đặc điểm | Hệ mẫu | Dong et al. (2022) |
|---|---|---|
| Số chiều tách | 2 (SCX, RP) | 1 (RP) |
| Cột | C18 300 µm × 10 cm, hạt 5 µm; 6 CapTrap | trap C18 100 µm × 2 cm; cột C18 75 µm × 10 cm, hạt 3 µm |
| Lưu lượng RP | 10 µl/phút | 300 nl/phút |
| Thời gian | 396 phút cho 6 phân đoạn | 90 phút |
| Ion hoá, máy | MALDI-TOF/TOF ngoại tuyến | ESI, Q Exactive |
| Thu nhận | chọn ion mẹ trên từng giếng | MS 300–1800 m/z ở độ phân giải 70.000; DDA top 10, HCD |
| Xử lý dữ liệu | danh sách ion mẹ và ion con | MaxQuant 1.5.3.17, FDR dưới 1 %; loại protein nhiễm (keratin, BSA, trypsin) |

Tính từ kích thước cột, lưu lượng của hệ mẫu gấp khoảng 33 lần (10 so với 0,3 µl/phút), còn vận tốc tuyến tính danh định (lưu lượng chia tiết diện cột rỗng, bỏ qua độ xốp) là khoảng 141,5 mm/phút so với 67,9 mm/phút. Bodnar et al. (2003) nhắc rằng ESI nhạy theo nồng độ; suy ra, cùng một lượng peptide rửa giải trong dòng 300 nl/phút sẽ đậm đặc hơn nhiều so với trong dòng 10 µl/phút, và đó là một lý do các phòng nghiên cứu dùng cột nano.

Thiết kế của Dong et al. (2022) đánh đổi chiều tách thứ hai lấy tốc độ, độ nhạy của nano-ESI và một quy trình thống kê đầy đủ. Hệ mẫu chậm hơn nhiều nhưng mọi bộ phận đều nhìn thấy được, nên hợp để học tách nhiều chiều. Về chuẩn bị mẫu túi ngoại bào, xem thêm [phân tách exosome từ huyết tương](/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/); về tổng hợp nghiên cứu, xem [hệ protein exosome ung thư gan](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 10. Giới hạn và kết luận

Bài trình bày phương pháp, không nêu sắc ký đồ, phổ hay danh sách protein nào của hệ mẫu. Với chiều SCX, bài chỉ nêu bậc muối đầu (10 % B) và bậc cuối (100 % B). Các con số về % acetonitrile, thể tích và vận tốc dòng là phép tính từ thông số danh định, không phải số đo. Thứ tự mở chương trình và vai trò của chương trình 2 là diễn giải từ bảng chương trình.

Khi gặp một bảng chương trình 2D-LC khác, bạn có thể đọc theo bốn bước:

1. Xác định hai chiều tách theo tính chất gì. SCX và RP tách theo điện tích và độ kỵ nước; hai chiều càng ít tương quan thì hệ càng tách được nhiều (Gilar et al., 2005).
2. Vẽ kiến trúc dòng chảy trước khi đọc từng dòng: ở hệ mẫu là một cột SCX, sáu CapTrap làm hàng chờ, một cột RP và một bộ thu phân đoạn.
3. Quy đổi %D sang %acetonitrile thực bằng thành phần của hai dung dịch, như code ở mục 4.
4. Coi danh sách ion mẹ và ion con là đầu vào; kết luận về protein cần tìm kiếm MS/MS kèm kiểm soát FDR (Elias & Gygi, 2007).

Bước tiếp theo sau đĩa MALDI là tra cứu cơ sở dữ liệu; xem thêm [MALDI-TOF và dấu vân tay khối lượng peptide](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/).

## Câu hỏi thường gặp

**LC-MALDI có phải là LC-MS/MS không?** Có, nếu hiểu LC-MS/MS là sắc ký lỏng rồi khối phổ hai lần. Khác với LC-ESI-MS/MS, LC-MALDI tách sắc ký và đo khối phổ ở hai bước riêng, nối với nhau bằng đĩa MALDI.

**Vì sao phổ của mẫu thuỷ phân bằng trypsin thường có đỉnh 842,51 và 2211,10?** Đó là peptide tự cắt của trypsin lợn, VATVSLPR và LGEHNIDVLEGNEQFINAAK. Vì thường có mặt và có khối lượng biết trước, chúng được dùng làm nội chuẩn hiệu chuẩn.

## Tài liệu tham khảo

Aebersold, R., & Mann, M. (2003). Mass spectrometry-based proteomics. *Nature, 422*(6928), 198–207. https://doi.org/10.1038/nature01511

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bodnar, W. M., Blackburn, R. K., Krise, J. M., & Moseley, M. A. (2003). Exploiting the complementary nature of LC/MALDI/MS/MS and LC/ESI/MS/MS for increased proteome coverage. *Journal of the American Society for Mass Spectrometry, 14*(9), 971–979. https://doi.org/10.1016/S1044-0305(03)00209-5

DeLaney, K., Phetsanthad, A., & Li, L. (2022). Advances in high-resolution MALDI mass spectrometry for neurobiology. *Mass Spectrometry Reviews, 41*(2), 194–214. https://doi.org/10.1002/mas.21661

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Elias, J. E., & Gygi, S. P. (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. *Nature Methods, 4*(3), 207–214. https://doi.org/10.1038/nmeth1019

Eng, J. K., McCormack, A. L., & Yates, J. R. (1994). An approach to correlate tandem mass spectral data of peptides with amino acid sequences in a protein database. *Journal of the American Society for Mass Spectrometry, 5*(11), 976–989. https://doi.org/10.1016/1044-0305(94)80016-2

Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). Electrospray ionization for mass spectrometry of large biomolecules. *Science, 246*(4926), 64–71. https://doi.org/10.1126/science.2675315

Flick, T. G., Cassou, C. A., Chang, T. M., & Williams, E. R. (2012). Solution additives that desalt protein ions in native mass spectrometry. *Analytical Chemistry, 84*(17), 7511–7517. https://doi.org/10.1021/ac301629s

Gilar, M., Olivova, P., Daly, A. E., & Gebler, J. C. (2005). Orthogonality of separation in two-dimensional liquid chromatography. *Analytical Chemistry, 77*(19), 6426–6434. https://doi.org/10.1021/ac050923i

Gillet, L. C., Navarro, P., Tate, S., Röst, H., Selevsek, N., Reiter, L., Bonner, R., & Aebersold, R. (2012). Targeted data extraction of the MS/MS spectra generated by data-independent acquisition: A new concept for consistent and accurate proteome analysis. *Molecular & Cellular Proteomics, 11*(6), O111.016717. https://doi.org/10.1074/mcp.O111.016717

Karas, M., & Hillenkamp, F. (1988). Laser desorption ionization of proteins with molecular masses exceeding 10,000 daltons. *Analytical Chemistry, 60*(20), 2299–2301. https://doi.org/10.1021/ac00171a028

Link, A. J., Eng, J., Schieltz, D. M., Carmack, E., Mize, G. J., Morris, D. R., Garvik, B. M., & Yates, J. R., III. (1999). Direct analysis of protein complexes using mass spectrometry. *Nature Biotechnology, 17*(7), 676–682. https://doi.org/10.1038/10890

Ludwig, C., Gillet, L., Rosenberger, G., Amon, S., Collins, B. C., & Aebersold, R. (2018). Data-independent acquisition-based SWATH-MS for quantitative proteomics: A tutorial. *Molecular Systems Biology, 14*(8), e8126. https://doi.org/10.15252/msb.20178126

Medzihradszky, K. F., Campbell, J. M., Baldwin, M. A., Falick, A. M., Juhasz, P., Vestal, M. L., & Burlingame, A. L. (2000). The characteristics of peptide collision-induced dissociation using a high-performance MALDI-TOF/TOF tandem mass spectrometer. *Analytical Chemistry, 72*(3), 552–558. https://doi.org/10.1021/ac990809y

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Peng, J., Elias, J. E., Thoreen, C. C., Licklider, L. J., & Gygi, S. P. (2003). Evaluation of multidimensional chromatography coupled with tandem mass spectrometry (LC/LC-MS/MS) for large-scale protein analysis: The yeast proteome. *Journal of Proteome Research, 2*(1), 43–50. https://doi.org/10.1021/pr025556v

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Shimadzu Corporation. (n.d.). *Mobile phases compatible for LC/MS*. Truy cập ngày 26/12/2026, từ https://www.shimadzu.com/an/service-support/technical-support/analysis-basics/basics_of_lcms/compatible_for_lcms.html

UniProt Consortium. (n.d.). *Trypsin, Sus scrofa (P00761, TRYP_PIG)*. UniProtKB. Truy cập ngày 26/12/2026, từ https://rest.uniprot.org/uniprotkb/P00761.fasta

Washburn, M. P., Wolters, D., & Yates, J. R., III. (2001). Large-scale analysis of the yeast proteome by multidimensional protein identification technology. *Nature Biotechnology, 19*(3), 242–247. https://doi.org/10.1038/85686

Wolters, D. A., Washburn, M. P., & Yates, J. R., III. (2001). An automated multidimensional protein identification technology for shotgun proteomics. *Analytical Chemistry, 73*(23), 5683–5690. https://doi.org/10.1021/ac010617e

Zhang, Y., Fonslow, B. R., Shan, B., Baek, M.-C., & Yates, J. R., III. (2013). Protein analysis by shotgun/bottom-up proteomics. *Chemical Reviews, 113*(4), 2343–2394. https://doi.org/10.1021/cr3003533
