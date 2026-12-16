---
title: >-
  Định luật Hardy–Weinberg, tự phối và cận huyết: từ công thức đến kiểm định
  thống kê
type: article
tags:
  - article
  - biology
  - population-genetics
  - hardy-weinberg
  - inbreeding
section: Sinh học
folder: Sinh học / Kiến thức chung / D - Di truyền học quần thể và người
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 14 - Di truyền học quần
  thể.md
url: /blog/di-truyen-hoc-quan-the/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 14
translationUrl: /en/blog/di-truyen-hoc-quan-the/
translationTitle: >-
  Hardy–Weinberg Equilibrium, Selfing and Inbreeding: From Formulas to
  Statistical Tests
description: >-
  Định luật Hardy–Weinberg: chứng minh, kiểm định chi-square và exact test bằng
  Python, công thức tự phối, hệ số cận huyết F và alen gây chết.
isIndex: false
---
Định luật Hardy–Weinberg (Hardy, 1908) phát biểu rằng trong một quần thể ngẫu phối đủ lớn, không có đột biến, chọn lọc hay di nhập gen, tần số alen giữ nguyên qua các thế hệ và tần số kiểu gen đạt tỉ lệ $p^2 : 2pq : q^2$ chỉ sau một thế hệ ngẫu phối. Với một mẫu thật, bạn không so đẳng thức mà phải kiểm định: chi-square với 1 bậc tự do, hoặc exact test (Wigginton et al., 2005) khi có alen hiếm. Mẫu 1 AA : 0 Aa : 99 aa cho chi-square $P \approx 1{,}5 \times 10^{-23}$ nhưng exact test chỉ cho $P \approx 0{,}005$; trong kiểm soát chất lượng dữ liệu SNP, marker có $P < 10^{-5}$ ở nhóm chứng thường bị loại (Anderson et al., 2010). Bài viết cho học sinh chuyên Sinh, sinh viên sinh học, y dược và người mới học tin sinh. Bạn sẽ có các chứng minh, hệ số cận huyết $F$ và code Python chạy trên 216 mẫu nhóm máu MN cùng 2.537 người trong dự án 1000 Genomes.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Tần số alen tính trên số **bản sao alen** ($2N$ ở sinh vật lưỡng bội): $p = d + h/2$.
- Một thế hệ ngẫu phối đủ đưa gen trên NST thường về $p^2 : 2pq : q^2$; $d \cdot r = (h/2)^2$ là đẳng thức của tổng thể, còn mẫu thì cần kiểm định.
- Chi-square cho HWE hai alen có **1 bậc tự do**; khi một ô có số kỳ vọng nhỏ hơn 5, dùng exact test.
- Tự phối và giao phối cận huyết **không đổi tần số alen**, chỉ tăng đồng hợp; tự phối liên tục cho $F_n = 1 - (1/2)^n$.
- Alen lặn gây chết giảm theo $q_n = q_0/(1 + nq_0)$: muốn giảm một nửa cần khoảng $1/q_0$ thế hệ.

</div>

## 1. Vốn gen: đếm alen và đếm kiểu gen

Vốn gen (gene pool) là tập hợp mọi alen của mọi locus trong một quần thể tại một thời điểm. Di truyền học quần thể mô tả vốn gen bằng hai loại tần số. Nhầm hai loại này dễ dẫn đến lời giải sai.

**Tần số kiểu gen** là tỉ lệ cá thể mang một kiểu gen trong tổng số cá thể. Với locus hai alen A và a, tần số ba kiểu gen AA, Aa, aa được ký hiệu $d$, $h$, $r$, với $d + h + r = 1$.

**Tần số alen** là tỉ lệ số bản sao của một alen trong tổng số bản sao của locus đó. Sinh vật lưỡng bội mang hai bản sao mỗi locus trên NST thường, nên $N$ cá thể có $2N$ bản sao: cá thể AA góp hai bản sao A, Aa góp một, aa không góp bản sao nào. Chia cho $2N$:

$$p = \frac{2n_{AA} + n_{Aa}}{2N} = d + \frac{h}{2}, \qquad q = r + \frac{h}{2} = 1 - p.$$

Nếu coi mỗi cá thể góp hai giao tử đại diện cho hai bản sao của nó, "đếm giao tử" cũng ra cùng kết quả. Dù vậy, đơn vị đúng vẫn là bản sao alen, vì đó là thứ được truyền lại khi giao tử hình thành theo quy luật phân li ([quy luật Mendel](/blog/quy-luat-mendel/)).

| Kiểu gen | Số cá thể | Tần số kiểu gen | Bản sao A | Bản sao a |
|---|---|---|---|---|
| AA | 500 | $d = 0{,}5$ | 1.000 | 0 |
| Aa | 200 | $h = 0{,}2$ | 200 | 200 |
| aa | 300 | $r = 0{,}3$ | 0 | 600 |
| Tổng | 1.000 | 1 | 1.200 | 800 |

Quần thể đậu trong bảng có $p = 1.200/2.000 = 0{,}6$; tính bằng công thức cũng được $0{,}5 + 0{,}2/2 = 0{,}6$.

Cách đếm này mở rộng tự nhiên. Với nhóm máu ABO có ba alen $I^A, I^B, I^O$ với tần số $p, q, r$, tần số mỗi alen bằng tần số đồng hợp của nó cộng một nửa tần số các dị hợp chứa nó. Với gen trên NST X, cá thể XX góp hai bản sao còn XY chỉ góp một, nên tổng số bản sao là $2N_{\text{cái}} + N_{\text{đực}}$, và tần số alen ở giới XY bằng tần số kiểu hình tương ứng ([di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/)).

## 2. Định luật Hardy–Weinberg: chứng minh và năm giả định

### 2.1. Chứng minh

Ngẫu phối (random mating) giữa các cá thể tương đương với việc rút ngẫu nhiên hai giao tử từ vốn giao tử của quần thể. Nếu mỗi giao tử mang A với xác suất $p$, mang a với xác suất $q$, và hai giao tử độc lập, quy tắc nhân của biến cố độc lập ([xác suất](/blog/probability-biology/)) cho:

$$P(AA) = p^2, \qquad P(Aa) = 2pq, \qquad P(aa) = q^2.$$

Hệ số 2 đến từ hai cách tạo dị hợp: A từ bố và a từ mẹ, hoặc ngược lại. Tần số alen A ở thế hệ con là

$$p' = p^2 + \frac{2pq}{2} = p(p+q) = p.$$

Tần số alen không đổi, và kết quả không phụ thuộc cấu trúc $d : h : r$ ban đầu. Quần thể đậu ở mục 1 có cấu trúc 0,5 : 0,2 : 0,3, rất xa cân bằng; sau một thế hệ ngẫu phối, đời con có $0{,}36 : 0{,}48 : 0{,}16$ và giữ nguyên như vậy. Với gen trên NST thường và tần số alen hai giới bằng nhau, **một thế hệ** ngẫu phối là đủ.

