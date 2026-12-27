---
title: >-
  Màng tế bào là một tụ điện: từ định lý Gauss đến 0,9 µF/cm² và mạch RC của
  neuron
type: article
tags:
  - article
  - university-courses
  - electromagnetism
  - biophysics
  - neurophysiology
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 03a - Điện và
  Quang.md
url: /blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/
topic: university-courses
updated: '2026-12-27'
date: '2026-12-27'
status: draft
order: 3
translationUrl: /en/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/
translationTitle: >-
  The Cell Membrane as a Capacitor: From Gauss's Law to 0.9 µF/cm² and the
  Neuron's RC Circuit
description: >-
  Tính điện dung màng tế bào bằng công thức tụ phẳng ε0εr/d, so với số đo 0,9
  µF/cm² ở neuron, rồi suy ra số ion, điện trường và hằng số thời gian RC.
isIndex: false
---
Lớp lipid kép của màng tế bào hoạt động như một tụ điện phẳng: lõi hydrocarbon dày khoảng 2,5–3,0 nm là lớp điện môi, còn hai lớp dung dịch dẫn điện ở hai mặt là hai bản tụ. Công thức tụ phẳng $c = \varepsilon_0\varepsilon_r/d$ với hằng số điện môi 2,1–2,2 cho 0,6–0,8 µF/cm², đúng bậc độ lớn với số đo 0,9 µF/cm² ở thân neuron vỏ não, tuỷ sống và hồi hải mã (Gentet et al., 2000). Từ con số đó suy ra được hai điều: nạp màng thêm 100 mV chỉ cần khoảng 5600 ion hoá trị một trên mỗi µm², và hằng số thời gian $\tau = R_mC_m$ của màng chỉ cỡ một mili giây. Bài dành cho sinh viên Sinh học, Y dược, đi từ định lý Gauss sang sinh lý neuron, kèm code Python để tự tính lại.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Điện dung riêng của màng: $c = \varepsilon_0\varepsilon_r/d$, chỉ phụ thuộc vật liệu và độ dày lớp cách điện.
- Số đo ở thân neuron: 0,9 µF/cm² (Gentet et al., 2000). Ước tính từ số liệu lipid: 0,6–0,8 µF/cm², thấp hơn 13–33 %.
- Đổi điện thế màng 100 mV cần khoảng 5600 ion/µm², với thân neuron đường kính 20 µm là khoảng hai phần trăm nghìn (2·10⁻⁵) lượng K⁺ bên trong.
- $\tau_m = R_mC_m$ không phụ thuộc diện tích; 1000 Ω·cm² × 0,9 µF/cm² ≈ 0,9 ms.
- Dòng "qua" tụ màng là dòng điện dịch: ion tích lại hai mặt màng chứ không chui qua lõi lipid.

</div>

## 1. Màng tế bào là một tụ điện: ý tưởng chính

Một tụ điện gồm hai vật dẫn ngăn cách nhau bởi một lớp cách điện. Ở màng tế bào, dịch ngoại bào và bào tương là hai dung dịch muối, dẫn điện tốt. Ngăn giữa chúng là lõi kị nước của lớp lipid kép, nơi ion gần như không đi qua được. Khi có hiệu điện thế qua màng, ion dương dồn về một mặt, ion âm dồn về mặt kia, đúng như điện tích $+q$ và $-q$ trên hai bản tụ (Hình 1).

![Lớp lipid kép và tụ phẳng tương ứng](/vault-assets/bv-03a-ien-va-quang-1-53086a5f.webp)
*Hình 1. Lớp lipid kép và tụ phẳng tương ứng. Vùng đầu phân cực và lớp nước sát màng dẫn điện tốt, đóng vai trò gần như bản tụ; lõi hydrocarbon là điện môi. Độ dày và hằng số điện môi theo Dilger và Benz (1985) và Montal và Mueller (1972). Sơ đồ tự vẽ, không theo tỉ lệ.*

Sách Sinh lý vẽ màng thành một mạch điện: tụ $C_m$ mắc song song với các nhánh dẫn ion, mỗi nhánh là một điện trở nối tiếp một nguồn. Đó là mạch tương đương Hodgkin và Huxley (1952) dùng cho sợi trục mực ống. Dòng bơm vào một mảng màng chia làm hai phần: phần nạp hoặc xả tụ và phần đi qua protein kênh.

```mermaid
flowchart TB
    A["Dòng đi vào một mảng màng"] --> B["Dòng điện dung<br/>C_m · dV/dt"]
    A --> C["Dòng ion qua kênh<br/>Na⁺, K⁺, rò"]
    B --> D["Điện tích dồn ở hai mặt màng<br/>(không ion nào qua lõi lipid)"]
    C --> E["Ion đi qua protein kênh<br/>(điện trở nối tiếp nguồn)"]
```

Con số neo của bài đến từ Gentet et al. (2000): 0,9 µF/cm² cho cả neuron tháp vỏ não, neuron tuỷ sống và neuron hồi hải mã. Theo nhóm tác giả, điện dung riêng ảnh hưởng tới hiệu quả synapse và quyết định tốc độ lan truyền tín hiệu dọc đuôi gai (dendrite) và sợi trục không có myelin; vào thời điểm đó giá trị này vẫn còn tranh cãi, và họ đề xuất coi nó gần như một "hằng số sinh học".

Câu hỏi của bài: lấy công thức tụ phẳng, điền số liệu đo được của lipid, có ra 0,9 µF/cm² không? Mục 2 dựng công thức, mục 3 chọn lớp điện môi, mục 4 so ước tính với số đo, mục 5 dùng $Q = CV$, mục 6 chuyển sang mạch RC và dòng điện dịch.

## 2. Từ định lý Gauss đến tụ phẳng có điện môi

### 2.1. Mặt phẳng cô lập tích điện: E = σ/2ε₀

