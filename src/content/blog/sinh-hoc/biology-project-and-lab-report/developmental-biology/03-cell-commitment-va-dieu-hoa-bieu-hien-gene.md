---
title: >-
  Cell commitment và điều hoà biểu hiện gene: cùng một genome, nhiều số phận tế
  bào
type: article
tags:
  - article
  - biology
  - developmental-biology
  - gene-regulation
  - epigenetics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Developmental Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Cell commitment và điều
  hoà biểu hiện gene.md
url: /blog/cell-commitment-and-differential-gene-expression/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
translationUrl: /en/blog/cell-commitment-and-differential-gene-expression/
translationTitle: 'Cell Commitment and Gene Regulation: One Genome, Many Cell Fates'
description: >-
  Cell commitment là gì: specification, determination, bằng chứng genome tương
  đương, Polycomb, H3K27me3, methyl hoá DNA và splicing, có số liệu và nguồn.
isIndex: false
---
Cell commitment (cam kết tế bào) là quá trình một tế bào phôi chọn dần một số phận qua hai bước: specification, khi trạng thái còn đảo ngược được, và determination, khi tế bào giữ số phận ngay cả lúc bị cấy sang vùng khác của phôi; differentiation (biệt hoá) chỉ là bước cuối, lộ ra thành hình thái. Suốt quá trình ấy mọi tế bào vẫn mang cùng một genome, như chuyển nhân, cừu Dolly và tế bào iPS đã chứng minh. Khác biệt nằm ở chỗ gene nào được đọc, và chromatin ghi nhớ quyết định đó qua phân bào bằng dấu histone như H3K27me3 và bằng methyl hoá DNA, vốn chỉ chiếm 0,76–1,00 % số base trong DNA mô người (Ehrlich et al., 1982). Bài viết dành cho sinh viên Sinh học, Công nghệ sinh học, Y dược và học sinh chuyên Sinh.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Specification được thử bằng nuôi cấy trong môi trường trung tính; determination bằng cấy ghép sang vùng khác của phôi.
- Ba kiểu specification: tự trị (yếu tố trong tế bào chất trứng), có điều kiện (tín hiệu từ tế bào bên cạnh), hợp bào (gradient trong tế bào chất nhiều nhân).
- Nhân tế bào đã biệt hoá vẫn đủ thông tin di truyền: cam kết là trạng thái điều hoà, không phải DNA bị mất.
- Trạng thái được ghi nhớ nhờ Polycomb (PRC2 đặt H3K27me3, giữ gene tắt), Trithorax (giữ gene bật) và DNMT1 (chép lại methyl hoá CpG sau mỗi lần sao chép).

</div>

## 1. Cell commitment là gì: specification, determination và differentiation

Differentiation là bước dễ thấy nhất, khi tế bào cơ có sợi co rút hay hồng cầu chứa đầy hemoglobin. Trước đó là giai đoạn cam kết không nhìn thấy được, gồm hai bước phân biệt bằng hai phép thử.

**Specification.** Tách tế bào hay mảnh mô khỏi phôi, đặt vào môi trường trung tính như đĩa nuôi cấy. Nếu nó vẫn biệt hoá đúng số phận dự kiến, nó đã được specified. Trạng thái này còn mềm: đặt vào vùng khác của phôi, tế bào có thể đổi số phận theo tín hiệu mới.

**Determination.** Cấy tế bào sang vùng khác của phôi (cấy ghép dị vị). Nếu nó vẫn biệt hoá theo số phận cũ bất chấp tín hiệu xung quanh, nó đã determined. Phép thử này chặt hơn, vì môi trường mới chủ động đẩy tế bào sang hướng khác, còn đĩa nuôi cấy chỉ để mặc tế bào.

```mermaid
flowchart TB
    A[Tế bào hoặc mảnh mô phôi] --> B[Phép thử 1: nuôi cấy trong môi trường trung tính]
    A --> C[Phép thử 2: cấy sang vùng khác của phôi]
    B --> D[Biệt hoá đúng số phận: đã specified]
    C --> E[Vẫn giữ số phận cũ: đã determined]
    C --> F[Đổi theo vùng mới: mới specified]
```

<div class="callout callout-warning">
<p class="callout-title">"Không đảo ngược" có điều kiện</p>

Determination thường được gọi là không đảo ngược, nhưng chỉ trong phát triển bình thường. Tế bào đĩa mầm (imaginal disc) của ruồi giấm *Drosophila* đã determined vẫn có thể **transdetermine**, tức chuyển sang số phận của đĩa khác, như tế bào đĩa chân thành tế bào cánh. Hiện tượng này xảy ra sau khi đĩa bị cắt mảnh rồi tái sinh, hoặc khi gene tín hiệu *wingless* biểu hiện lạc chỗ; cả hai làm thay đổi biểu hiện của các selector gene điều khiển chương trình riêng của từng đĩa (Maves & Schubiger, 2003).

</div>

## 2. Ba kiểu specification và bằng chứng phân tử

Thông tin số phận có thể nằm sẵn trong tế bào chất trứng, đến từ tế bào bên cạnh, hoặc phân bố thành gradient trong một tế bào chất chung nhiều nhân.

**Bảng 1.** Ba kiểu specification