Từ cấu trúc cân bằng suy ra đẳng thức $d \cdot r = p^2 q^2 = (h/2)^2$. Đẳng thức này đúng tuyệt đối cho một tổng thể vô hạn ở trạng thái cân bằng. Với mẫu 100 hay 1.000 cá thể, $d \cdot r$ gần như không bao giờ bằng đúng $(h/2)^2$ dù quần thể cân bằng thật, vì mẫu luôn dao động ngẫu nhiên. Câu hỏi đúng là độ lệch có lớn hơn mức dao động ngẫu nhiên không; đó là việc của kiểm định ở mục 3.

<div class="callout callout-example">
<p class="callout-title">Hai giới khác tần số và gen trên NST X</p>

Nếu tần số alen A ở giới đực ($p_m$) khác giới cái ($p_f$), đời con có $AA = p_m p_f$, chưa phải $p^2$; nhưng tần số alen ở con, chung cho cả hai giới, là $(p_m + p_f)/2$, nên cần **hai** thế hệ để cân bằng. Với gen trên X, con đực nhận X từ mẹ nên $p_m' = p_f$, con cái nhận một X từ mỗi bên nên $p_f' = (p_m + p_f)/2$. Hiệu $p_f - p_m$ đổi dấu và giảm một nửa mỗi thế hệ: quần thể tiến về cân bằng theo kiểu dao động tắt dần. Kiểm định HWE cho marker trên X cần phương pháp riêng tính đến việc giới đực chỉ có một bản sao (Graffelman & Weir, 2016).

</div>

### 2.2. Năm giả định và dấu vết khi bị vi phạm

Chứng minh trên ngầm dùng nhiều giả định, thường được gom thành năm điều kiện (Hartl & Clark, 2007; Indira Gandhi National Open University [IGNOU], n.d.-a). Mỗi điều kiện bị vi phạm là một nhân tố tiến hoá, chi tiết thuộc bài [cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/). Với người phân tích dữ liệu, điều cần biết là mỗi vi phạm để lại dấu vết gì.

| Giả định | Khi bị vi phạm | Dấu hiệu trong dữ liệu |
|---|---|---|
| Quần thể rất lớn | Phiêu bạt di truyền (genetic drift) | Tần số alen dao động ngẫu nhiên, alen có thể mất hoặc cố định |
| Ngẫu phối | Tự phối, cận huyết, giao phối có lựa chọn | Tần số alen không đổi nhưng **thiếu dị hợp** ($\hat F > 0$) |
| Không đột biến | Alen mới xuất hiện | Rất chậm, khó thấy trong một thế hệ |
| Không chọn lọc | Tần số alen đổi theo hướng | Lệch HWE ở cá thể trưởng thành nếu sức sống các kiểu gen khác nhau |
| Không di nhập gen, không phân cấu trúc | Gộp nhiều quần thể khác tần số | **Thiếu dị hợp giả** (hiệu ứng Wahlund) |

Dòng cuối dễ gây nhầm khi phân tích dữ liệu, nên đáng xem kỹ bằng số. Hai quần thể cùng cỡ, mỗi quần thể cân bằng hoàn hảo, có $p_1 = 0{,}2$ và $p_2 = 0{,}8$. Mỗi quần thể có tỉ lệ dị hợp $2 \times 0{,}2 \times 0{,}8 = 0{,}32$. Gộp lại, tỉ lệ dị hợp quan sát vẫn là 0,32, nhưng tần số alen chung là 0,5 nên tỉ lệ kỳ vọng là 0,5. Mẫu gộp có vẻ thiếu dị hợp nặng, $\hat F = 1 - 0{,}32/0{,}5 = 0{,}36$, dù không ai giao phối cận huyết. Mục 3.4 sẽ gặp lại hiện tượng này trên dữ liệu ABO thật.

### 2.3. Ứng dụng nhanh: tần số người mang gen bệnh lặn