Định lý Gauss nói rằng thông lượng điện trường qua một mặt kín bằng điện tích bên trong chia cho $\varepsilon_0$:

$$\oint \vec E\cdot d\vec A = \frac{q_{in}}{\varepsilon_0}$$

Định lý chỉ giúp tính $E$ khi mặt Gauss khớp với đối xứng của bài toán. Với mặt phẳng rộng vô hạn tích điện đều mật độ $\sigma$, mặt Gauss là hình trụ đặt **xuyên qua** mặt phẳng, trục vuông góc với mặt phẳng, mỗi đáy diện tích $A$.

Do đối xứng, $\vec E$ vuông góc với mặt phẳng và hướng ra xa ở cả hai phía (khi $\sigma > 0$). Mặt bên của trụ song song với $\vec E$, nên thông lượng qua mặt bên bằng 0. Hai đáy vuông góc với $\vec E$ và đều có thông lượng đi ra, mỗi đáy $EA$. Điện tích bên trong trụ là $\sigma A$. Vậy:

$$2EA = \frac{\sigma A}{\varepsilon_0} \quad\Rightarrow\quad E = \frac{\sigma}{2\varepsilon_0}$$

Kết quả không phụ thuộc khoảng cách tới mặt phẳng (Griffiths, 2012), và khớp với giới hạn của trường trên trục một đĩa tích điện khi điểm khảo sát tiến sát mặt đĩa.

### 2.2. Hai bản trái dấu: E = σ/ε₀ và C = ε₀A/d

Đặt hai mặt phẳng song song, một mặt $+\sigma$ và một mặt $-\sigma$, cách nhau $d$. Mỗi mặt tạo trường $\sigma/2\varepsilon_0$. Giữa hai bản, hai trường cùng chiều (từ bản dương sang bản âm) nên cộng lại thành $E = \sigma/\varepsilon_0$. Ngoài hai bản, hai trường ngược chiều nên triệt tiêu, $E = 0$. Đây là lý do công thức $\sigma/\varepsilon_0$ đúng cho khoảng giữa hai bản tụ, còn $\sigma/2\varepsilon_0$ đúng cho một mặt phẳng đứng một mình.

Từ đó tính điện dung theo ba bước quen thuộc:

1. Điện tích trên bản dương: $q = \sigma A$.
2. Điện trường giữa hai bản: $E = \sigma/\varepsilon_0 = q/(\varepsilon_0 A)$.
3. Hiệu điện thế: $V = Ed = qd/(\varepsilon_0 A)$, nên $C = q/V = \varepsilon_0 A/d$.

### 2.3. Thêm điện môi: C = ε₀εᵣA/d

Khi khoảng giữa hai bản là một chất cách điện thay vì chân không, các phân tử của nó bị phân cực: điện tích dương trong phân tử lệch nhẹ về phía bản âm, điện tích âm lệch về phía bản dương. Kết quả là hai lớp điện tích liên kết ở hai mặt điện môi, tạo trường ngược chiều, làm điện trường tổng giảm đi $\varepsilon_r$ lần với cùng một lượng điện tích tự do trên bản. Hiệu điện thế giảm theo, nên điện dung tăng $\varepsilon_r$ lần (Griffiths, 2012):

$$C = \frac{\varepsilon_0\varepsilon_r A}{d}, \qquad c = \frac{C}{A} = \frac{\varepsilon_0\varepsilon_r}{d}$$

Đại lượng $c$ là **điện dung riêng** (specific capacitance), điện dung trên một đơn vị diện tích, đơn vị F/m². Sinh lý học dùng µF/cm²: 1 F/m² = 100 µF/cm² (1 m² = 10⁴ cm², 1 F = 10⁶ µF). Điện dung riêng không phụ thuộc tế bào to hay nhỏ, chỉ phụ thuộc chất cách điện và độ dày của nó.

### 2.4. Tế bào hình cầu, sợi trục hình trụ: vẫn là tụ phẳng

Tế bào không phẳng, vậy dùng tụ phẳng có được không? Xét tụ cầu có bản trong bán kính $a$, bản ngoài bán kính $b > a$. Điện trường giữa hai bản là $E = q/(4\pi\varepsilon_0\varepsilon_r r^2)$, nên

$$V = \int_a^b E\,dr = \frac{q}{4\pi\varepsilon_0\varepsilon_r}\left(\frac1a - \frac1b\right) \quad\Rightarrow\quad C = \frac{4\pi\varepsilon_0\varepsilon_r\,ab}{b-a}$$

Vì $b > a$ nên $1/a - 1/b > 0$ và mẫu số là $b - a$, không phải $a - b$; viết ngược sẽ ra điện dung âm. Đặt $d = b - a$ là độ dày màng. Khi $d \ll a$, $ab \approx a^2$ và

$$C \approx \frac{\varepsilon_0\varepsilon_r\,4\pi a^2}{d}$$

chính là tụ phẳng có diện tích bằng diện tích mặt cầu $4\pi a^2$. Tỉ số chính xác giữa tụ cầu và xấp xỉ phẳng là $b/a = 1 + d/a$. Với tế bào bán kính 10 µm và màng 3 nm, sai số tương đối chỉ là $3\cdot10^{-4}$.

Sợi trục gần với tụ trụ, điện dung trên mỗi mét là $2\pi\varepsilon_0\varepsilon_r/\ln(b/a)$. Khi $d \ll a$, $\ln(1 + d/a) \approx d/a$, kết quả lại về tụ phẳng có diện tích bằng chu vi nhân chiều dài, sai số cỡ $d/2a = 1{,}5\cdot10^{-4}$.

Màng mỏng hơn bán kính tế bào hàng nghìn lần, nên điện dung riêng chỉ cần hai con số: độ dày lớp cách điện và hằng số điện môi của nó.

## 3. Lớp nào trong màng là điện môi?