| Kiểu | Thông tin đến từ | Ví dụ | Thí nghiệm then chốt |
|---|---|---|---|
| Tự trị (autonomous) | Yếu tố quyết định trong tế bào chất trứng | Hải tiêu: mRNA macho-1 | Loại mRNA thì mất cơ đuôi; tiêm mRNA thì có cơ lạc chỗ |
| Có điều kiện (conditional) | Tín hiệu từ tế bào lân cận | Nhím biển: tiểu phôi bào | Ghép tiểu phôi bào vào cực động vật tạo ruột thứ hai |
| Hợp bào (syncytial) | Gradient trong hợp bào | Ruồi giấm: Bicoid | Kháng thể cho thấy gradient hàm mũ |

### 2.1. Tự trị: số phận được thừa hưởng

Phôi bào nhận yếu tố quyết định hình thái (morphogenetic determinant), thường là yếu tố phiên mã hoặc mRNA của chúng, từ một vùng tế bào chất riêng của trứng. Trứng hải tiêu có vùng myoplasm màu vàng đi chủ yếu vào các phôi bào dòng cơ. Nishida và Sawada (2001) cho thấy mRNA mẹ của gene *macho-1*, mã hoá một protein ngón kẽm, khu trú ở myoplasm trứng *Halocynthia roretzi*. Làm mất mRNA này thì mất tế bào cơ sơ cấp ở đuôi; tiêm mRNA tổng hợp làm cả tế bào ngoài dòng cơ tạo cơ. Nhóm tác giả viết thận trọng rằng macho-1 *có thể* vừa cần vừa đủ cho số phận cơ.

Phôi phát triển chủ yếu theo kiểu này gọi là phôi khảm (mosaic). Năm 1888, Wilhelm Roux dùng kim nóng giết một trong hai phôi bào ếch và chỉ thu được nửa phôi (Kearl, 2012).

### 2.2. Có điều kiện: số phận do vị trí

Ở đây số phận tuỳ vào vị trí và vào tín hiệu do tế bào lân cận tiết ra (paracrine factor). Phôi kiểu này có khả năng điều chỉnh (regulation), nghĩa là mất tế bào thì tế bào còn lại bù vào. Năm 1891, Hans Driesch lắc tách hai phôi bào của nhím biển *Echinus microtuberculatus*, và mỗi phôi bào thành một ấu trùng pluteus nhỏ hơn bình thường nhưng hoàn chỉnh (Kearl, 2012).

Nhím biển cũng có tế bào phát tín hiệu mạnh. Ransick và Davidson (1993) lấy tiểu phôi bào (micromere) ở cực thực vật của phôi 16 tế bào, ghép vào cực động vật của một phôi khác. Tế bào bên cạnh mảnh ghép, vốn sẽ thành ngoại bì, đổi thành tế bào sàn thực vật, biểu hiện đủ bộ gene của sàn thực vật rồi tạo một ruột thứ hai có ba phần. Vì vậy xếp phôi nhím biển hoàn toàn vào nhóm "điều chỉnh" là đơn giản hoá; phần lớn phôi dùng cả hai kiểu.

Ở động vật có xương sống, organizer là ví dụ nổi bật của kiểu có điều kiện: nút Hensen ở phôi gà phát tín hiệu tổ chức trục cơ thể, như trình bày trong [bài về phôi gà](/blog/su-phat-trien-phoi-som-o-chim/).

### 2.3. Hợp bào: gradient trong một khối tế bào chất

Ở phôi côn trùng sớm, nhân phân chia nhiều lần mà tế bào chất không chia, tạo hợp bào (syncytium). Không có màng ngăn, yếu tố phiên mã khuếch tán tự do, và nhân ở các vị trí khác nhau gặp nồng độ khác nhau. Driever và Nüsslein-Volhard (1988) dùng kháng thể và thấy protein Bicoid phân bố thành gradient hàm mũ, cực đại ở đầu trước, về mức nền ở một phần ba sau của phôi, và tập trung trong nhân phôi giai đoạn phân cắt. Gradient có lẽ sinh ra do khuếch tán từ nguồn mRNA ở đầu trước cộng với phân huỷ.

![Mô phỏng, không phải số đo: gradient C(x) = e^{-x/lambda} với lambda = 0{,}15 chiều dài phôi (tự chọn để nồng độ gần 0 ở một phần ba sau) và hai ngưỡng tuỳ…](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-1-3154ee4e.webp)
*Hình 1. Mô phỏng, không phải số đo: gradient $C(x) = e^{-x/\lambda}$ với $\lambda = 0{,}15$ chiều dài phôi (tự chọn để nồng độ gần 0 ở một phần ba sau) và hai ngưỡng tuỳ chọn 0,5 và 0,1.*

Gene cần nồng độ cao và gene chỉ cần nồng độ thấp sẽ bật ở những vùng khác nhau, nên một gradient đủ chia trục thành nhiều vùng. Kiểu nào thì kết quả cũng là những nhân chứa yếu tố phiên mã khác nhau. Điều đó chỉ có nghĩa nếu nhân nào cũng còn đủ gene để đọc, và đó là câu hỏi của mục 3.

## 3. Genomic equivalence: cùng một genome, bằng chứng và ngoại lệ

Mọi tế bào soma là hậu duệ nguyên phân của hợp tử, nên về nguyên tắc mang cùng bộ nhiễm sắc thể (→ [Nhân đôi DNA, phiên mã và dịch mã](/blog/nhan-doi-dna-phien-ma-va-dich-ma/)). Nguyên lý tương đương genome (genomic equivalence) biến điều này thành giả thuyết kiểm chứng được: tế bào biệt hoá không mất gene, chỉ dùng gene khác nhau. Năm 1942, Waddington đề xuất từ "epigenotype" cho cả phức hệ quá trình phát triển nằm giữa genotype và phenotype (Waddington, 1942/2012).

