---
title: >-
  Sai số và độ không đảm bảo đo theo GUM: đo g bằng rơi tự do, áp dụng cho Sinh
  học
type: article
tags:
  - article
  - university-courses
  - physics
  - metrology
  - measurement-uncertainty
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 03 - Vật lý.md
url: /blog/vat-ly-dai-cuong-co-nhiet-dien-quang/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 3
translationUrl: /en/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/
translationTitle: 'Measurement Uncertainty with the GUM: Free-Fall g and Biology Lab Reports'
description: >-
  Tính độ không đảm bảo loại A, loại B và lan truyền theo GUM qua ví dụ đo g
  bằng rơi tự do, rồi áp dụng cho báo cáo enzyme: SD, SE, U và hệ số phủ k.
isIndex: false
---
Muốn viết đúng "kết quả ± sai số" trong báo cáo thí nghiệm, bạn cần ba công cụ của Hướng dẫn biểu thị độ không đảm bảo đo (GUM, JCGM 100:2008): đánh giá loại A bằng $s/\sqrt n$, đánh giá loại B bằng $a/\sqrt3$ và luật lan truyền cộng bình phương (Joint Committee for Guides in Metrology [JCGM], 2008a). Khi đo gia tốc trọng trường bằng rơi tự do, $g = 2h/t^2$, số mũ 2 khiến thời gian chiếm gần hết phương sai: 10 lần thả mô phỏng từ 1,000 m cho $g = 9{,}711$ m/s², độ không đảm bảo chuẩn 0,024 m/s², thời gian góp 98,6 %. Kết quả lệch khỏi trọng lực chuẩn GRS80 ở vĩ độ Hà Nội (9,787 m/s²) hơn ba lần độ không đảm bảo chuẩn. Chính phép so sánh đó làm lộ một trễ kích hoạt 2 ms mà con số ± không tự chứa được. Bài viết cho sinh viên Sinh học, Y dược đang làm báo cáo thực hành: đi qua 6 bước trên ví dụ $g$, rồi áp dụng cho amylase và lipase.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Sai số (kết quả trừ giá trị thật) không biết được; độ không đảm bảo thì tính được.
- Loại A: $u(\bar q) = s/\sqrt n$, bậc tự do $n - 1$. Loại B: chỉ biết cận $\pm a$ thì $u = a/\sqrt3$; độ phân giải $\delta x$ thì $u \approx 0{,}29\,\delta x$.
- Tích luỹ thừa $y = c\,x_1^{p_1}x_2^{p_2}\cdots$: cộng bình phương các $p_i\,u(x_i)/x_i$.
- Báo cáo $y \pm U$ kèm $k$; chỉ có 3 lần lặp thì $k$ cho 95 % là 4,30, không phải 2.
- $\pm U$ chỉ chứa nguồn đã liệt kê; so với giá trị tham chiếu để bắt sai số hệ thống.

</div>

## 1. Sai số, độ không đảm bảo và những từ hay bị dùng lẫn

**Sai số (error)** theo GUM là kết quả đo trừ giá trị thật của đại lượng đo (JCGM, 2008a, B.2.19). Từ điển đo lường quốc tế VIM viết lại thành giá trị đo trừ **giá trị tham chiếu** (JCGM, 2012, 2.16). **Độ không đảm bảo đo (measurement uncertainty)** là tham số không âm mô tả độ phân tán của các giá trị gán cho đại lượng đo, dựa trên thông tin đang có (JCGM, 2012, 2.26). Sai số là một con số cụ thể nhưng không biết được. Độ không đảm bảo là bề rộng của vùng mà giá trị được tin là nằm trong, và nó tính được.

Với **sai số hệ thống (systematic error)** và **sai số ngẫu nhiên (random error)**, GUM có cách xử lý riêng. Một hiệu ứng hệ thống đã biết, như điểm 0 của cân lệch 0,02 g, phải được **hiệu chính (correction)**: trừ đi 0,02 g. Chỉ phần còn không chắc của phép hiệu chính mới đi vào độ không đảm bảo (JCGM, 2008a, 3.2). Độ phân giải của dụng cụ thì không có gì để trừ: giá trị thật nằm đâu đó trong một vạch chia, nên đó là một thành phần độ không đảm bảo, đánh giá theo loại B (mục 4).

**Loại A (Type A)** và **loại B (Type B)** là hai *cách đánh giá*, không phải hai *loại sai số* (JCGM, 2008a, 3.3.4). Loại A dùng thống kê trên các lần đo lặp, loại B dùng mọi thông tin khác. Cả hai đều cho ra một độ không đảm bảo chuẩn (standard uncertainty), tức một độ lệch chuẩn.

Ba từ còn lại mô tả chất lượng phép đo: **độ chụm (precision)** là mức gần nhau của các lần đo lặp, **độ đúng (trueness)** là mức gần của trung bình vô hạn lần đo với giá trị tham chiếu, **độ chính xác (accuracy)** là mức gần của một giá trị đo với giá trị thật (JCGM, 2012, 2.13–2.15). Chùm mũi tên cắm sát nhau nhưng lệch hồng tâm là chụm mà không đúng, như ví dụ $g$ ở mục 6.

## 2. Quy trình 6 bước

Mọi ví dụ trong bài đi theo cùng một quy trình, tóm tắt từ các mục 4–7 của GUM (JCGM, 2008a).

