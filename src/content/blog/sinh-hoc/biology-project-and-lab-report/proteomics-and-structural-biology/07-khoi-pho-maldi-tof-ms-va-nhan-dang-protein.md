---
title: >-
  Dấu vân tay khối lượng peptide trên MALDI-TOF: đọc lại một kết quả Mascot
  score 78
type: article
tags:
  - article
  - biology
  - proteomics
  - mass-spectrometry
  - bioinformatics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 07 - Khối phổ MALDI-TOF MS
  và nhận dạng protein.md
url: /blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 7
translationUrl: /en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/
translationTitle: 'Peptide Mass Fingerprinting on MALDI-TOF: Re-reading a Mascot Score of 78'
description: >-
  PMF trên MALDI-TOF: score Mascot, ngưỡng 70, Expect và dung sai ppm; tái phân
  tích một hit keratin score 78 bằng Python, kèm checklist 7 điểm.
isIndex: false
---
Dấu vân tay khối lượng peptide (peptide mass fingerprinting, PMF) nhận dạng protein bằng cách so khối lượng các peptide tryptic đo trên máy MALDI-TOF với peptide cắt in silico từ cơ sở dữ liệu, và Mascot chấm điểm kết quả bằng $-10\log_{10}P$. Ca trong bài là một lượt tra 10 giá trị m/z trên SwissProt (572.214 trình tự) cho kết quả Keratin type 1 cytoskeletal 11 của cá mút đá sông *Lampetra fluviatilis*: score 78 trên ngưỡng 70, Expect 0,0089, khớp 10/10 ở dung sai ±1,2 Da. Tính lại thì sai số trung bình bình phương (RMS) của 10 đỉnh là 370 ppm, gấp hơn bảy lần mốc tham chiếu 50 ppm của phép hiệu chuẩn nội chuẩn, và ở dung sai 100 ppm không đỉnh nào còn khớp. Bài dành cho sinh viên và người mới dùng Mascot: cách đọc score, Expect và dung sai, sáu phép kiểm tra lại có code Python, và một checklist 7 điểm.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Score Mascot cho biết khả năng một kết quả khớp là ngẫu nhiên, không cho biết protein đó có trong mẫu.
- Ngưỡng ý nghĩa tăng theo kích thước cơ sở dữ liệu: với 572.214 trình tự, ngưỡng là 70,6.
- Dung sai phải khớp độ chính xác thật của máy; ±1,2 Da tương đương khoảng 500–1.130 ppm ở dải m/z 1.065–2.385 của ca này.
- Trong ca này, 9/10 đỉnh có phần lẻ khối lượng nằm ngoài dải của peptide tryptic thật, và hiệu chuẩn lại không kéo sai số xuống được.
- Keratin trong kết quả là tín hiệu cần kiểm tra chất nhiễm, nhưng keratin nhiễm từ người thao tác phải là keratin người.

</div>

## 1. PMF là gì và score Mascot nghĩa là gì

Trong PMF, một protein đã tương đối tinh sạch, thường là một spot trên gel hai chiều, được cắt bằng trypsin. Trypsin cắt sau Lys (K) và Arg (R), trừ khi gốc tiếp theo là Pro. Hỗn hợp peptide được đo trên MALDI-TOF; MALDI chủ yếu tạo ion mang một điện tích (DeLaney et al., 2022), nên mỗi peptide hiện ra như một đỉnh $[M+H]^+$, gọi tắt là MH⁺. Danh sách các m/z này là "dấu vân tay" của protein. Phần mềm cắt in silico từng protein trong cơ sở dữ liệu theo cùng quy tắc rồi tìm protein có nhiều peptide lý thuyết trùng với đỉnh đo nhất trong một dung sai cho trước.

Ví dụ: peptide LEAEIATYR có khối lượng trung hoà đơn đồng vị 1.064,550 Da; cộng một proton (1,00728 Da) thì MH⁺ là 1.065,558. Nếu bạn nhập một đỉnh 1.064,9 với dung sai ±1,2 Da, peptide này được tính là khớp; với dung sai 100 ppm (khoảng ±0,11 Da ở m/z này) thì không.

Mascot dùng score dựa trên xác suất (Perkins et al., 1999). Score bằng $-10\log_{10}(P)$, trong đó P là xác suất để kết quả khớp quan sát được là một sự kiện ngẫu nhiên (Matrix Science, n.d.-a). Score 78 tương ứng P khoảng $10^{-7{,}8}$ cho một protein đơn lẻ.

Nhưng cơ sở dữ liệu có hàng trăm nghìn protein, nên một xác suất nhỏ như vậy vẫn có thể xuất hiện do may rủi khi so với từng ấy ứng viên. Ngưỡng ý nghĩa ở mức 0,05 sau hiệu chỉnh Bonferroni theo số trình tự N là:

$$S_{\text{thr}} = -10\log_{10}\left(\frac{0{,}05}{N}\right)$$

Trang trợ giúp của Mascot nêu ví dụ PMF trên cơ sở dữ liệu 561.356 trình tự, ở đó score trên 70 là có ý nghĩa với p < 0,05 (Matrix Science, n.d.-a). Với SwissProt 2024_05 có 572.214 trình tự, công thức cho ngưỡng 70,6, khớp với dòng "score lớn hơn 70 là có ý nghĩa" trên trang kết quả của ca này. Lọc taxonomy về một loài thì N nhỏ đi và ngưỡng hạ xuống; mở "All" thì ngưỡng cao hơn, đồng thời mọi loài trong cơ sở dữ liệu đều có cơ hội khớp.

