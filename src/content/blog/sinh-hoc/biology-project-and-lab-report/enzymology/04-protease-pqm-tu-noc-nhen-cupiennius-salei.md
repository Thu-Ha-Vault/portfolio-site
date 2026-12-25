---
title: 'PQM protease từ nọc nhện Cupiennius salei: bước cắt tạo ra độc tố'
type: article
tags:
  - article
  - biology
  - enzymology
  - protease
  - venom
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Protease PQM từ nọc
  nhện Cupiennius salei.md
url: >-
  /blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
translationUrl: >-
  /en/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/
translationTitle: 'PQM protease from Cupiennius salei venom: the cut that makes a toxin'
description: >-
  PQM protease nọc nhện Cupiennius salei cắt sau Arg của motif PQM để tạo
  neurotoxin hoạt động: bằng chứng cấu trúc, chức năng, bảng tinh sạch.
isIndex: false
---
PQM protease là một serine protease họ S1A có trong nọc nhện *Cupiennius salei*, cắt phía C của Arg trong processing quadruplet motif (PQM) để biến tiền chất neurotoxin bất hoạt thành độc tố hoạt động. Enzyme này được tinh sạch năm 2018 từ 11,5 ml nọc thô, tương đương khoảng 1150 lần vắt nọc, với độ sạch cuối 1097 lần và nồng độ trong nọc chỉ 0,78 ± 0,2 µM, thấp hơn độc tố chính CsTx-1 (1,4–3,3 mM) khoảng một nghìn lần (Langenegger et al., 2018; Kuhn-Nentwig et al., 1994). Hoạt độ tối ưu ở pH 6,0 và mất hoàn toàn khi có AEBSF 10 mM: hai dấu hiệu đặt enzyme vào đúng khoang nọc và đúng nhóm serine protease. Bài tổng quan này dành cho sinh viên enzyme học, người làm sinh học phân tử độc tố và người làm peptide tái tổ hợp; nó đi hết chuỗi bằng chứng từ tinh sạch lượng vết tới tin sinh học, và chỉ rõ chuỗi đó hở ở đâu.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Độc tố nhện được dịch mã ở dạng tiền chất ba khối: signal peptide – propeptide acid – peptide trưởng thành; chỉ bước cắt cuối mới tạo ra độc tố hoạt động.
- PQM là bốn amino acid cuối propeptide với Arg ở vị trí −1 và ít nhất một Glu ở −2, −3 hoặc −4; iPQM có Arg ở vị trí 1 và Glu trong ba residue kế tiếp.
- Bằng chứng định danh gồm bốn lớp: khối phổ (28 kDa, heterodimer), trình tự (bộ ba His80/Asp130/Ser231), ức chế (AEBSF) và đặc hiệu cơ chất.
- Mọi bằng chứng chức năng là in vitro trên peptide tổng hợp; chưa có cấu trúc thực nghiệm, enzyme tái tổ hợp hay hằng số động học.

</div>

## 1. Nọc là một dây chuyền, không phải một chai hoá chất

Nọc nhện không phải một chất độc đơn lẻ. Trong nọc *C. salei*, một loài nhện lang Trung Mỹ được nuôi và vắt nọc trong phòng thí nghiệm suốt nhiều thập niên, phân tích khối phổ phát hiện ít nhất 286 thành phần, trong đó 49 peptide được giải trình tự lần đầu và 30 peptide có đầu C amid hoá (Trachsel et al., 2012). Phần lớn tác dụng độc nằm ở neurotoxin giàu cầu disulfide và cytolytic peptide thẳng mang điện dương. Ranh giới giữa hai nhóm không tuyệt đối. CsTx-1, độc tố chính của loài này, vừa ức chế kênh Ca²⁺ loại L vừa phá màng tế bào nhờ đuôi C cation (Kuhn-Nentwig et al., 2012).

Điểm chung của cả hai nhóm là chúng **không được tổng hợp ở dạng hoạt động**. Ribosome tạo ra một chuỗi dài hơn nhiều, gồm signal peptide dẫn vào mạng lưới nội chất, một propeptide mang điện âm, rồi mới tới phần sẽ thành độc tố. Muốn có độc tố, phải có ai đó cắt (Kozlov et al., 2005; Kozlov & Grishin, 2007).

```mermaid
flowchart TB
    A["mRNA tuyến nọc"] --> B["Prepropeptide<br/>signal + propeptide acid + peptide"]
    B -->|"signal peptidase"| C["Propeptide acid<br/>+ peptide trưởng thành"]
    C -->|"PQM protease"| D["Peptide trưởng thành<br/>+ propeptide bị loại"]
    D -->|"carboxypeptidase, PAM"| E["Độc tố hoạt động"]
```

**Hình 1.** Dây chuyền từ mRNA tới độc tố hoạt động. Bước do PQM protease đảm nhiệm quyết định hoạt tính; bước carboxypeptidase và amid hoá đầu C hoàn tất sản phẩm.

Câu hỏi "ai cắt?" treo hơn mười năm. Motif nhận diện được suy ra từ dữ liệu trình tự: PQM được mô tả năm 2005 (Kozlov et al., 2005), iPQM được bàn trong các công trình 2007–2015 (Kozlov & Grishin, 2007; Dubovskii et al., 2015). Nhưng một motif suy ra từ trình tự chưa phải một enzyme. Suốt thời gian đó, không ai bắt được protease thật sự thực hiện bước cắt trong nọc nhện.

Năm 2018, nhóm của Langenegger làm được điều đó. Con số nguyên liệu cho thấy vì sao phải chờ lâu như vậy: 11,5 ml nọc thô, tương đương khoảng 1150 lần vắt nọc, cho một enzyme có nồng độ ước tính 0,78 ± 0,2 µM trong nọc (Langenegger et al., 2018). Cùng nọc ấy chứa CsTx-1 ở nồng độ 1,4–3,3 mM (Kuhn-Nentwig et al., 1994). Chênh lệch khoảng một nghìn lần: enzyme phải được tách ra khỏi chính những phân tử mà nó tạo ra.

## 2. Kiến trúc tiền chất: signal peptide, propeptide acid, peptide trưởng thành

Tiền chất độc tố nhện có ba khối. Khối đầu là signal peptide, bị signal peptidase cắt ngay khi chuỗi đi vào mạng lưới nội chất. Khối thứ hai là propeptide giàu Asp và Glu, tức mang điện âm. Khối thứ ba là peptide trưởng thành, thường mang điện dương mạnh.

Toạ độ của ba khối này tra được trực tiếp trong UniProt. CsTx-1 (P81694) dài 122 amino acid: signal peptide 1–20, propeptide 21–47, chuỗi trưởng thành 48–121 với Lys121 amid hoá và bốn cầu disulfide nội chuỗi. CsTx-9 (P58604) dài 115 amino acid, cùng kiểu chia: 1–20, 21–47, 48–115. Trường hợp đáng chú ý là CsTx-13 (P83919). Một tiền chất duy nhất sinh ra **hai chuỗi**, chuỗi A ở 48–81 và chuỗi B ở 88–116, ngăn nhau bởi một propeptide trung gian 82–87, với Thr116 amid hoá và hai cầu disulfide liên chuỗi giữ hai mảnh lại với nhau (UniProtKB, mục P81694, P58604, P83919).

