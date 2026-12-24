---
title: 'Nhân đôi DNA, phiên mã và dịch mã: thí nghiệm kinh điển và công thức'
type: article
tags:
  - article
  - biology
  - molecular-biology
  - genetics
  - history-of-science
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Nhân đôi DNA, phiên mã
  và dịch mã.md
url: /blog/nhan-doi-dna-phien-ma-va-dich-ma/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 4
translationUrl: /en/blog/nhan-doi-dna-phien-ma-va-dich-ma/
translationTitle: >-
  DNA Replication, Transcription, and Translation: Classic Experiments and
  Formulas
description: >-
  Nhân đôi DNA, phiên mã, dịch mã và mã di truyền qua các thí nghiệm gốc
  1950–2000, kèm chứng minh công thức 2^k, đoạn mồi m + 2 và quan hệ gen–mRNA.
isIndex: false
---
Nhân đôi DNA, phiên mã và dịch mã là ba bước của dòng thông tin di truyền DNA → RNA → protein mà Francis Crick gọi là central dogma; mã di truyền là quy tắc đọc mRNA theo từng bộ ba nucleotide. Mỗi "nguyên tắc" quen thuộc trong sách giáo khoa, từ bổ sung, bán bảo tồn đến bộ ba không gối nhau, là kết luận của một thí nghiệm cụ thể trong giai đoạn 1950–2000, chẳng hạn thí nghiệm ¹⁵N/¹⁴N của Meselson và Stahl năm 1958. Với người làm bài tập, con số then chốt là: sau $k$ lần nhân đôi, một phân tử $N$ nucleotide cần $(2^k-1)N$ nucleotide từ môi trường ở mọi mô hình nhân đôi, còn câu "luôn có 2 phân tử mang mạch cũ" chỉ đúng với mô hình bán bảo tồn. Bài viết dành cho học sinh chuyên sinh, người ôn thi và sinh viên năm đầu. Mỗi mục có một hộp thí nghiệm, phần chứng minh công thức kèm giả định, và đoạn code Python để bạn tự kiểm tra.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Cặp base A–T, G–C (Watson & Crick, 1953) là nền của mọi công thức A/T/G/C, kể cả quan hệ giữa gen và mRNA.
- Nhân đôi bán bảo tồn được chứng minh bằng ly tâm gradient CsCl (Meselson & Stahl, 1958); công thức "nucleotide môi trường" không phân biệt được các mô hình, công thức "phân tử còn mạch cũ" thì có.
- DNA polymerase chỉ kéo dài từ đầu 3'-OH có sẵn, nên cần đoạn mồi RNA do primase tổng hợp, và một mạch phải tổng hợp thành đoạn Okazaki.
- Mã bộ ba, không gối nhau, thoái hoá và gần như phổ biến; ti thể người đọc UGA thành Trp.
- Dịch mã xảy ra trên ribosome tự do, ribosome gắn lưới nội chất và trong ti thể, lục lạp; trung tâm tạo liên kết peptide của ribosome là RNA.

</div>

## 1. Dòng thông tin DNA → RNA → protein

Mỗi quá trình làm một việc. **Nhân đôi DNA (DNA replication)** tạo bản sao của toàn bộ hệ gen trước khi tế bào phân chia. **Phiên mã (transcription)** chép trình tự của một gen thành RNA. **Dịch mã (translation)** đọc mRNA để nối amino acid thành chuỗi polypeptide. Thông tin được mã hoá ở ba cấp: trên mạch gốc của DNA là bộ ba mã gốc (triplet), trên mRNA là bộ ba mã sao (codon), và trên tRNA là bộ ba đối mã (anticodon) bắt cặp bổ sung với codon.

```mermaid
flowchart TB
    D[DNA] -->|nhân đôi| D2[DNA]
    D -->|phiên mã| R[mRNA]
    R -->|"dịch mã (tRNA, ribosome)"| P[Chuỗi polypeptide]
    P --> PR[Protein có chức năng]
```

Crick (1970) viết lại khái niệm central dogma để sửa một cách hiểu phổ biến: đây không phải trình tự các bước "DNA làm ra RNA làm ra protein", mà là phát biểu về những hướng truyền thông tin trình tự được phép. Điều bị cấm là thông tin đi từ protein ngược về acid nucleic. Phần thảo luận ở mục 9 quay lại ý này.

Bảng 1 xếp các thí nghiệm được nhắc trong bài theo thời gian. Phần lớn chúng diễn ra trong khoảng 1950–1970, khi sinh học phân tử còn là một ngành mới.

**Bảng 1.** Các mốc thí nghiệm dùng trong bài.

| Năm | Tác giả | Kết quả | Mục |
|---|---|---|---|
| 1950 | Chargaff | A ≈ T, G ≈ C trong DNA | 2 |
| 1953 | Watson, Crick | Xoắn kép, cặp base bổ sung | 2 |
| 1957 | Taylor, Woods, Hughes | Nhiễm sắc thể đậu tằm nhân đôi bán bảo tồn | 3 |
| 1958 | Meselson, Stahl | Nhân đôi bán bảo tồn ở *E. coli* | 3 |
| 1958 | Lehman, Kornberg và cộng sự | Tinh sạch DNA polymerase | 4 |
| 1958 | Hoagland và cộng sự | RNA hoà tan (tRNA) mang amino acid | 8 |
| 1961 | Brenner, Jacob, Meselson | RNA trung gian không bền (mRNA) | 6 |
| 1961 | Crick, Barnett, Brenner, Watts-Tobin | Mã bộ ba, không gối nhau | 7 |
| 1961 | Nirenberg, Matthaei | UUU mã hoá Phe | 7 |
| 1963 | Cairns | Nhiễm sắc thể *E. coli* vòng, dạng θ | 5 |
| 1963 | Warner, Knopf, Rich | Polysome | 8 |
| 1964 | Marcker, Sanger | N-formyl-methionyl-tRNA | 8 |
| 1966 | Crick | Giả thuyết wobble | 7 |
| 1966 | Morgan, Wells, Khorana | Gán codon bằng polymer lặp | 7 |
| 1968 | Okazaki và cộng sự | Tổng hợp gián đoạn | 4 |
| 1968 | Huberman, Riggs | Nhiều đơn vị tái bản ở động vật có vú | 5 |
| 1972–1973 | Watson; Olovnikov | Vấn đề sao chép đầu mút | 5 |
| 1975 | Blobel, Dobberstein | Ribosome gắn màng, peptide tín hiệu | 8 |
| 1977 | Berget, Moore, Sharp | mRNA được nối từ các đoạn rời | 6 |
| 1978 | Rowen, Kornberg | Primase (DnaG) | 4 |
| 1979 | Barrell, Bankier, Drouin | Mã di truyền ti thể người khác mã chuẩn | 7 |
| 2000 | Nissen và cộng sự | Ribosome là ribozyme | 8 |

