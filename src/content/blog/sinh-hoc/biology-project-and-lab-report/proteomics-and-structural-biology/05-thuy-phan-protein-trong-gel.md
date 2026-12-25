---
title: >-
  Thuỷ phân protein trong gel bằng trypsin: hoá học từng bước từ tẩy màu đến
  ZipTip
type: article
tags:
  - article
  - biology
  - proteomics
  - sample-preparation
  - mass-spectrometry
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Thuỷ phân protein trong
  gel.md
url: /blog/thuy-phan-protein-trong-gel-dien-di/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 5
translationUrl: /en/blog/thuy-phan-protein-trong-gel-dien-di/
translationTitle: >-
  In-gel trypsin digestion: the chemistry of each step, from destaining to
  ZipTip
description: >-
  Thuỷ phân protein trong gel bằng trypsin: tẩy màu, khử DTT, alkyl hoá
  iodoacetamide (+57,021 Da mỗi Cys), ủ trypsin, ZipTip C18 và xử lý sự cố.
isIndex: false
---
Thuỷ phân protein trong gel (in-gel digestion) là chuỗi bước biến một spot hay một băng protein trên gel polyacrylamide thành hỗn hợp peptide đo được bằng khối phổ: tẩy màu, co gel, khử bằng DTT, alkyl hoá bằng iodoacetamide, ủ với trypsin rồi loại muối bằng đầu tip C18. Sau alkyl hoá, mỗi cysteine nặng thêm 57,021464 Da, nên phần mềm tra cứu phải khai báo carbamidomethyl cysteine là cải biến cố định. Protocol chuẩn của Shevchenko et al. (2006) nhận dạng được protein từ spot nhuộm bạc hoặc Coomassie với độ nhạy tốt hơn vài femtomole, và bước ủ trypsin có thể rút còn 30 phút (Havliš et al., 2003). Bài dành cho sinh viên và kỹ thuật viên mới làm proteomics: hoá học của từng bước, một phân tích in silico trên albumin người và bảng xử lý sự cố.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Gel co lại trong acetonitrile, rồi trương trong dung dịch trypsin để hút enzyme vào.
- DTT mở cầu disulfide; iodoacetamide gắn carbamidomethyl lên cysteine, +57,021464 Da mỗi Cys, khai báo cố định.
- Trypsin cắt sau K và R; quy tắc "không cắt trước P" đang được xem lại; tra cứu thường cho phép 1 missed cleavage.
- ZipTip C18 là vi cột pha đảo: acid hoá mẫu đến pH dưới 4, rửa muối, thôi peptide bằng acetonitrile.
- Keratin, peptide trypsin và cải biến lạ trên phổ thường là dấu vết của chuẩn bị mẫu.

</div>

## 1. Thuỷ phân trong gel là gì, và vì sao không đưa nguyên protein vào máy

Proteomics kiểu bottom-up nhận dạng protein qua peptide: protein bị cắt thành peptide, máy khối phổ đo khối lượng peptide hoặc mảnh vỡ của chúng, rồi phần mềm so với các peptide lý thuyết tạo từ cơ sở dữ liệu trình tự. Hầu hết các dự án proteomics quy mô lớn dùng trypsin để biến hỗn hợp protein thành các quần thể peptide dễ phân tích hơn (Olsen et al., 2004).

Protein đã tách trên gel nằm kẹt trong mạng polyacrylamide, nên việc cắt phải diễn ra ngay trong mảnh gel; Shevchenko et al. (2006) gọi thuỷ phân trong gel là nền móng của proteomics dựa trên khối phổ. Rosenfeld et al. (1992) thay các bước rửa, đông khô và cân bằng kéo dài bằng một bước rửa 40 phút trong acetonitrile 50 %, làm khô 10 phút ở nhiệt độ phòng rồi trương gel trong dung dịch protease. Shevchenko et al. (1996) giải trình tự protein từ gel nhuộm bạc bằng khối phổ; bản tối ưu năm 2006 dùng cho cả spot nhuộm bạc lẫn Coomassie, nối với MALDI-MS hoặc LC-MS/MS. Havliš et al. (2003) đo động học của phản ứng và rút thời gian ủ trypsin xuống 30 phút.

Với mẫu huyết tương, nồng độ protein trải hơn 10 bậc độ lớn, từ albumin đến các protein hiếm nhất đang được đo trong lâm sàng (Anderson & Anderson, 2002). Albumin đứng ở đầu trên của dải nồng độ đó, nên bài dùng albumin người làm ví dụ tính toán ở mục 7. Hình 1 đặt bước thuỷ phân vào chuỗi phân tích proteomics dựa trên gel.

```mermaid
flowchart TB
    A["Gel 2D: tách theo pI và Mr"] --> B["Phân tích ảnh, chọn spot"]
    B --> C["Cắt spot, thuỷ phân trong gel"]
    C --> D["MALDI-TOF: dấu vân tay khối lượng peptide"]
    C --> E["LC-MS/MS: giải trình tự peptide"]
```
*Hình 1. Vị trí của thuỷ phân trong gel trong chuỗi proteomics dựa trên gel.*

Bước trước là [điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/) và [phân tích ảnh gel 2D](/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/); bước sau là [MALDI-TOF và nhận dạng protein](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/) hoặc [sắc ký lỏng – khối phổ](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/). Mỗi mục dưới đây hỏi cùng một câu: bước này làm gì với phân tử protein, và làm sai thì phổ ra sao.

