---
title: 'Tiêu hoá và hô hấp ở động vật: túi hay ống, ngược dòng hay dòng chéo'
type: article
tags:
  - article
  - biology
  - animal-physiology
  - comparative-physiology
  - gas-exchange
section: Sinh học
folder: Sinh học / Kiến thức chung / G - Chuyển hoá vật chất và năng lượng
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 24 - Tiêu hoá và hô hấp ở
  động vật.md
url: /blog/tieu-hoa-va-ho-hap-o-dong-vat/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 24
translationUrl: /en/blog/tieu-hoa-va-ho-hap-o-dong-vat/
translationTitle: 'Animal Digestion and Respiration: Sac or Tube, Countercurrent or Cross-Current'
description: >-
  Định luật Fick và kiểu dòng chảy giải thích túi và ống tiêu hoá, dạ cỏ, mang
  cá ngược dòng, phổi chim dòng chéo; có mô hình Python và số liệu có nguồn.
isIndex: false
---
Ruột, mang và phổi giải cùng một bài toán: đưa chất đi qua một bề mặt mỏng, và theo định luật Fick tốc độ đó tăng theo diện tích, theo chênh lệch phân áp và giảm theo độ dày của bề mặt (Binks, n.d.). Thứ làm nên khác biệt lớn giữa các cơ quan là kiểu dòng chảy: túi một lỗ hay ống một chiều; ngược dòng như mang cá, dòng chéo như phổi chim, khoang thông khí đều như phổi thú hay khoang vô hạn như da lưỡng cư (Piiper & Scheid, 1975). Trong mô hình tuyến tính đơn giản ở mục 1 (N = 3, dòng máu bằng dòng môi trường), máu rời bề mặt ngược dòng đạt 75% mức chênh phân áp tối đa, dòng chéo 61%, khoang đều 49%. Trên động vật thật, các khoảng cách này hẹp hơn nhiều. Bài tổng quan này dành cho học sinh chuyên Sinh, sinh viên năm đầu và giáo viên cần phần "vì sao" cho chương tiêu hoá và hô hấp ở động vật.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Mọi bề mặt trao đổi đều theo định luật Fick: diện tích lớn, bề mặt mỏng, chênh lệch phân áp được giữ cao.
- Ống tiêu hoá một chiều cho phép mỗi đoạn chuyên một việc; túi một lỗ phải làm từng mẻ.
- Amylase nước bọt còn hoạt động một thời gian trong dạ dày (Fried et al., 1987); tinh bột che chở enzyme ở pH acid.
- Trâu bò lên men cỏ *trước* ruột non nên tiêu hoá được protein vi sinh vật; thỏ lên men *sau* ruột non nên phải ăn lại phân mềm.
- Mang cá ngược dòng có hiệu quả tối đa cao nhất trong các thiết kế có dòng môi trường hữu hạn. Phổi chim dòng chéo đứng sau, nhưng là cơ quan thở khí hiệu quả nhất.
- Dòng khí một chiều không riêng chim: cá sấu, kỳ đà, cự đà cũng có.

</div>

Một con cá sấu Mỹ không có túi khí như chim, nhưng khí vẫn chạy một chiều qua các ống trong phổi của nó (Farmer & Sanders, 2010). Dòng khí một chiều vì thế không phải đặc quyền của chim. Câu hỏi xuyên suốt bài này là hình dạng của cơ quan và hướng dòng chảy qua nó quyết định hiệu quả trao đổi đến đâu.

## 1. Bộ công cụ: định luật Fick và bốn kiểu dòng chảy

### Định luật Fick

Lượng khí khuếch tán qua màng trong một đơn vị thời gian tỉ lệ thuận với diện tích màng và chênh lệch phân áp hai bên, tỉ lệ nghịch với độ dày màng (Binks, n.d.):

$$\dot{V} \propto \frac{A}{T}\cdot D\cdot (P_1 - P_2)$$

Trong đó $A$ là diện tích, $T$ là độ dày, $D$ là hằng số khuếch tán, $P_1 - P_2$ là chênh lệch phân áp. Bốn "đặc điểm của bề mặt trao đổi khí" quen thuộc chính là các số hạng này:

| Đặc điểm hay được liệt kê | Số hạng trong định luật Fick | Ghi chú |
|---|---|---|
| Diện tích bề mặt lớn | $A$ tăng | Điều cần lớn là diện tích trao đổi **so với khối lượng cơ thể và nhu cầu chuyển hoá**, không phải tỉ số S/V của riêng cơ quan |
| Mỏng | $T$ giảm | |
| Ẩm | điều kiện để có $D$ | Khí phải hoà tan vào lớp nước trước khi khuếch tán qua tế bào |
| Nhiều mao mạch, có thông khí | giữ $P_1 - P_2$ lớn | Dòng máu và dòng môi trường liên tục mang chất đi ở hai phía |

*Bảng 1. Bốn đặc điểm của bề mặt trao đổi khí đối chiếu với định luật Fick.*

Hsia và cộng sự (2013) nhận xét rằng da, mang, ống khí và phổi rất khác nhau về hình dạng nhưng cùng tiến hoá theo một hướng: bề mặt khuếch tán lớn hơn, hàng rào mỏng hơn. Ruột hấp thụ chất dinh dưỡng theo cùng logic, với nếp gấp và nhung mao.

### Túi hai chiều và ống một chiều