Một ứng dụng quen thuộc của HWE trong di truyền y học là ước lượng tần số người mang gen (carrier) từ tần số bệnh. Nếu bạch tạng gặp ở 1/10.000 người, thì $q^2 = 0{,}0001$, $q = 0{,}01$, và tần số dị hợp là $2pq = 2 \times 0{,}99 \times 0{,}01 = 0{,}0198$, gần 1/50: cứ một người bệnh có khoảng 200 người mang gen. Phép tính chỉ đáng tin khi các giả định ở bảng trên gần đúng, đặc biệt là ngẫu phối; chủ đề này được bàn tiếp ở bài [di truyền y học](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

### 2.4. Bối cảnh: câu hỏi năm 1908

Khi di truyền Mendel vừa được tái phát hiện, có ý kiến cho rằng tính trạng trội phải lan dần đến tỉ lệ 3 : 1 trong quần thể. Nhà toán học G. H. Hardy trả lời trên *Science* rằng trong quần thể lớn ngẫu phối, tỉ lệ $p^2 : 2pq : q^2$ được giữ nguyên (Hardy, 1908). Cùng năm, bác sĩ người Đức Wilhelm Weinberg đi đến kết quả tương tự một cách độc lập; Crow (1999) kể lại vì sao đóng góp viết bằng tiếng Đức này lâu bị giới nói tiếng Anh bỏ qua, và bài của Stern (1943) giới thiệu kết quả của Weinberg tới độc giả tiếng Anh.

## 3. Hướng dẫn phương pháp: kiểm định HWE bằng chi-square và exact test

Phần này biến câu hỏi "quần thể có cân bằng không?" thành một kiểm định thống kê theo khung giả thuyết không và giá trị $P$ (kiểm định giả thuyết). Giả thuyết không ($H_0$): mẫu được rút từ một quần thể ở trạng thái cân bằng Hardy–Weinberg.

### 3.1. Ba bước

**Bước 1: ước lượng tần số alen.** $\hat p = (2n_{AA} + n_{Aa})/2N$, $\hat q = 1 - \hat p$.

**Bước 2: chi-square (goodness-of-fit).** Số kỳ vọng dưới $H_0$ là $N\hat p^2$, $2N\hat p \hat q$, $N\hat q^2$. Thống kê $\chi^2 = \sum (O - E)^2/E$ được so với phân phối chi-square **1 bậc tự do**: 3 lớp kiểu gen, trừ 1 vì tổng cố định bằng $N$, trừ thêm 1 vì $\hat p$ được ước lượng từ chính dữ liệu. Để biết hướng lệch, tính $\hat F = 1 - H_{\text{quan sát}}/H_{\text{kỳ vọng}}$ với $H$ là tỉ lệ dị hợp: $\hat F > 0$ là thiếu dị hợp, $\hat F < 0$ là thừa dị hợp.

**Bước 3: exact test.** Chi-square dựa trên xấp xỉ mẫu lớn và kém chính xác khi một ô có số kỳ vọng nhỏ, điều luôn xảy ra khi alen hiếm. Exact test không dùng xấp xỉ: cố định cỡ mẫu $N$ và số bản sao alen hiếm, nó tính chính xác xác suất của mọi số dị hợp có thể có dưới $H_0$, rồi cộng xác suất của các cấu hình có khả năng bằng hoặc thấp hơn cấu hình quan sát. Các so sánh kiểm định HWE từ lâu đã bàn đến độ chính xác của chi-square khi alen hiếm (Emigh, 1980), và Guo và Thompson (1992) mở rộng exact test cho locus nhiều alen. Wigginton et al. (2005) đưa ra một thuật toán đệ quy nhanh và cho thấy chi-square có thể làm tăng sai lầm loại I ngay cả với mẫu khoảng 1.000 người, trong khi exact test kiểm soát tốt. Đệ quy dựa trên quan hệ giữa hai số dị hợp liền kề cùng tính chẵn lẻ:

$$P(n_{Aa} - 2) = P(n_{Aa}) \cdot \frac{n_{Aa}(n_{Aa} - 1)}{4\,(n_{AA} + 1)(n_{aa} + 1)}.$$

Hàm Python dưới đây cài đặt thuật toán đó cùng chi-square, chỉ cần numpy và scipy.

```python
import numpy as np
from scipy.stats import chi2

def hwe_exact(n_AA, n_Aa, n_aa):
    """Exact test HWE hai alen theo đệ quy của Wigginton et al. (2005)."""
    n = n_AA + n_Aa + n_aa
    n_rare = min(2 * n_AA + n_Aa, 2 * n_aa + n_Aa)   # số bản sao alen hiếm
    probs = np.zeros(n_rare + 1)
    # điểm xuất phát gần số dị hợp kỳ vọng, cùng tính chẵn lẻ với n_rare
    mid = int(n_rare * (2 * n - n_rare) / (2 * n))
    if (n_rare - mid) % 2:
        mid += 1
    probs[mid] = 1.0
    het, hom_r = mid, (n_rare - mid) // 2
    hom_c = n - het - hom_r
    while het >= 2:                       # đi xuống
        probs[het - 2] = probs[het] * het * (het - 1) / (4.0 * (hom_r + 1) * (hom_c + 1))
        het, hom_r, hom_c = het - 2, hom_r + 1, hom_c + 1
    het, hom_r = mid, (n_rare - mid) // 2
    hom_c = n - het - hom_r
    while het <= n_rare - 2:              # đi lên
        probs[het + 2] = probs[het] * 4.0 * hom_r * hom_c / ((het + 2.0) * (het + 1.0))
        het, hom_r, hom_c = het + 2, hom_r - 1, hom_c - 1
    probs /= probs.sum()
    p_obs = probs[n_Aa]
    return min(1.0, probs[probs <= p_obs * (1 + 1e-7)].sum())

def hwe_chisq(n_AA, n_Aa, n_aa):
    n = n_AA + n_Aa + n_aa
    p = (2 * n_AA + n_Aa) / (2 * n)
    q = 1 - p
    obs = np.array([n_AA, n_Aa, n_aa])
    exp = np.array([n * p * p, 2 * n * p * q, n * q * q])
    x2 = ((obs - exp) ** 2 / exp).sum()
    f_hat = 1 - n_Aa / (2 * n * p * q)     # > 0: thiếu dị hợp
    return p, x2, chi2.sf(x2, df=1), f_hat

for g in [(120, 400, 680), (1, 0, 99), (1, 0, 49)]:
    p, x2, p_chi, f = hwe_chisq(*g)
    print(g, f"p={p:.3f} chi2={x2:.2f} P_chi={p_chi:.2g} P_exact={hwe_exact(*g):.2g} F={f:.3f}")
```

<div class="callout callout-warning">
<p class="callout-title">Ba lỗi hay gặp</p>

- **Dùng 2 bậc tự do.** Quên trừ tham số $\hat p$ làm giá trị $P$ lớn hơn thực tế, nên kiểm định bảo thủ quá mức.
- **Kết luận "cân bằng" khi $P > 0{,}05$.** Không bác bỏ $H_0$ không chứng minh quần thể cân bằng, nhất là với mẫu nhỏ, khi kiểm định có độ mạnh thấp.
- **Gộp nhiều quần thể rồi mới kiểm định.** Các nhóm khác tần số alen khi gộp lại sẽ thiếu dị hợp giả (hiệu ứng Wahlund, mục 2.2). Hãy kiểm định từng quần thể (ví dụ 4).

</div>

### 3.2. Ví dụ 1 và 2: một bài tập kinh điển và một cái bẫy

Một bài tập quen thuộc trong sách giáo khoa phổ thông cho quần thể 120 AA : 400 Aa : 680 aa và hỏi quần thể có cân bằng không (Bộ Giáo dục và Đào tạo, n.d.). Ước lượng $\hat p = (240 + 400)/2.400 = 0{,}267$; số kỳ vọng là 85,3 : 469,3 : 645,3, nên số dị hợp quan sát ít hơn kỳ vọng khoảng 69 cá thể. Kết quả chạy hàm trên:

| Mẫu (AA : Aa : aa) | $\hat p$ | $\chi^2$ | $P$ chi-square | $P$ exact | $\hat F$ |
|---|---|---|---|---|---|
| 120 : 400 : 680 | 0,267 | 26,19 | $3{,}1 \times 10^{-7}$ | $6{,}5 \times 10^{-7}$ | 0,148 |
| 1 : 0 : 99 | 0,010 | 100,0 | $1{,}5 \times 10^{-23}$ | 0,005 | 1,000 |
| 1 : 0 : 49 | 0,020 | 50,0 | $1{,}5 \times 10^{-12}$ | 0,010 | 1,000 |

Với mẫu đầu, hai kiểm định đồng ý: quần thể thiếu dị hợp, $\hat F \approx 0{,}15$.

Hai mẫu sau là cái bẫy. Trong 100 cá thể chỉ có hai bản sao alen hiếm, nằm chung trong một cá thể AA. Số AA kỳ vọng là $100 \times 0{,}01^2 = 0{,}01$; chi-square chia bình phương độ lệch cho 0,01 nên thống kê phình lên 100 và $P$ nhỏ đến $10^{-23}$. Exact test hỏi đúng câu hỏi: với 100 cá thể và đúng hai bản sao alen hiếm, xác suất cả hai rơi vào cùng một cá thể là bao nhiêu? Khoảng 0,5%: đáng chú ý nhưng không phải bằng chứng áp đảo. Quy tắc thực hành: khi số kỳ vọng ở một ô nhỏ hơn 5, dùng exact test.

### 3.3. Ví dụ 3: nhóm máu MN ở 216 quần thể

Locus nhóm máu MN là ví dụ tốt vì hai alen M và N đồng trội, xét nghiệm huyết thanh phân biệt được cả ba kiểu gen. Bộ dữ liệu `Mourant` trong gói R HardyWeinberg (Graffelman, 2015, 2025) chứa số MM, MN, NN của 216 mẫu người, lấy từ bảng 2.5 trong chuyên khảo của Mourant et al. (1976); cỡ mẫu từ 479 đến 31.564 người, trung vị 1.000. Chạy hai hàm trên cho cả 216 mẫu:

- Ở mức $\alpha = 0{,}05$, chi-square bác bỏ HWE ở 53 mẫu, exact test ở 52; hai kiểm định chỉ khác nhau ở 1 mẫu, vì mẫu lớn và alen không hiếm.
- Kiểm định 216 lần thì khoảng 11 mẫu bị bác bỏ ở mức 0,05 chỉ do ngẫu nhiên, ngay cả khi mọi quần thể đều cân bằng. Sau hiệu chỉnh Bonferroni ($\alpha = 0{,}05/216 \approx 2{,}3 \times 10^{-4}$), còn 21 mẫu theo chi-square và 19 theo exact test.
- $\hat F$ có trung vị −0,003, phần lớn mẫu nằm sát cân bằng, nhưng trải từ −0,53 đến +0,35.

![Mỗi điểm là một mẫu MN trên tam giác de Finetti: khoảng cách tới ba cạnh biểu diễn tần số MM, MN, NN](/vault-assets/bv-14-di-truyen-hoc-quan-the-1-ff5e6d22.webp)
*Hình 1. Mỗi điểm là một mẫu MN trên tam giác de Finetti: khoảng cách tới ba cạnh biểu diễn tần số MM, MN, NN; đường cong là vị trí các quần thể cân bằng HW. Màu theo exact test có hiệu chỉnh Bonferroni. Dữ liệu: Mourant et al. (1976) qua gói HardyWeinberg 1.7.9.*

Trong 19 mẫu bác bỏ sau hiệu chỉnh, 13 thừa dị hợp và 6 thiếu dị hợp. Thiếu dị hợp có nhiều lời giải thích sinh học như cận huyết hay gộp quần thể; thừa dị hợp mạnh thì khó giải thích bằng sinh học hơn nhiều. Mẫu đầu tiên của bộ dữ liệu, ở Nga, gồm 1.743 MM, 3.222 MN và 763 NN, có $\hat F = -0{,}16$ và $P \approx 10^{-33}$. Một mẫu ở Mỹ gồm 90 MM, 473 MN, 56 NN có $\hat F = -0{,}53$: 76% số người là dị hợp, trong khi với tần số alen của mẫu, HWE chỉ cho khoảng 50%. Với những điểm như vậy, giả thuyết đầu tiên cần kiểm tra là lỗi chép số, gộp nhầm hàng hay lỗi định typ; muốn khẳng định nguyên nhân phải đối chiếu nguồn gốc từng con số.

Ngược lại, một mẫu Greenland gồm 475 MM, 89 MN và 5 NN có alen N khá hiếm ($\hat q \approx 0{,}09$) nhưng phù hợp HWE ($P$ exact $\approx 0{,}60$). Alen hiếm không có nghĩa là lệch cân bằng; nó chỉ đòi hỏi kiểm định phù hợp.

### 3.4. Ví dụ 4: gen đa alen ABO trong 1000 Genomes

Bộ dữ liệu `ABO1KG` của cùng gói chứa kiểu gen ABO dự đoán từ 5 SNP của 3.202 người trong bộ dữ liệu 1000 Genomes mở rộng, giải trình tự toàn bộ hệ gen ở độ phủ cao (Byrska-Bishop et al., 2022; Graffelman, 2025).

Cần hai quyết định thiết kế trước khi kiểm định. Thứ nhất, bộ dữ liệu có các bộ ba bố–mẹ–con, mà con và bố mẹ không phải quan sát độc lập; vì vậy chỉ giữ 2.594 người không ghi bố mẹ, trong đó 2.537 người có kiểu gen. Thứ hai, mẫu gồm năm vùng châu lục (châu Phi AFR, châu Mỹ AMR, Đông Á EAS, châu Âu EUR, Nam Á SAS) với tần số alen khác nhau, nên phải kiểm định từng vùng. Ba alen cho sáu kiểu gen; chi-square có $6 - 1 - 2 = 3$ bậc tự do vì hai tần số alen được ước lượng. Giá trị $P$ hoán vị được tính bằng cách xáo trộn ngẫu nhiên $2N$ alen 2.000 lần, một cách xấp xỉ exact test cho nhiều alen.

| Vùng | $N$ | $\hat p$ (A) | $\hat q$ (B) | $\hat r$ (O) | $P$ chi-square | $P$ hoán vị |
|---|---|---|---|---|---|---|
| AFR | 532 | 0,140 | 0,149 | 0,711 | 0,22 | 0,20 |
| AMR | 489 | 0,172 | 0,076 | 0,753 | 0,043 | 0,043 |
| EAS | 512 | 0,190 | 0,194 | 0,616 | 0,73 | 0,74 |
| EUR | 497 | 0,293 | 0,090 | 0,618 | 0,29 | 0,29 |
| SAS | 507 | 0,168 | 0,237 | 0,596 | 0,23 | 0,23 |

Bốn vùng phù hợp HWE; vùng AMR có $P \approx 0{,}04$, nhưng sau hiệu chỉnh cho năm kiểm định ($0{,}05/5 = 0{,}01$) không còn ý nghĩa. Gộp cả 2.537 người (AA 105, AO 624, BB 78, BO 467, AB 138, OO 1.125) thì chi-square cho $P \approx 0{,}005$ và $\hat F = 0{,}045$: mẫu gộp "lệch cân bằng" trong khi từng thành phần không lệch. Đó là hiệu ứng Wahlund ở mục 2.2, ở đây do tần số alen B dao động từ 0,076 đến 0,237 giữa các vùng.

Cùng dữ liệu cho thấy giới hạn của công thức đa alen. Giả sử chỉ biết kiểu hình A, B, AB, O như trong xét nghiệm thường quy: nhóm A gộp AA với AO, nhóm B gộp BB với BO. Không đếm alen trực tiếp được, nhưng có thể ước lượng $p, q, r$ bằng thuật toán EM (expectation–maximization): đoán $p, q, r$; dùng HWE chia nhóm A thành AA và AO theo tỉ lệ $p^2 : 2pr$, tương tự với nhóm B; đếm alen trên kiểu gen dự đoán; lặp đến khi hội tụ. Trên dữ liệu châu Âu, EM từ kiểu hình cho $\hat p = 0{,}292$, $\hat q = 0{,}087$, $\hat r = 0{,}621$, rất gần ước lượng từ kiểu gen (0,293; 0,090; 0,618). Nhưng EM đã *giả định* HWE để tách AA khỏi AO, nên dữ liệu kiểu hình gần như không còn thông tin để kiểm định chính HWE. Khai triển $(p + q + r)^2$ dùng được để ước lượng; muốn kiểm định cân bằng ở locus ABO thì cần dữ liệu kiểu gen.

### 3.5. Ví dụ 5: khi kiểu gen được suy ra từ kiểu hình

Một bài thực hành phổ biến là kiểm tra khả năng nếm phenylthiocarbamide (PTC) rồi áp dụng định luật Hardy–Weinberg. Một giáo trình thực hành đưa bộ số giả định 150 TT : 96 Tt : 225 tt ($N = 471$), trong đó người nếm nhanh được xếp là TT và người nếm chậm là Tt (IGNOU, n.d.-b). Chạy hàm trên cho $\chi^2 \approx 159$ và $\hat F = 0{,}58$, mức thiếu dị hợp còn lớn hơn con của anh chị em ruột ($F = 0{,}25$, mục 4.3). Kết luận "quần thể không cân bằng" ở đây không đáng tin: kiểu gen được suy ra từ kiểu hình, trong khi độ nhạy vị giác còn chịu nhiều yếu tố khác, như chính giáo trình ghi nhận. Xếp nhầm một phần dị hợp thành đồng hợp là đủ tạo ra mức thiếu dị hợp đó. HWE chỉ kiểm định được khi phép đo phân biệt được đồng hợp với dị hợp.

### 3.6. HWE trong kiểm soát chất lượng dữ liệu SNP

Ví dụ 3 và 5 dẫn thẳng đến một ứng dụng phổ biến của kiểm định HWE hiện nay: lọc dữ liệu định typ. Trong nghiên cứu liên kết toàn hệ gen (GWAS) với hàng trăm nghìn đến hàng triệu SNP, lỗi định typ có hệ thống ở một SNP, ví dụ máy gọi nhầm dị hợp thành đồng hợp, thường làm lệch tỉ lệ kiểu gen. Quy trình kiểm soát chất lượng của Anderson et al. (2010) loại các SNP có $P$ HWE nhỏ hơn $10^{-5}$ và nhấn mạnh chỉ dùng **nhóm chứng** để kiểm định, vì ở nhóm bệnh, lệch HWE có thể là tín hiệu thật của locus liên quan đến bệnh. Nhóm tác giả cũng ghi nhận các ngưỡng đã công bố dao động từ 0,001 đến $5{,}7 \times 10^{-7}$.

PLINK (Purcell et al., 2007) kiểm định HWE cho toàn bộ SNP; gói R HardyWeinberg (Graffelman, 2015) có `HWExact`, `HWChisq`, `HWPerm.mult` cho nhiều alen, cùng `HWTernaryPlot` và `HWQqplot` để vẽ. QC đầy đủ còn gồm các bước khác như lọc theo tỉ lệ thiếu dữ liệu và tần số alen hiếm (Anderson et al., 2010; Turner et al., 2011).

## 4. Tự phối và giao phối cận huyết: chứng minh công thức và hệ số F

### 4.1. Chứng minh công thức tự phối

Mỗi thế hệ tự phối (self-fertilization), cá thể AA chỉ sinh AA, aa chỉ sinh aa, còn Aa sinh $\tfrac14$ AA : $\tfrac12$ Aa : $\tfrac14$ aa. Từ cấu trúc ban đầu $d : h : r$, sau một thế hệ tỉ lệ dị hợp còn $h/2$, nửa bị mất chia đều cho hai đồng hợp. Lặp lại $n$ lần:

$$H_n = \frac{h}{2^n}, \qquad d_n = d + \frac{h - h/2^n}{2}, \qquad r_n = r + \frac{h - h/2^n}{2}.$$

Tần số alen sau $n$ thế hệ là $p_n = d_n + H_n/2 = d + h/2 = p$: **không đổi**. Tự phối không tạo ra hay loại bỏ alen nào, nó chỉ chuyển dị hợp thành đồng hợp. Đoạn code sau kiểm tra công thức bằng phân số chính xác:

```python
from fractions import Fraction as Fr

d0, h0, r0 = Fr(3, 10), Fr(1, 2), Fr(1, 5)     # cấu trúc ban đầu bất kỳ
d, h, r = d0, h0, r0
for n in range(1, 6):
    d, h, r = d + h / 4, h / 2, r + h / 4        # một thế hệ tự phối
    assert h == h0 / 2**n
    assert d == d0 + (h0 - h0 / 2**n) / 2
    assert d + h / 2 == d0 + h0 / 2              # tần số alen không đổi
print("Công thức tự phối đúng với n = 1..5")
```

Sau nhiều thế hệ, quần thể gồm các dòng thuần đồng hợp, điều nhà chọn giống tận dụng khi tạo dòng thuần trước khi lai để lấy ưu thế lai ([ứng dụng di truyền học vào chọn giống](/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)).

### 4.2. Hệ số cận huyết F của Wright

Wright (1922) đưa ra một đại lượng chung cho mọi dạng giao phối có họ hàng: **hệ số cận huyết** (inbreeding coefficient) $F$ là xác suất để hai alen tại một locus của một cá thể **giống nhau do cùng nguồn gốc** (identical by descent, IBD), tức cùng là bản sao của một alen ở tổ tiên chung. Với xác suất $F$, hai alen là một alen tổ tiên được nhân đôi, nên cá thể chắc chắn đồng hợp: AA với xác suất $p$, aa với xác suất $q$. Với xác suất $1 - F$, hai alen độc lập như trong ngẫu phối. Cộng hai trường hợp:

$$AA = p^2 + pqF, \qquad Aa = 2pq(1 - F), \qquad aa = q^2 + pqF.$$

Đây là dạng tổng quát (Hartl & Clark, 2007; Wright, 1922). $F = 0$ cho lại cấu trúc Hardy–Weinberg, $F = 1$ cho quần thể toàn đồng hợp. Dòng giữa cho $F = 1 - H_{\text{quan sát}}/2pq$, chính là $\hat F$ ở mục 3: thiếu dị hợp trong mẫu được đo bằng cùng thước đo với cận huyết.

Với tự phối liên tục từ quần thể có $F_0 = 0$, dị hợp giảm một nửa mỗi thế hệ nên $1 - F_n = (1/2)^n$, tức $F_n = 1 - (1/2)^n$: 0,5; 0,75; 0,875; 0,9375; 0,96875 với $n = 1$ đến 5. Công thức $H_n = h/2^n$ ở trên là trường hợp riêng khi xuất phát từ $h = 2pq$.

![Tự phối liên tục: tỉ lệ dị hợp (cột) giảm một nửa mỗi thế hệ, hệ số cận huyết F_n (đường) tiến về 1](/vault-assets/bv-14-di-truyen-hoc-quan-the-2-b4ab50df.webp)
*Hình 2. Tự phối liên tục: tỉ lệ dị hợp (cột) giảm một nửa mỗi thế hệ, hệ số cận huyết $F_n$ (đường) tiến về 1. Tính từ công thức.*

### 4.3. Giao phối cận huyết: cùng hướng, chậm hơn

Giao phối cận huyết (inbreeding) giữa họ hàng tăng đồng hợp theo cùng hướng với tự phối nhưng chậm hơn nhiều. $F$ của con được tính bằng phương pháp đếm đường dẫn (path counting) của Wright (1922): với mỗi tổ tiên chung, đếm số thế hệ $n_1$ từ bố lên tổ tiên và $n_2$ từ mẹ lên tổ tiên, rồi cộng đóng góp $(1/2)^{n_1 + n_2 + 1}$, nhân thêm $1 + F_A$ nếu chính tổ tiên đó cận huyết.

```mermaid
flowchart TB
    G["Ông bà chung (2 người)"] --> P1["Con thứ nhất của ông bà"]
    G --> P2["Con thứ hai của ông bà"]
    P1 --> C1["Bố của X"]
    P2 --> C2["Mẹ của X"]
    C1 --> X["Cá thể X"]
    C2 --> X
```

Bố và mẹ của X trong sơ đồ là anh chị em họ đời thứ nhất (first cousins). Với mỗi người ông bà, $n_1 = n_2 = 2$, đóng góp $(1/2)^5 = 1/32$; có hai tổ tiên chung nên $F = 2/32 = 1/16$. Cùng cách tính:

| Quan hệ của bố mẹ | Tổ tiên chung | $n_1 + n_2 + 1$ | $F$ của con |
|---|---|---|---|
| Tự phối | chính cá thể | 1 | 1/2 |
| Anh chị em ruột | bố và mẹ | 3 | 1/4 |
| Anh chị em họ đời thứ nhất | 2 ông bà | 5 | 1/16 ≈ 0,0625 |
| Anh chị em họ đời thứ hai | 2 cụ | 7 | 1/64 ≈ 0,0156 |

Giá trị 0,0156 khớp với ngưỡng Bittles và Black (2010) dùng để định nghĩa hôn nhân cận huyết ($F \ge 0{,}0156$, tức từ anh chị em họ đời thứ hai trở lên gần hơn).

## 5. Suy thoái cận huyết: giả thuyết dominance và overdominance

### 5.1. Định nghĩa

Nếu tự phối và cận huyết không đổi tần số alen, chúng gây hại ở đâu? Suy thoái cận huyết (inbreeding depression) là sự giảm sống sót và khả năng sinh sản ở con của các cá thể có họ hàng so với con của các cá thể giao phối ngẫu nhiên (Charlesworth & Willis, 2009). Dị tật nặng chỉ là biểu hiện cực đoan, không phải dấu hiệu bắt buộc.

### 5.2. Hai giả thuyết

Theo **giả thuyết dominance** (chính xác hơn là partial dominance), quần thể luôn mang nhiều alen có hại ở tần số thấp, phần lớn là lặn hoặc gần lặn, nên ở dị hợp chúng gần như bị che. Cận huyết tăng đồng hợp thêm $pqF$ và làm lộ các alen này. Theo **giả thuyết overdominance**, ở một số locus dị hợp có giá trị thích nghi cao hơn cả hai đồng hợp; cận huyết làm mất dị hợp nên giảm thích nghi, dù không có alen "xấu" nào. Tổng quan của Charlesworth và Willis (2009) kết luận rằng suy thoái cận huyết và ưu thế lai chủ yếu do đột biến lặn có hại, tức nghiêng về dominance.

| | Dominance | Overdominance |
|---|---|---|
| Nguyên nhân | Alen lặn có hại lộ ra ở đồng hợp | Mất ưu thế của dị hợp |
| Alen có hại | Có, ở tần số thấp | Có thể không có |
| Chọn lọc trong dòng cận huyết | Có thể loại dần alen có hại (purging), nên suy thoái giảm dần | Không loại được, vì tác hại đến từ trạng thái đồng hợp |

### 5.3. Bằng chứng ở quần thể tự nhiên và ở người

Keller và Waller (2002) tổng hợp các nghiên cứu phả hệ và phân tử về tác động của cận huyết ở quần thể hoang dã, chủ đề gắn liền với bảo tồn các quần thể nhỏ, nơi giao phối giữa họ hàng khó tránh.

Ở người, hôn nhân cận huyết làm tăng nguy cơ con mắc bệnh di truyền lặn trên NST thường, với mức độ phụ thuộc quan hệ họ hàng và quần thể. Bittles và Black (2010) ghi nhận tử vong ở con của anh chị em họ đời thứ nhất cao hơn khoảng 3,5% so với con của các cặp không họ hàng. Hội Chuyên gia Tư vấn Di truyền Hoa Kỳ (National Society of Genetic Counselors) khuyến nghị tư vấn và sàng lọc di truyền cho các cặp từ anh chị em họ đời thứ hai trở lên gần hơn (Bennett et al., 2002), và Hamamy (2012) hướng dẫn đưa tư vấn này vào chăm sóc ban đầu trước khi mang thai.

## 6. Alen gây chết lặn: chứng minh và mô phỏng

### 6.1. Chứng minh

Giả định: ngẫu phối, cá thể aa chết trước tuổi sinh sản, AA và Aa có sức sống như nhau, không có đột biến. Ở hợp tử, kiểu gen theo tỉ lệ $p^2 : 2pq : q^2$. Sau chọn lọc chỉ còn AA và Aa, tổng tần số $p^2 + 2pq$, và alen a chỉ còn trong Aa:

$$q_{n+1} = \frac{pq}{p^2 + 2pq} = \frac{q}{p + 2q} = \frac{q_n}{1 + q_n}.$$

Lấy nghịch đảo: $1/q_{n+1} = 1/q_n + 1$. Mỗi thế hệ $1/q$ tăng đúng 1, nên $1/q_n = 1/q_0 + n$, tức

$$q_n = \frac{q_0}{1 + n q_0}.$$

Công thức (Hartl & Clark, 2007) được kiểm tra bằng đệ quy phân số chính xác với $q_0 = 1/100$ và $n = 1$ đến 20.

### 6.2. Ý nghĩa: chọn lọc chậm dần

Muốn $q$ giảm từ $q_0$ xuống $q_0/2$ cần $1/q_n = 2/q_0$, tức $n = 1/q_0$ thế hệ. Alen có $q_0 = 0{,}5$ chỉ cần 2 thế hệ để giảm còn 0,25; alen có $q_0 = 0{,}01$ cần 100 thế hệ để giảm còn 0,005, tức khoảng 2.500 năm nếu một thế hệ người là 25 năm.

Nguyên nhân là alen hiếm gần như chỉ nằm trong dị hợp. Tỉ lệ bản sao a nằm trong thể Aa là $2pq/(2pq + 2q^2) = p$; với $q = 0{,}01$, 99% bản sao alen gây chết nằm trong người mang gen khoẻ mạnh, nơi chọn lọc không "nhìn thấy" chúng.

### 6.3. Mô phỏng Wright–Fisher

Công thức trên giả định quần thể vô hạn. Mô hình Wright–Fisher thêm yếu tố ngẫu nhiên: mỗi thế hệ, sau chọn lọc, quần thể $N$ cá thể được tạo bằng cách rút $2N$ giao tử với tần số alen a là $q/(1+q)$. Mô phỏng 400 lần lặp với $q_0 = 0{,}5$ cho kết quả sau 10 thế hệ: trung bình 0,0836 với $N = 500$, sát giá trị giải tích 0,0833; với $N = 50$, trung bình 0,0751 và alen đã mất hẳn ở 5% số lần lặp. Sau 30 thế hệ, alen mất ở 77,5% số lần lặp với $N = 50$, chỉ 0,75% với $N = 500$.

![Tần số alen lặn gây chết: lời giải giải tích (đen) và trung bình 400 lần mô phỏng Wright–Fisher với N = 500 và N = 50](/vault-assets/bv-14-di-truyen-hoc-quan-the-3-6259caeb.webp)
*Hình 3. Tần số alen lặn gây chết: lời giải giải tích (đen) và trung bình 400 lần mô phỏng Wright–Fisher với $N = 500$ và $N = 50$; dải màu chứa 95% số lần lặp. Dữ liệu mô phỏng.*

Quần thể lớn bám sát lời giải; quần thể nhỏ dao động mạnh vì phiêu bạt chồng lên chọn lọc, đúng như bảng giả định ở mục 2.2 dự báo. Khi thêm đột biến tạo lại alen a, quần thể đạt cân bằng chọn lọc – đột biến, nội dung của bài [cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/).

```python
import numpy as np

rng = np.random.default_rng(2026)
q0, G, R = 0.5, 30, 400                      # tần số ban đầu, số thế hệ, số lần lặp
for N in (500, 50):
    Q = np.empty((R, G + 1)); Q[:, 0] = q0
    for t in range(G):
        q_sel = Q[:, t] / (1 + Q[:, t])          # sau khi aa bị loại
        Q[:, t + 1] = rng.binomial(2 * N, q_sel) / (2 * N)   # rút 2N giao tử
    print(N, "q10 trung bình:", Q[:, 10].mean().round(4),
          "tỉ lệ mất alen sau 30 thế hệ:", (Q[:, 30] == 0).mean())
print("giải tích q10:", q0 / (1 + 10 * q0))
```

## 7. Cận huyết ở người và luật hôn nhân Việt Nam

Luật Hôn nhân và gia đình năm 2014 của Việt Nam cấm kết hôn giữa những người có họ trong phạm vi ba đời (Điều 5 khoản 2 điểm d; Quốc hội, 2014). Theo định nghĩa ở khoản 18 Điều 3, đó là những người cùng một gốc sinh ra: cha mẹ là đời thứ nhất; anh chị em cùng cha mẹ, cùng cha khác mẹ hoặc cùng mẹ khác cha là đời thứ hai; anh chị em con chú, con bác, con cô, con cậu, con dì là đời thứ ba. Phạm vi ba đời gồm cả đời thứ nhất, thứ hai và thứ ba.

Cách đếm này dễ nhầm với thuật ngữ di truyền học. Luật tính thế hệ gốc (cha mẹ chung) là đời thứ nhất, còn thuật ngữ "cousin" bắt đầu đếm từ thế hệ cháu. Vì vậy "đời thứ ba" theo luật chính là **anh chị em họ đời thứ nhất** (first cousins), và con của họ có $F = 1/16$ theo bảng ở mục 4.3. Cụm "trong phạm vi ba đời" bao gồm anh chị em ruột ($F$ của con 1/4) và anh chị em họ đời thứ nhất ($F$ của con 1/16), nhưng không gồm anh chị em họ đời thứ hai ($F$ của con 1/64), nhóm mà khuyến nghị tư vấn di truyền ở mục 5.3 vẫn tính đến.

## 8. Kết luận

Định luật Hardy–Weinberg là một mô hình không: nó cho biết quần thể sẽ trông thế nào nếu không có lực tiến hoá nào tác động, và giá trị của nó nằm ở việc đo độ lệch so với mô hình. Muốn đo đúng, bạn cần kiểm định thay cho đẳng thức $d \cdot r = (h/2)^2$: chi-square khi mẫu lớn, exact test khi có ô kỳ vọng nhỏ, kèm hiệu chỉnh khi kiểm định nhiều lần. Tự phối và cận huyết thì không đổi tần số alen mà dồn kiểu gen về phía đồng hợp, đo bằng hệ số $F$.

Nếu có trong tay bảng đếm kiểu gen của một locus, bạn có thể bắt đầu ngay: tính $\hat p$ và $\hat F$, chạy `hwe_exact` ở mục 3.1, rồi xem mẫu có gộp nhiều nhóm hay suy kiểu gen từ kiểu hình không trước khi kết luận. Bài tiếp theo của series, [di truyền học người và di truyền y học](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/), dùng các công cụ này cho phả hệ và tư vấn di truyền.

## Câu hỏi thường gặp

**Kiểm định chi-square cho cân bằng Hardy–Weinberg có mấy bậc tự do?** Với gen hai alen là 1 bậc tự do (3 lớp − 1 − 1 tham số ước lượng). Với gen ba alen như ABO là 3 bậc tự do (6 lớp − 1 − 2 tham số).

**Con của anh chị em họ có hệ số cận huyết bao nhiêu?** Con của anh chị em họ đời thứ nhất (con chú, con bác, con cô, con cậu, con dì) có $F = 1/16$; con của anh chị em họ đời thứ hai có $F = 1/64$.

**Vì sao luật cấm kết hôn trong phạm vi ba đời?** Phạm vi này gồm anh chị em ruột và anh chị em họ đời thứ nhất. Con của anh chị em họ đời thứ nhất có $F = 1/16$: ở mỗi locus, hai alen có xác suất 6,25% là bản sao của cùng một alen tổ tiên, nên alen lặn có hại dễ rơi vào trạng thái đồng hợp hơn. Bittles và Black (2010) ghi nhận tử vong ở con của các cặp này cao hơn khoảng 3,5% so với con của các cặp không họ hàng.

**Công thức tự phối và công thức alen gây chết là gì?** Tự phối liên tục từ quần thể có $F_0 = 0$ cho $F_n = 1 - (1/2)^n$: tỉ lệ dị hợp giảm một nửa mỗi thế hệ, tần số alen không đổi. Alen lặn gây chết giảm theo $q_n = q_0/(1 + nq_0)$; với $q_0 = 0{,}01$, cần 100 thế hệ để còn 0,005.

## Tài liệu tham khảo

Anderson, C. A., Pettersson, F. H., Clarke, G. M., Cardon, L. R., Morris, A. P., & Zondervan, K. T. (2010). Data quality control in genetic case-control association studies. *Nature Protocols, 5*(9), 1564–1573. https://doi.org/10.1038/nprot.2010.116

Bennett, R. L., Motulsky, A. G., Bittles, A., Hudgins, L., Uhrich, S., Doyle, D. L., Silvey, K., Scott, C. R., Cheng, E., McGillivray, B., Steiner, R. D., & Olson, D. (2002). Genetic counseling and screening of consanguineous couples and their offspring: Recommendations of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 11*(2), 97–119. https://doi.org/10.1023/A:1014593404915

Bittles, A. H., & Black, M. L. (2010). Consanguinity, human evolution, and complex diseases. *Proceedings of the National Academy of Sciences, 107*(Suppl. 1), 1779–1786. https://doi.org/10.1073/pnas.0906079106

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (chương trình cơ bản). Nhà xuất bản Giáo dục.

Byrska-Bishop, M., Evani, U. S., Zhao, X., Basile, A. O., Abel, H. J., Regier, A. A., Corvelo, A., Clarke, W. E., Musunuri, R., Nagulapalli, K., Fairley, S., Runnels, A., Winterkorn, L., Lowy, E., Eichler, E. E., Korbel, J. O., Lee, C., Marschall, T., Devine, S. E., … Zody, M. C. (2022). High-coverage whole-genome sequencing of the expanded 1000 Genomes Project cohort including 602 trios. *Cell, 185*(18), 3426–3440.e19. https://doi.org/10.1016/j.cell.2022.08.004

Charlesworth, D., & Willis, J. H. (2009). The genetics of inbreeding depression. *Nature Reviews Genetics, 10*(11), 783–796. https://doi.org/10.1038/nrg2664

Crow, J. F. (1999). Hardy, Weinberg and language impediments. *Genetics, 152*(3), 821–825. https://doi.org/10.1093/genetics/152.3.821

Emigh, T. H. (1980). A comparison of tests for Hardy-Weinberg equilibrium. *Biometrics, 36*(4), 627–642. https://doi.org/10.2307/2556115

Graffelman, J. (2015). Exploring diallelic genetic markers: The HardyWeinberg package. *Journal of Statistical Software, 64*(3), 1–23. https://doi.org/10.18637/jss.v064.i03

Graffelman, J. (2025). *HardyWeinberg: Statistical tests and graphics for Hardy-Weinberg equilibrium* (R package version 1.7.9) [Computer software]. CRAN. https://doi.org/10.32614/CRAN.package.HardyWeinberg

Graffelman, J., & Weir, B. S. (2016). Testing for Hardy–Weinberg equilibrium at biallelic genetic markers on the X chromosome. *Heredity, 116*(6), 558–568. https://doi.org/10.1038/hdy.2016.20

Guo, S. W., & Thompson, E. A. (1992). Performing the exact test of Hardy-Weinberg proportion for multiple alleles. *Biometrics, 48*(2), 361–372. https://doi.org/10.2307/2532296

Hamamy, H. (2012). Consanguineous marriages: Preconception consultation in primary health care settings. *Journal of Community Genetics, 3*(3), 185–192. https://doi.org/10.1007/s12687-011-0072-y

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hartl, D. L., & Clark, A. G. (2007). *Principles of population genetics* (4th ed.). Sinauer Associates.

Indira Gandhi National Open University. (n.d.-a). *BBCCT-121 Concepts in genetics, Block 4: Genetic basis of evolution*. IGNOU.

Indira Gandhi National Open University. (n.d.-b). *BBCCL-122 Concepts in genetics: Laboratory*. IGNOU.

Keller, L. F., & Waller, D. M. (2002). Inbreeding effects in wild populations. *Trends in Ecology & Evolution, 17*(5), 230–241. https://doi.org/10.1016/S0169-5347(02)02489-8

Mourant, A. E., Kopeć, A. C., & Domaniewska-Sobczak, K. (1976). *The distribution of the human blood groups and other polymorphisms* (2nd ed.). Oxford University Press.

Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A. R., Bender, D., Maller, J., Sklar, P., de Bakker, P. I. W., Daly, M. J., & Sham, P. C. (2007). PLINK: A tool set for whole-genome association and population-based linkage analyses. *American Journal of Human Genetics, 81*(3), 559–575. https://doi.org/10.1086/519795

Quốc hội. (2014). *Luật Hôn nhân và gia đình* (Luật số 52/2014/QH13). Cơ sở dữ liệu quốc gia về pháp luật. https://vbpl.vn/van-ban/chi-tiet/luat-hon-nhan-va-gia-dinh-so-52-2014-qh13--36870

Stern, C. (1943). The Hardy-Weinberg law. *Science, 97*(2510), 137–138. https://doi.org/10.1126/science.97.2510.137

Turner, S., Armstrong, L. L., Bradford, Y., Carlson, C. S., Crawford, D. C., Crenshaw, A. T., de Andrade, M., Doheny, K. F., Haines, J. L., Hayes, G., Jarvik, G., Jiang, L., Kullo, I. J., Li, R., Ling, H., Manolio, T. A., Matsumoto, M., McCarty, C. A., McDavid, A. N., … Ritchie, M. D. (2011). Quality control procedures for genome-wide association studies. *Current Protocols in Human Genetics, 68*(1), Unit 1.19. https://doi.org/10.1002/0471142905.hg0119s68

Wigginton, J. E., Cutler, D. J., & Abecasis, G. R. (2005). A note on exact tests of Hardy-Weinberg equilibrium. *American Journal of Human Genetics, 76*(5), 887–893. https://doi.org/10.1086/429864

Wright, S. (1922). Coefficients of inbreeding and relationship. *The American Naturalist, 56*(645), 330–338. https://doi.org/10.1086/279872