```mermaid
flowchart TB
    A["1. Viết mô hình đo<br/>y = f(x₁, …, x_N)"] --> B["2. Liệt kê nguồn<br/>độ không đảm bảo"]
    B --> C["3. Loại A<br/>u = s/√n"]
    C --> D["4. Loại B<br/>u = a/√3 hoặc 0,29·δx"]
    D --> E["5. Lan truyền<br/>u_c, U = k·u_c"]
    E --> F["6. Báo cáo và so sánh<br/>y ± U, k, n, đơn vị SI"]
```

Bước 1 hay bị làm qua loa, nhưng mô hình đo quyết định đại lượng nào có mặt và với số mũ bao nhiêu. Bước 6 gồm viết kết quả và so với giá trị tham chiếu nếu có. Mục 3–5 đi qua bước 3–5; mục 6 ráp tất cả vào một thí nghiệm.

## 3. Đánh giá loại A: từ các lần đo lặp

Đo $n$ lần độc lập một đại lượng $q$, ước lượng tốt nhất là trung bình $\bar q$. Độ phân tán của từng lần đo là **độ lệch chuẩn thực nghiệm**

$$s(q_k) = \sqrt{\frac{1}{n-1}\sum_{k=1}^{n}(q_k - \bar q)^2},$$

và độ không đảm bảo chuẩn của trung bình là

$$u(\bar q) = \frac{s(q_k)}{\sqrt n}, \qquad \nu = n - 1$$

(JCGM, 2008a, 4.2.1–4.2.3, 4.2.6). $u(\bar q)$ chính là sai số chuẩn của trung bình (standard error, SE) (Farrance & Frenkel, 2012).

SD cho biết một lần đo đơn lẻ dao động bao nhiêu; SE cho biết trung bình chắc chắn tới đâu. Đo thêm thì SD gần như giữ nguyên, còn SE giảm theo $\sqrt n$. Hình 1 vẽ ba cách viết trên cùng 10 lần đo thời gian rơi mô phỏng: ± SD rộng nhất, ± SE hẹp nhất, ± U ở giữa. Chú thích hình vì thế phải ghi thanh sai số là gì và $n$ bằng bao nhiêu (Cumming et al., 2007).

![Cùng 10 lần đo thời gian rơi từ 1,000 m (số liệu mô phỏng), ba cách viết ±](/vault-assets/bv-03-vat-ly-1-81847ffb.webp)
*Hình 1. Cùng 10 lần đo thời gian rơi từ 1,000 m (số liệu mô phỏng), ba cách viết ±. SD = 1,73 ms; SE = 0,55 ms; U = 1,24 ms với $k = t_{95}(9) = 2{,}26$.*

Chương trình phổ thông tính khác: lấy **sai số tuyệt đối trung bình** $\overline{\Delta A} = \frac1n\sum|A_i - \bar A|$, cộng sai số dụng cụ, rồi viết $A = \bar A \pm \Delta A$ (Tuyensinh247, n.d.). Con số này không chia $\sqrt n$, nên đo 10 hay 100 lần nó gần như không nhỏ đi: đó là cận thận trọng cho từng lần đo, không phải độ không đảm bảo của trung bình.

Khi $n$ nhỏ, bậc tự do quyết định hệ số phủ. Với 3 lần lặp, $\nu = 2$, giá trị $t$ cho khoảng 95 % là 4,30 (JCGM, 2008a, Bảng G.2), hơn gấp đôi con số 2 quen dùng; với 10 lần, $t_{95}(9) = 2{,}26$. Xem thêm [ước lượng khoảng tin cậy](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

## 4. Đánh giá loại B: khi không đo lặp được

Độ cao thả bóng đo một lần bằng thước là đủ; cái cần biết là thước đáng tin tới đâu. Thông tin cho loại B có thể đến từ chứng nhận hiệu chuẩn, thông số nhà sản xuất, độ phân giải, dữ liệu đo trước hoặc hiểu biết về dụng cụ (JCGM, 2008a, 4.3.1; Taylor & Kuyatt, 1994).

Khi chỉ biết giá trị nằm trong khoảng $\pm a$ quanh số đọc, không có lý do nghĩ chỗ nào khả dĩ hơn, giả định **phân bố chữ nhật (rectangular distribution)** và

$$u = \frac{a}{\sqrt3}$$

(JCGM, 2008a, 4.3.7). Màn hình số có độ phân giải $\delta x$ thì giá trị thật nằm trong $\pm\delta x/2$, nên $u = \delta x/\sqrt{12} \approx 0{,}29\,\delta x$ (JCGM, 2008a, F.2.2.1).

Quy ước phổ thông "sai số dụng cụ lấy bằng nửa độ chia hoặc một độ chia nhỏ nhất" (Tuyensinh247, n.d.) thực chất là chọn cận $a$. GUM chia tiếp cho $\sqrt3$ để được một độ lệch chuẩn, cộng được với $s/\sqrt n$ của loại A.

Quy tắc dễ quên: **không đếm một nguồn hai lần**. Nếu một hiệu ứng đã thể hiện trong độ phân tán của các lần đo lặp, đừng cộng thêm thành phần loại B cho chính nó (JCGM, 2008a, 4.3.10).

Thước dây vạch 1 mm, đọc tới vạch gần nhất: $a = 0{,}5$ mm, $u = 0{,}5/\sqrt3 \approx 0{,}29$ mm. Đồng hồ bấm tay hiển thị 0,01 s: thành phần độ phân giải chỉ khoảng 0,003 s, nhỏ hơn nhiều so với dao động do phản xạ người bấm. Vì vậy nên dùng cổng quang hoặc cảm biến điện thoại; Vogt và Kuhn (2012) mô tả cách phân tích rơi tự do bằng gia tốc kế điện thoại trong lớp học.

## 5. Luật lan truyền độ không đảm bảo

Phép đo gián tiếp tính $y$ qua mô hình $y = f(x_1, \dots, x_N)$. Khi các đầu vào không tương quan, **độ không đảm bảo chuẩn tổng hợp (combined standard uncertainty)** là

$$u_c^2(y) = \sum_{i=1}^{N}\left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)$$