Expect là số kết quả có score bằng hoặc cao hơn mà bạn chờ đợi thấy chỉ do ngẫu nhiên. Theo Matrix Science (n.d.-a), score nằm đúng ngưỡng thì Expect là 0,05. Score là thang log, nên cứ thêm 10 điểm thì Expect giảm mười lần. Xấp xỉ $E \approx N \cdot 10^{-S/10}$ cho E ≈ 0,0091 với S = 78, gần với 0,0089 mà Mascot báo; phần chênh có thể do hiệu chỉnh thực nghiệm mà Mascot áp dụng cho tìm kiếm PMF trên cơ sở dữ liệu lớn (Matrix Science, n.d.-a). Đây là phép đối chiếu xấp xỉ, không phải công thức nội bộ của Mascot.

Điều cần nhớ nhất là P được tính dưới mô hình ngẫu nhiên của phần mềm, với đúng tham số bạn nhập. Nó không phải xác suất protein đó có trong ống nghiệm. Nhầm hai thứ này cũng là kiểu nhầm lẫn thường gặp với p-value nói chung (xem kiểm định giả thiết và p-value).

## 2. Quy trình từ spot gel đến danh sách đỉnh

```mermaid
flowchart TB
    A["Spot protein trên gel 2D"] --> B["Khử, alkyl hoá, thuỷ phân bằng trypsin"]
    B --> C["Trộn chất nền, nhỏ lên đĩa MALDI"]
    C --> D["Đo MALDI-TOF, hiệu chuẩn bằng nội chuẩn"]
    D --> E["Danh sách đỉnh MH+"]
    E --> F["Tra Mascot PMF"]
    F --> G["Kiểm tra: sai số, loài, chất nhiễm, decoy"]
```
*Sơ đồ 1. Quy trình PMF từ spot gel đến kết luận. Bước cuối thường bị bỏ qua.*

Protein được tách trên [gel hai chiều](/blog/dien-di-hai-chieu-2d-page/), cắt spot rồi [thuỷ phân trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/); Shevchenko et al. (1996) đã chứng minh cách này đủ nhạy cho cả gel nhuộm bạc. Cys được khử và alkyl hoá trước khi thuỷ phân, nên trong tìm kiếm Carbamidomethyl (C) được đặt là biến đổi cố định.

Độ chính xác của danh sách đỉnh phụ thuộc vào hiệu chuẩn. Trypsin tự cắt trong lúc thuỷ phân, nên hai peptide tự cắt của trypsin lợn thường có sẵn trong phổ và dùng được làm nội chuẩn: VATVSLPR ở m/z 842,509 và LGEHNIDVLEGNEQFINAAK ở 2211,104, tính từ trình tự UniProt P00761. Các phép so sánh trong bài dùng hai mốc tham chiếu: 50 ppm cho hiệu chuẩn nội chuẩn và 100 ppm cho hiệu chuẩn ngoại chuẩn. Đây là mốc quy ước để so sánh, không phải thông số của một máy cụ thể. Hai mốc này vẫn rộng hơn nhiều so với ±10 ppm, mức mà Clauser et al. (1999) cho thấy làm tăng mạnh khả năng phân biệt protein khi có hơn 10 khối lượng peptide. Dung sai nhập vào Mascot nên cùng cỡ với sai số thật của phép đo.

**Bảng 1.** Tham số của lượt tra mẫu

| Tham số | Giá trị |
|---|---|
| Cơ sở dữ liệu | SwissProt 2024_05 (572.214 trình tự; 207.235.166 residue) |
| Máy chủ, ngày tra | Mascot Server 3.0; 11/11/2024 |
| Taxonomy | All (không giới hạn loài) |
| Enzyme, missed cleavage | Trypsin; tối đa 1 |
| Biến đổi cố định / biến đổi tự do | Carbamidomethyl (C) / Oxidation (M) |
| Dung sai peptide | ±1,2 Da |
| Loại khối lượng | MH⁺, đơn đồng vị |
| Số khối lượng nhập | 10 |
| Decoy | bật |

## 3. Ca nghiên cứu: một kết quả score 78

Mười giá trị m/z được nhập là 1064,9; 1074,8; 1111,9; 1325,1; 1341,1; 1412,1; 1427,1; 1852,4; 1900,4 và 2385,4. Các giá trị làm tròn tới một chữ số thập phân và không kèm cường độ.

**Bảng 2.** Sáu protein đứng đầu của lượt tra

| # | Protein | Loài | Score | Expect | Khớp |
|---|---|---|---|---|---|
| 1 | K1C11_LAMFL, Keratin type 1 cytoskeletal 11 | *Lampetra fluviatilis* | 78 | 0,0089 | 10 |
| 2 | PYRD_CUPTR | *Cupriavidus taiwanensis* | 41 | 50 | 6 |
| 3 | PURB_HUMAN | *Homo sapiens* | 39 | 72 | 6 |
| 4 | PFKB_THETC | *Thermoanaerobacterium thermosaccharolyticum* | 37 | 110 | 5 |
| 5 | MOAA_PECAS | *Pectobacterium atrosepticum* | 37 | 130 | 5 |
| 6 | DCTB_RHILE | *Rhizobium leguminosarum* | 36 | 130 | 6 |