## 2. Cặp base bổ sung: nền của mọi công thức A/T/G/C

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm: thành phần base của DNA</p>

**Câu hỏi:** DNA có phải chuỗi lặp đơn điệu của bốn nucleotide không? **Thiết kế:** Chargaff (1950) thuỷ phân DNA từ nhiều nguồn và định lượng từng loại base. **Kết quả:** lượng adenine xấp xỉ thymine, guanine xấp xỉ cytosine, nhưng tỉ lệ (A+T)/(G+C) thay đổi theo loài. **Kết luận:** DNA mang tính đặc trưng loài, và có một quy luật ghép cặp chưa được giải thích.

</div>

Ba năm sau, Watson và Crick (1953) đưa ra lời giải: DNA gồm hai mạch polynucleotide xoắn quanh một trục, chạy ngược chiều nhau, với adenine luôn ghép với thymine và guanine với cytosine. Các base xếp cách nhau 3,4 Å dọc trục xoắn. Hai tác giả viết ngay trong bài rằng sự ghép cặp đặc hiệu này gợi ý một cơ chế sao chép vật liệu di truyền. Chi tiết về cấu tạo nucleotide có trong bài [thành phần hoá học của tế bào](/blog/thanh-phan-hoa-hoc-cua-te-bao/).

**Chứng minh 1: $A = T$ và $G = C$.** Gọi mạch 1 và mạch 2 là hai mạch bổ sung. Mỗi A trên mạch 1 đối diện một T trên mạch 2, nên $A_1 = T_2$; tương tự $T_1 = A_2$, $G_1 = C_2$, $C_1 = G_2$. Cộng lại: $A = A_1 + A_2 = T_2 + T_1 = T$. Cách làm giống hệt cho $G = C$. Hệ quả: $A + G = T + C = N/2$, với $N$ là tổng số nucleotide.

**Chứng minh 2: $\%A = (\%A_1 + \%A_2)/2$.** Mỗi mạch có $N/2$ nucleotide. Nếu $\%A_i$ tính trên số nucleotide của mạch $i$ thì $A_i = \%A_i \cdot N/2$, do đó

$$\%A = \frac{A_1 + A_2}{N} = \frac{\%A_1 \cdot N/2 + \%A_2 \cdot N/2}{N} = \frac{\%A_1 + \%A_2}{2}.$$

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp</p>

Công thức chỉ đúng khi $\%A_1$ là phần trăm **trên một mạch**. Nếu đề cho "A₁ chiếm 10% tổng số nucleotide của gen" thì $A_1 = 0{,}1N$, và không được chia đôi nữa.

</div>

<div class="callout callout-example">
<p class="callout-title">Ví dụ số</p>

Một gen có $N = 3000$ nucleotide; trên mạch 1, A chiếm 20% và T chiếm 30% số nucleotide của mạch. Mỗi mạch có 1500 nucleotide, nên $A_1 = 300$ và $T_1 = 450$. Vì $A_2 = T_1$, ta có $A = T = A_1 + T_1 = 750$, tức 25% số nucleotide của gen, đúng bằng $(20\% + 30\%)/2$. Từ $A + G = N/2$ suy ra $G = C = 1500 - 750 = 750$.

</div>

## 3. Nhân đôi bán bảo tồn: ba mô hình, một ống ly tâm

Mô hình xoắn kép gợi ý cách sao chép nhưng chưa nói hai mạch con phân chia ra sao. Có ba khả năng (IGNOU, n.d.-a). Theo mô hình **bảo tồn**, phân tử mẹ giữ nguyên, phân tử con được tổng hợp hoàn toàn mới. Theo mô hình **bán bảo tồn**, mỗi phân tử con có một mạch cũ và một mạch mới. Theo mô hình **phân tán**, chất cũ và chất mới xen lẫn trên cả hai mạch.

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm Meselson–Stahl (1958)</p>

**Câu hỏi:** mô hình nào đúng? **Thiết kế:** nuôi *E. coli* nhiều thế hệ trong môi trường chỉ có ¹⁵N để DNA "nặng", rồi chuyển sang môi trường ¹⁴N. Lấy mẫu sau mỗi thế hệ, ly tâm DNA trong gradient cesium chloride (CsCl) để các phân tử dừng ở vị trí đúng với tỉ trọng của chúng. **Kết quả:** sau một thế hệ chỉ có một băng ở vị trí trung gian (lai); sau hai thế hệ có hai băng, lai và nhẹ, với lượng bằng nhau. **Kết luận:** băng lai duy nhất ở thế hệ 1 loại mô hình bảo tồn; sự xuất hiện băng nhẹ ở thế hệ 2 loại mô hình phân tán (Meselson & Stahl, 1958).

</div>

Hình 1 cho thấy vì sao hai thế hệ là đủ. Đây là dự đoán của từng mô hình do mô phỏng tạo ra, không phải dữ liệu đo.

![Băng DNA dự đoán trong gradient CsCl theo ba mô hình, thế hệ 0–3 sau khi chuyển từ ¹⁵N sang ¹⁴N](/vault-assets/bv-04-nhan-oi-dna-phien-ma-va-dich-ma-1-ed620ae6.webp)
*Hình 1. Băng DNA dự đoán trong gradient CsCl theo ba mô hình, thế hệ 0–3 sau khi chuyển từ ¹⁵N sang ¹⁴N. Độ dày băng tỉ lệ với phần phân tử; số bên cạnh là số phân tử ở băng đó trên tổng số. Dữ liệu mô phỏng; số phân tử ở mỗi băng khớp với kết quả của đoạn code ở mục 9.*

Ở nhân thực, Taylor, Woods và Hughes (1957) cho rễ đậu tằm (*Vicia faba*) nhân đôi trong môi trường có thymidine đánh dấu bằng tritium (³H), sau đó chuyển sang môi trường không đánh dấu, rồi dùng phóng xạ tự ghi để xem nhiễm sắc tử nào mang phóng xạ. Kiểu phân bố phóng xạ qua các lần phân bào tương thích với nhân đôi bán bảo tồn ở mức nhiễm sắc thể.