(JCGM, 2008a, 5.1.2). Các đạo hàm riêng gọi là **hệ số nhạy (sensitivity coefficient)**. Đầu vào tương quan thì thêm số hạng hiệp phương sai (JCGM, 2008a, 5.2).

Phần lớn mô hình phòng thí nghiệm có dạng tích luỹ thừa $y = c\,x_1^{p_1}x_2^{p_2}\cdots x_N^{p_N}$, và công thức gọn lại thành dạng tương đối

$$\left[\frac{u_c(y)}{y}\right]^2 = \sum_{i=1}^{N}\left[p_i\,\frac{u(x_i)}{x_i}\right]^2$$

(JCGM, 2008a, 5.1.6; Farrance & Frenkel, 2012). Đây là bản "cộng bình phương" của quy tắc phổ thông "sai số tỉ đối của tích hay thương bằng tổng các sai số tỉ đối" (Tuyensinh247, n.d.). Đại lượng có số mũ 2 đóng góp gấp đôi.

Vì sao cộng bình phương? Với các đầu vào độc lập, phương sai cộng được, còn độ lệch chuẩn thì không; công thức 5.1.2 chính là phép cộng phương sai. Cộng tuyến tính ứng với trường hợp mọi thành phần cùng lệch tối đa về một phía, điều hiếm xảy ra khi chúng độc lập (Taylor, 1997, mục 3.5); vì $\sqrt{a^2 + b^2} \le a + b$, nó là một cận trên. Hình 2 cho thấy mức chênh. Khi một thành phần áp đảo, hai cách cộng gần như bằng nhau; khi hai thành phần ngang nhau, cộng tuyến tính lớn gấp $\sqrt2 \approx 1{,}41$ lần.

![Tỉ số giữa cộng tuyến tính và cộng bình phương của hai thành phần a ge b, theo b/a](/vault-assets/bv-03-vat-ly-3-273a1bee.webp)
*Hình 2. Tỉ số giữa cộng tuyến tính và cộng bình phương của hai thành phần $a \ge b$, theo $b/a$. Chấm đỏ: ví dụ đo $g$ ở mục 6, nơi thành phần độ cao chỉ bằng 0,12 lần thành phần thời gian.*

Muốn báo khoảng có xác suất phủ cao hơn, nhân với **hệ số phủ (coverage factor)** $k$ để được **độ không đảm bảo mở rộng (expanded uncertainty)** $U = k\,u_c$. Thường dùng $k = 2$, cho khoảng xấp xỉ 95 % khi phân bố của $y$ gần chuẩn và bậc tự do hiệu dụng đủ lớn (JCGM, 2008a, 6.2–6.3). Khi một thành phần loại A ít bậc tự do chiếm ưu thế, tính **bậc tự do hiệu dụng** bằng công thức Welch–Satterthwaite rồi lấy $k = t_{95}(\nu_{eff})$ (JCGM, 2008a, G.4).

GUM cho hai cách viết kết quả: $g = (9{,}711 \pm 0{,}053)$ m/s² kèm ghi chú $U$ ứng với $k$ nào, hoặc $g = 9{,}711(24)$ m/s², số trong ngoặc là độ không đảm bảo chuẩn theo hai chữ số cuối (JCGM, 2008a, 7.2.2, 7.2.4; Bureau International des Poids et Mesures [BIPM], 2019, §5.4.5). Độ không đảm bảo giữ tối đa hai chữ số có nghĩa, kết quả làm tròn tới cùng vị trí (JCGM, 2008a, 7.2.6). Mô hình phi tuyến mạnh thì có thể lan truyền cả phân bố bằng phương pháp Monte Carlo (JCGM, 2008b).

## 6. Ví dụ hoàn chỉnh: đo $g$ bằng rơi tự do

Ví dụ dùng số liệu **mô phỏng** bằng đoạn code ở phụ lục: $g$ thật bằng 9,787 m/s², thời gian mỗi lần dao động ngẫu nhiên với độ lệch chuẩn 2 ms, bộ đếm có trễ kích hoạt cố định 2 ms mà người đo không biết.

**Bước 1, mô hình đo.** Vật thả không vận tốc đầu, bỏ qua lực cản không khí, rơi được quãng $h = \tfrac12 g t^2$, suy ra $g = 2h/t^2$. Đây là tích luỹ thừa với $p_h = 1$, $p_t = -2$.

