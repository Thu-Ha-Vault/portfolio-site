---
title: 'Chọn lọc tự nhiên ở chim sẻ Darwin: phân tích lại dữ liệu hạn hán 1977'
type: article
tags:
  - article
  - biology
  - evolutionary-biology
  - natural-selection
  - biostatistics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Evolutionary Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Chọn lọc tự nhiên ở
  chim sẻ Darwin.md
url: /blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
translationUrl: /en/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/
translationTitle: 'Natural Selection in Darwin''s Finches: Reanalyzing the 1977 Drought Data'
description: >-
  Phân tích lại 100 chim sẻ Geospiza fortis sau hạn hán 1977 bằng Welch t-test,
  effect size và selection gradient: chọn lọc nhắm vào kích thước cơ thể.
isIndex: false
---
Hạn hán 1977 trên đảo Daphne Major (Galápagos) là ví dụ kinh điển về chọn lọc tự nhiên có định hướng: theo tài liệu giảng dạy của HHMI BioInteractive, đợt hạn kéo dài 18 tháng và giết hơn 80% trong khoảng 1.200 chim sẻ đất trung bình *Geospiza fortis*, và chim to, mỏ lớn sống sót tốt hơn (Boag & Grant, 1981; HHMI BioInteractive, 2021). Bài này phân tích lại bộ dữ liệu 100 con (50 chết, 50 sống) mà HHMI dùng trong lớp học, bằng Welch t-test, effect size, hiệu chỉnh Holm và selection gradient của Lande và Arnold (1983). Body mass, wing length và beak depth khác biệt rõ giữa hai nhóm (Hedges' g từ 0,65 đến 0,81), nhưng khi đặt cả bốn đặc điểm vào một mô hình, chỉ body mass còn gradient gần ngưỡng ý nghĩa (β = 0,31; p = 0,058). Bài dành cho sinh viên sinh học, giáo viên dùng dữ liệu HHMI và người học thống kê sinh học, kèm code Python chạy lại được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Dữ liệu: 100 *G. fortis* sinh 1973–1976, 50 con chết năm 1977 và 50 con còn sống năm 1978; bốn đặc điểm hình thái.
- Đơn biến: body mass, wing length và beak depth khác biệt có ý nghĩa, vững sau Welch, Holm và Mann–Whitney; tarsus length chưa đủ bằng chứng (p = 0,072).
- Đa biến: phần lớn chọn lọc lên mỏ và cánh là gián tiếp, đi kèm kích thước cơ thể; chỉ body mass còn tín hiệu trực tiếp.
- Ý nghĩa: 100 con đủ để thấy "chim to sống sót tốt hơn", chưa đủ để tách vai trò riêng của mỏ.

</div>

## 1. Mở đầu: vì sao hạn hán 1977 vẫn đáng phân tích lại

### 1.1. Chim sẻ Darwin, một mô hình của tiến hoá thích nghi

Chim sẻ Darwin sống trên quần đảo Galápagos và đảo Cocos, là mô hình kinh điển để nghiên cứu hình thành loài và tiến hoá thích nghi (Lamichhaney et al., 2015). Các loài khác nhau rõ nhất ở mỏ: mỏ to và sâu để bẻ hạt cứng, mỏ mảnh để bắt côn trùng hay hút mật hoa. Giải trình tự genome của 120 cá thể thuộc mọi loài chim sẻ Darwin cho thấy phát sinh loài lệch đáng kể so với phân loại theo hình thái, có dòng gene giữa các loài, và một haplotype quanh gene ALX1 gắn với hình dạng mỏ, cả giữa các loài lẫn trong *G. fortis* (Lamichhaney et al., 2015). Ở mức phát triển phôi, mức biểu hiện gene Bmp4 cũng gắn với mỏ sâu và rộng (Abzhanov et al., 2004; mục 4.5).

Mỏ quyết định chim ăn được loại hạt nào, và cơ sở di truyền của nó đã được biết một phần. Vì thế, một đợt hạn làm đổi nguồn hạt là phép thử tự nhiên cho chọn lọc.

### 1.2. Daphne Major và hạn hán 1977

Peter và Rosemary Grant theo dõi *G. fortis* trên đảo nhỏ Daphne Major từ đầu những năm 1970, mỗi năm đo body mass, wing length, tarsus length cùng kích thước mỏ của hàng trăm con (HHMI BioInteractive, 2021). Năm 1977, hạt nhỏ, mềm của *Chamaesyce amplexicaulis*, nguồn thức ăn ưa thích, trở nên khan hiếm; thứ còn lại chủ yếu là hạt caltrop (*Tribulus cistoides*), to, cứng và có gai nhọn (HHMI BioInteractive, 2021). Theo HHMI, hạn hán kéo dài 18 tháng và giết hơn 80% trong khoảng 1.200 con trên đảo (xem thêm [cá thể và quần thể sinh vật](/blog/ca-the-va-quan-the-sinh-vat/)).

Boag và Grant (1981) cho thấy sự sống sót không ngẫu nhiên: chim to, nhất là con đực mỏ lớn, sống sót tốt nhất vì bẻ được hạt to và cứng chiếm ưu thế trong mùa hạn. Tính theo phương pháp O'Donald, cường độ chọn lọc là cao nhất từng ghi nhận ở một quần thể động vật có xương sống tính đến lúc đó. Price và cộng sự (1984) phân tích nhiều đợt chọn lọc, gồm cả các năm 1980 và 1982, và thấy mẫu hình lặp lại. Khi xét đồng thời các đặc điểm, beak depth và body weight bị chọn lọc trực tiếp theo hướng tăng, còn beak width bị chọn lọc theo hướng giảm.

Đây là **chọn lọc có định hướng** (directional selection): những cá thể ở một đầu của phân bố kiểu hình (ở đây là đầu "to") sống sót và sinh sản nhiều hơn, nên trung bình của quần thể dịch về phía đó.

### 1.3. Từ chọn lọc trong một thế hệ tới tiến hoá

Chọn lọc chỉ thành tiến hoá khi đặc điểm được chọn có di truyền. Kích thước mỏ của *G. fortis* có hệ số di truyền cao (Grant & Grant, 2006), nên chọn lọc trong một đợt hạn có thể dịch chuyển trung bình của thế hệ sau. Grant và Grant (1995) đã đo con cái của chính nhóm được chọn trên Daphne Major và cho thấy hệ quả vi tiến hoá của chọn lọc. Nhưng hướng chọn lọc không cố định. Trong giai đoạn 1972–2001, chọn lọc xảy ra thường xuyên, khi một chiều, khi dao động, và trạng thái kiểu hình của quần thể ở cuối giai đoạn không thể dự đoán được từ đầu (Grant & Grant, 2002).

### 1.4. Khoảng trống và câu hỏi

Bộ dữ liệu 100 con của HHMI được dùng rộng rãi trong lớp học với thống kê mô tả, thanh sai số và t-test (HHMI BioInteractive, 2021). Cách đó trả lời được "hai nhóm có khác nhau không", chưa trả lời được "đặc điểm nào là mục tiêu trực tiếp của chọn lọc". Các đặc điểm hình thái tương quan với nhau: chim to thường có cánh dài và mỏ sâu. Nếu chọn lọc chỉ nhắm vào kích thước cơ thể, mỏ vẫn "đi theo" và cũng khác giữa hai nhóm. Khung của Lande và Arnold (1983) tách chọn lọc trực tiếp khỏi chọn lọc gián tiếp; bài này áp khung đó lên bộ dữ liệu lớp học với năm câu hỏi:

1. Kết luận có đổi không khi dùng Welch t-test, hiệu chỉnh Holm và Mann–Whitney?
2. Effect size và 95% CI của hiệu trung bình nói gì mà p-value không nói, nhất là với tarsus length?
3. Khi kiểm soát tương quan giữa các đặc điểm, selection gradient của từng đặc điểm là bao nhiêu?
4. Quan hệ beak depth – wing length có khác giữa hai nhóm không?
5. Dữ liệu này cho phép ước lượng đáp ứng tiến hoá theo breeder's equation đến đâu?

## 2. Dữ liệu và phương pháp

### 2.1. Nguồn dữ liệu

Dữ liệu gồm 100 *G. fortis* sinh 1973–1976 trên Daphne Major: 50 con chết trong năm 1977 và 50 con còn sống năm 1978 (HHMI BioInteractive, 2021). HHMI mô tả đây là một mẫu ngẫu nhiên nhỏ từ dữ liệu của nhóm Grant. Tuy vậy, tỷ lệ 50:50 trong khi hơn 80% quần thể chết cho thấy số con mỗi nhóm đã được cố định trước: mẫu này giống thiết kế case-control (chọn theo kết cục) hơn là một mẫu rút ngẫu nhiên từ cả quần thể. So sánh hai nhóm không bị ảnh hưởng. Độ lớn của chọn lọc thì có (mục 4.3). Bốn đặc điểm là body mass (g), wing length, tarsus length (đoạn chân giữa khớp cổ chân và khớp gối) và beak depth (độ sâu mỏ), đều tính bằng mm. Bộ dữ liệu này cũng là protocol `ev-finch` trong dự án [Virtual Lab](/projects/virtual-lab/).

### 2.2. Thống kê mô tả

Mỗi nhóm có mean, SD, SEM = SD/√n và 95% CI của trung bình:

$$\bar{x} \pm t_{0{,}975;\,n-1} \cdot \frac{s}{\sqrt{n}}$$

Với n = 50, $t_{0{,}975;\,49} = 2{,}01$, lớn hơn một chút so với 1,96 của phân phối chuẩn; dùng 1,96 làm CI hẹp hơn thực tế khoảng 2,5% (xem [đặc trưng thống kê mẫu và ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)).

<div class="callout callout-warning">
<p class="callout-title">Đọc đúng 95% CI</p>

95% CI không có nghĩa là "có 95% khả năng trung bình quần thể nằm trong khoảng này". Cách hiểu đúng: nếu lặp lại việc lấy mẫu nhiều lần, khoảng 95% số khoảng tính theo cùng cách sẽ chứa trung bình thật.

</div>

### 2.3. Kiểm tra giả định

Phân phối chuẩn trong từng nhóm được kiểm bằng Shapiro–Wilk (Shapiro & Wilk, 1965), phương sai bằng nhau bằng Brown–Forsythe, tức kiểm định Levene dùng trung vị thay cho trung bình (Brown & Forsythe, 1974). Hai kiểm định này chỉ dùng để mô tả, không dùng để chọn test. Quy trình "chạy F-test trước, phương sai không khác thì dùng Student" làm sai lệch sai lầm loại I của cả quy trình, vì kết quả của kiểm định sơ bộ quyết định kiểm định tiếp theo. Welch t-test giữ sai lầm loại I tốt cả khi phương sai bằng nhau lẫn khi khác nhau, và mất rất ít power khi phương sai bằng nhau, nên được dùng mặc định (Ruxton, 2006; Delacre et al., 2017).

### 2.4. So sánh hai nhóm

Welch t-test (Welch, 1947) không giả định phương sai bằng nhau:

$$t = \frac{\bar{x}_S - \bar{x}_D}{\sqrt{s_S^2/n_S + s_D^2/n_D}}$$

trong đó S là nhóm sống, D là nhóm chết, bậc tự do tính theo công thức Welch–Satterthwaite. Student t-test được báo cáo song song để bạn so sánh. Mann–Whitney U là phân tích độ nhạy. Hiệu trung bình (sống − chết) đi kèm 95% CI theo Welch. Effect size là Cohen's d (chia hiệu cho SD gộp) và Hedges' g = d × (1 − 3/(4N − 9)), hiệu chỉnh độ chệch nhỏ của d ở mẫu nhỏ (Nakagawa & Cuthill, 2007). Theo quy ước thường dùng, d khoảng 0,2 là nhỏ, 0,5 trung bình, 0,8 lớn. Phần lý thuyết kiểm định có ở [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/) và hypothesis testing and p-values.

### 2.5. Đa kiểm định

Bốn đặc điểm là bốn phép thử, nên xác suất có ít nhất một kết quả dương tính giả cao hơn 5%. Thủ tục Holm (Holm, 1979) sắp các p-value tăng dần, nhân p nhỏ nhất với 4, p kế tiếp với 3, rồi 2, rồi 1, và không cho p đã hiệu chỉnh giảm xuống so với p đứng trước. Holm kiểm soát sai lầm loại I cho cả họ phép thử như Bonferroni nhưng luôn mạnh hơn.

### 2.6. Chọn lọc trên các đặc điểm tương quan

Mỗi đặc điểm được chuẩn hoá thành z-score trên cả 100 con. Fitness tương đối của cá thể là w = (sống = 1, chết = 0) chia cho tỷ lệ sống trung bình của mẫu (0,5). Theo Lande và Arnold (1983):

- **Selection differential chuẩn hoá** $s' = \mathrm{cov}(w, z)$ đo chọn lọc tổng lên một đặc điểm, gồm cả phần trực tiếp và phần đến từ tương quan với đặc điểm khác.
- **Selection gradient** $\beta = P^{-1}s'$, với P là ma trận tương quan giữa các đặc điểm, đo chọn lọc trực tiếp: thay đổi fitness tương đối khi một đặc điểm tăng 1 SD và các đặc điểm khác giữ nguyên. β được ước lượng bằng hồi quy bội w theo z₁…z₄.

Vì fitness ở đây là nhị phân, logistic regression sống ~ z₁…z₄ được chạy song song; hệ số logit quy đổi được sang selection gradient (Janzen & Stern, 1998). Mẫu 50:50 là thiết kế case-control; trong logistic regression, thiết kế này làm lệch intercept nhưng các hệ số độ dốc vẫn ước lượng đúng (Prentice & Pyke, 1979). PCA trên ma trận tương quan cho chỉ số kích thước tổng thể (PC1); VIF (variance inflation factor) đo mức đa cộng tuyến. Phần nền về hồi quy có ở [tương quan và hồi quy](/blog/tuong-quan-va-hoi-quy/) và linear and logistic regression.

### 2.7. Phần mở rộng: beak depth theo wing length

Hồi quy tuyến tính beak depth ~ wing length được chạy cho từng nhóm và cho cả mẫu, báo cáo độ dốc và r² (tỷ lệ biến thiên của beak depth mà wing length giải thích). Để biết hai độ dốc có thật sự khác nhau, mô hình ANCOVA depth ~ wing × nhóm kiểm định số hạng tương tác.

### 2.8. Mô phỏng power

Để biết mẫu 50:50 có đủ phát hiện chọn lọc trực tiếp lên mỏ không, bài mô phỏng một quần thể lớn có bốn đặc điểm theo đúng ma trận tương quan quan sát (Bảng 3). Xác suất sống được gán theo một mô hình logistic giả định: logit tăng 0,8 cho mỗi SD body mass và 0,4 cho mỗi SD beak depth, wing length và tarsus length không có hiệu ứng trực tiếp, tỷ lệ sống chung khoảng 22%. Từ đó rút 50, 150 và 500 con mỗi nhóm, chạy logistic bốn biến và đếm tỷ lệ lần p < 0,05, lặp 500 lần mỗi cỡ mẫu; kịch bản thứ hai đặt hiệu ứng của beak depth bằng 0 để kiểm tra sai lầm loại I. Đây là dữ liệu mô phỏng, chỉ để hiểu giới hạn của thiết kế.

Phân tích chạy bằng Python (numpy, pandas, scipy); code cốt lõi ở Phụ lục.

```mermaid
flowchart TB
    A["100 con: 50 chết, 50 sống"] --> B["Mô tả và 95% CI theo t"]
    B --> C["Welch, Hedges' g, Holm, Mann–Whitney"]
    C --> D["Tương quan, PCA, VIF"]
    D --> E["s′ và β, logistic regression"]
    E --> F["Mô phỏng power"]
```

## 3. Kết quả

### 3.1. Thống kê mô tả

Cả bốn đặc điểm đều có trung bình nhóm sống lớn hơn nhóm chết (Bảng 1, Hình 1). Chim sống sót nặng hơn trung bình 1,28 g, khoảng 8% khối lượng của nhóm chết.

**Bảng 1.** Thống kê mô tả (n = 50 mỗi nhóm; 95% CI = t₀,₉₇₅;₄₉ × SEM)

| Nhóm | Đặc điểm | Mean | SD | SEM | 95% CI (±) |
|---|---|---|---|---|---|
| Chết | Body mass (g) | 15,713 | 1,357 | 0,192 | 0,386 |
| | Wing length (mm) | 67,789 | 2,276 | 0,322 | 0,647 |
| | Tarsus length (mm) | 19,039 | 0,837 | 0,118 | 0,238 |
| | Beak depth (mm) | 9,111 | 0,880 | 0,124 | 0,250 |
| Sống | Body mass (g) | 16,994 | 1,757 | 0,248 | 0,499 |
| | Wing length (mm) | 69,297 | 2,334 | 0,330 | 0,663 |
| | Tarsus length (mm) | 19,347 | 0,858 | 0,121 | 0,244 |
| | Beak depth (mm) | 9,674 | 0,842 | 0,119 | 0,239 |

![Giá trị từng cá thể, trung bình và 95% CI của bốn đặc điểm ở nhóm chết và nhóm sống](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-1-47b57822.webp)

**Hình 1.** Giá trị từng cá thể, trung bình và 95% CI của bốn đặc điểm ở nhóm chết và nhóm sống. Khác với biểu đồ cột, kiểu biểu đồ này cho thấy hai nhóm chồng lấn nhiều: nhiều con nhỏ vẫn sống sót và nhiều con to vẫn chết.

### 3.2. Giả định

Shapiro–Wilk cho p > 0,05 ở 7/8 nhóm; riêng body mass của nhóm sống có p = 0,047, lệch nhẹ do vài con rất nặng (trên 20 g, Hình 1). Brown–Forsythe cho p = 0,12 (body mass), 0,75 (wing length), 0,94 (tarsus length) và 0,85 (beak depth). Phương sai body mass ở nhóm sống lớn hơn (SD 1,76 so với 1,36 g), đúng loại tình huống Welch xử lý tốt hơn Student.

### 3.3. So sánh hai nhóm

**Bảng 2.** So sánh nhóm sống với nhóm chết

| Đặc điểm | Hiệu (sống − chết) | 95% CI (Welch) | Welch t (df) | p | p Holm | Hedges' g (95% CI) | Mann–Whitney p |
|---|---|---|---|---|---|---|---|
| Body mass (g) | 1,28 | 0,66 đến 1,91 | 4,08 (92,1) | 0,0001 | 0,0004 | 0,81 (0,40 đến 1,22) | 0,0002 |
| Wing length (mm) | 1,51 | 0,59 đến 2,42 | 3,27 (97,9) | 0,0015 | 0,0045 | 0,65 (0,25 đến 1,05) | 0,0012 |
| Tarsus length (mm) | 0,31 | −0,03 đến 0,64 | 1,82 (97,9) | 0,072 | 0,072 | 0,36 (−0,03 đến 0,76) | 0,11 |
| Beak depth (mm) | 0,56 | 0,22 đến 0,90 | 3,27 (97,8) | 0,0015 | 0,0045 | 0,65 (0,25 đến 1,05) | 0,0021 |

Welch cho t trùng Student vì hai nhóm có cỡ mẫu bằng nhau; chỉ bậc tự do khác (92,1 thay vì 98 ở body mass). Ba đặc điểm có ý nghĩa, vững sau Holm và theo Mann–Whitney. Effect size từ trung bình (0,65) đến lớn (0,81).

Với tarsus length, CI của hiệu chứa 0 nhưng lệch hẳn về phía dương, và g = 0,36 là hiệu ứng nhỏ đến trung bình: dữ liệu phù hợp với cả "không khác" lẫn "dài hơn khoảng 0,6 mm".

<div class="callout callout-warning">
<p class="callout-title">Không bác bỏ H0 không có nghĩa là H0 đúng</p>

Với tarsus length, p = 0,072 chỉ cho biết dữ liệu chưa đủ để bác bỏ giả thuyết không. Câu "tarsus length không ảnh hưởng đến sống sót" hay "khác biệt là ngẫu nhiên" đều nói quá. Diễn đạt đúng: chưa đủ bằng chứng (p = 0,072; g = 0,36; 95% CI của hiệu −0,03 đến 0,64 mm).

</div>

### 3.4. Tương quan giữa các đặc điểm

**Bảng 3.** Hệ số tương quan Pearson (n = 100), VIF và tải PC1

| | Body mass | Wing length | Tarsus length | Beak depth | VIF | Tải PC1 |
|---|---|---|---|---|---|---|
| Body mass | 1 | 0,70 | 0,55 | 0,74 | 3,00 | 0,54 |
| Wing length | | 1 | 0,46 | 0,64 | 2,13 | 0,51 |
| Tarsus length | | | 1 | 0,47 | 1,47 | 0,43 |
| Beak depth | | | | 1 | 2,41 | 0,52 |

Các đặc điểm tương quan dương với nhau, r từ 0,46 đến 0,74; cặp mạnh nhất là body mass và beak depth. PC1 giải thích 70% tổng phương sai và tải gần đều cả bốn đặc điểm (0,43 đến 0,54), nên có thể đọc PC1 như chỉ số kích thước tổng thể. VIF cao nhất là 3,00. Đa cộng tuyến ở mức vừa phải nhưng đủ làm rộng sai số chuẩn của từng hệ số.

### 3.5. Selection differential và selection gradient

**Bảng 4.** Chọn lọc tổng và chọn lọc trực tiếp (đặc điểm chuẩn hoá)

| Đặc điểm | s′ (SE) | β (SE) | p của β | Logit đa biến (p) | Logit đơn biến (p) |
|---|---|---|---|---|---|
| Body mass | 0,38 (0,09) | 0,31 (0,16) | 0,058 | 0,80 (0,051) | 0,92 (0,0004) |
| Wing length | 0,31 (0,10) | 0,09 (0,14) | 0,53 | 0,16 (0,60) | 0,68 (0,0025) |
| Tarsus length | 0,18 (0,10) | −0,06 (0,12) | 0,63 | −0,14 (0,59) | 0,37 (0,074) |
| Beak depth | 0,31 (0,10) | 0,05 (0,15) | 0,74 | 0,11 (0,75) | 0,68 (0,0026) |

![Selection differential s′ (chọn lọc tổng, xám) và selection gradient β (chọn lọc trực tiếp, xanh) kèm 95% CI](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-2-d1284be7.webp)

**Hình 2.** Selection differential s′ (chọn lọc tổng, xám) và selection gradient β (chọn lọc trực tiếp, xanh) kèm 95% CI. Khi xét đồng thời, khoảng của wing length và beak depth phủ qua 0.

Wing length và beak depth có cùng s′ = 0,31, nhưng β chỉ còn 0,09 và 0,05. Phần lớn chọn lọc lên hai đặc điểm này là gián tiếp, đi qua tương quan với body mass. Body mass giữ β = 0,31 (95% CI −0,01 đến 0,64; p = 0,058), sát ngưỡng ý nghĩa. Quy đổi hệ số logit đa biến theo Janzen và Stern (1998) cho gradient của body mass khoảng 0,34, gần với ước lượng từ hồi quy tuyến tính.

So sánh mô hình cũng cho kết quả ấy. Mô hình logistic bốn biến khác rõ mô hình rỗng (χ² = 16,6; df = 4; p = 0,002), nhưng không tốt hơn mô hình chỉ có body mass (χ² = 0,69; df = 3; p = 0,88). Thêm beak depth vào mô hình đã có body mass không cải thiện gì (χ² = 0,17; p = 0,68), còn thêm body mass vào mô hình đã có beak depth thì cải thiện rõ (χ² = 5,85; p = 0,016). Logistic theo PC1 cho odds ratio 2,25 cho mỗi SD kích thước tổng thể (p = 0,0006). Trong mẫu này, tín hiệu là "to hơn", không phải "mỏ sâu hơn so với cơ thể".

### 3.6. Beak depth theo wing length

![Beak depth theo wing length ở nhóm chết và nhóm sống, kèm đường hồi quy của từng nhóm](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-3-57abee0e.webp)

**Hình 3.** Beak depth theo wing length ở nhóm chết và nhóm sống, kèm đường hồi quy của từng nhóm.

Beak depth tăng 0,25 mm mỗi mm wing length ở nhóm sống (SE 0,04; r² = 0,46) và 0,21 mm ở nhóm chết (SE 0,05; r² = 0,28). Gộp cả mẫu, r = 0,64 và r² = 0,42 (p < 10⁻¹²), tức wing length giải thích khoảng 42% biến thiên của beak depth. Tương tác wing × nhóm không có ý nghĩa (p = 0,51), nên không có bằng chứng hai độ dốc khác nhau; r² cao hơn ở nhóm sống không đủ để nói chọn lọc làm quan hệ chặt hơn. Tương quan không phải nhân quả: cả hai đặc điểm cùng phản ánh kích thước cơ thể.

### 3.7. Power

**Bảng 5.** Power mô phỏng (500 lần mỗi cỡ mẫu; mô hình thật: logit 0,8 cho mỗi SD body mass, 0,4 cho mỗi SD beak depth)

| Số con mỗi nhóm | Power cho body mass | Power cho beak depth | Sai lầm loại I của beak depth khi hiệu ứng thật bằng 0 |
|---|---|---|---|
| 50 | 51% | 20% | 3,8% |
| 150 | 94% | 53% | 3,4% |
| 500 | 100% | 95% | 5,8% |

Với 50 con mỗi nhóm, nếu beak depth thật sự có hiệu ứng trực tiếp bằng một nửa body mass, mô hình bốn biến chỉ phát hiện được khoảng 1 lần trong 5. Hiệu ứng của body mass, lớn gấp đôi, cũng chỉ được phát hiện khoảng một nửa số lần. Sai lầm loại I ở mức danh nghĩa (3–6%), và hệ số ước lượng trung bình gần giá trị thật (0,42–0,44 cho beak depth), phù hợp với tính chất của logistic trong thiết kế case-control (mục 2.6).

## 4. Thảo luận

### 4.1. Khớp và không khớp với nghiên cứu gốc

Hướng chọn lọc trong mẫu 100 con khớp với Boag và Grant (1981) và Price và cộng sự (1984): dương lên kích thước cơ thể và kích thước mỏ. Mức độ thì khác. Price và cộng sự (1984) thấy chọn lọc trực tiếp lên cả beak depth và body weight, còn mẫu 100 con chỉ giữ được body mass. Có ba lý do.

Thứ nhất là cỡ mẫu. Với khoảng 20% power (Bảng 5), không thấy hiệu ứng của beak depth là điều được dự đoán trước, không phải bằng chứng hiệu ứng không tồn tại. Thứ hai là tương quan 0,74 giữa body mass và beak depth: dữ liệu khó "chia công" giữa hai biến đi cùng nhau chặt như vậy. Thứ ba là thiếu beak width. Price và cộng sự (1984) thấy beak width bị chọn lọc theo hướng giảm khi các đặc điểm khác giữ nguyên. Nếu beak width và beak depth tương quan dương nhưng chịu chọn lọc ngược chiều, bỏ một biến có thể làm hai hiệu ứng triệt tiêu một phần trong mô hình còn lại; mô hình gradient chỉ đáng tin khi có đủ các đặc điểm liên quan.

Vì vậy, kết luận "mỏ sâu giúp chim sống sót qua hạn 1977" vẫn đúng ở cấp độ nghiên cứu gốc, nhưng phải được viện dẫn từ tài liệu (Boag & Grant, 1981; Price et al., 1984), không suy trực tiếp từ bộ 100 con này.

### 4.2. Cơ chế sinh thái

Hạt *Tribulus* to, cứng và có gai. Boag và Grant (1981) giải thích lợi thế của chim to, mỏ lớn bằng khả năng bẻ được những hạt chiếm ưu thế trong mùa hạn. Một cách diễn giải hợp lý là kích thước cơ thể và kích thước mỏ cùng góp vào khả năng xử lý hạt cứng, và vì hai đặc điểm đi cùng nhau, khó nói phần nào thuộc về mỏ, phần nào thuộc về cơ thể. Dữ liệu 100 con không tách được hai phần này, nhưng cả hai đều dẫn đến cùng một hướng chọn lọc: những con ở đầu "to" của phân bố có lợi khi thức ăn khan hiếm. Phần tổng quan về các cơ chế tiến hoá có ở [bằng chứng và cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/).

### 4.3. Từ chọn lọc đến đáp ứng: breeder's equation

Breeder's equation dự đoán đáp ứng tiến hoá trong một thế hệ:

$$R = h^2 S$$

trong đó R là thay đổi trung bình ở thế hệ con, h² là hệ số di truyền theo nghĩa hẹp và S là selection differential: trung bình nhóm sống trừ trung bình của quần thể trước chọn lọc. Nếu tỷ lệ sống là π thì trung bình trước chọn lọc bằng $\pi \bar{x}_S + (1-\pi)\bar{x}_D$, nên

$$S = (1-\pi)(\bar{x}_S - \bar{x}_D)$$

Mẫu 50:50 ép π = 0,5, nên S thô của beak depth tính trên mẫu là 0,5 × 0,56 = 0,28 mm. Con số này **không** phải S của quần thể. Nếu nhóm sống và nhóm chết trong mẫu đại diện được cho hai nhóm tương ứng trong quần thể và tỷ lệ sống thật khoảng 20% (tức hơn 80% chết), S quần thể sẽ gần 0,8 × 0,56 ≈ 0,45 mm. Phép tính dựa trên giả định, nhưng cho thấy cách chọn mẫu có thể làm S lệch gần gấp đôi.

R thật không tính được vì không có số đo con cái năm 1978. Kích thước mỏ của *G. fortis* có hệ số di truyền cao (Grant & Grant, 2006), nhưng bài này không gán một giá trị h² cụ thể. Chỉ để minh hoạ phép tính: với một h² giả định 0,5, R = 0,5 × 0,45 ≈ 0,23 mm. Kiểm tra dự đoán như vậy cần số đo của bố mẹ và con cái trong cùng quần thể, loại dữ liệu nhóm Grant đã thu (Grant & Grant, 1995).

Ví dụ dự đoán khớp quan sát là sự kiện **character displacement** (phân ly đặc điểm) trên chính Daphne Major. *G. fortis* phân ly kích thước mỏ khỏi loài cạnh tranh *G. magnirostris* 22 năm sau khi loài này đến đảo, khi hai loài cùng làm cạn nguồn thức ăn. Đáp ứng tiến hoá quan sát được là mạnh nhất trong 33 năm nghiên cứu và gần với giá trị dự đoán từ hệ số di truyền cao của kích thước mỏ (Grant & Grant, 2006). Lần này, hướng chọn lọc ngược với năm 1977: kiểu gene gắn với mỏ lớn chịu bất lợi, tức mỏ nhỏ có lợi (Lamichhaney et al., 2016; mục 4.5).

### 4.4. Chọn lọc dao động và tính khó dự đoán

Hai đợt hạn, hai hướng chọn lọc ngược nhau. Sự kiện 1977 vì thế chưa phải xu hướng dài hạn. Trong 30 năm theo dõi (1972–2001), body size và hai đặc điểm của mỏ ở *G. fortis* thay đổi nhiều lần; chọn lọc xảy ra thường xuyên, từ một chiều đến dao động, và trạng thái cuối cùng không thể dự đoán từ đầu (Grant & Grant, 2002). Cũng theo Grant và Grant (2002), tiến hoá dự đoán được trong ngắn hạn nếu biết chọn lọc và di truyền, nhưng khó dự đoán trong dài hạn vì môi trường, thứ quyết định hướng và độ lớn của chọn lọc, biến động khó lường. Chuỗi quan sát kéo dài bốn thập kỷ trên Daphne Major được tổng hợp trong Grant và Grant (2014). Một đợt chọn lọc chỉ là một lát cắt trong chuỗi đó.

### 4.5. Cơ sở di truyền

Haplotype quanh ALX1 gắn với hình dạng mỏ giữa các loài và trong *G. fortis* (Lamichhaney et al., 2015). Một vùng genome chứa HMGA2 biến thiên có hệ thống theo kích thước mỏ giữa các loài; trong đợt hạn gây character displacement nói trên, kiểu gene gắn với mỏ lớn chịu bất lợi chọn lọc mạnh ở *G. fortis*, với hệ số chọn lọc s = 0,59 (Lamichhaney et al., 2016). Ở mức phát triển, mức biểu hiện Bmp4 trong mesenchyme mỏ trên tương quan với mỏ sâu và rộng, và biểu hiện Bmp4 lạc chỗ ở phôi gà làm mỏ biến đổi theo hướng giống *G. magnirostris* (Abzhanov et al., 2004). Tuy vậy, chưa có dữ liệu genotype cho chính đợt chọn lọc 1977, nên không thể nói alen nào đã tăng tần số trong năm đó.

### 4.6. Bài học phương pháp

<div class="callout callout-example">
<p class="callout-title">Bốn thói quen khi phân tích dữ liệu chọn lọc</p>

1. **Đừng đọc chồng lấn thanh sai số như một kiểm định.** Hai 95% CI chồng nhau một phần vẫn có thể ứng với hiệu có ý nghĩa; chồng lấn là tiêu chí bảo thủ (Cumming & Finch, 2005; Schenker & Gentleman, 2001). Hãy tính trực tiếp CI của hiệu, như cột 95% CI trong Bảng 2.
2. **Dùng Welch làm mặc định**, bỏ bước F-test làm cổng (Ruxton, 2006; Delacre et al., 2017).
3. **Báo cáo effect size và CI**, không chỉ p (Nakagawa & Cuthill, 2007). Với tarsus length, g = 0,36 và CI của hiệu nói nhiều hơn câu "không có ý nghĩa".
4. **Khác biệt đơn biến không đồng nghĩa với chọn lọc trực tiếp.** Khi đặc điểm tương quan, dùng selection gradient hoặc logistic regression đa biến (Lande & Arnold, 1983; Janzen & Stern, 1998).

</div>

Ở bộ dữ liệu này, ba thói quen đầu không đổi kết luận; thói quen thứ tư đổi câu chuyện từ "ba đặc điểm quan trọng cho sống sót" thành "kích thước cơ thể là tín hiệu chính, mỏ và cánh đi kèm".

### 4.7. Giới hạn

Mẫu 50:50 chọn theo kết cục, nên các đại lượng phụ thuộc tỷ lệ sống (S, intercept, xác suất sống dự đoán) không áp dụng cho quần thể; chỉ so sánh giữa nhóm và hệ số độ dốc là diễn giải được. Dữ liệu không có tuổi, lãnh thổ hay tình trạng sinh sản; giới tính không được ghi cho mọi cá thể nên không đưa vào mô hình. Bốn đặc điểm chưa gồm beak length và beak width, hai đặc điểm mà nghiên cứu gốc dùng. Kết quả mô phỏng power phụ thuộc các hiệu ứng giả định, chỉ cho biết thứ bậc độ lớn của vấn đề.

## 5. Kết luận

Trong mẫu 100 *G. fortis* của HHMI, body mass, wing length và beak depth khác biệt có ý nghĩa giữa chim chết và chim sống sót qua hạn hán 1977, vững sau Welch t-test, hiệu chỉnh Holm và Mann–Whitney, với effect size từ trung bình đến lớn (g 0,65–0,81). Tarsus length chưa đủ bằng chứng, không phải "không có khác biệt".

Khi các đặc điểm được xét đồng thời, tín hiệu chủ yếu là kích thước cơ thể: body mass giữ gradient β = 0,31 (p = 0,058), còn gradient của beak depth và wing length gần bằng 0. Điều này không mâu thuẫn với nghiên cứu gốc: 50 con mỗi nhóm không đủ power để tách vai trò riêng của mỏ, điều Price và cộng sự (1984) làm được với dữ liệu đầy đủ hơn, gồm nhiều đợt chọn lọc và có cả beak width.

Nếu bạn dạy hoặc học với bộ dữ liệu này, có thể thêm ba bước vào bài thực hành: tính CI của hiệu và Hedges' g, dùng Welch thay cho F-test cộng Student, và chạy một mô hình logistic đa biến.

## Câu hỏi thường gặp

**Hạn hán 1977 giết bao nhiêu chim sẻ trên Daphne Major?** Theo HHMI BioInteractive (2021), hơn 80% trong khoảng 1.200 *G. fortis* trên đảo.

**Selection differential và selection gradient khác nhau thế nào?** Selection differential đo chọn lọc tổng lên một đặc điểm, gồm cả phần "đi theo" các đặc điểm tương quan. Selection gradient đo chọn lọc trực tiếp khi giữ các đặc điểm khác không đổi (Lande & Arnold, 1983). Ở đây beak depth có differential 0,31 nhưng gradient chỉ 0,05.

**Khi nào dùng Welch t-test thay cho Student t-test?** Gần như luôn luôn với hai nhóm độc lập: Welch đúng cả khi phương sai khác nhau, và gần như trùng Student khi phương sai bằng nhau (Ruxton, 2006; Delacre et al., 2017).

**Hai thanh sai số 95% CI chồng nhau có nghĩa là hai nhóm không khác nhau?** Không nhất thiết. Hai khoảng chồng nhau một phần vẫn có thể ứng với một hiệu có ý nghĩa, vì nhìn chồng lấn là cách đánh giá bảo thủ (Cumming & Finch, 2005; Schenker & Gentleman, 2001). Chắc hơn là tính 95% CI của chính hiệu trung bình, như cột thứ ba của Bảng 2.

## Phụ lục: code Python

Đoạn code dưới chạy trên 8 con đầu tiên của mỗi nhóm để bạn thử nhanh. Thay khung dữ liệu bằng đủ 100 con (cột `mass`, `wing`, `tarsus`, `depth`, `surv`), code tái lập Bảng 2 và cột s′, β của Bảng 4.

```python
import numpy as np
import pandas as pd
from scipy import stats

# 8 con đầu tiên của mỗi nhóm trong bộ 100 con (chỉ để chạy thử);
# với dữ liệu thật, đọc cả 100 dòng bằng pd.read_csv(...)
cols = ["mass", "wing", "tarsus", "depth"]
dead = [[14.5, 67.0, 18.0, 8.3], [13.5, 66.0, 18.3, 7.5], [16.44, 64.19, 18.47, 8.0],
        [18.54, 67.19, 19.27, 10.6], [17.44, 70.19, 19.27, 11.2], [16.34, 71.19, 20.27, 9.1],
        [15.74, 67.19, 17.57, 9.5], [16.84, 68.19, 18.17, 10.5]]
surv = [[18.0, 71.0, 20.2, 9.8], [14.0, 67.0, 19.1, 8.5], [18.0, 70.0, 20.2, 10.3],
        [17.5, 68.0, 20.7, 9.9], [15.0, 67.0, 19.0, 8.8], [18.0, 72.0, 19.0, 10.1],
        [14.5, 67.0, 18.0, 8.2], [15.0, 65.0, 18.6, 8.0]]
df = pd.concat([pd.DataFrame(dead, columns=cols).assign(surv=0),
                pd.DataFrame(surv, columns=cols).assign(surv=1)], ignore_index=True)

def compare(a, b):
    """Welch t-test, hiệu trung bình (a - b) kèm 95% CI, và Hedges' g."""
    va, vb, na, nb = a.var(ddof=1), b.var(ddof=1), len(a), len(b)
    se = np.sqrt(va / na + vb / nb)
    df_w = se**4 / ((va / na)**2 / (na - 1) + (vb / nb)**2 / (nb - 1))
    diff = a.mean() - b.mean()
    q = stats.t.ppf(0.975, df_w)
    sp = np.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    g = diff / sp * (1 - 3 / (4 * (na + nb) - 9))
    p = stats.ttest_ind(a, b, equal_var=False).pvalue
    return diff, diff - q * se, diff + q * se, df_w, p, g

def holm(p):
    """Hiệu chỉnh Holm cho một dãy p-value."""
    p = np.asarray(p); order = np.argsort(p); m = len(p)
    adj = np.empty(m); running = 0.0
    for k, i in enumerate(order):
        running = max(running, min(1.0, (m - k) * p[i]))
        adj[i] = running
    return adj

rows = [compare(df.loc[df.surv == 1, c], df.loc[df.surv == 0, c]) for c in cols]
res = pd.DataFrame(rows, index=cols, columns=["diff", "lo", "hi", "df", "p", "g"])
res["p_holm"] = holm(res.p)
print(res.round(3))

# Selection differential s' và selection gradient beta (Lande & Arnold, 1983)
z = (df[cols] - df[cols].mean()) / df[cols].std(ddof=1)
w = df.surv / df.surv.mean()                      # fitness tương đối
s_prime = np.array([np.cov(w, z[c])[0, 1] for c in cols])
P = np.corrcoef(z.values.T)                      # ma trận tương quan = P của z
beta = np.linalg.solve(P, s_prime)               # beta = P^-1 s'
print(pd.DataFrame({"s_prime": s_prime, "beta": beta}, index=cols).round(3))
```

Với 16 con, không đặc điểm nào có ý nghĩa và β đổi dấu thất thường (beak depth −0,28, tarsus length 0,49): bài học của mục 3.7 thu nhỏ. Chạy trên đủ 100 con, code cho đúng các số trong Bảng 2 và Bảng 4.

## Tài liệu tham khảo

- Abzhanov, A., Protas, M., Grant, B. R., Grant, P. R., & Tabin, C. J. (2004). *Bmp4* and morphological variation of beaks in Darwin's finches. *Science, 305*(5689), 1462–1465. https://doi.org/10.1126/science.1098095
- Boag, P. T., & Grant, P. R. (1981). Intense natural selection in a population of Darwin's finches (Geospizinae) in the Galápagos. *Science, 214*(4516), 82–85. https://doi.org/10.1126/science.214.4516.82
- Brown, M. B., & Forsythe, A. B. (1974). Robust tests for the equality of variances. *Journal of the American Statistical Association, 69*(346), 364–367. https://doi.org/10.1080/01621459.1974.10482955
- Cumming, G., & Finch, S. (2005). Inference by eye: Confidence intervals and how to read pictures of data. *American Psychologist, 60*(2), 170–180. https://doi.org/10.1037/0003-066X.60.2.170
- Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92–101. https://doi.org/10.5334/irsp.82
- Grant, P. R., & Grant, B. R. (1995). Predicting microevolutionary responses to directional selection on heritable variation. *Evolution, 49*(2), 241–251. https://doi.org/10.1111/j.1558-5646.1995.tb02236.x
- Grant, P. R., & Grant, B. R. (2002). Unpredictable evolution in a 30-year study of Darwin's finches. *Science, 296*(5568), 707–711. https://doi.org/10.1126/science.1070315
- Grant, P. R., & Grant, B. R. (2006). Evolution of character displacement in Darwin's finches. *Science, 313*(5784), 224–226. https://doi.org/10.1126/science.1128374
- Grant, P. R., & Grant, B. R. (2014). *40 years of evolution: Darwin's finches on Daphne Major Island*. Princeton University Press. https://doi.org/10.1515/9781400851300
- HHMI BioInteractive. (2021). *Evolution in action: Data analysis* [Student handout, version 2, and educator materials]. Howard Hughes Medical Institute. https://www.biointeractive.org/classroom-resources/evolution-action-data-analysis
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70. https://www.jstor.org/stable/4615733
- Janzen, F. J., & Stern, H. S. (1998). Logistic regression for empirical studies of multivariate selection. *Evolution, 52*(6), 1564–1571. https://doi.org/10.1111/j.1558-5646.1998.tb02237.x
- Lamichhaney, S., Berglund, J., Almén, M. S., Maqbool, K., Grabherr, M., Martinez-Barrio, A., Promerová, M., Rubin, C.-J., Wang, C., Zamani, N., Grant, B. R., Grant, P. R., Webster, M. T., & Andersson, L. (2015). Evolution of Darwin's finches and their beaks revealed by genome sequencing. *Nature, 518*(7539), 371–375. https://doi.org/10.1038/nature14181
- Lamichhaney, S., Han, F., Berglund, J., Wang, C., Almén, M. S., Webster, M. T., Grant, B. R., Grant, P. R., & Andersson, L. (2016). A beak size locus in Darwin's finches facilitated character displacement during a drought. *Science, 352*(6284), 470–474. https://doi.org/10.1126/science.aad8786
- Lande, R., & Arnold, S. J. (1983). The measurement of selection on correlated characters. *Evolution, 37*(6), 1210–1226. https://doi.org/10.1111/j.1558-5646.1983.tb00236.x
- Nakagawa, S., & Cuthill, I. C. (2007). Effect size, confidence interval and statistical significance: A practical guide for biologists. *Biological Reviews, 82*(4), 591–605. https://doi.org/10.1111/j.1469-185X.2007.00027.x
- Prentice, R. L., & Pyke, R. (1979). Logistic disease incidence models and case-control studies. *Biometrika, 66*(3), 403–411. https://doi.org/10.1093/biomet/66.3.403
- Price, T. D., Grant, P. R., Gibbs, H. L., & Boag, P. T. (1984). Recurrent patterns of natural selection in a population of Darwin's finches. *Nature, 309*(5971), 787–789. https://doi.org/10.1038/309787a0
- Ruxton, G. D. (2006). The unequal variance t-test is an underused alternative to Student's t-test and the Mann–Whitney U test. *Behavioral Ecology, 17*(4), 688–690. https://doi.org/10.1093/beheco/ark016
- Schenker, N., & Gentleman, J. F. (2001). On judging the significance of differences by examining the overlap between confidence intervals. *The American Statistician, 55*(3), 182–186. https://doi.org/10.1198/000313001317097960
- Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). *Biometrika, 52*(3–4), 591–611. https://doi.org/10.1093/biomet/52.3-4.591
- Welch, B. L. (1947). The generalization of 'Student's' problem when several different population variances are involved. *Biometrika, 34*(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28
