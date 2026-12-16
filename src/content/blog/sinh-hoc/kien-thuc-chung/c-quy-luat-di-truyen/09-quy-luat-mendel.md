---
title: 'Quy luật Mendel: số liệu gốc, gene phân tử và kiểm định χ² cho tỉ lệ 3 : 1'
type: article
tags:
  - article
  - biology
  - genetics
  - mendelian-inheritance
  - chi-square
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 09 - Quy luật Mendel.md
url: /blog/quy-luat-mendel/
topic: biology
updated: '2026-12-04'
date: '2026-12-04'
status: draft
order: 9
translationUrl: /en/blog/quy-luat-mendel/
translationTitle: 'Mendel''s Laws: The Original Data, the Molecular Genes, and a χ² Test for 3 : 1'
description: >-
  Quy luật phân li và phân li độc lập của Mendel: số liệu gốc 1866, gene phân tử
  của bảy tính trạng, kiểm định χ² 3 : 1 có code và tranh luận Fisher.
isIndex: false
---
Quy luật phân li của Mendel nói rằng hai alen của một gene tách nhau vào giao tử theo tỉ lệ 1 : 1; tỉ lệ kiểu hình 3 : 1 ở F2 chỉ xuất hiện khi có thêm trội hoàn toàn và vài điều kiện khác. Trong bài báo năm 1866, bảy phép lai F2 trên đậu Hà Lan cho tổng cộng 14 949 cá thể mang tính trạng trội và 5 010 mang tính trạng lặn, tức khoảng 2,98 : 1 (Abbott & Fairbanks, 2016). Kiểm định χ² cho thấy từng thí nghiệm đều khớp 3 : 1. Nhưng tổng bảy giá trị χ² chỉ bằng 2,14, và xác suất gặp một độ khớp tốt cỡ đó chỉ khoảng 0,048. Lập luận này cùng loại với nghi vấn "số liệu quá đẹp" mà Fisher nêu năm 1936. Bài viết dành cho học sinh, sinh viên và giáo viên muốn đi từ "nhân tố di truyền" đến gene phân tử, và muốn đọc đúng một kết quả thống kê.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Quy luật phân li**: mỗi giao tử nhận một trong hai alen, xác suất 1/2. **Quy luật phân li độc lập**: các cặp alen nằm trên các cặp NST khác nhau phân li không phụ thuộc nhau.
- **Số liệu gốc**: bảy thí nghiệm F2, N từ 580 đến 8 023, χ² từ 0,015 đến 0,607; phép lai hai tính trạng 315 : 101 : 108 : 32, χ² = 0,47.
- **Gene phân tử**: cả bảy tính trạng Mendel nghiên cứu đã được gắn với gene cụ thể; ba tính trạng cuối được giải năm 2025.
- **"Quá đẹp?"**: tổng χ² nhỏ bất thường là tín hiệu cần xem lại thiết kế, không phải bằng chứng gian lận.
- **Điều kiện**: trội hoàn toàn và P thuần chủng là điều kiện của *tỉ lệ kiểu hình*, không phải của *quy luật*.

</div>

## 1. Hai quy luật của Mendel và các thí nghiệm gốc

### 1.1. Định nghĩa ngắn

**Quy luật phân li** (law of segregation): mỗi tính trạng do một cặp nhân tố di truyền quy định; trong tế bào hai nhân tố này tồn tại riêng rẽ, không hoà trộn, và khi tạo giao tử chúng phân li đồng đều, nên mỗi giao tử chỉ chứa một nhân tố của cặp. Bằng ngôn ngữ ngày nay: một cá thể dị hợp *Aa* tạo giao tử *A* và *a* với xác suất bằng nhau, mỗi loại 1/2.

**Quy luật phân li độc lập** (law of independent assortment): các cặp nhân tố quy định các tính trạng khác nhau phân li độc lập với nhau trong quá trình tạo giao tử. Cá thể *AaBb* vì thế tạo bốn loại giao tử *AB*, *Ab*, *aB*, *ab* với tần số bằng nhau, mỗi loại 1/4. Như mục 2 sẽ nói, quy luật này chỉ đúng khi hai gene nằm trên các cặp nhiễm sắc thể (NST, chromosome) khác nhau.

Hai câu trên là quy luật. Các con số quen thuộc như 3 : 1, 1 : 2 : 1 hay 9 : 3 : 3 : 1 là **hệ quả** của quy luật cộng với vài giả định về quan hệ trội lặn, sức sống và cách đếm. Tách hai thứ này ra là ý xuyên suốt cả bài.

### 1.2. Phương pháp lai và phân tích con lai

Sách giáo khoa Sinh học 12 tóm tắt phương pháp của Mendel thành bốn bước (Bộ Giáo dục và Đào tạo, n.d.):

1. Tạo các dòng thuần chủng về từng tính trạng bằng cách cho tự thụ phấn qua nhiều thế hệ.
2. Lai các dòng thuần khác nhau về một hoặc nhiều tính trạng rồi phân tích kết quả ở đời F1, F2 và F3.
3. Dùng toán xác suất để phân tích kết quả lai, từ đó đưa ra giả thuyết giải thích.
4. Tiến hành thí nghiệm để chứng minh giả thuyết.

Đậu Hà Lan (*Pisum sativum*) hợp với cách làm này vì cây tự thụ phấn nên dễ giữ dòng thuần, và các tính trạng Mendel chọn có hai dạng tương phản rõ ràng, dễ đếm.

### 1.3. Thí nghiệm màu hoa và bảy cặp tính trạng

Ví dụ kinh điển trong sách giáo khoa là phép lai P hoa đỏ thuần chủng × hoa trắng thuần chủng: F1 toàn hoa đỏ, F2 thu được 705 cây hoa đỏ và 224 cây hoa trắng. Trong bài báo gốc, đây là thí nghiệm thứ ba, và tính trạng Mendel mô tả là **màu vỏ hạt đi kèm màu hoa**: cây có vỏ hạt xám nâu thì hoa màu tím đỏ (violet-red), cây có vỏ hạt trắng thì hoa trắng. Tỉ lệ 705 : 224 là 3,15 : 1 (Mendel làm tròn thành 3,16 : 1) (Abbott & Fairbanks, 2016). "Hoa đỏ" vì vậy là cách gọi giản lược; trong bài này gọi là hoa tím.

Bảng 1 liệt kê đủ bảy thí nghiệm F2.

**Bảng 1.** Bảy thí nghiệm F2 của Mendel (số đếm theo Abbott & Fairbanks, 2016; tỉ lệ tính lại)

| # | Tính trạng | Trội | Lặn | N | Tỉ lệ trội : lặn |
|---|---|---|---|---|---|
| 1 | Hình dạng hạt (tròn/nhăn) | 5 474 | 1 850 | 7 324 | 2,96 : 1 |
| 2 | Màu lá mầm (vàng/xanh) | 6 022 | 2 001 | 8 023 | 3,01 : 1 |
| 3 | Màu vỏ hạt và hoa (xám nâu, hoa tím/trắng) | 705 | 224 | 929 | 3,15 : 1 |
| 4 | Hình dạng quả (phồng/có ngấn) | 882 | 299 | 1 181 | 2,95 : 1 |
| 5 | Màu quả non (xanh/vàng) | 428 | 152 | 580 | 2,82 : 1 |
| 6 | Vị trí hoa (dọc thân/đỉnh) | 651 | 207 | 858 | 3,14 : 1 |
| 7 | Chiều dài thân (cao/thấp) | 787 | 277 | 1 064 | 2,84 : 1 |
| | **Tổng** | **14 949** | **5 010** | **19 959** | **2,98 : 1** |