**Bước 2, liệt kê nguồn.** Độ cao: độ phân giải thước. Thời gian: độ phân tán, độ phân giải bộ đếm, trễ kích hoạt. Mô hình: lực cản, vận tốc đầu. Trễ và mô hình là hiệu ứng hệ thống; không ước lượng được thì nêu trong phần thảo luận.

**Bước 3, loại A cho $t$.** Mười lần thả từ $h = 1{,}000$ m cho (ms): 452,5; 454,5; 450,3; 456,8; 455,3; 453,5; 453,4; 454,7; 453,5; 453,6. Trung bình $\bar t = 453{,}81$ ms, $s = 1{,}73$ ms, $u(\bar t) = 1{,}73/\sqrt{10} = 0{,}546$ ms, $\nu = 9$. Độ phân giải 0,1 ms của bộ đếm đã thể hiện trong độ phân tán, không cộng thêm.

**Bước 4, loại B cho $h$.** Thước vạch 1 mm: $u(h) = 0{,}5\ \text{mm}/\sqrt3 = 0{,}29$ mm.

**Bước 5, lan truyền.**

$$\frac{u_c(g)}{g} = \sqrt{\left[\frac{u(h)}{h}\right]^2 + \left[2\,\frac{u(\bar t)}{\bar t}\right]^2} = \sqrt{(2{,}9\times10^{-4})^2 + (2{,}41\times10^{-3})^2} = 2{,}43\times10^{-3}.$$

Với $g = 2 \times 1{,}000/0{,}453\,81^2 = 9{,}711$ m/s², $u_c(g) = 0{,}024$ m/s². Bảng 1 gom các con số thành **ngân sách độ không đảm bảo (uncertainty budget)**.

**Bảng 1.** Ngân sách độ không đảm bảo cho $g = 2h/t^2$ (số liệu mô phỏng)

| Đại lượng | Giá trị | Cách đánh giá | $u(x_i)$ | $p_i$ | $\lvert p_i\rvert u(x_i)/x_i$ | Tỉ trọng |
| --- | --- | --- | --- | --- | --- | --- |
| $h$ | 1,000 m | Loại B, chữ nhật, $a = 0{,}5$ mm | 0,29 mm | 1 | $2{,}9\times10^{-4}$ | 1,4 % |
| $\bar t$ | 453,81 ms | Loại A, $n = 10$ | 0,546 ms | −2 | $2{,}41\times10^{-3}$ | 98,6 % |
| $g$ | 9,711 m/s² | Tổng hợp | 0,024 m/s² | | $2{,}43\times10^{-3}$ | 100 % |

Muốn đo $g$ tốt hơn, hãy cải thiện phép đo thời gian; mua thước tốt hơn gần như không giúp gì. Bậc tự do hiệu dụng khoảng 9,3, gần như toàn bộ đến từ $t$, nên $k = t_{95}(9) \approx 2{,}26$ và

$$g = (9{,}711 \pm 0{,}053)\ \text{m/s}^2,\quad k = 2{,}26,\ \text{khoảng phủ xấp xỉ 95 \%}.$$

**So với các cách cộng khác.** Cộng tuyến tính cho 0,026 m/s², chỉ lớn hơn cộng bình phương 11 % vì một thành phần áp đảo (chấm đỏ trên Hình 2). Cách phổ thông, lấy sai số tuyệt đối trung bình 1,21 ms cộng một độ chia 1 ms của bộ đếm và 1 mm của thước, cho $\Delta g = 0{,}104$ m/s², gấp đôi $U$.

**Bước 6, so sánh với giá trị tham chiếu.** $g_n = 9{,}806\,65$ m/s² là **gia tốc trọng trường chuẩn**, một giá trị quy ước, chính xác theo định nghĩa (National Institute of Standards and Technology [NIST], n.d.-b; Thompson & Taylor, 2008), không phải $g$ tại một nơi cụ thể. Hệ quy chiếu GRS80 cho trọng lực chuẩn trên mặt ellipsoid theo vĩ độ $\varphi$ bằng công thức Somigliana

$$\gamma(\varphi) = \gamma_e\,\frac{1 + k_s\sin^2\varphi}{\sqrt{1 - e^2\sin^2\varphi}},$$

với $\gamma_e = 9{,}780\,326\,7715$ m/s², $k_s = 0{,}001\,931\,851\,353$, $e^2 = 0{,}006\,694\,380\,022\,90$ (Moritz, 2000). Ở vĩ độ khoảng 21,03° Bắc của Hà Nội, $\gamma \approx 9{,}787$ m/s², thấp hơn $g_n$ khoảng 0,02 m/s². Đây là giá trị trên ellipsoid, chưa tính độ cao và dị thường trọng lực tại chỗ.

Phép thử: $|g_{đo} - g_{ref}| \le U$? Ở đây $|9{,}711 - 9{,}787| = 0{,}076$ m/s², lớn hơn $U = 0{,}053$ m/s² và bằng khoảng 3,2 lần $u_c$. Kết quả chụm nhưng không đúng. Trễ 2 ms làm $\bar t$ dài ra, và vì $g \propto t^{-2}$, độ lệch tương đối của $g$ gấp đôi độ lệch tương đối của $t$. Đo lặp thêm cũng không lộ ra trễ, vì lần thả nào cũng chịu cùng một trễ: nó dời trung bình mà không làm tăng $s$. Chỉ phép so sánh với một giá trị độc lập mới bắt được nó, và giá trị đó phải là $g$ địa phương chứ không phải $g_n$.