**Bảng 1.** Kiến trúc tiền chất của ba độc tố *C. salei* theo toạ độ UniProt

| Tiền chất | Dài (aa) | Signal peptide | Propeptide | Chuỗi trưởng thành | Đặc điểm |
| --- | --- | --- | --- | --- | --- |
| CsTx-1 (P81694) | 122 | 1–20 | 21–47 | 48–121 | Lys121 amid hoá; 4 cầu disulfide nội chuỗi |
| CsTx-9 (P58604) | 115 | 1–20 | 21–47 | 48–115 | 4 cầu disulfide nội chuỗi |
| CsTx-13 (P83919) | 117 | 1–20 | 21–47 | A: 48–81; B: 88–116 | propeptide trung gian 82–87; Thr116 amid hoá; 2 cầu disulfide liên chuỗi |

![Kiến trúc ba tiền chất theo toạ độ UniProt](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-1-fbb5b2d2.webp)

**Hình 2.** Kiến trúc ba tiền chất theo toạ độ UniProt. Mũi tên đỏ là vị trí cắt phía C của Arg trong PQM; ở CsTx-13, ô đỏ nhỏ giữa hai chuỗi là propeptide trung gian 82–87.

Vì sao propeptide lại mang điện âm? Giả thuyết thường được nêu là trung hoà điện tích: peptide trưởng thành mang điện dương mạnh, và nếu nó hoạt động ngay trong tế bào tiết thì chính tuyến nọc sẽ bị tổn thương. Đây là giả thuyết chức năng, chưa có kết quả thực nghiệm trên tiền chất nhện.

Ở động vật có vú, bước cắt tương đương do họ proprotein convertase đảm nhiệm: chín serine protease tiết kiểu subtilisin/kexin, trong đó bảy thành viên (PC1, PC2, furin, PC4, PC5, PACE4, PC7) cắt sau một hoặc một cặp residue base, còn SKI-1 và PCSK9 cắt ở vị trí không base hoặc tác động theo con đường khác (Seidah & Prat, 2012). Chúng làm việc trong bộ máy Golgi và các túi tiết. Nhện thì tiết một serine protease kiểu chymotrypsin thẳng vào nọc và để nó làm việc ở đó (Langenegger et al., 2018). Hai hệ thống hội tụ ở chỗ cùng chọn Arg làm dấu cắt, nhưng khác nhau ở họ enzyme, ở khoang và ở pH (mục 5.2).

## 3. PQM và iPQM: một motif suy ra từ trình tự

**PQM (processing quadruplet motif)** là bốn amino acid cuối propeptide, với **Arg ở vị trí −1** và ít nhất một **Glu** ở vị trí −2, −3 hoặc −4; vị trí cắt nằm phía C của Arg (Kozlov et al., 2005; Langenegger et al., 2018). **iPQM (inverted PQM)** là dạng đảo: **Arg ở vị trí 1** và ít nhất một Glu trong ba amino acid kế tiếp. iPQM gặp ở tiền chất cytolytic peptide và ở vùng nối giữa hai chuỗi của độc tố dị dimer (Kozlov & Grishin, 2007; Dubovskii et al., 2015; Langenegger et al., 2018).

Ba tiền chất ở Bảng 1 cho thấy motif này cụ thể đến mức nào. Propeptide của CsTx-1 kết thúc bằng …FENE**QAR**, của CsTx-9 bằng …LARE**QVR**, của CsTx-13 bằng …IAKE**QVR** (UniProtKB). Hai PQM phổ biến nhất ở loài này là **EQAR** và **EQVR**; theo Langenegger et al. (2018), chúng có mặt trong khoảng 85% transcript mã hoá tiền chất neurotoxin. Con số này trong bài báo dựa trên trao đổi cá nhân chưa công bố, nên hãy đọc như một ước lượng chứ không phải số liệu đã bình duyệt.

Vùng nối hai chuỗi của CsTx-13 là ví dụ cho iPQM: theo toạ độ UniProt, propeptide trung gian 82–87 có trình tự **RSETAR**, tức Arg ở vị trí 1 và Glu ở vị trí 3, đúng định nghĩa iPQM.

Ở đây cần một cảnh báo phương pháp luận. Bốn amino acid là một tín hiệu yếu: quy tắc "Arg ở cuối, Glu ở gần" khớp cả những vị trí không bao giờ bị cắt. Quét ba trình tự tiền chất ở Bảng 1 bằng đúng quy tắc đó cho thấy điều này ngay:

```python
# Trình tự tiền chất lấy từ UniProt (P81694, P58604, P83919)
PRE = {
    "CsTx-1 (P81694)": "MKVLIISAVLFITIFSNISAEIEDDFLEDESFEAEDIIPFFENEQARSCIPKHEECTNDKHNC"
                       "CRKGLFKLKCQCSTFDDESGQPTERCACGRPMGHQAIETGLNIFRGLFKGKKKNKKTKG",
    "CsTx-9 (P58604)": "MKVLVICAVLFLAIFSNSSAETEDDFLEDESFEADDVIPFLAREQVRKDDKNCIPKHHECTND"
                       "KKNCCKKGLTKMKCKCFTVADAKGATSERCACDSSLLQKFGFTGLHIIKGLF",
    "CsTx-13 (P83919)": "MKVLVIFAVLSLVIFSNCSAETDEDFFGEESFEADDIIPFIAKEQVRSDCTLRNHDCTDDRHS"
                        "CCRSKMFKDVCTCFYPSQRSETARAKKELCTCQQPKHLKYIEKGLQKAKDYATG",
}

def pqm_sites(seq):
    """Vị trí Arg có ít nhất một Glu trong ba residue ngay trước (quy tắc PQM)."""
    return [i + 1 for i, aa in enumerate(seq) if aa == "R" and "E" in seq[max(0, i - 3):i]]

for name, seq in PRE.items():
    print(f"{name:18s} {len(seq):3d} aa | Arg: {seq.count('R')} | khớp quy tắc PQM: {pqm_sites(seq)}")
```

```text
CsTx-1 (P81694)    122 aa | Arg: 5 | khớp quy tắc PQM: [47, 88]
CsTx-9 (P58604)    115 aa | Arg: 3 | khớp quy tắc PQM: [47, 92]
CsTx-13 (P83919)   117 aa | Arg: 6 | khớp quy tắc PQM: [47, 87]
```