Trên cơ sở dữ liệu thật có 1 hit vượt ngưỡng; trên cơ sở dữ liệu decoy có 0, và hit decoy cao nhất được 49. Hit 1 cách hit 2 tới 37 điểm, tức Expect chênh gần bốn bậc. Nhìn bảng này, kết luận "keratin, có ý nghĩa thống kê" có vẻ chắc chắn.

**Bảng 3.** Mười peptide của K1C11_LAMFL được gán cho mười đỉnh

| m/z quan sát | Vị trí | Peptide | Ox | Δ (Da) | Δ (ppm) |
|---|---|---|---|---|---|
| 1064,9 | 388–396 | LEAEIATYR | | −0,657 | −617 |
| 1074,8 | 397–405 | RLLEGEDSR | | +0,246 | +229 |
| 1111,9 | 377–385 | EYADLLNMK | có | −0,629 | −566 |
| 1325,1 | 386–396 | MKLEAEIATYR | | +0,407 | +307 |
| 1341,1 | 386–396 | MKLEAEIATYR | có | +0,412 | +307 |
| 1412,1 | 7–20 | SIGGYGGMSTRLGR | | +0,389 | +275 |
| 1427,1 | 7–20 | SIGGYGGMSTRLGR | có | −0,606 | −424 |
| 1852,4 | 241–258 | AQLEGSSMSVEVDSTKGK | | −0,496 | −268 |
| 1900,4 | 140–154 | DYSAYYTTMQELRDK | có | +0,557 | +293 |
| 2385,4 | 202–222 | GLLDEYSMARMGLEGEIESLR | có | +0,258 | +108 |

Δ là khối lượng đo trừ khối lượng tính. Mười peptide phủ 97 trong 482 gốc, tức 20 %. Năm trên mười lần khớp cần Oxidation (M). Không giá trị nào ở cột Δ (ppm) nằm trong ±100 ppm.

## 4. Tái phân tích: sáu phép kiểm tra

Các phép kiểm tra dưới đây dùng script Python và trình tự UniProt release 2026_04 (phát hành 04/11/2026), chạy ngày 26/12/2026. Script cắt in silico K1C11_LAMFL (UniProt Q8AWA7, 482 aa) theo đúng tham số ở Bảng 1 và tái tạo được bảng peptide của Mascot: cả mười giá trị Δ khớp tới chữ số thập phân thứ ba. Script chỉ đếm số đỉnh khớp, không tính score Mowse.

### 4.1. Sai số ppm so với dung sai đã nhập

Sai số theo ppm bằng Δ chia khối lượng tính, nhân $10^6$. Đoạn code sau tính sai số, RMS, quy đổi dung sai, và hai phép kiểm tra của mục 4.2, chỉ từ bảng peptide.

```python
import numpy as np
import pandas as pd

PROTON = 1.007276  # khối lượng proton (Da)
OX = 15.994915     # Oxidation (M): thêm một nguyên tử oxy

# 10 đỉnh quan sát (MH+) và Mr(calc) của peptide được gán, chép từ bảng Protein View
df = pd.DataFrame({
    "obs_MH": [1064.9, 1074.8, 1111.9, 1325.1, 1341.1, 1412.1, 1427.1, 1852.4, 1900.4, 2385.4],
    "peptide": ["LEAEIATYR", "RLLEGEDSR", "EYADLLNMK+Ox", "MKLEAEIATYR", "MKLEAEIATYR+Ox",
                "SIGGYGGMSTRLGR", "SIGGYGGMSTRLGR+Ox", "AQLEGSSMSVEVDSTKGK",
                "DYSAYYTTMQELRDK+Ox", "GLLDEYSMARMGLEGEIESLR+Ox"],
    "calc_Mr": [1064.5502, 1073.5465, 1111.5219, 1323.6856, 1339.6805,
                1410.7038, 1426.6987, 1851.8884, 1898.8356, 2384.1351],
})
df["calc_MH"] = df["calc_Mr"] + PROTON
df["delta_Da"] = df["obs_MH"] - df["calc_MH"]
df["delta_ppm"] = df["delta_Da"] / df["calc_MH"] * 1e6
print(df[["obs_MH", "peptide", "delta_Da", "delta_ppm"]].round(3).to_string(index=False))

# 1) Sai số tổng: RMS (ppm)
rms = np.sqrt((df["delta_ppm"] ** 2).mean())
print(f"RMS = {rms:.0f} ppm; khoảng delta {df.delta_Da.min():+.3f} đến {df.delta_Da.max():+.3f} Da")

# 2) Dung sai ±1,2 Da đổi ra ppm ở hai đầu dải khối lượng
for m in (df.obs_MH.min(), df.obs_MH.max()):
    print(f"±1,2 Da tại m/z {m}: ±{1.2 / m * 1e6:.0f} ppm")

# 3) Làm tròn 1 chữ số thập phân đã chiếm bao nhiêu ppm?
print(f"Sai số làm tròn ±0,05 Da tại 1064,9: ±{0.05 / 1064.9 * 1e6:.0f} ppm")

# 4) Hiệu chuẩn lại tuyến tính có cứu được không?
a, b = np.polyfit(df["obs_MH"], df["delta_Da"], 1)
resid = df["delta_Da"] - (a * df["obs_MH"] + b)
rms_after = np.sqrt(((resid / df["calc_MH"] * 1e6) ** 2).mean())
print(f"Sau hiệu chuẩn tuyến tính: RMS = {rms_after:.0f} ppm")

# 5) Cặp đỉnh được gán cùng một peptide, có và không có Ox
for lo, hi in [(1325.1, 1341.1), (1412.1, 1427.1)]:
    print(f"{hi} - {lo} = {hi - lo:.1f} Da (Ox lý thuyết {OX:.3f} Da)")

# 6) Ngưỡng Mascot và Expect xấp xỉ, N = số trình tự trong SwissProt 2024_05
N, S = 572_214, 78
thr = -10 * np.log10(0.05 / N)
E = N * 10 ** (-S / 10)
print(f"Ngưỡng = {thr:.1f}; E(S=78) ≈ {E:.4f}")
```