Bốn thí nghiệm sau, mỗi cái dùng nhân của tế bào biệt hoá hơn cái trước:

1. Briggs và King (1952) chuyển nhân tế bào phôi nang vào trứng ếch đã loại nhân, và trứng phát triển thành phôi.
2. Gurdon (1962) khảo sát khả năng phát triển của nhân lấy từ tế bào biểu mô ruột của nòng nọc đang ăn, tức tế bào đã biệt hoá.
3. Wilmut et al. (1997) tạo cừu non sống từ nhân tế bào tuyến vú cừu trưởng thành (cừu Dolly), xác nhận biệt hoá của tế bào đó không đòi hỏi biến đổi không đảo ngược vật chất di truyền.
4. Takahashi và Yamanaka (2006) không cần trứng: bốn yếu tố Oct3/4, Sox2, c-Myc và Klf4 đủ đưa nguyên bào sợi chuột về trạng thái đa năng (tế bào iPS); Nanog hoá ra không cần. Tế bào iPS góp phần vào phát triển phôi khi tiêm vào phôi nang.

Bốn yếu tố phiên mã đủ xoá trạng thái biệt hoá, nên trạng thái đó phải được ghi bằng thứ gì khác ngoài trình tự DNA.

Nguyên lý có ngoại lệ thật. Hozumi và Tonegawa (1976) cắt DNA phôi chuột và DNA u tương bào sản xuất chuỗi κ bằng BamHI, rồi lai với mRNA κ đánh dấu. Ở DNA phôi, gene vùng biến đổi (Vκ) và gene vùng hằng định (Cκ) nằm trên hai mảnh riêng; ở u tương bào, cả hai nằm trên một mảnh ngắn hơn. Gene V và C được nối liền trong biệt hoá lympho, trên cả hai nhiễm sắc thể tương đồng.

Trừ những trường hợp như vậy, khác biệt giữa các loại tế bào là **biểu hiện gene khác biệt** (differential gene expression): gene không dùng không bị phá huỷ hay đột biến, chỉ không được đọc. Nếu bạn đã quen operon *lac* (→ [Điều hoà hoạt động gen](/blog/dieu-hoa-hoat-dong-gen/)), phần tiếp theo là phiên bản nhiều tầng hơn của cùng ý tưởng.

## 4. Bốn mức điều hoà biểu hiện gene

1. **Phiên mã khác biệt**: gene nào được phiên mã thành RNA nhân.
2. **Chế biến RNA nhân chọn lọc**: bản phiên mã nào, hoặc phần nào, ra tế bào chất thành mRNA.
3. **Dịch mã chọn lọc**: mRNA nào được dịch, vào lúc nào.
4. **Sửa đổi protein khác biệt**: protein nào được giữ lại và hoạt động.

```mermaid
flowchart TB
    A[DNA trong chromatin] -->|1. Phiên mã khác biệt| B[RNA nhân]
    B -->|2. Chế biến RNA chọn lọc| C[mRNA trong tế bào chất]
    C -->|3. Dịch mã chọn lọc| D[Chuỗi polypeptide]
    D -->|4. Sửa đổi protein| E[Protein hoạt động]
```

Mục 5 và 6 nói về mức 1, nơi trạng thái cam kết được ghi nhớ; mục 7 gom ba mức còn lại.

## 5. Chromatin và trí nhớ epigenetic

### 5.1. Nucleosome và dấu histone

Đơn vị cơ bản của chromatin là nucleosome. Cấu trúc tinh thể ở độ phân giải 2,8 Å cho thấy **146 cặp base** DNA quấn thành siêu xoắn quanh một khối tám histone (Luger et al., 1997). Các nucleosome nối nhau bằng DNA nối (linker DNA), nơi histone H1 gắn. Đuôi amino của histone thò ra giữa các vòng DNA, và đó là chỗ tế bào gắn dấu hoá học.

Acetyl hoá lysine trên đuôi histone trung hoà điện tích dương của lysine, làm histone bớt bám DNA tích điện âm, nucleosome lỏng ra và gene dễ được phiên mã; histone deacetylase đảo ngược tác dụng này. Allfrey et al. (1964) đã đề xuất rằng acetyl hoá và methyl hoá histone điều hoà tổng hợp RNA. Methyl hoá histone phức tạp hơn vì tác dụng tuỳ vị trí lysine và số nhóm methyl (Bảng 2).

**Bảng 2.** Một số dấu histone

| Dấu | Enzyme đặt dấu | Gắn với | Nguồn |
|---|---|---|---|
| Acetyl hoá lysine | Histone acetyltransferase | Gene hoạt động | Allfrey et al. (1964) |
| H3K4me3 | Set1 (ở nấm men) | Gene đang hoạt động (nấm men) | Santos-Rosa et al. (2002) |
| H3K9me | SUV39H1 | Chromatin bậc cao, đóng | Rea et al. (2000) |
| H3K27me3 | PRC2 (tiểu đơn vị EZH2) | Gene bị Polycomb giữ tắt | Cao et al. (2002) |

Ở nấm men, H3K4 hai nhóm methyl có ở cả gene bất hoạt lẫn hoạt động, còn ba nhóm methyl chỉ có ở gene hoạt động, nên chính số nhóm methyl mang thông tin (Santos-Rosa et al., 2002). Còn lysine 9 của H3 do SUV39H1 methyl hoá chọn lọc bằng domain SET (Rea et al., 2000).

### 5.2. Polycomb và Trithorax