## 2. Tổng quan quy trình và các dung dịch

Quy trình mẫu trong bài gồm 10 bước cho spot protein huyết tương nhuộm Coomassie, chia thành bốn khối (Hình 2). Trong Bảng 1, ABC là ammonium bicarbonate (NH4HCO3) và TFA là trifluoroacetic acid.

**Bảng 1.** Dung dịch của quy trình mẫu

| Dung dịch | Thành phần | Vai trò |
|---|---|---|
| 1 | ABC 50 mM, acetonitrile (ACN) 50 % | Tẩy Coomassie |
| 2 | ACN 100 % | Rút nước, co gel |
| 3 | TFA 0,1 % | Cân bằng và rửa muối trên ZipTip |
| 4 | ACN 70 % trong TFA 0,1 % | Làm ướt ZipTip, thôi peptide |
| 5 | ABC 25 mM | Rửa gel, đệm cho trypsin |
| DTT | DTT 5 mM trong ABC 25 mM | Khử cầu disulfide |
| IAA | iodoacetamide 55 mM trong ABC 25 mM | Alkyl hoá cysteine |
| Trypsin | trypsin trong ABC 25 mM | Thuỷ phân |

```mermaid
flowchart TB
    A["Khối 1 (bước 1–3): cắt spot, tẩy màu, co gel"] --> B["Khối 2 (bước 4–7): khử, alkyl hoá, rửa, co gel"]
    B --> C["Khối 3 (bước 8): trương trong trypsin, ủ 37 °C"]
    C --> D["Khối 4 (bước 9–10): ZipTip C18, nhỏ lên đĩa MALDI"]
```
*Hình 2. Bốn khối của quy trình 10 bước.*

Nồng độ, nhiệt độ và thời gian khác nhau giữa các phòng thí nghiệm. Bảng 2 đặt quy trình mẫu cạnh nhánh thuỷ phân trong gel của Müller và Winter (2017), một nghiên cứu so sánh có hệ thống 13 điều kiện khử và alkyl hoá. Khác biệt rõ nhất nằm ở bước khử và bước thu peptide.

**Bảng 2.** Quy trình mẫu và một quy trình đã công bố

| Bước | Quy trình mẫu | Müller & Winter (2017) |
|---|---|---|
| Khử | DTT 5 mM, 15 phút, nhiệt độ phòng | DTT 20 mM trong NH4HCO3 0,1 M, 56 °C, 45 phút |
| Alkyl hoá | IAA 55 mM, 15 phút, trong tối | IAA 55 mM, 23 °C, 30 phút, trong tối |
| Thuỷ phân | trypsin trong ABC 25 mM, 37 °C qua đêm (tối thiểu 60 phút) | 1 µg trypsin trong NH4HCO3 0,1 M, 37 °C qua đêm |
| Thu peptide | dịch nổi đưa thẳng lên ZipTip | chiết ba lần: TFA 0,1 %/ACN 50 %; NH4HCO3 0,1 M; ACN 100 % |

## 3. Khối 1: cắt spot, tẩy màu và co gel

**Cắt spot (bước 1).** Spot được cắt sát mép bằng dao mổ hoặc đầu cắt gel rồi cho vào ống eppendorf; nếu cắt nhiều băng thì dùng khay 96 giếng. Phần gel thừa không chứa protein nhưng vẫn hút thuốc thử và enzyme, nên cắt càng gọn thì enzyme càng dồn vào phần có protein. Havliš et al. (2003) xếp diện tích bề mặt mảnh gel vào các yếu tố ảnh hưởng đến lượng sản phẩm thuỷ phân, vì vậy spot lớn nên được cắt thành vài mảnh nhỏ trước khi xử lý.

**Tẩy màu (bước 2).** Mảnh gel được rửa bằng 50 µl nước trong 5 phút, rồi lắc 10 phút trong 50 µl dung dịch 1 (ABC 50 mM/ACN 50 %); lặp lại đến khi spot mất màu hoàn toàn. Với Coomassie Brilliant Blue G-250, dạng trung hoà của thuốc nhuộm gắn protein bằng tương tác kỵ nước kết hợp liên kết dị cực với các amino acid base (Georgiou et al., 2008). Acetonitrile làm yếu phần tương tác kỵ nước, nên thuốc nhuộm nhả khỏi protein và khuếch tán ra dung dịch. Tẩy màu cũng không phải chuyện thẩm mỹ. Rosenfeld et al. (1992) cho thấy thuốc nhuộm, SDS và các chất đi theo gel cản trở thuỷ phân trong gel nhuộm Coomassie, và một bước rửa bằng acetonitrile 50 % loại được chúng.

**Co gel (bước 3).** 50 µl ACN 100 % trong 5 phút rút nước khỏi mạng polyacrylamide; mảnh gel co lại, chuyển trắng đục, rồi được để khô tự nhiên 15 phút. Rosenfeld et al. (1992) mô tả hiệu ứng mà cả quy trình dựa vào: rửa và làm khô làm thể tích mảnh gel giảm mạnh, và khi trương lại trong dung dịch protease, gel hút luôn enzyme vào bên trong. Hiện tượng co – trương này được dùng lại trước khi khử, trước khi alkyl hoá và trước khi thêm trypsin, để mỗi thuốc thử được hút vào trong gel thay vì chỉ ngấm từ bề mặt.