Vị trí 47 là vị trí cắt thật ở cả ba tiền chất, và ở CsTx-13 thì vị trí 87 cũng là một ranh giới xử lý thật, cuối propeptide trung gian. Nhưng vị trí 88 của CsTx-1 và vị trí 92 của CsTx-9 nằm giữa chuỗi trưởng thành, trong vùng được cầu disulfide khoá chặt, và không có dấu hiệu nào cho thấy chúng bị cắt. Ngay trên ba trình tự ngắn đã có một phần ba số vị trí khớp motif là dương tính giả. Thứ phân biệt chỗ bị cắt với chỗ chỉ trông giống là vị trí trong tiền chất, trạng thái gấp nếp và khả năng tiếp cận của mạch polypeptide.

Một motif như vậy chỉ đáng tin khi có thêm hai thứ: nó được bảo tồn qua nhiều loài ở đúng vị trí chức năng, và có một enzyme cụ thể nhận diện nó. Điều kiện thứ nhất đã có từ trước: ở nhện phễu Úc, signal peptide và vị trí nhận diện protease ở ranh giới propeptide–peptide trưởng thành được bảo tồn trong khi phần còn lại của siêu họ độc tố biến đổi mạnh (Pineda et al., 2014). Điều kiện thứ hai là thứ mà công trình năm 2018 bổ sung.

## 4. Enzyme: bằng chứng cấu trúc

**Khối lượng và dạng tồn tại.** Phân đoạn cuối cho một băng duy nhất hơi dưới 30 kDa trên SDS-PAGE và khối lượng 28 kDa trên MALDI-TOF-MS; cả hai phương pháp đều không phát hiện tạp (Langenegger et al., 2018) (→ [MALDI-TOF MS](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)).

**Heterodimer.** LC-MS trên protein đã khử và alkyl hoá tách ra hai chuỗi. Chuỗi nhẹ có khối lượng monoisotopic 1621,935 Da ở dạng Cys đã carboxyamidomethyl hoá, khớp giá trị lý thuyết 1621,934 Da, có đầu C amid hoá và nối với chuỗi nặng bằng **một** cầu disulfide (Langenegger et al., 2018) (→ [LC-MS/MS](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/), [thuỷ phân protein trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/)).

**Từ cDNA.** Khung đọc mở dài 840 bp mã hoá signal peptide Met1–Gly18, chuỗi nhẹ Lys19–Gln33, spacer Gly34–Arg35 và chuỗi nặng Ile36–Thr280. Transcriptome tuyến nọc cho hai isoform: VSP1_a1 khoảng 90% số read và VSP1_a2 khoảng 10%, khác nhau ở F98Y và D176N đã xác nhận ở mức protein, cùng một thay đổi I100L đồng khối mà khối phổ không phân biệt được (Langenegger et al., 2018).

**Enzyme chế biến tiền chất tự nó cũng là một tiền chất được chế biến.** Từ toạ độ trên, nhóm tác giả đề xuất mô hình trưởng thành sau: tiền chất đơn chuỗi bị cắt sau Arg35, Arg35 bị một exopeptidase loại bỏ, rồi PAM (peptidylglycine α-amidating monooxygenase) dùng Gly34 làm chất cho nhóm amide để amid hoá Gln33 (Langenegger et al., 2018). Đây là **mô hình suy ra từ sản phẩm**, không phải chuỗi phản ứng đã được dựng lại in vitro.

```mermaid
flowchart TB
    A["Tiền chất 280 residue<br/>Met1–Thr280"] -->|"signal peptidase"| B["Lys19–Thr280"]
    B -->|"cắt sau Arg35"| C["Chuỗi nhẹ Lys19–Arg35<br/>+ chuỗi nặng Ile36–Thr280"]
    C -->|"exopeptidase loại Arg35"| D["Chuỗi nhẹ Lys19–Gly34"]
    D -->|"PAM amid hoá Gln33"| E["Heterodimer hoạt động<br/>nối bằng một cầu disulfide"]
```

**Hình 3.** Mô hình trưởng thành của chính PQM protease theo Langenegger et al. (2018). Mô hình này được đề xuất từ khối lượng và trình tự của sản phẩm cuối, chưa được chứng minh trực tiếp.

**Phân loại.** Phân tích chức năng từ trình tự xếp enzyme vào phân họ peptidase **S1A**, với bộ ba xúc tác His80, Asp130, Ser231 và các vị trí gắn cơ chất Asp225, Ala251, Gly253 (Langenegger et al., 2018). Trong hệ MEROPS, S1A nằm trong họ S1 thuộc clan PA, nhóm chymotrypsin (Rawlings et al., 2018). Một lưu ý về tính độc lập của bằng chứng: công cụ nhóm tác giả dùng cho bước "functional analysis" chính là InterPro (Finn et al., 2017). Tra lại InterPro sẽ gặp đúng các mục đó, từ domain trypsin IPR001254, phân họ IPR001314, clan IPR009003, vị trí hoạt động IPR018114 tới Pfam PF00089, nhưng đó là tái lập chú giải ban đầu chứ không phải xác nhận độc lập. Xác nhận độc lập đến từ hoá học: chất ức chế ở mục 5.2.

**Một nhầm lẫn thuật ngữ cần gỡ.** Bài báo gọi enzyme là "chymotrypsin-like", trong khi nó cắt sau Arg, tức đặc hiệu kiểu trypsin. Hai cách dùng từ này nói về hai thứ khác nhau: "chymotrypsin fold" chỉ kiểu gấp nếp chung của cả họ S1, còn "trypsin-like specificity" chỉ túi S1 ưa residue base ở vị trí P1 (Hedstrom, 2002). Một enzyme có thể vừa mang gấp nếp chymotrypsin vừa có đặc hiệu trypsin.

**Bảng 2.** Định danh cơ sở dữ liệu của các protein nhắc trong bài

| Protein | UniProt | Loài | Dài (aa) | EC | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| Venom serine protease 1 (PQM protease) isoform b2 | A0A4Y5UGE2 | *C. salei* | 281 | — | mục TrEMBL chưa curate thủ công; 281 aa, trong khi đánh số của Langenegger et al. (2018) kết thúc ở Thr280; EMBL MH766622 (Kuhn-Nentwig et al., 2019) |
| Toxin CSTX-1 | P81694 | *C. salei* | 122 | — | PQM là EQAR |
| Toxin CSTX-9 | P58604 | *C. salei* | 115 | — | PQM là EQVR |
| Neurotoxic enhancer CSTX-13 | P83919 | *C. salei* | 117 | — | hai chuỗi; iPQM ở 82–87 |
| U21-ctenitoxin-Pn1a (proteinase PN47) | P84033 | *Phoneutria nigriventer* | 245 | 3.4.21.- | họ S1; thuỷ phân gelatin |
| Omega-agatoxin-1A | P15969 | *Agelenopsis aperta* | 112 | — | heterodimer nối bằng một cầu disulfide |
| Venom peptide isomerase, chuỗi nhẹ | Q9TWH3 | *A. aperta* | 18 | 5.1.1.16 | heterodimer |
| Venom peptide isomerase, chuỗi nặng | Q9TXD8 | *A. aperta* | 243 | 5.1.1.16 | họ S1 |