Kết quả: RMS 370 ppm, Δ từ −0,657 đến +0,557 Da. Dung sai ±1,2 Da tương đương ±1.127 ppm ở m/z 1064,9 và ±503 ppm ở 2385,4, rộng hơn 10–20 lần hai mốc 50–100 ppm (Hình 1). Riêng việc làm tròn tới một chữ số thập phân đã có thể gây lệch tới ±0,05 Da, tức ±47 ppm ở m/z 1064,9. Danh sách đỉnh làm tròn như vậy gần như không dùng được với dung sai 50 ppm.

![Sai số của 10 đỉnh so với peptide K1C11_LAMFL](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-1-e2b43643.webp)
*Hình 1. Sai số của 10 đỉnh so với peptide K1C11_LAMFL. Dải xanh là ±50 và ±100 ppm; đường đứt là dung sai ±1,2 Da đã nhập. Tam giác là peptide có Oxidation (M). Dữ liệu: bảng peptide của lượt tra mẫu.*

### 4.2. Hiệu chuẩn lại có cứu được không

Nếu máy chỉ lệch hiệu chuẩn, sai số sẽ đi theo một đường gần thẳng theo m/z và có thể sửa bằng hiệu chuẩn lại. Ở đây Δ đổi dấu liên tục, từ khoảng +0,4 Da sang khoảng −0,6 Da giữa các đỉnh liền nhau. Khớp một đường thẳng qua mười điểm rồi trừ đi chỉ đưa RMS từ 370 xuống 349 ppm.

Cặp 1412,1 và 1427,1 cho thấy điều đó rõ hơn. Hai đỉnh được gán cho cùng peptide SIGGYGGMSTRLGR, dạng không và có Ox. Chúng chênh 15,0 Da, trong khi một nguyên tử oxy nặng 15,995 Da. Hai đỉnh chỉ cách nhau 15 Da trên trục m/z thì chịu gần như cùng một sai số hiệu chuẩn, nên khoảng lệch gần 1 Da giữa chúng không thể do hiệu chuẩn. Cặp 1325,1/1341,1 thì chênh đúng 16,0 Da, như kỳ vọng.

### 4.3. Độ lệch khối lượng: phần lẻ có giống peptide không

Khối lượng đơn đồng vị của một peptide lớn hơn số nguyên gần đó một phần lẻ, gọi là độ lệch khối lượng (mass defect). Phần lẻ này tăng dần theo khối lượng. Để có dải tham chiếu, script cắt in silico toàn bộ 20.429 protein người đã duyệt (reviewed) của UniProt 2026_04 với cùng tham số, được khoảng 1,29 triệu dạng peptide trong dải 900–2.600, rồi tính khoảng 1–99 % độ lệch khối lượng theo từng khoảng m/z (Hình 2).

