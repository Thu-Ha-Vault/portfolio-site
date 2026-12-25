---
title: 'Mẹo làm bài Sinh học 12: quy tắc nào đúng, quy tắc nào cần thêm điều kiện'
type: article
tags:
  - article
  - biology
  - genetics
  - fact-check
  - exam-review
section: Sinh học
folder: Sinh học / Kiến thức chung / H - Tổng ôn
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 26 - Tổng ôn và mẹo làm
  bài.md
url: /blog/tong-on-va-meo-lam-bai/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 26
translationUrl: /en/blog/tong-on-va-meo-lam-bai/
translationTitle: 'High School Biology Exam Shortcuts: Which Rules Hold and Which Need Conditions'
description: >-
  35 mẹo làm bài Sinh học 12 xếp theo mức đúng, kèm điều kiện áp dụng và nguồn:
  phả hệ, hoán vị gen, sợi 30 nm, khuếch đại sinh học.
isIndex: false
---
Mẹo làm bài Sinh học là những quy tắc nhanh về phả hệ, số kiểu gen, cấu trúc nhiễm sắc thể hay khuếch đại sinh học, giúp trả lời một câu trắc nghiệm trong vài giây. Bài này xếp 35 quy tắc phổ biến của chương trình Sinh học phổ thông vào bốn mức: đúng, đúng nhưng đơn giản hoá, lỗi thời và sai, mỗi mức dựa trên công trình gốc có DOI. Phần lớn quy tắc đứng vững trong khung chương trình. Chỗ dễ sai là điều kiện áp dụng bị lược đi: phép lai Ab/aB × Ab/ab chỉ cho 7 kiểu gen khi hoán vị xảy ra ở cơ thể Ab/aB, và sợi nhiễm sắc 30 nm không được thấy đều đặn trong tế bào nguyên vẹn. Bài dành cho học sinh ôn thi tốt nghiệp THPT, học sinh chuyên sinh và giáo viên cần một bảng đối chiếu có nguồn.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- 35 mẹo: 21 đúng, 12 đúng nhưng đơn giản hoá, 1 lỗi thời một phần, 1 sai.
- Thang sợi 11 → 30 → 300 → 700 → 1400 nm là mô hình dựng từ chromatin phân lập, không phải ảnh chụp trong tế bào.
- Số kiểu gen khi có hoán vị phụ thuộc giới nào hoán vị; một script Python ngắn tái lập được cả mười phép lai mẫu.
- Alen trội có hại không bị loại hoàn toàn vì đột biến mới liên tục bổ sung nó.

</div>

## 1. Mẹo làm bài và thang bốn mức

Một mẹo làm bài nén một mảng kiến thức thành một câu: "bố mẹ bình thường sinh con bệnh thì bệnh do gen lặn". Câu ngắn dễ nhớ, nhưng điều kiện áp dụng bị bỏ đi. Câu trên chỉ đúng khi bệnh do một gen quyết định, alen gây bệnh luôn biểu hiện ở người mang nó và không có đột biến mới trong gia đình. Đề thi thường ngầm định đủ cả ba điều kiện nên mẹo cho đáp án đúng; ra khỏi đề thi, cùng mẹo đó có thể dẫn tới kết luận sai về một gia đình thật.

Bài coi mỗi mẹo là một giả thuyết và hỏi ba câu: có tài liệu gốc nào ủng hộ, điều kiện ngầm định là gì, đã có phản ví dụ được ghi nhận chưa. Từ câu trả lời, mỗi mẹo được xếp vào một trong bốn mức.

**Bảng 1.** Thang bốn mức

| Mức | Nghĩa | Ví dụ |
|---|---|---|
| **Đ** – Đúng | Đúng mà không cần thêm điều kiện ở mức phổ thông | Phiên mã và dịch mã đồng thời ở vi khuẩn |
| **ĐG** – Đúng nhưng đơn giản hoá | Đúng nếu thêm một hai điều kiện; có phản ví dụ đã ghi nhận | "Trp chỉ do một bộ ba mã hoá": sai trong ti thể người |
| **LT** – Lỗi thời | Từng là quan điểm chuẩn, nay bị bằng chứng mới thách thức | Sợi nhiễm sắc 30 nm đều đặn trong nhân |
| **S** – Sai | Sai trong trường hợp tổng quát, hoặc sai về hướng hay con số | "Alen trội có hại bị loại hoàn toàn" |

## 2. Cách xếp nhóm

Nguồn đối chiếu được ưu tiên theo thứ tự: công trình gốc (như cấu trúc tinh thể nucleosome của Luger et al., 1997, hay phân tích hemoglobin của Ingram, 1957), rồi tổng quan và meta-analysis, sau cùng là giáo trình. Mọi nguồn trong bài đều có DOI hoặc URL tra được. Một mẹo có hai vế có thể nhận hai mức, ví dụ vế "alen lặn không bị loại hoàn toàn" đúng còn vế "alen trội bị loại hoàn toàn" sai.

Với mẹo tính toán thì không có bài báo nào để trích: số kiểu gen của một phép lai là hệ quả logic của phân li và tổ hợp. Cách kiểm chứng là liệt kê bằng một chương trình nhỏ: sinh mọi giao tử, ghép mọi cặp, gom kiểu gen trùng rồi đếm.

```mermaid
flowchart TB
    A["Mẹo làm bài"] --> B["Tìm điều kiện ngầm định"]
    B --> C["Đối chiếu nguồn gốc hoặc liệt kê bằng code"]
    C --> D["Xếp mức Đ / ĐG / LT / S"]
```

Việc xếp mức là đánh giá theo tiêu chí trên, không phải kết quả thực nghiệm; phần tính toán chỉ kiểm tra lại logic tổ hợp, không thay cho thí nghiệm lai.

## 3. Cấu trúc nhiễm sắc thể: thang 11–1400 nm và nucleosome