**Chứng minh các công thức.** Gọi $N$ là số nucleotide của phân tử mẹ, $k$ là số lần nhân đôi.

1. Mỗi lần nhân đôi, số phân tử gấp đôi: sau $k$ lần có $2^k$ phân tử, tức $2^{k+1}$ mạch.
2. Tổng nucleotide trong $2^k$ phân tử là $2^k N$. Phân tử mẹ góp $N$ nucleotide cũ, nên nucleotide lấy từ môi trường là $(2^k - 1)N$. Với từng loại: $A_{mt} = T_{mt} = (2^k-1)A$, $G_{mt} = C_{mt} = (2^k-1)G$.
3. Theo mô hình bán bảo tồn, hai mạch cũ không bao giờ bị cắt và luôn nằm ở hai phân tử khác nhau, nên có đúng **2 phân tử mang mạch cũ**, $2^k - 2$ phân tử hoàn toàn mới, và $2^{k+1} - 2$ mạch mới.

Bước 2 chỉ dựa trên bảo toàn vật chất, nên đúng với **cả ba mô hình**. Bước 3 thì phụ thuộc mô hình. Mô hình bảo tồn cho 1 phân tử cũ nguyên vẹn và $2^k - 1$ phân tử mới; mô hình phân tán cho mọi phân tử đều lẫn chất cũ. Bảng 2 đếm cụ thể.

**Bảng 2.** Số phân tử theo tỉ trọng sau $k$ lần nhân đôi (mô phỏng, phân tử mẹ ¹⁵N/¹⁵N, môi trường ¹⁴N).

| $k$ | Bảo tồn (nặng / nhẹ) | Bán bảo tồn (lai / nhẹ) | Phân tán (tất cả lẫn) |
|---|---|---|---|
| 1 | 1 / 1 | 2 / 0 | 2 |
| 2 | 1 / 3 | 2 / 2 | 4 |
| 3 | 1 / 7 | 2 / 6 | 8 |

Vì vậy bài tập kiểu "chuyển vi khuẩn từ ¹⁵N sang ¹⁴N, sau $k$ thế hệ có bao nhiêu phân tử chứa ¹⁵N" chính là câu hỏi mà Meselson và Stahl đã trả lời bằng thực nghiệm.

Lấy lại gen 3000 nucleotide ở mục 2 và cho nhân đôi 3 lần. Có $2^3 = 8$ phân tử con. Môi trường cung cấp $(2^3 - 1) \times 3000 = 21\,000$ nucleotide, trong đó $A_{mt} = T_{mt} = 7 \times 750 = 5250$. Theo mô hình bán bảo tồn, 2 phân tử còn mang mạch cũ, 6 phân tử hoàn toàn mới, và có $2^4 - 2 = 14$ mạch mới. Một câu hỏi dễ trả lời sai là "bao nhiêu phân tử chứa ¹⁴N": đáp án là cả 8, vì hai phân tử lai cũng có một mạch ¹⁴N. Câu "bao nhiêu phân tử chỉ chứa ¹⁴N" mới cho đáp án 6.

## 4. Bộ máy nhân đôi: polymerase, đoạn mồi và đoạn Okazaki

Năm 1958, nhóm của Arthur Kornberg tinh sạch một phần enzyme từ *E. coli* có khả năng tổng hợp DNA trong ống nghiệm. Phản ứng cần bốn loại deoxyribonucleoside triphosphate làm nguyên liệu và cần DNA có sẵn làm khuôn (Lehman et al., 1958). Enzyme này về sau được gọi là DNA polymerase I.

**Chiều 5' → 3' và nhu cầu đoạn mồi.** DNA polymerase chỉ nối nucleotide mới vào đầu 3'-OH của một chuỗi đã có, nên mạch mới luôn kéo dài theo chiều 5' → 3' và enzyme không tự khởi đầu được một chuỗi (IGNOU, n.d.-a). Đầu 3'-OH đầu tiên do một đoạn RNA ngắn cung cấp, gọi là đoạn mồi (primer).

**Enzyme tổng hợp đoạn mồi là primase.** Ở *E. coli*, Rowen và Kornberg (1978) chứng minh protein DnaG (sản phẩm gen *dnaG*) là enzyme khởi đầu chuỗi DNA và đặt tên là primase. Ở nhân thực, hoạt tính primase nằm trong phức hợp DNA polymerase α–primase (IGNOU, n.d.-a). Primase đúng là một RNA polymerase phụ thuộc DNA, nhưng khác enzyme phiên mã: nó tạo đoạn RNA rất ngắn chỉ để làm mồi, không nhận biết promoter, và sản phẩm của nó bị loại bỏ sau đó.

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm Okazaki (1968)</p>

**Câu hỏi:** hai mạch khuôn ngược chiều nhau, mà polymerase chỉ đi một chiều, vậy mạch thứ hai được tổng hợp thế nào? **Thiết kế:** cho tế bào *E. coli* tiếp xúc với thymidine phóng xạ trong vài giây (đánh dấu xung), rồi phân tích kích thước DNA mới tổng hợp. **Kết quả:** DNA mới ban đầu ở dạng các đoạn ngắn, sau một thời gian mới gắn thành chuỗi dài. **Kết luận:** ít nhất một mạch được tổng hợp gián đoạn (Okazaki et al., 1968).

</div>

Các đoạn ngắn này mang tên đoạn Okazaki (Okazaki fragment). Mạch được tổng hợp cùng hướng với chạc sao chép là mạch liên tục (leading strand); mạch kia là mạch gián đoạn (lagging strand). Mỗi đoạn Okazaki bắt đầu bằng một mồi RNA (Ogawa & Okazaki, 1980). Ở *E. coli* đoạn Okazaki dài khoảng 1200 nucleotide; ở nhân thực chúng ngắn hơn nhiều, và độ dài gắn với khoảng cách giữa các nucleosome (Balakrishnan & Bambara, 2013). Sau đó mồi RNA được loại bỏ, khoảng trống được lấp bằng DNA, và DNA ligase nối các đoạn lại.

<div class="callout callout-warning">
<p class="callout-title">Liên tục hay gián đoạn là chuyện của từng chạc</p>

Một mạch mới không "liên tục" hay "gián đoạn" trên toàn bộ chiều dài. Trong một bong bóng tái bản, cùng một mạch mới được tổng hợp liên tục ở chạc này nhưng gián đoạn ở chạc kia, vì hai chạc đi ngược hướng còn polymerase luôn kéo dài theo chiều 5' → 3' (xem Hình 2 ở mục 5).

