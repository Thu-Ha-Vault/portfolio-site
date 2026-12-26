---
title: 'Bướm ở Vườn Quốc gia Cát Bà: 7 họ hay 5 họ, và 12 mẫu nói được gì'
type: article
tags:
  - article
  - biology
  - entomology
  - butterfly
  - field-study
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biological Field Study
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - ĐVKXS trên cạn - Côn
  trùng.md
url: /blog/dong-vat-khong-xuong-song-tren-can-con-trung/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
translationUrl: /en/blog/dong-vat-khong-xuong-song-tren-can-con-trung/
translationTitle: >-
  Butterflies of Cat Ba National Park: Seven Families or Five, and What 12
  Specimens Show
description: >-
  Bướm VQG Cát Bà theo 7 họ Papilionoidea hiện đại, so sánh bẫy Malaise, bẫy hố,
  đĩa vàng và cách tính độ bao phủ mẫu, Chao1 bằng Python.
isIndex: false
---
Theo phát sinh chủng loại phân tử, bướm ngày (Papilionoidea) gồm 7 họ, và bướm đốm (Danainae), bướm mắt rắn (Satyrinae) là phân họ của Nymphalidae chứ không phải họ riêng (Espeland et al., 2018; Wahlberg et al., 2003). Áp hệ thống này vào 12 mẫu bướm thu bằng vợt trên tuyến Ao Ếch, Vườn Quốc gia (VQG) Cát Bà, sáng 29/06/2023, bảng 7 họ theo sách nhận dạng cũ còn 5 họ, và họ nhiều mẫu nhất đổi từ Pieridae (3/12) sang Nymphalidae (5/12). Ở mức loài, bộ mẫu gần như toàn singleton: độ bao phủ mẫu chỉ khoảng 0,02–0,18 và Chao1 nhảy lên 57–73 taxon, tức là chưa đủ dữ liệu để ước lượng độ phong phú loài. Bài dành cho sinh viên đi thực tập thiên nhiên và người mới học định loại bướm, kèm bảng so sánh bốn loại bẫy côn trùng và code Python tính lại mọi chỉ số.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Papilionoidea có 7 họ: Papilionidae, Hesperiidae, Hedylidae, Pieridae, Nymphalidae, Lycaenidae, Riodinidae.
- Danaidae và Satyridae, từng là họ riêng trong nhiều sách nhận dạng, nay là phân họ Danainae, Satyrinae của Nymphalidae; Riodinidae vẫn là họ riêng.
- Đổi hệ thống phân loại có thể đổi kết luận "họ nào chiếm ưu thế", nên báo cáo thực địa nên ghi cả hai.
- 12 mẫu của một buổi sáng là danh sách hiện diện, không phải ước lượng đa dạng; muốn so sánh cần transect lặp lại và bẫy có nỗ lực chuẩn hoá.

</div>

## Tóm tắt

Dữ liệu là 12 mẫu bướm ngày thu bằng vợt trên một tuyến, trong một buổi sáng. Chuẩn hoá theo cây phát sinh chủng loại (Espeland et al., 2018), 7 họ xếp theo hình thái còn 5 họ, và Nymphalidae chiếm 5/12 mẫu. Phần lớn mẫu chỉ định danh chắc chắn đến họ hoặc chi; tên loài là gợi ý có ghi "cf." và mức tin cậy. Ở mức loài, độ bao phủ mẫu là 0,016 nếu 12 mẫu là 12 taxon và 0,182 nếu có một cặp cùng loài, nên không có cơ sở ước lượng số loài chưa gặp. Khuyến nghị: transect kiểu Pollard và bẫy mồi trái cây cho bướm, bẫy thụ động có lặp lại cho côn trùng nói chung, kèm ghi đủ nỗ lực lấy mẫu.

## 1. Bướm ngày và hệ thống họ hiện đại

Trên tuyến rừng vào một buổi sáng nắng, bướm ngày là nhóm côn trùng dễ thấy nhất. Cánh to, màu rõ, lại có sách nhận dạng in hình màu. Vì thế sinh viên thực tập thiên nhiên hay tập định loại đến họ trên bướm. Với Việt Nam, một tài liệu như vậy là sách hướng dẫn thực địa về các loài bướm phổ biến của Monastyrskii và Devyatkin (2002).

Nhiều sách nhận dạng phổ thông chia họ chủ yếu theo hình thái: màu cánh, gân cánh, hình dạng râu, số chân dùng để đi. Từ đầu thập niên 2000, dữ liệu DNA sắp xếp lại các nhánh. Wahlberg et al. (2003) cho thấy Nymphalidae gồm vài nhánh lớn, trong đó nhánh danaine chứa Danainae và nhánh satyrine chứa Satyrinae. Nói cách khác, bướm đốm và bướm mắt rắn nằm bên trong Nymphalidae, không đứng ngang hàng với nó. Nghiên cứu này cũng đề xuất tách Cyrestinae, nhóm có bướm bản đồ, thành một phân họ riêng của Nymphalidae. Wahlberg et al. (2009) dựng tiếp cây phát sinh cho các phân họ Nymphalidae và cho thấy họ này đa dạng hoá mạnh sau ranh giới kỷ Phấn trắng – Paleogen.

Ở mức liên họ, Heikkilä et al. (2012) gộp bướm nhảy (Hesperiidae) và họ Hedylidae vào Papilionoidea, với Hedylidae là nhánh chị em của Hesperiidae. Phân tích phylogenomic của Espeland et al. (2018) xác nhận cấu trúc 7 họ. Papilionidae tách ra sớm nhất. Tiếp theo là nhánh Hesperiidae + Hedylidae. Phần còn lại gồm Pieridae và nhóm chị em của nó là Nymphalidae + (Lycaenidae + Riodinidae). Riodinidae vì vậy là họ riêng, chị em với Lycaenidae, không phải phân họ của Lycaenidae. Cây toàn cầu của Kawahara et al. (2023) dùng 391 gene từ gần 2.300 loài, đại diện 92 % số chi bướm, là bộ dữ liệu lớn nhất hiện nay để đặt các chi vào đúng nhánh.