## 5. Enzyme: bằng chứng chức năng

### 5.1. Đo hoạt độ bằng FRET: cơ chất phải là cơ chất thật

Thiết kế assay quyết định giá trị của toàn bộ nghiên cứu. Theo dõi tinh sạch bằng một cơ chất chung chung như casein thì thứ thu được cuối cùng sẽ là "protease nào đó". Nhóm tác giả chọn cách ngược lại: cơ chất chính là vị trí cắt thật, gắn cặp FRET DABCYL (quencher) và EDANS (fluorophore) ở hai đầu, tức `DABCYL-PFFENEQARKDDKN-Glu(EDANS)-NH₂` cho PQM và `DABCYL-FYPSQRSETD-Glu(EDANS)-NH₂` cho iPQM (Langenegger et al., 2018). Cơ chất PQM ghép **PQM của CsTx-1** với **đầu N của vùng trưởng thành CsTx-9**, vì phần trưởng thành của CsTx-1 có một cysteine tự do gần đầu N có thể gây nhiễu.

Có **hai** assay khác nhau, dễ bị gộp làm một. Assay theo dõi tinh sạch: 1,2 µg cơ chất trong 130 µl đệm 200 mM NH₄OAc pH 6,0 có 100 mM KCl và 1 mM CaCl₂, cộng 20 µl phân đoạn; ủ 30–120 phút ở nhiệt độ phòng; đọc huỳnh quang điểm cuối ở 25 °C với bộ lọc 340/30 nm và 485/20 nm; hoạt độ tính bằng phần trăm cơ chất bị cắt so với đối chứng âm (đệm) và đối chứng dương (1 µg trypsin). Assay đặc tính hoá thì khác: tiền ủ 55 ng enzyme 15 phút ở 37 °C rồi thêm cơ chất PQM tới 5 µM và theo dõi động học huỳnh quang (Langenegger et al., 2018).

Hoạt độ ở đây là tốc độ trên mỗi µl nọc tương đương (mol·l⁻¹·s⁻¹ trên mỗi µl nọc), không phải U hay katal. Lựa chọn này hợp lý khi cơ chất là peptide tổng hợp đắt tiền, nhưng nó làm con số không so sánh trực tiếp được với tài liệu khác (→ [hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/)).

### 5.2. Đặc tính enzyme: pH, cation, chất ức chế

Khảo sát pH 3,5–8,5 với bước 0,5 cho tối ưu ở **pH 6,0**; enzyme không hoạt động ở pH ≤ 4 hoặc ≥ 8 (Langenegger et al., 2018). Theo mô tả của nhóm tác giả, pH 6,0 cũng chính là pH của nọc: enzyme được chỉnh để làm việc trong khoang nọc chứ không phải trong tế bào.

Các cation hoá trị hai Co²⁺, Mn²⁺, Mg²⁺, Ni²⁺ và Ca²⁺ ở 5 mM không ảnh hưởng đáng kể; riêng Zn²⁺ 5 mM làm giảm hoạt độ 5 lần. Cation hoá trị một, thử ở 0,2 M dạng muối acetate, không ảnh hưởng (Langenegger et al., 2018). Zn²⁺ ức chế serine protease là hiện tượng đã biết, thường do kim loại gắn vào His xúc tác; nhưng 5 mM cao hơn nồng độ sinh lý nhiều, nên đây là một thí nghiệm hoá học hơn là một phát biểu sinh lý.

Hai chất ức chế cho câu trả lời rõ. EDTA 10 mM chỉ giảm nhẹ hoạt độ, nên enzyme không thuộc nhóm metalloprotease. AEBSF 10 mM làm **mất hoàn toàn** hoạt tính, đúng như mong đợi với một serine protease có Ser xúc tác bị sulfonyl hoá (Langenegger et al., 2018; Hedstrom, 2002). Đây là mảnh bằng chứng hoá học độc lập với chú giải trình tự ở mục 4.

### 5.3. Đặc hiệu cơ chất: mảnh bằng chứng mạnh nhất

Ủ enzyme qua đêm với peptide tổng hợp mô phỏng vị trí cắt thật rồi phân tích sản phẩm bằng LC-MS cho kết quả trực tiếp nhất. Với PQM của CsTx-1 (EQAR) và CsTx-9 (EQVR), enzyme cắt đặc hiệu phía C của Arg trong motif (Langenegger et al., 2018).

![Hai cơ chất FRET và vị trí cắt](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-2-979e7240.webp)

**Hình 4.** Hai cơ chất FRET và vị trí cắt. Ô vàng là motif; ô xanh là phần tương ứng với peptide trưởng thành. Vẽ từ trình tự cơ chất nêu trong phần phương pháp của Langenegger et al. (2018).

Với tiền chất dị dimer, enzyme cắt hai lần: sau PQM và sau Arg ở vị trí 6 của iPQM. Các ví dụ được khảo sát là CsTx-13, ω-agatoxin-1A của *A. aperta* mà UniProt xác nhận là heterodimer hai chuỗi nối bằng một cầu disulfide (mục P15969), và CsTx-40, một dị dimer **giả định**, nêu trong bài báo theo trao đổi cá nhân chưa công bố. Đầu C của chuỗi α trưởng thành chỉ tới vị trí 5, nên một Arg dư còn lại sau khi cắt, và phải có một **carboxypeptidase** loại nó đi (Langenegger et al., 2018). Carboxypeptidase này là suy luận từ sản phẩm; enzyme đó chưa được phân lập.

Một kết quả âm cũng có ý nghĩa: iPQM nằm gần PQM trong cơ chất mô phỏng CsTx-9 **không** bị cắt. Giả thuyết của nhóm tác giả là khoảng cách quá ngắn, ba amino acid so với bốn hoặc năm ở tiền chất dị dimer, cản trở nhận diện (Langenegger et al., 2018). Nếu đúng, enzyme có yêu cầu không gian chứ không chỉ yêu cầu trình tự; nhưng đây vẫn là giả thuyết.

Giới hạn rõ nhất của phần này: hiệu suất cắt khác nhau giữa các vị trí được suy từ tỷ lệ chiều cao peak sắc ký, và bài báo **không đo hằng số động học** k_cat và K_M cho từng cơ chất. Không có hai con số đó thì không thể nói vị trí nào là cơ chất tốt hơn vị trí nào.

## 6. Đọc lại bảng tinh sạch: nơi các con số không khớp nhau

Quy trình gồm ba bước sắc ký: lọc gel trên Superdex 75 HR trong 100 mM NH₄OAc pH 5,0; trao đổi cation trên MiniS PE với gradient 0–0,65 M NaCl; RP-HPLC trên Nucleosil 300-5 C4 với gradient 0–60% acetonitrile trong TFA. Số liệu là trung bình của hai lần tinh sạch độc lập, mỗi lần từ 3 ml nọc (Langenegger et al., 2018).