Protein nhóm Polycomb (PcG) và Trithorax (TrxG) được xác định ban đầu như một hệ thống trí nhớ tế bào: Polycomb giữ trạng thái **tắt**, Trithorax giữ trạng thái **bật** của gene (Schuettengruber et al., 2017). Ví dụ kinh điển là nhóm gene *HOX*, mà Polycomb giữ im lặng ở những nơi chúng không được hoạt động (Cao et al., 2002).

Động vật có vú có hai phức hợp Polycomb chính (Margueron & Reinberg, 2011). **PRC2** methyl hoá H3 ở lysine 27: Cao et al. (2002) tinh sạch phức hợp EED–EZH2 của người và cho thấy nó methyl hoá đặc hiệu H3K27 trên nucleosome. **PRC1** nén chromatin và gắn một ubiquitin vào H2A; H3K27 đã methyl hoá giúp protein Polycomb của PRC1 bám vào đuôi H3 (Cao et al., 2002). Dấu H3K9 thì thuộc về nhóm SUV39H, không phải PRC2 (Rea et al., 2000).

Dấu H3K27me3 tự duy trì được. Margueron et al. (2009) thấy đầu carboxyl của tiểu đơn vị EED bám đặc hiệu vào đuôi histone mang dấu ba methyl kiểu kìm hãm, và việc bám này hoạt hoá dị lập thể chính PRC2. Đột biến làm EED mất khả năng nhận dấu thì PRC2 không được hoạt hoá, và ở ruồi giấm thì methyl hoá giảm, phát triển rối loạn.

```mermaid
flowchart TB
    A[PRC2: EZH2 đặt H3K27me3] --> B[EED của PRC2 đọc dấu có sẵn]
    B --> C[PRC2 được hoạt hoá, đặt dấu lên nucleosome bên cạnh]
    C --> A
    C --> D[PRC1 bám dấu, nén chromatin]
```

Vòng đọc–ghi này cho phép dấu lan sang nucleosome lân cận và truyền từ tế bào mẹ sang tế bào con, nên một vùng gene giữ trạng thái tắt qua nhiều lần phân bào (Margueron et al., 2009).

Bất hoạt nhiễm sắc thể X ở con cái động vật có vú dùng cùng bộ máy (→ [Di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/)). Phức hợp Eed–Ezh2 được tuyển tạm thời lên X bất hoạt khi quá trình bất hoạt bắt đầu, kèm methyl hoá H3K27, nhờ RNA Xist; nhưng riêng dấu H3K27 không đủ để làm im lặng X (Plath et al., 2003).

## 6. Giải phẫu gene, pioneer factor và methyl hoá DNA

### 6.1. Promoter và TATA box

Promoter lõi (core promoter) là vùng DNA tối thiểu quanh điểm khởi đầu phiên mã, đủ để kéo bộ máy phiên mã cơ bản đến. TATA box là yếu tố promoter nổi tiếng nhất nhưng không phổ biến: khoảng 76 % promoter lõi ở người không có yếu tố giống TATA, và trong khoảng 24 % có yếu tố này, chỉ khoảng 10 % là TATA box chuẩn. Gene không có TATA thường là gene giữ nhà (housekeeping), còn gene có TATA thường bị điều hoà mạnh, như đáp ứng stress (Yang et al., 2007). Yếu tố phổ biến hơn là INR: khoảng 46 % promoter lõi có INR đồng thuận, và khoảng 46 % không có cả TATA lẫn INR (Yang et al., 2007).

![Thành phần promoter lõi ở người (Yang et al., 2007)](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-2-ba4dea9f.webp)
*Hình 2. Thành phần promoter lõi ở người (Yang et al., 2007). Thanh "TATA chuẩn" là số suy ra (khoảng 10 % của 24 %), không được báo cáo trực tiếp.*

### 6.2. Enhancer, yếu tố phiên mã và silencer

Banerji et al. (1981) đưa gene β-globin của thỏ vào tế bào HeLa: gần như không có bản phiên mã, nhưng khi plasmid mang thêm DNA của virus SV40, lượng bản phiên mã tăng khoảng 200 lần. Đoạn SV40 chỉ có tác dụng khi nằm trên cùng phân tử với gene (tác động **cis**), nhưng xoay theo chiều nào cũng được, cách 1.400 bp phía trước hay 3.300 bp phía sau điểm khởi đầu cũng được. Enhancer được định nghĩa bằng chính các tính chất thao tác này.

Yếu tố phiên mã nhận ra trình tự điều hoà trên DNA rồi kéo các phức hợp protein đến để điều khiển biểu hiện gene (Zaret & Carroll, 2011). Silencer là phiên bản ngược của enhancer. NRSF (neuron-restrictive silencer factor), protein có tám ngón kẽm, bám trình tự NRSE và kìm gene thần kinh ở tế bào không phải neuron; NRSE đồng thuận có trong 18 gene đặc hiệu thần kinh. mRNA của NRSF có ở hầu hết mô không thần kinh và ở tiền thân neuron chưa biệt hoá, nhưng không có ở neuron đã biệt hoá (Schoenherr & Anderson, 1995). Cùng protein, dưới tên REST, giới hạn gene kênh natri type II vào neuron (Chong et al., 1995).

### 6.3. Pioneer factor

Vì phần lớn DNA nằm trong nucleosome, đa số vị trí bám tiềm năng của yếu tố phiên mã đều trống. Pioneer factor (yếu tố tiên phong) bám được vào đích trong chromatin đóng trước các yếu tố khác rồi mở chromatin tại chỗ; FoxA là ví dụ điển hình (Zaret & Carroll, 2011). FoxA1 còn đánh dấu trang (bookmarking) cho gene: khoảng 15 % vị trí đích của nó ở gian kỳ vẫn được bám trong nguyên phân, gồm cả gene quan trọng cho biệt hoá gan, giúp gene bật lại đúng lúc sau phân bào (Caravaca et al., 2013).

