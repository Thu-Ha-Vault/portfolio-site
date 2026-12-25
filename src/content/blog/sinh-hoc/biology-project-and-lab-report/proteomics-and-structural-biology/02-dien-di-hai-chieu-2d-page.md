---
title: >-
  Điện di hai chiều 2D-PAGE: nguyên lý IEF, quy trình IPG và đọc bản đồ huyết
  tương
type: article
tags:
  - article
  - biology
  - proteomics
  - electrophoresis
  - plasma-proteome
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Điện di hai chiều
  (2D-PAGE).md
url: /blog/dien-di-hai-chieu-2d-page/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
translationUrl: /en/blog/dien-di-hai-chieu-2d-page/
translationTitle: '2D-PAGE: IEF Principles, the IPG Workflow, and Reading a Human Plasma Map'
description: >-
  Điện di hai chiều 2D-PAGE: nguyên lý IEF–SDS-PAGE, vai trò urea, CHAPS, DTT,
  iodoacetamide và cách đọc bản đồ protein huyết tương.
isIndex: false
---
Điện di hai chiều (2D-PAGE, two-dimensional polyacrylamide gel electrophoresis) tách protein nguyên vẹn theo hai tính chất độc lập: điểm đẳng điện (pI) ở chiều thứ nhất bằng tập trung đẳng điện (IEF) và khối lượng phân tử (Mr) ở chiều thứ hai bằng SDS-PAGE. Với thanh gel có gradient pH cố định (IPG), một gel cỡ lớn tách được hơn 5.000 protein, thường quy khoảng 2.000, và phát hiện dưới 1 ng protein mỗi spot (Görg et al., 2004). Nếu bạn là sinh viên hoặc mới vào lab proteomics, đọc xong bạn sẽ biết vì sao từng hoá chất có mặt trong quy trình IPG và tự đọc được bản đồ huyết tương người PLASMA_HUMAN của cơ sở dữ liệu SWISS-2DPAGE qua 28 protein quen thuộc. Có một điều về huyết tương nên nhớ ngay từ đầu. Nồng độ protein trong huyết tương trải hơn 10 bậc độ lớn (Anderson & Anderson, 2002), nên gel 2D của huyết tương chưa xử lý chủ yếu cho thấy các protein nhiều nhất.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Chiều 1 (IEF) tách theo pI; chiều 2 (SDS-PAGE) tách theo Mr; mỗi spot có toạ độ (pI, Mr).
- IPG gắn nhóm đệm vào gel nên gradient pH không trôi (Bjellqvist et al., 1982).
- Urea, thiourea, CHAPS, DTT giữ protein tan và khử; cân bằng DTT trước, iodoacetamide sau.
- Trên bản đồ PLASMA_HUMAN, 23/28 protein huyết tương quen thuộc có spot; một protein có thể chiếm hàng chục spot.
- Nhóm protein này chỉ trải khoảng 3,3 bậc độ lớn nồng độ: phần đỉnh của proteome huyết tương.

</div>

## 1. 2D-PAGE là gì: nguyên lý hai chiều

Ý tưởng của 2D-PAGE là dùng hai tính chất gần như không liên quan. Hai protein cùng khối lượng hiếm khi có cùng pI. Khi tách lần lượt theo từng tính chất trên hai trục vuông góc, một vạch đậm trên gel một chiều tách ra thành hàng trăm spot rời nhau.

### 1.1. Điện tích protein và điểm đẳng điện

Điện tích tổng của một protein là tổng điện tích của các nhóm ion hoá: nhóm amin đầu N, nhóm carboxyl đầu C, chuỗi bên của Asp, Glu, Cys, Tyr (mang điện âm khi mất proton) và của Lys, Arg, His (mang điện dương khi nhận proton). Mỗi nhóm có một pKa, nên điện tích tổng thay đổi theo pH. Điểm đẳng điện (isoelectric point, pI) là pH tại đó điện tích tổng bằng 0.

Với amino acid tự do, pI là trung bình của hai pKa nằm hai bên dạng lưỡng cực trung hoà. Glycine lấy trung bình pKa của nhóm carboxyl và nhóm amin; aspartic acid lấy trung bình pKa của nhóm carboxyl α và nhóm carboxyl chuỗi bên; lysine lấy trung bình pKa của nhóm amin α và nhóm amin chuỗi bên (Hofmann & Clokie, 2018). Protein có hàng chục đến hàng trăm nhóm ion hoá, nên phải cộng điện tích của mọi nhóm theo phương trình Henderson–Hasselbalch rồi tìm pH làm tổng bằng 0. Bjellqvist et al. (1993) xây dựng bộ pKa từ vị trí tập trung thực tế của polypeptide trên IPG trong urea và cho thấy vị trí này dự đoán được từ trình tự. Công cụ ExPASy Compute pI/Mw dùng bộ pKa đó, đo trên IPG trong khoảng pH 4,5–7,3 với urea 9,2–9,8 M (SIB Swiss Institute of Bioinformatics, n.d.).

Đoạn code dưới đây làm đúng phép tính ấy cho chuỗi trưởng thành của retinol-binding protein 4 (RBP4, UniProt P02753).