Ở thí nghiệm 6, bản dịch tiếng Anh in tổng là 868, trong khi 651 + 207 = 858; bài dùng tổng của hai số đếm. Tỉ lệ trung bình 2,98 : 1 trùng với con số Mendel tự nêu.

### 1.4. Phép thử ở F3: từ 3 : 1 đến 1 : 2 : 1

Tỉ lệ 3 : 1 chưa đủ để phân biệt các giả thuyết. Mendel cho các cây F2 mang tính trạng trội tự thụ phấn rồi xem đời con. Khoảng một phần ba số cây cho đời con đồng nhất (thuần chủng), hai phần ba còn lại cho đời con phân li 3 : 1 (dị hợp). Như vậy nhóm "trội" ở F2 thật ra gồm hai loại theo tỉ lệ 1 : 2, và F2 có cấu trúc 1 *AA* : 2 *Aa* : 1 *aa*.

Số liệu cụ thể (Abbott & Fairbanks, 2016): trong 565 cây hạt tròn, 193 cây cho toàn hạt tròn và 372 cây cho cả hạt tròn lẫn hạt nhăn; trong 519 cây lá mầm vàng, 166 cây thuần và 353 cây phân li. Ở thí nghiệm 3 đến 7, Mendel chọn 100 cây cho mỗi thí nghiệm và gieo 10 hạt từ mỗi cây; tỉ lệ thuần : phân li lần lượt là 36 : 64, 29 : 71, 40 : 60, 33 : 67 và 28 : 72. Chi tiết "10 hạt" này sẽ quay lại ở mục 5.

Vì sao phải làm thêm một thế hệ? Tỉ lệ 3 : 1 ở F2 có thể giải thích bằng nhiều mô hình. Tỉ lệ 1 : 2 bên trong nhóm trội thì chỉ khớp với mô hình hai nhân tố phân li đồng đều. Một nhầm lẫn hay gặp khi mới học là đọc "3 trội : 1 lặn" thành "3 *AA* : 1 *aa*", quên rằng phần lớn cây trội ở F2 là dị hợp. Phép thử F3 tách nhóm trội thành hai phần và cho thấy đúng điều đó.

```mermaid
flowchart TB
    P["P: AA (tròn) × aa (nhăn)"] --> F1["F1: 100% Aa (tròn)"]
    F1 -->|tự thụ phấn| F2["F2: 1 AA : 2 Aa : 1 aa<br/>kiểu hình 3 tròn : 1 nhăn"]
    F2 --> A["AA tự thụ → toàn tròn<br/>(≈ 1/3 cây tròn)"]
    F2 --> B["Aa tự thụ → 3 tròn : 1 nhăn<br/>(≈ 2/3 cây tròn)"]
    F2 --> C["aa tự thụ → toàn nhăn"]
```

### 1.5. Mendel dùng chữ gì

Mendel trình bày công trình tại Hội Khoa học Tự nhiên Brünn trong hai buổi họp ngày 8/2 và 8/3/1865, bài in năm 1866 (Abbott & Fairbanks, 2016). Ông không dùng các từ "gene", "alen" hay "NST", vì những khái niệm này ra đời sau năm 1900. Mendel nói về các "yếu tố" (Elemente), tiếng Việt thường dịch là "nhân tố di truyền", và ký hiệu chúng bằng chữ cái. Cái mà sách giáo khoa gọi là "giải thích của Mendel" phần lớn là bài báo được đọc lại bằng ngôn ngữ thế kỷ 20.

## 2. Từ "nhân tố" đến nhiễm sắc thể: cơ sở tế bào học

### 2.1. Giả thuyết nhân tố

Giả thuyết của Mendel có ba ý: nhân tố tồn tại thành cặp trong cơ thể, không hoà trộn với nhau ở thể dị hợp, và phân li đồng đều vào giao tử. Ý thứ hai đi ngược quan niệm phổ biến đương thời rằng tính trạng của bố mẹ "pha trộn" ở con. Bằng chứng mạnh nhất cho việc nhân tố không hoà trộn là tính trạng lặn xuất hiện trở lại nguyên vẹn ở F2 sau khi "biến mất" ở F1.

Mendel không biết nhân tố nằm ở đâu trong tế bào. Năm 1866 người ta chưa mô tả được giảm phân một cách đầy đủ.

### 2.2. Sutton, Boveri và giả thuyết NST

Sau khi các quy luật của Mendel được tái phát hiện năm 1900, Walter Sutton (1903) chỉ ra rằng hành vi của NST trong giảm phân song song với hành vi của nhân tố Mendel: NST tồn tại thành cặp tương đồng, mỗi giao tử nhận một chiếc của mỗi cặp, và các cặp khác nhau xếp hàng độc lập với nhau. Theodor Boveri (1904) đi đến kết luận tương tự từ các thí nghiệm trên phôi nhím biển. Crow và Crow (2002) xem bài báo năm 1903 của Sutton là một mốc của thuyết di truyền NST (chromosome theory of heredity).

Tên gọi "giả thuyết Sutton–Boveri" quen thuộc trong giáo trình, nhưng không hẳn khớp với lịch sử: Martins (1999) đặt thẳng câu hỏi liệu Sutton và Boveri có thực sự đề xuất cái mà sau này được gọi là giả thuyết NST Sutton–Boveri hay không. Với bài này, chỉ cần nhớ rằng cơ sở NST của di truyền Mendel do nhiều người xây dựng trong khoảng 1902–1915.

### 2.3. Hai quy luật, hai cơ sở tế bào học khác nhau

Một điểm hay bị trộn lẫn là cơ sở tế bào học của hai quy luật.

- **Quy luật phân li** dựa trên sự phân li của **hai NST trong một cặp tương đồng** ở kì sau giảm phân I. Gene *A* nằm trên một chiếc, alen *a* nằm ở cùng vị trí (locus) trên chiếc kia; khi cặp NST tách ra, mỗi giao tử nhận một chiếc, nên nhận *A* hoặc *a*. Không cần đến cặp NST thứ hai nào.
- **Quy luật phân li độc lập** dựa trên sự phân li **độc lập của các cặp NST tương đồng khác nhau**. Ở kì giữa giảm phân I, cách cặp NST mang *A/a* xếp hàng không phụ thuộc vào cách cặp NST mang *B/b* xếp hàng, nên bốn tổ hợp giao tử có xác suất bằng nhau.

Ý "các gene nằm trên các NST khác nhau" vì vậy thuộc về quy luật thứ hai. Chi tiết giảm phân xem thêm ở [Nguyên phân, giảm phân và bài tập giao tử](/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/).

Hai sơ đồ minh hoạ dưới đây tóm tắt hai cơ chế. Sơ đồ thứ nhất chỉ cần một cặp NST:

```mermaid
flowchart TB
    S["Tế bào sinh giao tử Aa<br/>A trên một chiếc NST, a trên chiếc tương đồng"] --> K["Kì sau giảm phân I:<br/>hai NST của cặp tương đồng tách nhau"]
    K --> G1["Giao tử mang A (1/2)"]
    K --> G2["Giao tử mang a (1/2)"]
```

Sơ đồ thứ hai cần hai cặp NST khác nhau, và hai cách xếp hàng ở kì giữa I có xác suất bằng nhau:

```mermaid
flowchart TB
    F["F1: AaBb<br/>A/a và B/b trên hai cặp NST khác nhau"] --> C1["Kì giữa I, cách xếp 1 (1/2):<br/>A cùng phía B, a cùng phía b"]
    F --> C2["Kì giữa I, cách xếp 2 (1/2):<br/>A cùng phía b, a cùng phía B"]
    C1 --> G1["Giao tử AB và ab"]
    C2 --> G2["Giao tử Ab và aB"]
    G1 --> T["Tổng: 1/4 AB : 1/4 Ab : 1/4 aB : 1/4 ab"]
    G2 --> T
```