Fick chỉ nói về một lát cắt của bề mặt; câu hỏi tiếp theo là chất mới được đưa tới bằng cách nào. Ở **túi hai chiều**, một lỗ vừa vào vừa ra: túi tiêu hoá của thuỷ tức, phế nang của thú. Chất mới bị trộn với chất cũ, nên chênh lệch nồng độ ở bề mặt không bao giờ đạt mức của môi trường bên ngoài. Ở **ống một chiều**, chất đi vào một đầu và ra đầu kia: ống tiêu hoá, mang cá, ống khí nhỏ trong phổi chim. Dòng một chiều mở ra hai khả năng mà túi không có: chuyên hoá theo đoạn, và sắp xếp dòng môi trường so với dòng máu.

### Bốn nguyên lý cấu tạo

Piiper và Scheid (1975) chia cơ quan hô hấp của động vật có xương sống theo cách sắp xếp dòng môi trường (nước hoặc khí) so với dòng máu mao mạch thành bốn nguyên lý: **ngược dòng** (counter-current, mang cá), **dòng chéo** (cross-current, phổi chim), **khoang thông khí đều** (ventilated pool, phổi thú) và **khoang vô hạn** (infinite pool, da lưỡng cư). Thêm **cùng dòng** (concurrent) làm đối chứng, ta có năm mô hình; mô hình hiệu quả tối đa cho mang cá, phổi chim và phổi thú đã có từ Piiper và Scheid (1972). Bài năm 1975 nhấn mạnh: hiệu quả tối đa khác nhau rõ, nhưng hiệu quả đo được ở cá nhám, gà nhà, chó và kỳ giông không phổi chênh nhau ít hơn nhiều.

Thứ tự lý thuyết có thể tự tính bằng mô hình tuyến tính đơn giản nhất (đường phân li coi như thẳng). Đại lượng tính ra là phân áp O₂ tương đối của máu đi ra, $(P_a - P_v)/(P_I - P_v)$: bằng 1 nghĩa là máu đạt đúng phân áp của nước hoặc khí đi vào.

```python
import numpy as np

def hieu_qua(kieu, N=2.0, R=1.0, n=400):
    """(Pa - Pv) / (PI - Pv). N = khả năng khuếch tán / dòng máu,
    R = dòng máu / dòng môi trường. PI = 1, Pv = 0."""
    if kieu == "khoang vô hạn":            # môi trường luôn bằng PI
        return 1 - np.exp(-N)
    if kieu == "khoang đều":               # một khoang khí trộn đều
        k = 1 - np.exp(-N)
        return k / (1 + R * k)
    if kieu == "dòng chéo":                # khí qua n đoạn nối tiếp, máu cắt ngang
        Pm, Pa = 1.0, 0.0
        for _ in range(n):
            Pb = Pm * (1 - np.exp(-N))
            Pm -= R * Pb / n
            Pa += Pb / n
        return Pa
    if kieu == "cùng dòng":
        return (1 - np.exp(-N * (1 + R))) / (1 + R)
    if kieu == "ngược dòng":
        if abs(R - 1) < 1e-9:
            return N / (1 + N)
        e = np.exp(-N * (1 - R))
        return (1 - e) / (1 - R * e)

for k in ["ngược dòng", "dòng chéo", "khoang đều", "cùng dòng", "khoang vô hạn"]:
    print(f"{k:14s} N=1: {hieu_qua(k, 1):.2f}   N=3: {hieu_qua(k, 3):.2f}")
# ngược dòng     N=1: 0.50   N=3: 0.75
# dòng chéo      N=1: 0.47   N=3: 0.61
# khoang đều     N=1: 0.39   N=3: 0.49
# cùng dòng      N=1: 0.43   N=3: 0.50
# khoang vô hạn  N=1: 0.63   N=3: 0.95
```

![Hiệu quả của năm kiểu sắp xếp dòng chảy theo N, khi dòng máu bằng dòng môi trường (R = 1)](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-1-83d1df6c.webp)
*Hình 1. Hiệu quả của năm kiểu sắp xếp dòng chảy theo N, khi dòng máu bằng dòng môi trường (R = 1). Số liệu mô phỏng từ mô hình tuyến tính trong bài, không phải đo đạc.*

Với cùng bề mặt (cùng N), ngược dòng đứng đầu, dòng chéo thứ hai, khoang đều và cùng dòng xấp xỉ nhau ở cuối. Khoang vô hạn "thắng" chỉ vì giả định môi trường không bao giờ cạn O₂; đó là đặc điểm của môi trường, không phải của thiết kế.

## Phần A – Tiêu hoá

## 2. Từ túi tiêu hoá đến ống một chiều

Tiêu hoá biến thức ăn thành phân tử đủ nhỏ để đi qua bề mặt hấp thụ. Ở động vật đơn bào, thức ăn được bọc vào không bào tiêu hoá, không bào hợp với lysosome và bị phân giải ngay trong tế bào.

Ở thuỷ tức và giun dẹp, tiêu hoá chuyển ra ngoài tế bào nhưng vẫn trong một túi. Túi tiêu hoá (gastrovascular cavity) có một lỗ duy nhất vừa nhận thức ăn vừa thải chất bã (Clark et al., 2018). Enzyme tiết vào lòng túi cắt thức ăn thành mảnh nhỏ, sau đó tế bào thành túi thực bào và tiêu hoá tiếp bên trong.

Penry và Jumars (1987) đề xuất nhìn ruột như một lò phản ứng hoá học. Lò theo mẻ (batch reactor) được nạp, phản ứng, rồi xả hết trước mẻ sau. Lò dòng đẩy (plug-flow reactor) cho hỗn hợp đi một chiều dọc ống, mỗi đoạn ở một giai đoạn phản ứng khác nhau. Lò khuấy liên tục (continuous-flow stirred-tank reactor) vừa nhận vào vừa xả ra, bên trong trộn đều. Một túi một lỗ vận hành gần với lò theo mẻ: muốn nạp mẻ mới thì phải xả mẻ cũ. Theo mô hình của Penry và Jumars, động vật tự tiêu hoá bằng enzyme của chính nó được dự đoán có lợi nhất với ống kiểu dòng đẩy, vì nó cho nhiều sản phẩm nhất trong ít thời gian và thể tích nhất.