Về thuốc nhuộm, Coomassie dạng keo G-250 "blue silver" cho độ nhạy cao hơn (Candiano et al., 2004), và nhuộm bạc cũng dùng được cho khối phổ (Shevchenko et al., 1996, 2006). Chi tiết các cách nhuộm nằm ở bài [điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/).

## 4. Khối 2: khử và alkyl hoá cysteine

**Khử (bước 4).** 50 µl DTT 5 mM được ủ 15 phút ở nhiệt độ phòng. DTT (dithiothreitol) có hai nhóm thiol; nó khử cầu disulfide giữa hai cysteine thành hai nhóm –SH tự do, còn chính DTT đóng vòng thành dạng oxy hoá:

$$\text{Protein–S–S–Protein} + \text{DTT}_{\text{khử}} \rightarrow 2\ \text{Protein–SH} + \text{DTT}_{\text{oxy hoá}}$$

Cầu disulfide được mở ra đôi khi để thuỷ phân tốt hơn, và thường là để các liên kết này không làm phức tạp việc phân tích dịch thuỷ phân (Boja & Fales, 2001). Sau bước khử, gel lại được làm khô bằng ACN 100 %.

**Alkyl hoá (bước 5).** 20 µl iodoacetamide (IAA) 55 mM được ủ 15 phút trong tối. Nhóm thiol tấn công carbon mang iod theo kiểu thế ái nhân, iod rời đi, và cysteine mang thêm nhóm –CH2–CONH2:

$$\text{Protein–SH} + \text{I–CH}_2\text{–CONH}_2 \rightarrow \text{Protein–S–CH}_2\text{–CONH}_2 + \text{HI}$$

Nhóm –SH đã bị khoá thì không tạo lại cầu disulfide một cách ngẫu nhiên (Boja & Fales, 2001). Unimod gọi sản phẩm là carbamidomethyl ("Iodoacetamide derivative"), thành phần thêm vào là H(3) C(2) N O, khối lượng đơn đồng vị +57,021464 Da (Unimod, n.d.). Có thể tự tính lại từ khối lượng đồng vị của các nguyên tử:

$$2 \times 12{,}000000 + 3 \times 1{,}007825 + 14{,}003074 + 15{,}994915 = 57{,}021464\ \text{Da}$$

**Cải biến cố định hay biến đổi.** Khi alkyl hoá gần hoàn toàn, có thể coi mọi Cys đều mang +57,021464 Da. Vì vậy khi tra cứu bằng Mascot (Perkins et al., 1999) hay phần mềm tương tự, Carbamidomethyl (C) được khai báo là cải biến cố định (fixed): phần mềm cộng 57,021464 Da vào mọi Cys. Cải biến có thể có hoặc không, như Oxidation (M), được khai báo là biến đổi (variable): phần mềm thử cả hai dạng. Albumin người có 35 Cys; ở mục 7, 18 trong 34 peptide albumin thuộc cửa sổ đo minh hoạ có chứa Cys. Quên khai báo thì mỗi Cys làm peptide lệch 57,021 Da, và hơn một nửa số peptide dùng được sẽ không khớp.

**Tỷ lệ chất và ủ trong tối.** 50 µl DTT 5 mM chứa 250 nmol DTT, tức 500 nmol nhóm thiol; 20 µl IAA 55 mM chứa 1 100 nmol IAA, hơn gấp đôi số nhóm thiol đó ngay cả khi toàn bộ DTT còn trong gel. IAA dư bảo đảm alkyl hoá hết, nhưng cũng là nguồn của các phản ứng phụ ở mục 8. Müller và Winter (2017) luôn alkyl hoá trong tối để hạn chế các phản ứng phụ không mong muốn.

**Spot cắt từ gel 2D.** Ở điện di hai chiều, thanh IPG được cân bằng trong đệm có DTT rồi trong đệm có iodoacetamide; iodoacetamide alkyl hoá nhóm –SH và làm bước thuỷ phân trong gel cho khối phổ đơn giản hơn (Görg et al., 2007). Spot cắt từ gel 2D vì vậy đã qua một lượt khử – alkyl hoá; quy trình vẫn giữ bước 4–5 để dùng được cho cả băng từ gel SDS-PAGE một chiều.

**Rửa và làm khô lại (bước 6–7).** Gel được rửa bằng 50 µl ABC 25 mM, rồi co lại bằng ACN 100 % trong 15 phút, hai lần, đến khi trắng hẳn; có thể dùng máy cô quay chân không (speed vac) để làm khô. Bước rửa loại IAA dư, cách thường dùng với protein tách từ gel (Boja & Fales, 2001), và đưa gel về đệm của trypsin.

## 5. Khối 3: trypsin

**Quy tắc K/R.** Trypsin cắt liên kết peptide ở phía đầu C của lysine (K) và arginine (R). Olsen et al. (2004) dùng khối phổ có độ chính xác dưới ppm và kết luận trypsin chỉ cắt sau R và K. Peptide không theo quy tắc trypsin chỉ xuất hiện dưới dạng peptide đầu C của protein, hoặc sản phẩm vỡ của peptide tryptic hoàn chỉnh ở phía N của một proline bên trong. Với độ chính xác khối lượng thấp, nhiều protein bị nhận dạng nhầm qua peptide không tryptic, nên nhóm tác giả khuyên tra cứu theo độ đặc hiệu trypsin chặt.