</div>

Ngoài polymerase, primase và ligase, chạc sao chép còn cần helicase tách hai mạch, protein liên kết mạch đơn (SSB) giữ mạch đơn không xoắn lại, topoisomerase (ở vi khuẩn có gyrase) giải lực xoắn tích tụ phía trước chạc, và kẹp trượt (sliding clamp) giữ polymerase bám khuôn (IGNOU, n.d.-a).

**Nơi xảy ra.** Ở nhân sơ, nhân đôi xảy ra trên nhiễm sắc thể và plasmid trong tế bào chất. Ở nhân thực, phần lớn diễn ra trong nhân, nhưng ti thể và lục lạp có hệ gen riêng và tự nhân đôi (xem [bào quan và nhân tế bào](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/)).

## 5. Đơn vị tái bản và công thức đoạn mồi

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm Cairns (1963)</p>

Cairns nuôi *E. coli* với thymidine đánh dấu ³H, tách nhiễm sắc thể nhẹ nhàng để không gãy rồi chụp phóng xạ tự ghi. Ảnh cho thấy nhiễm sắc thể là một vòng khép kín, và phân tử đang nhân đôi có dạng giống chữ θ (Cairns, 1963).

</div>

Hình dạng θ phù hợp với nhân đôi đi theo hai chạc từ một điểm khởi đầu (IGNOU, n.d.-a). Toàn bộ nhiễm sắc thể vòng của vi khuẩn là một đơn vị tái bản (replicon). Ở động vật có vú, Huberman và Riggs (1968) kéo thẳng sợi DNA đã đánh dấu và chụp phóng xạ tự ghi, thấy nhiều đoạn đang nhân đôi xếp nối tiếp nhau trên cùng một sợi: mỗi nhiễm sắc thể nhân thực có nhiều đơn vị tái bản.

**Chứng minh công thức "số đoạn mồi = số đoạn Okazaki + 2".** Bài tập thường dùng $k$ cho số đoạn Okazaki, trùng với $k$ là số lần nhân đôi ở mục 3; bài này dùng $m$ cho số đoạn Okazaki. Công thức đứng trên ba giả định:

1. Mỗi đoạn Okazaki cần đúng một đoạn mồi.
2. Mỗi đơn vị tái bản có hai chạc đi ngược chiều nhau.
3. Ở mỗi chạc, mạch liên tục chỉ cần một đoạn mồi ở gần điểm khởi đầu.

Từ đó, một đơn vị tái bản có $m$ đoạn Okazaki (tính cả hai chạc) cần $m + 2$ đoạn mồi. Với $r$ đơn vị tái bản có tổng $m$ đoạn Okazaki, số đoạn mồi là $m + 2r$. Nếu phân tử nhân đôi $k$ lần và lần nào cũng giống nhau, tổng số "lần nhân đôi một phân tử" là $1 + 2 + \dots + 2^{k-1} = 2^k - 1$, nên tổng số đoạn mồi là $(m + 2r)(2^k - 1)$.

![Một bong bóng tái bản với 3 đoạn Okazaki ở mỗi chạc (m = 6)](/vault-assets/bv-04-nhan-oi-dna-phien-ma-va-dich-ma-2-3797e456.webp)
*Hình 2. Một bong bóng tái bản với 3 đoạn Okazaki ở mỗi chạc (m = 6). Hai mạch liên tục mỗi mạch một mồi (số 1, 2), sáu đoạn Okazaki mỗi đoạn một mồi: tổng 8 = 6 + 2. Sơ đồ tự vẽ, không theo tỉ lệ.*

Khi giả định thay đổi, công thức thay đổi theo. Nếu đơn vị tái bản chỉ có một chạc (nhân đôi một chiều, gặp ở một số vi khuẩn theo IGNOU, n.d.-a), số mồi là $m + 1$. Công thức cũng là mô hình đếm: ở điểm khởi đầu thực tế, cách mạch liên tục được mồi phức tạp hơn ba giả định trên.

**Vấn đề sao chép đầu mút.** Với DNA thẳng của nhân thực, khi mồi RNA ở đầu tận cùng của mạch gián đoạn bị loại bỏ, không còn đầu 3'-OH nào phía trước để polymerase lấp chỗ trống. Watson (1972) và Olovnikov (1973) độc lập chỉ ra rằng vì thế mỗi lần nhân đôi DNA thẳng có thể ngắn đi một chút ở đầu mút. Đây là lý do nhiễm sắc thể nhân thực có telomere; chi tiết để dành cho bài về sửa sai và đột biến.

## 6. Phiên mã: tìm ra RNA trung gian

Đến cuối thập niên 1950, người ta biết protein được tổng hợp trên ribosome, nhưng chưa rõ thông tin từ gen tới ribosome bằng cách nào.

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm Brenner–Jacob–Meselson (1961)</p>

**Câu hỏi:** mỗi gen có ribosome "riêng" mang thông tin, hay ribosome là bộ máy chung đọc một bản sao tạm thời? **Thiết kế:** nuôi *E. coli* trong môi trường đồng vị nặng để ribosome nặng, rồi cho nhiễm phage T4 và chuyển sang môi trường nhẹ. **Kết quả:** sau nhiễm, tế bào chỉ tổng hợp protein của phage, nhưng không tạo ribosome mới; RNA phage mới tổng hợp gắn vào ribosome nặng có sẵn. **Kết luận:** thông tin do một RNA không bền mang tới ribosome, ribosome không mang thông tin riêng của gen (Brenner et al., 1961).

</div>

RNA trung gian đó là mRNA. **Gen** là một đoạn DNA mang thông tin mã hoá một sản phẩm xác định (chuỗi polypeptide hoặc RNA). Gen cấu trúc gồm ba vùng: vùng điều hoà ở đầu 3' của mạch gốc, nơi RNA polymerase nhận biết và bám vào; vùng mã hoá; và vùng kết thúc (Bộ Giáo dục và Đào tạo, n.d.). Khi phiên mã, RNA polymerase vừa làm gen tháo xoắn vừa tổng hợp RNA, trượt dọc mạch gốc theo chiều 3' → 5', nên mRNA được tổng hợp theo chiều 5' → 3'.

**Chứng minh các quan hệ giữa gen và mRNA.** Giả sử mạch 2 là mạch gốc. mRNA bổ sung với mạch 2, nên có trình tự giống mạch 1, chỉ thay T bằng U:

$$A_m = T_2 = A_1, \quad U_m = A_2 = T_1, \quad G_m = C_2 = G_1, \quad C_m = G_2 = C_1.$$