Ống tiêu hoá đúng là như vậy: một ống có miệng ở một đầu và hậu môn ở đầu kia (Clark et al., 2018). Vì thức ăn đi một chiều, mỗi đoạn có thể giữ một môi trường riêng: miệng nghiền và trộn nước bọt, dạ dày giữ pH thấp, ruột non trung tính với enzyme tuỵ và bề mặt hấp thụ khổng lồ. Ở chim, dạ dày cơ (mề) nghiền thức ăn thay cho răng (Clark et al., 2018).

So sánh này cũng giải thích vì sao túi tiêu hoá chỉ gặp ở động vật nhỏ, ít hoạt động, ăn từng bữa rời rạc. Khi nhu cầu năng lượng cao và thức ăn đến liên tục, một lò phải ngừng giữa hai mẻ trở thành nút thắt. Lò phản ứng là mô hình lý tưởng; ruột thật có nhu động và trộn ngược, nên mô hình dùng để đặt câu hỏi định lượng chứ không phải mô tả nguyên dạng. Ở mức lớp 11, ý cần giữ lại là: một lỗ thì phải làm theo mẻ, hai lỗ thì làm được như dây chuyền.

## 3. Amylase nước bọt sau khi nuốt

Amylase nước bọt thường được tả là "hoạt động ở miệng rồi bị bất hoạt ở dạ dày". Thực tế không dứt khoát như vậy.

### Một thí nghiệm pH

Trong thí nghiệm thực hành Hoá sinh quen thuộc, nước bọt pha loãng được trộn với tinh bột trong đệm phosphate ở nhiều pH, rồi cứ vài phút nhỏ một giọt lên bản sứ có Lugol. Tinh bột còn nguyên cho màu xanh đen; khi bị cắt dần, màu chuyển nâu, cam, rồi vàng. Hình 2 là kết quả một lần làm với bảy mức pH từ 5,3 đến 8,4 (chi tiết quy trình: [thí nghiệm pH, nhiệt độ và ion với amylase](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/)).

![Màu Lugol theo thời gian ở bảy mức pH, mã hoá thành thang thứ bậc tự đặt: 0 = xanh đen, 1 = nâu đen, 2 = nâu, 3 = nâu vàng hoặc cam, 4 = vàng](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-3-b6f7d768.webp)
*Hình 2. Màu Lugol theo thời gian ở bảy mức pH, mã hoá thành thang thứ bậc tự đặt: 0 = xanh đen, 1 = nâu đen, 2 = nâu, 3 = nâu vàng hoặc cam, 4 = vàng. Ô trống: không thử ở phút 13. Một ống cho mỗi pH.*

Ống pH 6,8 đổi màu sớm nhất (nâu từ phút 6) và vàng hẳn ở phút 17. Ống pH 6,2 chậm hơn, đến phút 17 mới nâu vàng. Ống 5,6 và 7,2 chỉ bắt đầu nâu ở phút 17. Ba ống 5,3, 7,7 và 8,4 vẫn xanh đen. Hoạt tính cao nhất quanh trung tính và giảm nhanh khi lệch về hai phía.

Kết quả có ba giới hạn: mỗi pH chỉ một ống nên không ước lượng được sai số; thang màu do người quan sát gán, không phải phép đo quang; và ống acid nhất chỉ ở pH 5,3, nên thí nghiệm không nói được amylase còn sống bao lâu ở pH 3.

### Tài liệu nói gì về dạ dày người

Fried và cộng sự (1987) đo amylase ở hỗng tràng của 6 người tình nguyện sau các bữa ăn lỏng. Amylase nước bọt vẫn qua được dạ dày, chiếm 13,8 ± 3,9% (trung bình ± SEM) tổng amylase ở hỗng tràng. Trong ống nghiệm, amylase bị bất hoạt trong dịch vị khi pH giảm từ 3,8 xuống 3,3.

Rosenblum và cộng sự (1988) bổ sung: ở pH 3 và 37 °C, có tinh bột 1% thì 56% hoạt tính còn lại sau 60 phút; không có tinh bột chỉ còn 6%. Tinh bột và các oligosaccharide glucose che chở enzyme.

Ghép hai kết quả lại (đây là suy luận, chưa phải phép đo trực tiếp trong dạ dày): thức ăn cần thời gian để trộn đều với dịch vị, và tinh bột trong khối thức ăn che chở amylase, nên enzyme nhiều khả năng tiếp tục cắt tinh bột trong thực quản và trong dạ dày cho đến khi pH xuống quanh 3–4. Thí nghiệm pH ở trên phù hợp với hướng đó nhưng không đo được ngưỡng bất hoạt.

Dạ dày cũng không tiết pepsin trực tiếp. Tế bào chính tiết pepsinogen, dạng tiền enzyme bất hoạt; HCl do tế bào viền tiết ra cần cho việc chuyển pepsinogen thành pepsin (Betts et al., 2022).

| | Thí nghiệm pH (một lần làm) | Fried et al. (1987) | Rosenblum et al. (1988) |
|---|---|---|---|
| Đối tượng | Nước bọt pha loãng, tinh bột, đệm phosphate | 6 người, bữa ăn lỏng | Amylase kiểu nước bọt in vitro |
| Kết quả chính | Mạnh nhất ở pH 6,8; gần như không đổi màu ở 5,3 sau 17 phút | 13,8 ± 3,9% amylase hỗng tràng là amylase nước bọt; bất hoạt khi pH 3,8 → 3,3 | pH 3, 60 phút: 56% còn lại có tinh bột 1%, 6% không có |
| Giới hạn | Định tính, 1 ống mỗi pH, không thử pH < 5,3 | Bữa ăn lỏng, cỡ mẫu nhỏ | In vitro |

