---
title: >-
  Nguyên phân, giảm phân và bài tập giao tử: chứng minh công thức bằng toán tổ
  hợp
type: article
tags:
  - article
  - biology
  - genetics
  - meiosis
  - combinatorics
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Nguyên phân, giảm phân
  và bài tập giao tử.md
url: /blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/
topic: biology
updated: '2026-12-04'
date: '2026-12-04'
status: draft
order: 8
translationUrl: /en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/
translationTitle: 'Mitosis, Meiosis, and Gamete Problems: Proving the Formulas with Combinatorics'
description: >-
  Chứng minh công thức nguyên phân, giảm phân, số loại giao tử, tần số hoán vị
  gen và lệch bội bằng toán tổ hợp, kèm giả định và mã Python kiểm chứng.
isIndex: false
---
Mọi công thức "bài tập giao tử" của chương nguyên phân, giảm phân đều suy ra được từ bốn quy tắc đếm (quy tắc nhân, quy tắc cộng, tổ hợp $C_n^m$, đếm cặp không thứ tự) áp lên một mô hình giảm phân đơn giản. Ví dụ, 1000 tế bào sinh tinh $\frac{AB}{ab}$ có 300 tế bào xảy ra trao đổi chéo thì tần số hoán vị gen là 15%, không phải 30%, vì mỗi tế bào có trao đổi chéo chỉ cho một nửa số giao tử hoán vị. Bài này chứng minh hơn 15 công thức, từ $a \cdot 2^k$, $a \cdot 2n(2^k-1)$, $C_n^m(1/2)^n$, $f = y/2x$, $(n+1)\cdot 2^n$ đến $3^{n-1}\cdot 2n$, chỉ ra giả định nằm sau từng công thức và kiểm lại bằng mô phỏng Monte Carlo. Bạn cần nền xác suất cơ bản; bài hợp với học sinh chuyên Sinh và sinh viên học Di truyền học.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- **Nguyên phân** $k$ lần từ $a$ tế bào cho $a \cdot 2^k$ tế bào, cần $a(2^k-1)$ lần phân bào và $a \cdot 2n(2^k-1)$ NST từ môi trường; cộng thêm giảm phân thì tổng là $a \cdot 2n(2^{k+1}-1)$.
- **Phân li độc lập**: tỉ lệ giao tử có $m$ alen trội trong $n$ cặp dị hợp là phân phối nhị thức $C_n^m(1/2)^n$.
- **Hoán vị gen**: $f = y/(2x)$, và $f$ không vượt 50% dù có bao nhiêu trao đổi chéo; khoảng cách bản đồ thì có thể vượt 50 cM.
- **Lệch bội**: số kiểu gen thể một, thể ba, thể không, thể bốn là $3^{n-1}$ nhân $2n$, $4n$, $n$, $5n$.

</div>

## 1. Nguyên phân, giảm phân và các đại lượng cần đếm

Bài tập giao tử chỉ đếm ba đại lượng: số nhiễm sắc thể (NST), số tâm động (centromere) và số chromatid. Cả ba đổi theo từng kì phân bào. Lẫn ba thứ này là cách đọc sai đề nhanh nhất.

### 1.1. NST đơn, NST kép và cặp tương đồng

![NST kép và cặp NST tương đồng](/vault-assets/hinh-nst-kep-va-cap-nst-tuong-dong-55a7e6a3.svg)

Một **NST đơn** là một phân tử DNA mạch kép gắn protein, có một tâm động. Nhân đôi ở pha S xong, nó thành **NST kép** gồm hai **chromatid chị em** (sister chromatids) dính nhau ở tâm động, và vẫn tính là một NST vì chỉ có một tâm động. Tế bào lưỡng bội (2n) có $n$ **cặp tương đồng** (homologous pair), mỗi cặp một chiếc từ bố, một chiếc từ mẹ, cùng hình dạng và trình tự gen. Vị trí của gen trên NST là **locus**; hai chiếc mang cùng alen (AA, aa) thì **đồng hợp**, khác alen (Aa) thì **dị hợp**.

### 1.2. Nguyên phân

![Các kì nguyên phân](/vault-assets/hinh-cac-ki-nguyen-phan-a2bc8eb5.svg)