**Biến thể: đo ở nhiều độ cao.** Nếu trễ $\delta$ là hằng số, thời gian đo được là $t = \delta + \sqrt{2/g}\,\sqrt h$, tuyến tính theo $\sqrt h$. Khớp đường thẳng $t$ theo $\sqrt h$ bằng bình phương tối thiểu (xem [tương quan và hồi quy](/blog/tuong-quan-va-hoi-quy/) và phần đại số tuyến tính trong [Toán học](/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/)): độ dốc cho $g = 2/(\text{độ dốc})^2$, hệ số chặn cho trễ. Với 8 độ cao từ 0,25 đến 2,00 m, mỗi độ cao 10 lần (mô phỏng), hồi quy cho $g = (9{,}805 \pm 0{,}067)$ m/s² với $k = 2$ ($\nu = 78$ nên $k = 2$ là đủ) và trễ $2{,}7 \pm 0{,}8$ ms (Hình 3). Lần này $|9{,}805 - 9{,}787| = 0{,}018$ m/s², nằm trong $U$. Cái giá là $U$ lớn hơn vì phải ước lượng thêm một tham số. Khớp $h$ theo $t^2$ qua gốc toạ độ thì không sửa được trễ: cùng số liệu cho $g = 9{,}711$ m/s².

![Thời gian rơi theo sqrt h ở 8 độ cao, mỗi độ cao 10 lần (số liệu mô phỏng)](/vault-assets/bv-03-vat-ly-2-08b6915d.webp)
*Hình 3. Thời gian rơi theo $\sqrt h$ ở 8 độ cao, mỗi độ cao 10 lần (số liệu mô phỏng). Hệ số chặn ước lượng trễ kích hoạt, độ dốc cho $g$. Thanh ± SD nhỏ hơn kích thước chấm.*

**Con lắc đơn.** Mô hình $g = 4\pi^2L/T^2$ cũng có số mũ −2 cho chu kì. Đo liền 20 chu kì rồi chia 20 thì phần độ không đảm bảo do bấm giờ lúc bắt đầu và kết thúc nhỏ đi 20 lần, còn biến thiên giữa các chu kì thì không. Quả nặng là quả cầu đặc bán kính $r$ thì con lắc thực ra là con lắc vật lý, cần một hiệu chính hệ thống nhỏ, cỡ $10^{-4}$ tương đối khi $r = 2$ cm và $L = 1$ m.

## 7. Đơn vị SI và cách viết giá trị đại lượng

Theo tài liệu SI, giá trị đại lượng là tích của một số và một đơn vị, nên giữa số và ký hiệu đơn vị có dấu cách (BIPM, 2019, §5.4.3). Dấu thập phân là dấu chấm hoặc dấu phẩy trên dòng, theo Nghị quyết 10 của Đại hội Cân đo quốc tế (CGPM) lần thứ 22 năm 2003; số dài nhóm ba chữ số bằng khoảng trắng, không dùng dấu chấm hay dấu phẩy để nhóm (BIPM, 2019, §5.4.4). Vì thế viết "101 325 Pa", "6 894,757 Pa". Ký hiệu đơn vị viết chữ thường, trừ đơn vị mang tên người (BIPM, 2019, §5.2): kg chứ không phải Kg, nhưng Pa vì đơn vị mang tên Pascal.

Áp suất cho thấy rõ chuyện đơn vị ngoài SI. Bar có trong Bảng 8 của tài liệu SI (BIPM, 2019); atmosphere chuẩn, atmosphere kỹ thuật, torr và psi không thuộc SI, hệ số đổi lấy từ hướng dẫn NIST SP 811 (Thompson & Taylor, 2008). Bảng 2 cho mỗi đơn vị theo Pa; muốn đổi giữa hai đơn vị bất kỳ, chia hai giá trị cho nhau, chẳng hạn 1 atm = 101 325/133,322 ≈ 760 torr.

**Bảng 2.** Một số đơn vị áp suất tính theo pascal

| Đơn vị | Ký hiệu | Giá trị theo Pa | Thuộc SI |
| --- | --- | --- | --- |
| pascal | Pa | 1 (= 1 N/m²) | Có |
| bar | bar | $10^5$ (= 0,1 MPa) | Không, dùng cùng SI |
| atmosphere kỹ thuật | at (kgf/cm²) | 98 066,5 | Không |
| atmosphere chuẩn | atm | 101 325 | Không |
| torr | Torr | 101 325/760 ≈ 133,322 | Không |
| pound-force trên inch vuông | psi | ≈ 6 894,757 | Không |

Torr và milimét thuỷ ngân (mmHg) hay được viết bằng nhau, nhưng chỉ **gần bằng**. Torr là 1/760 atm (≈ 133,322 368 Pa), còn mmHg quy ước tính từ khối lượng riêng quy ước của thuỷ ngân và $g_n$. NIST SP 811 ghi cả hai là 1,333 224 × 10² Pa (Thompson & Taylor, 2008); chúng chỉ khác nhau sau chữ số có nghĩa thứ bảy, dưới một phần triệu. Sinh lý học dùng mmHg cho huyết áp; hoá học dùng atm, bar hoặc kPa cho áp suất riêng phần trong $K_p$ (xem [Hoá học](/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/)).