*Bảng 2. Amylase nước bọt: thí nghiệm pH và hai nghiên cứu.*

## 4. Ăn cỏ: lò lên men trước hay sau ruột non?

Cellulose là nguồn năng lượng lớn nhưng khó phân giải. Động vật có xương sống ăn cỏ dựa vào vi sinh vật cộng sinh. Stevens và Hume (1998) tóm tắt ba đóng góp chính: lên men carbohydrate thành acid béo mạch ngắn (short-chain fatty acids, SCFA), chuyển hợp chất chứa nitrogen thành ammonia và protein vi sinh vật, tổng hợp vitamin nhóm B.

### Dạ cỏ: lên men trước dạ dày

Dạ dày động vật nhai lại có bốn ngăn: dạ cỏ (rumen), dạ tổ ong (reticulum), dạ lá sách (omasum), dạ múi khế (abomasum) (Clark et al., 2018). Hai ngăn đầu chứa vi khuẩn và sinh vật nguyên sinh tiêu hoá được cellulose; con vật ợ miếng thức ăn từ dạ tổ ong lên nhai lại.

```mermaid
flowchart TB
    A["Miệng: nhai sơ bộ, nuốt"] --> B["Dạ cỏ (rumen): vi sinh vật lên men"]
    B --> C["Dạ tổ ong (reticulum)"]
    C -->|"ợ lên, nhai lại"| A
    C --> D["Dạ lá sách (omasum)"]
    D --> E["Dạ múi khế (abomasum): dịch vị"]
    E --> F["Ruột non: tiêu hoá vi sinh vật, hấp thụ amino acid"]
```

Vi sinh vật theo thức ăn xuống dạ múi khế và ruột non, nơi chúng bị tiêu hoá như một nguồn protein. Ở bò sữa, protein vi sinh vật cung cấp một phần lớn amino acid tới ruột non (Clark et al., 1992); ước lượng tổng hợp protein vi sinh vật là thành phần quan trọng của các mô hình protein chuyển hoá (Firkins et al., 2006).

Đây là câu trả lời cho câu đố "trâu bò ăn cỏ mà vẫn đủ protein". Cỏ nghèo protein, nhưng vi sinh vật trong dạ cỏ dùng ammonia và các hợp chất chứa nitrogen đơn giản để tạo protein của chính chúng (Stevens & Hume, 1998). Khi cả khối vi sinh vật trôi xuống dạ múi khế, con vật tiêu hoá chúng như ăn một bữa giàu protein.

Không phải động vật nhai lại nào cũng giống nhau. Hofmann (1989) so sánh hình thái hệ tiêu hoá của 65 loài và chia chúng thành ba kiểu ăn: loài chọn thức ăn đậm đặc (lá non, chồi, quả), loài ăn cỏ thô, và loài ăn hỗn hợp nằm giữa. "Dạ dày 4 ngăn" vì thế là một khung chung có nhiều biến thể.

Theo Penry và Jumars (1987), động vật lên men vật liệu khó tiêu được dự đoán dùng một lò khuấy liên tục nối tiếp một lò dòng đẩy, trừ khi thức ăn đi qua rất chậm. Dạ cỏ và ruột non khớp đúng hình mẫu đó: dạ cỏ giữ thức ăn lâu và trộn đều để vi sinh vật có thời gian làm việc, ruột non nhận hỗn hợp đã lên men và hấp thụ dọc chiều dài.

### Manh tràng: lên men sau ruột non

Ngựa và thỏ lên men ở manh tràng và ruột già. SCFA được hấp thụ ở đó. Nhưng vi sinh vật nằm sau ruột non, nên protein trong tế bào của chúng khó được tận dụng; theo Stevens và Hume (1998), chỉ loài lên men trước dạ dày và loài lên men ruột sau có ăn lại phân mới tiếp cận được nguồn protein này. Thỏ giải bài toán bằng cách thải ra phân mềm chứa chất từ manh tràng và ăn lại chúng (caecotrophy), nhờ đó cho phần vi sinh vật đi qua ruột non lần thứ hai (Hörnicke, 1981). Ở thỏ, ruột non và manh tràng đều lớn để thức ăn thực vật có nhiều thời gian tiêu hoá hơn (Clark et al., 2018).

Vì vậy câu "chất dinh dưỡng đơn giản được hấp thụ qua manh tràng" đúng với SCFA, nhưng chưa đúng với amino acid nếu con vật không ăn lại phân.

| | Lên men trước dạ dày | Lên men ruột sau |
|---|---|---|
| Vị trí | Dạ cỏ, dạ tổ ong | Manh tràng, ruột già |
| Ví dụ | Bò, trâu, cừu | Ngựa, thỏ |
| SCFA | Hấp thụ | Hấp thụ |
| Protein vi sinh vật | Tiêu hoá ở dạ múi khế, ruột non | Mất theo phân, trừ khi ăn lại phân mềm |

*Bảng 3. Hai vị trí của lò lên men.*

### Ở cá: chiều dài ruột và dạ dày