Suy ra $A_m + U_m = A_1 + T_1 = A_{gen}$ và $G_m + C_m = G_{gen}$. Số ribonucleotide của mRNA bằng một nửa số nucleotide của gen, $N_{RNA} = N/2$, và chiều dài $L = (N/2) \times 3{,}4$ Å.

**Giới hạn.** Hai công thức $N_{gen} = 2N_{RNA}$ và $L_{gen} = L_{RNA}$ chỉ đúng khi "gen" là đoạn được phiên mã và RNA là bản phiên mã sơ cấp. Vùng điều hoà không được phiên mã thành mRNA. Ở nhân thực, nhiều gen phân mảnh: Berget, Moore và Sharp (1977) phát hiện mRNA của adenovirus được ghép từ các đoạn nằm cách xa nhau trên DNA, tức là có những đoạn (intron) bị cắt bỏ khi tạo mRNA trưởng thành. Khi đó mRNA trưởng thành ngắn hơn gen. Đề bài thường ngầm giả định gen không phân mảnh; khi đọc đề, hãy tìm giả định đó.

<div class="callout callout-example">
<p class="callout-title">Từ mạch gốc đến chuỗi amino acid</p>

Mạch gốc 3'-TAC GGA TTC-5' cho mRNA 5'-AUG CCU AAG-3' (T → A, A → U, G → C, C → G). Ba codon này mã hoá Met – Pro – Lys theo mã chuẩn. Ba triplet trên mạch gốc là TAC, GGA, TTC; ba anticodon trên các tRNA tương ứng là UAC, GGA, UUC (viết theo chiều 3' → 5'). Một trình tự, ba cách gọi, tuỳ đang đứng trên DNA, mRNA hay tRNA.

</div>

## 7. Mã di truyền: phá mã bằng di truyền học và hoá sinh

Có 4 loại nucleotide và 20 amino acid. Mã bộ đôi chỉ có $4^2 = 16$ tổ hợp, không đủ; mã bộ ba có $4^3 = 64$, thừa. Nhưng lập luận số học chưa phải bằng chứng.

<div class="callout callout-example">
<p class="callout-title">Thí nghiệm Crick–Brenner (1961)</p>

**Thiết kế:** gây đột biến thêm hoặc mất một nucleotide ở gen rII của phage T4, rồi tổ hợp các đột biến với nhau. **Kết quả:** một đột biến thêm (+) hoặc mất (−) làm hỏng gen; tổ hợp + với − ở gần nhau phục hồi chức năng; tổ hợp ba đột biến cùng dấu cũng phục hồi chức năng. **Kết luận:** mã được đọc từ một điểm cố định, theo từng nhóm nucleotide không gối nhau, và số nucleotide mỗi nhóm nhiều khả năng là 3 (Crick et al., 1961).

</div>

Cùng năm, Nirenberg và Matthaei (1961) đưa poly(U), một RNA tổng hợp chỉ gồm uracil, vào hệ tổng hợp protein không tế bào từ *E. coli* và thu được polyphenylalanine: UUU mã hoá phenylalanine. Các codon còn lại được gán dần, trong đó nhóm của Khorana dùng RNA tổng hợp có trình tự lặp lại (ví dụ lặp bộ ba) để xác định thêm nhiều codon (Morgan et al., 1966).

Kết quả là bảng 64 codon: 61 codon mã hoá amino acid, 3 codon kết thúc (UAA, UAG, UGA). Mã di truyền có bốn đặc điểm:

- **Đọc liên tục theo bộ ba, không gối nhau**, từ một điểm xác định (Crick et al., 1961).
- **Thoái hoá**: nhiều codon cùng mã hoá một amino acid, trừ AUG (Met) và UGG (Trp) trong mã chuẩn.
- **Đặc hiệu**: mỗi codon chỉ mã hoá một amino acid.
- **Phổ biến**: hầu hết sinh vật dùng chung một bộ mã, trừ một vài ngoại lệ (Bộ Giáo dục và Đào tạo, n.d.).

**Wobble.** Crick (1966) đề xuất rằng base thứ ba của codon bắt cặp "lỏng" với base đầu của anticodon. Chẳng hạn inosine ở anticodon có thể bắt cặp với U, C hoặc A. Nhờ vậy một tRNA đọc được nhiều codon, và tế bào không cần đủ 61 loại tRNA.

**Ngoại lệ của tính phổ biến.** Barrell, Bankier và Drouin (1979) so sánh trình tự gen cytochrome oxidase II trên DNA ti thể người với protein tương ứng và thấy UGA mã hoá tryptophan, còn AUA có thể mã hoá methionine. Bảng mã ti thể động vật có xương sống của NCBI còn ghi AGA và AGG là codon kết thúc, kèm chú thích rằng ở người hai codon này thực tế gây dịch khung −1 (National Center for Biotechnology Information [NCBI], n.d.).

**Bảng 3.** Một số khác biệt giữa mã chuẩn và mã ti thể người.

| Codon | Mã chuẩn | Ti thể người | Nguồn |
|---|---|---|---|
| UGA | kết thúc | Trp | Barrell et al. (1979); NCBI (n.d.) |
| AUA | Ile | Met | Barrell et al. (1979, "có thể"); NCBI (n.d.) |
| AGA | Arg | kết thúc (trong bảng NCBI) | NCBI (n.d.) |
| AGG | Arg | kết thúc (trong bảng NCBI) | NCBI (n.d.) |

Như vậy trong ti thể người, Met có hai codon (AUG, AUA) và Trp có hai codon (UGG, UGA): nhận xét "AUG và UGG là codon duy nhất" chỉ đúng với mã chuẩn. Khi truy cập ngày 12/11/2026, trang Genetic Codes của NCBI liệt kê 27 bảng mã, gồm mã chuẩn, các mã ti thể, mã của vi khuẩn và plastid, và mã nhân của một số nhóm như trùng lông (NCBI, n.d.).

Tính đặc hiệu cũng cần một chú thích. Codon UGA, vốn là codon kết thúc, trong một số gen lại được đọc thành selenocysteine nhờ một cấu trúc đặc biệt trên mRNA. Selenocysteine được xem là amino acid thứ 21 và có tRNA riêng (Böck et al., 1991). Cùng một codon mang hai nghĩa, tuỳ ngữ cảnh của mRNA. Knight, Freeland và Landweber (2001) tổng hợp các biến thể này và lập luận rằng mã di truyền vẫn có thể tiến hoá.

