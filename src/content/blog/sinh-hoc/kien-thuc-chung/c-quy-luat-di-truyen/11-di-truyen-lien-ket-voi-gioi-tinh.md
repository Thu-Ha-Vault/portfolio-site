---
title: 'Di truyền liên kết với giới tính: ruồi mắt trắng, XY và ZW, gen trên Y'
type: article
tags:
  - article
  - biology
  - genetics
  - sex-linkage
  - sex-determination
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 11 - Di truyền liên kết với
  giới tính.md
url: /blog/di-truyen-lien-ket-voi-gioi-tinh/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 11
translationUrl: /en/blog/di-truyen-lien-ket-voi-gioi-tinh/
translationTitle: 'Sex-linked inheritance: white-eyed flies, XY and ZW, and real Y-linked genes'
description: >-
  Di truyền liên kết với giới tính: thí nghiệm Morgan, các hệ XY, ZW, X0 và
  nhiệt độ, gen trên Y thật sự, ứng dụng ở gà, tằm và công thức kiểu gen có
  code.
isIndex: false
---
Di truyền liên kết với giới tính (sex linkage) là hiện tượng một tính trạng di truyền khác nhau ở hai giới vì gen quy định nó nằm trên nhiễm sắc thể (NST) giới tính: X và Y ở người và ruồi giấm, Z và W ở chim và bướm. Dấu hiệu dễ nhận ra nhất là phép lai thuận và lai nghịch cho kết quả khác nhau: khi Thomas Hunt Morgan lai ruồi cái mắt đỏ với ruồi đực mắt trắng năm 1910, đời F2 có 2.459 con cái mắt đỏ, 1.011 con đực mắt đỏ, 782 con đực mắt trắng và không có con cái mắt trắng nào (Morgan, 1910). Ở người, gen lặn trên X truyền theo kiểu "chéo" từ ông ngoại qua mẹ sang cháu trai, còn gen ở vùng đặc trưng của Y truyền thẳng từ bố sang con trai; riêng ví dụ "túm lông ở tai" từng được coi là gen trên Y đã bị bằng chứng phân tử bác bỏ năm 2004 (Lee et al., 2004). Bài này dành cho học sinh chuyên sinh, người ôn thi THPT, giáo viên và sinh viên năm đầu: bảng các hệ xác định giới tính có nguồn, ứng dụng phân biệt giới tính gà con và tằm, và chứng minh kèm code cho các công thức đếm kiểu gen.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Lai thuận nghịch cho kết quả khác nhau và tính trạng phân bố lệch theo giới → nghĩ tới gen trên NST giới tính.
- Gen trên X: di truyền chéo, biểu hiện nhiều ở giới chỉ có một X. Gen trên vùng đặc trưng của Y: di truyền thẳng, chỉ ở giới XY.
- "Đực XY, cái XX" chỉ là một trong nhiều cách: còn XX/X0, ZW/ZZ, Z0/ZZ, đơn bội–lưỡng bội và xác định giới tính theo nhiệt độ.
- Ví dụ thay cho "túm lông ở tai": gen SRY và các gen trên vùng đặc trưng nam của Y.
- Số kiểu gen với k alen: k(k+3)/2 nếu gen chỉ trên X, k + 1 nếu chỉ trên Y, k(3k+1)/2 nếu ở vùng tương đồng X–Y.

</div>

## 1. NST giới tính, vùng tương đồng và vùng không tương đồng

NST giới tính là những NST chứa gen quy định giới tính. Chúng mang cả nhiều gen khác: trên X có rất nhiều gen quy định tính trạng thường, như gen đông máu hay gen nhận biết màu (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). Vì vậy, "liên kết với giới tính" không có nghĩa tính trạng đó là tính trạng giới tính; nó chỉ có nghĩa gen nằm trên cùng NST với gen quyết định giới tính và theo NST ấy đi vào giao tử.

Ở loài có NST giới tính, bộ lưỡng bội 2n gồm (n − 1) cặp NST thường (autosome) và một cặp NST giới tính. Người có 2n = 46, tức 22 cặp NST thường cộng một cặp XX ở nữ hoặc XY ở nam. Hai NST X ở nữ giống nhau về hình dạng và trình tự gen, còn X và Y ở nam khác nhau rõ rệt về kích thước và nội dung.

SGK chia cặp XY thành vùng tương đồng, nơi gen tồn tại thành cặp alen trên cả X và Y, và vùng không tương đồng, nơi gen chỉ có trên X hoặc chỉ có trên Y (Bộ GD&ĐT, n.d.). Tài liệu di truyền học hiện đại gọi tên hai vùng tương đồng ở hai đầu NST là vùng giả NST thường (pseudoautosomal region, PAR), gồm PAR1 và PAR2. Ở đây X và Y bắt cặp và trao đổi chéo khi giảm phân, nên gen trong PAR không di truyền liên kết giới tính hoàn toàn mà có thể "chuyển" giữa X và Y (Mangs & Morris, 2007; Indira Gandhi National Open University [IGNOU], n.d.). Phần còn lại của Y là vùng đặc trưng nam (male-specific region of the Y, MSY), chiếm khoảng 95% chiều dài Y; Skaletsky và cộng sự (2003) xác định MSY chứa 78 gen mã hoá protein, mã hoá tổng cộng 27 loại protein khác nhau.

![Sơ đồ các vùng trên NST X và Y ở người, không theo tỉ lệ](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-1-7bc5cb4f.webp)
*Hình 1. Sơ đồ các vùng trên NST X và Y ở người, không theo tỉ lệ. PAR1 và PAR2 là vùng tương đồng; vùng đặc trưng X và MSY là vùng không tương đồng. Vẽ theo mô tả của Skaletsky et al. (2003) và Mangs và Morris (2007).*