```python
# Bộ pKa theo Bjellqvist et al. (1993), bộ mà ExPASy Compute pI/Mw dùng
PK_POS = {"K": 10.0, "R": 12.0, "H": 5.98}
PK_NEG = {"D": 4.05, "E": 4.45, "C": 9.0, "Y": 10.0}
PK_NTERM = {"A": 7.59, "M": 7.0, "S": 6.93, "P": 8.36, "T": 6.82, "V": 7.44, "E": 7.7}
PK_CTERM = {"D": 4.55, "E": 4.75}

def net_charge(seq, pH):
    """Điện tích tổng của chuỗi polypeptide tại một pH."""
    z = 1 / (1 + 10 ** (pH - PK_NTERM.get(seq[0], 7.5)))      # đầu N
    z -= 1 / (1 + 10 ** (PK_CTERM.get(seq[-1], 3.55) - pH))   # đầu C
    z += sum(seq.count(k) / (1 + 10 ** (pH - pk)) for k, pk in PK_POS.items())
    z -= sum(seq.count(k) / (1 + 10 ** (pk - pH)) for k, pk in PK_NEG.items())
    return z

def isoelectric_point(seq, lo=0.0, hi=14.0, tol=1e-4):
    """Tìm pH làm điện tích tổng bằng 0 bằng phương pháp chia đôi."""
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if net_charge(seq, mid) > 0:
            lo = mid          # còn dương: pI nằm ở pH cao hơn
        else:
            hi = mid
    return round((lo + hi) / 2, 2)

# RBP4 trưởng thành (UniProt P02753, amino acid 19–201)
rbp4 = ("ERDCRVSSFRVKENFDKARFSGTWYAMAKKDPEGLFLQDNIVAEFSVDETGQMSATAKGRV"
        "RLLNNWDVCADMVGTFTDTEDPAKFKMKYWGVASFLQKGNDDHWIVDTDYDTYAVQYSCRL"
        "LNLDGTCADSYSFVFSRDPNGLPPEAQKIVRQRQEELCLARQYRLIVHNGYCDGRSERNLL")
for pH in (4.0, 7.4):
    print(f"pH {pH}: điện tích {net_charge(rbp4, pH):+.2f}")
print("pI =", isoelectric_point(rbp4))
# pH 4.0: điện tích +15.14
# pH 7.4: điện tích -4.43
# pI = 5.27
```

Kết quả trùng với hàm `isoelectric_point` của Biopython, thư viện dùng cùng bộ pKa; với các trình tự UniProt của protein ở mục 3, hai cách tính chênh nhau tối đa 0,005 đơn vị pH. Ở pH 4,0, RBP4 mang khoảng +15 điện tích và đi về cực âm. Ở pH 7,4, nó mang khoảng −4 và đi về cực dương. Tại pH 5,27, điện trường không còn kéo nó đi.

Đó là cơ sở của IEF. Dưới pI, protein đi về cực âm; trên pI, đi về cực dương; càng gần pI càng chậm và tại pI thì dừng. Nếu khuếch tán lệch khỏi pI, protein lại tích điện và bị kéo về. Vì vậy IEF vừa tách vừa gom protein thành dải hẹp. Thí nghiệm xác định pI casein bằng độ đục ở [bài về tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/) dựa trên cùng nguyên lý: tại pI, protein ít tan nhất.

### 1.2. Chiều 1: IEF bằng carrier ampholyte và bằng IPG

O'Farrell (1975) ghép IEF trong urea, chất tẩy và DTT với SDS-PAGE để tạo phương pháp 2-DE độ phân giải cao. Gradient pH khi đó do carrier ampholyte tạo ra: hỗn hợp nhiều phân tử lưỡng tính có pI khác nhau, tự xếp theo thứ tự pI khi có điện trường. Gradient này không bền. Khi chạy lâu, nó trôi về phía cực âm (cathodic drift) và dẹt ở giữa, nên vị trí spot phụ thuộc thời gian chạy; các lô ampholyte khác nhau cũng cho gradient khác nhau (Görg et al., 2007).

IPG (immobilized pH gradient) giải quyết điểm yếu này bằng cách gắn các nhóm đệm cộng hoá trị vào chính mạng polyacrylamide (Bjellqvist et al., 1982). Gradient được tạo bởi dưới 10 hoá chất xác định (Immobiline), đồng trùng hợp với acrylamide (Görg et al., 2007). Bjellqvist et al. (1982) nêu các ưu điểm: hết hẳn hiện tượng trôi về cực âm, độ phân giải và khả năng nạp cao hơn, độ dẫn và khả năng đệm đồng đều. Theo Görg et al. (2004), 2-DE với IPG đã vượt qua giới hạn của 2-DE carrier ampholyte về độ lặp lại, thao tác, độ phân giải và khả năng tách protein rất acid hoặc rất kiềm; IPG làm được trong khoảng pH 2,5–12.

Hai chi tiết hay bị nhầm. Thứ nhất, trong hệ IPG, carrier ampholyte vẫn có mặt trong dung dịch trương gel ở nồng độ thấp, nhưng gradient pH không do chúng tạo ra; chúng giúp protein tan và bắt cyanate (mục 2). Thứ hai, gel IEF có nồng độ polyacrylamide thấp, lỗ lớn, để protein di chuyển theo điện tích mà không bị sàng lọc theo kích thước.

### 1.3. Chiều 2: SDS-PAGE

Sau IEF, thanh IPG được đặt ngang trên một gel SDS-PAGE. Reynolds và Tanford (1970) cho thấy nhiều protein khác nhau gắn cùng một lượng sodium dodecyl sulfate trên mỗi gam protein. Khi chuỗi đã duỗi và khử, lớp SDS áp đảo điện tích riêng của protein, nên tỉ lệ điện tích trên khối lượng gần như nhau và protein tách theo kích thước khi đi qua lưới gel. Hệ đệm không liên tục dùng phổ biến cho SDS-PAGE bắt nguồn từ Laemmli (1970).

Mỗi spot trên gel 2D vì vậy có toạ độ (pI, Mr). Cả hai toạ độ đều là giá trị biểu kiến: glycoprotein, protein có nhiều điện tích hoặc có biến đổi sau dịch mã thường lệch khỏi giá trị tính từ trình tự. Mục 3 đo mức lệch này trên dữ liệu thật.

## 2. Quy trình IPG từng bước và lý do của từng thành phần

```mermaid
flowchart TB
    A[Huyết tương] --> B[Tủa protein, loại muối và lipid]
    B --> C[Định lượng protein]
    C --> D[Trương thanh IPG kèm mẫu]
    D --> E[IEF ở 20 °C: tách theo pI]
    E --> F[Cân bằng I: SDS, urea, glycerol, DTT]
    F --> G[Cân bằng II: iodoacetamide]
    G --> H[SDS-PAGE: tách theo Mr]
    H --> I[Nhuộm, chụp ảnh gel]
    I --> J[Phân tích ảnh, cắt spot, khối phổ]
```

Bảng 1 ghép mỗi bước với thành phần tham chiếu theo sách hướng dẫn của nhóm Görg và vai trò hoá lý của nó. Bộ kit thương mại có thể dùng nồng độ khác, nhưng vai trò của từng thành phần không đổi.