Cá chép thuộc họ Cyprinidae, một nhóm không có dạ dày thật; đoạn ruột trước phình ra nhưng không tiết acid và pepsin. Dạ dày đã mất nhiều lần độc lập ở động vật có hàm, và việc mất dạ dày đi kèm mất các gene của dạ dày như pepsinogen (Castro et al., 2014). Chiều dài ruột của cá liên quan đến chế độ ăn và môi trường sống: loài ăn thực vật và tảo thường có ruột dài hơn loài ăn thịt, nhưng các nhóm dinh dưỡng chồng lấn nhiều (Duque-Correa et al., 2024). Đặt ruột cá rô phi cạnh ruột cá chép khi mổ, ruột cá rô phi thường cuộn nhiều vòng hơn. Một cặp mẫu như vậy chỉ gợi ý, không đủ để kết luận (xem [giải phẫu cá chép và cá rô phi](/blog/giai-phau-ca-chep-va-ca-ro-phi/)).

## Phần B – Hô hấp

## 5. Bề mặt cơ thể, da và ống khí

Giun dẹp, giun tròn, ruột khoang trao đổi khí qua bề mặt cơ thể. Theo định luật Fick, cách này chỉ đủ khi khoảng cách khuếch tán ngắn; trao đổi khí trực tiếp qua màng bề mặt hiệu quả với sinh vật có đường kính dưới khoảng 1 mm (Clark et al., 2018). Khi cơ thể lớn lên theo mọi chiều, thể tích (và nhu cầu O₂) tăng nhanh hơn diện tích da, còn đường đi từ da vào tế bào sâu nhất dài ra. Giun đất vẫn thở qua da nhờ mạng mao mạch dày ngay dưới da (Clark et al., 2018), máu chảy liên tục giữ chênh lệch phân áp.

Da ếch mỏng, ẩm và có nhiều mao mạch ngay dưới (xem [giải phẫu ếch đồng](/blog/giai-phau-ech-dong/)). Piiper và Scheid (1975) xếp da lưỡng cư vào mô hình khoang vô hạn: lớp nước hoặc không khí quanh da lớn đến mức phân áp của nó gần như không đổi khi máu lấy O₂. Ở một số kỳ giông, da, mang và phổi cùng hoạt động (Hsia et al., 2013). Giới hạn của kiểu thở này là $A$ không vượt được diện tích da, và da phải luôn ẩm.

Côn trùng đi đường khác hẳn: thay vì đưa máu đến bề mặt, chúng đưa không khí đến tận tế bào qua hệ ống khí phân nhánh mở ra ngoài bằng lỗ thở. Ngoài co dãn phần bụng, Westneat và cộng sự (2003) dùng X-quang synchrotron trên côn trùng sống và thấy thêm một cơ chế: ống khí ở đầu và ngực của bọ cánh cứng, dế và kiến nén – giãn nhịp nhàng, nhanh, theo cách không giải thích được bằng cử động cơ thể hay tuần hoàn dịch.

## 6. Mang cá: vì sao ngược dòng?

Cá phải lấy O₂ từ một môi trường khó hơn nhiều so với không khí: không khí có khoảng 21% O₂, còn nồng độ O₂ hoà tan trong nước thấp hơn rất nhiều (Clark et al., 2018).

Mổ cá chép sẽ thấy bốn đôi mang nằm dưới xương nắp mang, mỗi mang có cung mang, lược mang và sợi mang (xem [giải phẫu cá chép và cá rô phi](/blog/giai-phau-ca-chep-va-ca-ro-phi/)). Nước vào miệng, qua sợi mang, ra khe mang. Miệng và nắp mang phối hợp như hai cái bơm, tạo dòng **nước** (không phải dòng khí) đi gần như liên tục và một chiều qua mang.

Dòng một chiều cho phép bước tiếp theo: trong các phiến mang, máu chảy ngược chiều nước. Piiper và Scheid (1975) xếp mang cá vào hệ ngược dòng và phân tích số liệu trao đổi khí của một loài cá nhám. Hình 3 cho thấy điều đó có nghĩa gì.

![Phân áp O₂ của nước và máu dọc bề mặt trao đổi khi chảy cùng chiều (trái) và ngược chiều (phải)](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-2-409c43ec.webp)
*Hình 3. Phân áp O₂ của nước và máu dọc bề mặt trao đổi khi chảy cùng chiều (trái) và ngược chiều (phải). Mô phỏng từ mô hình tuyến tính, N = 3, R = 1; số liệu giả định.*

Khi cùng dòng (trái), máu lấy O₂ nhanh ở đầu vào, nhưng hai đường sớm chạy song song: nửa sau bề mặt gần như vô dụng, và máu không vượt được phân áp của nước đi ra (50%). Khi ngược dòng (phải), máu sắp rời mang gặp nước vừa vào; ở mọi điểm máu gặp nước có phân áp cao hơn một khoảng gần như không đổi, nên cả chiều dài đều làm việc và máu đi ra đạt 75%.

"Hiệu quả" ở đây là phân áp O₂ tương đối của máu đi ra trong một mô hình có tham số giả định, không phải số đo trên cá thật; ưu thế của ngược dòng chỉ rõ khi bề mặt đủ lớn (N cao, Hình 1). Hiệu quả đo được trên cá nhám thấp hơn hiệu quả tối đa lý thuyết, và khoảng cách giữa các cơ quan thật hẹp hơn khoảng cách giữa các mô hình (Piiper & Scheid, 1975).

Mang còn làm nhiều việc khác. Evans và cộng sự (2005) mô tả mang cá là nơi chính của trao đổi khí, điều hoà áp suất thẩm thấu, cân bằng acid–base và thải chất thải chứa nitrogen. Theo đúng định luật Fick, một bề mặt rộng và mỏng tốt cho O₂ thì về nguyên tắc cũng cho nước và ion đi qua dễ hơn; vì vậy thiết kế của mang là một bài toán nhiều mục tiêu chứ không chỉ tối đa hoá trao đổi khí. Nguyên lý ngược dòng còn gặp ở các hệ khác trong cơ thể, sẽ bàn trong [bài về tuần hoàn và cân bằng nội môi](/blog/tuan-hoan-va-can-bang-noi-moi/).