Nội dung nền có trong bài [tế bào chất, bào quan và nhân tế bào](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

### 3.1. Sợi nhiễm sắc 30 nm có tồn tại trong tế bào không?

Mẹo: DNA quấn quanh histone thành nucleosome, chuỗi nucleosome tạo sợi cơ bản 11 nm, xoắn thành sợi nhiễm sắc 30 nm, rồi sợi siêu xoắn 300 nm, chromatid 700 nm và nhiễm sắc thể kì giữa khoảng 1400 nm. **Xếp mức: LT ở bậc 30 nm, ĐG cho cả thang.**

Sợi 30 nm có gốc thực nghiệm rõ. Finch và Klug (1976) cắt chromatin khỏi nhân bằng micrococcal nuclease, cho các đoạn chromatin phân lập vào dung dịch có Mg²⁺ và thấy chúng cuộn thành một sợi dạng lò xo, gọi là mô hình solenoid. Đó là quan sát in vitro, trên chromatin đã tách khỏi tế bào, trong điều kiện ion do người làm thí nghiệm chọn.

Khi có cách quan sát chromatin gần với trạng thái tự nhiên, sợi 30 nm khó tìm thấy:

**Bảng 2.** Mô hình sách giáo khoa và quan sát gần tự nhiên

| Nghiên cứu | Mẫu và phương pháp | Kết quả |
|---|---|---|
| Finch & Klug (1976) | Chromatin phân lập, dung dịch Mg²⁺ | Sợi solenoid đều đặn, nền của mô hình 30 nm |
| Eltsov et al. (2008) | Cryo-EM lát cắt nhiễm sắc thể kì giữa trong tế bào | Dữ liệu không ủng hộ sợi 30 nm |
| Nishino et al. (2012) | Cryo-EM và tán xạ tia X, nhiễm sắc thể nguyên phân tế bào HeLa | Không có cấu trúc đều đặn lớn hơn 11 nm; sợi nucleosome gấp không đều |
| Ou et al. (2017) | ChromEMT, tế bào nguyên vẹn | Chuỗi cong không trật tự, đường kính 5–24 nm, ở cả kì trung gian và nguyên phân |

Chính Ou et al. (2017) gọi thang 11 → 30 → 120 → 300–700 nm là mô hình phân cấp dựng từ cấu trúc in vitro và các nghiên cứu hiển vi điện tử. Với học sinh, điều này không có nghĩa là bỏ thang 11–1400 nm khỏi bài thi, vì đề vẫn hỏi theo sách giáo khoa. Cách nhớ đúng là "theo mô hình sách giáo khoa…", kèm một câu: các nghiên cứu trong tế bào từ 2008 đến 2017 không thấy sợi 30 nm đều đặn. Thêm một lỗi đọc hay gặp: 1400 nm là bề ngang của cả nhiễm sắc thể kì giữa gồm hai chromatid, không phải độ dày của một sợi.

### 3.2. Nucleosome có bao nhiêu cặp nucleotide?

Mẹo: "nucleosome gồm khoảng 146 cặp nucleotide quấn 1¾ vòng quanh 8 phân tử histone". **Xếp mức: Đ (có làm tròn).**

Luger et al. (1997) giải cấu trúc tinh thể hạt lõi nucleosome ở độ phân giải 2,8 Å, với 146 cặp base DNA cuộn thành siêu xoắn quanh octamer histone. Davey et al. (2002) công bố cấu trúc 1,9 Å dùng đoạn DNA 147 cặp base, dài hơn một cặp. Vì thế cả 146 lẫn 147 đều có nguồn, và gặp số nào trong đề cũng không sai. Số vòng quấn thường được làm tròn; điều cần nhớ là DNA quấn chưa đến hai vòng quanh lõi tám histone.

## 4. Nhân đôi DNA, phiên mã, dịch mã và mã di truyền

Từ cấu trúc chuyển sang các quá trình đọc và sao chép DNA; nội dung nền có trong bài [nhân đôi DNA, phiên mã và dịch mã](/blog/nhan-doi-dna-phien-ma-va-dich-ma/).

**Đoạn Okazaki ở nhân sơ dài hơn ở nhân thực (Đ).** Okazaki et al. (1968) cho thấy DNA mới tổng hợp ban đầu ở dạng các đoạn ngắn. Theo tổng quan của Balakrishnan và Bambara (2013), đoạn Okazaki ở nhân sơ dài khoảng 1200 nucleotide, còn ở nhân thực ngắn hơn nhiều, với độ dài do chu kỳ lặp của nucleosome quyết định. Smith và Whitehouse (2012) cho bằng chứng trực tiếp ở nấm men *Saccharomyces cerevisiae*: độ dài đoạn Okazaki khớp với khoảng lặp nucleosome, và điểm nối nằm ưu tiên gần giữa nucleosome, gợi ý mạch ra chậm được tổng hợp song song với việc lắp lại nucleosome.

**DNA ti thể nhân đôi độc lập với nhân (Đ, khi hiểu đúng "độc lập").** Bogenhagen và Clayton (1977) đánh dấu DNA mới tổng hợp ở tế bào L của chuột và thấy các phân tử DNA ti thể được chọn ngẫu nhiên để nhân đôi, suốt chu kỳ tế bào, trong khi DNA nhân chỉ nhân đôi ở pha S. "Độc lập" ở đây là về thời điểm và cách chọn phân tử: một phân tử có thể nhân đôi hai lần trong khi phân tử khác chưa lần nào.

**"Tế bào không phân bào thì không nhân đôi DNA" (ĐG).** Ở chu kỳ điển hình, nhân đôi đi trước phân bào. Nhưng trong chu kỳ nội nhân đôi (endoreplication), tế bào nhân đôi DNA nhiều lần mà không phân chia (Edgar & Orr-Weaver, 2001); DNA ti thể cũng nhân đôi không theo nhịp phân bào. Mẹo chỉ đúng khi thêm "đối với DNA nhân, ở chu kỳ tế bào thông thường".

**Phiên mã và dịch mã đồng thời ở nhân sơ (Đ).** Vi khuẩn không có màng nhân, nên ribosome có thể bám vào mRNA khi phân tử này còn đang được tổng hợp. Miller et al. (1970) chụp được gen vi khuẩn đang hoạt động dưới kính hiển vi điện tử và kết luận ở *Escherichia coli*, dịch mã gắn liền với phiên mã.

**Met và Trp chỉ do một bộ ba mã hoá; số bộ ba bằng $n^3$ (ĐG).** Trong mã di truyền chuẩn, methionine chỉ có AUG và tryptophan chỉ có UGG. Ti thể người dùng bảng mã khác: Barrell et al. (1979) phát hiện UGA, vốn là bộ ba kết thúc trong mã chuẩn, mã hoá tryptophan. Bảng mã ti thể động vật có xương sống do NCBI tổng hợp liệt kê bốn khác biệt: AUA mã hoá methionine thay vì isoleucine, UGA mã hoá tryptophan, AGA và AGG là bộ ba kết thúc thay vì arginine (Elzanowski & Ostell, n.d.). Vậy trong ti thể người, Met có hai bộ ba (AUG, AUA) và Trp cũng có hai (UGG, UGA).

Công thức $n^3$ ($n$ là số loại nucleotide) giả định mã bộ ba và mọi tổ hợp đều xuất hiện: $4^3 = 64$. Vế "số bộ ba mã hoá amino acid = $n^3$ trừ số bộ ba kết thúc" đúng về logic, nhưng số bộ ba kết thúc phụ thuộc bảng mã: 3 trong mã chuẩn, 4 trong mã ti thể động vật có xương sống.

## 5. Kiểm chứng bảng 10 phép lai bằng Python

Đây là phần có thể tự kiểm tra hoàn toàn, không cần tin vào nguồn nào. Nội dung nền có trong các bài [quy luật Mendel](/blog/quy-luat-mendel/), [liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/) và [bài tập giao tử](/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/).

Bảng "phép lai → số kiểu gen, số kiểu hình" là loại mẹo hay được học thuộc nhất. Thay vì tin bảng, có thể liệt kê lại theo ba bước:

1. Cơ thể dị hợp hai cặp gen liên kết cho hai loại giao tử liên kết, mỗi loại $(1-f)/2$, và hai loại giao tử hoán vị, mỗi loại $f/2$ ($f$ là tần số hoán vị; không hoán vị thì $f = 0$).
2. Ghép mọi cặp giao tử đực × cái, nhân tỉ lệ, chuẩn hoá kiểu gen (AB/ab và ab/AB là một).
3. Đếm kiểu gen, gán kiểu hình theo giả định trội hoàn toàn và đếm kiểu hình.

```python
from collections import Counter
from fractions import Fraction
from itertools import product

def gametes(genotype, f=0):
    """Tỉ lệ giao tử của cơ thể dị hợp hai gen liên kết, f: tần số hoán vị."""
    f = Fraction(f)
    h1, h2 = genotype.split('/')
    g = Counter()
    for h in (h1, h2):                        # giao tử liên kết
        g[h] += (1 - f) / 2
    for h in (h1[0] + h2[1], h2[0] + h1[1]):  # giao tử hoán vị
        g[h] += f / 2
    return {k: v for k, v in g.items() if v > 0}

def phenotype(gt):                            # trội hoàn toàn
    h1, h2 = gt.split('/')
    a = 'A-' if 'A' in h1[0] + h2[0] else 'aa'
    b = 'B-' if 'B' in h1[1] + h2[1] else 'bb'
    return a + b

def cross(male, female, f_male=0, f_female=0):
    gts = Counter()
    for (x, px), (y, py) in product(gametes(male, f_male).items(),
                                    gametes(female, f_female).items()):
        gts['/'.join(sorted([x, y]))] += px * py   # AB/ab ≡ ab/AB
    phs = Counter()
    for gt, p in gts.items():
        phs[phenotype(gt)] += p
    return gts, phs

f = Fraction(1, 5)                     # f = 20 %, chỉ để minh hoạ
gts, phs = cross("Ab/aB", "Ab/ab", f, 0)   # hoán vị ở cơ thể Ab/aB
print(len(gts), len(phs))              # 7 4
gts, phs = cross("Ab/aB", "Ab/ab", 0, f)   # hoán vị chỉ ở cơ thể Ab/ab
print(len(gts), len(phs))              # 4 3
```

Phép lai một gen (Aa × Aa…) kiểm tra bằng cùng hàm, giữ locus thứ hai đồng hợp (AB/aB × AB/aB thay cho Aa × Aa).

**Bảng 3.** Số kiểu gen (KG) và kiểu hình (KH) đời con tính bằng liệt kê; trội hoàn toàn; $f = 20\%$ khi có hoán vị. Tỉ lệ KH theo thứ tự A-B- : A-bb : aaB- : aabb, bỏ lớp bằng 0.

| # | Phép lai | Hoán vị | KG | KH | Tỉ lệ KH |
|---|---|---|---|---|---|
| 1 | Aa × Aa | – | 3 | 2 | 3 : 1 |
| 2 | Aa × AA | – | 2 | 1 | 1 |
| 3 | Aa × aa | – | 2 | 2 | 1 : 1 |
| 4 | AA × aa | – | 1 | 1 | 1 |
| 5 | AB/ab × AB/ab | không | 3 | 2 | 3 : 1 |
| 6 | AB/ab × Ab/aB | không | 4 | 3 | 2 : 1 : 1 |
| 7 | ♂ AB/ab × ♀ AB/ab | ở ♀ | 7 | 4 | 70 : 5 : 5 : 20 (%) |
| 8 | ♂ Ab/aB × ♀ AB/ab | ở ♀ | 7 | 3 | 2 : 1 : 1 |
| 9 | ♂ Ab/aB × ♀ AB/ab | cả hai giới | 10 | 4 | 54 : 21 : 21 : 4 (%) |
| 10a | Ab/aB × Ab/ab | ở cơ thể Ab/aB | 7 | 4 | 30 : 45 : 20 : 5 (%) |
| 10b | Ab/aB × Ab/ab | chỉ ở cơ thể Ab/ab | 4 | 3 | 1 : 2 : 1 |

Ba điểm rút ra. Thứ nhất, phép lai Ab/aB × Ab/ab "có hoán vị" có hai đáp án. Cơ thể Ab/ab đồng hợp bb, nên dù có trao đổi chéo, giao tử vẫn chỉ là Ab và ab. Chỉ khi cơ thể Ab/aB hoán vị mới có giao tử AB và ab mới, cho 7 kiểu gen và 4 kiểu hình. Quy tắc chung: **hoán vị chỉ có tác dụng ở cơ thể dị hợp cả hai cặp gen**.

Thứ hai, số loại kiểu gen không đổi theo $f$ (với $0 < f < 50\%$) nhưng tỉ lệ thì đổi. Ở phép lai 9, đếm ô trong khung tổ hợp thì AB/ab và Ab/aB đều xuất hiện từ hai cặp giao tử. Số ô không phải tỉ lệ thật, vì giao tử liên kết và hoán vị có tần số khác nhau: tính bằng hàm `cross`, mỗi kiểu gen này chiếm $f(1-f)/2$, tức 8% khi $f = 20\%$.

Thứ ba, phép lai 8 không có aabb vì bố Ab/aB không hoán vị nên không cho giao tử ab. Đó là cơ sở của mẹo "P dị hợp chéo Ab/aB, đời con không có aabb thì liên kết hoàn toàn" (**Đ**, khi xét cơ thể Ab/aB tham gia phép lai).

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp</p>

Đề ghi "có hoán vị gen" mà không nói giới nào. Trước khi tra bảng, hãy xác định cơ thể nào dị hợp cả hai cặp gen: chỉ hoán vị ở cơ thể đó mới làm thay đổi kết quả.

</div>

Một câu hỏi hay bị nhầm với trên là số kiểu gen **trong quần thể**. Nếu một nhiễm sắc thể thường mang $k$ locus, mỗi locus 2 alen, có $r = 2^k$ loại nhiễm sắc thể và $r(r+1)/2$ kiểu gen. Với 3 locus, $r = 8$ và số kiểu gen là $8 \times 9 / 2 = 36$.

Hai mẹo đi kèm. "Số nhóm gen liên kết bằng số nhiễm sắc thể trong giao tử ($n$)" đúng với giới đồng giao tử; ở giới dị giao tử XY, X và Y mang những bộ gen phần lớn khác nhau, nên khi đếm nhóm liên kết cần xét riêng hai nhiễm sắc thể này (**ĐG**). "Một tế bào sinh tinh AB/ab có trao đổi chéo giữa hai locus cho 4 loại giao tử 1:1:1:1" là **Đ**: trao đổi chéo xảy ra giữa hai trong bốn chromatid, nên bốn tinh trùng gồm hai giao tử liên kết và hai giao tử hoán vị.

![Hai cách sắp xếp NST ở giảm phân tế bào AaBb](/vault-assets/hinh-hai-cach-sap-xep-nst-o-giam-phan-te-bao-aabb-d3477658.svg)

## 6. Đột biến và biến dị

Nội dung nền: [đột biến gen](/blog/dot-bien-gen/) và [đột biến nhiễm sắc thể](/blog/dot-bien-nhiem-sac-the/). Ba mẹo ở mục này đều xếp **Đ**, vì chúng là hệ quả trực tiếp của định nghĩa.

Trao đổi đoạn tương đồng giữa hai chromatid chị em không tạo biến dị, vì hai chromatid giống hệt nhau. Khi hai chromatid bắt cặp lệch rồi trao đổi chéo, gọi là trao đổi chéo không cân (unequal crossing over), một chromatid nhận thêm một đoạn còn chromatid kia mất đoạn đó: lặp đoạn và mất đoạn sinh ra cùng lúc. Ví dụ kinh điển là locus Bar ở ruồi giấm *Drosophila*, nơi Sturtevant (1925) phân tích hậu quả của trao đổi chéo không cân.

"Đột biến nhiễm sắc thể có thể làm thay đổi số lượng gen, đột biến gen thì không": đột biến gen chỉ đổi trình tự trong một gen, còn mất đoạn hay lặp đoạn thêm bớt cả đoạn có thể chứa nhiều gen.

"Không phân li toàn bộ bộ nhiễm sắc thể ở đỉnh sinh trưởng tạo thể khảm": sự cố xảy ra trong nguyên phân ở một nhóm tế bào, nên chỉ dòng tế bào con cháu của nhóm đó đa bội và cơ thể có hai loại mô.

## 7. Di truyền quần thể và chọn lọc tự nhiên

Mục này chứa mẹo duy nhất bị xếp S. Nội dung nền: [di truyền học quần thể](/blog/di-truyen-hoc-quan-the/) và [bằng chứng và cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/).

### 7.1. Vì sao alen trội có hại không biến mất hẳn?

Mẹo: "đột biến gen trội có hại nhanh chóng bị chọn lọc loại khỏi quần thể (hoàn toàn), alen lặn không bị loại hoàn toàn". **Xếp mức: vế alen lặn Đ, vế "trội bị loại hoàn toàn" S.**

Alen lặn ẩn trong thể dị hợp, không biểu hiện nên không bị chọn lọc; khi alen hiếm, gần như mọi bản sao nằm trong thể dị hợp và tần số giảm rất chậm. Với alen trội, chọn lọc hiệu quả hơn nhiều vì mọi cơ thể mang alen đều biểu hiện. Nhưng "loại hoàn toàn" bỏ qua đột biến mới: ở mỗi thế hệ, alen bình thường có thể đột biến thành alen trội có hại với tốc độ nhỏ $\mu$. Chọn lọc loại bỏ, đột biến bổ sung, và tần số dừng ở một mức cân bằng thấp chứ không về 0. Haldane (1935) đã dùng lập luận cân bằng đột biến – chọn lọc này để ước tính tốc độ đột biến của một gen người, với trường hợp bệnh máu khó đông.

Hình 1 mô phỏng điều đó bằng một mô hình tất định: alen trội có hại làm giảm 50% khả năng sinh sản ($s = 0{,}5$) ở cả thể đồng hợp và dị hợp, tần số ban đầu 0,1. Không có đột biến mới, tần số còn khoảng $10^{-13}$ sau 40 thế hệ. Có đột biến mới với $\mu = 10^{-5}$ mỗi thế hệ, tần số dừng quanh $2 \times 10^{-5}$, đúng bằng $\mu/s$.

![Tần số alen trội có hại qua 40 thế hệ, có và không có đột biến tái phát sinh](/vault-assets/bv-26-tong-on-va-meo-lam-bai-1-0f3063e5.webp)
*Hình 1. Tần số alen trội có hại qua 40 thế hệ, có và không có đột biến tái phát sinh. Mô phỏng tất định, tham số minh hoạ (s = 0,5; μ = 10⁻⁵; tần số ban đầu 0,1), không phải dữ liệu quần thể thật.*

Ví dụ thật là chứng loạn sản sụn (achondroplasia), một bệnh trội. Theo Horton et al. (2007), hơn 95% bệnh nhân mang cùng một đột biến điểm ở gen *FGFR3*, và hơn 80% trường hợp là đột biến mới: bố mẹ không mang bệnh. Bệnh xuất hiện ở mỗi thế hệ không phải vì chọn lọc "bỏ sót" mà vì đột biến liên tục tạo alen mới. Rộng hơn, Agrawal và Whitlock (2012) tổng quan khái niệm gánh nặng đột biến (mutation load): quần thể luôn mang nhiều alen có hại ở tần số thấp, phần lớn hiệu ứng nhỏ, do cân bằng giữa đột biến và chọn lọc.

### 7.2. Vi khuẩn đơn bội

Mẹo "vi khuẩn đơn bội nên alen trội hay lặn đều biểu hiện và bị đào thải như nhau" là **Đ**. Với gen trên nhiễm sắc thể đơn bản, mỗi gen chỉ có một alen, khái niệm trội – lặn không còn ý nghĩa và chọn lọc tác động trực tiếp lên mọi alen.

## 8. Mẹo phả hệ và bệnh di truyền ở người

Hai mục trên giải thích vì sao đột biến mới quan trọng; mẹo phả hệ là nơi điều đó ảnh hưởng trực tiếp tới kết luận. Nội dung nền: [di truyền học người](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/), [di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/) và [di truyền ngoài nhân](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

### 8.1. Mẹo giải bài tập phả hệ

Các mẹo phả hệ dựa trên một mô hình chung: bệnh do một gen trong nhân, alen biểu hiện đầy đủ (độ thấm hoàn toàn), không có đột biến mới. Trong mô hình đó, mẹo đúng; ra ngoài, mỗi mẹo có phản ví dụ.

**Bảng 4.** Mẹo phả hệ, điều kiện ngầm định và phản ví dụ

| Mẹo | Mức | Phản ví dụ khi bỏ điều kiện | Nguồn |
|---|---|---|---|
| Bố mẹ không bệnh, con bệnh ⇒ gen lặn | ĐG | Đột biến trội mới ở con; bố hoặc mẹ mang alen trội nhưng không biểu hiện | Veltman & Brunner (2012); Cooper et al. (2013) |
| Bố mẹ bệnh, con không bệnh ⇒ gen trội | Đ | – | – |
| Bố bệnh → tất cả con gái bệnh ⇒ trội trên X | ĐG | Gia đình ít con khớp ngẫu nhiên; một con gái mang alen nhưng không biểu hiện | Cooper et al. (2013) |
| Mẹ bệnh → tất cả con trai bệnh ⇒ lặn trên X | ĐG | Như trên; gen ti thể cũng cho kiểu "mẹ bệnh, mọi con bệnh" | – |
| Bệnh lặn, bố bình thường, con gái bệnh ⇒ nhiễm sắc thể thường | Đ | – | – |
| Bố bệnh → tất cả con trai bệnh ⇒ gen trên Y | ĐG | "Túm lông ở tai" từng được coi là liên kết Y, dữ liệu phân tử không ủng hộ | Lee et al. (2004) |

Đột biến mới (de novo) là nguồn phản ví dụ phổ biến nhất; Veltman và Brunner (2012) tổng quan vai trò của chúng trong nhiều bệnh di truyền ở người. Achondroplasia ở mục 7.1 là ví dụ: phần lớn trẻ mắc có bố mẹ bình thường dù bệnh là trội, nên áp dụng máy móc mẹo đầu tiên sẽ kết luận sai là bệnh lặn. Nguồn thứ hai là độ thấm không hoàn toàn (reduced penetrance): Cooper et al. (2013) tổng hợp nhiều bệnh mà kiểu gen không dự báo được kiểu hình. Một người mang alen nhưng không biểu hiện làm "đứt" chuỗi di truyền và phá các mẹo "tất cả con gái", "tất cả con trai".

Mẹo liên kết Y cần thận trọng nhất. Tính trạng có túm lông ở vành tai (Hairy Ears) từng là ví dụ liên kết Y quen thuộc; Lee et al. (2004) phân tích haplogroup Y ở một nhóm nam giới Nam Ấn Độ và không thấy liên kết với dòng Y. Một gia đình khớp quy tắc chưa đủ để kết luận gen nằm trên Y. Cuối cùng, gen ti thể di truyền theo dòng mẹ: mẹ truyền cho mọi con, bố không truyền, nên không theo quy tắc nào trong bảng.

### 8.2. Đột biến hồng cầu hình liềm: ghi rõ mạch nào

Mẹo: "hồng cầu hình liềm do thay cặp base ở bộ ba số 6 của chuỗi β-globin, Glu thành Val". **Xếp mức: Đ, khi ghi rõ chiều mạch và cách đánh số.**

Pauling et al. (1949) gọi đây là một "bệnh phân tử": hemoglobin người bệnh (HbS) khác hemoglobin bình thường (HbA). Ingram (1957) xác định khác biệt hoá học giữa hai loại, và ngày nay bệnh được mô tả là do đột biến ở gen *HBB* mã hoá chuỗi β-globin (Kato et al., 2018). Cơ sở dữ liệu ClinVar ghi biến thể này (mã VCV000015333) theo danh pháp HGVS là NM_000518.5(HBB):c.20A>T (p.Glu7Val), kèm tên cũ p.Glu6Val và HbS (National Center for Biotechnology Information [NCBI], n.d.).

"Vị trí 6" là cách đánh số truyền thống, tính từ protein trưởng thành nên không tính methionine mở đầu. HGVS tính cả methionine nên ghi vị trí 7. "c.20A>T" nghĩa là trên mạch mã hoá (cùng trình tự với mRNA, T thay U), nucleotide thứ 20 tính từ A của bộ ba mở đầu đổi từ A thành T. Nucleotide 20 là base giữa của bộ ba thứ 7, nên bộ ba Glu (GA_) thành bộ ba Val (GT_).

**Bảng 5.** Cùng một đột biến, hai cách ghi cặp base

| Đọc theo | Trước → sau | Cách ghi |
|---|---|---|
| Mạch mã hoá trước | A–T → T–A | A-T → T-A |
| Mạch khuôn trước | T–A → A–T | T-A → A-T |

Trong bài thi, an toàn nhất là ghi "thay cặp A-T bằng cặp T-A (tính theo mạch mã hoá)".

### 8.3. Phenylketon niệu

Mẹo "phenylketon niệu do thiếu enzyme chuyển phenylalanine thành tyrosine" là **Đ**. Phenylketon niệu (phenylketonuria) là rối loạn chuyển hoá amino acid bẩm sinh phổ biến nhất, do đột biến ở gen enzyme phenylalanine hydroxylase (Blau et al., 2010). Phenylalanine tích tụ trong máu và, nếu không điều trị, gây tổn thương thần kinh không hồi phục.

## 9. Sinh lí: huyết áp, van tim, hô hấp

Nội dung nền: [tuần hoàn và cân bằng nội môi](/blog/tuan-hoan-va-can-bang-noi-moi/) và [quang hợp và hô hấp](/blog/quang-hop-va-ho-hap-o-thuc-vat/).

Mẹo duy trì huyết áp: huyết áp tăng → thụ thể áp lực ở mạch máu → trung khu điều hoà tim mạch ở hành não → tim và mạch máu → tim giảm nhịp và lực co, mạch dãn → huyết áp trở lại bình thường. **Xếp mức: Đ.** Đây là sơ đồ của phản xạ áp thụ quan động mạch (arterial baroreflex), một vòng điều hoà ngược âm được tổng quan từ lâu (Kirchheim, 1976; Benarroch, 2008). Đề thi hay kiểm tra thứ tự bốn khâu: thụ thể, trung khu, cơ quan đáp ứng, hiệu quả.

![Vòng điều hoà ngược duy trì huyết áp](/vault-assets/hinh-vong-dieu-hoa-nguoc-duy-tri-huyet-ap-c0b35cee.svg)

Mẹo "hở van nhĩ thất → máu dồn ngược về tâm nhĩ → máu vào động mạch giảm → tim đập nhanh để bù → suy tim" là **ĐG**: chuỗi nhân quả đúng hướng, nhưng rút gọn nhiều cơ chế bù trừ diễn ra trong thời gian dài.

Mẹo hô hấp: trong C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O, oxy của O₂ đi vào H₂O chứ không vào CO₂. **Xếp mức: Đ.** O₂ là chất nhận electron cuối cùng của chuỗi truyền electron và bị khử thành nước; carbon trong CO₂ đến từ glucose qua các phản ứng trước đó.

## 10. Sinh thái học: khu sinh học, tháp năng lượng, khuếch đại sinh học

Nội dung nền: [hệ sinh thái và sinh quyển](/blog/he-sinh-thai-va-sinh-quyen/).

**Khu sinh học từ cực về xích đạo (ĐG).** Chuỗi đồng rêu hàn đới → rừng lá kim phương Bắc (taiga) → rừng rụng lá ôn đới → rừng mưa nhiệt đới đúng cho một tuyến đi qua vùng ẩm, nhưng bỏ qua sa mạc, thảo nguyên và xavan. Khu sinh học phụ thuộc cả nhiệt độ lẫn lượng mưa, nên hai nơi cùng vĩ độ có thể là rừng hoặc sa mạc.

**Tháp năng lượng đáy rộng, đỉnh hẹp (Đ).** Lindeman (1942) đặt nền cho cách nhìn hệ sinh thái theo dòng năng lượng qua các bậc dinh dưỡng: ở mỗi bậc, phần lớn năng lượng mất đi qua hô hấp và phần không được ăn, nên tháp năng lượng không thể lộn ngược.

**Khuếch đại sinh học (ĐG, đúng với chất bền và khó đào thải).** Khuếch đại sinh học (biomagnification) là hiện tượng nồng độ một chất trong cơ thể sinh vật tăng dần theo bậc dinh dưỡng. Bằng chứng thực địa kinh điển là DDT: Woodwell et al. (1967) đo dư lượng DDT ở vùng đầm lầy muối bờ nam Long Island (Hoa Kỳ) và thấy nồng độ tăng hơn ba bậc độ lớn, từ 0,04 ppm ở sinh vật phù du (plankton) đến 75 ppm ở một con mòng biển.

Với thuỷ ngân, Lavoie et al. (2013) tổng hợp 69 nghiên cứu về 205 lưới thức ăn thuỷ sinh và đo mức khuếch đại bằng độ dốc khuếch đại dinh dưỡng (trophic magnification slope, TMS): độ dốc hồi quy giữa log₁₀ nồng độ thuỷ ngân và δ¹⁵N, một chỉ số đồng vị tăng theo bậc dinh dưỡng. TMS của methylmercury trung bình 0,24 ± 0,08 (dao động 0,08–0,53), cao gấp khoảng 1,5 lần thuỷ ngân tổng (0,16 ± 0,11).

![Nồng độ tương đối dự đoán từ độ dốc trung bình của Lavoie et al](/vault-assets/bv-26-tong-on-va-meo-lam-bai-2-511a2961.webp)
*Hình 2. Nồng độ tương đối dự đoán từ độ dốc trung bình của Lavoie et al. (2013): với TMS = 0,24, nồng độ methylmercury tăng khoảng 83 lần khi δ¹⁵N tăng 8‰; với TMS = 0,16 của thuỷ ngân tổng, khoảng 19 lần. Đường minh hoạ phương trình, không phải dữ liệu đo.*

Điều kiện ngầm của mẹo là chất phải bền và khó đào thải. Kelly et al. (2007) cho thấy một số chất kị nước vừa phải không khuếch đại trong lưới thức ăn thuỷ sinh nhưng khuếch đại mạnh trong lưới thức ăn có động vật thở khí, kể cả người, vì chúng khó thải qua hơi thở. Khuếch đại sinh học vì vậy phụ thuộc cả tính chất của chất lẫn cấu trúc lưới thức ăn.

**"Nhiều ổ sinh thái hẹp: rừng nhiệt đới" (ĐG).** Rừng mưa nhiệt đới có rất nhiều loài sống chung, nên mỗi loài thường chuyên hoá vào một phần nguồn sống hẹp; đây là xu hướng, không phải quy luật cho mọi loài.

## 11. Chọn giống và thực hành kính hiển vi

"Lai khác dòng tạo ưu thế lai" là **Đ** về hiện tượng: con lai F1 giữa hai dòng thuần thường vượt bố mẹ ở một số tính trạng (xem [ứng dụng di truyền học vào chọn giống](/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)).

Với kính hiển vi quang học, độ phóng đại tổng bằng thị kính nhân vật kính (**Đ**): thị kính ×10 với vật kính ×40 cho 400 lần. Vật kính ×100 ít dùng ở phổ thông vì là vật kính dầu, phải nhỏ dầu soi giữa lam kính và vật kính. Bài về [phôi cá ngựa vằn](/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/) là một ví dụ dùng kính hiển vi trong nghiên cứu thật.

## 12. Ôn tập dựa trên khoa học học tập

Kết quả trên gợi ý nên học gì: quy tắc kèm điều kiện và phản ví dụ. Khoa học học tập cho biết nên ôn thế nào.

**Truy hồi (retrieval practice).** Roediger và Karpicke (2006) cho sinh viên đọc một đoạn văn rồi hoặc đọc lại, hoặc làm bài kiểm tra nhớ lại. Kiểm tra sau 5 phút, nhóm đọc lại nhớ tốt hơn; ở bài kiểm tra sau 2 ngày và 1 tuần, nhóm làm bài kiểm tra nhớ tốt hơn rõ. Meta-analysis của Adesope et al. (2017) củng cố kết luận rằng tự kiểm tra giúp học tốt hơn nhiều cách ôn khác.

**Ôn giãn cách (spaced practice).** Cepeda et al. (2006) tổng hợp 839 đánh giá trong 317 thí nghiệm và thấy chia thời gian ôn thành nhiều lần cách nhau giúp nhớ tốt hơn học dồn; phần lớn dữ liệu đến từ nhiệm vụ ghi nhớ từ ngữ. Dunlosky et al. (2013) đánh giá mười kỹ thuật học tập và xếp practice testing cùng distributed practice vào mức hữu ích cao.

<div class="callout callout-example">
<p class="callout-title">Thẻ ôn ba mặt</p>

Mặt 1: quy tắc ("bố mẹ bình thường, con bệnh ⇒ gen lặn").
Mặt 2: điều kiện áp dụng (một gen, độ thấm hoàn toàn, không có đột biến mới).
Mặt 3: một phản ví dụ (achondroplasia: bệnh trội, hơn 80% là đột biến mới).
Ôn theo lịch giãn cách, tự trả lời trước khi lật thẻ.

</div>

## 13. Bảng tổng hợp và kết luận

**Bảng 6.** 35 mẹo và mức xếp

| Mẹo | Mức |
|---|---|
| Thang 11 → 30 → 300 → 700 → 1400 nm | LT (30 nm) / ĐG |
| Nucleosome 146 cặp nucleotide, chưa đến 2 vòng, 8 histone | Đ |
| Okazaki nhân sơ dài hơn nhân thực | Đ |
| DNA ti thể nhân đôi độc lập với nhân | Đ |
| Không phân bào thì không nhân đôi | ĐG |
| Phiên mã, dịch mã đồng thời ở nhân sơ | Đ |
| Met, Trp mỗi loại một bộ ba | ĐG |
| Số bộ ba $n^3$; bộ ba mã hoá = $n^3$ − bộ ba kết thúc | ĐG |
| Phép lai 1–9 (Bảng 3) | Đ |
| Ab/aB × Ab/ab có hoán vị → 7 KG / 4 KH | ĐG |
| Số nhóm liên kết = $n$ | ĐG |
| Ab/aB, đời con không có aabb ⇒ liên kết hoàn toàn | Đ |
| Một tế bào sinh tinh có trao đổi chéo → 1:1:1:1 | Đ |
| Trao đổi đoạn tương đồng / không tương đồng | Đ |
| Đột biến nhiễm sắc thể đổi số gen, đột biến gen thì không | Đ |
| Không phân li ở đỉnh sinh trưởng → thể khảm | Đ |
| Alen lặn có hại không bị loại hoàn toàn | Đ |
| Alen trội có hại bị loại hoàn toàn | S |
| Vi khuẩn đơn bội: trội, lặn bị đào thải như nhau | Đ |
| Bố mẹ không bệnh, con bệnh ⇒ lặn | ĐG |
| Bố mẹ bệnh, con không bệnh ⇒ trội | Đ |
| Bố bệnh → mọi con gái bệnh ⇒ trội X; mẹ bệnh → mọi con trai bệnh ⇒ lặn X | ĐG |
| Bệnh lặn, bố bình thường, con gái bệnh ⇒ nhiễm sắc thể thường | Đ |
| Bố bệnh → mọi con trai bệnh ⇒ Y | ĐG |
| HbS: thay một cặp base ở bộ ba số 6, Glu → Val | Đ (ghi rõ mạch) |
| Phenylketon niệu: thiếu enzyme chuyển Phe → Tyr | Đ |
| Phản xạ áp thụ quan | Đ |
| Hở van nhĩ thất → suy tim | ĐG |
| O của O₂ đi vào H₂O | Đ |
| Chuỗi khu sinh học từ cực về xích đạo | ĐG |
| Tháp năng lượng đáy rộng, đỉnh hẹp | Đ |
| Khuếch đại sinh học theo bậc dinh dưỡng | ĐG |
| Nhiều ổ sinh thái hẹp: rừng nhiệt đới | ĐG |
| Lai khác dòng → ưu thế lai | Đ |
| Độ phóng đại = thị kính × vật kính | Đ |

Trong 35 mẹo, 21 xếp Đ, 12 xếp ĐG, 1 xếp LT (một phần, ở bậc sợi 30 nm) và 1 xếp S. Mẹo làm bài Sinh học phần lớn đáng tin trong phạm vi đề thi. Chỗ cần cảnh giác không phải mẹo sai, mà là mẹo đúng nhưng thiếu điều kiện: giới nào hoán vị, alen có biểu hiện đầy đủ không, có đột biến mới không, chất có bền không, đọc mạch nào trước.

Hai thói quen giúp dùng mẹo an toàn. Một là học quy tắc kèm điều kiện và một phản ví dụ, ôn bằng tự kiểm tra và giãn cách. Hai là khi nghi ngờ một bảng tra cứu, tự liệt kê lại bằng giấy bút hay vài chục dòng code như ở mục 5, thay vì học thuộc thêm một bảng nữa. Các bài chuyên đề của series *Kiến thức chung – Sinh học phổ thông* nằm trong [mục lục series](/topics/kien-thuc-chung/).

## Tài liệu tham khảo

Adesope, O. O., Trevisan, D. A., & Sundararajan, N. (2017). Rethinking the use of tests: A meta-analysis of practice testing. *Review of Educational Research, 87*(3), 659–701. https://doi.org/10.3102/0034654316689306

Agrawal, A. F., & Whitlock, M. C. (2012). Mutation load: The fitness of individuals in populations where deleterious alleles are abundant. *Annual Review of Ecology, Evolution, and Systematics, 43*, 115–135. https://doi.org/10.1146/annurev-ecolsys-110411-160257

Balakrishnan, L., & Bambara, R. A. (2013). Okazaki fragment metabolism. *Cold Spring Harbor Perspectives in Biology, 5*(2), a010173. https://doi.org/10.1101/cshperspect.a010173

Barrell, B. G., Bankier, A. T., & Drouin, J. (1979). A different genetic code in human mitochondria. *Nature, 282*(5735), 189–194. https://doi.org/10.1038/282189a0

Benarroch, E. E. (2008). The arterial baroreflex: Functional organization and involvement in neurologic disease. *Neurology, 71*(21), 1733–1738. https://doi.org/10.1212/01.wnl.0000335246.93495.92

Blau, N., van Spronsen, F. J., & Levy, H. L. (2010). Phenylketonuria. *The Lancet, 376*(9750), 1417–1427. https://doi.org/10.1016/S0140-6736(10)60961-0

Bogenhagen, D., & Clayton, D. A. (1977). Mouse L cell mitochondrial DNA molecules are selected randomly for replication throughout the cell cycle. *Cell, 11*(4), 719–727. https://doi.org/10.1016/0092-8674(77)90286-0

Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin, 132*(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354

Cooper, D. N., Krawczak, M., Polychronakos, C., Tyler-Smith, C., & Kehrer-Sawatzki, H. (2013). Where genotype is not predictive of phenotype: Towards an understanding of the molecular basis of reduced penetrance in human inherited disease. *Human Genetics, 132*(10), 1077–1130. https://doi.org/10.1007/s00439-013-1331-2

Davey, C. A., Sargent, D. F., Luger, K., Maeder, A. W., & Richmond, T. J. (2002). Solvent mediated interactions in the structure of the nucleosome core particle at 1.9 Å resolution. *Journal of Molecular Biology, 319*(5), 1097–1113. https://doi.org/10.1016/S0022-2836(02)00386-8

Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques: Promising directions from cognitive and educational psychology. *Psychological Science in the Public Interest, 14*(1), 4–58. https://doi.org/10.1177/1529100612453266

Edgar, B. A., & Orr-Weaver, T. L. (2001). Endoreplication cell cycles: More for less. *Cell, 105*(3), 297–306. https://doi.org/10.1016/S0092-8674(01)00334-8

Eltsov, M., MacLellan, K. M., Maeshima, K., Frangakis, A. S., & Dubochet, J. (2008). Analysis of cryo-electron microscopy images does not support the existence of 30-nm chromatin fibers in mitotic chromosomes in situ. *Proceedings of the National Academy of Sciences, 105*(50), 19732–19737. https://doi.org/10.1073/pnas.0810057105

Elzanowski, A., & Ostell, J. (n.d.). *The genetic codes*. National Center for Biotechnology Information. Truy cập ngày 8/12/2026, từ https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?chapter=tgencodes

Finch, J. T., & Klug, A. (1976). Solenoidal model for superstructure in chromatin. *Proceedings of the National Academy of Sciences, 73*(6), 1897–1901. https://doi.org/10.1073/pnas.73.6.1897

Haldane, J. B. S. (1935). The rate of spontaneous mutation of a human gene. *Journal of Genetics, 31*(3), 317–326. https://doi.org/10.1007/BF02982403

Horton, W. A., Hall, J. G., & Hecht, J. T. (2007). Achondroplasia. *The Lancet, 370*(9582), 162–172. https://doi.org/10.1016/S0140-6736(07)61090-3

Ingram, V. M. (1957). Gene mutations in human haemoglobin: The chemical difference between normal and sickle cell haemoglobin. *Nature, 180*(4581), 326–328. https://doi.org/10.1038/180326a0

Kato, G. J., Piel, F. B., Reid, C. D., Gaston, M. H., Ohene-Frempong, K., Krishnamurti, L., Smith, W. R., Panepinto, J. A., Weatherall, D. J., Costa, F. F., & Vichinsky, E. P. (2018). Sickle cell disease. *Nature Reviews Disease Primers, 4*, 18010. https://doi.org/10.1038/nrdp.2018.10

Kelly, B. C., Ikonomou, M. G., Blair, J. D., Morin, A. E., & Gobas, F. A. P. C. (2007). Food web-specific biomagnification of persistent organic pollutants. *Science, 317*(5835), 236–239. https://doi.org/10.1126/science.1138275

Kirchheim, H. R. (1976). Systemic arterial baroreceptor reflexes. *Physiological Reviews, 56*(1), 100–177. https://doi.org/10.1152/physrev.1976.56.1.100

Lavoie, R. A., Jardine, T. D., Chumchal, M. M., Kidd, K. A., & Campbell, L. M. (2013). Biomagnification of mercury in aquatic food webs: A worldwide meta-analysis. *Environmental Science & Technology, 47*(23), 13385–13394. https://doi.org/10.1021/es403103t

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

Luger, K., Mäder, A. W., Richmond, R. K., Sargent, D. F., & Richmond, T. J. (1997). Crystal structure of the nucleosome core particle at 2.8 Å resolution. *Nature, 389*(6648), 251–260. https://doi.org/10.1038/38444

Miller, O. L., Hamkalo, B. A., & Thomas, C. A. (1970). Visualization of bacterial genes in action. *Science, 169*(3943), 392–395. https://doi.org/10.1126/science.169.3943.392

National Center for Biotechnology Information. (n.d.). *NM_000518.5(HBB):c.20A>T (p.Glu7Val)* (ClinVar VCV000015333). Truy cập ngày 8/12/2026, từ https://www.ncbi.nlm.nih.gov/clinvar/variation/15333/

Nishino, Y., Eltsov, M., Joti, Y., Ito, K., Takata, H., Takahashi, Y., Hihara, S., Frangakis, A. S., Imamoto, N., Ishikawa, T., & Maeshima, K. (2012). Human mitotic chromosomes consist predominantly of irregularly folded nucleosome fibres without a 30-nm chromatin structure. *The EMBO Journal, 31*(7), 1644–1653. https://doi.org/10.1038/emboj.2012.35

Okazaki, R., Okazaki, T., Sakabe, K., Sugimoto, K., & Sugino, A. (1968). Mechanism of DNA chain growth. I. Possible discontinuity and unusual secondary structure of newly synthesized chains. *Proceedings of the National Academy of Sciences, 59*(2), 598–605. https://doi.org/10.1073/pnas.59.2.598

Ou, H. D., Phan, S., Deerinck, T. J., Thor, A., Ellisman, M. H., & O'Shea, C. C. (2017). ChromEMT: Visualizing 3D chromatin structure and compaction in interphase and mitotic cells. *Science, 357*(6349), eaag0025. https://doi.org/10.1126/science.aag0025

Pauling, L., Itano, H. A., Singer, S. J., & Wells, I. C. (1949). Sickle cell anemia, a molecular disease. *Science, 110*(2865), 543–548. https://doi.org/10.1126/science.110.2865.543

Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Smith, D. J., & Whitehouse, I. (2012). Intrinsic coupling of lagging-strand synthesis to chromatin assembly. *Nature, 483*(7390), 434–438. https://doi.org/10.1038/nature10895

Sturtevant, A. H. (1925). The effects of unequal crossing over at the Bar locus in *Drosophila*. *Genetics, 10*(2), 117–147. https://doi.org/10.1093/genetics/10.2.117

Woodwell, G. M., Wurster, C. F., & Isaacson, P. A. (1967). DDT residues in an East Coast estuary: A case of biological concentration of a persistent insecticide. *Science, 156*(3776), 821–824. https://doi.org/10.1126/science.156.3776.821