**Bảng 3.** Bảng tinh sạch của Langenegger et al. (2018), kèm hai cột recovery tính lại

| Bước | Tổng hoạt độ (×10⁻¹⁰ mol·l⁻¹·s⁻¹ trên mỗi µl nọc) | Protein (µg trên mỗi µl nọc) | Hoạt độ riêng (×10⁻¹² mol·l⁻¹·s⁻¹·µg⁻¹) | Độ sạch (lần) | Recovery so với bước trước | Recovery luỹ kế |
| --- | --- | --- | --- | --- | --- | --- |
| Nọc thô | 5,93 ± 1,40 | 101,750 ± 6,124 | 5,8 ± 1,7 | 1 | — | 100% |
| SEC | 5,26 ± 0,53 | 3,581 ± 0,110 | 146,8 ± 19,2 | 25 | 88,7% | 88,7% |
| CEX | 0,85 ± 0,14 | 0,053 ± 0,009 | 1601,7 ± 527,8 | 276 | 16,2% | 14,3% |
| RP-HPLC | 1,40 ± 0,16 | 0,022 ± 0,006 | 6364,3 ± 2305,6 | 1097 | 164,7% | 23,6% |

Bốn cột đầu là số liệu gốc; hai cột cuối là tính toán thứ cấp từ cột tổng hoạt độ.

```python
import pandas as pd

# Số liệu Table 1 của Langenegger et al. (2018): trung bình hai lần tinh sạch độc lập
t = pd.DataFrame({
    "buoc": ["Nọc thô", "SEC", "CEX", "RP-HPLC"],
    "tong_hoat_do": [5.93, 5.26, 0.85, 1.40],   # ×10⁻¹⁰ mol·l⁻¹·s⁻¹ trên mỗi µl nọc
    "protein": [101.750, 3.581, 0.053, 0.022],  # µg trên mỗi µl nọc
})
t["hoat_do_rieng"] = t.tong_hoat_do * 100 / t.protein         # ×10⁻¹² mol·l⁻¹·s⁻¹·µg⁻¹
t["do_sach"] = t.hoat_do_rieng / t.hoat_do_rieng.iloc[0]      # số lần
t["recovery_buoc_truoc"] = t.tong_hoat_do / t.tong_hoat_do.shift(1) * 100   # %
t["recovery_luy_ke"] = t.tong_hoat_do / t.tong_hoat_do.iloc[0] * 100        # %
print(t.round({"tong_hoat_do": 2, "protein": 3, "hoat_do_rieng": 1,
               "do_sach": 0, "recovery_buoc_truoc": 1, "recovery_luy_ke": 1})
       .to_string(index=False, na_rep="—"))
```

```text
   buoc  tong_hoat_do  protein  hoat_do_rieng  do_sach  recovery_buoc_truoc  recovery_luy_ke
Nọc thô          5.93  101.750            5.8      1.0                    —            100.0
    SEC          5.26    3.581          146.9     25.0                 88.7             88.7
    CEX          0.85    0.053         1603.8    275.0                 16.2             14.3
RP-HPLC          1.40    0.022         6363.6   1092.0                164.7             23.6
```

Cột hoạt độ riêng và độ sạch tính lại khớp với bảng gốc trong sai số làm tròn: 6363,6 so với 6364,3, và 1092 so với 1097 (bài báo tính từ giá trị chưa làm tròn). Cột độ sạch nhất quán nội bộ.

Chỗ đáng dừng lại là cột recovery. Đọc theo luỹ kế, con số cuối là 1,40/5,93 = 23,6%, đúng về số học nhưng đó là **tỷ số đầu–cuối** chứ không phải một đường thu hồi đơn điệu. Đọc theo bước trước thì rõ hơn: SEC giữ được 88,7%, CEX chỉ còn 16,2%, còn RP-HPLC cho 164,7%. Hoạt độ **tăng** sau một bước tinh sạch, điều không thể xảy ra nếu mỗi bước chỉ làm mất vật chất.

Có ít nhất ba cách giải thích, và dữ liệu hiện có không loại trừ cách nào:

1. Một chất ức chế nội sinh đi cùng enzyme qua CEX rồi bị loại ở RP-HPLC.
2. Biến thiên giữa hai lần tinh sạch độc lập: SD của bước CEX là ±0,14 trên giá trị 0,85.
3. Sai số của phép đo phần trăm cơ chất bị cắt khi lượng enzyme trong giếng thay đổi mạnh.

Bài báo có bàn về việc **mất** hoạt độ ở bước CEX và nêu hai khả năng, enzyme bị hỏng làm giảm hoạt độ riêng hoặc mất vật chất trong quá trình tinh sạch, nhưng không bình luận về việc hoạt độ tăng trở lại ở bước RP-HPLC. Đây là khoảng trống diễn giải, không phải mâu thuẫn với bài báo.

![Protein còn lại và hoạt độ riêng qua bốn mốc của quy trình, thang log](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-3-7b424f86.webp)

**Hình 5.** Protein còn lại và hoạt độ riêng qua bốn mốc của quy trình, thang log. Số liệu từ Table 1 của Langenegger et al. (2018).

Đơn vị của bảng cũng đáng chú ý: mọi đại lượng được chuẩn hoá theo **µl nọc đầu vào**, không theo thể tích phân đoạn. Cách này cho phép cộng trừ giữa các bước của cùng một mẻ, nhưng khác hẳn kiểu báo cáo U/mg quen thuộc (→ [hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/), [tinh sạch protease từ nọc nhện](/blog/tinh-sach-enzyme/)).

Con số cuối cùng của mục này giải thích vì sao quy trình khó đến thế. Nồng độ enzyme trong nọc, tính từ phân tích amino acid, là 0,78 ± 0,2 µM và có thể bị đánh giá thấp do mất mát trong tinh sạch (Langenegger et al., 2018). Trong cùng loại nọc, hyaluronidase có nồng độ 1,3–9,3 µM (Biner et al., 2015) và CsTx-1 ở mức 1,4–3,3 mM (Kuhn-Nentwig et al., 1994).

## 7. Góc tiến hoá: enzyme bảo thủ hơn độc tố

Tìm trong thư viện cDNA tuyến nọc của các loài khác, nhóm tác giả thấy homolog của PQM protease ở **18 loài thuộc 9 họ nhện** trong nhóm RTA, với mức tương đồng amino acid 59–98%. Cách đếm họ này giả định *Cupiennius* không thuộc Ctenidae, điểm sẽ quay lại ở đoạn về cây phát sinh bên dưới. Mọi trình tự đều giữ bộ ba xúc tác, các vị trí gắn cơ chất, kiểu cysteine và các residue Arg35–Val37 ở vị trí cắt tạo heterodimer (Langenegger et al., 2018; alignment ở Fig. S19).