Không phải loài nào cũng có NST giới tính. Ong và kiến xác định giới tính theo số bộ NST; cá sấu và phần lớn rùa xác định giới tính theo nhiệt độ ấp trứng (IGNOU, n.d.). Ở thực vật có hoa, đa số loài có hoa lưỡng tính hoặc cây mang cả hoa đực lẫn hoa cái; chỉ khoảng 15.600 loài, tức 5–6% số loài thực vật có hoa, là đơn tính khác gốc (dioecious), có cây đực và cây cái riêng (Renner, 2014). Vì thế, cặp NST giới tính là đặc điểm chung của thú và chim nhưng không phải của mọi sinh vật.

## 2. Thí nghiệm của Morgan với ruồi mắt trắng (1910)

### Bối cảnh

Năm 1910, trong một dòng ruồi giấm (*Drosophila*) nuôi qua nhiều thế hệ ở phòng thí nghiệm của Morgan tại Đại học Columbia, New York, xuất hiện một con đực mắt trắng giữa những con mắt đỏ kiểu dại. Morgan cho con đực này giao phối với ruồi cái mắt đỏ và công bố kết quả trên *Science* với tiêu đề "Sex limited inheritance in *Drosophila*" (Morgan, 1910). Thuật ngữ "sex limited" khi đó được dùng theo nghĩa rộng; ngày nay hiện tượng ông mô tả được gọi là di truyền liên kết với X.

### Phép lai thuận và phép lai nghịch

Trong phép lai thứ nhất, con đực mắt trắng giao phối với các ruồi cái mắt đỏ cùng dòng, tức các chị em của nó. F1 có 1.237 con mắt đỏ, kèm ba con đực mắt trắng. Cho F1 giao phối với nhau, F2 có 2.459 con cái mắt đỏ, 1.011 con đực mắt đỏ và 782 con đực mắt trắng (Morgan, 1910). Tỉ lệ đỏ : trắng gần kiểu 3 : 1 của Mendel. Nhưng mọi con mắt trắng đều là con đực.

Mắt trắng không gắn chặt với giới đực. Morgan lai chính con đực mắt trắng ban đầu với một số con gái F1 của nó và thu được 129 cái mắt đỏ, 132 đực mắt đỏ, 88 cái mắt trắng và 86 đực mắt trắng (Morgan, 1910). Đây là phép lai ♂ trắng × ♀ F1, không phải phép lai nghịch bên dưới, nhưng nó cho thấy con cái hoàn toàn có thể mắt trắng.

Phép lai nghịch đảo vai trò hai giới: ruồi cái mắt trắng giao phối với ruồi đực mắt đỏ. Lần này mọi con cái F1 đều mắt đỏ, mọi con đực F1 đều mắt trắng. Cho F1 giao phối, F2 có bốn lớp với tỉ lệ 1 : 1 : 1 : 1: cái mắt đỏ, cái mắt trắng, đực mắt đỏ, đực mắt trắng (Bộ GD&ĐT, n.d.).

| | Lai thuận: ♀ đỏ × ♂ trắng | Lai nghịch: ♀ trắng × ♂ đỏ |
|---|---|---|
| Kiểu gen P | $X^WX^W \times X^wY$ | $X^wX^w \times X^WY$ |
| F1 | 100% mắt đỏ ($X^WX^w$, $X^WY$) | ♀ 100% đỏ ($X^WX^w$); ♂ 100% trắng ($X^wY$) |
| F2 | ♀: 100% đỏ; ♂: 1/2 đỏ, 1/2 trắng | ♀: 1/2 đỏ, 1/2 trắng; ♂: 1/2 đỏ, 1/2 trắng |
| Tỉ lệ chung F2 | 3 đỏ : 1 trắng (trắng chỉ ở ♂) | 1 : 1 : 1 : 1 |

Bảng dùng ký hiệu $X^W$ cho alen mắt đỏ trội và $X^w$ cho alen mắt trắng lặn; Y không mang gen này. Muốn tự kiểm tra F2 của phép lai nghịch, bạn chỉ cần một bảng Punnett 2 × 2: con cái F1 $X^WX^w$ cho hai loại trứng $X^W$ và $X^w$; con đực F1 $X^wY$ cho hai loại tinh trùng $X^w$ và Y. Bốn ô của bảng là $X^WX^w$ (cái đỏ), $X^wX^w$ (cái trắng), $X^WY$ (đực đỏ), $X^wY$ (đực trắng), đúng tỉ lệ 1 : 1 : 1 : 1.

<div class="callout callout-tip">
<p class="callout-title">Ghi tỉ lệ theo từng giới</p>

F1 của phép lai nghịch là toàn bộ con cái mắt đỏ, toàn bộ con đực mắt trắng. Với tính trạng liên kết giới tính, luôn tách tỉ lệ theo giới: thông tin về vị trí của gen nằm chính ở chỗ hai giới khác nhau.

</div>

### Vì sao kết quả buộc phải đặt gen lên X

Lai thuận nghịch là công cụ phân biệt giả thuyết. Với gen trên NST thường, như các tính trạng ở đậu Hà Lan của Mendel, đổi vai trò bố mẹ không làm thay đổi kết quả (xem [Quy luật Mendel](/blog/quy-luat-mendel/)). Với gen ngoài nhân, đời con giống mẹ bất kể bố là ai (xem [Di truyền ngoài nhân](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)). Kết quả của Morgan không khớp với cả hai: đời con khác nhau theo chiều lai, nhưng không đơn thuần theo mẹ, vì ở lai nghịch con cái F1 lại mắt đỏ như bố.

Giả thuyết duy nhất giải thích được mọi lớp là gen màu mắt nằm trên X, Y không mang alen tương ứng. Con đực chỉ có một X, nên chỉ có một alen của gen này: trạng thái đó gọi là bán hợp tử (hemizygous). Alen lặn trên X của con đực luôn biểu hiện, vì không có alen trội nào che. Con cái cần hai alen lặn mới mắt trắng.

### Số liệu thật lệch khỏi kỳ vọng ở đâu

Theo giả thuyết gen trên X, F2 của phép lai thuận phải có tỉ lệ 2 cái đỏ : 1 đực đỏ : 1 đực trắng : 0 cái trắng. Đoạn mã sau so sánh số liệu của Morgan với kỳ vọng này bằng kiểm định χ²:

```python
import pandas as pd

# F2 của phép lai ♀ mắt đỏ × ♂ mắt trắng (Morgan, 1910)
quan_sat = pd.Series({"♀ mắt đỏ": 2459, "♂ mắt đỏ": 1011, "♂ mắt trắng": 782, "♀ mắt trắng": 0})
n = quan_sat.sum()

# Giả thuyết gen trên X: F2 = 1/2 ♀ đỏ : 1/4 ♂ đỏ : 1/4 ♂ trắng : 0 ♀ trắng
ty_le = pd.Series({"♀ mắt đỏ": 0.5, "♂ mắt đỏ": 0.25, "♂ mắt trắng": 0.25, "♀ mắt trắng": 0.0})
ky_vong = ty_le * n

# χ² chỉ tính trên các lớp có kỳ vọng > 0
co_ky_vong = ky_vong > 0
chi2 = (((quan_sat - ky_vong) ** 2) / ky_vong)[co_ky_vong].sum()
print(pd.DataFrame({"quan sát": quan_sat, "kỳ vọng": ky_vong.round(1)}))
print("n =", n, "| χ² =", round(chi2, 1), "| bậc tự do = 2")
# Tỉ lệ đỏ : trắng chung, bỏ qua giới
print("đỏ : trắng =", round((2459 + 1011) / 782, 2), ": 1")
```

Kết quả: n = 4.252, χ² = 129,0 với 2 bậc tự do, và tỉ lệ đỏ : trắng là 4,44 : 1 chứ không phải 3 : 1. Về mặt số lượng, dữ liệu lệch rõ khỏi kỳ vọng, chủ yếu vì thiếu ruồi đực mắt trắng (782 so với 1.063 kỳ vọng). Về chất lượng, dự đoán quan trọng nhất của giả thuyết vẫn đúng: không có con cái mắt trắng nào trong 4.252 con. Thiếu hụt lớp mang đột biến thường được giải thích bằng sức sống thấp hơn của ruồi đột biến; đây là cách giải thích có thể, không phải điều đã được chứng minh trong bài báo năm 1910.

![Số ruồi F2 quan sát được (Morgan, 1910) so với kỳ vọng 2 : 1 : 1 : 0 của giả thuyết gen trên X](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-2-ecd031e5.webp)
*Hình 2. Số ruồi F2 quan sát được (Morgan, 1910) so với kỳ vọng 2 : 1 : 1 : 0 của giả thuyết gen trên X.*

### Di truyền chéo ở người