Theo SGK Sinh học 10, chu kì tế bào gồm kì trung gian và quá trình nguyên phân; NST nhân đôi ở pha S của kì trung gian (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.-a). Ở tế bào động vật, trung thể cũng nhân đôi trong kì trung gian, rồi sang **kì đầu** mới tách nhau đi về hai cực, kéo theo thoi phân bào; màng nhân và nhân con biến mất. **Kì giữa**: NST kép co xoắn cực đại, xếp một hàng trên mặt phẳng xích đạo. **Kì sau**: hai chromatid chị em tách ở tâm động thành hai NST đơn, đi về hai cực. **Kì cuối**: màng nhân tái lập, tế bào chất phân chia (Bộ GD&ĐT, n.d.-a). Kết quả là hai tế bào 2n có bộ NST giống hệt nhau. Về trung thể, xem [Tế bào chất, bào quan và nhân tế bào](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

### 1.3. Giảm phân I và giảm phân II

Giảm phân gồm hai lần phân bào liên tiếp nhưng NST chỉ nhân đôi một lần, nên từ một tế bào 2n tạo ra bốn tế bào con mang n NST (Bộ GD&ĐT, n.d.-a). Ở **kì đầu I**, hai NST kép của từng cặp tương đồng bắt đôi (tiếp hợp) dọc chiều dài, và trao đổi chéo (crossing over) có thể xảy ra giữa các chromatid không chị em. **Kì giữa I**: các cặp tương đồng xếp thành hai hàng trên mặt phẳng xích đạo. **Kì sau I**: hai NST kép của mỗi cặp đi về hai cực, số NST giảm một nửa ở đây. Petronczki et al. (2003) coi tái tổ hợp giữa NST tương đồng và việc chromatid chị em cùng về một cực ở lần phân bào thứ nhất là những khác biệt cốt lõi giữa giảm phân và nguyên phân. **Giảm phân II** giống nguyên phân nhưng không có nhân đôi NST trước đó.

Từ mô hình này, ba giả định sẽ dùng xuyên suốt bài: (1) NST nhân đôi đúng một lần trước mỗi lần nguyên phân và một lần trước cả quá trình giảm phân; (2) các cặp NST khác nhau xếp hàng và phân li độc lập ở kì giữa I; (3) mỗi trao đổi chéo chỉ liên quan 2 trong 4 chromatid của một cặp tương đồng.

### 1.4. Bảng biến đổi số NST, tâm động và chromatid

Quy tắc đọc bảng: số tâm động luôn bằng số NST; số chromatid bằng hai lần số NST kép và quy ước bằng 0 khi NST ở trạng thái đơn. Kì cuối tính cho mỗi tế bào con.

**Bảng 1. Số NST, tâm động và chromatid trong một tế bào qua các kì (tế bào 2n)**

| Giai đoạn | Kì | Số NST | Số tâm động | Số chromatid |
|---|---|---|---|---|
| Kì trung gian | G1 | 2n đơn | 2n | 0 |
| | Sau pha S (G2) | 2n kép | 2n | 4n |
| Nguyên phân | Đầu | 2n kép | 2n | 4n |
| | Giữa | 2n kép | 2n | 4n |
| | Sau | 4n đơn | 4n | 0 |
| | Cuối (mỗi tế bào con) | 2n đơn | 2n | 0 |
| Giảm phân I | Đầu | 2n kép | 2n | 4n |
| | Giữa | 2n kép | 2n | 4n |
| | Sau | 2n kép | 2n | 4n |
| | Cuối (mỗi tế bào con) | n kép | n | 2n |
| Giảm phân II | Đầu | n kép | n | 2n |
| | Giữa | n kép | n | 2n |
| | Sau | 2n đơn | 2n | 0 |
| | Cuối (mỗi tế bào con) | n đơn | n | 0 |

Hai dòng đáng nhớ là kì sau nguyên phân (4n đơn, vì chromatid đã tách) và kì sau I (vẫn 2n kép, vì chỉ cặp tương đồng tách chứ chromatid chưa tách).

### 1.5. Tạo giao tử ở động vật

**Hình 1. Ba vùng của tuyến sinh dục và sản phẩm giảm phân**

```mermaid
flowchart TB
    A["Vùng sinh sản<br/>tế bào sinh dục sơ khai 2n<br/>nguyên phân nhiều lần"] --> B["Vùng sinh trưởng<br/>tế bào sinh dục chín 2n"]
    B -- giảm phân --> C["Vùng chín"]
    C --> D["Tế bào sinh tinh<br/>→ 4 tinh trùng n"]
    C --> E["Tế bào sinh trứng<br/>→ 1 trứng n + 3 thể cực n"]
```

Tế bào sinh dục sơ khai nguyên phân nhiều lần ở vùng sinh sản, lớn lên thành tế bào sinh dục chín ở vùng sinh trưởng, rồi giảm phân ở vùng chín. Theo mô hình chuẩn, một tế bào sinh tinh cho bốn tinh trùng, một tế bào sinh trứng cho một trứng và ba thể cực; các công thức đếm giao tử ở mục 3 dựa trên mô hình này. Số sản phẩm chưa phải khác biệt duy nhất giữa hai giới. Hunt và Hassold (2002) cho thấy giảm phân ở nữ kéo dài, bị gián đoạn và kiểm soát lỗi kém chặt hơn ở nam. Đó là một lí do khiến lỗi phân li NST ở người chủ yếu bắt nguồn từ noãn (mục 6).

## 2. Bốn công cụ đếm dùng cho mọi dạng bài

**Quy tắc nhân.** Việc gồm hai bước độc lập, bước một $p$ cách, bước hai $q$ cách, thì có $p \cdot q$ cách. Các cặp NST phân li độc lập, nên số loại giao tử của cả bộ NST là tích số loại của từng cặp. Mọi lũy thừa $2^n$, $4^k$, $3^{n-1}$ trong bài đến từ đây.

**Quy tắc cộng.** Các trường hợp loại trừ nhau thì số cách là tổng số cách của từng trường hợp. Ví dụ ở mục 5: "trao đổi chéo ở cặp 1", …, "ở cặp n" là $n$ trường hợp rời nhau.

**Tổ hợp và phân phối nhị thức.** Số cách chọn $m$ phần tử từ $n$ là $C_n^m = \frac{n!}{m!(n-m)!}$. Nếu $n$ phép thử độc lập, mỗi phép thử "thành công" với xác suất $p$, thì xác suất có đúng $m$ lần thành công là $C_n^m p^m (1-p)^{n-m}$ (Feller, 1968). Bài [Probability](/blog/probability-biology/) trình bày kĩ hơn về xác suất cơ bản.

**Đếm cặp không thứ tự.** Một kiểu gen lưỡng bội là một cặp giao tử không phân biệt thứ tự (AB từ mẹ, ab từ bố cho cùng kiểu gen với chiều ngược lại). Từ $G$ loại giao tử có $G$ kiểu gen đồng hợp và $C_G^2$ kiểu gen dị hợp, tổng $G(G+1)/2$. Còn số tổ hợp giao tử, tính theo cặp có thứ tự (đực × cái), là tích số loại giao tử đực và cái.

Mọi đề đếm ở một trong ba mức, và nhầm mức là lỗi phổ biến nhất: **một tế bào** (một tế bào sinh tinh cho tối đa 4 giao tử), **một cơ thể** (rất nhiều tế bào, mỗi tế bào một cách xếp NST), **một quần thể** (mọi kiểu gen có thể có của loài).

## 3. Đếm tế bào, NST và thoi phân bào

Xét $a$ tế bào 2n cùng nguyên phân $k$ lần.

**Số tế bào con: $a \cdot 2^k$.** Mỗi lần nguyên phân, số tế bào gấp đôi; quy nạp từ $a$ tế bào ban đầu cho $a \cdot 2^k$. Giả định: mọi tế bào đều phân chia, đồng bộ, không tế bào nào chết. Phân cắt phôi sớm (xem [Sự phát triển phôi sớm ở chim](/blog/su-phat-trien-phoi-som-o-chim/)) gần với giả định này.

**Số thoi phân bào: $a(2^k-1)$.** Vẽ quá trình như cây nhị phân: tế bào ban đầu là gốc, mỗi lần phân bào là một nút có hai con. Cây nhị phân đầy đủ có $2^k$ lá thì có $1 + 2 + \dots + 2^{k-1} = 2^k - 1$ nút trong. Mỗi lần phân bào cần một thoi, nên $a$ cây cần $a(2^k-1)$ thoi.

**Số NST môi trường cung cấp: $a \cdot 2n(2^k-1)$.** Có hai cách chứng minh. Cách một: cuối cùng có $a \cdot 2^k$ tế bào, mỗi tế bào 2n NST, tổng $a \cdot 2n \cdot 2^k$; trừ đi $a \cdot 2n$ NST có sẵn từ đầu. Cách hai: mỗi lần phân bào cần nhân đôi 2n NST, tức lấy thêm 2n NST từ môi trường, và có $a(2^k-1)$ lần phân bào.

**Số giao tử.** Nếu $a \cdot 2^k$ tế bào con đều thành tế bào sinh dục chín và giảm phân, số tế bào con đơn bội là $4 \cdot a \cdot 2^k$. Ở con đực đó là $4a \cdot 2^k$ tinh trùng; ở con cái là $a \cdot 2^k$ trứng và $3a \cdot 2^k$ thể cực.

**Tổng NST môi trường cho cả nguyên phân và giảm phân: $a \cdot 2n(2^{k+1}-1)$.** Giảm phân chỉ nhân đôi NST một lần, nên $a \cdot 2^k$ tế bào sinh dục chín cần thêm $a \cdot 2^k \cdot 2n$ NST. Cộng với phần nguyên phân: $a \cdot 2n(2^k - 1) + a \cdot 2n \cdot 2^k = a \cdot 2n(2^{k+1}-1)$.

<div class="callout callout-warning">
<p class="callout-title">"NST mới hoàn toàn" khác "NST môi trường cung cấp"</p>

DNA nhân đôi theo nguyên tắc bán bảo toàn (xem [Nhân đôi DNA, phiên mã và dịch mã](/blog/nhan-doi-dna-phien-ma-va-dich-ma/)). $a \cdot 2n$ NST ban đầu có tổng cộng $2 \cdot a \cdot 2n$ mạch DNA cũ, và các mạch này nằm rải trong đúng $2 \cdot a \cdot 2n$ NST ở thế hệ cuối. Vậy số NST được tạo hoàn toàn từ nguyên liệu mới là $a \cdot 2n \cdot 2^k - 2 \cdot a \cdot 2n = a \cdot 2n(2^k - 2)$, với $k \ge 1$.

</div>

Đoạn mã dưới đây mô phỏng cây phân bào. Khi xác suất chết bằng 0, kết quả trùng công thức; khi có tế bào chết, công thức chỉ còn là giá trị tối đa.

```python
import numpy as np

def cay_phan_bao(a, k, bo_2n, p_chet=0.0, rng=None):
    """a tế bào nguyên phân k lần; mỗi lần, mỗi tế bào chết với xác suất p_chet."""
    rng = rng or np.random.default_rng()
    so_te_bao, so_lan_phan_bao = a, 0
    for _ in range(k):
        con_song = rng.binomial(so_te_bao, 1 - p_chet)
        so_lan_phan_bao += con_song          # mỗi lần phân bào cần một thoi
        so_te_bao = 2 * con_song
    nst_moi_truong = so_te_bao * bo_2n - a * bo_2n
    return so_te_bao, so_lan_phan_bao, nst_moi_truong

rng = np.random.default_rng(2026)
print(cay_phan_bao(3, 4, 8, rng=rng))                      # so với 3·2^4, 3(2^4−1), 3·8(2^4−1)
mo_phong = [cay_phan_bao(3, 4, 8, p_chet=0.1, rng=rng)[0] for _ in range(10_000)]
print(np.mean(mo_phong), max(mo_phong))
```

Với $a = 3$, $k = 4$, $2n = 8$, mã in `(48, 45, 360)`, đúng bằng $3 \cdot 2^4$, $3(2^4-1)$ và $3 \cdot 8(2^4-1)$. Khi mỗi tế bào có 10% khả năng chết ở mỗi lượt, trung bình 10 000 lần chạy chỉ còn khoảng 31,6 tế bào, và không lần nào vượt 48.

## 4. Giao tử khi các gen phân li độc lập

### 4.1. Số loại giao tử ở ba mức

Xét một cơ thể dị hợp $n$ cặp gen nằm trên $n$ cặp NST khác nhau, không có trao đổi chéo. **Một tế bào sinh tinh** chỉ cho đúng 2 loại giao tử, dù $n$ lớn bao nhiêu: ở kì giữa I nó chọn một cách sắp xếp, và bốn tinh trùng là hai cặp giống nhau. **Một cơ thể** có nhiều tế bào sinh tinh, mỗi tế bào có thể xếp khác, nên theo quy tắc nhân có tối đa $2^n$ loại giao tử. **Ở mức quần thể**, nếu mỗi gen có $k$ alen thì loài có thể có $k^n$ loại giao tử.

Hệ quả: cần ít nhất $2^{n-1}$ tế bào sinh tinh mới có thể tạo đủ $2^n$ loại giao tử.

### 4.2. Tỉ lệ giao tử có $m$ alen trội

Mỗi cặp Aa cho giao tử mang alen trội với xác suất 1/2. Với $n$ cặp phân li độc lập, số alen trội trong một giao tử là tổng của $n$ phép thử độc lập, mỗi phép thử thành công với xác suất 1/2. Theo phân phối nhị thức, tỉ lệ giao tử có đúng $m$ alen trội là

$$P(m) = C_n^m \left(\tfrac{1}{2}\right)^m \left(\tfrac{1}{2}\right)^{n-m} = \frac{C_n^m}{2^n}.$$

Mọi thứ dựa vào điều kiện "các gen nằm trên các cặp NST khác nhau". Hai gen liên kết thì hai phép thử không còn độc lập, phân phối nhị thức sai. Sai lệch đó dẫn Morgan (1911) tới khái niệm liên kết gen (mục 5).

```python
import math
import numpy as np
from scipy import stats

rng = np.random.default_rng(2026)
n, N = 5, 200_000
# mỗi cặp gen dị hợp cho alen trội với xác suất 1/2, độc lập giữa các cặp
so_alen_troi = rng.integers(0, 2, size=(N, n)).sum(axis=1)
quan_sat = np.bincount(so_alen_troi, minlength=n + 1)
li_thuyet = np.array([math.comb(n, m) / 2**n for m in range(n + 1)])
print((quan_sat / N).round(4))
print(li_thuyet.round(4))
print(stats.chisquare(quan_sat, li_thuyet * N))
```

![Tỉ lệ giao tử có m alen trội khi n = 5: cột là 200 000 giao tử mô phỏng (seed 2026), điểm đỏ là C_5^m/2^5](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-1-9a4311e1.webp)

*Hình 2. Tỉ lệ giao tử có $m$ alen trội khi $n = 5$: cột là 200 000 giao tử mô phỏng (seed 2026), điểm đỏ là $C_5^m/2^5$.*

Với 200 000 giao tử, tỉ lệ mô phỏng lệch khỏi lí thuyết tối đa khoảng 0,001; kiểm định chi-square cho $\chi^2 \approx 2{,}67$, $p \approx 0{,}75$, tức không có bằng chứng mô phỏng khác lí thuyết.

### 4.3. Tỉ lệ giao tử theo cách sắp xếp NST ở kì giữa I

Xét $x$ tế bào sinh tinh AaBb, hai gen trên hai cặp NST khác nhau. Ở kì giữa I, mỗi tế bào có hai cách xếp: A cùng phía với B (cho 2 AB + 2 ab) hoặc A cùng phía với b (cho 2 Ab + 2 aB). Nếu $y$ tế bào xếp theo cách thứ hai thì

$$AB : ab : Ab : aB = 2(x-y) : 2(x-y) : 2y : 2y.$$

Ví dụ, 5 tế bào có 2 tế bào xếp theo cách thứ hai cho 6 AB : 6 ab : 4 Ab : 4 aB, tức 3 : 3 : 2 : 2. Khi $x$ lớn và cách xếp ngẫu nhiên, $y/x \to 1/2$, tỉ lệ tiến về 1 : 1 : 1 : 1. Một tế bào duy nhất chỉ cho 1 : 1 : 0 : 0 hoặc 0 : 0 : 1 : 1.

### 4.4. Tỉ lệ đời con có $k$ alen trội

Phép lai giữa mẹ dị hợp $n_1$ cặp và bố dị hợp $n_2$ cặp (các gen phân li độc lập). Ở mỗi locus mà bố hoặc mẹ đồng hợp, alen người đó truyền cho con là cố định, nên đóng góp một số alen trội không đổi. Chỉ $n_1 + n_2$ "phép thử" từ các cặp dị hợp là ngẫu nhiên. Vì vậy:

1. Đếm số alen trội cố định mà mọi đời con đều có, gọi là $t$.
2. Đặt $m = n_1 + n_2$.
3. Tỉ lệ đời con có tổng $K$ alen trội là $\dfrac{C_m^{K-t}}{2^{n_1} \cdot 2^{n_2}} = \dfrac{C_m^{K-t}}{2^m}$.

Lỗi hay gặp là tính $m$ bằng "tổng alen của con trừ alen trội có sẵn". Cách này chỉ đúng khi trừ **mọi** alen cố định, cả trội lẫn lặn. Ví dụ AaBb × Aabb: $n_1 = 2$, $n_2 = 1$, $m = 3$. Đời con có 4 alen, trong đó alen b từ bố cố định; chỉ trừ alen trội cố định (không có) sẽ ra $m = 4$, sai.

```python
import itertools, math
from collections import Counter

me = [("A", "a"), ("B", "b")]     # AaBb: n1 = 2 cặp dị hợp
bo = [("A", "a"), ("b", "b")]     # Aabb: n2 = 1 cặp dị hợp
dem = Counter()
for gm in itertools.product(*me):
    for gb in itertools.product(*bo):
        dem[sum(alen.isupper() for alen in gm + gb)] += 1
tong = sum(dem.values())
print({k: f"{v}/{tong}" for k, v in sorted(dem.items())})
print([f"{math.comb(3, k)}/8" for k in range(4)])          # m = n1 + n2 = 3
```

Liệt kê đủ 16 tổ hợp giao tử cho tỉ lệ đời con có 0, 1, 2, 3 alen trội là 2/16, 6/16, 6/16, 2/16, tức 1/8, 3/8, 3/8, 1/8, đúng với $C_3^K/2^3$. Công thức với $m = 4$ cho tổng các tỉ lệ bằng 2, một dấu hiệu sai dễ thấy.

## 5. Liên kết và hoán vị gen

Mục 4 giả định mỗi gen nằm trên một cặp NST riêng. Hai gen trên cùng một NST thì có xu hướng đi cùng nhau, chỉ tách ra nhờ trao đổi chéo. Mọi công thức có trao đổi chéo dựa trên một hình ảnh: cặp tương đồng kép có bốn chromatid, mỗi trao đổi chéo nối chéo hai trong bốn chromatid đó.

### 5.1. Mô hình bốn chromatid

![Trao đổi chéo tạo giao tử hoán vị](/vault-assets/hinh-trao-doi-cheo-tao-giao-tu-hoan-vi-27bf41b0.svg)

Xét một tế bào sinh tinh $\frac{AB}{ab}$. Sau pha S, cặp tương đồng có hai chromatid AB và hai chromatid ab. Không có trao đổi chéo giữa hai locus thì bốn tinh trùng là 2 AB + 2 ab, đều là **giao tử liên kết**. Có đúng một trao đổi chéo, nó nối một chromatid AB với một chromatid ab thành Ab và aB; hai chromatid còn lại giữ nguyên. Bốn tinh trùng là 1 AB : 1 ab : 1 Ab : 1 aB, mỗi loại 25%, trong đó Ab và aB là **giao tử hoán vị**.

Hình ảnh này có bằng chứng tế bào học. Creighton và McClintock (1931) dùng ở ngô một NST mang dấu hiệu thấy được dưới kính hiển vi và chỉ ra rằng giao tử hoán vị về gen đi kèm trao đổi đoạn NST nhìn thấy được.

### 5.2. Tần số hoán vị từ số tế bào: $f = y/(2x)$

Có $x$ tế bào sinh tinh $\frac{AB}{ab}$ giảm phân, trong đó $y$ tế bào có một trao đổi chéo giữa A và B. $x - y$ tế bào không trao đổi chéo cho $4(x-y)$ giao tử liên kết; $y$ tế bào trao đổi chéo cho $2y$ giao tử liên kết và $2y$ giao tử hoán vị. Do đó

$$AB = ab = 2(x-y) + y = 2x - y, \qquad Ab = aB = y,$$

$$f = \frac{Ab + aB}{4x} = \frac{2y}{4x} = \frac{y}{2x}.$$

Đó là lời giải câu đố mở bài: $x = 1000$, $y = 300$ cho $f = 300/2000 = 15\%$. Nói cách khác: nếu $p\%$ số tế bào có trao đổi chéo giữa hai locus thì $f = p/2\ \%$. Công thức ngầm giả định mỗi tế bào có trao đổi chéo chỉ có **đúng một** trao đổi chéo giữa hai locus. Với trao đổi chéo kép, một số chromatid đổi phe hai lần, quay về kiểu liên kết, và công thức sai.

### 5.3. Vì sao tần số hoán vị không vượt 50%

SGK Sinh học 12 phát biểu tần số hoán vị gen nằm trong khoảng 0–50% (Bộ GD&ĐT, n.d.-b). Với một trao đổi chéo, lí do đã rõ ở mục 5.2: kể cả khi mọi tế bào đều trao đổi chéo ($y = x$), $f = x/2x = 50\%$. Khó hơn là trường hợp nhiều trao đổi chéo.

Xét hai trao đổi chéo giữa hai locus, mỗi lần chọn ngẫu nhiên một chromatid của mỗi NST tương đồng, có ba kiểu: hai lần cùng hai chromatid (kiểu 2 sợi, xác suất 1/4) cho 0 giao tử hoán vị; hai lần chung đúng một chromatid (kiểu 3 sợi, xác suất 1/2) cho 2 trong 4; hai lần dùng bốn chromatid khác nhau (kiểu 4 sợi, xác suất 1/4) cho 4 trong 4. Trung bình: $\frac14 \cdot 0 + \frac12 \cdot \frac12 + \frac14 \cdot 1 = \frac12$.

Lập luận tổng quát còn gọn hơn. Theo dõi một chromatid bất kì: nó là hoán vị khi số trao đổi chéo liên quan đến nó là số lẻ. Mỗi trao đổi chéo liên quan đến nó với xác suất 1/2, độc lập giữa các lần, nên với $j \ge 1$ trao đổi chéo, xác suất số lần liên quan là lẻ đúng bằng 1/2. Vậy

$$r = \tfrac12 \cdot P(\text{có ít nhất một trao đổi chéo giữa hai locus}) \le \tfrac12.$$

Giả định ẩn của lập luận là không có nhiễu chromatid: việc chọn chromatid ở lần trao đổi chéo sau không phụ thuộc lần trước.

### 5.4. Số loại giao tử tối đa: bảng $2^k$, $4^k$, $6^k$, $8^k$

Xét một cơ thể có $k$ cặp NST, mỗi cặp dị hợp ở các locus quanh điểm trao đổi chéo. Với một cặp NST, đếm số loại NST có thể vào giao tử, rồi nhân qua $k$ cặp.

| Trường hợp (mỗi cặp NST) | Loại NST của một cặp | Số loại giao tử ($k$ cặp) |
|---|---|---|
| Không trao đổi chéo | 2 liên kết | $2^k$ |
| Trao đổi chéo tại 1 điểm | 2 liên kết + 2 hoán vị | $4^k$ |
| Trao đổi chéo tại 2 điểm, không cùng lúc | 2 + 2 (điểm 1) + 2 (điểm 2) | $6^k$ |
| Trao đổi chéo tại 2 điểm, có cả trao đổi chéo kép | 2 + 2 + 2 + 2 (kép) | $8^k$ |

Ví dụ, cơ thể $\frac{AB}{ab}\frac{DE}{de}$ có trao đổi chéo tại một điểm ở cả hai cặp cho tối đa $4^2 = 16$ loại giao tử: 4 loại liên kết hoàn toàn, 8 loại hoán vị ở một cặp, 4 loại hoán vị ở cả hai cặp. Ba điều kiện hay bị bỏ qua. Đây là số tối đa của **cả cơ thể**, không phải một tế bào. "Không cùng lúc" nghĩa là không tế bào nào trao đổi chéo ở cả hai điểm. Và phải đủ locus dị hợp: một điểm trao đổi chéo cần ít nhất hai locus dị hợp hai bên, hai điểm cần ít nhất ba.

### 5.5. Khi mỗi tế bào chỉ trao đổi chéo ở một cặp: $(n+1)\cdot 2^n$

Cơ thể 2n có $n$ cặp NST, hoán vị có thể xảy ra ở mọi cặp, nhưng mỗi tế bào chỉ trao đổi chéo ở đúng một cặp, tại một điểm. Giao tử liên kết hoàn toàn có $2^n$ loại. Giao tử có NST hoán vị ở cặp $i$: cặp $i$ có 2 loại hoán vị, $n-1$ cặp còn lại mỗi cặp 2 loại, nên có $2 \cdot 2^{n-1} = 2^n$ loại. Các trường hợp "cặp 1", …, "cặp n" loại trừ nhau, nên theo quy tắc cộng:

$$2^n + n \cdot 2^n = (n+1)\cdot 2^n.$$

Nếu đề cho trao đổi chéo đơn ở $x$ cặp xác định và cho phép nhiều cặp trao đổi chéo trong cùng một tế bào, quy tắc nhân cho $4^x \cdot 2^{n-x}$ loại. Với $n = 4$: "mỗi tế bào một cặp, cặp nào cũng được" cho $5 \cdot 16 = 80$ loại; "2 cặp xác định, có thể cùng lúc" cho $4^2 \cdot 2^2 = 64$ loại. Hai đề, hai mô hình, hai đáp số.

```python
import itertools

def giao_tu_moi_te_bao_mot_cap(n):
    """Mỗi cặp NST có 2 NST gốc (P0, P1); TĐC ở cặp i thêm 2 loại hoán vị (R0, R1)."""
    loai = set(itertools.product(["P0", "P1"], repeat=n))
    for i in range(n):
        for goc in itertools.product(["P0", "P1"], repeat=n):
            for r in ["R0", "R1"]:
                g = list(goc); g[i] = r; loai.add(tuple(g))
    return len(loai)

def kieu_gen_lech_boi(n, c):
    """n cặp NST, mỗi cặp 1 gen 2 alen; một cặp có c bản sao, các cặp khác 2 bản sao.
    Kiểu gen của một cặp được xác định bởi số alen A."""
    tap = set()
    for i in range(n):
        lua_chon = [range(3)] * n
        lua_chon[i] = range(c + 1)
        tap |= {(i,) + t for t in itertools.product(*lua_chon)}
    return len(tap)

for n in range(1, 6):
    print(n, giao_tu_moi_te_bao_mot_cap(n), (n + 1) * 2**n,
          [kieu_gen_lech_boi(n, c) for c in (1, 3, 0, 4)],
          [3**(n - 1) * h for h in (2 * n, 4 * n, n, 5 * n)])
```

Liệt kê đầy đủ với $n = 1$ đến 5 cho 4, 12, 32, 80, 192 loại giao tử, trùng $(n+1)\cdot 2^n$. Hàm thứ hai dùng ở mục 6.

### 5.6. Nhiều gen trên một cặp NST

Trên một cặp NST có $n$ gen, mỗi gen hai alen. Ở mức quần thể, mỗi NST là một tổ hợp alen (haplotype), có $2^n$ loại. Số kiểu gen đồng hợp là $2^n$ (hai NST giống nhau). Số kiểu gen dị hợp ở đúng $m$ cặp gen ($m \ge 1$): chọn $m$ locus khác nhau ($C_n^m$ cách), chọn alen chung ở $n - m$ locus còn lại ($2^{n-m}$ cách), chọn alen ở $m$ locus khác nhau cho NST thứ nhất ($2^m$ cách), NST thứ hai bị xác định; chia 2 vì cặp không thứ tự. Kết quả:

$$C_n^m \cdot 2^{n-m} \cdot 2^{m-1} = C_n^m \cdot 2^{n-1}.$$

Tổng số kiểu gen $= 2^n + 2^{n-1}(2^n - 1) = 2^{n-1}(2^n+1)$, đúng bằng $G(G+1)/2$ với $G = 2^n$. Liệt kê với $n = 1$ đến 5 cho 3, 10, 36, 136, 528 kiểu gen.

### 5.7. Liên kết hoàn toàn kèm tương tác gen

Một dạng bài quen thuộc: P tự thụ, tính trạng thứ nhất do Aa quy định, tính trạng thứ hai do Bb và Dd tương tác. Nếu F1 có kiểu hình A-B-D- chiếm 9/16 thì P là $\frac{AB}{ab}$Dd (hoặc $\frac{AD}{ad}$Bb); nếu A-B-D- chiếm 3/8 thì P là $\frac{Ab}{aB}$Dd (hoặc $\frac{Ad}{aD}$Bb). Hai con số này chỉ đúng khi **liên kết hoàn toàn** ($f = 0$).

Chứng minh: với hai gen liên kết, tỉ lệ A-B- ở đời con của P dị hợp hai cặp tự thụ luôn bằng $1/2 + $ tỉ lệ aabb. Nếu hoán vị xảy ra ở cả hai giới với tần số $f$, giao tử ab chiếm $(1-f)/2$ khi P dị hợp đều và $f/2$ khi P dị hợp chéo. Nhân với tỉ lệ D- bằng 3/4:

$$\text{A-B-D-}_{\text{đều}} = \left[\tfrac12 + \left(\tfrac{1-f}{2}\right)^2\right]\cdot\tfrac34, \qquad \text{A-B-D-}_{\text{chéo}} = \left[\tfrac12 + \left(\tfrac{f}{2}\right)^2\right]\cdot\tfrac34.$$

Với $f = 0$: 9/16 và 3/8. Với $f = 0{,}2$: 0,495 và 0,3825. Khi $f \to 0{,}5$, cả hai đường gặp nhau ở $(1/2 + 1/16)\cdot 3/4 = 27/64$, tức trường hợp phân li độc lập.

![Tỉ lệ A-B-D- ở F1 theo tần số hoán vị f](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-2-68e2b58d.webp)

*Hình 3. Tỉ lệ A-B-D- ở F1 theo tần số hoán vị $f$; đường chấm là 9/16 và 3/8.*

Xem thêm [Tương tác gen](/blog/tuong-tac-gen/) và [Liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/).

### 5.8. Từ tần số hoán vị đến khoảng cách bản đồ

Morgan (1911) cho rằng các gen đi cùng nhau trong phép lai vì chúng nằm gần nhau trên một NST. Sturtevant (1913) dùng tần số tái tổ hợp giữa sáu gen liên kết X ở ruồi giấm để xếp chúng thành một hàng, bản đồ di truyền đầu tiên. Đơn vị bản đồ là centimorgan (cM): 1 cM ứng với 1% tái tổ hợp khi hai locus đủ gần (Indira Gandhi National Open University [IGNOU], n.d.).

Ở khoảng cách lớn, tần số hoán vị không cộng được. Theo mục 5.3, $r$ không vượt 50%, còn số trao đổi chéo trung bình giữa hai locus thì lớn tuỳ ý. Vì vậy tần số tái tổ hợp tối đa là 50% nhưng bản đồ của một NST có thể dài hơn 50 cM (IGNOU, n.d.). **Hàm bản đồ** (map function) chuyển $r$ thành khoảng cách $d$ (đơn vị Morgan, 1 M = 100 cM). Haldane (1919/2022) giả sử trao đổi chéo xảy ra ngẫu nhiên và độc lập theo phân phối Poisson, không có nhiễu:

$$r = \tfrac12\left(1 - e^{-2d}\right), \qquad d = -\tfrac12 \ln(1 - 2r).$$

Công thức này chính là lập luận ở mục 5.3: nếu số trao đổi chéo của cả cặp NST giữa hai locus theo Poisson với trung bình $\lambda$, thì xác suất có ít nhất một trao đổi chéo là $1 - e^{-\lambda}$, nên $r = \frac12(1 - e^{-\lambda})$; mỗi chromatid trung bình tham gia $\lambda/2$ trao đổi chéo, nên $d = \lambda/2$.

Thực tế, một trao đổi chéo thường làm giảm khả năng có trao đổi chéo thứ hai ở gần nó. Đó là **nhiễu trao đổi chéo** (crossover interference), phát hiện từ đầu thế kỉ 20 ở ruồi giấm (Berchowitz & Copenhaver, 2010; Muller, 1916), đo bằng **hệ số trùng hợp** (coefficient of coincidence): số trao đổi chéo kép quan sát chia số kì vọng nếu các trao đổi chéo độc lập; nhiễu bằng 1 trừ hệ số này (IGNOU, n.d.; Otto & Payseur, 2019). Ở đa số loài được nghiên cứu, mỗi cặp NST tương đồng có ít nhất một trao đổi chéo trong giảm phân, gọi là trao đổi chéo bắt buộc (Jones & Franklin, 2006; Otto & Payseur, 2019). Kosambi (1943) đề xuất hàm bản đồ có tính nhiễu:

$$d = \tfrac14 \ln\frac{1 + 2r}{1 - 2r}.$$

Đoạn mã sau mô phỏng tế bào sinh tinh $\frac{AB}{ab}$ với số trao đổi chéo Poisson($\lambda$), chọn chromatid ngẫu nhiên ở mỗi lần.

```python
import math
import numpy as np

def tan_so_hoan_vi(lam, N, rng):
    """Tế bào sinh tinh AB/ab: chromatid 0,1 mang AB; 2,3 mang ab.
    Số trao đổi chéo giữa hai locus ~ Poisson(lam); mỗi lần chọn ngẫu nhiên
    1 chromatid của mỗi NST tương đồng. Chromatid đổi phe lẻ lần = giao tử hoán vị."""
    hoan_vi = 0
    for _ in range(N):
        chan_le = np.zeros(4, dtype=int)
        for _ in range(rng.poisson(lam)):
            chan_le[rng.integers(0, 2)] ^= 1
            chan_le[rng.integers(2, 4)] ^= 1
        hoan_vi += chan_le.sum()
    return hoan_vi / (4 * N)

rng = np.random.default_rng(2026)
for lam in (0.2, 0.5, 1, 2, 4):
    print(lam, round(tan_so_hoan_vi(lam, 20_000, rng), 4),
          round(0.5 * (1 - math.exp(-lam)), 4))
```

Với $\lambda$ từ 0,2 đến 4, tần số mô phỏng lệch khỏi đường Haldane không quá 0,003; ở $\lambda = 4$ mô phỏng cho 0,489, Haldane cho 0,491, vẫn dưới 50%.

![Tần số hoán vị theo khoảng cách bản đồ: đường Haldane, Kosambi và mô phỏng (20 000 tế bào mỗi điểm), có nhiễu nghĩa là mỗi trao đổi chéo sau lần đầu bị chặn…](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-3-6b581d06.webp)

*Hình 4. Tần số hoán vị theo khoảng cách bản đồ: đường Haldane, Kosambi và mô phỏng (20 000 tế bào mỗi điểm), có nhiễu nghĩa là mỗi trao đổi chéo sau lần đầu bị chặn với xác suất 0,8.*

Mô hình nhiễu trong Hình 4 chỉ để minh hoạ, không phải mô hình của Kosambi. Xu hướng thì đúng: khi trao đổi chéo kép bị chặn, $r$ bám đường $r = d$ lâu hơn rồi mới bão hoà ở 50%. Vì thế bản đồ được dựng từ các cặp locus gần nhau, nơi $r \approx d$, rồi cộng khoảng cách lại.

## 6. Lệch bội và đột biến cấu trúc nhiễm sắc thể

Lệch bội phát sinh khi một hoặc vài cặp NST không phân li trong giảm phân hoặc nguyên phân; xảy ra trong nguyên phân ở tế bào sinh dưỡng thì tạo thể khảm (Bộ GD&ĐT, n.d.-b). Cơ chế ở một cặp NST và các hội chứng ở người có trong bài [Đột biến nhiễm sắc thể](/blog/dot-bien-nhiem-sac-the/); mục này chỉ xét phần tổ hợp nhiều cặp. Ở người, lệch bội là bất thường NST hay gặp nhất, có mặt ở ít nhất 5% số thai được ghi nhận lâm sàng (Hassold & Hunt, 2001); lỗi phần lớn bắt nguồn từ noãn và tăng theo tuổi mẹ (Nagaoka et al., 2012).

### 6.1. Số kiểu gen lệch bội

Giả sử loài có $2n$ NST, mỗi cặp NST mang một gen có hai alen A, a. Một cặp bình thường có 3 kiểu gen (AA, Aa, aa). Một cặp có $c$ bản sao thì kiểu gen được xác định bởi số alen A, từ 0 đến $c$, nên có $c + 1$ kiểu gen. Lệch bội đơn: chọn 1 trong $n$ cặp bị lệch bội ($n$ cách), cặp đó có $c + 1$ kiểu gen, $n - 1$ cặp còn lại mỗi cặp 3 kiểu gen:

$$\text{số kiểu gen} = n(c+1)\cdot 3^{n-1}.$$

Thể một ($c = 1$, 2n − 1): $2n \cdot 3^{n-1}$. Thể ba ($c = 3$, 2n + 1): $4n \cdot 3^{n-1}$. Thể không ($c = 0$, 2n − 2): $n \cdot 3^{n-1}$. Thể bốn ($c = 4$, 2n + 2): $5n \cdot 3^{n-1}$. Hàm `kieu_gen_lech_boi` ở mục 5.5 liệt kê đầy đủ với $n = 1$ đến 5 và cho đúng các giá trị này, ví dụ $n = 3$ cho 54, 108, 27, 135.

Giả định: chỉ một cặp bị lệch bội, NST thường, mỗi cặp đúng một gen hai alen, mọi kiểu gen đều sống được. Gen nhiều alen hoặc thể không gây chết sẽ làm con số thay đổi.

### 6.2. Đột biến cấu trúc ở nhiều cặp NST

Một cơ thể có $m$ cặp NST, mỗi cặp có một chiếc mang đột biến cấu trúc (mất đoạn, đảo đoạn…), giảm phân bình thường. Ở mỗi cặp, giao tử nhận chiếc bình thường với xác suất 1/2. Theo quy tắc nhân:

- giao tử không mang đột biến: $(1/2)^m$;
- giao tử mang đột biến (ít nhất một NST đột biến): $1 - (1/2)^m$;
- giao tử mang đột biến ở đúng $x$ NST: $C_m^x (1/2)^m$.

### 6.3. Hợp tử khi cả bố và mẹ mang đột biến

Nếu **cả bố và mẹ** đều có một NST đột biến ở mỗi cặp trong $m$ cặp, hợp tử bình thường ở một cặp khi nhận chiếc bình thường từ cả hai bên, xác suất $1/2 \cdot 1/2 = 1/4$. Vậy hợp tử không đột biến: $(1/4)^m$; hợp tử đột biến: $1 - (1/4)^m$; đột biến ở đúng $x$ cặp: $C_m^x (3/4)^x (1/4)^{m-x}$. Chỉ một bên mang đột biến thì tỉ lệ hợp tử đột biến bằng tỉ lệ giao tử đột biến của bên đó, $C_m^x(1/2)^m$. Giao tử hay hợp tử mang đột biến cấu trúc có thể giảm sức sống, nên số liệu thật thường lệch khỏi công thức.

## 7. Kiểm chứng bằng mô phỏng

Phương pháp Monte Carlo lấy mẫu ngẫu nhiên lặp lại để ước lượng một đại lượng (Metropolis & Ulam, 1949). Bài **đếm số loại** (giao tử tối đa, số kiểu gen) kiểm bằng liệt kê đầy đủ; bài **tỉ lệ** kiểm bằng Monte Carlo. Mã trong bài dùng NumPy (Harris et al., 2020) với seed cố định, chạy lại cho cùng kết quả.

### 7.1. Sai số Monte Carlo

Nếu đếm $X$ "thành công" trong $N$ lần thử độc lập với xác suất $p$, thì $X$ theo phân phối nhị thức, $\hat p = X/N$ có phương sai $p(1-p)/N$, nên sai số chuẩn là $\sqrt{p(1-p)/N}$ (Feller, 1968). Muốn giảm sai số 10 lần phải tăng $N$ 100 lần. Với $f \approx 0{,}15$ đo trên các cá thể con độc lập, sai số chuẩn dưới 0,001 cần $N > 0{,}15 \cdot 0{,}85 / 0{,}001^2 \approx 127\,500$. Bốn giao tử của cùng một tế bào thì không độc lập: mô phỏng theo tế bào cho $\hat f = y/(2N)$ với $y \sim B(N; 0{,}3)$, sai số chuẩn $\sqrt{0{,}3 \cdot 0{,}7/N}/2$, lớn hơn khi coi $4N$ giao tử là độc lập.

![Ước lượng hat f theo số tế bào sinh tinh mô phỏng N (30% tế bào có một trao đổi chéo, f thật bằng 0,15](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-4-7b46d67b.webp)

*Hình 5. Ước lượng $\hat f$ theo số tế bào sinh tinh mô phỏng $N$ (30% tế bào có một trao đổi chéo, $f$ thật bằng 0,15; seed 7). Dải xanh là ± 2 sai số chuẩn tính theo số tế bào.*

### 7.2. Kiểm định chi-square với một bộ số lai phân tích

Kiểm định chi-square phù hợp (goodness-of-fit) so tần số quan sát với tần số kì vọng theo một giả thuyết; cách đọc p-value có trong bài [Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/). SGK Sinh học 12 đưa một bộ số lai phân tích ở ruồi giấm gồm bốn lớp kiểu hình 965 : 944 : 206 : 185, trong đó hai lớp sau là lớp hoán vị (Bộ GD&ĐT, n.d.-b). Từ đó $f = 391/2300 = 17\%$.

```python
import numpy as np
from scipy import stats

quan_sat = np.array([965, 944, 206, 185])     # hai lớp liên kết, hai lớp hoán vị
f = quan_sat[2:].sum() / quan_sat.sum()
print(round(f, 3))
print(stats.chisquare(quan_sat))                                   # H0: 1:1:1:1
ky_vong = quan_sat.sum() * np.array([(1 - f) / 2, (1 - f) / 2, f / 2, f / 2])
print(stats.chisquare(quan_sat, ky_vong, ddof=1))                  # H0: liên kết, f ước lượng từ dữ liệu
```

So với tỉ lệ 1 : 1 : 1 : 1 của phân li độc lập, $\chi^2 \approx 1003$ với 3 bậc tự do, $p \approx 5 \times 10^{-217}$: bác bỏ phân li độc lập. So với mô hình liên kết có $f = 0{,}17$ ước lượng từ chính dữ liệu, $\chi^2 \approx 1{,}36$ với 2 bậc tự do, $p \approx 0{,}51$: dữ liệu phù hợp.

### 7.3. Cùng phép kiểm trong R

```r
set.seed(2026)
n <- 5; N <- 200000
m <- rbinom(N, size = n, prob = 0.5)          # số alen trội trong mỗi giao tử
obs <- table(factor(m, levels = 0:n))
round(obs / N, 4)
chisq.test(obs, p = dbinom(0:n, n, 0.5))
lai_phan_tich <- c(965, 944, 206, 185)
chisq.test(lai_phan_tich, p = rep(1/4, 4))$p.value
```

Trong R 4.4.3 (R Core Team, 2025), đoạn mã cho $p \approx 0{,}37$ với dữ liệu mô phỏng (khác bản Python vì bộ sinh số ngẫu nhiên khác) và $p \approx 5 \times 10^{-217}$ với bộ số lai phân tích; kết luận không đổi.

## 8. Bẫy thường gặp và bảng giả định

Lỗi khi giải bài tập giao tử thường rơi vào bốn nhóm: nhầm mức đếm, dùng công thức phân li độc lập cho gen liên kết, lấy tỉ lệ tế bào có trao đổi chéo làm $f$, và quên điều kiện "cả bố và mẹ" hay "liên kết hoàn toàn". Bảng 2 gom các giả định để bạn soát trước khi thay số.

**Bảng 2. Công thức, đối tượng đếm và giả định**

| Công thức | Đếm cái gì | Giả định | Khi nào sai |
|---|---|---|---|
| $a \cdot 2^k$, $a \cdot 2n(2^k-1)$ | tế bào, NST sau $k$ lần nguyên phân | mọi tế bào phân chia, không chết | có tế bào chết hoặc ngừng phân chia |
| $C_n^m(1/2)^n$ | tỉ lệ giao tử có $m$ alen trội | $n$ cặp gen trên $n$ cặp NST, giảm phân bình thường | gen liên kết |
| $f = y/(2x)$ | tần số hoán vị từ số tế bào | mỗi tế bào có tối đa một trao đổi chéo giữa hai locus | trao đổi chéo kép |
| $2^k$, $4^k$, $6^k$, $8^k$ | loại giao tử tối đa trong cơ thể | đủ locus dị hợp quanh điểm trao đổi chéo | đề hỏi một tế bào |
| $(n+1)\cdot 2^n$ | loại giao tử tối đa | mỗi tế bào trao đổi chéo ở đúng một cặp | trao đổi chéo ở nhiều cặp cùng lúc |
| 9/16, 3/8 | A-B-D- ở F1 | liên kết hoàn toàn | $f > 0$ |
| $n(c+1)3^{n-1}$ | kiểu gen lệch bội | lệch bội đơn, mỗi cặp một gen hai alen | nhiều alen, kiểu gen gây chết |
| $C_m^x(3/4)^x(1/4)^{m-x}$ | hợp tử đột biến ở $x$ cặp | cả bố và mẹ mang đột biến ở $m$ cặp | chỉ một bên mang |

## 9. Kết luận

Mọi công thức trong bài đến từ một mô hình: NST nhân đôi một lần trước mỗi lần phân bào (một lần cho cả giảm phân), các cặp NST phân li độc lập, mỗi trao đổi chéo nối chéo hai trong bốn chromatid. Bốn quy tắc đếm áp lên mô hình đó là đủ. Gặp một dạng bài lạ, bạn hỏi hai câu trước khi thay số: đề đang đếm ở mức tế bào, cơ thể hay quần thể; và giả định nào trong Bảng 2 đang được dùng. Khi giả định gãy, công thức gãy theo, và vài chục dòng mã cho biết lệch bao nhiêu. Các công cụ này sẽ dùng lại ở chuỗi bài về [quy luật Mendel](/blog/quy-luat-mendel/), tương tác gen và liên kết gen.

## Câu hỏi thường gặp

**Nguyên phân và giảm phân khác nhau thế nào?** Nguyên phân là một lần phân bào, từ một tế bào 2n cho hai tế bào 2n giống hệt nhau. Giảm phân gồm hai lần phân bào sau một lần nhân đôi NST, cho bốn tế bào n, và có tiếp hợp, trao đổi chéo ở kì đầu I (mục 1).

**Trao đổi chéo xảy ra ở kì nào?** Ở kì đầu của giảm phân I, khi các NST tương đồng bắt đôi (Bộ GD&ĐT, n.d.-a).

**Centimorgan là gì?** Đơn vị khoảng cách trên bản đồ di truyền: 1 cM ứng với 1% tái tổ hợp giữa hai locus đủ gần nhau (IGNOU, n.d.). Ở khoảng cách lớn, cần hàm bản đồ để đổi (mục 5.8).

**Vì sao tần số hoán vị gen không vượt quá 50%?** Mỗi trao đổi chéo chỉ liên quan hai trong bốn chromatid, và với bất kì số trao đổi chéo nào, mỗi chromatid là hoán vị với xác suất đúng 1/2 khi có ít nhất một trao đổi chéo (mục 5.3).

## Tài liệu tham khảo

Berchowitz, L. E., & Copenhaver, G. P. (2010). Genetic interference: Don't stand so close to me. *Current Genomics, 11*(2), 91–102. https://doi.org/10.2174/138920210790886835

Bộ Giáo dục và Đào tạo. (n.d.-a). *Sinh học 10* (N. T. Đạt, Tổng chủ biên; P. V. Lập, Chủ biên; tái bản lần thứ tám; Bài 18: Chu kì tế bào và quá trình nguyên phân; Bài 19: Giảm phân). Nhà xuất bản Giáo dục Việt Nam.

Bộ Giáo dục và Đào tạo. (n.d.-b). *Sinh học 12* (N. T. Đạt, Tổng chủ biên; P. V. Lập, Chủ biên; tái bản lần thứ sáu; Bài 6: Đột biến số lượng nhiễm sắc thể; Bài 11: Liên kết gen và hoán vị gen). Nhà xuất bản Giáo dục Việt Nam.

Creighton, H. B., & McClintock, B. (1931). A correlation of cytological and genetical crossing-over in *Zea mays*. *Proceedings of the National Academy of Sciences, 17*(8), 492–497. https://doi.org/10.1073/pnas.17.8.492

Feller, W. (1968). *An introduction to probability theory and its applications* (Vol. 1). Wiley.

Haldane, J. B. S. (2022). The combination of linkage values, and the calculation of distances between the loci of linked factors. In *Selected genetic papers of J.B.S. Haldane* (pp. 385–395). Routledge. https://doi.org/10.4324/9781315768694-37 (Bài gốc xuất bản năm 1919)

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., Fernández del Río, J., Wiebe, M., Peterson, P., … Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*(7825), 357–362. https://doi.org/10.1038/s41586-020-2649-2

Hassold, T., & Hunt, P. (2001). To err (meiotically) is human: The genesis of human aneuploidy. *Nature Reviews Genetics, 2*(4), 280–291. https://doi.org/10.1038/35066065

Hunt, P. A., & Hassold, T. J. (2002). Sex matters in meiosis. *Science, 296*(5576), 2181–2183. https://doi.org/10.1126/science.1071907

Indira Gandhi National Open University. (n.d.). *BBCCT-121: Concepts in genetics* (Block 2: Gene mapping; Unit 6: Linkage, crossing over and mapping techniques).

Jones, G. H., & Franklin, F. C. H. (2006). Meiotic crossing-over: Obligation and interference. *Cell, 126*(2), 246–248. https://doi.org/10.1016/j.cell.2006.07.010

Kosambi, D. D. (1943). The estimation of map distances from recombination values. *Annals of Eugenics, 12*(1), 172–175. https://doi.org/10.1111/j.1469-1809.1943.tb02321.x

Metropolis, N., & Ulam, S. (1949). The Monte Carlo method. *Journal of the American Statistical Association, 44*(247), 335–341. https://doi.org/10.1080/01621459.1949.10483310

Morgan, T. H. (1911). Random segregation versus coupling in Mendelian inheritance. *Science, 34*(873), 384. https://doi.org/10.1126/science.34.873.384

Muller, H. J. (1916). The mechanism of crossing-over. *The American Naturalist, 50*(592), 193–221. https://doi.org/10.1086/279534

Nagaoka, S. I., Hassold, T. J., & Hunt, P. A. (2012). Human aneuploidy: Mechanisms and new insights into an age-old problem. *Nature Reviews Genetics, 13*(7), 493–504. https://doi.org/10.1038/nrg3245

Otto, S. P., & Payseur, B. A. (2019). Crossover interference: Shedding light on the evolution of recombination. *Annual Review of Genetics, 53*, 19–44. https://doi.org/10.1146/annurev-genet-040119-093957

Petronczki, M., Siomos, M. F., & Nasmyth, K. (2003). Un ménage à quatre: The molecular biology of chromosome segregation in meiosis. *Cell, 112*(4), 423–440. https://doi.org/10.1016/S0092-8674(03)00083-7

R Core Team. (2025). *R: A language and environment for statistical computing* (Version 4.4.3). R Foundation for Statistical Computing. https://www.R-project.org/

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104