## 3. Gene của Mendel là gì? Bảy tính trạng dưới góc nhìn phân tử

Đến năm 2025, cả bảy tính trạng Mendel nghiên cứu đều đã được gắn với gene cụ thể. Bốn locus đầu tiên được xác định trong khoảng 1990–2010; Ellis et al. (2011) tổng quan chặng đường đó nhân dịp 150 năm bài báo của Mendel. Bảng 2 tóm tắt.

**Bảng 2.** Bảy locus của Mendel và gene phân tử tương ứng

| Tính trạng | Locus | Gene / sản phẩm | Alen lặn mang gì | Nguồn |
|---|---|---|---|---|
| Hình dạng hạt | *R/r* | starch-branching enzyme I (SBEI) | đoạn chèn 0,8 kb giống transposon Ac/Ds | Bhattacharyya et al. (1990) |
| Màu hoa, vỏ hạt | *A/a* | transcription factor bHLH điều hoà anthocyanin | đột biến G → A ở vị trí splice donor | Hellens et al. (2010) |
| Chiều dài thân | *Le/le* | gibberellin 3β-hydroxylase | thay alanine → threonine, giảm mạnh hoạt tính | Lester et al. (1997) |
| Màu lá mầm | *I/i* | gene stay-green (phân giải chlorophyll) | alen làm chậm phân giải chlorophyll | Armstead et al. (2007) |
| Màu quả non | *Gp/gp* | vùng trước gene Chlorophyll synthase (ChlG) | mất đoạn khoảng 100 kb | Feng et al. (2025) |
| Hình dạng quả | *V/v*, *P/p* | gene MYB; gene mã hoá peptide CLE | yếu tố Ogre chèn phía trước MYB; stop codon sớm trong CLE | Feng et al. (2025) |
| Vị trí hoa | *Fa/fa* | co-receptor kinase giống CIK | mất 5 bp, cộng một locus điều chỉnh (modifier) | Feng et al. (2025) |

### 3.1. Hạt nhăn: một transposon trong gene tạo tinh bột

Bhattacharyya et al. (1990) nhân dòng locus *r* (rugosus). Hạt nhăn *rr* thiếu một isoform của starch-branching enzyme (SBEI), enzyme tạo các nhánh trong phân tử amylopectin. Gene SBEI ở dòng *rr* bị một đoạn chèn dài 0,8 kb cắt ngang, đoạn này rất giống họ transposon Ac/Ds đã biết ở ngô; phôi *rr* tạo ra bản phiên mã bất thường. Đa hình ở gene SBEI đồng phân li 100% với locus *r* trong các dòng gần đẳng gen, đó là bằng chứng SBEI chính là gene *R*. Các tác giả nhấn mạnh việc thiếu SBEI có hậu quả phức tạp lên sinh tổng hợp tinh bột, lipid và protein trong hạt.

Sách giáo khoa thường kể chuỗi nhân quả: ít amylopectin, nhiều đường tự do, hạt hút nhiều nước khi phát triển rồi co lại khi khô. Abstract của bài báo gốc chỉ nói tới "hậu quả trao đổi chất phức tạp", nên chuỗi này là một mô hình dạy học giản lược, không phải toàn bộ cơ chế.

```mermaid
flowchart TB
    R["Alen R: gene SBEI nguyên vẹn"] --> E["Có enzyme SBEI"]
    E --> T["Tinh bột phân nhánh bình thường → hạt tròn"]
    r["Alen r: đoạn chèn 0,8 kb trong SBEI"] --> N["Không có SBEI"]
    N --> W["Thay đổi tinh bột, lipid, protein → hạt nhăn"]
```

### 3.2. Màu hoa, chiều cao thân và màu lá mầm

Hellens et al. (2010) xác định gene *A* mã hoá một transcription factor họ bHLH, cần cho việc bật các gene tổng hợp anthocyanin. Alen hoa trắng mà Mendel nhiều khả năng đã dùng mang đột biến G → A ở vị trí splice donor, khiến mRNA bị nối sai và có stop codon sớm. *A* điều khiển sắc tố ở cả hoa lẫn vỏ hạt, nên Mendel gộp màu hoa và màu vỏ hạt thành một tính trạng là có lý.

Lester et al. (1997) cho thấy gene *Le* mã hoá gibberellin 3β-hydroxylase, enzyme chuyển GA20 thành GA1, dạng gibberellin làm thân dài ra. Alen *le* mang thay thế alanine → threonine gần trung tâm hoạt động, làm enzyme yếu hẳn. Cây *lele* ít GA1 nên lóng ngắn.

Armstead et al. (2007) tìm ra locus *I* bằng cách so sánh giữa đậu Hà Lan, *Arabidopsis* và cỏ *Festuca pratensis*. Đó là một gene stay-green, tham gia phân giải chlorophyll khi lá và lá mầm lão hoá. Ở thể đột biến, chlorophyll không bị phân giải hết nên lá mầm giữ màu xanh (kiểu hình *ii*), và trên bản đồ di truyền của đậu, gene này đồng phân li với cặp tính trạng *I/i*.

### 3.3. Ba tính trạng cuối cùng (2025)

Ba tính trạng còn lại phải chờ hơn một thế kỷ rưỡi. Feng et al. (2025) giải trình tự và phân tích một tập lớn dòng đậu Hà Lan. Quả non màu vàng (*gp*) hoá ra do mất một đoạn khoảng 100 kb ở phía trước gene Chlorophyll synthase (*ChlG*). Quả có ngấn liên quan tới hai locus: một gene MYB có yếu tố Ogre chèn ở vùng phía trước (giải thích *v*), và một gene mã hoá peptide CLE mang stop codon sớm cùng khung (giải thích *p*). Hoa ở đỉnh (*fa*) gắn với việc mất 5 bp trong một gene co-receptor kinase giống CIK, cộng thêm một locus điều chỉnh. Jayakodi et al. (2025) bình luận công trình này như lời kể lại di truyền học đậu Hà Lan bằng hệ gene.

### 3.4. "Trội" là quan hệ, không phải thuộc tính của alen

Nhìn Bảng 2, phần lớn alen lặn của Mendel là **alen mất chức năng** (loss of function): enzyme không được tạo ra (*r*), transcription factor bị cắt cụt (*a*), enzyme yếu đi (*le*). Ở thể dị hợp, một bản sao còn chức năng thường đủ để tạo kiểu hình bình thường; đây là cách giải thích phổ biến cho việc vì sao alen chức năng tỏ ra trội. Nói cách khác, "trội" và "lặn" mô tả quan hệ giữa kiểu gen và kiểu hình ở một mức quan sát nhất định, không phải tính chất cố định ghi trong DNA. Mục 6 sẽ dùng ý này để giải thích trội không hoàn toàn.

## 4. Hướng dẫn: kiểm định χ² cho 3 : 1 và 9 : 3 : 3 : 1 trên số liệu gốc

### 4.1. Công thức và giả thuyết

Kiểm định χ² phù hợp (goodness-of-fit) do Pearson (1900) đề xuất so sánh số đếm quan sát $O$ với số đếm kỳ vọng $E$ theo một tỉ lệ lý thuyết:

$$\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i}$$

với $k$ là số lớp kiểu hình. Khi tỉ lệ lý thuyết được cho trước (không ước lượng từ dữ liệu), số bậc tự do là $df = k - 1$.