**Cắt trước proline.** Quy tắc "không cắt khi K/R đứng ngay trước P", thường gọi là quy tắc Keil, được Rodriguez et al. (2008) xem lại trên 14,5 triệu phổ MS/MS. Nhóm này thấy số lần cắt trước Pro nhiều hơn dự đoán và đề nghị thuật toán tra cứu chấp nhận các vị trí đó. Nhiều thuật toán nhận dạng peptide vẫn dùng quy tắc này làm tiêu chí lọc (Rodriguez et al., 2008). Khi tra cứu, bạn nên biết phần mềm đang dùng áp quy tắc nào.

**Missed cleavage.** Một vị trí K/R mà trypsin không cắt gọi là missed cleavage (vị trí cắt bị bỏ sót). Thiede et al. (2000) phân tích 104 dịch thuỷ phân trong gel và thấy khoảng 90 % peptide có missed cleavage thuộc ba nhóm: K/R đứng trước P; K/R liền nhau, như KK hay RR; và K/R có aspartic acid hoặc glutamic acid ở bên cạnh. Siepen et al. (2007) ghi nhận các công cụ tra cứu thường xét tối đa một missed cleavage. Mỗi missed cleavage cho phép thêm sẽ nhân số peptide lý thuyết lên: với albumin ở mục 7, 79 peptide không missed cleavage thành 157 peptide khi cho phép một.

**Ủ lạnh trước, 37 °C sau (bước 8).** 10 µl dung dịch trypsin được thêm vào gel đã khô, ủ trên đá hoặc ở 4 °C trong 15 phút, rồi thêm 30 µl ABC 25 mM, dán parafilm và ủ 37 °C qua đêm, tối thiểu 60 phút. Ở nhiệt độ thấp, phản ứng chậm, trong khi gel kịp trương và hút enzyme vào sâu bên trong (Rosenfeld et al., 1992). Thời gian ủ không nhất thiết phải qua đêm: Havliš et al. (2003) khảo sát ảnh hưởng của nhiệt độ, nồng độ enzyme, thời gian và diện tích mảnh gel bằng peptide đánh dấu ¹⁸O, rồi đưa ra protocol 30 phút không làm giảm lượng peptide và độ nhạy so với ủ qua đêm.

**Trypsin cải biến.** Trypsin cũng là protein có K và R, nên trong dung dịch nó tự cắt chính nó (autolysis). Rice et al. (1977) cho thấy methyl hoá khử hầu như không đổi hoạt tính của trypsin bò nhưng làm nó ít tự cắt hơn, vì các lysine bị chuyển thành dimethyllysine, dạng mà trypsin không cắt. Dù vậy, peptide tự cắt của trypsin vẫn là đỉnh quen thuộc trên phổ (mục 7, 8).

## 6. Khối 4: loại muối bằng ZipTip C18

Dịch thuỷ phân còn ABC, muối và các chất từ gel. ZipTip C18 là đầu pipet có một lớp hạt C18 pha đảo (reversed-phase) cố định ở đầu (Millipore, 2001). Peptide bám vào C18 bằng tương tác kỵ nước; muối và ABC không bám nên bị rửa đi; khi tăng acetonitrile, dung môi đủ kỵ nước để kéo peptide ra khỏi hạt. Hình 3 là năm bước ZipTip của quy trình mẫu.

```mermaid
flowchart TB
    A["1. Làm ướt C18: ACN 70 %/TFA 0,1 %, 3 lần"] --> B["2. Cân bằng: TFA 0,1 %, 3 lần"]
    B --> C["3. Hút – đẩy mẫu 15 lần: peptide bám"]
    C --> D["4. Rửa muối: TFA 0,1 %, 7 lần"]
    D --> E["5. Thôi: 2 µl ACN 70 %/TFA 0,1 % lên đĩa có chất nền, 3 lần"]
```
*Hình 3. Năm bước ZipTip C18 trong quy trình mẫu.*

Bước 1 là làm ướt (wetting): hạt C18 kỵ nước, cần dung môi hữu cơ thấm vào trước, và nếu để khô, chúng mất lớp dung môi này trong chưa đầy một phút (Millipore, 2001). Bước 2 mới là cân bằng, đưa cột về điều kiện nạp mẫu. Hướng dẫn của nhà sản xuất làm ướt bằng ACN 50 %, cân bằng và rửa bằng TFA 0,1 %, thôi bằng TFA 0,1 %/ACN 50 % có hoặc không kèm chất nền MALDI (Millipore, 2001). Quy trình mẫu dùng ACN 70 % cho cả làm ướt và thôi.

Mẫu phải được acid hoá bằng TFA đến pH dưới 4, nồng độ TFA cuối 0,1–1 %; mẫu không đủ acid là một nguyên nhân khiến peptide bám kém, và cách sửa là thêm vài microlit TFA 0,5–1 % (Millipore, 2001). Dịch thuỷ phân nằm trong đệm ABC chứ không phải môi trường acid, nên bước acid hoá cần được thêm vào trước khi hút mẫu. Vì hạt C18 khô rất nhanh, hãy giữ đầu tip ngập trong TFA 0,1 % đến ngay trước khi nạp mẫu. Dung lượng của một ZipTip C18 thường khoảng 2,0 µg (Millipore, 2001); một spot rất đậm, như spot albumin, có thể vượt mức này.