## 7. Phổi: túi, dòng chéo và dòng khí một chiều

### Phổi thú: một khoang thông khí đều

Phế nang của thú là túi cụt; khí vào và ra cùng một đường. Mỗi lần hít vào, khí mới trộn với khí cặn còn lại trong phổi, nên phân áp O₂ trong phế nang luôn thấp hơn không khí bên ngoài. Máu mao mạch quanh phế nang chỉ có thể tiến tới phân áp của khí phế nang, không phải của không khí. Đây là mô hình khoang thông khí đều (Piiper & Scheid, 1975).

### Phổi chim: ống, túi khí và dòng chéo

Maina (2006) gọi hệ phổi – túi khí của chim là bộ máy hô hấp phức tạp nhất về cấu trúc và hiệu quả nhất về chức năng trong các động vật có xương sống thở khí. Phổi cứng, gần như không đổi thể tích, nên mô trao đổi được chia rất nhỏ, tạo bề mặt hô hấp rộng. Hàng rào khí – máu rất mỏng. Và phổi (nơi trao đổi khí) tách khỏi các túi khí (cái bơm), nhờ vậy phổi được thông khí liên tục và một chiều qua các ống khí nhỏ (parabronchi), cả khi hít vào lẫn khi thở ra. Đây chính là nội dung của "hô hấp kép": mỗi chu kì thở, khí đi qua phổi theo cùng một hướng hai lần.

Trong phổi chim, mao mạch máu cắt ngang ống khí. Khí đi dọc ống và nghèo O₂ dần; mỗi đoạn mao mạch chỉ gặp khí ở một vị trí, rồi máu từ mọi đoạn trộn lại thành máu động mạch. Piiper và Scheid (1975) gọi đây là hệ dòng chéo. Scheid và Piiper (1972) kiểm tra mô hình này bằng cách đảo chiều dòng khí trong parabronchi ở vịt. Với một hệ ngược dòng, đảo chiều sẽ biến nó thành cùng dòng và làm hiệu quả giảm rõ; với dòng chéo thì hướng dòng không quan trọng. Kết quả: phân áp khí và máu không phụ thuộc hướng dòng khí (Scheid & Piiper, 1972), đúng như mô hình dòng chéo dự đoán. Maina (2006) mô tả thêm các thành phần ngược dòng và kiểu "multicapillary serial arterialization" (máu được nạp O₂ qua nhiều mao mạch nối tiếp), nên không nên nói phổi chim "hoàn toàn không có ngược dòng".

Vậy phổi chim có "hiệu quả cao nhất"? Trong các động vật thở khí thì đúng (Maina, 2006), và hơn phổi thú cả về lý thuyết; nhưng đặt cạnh mang cá thì dòng chéo có hiệu quả tối đa thấp hơn ngược dòng (Hình 1). Chim không cần ngược dòng theo cách cá cần, vì không khí giàu O₂ hơn nước rất nhiều.

### Dòng khí một chiều không chỉ có ở chim

Dòng khí một chiều từng được gắn với túi khí và với việc bay. Ba nghiên cứu trên bò sát đổi cách nhìn này.

| Nhóm | Loài | Có túi khí kiểu chim? | Kết quả | Nguồn |
|---|---|---|---|---|
| Cá sấu | Cá sấu Mỹ (*Alligator mississippiensis*) | Không | Khí đi một chiều qua parabronchi | Farmer & Sanders (2010) |
| Thằn lằn | Kỳ đà savan (*Varanus exanthematicus*) | Không | Dòng một chiều theo vùng trong phổi | Schachner et al. (2014) |
| Thằn lằn | Cự đà xanh (*Iguana iguana*) | Không | Dòng một chiều dù phổi có cấu trúc đơn giản | Cieri et al. (2014) |

*Bảng 4. Dòng khí một chiều đã được ghi nhận ngoài chim.*

Farmer và Sanders (2010) cho rằng dòng một chiều có thể đã có ở tổ tiên archosaur, nhóm gồm cả cá sấu, khủng long và chim. Schachner và cộng sự (2014) đưa ra hai kịch bản cho kỳ đà: dòng một chiều tiến hoá độc lập, hoặc đã có từ tổ tiên chung của Diapsida. Phát hiện ở cự đà (Cieri et al., 2014) cho thấy dòng một chiều không đòi hỏi một phổi phức tạp. Điểm chung của ba nghiên cứu: dòng khí một chiều xuất hiện ở những động vật biến nhiệt không bay, nên không thể giải thích nó chỉ bằng nhu cầu của việc bay. Nguồn gốc của nó vẫn đang được tranh luận.

### Cử động hô hấp: bơm đẩy và bơm hút

Cách khí được đưa vào phổi cũng khác nhau. Ếch dùng bơm thềm miệng: hạ thềm miệng để hút khí vào khoang miệng qua lỗ mũi, rồi nâng thềm miệng để ép khí vào phổi (Witzmann et al., 2019). Đó là bơm áp suất dương; ếch không có cơ hoành. Thú làm ngược lại: cơ hoành và cơ liên sườn mở rộng lồng ngực, tạo áp suất âm hút khí vào. "Bò sát co dãn các cơ hô hấp" là mô tả quá chung; cá sấu là ví dụ rõ nhất. Ở cá sấu Mỹ, cơ ischiopubis và ischiotruncus hoạt động khi hít vào, xoay xương mu xuống để tăng thể tích khoang bụng, hỗ trợ cơ chế thở giống cơ hoành (Farmer & Carrier, 2000).