Giả thuyết không $H_0$ là "tỉ lệ thật trong quần thể đời con là 3 : 1". Nếu $p$-value nhỏ hơn mức ý nghĩa $\alpha$ (thường 0,05), ta bác bỏ $H_0$. Nếu không, ta **không bác bỏ** $H_0$, và điều đó không có nghĩa đã chứng minh tỉ lệ 3 : 1: số liệu chỉ không mâu thuẫn với nó. Giáo trình di truyền của IGNOU cũng nhấn mạnh rằng χ² không chứng minh một giả thuyết (Indira Gandhi National Open University [IGNOU], n.d.). Phần nền về kiểm định giả thiết xem ở [Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

### 4.2. Tính tay một thí nghiệm

Thí nghiệm hình dạng hạt: $N = 7324$, kỳ vọng tròn $E_1 = 0{,}75 \times 7324 = 5493$, nhăn $E_2 = 1831$.

$$\chi^2 = \frac{(5474-5493)^2}{5493} + \frac{(1850-1831)^2}{1831} = \frac{361}{5493} + \frac{361}{1831} \approx 0{,}066 + 0{,}197 = 0{,}263$$

Với 1 bậc tự do, ngưỡng ở $\alpha = 0{,}05$ là 3,84; $0{,}263$ nhỏ hơn nhiều, $p \approx 0{,}61$. Không bác bỏ 3 : 1.

Để quen tay với số nhỏ, IGNOU dùng ví dụ 295 : 105 so với 3 : 1 cho χ² = 0,33, và một ví dụ 9 : 3 : 3 : 1 với N = 1 590 cho χ² = 2,136 (IGNOU, n.d.).

### 4.3. Cả bảy thí nghiệm

**Bảng 3.** Kiểm định χ² so với 3 : 1 cho bảy thí nghiệm F2 (tính lại từ số đếm ở Bảng 1)

| # | Tính trạng | N | $E$ trội | $E$ lặn | χ² | $p$ |
|---|---|---|---|---|---|---|
| 1 | Hình dạng hạt | 7 324 | 5 493,0 | 1 831,0 | 0,263 | 0,61 |
| 2 | Màu lá mầm | 8 023 | 6 017,25 | 2 005,75 | 0,015 | 0,90 |
| 3 | Màu vỏ hạt/hoa | 929 | 696,75 | 232,25 | 0,391 | 0,53 |
| 4 | Hình dạng quả | 1 181 | 885,75 | 295,25 | 0,064 | 0,80 |
| 5 | Màu quả non | 580 | 435,0 | 145,0 | 0,451 | 0,50 |
| 6 | Vị trí hoa | 858 | 643,5 | 214,5 | 0,350 | 0,55 |
| 7 | Chiều dài thân | 1 064 | 798,0 | 266,0 | 0,607 | 0,44 |
| | **Tổng χ²** (df = 7) | | | | **2,139** | $P(\chi^2_7 \le 2{,}139) \approx 0{,}048$ |

Không thí nghiệm nào bác bỏ 3 : 1. Dòng tổng cuối bảng mới là chỗ đáng hỏi lại, và mục 5 sẽ quay về nó.

Đoạn code dưới đây tái lập Bảng 3 và phép lai hai tính trạng bằng Python (`scipy`):

```python
from scipy import stats

# Số đếm F2 của Mendel (trội, lặn), theo Abbott & Fairbanks (2016)
f2 = {
    "Hình dạng hạt": (5474, 1850), "Màu lá mầm": (6022, 2001),
    "Màu vỏ hạt/hoa": (705, 224), "Hình dạng quả": (882, 299),
    "Màu quả non": (428, 152), "Vị trí hoa": (651, 207),
    "Chiều dài thân": (787, 277),
}
tong = 0
for ten, (troi, lan) in f2.items():
    n = troi + lan
    kq = stats.chisquare([troi, lan], f_exp=[0.75 * n, 0.25 * n])
    tong += kq.statistic
    print(f"{ten:15s} N={n:5d}  chi2={kq.statistic:.3f}  p={kq.pvalue:.3f}")

# Tổng 7 giá trị chi2 độc lập ~ chi2 với 7 bậc tự do
print(f"Tổng chi2 = {tong:.3f}; P(chi2_7 <= tổng) = {stats.chi2.cdf(tong, 7):.3f}")

# Phép lai hai tính trạng: tròn-vàng, nhăn-vàng, tròn-xanh, nhăn-xanh
kq2 = stats.chisquare([315, 101, 108, 32], f_exp=[556 * k / 16 for k in (9, 3, 3, 1)])
print(f"9:3:3:1  chi2={kq2.statistic:.2f}  p={kq2.pvalue:.2f}")
```

Trong R, một dòng là đủ cho mỗi thí nghiệm:

```r
# Thí nghiệm hình dạng hạt: 5474 tròn, 1850 nhăn; H0 là 3 : 1
chisq.test(c(5474, 1850), p = c(3, 1) / 4)
# Phép thử con cháu, thí nghiệm 1: 193 đồng nhất, 372 phân li; H0 là 1 : 2
chisq.test(c(193, 372), p = c(1, 2) / 3)
```

R trả về X-squared = 0,26288, df = 1, p-value = 0,6081 cho dòng đầu và X-squared = 0,17345, p-value = 0,6771 cho dòng thứ hai.

<div class="callout callout-warning">
<p class="callout-title">Ba lỗi hay gặp khi làm χ² cho bài tập di truyền</p>

1. **Đưa phần trăm hoặc tỉ lệ vào công thức thay cho số đếm.** χ² phụ thuộc vào cỡ mẫu: 75 % : 25 % trên 40 cây và trên 4 000 cây cho kết luận rất khác nhau. Luôn tính $E$ bằng số cá thể.
2. **Đếm sai bậc tự do.** Số bậc tự do là số lớp kiểu hình trừ 1 khi tỉ lệ lý thuyết cho trước: 1 cho 3 : 1, 2 cho 1 : 2 : 1, 3 cho 9 : 3 : 3 : 1. Nếu phải ước lượng thêm tham số từ dữ liệu (ví dụ tần số alen), trừ thêm một bậc cho mỗi tham số.
3. **Viết "χ² chứng minh tỉ lệ 3 : 1".** Cách viết đúng là "số liệu không mâu thuẫn với tỉ lệ 3 : 1 ở mức ý nghĩa 0,05".

</div>

### 4.4. Phép lai hai tính trạng và kiểm tra độc lập

Khi lai cây hạt tròn, vàng với cây hạt nhăn, xanh, Mendel thu ở F2 315 tròn vàng, 101 nhăn vàng, 108 tròn xanh và 32 nhăn xanh, tổng 556 hạt (Abbott & Fairbanks, 2016). Kỳ vọng theo 9 : 3 : 3 : 1 là 312,75 : 104,25 : 104,25 : 34,75. χ² = 0,47 với 3 bậc tự do, $p \approx 0{,}93$.

Lưu ý thứ tự hai lớp giữa: theo bài báo gốc, 101 là hạt nhăn vàng và 108 là hạt tròn xanh. Hai con số này dễ bị đảo khi chép lại; χ² không đổi vì hai lớp có cùng kỳ vọng, nhưng phép kiểm định độc lập ở đoạn dưới thì cần đúng vị trí từng số.

Phân li độc lập có thể kiểm tra trực tiếp hơn bằng bảng 2 × 2 (hình dạng × màu sắc): tròn 423 hạt (315 vàng, 108 xanh), nhăn 133 hạt (101 vàng, 32 xanh). Nếu hai tính trạng độc lập, tỉ lệ vàng trong nhóm tròn phải bằng tỉ lệ vàng trong nhóm nhăn: 315/423 = 0,745 so với 101/133 = 0,759. Kiểm định χ² độc lập cho χ² = 0,116, $p \approx 0{,}73$. Riêng từng tính trạng: hình dạng 423 : 133 (χ² = 0,345 so với 3 : 1), màu 416 : 140 (χ² = 0,010). Đây chính là quy tắc nhân xác suất: tỉ lệ một kiểu hình kép bằng tích tỉ lệ của từng tính trạng, $\tfrac{3}{4}\times\tfrac{3}{4} = \tfrac{9}{16}$ (→ [Probability](/blog/probability-biology/)).

### 4.5. Phép thử F3 và các điều kiện của χ²

Với phép thử con cháu ở thí nghiệm 1, $H_0$ là tỉ lệ thuần : phân li bằng 1 : 2. Số liệu 193 : 372 cho χ² = 0,173 ($p \approx 0{,}68$); thí nghiệm 2 (166 : 353) cho χ² = 0,425 ($p \approx 0{,}52$).

χ² là kiểm định gần đúng, dựa trên xấp xỉ phân phối chuẩn của số đếm. Hai điều kiện cần kiểm tra:

1. **Tần số kỳ vọng đủ lớn.** Quy tắc kinh nghiệm phổ biến là mọi $E_i$ nên từ khoảng 5 trở lên; các khuyến nghị dạng này thường được truy về Cochran (1954). Ở số liệu Mendel, $E$ nhỏ nhất là 34,75, rất an toàn.
2. **Quan sát độc lập.** Mỗi hạt phải là một lần "rút thăm" độc lập. Với hạt trên cùng một quả hay cùng một cây, giả định này có thể không hoàn toàn đúng, và đây là một giới hạn khi áp χ² lên số đếm hạt.

![Trên: phân phối χ² với 1 bậc tự do và bảy giá trị quan sát (vị trí dọc chỉ để dễ đọc nhãn), đường đứt là ngưỡng 3,84](/vault-assets/bv-09-quy-luat-mendel-1-faefb65f.webp)
*Hình 1. Trên: phân phối χ² với 1 bậc tự do và bảy giá trị quan sát (vị trí dọc chỉ để dễ đọc nhãn), đường đứt là ngưỡng 3,84. Dưới: phân phối χ² với 7 bậc tự do; vùng tô là xác suất có tổng nhỏ hơn hoặc bằng 2,14. Tính từ số liệu Abbott & Fairbanks (2016).*

## 5. "Số liệu quá đẹp?": Fisher 1936 và các phản biện

### 5.1. Lập luận thứ nhất: tổng χ² quá nhỏ

Nếu các thí nghiệm độc lập và $H_0$ đúng, mỗi giá trị χ² 1 bậc tự do có kỳ vọng bằng 1. Bảy giá trị cộng lại phải dao động quanh 7. Tổng thực tế là 2,139. Xác suất để bảy thí nghiệm ngẫu nhiên cho tổng nhỏ như vậy hoặc nhỏ hơn là $P(\chi^2_7 \le 2{,}139) \approx 0{,}048$.

Nói cách khác, nếu lặp lại cả bảy thí nghiệm nhiều lần, chỉ khoảng 1 trên 20 lần cho số liệu khớp 3 : 1 tốt như Mendel báo cáo. Phép cộng ở Bảng 3 là tính toán của bài này, chỉ trên bảy thí nghiệm F2. Fisher (1936) xem xét các chuỗi thí nghiệm của Mendel và cũng đi tới kết luận rằng số liệu khớp với kỳ vọng quá mức (Hartl & Fairbanks, 2007).

### 5.2. Lập luận thứ hai: phép thử 10 hạt

Lập luận này tinh tế hơn. Ở thí nghiệm 3–7 của phép thử F3, mỗi cây F2 trội được đánh giá qua 10 hạt (hay 10 cây con). Một cây dị hợp *Aa* có thể tình cờ cho cả 10 cây con mang kiểu hình trội, khi đó nó bị xếp nhầm là thuần chủng. Xác suất đó là

$$0{,}75^{10} \approx 0{,}056.$$

Vậy tỉ lệ cây được *nhận diện* là phân li không phải 2/3 mà là

$$\tfrac{2}{3}\left(1 - 0{,}75^{10}\right) \approx 0{,}6291,$$

và tỉ lệ kỳ vọng phân li : thuần là 0,6291 : 0,3709, tức khoảng 1,7 : 1 thay vì 2 : 1. Hartl và Fairbanks (2007) xác nhận đây là kỳ vọng của Fisher cho phép thử 10 hạt: 0,6291 : 0,3709 (phân li : thuần), hay 1,7 : 1.

Số liệu thực tế của thí nghiệm 3–7 cộng lại là 166 thuần : 334 phân li trên 500 cây. So với 1 : 2, χ² = 0,004 ($p \approx 0{,}95$), khớp gần như hoàn hảo. So với kỳ vọng đã hiệu chỉnh (0,3709 : 0,6291), χ² = 3,24 ($p \approx 0{,}07$). Ở đây số liệu khớp với tỉ lệ "lý tưởng" tốt hơn là khớp với tỉ lệ mà chính thiết kế thí nghiệm sẽ tạo ra.

Con số 3,24 tính trên 500 cây của thí nghiệm 3–7 (Hình 2). Fisher và Hartl & Fairbanks dùng 600 cây, tính cả một lần làm lại thí nghiệm, nên ra 399 phân li : 201 thuần và χ² = 3,31. Kết luận "khớp quá tốt" ở đây còn phụ thuộc vào một giả định: mỗi cây thật sự chỉ được kiểm bằng 10 cây con. Mục 5.3 bàn đúng điểm này.

![Số cây phân li trên 100 cây ở thí nghiệm 3–7 của phép thử con cháu (Abbott & Fairbanks, 2016), so với kỳ vọng 2 : 1 (66,7) và kỳ vọng đã hiệu chỉnh cho phép…](/vault-assets/bv-09-quy-luat-mendel-3-86c7bcf3.webp)
*Hình 2. Số cây phân li trên 100 cây ở thí nghiệm 3–7 của phép thử con cháu (Abbott & Fairbanks, 2016), so với kỳ vọng 2 : 1 (66,7) và kỳ vọng đã hiệu chỉnh cho phép thử 10 hạt (62,9).*

### 5.3. Các phản biện

Tranh luận về độ khớp có từ rất sớm. Năm 1902, Weldon đăng trên *Biometrika* một bài phân tích các quy luật của Mendel trên đậu Hà Lan (Weldon, 1902). Sau Fisher, Edwards (1986) đặt lại câu hỏi "kết quả của Mendel có thật sự quá khớp không?".

Hartl và Fairbanks (2007) trước hết trình bày lại các phép kiểm định ủng hộ nghi vấn của Fisher. Với phép thử con cháu trong dữ liệu ba tính trạng, Mendel báo cáo 321 cây phân li : 152 cây thuần, trong khi kỳ vọng đã hiệu chỉnh cho 10 hạt là 297,6 : 175,4; χ² = 4,97 ($p = 0{,}026$). Với 600 cây của các thí nghiệm một tính trạng, 399 : 201 so với kỳ vọng 377,5 : 222,5 cho χ² = 3,31 ($p = 0{,}069$). Cả hai lần, số liệu lệch khỏi kỳ vọng hiệu chỉnh theo đúng hướng của tỉ lệ 2 : 1.

Rồi họ đưa ra phản biện chính. Theo họ, ở thí nghiệm 3 (màu vỏ hạt và hoa) và thí nghiệm 7 (chiều dài thân), tính trạng nhận ra được ngay ở cây con, nên nhiều khả năng Mendel đã đánh giá hơn 10 cây con trên mỗi cây. Nếu vậy, kỳ vọng 0,6291 không áp cho hai thí nghiệm này. Bỏ chúng ra, bốn lần thử còn lại cho 263 phân li : 137 thuần so với kỳ vọng hiệu chỉnh 251,6 : 148,4, và $P = 0{,}24$, không còn gì bất thường. Kết luận chung của họ là Fisher đã thiếu thận trọng khi cáo buộc làm giả có chủ đích, và không có cơ sở thực tế nào cho cáo buộc làm giả số liệu.

Franklin et al. (2008) tập hợp các bài viết chính của cuộc tranh luận trong một cuốn sách có tên *Ending the Mendel–Fisher controversy*. Pires và Branco (2010) đề xuất một mô hình thống kê để giải thích tranh luận. Radick (2015) đề nghị nhìn vượt ra ngoài khuôn khổ "Mendel–Fisher" để hiểu bối cảnh lịch sử của công trình.

Bài này không phán xét Mendel có chọn lọc số liệu hay không. Những gì tính được đã trình bày ở trên; phần còn lại thuộc về sử học khoa học.

### 5.4. Bài học phương pháp

χ² nhỏ bất thường cũng là một tín hiệu, giống như χ² lớn. Nó có thể chỉ ra một thiết kế đếm chưa được tính đến (phép thử 10 hạt), cách xếp loại cá thể ở ranh giới, hay việc chỉ báo cáo các thí nghiệm "đẹp". Một thí nghiệm khớp tốt không có gì lạ; nhiều thí nghiệm cùng khớp tốt thì đáng cộng χ² lại để xem.

Mô hình kỳ vọng cũng phải phản ánh đúng cách thu thập dữ liệu. 1 : 2 là tỉ lệ kiểu gen, còn tỉ lệ *quan sát* được phụ thuộc vào cách phân loại. Như mục 5.3 cho thấy, chỉ cần biết thêm mỗi cây được kiểm bằng bao nhiêu cây con là kết luận đã đổi.

## 6. Xét lại các điều kiện nghiệm đúng: điều kiện của quy luật hay của tỉ lệ?

Các điều kiện nghiệm đúng thường được liệt kê chung: P thuần chủng, trội hoàn toàn, số lượng cá thể lớn, giao tử và hợp tử có sức sống như nhau. Thật ra chúng thuộc hai loại khác nhau. Bảng 4 tách chúng.

**Bảng 4.** Điều kiện, nó ảnh hưởng tới quy luật hay tới tỉ lệ, và ví dụ vi phạm

| Điều kiện | Ảnh hưởng tới | Khi vi phạm | Kết quả khi vi phạm (ví dụ) |
|---|---|---|---|
| P thuần chủng | F1 đồng nhất, tỉ lệ F2 dễ dự đoán | P dị hợp | Aa × aa cho 1 : 1 (phân li vẫn đúng) |
| Trội hoàn toàn | tỉ lệ kiểu hình | trội không hoàn toàn | 1 : 2 : 1 |
| Sức sống ngang nhau | tỉ lệ kiểu hình | alen gây chết ở thể đồng hợp | 2 : 1 |
| Penetrance 100% | tỉ lệ kiểu hình | một phần cá thể không biểu hiện | lệch khỏi 3 : 1 |
| Cỡ mẫu lớn | khả năng phát hiện tỉ lệ | N nhỏ | khó phân biệt 3 : 1 với 2 : 1 |
| Gene trên các cặp NST khác nhau | quy luật phân li độc lập | gene liên kết | lệch khỏi 9 : 3 : 3 : 1 |

### 6.1. P thuần chủng

P thuần chủng cần để F1 đồng nhất và để F2 có tỉ lệ đơn giản. Nó không cần cho việc alen phân li 1 : 1. Phép lai *Aa* × *aa* cho đời con 1 *Aa* : 1 *aa*, chính là bằng chứng phân li ở cá thể dị hợp.

### 6.2. Trội hoàn toàn và trội không hoàn toàn

Trội hoàn toàn chỉ quyết định tỉ lệ kiểu hình 3 : 1. Ở trội không hoàn toàn (incomplete dominance), thể dị hợp có kiểu hình trung gian; ví dụ kinh điển là hoa đỏ × hoa trắng cho F1 hoa hồng và F2 1 đỏ : 2 hồng : 1 trắng (IGNOU, n.d.). Trường hợp này không phải ngoại lệ của quy luật phân li mà là **bằng chứng trực tiếp nhất** cho nó: ta nhìn thấy tỉ lệ kiểu gen 1 : 2 : 1 ngay ở kiểu hình mà không cần phép thử F3.

### 6.3. Alen gây chết

Chuột lông vàng mang alen *A^y* là ví dụ kinh điển. Thể đồng hợp *A^y/A^y* chết ở giai đoạn phôi (Michaud et al., 1993), nên phép lai hai chuột vàng dị hợp cho 2 vàng : 1 không vàng thay vì 3 : 1 (IGNOU, n.d.). Phân li vẫn đúng hoàn toàn; chỉ là một lớp kiểu gen không sống sót để được đếm.

### 6.4. Penetrance và expressivity

Độ thấm (penetrance) là tỉ lệ phần trăm số cá thể mang một kiểu gen biểu hiện kiểu hình tương ứng; độ biểu hiện (expressivity) là mức độ biểu hiện ở những cá thể đó (IGNOU, n.d.; Zlotogora, 2003). Nếu penetrance dưới 100%, một số cá thể *AA* hoặc *Aa* trông như *aa*, và tỉ lệ kiểu hình lệch khỏi 3 : 1 dù alen vẫn phân li đúng.

### 6.5. Cỡ mẫu lớn: lượng hoá bằng power

"Số lượng cá thể lớn" có thể định lượng bằng **power**, xác suất kiểm định bác bỏ $H_0$ khi $H_0$ sai. Với χ² 1 bậc tự do, $\alpha = 0{,}05$, $H_0$ là 3 : 1 và tỉ lệ thật là 2 : 1, power xấp xỉ 0,14 khi N = 20, 0,49 khi N = 100, 0,78 khi N = 200 và 0,99 khi N = 500 (tính bằng phân phối χ² không trung tâm, kiểm lại bằng mô phỏng 20 000 lần cho N = 100: 0,486). Để phân biệt 7 : 3 với 3 : 1 cần N khoảng 1 000 mới đạt power ≈ 0,96.

Các thí nghiệm F2 của Mendel có N từ 580 đến 8 023, đủ để loại trừ các tỉ lệ khác xa như 2 : 1.

![Power của kiểm định χ² (1 df, α = 0,05, H0 là 3 : 1) theo cỡ mẫu khi tỉ lệ thật là 2 : 1, 7 : 3 hoặc 2,7 : 1](/vault-assets/bv-09-quy-luat-mendel-2-990ac98e.webp)
*Hình 3. Power của kiểm định χ² (1 df, α = 0,05, H0 là 3 : 1) theo cỡ mẫu khi tỉ lệ thật là 2 : 1, 7 : 3 hoặc 2,7 : 1. Vùng xám là khoảng cỡ mẫu của bảy thí nghiệm F2. Tính bằng phân phối χ² không trung tâm.*

### 6.6. Lai phân tích

Lai phân tích (test cross) là lai cá thể mang tính trạng trội cần xác định kiểu gen với cá thể đồng hợp lặn. Đời con gọi là Fa. Nếu Fa đồng tính (toàn trội), cá thể đem lai là đồng hợp *AA*; nếu Fa phân tính 1 trội : 1 lặn, cá thể đó là dị hợp *Aa*.

"Đồng tính" hay "phân tính" là nói về **Fa**, không phải về P hay F1. Lai phân tích cũng mắc cùng nhược điểm với phép thử 10 hạt: có ít cá thể Fa thì một cây *Aa* vẫn có thể cho toàn con trội. Xác suất để $k$ con của phép lai *Aa* × *aa* đều mang kiểu hình trội là $0{,}5^k$: khoảng 0,031 với 5 con và khoảng 0,001 với 10 con. Muốn kết luận "đồng hợp" với sai số dưới 1 %, cần ít nhất 7 con Fa ($0{,}5^7 \approx 0{,}008$).

### 6.7. Điều kiện riêng của phân li độc lập

Phân li độc lập cần thêm một điều kiện: các gene nằm trên các cặp NST tương đồng khác nhau (hoặc rất xa nhau trên cùng NST). Gene liên kết sẽ cho tỉ lệ lệch khỏi 9 : 3 : 3 : 1; chủ đề này dành cho [Liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/).

## 7. Kiểm tra các công thức tổ hợp bằng liệt kê

Các công thức tổ hợp trong bài tập di truyền đều có thể kiểm bằng cách liệt kê hết các trường hợp. Các kết quả dưới đây đã chạy bằng Python.

### 7.1. Một locus, n alen

Với n alen trên NST thường, số kiểu gen là $n(n+1)/2$, trong đó $n$ đồng hợp và $C_n^2$ dị hợp. Liệt kê cho n = 1 đến 6 cho đúng.

### 7.2. n cặp gen dị hợp tự thụ

Cơ thể dị hợp n cặp gen, phân li độc lập, trội hoàn toàn, tự thụ: số loại giao tử $2^n$, số tổ hợp $4^n$, số kiểu gen $3^n$, số kiểu hình $2^n$. Lớp kiểu hình trội cả n tính trạng chiếm $(3/4)^n$: 9/16, 27/64, 81/256. Đúng với n = 1 đến 4.

### 7.3. n cặp gen, m cặp đồng hợp

Số kiểu gen có đúng m cặp đồng hợp là $C_n^m \cdot 2^m$. Đúng với n = 1 đến 5.

### 7.4. Lai ngẫu nhiên các cây trội F2

Cho các cây hoa tím F2 (1 *AA* : 2 *Aa*) giao phấn ngẫu nhiên: giao tử 2 *A* : 1 *a*, đời con 4 *AA* : 4 *Aa* : 1 *aa*, tức 8 tím : 1 trắng. Đây là bước đầu của di truyền học quần thể (Hardy, 1908) (→ [Di truyền học quần thể](/blog/di-truyen-hoc-quan-the/)).

### 7.5. Thể đa bội

Thể tứ bội *AAaa* tạo giao tử lưỡng bội 1 *AA* : 4 *Aa* : 1 *aa*; thể lục bội *AAAAaa* tạo giao tử tam bội 4 *AAA* : 12 *AAa* : 4 *Aaa* (= 1 : 3 : 1). Giả định: giao tử nhận ngẫu nhiên một nửa số NST, không có double reduction (→ [Đột biến NST](/blog/dot-bien-nhiem-sac-the/)).

Cách tính tay cho thể tứ bội: đánh số bốn NST là *A₁*, *A₂*, *a₁*, *a₂*, chọn 2 trong 4 được $C_4^2 = 6$ cách. Chỉ một cách cho *AA* (*A₁A₂*), một cách cho *aa* (*a₁a₂*), bốn cách còn lại cho *Aa*. Với thể lục bội, chọn 3 trong 6 được $C_6^3 = 20$ cách: *AAA* có $C_4^3 = 4$ cách, *Aaa* có $C_4^1 \cdot C_2^2 = 4$ cách, *AAa* có $C_4^2 \cdot C_2^1 = 12$ cách.

### 7.6. Giả định đằng sau các công thức

Các công thức trên dùng chung những giả định của mục 6, cộng thêm giả định không có đột biến mới. Bỏ một giả định là công thức đổi: với trội không hoàn toàn, n cặp dị hợp tự thụ cho $3^n$ kiểu hình chứ không phải $2^n$. Vì vậy, gặp một đề bài di truyền, bạn nên kiểm tra các giả định trước rồi mới chọn công thức.

```python
import itertools, math
from collections import Counter

# n alen, 1 locus: số kiểu gen = n(n+1)/2
for n in range(1, 7):
    alen = range(n)
    kieu_gen = {tuple(sorted(p)) for p in itertools.product(alen, repeat=2)}
    assert len(kieu_gen) == n * (n + 1) // 2

# n cặp dị hợp tự thụ: 2^n giao tử, 4^n tổ hợp, 3^n kiểu gen, 2^n kiểu hình
for n in range(1, 5):
    giao_tu = list(itertools.product(*[("A", "a")] * n))
    hop_tu = list(itertools.product(giao_tu, giao_tu))
    kg = {tuple("".join(sorted(x + y)) for x, y in zip(g1, g2)) for g1, g2 in hop_tu}
    kh = Counter(tuple("A" in x + y for x, y in zip(g1, g2)) for g1, g2 in hop_tu)
    assert (len(giao_tu), len(hop_tu), len(kg), len(kh)) == (2**n, 4**n, 3**n, 2**n)
    assert math.isclose(kh[(True,) * n] / len(hop_tu), 0.75**n)

# Thể tứ bội AAaa và lục bội AAAAaa: chọn ngẫu nhiên một nửa số NST
for nst, k in [("AAaa", 2), ("AAAAaa", 3)]:
    print(nst, Counter("".join(sorted(c)) for c in itertools.combinations(nst, k)))
```

## 8. Kết luận và bản đồ series

Sau hơn 160 năm, phần cốt lõi của Mendel vẫn đứng vững, giờ có thêm cơ sở tế bào, phân tử và thống kê. Hai alen phân li 1 : 1 vào giao tử. Các gene nằm trên các cặp NST khác nhau phân li độc lập. Và phương pháp của ông vẫn dùng được: đếm hàng nghìn cá thể, đặt giả thuyết bằng xác suất, rồi kiểm tra bằng thế hệ tiếp theo. Bảy "nhân tố" của ông nay đều có địa chỉ DNA, từ đoạn chèn 0,8 kb trong gene SBEI đến đoạn mất 100 kb phía trước gene *ChlG* (Bhattacharyya et al., 1990; Feng et al., 2025).

Nếu chỉ giữ lại một ý, hãy giữ ý này: 3 : 1 là một hệ quả, không phải quy luật. Các tỉ lệ 1 : 2 : 1, 2 : 1 hay 1 : 1 đều đến từ cùng một sự phân li, chỉ khác ở quan hệ trội lặn, sức sống và cách đếm.

Câu "một gene quy định một tính trạng" vì vậy là điểm xuất phát chứ không phải quy luật chung. Các bài tiếp theo của series lần lượt nới từng giả định: nhiều gene cùng quy định một tính trạng ([Tương tác gen](/blog/tuong-tac-gen/)), gene nằm trên NST giới tính ([Di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/)), gene nằm gần nhau trên cùng một NST ([Liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/)) và gene nằm ngoài nhân hoặc chịu ảnh hưởng của môi trường ([Di truyền ngoài nhân, môi trường và biến dị](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

```mermaid
flowchart TB
    M["Quy luật Mendel<br/>phân li và phân li độc lập"] --> T["Tương tác gen<br/>nhiều gene → một tính trạng"]
    M --> G["Di truyền liên kết với giới tính<br/>gene trên NST X, Y"]
    M ---> L["Liên kết gen và hoán vị gen<br/>gene trên cùng NST"]
    M ---> N["Di truyền ngoài nhân<br/>và ảnh hưởng của môi trường"]
```

Muốn tự luyện, bạn có thể lấy số đếm của bất kỳ phép lai nào trong sách bài tập, chạy lại đoạn code ở mục 4 với tỉ lệ lý thuyết tương ứng, rồi viết kết luận theo mẫu "không mâu thuẫn với… ở mức ý nghĩa 0,05".

## Câu hỏi thường gặp

**Quy luật phân li và tỉ lệ 3 : 1 khác nhau thế nào?** Quy luật phân li nói về giao tử: mỗi giao tử nhận một trong hai alen với xác suất 1/2. Tỉ lệ 3 : 1 nói về kiểu hình ở F2, và chỉ xuất hiện khi có thêm trội hoàn toàn, sức sống ngang nhau và penetrance đầy đủ.

**Fisher có nói Mendel gian lận không?** Fisher (1936) cho rằng số liệu khớp với kỳ vọng quá mức. Hartl và Fairbanks (2007) kết luận không có cơ sở thực tế cho cáo buộc làm giả số liệu. Các phân tích về sau xem tranh luận này chủ yếu như bài học về thiết kế thí nghiệm và cách đọc thống kê.

**Vì sao Mendel không phát hiện liên kết gen?** Bài báo 1866 không bàn tới vấn đề này. Về mặt lý thuyết, liên kết chỉ lộ ra khi hai gene nằm gần nhau trên cùng NST; với các cặp tính trạng mà phép lai cho tỉ lệ khớp 9 : 3 : 3 : 1, như hình dạng hạt và màu lá mầm ở mục 4.4, không có dấu hiệu liên kết.

**Có cần học thuộc các công thức $2^n$, $3^n$, $4^n$ không?** Không cần. Mỗi công thức là tích các kết quả của từng locus, nhờ phân li độc lập; khi một giả định bị vi phạm, liệt kê lại an toàn hơn.

## Tài liệu tham khảo

Abbott, S., & Fairbanks, D. J. (2016). Experiments on plant hybrids by Gregor Mendel. *Genetics, 204*(2), 407–422. https://doi.org/10.1534/genetics.116.195198

Armstead, I., Donnison, I., Aubry, S., Harper, J., Hörtensteiner, S., James, C., et al. (2007). Cross-species identification of Mendel's *I* locus. *Science, 315*(5808), 73. https://doi.org/10.1126/science.1132912

Bhattacharyya, M. K., Smith, A. M., Ellis, T. H. N., Hedley, C., & Martin, C. (1990). The wrinkled-seed character of pea described by Mendel is caused by a transposon-like insertion in a gene encoding starch-branching enzyme. *Cell, 60*(1), 115–122. https://doi.org/10.1016/0092-8674(90)90721-p

Boveri, T. (1904). *Ergebnisse über die Konstitution der chromatischen Substanz des Zellkerns*. G. Fischer. https://doi.org/10.5962/bhl.title.28064

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (Bài 8: Quy luật Menđen: quy luật phân li; Bài 9: Quy luật Menđen: quy luật phân li độc lập). NXB Giáo dục Việt Nam.

Cochran, W. G. (1954). Some methods for strengthening the common χ² tests. *Biometrics, 10*(4), 417. https://doi.org/10.2307/3001616

Crow, E. W., & Crow, J. F. (2002). 100 years ago: Walter Sutton and the chromosome theory of heredity. *Genetics, 160*(1), 1–4. https://doi.org/10.1093/genetics/160.1.1

Edwards, A. W. F. (1986). Are Mendel's results really too close? *Biological Reviews, 61*(4), 295–312. https://doi.org/10.1111/j.1469-185X.1986.tb00656.x

Ellis, T. H. N., Hofer, J. M. I., Timmerman-Vaughan, G. M., Coyne, C. J., & Hellens, R. P. (2011). Mendel, 150 years on. *Trends in Plant Science, 16*(11), 590–596. https://doi.org/10.1016/j.tplants.2011.06.006

Feng, C., Chen, B., Hofer, J., Shi, Y., Jiang, M., Song, B., et al. (2025). Genomic and genetic insights into Mendel's pea genes. *Nature, 642*(8069), 980–989. https://doi.org/10.1038/s41586-025-08891-6

Fisher, R. A. (1936). Has Mendel's work been rediscovered? *Annals of Science, 1*(2), 115–137. https://doi.org/10.1080/00033793600200111

Franklin, A., Edwards, A. W. F., Fairbanks, D. J., Hartl, D. L., & Seidenfeld, T. (2008). *Ending the Mendel–Fisher controversy*. University of Pittsburgh Press. https://doi.org/10.2307/j.ctv10tq47g

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hartl, D. L., & Fairbanks, D. J. (2007). Mud sticks: On the alleged falsification of Mendel's data. *Genetics, 175*(3), 975–979. https://doi.org/10.1093/genetics/175.3.975

Hellens, R. P., Moreau, C., Lin-Wang, K., Schwinn, K. E., Thomson, S. J., Fiers, M. W. E. J., et al. (2010). Identification of Mendel's white flower character. *PLoS ONE, 5*(10), e13230. https://doi.org/10.1371/journal.pone.0013230

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 1: Mendelism* (Unit 2: Applications of Mendel's principles and chromosomal basis of inheritance; Unit 3: Extensions of Mendelism). IGNOU.

Jayakodi, M., Purushotham, P., & Stein, N. (2025). Unraveling Mendel's final mysteries: A genomic retelling of pea genetics. *Cell, 188*(12), 3099–3101. https://doi.org/10.1016/j.cell.2025.04.029

Lester, D. R., Ross, J. J., Davies, P. J., & Reid, J. B. (1997). Mendel's stem length gene (*Le*) encodes a gibberellin 3β-hydroxylase. *The Plant Cell, 9*(8), 1435–1443. https://doi.org/10.1105/tpc.9.8.1435

Martins, L. A.-C. P. (1999). Did Sutton and Boveri propose the so-called Sutton-Boveri chromosome hypothesis? *Genetics and Molecular Biology, 22*(2), 261–272. https://doi.org/10.1590/S1415-47571999000200022

Michaud, E. J., Bultman, S. J., Stubbs, L. J., & Woychik, R. P. (1993). The embryonic lethality of homozygous lethal yellow mice (*A^y/A^y*) is associated with the disruption of a novel RNA-binding protein. *Genes & Development, 7*(7a), 1203–1213. https://doi.org/10.1101/gad.7.7a.1203

Pearson, K. (1900). On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 50*(302), 157–175. https://doi.org/10.1080/14786440009463897

Pires, A. M., & Branco, J. A. (2010). A statistical model to explain the Mendel–Fisher controversy. *Statistical Science, 25*(4), 545–565. https://doi.org/10.1214/10-STS342

Radick, G. (2015). Beyond the "Mendel-Fisher controversy". *Science, 350*(6257), 159–160. https://doi.org/10.1126/science.aab3846

Sutton, W. S. (1903). The chromosomes in heredity. *The Biological Bulletin, 4*(5), 231–250. https://doi.org/10.2307/1535741

Weldon, W. F. R. (1902). Mendel's laws of alternative inheritance in peas. *Biometrika, 1*(2), 228–233. https://doi.org/10.1093/biomet/1.2.228

Zlotogora, J. (2003). Penetrance and expressivity in the molecular age. *Genetics in Medicine, 5*(5), 347–352. https://doi.org/10.1097/01.GIM.0000086478.87623.69