VQG Cát Bà nằm trên đảo Cát Bà, một đảo đá vôi thuộc quần đảo cùng tên ở Hải Phòng ([tổng quan khu vực thực tập](/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)). Khảo sát côn trùng gần nhất ghi nhận 401 loài thuộc 68 họ, 12 bộ; riêng Lepidoptera có 224 loài, 115 giống, 21 họ (Lê Bảo Thanh et al., 2025). Bên cạnh con số đó, 12 mẫu của một buổi sáng chỉ là một lát rất mỏng.

Bài trả lời năm câu hỏi:

1. 12 mẫu thuộc những taxon nào, và định danh chắc chắn đến mức nào?
2. Bảng họ và kết luận về họ chiếm ưu thế thay đổi ra sao khi chuyển sang hệ thống hiện đại?
3. Các họ thu được có khớp với khu hệ bướm Cát Bà đã công bố không?
4. Mỗi loại bẫy côn trùng bắt nhóm nào, thiên lệch ra sao, và phương pháp chuẩn cho bướm là gì?
5. Với 12 cá thể, phần lớn là singleton, có thể suy ra gì về độ phong phú loài?

## 2. Vật liệu và phương pháp

### 2.1. Khu vực và tuyến khảo sát

Mẫu được thu trên tuyến từ trung tâm VQG lên Ao Ếch, sáng 29/06/2023, từ 7h đến 9h30, trời nắng. Theo Lê Bảo Thanh et al. (2025), tuyến này dài 4,0 km, đi qua rừng thứ sinh nghèo thường xanh mưa ẩm trên núi đá vôi, cây bụi và cây tái sinh trên núi đá vôi, và trảng cây bụi trên núi đất; đây cũng là một trong năm tuyến điều tra của nghiên cứu đó. Mô tả sinh cảnh trên lấy từ nghiên cứu này, không phải số đo của đợt khảo sát 2023. Toạ độ và độ cao từng điểm thu không được ghi lại.

### 2.2. Thu mẫu

Phương pháp trực tiếp là vợt và bắt tay dọc tuyến. Số người thu, số lần vung vợt và quãng đường thực đi không được ghi, nên nỗ lực lấy mẫu không chuẩn hoá được (mục 4.4).

Bốn phương pháp gián tiếp hay dùng khi điều tra côn trùng là bẫy hố (pitfall trap), bẫy đĩa vàng (yellow pan trap), lưới cản đường bay (flight interception trap, FIT) và bẫy Malaise (Malaise trap). Không có số liệu từ các bẫy này, nên chúng được bàn ở mục 4.3 như một tổng quan phương pháp, không phải kết quả. Các côn trùng khác thu bằng vợt không có danh sách loài và nằm ngoài phạm vi phân tích. Bài cũng không bàn ngài (moth), vì không có mẫu.

### 2.3. Định loại

Mẫu được chụp ảnh rồi đối chiếu với hình vẽ và mô tả trong sách hướng dẫn của Monastyrskii và Devyatkin (2002). Khi phân tích lại, mỗi mẫu được gán bốn thông tin:

1. họ theo sách nhận dạng;
2. họ và phân họ theo hệ thống phát sinh chủng loại (Wahlberg et al., 2003; Espeland et al., 2018);
3. taxon thấp nhất có thể khẳng định từ ảnh;
4. mức tin cậy theo ba bậc "chắc", "khá chắc", "chưa chắc".

Tên loài nào chưa được chuyên gia kiểm tra đều ghi kèm "cf." (*confer*, "so sánh với"), để người đọc biết đâu là ghi nhận, đâu là giả thuyết.

### 2.4. Phân tích dữ liệu

Bảng tần số theo họ được lập cho cả hai hệ thống. Với dữ liệu số cá thể theo taxon, các đại lượng cần có là n (số cá thể), S (số taxon quan sát), f1 (số taxon chỉ có 1 cá thể, gọi là singleton) và f2 (số taxon có đúng 2 cá thể, doubleton). Singleton và doubleton mang thông tin về phần quần xã chưa gặp: càng nhiều taxon chỉ gặp một lần thì càng nhiều taxon chưa gặp lần nào.

Độ bao phủ mẫu (sample coverage) là tỉ lệ cá thể trong quần xã thuộc về các taxon đã có mặt trong mẫu (Chao & Jost, 2012). Ĉ = 0,9 nghĩa là cá thể tiếp theo bắt được có khoảng 10 % khả năng thuộc một taxon mới. Ước lượng dùng trong gói iNEXT (Hsieh et al., 2016) là:

$$\hat C = 1 - \frac{f_1}{n}\cdot\frac{(n-1)f_1}{(n-1)f_1 + 2f_2}$$

khi f2 > 0. Khi f2 = 0, iNEXT thay phân số thứ hai bằng $\frac{n\hat f_0}{n\hat f_0 + f_1}$, với $\hat f_0$ ở dưới. Số taxon chưa gặp theo Chao1 là $\hat f_0 = \frac{n-1}{n}\cdot\frac{f_1^2}{2f_2}$ khi f2 > 0 và $\hat f_0 = \frac{n-1}{n}\cdot\frac{f_1(f_1-1)}{2}$ khi f2 = 0; ước lượng Chao1 bằng S + $\hat f_0$ (Chao et al., 2014). Đường tích luỹ được tính bằng nội suy (rarefaction) về m < n cá thể và ngoại suy đến 2n cá thể theo Colwell et al. (2012). Chỉ số Shannon không được tính, vì nó không có ý nghĩa với dữ liệu hiện diện của một buổi thu.

```mermaid
flowchart TB
    A["12 mẫu, ảnh chụp"] --> B["Họ theo sách nhận dạng"]
    B --> C["Họ, phân họ theo phát sinh chủng loại"]
    C --> D["Taxon thấp nhất + mức tin cậy"]
    D --> E["Bảng tần số: n, S, f1, f2"]
    E --> F["Độ bao phủ, Chao1, đường tích luỹ"]
    F --> G["Đặt cạnh danh lục Cát Bà"]
```