![Độ lệch khối lượng d = m - mathrm{round}(m - 0{,}0005,m) của peptide tryptic người cắt in silico (dải xanh, 1–99 %](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-2-35dcd3bc.webp)
*Hình 2. Độ lệch khối lượng $d = m - \mathrm{round}(m - 0{,}0005\,m)$ của peptide tryptic người cắt in silico (dải xanh, 1–99 %; đường là trung vị) và của 10 đỉnh quan sát (đỏ). Trừ $0{,}0005\,m$ trước khi làm tròn để phần lẻ của peptide lớn, vốn tăng dần theo khối lượng, không bị cắt sang số nguyên kế tiếp.*

Chín trong mười đỉnh nằm ngoài dải. Ví dụ, trong ±5 Da quanh m/z 1065, 98 % dạng peptide tryptic người có phần lẻ từ 0,43 đến 0,68 Da; giá trị 1064,9 rơi vào khoảng trống giữa hai cụm 1064,4–1064,7 và 1065,4–1065,7. Chỉ 2385,4 nằm ở mép trên của dải. Dải này chỉ tính peptide chưa biến đổi hoặc có Met-ox, nên một vài đỉnh lệch dải có thể là peptide mang biến đổi khác hay ion không phải peptide. Nhưng khi gần như cả danh sách lệch dải, cách giải thích đơn giản nhất là các con số không phải khối lượng đo chính xác của peptide.

### 4.4. Thu hẹp dung sai

Đoạn code thứ hai tải trình tự từ UniProt REST, cắt in silico và đếm số đỉnh khớp ở bốn mức dung sai.

```python
import urllib.request

# Khối lượng gốc đơn đồng vị (Da); C đã cộng carbamidomethyl (+57,02146)
RES = dict(G=57.02146, A=71.03711, S=87.03203, P=97.05276, V=99.06841, T=101.04768,
           C=160.03065, L=113.08406, I=113.08406, N=114.04293, D=115.02694, Q=128.05858,
           K=128.09496, E=129.04259, M=131.04049, H=137.05891, F=147.06841, R=156.10111,
           Y=163.06333, W=186.07931)
H2O, PROTON, OX = 18.010565, 1.007276, 15.994915
PEAKS = [1064.9, 1074.8, 1111.9, 1325.1, 1341.1, 1412.1, 1427.1, 1852.4, 1900.4, 2385.4]

def fasta(acc):
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url) as r:
        return "".join(r.read().decode().splitlines()[1:])

def tryptic_mh(seq, missed=1):
    """MH+ của peptide tryptic (cắt sau K/R, không cắt trước P), Met-ox biến đổi."""
    cut = [0] + [i + 1 for i in range(len(seq) - 1)
                 if seq[i] in "KR" and seq[i + 1] != "P"] + [len(seq)]
    out = []
    for i in range(len(cut) - 1):
        for j in range(i + 1, min(i + 2 + missed, len(cut))):
            pep = seq[cut[i]:cut[j]]
            base = sum(RES[a] for a in pep) + H2O + PROTON
            out += [base + k * OX for k in range(pep.count("M") + 1)]
    return out

def n_matched(masses, peaks, tol, unit="Da"):
    n = 0
    for p in peaks:
        t = tol if unit == "Da" else p * tol * 1e-6
        n += any(abs(p - m) <= t for m in masses)
    return n

mh = tryptic_mh(fasta("Q8AWA7"))  # K1C11_LAMFL
for tol, unit in [(1.2, "Da"), (0.5, "Da"), (100, "ppm"), (50, "ppm")]:
    print(f"±{tol} {unit}: {n_matched(mh, PEAKS, tol, unit)}/10 đỉnh khớp")
```

K1C11_LAMFL khớp 10/10 đỉnh ở ±1,2 Da, 6/10 ở ±0,5 Da, 0/10 ở 100 ppm và 0/10 ở 50 ppm (Hình 3, trái). Ở dung sai phù hợp với một máy MALDI-TOF có hiệu chuẩn nội chuẩn, hit này biến mất hoàn toàn.

### 4.5. Cơ sở dữ liệu thật và cơ sở dữ liệu đảo

Phép kiểm tra tiếp theo đếm số đỉnh khớp của mười giá trị trên 20.429 protein người và trên bản đảo ngược trình tự của chúng. Ở ±1,2 Da, hai phân bố gần trùng nhau: CSDL thật có 1 protein khớp 10 đỉnh, 5 protein khớp 9 và 12 protein khớp 8; CSDL đảo có 1, 3 và 8 (Hình 3, phải). Protein khớp 10/10 ở cả hai là titin, protein dài nhất proteome người với 34.350 gốc. Protein càng dài càng nhiều peptide lý thuyết, nên đếm khớp thô luôn ưu tiên protein khổng lồ; score dựa trên xác suất phải tính tới khả năng khớp ngẫu nhiên đó. Ở 100 ppm, không protein người nào khớp quá 1 đỉnh, bản đảo tối đa 2.

![Trái: số đỉnh khớp của K1C11_LAMFL theo dung sai](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-3-e2c5dec1.webp)
*Hình 3. Trái: số đỉnh khớp của K1C11_LAMFL theo dung sai. Phải: số protein người khớp 6–10 đỉnh ở ±1,2 Da, CSDL thật và CSDL đảo.*

### 4.6. Phân bố ngẫu nhiên

Nếu mười con số chỉ là ngẫu nhiên thì chúng khớp được bao nhiêu? Script tạo bộ khối lượng giả bằng cách cộng vào mỗi giá trị thật một lượng lấy theo phân bố đều trong khoảng ±30 Da. Lượng cộng là số thực, nên phần lẻ cũng bị xáo trộn; dải khối lượng giữ nguyên nhưng liên hệ với trình tự bị xoá. Với riêng K1C11_LAMFL ở ±1,2 Da, 10.000 bộ giả khớp trung bình 2,1 đỉnh, chỉ 1 bộ đạt 8, không bộ nào đạt 9 hay 10. Trên cả proteome người, 988/1.000 bộ giả có ít nhất một protein khớp 10/10 ở ±1,2 Da; ở 100 ppm, chỉ 7/1.000 bộ có protein khớp từ 8 đỉnh trở lên (Hình 4).

![Trái: số đỉnh khớp với K1C11_LAMFL của 10.000 bộ khối lượng ngẫu nhiên ở ±1,2 Da](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-4-b3a173aa.webp)
*Hình 4. Trái: số đỉnh khớp với K1C11_LAMFL của 10.000 bộ khối lượng ngẫu nhiên ở ±1,2 Da. Phải: số đỉnh khớp của protein đứng đầu proteome người với 1.000 bộ ngẫu nhiên, ở ±1,2 Da và 100 ppm.*

Hai nửa của Hình 4 nói hai điều khác nhau. Nửa trái: với một protein cỡ 482 gốc, khớp 10/10 do ngẫu nhiên gần như không xảy ra, đúng như Expect 0,0089 gợi ý. Nửa phải: số đỉnh khớp thô ở ±1,2 Da gần như không mang thông tin khi đem so với cả một proteome.

## 5. Thảo luận

### 5.1. Score 78 trả lời câu hỏi nào

Mục 4.6 xác nhận điều Mascot nói: mười giá trị này không rơi ngẫu nhiên quanh peptide của K1C11_LAMFL. Nhưng "không ngẫu nhiên" khác với "protein này có trong mẫu". Các phép kiểm tra 4.1–4.3 cho thấy danh sách đỉnh không có độ chính xác của một phép đo peptide đã hiệu chuẩn: sai số vài trăm ppm, đổi dấu, cặp Ox lệch 1 Da, phần lẻ khối lượng nằm ngoài dải của peptide thật. Một danh sách như vậy có thể sinh ra từ nhiều quá trình (làm tròn, chép lại bằng tay, hoặc tạo từ trình tự rồi thêm nhiễu), và chỉ từ mười con số thì không biết được quá trình nào. Khi đầu vào không đạt độ chính xác mà mô hình giả định, ý nghĩa thống kê tính trên nó không chuyển thành kết luận sinh học.

### 5.2. Dung sai là biến quyết định

Trang trợ giúp của Mascot cho một ví dụ cụ thể. Cùng một bộ dữ liệu, nới dung sai lên ±1,0 Da làm score của hit đúng tụt xuống ngay dưới ngưỡng, và ở ±2,0 Da hit đúng không còn đứng đầu (Matrix Science, n.d.-a).

Các mặc định dung sai rộng có lý do lịch sử. MOWSE năm 1993 được thiết kế để chịu sai số vài Dalton, nhờ vậy dùng được máy TOF rẻ tiền (Pappin et al., 1993); Yates et al. (1993) dùng dung sai 1 amu. Sáu năm sau, Clauser et al. (1999) đã cho thấy giá trị của độ chính xác ±10 ppm. Matrix Science (n.d.-b) khuyên ước lượng sai số từ các đỉnh chuẩn đã biết rồi cộng một biên an toàn. Khi phổ có hai đỉnh trypsin 842,509 và 2211,104, đó chính là các đỉnh chuẩn để ước lượng. Nhập ±1,2 Da là bỏ đi thông tin mà phép hiệu chuẩn tạo ra.

### 5.3. Oxidation (M) và số bằng chứng độc lập

Năm trong mười lần khớp cần Ox. Met dễ bị oxy hoá in vitro trong khi chuẩn bị và phân tích mẫu (Bettinger et al., 2020), nên đặt Ox là biến đổi tự do là lựa chọn thông thường. Cái giá là mỗi peptide chứa Met có thêm khối lượng lý thuyết, tức thêm cửa sổ ±1,2 Da cho đỉnh rơi vào.

Mười khớp cũng không phải mười bằng chứng độc lập. Hai cặp đỉnh (1325,1/1341,1 và 1412,1/1427,1) dùng chung một peptide. LEAEIATYR (388–396) nằm trọn trong MKLEAEIATYR (386–396). Gộp lại, mười đỉnh trỏ tới tám peptide khác nhau ở năm vùng của trình tự. Khi đọc kết quả PMF, bạn nên đếm số peptide độc lập, không chỉ cột "Matches".

### 5.4. Keratin: chất nhiễm hay protein nội sinh

Phần lớn chất nhiễm sinh ra ngay trong phòng thí nghiệm, từ người thao tác (keratin của da, tóc) hay từ thuốc thử như trypsin; Hodge et al. (2013) xây dựng danh sách loại trừ để giảm các chất này trong HPLC-MS/MS. Cơ sở dữ liệu cRAP gom khoảng 115 protein nhiễm thường gặp, chia năm nhóm; nhóm "bụi và tiếp xúc" gồm keratin da và tóc người, keratin len cừu và protein găng latex (The Global Proteome Machine, n.d.). Không phải keratin nào cũng là chất nhiễm: Lyngholm et al. (2011) đề xuất phân biệt cytokeratin nội sinh với cytokeratin nhiễm trong một nghiên cứu spot 2D dựa trên tần suất xuất hiện. Nawrot et al. (2013) cho thấy peptide keratin bị chú thích nhầm có thể dẫn tới diễn giải sai.

Lập luận chất nhiễm có một hệ quả kiểm tra được: keratin nhiễm từ người thao tác phải là keratin người. Script đếm khớp cho các keratin da người hay gặp. Ở ±1,2 Da, K1, K10, K9 và K2e của người chỉ khớp 2–3/10 đỉnh; ở 100 ppm, 0/10. Trong tám peptide khác nhau của K1C11_LAMFL, chỉ LEAEIATYR có mặt nguyên vẹn trong một protein người (K1C18). Mười đỉnh này không giống dấu vân tay của keratin người, và một keratin của cá mút đá sông thì khó có mặt trong một phòng thí nghiệm không làm việc với loài này.

### 5.5. Coverage 20 % không phải vấn đề

Coverage 20 % với score cao thường bị coi là mâu thuẫn, nhưng mười peptide trên protein 482 gốc thì phủ khoảng một phần năm trình tự là bình thường. Cắt hoàn toàn, K1C11_LAMFL cho 54 peptide tryptic nhưng chỉ 32 peptide có MH⁺ trong dải 800–3.000. Đoạn 406–466 giàu glycine và serine không có điểm cắt nào, nên cho một peptide 61 gốc với MH⁺ khoảng 4.985, nằm ngoài dải thường đo của PMF. Matrix Science (n.d.-b) coi độ phủ trình tự là một tiêu chí quan trọng, nhưng trong ca này điều đáng nghi không phải coverage thấp mà là tỷ lệ khớp 10/10 ở một dung sai rộng như vậy.

### 5.6. Từ PMF sang MS/MS và target-decoy

PMF bằng MALDI-MS, cùng với giải trình tự bằng MS/MS, là các phương pháp chính để nhận dạng protein sau gel 2D (Thiede et al., 2005). PMF giả định spot chứa một protein; khi spot chứa hỗn hợp, đỉnh của nhiều protein trộn vào nhau và việc khớp trở nên kém tin cậy. MS/MS phân mảnh từng ion mẹ, cho chuỗi ion b và y phản ánh trình tự (Steen & Mann, 2004), nên mỗi phổ là bằng chứng về một peptide cụ thể.

Target-decoy là cách đơn giản và hiệu quả để ước lượng tỷ lệ dương tính giả (Elias & Gygi, 2007), nhưng nó phát huy trên tập lớn kết quả, chẳng hạn hàng nghìn phổ MS/MS trong một lần chạy. Với một lượt PMF có một hit, decoy 49 so với 78 chỉ là kiểm tra thô: nó loại trừ khả năng mọi thứ là nhiễu, không chứng minh hit đúng. Xem thêm [sắc ký lỏng hai chiều ghép MALDI-TOF/TOF](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/) và một quy trình nano-LC-MS/MS có bước loại keratin trong [tiểu luận hệ protein exosome ung thư gan](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 6. Bối cảnh ngắn: PMF từ năm 1993

PMF chỉ thành hiện thực khi có cách ion hoá "mềm" cho phân tử sinh học lớn: MALDI (Karas & Hillenkamp, 1988) và ESI (Fenn et al., 1989). Năm 1993, ít nhất năm nhóm công bố độc lập ý tưởng tra cơ sở dữ liệu bằng khối lượng peptide: Pappin et al. (1993) với MOWSE, Henzel et al. (1993) với protein từ gel hai chiều, Mann et al. (1993), James et al. (1993) với "mass profile fingerprinting", và Yates et al. (1993) với "peptide mass maps". Năm 1999, Mascot đưa score dựa trên xác suất và một quy tắc đơn giản để quyết định kết quả có ý nghĩa hay không (Perkins et al., 1999). Proteomics ngày nay chủ yếu dựa trên LC-MS/MS (Aebersold & Mann, 2003), nhưng PMF vẫn có mặt trong phòng thí nghiệm giảng dạy và với spot gel 2D. Tổng quan về chuỗi proteomics có ở [proteomics và cấu trúc protein](/blog/proteomics-va-cau-truc-protein/).

## 7. Checklist, giới hạn và kết luận

Khi đọc một kết quả PMF, bạn có thể đi qua bảy điểm sau trước khi viết "protein X được nhận dạng":

1. **Sai số thật so với dung sai đã nhập.** Tính Δ (ppm) của các peptide khớp và so với sai số của đỉnh chuẩn.
2. **Loài của hit.** Hit phải hợp với nguồn mẫu; nếu không, lọc taxonomy và tra lại.
3. **Số peptide độc lập.** Gộp các cặp có và không có biến đổi, gộp peptide lồng nhau.
4. **Chất nhiễm.** Đối chiếu với cRAP; keratin, trypsin, BSA cần được xem xét trước khi diễn giải.
5. **Decoy.** Ghi hit decoy cao nhất; hiểu rằng với một hit, đây chỉ là kiểm tra thô.
6. **Phiên bản cơ sở dữ liệu.** Ghi tên, phiên bản và số trình tự, vì ngưỡng phụ thuộc N.
7. **Ghi đủ tham số để tái lập.** Enzyme, biến đổi, dung sai, loại khối lượng, ngày tra, phiên bản phần mềm.

Áp vào ca trong bài, điểm 1, 2 và 3 đều không đạt.

Các phép kiểm tra trên có giới hạn. Không có phổ thô, cường độ hay danh sách đỉnh đầy đủ, và không biết mẫu ứng với spot nào. Script tái phân tích chỉ đếm số đỉnh khớp, không tính score Mowse; ma trận dung sai, taxonomy và biến đổi chưa được chạy lại trên Mascot hay ProteinProspector MS-Fit. Các con số ở mục 4.3–4.6 là phép tính trên proteome người, không phải trên toàn SwissProt.

Score 78 cho biết mười con số không rơi ngẫu nhiên quanh peptide của K1C11_LAMFL; nó không cho biết mẫu chứa keratin cá mút đá. Muốn có một nhận dạng, cần một danh sách đỉnh đo chính xác tới vài chục ppm với hai đỉnh trypsin làm nội chuẩn, dung sai nhập tương ứng (khoảng 50 ppm), taxonomy theo nguồn mẫu, và ít nhất một phổ MS/MS xác nhận trình tự.

## Câu hỏi thường gặp

**Score Mascot bao nhiêu là có ý nghĩa?** Không có con số cố định. Ngưỡng là $-10\log_{10}(0{,}05/N)$ nên phụ thuộc số trình tự được tra: khoảng 70 với SwissProt đầy đủ, thấp hơn khi lọc theo một loài. Mascot in ngưỡng ngay trên trang kết quả.

**Vì sao keratin hay xuất hiện trong kết quả proteomics?** Keratin từ da và tóc người thao tác là chất nhiễm phổ biến (Hodge et al., 2013). Hit keratin người cần được kiểm tra như chất nhiễm; hit keratin của loài không liên quan đến mẫu là dấu hiệu tham số tìm kiếm hoặc dữ liệu đầu vào có vấn đề.

## Tài liệu tham khảo

Aebersold, R., & Mann, M. (2003). Mass spectrometry-based proteomics. *Nature, 422*(6928), 198–207. https://doi.org/10.1038/nature01511

Bettinger, J. Q., Welle, K. A., Hryhorenko, J. R., & Ghaemmaghami, S. (2020). Quantitative analysis of in vivo methionine oxidation of the human proteome. *Journal of Proteome Research, 19*(2), 624–633. https://doi.org/10.1021/acs.jproteome.9b00505

Clauser, K. R., Baker, P., & Burlingame, A. L. (1999). Role of accurate mass measurement (±10 ppm) in protein identification strategies employing MS or MS/MS and database searching. *Analytical Chemistry, 71*(14), 2871–2882. https://doi.org/10.1021/ac9810516

DeLaney, K., Phetsanthad, A., & Li, L. (2022). Advances in high-resolution MALDI mass spectrometry for neurobiology. *Mass Spectrometry Reviews, 41*(2), 194–214. https://doi.org/10.1002/mas.21661

Elias, J. E., & Gygi, S. P. (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. *Nature Methods, 4*(3), 207–214. https://doi.org/10.1038/nmeth1019

Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). Electrospray ionization for mass spectrometry of large biomolecules. *Science, 246*(4926), 64–71. https://doi.org/10.1126/science.2675315

Henzel, W. J., Billeci, T. M., Stults, J. T., Wong, S. C., Grimley, C., & Watanabe, C. (1993). Identifying proteins from two-dimensional gels by molecular mass searching of peptide fragments in protein sequence databases. *Proceedings of the National Academy of Sciences, 90*(11), 5011–5015. https://doi.org/10.1073/pnas.90.11.5011

Hodge, K., ten Have, S., Hutton, L., & Lamond, A. I. (2013). Cleaning up the masses: Exclusion lists to reduce contamination with HPLC-MS/MS. *Journal of Proteomics, 88*, 92–103. https://doi.org/10.1016/j.jprot.2013.02.023

James, P., Quadroni, M., Carafoli, E., & Gonnet, G. (1993). Protein identification by mass profile fingerprinting. *Biochemical and Biophysical Research Communications, 195*(1), 58–64. https://doi.org/10.1006/bbrc.1993.2009

Karas, M., & Hillenkamp, F. (1988). Laser desorption ionization of proteins with molecular masses exceeding 10,000 daltons. *Analytical Chemistry, 60*(20), 2299–2301. https://doi.org/10.1021/ac00171a028

Lyngholm, M., Vorum, H., Nielsen, K., Ehlers, N., & Honoré, B. (2011). Attempting to distinguish between endogenous and contaminating cytokeratins in a corneal proteomic study. *BMC Ophthalmology, 11*, 3. https://doi.org/10.1186/1471-2415-11-3

Mann, M., Højrup, P., & Roepstorff, P. (1993). Use of mass spectrometric molecular weight information to identify proteins in sequence databases. *Biological Mass Spectrometry, 22*(6), 338–345. https://doi.org/10.1002/bms.1200220605

Matrix Science. (n.d.-a). *Mascot help: Scoring*. Truy cập ngày 26/12/2026, từ https://www.matrixscience.com/help/scoring_help.html

Matrix Science. (n.d.-b). *Mascot help: Peptide mass fingerprint*. Truy cập ngày 26/12/2026, từ https://www.matrixscience.com/help/pmf_help.html

Nawrot, R., Barylski, J., & Schulze, W. X. (2013). Incorrectly annotated keratin derived peptide sequences lead to misleading MS/MS data interpretation. *Journal of Proteomics, 91*, 270–273. https://doi.org/10.1016/j.jprot.2013.07.009

Pappin, D. J., Hojrup, P., & Bleasby, A. J. (1993). Rapid identification of proteins by peptide-mass fingerprinting. *Current Biology, 3*(6), 327–332. https://doi.org/10.1016/0960-9822(93)90195-T

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Steen, H., & Mann, M. (2004). The ABC's (and XYZ's) of peptide sequencing. *Nature Reviews Molecular Cell Biology, 5*(9), 699–711. https://doi.org/10.1038/nrm1468

The Global Proteome Machine. (n.d.). *cRAP: common Repository of Adventitious Proteins*. Truy cập ngày 26/12/2026, từ https://www.thegpm.org/crap/

Thiede, B., Höhenwarter, W., Krah, A., Mattow, J., Schmid, M., Schmidt, F., & Jungblut, P. R. (2005). Peptide mass fingerprinting. *Methods, 35*(3), 237–247. https://doi.org/10.1016/j.ymeth.2004.08.015

UniProt Consortium. (2026). *UniProtKB release 2026_04: Q8AWA7 (K1C11_LAMFL), P00761 (TRYP_PIG) và proteome người đã duyệt (20.429 trình tự)*. Truy cập ngày 26/12/2026, từ https://rest.uniprot.org/uniprotkb/Q8AWA7.fasta

Yates, J. R., Speicher, S., Griffin, P. R., & Hunkapiller, T. (1993). Peptide mass maps: A highly informative approach to protein identification. *Analytical Biochemistry, 214*(2), 397–408. https://doi.org/10.1006/abio.1993.1514