**Bảng 1.** Thành phần tham chiếu và vai trò trong 2-DE với IPG

| Bước | Thành phần tham chiếu | Vai trò | Nguồn |
|---|---|---|---|
| Chuẩn bị mẫu | Tủa TCA/acetone | Loại muối, lipid; bất hoạt protease | Görg et al. (2007) |
| Định lượng | Bradford | Biết lượng protein nạp | Bradford (1976) |
| Đệm hoà tan mẫu | Urea 7 M + thiourea 2 M | Chaotrope: duỗi protein, tăng độ tan | Görg et al. (2007); Rabilloud (1998) |
|  | CHAPS 4 % | Chất tẩy lưỡng tính, không thêm điện tích | Hjelmeland (1980); Görg et al. (2007) |
|  | DTT 1 % (khoảng 65 mM) | Khử cầu disulfide | Görg et al. (2007) |
|  | Carrier ampholyte 2 % | Tăng độ tan; bắt cyanate từ urea | Görg et al. (2007) |
| IEF | 20 °C; lúc đầu ≤ 50 µA/thanh và 150 V | Giữ vị trí spot ổn định; tránh nóng do muối | Görg et al. (2007) |
| Cân bằng I | Tris-HCl 50 mM pH 8,8; SDS 2 %; urea 6 M; glycerol 30 %; DTT 1 %; 10–15 phút | SDS bao protein; urea, glycerol giảm điện thẩm thấu; DTT giữ khử | Görg et al. (2007) |
| Cân bằng II | Như trên, iodoacetamide 4 % thay DTT; 10–15 phút | Alkyl hoá DTT dư và nhóm –SH | Görg et al. (1987, 2007) |
| SDS-PAGE | Thanh đặt trên gel, có thể gắn bằng agarose | Tách theo Mr | Görg et al. (2007) |
| Nhuộm | Coomassie, bạc, huỳnh quang | Hiện spot | Görg et al. (2007) |

**Chuẩn bị mẫu.** Muối làm tăng độ dẫn của thanh IPG, kéo dòng điện lên cao, sinh nhiệt và làm méo gradient. Lipid tương tác với protein và tiêu thụ chất tẩy. Tủa protein bằng TCA/acetone giúp loại các chất này và bất hoạt protease, nhưng có thể làm mất một phần protein, vì có protein tan trong dung môi hữu cơ hoặc không tan lại sau khi tủa (Görg et al., 2007). Lượng protein sau đó được định lượng, thường bằng phương pháp Bradford (1976), để các gel cần so sánh nhận cùng một lượng protein.

**Đệm hoà tan và trương gel.** Urea phá liên kết hydro, làm protein duỗi mà không cần chất tẩy ion. Thiourea hoà tan protein kỵ nước tốt hơn; tổ hợp thiourea 2 M và urea 7 M là công thức chuẩn cho mẫu khó tan (Rabilloud, 1998; Görg et al., 2007). Chất tẩy phải là loại không ion hoặc lưỡng tính, như CHAPS, một dẫn xuất lưỡng tính của cholic acid (Hjelmeland, 1980), vì chất tẩy ion sẽ gắn điện tích lên protein và phá IEF. DTT khử cầu disulfide để các chuỗi tách rời. Thanh IPG khô được trương lại trong dung dịch này. Mẫu có thể nạp ngay khi trương (in-gel rehydration), cách phù hợp khi cần nạp nhiều protein, hoặc nạp bằng cốc trên bề mặt thanh đã trương (Görg et al., 2007).

**IEF.** Lúc đầu, dòng được giới hạn khoảng 50 µA mỗi thanh và 150 V để tránh nhiệt Joule, vì muối còn nhiều. Khi ion muối đi về điện cực, độ dẫn giảm và điện thế được tăng dần đến hàng nghìn volt. Các miếng giấy dưới điện cực là nơi muối tụ lại và có thể thay giữa chừng để khử muối ngay trong gel. Nhiệt độ được giữ ở 20 °C vì vị trí spot trên trục pH thay đổi theo nhiệt độ (Görg et al., 2007).

**Carbamyl hoá.** Urea trong dung dịch cân bằng với ammonium cyanate. Cyanate gắn vào nhóm amin của lysine và đầu N, làm mất một điện tích dương, nên protein bị lệch pI và cho spot giả. Vì vậy dung dịch có urea không được làm nóng quá 37 °C, và carrier ampholyte được thêm vào để bắt cyanate (Görg et al., 2007). McCarthy et al. (2003) thấy carbamyl hoá không xảy ra trong lúc điện di có urea, kể cả khi chạy lâu, nhưng có thể thành vấn đề lớn khi chuẩn bị và bảo quản mẫu không kiểm soát nhiệt độ. Ngược lại, urea kết tinh khi lạnh, nên dịch chiết có urea được ly tâm ở 15 °C chứ không ở 4 °C (Görg et al., 2007).

**Cân bằng.** Sau IEF, protein trong thanh IPG phải được bao bởi SDS trước khi sang chiều thứ hai. Protein bám vào các nhóm mang điện cố định của gel IPG chặt hơn so với gel carrier ampholyte, nên cần thời gian cân bằng 10–15 phút và urea, glycerol để giảm điện thẩm thấu, giúp protein chuyển sang gel SDS (Görg et al., 2007). Bước I chứa DTT để giữ protein ở trạng thái khử. Bước II thay DTT bằng iodoacetamide. Iodoacetamide alkyl hoá DTT còn dư; nếu không, DTT sẽ đi qua gel SDS và tạo vệt điểm (point streaking) thấy rõ khi nhuộm bạc (Görg et al., 1987). Iodoacetamide cũng alkyl hoá nhóm –SH của cysteine, chặn cầu disulfide tái tạo, và làm bước thuỷ phân trong gel cho khối phổ đơn giản hơn (Görg et al., 2007). Thứ tự không đảo được: alkyl hoá trước khi khử thì cysteine vẫn nằm trong cầu disulfide.