Pioneer factor có thể chọn số phận. Ở tuyến yên, corticotrope (thuỳ trước) và melanotrope (thuỳ giữa) đều biểu hiện tiền chất hormone POMC. Bất hoạt Pax7 làm mất biểu hiện gene melanotrope và làm gene corticotrope bật lên; Pax7 mở một nhóm enhancer mới cho yếu tố Tpit bám (Budry et al., 2012). Ở cơ, protein homeodomain Pbx gắn sẵn ở promoter *myogenin*, và MyoD bám ổn định vào đó nhờ tương tác với phức hợp chứa Pbx (Berkes et al., 2004).

### 6.4. Methyl hoá DNA

Ở động vật, cytosine trong dinucleotide CpG thường được methyl hoá sau tổng hợp, tạo 5-methylcytosine (5mC), và methyl hoá CpG tham gia làm im lặng lâu dài một số gene trong phát triển (Nan et al., 1998). Ehrlich et al. (1982) đo được 1,00 và 0,98 mol % 5mC ở tuyến ức và não, 0,76 và 0,84 mol % ở nhau thai và tinh trùng, 0,57–0,85 mol % ở sáu dòng tế bào. Mol % tính trên tổng số base; để ra phần trăm cytosine bị methyl hoá, cần GC của genome người, 40,9 % (Piovesan et al., 2019):

```python
import pandas as pd

# 5mC theo Ehrlich et al. (1982), mol % trên tổng số base
df = pd.DataFrame({
    "mau": ["Tuyến ức", "Não", "Tinh trùng", "Nhau thai",
            "Dòng tế bào (thấp)", "Dòng tế bào (cao)"],
    "m5C_mol_pct": [1.00, 0.98, 0.84, 0.76, 0.57, 0.85],
})

gc = 0.409                      # GC của genome nhân người (Piovesan et al., 2019)
c_pct_cua_base = gc / 2 * 100   # C (kể cả 5mC) ≈ 20,45 % số base

df["pct_C_bi_methyl"] = (df["m5C_mol_pct"] / c_pct_cua_base * 100).round(1)
print(df.to_string(index=False))
```

Kết quả: khoảng 4,9 % cytosine bị methyl hoá ở tuyến ức, 3,7 % ở nhau thai, 2,8–4,2 % ở dòng tế bào.

![5-methylcytosine trong DNA người theo mô (Ehrlich et al., 1982)](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-3-9c81cfe5.webp)
*Hình 3. 5-methylcytosine trong DNA người theo mô (Ehrlich et al., 1982). Trục phải: ước tính phần trăm cytosine bị methyl hoá, quy đổi bằng GC 40,9 % (Piovesan et al., 2019).*

<div class="callout callout-warning">
<p class="callout-title">≈ 3,7–4,9 % cytosine là ước tính</p>

Phép quy đổi giả định DNA đo năm 1982 có GC bằng trung bình genome tham chiếu hiện nay. ≈ 4,9 % là giá trị cao nhất trong các mẫu mô của Ehrlich et al. (1982); con số đổi theo mô và phương pháp đo, không phải hằng số.

</div>

Methyl hoá kìm gene bằng cách che vị trí bám của yếu tố phiên mã hoặc gọi protein đọc dấu methyl đến. MeCP2 bám nhiễm sắc thể theo cách phụ thuộc methyl hoá; vùng kìm hãm của nó liên kết với phức hợp mSin3A và histone deacetylase, và chất ức chế deacetylase trichostatin A giải được sự kìm hãm. MeCP2 vì vậy nối methyl hoá DNA với khử acetyl histone (Nan et al., 1998).

Dấu methyl tồn tại qua phân bào nhờ hai nhóm enzyme:

- **DNMT1 duy trì.** Sau sao chép bán bảo tồn, CpG trên sợi cũ còn dấu, CpG đối diện trên sợi mới thì chưa (CpG bán methyl hoá). DNMT1 là enzyme chính duy trì kiểu methyl hoá; một cơ chế tự ức chế giữ CpG chưa methyl hoá xa trung tâm hoạt động, nên chỉ CpG bán methyl hoá được methyl hoá (Song et al., 2011). Bất hoạt gene này ở chuột làm 5mC còn khoảng một phần ba và phôi chết giữa thai kỳ (Li et al., 1992).
- **DNMT3A và DNMT3B thiết lập mới.** Hai enzyme này cần cho methyl hoá de novo, chủ yếu trong phát triển sớm và tạo giao tử, và cần cho phát triển của chuột (Okano et al., 1999).

```mermaid
flowchart TB
    A[Phôi sớm, giao tử: DNMT3A/3B đặt dấu mới] --> B[CpG methyl hoá trên hai sợi]
    B --> C[Sao chép DNA: sợi mới chưa có dấu]
    C --> D[DNMT1 chép dấu sang sợi mới]
    D --> B
```

## 7. Sau phiên mã: splicing, dịch mã và protein

Splicing thay thế (alternative splicing) ghép các tổ hợp exon khác nhau từ một pre-mRNA, chẳng hạn exon 1-2-4-5 ở loại tế bào này và 1-2-3 ở loại khác, nên một gene cho cả một họ protein. Khoảng 95 % gene nhiều exon ở người có splicing thay thế (Pan et al., 2008). Phân tích 15 mô và dòng tế bào người cho con số 92–94 %, và phần lớn sự kiện splicing cũng như polyadenyl hoá thay thế khác nhau giữa các mô (Wang et al., 2008). Gene *Dscam* của ruồi giấm về lý thuyết tạo được hơn 38.000 isoform (Schmucker et al., 2000).

