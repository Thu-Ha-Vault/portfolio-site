---
title: 'Ô tiêu chuẩn và chỉ số đa dạng ở rừng ngập mặn Phù Long: cách tính và giới hạn'
type: article
tags:
  - article
  - biology
  - ecology
  - biodiversity-index
  - mangrove
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biological Field Study
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Cơ sở sinh thái học -
  Rừng ngập mặn Phù Long.md
url: /blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 6
translationUrl: /en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/
translationTitle: >-
  Quadrats and Diversity Indices in the Phu Long Mangrove: Calculations and
  Limits
description: >-
  Cách đặt ô tiêu chuẩn và tính mật độ, hệ số liên kết V, chỉ số Margalef,
  Shannon–Wiener, Sørensen ở rừng ngập mặn, kèm code Python và giới hạn.
isIndex: false
---
Ô tiêu chuẩn (quadrat) và năm chỉ số (mật độ, hệ số liên kết V, Margalef, Shannon–Wiener, Sørensen) là bộ công cụ cơ bản để mô tả quần xã thực vật ở rừng ngập mặn Phù Long (Cát Hải, Hải Phòng). Bài hướng dẫn tính từng chỉ số bằng tay và bằng Python, trên dữ liệu minh hoạ dùng tên các loài đã ghi nhận ở Phù Long. Hai chỗ hay tính sai nhất: Margalef dùng ln N và không bị chặn ở 1 (10 loài, 100 cá thể cho 1,95), còn V ≈ 0,41 trên 10 ô vẫn chưa có ý nghĩa thống kê. Bài dành cho sinh viên sinh học, môi trường sắp đi thực tập và người mới điều tra thực vật theo ô.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Chọn kích thước ô theo **sai số tuyệt đối** khi biết số cá thể thật, theo tích **phương sai × chi phí** khi không biết.
- V là hệ số φ của bảng 2×2; luôn kiểm định ($\chi^2 = nV^2$ hoặc Fisher) trước khi nói "liên kết".
- Margalef: $(S-1)/\ln N$, không bị chặn ở 1, thay đổi theo N.
- Shannon: ghi nat hay bit, báo cáo kèm $e^H$ và độ đều J.
- Sørensen nhạy với loài hiếm bị bỏ sót.

</div>

<div class="callout callout-warning">
<p class="callout-title">Dữ liệu minh hoạ</p>

Các bảng đếm cá thể là số minh hoạ, không phải số đếm thực địa. Số liệu thật chỉ gồm hai số đo môi trường ngày 01/07/2023 (mục 8) và số liệu đã công bố.

</div>

## 1. Ô tiêu chuẩn và năm chỉ số: mỗi chỉ số trả lời câu hỏi gì

Ô tiêu chuẩn là một khung có diện tích xác định đặt trên nền đất. Trong khung, người điều tra đếm hoặc đo mọi cá thể của đối tượng nghiên cứu, rồi nhân số đếm của nhiều ô lên để ước lượng cho cả khu vực.

Một bảng đếm trả lời được năm câu hỏi, mỗi câu một chỉ số (Bảng 1). Đừng dùng chỉ số này cho câu hỏi của chỉ số kia: Shannon cao chưa chắc nhiều loài, Sørensen cao chưa chắc mật độ giống nhau.

**Bảng 1.** Năm chỉ số dùng với dữ liệu ô tiêu chuẩn

| Chỉ số | Câu hỏi | Dữ liệu cần |
| --- | --- | --- |
| Mật độ | Bao nhiêu cá thể trên một đơn vị diện tích? | số đếm theo ô |
| V (φ) | Hai loài có hay gặp chung một ô? | có/vắng theo ô |
| Margalef | Bao nhiêu loài so với số cá thể? | S, N |
| Shannon–Wiener | Số loài và độ đều gộp lại | số đếm theo loài |
| Sørensen | Hai điểm giống nhau bao nhiêu về thành phần loài? | danh sách loài |

Hai bước đầu của quy trình dưới đây quyết định chất lượng mọi con số phía sau.

```mermaid
flowchart TB
  A[Chia khu vực theo dải từ mép nước vào bờ đê] --> B[Đặt ô thử ở ba kích thước]
  B --> C[Chọn kích thước ô]
  C --> D[Tính số ô cần lấy]
  D --> E[Đếm theo loài trong từng ô, lưu bảng thô]
  E --> F1[Mật độ và khoảng tin cậy]
  E --> F2[V và kiểm định]
  E --> F3[S, Margalef, Shannon, Sørensen]
```