**Chọn dải pH của thanh IPG.** Dải rộng (3–10, 3–12) cho cái nhìn tổng quát; dải vừa như 4–7 hoặc dải hẹp cho độ phân giải cao hơn trên mỗi đơn vị pH (Görg et al., 2007). Một phép tính đơn giản cho gradient tuyến tính: trên thanh 7 cm, dải 3–10 dành khoảng 1 cm cho mỗi đơn vị pH, dải 4–7 dành khoảng 2,3 cm. Trên bản đồ PLASMA_HUMAN ở mục 3, 88,2 % trong 634 spot nằm ở pI 4–7; nếu bỏ các mục immunoglobulin, 208/211 spot của 20 protein trong Bảng 2 nằm trong khoảng này. Thanh 4–7 vì vậy đủ cho phần lớn protein huyết tương cổ điển, còn chuỗi immunoglobulin kéo dài tới pI khoảng 9 chỉ thấy đầy đủ trên dải rộng.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp</p>

- Bọt khí kẹt dưới thanh IPG khi úp thanh vào rãnh trương; thanh phải còn xê dịch được, không dính khay (Görg et al., 2007).
- Trương gel ở nhiệt độ sai: thanh được phủ dầu silicone và trương qua đêm ở khoảng 20 °C; trên 37 °C có nguy cơ carbamyl hoá, dưới 10 °C urea kết tinh (Görg et al., 2007).
- Chạy IEF quá lâu: gel IPG rỉ nước ở bề mặt do dòng điện thẩm thấu ngược, gây vệt ngang ở đầu kiềm và mất protein (Görg et al., 2007).

</div>

## 3. Đọc bản đồ huyết tương: 28 protein trên PLASMA_HUMAN

### 3.1. Dữ liệu và cách đối chiếu

SWISS-2DPAGE là cơ sở dữ liệu 2-DE của Viện Tin sinh học Thụy Sĩ. Nó gồm các bản đồ tham chiếu với spot đã được nhận diện bằng giải trình tự, khối phổ, kháng thể hoặc so khớp gel (Hoogland et al., 2004). Cơ sở dữ liệu đã ngừng cập nhật, nhưng dữ liệu vẫn tải được từ máy chủ FTP của Expasy. Ví dụ dưới đây dùng file `ch2d19_2.dat` (release 19.2, tháng 11/2011; SIB Swiss Institute of Bioinformatics, 2011). Trên bản đồ huyết tương người PLASMA_HUMAN có 69 mục và 634 spot, pI từ 4,11 đến 9,20, Mr biểu kiến từ 7,3 đến 190,6 kDa. Đây là bản đồ lịch sử, hữu ích để minh hoạ, không phải chuẩn hiện hành.

Cách đối chiếu gồm ba bước: lấy 28 protein huyết tương quen thuộc theo tên UniProt hiện hành (The UniProt Consortium, 2023); tìm spot của chúng trên PLASMA_HUMAN; tính pI và Mr lý thuyết của chuỗi trưởng thành (đã bỏ peptide tín hiệu) bằng bộ pKa của Bjellqvist et al. (1993). Mỗi mục SWISS-2DPAGE ghi spot theo dạng `SPOT <mã>=<pI>/<Mr>`; đoạn code sau đọc dạng này thành bảng.

```python
import io, re
import pandas as pd

sample = """ID   A1AT_HUMAN; STANDARD; 2DG.
2D   -!- MASTER: PLASMA_HUMAN;
2D   -!-   PI/MW: SPOT 2D-0004QH=4.91/57706;
2D   -!-   PI/MW: SPOT 2D-0004QK=4.87/57549;
2D   -!-   PI/MW: SPOT 2D-0004R9=5.00/56313;
2D   -!-   PI/MW: SPOT 2D-0004XH=4.99/48369;
ID   HPT_HUMAN; STANDARD; 2DG.
2D   -!- MASTER: PLASMA_HUMAN;
2D   -!-   PI/MW: SPOT 2D-0004ZV=4.88/44344;
2D   -!-   PI/MW: SPOT 2D-00052T=5.69/40342;
2D   -!-   PI/MW: SPOT 2D-0005G9=5.68/17069;
2D   -!-   PI/MW: SPOT 2D-0012J9=5.13/11861;
"""
rows, entry = [], None
for line in io.StringIO(sample):
    if line.startswith("ID   "):
        entry = line[5:].split(";")[0]          # tên mục, ví dụ A1AT_HUMAN
    m = re.search(r"SPOT (\S+)=([\d.]+)/(\d+);", line)
    if m:
        rows.append({"protein": entry, "spot": m[1],
                     "pI": float(m[2]), "Mr_kDa": int(m[3]) / 1000})
spots = pd.DataFrame(rows)
print(spots.groupby("protein").agg(
    so_spot=("spot", "size"),
    pI_min=("pI", "min"), pI_max=("pI", "max"),
    Mr_min=("Mr_kDa", "min"), Mr_max=("Mr_kDa", "max")).round(2))
#             so_spot  pI_min  pI_max  Mr_min  Mr_max
# protein
# A1AT_HUMAN        4    4.87    5.00   48.37   57.71
# HPT_HUMAN         4    4.88    5.69   11.86   44.34
```

Trên file thật, một mục có thể nằm trên nhiều bản đồ (gan, dịch não tuỷ, huyết tương…), nên cần lọc đúng khối `MASTER: PLASMA_HUMAN` trước khi đếm. Immunoglobulin nằm ở các mục gộp mang mã riêng, nên phải ánh xạ tay.

### 3.2. 28 protein theo nhóm chức năng

**Bảng 2.** 28 protein huyết tương xếp theo nhóm chức năng (ức chế protease, vận chuyển và gắn, bổ thể, đông máu, immunoglobulin, khác): giá trị lý thuyết và spot trên PLASMA_HUMAN