Năm 1925, Gorter và Grendel chiết lipid từ hồng cầu, trải thành lớp đơn phân tử và đề xuất hồng cầu được bao bởi một lớp chất béo dày hai phân tử (Gorter & Grendel, 1925). Cùng năm, Fricke ước tính độ dày màng bằng điện dung (mục 4.5). Các mô hình màng về sau có trong [bài về màng tế bào](/blog/mang-te-bao-va-trao-doi-chat-qua-mang/).

Lớp đóng vai trò điện môi là **lõi hydrocarbon** (đuôi acyl), không phải toàn bộ bề dày màng. Vùng đầu phân cực có nhóm phosphate, nhóm ester, nước liên kết và ion, dẫn điện tốt hơn lõi rất nhiều, nên gần như thuộc về bản tụ.

**Hằng số điện môi của lõi.** Huang và Levitt (1977) tính hằng số điện môi của bilayer từ độ phân cực của các liên kết C–C và C–H, và thấy giá trị theo phương vuông góc với màng chỉ khác vài phần trăm so với hydrocarbon lỏng dạng khối. Dilger và Benz (1985) đo trên màng monoolein mỏng, kết hợp phản xạ quang học (cho độ dày) với điện dung (cho $\varepsilon_r/d$). Phần lớn hệ màng cho $\varepsilon_r$ gần 2,2, như hydrocarbon tinh khiết; riêng màng tạo từ dung môi 1-chlorodecane hoặc 1-bromodecane cho 2,8–2,9. Montal và Mueller (1972) giả định 2,1 khi tính độ dày từ điện dung.

**Độ dày lõi.** Cũng trong nghiên cứu đó, độ dày vùng hydrocarbon của năm hệ màng monoolein nằm trong khoảng 2,5–3,0 nm (Dilger & Benz, 1985). Đây là con số đo độc lập bằng quang học. Waldbillig và Szabo (1979) báo cáo độ dày điện môi 2,0–3,3 nm cho màng không dung môi làm từ monoglyceride, tăng mạnh theo độ dài chuỗi từ 16 đến 24 carbon. Tán xạ tia X cho thấy độ dày bilayer phosphatidylcholine tăng tuyến tính theo độ dài chuỗi acyl (Lewis & Engelman, 1983).

<div class="callout callout-warning">
<p class="callout-title">Đừng dùng độ dày suy từ điện dung để dự đoán điện dung</p>

Độ dày 2,0–3,3 nm của Waldbillig và Szabo (1979) được tính ngược từ điện dung với một $\varepsilon_r$ giả định; cắm lại vào $c = \varepsilon_0\varepsilon_r/d$ thì chắc chắn khớp. Đầu vào độc lập là độ dày đo bằng quang học (Dilger & Benz, 1985) hoặc tia X (Lewis & Engelman, 1983).

</div>

**Hằng số điện môi thấp cũng là rào cản ion.** Dilger et al. (1979) tăng hằng số điện môi của bilayer phospholipid và thấy tính thấm với perchlorate và thiocyanate tăng khoảng 1000 lần, phù hợp dự đoán của phương trình Born: đưa một ion từ nước vào môi trường $\varepsilon_r$ thấp tốn rất nhiều năng lượng. Dilger và Benz (1985) cũng thấy anion ưa mỡ đi qua màng có $\varepsilon_r$ cao nhanh hơn 20–50 lần so với mức dự đoán chỉ dựa vào độ dày. Tính chất làm màng thành một tụ tốt ($\varepsilon_r$ thấp) cũng làm nó thành rào cản ion tốt.

## 4. Ước tính điện dung riêng và so với số đo

### 4.1. Phép tính

Với $\varepsilon_0 = 8{,}854\cdot10^{-12}$ F/m, chỉ cần thay số vào $c = \varepsilon_0\varepsilon_r/d$. Ví dụ dòng thứ hai của Bảng 1: $8{,}854\cdot10^{-12}\times2{,}2/(3{,}0\cdot10^{-9}) = 6{,}49\cdot10^{-3}$ F/m², tức 0,65 µF/cm².

**Bảng 1.** Ước tính điện dung riêng từ hằng số điện môi và độ dày lõi

| $\varepsilon_r$ | $d$ (nm) | $c$ (µF/cm²) | Nguồn đầu vào |
| --- | --- | --- | --- |
| 2,2 | 3,0 | 0,65 | Dilger & Benz (1985), cận trên độ dày |
| 2,2 | 2,5 | 0,78 | Dilger & Benz (1985), cận dưới độ dày |
| 2,1 | 3,1 | 0,60 | Fettiplace et al. (1971), xem lưu ý bên dưới |
| 2,1 | 2,07 | 0,90 | giải ngược từ số đo 0,9 µF/cm² |

Hai dòng đầu là dự đoán thật sự: hằng số điện môi và độ dày đo độc lập trên cùng hệ màng, cho 0,65–0,78 µF/cm². Dòng thứ ba dùng hai con số của Fettiplace et al. (1971): màng làm với n-hexadecane, gần như không còn dung môi, có điện dung khoảng 0,6 µF/cm² và lõi khoảng 31 Å. Hai số này ứng với $\varepsilon_r = 2{,}10$ gần như tuyệt đối, gợi ý độ dày có thể đã được suy từ điện dung; tóm tắt không nói rõ, nên dòng này chỉ là điểm tham khảo.

Dòng cuối đi ngược: muốn đạt 0,9 µF/cm² với $\varepsilon_r = 2{,}1$ thì lớp cách điện hiệu dụng chỉ dày $d = \varepsilon_0\varepsilon_r/c \approx 2{,}07$ nm. Montal và Mueller (1972) báo cáo "độ dày điện môi" 22 Å cho cùng phép tính; chênh 0,1 nm có thể do làm tròn.

### 4.2. Số đo trên màng nhân tạo và màng thật

**Bảng 2.** Điện dung riêng đo được