**U21-ctenitoxin-Pn1a** của *Phoneutria nigriventer* (UniProt P84033, 245 amino acid, EC 3.4.21.-, còn gọi là proteinase PN47) tương đồng 76%. Enzyme này thuỷ phân gelatin và succinyl casein, được tiết từ tuyến nọc và xếp vào họ peptidase S1 (UniProtKB; Richardson et al., 2006). Nó được mô tả ban đầu như một enzyme monomer, nhưng loài cùng chi *Phoneutria fera* lại có đủ đặc điểm cấu trúc để tạo heterodimer và tương đồng 95% với P84033 (Langenegger et al., 2018). Mâu thuẫn này chưa được giải quyết.

**Peptide isomerase** của *Agelenopsis aperta* (Q9TWH3 chuỗi nhẹ 18 amino acid và Q9TXD8 chuỗi nặng 243 amino acid, EC 5.1.1.16) tương đồng 56%, nhưng giống ở những chỗ quan trọng hơn con số: cùng kiểu cầu disulfide và cùng các residue ở trung tâm hoạt động dự đoán (Langenegger et al., 2018). Enzyme này được phân lập và mô tả năm 1995 (Shikata et al., 1995); đặc hiệu cơ chất và cơ chế epimer hoá hai base của nó được khảo sát tiếp sau đó (Heck et al., 1996).

**Bảng 4.** Ba enzyme họ hàng trong cùng họ peptidase S1

| Enzyme | UniProt | Số chuỗi | EC | Tương đồng với PQM protease | Tình trạng chức năng |
| --- | --- | --- | --- | --- | --- |
| PQM protease | A0A4Y5UGE2 | 2 (nhẹ + nặng) | — | — | cắt sau Arg của PQM, chứng minh in vitro |
| U21-ctenitoxin-Pn1a | P84033 | 1 theo mô tả gốc | 3.4.21.- | 76% | thuỷ phân gelatin, succinyl casein; cơ chất tự nhiên chưa rõ |
| Peptide isomerase | Q9TWH3 + Q9TXD8 | 2 | 5.1.1.16 | 56% | isomerase theo chú giải; protease theo giả thuyết thay thế |

Chính cặp enzyme thứ hai dẫn tới phần gây tranh luận nhất. Langenegger et al. (2018) nêu rằng quy trình tinh sạch **một bước** dùng trong công bố gốc năm 1995 có thể chưa đưa enzyme về trạng thái đồng nhất, nên hoạt tính isomerase quan sát được có thể đến từ một isomerase tạp nhiễm, còn bản thân protein S1A đó có thể là một protease. Họ dẫn một tiền lệ: Tex31 của ốc nón *Conus textile* ban đầu được mô tả như protease xử lý tiền chất conotoxin (Milne et al., 2003), rồi sau đó được chứng minh là hoạt tính proteolytic ấy đến từ một protease tạp nhiễm chưa rõ chứ không phải từ chính Tex31 (Qian et al., 2008).

Đây là một giả thuyết, chưa có thí nghiệm nào kiểm chứng, và UniProt đến nay vẫn chú giải Q9TXD8 là isomerase với EC 5.1.1.16. Điều đáng rút ra không phải bên nào đúng, mà là chuẩn chứng minh: một hoạt tính lạ ở mức vết cũng đủ tạo ra một enzyme không tồn tại.

Cây phát sinh maximum likelihood dựng từ các trình tự PQM protease, với 1000 lần bootstrap, cho topology khớp với các nghiên cứu phân loại gần đây; đáng chú ý, hai loài *Cupiennius* tách khỏi họ Ctenidae mà chúng đang được xếp và nhóm gần Lycosidae/Pisauridae hơn (Langenegger et al., 2018, Fig. 7). Nếu được xác nhận bằng các dấu phân tử khác, trình tự enzyme trong nọc có thể mang thông tin phân loại.

Ghép các mảnh lại, luận điểm tiến hoá thành hình. Ở nhện phễu Úc, siêu họ độc tố đa dạng hoá nhanh bằng nhân đôi gene: ω-hexatoxin chịu chọn lọc dương từng giai đoạn, κ-hexatoxin chịu chọn lọc âm, trong khi signal peptide và vị trí nhận diện protease được bảo tồn (Pineda et al., 2014). Dữ liệu PQM protease bổ sung nửa còn lại của bức tranh: enzyme nhận diện motif ấy cũng bảo thủ, 59–98% qua 9 họ. Cái bị chọn lọc giữ lại là **giao diện giữa enzyme và motif**. Một enzyme duy nhất phải phục vụ cả một thư viện tổ hợp peptide, nên đổi enzyme hoặc đổi motif đều làm hỏng toàn bộ thư viện cùng lúc.

Dữ liệu để tự kiểm tra đều công khai: trình tự nucleotide ở GenBank MF537412–MF537430, proteomics ở ProteomeXchange PXD007126 (Langenegger et al., 2018), và truy vấn "PQM protease" trên UniProtKB ngày 12/11/2026 trả về bảy mục, sáu trong đó dài 280 amino acid và thuộc sáu loài nhện khác nhau.

## 8. Ứng dụng: một con dao mổ cho peptide tái tổ hợp?

Sản xuất peptide độc tố tái tổ hợp luôn vướng cùng một chỗ: phải cắt bỏ fusion tag mà không đụng vào peptide. Các công cụ phổ biến như trypsin, enterokinase, TEV protease và thrombin hoặc kém đặc hiệu, hoặc để lại residue thừa ở đầu N; với peptide giàu disulfide thì mỗi residue thừa đều có thể ảnh hưởng tới gấp nếp (Klint et al., 2013).

PQM protease hấp dẫn vì ba lý do. Nó nhận diện một motif bốn residue có ngữ cảnh acid, chứ không chỉ một residue base đơn lẻ. Nó làm việc ở pH 6,0, nhẹ hơn điều kiện của nhiều quy trình khác. Và quan trọng nhất, đặc hiệu của nó khớp đúng với kiến trúc tiền chất tự nhiên của độc tố nhện, nên có thể dùng chính trình tự tự nhiên làm vị trí cắt thay vì chèn thêm một linker nhân tạo.

Bối cảnh ứng dụng cũng có sẵn. Peptide nọc nhện đang được theo đuổi làm bioinsecticide và làm công cụ dược lý nhờ độ bền với protease và tính chọn lọc trên kênh ion côn trùng (King & Hardy, 2013), và quy trình biểu hiện trong periplasm của *E. coli* đã được tối ưu cho peptide 2–8 kDa với 2–6 cầu disulfide (Klint et al., 2013). PQM protease sẽ nằm ở bước cuối của quy trình đó.

Còn thiếu bốn thứ trước khi dùng được:

1. **Enzyme tái tổ hợp hoạt động.** Hiện chưa có. Mà theo mô hình ở mục 4, enzyme cần một bước cắt và một bước amid hoá nhờ PAM mới trưởng thành, nên biểu hiện trong *E. coli* không hề đơn giản.
2. **Số liệu động học** k_cat/K_M trên một dãy cơ chất, kèm bản đồ đặc hiệu từ P4 tới P1′.
3. **Dữ liệu off-target**: enzyme có cắt nhầm trong protein fusion hay không, đặc biệt ở những Arg có Glu đứng trước.
4. **Carboxypeptidase đồng hành**, nếu sản phẩm cần đầu C sạch.

Điều kiện thứ ba có thể ước lượng sơ bộ bằng chính đoạn code ở mục 3. Quét maltose-binding protein của *E. coli* (UniProt P0AEX9, 396 amino acid), một fusion partner rất hay dùng, bằng quy tắc "Arg có Glu trong ba residue trước" cho **không** vị trí nào: bảy Arg của protein này đều không nằm trong ngữ cảnh acid. Một phép quét trình tự dĩ nhiên không thay được thí nghiệm, vì nó không biết residue nào lộ ra ngoài bề mặt, nhưng nó là bước sàng rẻ nhất trước khi đặt tổng hợp một construct. Tiềm năng là thật, nhưng hiện mới ở mức giả thuyết công nghệ, đúng như cách bài báo diễn đạt.

## 9. Khoảng trống và hướng đi tiếp

Chưa có **cấu trúc 3D thực nghiệm**. UniProt không liệt kê cross-reference PDB cho A0A4Y5UGE2, P84033 hay Q9TXD8 (tra ngày 12/11/2026); có mô hình AlphaFold cho A0A4Y5UGE2, nhưng đó là cấu trúc dự đoán và không thể dùng làm bằng chứng cho túi gắn cơ chất. Cũng chưa rõ vì sao enzyme cần tồn tại ở dạng heterodimer; giả thuyết "chuỗi nhẹ là phần propeptide bị giữ lại nhờ cầu disulfide, tương tự quan hệ trypsinogen–trypsin" vẫn chưa được kiểm chứng (Langenegger et al., 2018; Hedstrom, 2002).

Chưa có bằng chứng **in vivo**: thí nghiệm cần làm là knockdown enzyme trong tuyến nọc rồi xem tiền chất có tích tụ không.

**Carboxypeptidase** giả định chưa được phân lập, và chưa rõ enzyme có tham gia trưởng thành **cytolytic peptide** hay không; đó mới chỉ là suy luận từ độ tương đồng của motif. Dữ liệu transcriptome về tiền chất cupiennin, với nhiều peptide cation ngăn bởi linker acid đặc trưng theo họ transcript, cho một khung giả thuyết có thể kiểm chứng (Kuhn-Nentwig, 2021).

Mâu thuẫn **isomerase hay protease** ở *A. aperta* vẫn treo. Thí nghiệm quyết định khá rõ: biểu hiện tái tổ hợp Q9TWH3/Q9TXD8 rồi đo cả hai hoạt tính trên cùng một chế phẩm.

Cuối cùng là tình trạng chung của lĩnh vực. Tra citation của công trình 2018 trên Europe PMC ngày 25/12/2026 cho 21 bài trích dẫn, phần lớn là nghiên cứu venomic và transcriptome ở loài khác. Theo tiêu đề và tóm tắt của các bài đó, không bài nào phản bác kết quả. Một tổng quan gần đây nhận xét rằng hoạt tính sinh học của enzyme nọc nhện gần như chưa được nghiên cứu, trừ sphingomyelinase D ở họ Sicariidae và một vài enzyme tham gia trưởng thành neurotoxin (Dresler et al., 2024). PQM protease nằm trong nhóm ngoại lệ hiếm đó.

## 10. Kết luận

Bước cắt cuối cùng là nơi thông tin di truyền trở thành hoạt tính sinh học. Transcriptome chỉ cho thấy tiền chất, proteome chỉ cho thấy sản phẩm. PQM protease là mảnh ghép giải thích đường đi giữa hai bên, và là trường hợp đầu tiên ở nhện mà cả chuỗi bằng chứng, từ tinh sạch, khối phổ, trình tự, ức chế tới đặc hiệu cơ chất, được khép kín ở mức in vitro.

Chuỗi đó cũng cho thấy một bằng chứng đơn lẻ không đủ. Chú giải trình tự nói enzyme thuộc họ S1A, nhưng chính công cụ ấy đã được dùng để gán phân loại từ đầu; AEBSF xác nhận có Ser xúc tác nhưng không nói enzyme cắt ở đâu; LC-MS cho thấy vị trí cắt nhưng chỉ trên peptide tổng hợp. Kết luận đứng được là nhờ các mảnh đó chỉ về cùng một hướng, chứ không nhờ mảnh nào mạnh riêng.

Bài học phương pháp thì rộng hơn đề tài này: chứng minh độ tinh sạch là điều kiện cần trước khi gán chức năng, như ca Tex31 và nghi vấn quanh peptide isomerase cho thấy. Với một enzyme loãng cỡ 0,78 µM trong một hỗn hợp có độc tố ở mức mM, đòi hỏi ấy không hề nhẹ.

Và nếu enzyme bảo thủ hơn chính độc tố mà nó cắt, thì thứ mà tiến hoá nọc thật sự bảo vệ không phải từng mũi tên, mà là cái máy mài mũi tên.

## Tài liệu tham khảo

Biner, O., Trachsel, C., Moser, A., Kopp, L., Langenegger, N., Kämpfer, U., von Ballmoos, C., Nentwig, W., Schürch, S., Schaller, J., & Kuhn-Nentwig, L. (2015). Isolation, N-glycosylations and function of a hyaluronidase-like enzyme from the venom of the spider *Cupiennius salei*. *PLoS ONE, 10*(12), e0143963. https://doi.org/10.1371/journal.pone.0143963

Dresler, J., Herzig, V., Vilcinskas, A., & Lüddecke, T. (2024). Enlightening the toxinological dark matter of spider venom enzymes. *npj Biodiversity, 3*, 25. https://doi.org/10.1038/s44185-024-00058-2

Dubovskii, P. V., Vassilevski, A. A., Kozlov, S. A., Feofanov, A. V., Grishin, E. V., & Efremov, R. G. (2015). Latarcins: Versatile spider venom peptides. *Cellular and Molecular Life Sciences, 72*(23), 4501–4522. https://doi.org/10.1007/s00018-015-2016-x

Finn, R. D., Attwood, T. K., Babbitt, P. C., Bateman, A., Bork, P., Bridge, A. J., Chang, H.-Y., Dosztányi, Z., El-Gebali, S., Fraser, M., Gough, J., Haft, D., Holliday, G. L., Huang, H., Huang, X., Letunic, I., Lopez, R., Lu, S., Marchler-Bauer, A., … Mitchell, A. L. (2017). InterPro in 2017 — beyond protein family and domain annotations. *Nucleic Acids Research, 45*(D1), D190–D199. https://doi.org/10.1093/nar/gkw1107

