---
title: 'Quần xã sinh vật: loài chủ chốt, lưới thức ăn và diễn thế qua bằng chứng'
type: article
tags:
  - article
  - biology
  - ecology
  - community-ecology
  - ecological-succession
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 20 - Quần xã sinh vật.md
url: /blog/quan-xa-sinh-vat/
topic: biology
updated: '2026-12-07'
date: '2026-12-07'
status: draft
order: 20
translationUrl: /en/blog/quan-xa-sinh-vat/
translationTitle: 'Biological Communities: Keystone Species, Food Webs, and Succession Explained'
description: >-
  Quần xã sinh vật: phân biệt loài ưu thế và loài chủ chốt, cách đo độ phức tạp
  lưới thức ăn, ba cơ chế diễn thế, có thí nghiệm gốc và code Python.
isIndex: false
---
Quần xã sinh vật (biological community) là tập hợp các quần thể khác loài cùng sống trong một không gian và thời gian xác định, gắn bó với nhau thành một thể thống nhất và tương đối ổn định (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Ba mảng chính của chủ đề là vai trò loài, lưới thức ăn và diễn thế, và ở mảng nào cũng phải nói rõ đang đo bằng gì. Loài chủ chốt nhận ra qua tác động chứ không qua số lượng: đó là loài có tác động lớn bất thường so với độ phong phú của nó (Power et al., 1996). Lưới thức ăn vùng nhiệt đới nhiều loài hơn, nhưng trên 196 lưới thức ăn, vĩ độ không làm thay đổi cấu trúc lưới ở cửa sông, biển và trên cạn (Cirtwill et al., 2015). Trong ba cơ chế diễn thế, cơ chế ức chế (inhibition) có nhiều bằng chứng ủng hộ nhất (Connell & Slatyer, 1977). Bài dành cho học sinh chuyên Sinh, sinh viên năm đầu và giáo viên THPT, kèm code Python tính chỉ số lưới thức ăn.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Loài ưu thế** là loài nhiều, sinh khối lớn; **loài chủ chốt** là loài có tác động lớn so với độ phong phú, thường chỉ xác định được bằng thí nghiệm loại bỏ.
- Kẻ săn mồi có thể *làm tăng* số loài ở bậc dưới: loại sao biển khỏi bãi đá, quần xã nghèo loài đi (Paine, 1966).
- "Lưới thức ăn phức tạp hơn ở vùng nhiệt đới" đúng theo nghĩa nhiều loài hơn, chưa đúng một cách nhất quán theo nghĩa cấu trúc mạng.
- Diễn thế không chỉ do cạnh tranh: có ba cơ chế facilitation, tolerance và inhibition; "đỉnh cực" là khái niệm mô hình.

</div>

## 1. Quần xã sinh vật là gì

Trong một khu rừng ngập mặn có cây đước, cây trang, có cua ăn lá rụng, chim kiếm ăn khi nước ròng và vi khuẩn phân giải mùn bã. Gọi cả tập hợp ấy là quần xã nghĩa là coi các quần thể như một đơn vị có cấu trúc riêng. Tài liệu chuyên Sinh học THPT mô tả quần xã bằng ba nhóm đặc trưng: thành phần loài, sự phân bố của các loài trong không gian, và quan hệ giữa các loài (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

```mermaid
flowchart TB
    A["Quần xã sinh vật"] --> B["Thành phần loài và vai trò loài (mục 2)"]
    A --> C["Quan hệ giữa các loài (mục 3)"]
    C --> D["Lưới thức ăn (mục 4)"]
    B --> E["Diễn thế sinh thái (mục 5)"]
    D --> E
```

Sợi chỉ nối các mục là một thí nghiệm trên bãi đá triều ven biển Thái Bình Dương: Robert Paine loại sao biển *Pisaster* khỏi một đoạn bãi. Trực giác bảo bỏ kẻ săn mồi thì quần xã giàu loài hơn. Kết quả ngược lại. Hệ kém đa dạng đi, vì không còn ai ngăn một loài độc chiếm không gian bám (Paine, 1966). Một dòng định nghĩa về "khống chế sinh học" hay "vai trò của loài" không giải thích được kết quả này.

## 2. Thành phần loài và vai trò của từng loài

### 2.1. Độ giàu loài và độ đa dạng

Thành phần loài gồm số loài và số cá thể mỗi loài. Số loài đơn thuần là độ giàu loài (species richness). Độ đa dạng (diversity) theo nghĩa hẹp còn tính đến độ đều (evenness): hai quần xã cùng 10 loài, một quần xã có các loài nhiều ngang nhau, một quần xã có một loài chiếm gần hết số cá thể, thì quần xã thứ nhất đa dạng hơn (Magurran, 2004). Phân biệt này sẽ cần ở mục 6.

### 2.2. Loài ưu thế, loài đặc trưng và loài chủ chốt

Loài ưu thế (dominant species) là loài có số lượng nhiều, sinh khối lớn hoặc hoạt động mạnh, quyết định bộ mặt của quần xã (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Loài đặc trưng là loài chỉ có ở một quần xã nào đó, hoặc có số lượng nhiều hơn hẳn so với ở các quần xã khác.

Loài chủ chốt (keystone species) thì khác. Tài liệu chuyên THPT mô tả loài chủ chốt là loài kiểm soát các loài khác, thường là động vật ăn thịt ở vị trí cuối của chuỗi thức ăn (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Mô tả này khớp với ví dụ gốc: Paine (1969) đưa ra khái niệm keystone khi nói về kẻ săn mồi giữ một loài ưu thế trong vòng kiểm soát. Năm 1996, mười nhà sinh thái học, trong đó có Paine, đề xuất định nghĩa mở rộng: loài chủ chốt là loài có tác động lên quần xã hay hệ sinh thái lớn, và lớn bất thường so với độ phong phú của nó (Power et al., 1996). Điều làm nên loài chủ chốt là *tỉ lệ* giữa tác động và độ phong phú, không phải vị trí trong chuỗi. Loài ưu thế cũng có tác động lớn, nhưng tác động ấy tương xứng với khối lượng của nó; loài chủ chốt thì ít mà ảnh hưởng nhiều.

Hệ quả thực hành là loài chủ chốt hiếm khi nhận ra được bằng đếm. Cách trực tiếp nhất là loại loài đó đi, hoặc so sánh nơi có và nơi không có nó, rồi đo thay đổi của quần xã, như Paine đã làm. Lỗi hay gặp là gọi loài nhiều nhất là loài chủ chốt. Loài nhiều nhất chỉ là ứng viên cho vai trò ưu thế.

| Vai trò | Tiêu chí | Cách xác định ngoài thực địa | Ví dụ |
| --- | --- | --- | --- |
| Loài ưu thế | Số lượng nhiều, sinh khối lớn, hoạt động mạnh | Đếm cá thể, cân sinh khối, đo độ che phủ | Cây gỗ chiếm tầng tán trong rừng |
| Loài đặc trưng | Chỉ có ở một quần xã hoặc nhiều hơn hẳn ở đó | So sánh danh lục giữa các quần xã | Loài cây ngập mặn ở rừng ven biển |
| Loài chủ chốt | Tác động lớn bất thường so với độ phong phú | Thí nghiệm loại bỏ, so sánh có/không có loài | Sao biển *Pisaster* trên bãi đá (Paine, 1966) |

*Bảng 1. Ba vai trò loài và cách đo. Ví dụ hai hàng đầu mang tính minh hoạ.*

### 2.3. Phân bố trong không gian

Theo chiều thẳng đứng, rừng mưa nhiệt đới phân nhiều tầng theo nhu cầu ánh sáng; theo chiều ngang, sinh vật đổi theo khí hậu và nguồn sống, và ở biển vùng ven bờ đa dạng hơn vùng khơi (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Phân bố như vậy giảm cạnh tranh giữa các loài.

### 2.4. Càng đa dạng càng ổn định?

Câu "quần xã càng đa dạng càng ổn định" quen thuộc nhưng là chủ đề tranh luận lâu năm. Mô hình của May (1972) cho thấy một hệ lớn được nối ngẫu nhiên chỉ ổn định tới một ngưỡng connectance nào đó, vượt ngưỡng thì mất ổn định: phức tạp hơn không tự động bền hơn. Ngược lại, thí nghiệm đồng cỏ của Tilman và Downing (1994) cho thấy các ô nhiều loài thực vật hơn giữ năng suất tốt hơn và phục hồi đầy đủ hơn sau một đợt hạn lớn. McCann (2000) tổng hợp hai luồng và cho rằng mất đa dạng có thể đẩy nhanh việc đơn giản hoá quần xã. Cách viết an toàn là: đa dạng *thường* gắn với ổn định ở mức quần xã, tuỳ cách định nghĩa "ổn định" (ổn định quần thể từng loài, hay ổn định tổng sinh khối).

## 3. Quan hệ giữa các loài và khống chế sinh học

### 3.1. Sáu kiểu quan hệ

Quan hệ giữa hai loài thường được ký hiệu bằng cặp dấu: (+) có lợi, (−) có hại, (0) không ảnh hưởng.

| Quan hệ | Ký hiệu | Thuật ngữ tiếng Anh | Đặc điểm |
| --- | --- | --- | --- |
| Cộng sinh | +/+ | obligate mutualism | Hai loài cùng có lợi, gắn bó bắt buộc |
| Hợp tác | +/+ | facultative mutualism | Hai loài cùng có lợi, có thể sống tách riêng |
| Hội sinh | +/0 | commensalism | Một loài có lợi, loài kia không bị ảnh hưởng |
| Kí sinh; sinh vật ăn sinh vật | +/− | parasitism; predation, herbivory | Một loài sử dụng loài kia làm nguồn sống |
| Ức chế – cảm nhiễm | 0/− | amensalism | Một loài vô tình gây hại loài khác |
| Cạnh tranh | −/− | competition | Hai loài cùng bị hại khi dùng chung nguồn sống |

*Bảng 2. Các kiểu quan hệ giữa hai loài.*

Ở bậc phổ thông, cộng sinh và hợp tác được phân biệt bằng câu hỏi "hai loài có sống tách riêng được không". Tài liệu quốc tế gộp cả hai vào mutualism, tức tương tác có lợi cho cả hai loài, rồi dùng thêm hai tính từ chỉ mức phụ thuộc: bắt buộc (obligate) và không bắt buộc (facultative) (Boucher et al., 1982).

### 3.2. Ký hiệu có thể đổi theo bối cảnh

Chim mỏ đỏ (red-billed oxpecker) bắt ve trên lưng linh dương, trâu bò là ví dụ hợp tác quen thuộc. Một thí nghiệm trên gia súc ở Zimbabwe cho kết quả khác: ngăn chim tiếp cận không làm thay đổi lượng ve trưởng thành trên gia súc, còn chim lại làm vết thương lâu lành hơn vì mổ vào đó (Weeks, 2000). Ít nhất trong bối cảnh này, quan hệ gần với kí sinh hơn là hợp tác. Ký hiệu +/− mô tả tương tác trong điều kiện cụ thể, không phải nhãn cố định của một cặp loài.

Ức chế – cảm nhiễm cũng cần tách hai tầng. Amensalism là *kiểu* tương tác (0/−). Allelopathy là một *cơ chế* hoá học, khi thực vật tiết chất ức chế loài khác. Callaway và Aschehoug (2000) cho thấy cây xâm lấn *Centaurea diffusa* gây hại cho các loài cỏ Bắc Mỹ mạnh hơn nhiều so với các loài cỏ họ hàng ở vùng bản địa của nó, và quy hiệu ứng này cho chất tiết từ rễ cùng ảnh hưởng của chất đó tới cạnh tranh tài nguyên. Ngoài tự nhiên, allelopathy hiếm khi tách khỏi cạnh tranh. Ví dụ quen thuộc trong sách phổ thông là tảo giáp nở hoa làm chết cá, tôm (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

### 3.3. Khống chế sinh học và trophic cascade

Khống chế sinh học là hiện tượng số lượng cá thể của một loài bị giữ ở một mức nhất định do quan hệ hỗ trợ hoặc đối kháng giữa các loài trong quần xã. Khác với nó, kiểm soát sinh học (biological control) là biện pháp con người dùng thiên địch hạn chế sinh vật gây hại (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

Thí nghiệm của Paine (1966) cho thấy khống chế sinh học có thể định hình cả quần xã, vì kẻ săn mồi ngăn một loài độc chiếm nguồn sống giới hạn. Ở vùng ven bờ Bắc Thái Bình Dương, rái cá biển kiểm soát quần thể động vật không xương sống ăn thực vật; nơi mất rái cá, thảm thực vật biển lớn bị phá huỷ (Estes & Palmisano, 1974). Hairston, Smith và Slobodkin (1960) đã lập luận rằng động vật ăn cỏ hiếm khi bị giới hạn bởi thức ăn mà thường bị kẻ săn mồi giới hạn, nên thực vật không bị ăn hết. Chuỗi tác động lan từ trên xuống qua nhiều bậc này gọi là trophic cascade (thác dinh dưỡng). Mũi tên đứt nét trong sơ đồ là kịch bản khi mất kẻ săn mồi.

```mermaid
flowchart TB
    A["Kẻ săn mồi (rái cá biển)"] -- "ăn, giữ số lượng ở mức thấp" --> B["Động vật ăn thực vật"]
    B -- "áp lực ăn giảm" --> C["Thảm thực vật biển phát triển"]
    D["Mất kẻ săn mồi"] -.-> E["Động vật ăn thực vật tăng"]
    E -.-> F["Thảm thực vật bị phá huỷ"]
```

## 4. Chuỗi thức ăn, lưới thức ăn và bậc dinh dưỡng

### 4.1. Hai loại chuỗi và bậc dinh dưỡng

Chuỗi thức ăn có hai loại: bắt đầu bằng sinh vật sản xuất (cỏ → châu chấu → ếch) hoặc bắt đầu bằng mùn bã hữu cơ (lá rụng → giun đất → gà). Cách nhìn quần xã theo bậc dinh dưỡng và dòng năng lượng qua các bậc được Lindeman (1942) đặt nền. Sinh vật sản xuất là bậc dinh dưỡng 1, sinh vật tiêu thụ bậc 1 là bậc dinh dưỡng 2; nói chung, bậc dinh dưỡng bằng bậc tiêu thụ cộng 1.

Trong lưới thức ăn, một loài ăn nhiều loại mồi thì đứng ở nhiều bậc. Rắn ăn chuột (bậc 2) thì ở bậc 3, ăn ếch (bậc 3) thì ở bậc 4. Sinh thái học hiện đại xử lý chuyện này bằng bậc dinh dưỡng trung bình theo con mồi: bậc của một loài bằng 1 cộng trung bình bậc của các con mồi, nên có thể là số lẻ như 3,75.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp khi đếm bậc</p>

Bậc dinh dưỡng và bậc tiêu thụ lệch nhau 1: châu chấu là sinh vật tiêu thụ bậc 1 nhưng ở bậc dinh dưỡng 2. Sinh vật phân giải không được xếp vào một bậc riêng trong sơ đồ chuỗi thức ăn phổ thông. Với loài ăn nhiều loại mồi, cần nói rõ đang đếm theo chuỗi nào.

</div>

![Lưới thức ăn và bậc dinh dưỡng](/vault-assets/hinh-luoi-thuc-an-va-bac-dinh-duong-bf300a9e.svg)

*Hình minh hoạ một lưới thức ăn trên cạn và các bậc dinh dưỡng.*

### 4.2. "Phức tạp" đo bằng gì

"Phức tạp" có thể chỉ ít nhất năm đại lượng: số loài S, số liên kết ăn – bị ăn L, số liên kết trên loài L/S, connectance C = L/S² (tỉ lệ liên kết thực có trên số liên kết có thể có), và độ dài chuỗi. Dunne, Williams và Martinez (2002) dùng connectance làm thước đo độ phức tạp khi phân tích 16 lưới thức ăn có từ 25 đến 172 nút. Đoạn code dưới đây tính các đại lượng này cho một lưới minh hoạ 6 loài (dữ liệu giả định).

```python
import numpy as np
import pandas as pd

# Lưới thức ăn minh hoạ 6 loài (dữ liệu giả định, không phải số đo thực địa)
links = pd.DataFrame({
    "sinh_vat_an":  ["Châu chấu", "Chuột", "Chuột", "Ếch", "Rắn", "Rắn", "Cú", "Cú"],
    "thuc_an":      ["Cỏ", "Cỏ", "Châu chấu", "Châu chấu", "Ếch", "Chuột", "Chuột", "Rắn"],
})
loai = ["Cỏ", "Châu chấu", "Chuột", "Ếch", "Rắn", "Cú"]

S = len(loai)                 # số loài (nút)
L = len(links)                # số liên kết ăn – bị ăn
print(f"S = {S}, L = {L}, L/S = {L/S:.2f}, C = L/S² = {L/S**2:.3f}")

# Bậc dinh dưỡng trung bình theo con mồi: TL_i = 1 + trung bình TL của các con mồi
idx = {s: i for i, s in enumerate(loai)}
A = np.zeros((S, S))
for _, r in links.iterrows():
    A[idx[r.sinh_vat_an], idx[r.thuc_an]] = 1
so_moi = A.sum(axis=1, keepdims=True)
P = np.divide(A, so_moi, out=np.zeros_like(A), where=so_moi > 0)
TL = np.linalg.solve(np.eye(S) - P, np.ones(S))
print(pd.Series(TL.round(2), index=loai).to_string())
```

Kết quả: S = 6, L = 8, L/S = 1,33, C = 0,222; bậc dinh dưỡng lần lượt 1; 2; 2,5; 3; 3,75 và 4,12 cho cỏ, châu chấu, chuột, ếch, rắn, cú. Chuột ăn cả cỏ lẫn châu chấu nên đứng giữa bậc 2 và 3. Một số nghiên cứu dùng mẫu số khác cho connectance, nên khi so sánh cần kiểm tra công thức.

![Lưới thức ăn minh hoạ 6 loài, trục tung là bậc dinh dưỡng trung bình theo con mồi](/vault-assets/bv-20-quan-xa-sinh-vat-1-6e54a546.webp)

*Hình 1. Lưới thức ăn minh hoạ 6 loài, trục tung là bậc dinh dưỡng trung bình theo con mồi. Dữ liệu giả định.*

### 4.3. Lưới thức ăn ở vĩ độ thấp có phức tạp hơn?

Khẳng định "lưới thức ăn phức tạp dần từ vĩ độ cao về vĩ độ thấp" đúng hay sai tuỳ nghĩa của "phức tạp".

Theo nghĩa số loài, khẳng định được ủng hộ mạnh. Phân tích gộp gần 600 gradient cho thấy đa dạng giảm khi đi xa xích đạo là một quy luật rất phổ quát, rõ hơn ở quy mô vùng và ở các bậc dinh dưỡng cao (Hillebrand, 2004). Theo nghĩa cường độ tương tác, phần lớn bằng chứng cũng ủng hộ: tương tác sinh học như ăn thực vật, săn côn trùng thường quan trọng hơn ở vùng nhiệt đới (Schemske et al., 2009). Thí nghiệm sâu giả trên gradient dài 11.660 km qua sáu châu lục cho thấy rủi ro bị săn tăng về phía xích đạo và ở độ cao thấp, do chân khớp săn mồi tạo ra chứ không phải chim hay thú (Roslin et al., 2017).

Ở quy mô địa phương, câu chuyện khác hẳn. Chính Paine (1966), khi so sánh các bãi đá từ 10° đến 49° vĩ Bắc, không thấy quan hệ giữa vĩ độ và đa dạng ở quy mô một bãi; ông giải thích độ đa dạng địa phương bằng số kẻ săn mồi và hiệu quả của chúng.

Theo nghĩa cấu trúc mạng, bức tranh không nhất quán. Trên 196 lưới thức ăn, vĩ độ không ảnh hưởng tới quan hệ giữa số loài và các chỉ số liên kết ở lưới cửa sông, biển và trên cạn; chỉ có ảnh hưởng ở nước ngọt (Cirtwill et al., 2015). Tổng quan của Baiser và cộng sự (2019) thấy bằng chứng yếu cho cả hai chiều về độ dài chuỗi theo vĩ độ, còn độ rộng thức ăn (generality) và mật độ liên kết lại tăng ở vĩ độ cao.

| Nghĩa của "phức tạp" | Bằng chứng | Kết luận |
| --- | --- | --- |
| Số loài | Gần 600 gradient (Hillebrand, 2004) | Ủng hộ mạnh |
| Cường độ tương tác | Schemske et al. (2009); Roslin et al. (2017) | Ủng hộ phần lớn |
| Chỉ số cấu trúc chuẩn hoá theo số loài | Cirtwill et al. (2015); Baiser et al. (2019) | Không nhất quán |

*Bảng 3. Khẳng định "lưới thức ăn phức tạp hơn ở vĩ độ thấp" theo ba nghĩa.*

Phát biểu đầy đủ hơn: quần xã ở vĩ độ thấp thường có nhiều loài và nhiều tương tác hơn nên lưới thức ăn *lớn* hơn, nhưng các chỉ số cấu trúc chuẩn hoá theo số loài không tăng nhất quán về phía xích đạo. Với câu "phức tạp dần từ khơi ra bờ", nguồn hiện có nói về độ đa dạng ven bờ cao hơn vùng khơi (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.), chưa có tổng hợp so sánh trực tiếp cấu trúc lưới giữa hai vùng.

## 5. Diễn thế sinh thái

### 5.1. Định nghĩa, nguyên sinh và thứ sinh

Diễn thế sinh thái (ecological succession) là quá trình biến đổi tuần tự của quần xã qua các giai đoạn, tương ứng với sự biến đổi của môi trường (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Diễn thế nguyên sinh bắt đầu từ môi trường chưa có sinh vật, như đá trọc sau phun trào núi lửa: địa y, rêu, cỏ, cây bụi rồi cây gỗ lần lượt thay nhau. Diễn thế thứ sinh bắt đầu ở nơi quần xã cũ đã bị huỷ diệt, như rừng sau cháy hay nương rẫy bỏ hoang, nên đã có đất và nguồn hạt. Tài liệu chuyên THPT cho rằng diễn thế thứ sinh chủ yếu dẫn tới quần xã ổn định nhưng kém đa dạng, gọi là "không đỉnh cực" (disclimax); nên đọc đây là một quan điểm, chưa phải quy luật.

![Diễn thế nguyên sinh và thứ sinh](/vault-assets/hinh-dien-the-nguyen-sinh-va-thu-sinh-9030919b.svg)

*Hình minh hoạ diễn thế nguyên sinh và thứ sinh.*

### 5.2. Đỉnh cực: trạng thái có thật hay mô hình?

Khái niệm đỉnh cực (climax) gắn với Clements (1916), người so sánh diễn thế với sự phát triển của một cơ thể, đi tới một quần xã cuối do khí hậu vùng quyết định. Hình ảnh quần xã như "siêu cơ thể" chủ yếu do các nhà sinh thái học sau ông phát triển. Gleason (1926) phản bác bằng quan niệm cá thể luận: mỗi loài phân bố theo nhu cầu riêng, quần xã là sự trùng hợp của nhiều phân bố. Whittaker (1953) đề xuất nhìn đỉnh cực như một quần thể và một kiểu mẫu (pattern) thay đổi liên tục theo gradient môi trường. Cách hiểu hữu ích nhất hiện nay là coi đỉnh cực như một khái niệm mô hình để dự đoán xu hướng, không phải một trạng thái cuối cố định.

### 5.3. Ba cơ chế thay thế loài

Connell và Slatyer (1977) đề xuất ba mô hình cho câu hỏi loài nào thay loài nào và vì sao.

| Mô hình | Cơ chế | Mức bằng chứng năm 1977 |
| --- | --- | --- |
| Facilitation (tạo thuận lợi) | Loài trước "chuẩn bị nền" cho loài sau; loài sau chỉ vào được khi nền đã thay đổi | Chủ yếu ở một số diễn thế nguyên sinh và diễn thế dị dưỡng |
| Tolerance (chống chịu) | Loài sau chịu được mức tài nguyên thấp hơn, mọc được khi loài trước còn | Ít bằng chứng |
| Inhibition (ức chế) | Loài đến trước chiếm chỗ, ngăn loài sau cho đến khi chết hoặc bị tổn thương | Nhiều bằng chứng nhất |

*Bảng 4. Ba mô hình diễn thế của Connell và Slatyer (1977).*

Inhibition gần với ý "cạnh tranh là động lực của diễn thế". Facilitation thì là quan hệ hỗ trợ: loài tiên phong cải thiện đất, che bóng, giữ ẩm cho loài đến sau. Bruno, Stachowicz và Bertness (2003) lập luận rằng facilitation cần được đưa vào lý thuyết sinh thái chính thống. Động lực bên trong của diễn thế vì vậy gồm cả cạnh tranh lẫn hỗ trợ giữa các loài. Odum (1969) cũng coi diễn thế là tổ hợp nhiều quá trình, có quá trình triệt tiêu nhau, và rất ít giả thuyết về nó đã được thử bằng thí nghiệm. Tổng kết gần đây bổ sung các yếu tố ngẫu nhiên lịch sử, cường độ nhiễu động, giới hạn phát tán, đặc điểm chức năng của loài và quần xã dưới mặt đất (Chang & Turner, 2019).

### 5.4. Ứng dụng: phục hồi tự nhiên có trợ giúp

Phục hồi tự nhiên có trợ giúp (assisted natural regeneration, ANR) là cách đẩy nhanh, không thay thế, diễn thế tự nhiên bằng cách gỡ các rào cản như đất thoái hoá, cạnh tranh với cỏ dại và nhiễu động lặp lại như cháy, chăn thả, chặt gỗ (Shono et al., 2007). Cỏ dại lấn át cây gỗ con là inhibition; cây tiên phong che bóng cho cây gỗ chịu bóng là facilitation. Chi tiết về rào cản và cách lồng ANR vào bảo tồn có trong [rào cản tái sinh tự nhiên](/blog/biophysical-barriers-and-enabling-factors-for-assisted-natural-regeneration/) và [ANR trong phục hồi hệ sinh thái](/blog/integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/).

## 6. Thử áp dụng: danh lục loài VQG Cát Bà nói được gì

Vườn quốc gia Cát Bà (Hải Phòng) có danh lục 357 loài động vật có xương sống ở cạn thuộc 4 lớp và 1595 loài thực vật bậc cao có mạch thuộc 5 ngành. Danh lục được tổng hợp trong một báo cáo thực tập thiên nhiên năm 2023 (Nhóm 4 – K66 Sinh học, 2023); đây là dữ liệu thứ cấp, không phải số đếm thực địa.

![Thành phần loài VQG Cát Bà theo lớp (động vật) và ngành (thực vật)](/vault-assets/bv-20-quan-xa-sinh-vat-2-7f40fa79.webp)

*Hình 2. Thành phần loài VQG Cát Bà theo lớp (động vật) và ngành (thực vật). Dữ liệu thứ cấp, tổng hợp năm 2023.*

Từ danh lục, có thể mô tả thành phần loài: chim chiếm 209/357 loài động vật, ngành Mộc lan chiếm 1501/1595 loài thực vật; 16 trong 63 loài thú (25,4 %) thuộc diện bị đe doạ. Nhưng danh lục chỉ ghi có hay không có loài.

| Câu hỏi về quần xã | Danh lục trả lời được? | Lý do |
| --- | --- | --- |
| Độ giàu loài, cơ cấu theo nhóm | Có | Có số loài theo lớp, ngành |
| Loài ưu thế | Không | Thiếu số cá thể hoặc sinh khối |
| Chỉ số Margalef, Shannon, độ đều | Không | Thiếu số cá thể theo ô |
| Lưới thức ăn thực nghiệm | Không | Không có quan sát ăn – bị ăn |
| Diễn thế | Không | Không có chuỗi thời gian |

*Bảng 5. Danh lục loài cho phép nói gì về cấu trúc quần xã.*

Đo đạc tại rừng ngập mặn Phù Long ngày 01/07/2023 có pH 5,8, cho thấy nền hơi chua (xem [ô tiêu chuẩn ở Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)). Lần khảo sát sau nên ghi số cá thể theo loài trong từng ô, đo đường kính thân, ghi quan sát ăn – bị ăn (cua ăn lá, chim ăn cua) và đơn vị của mọi số đo.

## 7. Kết luận

Các khái niệm phổ thông về quần xã là khung học tốt. Khi gặp một câu như "loài này là loài chủ chốt" hay "lưới thức ăn ở đây phức tạp hơn", hãy hỏi hai câu: đo bằng chỉ số nào, và thí nghiệm nào cho thấy. Với vai trò loài, chỉ số là tác động so với độ phong phú. Với lưới thức ăn, đó là S, L/S hay C. Với diễn thế, đó là cơ chế thay thế loài nào đang chạy, còn đỉnh cực chỉ là mô hình. Bài tiếp theo trong chuỗi, về dòng năng lượng và chu trình vật chất, là [Hệ sinh thái và sinh quyển](/blog/he-sinh-thai-va-sinh-quyen/).

## Câu hỏi thường gặp

**Loài chủ chốt có phải luôn là động vật ăn thịt không?** Không. Ví dụ gốc là kẻ săn mồi, nhưng định nghĩa hiện đại dựa trên tác động lớn bất thường so với độ phong phú, không dựa trên vị trí trong chuỗi (Power et al., 1996).

**Loài ưu thế khác loài chủ chốt thế nào?** Loài ưu thế nhận ra bằng đếm và cân. Loài chủ chốt nhận ra bằng tác động so với độ phong phú, thường phải loại nó đi mới thấy (Paine, 1966; Power et al., 1996).

**Khống chế sinh học khác kiểm soát sinh học ra sao?** Khống chế sinh học là hiện tượng tự nhiên trong quần xã. Kiểm soát sinh học là biện pháp con người dùng thiên địch hạn chế sinh vật gây hại (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

**Diễn thế thứ sinh có luôn quay về quần xã cũ không?** Không chắc. Kết quả phụ thuộc mức nhiễu động, nguồn hạt và các rào cản như cỏ dại, cháy (Chang & Turner, 2019; Shono et al., 2007).

## Tài liệu tham khảo

Baiser, B., Gravel, D., Cirtwill, A. R., Dunne, J. A., Fahimipour, A. K., Gilarranz, L. J., Grochow, J. A., Li, D., Martinez, N. D., McGrew, A., Poisot, T., Romanuk, T. N., Stouffer, D. B., Trotta, L. B., Valdovinos, F. S., Williams, R. J., Wood, S. A., & Yeakel, J. D. (2019). Ecogeographical rules and the macroecology of food webs. *Global Ecology and Biogeography, 28*(9), 1204–1218. https://doi.org/10.1111/geb.12925

Boucher, D. H., James, S., & Keeler, K. H. (1982). The ecology of mutualism. *Annual Review of Ecology and Systematics, 13*, 315–347. https://doi.org/10.1146/annurev.es.13.110182.001531

Bruno, J. F., Stachowicz, J. J., & Bertness, M. D. (2003). Inclusion of facilitation into ecological theory. *Trends in Ecology & Evolution, 18*(3), 119–125. https://doi.org/10.1016/S0169-5347(02)00045-9

Callaway, R. M., & Aschehoug, E. T. (2000). Invasive plants versus their new and old neighbors: A mechanism for exotic invasion. *Science, 290*(5491), 521–523. https://doi.org/10.1126/science.290.5491.521

Chang, C. C., & Turner, B. L. (2019). Ecological succession in a changing world. *Journal of Ecology, 107*(2), 503–509. https://doi.org/10.1111/1365-2745.13132

Cirtwill, A. R., Stouffer, D. B., & Romanuk, T. N. (2015). Latitudinal gradients in biotic niche breadth vary across ecosystem types. *Proceedings of the Royal Society B: Biological Sciences, 282*(1819), 20151589. https://doi.org/10.1098/rspb.2015.1589

Clements, F. E. (1916). *Plant succession: An analysis of the development of vegetation* (Publication No. 242). Carnegie Institution of Washington. https://doi.org/10.5962/bhl.title.56234

Connell, J. H., & Slatyer, R. O. (1977). Mechanisms of succession in natural communities and their role in community stability and organization. *The American Naturalist, 111*(982), 1119–1144. https://doi.org/10.1086/283241

Dunne, J. A., Williams, R. J., & Martinez, N. D. (2002). Food-web structure and network theory: The role of connectance and size. *Proceedings of the National Academy of Sciences, 99*(20), 12917–12922. https://doi.org/10.1073/pnas.192407699

Estes, J. A., & Palmisano, J. F. (1974). Sea otters: Their role in structuring nearshore communities. *Science, 185*(4156), 1058–1060. https://doi.org/10.1126/science.185.4156.1058

Gleason, H. A. (1926). The individualistic concept of the plant association. *Bulletin of the Torrey Botanical Club, 53*(1), 7–26. https://doi.org/10.2307/2479933

Hairston, N. G., Smith, F. E., & Slobodkin, L. B. (1960). Community structure, population control, and competition. *The American Naturalist, 94*(879), 421–425. https://doi.org/10.1086/282146

Hillebrand, H. (2004). On the generality of the latitudinal diversity gradient. *The American Naturalist, 163*(2), 192–211. https://doi.org/10.1086/381004

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

Magurran, A. E. (2004). *Measuring biological diversity*. Blackwell Publishing. https://openlibrary.org/isbn/9780632056330

Mai Sỹ Tuấn (Chủ biên), & Cù Huy Quảng. (n.d.). *Tài liệu chuyên Sinh học Trung học phổ thông: Sinh thái học* (tái bản lần thứ năm). Nhà xuất bản Giáo dục Việt Nam.

May, R. M. (1972). Will a large complex system be stable? *Nature, 238*(5364), 413–414. https://doi.org/10.1038/238413a0

McCann, K. S. (2000). The diversity–stability debate. *Nature, 405*(6783), 228–233. https://doi.org/10.1038/35012234

Nhóm 4 – K66 Sinh học, Trường Đại học Khoa học Tự nhiên, ĐHQG Hà Nội. (2023). *Báo cáo thực tập thiên nhiên: Vườn Quốc gia Cát Bà* [Báo cáo thực tập, không xuất bản].

Odum, E. P. (1969). The strategy of ecosystem development. *Science, 164*(3877), 262–270. https://doi.org/10.1126/science.164.3877.262

Paine, R. T. (1966). Food web complexity and species diversity. *The American Naturalist, 100*(910), 65–75. https://doi.org/10.1086/282400

Paine, R. T. (1969). A note on trophic complexity and community stability. *The American Naturalist, 103*(929), 91–93. https://doi.org/10.1086/282586

Power, M. E., Tilman, D., Estes, J. A., Menge, B. A., Bond, W. J., Mills, L. S., Daily, G., Castilla, J. C., Lubchenco, J., & Paine, R. T. (1996). Challenges in the quest for keystones. *BioScience, 46*(8), 609–620. https://doi.org/10.2307/1312990

Roslin, T., Hardwick, B., Novotny, V., Petry, W. K., Andrew, N. R., Asmus, A., Barrio, I. C., Basset, Y., Boesing, A. L., Bonebrake, T. C., Cameron, E. K., Dáttilo, W., Donoso, D. A., Drozd, P., Gray, C. L., Hik, D. S., Hill, S. J., Hopkins, T., Huang, S., … Slade, E. M. (2017). Higher predation risk for insect prey at low latitudes and elevations. *Science, 356*(6339), 742–744. https://doi.org/10.1126/science.aaj1631

Schemske, D. W., Mittelbach, G. G., Cornell, H. V., Sobel, J. M., & Roy, K. (2009). Is there a latitudinal gradient in the importance of biotic interactions? *Annual Review of Ecology, Evolution, and Systematics, 40*, 245–269. https://doi.org/10.1146/annurev.ecolsys.39.110707.173430

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Tilman, D., & Downing, J. A. (1994). Biodiversity and stability in grasslands. *Nature, 367*(6461), 363–365. https://doi.org/10.1038/367363a0

Weeks, P. (2000). Red-billed oxpeckers: Vampires or tickbirds? *Behavioral Ecology, 11*(2), 154–160. https://doi.org/10.1093/beheco/11.2.154

Whittaker, R. H. (1953). A consideration of climax theory: The climax as a population and pattern. *Ecological Monographs, 23*(1), 41–78. https://doi.org/10.2307/1943519