## 8. Dịch mã: adaptor, ribosome và polysome

Theo cách trình bày của sách giáo khoa, dịch mã gồm hai bước: hoạt hoá amino acid, rồi tổng hợp chuỗi polypeptide qua ba giai đoạn khởi đầu, kéo dài và kết thúc (Bộ Giáo dục và Đào tạo, n.d.). Đằng sau mỗi bước là một thí nghiệm riêng.

**tRNA là "adaptor".** Hoagland và cộng sự (1958) thấy amino acid trước hết được gắn vào một RNA hoà tan, phản ứng cần ATP, rồi mới được chuyển vào protein. Đó là bước hoạt hoá amino acid: amino acid + tRNA + ATP → aminoacyl-tRNA + AMP + pyrophosphate, do enzyme aminoacyl-tRNA synthetase xúc tác (Alberts et al., 2015).

**Mở đầu bằng Met hoặc fMet.** Marcker và Sanger (1964) tìm thấy N-formyl-methionyl-tRNA ở *E. coli*. Ở nhân sơ chuỗi polypeptide mở đầu bằng formyl-methionine (fMet), ở nhân thực bằng methionine; ti thể và lục lạp có cơ chế khởi đầu gần với nhân sơ (Kozak, 1983). AUG là codon mở đầu chính, một số sinh vật còn dùng GUG hoặc UUG (IGNOU, n.d.-b).

**Ribosome là ribozyme.** Nissen và cộng sự (2000) dựng cấu trúc tiểu phần lớn ribosome và thấy không có chuỗi bên protein nào trong vòng khoảng 18 Å quanh vị trí tạo liên kết peptide: phản ứng do rRNA xúc tác. Năng lượng cho giai đoạn kéo dài chủ yếu đến từ GTP do các yếu tố dịch mã thuỷ phân (Rodnina, 2018), không phải từ ATP.

**Polysome.** Warner, Knopf và Rich (1963) quan sát hồng cầu lưới đang tổng hợp hemoglobin và thấy nhiều ribosome cùng gắn trên một mRNA. Mỗi ribosome tạo một chuỗi polypeptide, các chuỗi giống nhau, nên polysome làm tăng hiệu suất dịch mã.

**Dịch mã diễn ra ở đâu.** Protein bào tương được dịch mã trên ribosome tự do. Protein tiết và protein màng bắt đầu trên ribosome tự do, rồi nhờ peptide tín hiệu ở đầu chuỗi, ribosome được đưa tới gắn vào lưới nội chất; Blobel và Dobberstein (1975) chứng minh điều này với chuỗi nhẹ immunoglobulin. Ti thể và lục lạp có ribosome và hệ dịch mã riêng (Kozak, 1983).

```mermaid
flowchart TB
    M[mRNA trong tế bào chất] --> F[Ribosome tự do]
    F -->|không có peptide tín hiệu| C[Protein bào tương]
    F -->|có peptide tín hiệu| ER[Ribosome gắn lưới nội chất hạt]
    ER --> S[Protein tiết, protein màng]
    O[Ti thể, lục lạp] --> OP[Protein do hệ gen bào quan mã hoá]
```

**Có phải lúc nào cũng cắt Met mở đầu?** Không. Ở *E. coli*, methionine aminopeptidase cắt Met ở đầu nhiều protein bào tương, nhưng mức cắt giảm khi amino acid thứ hai có chuỗi bên dài hơn (Hirel et al., 1989). Vì vậy công thức "số amino acid của protein hoàn chỉnh = $N/6 - 2$" là một quy ước của bài tập (trừ codon kết thúc và Met mở đầu), không phải quy luật.

Ví dụ: một gen không phân mảnh có 1800 nucleotide cho mRNA 900 ribonucleotide, tức 300 codon. Trừ codon kết thúc, chuỗi polypeptide vừa tổng hợp có 299 amino acid, kể cả Met mở đầu. Nếu Met bị cắt, protein hoàn chỉnh còn 298 amino acid, đúng bằng $1800/6 - 2$; nếu Met được giữ, protein có 299 amino acid.

## 9. Central dogma và giới hạn của mô hình sách giáo khoa

Crick (1970) chia các hướng truyền thông tin thành nhóm chung (DNA → DNA, DNA → RNA, RNA → protein), nhóm đặc biệt chỉ xảy ra trong một số trường hợp (trong đó có RNA → RNA và RNA → DNA, gặp ở một số virus) và nhóm không xảy ra (từ protein sang acid nucleic hay protein). Vì thế phiên mã ngược không trái với central dogma.

**Bảng 4.** Giả định của từng công thức.

| Công thức | Giả định | Khi sai |
|---|---|---|
| $A = T$, $G = C$ | DNA mạch kép | DNA mạch đơn |
| $(2^k-1)N$ nucleotide môi trường | bảo toàn vật chất | nhân đôi không hoàn toàn (ví dụ mất đoạn đầu mút ở DNA thẳng, mục 5) |
| 2 phân tử mang mạch cũ | bán bảo tồn | mô hình khác cho số khác |
| Số mồi $m + 2$ | 1 mồi/đoạn Okazaki, 2 chạc | nhân đôi một chiều: $m + 1$ |
| $N_{gen} = 2N_{RNA}$ | gen không phân mảnh, tính bản phiên mã sơ cấp | mRNA trưởng thành ở nhân thực ngắn hơn |
| Protein = $N/6 - 2$ amino acid | luôn cắt Met | nhiều protein giữ Met |

Kiến thức này dùng thẳng trong phòng thí nghiệm. PCR khuếch đại DNA bằng mồi tổng hợp và DNA polymerase chịu nhiệt (Saiki et al., 1988), xem thêm bài [PCR](/blog/cac-van-de-co-ban-polymerase-chain-reaction/). RNA-seq đo tầng phiên mã ([transcriptomics](/blog/transcriptomics-rna-seq-va-single-cell/)), proteomics đo tầng dịch mã ([proteomics](/blog/proteomics-va-cau-truc-protein/)).

Đoạn code dưới đây mô phỏng ba mô hình nhân đôi và kiểm tra các công thức ở mục 3 và 5 với $k = 1$ đến 6.