## 8. Tổng hợp: một bảng cho ruột, mang và phổi

| Cơ quan | Túi hay ống | Kiểu dòng chảy | Cách giữ chênh lệch |
|---|---|---|---|
| Túi tiêu hoá (thuỷ tức) | Túi một lỗ | Lò theo mẻ | Nạp – tiêu hoá – xả từng mẻ |
| Ống tiêu hoá | Ống | Lò dòng đẩy | Thức ăn đi một chiều, mỗi đoạn một môi trường |
| Dạ cỏ + ruột non | Buồng + ống | Khuấy liên tục rồi dòng đẩy | Giữ thức ăn lâu cho vi sinh vật, rồi hấp thụ dọc ống |
| Da lưỡng cư | Bề mặt ngoài | Khoang vô hạn | Môi trường lớn, gần như không cạn O₂ |
| Ống khí côn trùng | Ống phân nhánh | Khuếch tán + nén – giãn | Khí đưa thẳng tới mô |
| Mang cá | Dòng một chiều | Ngược dòng | Máu luôn gặp nước có phân áp cao hơn |
| Phổi thú | Túi | Khoang thông khí đều | Diện tích rất lớn bù cho khí bị trộn |
| Phổi chim | Ống + túi khí | Dòng chéo (có thành phần ngược dòng) | Dòng khí một chiều liên tục |

*Bảng 5. Tổng hợp túi – ống và kiểu dòng chảy.*

Từ bảng này rút ra ba bài học thiết kế: (1) bề mặt tốt luôn tăng $A$ và giảm $T$, dù là nhung mao ruột, sợi mang hay mao khí của chim; (2) chênh lệch chỉ giữ được khi có dòng chảy liên tục ở **cả hai phía**; (3) dòng một chiều là bước nhảy lớn nhất, vì nó mở ra cả chuyên hoá theo đoạn lẫn ngược dòng hay dòng chéo.

Trong chuỗi bài về chuyển hoá vật chất và năng lượng, bài này nằm giữa [quang hợp và hô hấp ở thực vật](/blog/quang-hop-va-ho-hap-o-thuc-vat/) (nơi O₂ được dùng) và [tuần hoàn](/blog/tuan-hoan-va-can-bang-noi-moi/) (cách O₂ và chất dinh dưỡng được mang đi).

## 9. Kết luận và câu hỏi mở

Hai câu hỏi giải thích phần lớn sự đa dạng của cơ quan tiêu hoá và hô hấp: bề mặt lớn và mỏng đến đâu, và dòng chảy qua nó được sắp xếp thế nào. Câu "hiệu quả nhất" luôn cần kèm phạm vi và tiêu chí, vì mô hình lý thuyết và số đo trên động vật thật không trùng nhau.

<div class="callout callout-warning">
<p class="callout-title">Những cách nói cần chính xác hơn</p>

- "Phổi chim có hiệu quả trao đổi khí cao nhất" → hiệu quả nhất **trong các động vật thở khí** (Maina, 2006); mô hình dòng chéo vẫn kém ngược dòng về hiệu quả tối đa.
- "Hô hấp kép, dòng khí một chiều là đặc trưng riêng của chim" → dòng một chiều đã được ghi nhận ở cá sấu, kỳ đà và cự đà.
- "Cá có lưu thông khí nhờ miệng và nắp mang" → đó là dòng **nước**.
- "Bề mặt trao đổi khí có tỉ lệ S/V lớn" → điều quan trọng là diện tích trao đổi so với khối lượng và nhu cầu chuyển hoá của cơ thể.
- "Amylase nước bọt bị bất hoạt ngay khi vào dạ dày" → enzyme nhiều khả năng còn hoạt động trong khối thức ăn một thời gian; in vitro nó bị bất hoạt khi pH xuống 3,8–3,3 (Fried et al., 1987), và tinh bột che chở nó (Rosenblum et al., 1988).
- "Chất dinh dưỡng được hấp thụ qua manh tràng" → đúng với SCFA; protein vi sinh vật cần ăn lại phân mềm.

</div>

Một câu hỏi mở dành cho bạn: nếu ngược dòng có hiệu quả tối đa cao nhất, vì sao phổi chim không tiến hoá theo kiểu ngược dòng? Gợi ý: so sánh lợi ích của ngược dòng với chi phí xây dựng nó khi môi trường đã giàu O₂ như không khí.

Nếu có điều kiện làm thí nghiệm, bạn có thể mở rộng thí nghiệm amylase ở mục 3 theo hướng của Rosenblum và cộng sự (1988): ủ amylase nước bọt ở pH 2–7 trong một khoảng thời gian, có và không có tinh bột đặc, rồi mới thử hoạt tính ở pH trung tính. Nên làm vài ống mỗi điều kiện.

## Tài liệu tham khảo

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology 2e*. OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/23-4-the-stomach

Binks, A. (n.d.). Fick's law of diffusion. In *Pulmonary physiology for pre-clinical students*. LibreTexts Medicine. Retrieved December 8, 2026, from https://med.libretexts.org/Courses/Virginia_Tech_Carilion_School_of_Medicine/Pulmonary_Physiology_for_Pre-Clinical_Students_(Binks)/07%3A_Fundamentals_of_Gas_Exchange/7.02%3A_Fick's_law_of_diffusion

Castro, L. F. C., Gonçalves, O., Mazan, S., Tay, B.-H., Venkatesh, B., & Wilson, J. M. (2014). Recurrent gene loss correlates with the evolution of stomach phenotypes in gnathostome history. *Proceedings of the Royal Society B: Biological Sciences, 281*(1775), 20132669. https://doi.org/10.1098/rspb.2013.2669

