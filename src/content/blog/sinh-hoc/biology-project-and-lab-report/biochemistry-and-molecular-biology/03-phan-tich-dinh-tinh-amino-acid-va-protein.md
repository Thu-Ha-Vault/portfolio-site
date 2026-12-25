---
title: >-
  Phản ứng màu của protein: vì sao lòng trắng trứng dương tính, gelatin thì
  không
type: article
tags:
  - article
  - biology
  - biochemistry
  - protein-chemistry
  - amino-acid-analysis
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Phân tích định tính
  amino acid và protein.md
url: /blog/phan-tich-dinh-tinh-amino-acid-va-protein/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
translationUrl: /en/blog/phan-tich-dinh-tinh-amino-acid-va-protein/
translationTitle: 'Protein color tests: why egg white turns positive and gelatin does not'
description: >-
  Sáu phản ứng màu của protein dò nhóm chức nào, vì sao gelatin âm tính: thành
  phần amino acid tính từ UniProt, cơ chế và phương pháp định lượng.
isIndex: false
---
Sáu phản ứng màu kinh điển của protein (biuret, ninhydrin, acid nitrơ, xanthoprotein, Hopkins–Cole và phép thử chì acetate) thực chất dò từng nhóm chức: liên kết peptide, nhóm amino tự do, vòng thơm, vòng indole của tryptophan, lưu huỳnh của cysteine. Kết quả của mỗi phép thử vì thế tuỳ vào thành phần amino acid của mẫu. Đếm trên trình tự UniProt, chuỗi collagen type I trưởng thành (nguồn của gelatin) có 0 tryptophan, 0 cysteine và chỉ 0,41 mol% tyrosine, trong khi lòng trắng trứng có khoảng 0,94% tryptophan, 2,74% tyrosine và 3,29% cysteine. Bài dành cho sinh viên và người dạy thực hành hoá sinh: đọc mười quan sát của một buổi thực hành theo thành phần đó, giải thích cơ chế từng phản ứng và nối chúng với các phương pháp định lượng như Lowry, BCA, Van Slyke và máy phân tích amino acid.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Mỗi phản ứng màu trả lời một câu hỏi về nhóm chức: biuret hỏi liên kết peptide, ninhydrin và acid nitrơ hỏi nhóm amino bậc 1, xanthoprotein hỏi vòng thơm, Hopkins–Cole hỏi vòng indole, chì acetate hỏi lưu huỳnh của cysteine.
- Chuỗi collagen type I trưởng thành không có Trp và Cys; mọi Trp và Cys trên hai gene collagen I đều nằm ở signal peptide và propeptide, những đoạn bị cắt bỏ trong quá trình tổng hợp và trước khi sợi collagen hình thành.
- Gelatin âm tính với xanthoprotein vì gốc thơm quá ít, dù vẫn có: Tyr chiếm 0,41% và Phe 1,33% số gốc.
- Các phương pháp định lượng sinh ra từ phản ứng màu (Lowry, BCA) thừa hưởng sự phụ thuộc vào thành phần, nên protein chuẩn phải gần giống mẫu.

</div>

## Tóm tắt

Câu hỏi: kết quả dương tính hay âm tính của sáu phản ứng màu có giải thích được bằng thành phần amino acid thật của mẫu không. Dữ liệu là mười quan sát từ một buổi thực hành hoá sinh, đối chiếu với thành phần tính từ trình tự UniProt của bốn protein chính trong lòng trắng trứng và hai chuỗi collagen type I bò (chỉ phần chuỗi trưởng thành). Tính theo số gốc, lòng trắng trứng (trung bình có trọng số) có Trp 0,94%, Tyr 2,74%, Phe 4,52%, Cys 3,29% và Met 3,24%; collagen I có Trp 0, Cys 0, Tyr 0,41%, Phe 1,33% và Met 0,57%. Cả mười quan sát đều nhất quán với các con số này. Gelatin âm tính với Hopkins–Cole vì collagen không có Trp; âm tính với xanthoprotein là do ngưỡng, vì collagen vẫn có Tyr và Phe.

## 1. Phản ứng màu dò nhóm chức, không dò protein

### 1.1. Ba nhóm đối tượng