Cách viết trong ngoặc thấy rõ ở các hằng số: hằng số hấp dẫn CODATA 2022 là $G = 6{,}674\,30(15)\times10^{-11}$ m³ kg⁻¹ s⁻² (NIST, n.d.-a); con số $6{,}67\times10^{-11}$ trong bài tập là giá trị làm tròn. Ngược lại, $g_n = 9{,}806\,65$ m/s² không có ngoặc vì nó chính xác theo quy ước.

## 8. Áp dụng cho báo cáo thực hành Sinh học

Hai ví dụ dưới đây không có giá trị tham chiếu, nên trọng tâm là bước 2–5: xếp mỗi nguồn vào đúng chỗ của nó.

### 8.1. Hoạt độ amylase theo Wohlgemuth

Phương pháp Wohlgemuth dùng dãy pha loãng bậc 2 và tìm ống pha loãng nhất còn làm tinh bột hết màu với iodine (xem [định tính enzyme và hoạt độ amylase](/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/)). Trong một buổi thực hành, năm nhóm cùng ca báo 16, 8, 16, 16 và 4 đơn vị: trung bình 12, SD ≈ 5,7 trên thang tuyến tính. Thang đo là cấp số nhân, nên làm việc trên thang $\log_2$ (số bước pha loãng) tự nhiên hơn: 4, 3, 4, 4, 2; trung bình 3,4, SD ≈ 0,89 bước, SE ≈ 0,40 bước.

**Độ phân giải là một bước pha loãng.** Điểm kết thúc thật nằm đâu đó giữa ống cuối còn hết màu và ống kế tiếp, nên con số báo cáo là cận dưới của một khoảng rộng đúng một bước. Đánh giá loại B với phân bố chữ nhật: $u = 1/\sqrt{12} \approx 0{,}29$ bước (JCGM, 2008a, 4.3.7, F.2.2.1), tức hệ số nhân/chia $2^{0{,}29} \approx 1{,}22$. Vì con số báo cáo luôn là cận dưới, ước lượng tốt nhất là tâm khoảng, cao hơn nửa bước: một hiệu chính hệ thống biết trước. Nếu mọi nhóm cùng ra một ống, $s = 0$ nhưng độ không đảm bảo vẫn là 0,29 bước. Khi các nhóm đã phân tán qua nhiều ống, độ phân tán đã chứa một phần ảnh hưởng đó; cộng thêm máy móc dễ đếm hai lần (JCGM, 2008a, 4.3.10).

**Sai sót thô không thuộc độ không đảm bảo.** Một nhóm có dãy màu không đơn điệu, ống loãng hơn lại cho màu sai thứ tự. Đó là sai sót thao tác, không phải biến thiên ngẫu nhiên, và độ không đảm bảo không nhằm tính tới những sai sót như vậy (JCGM, 2008a, 3.4.7). Hãy ghi lại, loại hoặc làm lại, đừng đưa vào SD. Bỏ nhóm đó, bốn nhóm còn lại có trung bình 3,75 bước, SD 0,50, SE 0,25, cách nhau nhiều nhất một bước, đúng bằng độ phân giải. Cộng hiệu chính nửa bước, trung bình nhân khoảng $2^{4{,}25} \approx 19$ đơn vị.

**Sai lệch hệ thống không lượng hoá được bằng thống kê.** Đơn vị Wohlgemuth định nghĩa ở 37 °C, còn buổi thực hành ủ ở 50 °C. Không số đo lặp nào cho biết kết quả lệch bao nhiêu vì thế; điều này phải nêu trong phần thảo luận.

### 8.2. Hoạt độ lipase bằng p-NPP

Phương pháp p-NPP đo p-nitrophenol do lipase giải phóng (xem [hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/)). Nếu nồng độ p-nitrophenol suy từ đường chuẩn có độ dốc $m$ (độ hấp thụ trên một đơn vị nồng độ), hoạt độ là

$$\text{Hoạt độ} = \frac{\Delta A}{m}\cdot\frac{V_{tổng}\cdot D}{t\cdot V_{mẫu}},$$

với $\Delta A$ là chênh lệch độ hấp thụ mẫu và đối chứng, $V_{tổng}$ thể tích phản ứng, $D$ hệ số pha loãng, $t$ thời gian ủ, $V_{mẫu}$ thể tích dịch enzyme. Nếu dùng hệ số hấp thụ mol $\varepsilon$ thay cho đường chuẩn, $m$ được thay bằng $\varepsilon\,l$, với $l$ là chiều dài quang trình của cuvet theo định luật Beer–Lambert; thiếu $l$ hoặc $V_{mẫu}$ thì kết quả không ra đơn vị µmol/phút trên ml enzyme. Cả hai dạng đều là tích luỹ thừa với số mũ ±1, nên áp trực tiếp GUM 5.1.6 (JCGM, 2008a; Farrance & Frenkel, 2012).

Bảng 3 dùng các độ không đảm bảo tương đối **giả định**, chỉ để minh hoạ cách lập bảng.

**Bảng 3.** Ngân sách minh hoạ cho hoạt độ lipase (giá trị giả định)