Splicing cũng có thể là công tắc số phận. Gene *Sex-lethal* (*Sxl*) của ruồi giấm phải hoạt động ở con cái và bất hoạt ở con đực. Chỉ bản phiên mã của con cái mã hoá protein có chức năng; bản phiên mã của con đực giữ một exon làm ngắn khung đọc mở. Protein Sxl giống protein bám RNA và được đề xuất là điều khiển splicing của chính nó lẫn của gene phía sau, vừa thiết lập vừa duy trì trạng thái giới tính (Bell et al., 1988).

**Dịch mã chọn lọc.** Protein Bicoid không phát hiện được trong noãn bào dù mRNA đã có, nên dịch mã được kiểm soát theo thời gian (Driever & Nüsslein-Volhard, 1988). Gene *lin-4* của giun tròn *C. elegans* không mã hoá protein mà tạo hai RNA nhỏ dài khoảng 22 và 61 nucleotide, bổ sung với vùng 3' UTR của mRNA *lin-14*; lượng protein LIN-14 giảm từ giai đoạn ấu trùng đầu, và nhóm tác giả đề xuất *lin-4* kìm dịch mã qua bắt cặp RNA–RNA (Lee et al., 1993).

**Sửa đổi protein.** Mức cuối quyết định chuỗi polypeptide có được cắt, gắn nhóm hoá học hay chuyển đến đúng chỗ để hoạt động không; mức này nằm ngoài phạm vi bài.

## 8. Kết luận: cam kết là một trạng thái

Chuỗi sự kiện có thể đọc từ trên xuống: tín hiệu đặt yếu tố phiên mã khác nhau vào các nhân, pioneer factor mở chromatin, enhancer và silencer chọn gene, rồi Polycomb, Trithorax và methyl hoá DNA ghi quyết định lại để nó sống qua phân bào.

Vì là trạng thái ghi trên chromatin, cam kết đảo ngược được trong điều kiện đặc biệt (Dolly, iPS). Cũng vì thế, một tác nhân ngoại lai tác động đúng lúc phôi đang thiết lập trạng thái có thể làm lệch số phận tế bào; đó là câu hỏi mở cho các nghiên cứu độc tính trên phôi như [propylene glycol trên phôi cá ngựa vằn](/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/), chưa phải cơ chế đã chứng minh.

**Bảng 3.** Các con số then chốt

| Đối tượng | Giá trị | Nguồn |
|---|---|---|
| DNA quấn lõi nucleosome | 146 bp | Luger et al. (1997) |
| Promoter lõi người không có yếu tố giống TATA | khoảng 76 % | Yang et al. (2007) |
| 5mC trong DNA mô người | 0,76–1,00 mol % | Ehrlich et al. (1982) |
| Gene nhiều exon người có splicing thay thế | khoảng 95 % | Pan et al. (2008) |

Để đo trực tiếp biểu hiện gene khác biệt giữa các loại tế bào, công cụ hiện đại là RNA-seq đơn bào, trình bày trong [bài Transcriptomics](/blog/transcriptomics-rna-seq-va-single-cell/).

## Câu hỏi tự kiểm tra

<div class="callout callout-example">
<p class="callout-title">Câu 1. Ghép tiểu phôi bào nhím biển vào cực động vật của phôi khác thì sao?</p>

Tế bào bên cạnh đổi từ ngoại bì thành sàn thực vật và tạo ruột thứ hai: tiểu phôi bào là nguồn tín hiệu cảm ứng (mục 2.2).

</div>

<div class="callout callout-example">
<p class="callout-title">Câu 2. Trong phát triển bình thường, gene không dùng đến bị xử lý thế nào?</p>

Không bị mất hay đột biến; gene chỉ không được phiên mã, thường do Polycomb hoặc methyl hoá DNA giữ tắt. Ngoại lệ là sắp xếp lại gene kháng thể ở lympho (mục 3, 5, 6).

</div>

<div class="callout callout-example">
<p class="callout-title">Câu 3. Vì sao ruồi đực không có protein Sxl hoạt động?</p>

Bản phiên mã của con đực giữ một exon làm ngắn khung đọc mở: điều hoà ở mức chế biến RNA (mục 7).

</div>

<div class="callout callout-example">
<p class="callout-title">Câu 4. Phức hợp nào xuất hiện trên X bất hoạt khi bắt đầu bất hoạt?</p>

Eed–Ezh2 (PRC2), kèm methyl hoá H3K27; riêng dấu này không đủ làm im lặng X (mục 5.2).

</div>

## Tài liệu tham khảo

Allfrey, V. G., Faulkner, R., & Mirsky, A. E. (1964). Acetylation and methylation of histones and their possible role in the regulation of RNA synthesis. *Proceedings of the National Academy of Sciences of the United States of America, 51*(5), 786–794. https://doi.org/10.1073/pnas.51.5.786

Banerji, J., Rusconi, S., & Schaffner, W. (1981). Expression of a β-globin gene is enhanced by remote SV40 DNA sequences. *Cell, 27*(2 Pt 1), 299–308. https://doi.org/10.1016/0092-8674(81)90413-x