| Protein (accession) | Mr (kDa) / pI lý thuyết | Spot | pI; Mr biểu kiến (kDa) |
|---|---|---|---|
| A1AT (P01009) | 44,3 / 5,37 | 22 | 4,87–5,11; 48,4–108,9 |
| AACT (P01011) | 45,3 / 5,32 | 20 | 4,57–4,79; 56,8–65,2 |
| A2MG (P01023) | 160,8 / 5,98 | 11 | 5,33–5,62; 186,7–190,6 |
| ALBU (P02768) | 66,5 / 5,67 | 7 | 5,56–7,38; 21,0–68,3 |
| AFAM (P43652) | 66,6 / 5,58 | 0 | không có |
| TRFE (P02787) | 75,2 / 6,70 | 22 | 6,14–6,64; 75,7–87,2 |
| HEMO (P02790) | 49,3 / 6,43 | 7 | 4,48–5,59; 18,3–77,2 |
| HPT (P00738) | β 27,3 / 6,32; α 15,9 / 5,57 | 24 | 4,81–6,07; 11,9–44,5 |
| CERU (P00450) | 120,1 / 5,41 | 27 | 4,96–5,36; 123,7–161,3 |
| RET4 (P02753) | 21,1 / 5,27 | 3 | 5,06–5,24; 19,8–20,2 |
| APOA1 (P02647) | 28,1 / 5,27 | 9 | 4,79–7,27; 7,5–23,5 |
| APOA4 (P06727) | 43,4 / 5,18 | 8 | 4,87–5,16; 9,1–43,6 |
| APOH (P02749) | 36,3 / 8,37 | 0 | không có |
| CLUS (P10909) | α 25,9 / 5,66; β 24,2 / 6,27 | 17 | 4,73–5,07; 35,2–39,5 |
| CO3 (P01024) | β 71,3 / 6,82; α 113,0 / 5,55 | 6 | 4,84–6,98; 40,9–71,5 |
| CO4B (P0C0L5) | γ 33,1 / 6,37 | 2 | 6,41–6,54; 31,7–31,9 |
| CO6 (P13671) | 102,4 / 6,17 | 0 | không có |
| CO7 (P10643) | 91,1 / 6,09 | 0 | không có |
| CFAB (P00751) | 83,0 / 6,66 | 6 | 5,88–6,28; 99,2–104,3 |
| CFAH (P08603) | 137,1 / 6,12 | 0 | không có |
| CFAI (P05156) | nặng 35,3 / 6,69; nhẹ 27,6 / 6,24 | 1 | 5,03; 37,9 |
| FIBB (P02675) | 50,8 / 7,95 | 4 | 6,10–6,55; 54,8–56,2 |
| PLMN (P00747) | 88,4 / 7,08 | 7 | 6,32–6,49; 112,8–116,1 |
| Chuỗi nặng γ (mục gộp IGHG_HUMAN) | – | 80 | 6,15–9,02; 50,7–112,0 |
| Chuỗi nặng α (mục gộp IGHA_HUMAN) | – | 7 | 5,04–5,61; 62,4–62,6 |
| Chuỗi nhẹ Ig (mục gộp IGLC_HUMAN) | – | 158 | 4,94–8,81; 22,6–29,4 |
| A1BG (P04217) | 51,9 / 5,63 | 6 | 4,99–5,25; 73,4–76,0 |
| HBB (P68871) | 15,9 / 6,81 | 2 | 6,88–7,05; 10,5 |

*Ghi chú:* Mr và pI lý thuyết tính trên chuỗi trưởng thành (UniProt, truy cập 25/12/2026); protein nhiều chuỗi ghi chuỗi liên quan tới spot. Immunoglobulin trên SWISS-2DPAGE nằm ở các mục gộp (chuỗi nặng γ, chuỗi nặng α, chuỗi nhẹ chung cho kappa và lambda), nên không tính giá trị lý thuyết. Ba dòng này đứng thay cho IGHG1 (P01857), IGHA1 (P01876) và IGKC (P01834) trong danh sách 28 protein; 158 spot ở dòng chuỗi nhẹ là của cả mục chuỗi nhẹ chung, không riêng chuỗi kappa.

Có 23/28 protein có spot trên PLASMA_HUMAN, tổng cộng 456 spot. Năm protein không có mục trên bản đồ này là afamin (AFAM), beta-2-glycoprotein 1 (APOH), yếu tố bổ thể H (CFAH), C6 và C7; file dữ liệu không ghi lý do. Vắng mặt trên bản đồ chỉ có nghĩa là spot chưa được nhận diện, không phải protein không có trong huyết tương.

Nhóm vận chuyển và gắn đông nhất: albumin, transferrin, hemopexin, haptoglobin, ceruloplasmin, RBP4 và các apolipoprotein. Nhóm ức chế protease có A1AT và AACT thuộc họ serpin, còn alpha-2-macroglobulin (A2MG) thuộc họ protease inhibitor I39, không phải serpin (UniProt P01023). Hệ bổ thể có bảy thành viên trong danh sách; nhóm này cũng là dấu ấn hay gặp trong proteome của bóng ngoại bào huyết tương, xem [tiểu luận về protein exosome trong ung thư gan](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/). Hemoglobin β (HBB) không phải protein huyết tương; SWISS-2DPAGE ghi spot của nó trên PLASMA_HUMAN là "red cell contamination", tức dấu hiệu nhiễm hồng cầu khi lấy và xử lý mẫu.

### 3.3. Chuỗi spot, chuỗi con và Mr biểu kiến

![Spot của 23 protein trên bản đồ PLASMA_HUMAN (SWISS-2DPAGE release 19.2)](/vault-assets/bv-02-ien-di-hai-chieu-2d-page-1-813fa577.webp)
*Hình 1. Spot của 23 protein trên bản đồ PLASMA_HUMAN (SWISS-2DPAGE release 19.2). Dấu × là pI/Mr lý thuyết của chuỗi trưởng thành cho sáu protein, mũi tên chỉ tới cụm spot thực nghiệm.*

Hình 1 vẽ lại spot của 23 protein như một gel ảo. Có bốn điều đọc được từ hình này.

**Chuỗi spot ngang.** Một protein thường không cho một spot mà cho một hàng spot cùng Mr, khác pI. Chuỗi nhẹ immunoglobulin có 158 spot, chuỗi nặng γ có 80, ceruloplasmin 27, haptoglobin 24, A1AT và transferrin mỗi protein 22. Với immunoglobulin, nguyên nhân là mỗi kháng thể có vùng biến đổi riêng. Với các protein còn lại, nguyên nhân chính là biến đổi sau dịch mã: Görg et al. (2007) nêu rằng protein bị phosphoryl hoá, glycosyl hoá hoặc cắt hạn chế thường hiện thành chuỗi spot theo trục ngang hoặc dọc. UniProt ghi A1AT có ba vị trí N-glycan phức, chuỗi β của haptoglobin có bốn. Số nhánh glycan và số gốc sialic acid mang điện âm không giống nhau giữa các phân tử, nên mỗi dạng có pI hơi khác.