StageTip là phiên bản tự làm của cùng nguyên lý: một đĩa nhỏ chứa hạt C18 gắn trong đầu tip, dung lượng 2–4 µg dịch thuỷ phân, thu hồi định lượng 5 fmol dịch thuỷ phân BSA (Rappsilber et al., 2003); khử muối và cô đặc chỉ mất khoảng 5 phút (Rappsilber et al., 2007). Rodzik et al. (2023) báo cáo dùng ZipTip làm độ phủ trình tự sau thuỷ phân trong gel tăng từ 49 % lên 60 % với β-lactoglobulin và từ 20 % lên 26 % với β-casein.

Peptide trong dịch nổi chưa phải toàn bộ peptide. Rosenfeld et al. (1992) thu peptide bằng thôi thụ động; Müller và Winter (2017) chiết thêm ba lần bằng TFA 0,1 %/ACN 50 %, NH4HCO3 0,1 M và ACN 100 % (Bảng 2). Nếu gộp dịch chiết với dịch nổi, cần cô bớt acetonitrile và acid hoá lại trước khi lên ZipTip, vì dung môi hữu cơ cao làm peptide không bám vào C18.

Bước 10 nhỏ 1 µl chuẩn khối lượng lớn và 1 µl chuẩn khối lượng nhỏ lên đĩa, phủ chất nền, để hiệu chuẩn thang khối lượng; xem bài [MALDI-TOF và nhận dạng protein](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/).

## 7. Phân tích in silico: albumin người và trypsin lợn

Mục này là tính toán lý thuyết, không nói gì về hiệu suất thuỷ phân thực tế. Trình tự lấy từ UniProt: albumin người P02768, chuỗi trưởng thành gốc 25–609, dài 585 amino acid (UniProt Consortium, n.d.-a); trypsin lợn P00761 (UniProt Consortium, n.d.-b). Giả định: cắt sau K/R, không cắt khi gốc kế tiếp là P, không missed cleavage, mọi Cys mang +57,021464 Da, khối lượng tính là [M+H]⁺ đơn đồng vị.

Đoạn code dưới đây (chỉ dùng thư viện chuẩn của Python) cắt một đoạn trình tự trypsin lợn và tính [M+H]⁺ của từng peptide.

```python
import re

# Khối lượng đơn đồng vị của gốc amino acid (Da)
MONO = {"G": 57.021464, "A": 71.037114, "S": 87.032028, "P": 97.052764,
        "V": 99.068414, "T": 101.047679, "C": 103.009185, "L": 113.084064,
        "I": 113.084064, "N": 114.042927, "D": 115.026943, "Q": 128.058578,
        "K": 128.094963, "E": 129.042593, "M": 131.040485, "H": 137.058912,
        "F": 147.068414, "R": 156.101111, "Y": 163.063329, "W": 186.079313}
NUOC, PROTON, CAM = 18.010565, 1.007276, 57.021464   # CAM: carbamidomethyl trên Cys

def cat_trypsin(seq):
    """Cắt sau K/R, không cắt khi gốc kế tiếp là P; không missed cleavage."""
    return [p for p in re.split(r"(?<=[KR])(?!P)", seq) if p]

def mh(pep):
    """[M+H]+ đơn đồng vị, mọi Cys đã carbamidomethyl hoá (cải biến cố định)."""
    return sum(MONO[a] for a in pep) + pep.count("C") * CAM + NUOC + PROTON

# Một đoạn trình tự trypsin lợn (UniProt P00761, gốc 54–133)
doan = ("IQVRLGEHNIDVLEGNEQFINAAKIITHPNFNGNTLDNDIMLIKLSSPATLNSR"
        "VATVSLPRSCAAAGTECLISGWGNTK")
for pep in cat_trypsin(doan):
    print(f"{pep:22s} {len(pep):3d} aa  [M+H]+ = {mh(pep):.4f}")
# IQVR                     4 aa  [M+H]+ = 515.3300
# LGEHNIDVLEGNEQFINAAK    20 aa  [M+H]+ = 2211.1040
# IITHPNFNGNTLDNDIMLIK    20 aa  [M+H]+ = 2283.1802
# LSSPATLNSR              10 aa  [M+H]+ = 1045.5636
# VATVSLPR                 8 aa  [M+H]+ = 842.5094
# SCAAAGTECLISGWGNTK      18 aa  [M+H]+ = 1882.8422
```

Hai dòng cần chú ý là VATVSLPR (842,5094) và LGEHNIDVLEGNEQFINAAK (2211,1040), hai peptide tự cắt của trypsin lợn. Vì khối lượng của chúng tính được chính xác từ trình tự và chúng có mặt trong hầu hết dịch thuỷ phân, hai đỉnh này vừa là nhiễu vừa có thể dùng làm điểm hiệu chuẩn nội. Đoạn code thứ hai áp cùng hai hàm lên albumin, tải trình tự trực tiếp từ UniProt:

```python
import urllib.request

url = "https://rest.uniprot.org/uniprotkb/P02768.fasta"
fasta = urllib.request.urlopen(url).read().decode().splitlines()
albumin = "".join(fasta[1:])[24:609]          # chuỗi trưởng thành, gốc 25–609
peps = cat_trypsin(albumin)
dung_duoc = [p for p in peps if 800 <= mh(p) <= 3500]
print(len(albumin), albumin.count("C"), len(peps), len(dung_duoc))
# 585 35 79 34
print(sum("C" in p for p in dung_duoc))
# 18
```

