---
title: >-
  Lấy mẫu ngẫu nhiên ước lượng quần thể: công thức cỡ mẫu, khoảng tin cậy và mô
  phỏng
type: article
tags:
  - article
  - biology
  - ecology
  - population-ecology
  - sampling
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Ecology
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Phương pháp lấy mẫu.md
url: /blog/phuong-phap-lay-mau/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
translationUrl: /en/blog/phuong-phap-lay-mau/
translationTitle: >-
  Random Sampling to Estimate Population Size: Sample Size, Confidence
  Intervals, Simulation
description: >-
  Ước lượng kích thước quần thể bằng lấy mẫu ngẫu nhiên: công thức cỡ mẫu, phân
  phối t, hiệu chỉnh quần thể hữu hạn, chỉ số phân tán và code Python.
isIndex: false
---
Ước lượng kích thước quần thể bằng lấy mẫu ngẫu nhiên là đếm cá thể trong một phần các đơn vị mẫu rồi nhân lên, P = x̄·T; công thức n₀ = 4s²/(D²x̄²) cho biết cần đếm bao nhiêu đơn vị. Trong một thí nghiệm 26 cốc chứa đúng 275 con mọt, đếm 10 cốc ước được 317,2 con (+15,3 %), đếm 8 cốc ước được 279,5 con (+1,6 %). Tính đúng bằng phân phối t và hệ số hiệu chỉnh quần thể hữu hạn thì khoảng tin cậy 95 % của mẫu 10 cốc không chứa trung bình thật, còn mô phỏng cho thấy mẫu 8 cốc gần đáp án hơn mẫu 10 cốc chỉ ở 44 % số lần. Bài dành cho sinh viên thực hành sinh thái học và người điều tra côn trùng, động vật đáy hay ô tiêu chuẩn, kèm code Python tính lại mọi con số.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Ước lượng tổng P = x̄·T, luôn báo kèm khoảng tin cậy.
- Mẫu nhỏ, tổng thể nhỏ: khoảng 95 % là x̄ ± t·SE·√(1 − n/T).
- Cỡ mẫu: 4s²/(D²x̄²) nếu D là nửa độ rộng khoảng 95 % theo tỉ lệ x̄; s²/(D²x̄²) nếu D = SE/x̄.
- Một lần lấy mẫu không đủ để so sánh hai cỡ mẫu; cần lặp lại hoặc mô phỏng.

</div>

## 1. Ước lượng kích thước quần thể bằng đơn vị mẫu

Kích thước quần thể là tổng số cá thể của quần thể trong một vùng và thời điểm xác định ([cá thể và quần thể sinh vật](/blog/ca-the-va-quan-the-sinh-vat/)). Ngoài thực địa hầu như không ai đếm hết được. Mọt trong kho thóc, ốc trên bãi triều hay cây con dưới tán rừng đều quá nhiều hoặc quá phân tán. Cách làm chuẩn là chia vùng nghiên cứu thành các đơn vị mẫu (sampling unit) như ô, bẫy, cốc, đếm trong một số đơn vị rồi suy ra tổng (Krebs, 1999; Southwood & Henderson, 2000). Ước lượng chỉ đáng tin khi đơn vị được đếm đại diện cho đơn vị không được đếm. Rút ngẫu nhiên là cách đơn giản nhất để có điều đó.

Một phương pháp lấy mẫu tốt phải đáp ứng ba yêu cầu, mỗi yêu cầu ứng với một khái niệm thống kê. Thủ tục đúng cho ước lượng **không chệch** (unbiased): lấy mẫu nhiều lần thì trung bình các ước lượng bằng giá trị thật. Phương pháp hợp đối tượng cho ước lượng **chính xác** (precise): các lần lấy mẫu cho kết quả gần nhau. Còn mẫu mang nhiều thông tin nhất trong giới hạn thời gian và kinh phí là mẫu **hiệu quả** (efficient). Công thức cỡ mẫu ở mục 2 biến yêu cầu thứ ba thành con số.

Thí nghiệm đếm mọt trong cốc là mô hình thu nhỏ của bài toán thực địa. Có 26 cốc; đếm hết được 275 con, nên trung bình thật μ = 275/26 = 10,577… ≈ 10,58 con mỗi cốc. Ngoài thực địa bạn không bao giờ biết con số này. Ở đây biết, nên có thể chấm điểm từng bước tính.

## 2. Quy trình và công thức

### 2.1. Thiết kế thí nghiệm

Lần 1 rút ngẫu nhiên 10 trong 26 cốc, đếm từng cốc, rồi tính trung bình, phương sai, sai số chuẩn, khoảng tin cậy, ước lượng tổng P và cỡ mẫu cần lấy. Lần 2 rút 8 cốc và tính lại để so sánh hai cỡ mẫu. Dữ liệu chỉ có 18 số đếm, không có số đếm từng cốc của cả 26 cốc, nên mô phỏng ở mục 3.5 dùng quần thể giả định cùng tổng 275 con. Loài mọt chưa được định danh, vì vậy bài chỉ bàn phương pháp.