**Lý thuyết so với thực nghiệm.** A1AT trưởng thành có Mr lý thuyết 44,3 kDa và pI 5,37, nhưng cụm spot chính nằm ở 48–58 kDa và pI 4,87–5,11. Nó nặng hơn và acid hơn, đúng hướng của một glycoprotein mang sialic acid. Fibrinogen β, với một vị trí N-glycan, lệch về phía acid mạnh hơn: pI lý thuyết 7,95, spot ở 6,10–6,55. Ngược lại, RBP4 không có vị trí glycan nào trên UniProt và nằm sát lý thuyết: 21,1 kDa, pI 5,27 so với spot 19,8–20,2 kDa, pI 5,06–5,24. Albumin, không mang N-glycan trừ ở hai biến thể hiếm theo UniProt, cũng nằm gần lý thuyết (cụm chính quanh 67 kDa, pI 5,56–5,88). Trang tài liệu của ExPASy Compute pI/Mw lưu ý công cụ không tính biến đổi sau dịch mã, và glycosyl hoá có thể làm protein chạy tới vị trí khác trên gel 2D (SIB Swiss Institute of Bioinformatics, n.d.).

**Protein nhiều chuỗi.** Gel 2D chạy trong điều kiện khử, nên protein gồm nhiều chuỗi nối bằng cầu disulfide tách thành từng chuỗi riêng. Haptoglobin cho cụm chuỗi β quanh 37–44 kDa và các spot chuỗi α nhỏ quanh 17 kDa và 12 kDa; SWISS-2DPAGE ghi các kiểu hình Hp1-1, Hp2-1, Hp2-2 như biến thể vị trí. Cụm β nặng hơn nhiều so với 27,3 kDa lý thuyết, phù hợp với bốn N-glycan trên chuỗi này. C3 cho cụm chuỗi β ở 71 kDa, pI 6,4–7,0, khớp với chuỗi β lý thuyết 71,3 kDa và pI 6,82, cùng một spot 40,9 kDa, pI 4,84, gần với mảnh α' 39,5 kDa, pI 4,79. Với C4, bản đồ chỉ ghi chuỗi γ ở 31,7 kDa. Fibrinogen β (FIBB) chỉ là một trong ba chuỗi của fibrinogen. Một "protein" trong danh sách vì vậy có thể chiếm nhiều vùng xa nhau trên gel.

**Mr biểu kiến lệch cả hai chiều.** Mr trên gel là giá trị nội suy từ chất chuẩn. Glycoprotein thường nặng hơn lý thuyết (A1AT, transferrin, ceruloplasmin), nhưng một số protein nhỏ lại nhẹ hơn: cụm chính của APOA1 ở khoảng 23 kDa so với 28,1 kDa lý thuyết, HBB ở 10,5 kDa so với 15,9 kDa. Mr đọc từ gel vì vậy chỉ là ước lượng; nhận diện spot cần khối phổ, giải trình tự hoặc kháng thể.

## 4. Giới hạn của 2-DE huyết tương và cách khắc phục

Bản đồ ở mục 3 chỉ cho thấy những gì đã lên gel. Phần không lên gel cũng quan trọng không kém, vì nó quyết định gel 2D trả lời được câu hỏi nào về huyết tương.

### 4.1. Dải động

Theo Anderson và Anderson (2002), ngoài protein huyết tương cổ điển, huyết tương chứa protein rò rỉ từ mọi mô và rất nhiều trình tự immunoglobulin, với hơn 10 bậc độ lớn nồng độ giữa albumin và protein hiếm nhất đang đo trong lâm sàng. Các tác giả cho rằng dải động hẹp của công nghệ khi đó, gồm gel 2D và khối phổ, đã giới hạn danh sách protein được báo cáo trong huyết tương ở 289 protein.

![Nồng độ tham chiếu của 20 protein trong Bảng 2 có ghi nồng độ trên SWISS-2DPAGE (thang log)](/vault-assets/bv-02-ien-di-hai-chieu-2d-page-2-84cec533.webp)
*Hình 2. Nồng độ tham chiếu của 20 protein trong Bảng 2 có ghi nồng độ trên SWISS-2DPAGE (thang log).*

Hình 2 cho thấy nhóm protein trong Bảng 2 chỉ trải từ 30–35 mg/L (RBP4, yếu tố I) đến 55.000 mg/L (albumin), tức khoảng 3,3 bậc độ lớn. Đó mới chỉ là phần đỉnh của proteome huyết tương. Ngay ở cận dưới của khoảng tham chiếu, albumin và IgG cộng lại (43.000 mg/L) đã nhiều hơn tổng cận trên của 18 protein còn lại (khoảng 30.800 mg/L); trên gel, hai protein này thường là các vùng đậm lấn sang spot lân cận. Gygi et al. (2000) cho thấy giới hạn này trên protein nấm men. Một gel IPG hẹp pH 4,9–5,7 nạp 0,5 mg protein hiện hơn 1.500 spot khi nhuộm bạc. Nhưng trong 50 spot ở một vùng 4 cm² được nhận diện bằng khối phổ không có protein nào của các gene có codon bias dưới 0,1, tức các protein ít, dù một nửa số gene nấm men nằm trong nhóm này. Mẫu là nấm men, nhưng lý do giống huyết tương: dải nồng độ của mẫu rộng hơn dải gel hiển thị được.

### 4.2. Loại protein nhiều và phân đoạn trước