Cửa sổ [M+H]⁺ 800–3500 ở đây được chọn để minh hoạ vùng đo của một phổ MALDI-TOF dùng cho dấu vân tay khối lượng peptide; máy và cách đo khác sẽ có cửa sổ khác. Bảng 3 tóm tắt kết quả.

**Bảng 3.** Peptide tryptic lý thuyết của albumin người (không missed cleavage)

| Chỉ số | Giá trị |
|---|---|
| Chuỗi trưởng thành / số Cys / vị trí K/R đứng trước P | 585 amino acid / 35 / 5 |
| Tổng số peptide | 79 |
| Ngắn hơn 6 amino acid / 6–20 / dài hơn 20 | 38 / 37 / 4 |
| Peptide có [M+H]⁺ trong 800–3500 | 34 |
| Độ phủ trình tự của 34 peptide đó | 73,3 % |
| Peptide chứa Cys / trong đó thuộc 800–3500 | 23 / 18 |
| Số peptide khi cho phép 1 missed cleavage | 157 |

![Độ dài 79 peptide tryptic lý thuyết của albumin người](/vault-assets/bv-05-thuy-phan-protein-trong-gel-1-2caf98e5.webp)
*Hình 4. Độ dài 79 peptide tryptic lý thuyết của albumin người; xanh đậm: [M+H]⁺ trong 800–3500 (tính từ UniProt P02768).*

Gần một nửa số peptide (38/79) ngắn hơn 6 amino acid, trong đó 14 peptide chỉ có một hoặc hai gốc, như K, R hay FK; chúng quá nhẹ để đo và gần như không mang thông tin nhận dạng. Độ dài cũng không phải tiêu chí duy nhất: peptide 6–7 gốc vẫn có thể nhẹ hơn 800, còn cả bốn peptide dài hơn 20 gốc (dài nhất 27) đều dưới 3500. Ngay cả khi đo được mọi peptide trong cửa sổ, độ phủ lý thuyết chỉ khoảng 73 %; peptide nào ion hoá kém thì độ phủ thực tế còn thấp hơn.

![Peptide tryptic lý thuyết dọc chuỗi albumin, 35 Cys và 5 vị trí K/R–P (tính từ UniProt P02768)](/vault-assets/bv-05-thuy-phan-protein-trong-gel-2-a69a4740.webp)
*Hình 5. Peptide tryptic lý thuyết dọc chuỗi albumin, 35 Cys và 5 vị trí K/R–P (tính từ UniProt P02768).*

Ở Hình 5, Cys rải khắp chuỗi, nhiều cặp đứng sát nhau như trong ETYGEMADCCAK hay CCTESLVNR. Năm vị trí K/R–P cũng tạo ra peptide dài hơn dự kiến, ví dụ LVRPEVDVMCTAFHDNEETFLK (22 gốc) vì R đứng trước P không bị cắt. Chín cặp K/R liền nhau trong albumin là nơi missed cleavage dễ xảy ra theo Thiede et al. (2000).

## 8. Xử lý sự cố

Bảng 4 gom các sự cố thường gặp theo dạng "triệu chứng – nguyên nhân – cách tránh".

**Bảng 4.** Xử lý sự cố khi thuỷ phân protein trong gel

| Triệu chứng | Nguyên nhân hay gặp | Cách tránh |
|---|---|---|
| Keratin trong danh sách nhận dạng | da, tóc, quần áo của người làm (Hodge et al., 2013) | găng tay; tủ dòng tầng; đóng hộp đầu tip và chai thuốc thử; hoá chất loại HPLC |
| Đỉnh 842,51 và 2211,10 trong mọi phổ | trypsin tự cắt (mục 7) | trypsin methyl hoá khử (Rice et al., 1977); dùng làm điểm hiệu chuẩn nội |
| Peptide chứa Cys không khớp | chưa khai báo Carbamidomethyl (C) (mục 4) | khai báo cố định |
| +57,021 Da trên peptide không có Cys | IAA dư gắn vào đầu N, K, H, D, E, S, T, Y (Boja & Fales, 2001; Unimod, n.d.) | rửa gel kỹ sau alkyl hoá |
| Ít peptide chứa Met | thuốc thử chứa iod alkyl hoá Met (Müller & Winter, 2017) | cân nhắc acrylamide |
| Lys +114,0429 Da bị gán là ubiquitin hoá | hai carbamidomethyl trùng thành phần GlyGly (Nielsen et al., 2008) | thận trọng với GlyGly khi dùng IAA |
| Ít peptide, phổ nghèo | gel chưa co đủ, còn thuốc nhuộm, SDS (Rosenfeld et al., 1992) | tẩy màu hết, co gel đến trắng hẳn |
| Phổ nhiều muối, peptide bám kém | mẫu chưa đủ acid, C18 bị khô (Millipore, 2001) | acid hoá đến pH dưới 4; giữ tip ngập TFA 0,1 % |
| Peptide kỵ nước không thôi ra | bám quá chặt vào C18 (Millipore, 2001) | tăng ACN khi thôi lên 75–90 % |