```python
from fractions import Fraction as F

def nhan_doi(phan_tu, mo_hinh):
    """Mỗi phân tử = (mạch 1, mạch 2); giá trị = tỉ lệ chất cũ (¹⁵N) trong mạch."""
    con = []
    for s1, s2 in phan_tu:
        if mo_hinh == "bán bảo tồn":
            con += [(s1, F(0)), (s2, F(0))]
        elif mo_hinh == "bảo tồn":
            con += [(s1, s2), (F(0), F(0))]
        else:  # phân tán: chất cũ chia đều cho 4 mạch con
            x = (s1 + s2) / 4
            con += [(x, x), (x, x)]
    return con

N = 3000  # số nucleotide của phân tử mẹ
for mo_hinh in ["bảo tồn", "bán bảo tồn", "phân tán"]:
    pt = [(F(1), F(1))]
    for k in range(1, 7):
        pt = nhan_doi(pt, mo_hinh)
        cu = sum(a + b for a, b in pt) * N / 2          # nucleotide cũ còn lại
        assert len(pt) * N - cu == (2**k - 1) * N        # đúng với mọi mô hình
        con_mach_cu = sum(1 for a, b in pt if a + b > 0)
        print(mo_hinh, k, "phân tử còn chất cũ:", con_mach_cu)

# Đếm đoạn mồi: mỗi chạc có 1 mạch liên tục (1 mồi) + các đoạn Okazaki (1 mồi/đoạn)
def so_moi(okazaki_moi_chac):           # list số đoạn Okazaki của từng chạc
    return sum(1 + m for m in okazaki_moi_chac)

assert so_moi([3, 3]) == 6 + 2                      # 1 đơn vị tái bản, m = 6
assert so_moi([3, 3, 4, 2, 5, 5]) == 22 + 2 * 3     # 3 đơn vị tái bản, m = 22
```

## 10. Kết luận

Có ba ý nên giữ lại. Mỗi nguyên tắc đứng được vì có một thí nghiệm loại trừ giả thuyết cạnh tranh. Mỗi công thức là một mô hình đếm, nên trước khi dùng, hãy hỏi nó giả định điều gì (Bảng 4). "Phổ biến" nghĩa là gần như phổ biến, và các ngoại lệ là dữ liệu về tiến hoá của mã. Bài tiếp theo trong series, [điều hoà hoạt động gen](/blog/dieu-hoa-hoat-dong-gen/), hỏi câu tiếp: tế bào quyết định phiên mã gen nào, lúc nào.

## Câu hỏi thường gặp

**Enzyme nào tổng hợp đoạn mồi trong nhân đôi DNA?** Primase, một RNA polymerase phụ thuộc DNA chuyên tạo mồi: protein DnaG ở *E. coli* (Rowen & Kornberg, 1978), phức hợp DNA polymerase α–primase ở nhân thực (IGNOU, n.d.-a). Đây không phải RNA polymerase dùng để phiên mã gen.

**Vì sao phải có đoạn Okazaki?** Hai mạch khuôn ngược chiều, còn DNA polymerase chỉ kéo dài theo chiều 5' → 3'. Ở mỗi chạc, một mạch được tổng hợp liên tục theo hướng chạc mở, mạch kia phải tổng hợp từng đoạn ngắn ngược hướng rồi nối lại (Okazaki et al., 1968).

**Công thức $(2^k - 1)N$ có chứng minh được nhân đôi bán bảo tồn không?** Không. Công thức này đúng với cả ba mô hình vì chỉ dựa trên bảo toàn vật chất. Điều phân biệt các mô hình là cách chất cũ phân bố giữa các phân tử con, và đó là thứ gradient CsCl đọc ra (Meselson & Stahl, 1958).

**Mã di truyền có thật sự phổ biến?** Gần như phổ biến. Ti thể người đọc UGA thành Trp (Barrell et al., 1979), và khi truy cập ngày 12/11/2026, NCBI liệt kê 27 bảng mã khác nhau (NCBI, n.d.).

**Dịch mã có chỉ xảy ra ở lưới nội chất hạt không?** Không. Phần lớn protein bào tương được dịch mã trên ribosome tự do; chỉ ribosome đang tổng hợp protein có peptide tín hiệu mới gắn vào lưới nội chất (Blobel & Dobberstein, 1975). Ti thể và lục lạp có hệ dịch mã riêng (Kozak, 1983).

## Tài liệu tham khảo

Alberts, B., Johnson, A., Lewis, J., Morgan, D., Raff, M., Roberts, K., & Walter, P. (2015). *Molecular biology of the cell* (6th ed.). Garland Science.

Balakrishnan, L., & Bambara, R. A. (2013). Okazaki fragment metabolism. *Cold Spring Harbor Perspectives in Biology, 5*(2), a010173. https://doi.org/10.1101/cshperspect.a010173

Barrell, B. G., Bankier, A. T., & Drouin, J. (1979). A different genetic code in human mitochondria. *Nature, 282*(5735), 189–194. https://doi.org/10.1038/282189a0

Berget, S. M., Moore, C., & Sharp, P. A. (1977). Spliced segments at the 5′ terminus of adenovirus 2 late mRNA. *Proceedings of the National Academy of Sciences, 74*(8), 3171–3175. https://doi.org/10.1073/pnas.74.8.3171

Blobel, G., & Dobberstein, B. (1975). Transfer of proteins across membranes. I. Presence of proteolytically processed and unprocessed nascent immunoglobulin light chains on membrane-bound ribosomes of murine myeloma. *Journal of Cell Biology, 67*(3), 835–851. https://doi.org/10.1083/jcb.67.3.835

Böck, A., Forchhammer, K., Heider, J., Leinfelder, W., Sawers, G., Veprek, B., & Zinoni, F. (1991). Selenocysteine: The 21st amino acid. *Molecular Microbiology, 5*(3), 515–520. https://doi.org/10.1111/j.1365-2958.1991.tb00722.x

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12*. Nhà xuất bản Giáo dục Việt Nam.

Brenner, S., Jacob, F., & Meselson, M. (1961). An unstable intermediate carrying information from genes to ribosomes for protein synthesis. *Nature, 190*(4776), 576–581. https://doi.org/10.1038/190576a0

Cairns, J. (1963). The bacterial chromosome and its manner of replication as seen by autoradiography. *Journal of Molecular Biology, 6*(3), 208–213. https://doi.org/10.1016/S0022-2836(63)80070-4

Chargaff, E. (1950). Chemical specificity of nucleic acids and mechanism of their enzymatic degradation. *Experientia, 6*(6), 201–209. https://doi.org/10.1007/BF02173653

Crick, F. H. C. (1966). Codon–anticodon pairing: The wobble hypothesis. *Journal of Molecular Biology, 19*(2), 548–555. https://doi.org/10.1016/S0022-2836(66)80022-0