**Hình 1.** Quy trình phân tích lại bộ mẫu bướm. Mỗi bước giữ lại thông tin của bước trước, nên vẫn đối chiếu được với tài liệu dùng hệ thống họ cũ.

## 3. Kết quả

### 3.1. Từ 7 họ sang 5 họ

Theo sách nhận dạng, 12 mẫu thuộc 7 họ. Chuyển Danaidae thành Danainae và Satyridae thành Satyrinae, cả hai nằm trong Nymphalidae, thì còn 5 họ (Bảng 1, Hình 2). Tổng số mẫu không đổi; chỉ cách gộp nhóm thay đổi.

**Bảng 1.** Số mẫu theo họ ở hai hệ thống phân loại

| Họ theo sách nhận dạng | Tên Việt | Số mẫu | Họ (phân họ) hiện đại |
| --- | --- | ---: | --- |
| Danaidae | Bướm đốm | 1 | Nymphalidae (Danainae) |
| Nymphalidae | Bướm giáp | 2 | Nymphalidae |
| Satyridae | Bướm mắt rắn | 2 | Nymphalidae (Satyrinae) |
| Pieridae | Bướm phấn | 3 | Pieridae |
| Lycaenidae | Bướm xanh | 2 | Lycaenidae |
| Riodinidae | Bướm ngao | 1 | Riodinidae |
| Papilionidae | Bướm phượng | 1 | Papilionidae |
| **Tổng** | | **12** | **5 họ** |

![Số mẫu theo họ trước và sau khi chuẩn hoá](/vault-assets/bv-04-vkxs-tren-can-con-trung-1-cdfe7855.webp)

**Hình 2.** Số mẫu theo họ trước và sau khi chuẩn hoá. Pieridae nhiều mẫu nhất ở hệ thống cũ (3/12); Nymphalidae nhiều nhất ở hệ thống mới (5/12).

### 3.2. Taxon gợi ý từ ảnh và mức tin cậy

Phần lớn mẫu đến được chi, nhưng tên loài đều phải ghi "cf." (Bảng 2).

**Bảng 2.** Taxon thấp nhất gợi ý từ ảnh mẫu

| Họ (phân họ) | Số mẫu | Taxon gợi ý | Mức tin cậy |
| --- | ---: | --- | --- |
| Nymphalidae (Danainae) | 1 | *Tirumala* hoặc *Euploea* | chắc đến phân họ |
| Nymphalidae (Cyrestinae) | 1 | cf. *Cyrestis thyodamas* | khá chắc |
| Nymphalidae (chưa rõ phân họ) | 1 | chưa xác định | chưa chắc |
| Nymphalidae (Satyrinae) | 2 | cf. *Elymnias hypermnestra*; 1 mẫu chưa xác định | khá chắc / chưa chắc |
| Pieridae | 3 | *Eurema* sp., cf. *Ixias pyrene*, *Appias* sp. | khá chắc đến chi |
| Lycaenidae | 2 | chưa xác định chi | chắc đến họ |
| Riodinidae | 1 | cf. *Zemeros flegyas* | khá chắc |
| Papilionidae | 1 | *Papilio* sp. | chắc đến chi |

Danh lục chỉ nên chứa taxon có mẫu. Loài dùng để so sánh khi tra sách, như *Catopsilia pomona*, *Delias pasithoe*, *Melanitis leda* hay *Lethe confusa*, không phải ghi nhận ở Ao Ếch; đưa chúng vào sẽ thổi phồng số loài. Với mẫu bướm đốm, *Tirumala* và *Euploea* đều thuộc Danainae, nên dù mẫu thuộc chi nào thì nó vẫn nằm trong Nymphalidae.

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của định danh từ ảnh</p>

Ảnh chụp mẫu đã sờn cánh, đối chiếu với bảng màu của sách phổ thông. Chưa có tiêu bản được chuyên gia kiểm tra, chưa xem cơ quan sinh dục, chưa có DNA barcode. Các tên "cf." là giả thuyết để kiểm tra, không phải ghi nhận loài.

</div>

### 3.3. Chỉ số mẫu

Vì nhiều mẫu chưa đến loài, chỉ số được tính theo hai kịch bản ở mức taxon và một phép tính ở mức họ (Bảng 3). Kịch bản A giả định 12 mẫu là 12 taxon khác nhau, phù hợp với Bảng 2 nếu mọi mẫu "chưa xác định" đều khác nhau. Kịch bản B giả định có đúng một cặp cùng loài, ví dụ hai mẫu Lycaenidae chưa phân biệt được.

**Bảng 3.** Chỉ số mẫu theo kịch bản

| Kịch bản | n | S | f1 | f2 | Ĉ | Chao1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A: 12 taxon, mỗi taxon 1 mẫu | 12 | 12 | 12 | 0 | 0,016 | 72,5 |
| B: 11 taxon, có 1 cặp cùng loài | 12 | 11 | 10 | 1 | 0,182 | 56,8 |
| Mức họ (hệ thống mới) | 12 | 5 | 2 | 1 | 0,847 | 6,8 |

Ở kịch bản A, Ĉ = 0,016: cá thể thứ 13 gần như chắc chắn là một taxon mới, và Chao1 = 72,5 gấp sáu lần số taxon đã thấy. Kịch bản B chỉ khác A ở một mẫu, nhưng Chao1 tụt xuống 56,8 và Ĉ tăng hơn mười lần. Khi ước lượng dao động mạnh như vậy vì một cặp mẫu, không con số nào đáng tin như một ước lượng số loài.