Bell, L. R., Maine, E. M., Schedl, P., & Cline, T. W. (1988). *Sex-lethal*, a *Drosophila* sex determination switch gene, exhibits sex-specific RNA splicing and sequence similarity to RNA binding proteins. *Cell, 55*(6), 1037–1046. https://doi.org/10.1016/0092-8674(88)90248-6

Berkes, C. A., Bergstrom, D. A., Penn, B. H., Seaver, K. J., Knoepfler, P. S., & Tapscott, S. J. (2004). Pbx marks genes for activation by MyoD indicating a role for a homeodomain protein in establishing myogenic potential. *Molecular Cell, 14*(4), 465–477. https://doi.org/10.1016/s1097-2765(04)00260-6

Briggs, R., & King, T. J. (1952). Transplantation of living nuclei from blastula cells into enucleated frogs' eggs. *Proceedings of the National Academy of Sciences of the United States of America, 38*(5), 455–463. https://doi.org/10.1073/pnas.38.5.455

Budry, L., Balsalobre, A., Gauthier, Y., Khetchoumian, K., L'honoré, A., Vallette, S., Brue, T., Figarella-Branger, D., Meij, B., & Drouin, J. (2012). The selector gene Pax7 dictates alternate pituitary cell fates through its pioneer action on chromatin remodeling. *Genes & Development, 26*(20), 2299–2310. https://doi.org/10.1101/gad.200436.112

Cao, R., Wang, L., Wang, H., Xia, L., Erdjument-Bromage, H., Tempst, P., Jones, R. S., & Zhang, Y. (2002). Role of histone H3 lysine 27 methylation in Polycomb-group silencing. *Science, 298*(5595), 1039–1043. https://doi.org/10.1126/science.1076997

Caravaca, J. M., Donahue, G., Becker, J. S., He, X., Vinson, C., & Zaret, K. S. (2013). Bookmarking by specific and nonspecific binding of FoxA1 pioneer factor to mitotic chromosomes. *Genes & Development, 27*(3), 251–260. https://doi.org/10.1101/gad.206458.112

Chong, J. A., Tapia-Ramírez, J., Kim, S., Toledo-Aral, J. J., Zheng, Y., Boutros, M. C., Altshuller, Y. M., Frohman, M. A., Kraner, S. D., & Mandel, G. (1995). REST: A mammalian silencer protein that restricts sodium channel gene expression to neurons. *Cell, 80*(6), 949–957. https://doi.org/10.1016/0092-8674(95)90298-8

Driever, W., & Nüsslein-Volhard, C. (1988). A gradient of bicoid protein in *Drosophila* embryos. *Cell, 54*(1), 83–93. https://doi.org/10.1016/0092-8674(88)90182-1

Ehrlich, M., Gama-Sosa, M. A., Huang, L. H., Midgett, R. M., Kuo, K. C., McCune, R. A., & Gehrke, C. (1982). Amount and distribution of 5-methylcytosine in human DNA from different types of tissues or cells. *Nucleic Acids Research, 10*(8), 2709–2721. https://doi.org/10.1093/nar/10.8.2709

Gurdon, J. B. (1962). The developmental capacity of nuclei taken from intestinal epithelium cells of feeding tadpoles. *Journal of Embryology and Experimental Morphology, 10*, 622–640. https://pubmed.ncbi.nlm.nih.gov/13951335/

Hozumi, N., & Tonegawa, S. (1976). Evidence for somatic rearrangement of immunoglobulin genes coding for variable and constant regions. *Proceedings of the National Academy of Sciences of the United States of America, 73*(10), 3628–3632. https://doi.org/10.1073/pnas.73.10.3628

Kearl, M. (2012, January 1). *"The potency of the first two cleavage cells in echinoderm development. Experimental production of partial and double formations" (1891–1892), by Hans Driesch*. Embryo Project Encyclopedia. https://embryo.asu.edu/pages/potency-first-two-cleavage-cells-echinoderm-development-experimental-production-partial-and

Lee, R. C., Feinbaum, R. L., & Ambros, V. (1993). The *C. elegans* heterochronic gene *lin-4* encodes small RNAs with antisense complementarity to *lin-14*. *Cell, 75*(5), 843–854. https://doi.org/10.1016/0092-8674(93)90529-y

Li, E., Bestor, T. H., & Jaenisch, R. (1992). Targeted mutation of the DNA methyltransferase gene results in embryonic lethality. *Cell, 69*(6), 915–926. https://doi.org/10.1016/0092-8674(92)90611-f

Luger, K., Mäder, A. W., Richmond, R. K., Sargent, D. F., & Richmond, T. J. (1997). Crystal structure of the nucleosome core particle at 2.8 Å resolution. *Nature, 389*(6648), 251–260. https://doi.org/10.1038/38444

Margueron, R., Justin, N., Ohno, K., Sharpe, M. L., Son, J., Drury, W. J., III, Voigt, P., Martin, S. R., Taylor, W. R., De Marco, V., Pirrotta, V., Reinberg, D., & Gamblin, S. J. (2009). Role of the polycomb protein EED in the propagation of repressive histone marks. *Nature, 461*(7265), 762–767. https://doi.org/10.1038/nature08398

Margueron, R., & Reinberg, D. (2011). The Polycomb complex PRC2 and its mark in life. *Nature, 469*(7330), 343–349. https://doi.org/10.1038/nature09784

Maves, L., & Schubiger, G. (2003). Transdetermination in *Drosophila* imaginal discs: A model for understanding pluripotency and selector gene maintenance. *Current Opinion in Genetics & Development, 13*(5), 472–479. https://doi.org/10.1016/j.gde.2003.08.006