Crick, F. (1970). Central dogma of molecular biology. *Nature, 227*(5258), 561–563. https://doi.org/10.1038/227561a0

Crick, F. H. C., Barnett, L., Brenner, S., & Watts-Tobin, R. J. (1961). General nature of the genetic code for proteins. *Nature, 192*(4809), 1227–1232. https://doi.org/10.1038/1921227a0

Hirel, P. H., Schmitter, J. M., Dessen, P., Fayat, G., & Blanquet, S. (1989). Extent of N-terminal methionine excision from *Escherichia coli* proteins is governed by the side-chain length of the penultimate amino acid. *Proceedings of the National Academy of Sciences, 86*(21), 8247–8251. https://doi.org/10.1073/pnas.86.21.8247

Hoagland, M. B., Stephenson, M. L., Scott, J. F., Hecht, L. I., & Zamecnik, P. C. (1958). A soluble ribonucleic acid intermediate in protein synthesis. *Journal of Biological Chemistry, 231*(1), 241–257. https://doi.org/10.1016/S0021-9258(19)77302-5

Huberman, J. A., & Riggs, A. D. (1968). On the mechanism of DNA replication in mammalian chromosomes. *Journal of Molecular Biology, 32*(2), 327–341. https://doi.org/10.1016/0022-2836(68)90013-2

Indira Gandhi National Open University. (n.d.-a). *BBCCT-117 Gene organisation, replication and repair, Block 2: DNA replication* (Units 5–7). IGNOU.

Indira Gandhi National Open University. (n.d.-b). *BBCCT-123 Gene expression and regulation, Block 3: Genetic code and translation* (Units 8–10). IGNOU.

Knight, R. D., Freeland, S. J., & Landweber, L. F. (2001). Rewiring the keyboard: Evolvability of the genetic code. *Nature Reviews Genetics, 2*(1), 49–58. https://doi.org/10.1038/35047500

Kozak, M. (1983). Comparison of initiation of protein synthesis in procaryotes, eucaryotes, and organelles. *Microbiological Reviews, 47*(1), 1–45. https://doi.org/10.1128/mr.47.1.1-45.1983

Lehman, I. R., Bessman, M. J., Simms, E. S., & Kornberg, A. (1958). Enzymatic synthesis of deoxyribonucleic acid. I. Preparation of substrates and partial purification of an enzyme from *Escherichia coli*. *Journal of Biological Chemistry, 233*(1), 163–170. https://doi.org/10.1016/S0021-9258(19)68048-8

Marcker, K., & Sanger, F. (1964). N-formyl-methionyl-S-RNA. *Journal of Molecular Biology, 8*(6), 835–840. https://doi.org/10.1016/S0022-2836(64)80164-9

Meselson, M., & Stahl, F. W. (1958). The replication of DNA in *Escherichia coli*. *Proceedings of the National Academy of Sciences, 44*(7), 671–682. https://doi.org/10.1073/pnas.44.7.671

Morgan, A. R., Wells, R. D., & Khorana, H. G. (1966). Studies on polynucleotides, LIX. Further codon assignments from amino acid incorporations directed by ribopolynucleotides containing repeating trinucleotide sequences. *Proceedings of the National Academy of Sciences, 56*(6), 1899–1906. https://doi.org/10.1073/pnas.56.6.1899

National Center for Biotechnology Information. (n.d.). *The genetic codes*. Truy cập ngày 12/11/2026, từ https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi

Nirenberg, M. W., & Matthaei, J. H. (1961). The dependence of cell-free protein synthesis in *E. coli* upon naturally occurring or synthetic polyribonucleotides. *Proceedings of the National Academy of Sciences, 47*(10), 1588–1602. https://doi.org/10.1073/pnas.47.10.1588

Nissen, P., Hansen, J., Ban, N., Moore, P. B., & Steitz, T. A. (2000). The structural basis of ribosome activity in peptide bond synthesis. *Science, 289*(5481), 920–930. https://doi.org/10.1126/science.289.5481.920

Ogawa, T., & Okazaki, T. (1980). Discontinuous DNA replication. *Annual Review of Biochemistry, 49*, 421–457. https://doi.org/10.1146/annurev.bi.49.070180.002225

Okazaki, R., Okazaki, T., Sakabe, K., Sugimoto, K., & Sugino, A. (1968). Mechanism of DNA chain growth. I. Possible discontinuity and unusual secondary structure of newly synthesized chains. *Proceedings of the National Academy of Sciences, 59*(2), 598–605. https://doi.org/10.1073/pnas.59.2.598

Olovnikov, A. M. (1973). A theory of marginotomy. *Journal of Theoretical Biology, 41*(1), 181–190. https://doi.org/10.1016/0022-5193(73)90198-7

Rodnina, M. V. (2018). Translation in prokaryotes. *Cold Spring Harbor Perspectives in Biology, 10*(9), a032664. https://doi.org/10.1101/cshperspect.a032664

Rowen, L., & Kornberg, A. (1978). Primase, the dnaG protein of *Escherichia coli*: An enzyme which starts DNA chains. *Journal of Biological Chemistry, 253*(3), 758–764. https://doi.org/10.1016/S0021-9258(17)38167-X

Saiki, R. K., Gelfand, D. H., Stoffel, S., Scharf, S. J., Higuchi, R., Horn, G. T., Mullis, K. B., & Erlich, H. A. (1988). Primer-directed enzymatic amplification of DNA with a thermostable DNA polymerase. *Science, 239*(4839), 487–491. https://doi.org/10.1126/science.2448875

Taylor, J. H., Woods, P. S., & Hughes, W. L. (1957). The organization and duplication of chromosomes as revealed by autoradiographic studies using tritium-labeled thymidine. *Proceedings of the National Academy of Sciences, 43*(1), 122–128. https://doi.org/10.1073/pnas.43.1.122

Warner, J. R., Knopf, P. M., & Rich, A. (1963). A multiple ribosomal structure in protein synthesis. *Proceedings of the National Academy of Sciences, 49*(1), 122–129. https://doi.org/10.1073/pnas.49.1.122

Watson, J. D. (1972). Origin of concatemeric T7 DNA. *Nature New Biology, 239*(94), 197–201. https://doi.org/10.1038/newbio239197a0

Watson, J. D., & Crick, F. H. C. (1953). Molecular structure of nucleic acids: A structure for deoxyribose nucleic acid. *Nature, 171*(4356), 737–738. https://doi.org/10.1038/171737a0