## 2. Thiết kế lấy mẫu: kích thước ô, số ô và sai số

### 2.1. Ba kích thước ô và sai số tương đối

Thiết kế hay dùng khi thực tập: thử ba kích thước ô, mỗi kích thước năm ô, tính $\bar{x}$, ngoại suy ra tổng số cá thể $\hat{N}$ của khoảnh, rồi chọn kích thước có sai số nhỏ nhất. Sai số phải lấy trị tuyệt đối:

$$\text{Sai số tương đối} = \frac{|\hat{N} - N|}{N} \times 100\%$$

Nếu viết $(1 - \hat{N}/N) \times 100\%$, ước lượng vượt giá trị thật cho số âm, và "chọn số nhỏ nhất" sẽ chọn đúng kích thước ước lượng vượt nhiều nhất. Bảng 2 minh hoạ trên một khoảnh 50 × 20 m (1.000 m²) giả định có đúng 300 cây *Kandelia candel*.

**Bảng 2.** Ba kích thước ô × năm ô (dữ liệu minh hoạ; N thật = 300 cây)

| Ô | Số đếm 5 ô | $\bar{x}$ | $s$ | $C_v$ | $\hat{N}$ | Sai số tuyệt đối | $1-\hat{N}/N$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 × 2 m | 0, 3, 1, 0, 1 | 1,0 | 1,22 | 122 % | 250 | 16,7 % | +16,7 % |
| 5 × 5 m | 9, 6, 11, 5, 8 | 7,8 | 2,39 | 31 % | 312 | 4,0 % | −4,0 % |
| 10 × 10 m | 41, 22, 35, 30, 37 | 33,0 | 7,31 | 22 % | 330 | 10,0 % | −10,0 % |

$\hat{N} = \bar{x}/a \times 1.000$, ví dụ 7,8/25 × 1.000 = 312 cây. Theo trị tuyệt đối, ô 5 × 5 m tốt nhất. Theo dạng có dấu, ô 10 × 10 m "thắng" với −10 % dù lệch gấp hai lần rưỡi. Dữ liệu một bài thực hành đếm mọt cho thấy điều tương tự: 26 cốc chứa đúng 275 con, đếm 10 cốc ước được 317,2 con, sai số +15,3 %, còn dạng có dấu cho −15,3 % ([phương pháp lấy mẫu](/blog/phuong-phap-lay-mau/)).

### 2.2. Khi không biết số cá thể thật

Ngoài rừng hầu như không ai biết N thật, trừ khi đã đếm toàn bộ một khoảnh nhỏ làm chuẩn. Khi không có chuẩn, Wiegert (1962), theo trình bày của Krebs (1999), đề xuất chọn kích thước có tích (phương sai tương đối) × (chi phí tương đối) nhỏ nhất; mỗi đại lượng được chia cho giá trị nhỏ nhất trong nhóm. Phương sai phải quy về cùng đơn vị diện tích ($s^2/a^2$), vì với cùng quỹ thời gian, phương sai của mật độ trung bình tỉ lệ với $(s^2/a^2) \times$ (thời gian một ô).

**Bảng 3.** Tiêu chí Wiegert cho dữ liệu Bảng 2 (thời gian mỗi ô là minh hoạ)

| Ô | $s^2/a^2$ | Phương sai tương đối | Phút/ô | Chi phí tương đối | Tích |
| --- | --- | --- | --- | --- | --- |
| 2 × 2 m | 0,0938 | 17,5 | 4 | 1 | 17,5 |
| 5 × 5 m | 0,0091 | 1,7 | 10 | 2,5 | 4,3 |
| 10 × 10 m | 0,0054 | 1 | 35 | 8,75 | 8,75 |

Ô 5 × 5 m có tích nhỏ nhất. Ô nhỏ rẻ nhưng biến động mạnh, vì phần lớn ô trống hoặc chỉ có một cây ($C_v$ = 122 %). Ô lớn ổn định nhưng tốn công, nhất là giữa đám rễ chống. Theo tiêu đề bài báo, Wiegert xây dựng tiêu chí cho đồng cỏ (cỏ và cây thân thảo), nên ở rừng ngập mặn chỉ nên mượn phần nguyên lý và đo thời gian thật ở buổi thử.