| Hệ màng | $c$ (µF/cm²) | Nguồn |
| --- | --- | --- |
| Thân neuron vỏ não, tuỷ sống, hồi hải mã | 0,9 | Gentet et al. (2000) |
| Bilayer tạo từ hai lớp đơn phân tử, không dung môi | 0,9 (trung bình) | Montal & Mueller (1972) |
| Bilayer có hydrocarbon dung môi | 0,45 (trung bình) | Montal & Mueller (1972) |
| Monoolein không dung môi | 0,745 | Benz et al. (1975) |
| Lipid tinh khiết không dung môi | 0,586–0,957 | Waldbillig & Szabo (1979) |
| Màng tạo với n-hexadecane | khoảng 0,6 | Fettiplace et al. (1971) |

Dung môi là biến số lớn nhất. Màng có hydrocarbon dung môi kẹt trong lõi chỉ đạt 0,45 µF/cm², bằng một nửa màng tạo từ hai lớp đơn phân tử (Montal & Mueller, 1972); màng monoolein không dung môi cũng có điện dung gần gấp đôi màng làm với decane (Benz et al., 1975). Dung môi làm lõi dày thêm, và lõi dày gấp đôi thì $c$ còn một nửa. Theo Montal và Mueller (1972), giá trị 0,9 µF/cm² của màng không dung môi xấp xỉ màng sinh học.

![Điện dung riêng theo độ dày lớp điện môi với varepsilon_r = 2,1 và 2,2 (đường cong tính bằng c = varepsilon_0varepsilon_r/d)](/vault-assets/bv-03a-ien-va-quang-2-91bdf581.webp)
*Hình 2. Điện dung riêng theo độ dày lớp điện môi với $\varepsilon_r$ = 2,1 và 2,2 (đường cong tính bằng $c = \varepsilon_0\varepsilon_r/d$). Dải đỏ: số đo ở thân neuron (Gentet et al., 2000). Dải xanh: độ dày lõi đo bằng phản xạ quang học (Dilger & Benz, 1985). Các đường và thanh màu: số đo trên màng nhân tạo ở Bảng 2. Vòng rỗng: cặp số của Fettiplace et al. (1971), độ dày có thể không độc lập với điện dung.*

### 4.3. Đọc kết quả: đúng bậc, thấp hơn 13–33 %

Công thức tụ phẳng cùng hai số đo của lipid cho 0,6–0,8 µF/cm², đúng bậc với 0,9 µF/cm², thấp hơn từ 13 % (0,78) tới 33 % (0,60). Trong Hình 2, dải độ dày đo bằng quang học nằm bên phải điểm cắt giữa đường cong và dải đỏ: lõi lipid tinh khiết dày hơn mức cần để đạt 0,9 µF/cm². Tài liệu đưa ra hai cách giải thích, chưa có kết luận cách nào đúng:

- **Lõi "ướt" hơn ở rìa.** Montal và Mueller (1972) ghi rằng độ dày điện môi 22 Å nhỏ hơn độ dày vùng hydrocarbon đo bằng nhiễu xạ tia X, ở bilayer và màng tế bào, khoảng 6–10 Å. Họ gợi ý nước thấm một phần vào vùng hydrocarbon gần nhóm ester, làm phần đó dẫn điện hơn và thu hẹp lớp cách điện thật sự.
- **Lõi màng sinh học mỏng hơn.** Fettiplace et al. (1971) cho rằng vùng hydrocarbon trong màng sinh học thường mỏng hơn trong lá lipid tinh khiết. Khi đó diện tích mỗi đầu phân cực phải lớn ra, để lộ hydrocarbon, và gốc không phân cực của protein có thể bám vào vùng lộ đó để giữ ổn định.

Phần chênh 13–33 % vì vậy cho biết thêm về cấu trúc lớp cách điện.

### 4.4. Mô hình hai lớp nối tiếp và vai trò của protein

Mô hình đơn giản nhất cho màng nhiều lớp coi lõi (độ dày $d_c$, $\varepsilon_c$ thấp) nối tiếp với hai vùng đầu phân cực (mỗi vùng $d_h$, $\varepsilon_h$ cao). Các tụ nối tiếp cộng nghịch đảo:

$$\frac1c = \frac{d_c}{\varepsilon_0\varepsilon_c} + \frac{2d_h}{\varepsilon_0\varepsilon_h}$$

Không có nguồn đo cho $\varepsilon_h$ và $d_h$, nên bài chỉ chạy với tham số **giả định**. Lõi 3,0 nm với $\varepsilon_c = 2{,}1$ cho 0,62 µF/cm². Thêm hai vùng đầu, mỗi vùng 0,8 nm, với $\varepsilon_h$ = 10, 30 hoặc 80, điện dung lần lượt còn 0,56; 0,60 và 0,61 µF/cm². Lớp có $\varepsilon$ cao góp rất ít vào $1/c$. Quan trọng hơn, ghép thêm lớp nối tiếp chỉ làm $c$ **giảm**; muốn giải thích số đo cao hơn ước tính, phải làm lõi mỏng đi chứ không phải thêm lớp.

Còn protein? Gentet et al. (2000) so tế bào HEK-293 trước và sau khi chuyển gen biểu hiện mạnh kênh glycine: điện dung riêng không phân biệt được, nên khác biệt về lượng protein xuyên màng không ảnh hưởng đáng kể đến $C_m$. Suy luận của bài (không phải kết quả đo): phần lipid quyết định điện dung.

### 4.5. Lịch sử: đo điện dung để suy ra độ dày

Công thức này cũng là cách độ dày màng được ước tính lần đầu. Fricke (1925) đo điện dung huyền phù hồng cầu chó ở 800 Hz tới 4,5 MHz và tính điện dung tĩnh trên mỗi cm² màng; giá trị này không đổi theo tần số và theo dung dịch nền. Dùng một giá trị "có khả năng" cho hằng số điện môi, ông suy ra độ dày $3{,}3\cdot10^{-7}$ cm, tức 3,3 nm: cùng công thức với Bảng 1, chỉ giải theo $d$.