**Keratin.** Hodge et al. (2013) dùng dữ liệu từ khoảng 500 lần chạy khối phổ và thấy phần lớn chất nhiễm đến từ chính phòng thí nghiệm: từ người làm (keratin của da, tóc) hoặc từ thuốc thử (như trypsin). Một phòng thí nghiệm từng nhận dạng được keratin cừu trong mẫu; nguồn là chiếc áo len một thành viên mặc trong đợt rét. Vì không loại hẳn được nhiễm protein, nhóm tác giả đề xuất danh sách loại trừ (exclusion list) để máy bỏ qua peptide nhiễm đã biết. Keller et al. (2008) tổng hợp rộng hơn các chất gây nhiễu trong khối phổ. Spot huyết tương mà ra keratin thì trước hết hãy xem lại khâu chuẩn bị mẫu; bài [MALDI-TOF và nhận dạng protein](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/) bàn cách đọc một kết quả như vậy.

**Alkyl hoá quá mức.** Khi để IAA dư trong lúc thuỷ phân, Boja và Fales (2001) thấy N-alkyl hoá ở đầu N peptide là quy luật chứ không phải ngoại lệ, và gặp cả O-alkyl hoá. Müller và Winter (2017) ghi nhận alkyl hoá lệch chỗ ở 7 loại amino acid và ở đầu N với mọi thuốc thử; trong mẫu thuỷ phân trong gel, thuốc thử chứa iod làm số PSM (peptide-spectrum match) chứa Met giảm hơn 9 lần, vì Met bị alkyl hoá rồi mất trung tính khi ion hoá hoặc phân mảnh.

**Hai nhóm carbamidomethyl giống GlyGly.** Nielsen et al. (2008) mô tả một artefact do iodoacetamide giống dấu ubiquitin hoá. Phép tính cho thấy vì sao: 2 × C2H3NO = C4H6N2O2, đúng thành phần gốc GlyGly mà ubiquitin để lại trên lysine sau khi cắt bằng trypsin, nên hai cải biến cùng nặng 114,0429 Da (Unimod, n.d.). Danh sách cải biến biến đổi vì vậy phải tính đến cách chuẩn bị mẫu, chứ không chỉ câu hỏi sinh học.

## 9. Kết quả kỳ vọng, giới hạn và kết luận

Kết quả kỳ vọng của quy trình là định tính: một hỗn hợp peptide sạch muối trên đĩa MALDI, có các đỉnh peptide của protein đích, kèm đỉnh tự cắt của trypsin như 842,51 và 2211,10. Độ nhạy "tốt hơn vài femtomole protein ban đầu" là của protocol chuẩn trong tay nhóm phát triển nó (Shevchenko et al., 2006), không phải con số áp được cho mọi phòng thí nghiệm. Phân tích ở mục 7 chỉ là giới hạn lý thuyết, không thay cho phổ đo thật.

Ba ý cần nhớ:

1. Co gel rồi cho trương trong dung dịch thuốc thử là cách đưa DTT, iodoacetamide và trypsin vào trong gel (Rosenfeld et al., 1992).
2. Mỗi cysteine đã alkyl hoá nặng thêm 57,021464 Da và được khai báo cố định.
3. Đỉnh lạ trên phổ trước hết là dấu vết của chuẩn bị mẫu.

Đọc tiếp: peptide từ bước này đi vào [sắc ký lỏng – khối phổ](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/) hoặc [MALDI-TOF và dấu vân tay khối lượng peptide](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/). Phần nền về cấu trúc protein và cơ sở dữ liệu có ở [proteomics và cấu trúc protein](/blog/proteomics-va-cau-truc-protein/).

## Câu hỏi thường gặp

**Carbamidomethyl (C) nên khai báo là cải biến cố định hay biến đổi?** Cố định, khi protein đã được khử bằng DTT và alkyl hoá bằng iodoacetamide. Phần mềm sẽ cộng 57,021464 Da vào mọi Cys. Oxidation (M) thì khai báo biến đổi, vì methionine có thể bị oxy hoá hoặc không.

**Có bắt buộc ủ trypsin qua đêm không?** Không. Havliš et al. (2003) đưa ra protocol 30 phút cho lượng peptide và độ nhạy không kém ủ qua đêm. Mốc tối thiểu 60 phút trong quy trình mẫu là mức an toàn cho người mới làm.

## Tài liệu tham khảo

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Boja, E. S., & Fales, H. M. (2001). Overalkylation of a protein digest with iodoacetamide. *Analytical Chemistry, 73*(15), 3576–3582. https://doi.org/10.1021/ac0103423

Candiano, G., Bruschi, M., Musante, L., Santucci, L., Ghiggeri, G. M., Carnemolla, B., Orecchia, P., Zardi, L., & Righetti, P. G. (2004). Blue silver: A very sensitive colloidal Coomassie G-250 staining for proteome analysis. *Electrophoresis, 25*(9), 1327–1333. https://doi.org/10.1002/elps.200305844

Georgiou, C. D., Grintzalis, K., Zervoudakis, G., & Papapostolou, I. (2008). Mechanism of Coomassie brilliant blue G-250 binding to proteins: A hydrophobic assay for nanogram quantities of proteins. *Analytical and Bioanalytical Chemistry, 391*(1), 391–403. https://doi.org/10.1007/s00216-008-1996-x

Görg, A., Klaus, A., Lück, C., Weiland, F., & Weiss, W. (2007). *Two-dimensional electrophoresis with immobilized pH gradients for proteome analysis: A laboratory manual*. Technische Universität München. https://web.archive.org/web/20210116143715/https://www.proteomik.wzw.tum.de/fileadmin/documents/2D_Manual-Gorg_2007-short.pdf