| Đầu vào | Cách đánh giá | $u(x_i)/x_i$ | Tỉ trọng |
| --- | --- | --- | --- |
| $\Delta A$ | Loại A, 3 lần lặp | 2,5 % | 61 % |
| Độ dốc $m$ | Từ hồi quy đường chuẩn | 1,5 % | 22 % |
| $V_{mẫu}$ | Loại B, thông số pipet | 1,0 % | 10 % |
| $V_{tổng}$ | Loại B, thông số pipet | 0,8 % | 6 % |
| $t$ (30 phút ± 10 s) | Loại B, chữ nhật | 0,32 % | 1 % |
| Hoạt độ | Tổng hợp | 3,2 % | 100 % |

Cộng tuyến tính cùng các số này cho 6,1 %, gần gấp đôi, vì không thành phần nào áp đảo. Thêm lần lặp cho $\Delta A$ có lợi hơn mua pipet tốt hơn. Khi báo bảng hoạt độ kiểu "trung bình ± …", ghi rõ đó là SD hay SE, $n$ bằng bao nhiêu, và 3 lần đo là lặp kỹ thuật trên cùng một dịch enzyme hay 3 thí nghiệm độc lập (Cumming et al., 2007). Những chi tiết này thuộc mục Materials and methods (xem [phương pháp nghiên cứu khoa học](/blog/phuong-phap-nghien-cuu-khoa-hoc-quy-trinh-7-buoc-va-cau-truc-bai-bao/)); hướng dẫn Eurachem/CITAC có nhiều ví dụ cho phép đo phân tích (Ellison & Williams, 2012).

## 9. Những bẫy thường gặp

1. Viết "± SD" mà không ghi $n$, hoặc lấy số lần lặp kỹ thuật làm $n$ (Cumming et al., 2007).
2. Thừa chữ số: $g = 9{,}711\,38 \pm 0{,}053$ m/s². Độ không đảm bảo tối đa hai chữ số có nghĩa, kết quả làm tròn theo (JCGM, 2008a, 7.2.6).
3. Cộng một nguồn hai lần, như cộng cả độ phân giải bộ đếm lẫn độ phân tán đã chứa nó (JCGM, 2008a, 4.3.10).
4. Dùng $k = 2$ khi chỉ có 3 lần lặp; $t_{95}(2) = 4{,}30$ (JCGM, 2008a, Bảng G.2).
5. Lấy $g_n = 9{,}806\,65$ m/s² làm $g$ địa phương.
6. Sai ký hiệu đơn vị hoặc thiếu dấu cách: "9,8m/s2", "5 Kg", "101 325 pa" (BIPM, 2019).

## 10. Kết luận

Con số sau dấu ± chỉ có nghĩa khi người đọc biết nó là SD, SE hay $U$, với $k$ và $n$ nào. Ở cả hai ví dụ, ngân sách chỉ đúng chỗ cần sửa: với $g = 2h/t^2$ là phép đo thời gian, với Wohlgemuth là bước pha loãng. Ví dụ $g$ còn cho thấy giới hạn của phương pháp. Độ không đảm bảo chỉ chứa những nguồn bạn đã liệt kê; phần còn lại chỉ lộ ra khi so với một giá trị tham chiếu độc lập.

Với báo cáo thực hành tới, hãy viết mô hình đo trước khi tính, lập một bảng ngân sách như Bảng 1, và ghi rõ ± là gì kèm $n$, $k$. Bài tiếp theo của loạt, [điện và quang](/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/), dùng lại quy trình này cho điện dung màng tế bào.

## Phụ lục: code tính lại mọi con số

Đoạn code dưới đây (Python 3, numpy, scipy) sinh lại số liệu mô phỏng và mọi con số của mục 3, 6 và 8.1.