### 4.6. Đo điện dung ở neuron ngày nay

Gentet et al. (2000) kéo một mảnh màng có cả nhân (nucleated patch) từ thân neuron, áp một bước điện áp bằng kẹp áp (voltage clamp), phân tích đường suy giảm hàm mũ của dòng nạp tụ để có điện dung toàn phần, rồi chia cho diện tích đo dưới kính hiển vi. Phép đo giả định toàn bộ màng cùng điện thế. Golowasch et al. (2009) đo neuron hạch dạ dày–miệng của cua bằng ba quy trình và thấy kẹp dòng (current clamp) cho điện dung cao hơn rõ so với hai quy trình kẹp áp. Mô hình máy tính của họ cho thấy kẹp dòng có thể cho ước tính chính xác, còn ước tính bằng kẹp áp xấu đi nhanh khi neuron càng xa trạng thái đẳng thế. Gặp một con số $C_m$ ở neuron nhiều đuôi gai, bạn cần hỏi nó được đo bằng quy trình nào.

## 5. Q = CV: điện trường, năng lượng và số ion

Biết $c$, có thể rút ra vài con số ít khi được viết ra. Giá trị minh hoạ: lớp cách điện 3 nm với $\varepsilon_r = 2{,}1$, và điện thế 70 mV, gần với thế nghỉ khoảng −70 mV của neuron (Betts et al., 2022).

<div class="callout callout-example">
<p class="callout-title">Tự tính lại</p>

1. **Điện trường trong màng:** $E = V/d = 0{,}070/(3\cdot10^{-9}) \approx 2{,}3\cdot10^{7}$ V/m.
2. **Mật độ năng lượng:** $u = \tfrac12\varepsilon_0\varepsilon_r E^2 = \tfrac12\times8{,}854\cdot10^{-12}\times2{,}1\times(2{,}33\cdot10^{7})^2 \approx 5{,}1\cdot10^{3}$ J/m³.
3. **Năng lượng trên mỗi m² màng:** $U/A = \tfrac12 cV^2 = u\cdot d \approx 1{,}5\cdot10^{-5}$ J/m², với $c = 6{,}2\cdot10^{-3}$ F/m².
4. **Số ion để đổi 100 mV:** $Q = cV = 0{,}9\cdot10^{-6}\times0{,}100 = 9\cdot10^{-8}$ C/cm². Chia cho điện tích nguyên tố $1{,}602\cdot10^{-19}$ C được $5{,}6\cdot10^{11}$ ion/cm², tức khoảng **5600 ion/µm²** (1 cm² = 10⁸ µm²).

</div>

Điện trường 23 triệu volt trên mét chỉ tồn tại được vì lớp cách điện mỏng vài nanomet. Hai cách tính năng lượng ($\tfrac12cV^2$ và $u\cdot d$) cho cùng kết quả, một phép kiểm đơn vị tiện lợi.

Phép tính thứ tư quan trọng nhất cho sinh học. Lấy một thân neuron hình cầu đường kính 20 µm (giá trị minh hoạ). Diện tích là $4\pi(10\ \text{µm})^2 \approx 1257$ µm², nên đổi điện thế 100 mV cần khoảng $7\cdot10^{6}$ ion hoá trị một. Thể tích của khối cầu đó là $4{,}19\cdot10^{-12}$ L. Với nồng độ K⁺ nội bào điển hình 130 mM của tế bào động vật có vú (Neurotext, n.d.), trong đó có khoảng $3{,}3\cdot10^{11}$ ion K⁺. Tỉ lệ là $2\cdot10^{-5}$, tức khoảng hai phần trăm nghìn.

Vì vậy một điện thế hoạt động gần như không làm đổi nồng độ ion trong bào tương: chỉ một lớp ion mỏng ở hai mặt màng dịch chuyển, phần dung dịch còn lại vẫn trung hoà điện. Đây là chỗ nối với [phương trình Nernst trong bài Hoá đại cương](/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/): Nernst cho điện thế cân bằng từ tỉ lệ nồng độ, còn $Q = CV$ cho biết lượng điện tích cần dịch để đạt điện thế đó, quá ít để làm đổi chính tỉ lệ nồng độ.

## 6. Mạch RC của neuron và dòng điện dịch

### 6.1. Phương trình của một mảng màng

Mạch RL của Vật lý đại cương có phương trình $\mathcal{E} = RI + L\,dI/dt$. Với một mảng màng, định luật Kirchhoff về dòng cho: dòng bơm vào bằng dòng nạp tụ cộng dòng rò qua điện trở màng.

$$I = C_m\frac{dV}{dt} + \frac{V - E_{rest}}{R_m}$$

Khi bơm một dòng bậc thang $I$ từ thời điểm 0, nghiệm là $V(t) - E_{rest} = IR_m\left(1 - e^{-t/\tau_m}\right)$, với **hằng số thời gian màng** (membrane time constant) $\tau_m = R_mC_m$. Sau một $\tau_m$, điện thế đạt 63 % mức cuối; tắt dòng thì nó trở về theo hàm mũ với cùng $\tau_m$ (Hình 3).

Nếu $R_m$ tính theo Ω·cm² và $C_m$ theo F/cm², tích của chúng có đơn vị Ω·F, tức giây, và diện tích triệt tiêu. Tế bào to có điện trở toàn phần nhỏ hơn nhưng điện dung toàn phần lớn hơn đúng tỉ lệ đó, nên $\tau_m$ là tính chất của màng (xem thêm phân tích đơn vị trong [bài về đơn vị và độ không đảm bảo đo](/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/)).

### 6.2. Điện dung giữ nguyên, điện trở thay đổi