Havliš, J., Thomas, H., Šebela, M., & Shevchenko, A. (2003). Fast-response proteomics by accelerated in-gel digestion of proteins. *Analytical Chemistry, 75*(6), 1300–1306. https://doi.org/10.1021/ac026136s

Hodge, K., Ten Have, S., Hutton, L., & Lamond, A. I. (2013). Cleaning up the masses: Exclusion lists to reduce contamination with HPLC-MS/MS. *Journal of Proteomics, 88*, 92–103. https://doi.org/10.1016/j.jprot.2013.02.023

Keller, B. O., Sui, J., Young, A. B., & Whittal, R. M. (2008). Interferences and contaminants encountered in modern mass spectrometry. *Analytica Chimica Acta, 627*(1), 71–81. https://doi.org/10.1016/j.aca.2008.04.043

Millipore Corporation. (2001). *ZipTip pipette tips, Packard BioScience MultiPROBE II compatible: User guide for reversed-phase* (P36404). https://mmsf.ucsd.edu/_files/Zip-tips.pdf

Müller, T., & Winter, D. (2017). Systematic evaluation of protein reduction and alkylation reveals massive unspecific side effects by iodine-containing reagents. *Molecular & Cellular Proteomics, 16*(7), 1173–1187. https://doi.org/10.1074/mcp.M116.064048

Nielsen, M. L., Vermeulen, M., Bonaldi, T., Cox, J., Moroder, L., & Mann, M. (2008). Iodoacetamide-induced artifact mimics ubiquitination in mass spectrometry. *Nature Methods, 5*(6), 459–460. https://doi.org/10.1038/nmeth0608-459

Olsen, J. V., Ong, S.-E., & Mann, M. (2004). Trypsin cleaves exclusively C-terminal to arginine and lysine residues. *Molecular & Cellular Proteomics, 3*(6), 608–614. https://doi.org/10.1074/mcp.T400003-MCP200

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Rappsilber, J., Ishihama, Y., & Mann, M. (2003). Stop and go extraction tips for matrix-assisted laser desorption/ionization, nanoelectrospray, and LC/MS sample pretreatment in proteomics. *Analytical Chemistry, 75*(3), 663–670. https://doi.org/10.1021/ac026117i

Rappsilber, J., Mann, M., & Ishihama, Y. (2007). Protocol for micro-purification, enrichment, pre-fractionation and storage of peptides for proteomics using StageTips. *Nature Protocols, 2*(8), 1896–1906. https://doi.org/10.1038/nprot.2007.261

Rice, R. H., Means, G. E., & Brown, W. D. (1977). Stabilization of bovine trypsin by reductive methylation. *Biochimica et Biophysica Acta (BBA) – Protein Structure, 492*(2), 316–321. https://doi.org/10.1016/0005-2795(77)90082-4

Rodriguez, J., Gupta, N., Smith, R. D., & Pevzner, P. A. (2008). Does trypsin cut before proline? *Journal of Proteome Research, 7*(1), 300–305. https://doi.org/10.1021/pr0705035

Rodzik, A., Railean, V., Pomastowski, P., Buszewski, B., & Szumski, M. (2023). Immobilized enzyme microreactors for analysis of tryptic peptides in β-casein and β-lactoglobulin. *Scientific Reports, 13*, Article 16551. https://doi.org/10.1038/s41598-023-43521-z

Rosenfeld, J., Capdevielle, J., Guillemot, J. C., & Ferrara, P. (1992). In-gel digestion of proteins for internal sequence analysis after one- or two-dimensional gel electrophoresis. *Analytical Biochemistry, 203*(1), 173–179. https://doi.org/10.1016/0003-2697(92)90061-B

Shevchenko, A., Tomas, H., Havliš, J., Olsen, J. V., & Mann, M. (2006). In-gel digestion for mass spectrometric characterization of proteins and proteomes. *Nature Protocols, 1*(6), 2856–2860. https://doi.org/10.1038/nprot.2006.468

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Siepen, J. A., Keevil, E.-J., Knight, D., & Hubbard, S. J. (2007). Prediction of missed cleavage sites in tryptic peptides aids protein identification in proteomics. *Journal of Proteome Research, 6*(1), 399–408. https://doi.org/10.1021/pr060507u

Thiede, B., Lamer, S., Mattow, J., Siejak, F., Dimmler, C., Rudel, T., & Jungblut, P. R. (2000). Analysis of missed cleavage sites, tryptophan oxidation and N-terminal pyroglutamylation after in-gel tryptic digestion. *Rapid Communications in Mass Spectrometry, 14*(6), 496–502. https://doi.org/10.1002/(SICI)1097-0231(20000331)14:6<496::AID-RCM899>3.0.CO;2-1

UniProt Consortium. (n.d.-a). *Albumin, Homo sapiens (P02768, ALBU_HUMAN)*. UniProtKB. Truy cập ngày 25/12/2026, từ https://rest.uniprot.org/uniprotkb/P02768.fasta

UniProt Consortium. (n.d.-b). *Trypsin, Sus scrofa (P00761, TRYP_PIG)*. UniProtKB. Truy cập ngày 25/12/2026, từ https://rest.uniprot.org/uniprotkb/P00761.fasta

Unimod. (n.d.). *Unimod protein modifications for mass spectrometry: Carbamidomethyl (accession 4) và GlyGly*. Truy cập ngày 25/12/2026, từ https://www.unimod.org/xml/unimod.xml