Sáu phản ứng trong bài chia thành ba nhóm theo thứ chúng nhận ra. Biuret nhận ra liên kết peptide. Ninhydrin và acid nitrơ nhận ra nhóm amino bậc 1 còn tự do. Xanthoprotein, Hopkins–Cole và phép thử chì acetate nhận ra gốc bên (side chain) của một vài amino acid đặc biệt (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Cấu trúc của 20 amino acid và cách phân loại gốc bên được nhắc lại trong bài [thành phần hoá học của tế bào](/blog/thanh-phan-hoa-hoc-cua-te-bao/).

Một ống âm tính với xanthoprotein không có nghĩa mẫu không chứa protein. Nó chỉ cho biết số vòng thơm trong ống quá ít để mắt thấy màu vàng. Đọc theo nhóm chức thì mọi quan sát ở phần sau đều quy về một câu hỏi: mẫu có bao nhiêu nhóm chức đó.

**Bảng 1.** Nhóm chức mà mỗi phản ứng dò

| Phản ứng | Thuốc thử chính | Nhóm chức được dò | Màu dương tính |
|---|---|---|---|
| Biuret | Cu²⁺ trong NaOH | liên kết peptide (ít nhất hai) | tím |
| Ninhydrin | ninhydrin, đun hoặc sấy | nhóm amino bậc 1; imino acid cho màu khác | tím (proline: vàng) |
| Acid nitrơ | NaNO₂ + acetic acid | nhóm amino bậc 1 béo | bọt khí N₂ |
| Xanthoprotein | HNO₃ đặc, sau đó kiềm | vòng thơm (Tyr, Trp, Phe) | vàng, chuyển cam trong kiềm |
| Hopkins–Cole | glyoxylic acid + H₂SO₄ đặc | vòng indole của Trp | vòng tím ở mặt phân cách |
| Chì acetate | NaOH đun sôi, rồi Pb²⁺ | lưu huỳnh của Cys và cystine | tủa đen PbS |

### 1.2. Từ phản ứng màu đến phương pháp đo

Phản ứng màu là công cụ phân tích protein đầu tiên, có trước sắc ký và khối phổ rất lâu. Năm 1901, Hopkins và Cole chỉ ra rằng chất gây màu trong phản ứng Adamkiewicz là glyoxylic acid lẫn trong acetic acid (Hopkins & Cole, 1901a), rồi tách được từ dịch thuỷ phân protein bằng trypsin chính sản phẩm phản ứng với nó: tryptophan (Hopkins & Cole, 1901b). Ruhemann mô tả ninhydrin năm 1910 (Ruhemann, 1910; Friedman, 2004); Van Slyke (1911) biến phản ứng với acid nitrơ thành phép đo thể tích khí; Gornall và cộng sự (1949) chuẩn hoá biuret để đo protein huyết thanh. Về sau, nhiều phản ứng trong số này sinh ra một phương pháp định lượng, có thể gọi là hậu duệ của chúng (Hình 1).

![Các mốc chính từ phản ứng màu đến phương pháp định lượng protein và amino acid](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-1-b118ccb3.webp)
*Hình 1. Các mốc chính từ phản ứng màu đến phương pháp định lượng protein và amino acid. Năm lấy theo các bài gốc được trích.*

Ngày nay protein được nhận diện chủ yếu bằng điện di và khối phổ ([điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/), [proteomics](/blog/proteomics-va-cau-truc-protein/)), nhưng logic không đổi. Người ta đo một tính chất hoá học rồi suy ra thành phần.

### 1.3. Vì sao so lòng trắng trứng với gelatin

Lòng trắng trứng và gelatin tạo thành một cặp đối chứng có sẵn trong bếp. Trong lòng trắng trứng, ovalbumin chiếm khoảng 54% protein, ovotransferrin 12%, ovomucoid 11%, ovomucin và lysozyme mỗi loại 3,5% (Abeyrathne et al., 2013). Gelatin là collagen đã bị biến tính và thuỷ phân một phần. Ba chuỗi của collagen quấn chặt vào nhau, chặt đến mức chỉ Gly vừa chỗ ở mọi vị trí thứ ba, nên trình tự lặp lại theo khuôn Xaa-Yaa-Gly; collagen type I là dị trimer gồm hai chuỗi α1(I) và một chuỗi α2(I) (Shoulders & Raines, 2009). Khoảng 22% số gốc trong chuỗi collagen người là Pro hoặc hydroxyproline (Hyp), và ProHypGly là bộ ba hay gặp nhất, chiếm 10,5% (Shoulders & Raines, 2009).

Cặp mẫu này đặt ra năm câu hỏi:

1. Gelatin âm tính với xanthoprotein vì không có gốc thơm, hay vì dưới ngưỡng phát hiện?
2. Chì acetate phát hiện amino acid chứa lưu huỳnh nào? Methionine có cho PbS không?
3. Vì sao lòng trắng trứng chỉ cho màu tím nhạt với ninhydrin?
4. Bọt khí trong ống glycine với acid nitrơ có chắc là N₂ từ glycine không?
5. Mỗi phản ứng đã thành phương pháp định lượng nào, và bị nhiễu bởi gì?

## 2. Vật liệu và phương pháp

### 2.1. Sáu phản ứng trong buổi thực hành

Bộ dữ liệu là kết quả một buổi thực hành hoá sinh của sinh viên, với quy trình trong Bảng 2.

**Bảng 2.** Quy trình sáu phản ứng

| Phản ứng | Mẫu | Quy trình |
|---|---|---|
| Biuret | urea tinh thể; lòng trắng trứng 1% | Ống 1: đun chảy urea thành biuret, thêm 2 ml NaOH 10% và 1–2 giọt CuSO₄ 1%. Ống 2: 3 ml lòng trắng trứng + 1 ml NaOH 10% + CuSO₄ |
| Ninhydrin | lòng trắng trứng 1%; proline 1% | nhỏ mẫu lên giấy lọc, thêm ninhydrin 1% trong acetone 95%, sấy khô |
| Acid nitrơ | glycine 0,5% | 1 ml NaNO₂ 10% + 2 ml acetic acid 2N + 0,5 ml glycine |
| Xanthoprotein | lòng trắng trứng 1%; gelatin 1% | 3 ml mẫu + 1 ml HNO₃ đặc, đun sôi, để nguội, thêm NH₄OH đặc |
| Hopkins–Cole (Adamkiewicz) | lòng trắng trứng 5%; gelatin 1% | (a) mẫu + acetic acid đặc có vết glyoxylic acid + CuSO₄, nhỏ H₂SO₄ đặc theo thành ống; (b) biến thể sucrose 1% + CuSO₄ 5% + H₂SO₄ đặc |
| Chì acetate (Folia) | lòng trắng trứng 1% | 2 ml mẫu + 2 ml NaOH 10%, đun sôi, thêm chì acetate 1% |

Khi đun chảy, hai phân tử urea ngưng tụ thành biuret và giải phóng NH₃; ống biuret là đối chứng dương. Ở phép thử ninhydrin, giấy lọc được cầm bằng kẹp. Da tay có amino acid, đủ để in lên giấy một dấu vân tay màu tím.

Bộ dữ liệu có ba giới hạn. Mỗi ống chỉ làm một lần và màu được đọc bằng mắt. Không có ống trắng thuốc thử. Gelatin chỉ được thử với xanthoprotein và Hopkins–Cole. Vì vậy bài không suy ra nồng độ từ màu, và mọi kết luận về gelatin ở các phản ứng chưa thử chỉ là dự đoán.

### 2.2. Tính thành phần amino acid từ UniProt

Trình tự được lấy từ UniProtKB qua REST API ngày 25/12/2026 (UniProt Consortium, 2025, 2026). Lòng trắng trứng được xấp xỉ bằng bốn protein: ovalbumin P01012 (chuỗi 2–386, Met1 bị cắt), ovotransferrin P02789 (20–705), ovomucoid P01005 (25–210) và lysozyme C P00698 (19–147). Collagen type I bò gồm COL1A1 P02453 (chuỗi 162–1217) và COL1A2 P02465 (chuỗi 80–1117). Ranh giới chuỗi trưởng thành lấy từ mục "Chain" của UniProt, tức là đã bỏ signal peptide và propeptide.

Với mỗi chuỗi, mol% của một amino acid bằng số gốc của amino acid đó chia cho độ dài chuỗi:

$$\text{mol\%}_X = \frac{n_X}{L} \times 100$$

Lòng trắng trứng được tính bằng trung bình có trọng số theo tỉ lệ 54 : 12 : 11 : 3,5 của bốn protein (Abeyrathne et al., 2013). Collagen I được tính theo thành phần của phân tử ba chuỗi, hai α1 và một α2, nên tổng số gốc là $2 \times 1056 + 1038 = 3150$.

```mermaid
flowchart TB
    A["UniProtKB REST<br/>6 mục, truy xuất 25/12/2026"] --> B["Cắt chuỗi trưởng thành<br/>theo mục Chain"]
    B --> C["Đếm gốc W, Y, F, C, M<br/>→ mol%"]
    C --> D["Lòng trắng trứng: trung bình trọng số<br/>Collagen I: 2α1 + α2"]
    D --> E["Đối chiếu với kết quả màu"]
```

Đoạn code dưới đây tái tạo phép tính cho collagen I. Hàm `mol_percent` được thử trước trên một chuỗi ngắn tự đặt để kiểm tra cách đếm.

```python
import json
import urllib.request

def mol_percent(seq, residues="WYFCM"):
    """mol% của từng gốc trong một chuỗi amino acid."""
    n = len(seq)
    return {aa: round(100 * seq.count(aa) / n, 2) for aa in residues}

def mature_chain(acc, start, end):
    """Tải trình tự từ UniProt REST, cắt lấy chuỗi trưởng thành (vị trí tính từ 1)."""
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.json?fields=sequence"
    with urllib.request.urlopen(url) as r:
        seq = json.load(r)["sequence"]["value"]
    return seq[start - 1:end]

# Thử trên chuỗi ngắn tự đặt: 20 gốc, có 1 W, 1 Y, 1 F, 2 C, 0 M
print(mol_percent("GPPGAPGWCYGPFGCPGEKG"))
# {'W': 5.0, 'Y': 5.0, 'F': 5.0, 'C': 10.0, 'M': 0.0}

a1 = mature_chain("P02453", 162, 1217)   # collagen α1(I) bò
a2 = mature_chain("P02465", 80, 1117)    # collagen α2(I) bò
print(len(a1), len(a2), mol_percent(a1 + a1 + a2))   # trimer 2α1 + α2
# 1056 1038 {'W': 0.0, 'Y': 0.41, 'F': 1.33, 'C': 0.0, 'M': 0.57}
```

Để kiểm tra Trp và Cys nằm ở đâu, phép đếm được lặp lại trên trình tự COL1A1 và COL1A2 toàn chiều dài, kể cả signal peptide và propeptide.

### 2.3. Ba cách xếp loại kết quả

Mỗi quan sát được xếp vào một trong ba loại. *Khớp* là khi kết quả đúng như thành phần dự đoán, kể cả trường hợp âm tính vì nhóm chức vắng mặt hoàn toàn. *Bị giới hạn bởi ngưỡng* là khi nhóm chức có mặt nhưng ít; lúc đó âm tính chỉ cho biết lượng nhóm chức nằm dưới ngưỡng phát hiện. *Mâu thuẫn* là khi kết quả ngược với thành phần, chẳng hạn gelatin lại dương tính với Hopkins–Cole.

Mol% tính từ trình tự chưa kể biến đổi sau dịch mã (Pro thành Hyp, Lys thành hydroxylysine) và bỏ qua ovomucin cùng các protein nhỏ trong lòng trắng trứng. Nguồn gốc gelatin không được ghi rõ, nên collagen bò được dùng làm đại diện.

## 3. Kết quả

### 3.1. Mười quan sát

**Bảng 3.** Mười quan sát và cách xếp loại (nhóm chức được dò: xem Bảng 1)

| # | Phản ứng | Mẫu | Hiện tượng | Xếp loại |
|---|---|---|---|---|
| 1 | Biuret | biuret (từ urea) | tím hồng | khớp (đối chứng dương) |
| 2 | Biuret | lòng trắng trứng | tím xanh | khớp |
| 3 | Ninhydrin | lòng trắng trứng | tím nhạt | khớp |
| 4 | Ninhydrin | proline | vàng tươi | khớp (imino acid) |
| 5 | Acid nitrơ | glycine | bọt khí không màu | khớp, có lưu ý (mục 4.3) |
| 6 | Xanthoprotein | lòng trắng trứng | vàng khi đun với HNO₃, cam khi thêm kiềm | khớp |
| 7 | Xanthoprotein | gelatin | không đổi màu | bị giới hạn bởi ngưỡng |
| 8 | Hopkins–Cole | lòng trắng trứng | vòng màu ở mặt phân cách hai lớp | khớp |
| 9 | Hopkins–Cole | gelatin | không có hiện tượng | khớp (Trp = 0) |
| 10 | Chì acetate | lòng trắng trứng | dung dịch và tủa nâu đen | khớp |

Lòng trắng trứng dương tính với cả năm phản ứng được thử trên nó; acid nitrơ chỉ được thử với glycine. Không quan sát nào rơi vào loại mâu thuẫn.

### 3.2. Thành phần amino acid tính từ trình tự

**Bảng 4.** Số gốc và mol% của năm amino acid trong chuỗi trưởng thành (UniProtKB, truy xuất 25/12/2026)

| Protein (chuỗi trưởng thành) | Độ dài | Trp | Tyr | Phe | Cys | Met |
|---|---|---|---|---|---|---|
| Ovalbumin P01012 (2–386) | 385 | 3 (0,78%) | 10 (2,60%) | 20 (5,19%) | 6 (1,56%) | 16 (4,16%) |
| Ovotransferrin P02789 (20–705) | 686 | 10 (1,46%) | 21 (3,06%) | 26 (3,79%) | 30 (4,37%) | 11 (1,60%) |
| Ovomucoid P01005 (25–210) | 186 | 0 | 6 (3,23%) | 5 (2,69%) | 18 (9,68%) | 2 (1,08%) |
| Lysozyme C P00698 (19–147) | 129 | 6 (4,65%) | 3 (2,33%) | 3 (2,33%) | 8 (6,20%) | 2 (1,55%) |
| **Lòng trắng trứng, trung bình có trọng số** | – | **0,94%** | **2,74%** | **4,52%** | **3,29%** | **3,24%** |
| Collagen α1(I) bò P02453 (162–1217) | 1056 | 0 | 5 (0,47%) | 13 (1,23%) | 0 | 7 (0,66%) |
| Collagen α2(I) bò P02465 (80–1117) | 1038 | 0 | 3 (0,29%) | 16 (1,54%) | 0 | 4 (0,39%) |
| **Collagen I (2α1 + α2)** | 3150 | **0** | **13 (0,41%)** | **42 (1,33%)** | **0** | **18 (0,57%)** |

Collagen I có Gly 33,05% và Pro 21,90% số gốc (Pro gộp cả những gốc về sau thành Hyp), đúng với khung Xaa-Yaa-Gly: trong chuỗi α1 trưởng thành, 339 trên 352 vị trí thứ ba là Gly.

Về ovalbumin, UniProt ghi gốc Gly ở vị trí 2 (đầu N của chuỗi trưởng thành) bị N-acetyl hoá, và ovalbumin có một cầu disulfide giữa Cys74 và Cys121, nghĩa là 4 trong 6 gốc Cys ở dạng thiol tự do (UniProt Consortium, 2026; Huntington & Stein, 2001).

### 3.3. Trp và Cys của collagen nằm ở đâu

Chuỗi trưởng thành của collagen I không có Trp và Cys. Gene thì có. Trình tự COL1A1 bò toàn chiều dài (1463 gốc) có 6 Trp và 18 Cys; COL1A2 (1364 gốc) có 5 Trp và 9 Cys. Tất cả đều nằm ngoài chuỗi trưởng thành, ở signal peptide và hai propeptide đầu N, đầu C (Hình 2; UniProt Consortium, 2026). Theo chú giải của UniProt, đây là những đoạn bị cắt khỏi chuỗi trong quá trình collagen trưởng thành. Collagen trong da và xương, nguyên liệu làm gelatin, vì thế không còn Trp và Cys.

![Vị trí Trp (tam giác đỏ) và Cys (tam giác xanh lá) trên trình tự collagen type I bò toàn chiều dài](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-2-2d1dc911.webp)
*Hình 2. Vị trí Trp (tam giác đỏ) và Cys (tam giác xanh lá) trên trình tự collagen type I bò toàn chiều dài. Vùng tô xanh lam nhạt là chuỗi trưởng thành theo UniProt (P02453, P02465); không có Trp hay Cys nào nằm trong vùng này.*

### 3.4. So sánh hai mẫu

Lòng trắng trứng giàu hơn collagen ở cả năm gốc (Hình 3). Tính tổng Tyr và Trp, lòng trắng trứng có 3,68% so với 0,41% của collagen, chênh khoảng 9 lần theo số gốc.

![Mol% Trp, Tyr, Phe, Cys và Met trong lòng trắng trứng (trung bình có trọng số của bốn protein) và collagen I bò (2α1 + α2), tính từ chuỗi trưởng thành trên…](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-3-c70a416f.webp)
*Hình 3. Mol% Trp, Tyr, Phe, Cys và Met trong lòng trắng trứng (trung bình có trọng số của bốn protein) và collagen I bò (2α1 + α2), tính từ chuỗi trưởng thành trên UniProt. Ký hiệu trên cột là kết quả của phản ứng tương ứng: ✓ dương tính, ✗ âm tính, ? chưa thử.*

Trong phòng thí nghiệm, dung dịch được pha theo khối lượng, nên so theo gam protein sát với ống nghiệm hơn. Khối lượng gốc trung bình tính từ trình tự là khoảng 110,5 Da cho lòng trắng trứng và 89,7 Da cho collagen I (một phần ba số gốc là Gly). Một gam protein lòng trắng trứng chứa khoảng 0,33 mmol Tyr và Trp; một gam collagen I chứa khoảng 0,046 mmol Tyr, chênh khoảng 7 lần. Dung dịch gelatin 1% (10 g/L) có khoảng 111 mM gốc amino acid, trong đó Tyr khoảng 0,46 mM; vì Hyp nặng hơn Pro, giá trị thật thấp hơn một chút.

## 4. Thảo luận

### 4.1. Biuret: Cu²⁺ bám vào nitrogen của liên kết peptide

Trong kiềm mạnh, nitrogen của nhóm amide trong liên kết peptide mất proton và phối trí với Cu²⁺, tạo phức màu tím hấp thụ cực đại khoảng 540 nm. Phản ứng cần ít nhất hai liên kết peptide, nên amino acid tự do và dipeptide cho kết quả âm tính (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Biuret (NH₂–CO–NH–CO–NH₂) không có liên kết peptide nhưng có hai nhóm amide kề nhau kẹp được Cu²⁺, nên dương tính.

Ống biuret cho tím hồng, ống lòng trắng trứng cho tím xanh. Một cách giải thích là màu phức Cu²⁺ thay đổi theo số nguyên tử nitrogen bám quanh ion đồng, và con số này có thể khác giữa phân tử biuret nhỏ với chuỗi polypeptide dài (xem tổng quan của Sigel & Martin, 1982). Ở mức thực hành, cả hai sắc độ đều được đọc là dương tính. Cu²⁺ trong kiềm cũng là thuốc thử của Fehling và Benedict, nhưng ở đó Cu²⁺ bị đường khử thành Cu₂O (xem [phản ứng định tính monosaccharide](/blog/cac-phan-ung-dinh-tinh-monosaccharide/)). Bước khử Cu²⁺ thành Cu⁺ lại là chìa khoá của Lowry và BCA.

**Từ định tính đến định lượng.** Gornall và cộng sự (1949) chuẩn hoá biuret để đo protein huyết thanh. Lowry và cộng sự (1951) thêm thuốc thử Folin–Ciocalteu sau bước biuret. Thuốc thử này bị khử chủ yếu bởi Tyr và Trp (Lowry et al., 1951; Noble & Bailey, 2009), nên độ nhạy tăng nhưng màu lại tuỳ protein. Ở cùng nồng độ, trypsin cho màu Lowry cao hơn gelatin khoảng 3 lần (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Bảng 4 giải thích được chênh lệch đó: gelatin gần như không có gốc nào khử được thuốc thử Folin. Smith và cộng sự (1985) thay Folin bằng bicinchoninic acid (BCA), chất tạo phức tím đậm với Cu⁺, và cho thấy BCA chịu chất tẩy không ion và muối đệm tốt hơn Lowry. Có điều Cys, Trp, Tyr và cả liên kết peptide đều khử được Cu²⁺, còn màu tổng không phải tổng đơn giản của từng nhóm (Wiechelman et al., 1988). BCA vì thế vẫn phụ thuộc thành phần.

<div class="callout callout-warning">
<p class="callout-title">Chọn protein chuẩn</p>

Lowry và BCA đo nhóm chức, không trực tiếp đo khối lượng protein. Mẫu giàu gelatin đo bằng đường chuẩn dựng từ một protein giàu Tyr và Trp sẽ cho kết quả thấp hơn thật. Protein chuẩn nên có thành phần gần với mẫu.

</div>

### 4.2. Ninhydrin: Ruhemann's purple và màu vàng của proline

Ninhydrin phản ứng với nhóm amino bậc 1 tạo sắc tố tím Ruhemann's purple; ở pH 5,5, mọi amine bậc 1, dù là amino acid, peptide, protein hay ammonia, đều cho cùng sắc tố này. Imino acid như proline và pipecolic acid, nơi nitrogen nằm trong vòng, cho sắc tố khác (Friedman, 2004). Đó là màu vàng tươi của ống proline. Chỉ nhìn màu, ninhydrin đã tách được proline khỏi các amino acid còn lại.

**Vì sao lòng trắng trứng chỉ tím nhạt.** Protein nguyên vẹn có rất ít nhóm amino bậc 1. Mỗi chuỗi chỉ có một đầu N, và đầu N của ovalbumin, protein chiếm hơn nửa lòng trắng trứng, còn bị N-acetyl hoá (UniProt Consortium, 2026; Huntington & Stein, 2001). Nhóm amino còn lại chủ yếu là nhóm ε-amino của Lys, khoảng 5,9% số gốc, tức một nhóm trên khoảng 17 gốc. Màu tím nhạt vì thế có thể đến từ Lys, từ amino acid tự do và từ ammonia lẫn trong mẫu (Friedman, 2004); bộ dữ liệu không cho biết tỉ lệ của từng nguồn.

**Hậu duệ định lượng.** Spackman, Stein và Moore (1958) dựng thiết bị ghi tự động cho sắc ký amino acid. Amino acid được tách trên cột trao đổi ion, rồi trộn với ninhydrin ngay sau cột để đo màu. Máy phân tích amino acid về sau được xây trên nền này.

### 4.3. Acid nitrơ và phương pháp Van Slyke

Acid nitrơ phản ứng với nhóm amino bậc 1 béo:

$$\text{R–NH}_2 + \text{HNO}_2 \rightarrow \text{R–OH} + \text{N}_2 + \text{H}_2\text{O}$$

Mỗi nhóm amino giải phóng một phân tử N₂, và Van Slyke (1911) đo thể tích khí này để định lượng nitrogen amino. Ở 20 °C, nhóm α-amino của amino acid tự nhiên phản ứng hết trong 5 phút; nhóm ε-amino của lysine cần nửa giờ; ammonia cần 1,5–2 giờ; urea cần 8 giờ. Proline và hydroxyproline không giải phóng nitrogen (Van Slyke, 1911).

**Bọt khí có phải N₂ của glycine không.** Có thể, nhưng chỉ nhìn bọt khí thì chưa chứng minh được. Van Slyke (1911) viết rằng acid nitrơ tự phân huỷ trong dung dịch và sinh nitric oxide (NO); thiết bị của ông hấp thụ NO bằng permanganate kiềm rồi mới đo phần N₂ còn lại. Ông cũng ghi rằng sodium nitrite thương mại có tạp chất giải phóng vết N₂ khi bị acid hoá, ví dụ 0,2 ml sau 5 phút và 0,5 ml sau 2 giờ, nên mỗi lô thuốc thử phải được hiệu chỉnh. NO và N₂ đều không màu, nên bọt khí trong ống glycine không loại được phần khí từ chính thuốc thử. Cần thêm hai ống:

1. Ống trắng: NaNO₂ và acetic acid, không có amino acid. Lượng bọt ở ống này là nền.
2. Ống proline: nếu bọt ở ống proline ngang ống trắng, phần bọt dư ở ống glycine mới là N₂ từ nhóm amino.

### 4.4. Xanthoprotein: âm tính do ngưỡng, không phải do vắng mặt

Với HNO₃ đặc, các gốc thơm Tyr, Trp và Phe cho dẫn xuất màu vàng, chuyển sang cam khi thêm kiềm (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Màu đến từ phản ứng nitro hoá vòng thơm; sản phẩm của Tyr là 3-nitrotyrosine, có dải hấp thụ đặc trưng ở 428 nm (Bray & Clarke, 1995). Theo hoá hữu cơ, nhóm –OH hoạt hoá vòng nên Tyr dễ nitro hoá hơn Phe, dù chưa có số liệu đo trực tiếp trong điều kiện ống nghiệm.

**Trả lời câu hỏi 1.** Collagen I có gốc thơm: Tyr 0,41% và Phe 1,33% (Bảng 4); nó chỉ thiếu Trp. Gelatin 1% âm tính vì lượng gốc thơm dễ nitro hoá quá ít để thấy màu, dù amino acid vòng thơm vẫn có mặt. Mỗi gam protein lòng trắng trứng có khoảng 0,33 mmol Tyr và Trp, mỗi gam gelatin chỉ khoảng 0,046 mmol Tyr. Vì xanthoprotein chưa có ngưỡng phát hiện chuẩn, nhận định dưới ngưỡng vẫn chưa thành phép so sánh bằng số. Một dãy nồng độ gelatin (1%, 5%, 10%) sẽ trả lời trực tiếp: nếu gelatin 10% ngả vàng thì âm tính ở 1% đúng là do ngưỡng.

### 4.5. Hopkins–Cole: không có Trp thì không có vòng tím

Phản ứng mang tên Adamkiewicz, người mô tả màu tím khi protein gặp acetic acid và H₂SO₄ đặc; Hopkins và Cole (1901a) cho thấy chất gây màu là glyoxylic acid lẫn trong acetic acid. Vòng indole của Trp ngưng tụ với glyoxylic acid trong acid đặc, tạo vòng tím ở mặt phân cách với lớp H₂SO₄ nặng hơn ở dưới. Sucrose đun trong H₂SO₄ đặc bị khử nước thành hydroxymethylfurfural, một aldehyde cũng cho vòng màu với Trp (Phạm Thị Trân Châu & Trần Thị Áng, n.d.).

Chuỗi collagen I trưởng thành có 0 Trp. Ở đây gelatin âm tính là kết quả khớp hoàn toàn, ngưỡng không liên quan. Trp của lòng trắng trứng (0,94%) đến chủ yếu từ ovotransferrin và lysozyme; lysozyme chỉ chiếm 3,5% protein nhưng có 6 Trp trên 129 gốc, còn ovomucoid không có Trp nào. Vì Trp là amino acid thiết yếu, gelatin cũng không thể là nguồn Trp trong khẩu phần.

### 4.6. Chì acetate: phép dò lưu huỳnh của cysteine

Trong NaOH đun sôi, cầu disulfide bị phân huỷ qua β-elimination, sinh persulfide nằm trong cân bằng với ion HS⁻ (Florence, 1980; Nashef et al., 1977). Sulfide gặp Pb²⁺ cho tủa đen:

$$\text{S}^{2-} + \text{Pb}^{2+} \rightarrow \text{PbS}\downarrow$$

Phương trình $\text{RSH} + 2\,\text{NaOH} \rightarrow \text{Na}_2\text{S} + \text{ROH} + \text{H}_2\text{O}$ chỉ là sơ đồ rút gọn; con đường thật đi qua β-elimination và persulfide.

**Trả lời câu hỏi 2.** Lòng trắng trứng có Cys 3,29% số gốc, giàu nhất là ovomucoid với 9,68%, nên tủa nâu đen là kết quả khớp. Ovalbumin có 6 Cys, chỉ 2 tạo cầu disulfide; 4 gốc còn lại là thiol tự do, cũng là nguồn sulfide trong kiềm nóng. Methionine thì khác. Lưu huỳnh của nó nằm trong nhóm thioether (–CH₂–S–CH₃), gắn với carbon γ chứ không phải carbon β như ở cysteine, nên con đường β-elimination không áp dụng được. Các tài liệu hướng dẫn thực hành thường ghi methionine âm tính, song chưa thấy nghiên cứu nào đo trực tiếp điều này. Cách đọc an toàn nhất là coi chì acetate là phép dò Cys và cystine.

<div class="callout callout-note">
<p class="callout-title">Dự đoán cho gelatin</p>

Chuỗi collagen I trưởng thành có Cys = 0 và chỉ 0,57% Met, nên gelatin được dự đoán âm tính với chì acetate. Nếu chỉ được thêm một ống ở lần thực hành sau, nên chọn ống này.

</div>

### 4.7. Từ sáu phản ứng đến các phương pháp định lượng

**Bảng 5.** Phản ứng định tính và hậu duệ định lượng

| Phản ứng gốc | Phương pháp định lượng | Thứ được đo | Phụ thuộc thành phần |
|---|---|---|---|
| Biuret | Biuret huyết thanh (Gornall et al., 1949) | phức Cu²⁺ – liên kết peptide, khoảng 540 nm | chủ yếu theo số liên kết peptide |
| Biuret + Folin | Lowry (Lowry et al., 1951) | thuốc thử Folin bị khử | có: Tyr, Trp; trypsin ≈ 3 lần gelatin |
| Biuret + BCA | BCA (Smith et al., 1985) | phức Cu⁺–BCA | có: Cys, Trp, Tyr, liên kết peptide (Wiechelman et al., 1988) |
| (không dùng đồng) | Bradford (1976) | Coomassie G-250 gắn vào protein | có kiểu nhiễu riêng của thuốc nhuộm (Noble & Bailey, 2009) |
| Ninhydrin | Máy phân tích amino acid (Spackman et al., 1958) | từng amino acid sau sắc ký trao đổi ion | không, vì đo từng amino acid |
| Acid nitrơ | Van Slyke (1911) | thể tích N₂ từ nhóm amino bậc 1 | đếm nhóm amino; proline, Hyp không đóng góp |

Không phương pháp nào đúng cho mọi mẫu (Noble & Bailey, 2009). Lowry và BCA nhạy hơn biuret một phần nhờ dựa vào gốc bên, và cũng vì thế mà chịu ảnh hưởng khi thành phần của mẫu khác chất chuẩn.

### 4.8. Giới hạn và cách thiết kế lại buổi thực hành

Dữ liệu là quan sát một lần, không có ống trắng. Thành phần dựa trên bốn protein đại diện cho lòng trắng trứng và collagen bò đại diện cho gelatin. Các xấp xỉ này không đảo được kết quả: số Trp và Cys bằng 0 trong chuỗi collagen trưởng thành không phụ thuộc vào biến đổi sau dịch mã, và mọi collagen đều có khung Xaa-Yaa-Gly. Nhưng chúng giữ bài ở mức định tính. Nếu thiết kế lại, một buổi thực hành có thể trả lời cả năm câu hỏi với năm thay đổi:

1. Thêm ống trắng thuốc thử cho mỗi phản ứng, đặc biệt là acid nitrơ.
2. Thêm ống proline vào phản ứng acid nitrơ làm đối chứng âm.
3. Thử gelatin với cả sáu phản ứng, nhất là biuret (dự đoán dương tính) và chì acetate (dự đoán âm tính).
4. Dùng dãy nồng độ cho xanthoprotein để ước lượng ngưỡng phát hiện.
5. Chụp ảnh ống nghiệm trên nền trắng cùng thang màu, hoặc đo quang nếu có máy.

Sáu phản ứng này có bản mô phỏng trong [Virtual Lab](/projects/virtual-lab/) để tập trước quy trình.

## 5. Kết luận

Cả mười quan sát đều nhất quán với thành phần tính từ UniProt, không quan sát nào mâu thuẫn. Gelatin âm tính với Hopkins–Cole vì chuỗi collagen I trưởng thành không có Trp; Trp và Cys trên gene collagen chỉ nằm ở signal peptide và propeptide. Với xanthoprotein, gelatin âm tính vì gốc thơm quá ít (Tyr 0,41%, Phe 1,33%), dù vẫn có. Phép thử chì acetate dò lưu huỳnh của cysteine và cystine; gelatin, với Cys = 0, được dự đoán âm tính.

Khi dùng các phương pháp định lượng sinh ra từ phản ứng màu, hãy chọn protein chuẩn có thành phần gần với mẫu, vì Lowry và BCA cũng đọc nhóm chức. Khi dạy hay làm phản ứng định tính, thêm ống trắng và đối chứng âm trước khi kết luận. Và trước khi giải thích một ống âm tính, tra trình tự của protein trên UniProt: vài dòng code như ở mục 2.2 là đủ để biết nhóm chức đó vắng mặt hay chỉ quá ít.

Bài tiếp theo trong chuỗi xét các tính chất vật lý của protein (kết tủa, biến tính, điểm đẳng điện) trong [một số tính chất của protein](/blog/xac-dinh-mot-so-tinh-chat-cua-protein/).

## Câu hỏi thường gặp

**Gelatin có tryptophan không?** Chuỗi collagen type I trưởng thành, nguồn chính của gelatin, không có gốc Trp nào (UniProt P02453, P02465). Trp chỉ có trong signal peptide và propeptide, những đoạn bị cắt bỏ trong quá trình tổng hợp và trước khi sợi collagen hình thành. Vì vậy gelatin âm tính với phản ứng Hopkins–Cole.

**Phép thử chì acetate phát hiện methionine được không?** Phép thử dựa vào việc kiềm nóng giải phóng sulfide từ cysteine và cystine. Methionine là thioether và không đi theo con đường này; các tài liệu thực hành thường ghi nó âm tính, nhưng nên coi đây là điểm cần kiểm chứng thêm.

## Tài liệu tham khảo

Abeyrathne, E. D. N. S., Lee, H. Y., & Ahn, D. U. (2013). Egg white proteins and their potential use in food processing or as nutraceutical and pharmaceutical agents—A review. *Poultry Science, 92*(12), 3292–3299. https://doi.org/10.3382/ps.2013-03391

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Bray, M. R., & Clarke, A. J. (1995). Identification of an essential tyrosyl residue in the binding site of *Schizophyllum commune* xylanase A. *Biochemistry, 34*(6), 2006–2014. https://doi.org/10.1021/bi00006a022

Florence, T. M. (1980). Degradation of protein disulphide bonds in dilute alkali. *Biochemical Journal, 189*(3), 507–520. https://doi.org/10.1042/bj1890507

Friedman, M. (2004). Applications of the ninhydrin reaction for analysis of amino acids, peptides, and proteins to agricultural and biomedical sciences. *Journal of Agricultural and Food Chemistry, 52*(3), 385–406. https://doi.org/10.1021/jf030490p

Gornall, A. G., Bardawill, C. J., & David, M. M. (1949). Determination of serum proteins by means of the biuret reaction. *Journal of Biological Chemistry, 177*(2), 751–766. https://doi.org/10.1016/S0021-9258(18)57021-6

Hopkins, F. G., & Cole, S. W. (1901a). On the proteid reaction of Adamkiewicz, with contributions to the chemistry of glyoxylic acid. *Proceedings of the Royal Society of London, 68*, 21–33. https://doi.org/10.1098/rspl.1901.0008

Hopkins, F. G., & Cole, S. W. (1901b). A contribution to the chemistry of proteids: Part I. A preliminary study of a hitherto undescribed product of tryptic digestion. *The Journal of Physiology, 27*(4–5), 418–428. https://doi.org/10.1113/jphysiol.1901.sp000880

Huntington, J. A., & Stein, P. E. (2001). Structure and properties of ovalbumin. *Journal of Chromatography B: Biomedical Sciences and Applications, 756*(1–2), 189–198. https://doi.org/10.1016/s0378-4347(01)00108-6

Lowry, O. H., Rosebrough, N. J., Farr, A. L., & Randall, R. J. (1951). Protein measurement with the Folin phenol reagent. *Journal of Biological Chemistry, 193*(1), 265–275. https://doi.org/10.1016/S0021-9258(19)52451-6

Nashef, A. S., Osuga, D. T., Lee, H. S., Ahmed, A. I., Whitaker, J. R., & Feeney, R. E. (1977). Effects of alkali on proteins. Disulfides and their products. *Journal of Agricultural and Food Chemistry, 25*(2), 245–251. https://doi.org/10.1021/jf60210a020

Noble, J. E., & Bailey, M. J. A. (2009). Quantitation of protein. *Methods in Enzymology, 463*, 73–95. https://doi.org/10.1016/S0076-6879(09)63008-1

Phạm Thị Trân Châu (Chủ biên), & Trần Thị Áng. (n.d.). *Hoá sinh học* (Tái bản lần thứ mười). Nhà xuất bản Giáo dục Việt Nam.

Ruhemann, S. (1910). CCXII.—Triketohydrindene hydrate. *Journal of the Chemical Society, Transactions, 97*, 2025–2031. https://doi.org/10.1039/ct9109702025

Shoulders, M. D., & Raines, R. T. (2009). Collagen structure and stability. *Annual Review of Biochemistry, 78*, 929–958. https://doi.org/10.1146/annurev.biochem.77.032207.120833

Sigel, H., & Martin, R. B. (1982). Coordinating properties of the amide bond. Stability and structure of metal ion complexes of peptides and related ligands. *Chemical Reviews, 82*(4), 385–426. https://doi.org/10.1021/cr00050a003

Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using bicinchoninic acid. *Analytical Biochemistry, 150*(1), 76–85. https://doi.org/10.1016/0003-2697(85)90442-7

Spackman, D. H., Stein, W. H., & Moore, S. (1958). Automatic recording apparatus for use in chromatography of amino acids. *Analytical Chemistry, 30*(7), 1190–1206. https://doi.org/10.1021/ac60139a006

UniProt Consortium. (2025). UniProt: The Universal Protein Knowledgebase in 2025. *Nucleic Acids Research, 53*(D1), D609–D617. https://doi.org/10.1093/nar/gkae1010

UniProt Consortium. (2026). *UniProtKB entries P01012 (v211), P02789 (v179), P01005 (v174), P00698 (v253), P02453 (v184), P02465 (v186)* [Data set]. Truy xuất ngày 25/12/2026 từ https://rest.uniprot.org/uniprotkb/

Van Slyke, D. D. (1911). A method for quantitative determination of aliphatic amino groups. *Journal of Biological Chemistry, 9*(3), 185–204. https://doi.org/10.1016/S0021-9258(18)91459-6

Wiechelman, K. J., Braun, R. D., & Fitzpatrick, J. D. (1988). Investigation of the bicinchoninic acid protein assay: Identification of the groups responsible for color formation. *Analytical Biochemistry, 175*(1), 231–237. https://doi.org/10.1016/0003-2697(88)90383-1