Cole và Curtis (1939) đo trở kháng xoay chiều của sợi trục khổng lồ mực ống trong lúc xung thần kinh đi qua. Điện dung màng chỉ giảm khoảng 2 %, trong khi điện trở màng giảm từ giá trị nghỉ 1000 Ω·cm² xuống trung bình 25 Ω·cm². Tóm tắt gốc gọi đại lượng này là "membrane conductance", nhưng đơn vị Ω·cm² cho thấy đó là điện trở.

Ghép $R_m = 1000$ Ω·cm² của mực ống với $C_m = 0{,}9$ µF/cm² của neuron động vật có vú (hai nguồn, hai loài, chỉ minh hoạ bậc độ lớn) cho $\tau_m \approx 0{,}9$ ms; với 25 Ω·cm², $\tau$ còn khoảng 22,5 µs. Khi neuron hưng phấn, điện trở thay đổi (kênh mở), còn tụ gần như giữ nguyên.

![Điện thế màng khi bơm dòng 1 µA/cm² trong 20 ms vào một mảng màng có C_m = 0,9 µF/cm², với ba giá trị R_m (mô phỏng bằng nghiệm giải tích, tham số chọn để minh…](/vault-assets/bv-03a-ien-va-quang-3-d9e665f9.webp)
*Hình 3. Điện thế màng khi bơm dòng 1 µA/cm² trong 20 ms vào một mảng màng có $C_m$ = 0,9 µF/cm², với ba giá trị $R_m$ (mô phỏng bằng nghiệm giải tích, tham số chọn để minh hoạ). Mức điện thế cuối tỉ lệ với $R_m$, tốc độ tiến tới mức đó do $\tau_m = R_mC_m$ quyết định.*

**Bảng 3.** Mạch RL của Vật lý đại cương và mạch RC của màng

| | Mạch RL | Mạch RC của màng |
| --- | --- | --- |
| Phương trình | $\mathcal{E} = RI + L\,dI/dt$ | $I = C_m\,dV/dt + (V - E_{rest})/R_m$ |
| Hằng số thời gian | $L/R$ | $R_mC_m$ |
| Năng lượng tích luỹ | $\tfrac12 LI^2$ trong từ trường | $\tfrac12 CV^2$ trong điện trường của màng |

Thêm một ngưỡng vào mạch RC là được mô hình neuron tích phân và phát xung (integrate-and-fire). Bài năm 1907 của Louis Lapicque về tính kích thích của dây thần kinh thường được dẫn khi nói về mô hình này (Brunel & van Rossum, 2007).

### 6.3. Dòng điện dung chính là dòng điện dịch

Lõi hydrocarbon gần như không cho ion qua, vậy mà khi $V$ đổi vẫn đo được "dòng" $C\,dV/dt$. Dòng đó qua lõi bằng cách nào? Đó là **dòng điện dịch** (displacement current), số hạng có mặt trong hệ phương trình trường của Maxwell (1865). Trong định luật Ampère–Maxwell, từ trường được sinh ra bởi dòng điện dẫn $I_c$ và bởi điện trường biến thiên (Griffiths, 2012):

$$\oint \vec B\cdot d\vec l = \mu_0 I_c + \mu_0\varepsilon_0\frac{d\Phi_E}{dt}$$

Trong điện môi, $\varepsilon_0$ đổi thành $\varepsilon_0\varepsilon_r$. Với tụ phẳng, $\Phi_E = EA = VA/d$, nên dòng điện dịch qua lớp điện môi là $\varepsilon_0\varepsilon_r (A/d)\,dV/dt = C\,dV/dt$, đúng bằng dòng điện dung. Ion chạy trong dung dịch tới mặt màng rồi dừng lại, còn bên trong lõi là điện trường đang thay đổi. Phép nối này là diễn giải của bài dựa trên lý thuyết điện từ chuẩn.

### 6.4. Đo điện dung để đếm diện tích màng

Vì $c$ gần như không đổi, đo điện dung là cách đếm diện tích màng: với 0,9 µF/cm², mỗi femtofarad ứng với khoảng 0,11 µm². Neher và Marty (1982) dùng patch-clamp toàn tế bào (whole-cell) trên tế bào chromaffin tuyến thượng thận bò và thấy điện dung thay đổi theo từng bước rời rạc. Các bước tăng phù hợp với từng hạt tiết hoà màng vào màng tế bào khi xuất bào (exocytosis), các bước giảm phù hợp với nhập bào (endocytosis).

### 6.5. Myelin: nhiều tụ nối tiếp

Myelin là các lớp màng bào tương cách điện quấn nhiều vòng quanh sợi trục, giúp tăng tốc độ dẫn truyền ở sợi trục có đường kính nhỏ, và đã xuất hiện độc lập nhiều lần trong tiến hoá, ở động vật có xương sống, giun đốt và giáp xác (Hartline & Colman, 2007). Phần vật lý có thể suy ra từ mục 4.4: $n$ lớp màng xếp chồng là $n$ tụ nối tiếp, nên điện dung trên mỗi đơn vị diện tích giảm khoảng $n$ lần, từ 0,62 µF/cm² còn 0,062 µF/cm² nếu có 10 lớp (tính với lõi 3 nm, $\varepsilon_r$ = 2,1). Đây là phép tính minh hoạ, không phải số đo trên sợi thần kinh thật.

## 7. Những chỗ dễ nhầm

**Bảng 4.** Năm chỗ hay nhầm khi đi từ Vật lý sang màng tế bào

| Dễ nhầm | Đúng là | Vì sao |
| --- | --- | --- |
| Mặt phẳng tích điện đứng một mình có $E = \sigma/\varepsilon_0$ | $E = \sigma/2\varepsilon_0$ | Thông lượng đi ra ở cả hai đáy mặt Gauss; $\sigma/\varepsilon_0$ chỉ đúng giữa hai bản tụ hoặc sát mặt vật dẫn |
| Tụ cầu $C = 4\pi\varepsilon_0ab/(a-b)$ | $4\pi\varepsilon_0ab/(b-a)$ với $b > a$ | $1/a - 1/b > 0$; kiểm bằng giới hạn phẳng $C \to \varepsilon_0A/d$ |
| Lấy cả bề dày màng làm $d$ | Chỉ lõi hydrocarbon, khoảng 2,5–3,0 nm | Vùng đầu phân cực dẫn điện, góp rất ít vào $1/c$ |
| Dòng điện dung là ion chui qua lớp lipid | Ion dồn lại hoặc rời hai mặt màng; trong lõi là dòng điện dịch | $C\,dV/dt$ là số hạng $\varepsilon_0\varepsilon_r\,d\Phi_E/dt$ |
| 1 F/m² = 1 µF/cm² | 1 F/m² = 100 µF/cm² | $10^6$ µF chia $10^4$ cm² |

Khi đọc tài liệu cũ, số liệu ghi "conductance" mà mang đơn vị Ω·cm² là điện trở (mục 6.2); độ dẫn riêng có đơn vị S/cm².

## 8. Kết luận

Điện dung màng là một trong số ít đại lượng sinh học mà Vật lý đại cương dự đoán được bằng giấy và bút. Điền hằng số điện môi 2,1–2,2 và độ dày lõi 2,5–3,0 nm đo trên màng nhân tạo, công thức cho 0,6–0,8 µF/cm², đúng bậc độ lớn với 0,9 µF/cm² đo ở thân neuron (Gentet et al., 2000).

Phần chênh 13–33 % gợi ý lớp cách điện hiệu dụng của màng thật mỏng hơn lõi lipid tinh khiết, có thể do nước thấm vào vùng gần nhóm ester (Montal & Mueller, 1972) hoặc do lõi của màng sinh học vốn mỏng hơn (Fettiplace et al., 1971). Từ $Q = CV$, chỉ khoảng 5600 ion/µm² đủ đổi điện thế 100 mV, nên điện thế hoạt động gần như không đổi nồng độ ion. Từ $\tau_m = R_mC_m$, màng phản ứng trong khoảng mili giây; khi neuron hưng phấn, điện trở thay đổi mạnh còn điện dung gần như đứng yên (Cole & Curtis, 1939).

Đọc tiếp: phần điện môi và dòng điện dịch trong Griffiths (2012), sách về kênh ion của Hille (2001), hai bài ngắn của Montal và Mueller (1972) và Gentet et al. (2000), rồi Hodgkin và Huxley (1952).

## Câu hỏi thường gặp

**Điện dung màng tế bào bằng bao nhiêu?** Ở thân neuron vỏ não, tuỷ sống và hồi hải mã, điện dung riêng đo được là 0,9 µF/cm² (Gentet et al., 2000). Fettiplace et al. (1971) mô tả điện dung của màng sinh học là gần 1 µF/cm². Giá trị đo ở neuron có cấu trúc phức tạp phụ thuộc quy trình đo (Golowasch et al., 2009).

**Hằng số thời gian màng có phụ thuộc kích thước tế bào không?** Không, nếu màng đồng nhất. $\tau_m = R_mC_m$ với $R_m$ tính theo Ω·cm² và $C_m$ theo F/cm², diện tích triệt tiêu.

**Vì sao màng nhân tạo có dung môi lại có điện dung thấp hơn?** Dung môi hydrocarbon như decane kẹt lại trong lõi làm lớp cách điện dày thêm, mà $c$ tỉ lệ nghịch với $d$. Màng có dung môi chỉ đạt khoảng 0,45 µF/cm², bằng một nửa màng tạo từ hai lớp đơn phân tử (Montal & Mueller, 1972); màng monoolein không dung môi cũng có điện dung gần gấp đôi màng làm với decane (Benz et al., 1975).

**Một điện thế hoạt động có làm cạn ion trong tế bào không?** Không. Đổi điện thế 100 mV chỉ cần khoảng 5600 ion hoá trị một trên mỗi µm² màng. Với thân neuron hình cầu đường kính 20 µm, số đó chỉ bằng khoảng hai phần trăm nghìn lượng K⁺ bên trong (mục 5).

## Phụ lục: mã Python

Đoạn code dưới đây tính lại mọi con số trong mục 2, 4, 5 và 6 (đã chạy với Python 3 và pandas).

```python
import math
import pandas as pd

EPS0 = 8.854e-12   # hằng số điện, F/m
QE = 1.602e-19     # điện tích nguyên tố, C
NA = 6.022e23      # số Avogadro

def c_uF_cm2(eps_r, d_nm):
    """Điện dung riêng c = eps0*eps_r/d, đổi từ F/m² sang µF/cm² (×100)."""
    return EPS0 * eps_r / (d_nm * 1e-9) * 100

# Bảng 1: ước tính điện dung riêng
bang1 = pd.DataFrame({"eps_r": [2.2, 2.2, 2.1], "d_nm": [3.0, 2.5, 3.1]})
bang1["c_uF_cm2"] = [round(c_uF_cm2(e, d), 2) for e, d in zip(bang1.eps_r, bang1.d_nm)]
print(bang1)
print("d cho 0,9 µF/cm2, eps_r=2,1:", round(EPS0 * 2.1 / 0.9e-2 * 1e9, 2), "nm")

# Mục 2.4: sai số của xấp xỉ phẳng (a = 10 µm, d = 3 nm)
a, d = 10e-6, 3e-9
print("tụ cầu:", (a + d) / a - 1, " tụ trụ:", (d / a) / math.log(1 + d / a) - 1)

# Mục 5: điện trường, năng lượng, số ion
V, dm = 0.070, 3e-9
E = V / dm
u = 0.5 * EPS0 * 2.1 * E**2
print(f"E = {E:.2e} V/m, u = {u:.2e} J/m3, U/A = {u*dm:.2e} J/m2")
ion_um2 = 0.9e-6 * 0.100 / QE / 1e8
r = 10.0  # bán kính thân neuron minh hoạ, µm
N = ion_um2 * 4 * math.pi * r**2
K = 0.130 * (4 / 3 * math.pi * r**3 * 1e-15) * NA
print(f"{ion_um2:.0f} ion/µm2; soma: {N:.1e} ion; K+: {K:.1e}; tỉ lệ {N/K:.0e}")

# Mục 4.4: hai lớp nối tiếp (tham số vùng đầu là giả định)
for eps_h in (10, 30, 80):
    inv = 3.0e-9 / (EPS0 * 2.1) + 2 * 0.8e-9 / (EPS0 * eps_h)
    print("eps_h =", eps_h, "->", round(100 / inv, 2), "µF/cm2")

# Mục 6: hằng số thời gian
for Rm in (1000, 25):  # Ω·cm²
    print(f"Rm = {Rm} Ω·cm2 -> tau = {Rm * 0.9e-6 * 1e3:.4f} ms")
```

## Tài liệu tham khảo

Benz, R., Fröhlich, O., Läuger, P., & Montal, M. (1975). Electrical capacity of black lipid films and of lipid bilayers made from monolayers. *Biochimica et Biophysica Acta (BBA) – Biomembranes, 394*(3), 323–334. https://doi.org/10.1016/0005-2736(75)90287-4

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology* (2nd ed.). OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential

Brunel, N., & van Rossum, M. C. W. (2007). Lapicque's 1907 paper: From frogs to integrate-and-fire. *Biological Cybernetics, 97*(5–6), 337–339. https://doi.org/10.1007/s00422-007-0190-0

Cole, K. S., & Curtis, H. J. (1939). Electric impedance of the squid giant axon during activity. *Journal of General Physiology, 22*(5), 649–670. https://doi.org/10.1085/jgp.22.5.649

Dilger, J. P., & Benz, R. (1985). Optical and electrical properties of thin monoolein lipid bilayers. *The Journal of Membrane Biology, 85*(2), 181–189. https://doi.org/10.1007/BF01871270

Dilger, J. P., McLaughlin, S. G. A., McIntosh, T. J., & Simon, S. A. (1979). The dielectric constant of phospholipid bilayers and the permeability of membranes to ions. *Science, 206*(4423), 1196–1198. https://doi.org/10.1126/science.228394

Fettiplace, R., Andrews, D. M., & Haydon, D. A. (1971). The thickness, composition and structure of some lipid bilayers and natural membranes. *The Journal of Membrane Biology, 5*(3), 277–296. https://doi.org/10.1007/BF01870555

Fricke, H. (1925). The electric capacity of suspensions with special reference to blood. *Journal of General Physiology, 9*(2), 137–152. https://doi.org/10.1085/jgp.9.2.137

Gentet, L. J., Stuart, G. J., & Clements, J. D. (2000). Direct measurement of specific membrane capacitance in neurons. *Biophysical Journal, 79*(1), 314–320. https://doi.org/10.1016/S0006-3495(00)76293-X

Golowasch, J., Thomas, G., Taylor, A. L., Patel, A., Pineda, A., Khalil, C., & Nadim, F. (2009). Membrane capacitance measurements revisited: Dependence of capacitance value on measurement method in nonisopotential neurons. *Journal of Neurophysiology, 102*(4), 2161–2175. https://doi.org/10.1152/jn.00160.2009

Gorter, E., & Grendel, F. (1925). On bimolecular layers of lipoids on the chromocytes of the blood. *Journal of Experimental Medicine, 41*(4), 439–443. https://doi.org/10.1084/jem.41.4.439

Griffiths, D. J. (2012). *Introduction to electrodynamics* (4th ed.). Addison-Wesley. https://openlibrary.org/books/OL25840902M

Hartline, D. K., & Colman, D. R. (2007). Rapid conduction and the evolution of giant axons and myelinated fibers. *Current Biology, 17*(1), R29–R35. https://doi.org/10.1016/j.cub.2006.11.042

Hille, B. (2001). *Ion channels of excitable membranes* (3rd ed.). Sinauer Associates. https://openlibrary.org/books/OL8127152M

Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology, 117*(4), 500–544. https://doi.org/10.1113/jphysiol.1952.sp004764

Huang, W., & Levitt, D. G. (1977). Theoretical calculation of the dielectric constant of a bilayer membrane. *Biophysical Journal, 17*(2), 111–128. https://doi.org/10.1016/S0006-3495(77)85630-0

Lewis, B. A., & Engelman, D. M. (1983). Lipid bilayer thickness varies linearly with acyl chain length in fluid phosphatidylcholine vesicles. *Journal of Molecular Biology, 166*(2), 211–217. https://doi.org/10.1016/S0022-2836(83)80007-2

Maxwell, J. C. (1865). A dynamical theory of the electromagnetic field. *Philosophical Transactions of the Royal Society of London, 155*, 459–512. https://doi.org/10.1098/rstl.1865.0008

Montal, M., & Mueller, P. (1972). Formation of bimolecular membranes from lipid monolayers and a study of their electrical properties. *Proceedings of the National Academy of Sciences, 69*(12), 3561–3566. https://doi.org/10.1073/pnas.69.12.3561

Neher, E., & Marty, A. (1982). Discrete changes of cell membrane capacitance observed under conditions of enhanced secretion in bovine adrenal chromaffin cells. *Proceedings of the National Academy of Sciences, 79*(21), 6712–6716. https://doi.org/10.1073/pnas.79.21.6712

Neurotext. (n.d.). Membrane transport. In *Cellular neurophysiology*. Stony Brook University Libraries. Truy cập ngày 26/12/2026, từ https://neurotext.library.stonybrook.edu/C1/C1_5/C1_5.html

Waldbillig, R. C., & Szabo, G. (1979). Planar bilayer membranes from pure lipids. *Biochimica et Biophysica Acta (BBA) – Biomembranes, 557*(2), 295–305. https://doi.org/10.1016/0005-2736(79)90328-6