Cieri, R. L., Craven, B. A., Schachner, E. R., & Farmer, C. G. (2014). New insight into the evolution of the vertebrate respiratory system and the discovery of unidirectional airflow in iguana lungs. *Proceedings of the National Academy of Sciences, 111*(48), 17218–17223. https://doi.org/10.1073/pnas.1405088111

Clark, J. H., Klusmeyer, T. H., & Cameron, M. R. (1992). Microbial protein synthesis and flows of nitrogen fractions to the duodenum of dairy cows. *Journal of Dairy Science, 75*(8), 2304–2323. https://doi.org/10.3168/jds.S0022-0302(92)77992-2

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology 2e*. OpenStax. https://openstax.org/books/biology-2e/pages/34-1-digestive-systems

Duque-Correa, M. J., Clements, K. D., Meloro, C., Ronco, F., Boila, A., Indermaur, A., Salzburger, W., & Clauss, M. (2024). Diet and habitat as determinants of intestine length in fishes. *Reviews in Fish Biology and Fisheries, 34*(3), 1017–1034. https://doi.org/10.1007/s11160-024-09853-3

Evans, D. H., Piermarini, P. M., & Choe, K. P. (2005). The multifunctional fish gill: Dominant site of gas exchange, osmoregulation, acid-base regulation, and excretion of nitrogenous waste. *Physiological Reviews, 85*(1), 97–177. https://doi.org/10.1152/physrev.00050.2003

Farmer, C. G., & Carrier, D. R. (2000). Pelvic aspiration in the American alligator (*Alligator mississippiensis*). *Journal of Experimental Biology, 203*(11), 1679–1687. https://doi.org/10.1242/jeb.203.11.1679

Farmer, C. G., & Sanders, K. (2010). Unidirectional airflow in the lungs of alligators. *Science, 327*(5963), 338–340. https://doi.org/10.1126/science.1180219

Firkins, J. L., Hristov, A. N., Hall, M. B., Varga, G. A., & St-Pierre, N. R. (2006). Integration of ruminal metabolism in dairy cattle. *Journal of Dairy Science, 89*(Suppl. 1), E31–E51. https://doi.org/10.3168/jds.S0022-0302(06)72362-1

Fried, M., Abramson, S., & Meyer, J. H. (1987). Passage of salivary amylase through the stomach in humans. *Digestive Diseases and Sciences, 32*(10), 1097–1103. https://doi.org/10.1007/BF01300195

Hofmann, R. R. (1989). Evolutionary steps of ecophysiological adaptation and diversification of ruminants: A comparative view of their digestive system. *Oecologia, 78*(4), 443–457. https://doi.org/10.1007/BF00378733

Hörnicke, H. (1981). Utilization of caecal digesta by caecotrophy (soft faeces ingestion) in the rabbit. *Livestock Production Science, 8*(4), 361–366. https://doi.org/10.1016/0301-6226(81)90054-3

Hsia, C. C. W., Schmitz, A., Lambertz, M., Perry, S. F., & Maina, J. N. (2013). Evolution of air breathing: Oxygen homeostasis and the transitions from water to land and sky. *Comprehensive Physiology, 3*, 849–915. https://doi.org/10.1002/cphy.c120003

Maina, J. N. (2006). Development, structure, and function of a novel respiratory organ, the lung-air sac system of birds: To go where no other vertebrate has gone. *Biological Reviews, 81*(4), 545–579. https://doi.org/10.1017/S1464793106007111

Penry, D. L., & Jumars, P. A. (1987). Modeling animal guts as chemical reactors. *The American Naturalist, 129*(1), 69–96. https://doi.org/10.1086/284623

Piiper, J., & Scheid, P. (1972). Maximum gas transfer efficacy of models for fish gills, avian lungs and mammalian lungs. *Respiration Physiology, 14*(1–2), 115–124. https://doi.org/10.1016/0034-5687(72)90022-9

Piiper, J., & Scheid, P. (1975). Gas transport efficacy of gills, lungs and skin: Theory and experimental data. *Respiration Physiology, 23*(2), 209–221. https://doi.org/10.1016/0034-5687(75)90061-4

Rosenblum, J. L., Irwin, C. L., & Alpers, D. H. (1988). Starch and glucose oligosaccharides protect salivary-type amylase activity at acid pH. *American Journal of Physiology, 254*(5 Pt 1), G775–G780. https://doi.org/10.1152/ajpgi.1988.254.5.G775

Schachner, E. R., Cieri, R. L., Butler, J. P., & Farmer, C. G. (2014). Unidirectional pulmonary airflow patterns in the savannah monitor lizard. *Nature, 506*(7488), 367–370. https://doi.org/10.1038/nature12871

Scheid, P., & Piiper, J. (1972). Cross-current gas exchange in avian lungs: Effects of reversed parabronchial air flow in ducks. *Respiration Physiology, 16*(3), 304–312. https://doi.org/10.1016/0034-5687(72)90060-6

Stevens, C. E., & Hume, I. D. (1998). Contributions of microbes in vertebrate gastrointestinal tract to production and conservation of nutrients. *Physiological Reviews, 78*(2), 393–427. https://doi.org/10.1152/physrev.1998.78.2.393

Westneat, M. W., Betz, O., Blob, R. W., Fezzaa, K., Cooper, W. J., & Lee, W.-K. (2003). Tracheal respiration in insects visualized with synchrotron X-ray imaging. *Science, 299*(5606), 558–560. https://doi.org/10.1126/science.1078008

Witzmann, F., Brainerd, E. L., & Konow, N. (2019). Eye movements in frogs and salamanders—Testing the palatal buccal pump hypothesis. *Integrative Organismal Biology, 1*(1), obz011. https://doi.org/10.1093/iob/obz011