Vì con trai nhận X từ mẹ và Y từ bố, còn con gái nhận một X từ bố và một X từ mẹ, alen lặn trên X đi theo đường "chéo": bố truyền cho con gái, mẹ truyền cho con trai. Trong phả hệ, một bệnh lặn liên kết X như máu khó đông thường xuất hiện ở ông ngoại, "ẩn" ở người mẹ dị hợp có kiểu hình bình thường, rồi biểu hiện lại ở cháu trai (IGNOU, n.d.). Bố bị bệnh không truyền bệnh cho con trai. Phần phả hệ và bệnh di truyền ở người được bàn kỹ trong [Di truyền học người](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

Cùng logic này trả lời câu hỏi "vì sao con trai dễ mắc một số bệnh hơn con gái". Một người nam chỉ cần nhận một alen lặn trên X là biểu hiện bệnh; một người nữ phải nhận hai alen lặn, một từ bố và một từ mẹ. Nếu tần số alen bệnh trong quần thể là q, tần số nam mắc bệnh xấp xỉ q còn tần số nữ mắc bệnh xấp xỉ $q^2$, nhỏ hơn rất nhiều khi q nhỏ.

Khi giải bài tập hay đọc phả hệ, có thể nhận diện vị trí gen theo các bước sau:

1. Tách tỉ lệ kiểu hình theo từng giới. Nếu hai giới có tỉ lệ như nhau ở mọi phép lai, nhiều khả năng gen nằm trên NST thường.
2. So sánh phép lai thuận và nghịch. Kết quả khác nhau và không đơn thuần theo mẹ thì nghĩ tới gen trên NST giới tính.
3. Tính trạng chỉ có ở giới XY và truyền từ bố sang mọi con trai: nghĩ tới gen trên vùng đặc trưng của Y.
4. Tính trạng lặn gặp chủ yếu ở giới XY, bố bệnh có con gái mang gen, cháu trai biểu hiện: nghĩ tới gen lặn trên X.
5. Với chim, bướm, tằm, đảo vai trò hai giới: con cái ZW mới là giới "chỉ có một bản".

### Bridges và các con "ngoại lệ"

Trong phép lai nghịch, đôi khi xuất hiện những con không theo quy luật: con cái mắt trắng và con đực mắt đỏ ở F1. Calvin Bridges, học trò của Morgan, giải thích các con ngoại lệ này bằng sự không phân li (non-disjunction) của hai NST X ở con cái khi giảm phân. Trứng mang cả hai X ($X^wX^w$) thụ tinh với tinh trùng Y cho con cái XXY mắt trắng; trứng không mang X thụ tinh với tinh trùng $X^W$ cho con đực X0 mắt đỏ. Bridges dự đoán bộ NST bất thường đó và kiểm tra dưới kính hiển vi; khớp giữa dự đoán di truyền và quan sát tế bào học khiến công trình năm 1916 có tên "Non-disjunction as proof of the chromosome theory of heredity" (Bridges, 1916).

```mermaid
flowchart TB
    A["Lai ♀ mắt trắng × ♂ mắt đỏ"] --> B["Hiếm gặp: ♀ trắng, ♂ đỏ ở F1"]
    B --> C["Giả thuyết: hai X của mẹ không phân li"]
    C --> D["Dự đoán: ♀ là XXY, ♂ là X0"]
    D --> E["Soi NST dưới kính hiển vi"]
    E --> F["Khớp dự đoán: gen màu mắt nằm trên X"]
```

Kết quả này còn cho thấy ở ruồi giấm, Y không quyết định giới đực: con X0 vẫn là đực, con XXY vẫn là cái. Giới tính ruồi giấm do tỉ lệ số X trên số bộ NST thường (X : A) quyết định (IGNOU, n.d.). Người thì khác: người XXY là nam và người X0 là nữ, vì Y mang gen khởi động phát triển tinh hoàn. Những thể lệch bội này được bàn trong [Đột biến NST](/blog/dot-bien-nhiem-sac-the/).

## 3. Có bao nhiêu cách để thành đực hay cái?

Ruồi giấm và người cùng có cặp XX/XY nhưng xác định giới tính theo hai cơ chế khác nhau. Hai loài này mới chỉ là hai trong rất nhiều cách. Sách phổ thông thường tóm tắt cơ chế xác định giới tính bằng hai dòng: "đực XY, cái XX" và "cái XY, đực XX". Cách tóm tắt này dễ nhớ nhưng che mất phần lớn sự đa dạng. Cơ sở dữ liệu Tree of Sex, công bố năm 2014, tổng hợp kiểu xác định giới tính của hàng nghìn loài, trong đó có 173 loài ếch nhái, 593 loài bò sát (không kể chim) và 195 loài chim (Tree of Sex Consortium, 2014). Bảng dưới đây gom các hệ chính.

| Hệ | Giới dị giao tử | Nhóm sinh vật, ví dụ | Nguồn |
|---|---|---|---|
| XX/XY | đực (XY) | thú, kể cả người; ruồi giấm; nhiều loài ếch nhái; một số thằn lằn; một số loài cá | IGNOU (n.d.); Hillis và Green (1990) |
| XX/X0 | đực (một X) | châu chấu | IGNOU (n.d.); Bộ GD&ĐT (n.d.) |
| ZW/ZZ | cái (ZW) | chim; phần lớn bướm và ngài, kể cả tằm; rắn; một số thằn lằn; một số ếch nhái; một số loài dâu dại | Sahara et al. (2012); Tennessen et al. (2018) |
| Z0/ZZ | cái (một Z) | một số nhóm bướm, ngài | Sahara et al. (2012) |
| Đơn bội–lưỡng bội | không có NST giới tính | ong, kiến: con đực đơn bội, con cái lưỡng bội | IGNOU (n.d.) |
| Theo nhiệt độ (TSD) | không có NST giới tính | toàn bộ cá sấu, phần lớn rùa, một số thằn lằn | IGNOU (n.d.); Bull (1980) |

### ZW không phải "XY đảo ngược"

Ở chim, bướm và tằm, con cái là giới dị giao tử, nhưng gọi hệ này là "♀XY, ♂XX" dễ gây hiểu lầm. NST Z và W của chim không tương đồng với X và Y của thú; chúng tiến hoá từ những cặp NST thường khác nhau. Ký hiệu ZW/ZZ nói rõ điều đó.

Ở bướm và ngài (bộ Lepidoptera), phần lớn loài có hệ WZ/ZZ, nhưng một số nhóm có con cái chỉ mang một Z (Z0/ZZ) (Sahara et al., 2012). Tằm dâu *Bombyx mori* thuộc nhóm ZW: giới tính do NST W quyết định (Sahara et al., 2012), và Kiuchi và cộng sự (2014) tìm ra tác nhân chính là một piRNA đặc hiệu giới cái, tên Fem, được tạo ra từ W. Tằm vì vậy thuộc nhóm ZW chứ không thuộc nhóm Z0/ZZ: con cái có W, và chính W quyết định giới cái.

### Ếch nhái: cả XY lẫn ZW trong cùng một lớp

Không thể xếp cả lớp ếch nhái vào một kiểu. Hillis và Green (1990) dựng lại lịch sử tiến hoá của giới dị giao tử ở ếch nhái và kết luận trạng thái tổ tiên nhiều khả năng là cái dị giao tử (ZW), còn hệ XY đã xuất hiện độc lập ít nhất bảy lần. Ví dụ rõ nhất là ếch *Rana rugosa* ở Nhật Bản: trong cùng một loài có quần thể theo hệ XY và quần thể theo hệ ZW (Nakamura, 2009).

### Bò sát: nhóm đa dạng nhất

Bò sát có cả ba kiểu: rắn theo hệ ZW; thằn lằn có loài XY, có loài ZW, có loài TSD; toàn bộ cá sấu và phần lớn rùa xác định giới tính theo nhiệt độ ấp trứng (IGNOU, n.d.; Bull, 1980). Ở loài TSD, phôi không có NST giới tính khác nhau; nhiệt độ trong một giai đoạn nhạy cảm của quá trình ấp quyết định phôi phát triển thành con đực hay con cái.

Giáo trình phân biệt ba kiểu đáp ứng. Kiểu Ia: nhiệt độ thấp cho con đực, nhiệt độ cao cho con cái, gặp ở nhiều loài rùa. Kiểu Ib: ngược lại, lạnh cho cái, nóng cho đực. Kiểu II: con cái ở cả hai đầu nhiệt độ, con đực ở khoảng giữa (IGNOU, n.d.).

![Ba kiểu đáp ứng giới tính theo nhiệt độ, vẽ minh hoạ theo mô tả của IGNOU (n.d.)](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-3-de836374.webp)
*Hình 3. Ba kiểu đáp ứng giới tính theo nhiệt độ, vẽ minh hoạ theo mô tả của IGNOU (n.d.); đường cong là sơ đồ, không phải số đo của loài cụ thể.*

### Thực vật: trường hợp dâu dại

Trong số ít thực vật đơn tính khác gốc, chi dâu tây *Fragaria* là một ví dụ. Ở một số loài dâu dại bát bội Bắc Mỹ, giới tính theo kiểu cái dị giao tử (ZW), nhưng vùng xác định giới tính nằm trên ba NST khác nhau ở các taxon khác nhau, do một cụm gen bị chuyển đoạn lặp đi lặp lại (Tennessen et al., 2018). *Fragaria virginiana* là loài gần đơn tính khác gốc (subdioecious): quần thể có cây cái, cây đực và cây lưỡng tính, và NST giới tính của nó được mô tả là dạng NST giới tính sớm nhất, với cả kiểu cái dị giao tử lẫn lưỡng tính dị giao tử (Spigler et al., 2008). Ở dâu, vùng giới tính thậm chí không đứng yên trên một NST cố định.

### Vì sao có nhiều cách như vậy?

Bachtrog và cộng sự (2014) tổng hợp rằng cơ chế xác định giới tính chuyển đổi thường xuyên trong quá trình tiến hoá, kể cả giữa các loài họ hàng gần. NST giới tính tiến hoá từ một cặp NST thường: khi một gen trên cặp đó trở thành gen quyết định giới tính và vùng quanh nó ngừng trao đổi chéo, NST chỉ có ở một giới (Y hoặc W) dần mất gen và thoái hoá (IGNOU, n.d.). Y của người, với MSY chỉ còn 78 gen mã hoá protein (Skaletsky et al., 2003), là kết quả của quá trình đó.

## 4. Gen trên Y và di truyền thẳng: ví dụ nào còn đứng vững?

Lịch sử tiến hoá của Y ở mục trước giải thích vì sao gen liên kết Y hiếm: chỉ còn vài chục gen mã hoá protein, phần lớn liên quan đến giới đực. Vì thế, mỗi ví dụ "tính trạng thường do gen trên Y" cần bằng chứng chắc.

### Nguyên lý

Gen ở vùng không tương đồng của Y chỉ có ở giới XY. Bố truyền Y cho toàn bộ con trai và không truyền cho con gái nào, nên tính trạng do gen đó quy định xuất hiện ở mọi con trai của người bố mang gen, đời này qua đời khác, không bao giờ "nhảy" thế hệ và không bao giờ có ở nữ (IGNOU, n.d.; Bộ GD&ĐT, n.d.). Đây là di truyền thẳng (holandric inheritance), trái với kiểu di truyền chéo của gen trên X.

### Ví dụ "túm lông ở tai" đã bị bác bỏ

<div class="callout callout-warning">
<p class="callout-title">Ví dụ cần thay</p>

Túm lông ở tai (hairy pinnae, hairy ears) lâu nay được nêu trong sách giáo khoa là tính trạng do gen trên Y (Bộ GD&ĐT, n.d.). Bằng chứng phân tử năm 2004 cho thấy tính trạng này không liên kết Y (Lee et al., 2004).

</div>

Tính trạng này từng được coi là tính trạng di truyền liên kết Y duy nhất ở người (Lee et al., 2004). Ngay từ giữa thế kỷ 20, Curt Stern đã xem xét lại vấn đề liên kết Y hoàn toàn ở người (Stern, 1957), rồi cùng cộng sự công bố thêm dữ liệu riêng về túm lông ở tai (Stern et al., 1964).

Lee và cộng sự (2004) giải quyết câu hỏi bằng cách khác: thay vì đọc phả hệ, họ đọc chính NST Y. Mỗi NST Y thuộc về một nhánh (haplogroup) trên cây phả hệ của Y, xác định bằng các đột biến điểm hầu như không đảo ngược. Nếu túm lông ở tai do một đột biến trên Y, mọi người đàn ông có tính trạng phải mang Y thuộc cùng một nhánh. Kết quả ngược lại: những người đàn ông có tai nhiều lông ở miền Nam Ấn Độ mang Y thuộc nhiều nhánh khác nhau, và phân bố nhánh của họ không khác nhóm đối chứng cùng vùng không có tính trạng. Nhóm tác giả kết luận tính trạng không thể liên kết Y ở người Nam Ấn và nhiều khả năng cũng không liên kết Y ở bất kỳ quần thể nào.

### Ví dụ thay thế có bằng chứng

Ví dụ tốt nhất cho gen trên Y là SRY. Sinclair và cộng sự (1990) tìm thấy gen này trong vùng xác định giới tính của Y người; protein của nó có motif gắn DNA giống nhóm protein HMG, và họ đề xuất SRY là ứng viên cho gen xác định tinh hoàn (testis-determining factor, TDF). Giáo trình hiện nay mô tả SRY là gen khởi động biệt hoá tinh hoàn ở phôi (IGNOU, n.d.).

Ngoài SRY, MSY chứa nhiều gen cần cho tạo tinh trùng; đột biến hoặc mất đoạn ở những gen này ảnh hưởng đến khả năng sinh sản của nam (IGNOU, n.d.). Con số 78 gen mã hoá protein trên MSY đến từ công trình giải trình tự công bố năm 2003 (Skaletsky et al., 2003).

## 5. Ứng dụng: phân biệt giới tính sớm ở vật nuôi

Quy luật ở mục 2 và mục 3 có ứng dụng trực tiếp trong chăn nuôi. Khi biết chắc một gen nằm trên Z hay W, người chăn nuôi đoán được giới tính của con non từ kiểu hình, không cần soi tuyến sinh dục.

### Nguyên lý

Khi một tính trạng dễ nhìn thấy do gen trên NST giới tính quy định, người chăn nuôi có thể thiết kế phép lai sao cho tính trạng ấy khác nhau giữa con đực và con cái ngay từ lúc nở, thậm chí từ lúc còn là trứng (Bộ GD&ĐT, n.d.). Mục tiêu là phân loại sớm để nuôi riêng từng giới.

### Gà: mọc lông chậm và lông vằn

Gà theo hệ ZW: gà mái ZW, gà trống ZZ. Locus K trên Z quy định tốc độ mọc lông: alen K trội một phần so với alen k+ và làm lông cánh mọc chậm lúc nở. Vì locus nằm trên Z, nó được dùng để phân biệt giới tính gà con lúc nở (Elferink et al., 2008).

Sơ đồ lai suy ra trực tiếp từ quy luật di truyền liên kết Z: gà trống mọc lông nhanh ($Z^{k+}Z^{k+}$) × gà mái mọc lông chậm ($Z^KW$). Con trống nhận Z của bố và Z của mẹ, nên là $Z^KZ^{k+}$, mọc lông chậm. Con mái nhận Z của bố và W của mẹ, nên là $Z^{k+}W$, mọc lông nhanh. Đây là bản sao của phép lai nghịch của Morgan với vai trò hai giới đảo lại.

Elferink và cộng sự (2008) tìm ra bản chất phân tử của alen K: một đoạn lặp song song dài 176.324 bp, làm lặp một phần hai gen PRLR (thụ thể prolactin) và SPEF2. Từ điểm nối của đoạn lặp, họ phát triển xét nghiệm PCR định lượng phân biệt gà trống mọc lông chậm đồng hợp và dị hợp; xét nghiệm xếp đúng 85,3% số cá thể, 14,7% chưa xếp được và không xếp sai cá thể nào.

Tính trạng thứ hai là lông vằn liên kết giới tính (sex-linked barring), do locus CDKN2A/B trên Z kiểm soát (Hellström et al., 2010). Phép lai gà trống không vằn × gà mái vằn cho gà trống con vằn và gà mái con không vằn theo đúng logic trên.

### Tằm: dòng giới hạn theo giới

Ở tằm, người ta dùng các dòng giới hạn theo giới tính (sex-limited strain), trong đó trứng đực và trứng cái khác màu nhau, nên có thể phân biệt giới tính ngay ở giai đoạn phôi (Sakai et al., 2016). Có dòng phân biệt giới qua màu kén, giúp tách nhộng đực và nhộng cái khi sản xuất trứng giống; nhược điểm chính của các dòng này là sức sinh sản thấp (Kasa et al., 2023). Về nguyên tắc, một dấu hiệu chỉ xuất hiện ở giới ZW gợi ý gen tương ứng nằm trên W hoặc đi cùng W. Lý do kinh tế thường được nêu trong SGK là tằm đực cho năng suất tơ cao hơn (Bộ GD&ĐT, n.d.).

### Giới hạn

Các phương pháp trên không "điều chỉnh tỉ lệ đực cái theo ý muốn". Chúng phân loại cá thể sau khi giới tính đã được quyết định lúc thụ tinh, rồi nuôi riêng hoặc loại bỏ giới không mong muốn. Ở gà đẻ trứng, việc loại bỏ gà trống con mới nở là vấn đề đạo đức lớn của ngành, và các phương pháp xác định giới tính trong trứng (in ovo sexing) đang được nghiên cứu để thay thế (Gautron et al., 2021).

## 6. Toán đếm kiểu gen: chứng minh và kiểm tra

Bài tập di truyền liên kết giới tính thường hỏi "có bao nhiêu kiểu gen tối đa trong quần thể". Ba công thức dưới đây trả lời câu hỏi đó; chỗ dễ sai nhất là quên rằng hai giới phải đếm riêng.

### Gen chỉ có trên X

Giả sử gen có k alen và nằm ở vùng không tương đồng của X. Giới XX giống gen trên NST thường: k kiểu đồng hợp cộng $C^2_k$ kiểu dị hợp, tổng $k(k+1)/2$. Giới XY chỉ có một alen, nên có k kiểu. Tổng số kiểu gen:

$$\frac{k(k+1)}{2} + k = \frac{k(k+3)}{2}$$

Với k = 2: 3 kiểu ở XX ($X^AX^A$, $X^AX^a$, $X^aX^a$) và 2 kiểu ở XY, tổng 5 (Trần, 2012).

### Gen chỉ có trên Y

Giới XY có k kiểu; giới XX không mang gen, tính là một kiểu. Tổng là $k + 1$.

### Gen ở vùng tương đồng X–Y

Giới XX vẫn có $k(k+1)/2$ kiểu. Giới XY khác: alen trên X và alen trên Y là hai vị trí phân biệt, nên $X^AY^a$ và $X^aY^A$ là hai kiểu gen khác nhau. Số kiểu ở XY là số cặp có thứ tự, $k^2$. Tổng:

$$\frac{k(k+1)}{2} + k^2 = \frac{k(3k+1)}{2}$$

Nếu X có k alen còn Y có y alen, tổng là $k(k+1)/2 + ky$. PAR có trao đổi chéo nên một alen có thể chuyển giữa X và Y (Mangs & Morris, 2007), nhưng công thức vẫn đúng vì nó đếm kiểu gen có thể có, không đếm tần số.

### Nhiều gen trên X

Khi có nhiều gen cùng nằm trên X, gọi G là số loại NST X khác nhau (tích số alen của các gen). Giới XX có $G + C^2_G$ kiểu, giới XY có G kiểu, tổng $2G + C^2_G$ (Trần, 2012). Hai gen, mỗi gen hai alen: G = 4, tổng 8 + 6 = 14.

### Kiểm tra bằng liệt kê

Đoạn mã trong phụ lục liệt kê mọi kiểu gen với k = 1 đến 5 và so với công thức:

| k | Chỉ X: liệt kê | k(k+3)/2 | Chỉ Y | k+1 | Tương đồng: liệt kê | k(3k+1)/2 |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | 2 | 2 | 2 |
| 2 | 5 | 5 | 3 | 3 | 7 | 7 |
| 3 | 9 | 9 | 4 | 4 | 15 | 15 |
| 4 | 14 | 14 | 5 | 5 | 26 | 26 |
| 5 | 20 | 20 | 6 | 6 | 40 | 40 |

Cùng đoạn mã kiểm tra công thức tam bội $r(r+1)(r+2)/6$ và tứ bội $r(r+1)(r+2)(r+3)/24$, cũng khớp. Phần tần số kiểu gen trong quần thể ngẫu phối dành cho [Di truyền học quần thể](/blog/di-truyen-hoc-quan-the/); hoán vị gen giữa các gen trên X dành cho [Liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/).

## Kết luận

Phần lõi của chủ đề rất chắc. Lai thuận nghịch cho kết quả khác nhau khi gen nằm trên NST giới tính; gen lặn trên X đi theo đường chéo, gen ở vùng đặc trưng của Y đi thẳng từ bố sang con trai. Số liệu của Morgan năm 1910 vẫn là ví dụ rõ nhất: 4.252 ruồi F2 và không một con cái mắt trắng.

Khi cần ví dụ, nên chọn những trường hợp có bằng chứng hiện đại. Với chim, bướm và tằm, dùng ký hiệu ZW/ZZ. Với ếch nhái và bò sát, nêu rõ từng nhóm vì trong cùng một lớp có cả XY, ZW lẫn kiểu theo nhiệt độ. Với gen trên Y, dùng SRY và các gen MSY. Ứng dụng trong chăn nuôi là phân loại con non theo giới sau khi giới đã được quyết định lúc thụ tinh.

Nếu bạn đang ôn thi, hãy tự lập bảng Punnett 2 × 2 cho phép lai nghịch, rồi chạy đoạn mã ở phụ lục với k = 3 để thấy ba công thức đếm kiểu gen khớp với liệt kê.

Bài tiếp theo trong series đi từ X của ruồi giấm sang bản đồ di truyền: Sturtevant (1913) dùng sáu gen liên kết giới tính ở *Drosophila* để sắp xếp chúng theo một đường thẳng.

## Câu hỏi thường gặp

**Di truyền liên kết với giới tính khác tính trạng giới tính ở chỗ nào?** Tính trạng liên kết giới tính do gen nằm trên NST giới tính, như máu khó đông hay màu mắt ruồi giấm; nó có ở cả hai giới, chỉ khác tần số và cách truyền. Bản thân tính trạng không phải đặc điểm đực hay cái.

**Vì sao bố bị máu khó đông không truyền bệnh cho con trai?** Con trai nhận Y từ bố và X từ mẹ. Alen bệnh nằm trên X của bố chỉ đi sang con gái.

**Túm lông ở tai có phải do gen trên Y không?** Không. Phân tích haplogroup NST Y cho thấy những người có tính trạng mang Y thuộc nhiều nhánh khác nhau, không khác nhóm đối chứng (Lee et al., 2004).

**Gà, chim có NST X và Y không?** Không. Chim theo hệ ZW/ZZ: con mái ZW, con trống ZZ. Quy luật di truyền chéo vẫn áp dụng, nhưng vai trò hai giới đảo lại so với người.

## Phụ lục: mã liệt kê kiểu gen

Đoạn mã dùng `itertools` để liệt kê kiểu gen và `pandas` để in bảng. Giới XX được đếm bằng tổ hợp lặp (cặp không thứ tự), giới XY ở vùng tương đồng được đếm bằng tích Descartes (cặp có thứ tự). Đã chạy với Python 3 và pandas; kết quả khớp bảng ở mục 6.

```python
from itertools import combinations_with_replacement, product
import pandas as pd

def dem_kieu_gen(k):
    alen = range(k)
    # Giới XX: cặp không thứ tự (A1A2 = A2A1), giống gen trên NST thường
    xx = len(list(combinations_with_replacement(alen, 2)))
    # Gen chỉ trên X: giới XY mang 1 alen
    chi_x = xx + k
    # Gen chỉ trên Y: XX không mang gen (1 kiểu), XY có k kiểu
    chi_y = 1 + k
    # Vùng tương đồng: XY là cặp CÓ thứ tự (alen trên X, alen trên Y)
    xy_tuong_dong = len(list(product(alen, alen)))
    tuong_dong = xx + xy_tuong_dong
    # Tam bội, tứ bội: tổ hợp lặp chập 3, chập 4
    tam_boi = len(list(combinations_with_replacement(alen, 3)))
    tu_boi = len(list(combinations_with_replacement(alen, 4)))
    return chi_x, chi_y, tuong_dong, tam_boi, tu_boi

rows = []
for k in range(1, 6):
    cx, cy, td, t3, t4 = dem_kieu_gen(k)
    rows.append({
        "k": k,
        "chỉ X (liệt kê)": cx, "k(k+3)/2": k * (k + 3) // 2,
        "chỉ Y (liệt kê)": cy, "k+1": k + 1,
        "tương đồng (liệt kê)": td, "k(3k+1)/2": k * (3 * k + 1) // 2,
        "tam bội": t3, "r(r+1)(r+2)/6": k * (k + 1) * (k + 2) // 6,
        "tứ bội": t4, "r(r+1)(r+2)(r+3)/24": k * (k + 1) * (k + 2) * (k + 3) // 24,
    })
bang = pd.DataFrame(rows)
print(bang.to_string(index=False))
```

## Tài liệu tham khảo

Bachtrog, D., Mank, J. E., Peichel, C. L., Kirkpatrick, M., Otto, S. P., Ashman, T.-L., Hahn, M. W., Kitano, J., Mayrose, I., Ming, R., Perrin, N., Ross, L., Valenzuela, N., Vamosi, J. C., & The Tree of Sex Consortium. (2014). Sex determination: Why so many ways of doing it? *PLoS Biology, 12*(7), e1001899. https://doi.org/10.1371/journal.pbio.1001899

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (Bài 12: Di truyền liên kết với giới tính và di truyền ngoài nhân). NXB Giáo dục Việt Nam.

Bridges, C. B. (1916). Non-disjunction as proof of the chromosome theory of heredity. *Genetics, 1*(1), 1–52. https://doi.org/10.1093/genetics/1.1.1

Bull, J. J. (1980). Sex determination in reptiles. *The Quarterly Review of Biology, 55*(1), 3–21. https://doi.org/10.1086/411613

Elferink, M. G., Vallée, A. A. A., Jungerius, A. P., Crooijmans, R. P. M. A., & Groenen, M. A. M. (2008). Partial duplication of the PRLR and SPEF2 genes at the late feathering locus in chicken. *BMC Genomics, 9*, 391. https://doi.org/10.1186/1471-2164-9-391

Gautron, J., Réhault-Godbert, S., Van de Braak, T. G. H., & Dunn, I. C. (2021). Review: What are the challenges facing the table egg industry in the next decades and what can be done to address them? *Animal, 15*(Suppl. 1), 100282. https://doi.org/10.1016/j.animal.2021.100282

Hellström, A. R., Sundström, E., Gunnarsson, U., Bed'Hom, B., Tixier-Boichard, M., Honaker, C. F., Sahlqvist, A.-S., Jensen, P., Kämpe, O., Siegel, P. B., Kerje, S., & Andersson, L. (2010). Sex-linked barring in chickens is controlled by the CDKN2A/B tumour suppressor locus. *Pigment Cell & Melanoma Research, 23*(4), 521–530. https://doi.org/10.1111/j.1755-148X.2010.00700.x

Hillis, D. M., & Green, D. M. (1990). Evolutionary changes of heterogametic sex in the phylogenetic history of amphibians. *Journal of Evolutionary Biology, 3*(1–2), 49–64. https://doi.org/10.1046/j.1420-9101.1990.3010049.x

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 3: Genetic basis of development and sex determination* (Unit 7: Sex determination; Unit 9: Human pedigree analysis). IGNOU.

Kasa, M., Jolapuram, S., Lima, A., Didugu, B. G. L., Poosapati, J. R., & Mamillapalli, A. (2023). Bivoltine cocoon color sex-limited breeds of *Bombyx mori* (Lepidoptera: Bombycidae) show enhanced economic performance and fecundity following spermidine supplementation. *Journal of Economic Entomology, 116*(5), 1679–1688. https://doi.org/10.1093/jee/toad126

Kiuchi, T., Koga, H., Kawamoto, M., Shoji, K., Sakai, H., Arai, Y., Ishihara, G., Kawaoka, S., Sugano, S., Shimada, T., Suzuki, Y., Suzuki, M. G., & Katsuma, S. (2014). A single female-specific piRNA is the primary determiner of sex in the silkworm. *Nature, 509*(7502), 633–636. https://doi.org/10.1038/nature13315

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

Mangs, A. H., & Morris, B. J. (2007). The human pseudoautosomal region (PAR): Origin, function and future. *Current Genomics, 8*(2), 129–136. https://doi.org/10.2174/138920207780368141

Morgan, T. H. (1910). Sex limited inheritance in *Drosophila*. *Science, 32*(812), 120–122. https://doi.org/10.1126/science.32.812.120

Nakamura, M. (2009). Sex determination in amphibians. *Seminars in Cell & Developmental Biology, 20*(3), 271–282. https://doi.org/10.1016/j.semcdb.2008.10.003

Renner, S. S. (2014). The relative and absolute frequencies of angiosperm sexual systems: Dioecy, monoecy, gynodioecy, and an updated online database. *American Journal of Botany, 101*(10), 1588–1596. https://doi.org/10.3732/ajb.1400196

Sahara, K., Yoshido, A., & Traut, W. (2012). Sex chromosome evolution in moths and butterflies. *Chromosome Research, 20*(1), 83–94. https://doi.org/10.1007/s10577-011-9262-z

Sakai, H., Kirino, Y., Katsuma, S., Aoki, F., & Suzuki, M. G. (2016). Morphological and histomorphological structures of testes and ovaries in early developmental stages of the silkworm, *Bombyx mori*. *Journal of Insect Biotechnology and Sericology, 85*(1), 15–20. https://doi.org/10.11416/jibs.85.1_015

Sinclair, A. H., Berta, P., Palmer, M. S., Hawkins, J. R., Griffiths, B. L., Smith, M. J., Foster, J. W., Frischauf, A.-M., Lovell-Badge, R., & Goodfellow, P. N. (1990). A gene from the human sex-determining region encodes a protein with homology to a conserved DNA-binding motif. *Nature, 346*(6281), 240–244. https://doi.org/10.1038/346240a0

Skaletsky, H., Kuroda-Kawaguchi, T., Minx, P. J., Cordum, H. S., Hillier, L., Brown, L. G., Repping, S., Pyntikova, T., Ali, J., Bieri, T., Chinwalla, A., Delehaunty, A., Delehaunty, K., Du, H., Fewell, G., Fulton, L., Fulton, R., Graves, T., Hou, S.-F., … Page, D. C. (2003). The male-specific region of the human Y chromosome is a mosaic of discrete sequence classes. *Nature, 423*(6942), 825–837. https://doi.org/10.1038/nature01722

Spigler, R. B., Lewers, K. S., Main, D. S., & Ashman, T.-L. (2008). Genetic mapping of sex determination in a wild strawberry, *Fragaria virginiana*, reveals earliest form of sex chromosome. *Heredity, 101*(6), 507–517. https://doi.org/10.1038/hdy.2008.100

Stern, C. (1957). The problem of complete Y-linkage in man. *American Journal of Human Genetics, 9*(3), 147–166. https://pubmed.ncbi.nlm.nih.gov/13469791/

Stern, C., Centerwall, W. R., & Sarkar, S. S. (1964). New data on the problem of Y-linkage of hairy pinnae. *American Journal of Human Genetics, 16*(4), 455–471. https://pubmed.ncbi.nlm.nih.gov/14250426/

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104

Tennessen, J. A., Wei, N., Straub, S. C. K., Govindarajulu, R., Liston, A., & Ashman, T.-L. (2018). Repeated translocation of a gene cassette drives sex-chromosome turnover in strawberries. *PLOS Biology, 16*(8), e2006062. https://doi.org/10.1371/journal.pbio.2006062

Trần, T. T. X. (2012). *Một số công thức vận dụng giải bài tập di truyền* [Sáng kiến kinh nghiệm]. Trường THPT chuyên Lê Hồng Phong.

Tree of Sex Consortium. (2014). Tree of Sex: A database of sexual systems. *Scientific Data, 1*, 140015. https://doi.org/10.1038/sdata.2014.15