Echan et al. (2005) dùng cột kháng thể loại sáu protein nhiều nhất ("Top-6"), loại khoảng 85 % tổng protein của huyết thanh hoặc huyết tương, cho phép nạp lượng mẫu gấp 10–20 lần lên gel 2D. Nhưng số spot mới không nhiều, và phần lớn spot mới là dạng phụ của các protein tương đối nhiều. Pieper et al. (2003) đi xa hơn. Nhóm này loại protein nhiều bằng ái lực miễn dịch, rồi tách bằng sắc ký trao đổi anion và sắc ký loại theo kích thước thành 74 phân đoạn trước khi chạy 2-DE. Kết quả là gần 3.700 spot và 325 protein khác nhau trong huyết thanh. Cái giá là hàng chục gel cho một mẫu: muốn thấy protein ít thì phải chia mẫu thành nhiều phần. Tách bóng ngoại bào trước khi phân tích là một cách làm giàu theo hướng khác, xem [bài về tách EV từ huyết tương](/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

### 4.3. Protein khó thấy và chọn cách nhuộm

Görg et al. (2007) xếp protein rất kỵ nước, protein màng và protein ít vào nhóm giới hạn chung của hầu hết công nghệ proteome. Thiourea và các chất tẩy lưỡng tính mới cải thiện độ tan (Rabilloud, 1998), nhưng không xoá giới hạn này.

**Bảng 3.** Ba hướng nhuộm gel 2D

| Cách nhuộm | Độ nhạy | Tương thích khối phổ | Nguồn |
|---|---|---|---|
| Coomassie G-250 dạng keo ("blue silver") | Phát hiện khoảng 1 ng BSA; gần nhưng vẫn thấp hơn nhuộm bạc cổ điển | Hoàn toàn | Candiano et al. (2004) |
| Nhuộm bạc | Nhạy nhất trong các cách nhuộm màu | Được, với quy trình phù hợp; giải trình tự ở mức nanogram thấp | Candiano et al. (2004); Shevchenko et al. (1996) |
| Huỳnh quang (DIGE) | Hai mẫu gắn hai thuốc nhuộm huỳnh quang khác nhau, chạy trên cùng một gel | Được | Ünlü et al. (1997) |

Shevchenko et al. (1996) cho thấy protein từ gel nhuộm bạc cho bản đồ peptide giống protein từ gel nhuộm Coomassie. Blue silver tương thích hoàn toàn với khối phổ vì thuốc nhuộm không gắn cộng hoá trị vào protein (Candiano et al., 2004). Các công thức Coomassie thông thường, như R-250, kém nhạy hơn blue silver (Candiano et al., 2004), nhưng với các spot đậm của protein nhiều, chúng vẫn đủ để cắt spot cho bước thuỷ phân và khối phổ ([bài thuỷ phân protein trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/)). DIGE bỏ được sai khác giữa các gel vì hai mẫu cùng chạy trên một gel.

## 5. 2-DE trong proteomics hôm nay

Görg et al. (2004) gọi 2-DE với IPG kết hợp khối phổ là "workhorse" của proteomics, vì gel cho bản đồ protein nguyên vẹn, phản ánh mức biểu hiện, đồng dạng và biến đổi sau dịch mã. Các phương pháp LC-MS/MS phân tích peptide, nên mất thông tin pI và Mr của protein ban đầu ([bài về LC-MS/MS](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/)). Rabilloud et al. (2010) điểm lại các giới hạn đã biết của gel 2D nhưng cũng nhấn mạnh các ưu điểm hay bị đánh giá thấp: bền, phân giải cao và tách được protein nguyên vẹn.

Trong chuỗi bài proteomics huyết tương, gel 2D là bước đầu: ảnh gel được định lượng bằng phần mềm ([bài phân tích ảnh gel 2D](/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/)), spot được cắt và thuỷ phân ([bài thuỷ phân trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/)), rồi nhận dạng bằng khối phổ ([bài MALDI-TOF MS](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)). Bối cảnh rộng hơn của proteomics và cấu trúc protein có ở [bài tổng quan về proteomics](/blog/proteomics-va-cau-truc-protein/).

## 6. Câu hỏi thường gặp

**Vì sao phải cân bằng bằng DTT trước rồi mới đến iodoacetamide?** DTT khử cầu disulfide và giữ cysteine ở dạng –SH. Iodoacetamide sau đó khoá các nhóm –SH này và tiêu huỷ DTT còn dư, tránh vệt điểm trên gel nhuộm bạc (Görg et al., 1987, 2007).

**Nên chọn thanh IPG pH 3–10 hay 4–7?** Dải 3–10 cho cái nhìn tổng quát, kể cả chuỗi immunoglobulin kiềm. Dải 4–7 kéo giãn vùng mà phần lớn protein huyết tương cổ điển nằm (mục 2), nên tách tốt hơn các chuỗi spot sát nhau. Luôn ghi dải pH kèm ảnh gel.

**Vì sao một protein lại cho nhiều spot?** Do glycosyl hoá và các biến đổi sau dịch mã khác làm pI thay đổi theo từng phân tử, do protein gồm nhiều chuỗi tách rời trong điều kiện khử, do mảnh cắt, và với immunoglobulin, do vùng biến đổi khác nhau giữa các kháng thể (mục 3.3).

## 7. Kết luận

Khi đọc một gel 2D của huyết tương, hãy nhớ ba điều. Một protein có thể chiếm hàng chục spot. Protein nhiều chuỗi chia thành nhiều vùng cách xa nhau. Mr đọc trên gel thường lệch giá trị lý thuyết. Gel của huyết tương chưa xử lý chủ yếu cho thấy các protein nhiều nhất; muốn đi sâu hơn, bạn phải loại protein nhiều hoặc phân đoạn mẫu trước khi chạy.

Khi tự chạy gel, hãy ghi lại ít nhất dải pH và chiều dài thanh IPG, chương trình IEF (V·h), lượng protein nạp, nồng độ gel SDS và cách nhuộm. Thiếu các thông tin này, ảnh gel khó so sánh với bản đồ tham chiếu và khó dùng lại ở bước phân tích ảnh. Nếu gel có vệt ngang ở đầu kiềm hoặc vệt điểm sau khi nhuộm bạc, hãy kiểm tra trước thời gian chạy IEF và bước cân bằng với iodoacetamide (mục 2).

## Tài liệu tham khảo

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bjellqvist, B., Ek, K., Righetti, P. G., Gianazza, E., Görg, A., Westermeier, R., & Postel, W. (1982). Isoelectric focusing in immobilized pH gradients: Principle, methodology and some applications. *Journal of Biochemical and Biophysical Methods, 6*(4), 317–339. https://doi.org/10.1016/0165-022X(82)90013-6

Bjellqvist, B., Hughes, G. J., Pasquali, C., Paquet, N., Ravier, F., Sanchez, J.-C., Frutiger, S., & Hochstrasser, D. (1993). The focusing positions of polypeptides in immobilized pH gradients can be predicted from their amino acid sequences. *Electrophoresis, 14*(10), 1023–1031. https://doi.org/10.1002/elps.11501401163

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Candiano, G., Bruschi, M., Musante, L., Santucci, L., Ghiggeri, G. M., Carnemolla, B., Orecchia, P., Zardi, L., & Righetti, P. G. (2004). Blue silver: A very sensitive colloidal Coomassie G-250 staining for proteome analysis. *Electrophoresis, 25*(9), 1327–1333. https://doi.org/10.1002/elps.200305844

Echan, L. A., Tang, H.-Y., Ali-Khan, N., Lee, K., & Speicher, D. W. (2005). Depletion of multiple high-abundance proteins improves protein profiling capacities of human serum and plasma. *Proteomics, 5*(13), 3292–3303. https://doi.org/10.1002/pmic.200401228

Görg, A., Klaus, A., Lück, C., Weiland, F., & Weiss, W. (2007). *Two-dimensional electrophoresis with immobilized pH gradients for proteome analysis: A laboratory manual*. Technische Universität München. https://web.archive.org/web/20210116143715/https://www.proteomik.wzw.tum.de/fileadmin/documents/2D_Manual-Gorg_2007-short.pdf

Görg, A., Postel, W., Weser, J., Günther, S., Strahler, J. R., Hanash, S. M., & Somerlot, L. (1987). Elimination of point streaking on silver stained two-dimensional gels by addition of iodoacetamide to the equilibration buffer. *Electrophoresis, 8*(2), 122–124. https://doi.org/10.1002/elps.1150080207

Görg, A., Weiss, W., & Dunn, M. J. (2004). Current two-dimensional electrophoresis technology for proteomics. *Proteomics, 4*(12), 3665–3685. https://doi.org/10.1002/pmic.200401031

Gygi, S. P., Corthals, G. L., Zhang, Y., Rochon, Y., & Aebersold, R. (2000). Evaluation of two-dimensional gel electrophoresis-based proteome analysis technology. *Proceedings of the National Academy of Sciences, 97*(17), 9390–9395. https://doi.org/10.1073/pnas.160270797

Hjelmeland, L. M. (1980). A nondenaturing zwitterionic detergent for membrane biochemistry: Design and synthesis. *Proceedings of the National Academy of Sciences, 77*(11), 6368–6370. https://doi.org/10.1073/pnas.77.11.6368

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Hoogland, C., Mostaguir, K., Sanchez, J.-C., Hochstrasser, D. F., & Appel, R. D. (2004). SWISS-2DPAGE, ten years later. *Proteomics, 4*(8), 2352–2356. https://doi.org/10.1002/pmic.200300830

Laemmli, U. K. (1970). Cleavage of structural proteins during the assembly of the head of bacteriophage T4. *Nature, 227*(5259), 680–685. https://doi.org/10.1038/227680a0

McCarthy, J., Hopwood, F., Oxley, D., Laver, M., Castagna, A., Righetti, P. G., Williams, K., & Herbert, B. (2003). Carbamylation of proteins in 2-D electrophoresis: Myth or reality? *Journal of Proteome Research, 2*(3), 239–242. https://doi.org/10.1021/pr025564b

O'Farrell, P. H. (1975). High resolution two-dimensional electrophoresis of proteins. *Journal of Biological Chemistry, 250*(10), 4007–4021. https://doi.org/10.1016/S0021-9258(19)41496-8

Pieper, R., Gatlin, C. L., Makusky, A. J., Russo, P. S., Schatz, C. R., Miller, S. S., Su, Q., McGrath, A. M., Estock, M. A., Parmar, P. P., Zhao, M., Huang, S.-T., Zhou, J., Wang, F., Esquer-Blasco, R., Anderson, N. L., Taylor, J., & Steiner, S. (2003). The human serum proteome: Display of nearly 3700 chromatographically separated protein spots on two-dimensional electrophoresis gels and identification of 325 distinct proteins. *Proteomics, 3*(7), 1345–1364. https://doi.org/10.1002/pmic.200300449

Rabilloud, T. (1998). Use of thiourea to increase the solubility of membrane proteins in two-dimensional electrophoresis. *Electrophoresis, 19*(5), 758–760. https://doi.org/10.1002/elps.1150190526

Rabilloud, T., Chevallet, M., Luche, S., & Lelong, C. (2010). Two-dimensional gel electrophoresis in proteomics: Past, present and future. *Journal of Proteomics, 73*(11), 2064–2077. https://doi.org/10.1016/j.jprot.2010.05.016

Reynolds, J. A., & Tanford, C. (1970). Binding of dodecyl sulfate to proteins at high binding ratios: Possible implications for the state of proteins in biological membranes. *Proceedings of the National Academy of Sciences, 66*(3), 1002–1007. https://doi.org/10.1073/pnas.66.3.1002

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

SIB Swiss Institute of Bioinformatics. (n.d.). *Compute pI/Mw: Documentation*. Expasy. Retrieved December 25, 2026, from https://web.expasy.org/compute_pi/pi_tool-doc.html

SIB Swiss Institute of Bioinformatics. (2011). *SWISS-2DPAGE* (Release 19.2) [Data set]. Expasy. https://ftp.expasy.org/databases/swiss-2dpage/

The UniProt Consortium. (2023). UniProt: The Universal Protein Knowledgebase in 2023. *Nucleic Acids Research, 51*(D1), D523–D531. https://doi.org/10.1093/nar/gkac1052

Ünlü, M., Morgan, M. E., & Minden, J. S. (1997). Difference gel electrophoresis: A single gel method for detecting changes in protein extracts. *Electrophoresis, 18*(11), 2071–2077. https://doi.org/10.1002/elps.1150181133