```mermaid
flowchart TB
    A["Chia vùng thành T đơn vị mẫu"] --> B["Rút ngẫu nhiên n đơn vị và đếm"]
    B --> C["Tính x̄, s², SE"]
    C --> D["Khoảng tin cậy và P = x̄·T"]
    C --> E["Tỉ số s²/x̄: kiểu phân bố"]
    D --> F["Cỡ mẫu cho độ chính xác D"]
    E --> F
    F -->|"chưa đủ thì đếm thêm"| B
```

**Hình 1.** Quy trình lấy mẫu ngẫu nhiên đơn giản để ước lượng kích thước quần thể. Cỡ mẫu tính từ mẫu thử chỉ là ước lượng; chưa đủ thì đếm thêm.

### 2.2. Đặc trưng mẫu

Trung bình mẫu x̄ = Σx/n. Phương sai mẫu có hai cách viết tương đương:

$$s^2 = \frac{\sum x_i^2 - \left(\sum x_i\right)^2/n}{n-1} = \frac{\sum (x_i - \bar{x})^2}{n-1}$$

Cách thứ nhất tiện khi cộng tay nhưng dễ sai hơn nhiều (mục 3.2). Mẫu số n − 1 dùng cho mọi cỡ mẫu khi s² ước lượng phương sai tổng thể; không có ngưỡng 30 hay 50 nào để đổi sang chia n ([đặc trưng thống kê mẫu](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). Sai số chuẩn SE = √(s²/n). Ước lượng tổng P = Q·T, với Q = x̄ và T là tổng số đơn vị. Vì biết tổng thật, tính được sai số tương đối SS = (P − 275)/275 × 100 %.

### 2.3. Công thức cỡ mẫu và hai định nghĩa của D

Công thức cỡ mẫu suy ra từ khoảng tin cậy. Muốn nửa độ rộng khoảng 95 % không vượt quá tỉ lệ D của trung bình:

$$1{,}96 \cdot \frac{s}{\sqrt{n}} \le D\,\bar{x} \;\Rightarrow\; n \ge \frac{1{,}96^2\, s^2}{D^2\, \bar{x}^2} \approx \frac{4\, s^2}{D^2\, \bar{x}^2}$$

Bài gọi vế phải là n₀, cỡ mẫu khi coi tổng thể là vô hạn. Hệ số 4 là 1,96² = 3,84 làm tròn. Với D = 0,4, 4/0,16 = 25 nên n₀ = 25s²/x̄². Nghĩa là bạn chấp nhận khoảng 95 % rộng ± 40 % quanh trung bình: với x̄ = 12 con, khoảng có thể trải từ 7 đến 17 con.

Tài liệu lấy mẫu côn trùng thường định nghĩa độ chính xác khác: D = SE/x̄ (Soto-Rojas et al., 2021), khi đó n = s²/(D²x̄²), không có hệ số 4. Vì nửa độ rộng xấp xỉ 2·SE, D = 0,4 theo nửa độ rộng tương đương khoảng D = 0,2 theo SE/x̄. Gặp một con số D, việc đầu tiên là xem nó được định nghĩa theo cách nào.

### 2.4. Phân phối t và hệ số hiệu chỉnh quần thể hữu hạn

Giá trị 1,96 đúng khi biết phương sai tổng thể hoặc n lớn. Khi phương sai ước lượng từ chính mẫu nhỏ, dùng phân vị t với n − 1 bậc tự do: 2,262 khi n = 10 và 2,365 khi n = 8. Khoảng t vì thế rộng hơn khoảng z 15–20 %.

Công thức SE = √(s²/n) giả định tổng thể vô hạn. Khi rút không hoàn lại từ T đơn vị, phương sai của x̄ nhỏ hơn, và SE nhân thêm hệ số hiệu chỉnh quần thể hữu hạn (finite population correction, FPC) √(1 − n/T) (Cochran, 1977). Một số sách viết √((T − n)/(T − 1)); với n/T nhỏ, hai dạng gần như bằng nhau. Với 10/26 hệ số là 0,784; với 8/26 là 0,832. Quy tắc kinh nghiệm là dùng FPC khi lấy hơn 5 % tổng thể (Holmes et al., 2023). Ở đây lấy 31–38 %, nên bỏ FPC làm khoảng rộng thêm 20–28 %. Khi thiết kế, cỡ mẫu có hiệu chỉnh là n = n₀/(1 + n₀/T), với n₀ tính cho tổng thể vô hạn (Cochran, 1977).

### 2.5. Chỉ số phân tán

Cỡ mẫu phụ thuộc s², mà s² lại phụ thuộc cách cá thể phân bố giữa các đơn vị. Nếu mỗi con mọt vào cốc một cách độc lập và ngẫu nhiên, số đếm theo phân bố Poisson và phương sai xấp xỉ trung bình. Tỉ số I = s²/x̄ (index of dispersion) xấp xỉ 1 gợi ý phân bố ngẫu nhiên, nhỏ hơn 1 gợi ý phân bố đều, lớn hơn 1 gợi ý tụ đám (Elliott, 1977; Green, 1966). Để kiểm định, thống kê (n − 1)s²/x̄ được so với phân phối χ² có n − 1 bậc tự do, hai phía (NIST/SEMATECH, n.d.); cách đọc giá trị p xem ở [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

**Bảng 1.** Các công thức dùng trong bài

| Đại lượng | Công thức | Dùng khi |
| --- | --- | --- |
| Phương sai | Σ(x − x̄)²/(n − 1) | mọi n |
| Khoảng z | x̄ ± 1,96·SE | n lớn |
| Khoảng t | x̄ ± t·SE | n nhỏ |
| Hiệu chỉnh hữu hạn | SE·√(1 − n/T) | n/T > 5 % |
| Cỡ mẫu, D nửa độ rộng | n₀ = 4s²/(D²x̄²) | thiết kế |
| Cỡ mẫu, D = SE/x̄ | s²/(D²x̄²) | thiết kế |
| Cỡ mẫu có FPC | n₀/(1 + n₀/T) | T nhỏ |
| Chỉ số phân tán | (n − 1)s²/x̄ so với χ²(n − 1) | kiểu phân bố |

## 3. Kết quả trên 26 cốc mọt

### 3.1. Số liệu và đặc trưng mẫu

**Bảng 2.** Số mọt trong các cốc được đếm

| Lần | Số đếm x_i | n | Σx | Σx² |
| --- | --- | --- | --- | --- |
| 1 | 11, 13, 15, 9, 16, 12, 10, 11, 16, 9 | 10 | 122 | 1554 |
| 2 | 12, 7, 10, 11, 9, 13, 11, 13 | 8 | 86 | 954 |

Lần 1: x̄ = 12,2; s² = (1554 − 122²/10)/9 = (1554 − 1488,4)/9 = 7,29; SE = 0,854; P = 12,2 × 26 = 317,2 con, cao hơn tổng thật 15,3 %. Lần 2: x̄ = 10,75; s² = (954 − 924,5)/7 = 4,21; SE = 0,726; P = 279,5 con, cao hơn 1,6 %. Chỉ nhìn ước lượng điểm, lần 2 có vẻ tốt hơn hẳn. Các mục sau kiểm tra lại nhận định đó.

### 3.2. Phương sai nhạy với lỗi cộng đến mức nào

Tử số của s² theo công thức tính nhanh là hiệu của hai số lớn gần nhau: 1554 − 1488,4 = 65,6, chỉ bằng 4 % của Σx². Vì vậy lệch 1 % ở Σx² (khoảng 15,5 đơn vị) làm tử số tăng 24 %. Bảng 3 cho thấy lỗi lan đi đâu.

**Bảng 3.** Độ nhạy của kết quả lần 1 với sai số khi cộng Σx² (x̄ = 12,2)

| Σx² | s² | n₀ (D = 0,4) | I = s²/x̄ | Khoảng z 95 % |
| --- | --- | --- | --- | --- |
| 1554 (đúng) | 7,29 | 1,22 | 0,60 | (10,53; 13,87) |
| +1 % | 9,02 | 1,51 | 0,74 | (10,34; 14,06) |
| +5 % | 15,92 | 2,67 | 1,31 | (9,73; 14,67) |
| +10 % | 24,56 | 4,12 | 2,01 | (9,13; 15,27) |
| +20 % | 41,82 | 7,02 | 3,43 | (8,19; 16,21) |

Một lỗi cộng kéo theo ba hệ quả. n₀ tỉ lệ thuận với s², nên lệch 20 % ở Σx² làm s² gấp 5,7 lần và cỡ mẫu "cần lấy" từ khoảng 1 thành 7 cốc. Chỉ số phân tán vượt 1 từ mức lệch 5 %, dẫn tới kết luận sai rằng mọt tụ đám. Khoảng tin cậy cũng rộng ra, giá trị thật nằm thoải mái bên trong, và phương pháp trông như đã đạt. Cách phòng là tính s² bằng công thức độ lệch, hoặc bằng máy rồi so với kết quả cộng tay. Ở đây Σ(x − x̄)² = 65,6, khớp với 1554 − 1488,4.

### 3.3. Bốn cách tính khoảng tin cậy

**Bảng 4.** Khoảng 95 % cho μ theo bốn cách tính (μ thật = 10,58)

| Cách tính | Lần 1 (n = 10) | Chứa μ? | Lần 2 (n = 8) | Chứa μ? |
| --- | --- | --- | --- | --- |
| z | (10,53; 13,87) | có, sát mép | (9,33; 12,17) | có |
| t | (10,27; 14,13) | có | (9,03; 12,47) | có |
| z + FPC | (10,89; 13,51) | không | (9,57; 11,93) | có |
| t + FPC | (10,68; 13,72) | không | (9,32; 12,18) | có |

Lần 2 chứa μ theo cả bốn cách. Lần 1 thì kết luận đổi theo cách tính. Khoảng z chỉ hơn mép dưới 0,05 con mỗi cốc; khoảng t rộng hơn nên chứa μ chắc hơn. Còn với t + FPC, cách hợp lý nhất khi đã đếm 38 % tổng thể, khoảng (10,68; 13,72) **không chứa** μ = 10,58. Quy ra tổng số mọt, khoảng này là 278–357 con, không chứa 275.

Khoảng 95 % trượt giá trị thật không có nghĩa là phép tính sai: về lý thuyết, 5 % số khoảng sẽ trượt. Nhưng đó là tín hiệu rằng mẫu 10 cốc này cho trung bình cao bất thường. Cũng vì giá trị thật nằm sát mép, chữ số làm tròn có thể quyết định kết luận: 275/26 = 10,5769…, làm tròn đúng là 10,58.

### 3.4. Kiểu phân bố: tỉ số phương sai/trung bình và định luật Taylor

I = 0,60 ở lần 1 và 0,39 ở lần 2. Cả hai nghiêng về phân bố đều, nhưng kiểm định chưa đủ bằng chứng. Lần 1: (n − 1)I = 5,38 với 9 bậc tự do, khoảng chấp nhận 95 % là (2,70; 19,02), xác suất tích luỹ phía dưới 0,20 (p hai phía ≈ 0,40). Lần 2: 2,74 với 7 bậc tự do, xác suất tích luỹ phía dưới 0,09 (p hai phía ≈ 0,18). Cả hai không bác bỏ phân bố ngẫu nhiên ở mức 5 %. Với 8–10 đơn vị, kiểm định có lực thấp. Kết luận đúng mức là "phù hợp với phân bố ngẫu nhiên", không phải "mọt phân bố đều".

Ngoài thực địa, kiểu phân bố quyết định phần lớn chi phí lấy mẫu. Taylor (1961) nhận thấy ở nhiều quần thể, phương sai tăng theo luỹ thừa của trung bình, s² = a·x̄^b, và coi b là chỉ số về mức tụ đám của loài. Thay vào công thức với D = SE/x̄ được n = a·x̄^(b−2)/D². Với b = 1 (như Poisson), cỡ mẫu giảm nhanh khi mật độ tăng; với b = 2, cỡ mẫu không đổi theo mật độ. Ở nhiều quần thể côn trùng b lớn hơn 1, tức là có tụ đám ở các mức khác nhau (Taylor, 1984). Hình 2 chỉ minh hoạ công thức, không phải số liệu đo. Muốn ước lượng a và b, bạn cần nhiều cặp (x̄, s²) ở các mật độ khác nhau.

![Số đơn vị mẫu cần đếm theo mật độ trung bình khi s² = a·x̄^b](/vault-assets/bv-02-phuong-phap-lay-mau-3-42e5200c.webp)

**Hình 2.** Số đơn vị mẫu cần đếm theo mật độ trung bình khi s² = a·x̄^b. Đường lý thuyết với a = 1, D = SE/x̄ = 0,25; trục tung thang log.

### 3.5. Mô phỏng lấy mẫu lặp: mẫu 8 cốc "tốt hơn" thật hay chỉ là may?

Một lần lấy mẫu chỉ cho một điểm. Muốn biết một cỡ mẫu tốt đến đâu, bạn cần phân bố của ước lượng qua rất nhiều lần lấy mẫu. Dùng máy tính lấy mẫu lặp để thấy phân bố lấy mẫu là ý tưởng nền của resampling và bootstrap (Efron, 1979; Efron & Tibshirani, 1993). Khác bootstrap, mô phỏng ở đây không lấy mẫu lại từ dữ liệu đã có mà từ quần thể giả định tự tạo, nên biết trước đáp án.

Mỗi lần lặp tạo một quần thể mới, theo một trong hai kiểu. Quần thể A (ngẫu nhiên): 275 con phân vào 26 cốc theo phân bố đa thức (multinomial) xác suất bằng nhau, tương đương Poisson có điều kiện tổng. Quần thể B (tụ đám): xác suất mỗi cốc lấy từ phân bố Dirichlet tham số 2, tương đương nhị thức âm có điều kiện tổng, chỉ số phân tán trung bình 6,1. Từ mỗi quần thể rút không hoàn lại 10 cốc và, độc lập, 8 cốc; lặp 20.000 lần, seed 2026.

![Phân bố của P = x̄·26 với mẫu 10 và 8 cốc, 20.000 lần mô phỏng trên quần thể A (giả định ngẫu nhiên)](/vault-assets/bv-02-phuong-phap-lay-mau-1-1b89ceab.webp)

**Hình 3.** Phân bố của P = x̄·26 với mẫu 10 và 8 cốc, 20.000 lần mô phỏng trên quần thể A (giả định ngẫu nhiên). Đường liền: tổng thật 275; đường đứt: hai ước lượng thực tế.

Hai phân bố gần như chồng lên nhau. Trên quần thể A, xác suất mẫu 8 cốc cho trung bình gần μ hơn mẫu 10 cốc là 0,44. Tức là ở khoảng 44 % số lần mẫu nhỏ hơn "thắng", thuần tuý do may rủi. Một lần lặp không chứng minh được 8 cốc tốt hơn; về kỳ vọng, mẫu 10 cốc luôn chính xác hơn mẫu 8 cốc từ cùng quần thể. Ước lượng 279,5 nằm giữa phân bố, còn 317,2 nằm ở đuôi phải. Trung bình 10 cốc từ 12,2 trở lên chỉ xảy ra ở 2,7 % số lần trên quần thể A, nhưng ở 21,5 % trên quần thể tụ đám B.

![Tỉ lệ khoảng 95 % chứa μ (độ phủ, coverage) theo cỡ mẫu, bốn cách tính, 10.000 lần mô phỏng mỗi cỡ mẫu](/vault-assets/bv-02-phuong-phap-lay-mau-2-3e94d423.webp)

**Hình 4.** Tỉ lệ khoảng 95 % chứa μ (độ phủ, coverage) theo cỡ mẫu, bốn cách tính, 10.000 lần mô phỏng mỗi cỡ mẫu. Panel A: quần thể giả định ngẫu nhiên; panel B: quần thể giả định tụ đám. Đường ngang: mức 95 %.

Trên quần thể ngẫu nhiên với n = 10 (lượt chạy riêng 20.000 lần), độ phủ là 0,965 cho z, 0,982 cho t, 0,918 cho z + FPC và 0,950 cho t + FPC. Chỉ t + FPC giữ quanh 95 % ở mọi n từ 3 đến 20. Khoảng t không FPC rộng quá mức cần, càng rộng khi n/T tăng; ở n = 20 gần như mọi khoảng chứa μ. Khoảng z quá hẹp khi n nhỏ (khoảng 82 % ở n = 3) và chỉ "đúng" quanh n = 8 nhờ hai sai số triệt tiêu nhau. Trên quần thể tụ đám B, mọi cách đều kém hơn khi n nhỏ; t + FPC cho 0,93 ở n = 10, dưới danh nghĩa nhưng vẫn gần nhất. Với tổng thể nhỏ và mẫu nhỏ, hãy dùng t + FPC. Và nhớ rằng khi quần thể tụ đám, 95 % danh nghĩa có thể chỉ còn 92–93 %.

### 3.6. Cỡ mẫu theo độ chính xác mong muốn

Bảng 5 tính cỡ mẫu từ số liệu lần 1, với D là nửa độ rộng khoảng 95 % theo tỉ lệ x̄. Cột cuối là số nguyên n nhỏ nhất thoả t(0,975; n − 1)·SE·√(1 − n/T) ≤ D·x̄, tức dùng đúng t thay cho số 2.

**Bảng 5.** Cỡ mẫu theo D (s² = 7,29; x̄ = 12,2; T = 26)

| D (nửa độ rộng) | ≈ D = SE/x̄ | n₀ | Có FPC | t + FPC |
| --- | --- | --- | --- | --- |
| 0,4 | 0,2 | 1,22 | 1,17 | 4 |
| 0,2 | 0,1 | 4,90 | 4,12 | 7 |
| 0,1 | 0,05 | 19,59 | 11,17 | 13 |

Bảng 5 cho thấy hai điều. Thứ nhất, công thức với hệ số 4 đánh giá thấp cỡ mẫu khi n rất nhỏ, vì t với 1–3 bậc tự do lớn hơn 2 nhiều (t(0,975; 1) = 12,7; t(0,975; 3) = 3,18). Với D = 0,4, công thức cho 1,22 cốc, nhưng để khoảng t + FPC thật sự hẹp hơn ± 40 % thì cần 4 cốc.

Thứ hai, D = 0,4 là mức rất lỏng, tương đương D = SE/x̄ khoảng 0,2. Các kế hoạch lấy mẫu côn trùng thường đặt D = SE/x̄ từ 0,10 đến 0,25. Soto-Rojas et al. (2021) dẫn Southwood rằng D = 0,25 đã cho kế hoạch có độ chính xác chấp nhận được trong nhiều nghiên cứu quần thể chân khớp. Muốn khoảng 95 % chỉ rộng ± 10 % thì phải đếm 13 trong 26 cốc, tức một nửa tổng thể. Đó là cái giá của độ chính xác.

## 4. Thảo luận

### 4.1. Bảy sai lầm thường gặp khi tính cỡ mẫu

1. **Cộng tay Σx² rồi dùng công thức tính nhanh.** Lệch 1 % ở Σx² làm s² tăng 24 % (Bảng 3). Tính bằng công thức độ lệch hoặc bằng máy.
2. **Dùng 1,96 khi n nhỏ.** Với n = 10, t = 2,262; khoảng z ở n = 3 chỉ phủ khoảng 82 % (Hình 4).
3. **Quên hệ số hiệu chỉnh hữu hạn.** Đếm 10/26 cốc là 38 % tổng thể; bỏ FPC làm khoảng rộng thêm 28 % (n = 10) và độ phủ lên 98 %.
4. **Hiểu sai D.** D = 0,4 theo nửa độ rộng ≈ D = 0,2 theo SE/x̄. Ghi rõ định nghĩa khi báo cáo.
5. **Tin công thức xấp xỉ khi cỡ mẫu tính ra rất nhỏ.** n₀ = 1,22 không có nghĩa 1–2 cốc là đủ; với t + FPC cần 4. Luôn làm tròn lên và kiểm tra bằng t.
6. **Kết luận từ một lần lặp.** Mẫu 8 cốc thắng mẫu 10 cốc ở 44 % số lần mô phỏng.
7. **Chọn đơn vị mẫu "trông nhiều".** Rút bằng số ngẫu nhiên, không bằng mắt.

Thêm một lưu ý: s² dùng để tính cỡ mẫu cũng là ước lượng từ mẫu thử và dao động mạnh khi n = 10. Cỡ mẫu tính ra vì thế chỉ là mức tối thiểu.

### 4.2. Vì sao mẫu 10 cốc cho trung bình cao?

Kết quả như lần 1 chỉ xảy ra khoảng 2,7 % số lần nếu mọt phân bố ngẫu nhiên và cốc được rút thật sự ngẫu nhiên. Có ba cách giải thích, và dữ liệu hiện có không phân biệt được chúng. Một là chệch chọn mẫu (selection bias): chọn cốc bằng tay dễ nghiêng về cốc nhìn thấy nhiều mọt, hoặc cốc ở gần. Hai là mọt phân bố không đều; trên quần thể tụ đám, kết quả này xảy ra ở 21,5 % số lần, dù chỉ số phân tán của chính mẫu lần 1 lại nhỏ hơn 1. Ba là may rủi: sự kiện xác suất 2,7 % vẫn xảy ra.

Hai thói quen giúp loại bớt khả năng. Đánh số cốc từ 1 đến 26, rút bằng bộ sinh số ngẫu nhiên (ví dụ `random.sample(range(1, 27), 10)` trong Python) và ghi lại số cốc. Ghi rõ lần sau rút từ đủ 26 cốc hay từ các cốc chưa đếm: nếu rút từ phần còn lại, hai mẫu không độc lập.

### 4.3. Kiểu phân bố quyết định chi phí lấy mẫu

Trong thí nghiệm cốc, s² nhỏ hơn x̄ nên vài cốc là đủ. Ngoài tự nhiên thì khác: côn trùng, động vật đáy và cây con thường tụ đám, s² lớn hơn x̄ nhiều lần và số đơn vị cần đếm tăng theo (Elliott, 1977; Taylor, 1984). Panel B của Hình 4 cho thấy thêm một cái giá: với quần thể tụ đám, khoảng tin cậy tính đúng vẫn phủ dưới mức danh nghĩa khi mẫu nhỏ. Kuno (1969) đề xuất lấy mẫu tuần tự (sequential sampling): đếm từng đơn vị và dừng khi đạt độ chính xác cố định. Phương pháp này cũng dựa trên quan hệ phương sai–trung bình, nhưng là quan hệ suy từ hồi quy mean crowding theo mật độ trung bình, không phải định luật Taylor.

### 4.4. Từ cốc mọt đến ô tiêu chuẩn ngoài thực địa

Ô tiêu chuẩn (quadrat) ở rừng ngập mặn hay bãi triều dùng đúng logic này: đếm trong ô, lấy trung bình, nhân với tổng diện tích chia diện tích ô ([ô tiêu chuẩn ở rừng ngập mặn Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/), [thực tập thực địa ở Cát Bà](/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)). Có ba khác biệt. Thứ nhất, ngoài thực địa không biết đáp án, nên khoảng tin cậy là thứ duy nhất cho biết ước lượng tin được đến đâu. Thứ hai, số ô có thể đặt thường rất lớn so với số ô đếm, nên FPC xấp xỉ 1; hệ số này quan trọng chủ yếu với tổng thể nhỏ, khép kín như một dãy cốc hay một ao nhỏ. Thứ ba, kích thước ô ảnh hưởng trực tiếp đến s². Ô quá nhỏ so với kích thước đám làm nhiều ô bằng 0 và s² tăng vọt.

### 4.5. Báo cáo kết quả

Chỉ báo 317 con là chưa đủ. Cách báo tốt hơn: P = 317 con (khoảng 95 %: 278–357; t + FPC; n = 10/26 cốc). Cumming et al. (2007) nhấn mạnh rằng thanh sai số (error bar) và khoảng tin cậy phải nói rõ là gì (độ lệch chuẩn, sai số chuẩn hay khoảng tin cậy) và cỡ mẫu bao nhiêu. Với bài lấy mẫu, ghi thêm cách rút mẫu, có dùng FPC không và D định nghĩa theo cách nào.

Phân tích này có giới hạn. Chỉ có 18 số đếm, nên mô phỏng dựa trên quần thể giả định và phụ thuộc giả định đó. Loài mọt chưa định danh. Kiểm định kiểu phân bố với 8–10 đơn vị chỉ có giá trị minh hoạ.

## 5. Kết luận

Hai ước lượng 317,2 con (+15,3 %) và 279,5 con (+1,6 %) đều nằm trong biến thiên ngẫu nhiên của lấy mẫu. Một lần lặp không đủ để nói 8 cốc tốt hơn 10 cốc; mô phỏng cho thấy mẫu nhỏ hơn "thắng" ở 44 % số lần chỉ nhờ may rủi. Với phương sai tính đúng, D = 0,4 cần khoảng 1–2 cốc theo công thức xấp xỉ nhưng 4 cốc khi dùng t và FPC; muốn khoảng 95 % chỉ rộng ± 10 % phải đếm 13 trong 26 cốc. Khoảng t + FPC của mẫu 10 cốc không chứa trung bình thật. Điều đó gợi ý mẫu này lệch cao do may rủi, do cách chọn cốc hoặc do mọt phân bố không đều.

Trong lần lấy mẫu đếm tiếp theo, bạn làm ba việc: tính s² bằng máy hoặc công thức độ lệch; dùng t và FPC khi mẫu nhỏ, tổng thể nhỏ; lặp lại hoặc mô phỏng trước khi kết luận về cỡ mẫu.

## Câu hỏi thường gặp

**Phương sai mẫu chia cho n hay n − 1?** Chia cho n − 1 khi s² ước lượng phương sai tổng thể, với mọi cỡ mẫu. Chỉ chia cho n khi dữ liệu là toàn bộ tổng thể.

**Công thức cho cỡ mẫu dưới 2 thì lấy mấy đơn vị?** Ít nhất 2 để tính được phương sai, rồi kiểm tra lại bằng t: với số liệu ở đây, D = 0,4 cần 4 cốc.

**Khi nào bỏ qua hệ số hiệu chỉnh hữu hạn?** Khi n/T dưới khoảng 5 %, hệ số gần bằng 1 (Holmes et al., 2023).

## 6. Phụ lục: code tái lập

Đoạn code dưới đây tính lại Bảng 2–5 từ 18 số đếm, chạy mô phỏng trên quần thể giả định ngẫu nhiên với seed cố định, và xuất bảng tóm tắt ra file CSV để mở bằng Excel. Cần Python 3 với numpy, pandas và scipy. Đổi `lan1`, `lan2`, `T` và `TOTAL` để dùng cho số liệu khác; nếu không biết tổng thật, bỏ các dòng tính `SS_%` và phần so sánh với μ.

```python
import numpy as np
import pandas as pd
from scipy import stats

T, TOTAL = 26, 275                      # số cốc, tổng số mọt thật
mu = TOTAL / T
lan1 = [11, 13, 15, 9, 16, 12, 10, 11, 16, 9]
lan2 = [12, 7, 10, 11, 9, 13, 11, 13]

def tom_tat(x):
    x = np.array(x); n = len(x)
    m, s2 = x.mean(), x.var(ddof=1)     # ddof=1: chia cho n − 1
    se, f = np.sqrt(s2 / n), np.sqrt(1 - n / T)
    t = stats.t.ppf(0.975, n - 1)
    return {"n": n, "sum_x": x.sum(), "sum_x2": (x**2).sum(), "mean": m,
            "s2": s2, "SE": se, "P": m * T, "SS_%": (m * T - TOTAL) / TOTAL * 100,
            "z_lo": m - 1.96*se, "z_hi": m + 1.96*se,
            "t_lo": m - t*se, "t_hi": m + t*se,
            "tFPC_lo": m - t*se*f, "tFPC_hi": m + t*se*f,
            "I": s2 / m, "chi2": (n - 1) * s2 / m,
            "p_duoi": stats.chi2.cdf((n - 1) * s2 / m, n - 1)}

bang = pd.DataFrame([tom_tat(lan1), tom_tat(lan2)], index=["lan1", "lan2"])
print(bang.round(3).T)

# Cỡ mẫu theo D (D = nửa độ rộng khoảng 95% chia cho trung bình)
m, s2 = bang.loc["lan1", "mean"], bang.loc["lan1", "s2"]
for D in [0.4, 0.2, 0.1]:
    n0 = 4 * s2 / (D * m) ** 2
    n_fpc = n0 / (1 + n0 / T)
    n_t = next(k for k in range(2, T + 1)
               if stats.t.ppf(0.975, k - 1) * np.sqrt(s2 / k * (1 - k / T)) <= D * m)
    print(f"D={D}: n0={n0:.2f}  có FPC={n_fpc:.2f}  t + FPC (số nguyên)={n_t}")

# Mô phỏng: quần thể giả định, 275 con phân ngẫu nhiên vào 26 cốc
rng = np.random.default_rng(2026)
gan_hon, cao = 0, 0
for _ in range(20000):
    pop = rng.multinomial(TOTAL, np.full(T, 1 / T))
    a = rng.choice(pop, 10, replace=False).mean()
    b = rng.choice(pop, 8, replace=False).mean()
    gan_hon += abs(b - mu) < abs(a - mu)
    cao += a >= 12.2
print("P(mẫu 8 gần μ hơn mẫu 10) =", gan_hon / 20000)
print("P(x̄ của 10 cốc ≥ 12,2) =", cao / 20000)
bang.to_csv("lay_mau_mot.csv")         # mở bằng Excel
```

Kết quả chính khi chạy:

```text
D=0.4: n0=1.22  có FPC=1.17  t + FPC (số nguyên)=4
D=0.2: n0=4.90  có FPC=4.12  t + FPC (số nguyên)=7
D=0.1: n0=19.59  có FPC=11.17  t + FPC (số nguyên)=13
P(mẫu 8 gần μ hơn mẫu 10) = 0.4391
P(x̄ của 10 cốc ≥ 12,2) = 0.02715
```

Muốn mô phỏng quần thể tụ đám như panel B của Hình 4, thay dòng tạo `pop` bằng `rng.multinomial(TOTAL, rng.dirichlet(np.full(T, 2.0)))`. Tham số 2 càng nhỏ thì mọt càng tụ đám.

## Tài liệu tham khảo

- Cochran, W. G. (1977). *Sampling techniques* (3rd ed.). Wiley.
- Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology, 177*(1), 7–11. https://doi.org/10.1083/jcb.200611141
- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26. https://doi.org/10.1214/aos/1176344552
- Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
- Elliott, J. M. (1977). *Some methods for the statistical analysis of samples of benthic invertebrates* (2nd ed.). Freshwater Biological Association.
- Green, R. H. (1966). Measurement of non-randomness in spatial distributions. *Researches on Population Ecology, 8*(1), 1–7. https://doi.org/10.1007/BF02524740
- Holmes, A., Illowsky, B., & Dean, S. (2023). *Introductory business statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-business-statistics-2e/pages/7-4-finite-population-correction-factor
- Krebs, C. J. (1999). *Ecological methodology* (2nd ed.). Benjamin/Cummings.
- Kuno, E. (1969). A new method of sequential sampling to obtain the population estimates with a fixed level of precision. *Researches on Population Ecology, 11*(2), 127–136. https://doi.org/10.1007/BF02936264
- NIST/SEMATECH. (n.d.). Poisson dispersion test. In *Dataplot reference manual*. National Institute of Standards and Technology. https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/poisdisp.htm
- Soto-Rojas, L., Rodríguez-Leyva, E., Bautista-Martínez, N., Ruíz-Galván, I., & García-Palacios, D. (2021). Sequential and binomial sampling plans to estimate *Thrips tabaci* population density on onion. *Insects, 12*(4), 331. https://doi.org/10.3390/insects12040331
- Southwood, T. R. E., & Henderson, P. A. (2000). *Ecological methods* (3rd ed.). Blackwell Science.
- Taylor, L. R. (1961). Aggregation, variance and the mean. *Nature, 189*(4766), 732–735. https://doi.org/10.1038/189732a0
- Taylor, L. R. (1984). Assessing and interpreting the spatial distributions of insect populations. *Annual Review of Entomology, 29*, 321–357. https://doi.org/10.1146/annurev.en.29.010184.001541