![Đường tích luỹ taxon theo số cá thể (nét liền: nội suy](/vault-assets/bv-04-vkxs-tren-can-con-trung-3-55c0d9d0.webp)

**Hình 3.** Đường tích luỹ taxon theo số cá thể (nét liền: nội suy; nét đứt: ngoại suy tới 24 cá thể). Ở mức loài, đường gần như trùng đường 1:1; ở mức họ, đường bắt đầu cong.

## 4. Thảo luận

### 4.1. Vì sao "7 họ" thành "5 họ"

Danainae và Satyrinae nằm trong Nymphalidae theo các phân tích phát sinh chủng loại phân tử (Wahlberg et al., 2003, 2009). Cây phylogenomic giữ nguyên cấu trúc này và đặt Riodinidae thành họ chị em với Lycaenidae (Espeland et al., 2018). Lý do gộp là nguyên tắc đơn phát sinh (monophyly): một họ phải gồm một tổ tiên chung và toàn bộ hậu duệ của nó. Tách Danainae và Satyrinae ra thì phần Nymphalidae còn lại thiếu một số hậu duệ của chính tổ tiên chung, thành nhóm cận ngành (paraphyletic).

![Quan hệ giữa 7 họ Papilionoidea, vẽ lại cấu trúc nhánh theo Espeland et al](/vault-assets/bv-04-vkxs-tren-can-con-trung-2-f366704b.webp)

**Hình 4.** Quan hệ giữa 7 họ Papilionoidea, vẽ lại cấu trúc nhánh theo Espeland et al. (2018). Ô đặc: họ có trong bộ mẫu; ô rỗng: họ không có.

Trong bộ mẫu, Riodinidae đã được xếp thành họ riêng, khớp với hệ thống hiện đại. Thay đổi duy nhất là gộp Danaidae và Satyridae vào Nymphalidae, và chỉ chừng đó đủ đổi kết luận: Pieridae dẫn đầu với 3/12 theo sách cũ, còn theo hệ thống mới Nymphalidae có 5/12, gần gấp đôi. Câu "họ X chiếm ưu thế" vì thế phải kèm hệ thống phân loại được dùng, nhất là khi các họ chỉ chênh nhau một hai cá thể.

Khuyến nghị thực tế là ghi cả hai cột trong báo cáo thực địa: họ theo sách nhận dạng để đối chiếu với tài liệu tiếng Việt, và họ (phân họ) hiện đại để so với tài liệu quốc tế. Hai cột tránh được việc hai báo cáo cùng tuyến đưa ra hai kết luận trái ngược chỉ vì khác sách.

### 4.2. So sánh với khu hệ bướm Cát Bà

Lê Bảo Thanh et al. (2025) điều tra côn trùng ở năm tuyến của VQG Cát Bà, có tuyến trung tâm – Ao Ếch, bằng bắt tay, vợt, bẫy đèn và bẫy hố. Trong Lepidoptera, họ nhiều loài nhất là Lycaenidae (48 loài), tiếp đến Nymphalidae (41), Hesperiidae (39), Papilionidae (21) và Pieridae (20). Cả 5 họ trong bộ mẫu đều có mặt trong danh lục đó, nên bộ mẫu không có gì bất thường ở mức họ.

Cái thiếu trong bộ mẫu đáng bàn hơn. Hesperiidae đứng thứ ba về số loài ở Cát Bà nhưng không có mẫu nào. Một lời giải thích có thể là bướm nhảy thường nhỏ, màu nâu, bay nhanh, dễ bị người mới bỏ qua hoặc vợt trượt; đây là giả thuyết, chưa có nguồn kiểm chứng. Kết quả ở mức họ trong Bảng 3 gợi ý cùng hướng: Chao1 = 6,8 họ, tức bộ mẫu có thể còn thiếu một đến hai họ, và Hesperiidae là ứng viên rõ nhất.

Nguyen et al. (2025) khảo sát rừng ngập mặn Cát Bà, ghi nhận 163 loài côn trùng, trong đó có *Euploea core*, *Papilio demoleus* và loài bướm phượng lớn *Troides aeacus*; hai chi *Euploea* và *Papilio* cũng có trong bộ mẫu. So sánh theo loài cần danh lục loài đầy đủ và định danh đã kiểm tra; khi chưa có, dừng ở mức họ và chi là trung thực nhất.

Thời điểm khảo sát cũng ảnh hưởng tới định danh. Cuối tháng 6 thuộc mùa mưa ở miền Bắc, mà một số bướm nhiệt đới có dạng mùa khô, dạng mùa mưa khác nhau về hoa văn cánh, như *Melanitis leda* (Brakefield, 1987; Brakefield & Larsen, 1984). Nếu bảng màu trong sách chỉ vẽ một dạng, mẫu thu vào mùa khác có thể trông như loài khác. Tính mùa của khu hệ bướm Việt Nam đã được ghi nhận ở miền Nam (Spitzer, 1983).

### 4.3. Bốn loại bẫy côn trùng và phương pháp riêng cho bướm

Mỗi loại bẫy chỉ lấy được một phần của quần xã côn trùng. Không bẫy nào bắt được tất cả, nên chọn bẫy cũng là chọn nhóm muốn nghiên cứu (Bảng 4).

**Bảng 4.** So sánh các phương pháp thu côn trùng

| Phương pháp | Nhóm bắt chính | Điểm mạnh | Hạn chế | Nguồn |
| --- | --- | --- | --- | --- |
| Bẫy hố | Chân khớp hoạt động trên mặt đất | Rẻ, dễ đặt nhiều bẫy | Đo activity-density; thiết kế khác nhau khó so sánh | Brown & Matthews (2016) |
| Bẫy đĩa vàng | Côn trùng bay bị màu hấp dẫn: ong, ruồi | Chuẩn khi điều tra ong | Phụ thuộc màu; ít loài trong rừng ngập mặn | Westphal et al. (2008); Nguyen et al. (2025) |
| Lưới cản đường bay | Côn trùng bay va vào tấm chắn | Đặt được ở tầng tán | Cần quy tắc đặt theo chiều cao | Kowalski et al. (2011) |
| Bẫy Malaise | Diptera, Hymenoptera | Chạy liên tục, theo giao thức chuẩn | Mẻ bắt lớn, nghiêng về ruồi và ong | Karlsson et al. (2020); Hallmann et al. (2017) |
| Transect Pollard | Bướm ngày | Đếm không cần giết mẫu, lặp lại được | Cần người đếm nhận ra bướm khi bay | Pollard (1977); Caldas & Robbins (2003) |
| Bẫy mồi trái cây | Bướm ăn trái lên men | Lấy mẫu theo tầng | Bỏ sót bướm chỉ hút mật hoa | DeVries et al. (1997) |

**Bẫy hố** là cốc chôn ngang mặt đất, bắt chân khớp bò qua và rơi xuống. Đường kính, dung dịch, phễu, mái che khác nhau rất nhiều giữa các nghiên cứu. Brown và Matthews (2016) tổng hợp các thiết kế đã công bố, thấy mức khác biệt không giảm theo thời gian, và đề xuất thiết kế chuẩn đường kính khoảng 11 cm, có phễu và tấm che mưa trong suốt, dùng dung dịch không độc như propylene glycol. Bẫy hố cho ước lượng "activity-density": số con bắt được phụ thuộc cả mật độ lẫn mức di chuyển, nên loài chạy nhiều sẽ có vẻ đông hơn thực tế.

**Bẫy đĩa vàng** là đĩa nông đựng nước có pha chất giảm sức căng bề mặt; màu vàng hấp dẫn côn trùng bay tìm hoa. Trong sáu phương pháp điều tra ong được so sánh ở châu Âu, pan trap hiệu quả nhất xét theo độ bao phủ mẫu và số loài (Westphal et al., 2008). Màu đĩa là biến thiết kế cần tối ưu cho từng nhóm côn trùng thăm hoa (Vrdoljak & Samways, 2012). Ở rừng ngập mặn Cát Bà, đĩa vàng chỉ bắt được 10 loài, chủ yếu Diptera, so với 110 loài bằng vợt và 62 loài bằng bẫy đèn (Nguyen et al., 2025; Hình 5).

![Số loài côn trùng theo phương pháp thu ở rừng ngập mặn Cát Bà, theo Nguyen et al](/vault-assets/bv-04-vkxs-tren-can-con-trung-4-48717d77.webp)

**Hình 5.** Số loài côn trùng theo phương pháp thu ở rừng ngập mặn Cát Bà, theo Nguyen et al. (2025). Tổng ba cột lớn hơn 163 vì một loài có thể gặp ở nhiều phương pháp.

**Lưới cản đường bay** là tấm chắn trong suốt dựng đứng; côn trùng bay va vào rồi rơi xuống khay chứa dung dịch bảo quản. Bẫy treo được ở nhiều độ cao, kể cả tầng tán. Kowalski et al. (2011) đưa ra sáu chiến lược chọn độ cao đặt bẫy từ số liệu điều tra rừng và thử chiến lược đặt ở "giữa tán" trên 150 lâm phần. Ngoài thực địa, các bẫy chỉ so sánh được khi độ cao đặt theo một quy tắc cố định.

**Bẫy Malaise** là lều lưới hở hai bên; côn trùng bay vào vách giữa, bò lên chỗ cao nhất và rơi vào lọ thu ở đỉnh. Bẫy chạy liên tục nhiều ngày không cần người trông. Dự án Malaise Thuỵ Điển đặt 73 bẫy ở 55 địa điểm; Diptera chiếm 75 % và Hymenoptera 15 % số cá thể (Karlsson et al., 2020). Ở Đức, bẫy Malaise theo giao thức chuẩn trong 27 năm tại 63 khu bảo tồn cho thấy sinh khối côn trùng bay giảm hơn 75 % (Hallmann et al., 2017); giao thức cố định qua nhiều năm là điều kiện để so sánh được như vậy.

**Kết hợp phương pháp.** Montgomery et al. (2021) điểm qua bảy phương pháp giám sát côn trùng chính (bẫy Malaise, bẫy đèn, bẫy đĩa, bẫy hố, khay đập, ghi âm, quan sát) và khuyến nghị chuẩn hoá cách làm. Missa et al. (2009) xét cùng lúc ảnh hưởng của phương pháp thu và sinh cảnh lên mẻ bắt chân khớp ở một vùng nhiệt đới. Mẻ bắt phản ánh cả quần xã lẫn công cụ, nên dữ liệu bẫy phải kèm số bẫy, số ngày-bẫy và vị trí đặt.

**Phương pháp riêng cho bướm.** Transect Pollard là cách đếm bướm chuẩn: đi bộ dọc một tuyến cố định với tốc độ đều, ghi bướm trong một dải hẹp, lặp lại đều đặn qua mùa (Pollard, 1977); Caldas và Robbins (2003) điều chỉnh phương pháp cho rừng nhiệt đới. Bẫy mồi trái cây bổ sung cho nhóm bướm ăn trái lên men, hút bằng vòi ([phần phụ miệng của côn trùng](/blog/nganh-chan-khop-arthropoda-gian-va-phan-phu-mieng-con-trung/)). Ở một rừng mưa Ecuador, DeVries et al. (1997) bắt được 6.690 cá thể thuộc 130 loài bằng bẫy đặt ở tầng tán và tầng dưới, và cho thấy mẫu từ một sinh cảnh, một độ cao, một thời điểm chỉ chứa một phần nhỏ số loài của quần xã. Bẫy Malaise, đĩa vàng và bẫy hố nhắm vào những nhóm khác (Bảng 4), nên bộ mẫu bướm ở Ao Ếch dựa vào vợt.

### 4.4. 12 mẫu nói được gì và không nói được gì

Đường tích luỹ loài (species accumulation curve) vẽ số loài cộng dồn theo số cá thể hoặc số mẫu. Đường còn dốc nghĩa là mỗi cá thể mới vẫn hay mang lại loài mới, mẫu chưa đủ. So sánh số loài thô giữa hai nơi lấy mẫu với nỗ lực khác nhau là sai, vì nơi lấy nhiều hơn gần như luôn có nhiều loài hơn; phải đưa về cùng số cá thể hoặc cùng số mẫu (Gotelli & Colwell, 2001), hoặc cùng độ bao phủ mẫu (Chao & Jost, 2012).

Với bộ mẫu này, Ĉ ở mức loài chỉ 0,016–0,182, đường tích luỹ gần như trùng đường 1:1 (Hình 3), và Chao1 dao động từ 56,8 đến 72,5. Kết luận đúng là chưa đủ dữ liệu để ước lượng độ phong phú loài, chứ không phải "tuyến Ao Ếch có khoảng 70 loài bướm"; 12 mẫu cũng không dùng được để so sánh đa dạng giữa các tuyến hay các năm. Ĉ = 0,847 ở mức họ trông cao chỉ vì số họ bướm vốn rất ít, và không nói gì về số loài.

Bộ mẫu vẫn có giá trị như một danh sách ghi nhận hiện diện (presence-only) có ngày, giờ, tuyến và ảnh để kiểm tra lại. Giá trị đó tăng khi định danh theo hệ thống hiện đại, công khai mức tin cậy từng mẫu, và đặt cạnh khảo sát dài hạn trên cùng tuyến (Lê Bảo Thanh et al., 2025). Giám sát đa dạng chỉ có nghĩa khi thiết kế lặp lại được ([đánh giá kết quả và quản lý thích ứng](/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/)). Thiết kế tối thiểu cho một đợt thực tập sau:

1. Một transect cố định, đi lặp lại vài buổi cùng khung giờ.
2. Ghi giờ bắt đầu, giờ kết thúc, quãng đường, số người thu, thời tiết.
3. Chụp mặt trên và mặt dưới cánh từng cá thể kèm thước đo; thả lại nếu được phép.
4. Bẫy mồi trái cây ở hai tầng cho nhóm Nymphalidae ăn trái.
5. Bẫy thụ động có lặp lại cho côn trùng nói chung, ghi số bẫy × số ngày-bẫy.
6. Báo cáo bảng tần số, Ĉ và đường tích luỹ, không chỉ số loài.

Cỡ mẫu và khoảng tin cậy cho các ô hay bẫy lặp lại được bàn trong bài [lấy mẫu ngẫu nhiên](/blog/phuong-phap-lay-mau/); ô tiêu chuẩn và chỉ số đa dạng ở một sinh cảnh khác của Cát Bà nằm ở bài [rừng ngập mặn Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/). Bạn cũng có thể thử đặt bẫy và xem đường tích luỹ loài thay đổi trong [mô phỏng thực địa của Virtual Lab](/projects/virtual-lab/).

## 5. Kết luận

Bộ mẫu gồm 12 cá thể bướm ngày thuộc 5 họ theo hệ thống phát sinh chủng loại, tương ứng 7 họ theo cách chia dựa trên hình thái. Khi Danainae và Satyrinae được xếp đúng chỗ, Nymphalidae chiếm 5/12 mẫu thay cho Pieridae (3/12), nên kết luận về thành phần luôn phải nêu kèm hệ thống phân loại. Phần lớn mẫu chỉ định danh chắc chắn đến họ hoặc chi; mức tin cậy và ký hiệu "cf." tách ghi nhận khỏi giả thuyết.

12 mẫu không đủ để đánh giá độ phong phú loài: độ bao phủ mẫu chỉ 0,016–0,182, đường tích luỹ chưa chững lại, và Chao1 chênh gần 16 đơn vị chỉ vì một cặp mẫu. Đợt thực tập sau nên dùng transect chuẩn hoá và bẫy mồi trái cây cho bướm, bẫy thụ động có lặp lại cho côn trùng nói chung, ghi đủ nỗ lực lấy mẫu, và đối chiếu với danh lục côn trùng Cát Bà (Lê Bảo Thanh et al., 2025).

## Phụ lục: code Python tính lại các chỉ số

Code dưới đây dùng pandas và thư viện chuẩn của Python, cho đúng các con số trong Bảng 1 và Bảng 3. Muốn có khoảng tin cậy bootstrap và biểu đồ đầy đủ, bạn có thể dùng gói iNEXT trong R (Hsieh et al., 2016) với cùng vectơ số cá thể.

```python
import math
import pandas as pd

# Số mẫu theo họ: sách nhận dạng (cũ) -> hệ thống phát sinh chủng loại (mới)
bang = pd.DataFrame({
    "ho_cu": ["Danaidae", "Nymphalidae", "Pieridae", "Lycaenidae",
              "Riodinidae", "Satyridae", "Papilionidae"],
    "ho_moi": ["Nymphalidae", "Nymphalidae", "Pieridae", "Lycaenidae",
               "Riodinidae", "Nymphalidae", "Papilionidae"],
    "so_mau": [1, 2, 3, 2, 1, 2, 1],
})
print(bang.groupby("ho_moi")["so_mau"].sum().sort_values(ascending=False))

def f0_chao1(x):
    """Số taxon chưa gặp theo Chao1 (dạng dùng trong iNEXT)."""
    n, f1, f2 = sum(x), x.count(1), x.count(2)
    if f2 > 0:
        return (n - 1) / n * f1 ** 2 / (2 * f2)
    return (n - 1) / n * f1 * (f1 - 1) / 2

def chi_so(x):
    """x: số cá thể của từng taxon đã gặp."""
    n, S, f1, f2 = sum(x), len(x), x.count(1), x.count(2)
    f0 = f0_chao1(x)
    A = n * f0 / (n * f0 + f1) if f1 > 0 else 1
    return dict(n=n, S=S, f1=f1, f2=f2,
                C=round(1 - f1 / n * A, 3),      # độ bao phủ mẫu
                Chao1=round(S + f0, 1))

def tich_luy(x, m):
    """Số taxon kỳ vọng ở m cá thể: nội suy nếu m <= n, ngoại suy nếu m > n."""
    n, S, f1 = sum(x), len(x), x.count(1)
    if m <= n:
        return S - sum(math.comb(n - xi, m) / math.comb(n, m) for xi in x)
    f0 = f0_chao1(x)
    if f0 == 0:
        return S
    return S + f0 * (1 - (1 - f1 / (n * f0 + f1)) ** (m - n))

kich_ban = {
    "A: 12 taxon, mỗi taxon 1 mẫu": [1] * 12,
    "B: 11 taxon, một cặp cùng loài": [2] + [1] * 10,
    "Mức họ (hệ thống mới)": [5, 3, 2, 1, 1],
}
for ten, x in kich_ban.items():
    print(ten, chi_so(x), [round(tich_luy(x, m), 1) for m in (6, 12, 24)])
```

Kết quả: Nymphalidae 5, Pieridae 3, Lycaenidae 2, Papilionidae 1, Riodinidae 1; kịch bản A cho Ĉ = 0,016 và Chao1 = 72,5; kịch bản B cho 0,182 và 56,8; mức họ cho 0,847 và 6,8. Ngoại suy đến 24 cá thể cho 22,8; 19,9 và 6,2 taxon.

## Câu hỏi thường gặp

**Bướm ngày có bao nhiêu họ?** Theo phát sinh chủng loại hiện nay, liên họ Papilionoidea có 7 họ: Papilionidae, Hesperiidae, Hedylidae, Pieridae, Nymphalidae, Lycaenidae và Riodinidae (Espeland et al., 2018). Danaidae và Satyridae, từng được coi là họ trong sách cũ, nay là phân họ Danainae và Satyrinae của Nymphalidae.

**Bướm nhảy có phải bướm ngày không?** Có. Hesperiidae được xếp vào Papilionoidea cùng Hedylidae (Heikkilä et al., 2012). Ở Cát Bà, Hesperiidae có 39 loài, đứng thứ ba trong các họ bướm (Lê Bảo Thanh et al., 2025).

**Cần bao nhiêu mẫu để ước lượng số loài bướm?** Không có con số cố định. Hãy theo dõi đường tích luỹ và độ bao phủ mẫu: khi đường bắt đầu cong rõ và Ĉ đủ cao, ước lượng mới ổn định; khi so sánh hai tuyến, đưa chúng về cùng độ bao phủ (Chao & Jost, 2012).

**Bẫy nào phù hợp để điều tra bướm?** Transect đếm bướm kiểu Pollard cho bướm ngày nói chung và bẫy mồi trái cây cho nhóm ăn trái (Pollard, 1977; DeVries et al., 1997). Bẫy Malaise, đĩa vàng và bẫy hố phù hợp hơn cho ruồi, ong và chân khớp mặt đất.

## Tài liệu tham khảo

Brakefield, P. M. (1987). Tropical dry and wet season polyphenism in the butterfly *Melanitis leda* (Satyrinae): Phenotypic plasticity and climatic correlates. *Biological Journal of the Linnean Society, 31*(2), 175–191. https://doi.org/10.1111/j.1095-8312.1987.tb01988.x

Brakefield, P. M., & Larsen, T. B. (1984). The evolutionary significance of dry and wet season forms in some tropical butterflies. *Biological Journal of the Linnean Society, 22*(1), 1–12. https://doi.org/10.1111/j.1095-8312.1984.tb00795.x

Brown, G. R., & Matthews, I. M. (2016). A review of extensive variation in the design of pitfall traps and a proposal for a standard pitfall trap design for monitoring ground-active arthropod biodiversity. *Ecology and Evolution, 6*(12), 3953–3964. https://doi.org/10.1002/ece3.2176

Caldas, A., & Robbins, R. K. (2003). Modified Pollard transects for assessing tropical butterfly abundance and diversity. *Biological Conservation, 110*(2), 211–219. https://doi.org/10.1016/S0006-3207(02)00190-8

Chao, A., Gotelli, N. J., Hsieh, T. C., Sander, E. L., Ma, K. H., Colwell, R. K., & Ellison, A. M. (2014). Rarefaction and extrapolation with Hill numbers: A framework for sampling and estimation in species diversity studies. *Ecological Monographs, 84*(1), 45–67. https://doi.org/10.1890/13-0133.1

Chao, A., & Jost, L. (2012). Coverage-based rarefaction and extrapolation: Standardizing samples by completeness rather than size. *Ecology, 93*(12), 2533–2547. https://doi.org/10.1890/11-1952.1

Colwell, R. K., Chao, A., Gotelli, N. J., Lin, S.-Y., Mao, C. X., Chazdon, R. L., & Longino, J. T. (2012). Models and estimators linking individual-based and sample-based rarefaction, extrapolation and comparison of assemblages. *Journal of Plant Ecology, 5*(1), 3–21. https://doi.org/10.1093/jpe/rtr044

DeVries, P. J., Murray, D., & Lande, R. (1997). Species diversity in vertical, horizontal, and temporal dimensions of a fruit-feeding butterfly community in an Ecuadorian rainforest. *Biological Journal of the Linnean Society, 62*(3), 343–364. https://doi.org/10.1111/j.1095-8312.1997.tb01630.x

Espeland, M., Breinholt, J., Willmott, K. R., Warren, A. D., Vila, R., Toussaint, E. F. A., Maunsell, S. C., Aduse-Poku, K., Talavera, G., Eastwood, R., Jarzyna, M. A., Guralnick, R., Lohman, D. J., Pierce, N. E., & Kawahara, A. Y. (2018). A comprehensive and dated phylogenomic analysis of butterflies. *Current Biology, 28*(5), 770–778.e5. https://doi.org/10.1016/j.cub.2018.01.061

Gotelli, N. J., & Colwell, R. K. (2001). Quantifying biodiversity: Procedures and pitfalls in the measurement and comparison of species richness. *Ecology Letters, 4*(4), 379–391. https://doi.org/10.1046/j.1461-0248.2001.00230.x

Hallmann, C. A., Sorg, M., Jongejans, E., Siepel, H., Hofland, N., Schwan, H., Stenmans, W., Müller, A., Sumser, H., Hörren, T., Goulson, D., & de Kroon, H. (2017). More than 75 percent decline over 27 years in total flying insect biomass in protected areas. *PLOS ONE, 12*(10), e0185809. https://doi.org/10.1371/journal.pone.0185809

Heikkilä, M., Kaila, L., Mutanen, M., Peña, C., & Wahlberg, N. (2012). Cretaceous origin and repeated tertiary diversification of the redefined butterflies. *Proceedings of the Royal Society B, 279*(1731), 1093–1099. https://doi.org/10.1098/rspb.2011.1430

Hsieh, T. C., Ma, K. H., & Chao, A. (2016). iNEXT: An R package for rarefaction and extrapolation of species diversity (Hill numbers). *Methods in Ecology and Evolution, 7*(12), 1451–1456. https://doi.org/10.1111/2041-210X.12613

Karlsson, D., Hartop, E., Forshage, M., Jaschhof, M., & Ronquist, F. (2020). The Swedish Malaise Trap Project: A 15 year retrospective on a countrywide insect inventory. *Biodiversity Data Journal, 8*, e47255. https://doi.org/10.3897/BDJ.8.e47255

Kawahara, A. Y., Storer, C., Carvalho, A. P. S., Plotkin, D. M., Condamine, F. L., Braga, M. P., Ellis, E. A., St Laurent, R. A., Li, X., Barve, V., Cai, L., Earl, C., Frandsen, P. B., Owens, H. L., Valencia-Montoya, W. A., Aduse-Poku, K., Toussaint, E. F. A., Dexter, K. M., Doleck, T., … Lohman, D. J. (2023). A global phylogeny of butterflies reveals their evolutionary history, ancestral hosts and biogeographic origins. *Nature Ecology & Evolution, 7*(6), 903–913. https://doi.org/10.1038/s41559-023-02041-9

Kowalski, E., Gossner, M. M., Türke, M., Lange, M., Veddeler, D., Hessenmöller, D., Schulze, E.-D., & Weisser, W. W. (2011). The use of forest inventory data for placing flight-interception traps in the forest canopy. *Entomologia Experimentalis et Applicata, 140*(1), 35–44. https://doi.org/10.1111/j.1570-7458.2011.01134.x

Lê Bảo Thanh, Hoàng Thị Hằng, & Đoàn Thanh Sơn. (2025). Thành phần, phân bố và vai trò của côn trùng tại Vườn quốc gia Cát Bà, Hải Phòng. *Tạp chí Khoa học và Công nghệ Lâm nghiệp, 14*(4), 138–146. https://doi.org/10.55250/jo.vnuf.14.4.2025.138-146

Missa, O., Basset, Y., Alonso, A., Miller, S. E., Curletti, G., De Meyer, M., Eardley, C., Mansell, M. W., & Wagner, T. (2009). Monitoring arthropods in a tropical landscape: Relative effects of sampling methods and habitat types on trap catches. *Journal of Insect Conservation, 13*(1), 103–118. https://doi.org/10.1007/s10841-007-9130-5

Monastyrskii, A., & Devyatkin, A. (2002). *Common butterflies of Vietnam: Field guide* (W. Gibbs, Illus.). Labour & Social Affairs Publishing House. https://openlibrary.org/books/OL21262413M

Montgomery, G. A., Belitz, M. W., Guralnick, R. P., & Tingley, M. W. (2021). Standards and best practices for monitoring and benchmarking insects. *Frontiers in Ecology and Evolution, 8*, 579193. https://doi.org/10.3389/fevo.2020.579193

Nguyen, T. A. N., Pham, P. V., Le, T. Q., Nguyen, T. S., Tran, A. D., & Duong, C. V. (2025). Insect diversity and new records from mangrove forests of Cat Ba National Park, Vietnam, using multi-method sampling. *Biodiversitas, 26*(9), 4606–4617. https://doi.org/10.13057/biodiv/d260931

Pollard, E. (1977). A method for assessing changes in the abundance of butterflies. *Biological Conservation, 12*(2), 115–134. https://doi.org/10.1016/0006-3207(77)90065-9

Spitzer, K. (1983). Seasonality of the butterfly fauna in southeastern Vietnam (Papilionoidea). *The Journal of Research on the Lepidoptera, 22*(2), 126–130. https://doi.org/10.5962/p.266815

Vrdoljak, S. M., & Samways, M. J. (2012). Optimising coloured pan traps to survey flower visiting insects. *Journal of Insect Conservation, 16*(3), 345–354. https://doi.org/10.1007/s10841-011-9420-9

Wahlberg, N., Leneveu, J., Kodandaramaiah, U., Peña, C., Nylin, S., Freitas, A. V. L., & Brower, A. V. Z. (2009). Nymphalid butterflies diversify following near demise at the Cretaceous/Tertiary boundary. *Proceedings of the Royal Society B, 276*(1677), 4295–4302. https://doi.org/10.1098/rspb.2009.1303

Wahlberg, N., Weingartner, E., & Nylin, S. (2003). Towards a better understanding of the higher systematics of Nymphalidae (Lepidoptera: Papilionoidea). *Molecular Phylogenetics and Evolution, 28*(3), 473–484. https://doi.org/10.1016/S1055-7903(03)00052-6

Westphal, C., Bommarco, R., Carré, G., Lamborn, E., Morison, N., Petanidou, T., Potts, S. G., Roberts, S. P. M., Szentgyörgyi, H., Tscheulin, T., Vaissière, B. E., Woyciechowski, M., Biesmeijer, J. C., Kunin, W. E., Settele, J., & Steffan-Dewenter, I. (2008). Measuring bee diversity in different European habitats and biogeographical regions. *Ecological Monographs, 78*(4), 653–671. https://doi.org/10.1890/07-1292.1