### 2.3. Cần bao nhiêu ô

Năm ô là quy ước lớp học, chưa phải cỡ mẫu tính toán. Số ô cần để khoảng tin cậy 95 % rộng khoảng ± D (theo tỉ lệ của $\bar{x}$) xấp xỉ:

$$n = \frac{4s^2}{D^2\bar{x}^2}$$

Hệ số 4 là 1,96² làm tròn. Với D = 0,2, ô 2 × 2 m cần 150 ô, ô 5 × 5 m cần 10 ô, ô 10 × 10 m cần 5 ô. Nhân với thời gian mỗi ô được 600, 100 và 175 phút, trùng kết luận của Bảng 3. Khi n nhỏ, kiểm tra lại bằng phân phối t và luôn làm tròn lên.

### 2.4. Đặc thù rừng ngập mặn

Cây ngập mặn phân bố theo dải từ mép nước vào bờ đê, nên ô cần phân tầng theo dải hoặc đặt dọc tuyến vuông góc với bờ. Rễ chống của *Rhizophora* làm khó việc xác định "một cá thể": thân chính có thể nằm ngoài ô còn rễ nằm trong. Khi không đặt được ô, có thể dùng phương pháp điểm trung tâm góc phần tư (point-centred quarter method, PCQM), với cách xử lý tình huống mơ hồ của Dahdouh-Guebas và Koedam (2006). Đo cấu trúc, sinh khối hay carbon thì theo giao thức của CIFOR (Kauffman & Donato, 2012). Khảo sát Phù Long năm 2008 dùng ô 10 × 10 m (Nguyễn Thị Minh Huyền et al., 2013).

## 3. Mật độ và khoảng tin cậy