Nan, X., Ng, H. H., Johnson, C. A., Laherty, C. D., Turner, B. M., Eisenman, R. N., & Bird, A. (1998). Transcriptional repression by the methyl-CpG-binding protein MeCP2 involves a histone deacetylase complex. *Nature, 393*(6683), 386–389. https://doi.org/10.1038/30764

Nishida, H., & Sawada, K. (2001). *macho-1* encodes a localized mRNA in ascidian eggs that specifies muscle fate during embryogenesis. *Nature, 409*(6821), 724–729. https://doi.org/10.1038/35055568

Okano, M., Bell, D. W., Haber, D. A., & Li, E. (1999). DNA methyltransferases Dnmt3a and Dnmt3b are essential for de novo methylation and mammalian development. *Cell, 99*(3), 247–257. https://doi.org/10.1016/s0092-8674(00)81656-6

Pan, Q., Shai, O., Lee, L. J., Frey, B. J., & Blencowe, B. J. (2008). Deep surveying of alternative splicing complexity in the human transcriptome by high-throughput sequencing. *Nature Genetics, 40*(12), 1413–1415. https://doi.org/10.1038/ng.259

Piovesan, A., Pelleri, M. C., Antonaros, F., Strippoli, P., Caracausi, M., & Vitale, L. (2019). On the length, weight and GC content of the human genome. *BMC Research Notes, 12*, 106. https://doi.org/10.1186/s13104-019-4137-z

Plath, K., Fang, J., Mlynarczyk-Evans, S. K., Cao, R., Worringer, K. A., Wang, H., de la Cruz, C. C., Otte, A. P., Panning, B., & Zhang, Y. (2003). Role of histone H3 lysine 27 methylation in X inactivation. *Science, 300*(5616), 131–135. https://doi.org/10.1126/science.1084274

Ransick, A., & Davidson, E. H. (1993). A complete second gut induced by transplanted micromeres in the sea urchin embryo. *Science, 259*(5098), 1134–1138. https://doi.org/10.1126/science.8438164

Rea, S., Eisenhaber, F., O'Carroll, D., Strahl, B. D., Sun, Z. W., Schmid, M., Opravil, S., Mechtler, K., Ponting, C. P., Allis, C. D., & Jenuwein, T. (2000). Regulation of chromatin structure by site-specific histone H3 methyltransferases. *Nature, 406*(6796), 593–599. https://doi.org/10.1038/35020506

Santos-Rosa, H., Schneider, R., Bannister, A. J., Sherriff, J., Bernstein, B. E., Emre, N. C. T., Schreiber, S. L., Mellor, J., & Kouzarides, T. (2002). Active genes are tri-methylated at K4 of histone H3. *Nature, 419*(6905), 407–411. https://doi.org/10.1038/nature01080

Schmucker, D., Clemens, J. C., Shu, H., Worby, C. A., Xiao, J., Muda, M., Dixon, J. E., & Zipursky, S. L. (2000). *Drosophila* Dscam is an axon guidance receptor exhibiting extraordinary molecular diversity. *Cell, 101*(6), 671–684. https://doi.org/10.1016/s0092-8674(00)80878-8

Schoenherr, C. J., & Anderson, D. J. (1995). The neuron-restrictive silencer factor (NRSF): A coordinate repressor of multiple neuron-specific genes. *Science, 267*(5202), 1360–1363. https://doi.org/10.1126/science.7871435

Schuettengruber, B., Bourbon, H.-M., Di Croce, L., & Cavalli, G. (2017). Genome regulation by Polycomb and Trithorax: 70 years and counting. *Cell, 171*(1), 34–57. https://doi.org/10.1016/j.cell.2017.08.002

Song, J., Rechkoblit, O., Bestor, T. H., & Patel, D. J. (2011). Structure of DNMT1-DNA complex reveals a role for autoinhibition in maintenance DNA methylation. *Science, 331*(6020), 1036–1040. https://doi.org/10.1126/science.1195380

Takahashi, K., & Yamanaka, S. (2006). Induction of pluripotent stem cells from mouse embryonic and adult fibroblast cultures by defined factors. *Cell, 126*(4), 663–676. https://doi.org/10.1016/j.cell.2006.07.024

Waddington, C. H. (2012). The epigenotype. *International Journal of Epidemiology, 41*(1), 10–13. https://doi.org/10.1093/ije/dyr184 (Công trình gốc xuất bản năm 1942)

Wang, E. T., Sandberg, R., Luo, S., Khrebtukova, I., Zhang, L., Mayr, C., Kingsmore, S. F., Schroth, G. P., & Burge, C. B. (2008). Alternative isoform regulation in human tissue transcriptomes. *Nature, 456*(7221), 470–476. https://doi.org/10.1038/nature07509

Wilmut, I., Schnieke, A. E., McWhir, J., Kind, A. J., & Campbell, K. H. S. (1997). Viable offspring derived from fetal and adult mammalian cells. *Nature, 385*(6619), 810–813. https://doi.org/10.1038/385810a0

Yang, C., Bolotin, E., Jiang, T., Sladek, F. M., & Martinez, E. (2007). Prevalence of the initiator over the TATA box in human and yeast genes and identification of DNA motifs enriched in human TATA-less core promoters. *Gene, 389*(1), 52–65. https://doi.org/10.1016/j.gene.2006.09.029

Zaret, K. S., & Carroll, J. S. (2011). Pioneer transcription factors: Establishing competence for gene expression. *Genes & Development, 25*(21), 2227–2241. https://doi.org/10.1101/gad.176826.111