```python
import math
import numpy as np
from scipy import stats

# 1. Mô phỏng: g thật 9,787 m/s², trễ kích hoạt 2 ms, SD mỗi lần đo 2 ms
rng = np.random.default_rng(2026)
G_TRUE, DELAY, SD_T = 9.787, 0.002, 0.002
h = 1.000                                   # m
t = np.round(np.sqrt(2*h/G_TRUE) + DELAY + rng.normal(0, SD_T, 10), 4)

# 2. Loại A cho t, loại B cho h (thước vạch 1 mm -> a = 0,5 mm)
n, tbar, s = len(t), t.mean(), t.std(ddof=1)
u_t = s / math.sqrt(n)
u_h = 0.0005 / math.sqrt(3)

# 3. Lan truyền cho g = 2h/t^2 (GUM 5.1.6, số mũ của h là 1, của t là -2)
g = 2*h / tbar**2
r_h, r_t = u_h/h, 2*u_t/tbar
u_c = g * math.hypot(r_h, r_t)
nu_eff = (r_h**2 + r_t**2)**2 / (r_t**4/(n - 1))   # Welch–Satterthwaite
print(f"t trung bình = {tbar*1000:.2f} ms, s = {s*1000:.2f} ms, u(t) = {u_t*1000:.3f} ms")
print(f"g = {g:.3f} m/s², u_c = {u_c:.3f}, U(k=2) = {2*u_c:.3f}")
print(f"tỉ trọng phương sai của t = {r_t**2/(r_h**2 + r_t**2):.1%}, nu_eff = {nu_eff:.1f}")
print(f"cộng tuyến tính = {g*(r_h + r_t):.3f}")
# Cách phổ thông: sai số tuyệt đối trung bình + một độ chia (bộ đếm 1 ms, thước 1 mm)
dt = np.mean(np.abs(t - tbar)) + 0.001
print(f"cách phổ thông: Δt = {dt*1000:.2f} ms, Δg = {g*(0.001/h + 2*dt/tbar):.3f}")

# 4. So với trọng lực chuẩn GRS80 ở vĩ độ 21,03° N (công thức Somigliana)
ge, k, e2 = 9.7803267715, 0.001931851353, 0.00669438002290
sphi2 = math.sin(math.radians(21.03))**2
g_ref = ge*(1 + k*sphi2) / math.sqrt(1 - e2*sphi2)
print(f"g_ref = {g_ref:.3f}, chênh lệch = {g - g_ref:+.3f} = {(g - g_ref)/u_c:+.1f} u_c")

# 5. Biến thể: 8 độ cao x 10 lần, hồi quy t theo sqrt(h); hệ số chặn = trễ
hs = np.repeat([0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75, 2.00], 10)
tt = np.round(np.sqrt(2*hs/G_TRUE) + DELAY + rng.normal(0, SD_T, hs.size), 4)
fit = stats.linregress(np.sqrt(hs), tt)
g_fit = 2 / fit.slope**2
u_gfit = g_fit * 2 * fit.stderr / fit.slope
print(f"hồi quy: g = {g_fit:.3f} ± {2*u_gfit:.3f} (k=2), "
      f"trễ = {fit.intercept*1000:.1f} ± {fit.intercept_stderr*1000:.1f} ms")

# 6. Hệ số t cho khoảng 95 %
print("t95(2) =", round(stats.t.ppf(0.975, 2), 2), "| t95(9) =", round(stats.t.ppf(0.975, 9), 2))

# 7. Amylase Wohlgemuth trên thang log2 (số bước pha loãng)
lg = np.array([4, 3, 4, 4, 2])
for ten, d in [("5 nhóm", lg), ("bỏ nhóm 5", lg[:4])]:
    print(ten, d.mean(), round(d.std(ddof=1), 2), round(d.std(ddof=1)/math.sqrt(d.size), 2))
print("u do độ phân giải 1 bước =", round(1/math.sqrt(12), 2), "bước")
```

## Tài liệu tham khảo

Bureau International des Poids et Mesures. (2019). *The International System of Units (SI)* (9th ed.). BIPM. https://doi.org/10.59161/AUEZ1291

Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology*, *177*(1), 7–11. https://doi.org/10.1083/jcb.200611141

Ellison, S. L. R., & Williams, A. (Eds.). (2012). *Eurachem/CITAC guide: Quantifying uncertainty in analytical measurement* (3rd ed.). Eurachem. https://www.eurachem.org/index.php/publications/guides/quam

Farrance, I., & Frenkel, R. (2012). Uncertainty of measurement: A review of the rules for calculating uncertainty components through functional relationships. *The Clinical Biochemist Reviews*, *33*(2), 49–75. https://pmc.ncbi.nlm.nih.gov/articles/PMC3387884/

Joint Committee for Guides in Metrology. (2008a). *Evaluation of measurement data — Guide to the expression of uncertainty in measurement* (JCGM 100:2008). BIPM. https://doi.org/10.59161/JCGM100-2008E

Joint Committee for Guides in Metrology. (2008b). *Evaluation of measurement data — Supplement 1 to the "Guide to the expression of uncertainty in measurement" — Propagation of distributions using a Monte Carlo method* (JCGM 101:2008). BIPM. https://doi.org/10.59161/JCGM101-2008

Joint Committee for Guides in Metrology. (2012). *International vocabulary of metrology — Basic and general concepts and associated terms (VIM)* (3rd ed., JCGM 200:2012). BIPM. https://doi.org/10.59161/JCGM200-2012

Moritz, H. (2000). Geodetic Reference System 1980. *Journal of Geodesy*, *74*(1), 128–133. https://doi.org/10.1007/s001900050278

National Institute of Standards and Technology. (n.d.-a). *Newtonian constant of gravitation* [CODATA 2022 recommended value]. https://physics.nist.gov/cgi-bin/cuu/Value?bg

National Institute of Standards and Technology. (n.d.-b). *Standard acceleration of gravity* [CODATA 2022 recommended value]. https://physics.nist.gov/cgi-bin/cuu/Value?gn

Taylor, B. N., & Kuyatt, C. E. (1994). *Guidelines for evaluating and expressing the uncertainty of NIST measurement results* (NIST Technical Note 1297). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.TN.1297

Taylor, J. R. (1997). *An introduction to error analysis: The study of uncertainties in physical measurements* (2nd ed.). University Science Books.

Thompson, A., & Taylor, B. N. (2008). *Guide for the use of the International System of Units (SI)* (NIST Special Publication 811). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.811e2008

Tuyensinh247. (n.d.). *Lý thuyết và phương pháp giải các dạng bài tập động học chất điểm* [Tài liệu ôn tập Vật lí 10].

Vogt, P., & Kuhn, J. (2012). Analyzing free fall with a smartphone acceleration sensor. *The Physics Teacher*, *50*(3), 182–183. https://doi.org/10.1119/1.3685123