Mật độ là số cá thể trên một đơn vị diện tích: $\hat{D} = \bar{x}/a$, với $a$ là diện tích một ô. Ô 5 × 5 m ở Bảng 2 cho 7,8/25 = 0,312 cây/m², tức 3.120 cây/ha. Báo cáo kèm khoảng tin cậy 95 %: $\bar{x} \pm t_{0,975;\,n-1} \cdot s/\sqrt{n}$, với $s$ tính theo mẫu số n − 1. Với n = 5, t = 2,776, ta được 7,8 ± 2,96 cây/ô, tức 3.120 ± 1.186 cây/ha ([ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). Khoảng rộng gần ± 40 %, nên năm ô chỉ đủ mô tả sơ bộ.

Ba lỗi hay gặp: gộp cây con với cây trưởng thành, không ghi ngưỡng đường kính tính là "một cây", và quên nhân 10.000 khi đổi m² sang ha.

## 4. Liên kết hai loài: hệ số V chính là φ

### 4.1. Bảng 2×2 và công thức

Với n ô, đếm số ô theo bốn trường hợp: a (có cả A và B), b (chỉ có B), c (chỉ có A), d (không có loài nào).

| | B có | B vắng |
| --- | --- | --- |
| **A có** | a | c |
| **A vắng** | b | d |

$$V = \frac{ad - bc}{\sqrt{(a+b)(c+d)(a+c)(b+d)}}, \quad -1 \le V \le 1$$

Đây là hệ số tương quan φ cho hai biến nhị phân. V > 0 khi hai loài gặp chung nhiều hơn ngẫu nhiên, V < 0 khi chúng tránh nhau. Cole (1949) tổng quan các cách đo liên kết giữa loài dựa trên bảng này.

### 4.2. Kiểm định trước khi kết luận

V gắn trực tiếp với kiểm định $\chi^2$. Theo định nghĩa đại số của φ cho bảng 2×2, $\chi^2 = nV^2$ với 1 bậc tự do. Ví dụ minh hoạ: 10 ô, a = 4, b = 1, c = 2, d = 3, cho V = 0,408 và $\chi^2$ = 1,667 (p = 0,197), dưới ngưỡng 3,84. Tần số kỳ vọng nhỏ nhất chỉ là 2 (dưới 5), nên dùng Fisher exact test: p = 0,524. V dương nhưng chưa có bằng chứng hai loài liên kết ([kiểm định giả thiết](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

Từ $nV^2 \ge 3{,}84$ suy ra V tới hạn $\sqrt{3{,}84/n}$: 0,876 với 5 ô, 0,620 với 10 ô, 0,506 với 15 ô, 0,358 với 30 ô.

### 4.3. Giới hạn của V

Theo Hurlbert (1969), giá trị cực đại của các hệ số liên kết kiểu này phụ thuộc tần suất của từng loài; ông đề xuất một hệ số hiệu chỉnh. Ở Hình 1, khi loài A có ở 5/10 ô, V chỉ đạt 1 nếu loài B cũng có ở đúng 5 ô; B chỉ có ở 2 ô thì V tối đa là 0,50, dưới ngưỡng 0,620.

![V cực đại theo số ô có loài B (n = 10, loài A có ở 5 ô), tính từ công thức](/vault-assets/bv-06-co-so-sinh-thai-hoc-rung-ngap-man-phu-1-77e82b03.webp)
**Hình 1.** V cực đại theo số ô có loài B (n = 10, loài A có ở 5 ô), tính từ công thức. Đường đứt: V tới hạn ở α = 0,05.

V còn phụ thuộc phạm vi khảo sát. Giữ nguyên a, b, c và thêm 10 ô trống (d = 13), V tăng từ 0,408 lên 0,630 và Fisher p giảm còn 0,014. Mức gặp chung không đổi, kết quả thành "có ý nghĩa" chỉ vì đặt thêm ô ở chỗ không loài nào sống. Kích thước ô cũng tác động lên V, nên chỉ so V giữa các nghiên cứu cùng kích thước ô, cùng cách chọn vùng đặt ô.

## 5. Độ phong phú: chỉ số Margalef

$$D_{Mg} = \frac{S - 1}{\ln N}$$

S là số loài, N là tổng số cá thể trong mẫu, ln là logarit tự nhiên. Chỉ số không âm và không xác định khi N ≤ 1 (Bittinger, 2020). Nó không có cận trên 1: 10 loài, 100 cá thể cho 9/ln 100 = 9/4,605 = 1,95. Dùng lg thay ln cho 9/2 = 4,5, gấp ln 10 ≈ 2,303 lần, không so được với tài liệu dùng ln.

Vấn đề lớn hơn là sự phụ thuộc vào N. Hình 2a mô phỏng việc rút ngẫu nhiên từ một quần xã giả định 30 loài, 1.002 cá thể, 1.000 lần cho mỗi cỡ mẫu. $D_{Mg}$ trung bình là 2,94 ở N = 10, tăng lên 5,16 ở N = 100, rồi giảm còn 4,60 ở N = 500 khi số loài quan sát gần chạm 30 mà ln N vẫn tăng. Quần xã không đổi, vậy mà trung bình của chỉ số chênh gần 1,8 lần.

![Mô phỏng rút mẫu (1.000 lần cho mỗi N) từ một quần xã giả định 30 loài, 1.002 cá thể](/vault-assets/bv-06-co-so-sinh-thai-hoc-rung-ngap-man-phu-2-8fcdc2eb.webp)
**Hình 2.** Mô phỏng rút mẫu (1.000 lần cho mỗi N) từ một quần xã giả định 30 loài, 1.002 cá thể. (a) $D_{Mg}$ và số loài quan sát; (b) Shannon H tính trực tiếp, H hiệu chỉnh Chao–Shen và H thật. Dải màu: 95 % kết quả mô phỏng.

Gotelli và Colwell (2001) khuyến nghị so số loài bằng đường tích luỹ loài và rarefaction, tức quy các mẫu về cùng số cá thể; Hurlbert (1971) đưa ra công thức số loài kỳ vọng cho việc này. Chưa làm được rarefaction thì báo cáo S kèm N, và chỉ dùng Margalef khi các điểm có N gần nhau.

## 6. Đa dạng: chỉ số Shannon–Wiener

$$H = -\sum_{i=1}^{S} p_i \ln p_i, \quad p_i = n_i/N$$

H là entropy trong lý thuyết truyền thông của Shannon (1948), đo mức khó đoán loài của một cá thể rút ngẫu nhiên. Đơn vị là nat khi dùng ln, bit khi dùng log₂ (H theo bit bằng H theo nat chia ln 2). Độ đều Pielou $J = H/\ln S$ đi từ 0 đến 1, cho biết các loài chia số cá thể đều đến đâu.

**Bảng 4.** Hai điểm minh hoạ, tên loài theo danh mục thực vật ngập mặn Phù Long (Nguyễn Thị Minh Huyền et al., 2013); số đếm là giả định

| | Điểm A | Điểm B |
| --- | --- | --- |
| Số đếm | *Kandelia candel* 40, *Rhizophora stylosa* 25, *Aegiceras corniculatum* 20, *Avicennia lanata* 10, *Acanthus ilicifolius* 5 | *K. candel* 30, *R. stylosa* 30, *Sonneratia caseolaris* 10, *A. corniculatum* 10 |
| S; N | 5; 100 | 4; 80 |
| H (nat) | 1,415 | 1,255 |
| $e^H$ | 4,12 | 3,51 |
| J | 0,88 | 0,91 |
| $D_{Mg}$ | 0,87 | 0,69 |

Với điểm A, $p$ = 0,40; 0,25; 0,20; 0,10; 0,05, nên H = 0,367 + 0,347 + 0,322 + 0,230 + 0,150 = 1,415 nat (mỗi số hạng là $-p_i \ln p_i$), tương đương 2,041 bit.

Jost (2006) lập luận rằng entropy như H chưa phải là "độ đa dạng" và cần quy về số loài hiệu dụng (effective number of species); với Shannon, số đó là $e^H$. Điểm A có $e^H$ = 4,12, tức đa dạng ngang một quần xã 4,12 loài có số cá thể bằng nhau. Đọc theo cách này, A đa dạng hơn B khoảng 17 %, trong khi H chỉ chênh 13 %. B có J cao hơn dù H thấp hơn: đều hơn nhưng ít loài hơn. Vì vậy nên báo cáo S, H, $e^H$ và J cùng lúc.

Cái bẫy thứ hai là mẫu nhỏ. H tính trực tiếp từ tần suất quan sát (plug-in) bị ước lượng thấp khi còn loài chưa gặp; Chao và Shen (2003) đề xuất ước lượng hiệu chỉnh dựa trên độ phủ của mẫu. Trong Hình 2b, H thật là 3,03 nat. H trực tiếp trung bình chỉ 2,38 ở N = 20 (thấp hơn khoảng 21 %), 2,89 ở N = 100 và 3,02 ở N = 500, còn Chao–Shen nằm trong khoảng 3,01–3,05 ở mọi N.

## 7. Tương đồng giữa hai điểm: chỉ số Sørensen

$$SI = \frac{2C}{A + B}$$

A và B là số loài ở mỗi điểm, C là số loài chung. Hai điểm ở Bảng 4 có 5 và 4 loài, chung 3 loài, nên SI = 6/9 = 0,67. SI đi từ 0 (không loài chung) đến 1 (trùng hoàn toàn).

SI chỉ dùng có/vắng, nên loài hiếm nặng ngang loài ưu thế, và bỏ sót một loài hiếm tác động thẳng lên kết quả. Nếu *Acanthus ilicifolius* thật ra cũng có ở điểm B nhưng nhóm không gặp, SI thật là 2 × 4/(5 + 5) = 0,80 thay vì 0,67. Xác suất bỏ sót giảm khi đặt thêm ô, nên SI phụ thuộc nỗ lực lấy mẫu giống như số loài (Gotelli & Colwell, 2001): chỉ so SI giữa các điểm có cùng số ô và cùng kích thước ô.

## 8. Rừng ngập mặn Phù Long: bối cảnh và hai số đo môi trường

Rừng ngập mặn xã Phù Long nằm ở cửa Lạch Huyện. Khảo sát năm 2008–2009 ghi nhận đa dạng sinh học khá cao, nhưng diện tích và chất lượng rừng đều suy giảm mạnh (Nguyễn Thị Minh Huyền et al., 2013). Năm 2008 khu vực rộng 302 ha, trong đó 263,4 ha rừng bị khoanh đắp trong đầm nuôi thuỷ sản và 38,6 ha là rừng tự nhiên. Trước năm 1991 Phù Long có khoảng 1.175 ha rừng ngập mặn, đến năm 2003 còn 431,8 ha, chủ yếu do chặt rừng mở đầm nuôi.

Nghiên cứu này ghi nhận 20 loài thực vật ngập mặn, ưu thế là trang (*K. candel*) và đước vòi (*R. stylosa*). Trong sinh khối thân và cành, đước chiếm 47,3 %, trang 30,0 %, mắm (*Avicennia lanata*) 11,7 % và sú (*A. corniculatum*) 11,0 %. Người dân cũng coi trọng khu rừng: khảo sát 235 hộ ở 4 thôn cho mức sẵn lòng chi trả trung bình khoảng 327.792 đồng/hộ/năm cho 5 dịch vụ môi trường rừng ngập mặn (Pham et al., 2024).

Buổi khảo sát sáng 01/07/2023 (7h–9h30, trời nắng) trong đợt thực tập thiên nhiên ở Cát Bà ([tổng quan đợt thực tập](/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)) ghi được hai số đo môi trường (Bảng 5).

**Bảng 5.** Hai số đo môi trường tại rừng ngập mặn Phù Long, 01/07/2023

| Thông số | Giá trị | Thông tin còn thiếu |
| --- | --- | --- |
| Độ muối | 1,2–1,3 | đơn vị, dụng cụ, vị trí đo, pha triều |
| pH | 5,8 | đo nước hay đất, số lần lặp |

Con số độ muối không nên tự quy đổi. Thang thực dụng PSS-78 định nghĩa độ muối qua tỉ số độ dẫn điện với dung dịch KCl chuẩn (Lewis, 1980) và không có đơn vị (IOC et al., 2011), còn ‰ là phần nghìn theo khối lượng. Khúc xạ kế, máy đo độ dẫn và bút đo tổng chất rắn hoà tan (TDS) cho những con số khác nhau về bản chất. Không biết dụng cụ và đơn vị thì 1,2–1,3 không kiểm chứng được; bài báo năm 2013 cũng không công bố độ muối hay pH để đối chiếu.

pH 5,8 hơi chua, nhưng chưa rõ đo nước triều, nước kẽ đất hay đất, nên chỉ dùng để mô tả điều kiện lúc khảo sát.

## 9. Giao thức tối thiểu cho một buổi khảo sát rừng ngập mặn

1. Phân tầng theo dải từ mép nước vào bờ, ghi toạ độ từng ô.
2. Ghi ngưỡng "một cá thể" (đường kính, chiều cao), đếm cây con riêng.
3. Chọn kích thước ô theo sai số tuyệt đối hoặc tiêu chí Wiegert, rồi giữ cố định.
4. Tính số ô cần lấy từ ô thử thay vì mặc định năm ô.
5. Lưu bảng đếm thô dạng dài (điểm, ô, loài, số cá thể) thành CSV.
6. Báo cáo S, N, H (nat hay bit), $e^H$, J; kiểm định V; số đo môi trường ghi kèm dụng cụ, đơn vị, vị trí, độ sâu, giờ, pha triều và số lần lặp.

Đoạn code dưới tính các chỉ số ở mục 4–7 từ bảng đếm dạng dài; kết quả khớp Bảng 4 và ví dụ ở mục 4.

```python
import math
import pandas as pd
from scipy.stats import fisher_exact

# Bảng đếm dạng dài: mỗi dòng = một loài trong một điểm (dữ liệu minh hoạ)
dem = pd.DataFrame({
    "diem": ["A"] * 5 + ["B"] * 4,
    "loai": ["Kandelia candel", "Rhizophora stylosa", "Aegiceras corniculatum",
             "Avicennia lanata", "Acanthus ilicifolius",
             "Kandelia candel", "Rhizophora stylosa", "Sonneratia caseolaris",
             "Aegiceras corniculatum"],
    "so_ca_the": [40, 25, 20, 10, 5, 30, 30, 10, 10],
})

def chi_so(n):
    n = n[n > 0]
    N, S = n.sum(), len(n)
    p = n / N
    H = -(p * p.apply(math.log)).sum()          # nat (log tự nhiên)
    return pd.Series({"S": S, "N": N, "H": H, "e^H": math.exp(H),
                      "J": H / math.log(S), "D_Mg": (S - 1) / math.log(N)})

print(dem.groupby("diem")["so_ca_the"].apply(chi_so).unstack().round(3))

loai_A = set(dem.loc[dem.diem == "A", "loai"])
loai_B = set(dem.loc[dem.diem == "B", "loai"])
C = len(loai_A & loai_B)
print("Sørensen:", round(2 * C / (len(loai_A) + len(loai_B)), 3))

# Liên kết hai loài trên 10 ô: a = cả hai, b = chỉ B, c = chỉ A, d = không loài nào
a, b, c, d = 4, 1, 2, 3
n = a + b + c + d
V = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
print("V =", round(V, 3), "| chi2 = n*V^2 =", round(n * V**2, 3),
      "| Fisher p =", round(fisher_exact([[a, c], [b, d]])[1], 3))
```

## 10. Kết luận

Năm chỉ số là công cụ so sánh, không phải điểm số của một khu rừng: hai con số chỉ so được khi cùng kích thước ô, cùng nỗ lực lấy mẫu, cùng cơ số logarit và cùng cách định loại. Muốn biết rừng Phù Long đang phục hồi hay suy giảm tiếp so với mốc năm 2008, lần khảo sát tới cần một bảng đếm thô theo ô và các số đo môi trường có đơn vị, dụng cụ rõ ràng. Giáp xác vùng triều của cùng hệ sinh thái có ở [bài về giáp xác](/blog/dong-vat-khong-xuong-song-duoi-nuoc-giap-xac-cua/).

## Tài liệu tham khảo

Bittinger, K. (2020). *abdiv: Alpha and beta diversity measures* (R package version 0.2.0) [Computer software]. https://doi.org/10.32614/CRAN.package.abdiv

Chao, A., & Shen, T.-J. (2003). Nonparametric estimation of Shannon's index of diversity when there are unseen species in sample. *Environmental and Ecological Statistics, 10*(4), 429–443. https://doi.org/10.1023/A:1026096204727

Cole, L. C. (1949). The measurement of interspecific association. *Ecology, 30*(4), 411–424. https://doi.org/10.2307/1932444

Dahdouh-Guebas, F., & Koedam, N. (2006). Empirical estimate of the reliability of the use of the Point-Centred Quarter Method (PCQM): Solutions to ambiguous field situations and description of the PCQM+ protocol. *Forest Ecology and Management, 228*(1–3), 1–18. https://doi.org/10.1016/j.foreco.2005.10.076

Gotelli, N. J., & Colwell, R. K. (2001). Quantifying biodiversity: Procedures and pitfalls in the measurement and comparison of species richness. *Ecology Letters, 4*(4), 379–391. https://doi.org/10.1046/j.1461-0248.2001.00230.x

Hurlbert, S. H. (1969). A coefficient of interspecific association. *Ecology, 50*(1), 1–9. https://doi.org/10.2307/1934657

Hurlbert, S. H. (1971). The nonconcept of species diversity: A critique and alternative parameters. *Ecology, 52*(4), 577–586. https://doi.org/10.2307/1934145

IOC, SCOR, & IAPSO. (2011). *The International Thermodynamic Equation of Seawater – 2010: A summary for policy makers* (IOC/BRO/2010/7). UNESCO. https://unesdoc.unesco.org/ark:/48223/pf0000193020

Jost, L. (2006). Entropy and diversity. *Oikos, 113*(2), 363–375. https://doi.org/10.1111/j.2006.0030-1299.14714.x

Kauffman, J. B., & Donato, D. (2012). *Protocols for the measurement, monitoring and reporting of structure, biomass and carbon stocks in mangrove forests*. Center for International Forestry Research (CIFOR). https://doi.org/10.17528/cifor/003749

Krebs, C. J. (1999). *Ecological methodology* (2nd ed.). Benjamin/Cummings.

Lewis, E. L. (1980). The practical salinity scale 1978 and its antecedents. *IEEE Journal of Oceanic Engineering, 5*(1), 3–8. https://doi.org/10.1109/JOE.1980.1145448

Nguyễn Thị Minh Huyền, Nguyễn Thị Thu, Đỗ Mạnh Hào, Lê Thị Thanh, & Đỗ Văn Quân. (2013). Góp phần nghiên cứu thực trạng hệ sinh thái rừng ngập mặn Phù Long (Cát Hải – Hải Phòng). *Tạp chí Khoa học và Công nghệ Biển, 13*(1), 41–50. https://doi.org/10.15625/1859-3097/13/1/3505

Pham, T. T., Nguyen, T. H., & Luu, Q. D. (2024). Households' willingness-to-pay for mangrove environmental services: Evidence from Phu Long, Northeast Vietnam. *Trees, Forests and People, 15*, 100474. https://doi.org/10.1016/j.tfp.2023.100474

Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal, 27*(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

Wiegert, R. G. (1962). The selection of an optimum quadrat size for sampling the standing crop of grasses and forbs. *Ecology, 43*(1), 125–129. https://doi.org/10.2307/1932047