Heck, S. D., Faraci, W. S., Kelbaugh, P. R., Saccomano, N. A., Thadeio, P. F., & Volkmann, R. A. (1996). Posttranslational amino acid epimerization: Enzyme-catalyzed isomerization of amino acid residues in peptide chains. *Proceedings of the National Academy of Sciences, 93*(9), 4036–4039. https://doi.org/10.1073/pnas.93.9.4036

Hedstrom, L. (2002). Serine protease mechanism and specificity. *Chemical Reviews, 102*(12), 4501–4524. https://doi.org/10.1021/cr000033x

King, G. F., & Hardy, M. C. (2013). Spider-venom peptides: Structure, pharmacology, and potential for control of insect pests. *Annual Review of Entomology, 58*, 475–496. https://doi.org/10.1146/annurev-ento-120811-153650

Klint, J. K., Senff, S., Saez, N. J., Seshadri, R., Lau, H. Y., Bende, N. S., Undheim, E. A. B., Rash, L. D., Mobli, M., & King, G. F. (2013). Production of recombinant disulfide-rich venom peptides for structural and functional analysis via expression in the periplasm of *E. coli*. *PLoS ONE, 8*(5), e63865. https://doi.org/10.1371/journal.pone.0063865

Kozlov, S., Malyavka, A., McCutchen, B., Lu, A., Schepers, E., Herrmann, R., & Grishin, E. (2005). A novel strategy for the identification of toxinlike structures in spider venom. *Proteins: Structure, Function, and Bioinformatics, 59*(1), 131–140. https://doi.org/10.1002/prot.20390

Kozlov, S. A., & Grishin, E. V. (2007). The universal algorithm of maturation for secretory and excretory protein precursors. *Toxicon, 49*(5), 721–726. https://doi.org/10.1016/j.toxicon.2006.11.007

Kuhn-Nentwig, L. (2021). Complex precursor structures of cytolytic cupiennins identified in spider venom gland transcriptomes. *Scientific Reports, 11*(1), 4009. https://doi.org/10.1038/s41598-021-83624-z

Kuhn-Nentwig, L., Fedorova, I. M., Lüscher, B. P., Kopp, L. S., Trachsel, C., Schaller, J., Vu, X. L., Seebeck, T., Streitberger, K., Nentwig, W., Sigel, E., & Magazanik, L. G. (2012). A venom-derived neurotoxin, CsTx-1, from the spider *Cupiennius salei* exhibits cytolytic activities. *Journal of Biological Chemistry, 287*(30), 25640–25649. https://doi.org/10.1074/jbc.M112.339051

Kuhn-Nentwig, L., Langenegger, N., Heller, M., Koua, D., & Nentwig, W. (2019). The dual prey-inactivation strategy of spiders — in-depth venomic analysis of *Cupiennius salei*. *Toxins, 11*(3), 167. https://doi.org/10.3390/toxins11030167

Kuhn-Nentwig, L., Schaller, J., & Nentwig, W. (1994). Purification of toxic peptides and the amino acid sequence of CSTX-1 from the multicomponent venom of *Cupiennius salei* (Araneae: Ctenidae). *Toxicon, 32*(3), 287–302. https://doi.org/10.1016/0041-0101(94)90082-5

Langenegger, N., Koua, D., Schürch, S., Heller, M., Nentwig, W., & Kuhn-Nentwig, L. (2018). Identification of a precursor processing protease from the spider *Cupiennius salei* essential for venom neurotoxin maturation. *Journal of Biological Chemistry, 293*(6), 2079–2090. https://doi.org/10.1074/jbc.M117.810911

Milne, T. J., Abbenante, G., Tyndall, J. D. A., Halliday, J., & Lewis, R. J. (2003). Isolation and characterization of a cone snail protease with homology to CRISP proteins of the pathogenesis-related protein superfamily. *Journal of Biological Chemistry, 278*(33), 31105–31110. https://doi.org/10.1074/jbc.M304843200

Pineda, S. S., Sollod, B. L., Wilson, D., Darling, A., Sunagar, K., Undheim, E. A. B., Kely, L., Antunes, A., Fry, B. G., & King, G. F. (2014). Diversification of a single ancestral gene into a successful toxin superfamily in highly venomous Australian funnel-web spiders. *BMC Genomics, 15*, 177. https://doi.org/10.1186/1471-2164-15-177

Qian, J., Guo, Z.-Y., & Chi, C.-W. (2008). Cloning and isolation of a *Conus* cysteine-rich protein homologous to Tex31 but without proteolytic activity. *Acta Biochimica et Biophysica Sinica, 40*(2), 174–181. https://doi.org/10.1111/j.1745-7270.2008.00385.x

Rawlings, N. D., Barrett, A. J., Thomas, P. D., Huang, X., Bateman, A., & Finn, R. D. (2018). The MEROPS database of proteolytic enzymes, their substrates and inhibitors in 2017 and a comparison with peptidases in the PANTHER database. *Nucleic Acids Research, 46*(D1), D624–D632. https://doi.org/10.1093/nar/gkx1134

Richardson, M., Pimenta, A. M. C., Bemquerer, M. P., Santoro, M. M., Beirao, P. S. L., Lima, M. E., Figueiredo, S. G., Bloch, C., Vasconcelos, E. A. R., Campos, F. A. P., Gomes, P. C., & Cordeiro, M. N. (2006). Comparison of the partial proteomes of the venoms of Brazilian spiders of the genus *Phoneutria*. *Comparative Biochemistry and Physiology Part C: Toxicology & Pharmacology, 142*(3–4), 173–187. https://doi.org/10.1016/j.cbpc.2005.09.010

Seidah, N. G., & Prat, A. (2012). The biology and therapeutic targeting of the proprotein convertases. *Nature Reviews Drug Discovery, 11*(5), 367–383. https://doi.org/10.1038/nrd3699

Shikata, Y., Watanabe, T., Teramoto, T., Inoue, A., Kawakami, Y., Nishizawa, Y., Katayama, K., & Kuwada, M. (1995). Isolation and characterization of a peptide isomerase from funnel web spider venom. *Journal of Biological Chemistry, 270*(28), 16719–16723. https://doi.org/10.1074/jbc.270.28.16719

Trachsel, C., Siegemund, D., Kämpfer, U., Kopp, L. S., Bühr, C., Grossmann, J., Lüthi, C., Cunningham, M., Nentwig, W., Kuhn-Nentwig, L., Schürch, S., & Schaller, J. (2012). Multicomponent venom of the spider *Cupiennius salei*: A bioanalytical investigation applying different strategies. *FEBS Journal, 279*(15), 2683–2694. https://doi.org/10.1111/j.1742-4658.2012.08650.x

UniProt Consortium. (n.d.). *UniProtKB* [Cơ sở dữ liệu]. https://www.uniprot.org (các mục P81694, P58604, P83919, A0A4Y5UGE2, P84033, P15969, Q9TWH3, Q9TXD8; tra cứu ngày 12/11/2026 và 25/12/2026)
