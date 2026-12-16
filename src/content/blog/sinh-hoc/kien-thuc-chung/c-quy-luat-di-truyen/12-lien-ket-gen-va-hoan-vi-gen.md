---
title: >-
  Liên kết gen và hoán vị gen: chứng minh công thức, ước lượng f và bản đồ di
  truyền
type: article
tags:
  - article
  - biology
  - genetics
  - genetic-linkage
  - recombination-frequency
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 12 - Liên kết gen và hoán vị
  gen.md
url: /blog/lien-ket-gen-va-hoan-vi-gen/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 12
translationUrl: /en/blog/lien-ket-gen-va-hoan-vi-gen/
translationTitle: >-
  Genetic Linkage and Recombination: Proving the Formulas, Estimating f, Mapping
  Genes
description: >-
  Liên kết gen và hoán vị gen: chứng minh A-B- = 0,5 + aabb, phản ví dụ 9:3:3:1,
  ước lượng f có khoảng tin cậy và LOD, Haldane, Kosambi, code Python.
isIndex: false
---
Liên kết gen (genetic linkage) là hiện tượng các gen nằm gần nhau trên cùng một nhiễm sắc thể (NST) có xu hướng di truyền cùng nhau; hoán vị gen (recombination) xảy ra khi trao đổi chéo (crossing over) trong giảm phân tách chúng ra, với tần số hoán vị f không vượt quá 50%. Các công thức tính nhanh quen thuộc như A-B- = 0,5 + aabb và A-bb = aaB- = 0,25 − aabb chứng minh được trong ba dòng bằng nguyên lý bao hàm – loại trừ, và đúng với mọi pha liên kết, mọi giá trị f, kể cả khi f ở bố và mẹ khác nhau. Với số liệu lai phân tích ruồi giấm 965 : 944 : 206 : 185 (N = 2300), tần số hoán vị ước lượng là 0,170, khoảng tin cậy 95% khoảng 0,155–0,186 và LOD ≈ 237. Bài dành cho học sinh chuyên Sinh, sinh viên năm đầu và giáo viên muốn hiểu vì sao công thức đúng thay vì học thuộc; mọi con số đều có code Python chạy được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Liên kết gen và hoán vị gen = quy luật phân li cho từng locus + một tham số f (0 ≤ f ≤ 0,5).
- A-B- = 0,5 + aabb, A-bb = aaB- = 0,25 − aabb đúng khi cả hai bố mẹ dị hợp hai cặp, trội hoàn toàn, sức sống như nhau; không cần biết f, không cần cùng pha.
- Tỉ lệ 9 : 3 : 3 : 1 không chứng minh được phân li độc lập: AB/ab (f = 0) × Ab/aB (f = 25%) cũng cho đúng 9 : 3 : 3 : 1.
- Ước lượng f từ lai phân tích: $\hat f = R/N$, kèm khoảng tin cậy và LOD; với 965 : 944 : 206 : 185, $\hat f$ = 0,170 (0,155–0,186).
- "1% = 1 cM" chỉ đúng gần đúng khi f nhỏ; với f = 17%, Haldane cho 20,8 cM, Kosambi cho 17,7 cM.

</div>

## 1. Liên kết gen và hoán vị gen là gì

Quy luật phân li độc lập của Mendel (xem [Quy luật Mendel](/blog/quy-luat-mendel/)) chỉ đúng khi hai gen nằm trên hai cặp NST khác nhau. Một loài có hàng nghìn gen nhưng chỉ có vài cặp NST, nên phần lớn các cặp gen bất kỳ thực ra nằm trên cùng một NST. Liên kết vì thế là chuyện bình thường; phân li độc lập mới là trường hợp riêng.

**Liên kết hoàn toàn** xảy ra khi giữa hai locus không có trao đổi chéo: cơ thể dị hợp AB/ab chỉ tạo hai loại giao tử AB và ab, mỗi loại 50%. **Liên kết không hoàn toàn** (hoán vị gen) xảy ra khi một phần tế bào sinh giao tử có trao đổi chéo giữa hai locus, tạo thêm hai loại giao tử mang tổ hợp mới Ab và aB. Tỉ lệ giao tử mang tổ hợp mới gọi là **tần số hoán vị gen** f (recombination frequency).

Bài dùng thống nhất hai ký hiệu:

- **f**: tần số hoán vị, bằng tổng tỉ lệ hai loại giao tử hoán vị.
- **g = (1 − f)/2**: tần số mỗi loại giao tử liên kết; mỗi loại giao tử hoán vị có tần số f/2.

Cách viết kiểu gen cho biết **pha liên kết** (linkage phase). Ở **dị hợp đều** (coupling) AB/ab, hai alen trội nằm trên cùng một NST; giao tử liên kết là AB và ab, mỗi loại g. Ở **dị hợp chéo** (repulsion) Ab/aB, giao tử liên kết là Ab và aB; giao tử ab lúc này là giao tử hoán vị, tần số f/2. Hầu hết lỗi tính toán trong bài tập liên kết đến từ việc nhầm hai pha này.

Các gen trên cùng một NST tạo thành một **nhóm liên kết** (linkage group). Số nhóm liên kết của một loài bằng số NST trong bộ đơn bội n; ở loài có cặp XY, X và Y khác nhau về gen nên khi tính riêng X và Y, số nhóm là n + 1 (phần gen trên NST giới tính được bàn trong [Di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/)).

Hai giới hạn của f được dùng xuyên suốt bài. Sách giáo khoa Sinh học 12 nêu f dao động từ 0 đến 50% và không vượt quá 50% dù giữa hai gen có bao nhiêu trao đổi chéo (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). f = 0 là liên kết hoàn toàn; f = 50% cho bốn loại giao tử bằng nhau, giống hệt phân li độc lập. Mục 7 giải thích vì sao có giới hạn 50% và vì sao khoảng cách bản đồ lại có thể lớn hơn 50 cM.

## 2. Phương pháp 1: chứng minh các công thức tính nhanh

Phần này biến các công thức tính nhanh thành định lý có điều kiện rõ ràng. Toàn bộ chứng minh chỉ dùng hai thứ: quy luật phân li cho từng locus và nguyên lý bao hàm – loại trừ $P(X \cup Y) = P(X) + P(Y) - P(X \cap Y)$ (xem [Xác suất](/blog/probability-biology/)).

### Bổ đề: mỗi locus vẫn phân li 1 : 1

Xét riêng locus A của một cơ thể dị hợp hai cặp. Dù có trao đổi chéo hay không, mỗi giao tử nhận đúng một alen A hoặc a, và một nửa số giao tử mang a. Trao đổi chéo chỉ đổi alen nào **đi kèm** với a, không đổi tỉ lệ a. Vì vậy nếu cả bố và mẹ đều dị hợp Aa thì P(aa) = ½ × ½ = ¼, bất kể A liên kết với gen nào, ở pha nào, với f bao nhiêu. Tương tự P(bb) = ¼.

### Định lý 1: dị hợp hai cặp × dị hợp hai cặp

Gọi aabb là tỉ lệ đời con có kiểu hình lặn cả hai tính trạng. Với trội hoàn toàn:

- A-bb = P(bb) − P(aabb) = 0,25 − aabb, vì cá thể bb hoặc là A-bb hoặc là aabb.
- aaB- = P(aa) − P(aabb) = 0,25 − aabb.
- A-B- = 1 − P(aa hoặc bb) = 1 − (0,25 + 0,25 − aabb) = 0,5 + aabb.

Ba dòng trên là toàn bộ chứng minh. Điều kiện cần là: mỗi bố mẹ dị hợp cả hai cặp gen; trội hoàn toàn ở cả hai locus; mọi kiểu gen có sức sống như nhau. Điều **không cần**: f bằng nhau ở hai bên, hai bên cùng pha, hay biết giá trị f. Vì vậy cùng một công thức dùng được cho phân li độc lập (aabb = 1/16 → 9 : 3 : 3 : 1), cho liên kết hoàn toàn và cho mọi mức hoán vị ở giữa.

<div class="callout callout-example">
<p class="callout-title">Ví dụ số</p>

P: AB/ab (f = 30%) × Ab/aB (f = 10%). Giao tử ab của bên thứ nhất là giao tử liên kết, tần số (1 − 0,3)/2 = 0,35; của bên thứ hai là giao tử hoán vị, tần số 0,1/2 = 0,05. aabb = 0,35 × 0,05 = 0,0175. Suy ra A-B- = 0,5175; A-bb = aaB- = 0,2325.

</div>

### Định lý 2: dị hợp hai cặp × dị hợp một cặp

Với AaBb (liên kết, pha bất kỳ) × Aabb: P(aa) = ¼ như bổ đề, còn P(bb) = ½ vì bên Aabb luôn cho b. Lặp lại lập luận:

- A-bb = 0,5 − aabb;
- aaB- = 0,25 − aabb;
- A-B- = 1 − (0,25 + 0,5 − aabb) = 0,25 + aabb.

Bên Aabb cho giao tử Ab và ab, mỗi loại ½. Nếu x là tần số giao tử ab của bên dị hợp hai cặp thì aabb = x/2. Cũng có AAbb = aaB- = 0,25 − aabb, vì cả hai đều bằng (0,5 − x)/2: AAbb cần giao tử Ab từ bên dị hợp hai cặp, aaB- cần giao tử aB, và hai loại này có cùng tần số 0,5 − x.

### Bài toán nghịch: từ aabb suy ra f

Định lý 1 cho thấy chỉ cần biết aabb là biết cả bốn lớp kiểu hình. Nhiều bài tập hỏi theo chiều ngược lại: cho aabb quan sát được, tìm f. Gọi $x_1$, $x_2$ là tần số giao tử ab của hai bên; aabb = $x_1 x_2$. **Chỉ khi f như nhau ở hai bên và hai bên cùng pha** mới có aabb = $x^2$, khi đó:

- dị hợp đều: $x = (1-f)/2$, nên $f = 1 - 2\sqrt{aabb}$;
- dị hợp chéo: $x = f/2$, nên $f = 2\sqrt{aabb}$.

Ví dụ: F1 dị hợp đều tự thụ cho aabb = 16% thì $\sqrt{0,16} = 0,4$ và f = 1 − 0,8 = 20%.

### Phản ví dụ: 9 : 3 : 3 : 1 mà gen vẫn liên kết

Cho P: AB/ab liên kết hoàn toàn ($x_1$ = 0,5) × Ab/aB với f = 25% ($x_2$ = 0,125). Khi đó aabb = 0,5 × 0,125 = 0,0625 = 1/16, và theo Định lý 1 đời con có tỉ lệ 0,5625 : 0,1875 : 0,1875 : 0,0625, tức đúng 9 : 3 : 3 : 1. Hai gen nằm trên cùng một NST nhưng tỉ lệ kiểu hình không phân biệt được với phân li độc lập.

Vậy aabb = 1/16 chỉ cho phép kết luận phân li độc lập (hoặc f = 50%) **khi đã biết** f như nhau ở hai bên và hai bên cùng pha. Tỉ lệ kiểu hình ở F2 không đủ để phân biệt liên kết với phân li độc lập; cần lai phân tích (mục 4) hoặc thông tin về pha của từng bố mẹ.

### Trường hợp Ab/aB liên kết hoàn toàn: luôn 1 : 2 : 1

Nếu một bên là Ab/aB liên kết hoàn toàn thì bên đó không tạo giao tử ab, nên aabb = 0. Theo Định lý 1: A-B- = 0,5; A-bb = aaB- = 0,25, tức tỉ lệ 1 : 2 : 1 về kiểu hình, **không phụ thuộc** bên kia có pha nào và f bao nhiêu.

### Liên kết gen kết hợp với tương tác gen

Khi hai locus liên kết cùng quy định một tính trạng theo kiểu tương tác (xem [Tương tác gen](/blog/tuong-tac-gen/)), Định lý 1 vẫn cho ngay tỉ lệ từng lớp A-B-, A-bb, aaB-, aabb; chỉ cần gộp lớp theo kiểu tương tác. Với tương tác bổ sung 9 : 7 (A-B- cho một kiểu hình, ba lớp còn lại cho kiểu hình kia), tỉ lệ kiểu hình thứ nhất là 0,5 + aabb. Nếu hai gen liên kết hoàn toàn ở pha đều ở cả hai bên thì aabb = ¼ và tỉ lệ là ¾ : ¼; tỉ lệ 9/16 chỉ xuất hiện khi aabb = 1/16.

### Đếm số kiểu gen

Với hai locus có x và y alen trên cùng một NST, mỗi NST là một trong xy "tổ hợp alen" (haplotype). Một kiểu gen là một cặp haplotype không thứ tự, nên số kiểu gen là $xy + C^2_{xy} = xy(xy+1)/2$. Với x = y = 2: 4 + 6 = 10 kiểu gen, trong đó AB/ab và Ab/aB là hai kiểu gen khác nhau dù cùng là AaBb.

Phép lai hai cơ thể dị hợp có hoán vị cho 4 × 4 = 16 tổ hợp giao tử nhưng chỉ 10 kiểu gen; phép lai dị hợp hai cặp (có hoán vị) × Ab/ab cho 4 × 2 = 8 tổ hợp và 7 kiểu gen.

```python
from itertools import product
from math import comb

def genotypes(gam1, gam2):
    """Tập kiểu gen (cặp NST không thứ tự) tạo từ hai bộ giao tử."""
    return {tuple(sorted((x, y))) for x, y in product(gam1, gam2)}

di = ["AB", "Ab", "aB", "ab"]              # dị hợp hai cặp có hoán vị: 4 loại giao tử
print(len(genotypes(di, di)))               # 16 tổ hợp -> 10 kiểu gen
print(len(genotypes(di, ["Ab", "ab"])))     # 8 tổ hợp -> 7 kiểu gen
print(2 * 2 + comb(2 * 2, 2))               # công thức xy + C(xy, 2) = 10
```

### Khi nào công thức sai

- **Trội không hoàn toàn**: P(aa) vẫn là ¼ nhưng Aa có kiểu hình riêng, nên "A-" không còn là một lớp kiểu hình.
- **Alen gây chết**: nếu AA chết ở giai đoạn phôi, đời con sống của Aa × Aa có aa = 1/3 chứ không phải ¼.
- **Sức sống khác nhau** giữa các kiểu gen: bổ đề vẫn đúng ở hợp tử, nhưng tỉ lệ đếm được ở cá thể trưởng thành bị lệch.
- **Một bên không dị hợp hai cặp**: dùng Định lý 2 hoặc tính lại P(aa), P(bb).

| Công thức | Điều kiện | Ghi chú |
|---|---|---|
| A-B- = 0,5 + aabb; A-bb = aaB- = 0,25 − aabb | Hai bên dị hợp hai cặp, trội hoàn toàn, sức sống như nhau | Đúng với mọi pha, mọi f, f khác nhau hai bên |
| A-B- = 0,25 + aabb; A-bb = 0,5 − aabb; aaB- = 0,25 − aabb | AaBb × Aabb | AAbb = aaB- |
| aabb = $x^2$, $f = 1 - 2\sqrt{aabb}$ hoặc $2\sqrt{aabb}$ | f như nhau, cùng pha ở hai bên | Sai khi một giới không hoán vị (mục 8) |
| aabb = 1/16 → phân li độc lập | Chỉ khi biết f như nhau và cùng pha | Phản ví dụ: AB/ab (f = 0) × Ab/aB (f = 25%) |
| Ab/aB liên kết hoàn toàn × AaBb → 1 : 2 : 1 | Một bên không tạo giao tử ab | Không phụ thuộc bên kia |

*Bảng 1. Các công thức tính nhanh và điều kiện áp dụng.*

### Quy trình giải một bài toán liên kết hai cặp gen

Gộp các kết quả trên, phần lớn bài tập liên kết hai cặp gen đi theo năm bước:

1. Xác định kiểu gen và **pha** của từng bố mẹ (AB/ab hay Ab/aB), và giới nào có hoán vị.
2. Viết tần số giao tử ab của từng bên: $x = (1-f)/2$ nếu dị hợp đều, $x = f/2$ nếu dị hợp chéo, x = 0,5 hoặc 0 nếu bên đó liên kết hoàn toàn.
3. Tính aabb = $x_1 x_2$ (hoặc $x_1/2$ nếu bên kia là Aabb).
4. Suy ba lớp còn lại bằng Định lý 1 hoặc Định lý 2.
5. Với bài toán nghịch, chỉ lấy căn bậc hai khi đề bài cho biết f như nhau và cùng pha ở hai bên.

```mermaid
flowchart TB
  A["Biết pha và giới có hoán vị của từng bố mẹ"] --> B["Tần số giao tử ab: x1, x2"]
  B --> C["aabb = x1 · x2"]
  C --> D["Định lý 1: A-B- = 0,5 + aabb; A-bb = aaB- = 0,25 − aabb"]
  C --> E["Bài toán nghịch: chỉ lấy căn khi f như nhau, cùng pha"]
```

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp</p>

- Dùng $x = (1-f)/2$ cho cơ thể Ab/aB. Ở dị hợp chéo, ab là giao tử **hoán vị**, tần số f/2.
- Thấy aabb = 1/16 rồi kết luận ngay phân li độc lập, trong khi phản ví dụ ở trên cho cùng tỉ lệ.
- Lấy căn bậc hai của aabb cho phép lai F1 × F1 ở ruồi giấm, loài mà ruồi đực không hoán vị (mục 8).
- Áp dụng 0,5 + aabb cho phép lai có alen gây chết hoặc trội không hoàn toàn.

</div>

## 3. Phương pháp 2: kiểm tra bằng mô phỏng Monte Carlo

Chứng minh đại số cho câu trả lời đúng. Mô phỏng làm việc khác: nó cho bạn thấy số đếm thật dao động quanh câu trả lời đó bao nhiêu khi số con lai có hạn. Mô hình rất đơn giản: mỗi bố mẹ tạo giao tử theo tần số g và f/2; hai giao tử ghép ngẫu nhiên; đếm kiểu hình.

```python
import numpy as np
from itertools import product

def gametes(phase, f):
    """Tần số 4 loại giao tử AB, Ab, aB, ab của cơ thể dị hợp hai cặp."""
    lk, hv = (1 - f) / 2, f / 2          # giao tử liên kết, giao tử hoán vị
    if phase == "AB/ab":                  # dị hợp đều
        return {"AB": lk, "Ab": hv, "aB": hv, "ab": lk}
    return {"AB": hv, "Ab": lk, "aB": lk, "ab": hv}   # Ab/aB: dị hợp chéo

def phenotypes(g1, g2):
    """Tỉ lệ 4 kiểu hình (trội hoàn toàn) khi ghép ngẫu nhiên hai bộ giao tử."""
    out = {"A-B-": 0, "A-bb": 0, "aaB-": 0, "aabb": 0}
    for (x, px), (y, py) in product(g1.items(), g2.items()):
        A = "A" in (x[0] + y[0]); B = "B" in (x[1] + y[1])
        out[("A-" if A else "aa") + ("B-" if B else "bb")] += px * py
    return out

def simulate(g1, g2, n, rng):
    """Mô phỏng n con lai: mỗi bên bốc một giao tử theo tần số."""
    names = list(g1)
    a = rng.choice(names, size=n, p=list(g1.values()))
    b = rng.choice(names, size=n, p=list(g2.values()))
    hasA = np.array([("A" in x[0] + y[0]) for x, y in zip(a, b)])
    hasB = np.array([("B" in x[1] + y[1]) for x, y in zip(a, b)])
    return {"A-B-": np.mean(hasA & hasB), "A-bb": np.mean(hasA & ~hasB),
            "aaB-": np.mean(~hasA & hasB), "aabb": np.mean(~hasA & ~hasB)}

g1, g2 = gametes("AB/ab", 0.30), gametes("Ab/aB", 0.10)
th = phenotypes(g1, g2)
print({k: round(v, 4) for k, v in th.items()}, "0,5 + aabb =", round(0.5 + th["aabb"], 4))
sims = [simulate(g1, g2, 200_000, np.random.default_rng(s)) for s in range(1, 11)]
print("A-B- mô phỏng:", round(np.mean([s["A-B-"] for s in sims]), 4),
      "± sd", round(np.std([s["A-B-"] for s in sims], ddof=1), 4))
```

Với (AB/ab, f = 0,3) × (Ab/aB, f = 0,1), tỉ lệ lý thuyết là 0,5175 : 0,2325 : 0,2325 : 0,0175. Trung bình 10 lần mô phỏng (seed 1–10, mỗi lần 200 000 con) cho A-B- = 0,5174 với độ lệch chuẩn giữa các lần là 0,0014. Kịch bản phản ví dụ, AB/ab (f = 0) × Ab/aB (f = 0,25), cho trung bình 0,5625 : 0,1872 : 0,1877 : 0,0626, khớp 9 : 3 : 3 : 1 trong sai số Monte Carlo.

![Lý thuyết theo Định lý 1 so với mô phỏng cho 40 phép lai chọn ngẫu nhiên pha và f (mỗi phép lai 2 000 con, seed 2026)](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-2-55b57b30.webp)
*Hình 1. Lý thuyết theo Định lý 1 so với mô phỏng cho 40 phép lai chọn ngẫu nhiên pha và f (mỗi phép lai 2 000 con, seed 2026). Các điểm nằm quanh đường chéo; độ phân tán là sai số lấy mẫu.*

Mô phỏng còn trả lời một câu hỏi thực tế: với bao nhiêu con lai thì tỉ lệ quan sát đáng tin? Lặp 2 000 lần kịch bản phản ví dụ với 50 con mỗi lần, 95% giá trị aabb quan sát nằm trong khoảng 0 đến 0,14, dù giá trị thật là 0,0625. Với 1 000 con, khoảng này thu hẹp còn 0,047–0,078. Với phép lai phân tích 50 con và f quanh 0,25, SE của $\hat f$ khoảng $\sqrt{0,25 \times 0,75/50} \approx 0,061$, nên khoảng tin cậy rộng khoảng ±0,12: một thí nghiệm 50 con không đủ để phân biệt f = 20% với f = 30%.

## 4. Phương pháp 3: ước lượng f bằng maximum likelihood

Trong phép lai phân tích, mỗi cá thể đời con nhận một giao tử từ bố mẹ dị hợp và một giao tử ab từ bố mẹ đồng hợp lặn, nên kiểu hình đời con đọc thẳng ra loại giao tử. Số cá thể tái tổ hợp R tuân theo phân phối nhị thức Binomial(N, f). Ước lượng hợp lý cực đại (maximum likelihood, ML) của f là

$$\hat f = \frac{R}{N}, \qquad SE(\hat f) = \sqrt{\frac{\hat f(1-\hat f)}{N}}.$$

Haldane (1919) đã bàn về sai số của giá trị liên kết ngay từ những năm đầu của di truyền học. Ở đây chỉ cần kiến thức về ước lượng tỉ lệ trong [Ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

### Số liệu ruồi giấm

Sách giáo khoa Sinh học 12 trình bày một phép lai phân tích ruồi giấm cái F1 thân xám, cánh dài (dị hợp hai cặp, dị hợp đều) với ruồi đực thân đen, cánh cụt, được gán cho thí nghiệm của Morgan (Bộ GD&ĐT, n.d.).

| Kiểu hình đời con | Loại | Số cá thể |
|---|---|---|
| Xám, dài | Liên kết | 965 |
| Đen, cụt | Liên kết | 944 |
| Xám, cụt | Hoán vị | 206 |
| Đen, dài | Hoán vị | 185 |
| Tổng | | 2300 |

*Bảng 2. Kết quả lai phân tích ruồi cái F1 theo SGK Sinh học 12 (Bộ GD&ĐT, n.d.).*

```python
import numpy as np
from scipy import stats
from scipy.stats import binomtest

counts = {"xám-dài": 965, "đen-cụt": 944, "xám-cụt": 206, "đen-dài": 185}
N = sum(counts.values())
R = counts["xám-cụt"] + counts["đen-dài"]          # số cá thể hoán vị
f = R / N
se = np.sqrt(f * (1 - f) / N)
z = stats.norm.ppf(0.975)
print(f"f = {f:.3f}, SE = {se:.4f}")
print("Wald:", round(f - z * se, 3), round(f + z * se, 3))
print("Wilson:", binomtest(R, N).proportion_ci(method="wilson"))
print("Clopper-Pearson:", binomtest(R, N).proportion_ci(method="exact"))
print("1:1:1:1:", stats.chisquare(list(counts.values())))
print("965 vs 944:", stats.chisquare([965, 944]))
print("206 vs 185:", stats.chisquare([206, 185]))
loglik10 = lambda p: R * np.log10(p) + (N - R) * np.log10(1 - p)
print("LOD =", round(loglik10(f) - loglik10(0.5), 1))
```

R = 206 + 185 = 391, N = 2300, nên $\hat f$ = 0,170 và SE ≈ 0,0078.

**Khoảng tin cậy 95%.** Ba cách tính cho kết quả gần như trùng nhau vì N lớn: Wald 0,155–0,185; Wilson 0,155–0,186 (Wilson, 1927); Clopper–Pearson 0,155–0,186 (Clopper & Pearson, 1934). Với N nhỏ hoặc f gần 0, khoảng Wald dễ bị hẹp quá mức; Agresti và Coull (1998) cho thấy các khoảng xấp xỉ như Wilson thường có độ phủ tốt hơn cả khoảng "chính xác" Clopper–Pearson vốn bảo thủ.

**Kiểm định 1 : 1 : 1 : 1.** Nếu hai gen phân li độc lập, bốn lớp phải xấp xỉ bằng nhau. χ² ≈ 1003 với df = 3, p rất nhỏ, nên bác bỏ phân li độc lập (xem [Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

**Kiểm tra đối xứng.** Trong mô hình chuẩn, hai lớp liên kết phải bằng nhau và hai lớp hoán vị phải bằng nhau. 965 so với 944 cho χ² ≈ 0,23 (p ≈ 0,63); 206 so với 185 cho χ² ≈ 1,13 (p ≈ 0,29). Không có bằng chứng về sức sống khác nhau giữa các kiểu hình, nên dùng $\hat f = R/N$ là hợp lý.

**LOD score.** Điểm LOD (logarithm of the odds) so sánh likelihood tại $\hat f$ với likelihood khi không liên kết (f = 0,5): LOD = log₁₀[L($\hat f$)/L(0,5)] ≈ 237. Morton (1955) đề xuất ngưỡng LOD ≥ 3, tức tỉ số likelihood 1 000 : 1, làm tiêu chuẩn kết luận có liên kết trong phân tích phả hệ ở người. Số liệu ruồi giấm vượt xa ngưỡng này.

![Log-likelihood theo f (đã trừ giá trị cực đại)](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-3-c1dbeb95.webp)
*Hình 2. Log-likelihood theo f (đã trừ giá trị cực đại). Vùng tô là khoảng tin cậy 95% dựa trên likelihood (log-likelihood giảm không quá 1,92), xấp xỉ 0,155–0,186.*

| Đại lượng | Giá trị |
|---|---|
| $\hat f$ | 0,170 |
| SE | 0,0078 |
| CI 95% Wald / Wilson / Clopper–Pearson | 0,155–0,185 / 0,155–0,186 / 0,155–0,186 |
| χ² (1 : 1 : 1 : 1), df = 3 | ≈ 1003 |
| Đối xứng lớp liên kết / hoán vị (p) | 0,63 / 0,29 |
| LOD | ≈ 237 |

*Bảng 3. Ước lượng và kiểm định từ số liệu Bảng 2.*

### Báo cáo tỉ lệ hay số đếm

Sơ đồ giao tử trong sách thường ghi 0,415 : 0,415 : 0,085 : 0,085, tức tỉ lệ đã làm tròn từ f = 17% (0,17/2 = 0,085). Tỉ lệ này đủ để giải bài tập, nhưng từ tỉ lệ không tính được khoảng tin cậy: 17% từ 100 con và 17% từ 2 300 con có độ chính xác rất khác nhau. Khi báo cáo một thí nghiệm, cần ghi số đếm của từng lớp.

### Ước lượng từ F2 kém chính xác hơn

Khi chỉ có đời F2 của hai cơ thể dị hợp, f phải ước lượng gián tiếp qua aabb. Fisher và Balmukand (1928) phát triển phương pháp ước lượng liên kết từ đời con tự thụ của cơ thể dị hợp, và Allard (1956) lập bảng để tính nhanh. Tính thông tin Fisher cho mô hình F2 (dùng cả bốn lớp kiểu hình, f như nhau ở hai bên) cho thấy với f = 0,17 và N = 2300:

- lai phân tích: SE ≈ 0,0078;
- F2 dị hợp đều, dùng cả bốn lớp: SE ≈ 0,0087, tức cần thêm khoảng 25% số cá thể để đạt cùng độ chính xác;
- F2 dị hợp chéo: SE ≈ 0,020, cần khoảng 6,6 lần số cá thể;
- F2 dị hợp đều nhưng chỉ dùng tỉ lệ aabb (công thức $f = 1 - 2\sqrt{aabb}$): SE ≈ 0,019.

Nếu được chọn thiết kế thí nghiệm, hãy chọn lai phân tích. Nếu chỉ có F2, dùng cả bốn lớp kiểu hình; nếu chỉ giữ aabb, SE tăng từ 0,0087 lên 0,019, tức khoảng 2,2 lần.

## 5. Morgan, Sturtevant và bản đồ di truyền đầu tiên

Đầu thế kỷ 20, các nhà di truyền học đã thấy có những tổ hợp tính trạng đi cùng nhau thường xuyên hơn kỳ vọng. Morgan (1911) đề xuất giải thích hiện tượng "coupling" này bằng vị trí vật lý của các nhân tố di truyền trên NST: nhân tố nằm càng gần nhau thì càng ít bị tách ra. Năm sau, Morgan (1912) báo cáo liên kết hoàn toàn của các gen trên NST số 2 ở ruồi giấm đực.

![Các mốc chính trong lý thuyết liên kết và bản đồ di truyền được dẫn trong bài](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-1-d0bb3de5.webp)
*Hình 3. Các mốc chính trong lý thuyết liên kết và bản đồ di truyền được dẫn trong bài.*

Thí nghiệm kinh điển trình bày trong SGK có hai phép lai phân tích. Lai ruồi đực F1 thân xám, cánh dài với ruồi cái thân đen, cánh cụt cho đời con 1 xám, dài : 1 đen, cụt, tức liên kết hoàn toàn. Lai ruồi cái F1 với ruồi đực thân đen, cánh cụt cho bốn lớp như Bảng 2 (Bộ GD&ĐT, n.d.). Sự khác nhau giữa hai phép lai không phải ngẫu nhiên: ruồi giấm đực không có trao đổi chéo (mục 8).

Bước tiếp theo thuộc về Sturtevant (1913), khi đó là sinh viên trong phòng thí nghiệm của Morgan. Ông dùng tần số tái tổ hợp giữa từng cặp gen làm "khoảng cách" và xếp được sáu gen liên kết với NST X thành một đường thẳng. Điểm mấu chốt là khoảng cách **cộng được**: nếu A cách B 10 đơn vị và B cách C 20 đơn vị thì A cách C khoảng 30 hoặc 10 đơn vị, tùy B nằm giữa hay nằm ngoài. Đơn vị bản đồ sau này được gọi là centiMorgan (cM) để ghi nhận Morgan.

### Lai ba điểm

Lai phân tích một cơ thể dị hợp ba cặp gen liên kết (ví dụ ABC/abc × abc/abc) cho tối đa tám lớp kiểu hình, chia thành bốn cặp đối xứng:

- hai lớp liên kết (không trao đổi chéo), đông nhất;
- hai cặp lớp trao đổi chéo đơn ở từng đoạn;
- hai lớp trao đổi chéo kép (double crossover, DCO), ít nhất.

Lớp DCO cho biết thứ tự gen: so với lớp liên kết, chỉ **gen ở giữa** bị đổi chỗ. Nếu lớp liên kết là ABC và abc còn lớp ít nhất là AbC và aBc, gen B nằm giữa. Từ đó tính f từng đoạn: f(A–B) = (số cá thể trao đổi chéo đơn ở đoạn A–B + số DCO)/N, tương tự cho B–C. Lai ba điểm quan trọng vì nó phát hiện được trao đổi chéo kép, điều lai hai điểm không thấy được.

<div class="callout callout-example">
<p class="callout-title">Ví dụ lai ba điểm (số liệu giả định)</p>

Lai phân tích ABC/abc với 1 000 con, cho f(A–B) = 10%, f(B–C) = 20% và hệ số trùng hợp c = 0,5 (mục 7). Kỳ vọng: 10 con DCO (AbC + aBc), 90 con trao đổi chéo đơn ở A–B (Abc + aBC), 190 con trao đổi chéo đơn ở B–C (ABc + abC) và 710 con liên kết (ABC + abc). Kiểm tra ngược: f(A–B) = (90 + 10)/1 000 = 10%; f(B–C) = (190 + 10)/1 000 = 20%. Lớp ít nhất (AbC, aBc) chỉ đổi alen của B so với lớp đông nhất, nên B nằm giữa.

</div>

| Lớp kiểu hình | Loại | Số con |
|---|---|---|
| ABC + abc | Liên kết | 710 |
| ABc + abC | Trao đổi chéo đơn B–C | 190 |
| Abc + aBC | Trao đổi chéo đơn A–B | 90 |
| AbC + aBc | Trao đổi chéo kép | 10 |

*Bảng 4. Kết quả kỳ vọng của phép lai ba điểm giả định (không phải số liệu thí nghiệm).*

## 6. Cơ sở tế bào học: từ chiasma đến Creighton–McClintock

Mô hình của Morgan và Sturtevant cần một cơ chế vật lý. Năm 1909, Janssens mô tả cấu trúc chiasma, chỗ hai chromatid của hai NST tương đồng bắt chéo nhau ở kỳ đầu giảm phân I, và đề xuất chiasma là dấu vết của sự trao đổi đoạn (Koszul et al., 2012). Thuyết chiasmatype giải thích được vì sao gen liên kết vẫn có thể tách ra, nhưng hơn hai mươi năm sau mới có bằng chứng trực tiếp.

Creighton và McClintock (1931) dùng một dòng ngô có NST số 9 mang hai dấu hiệu nhìn thấy dưới kính hiển vi: một nút dị nhiễm sắc (knob) ở một đầu và một đoạn chuyển vị ở đầu kia. NST tương đồng còn lại không có các dấu hiệu này. Hai tác giả cho thấy các cá thể có kiểu hình tái tổ hợp của các gen đánh dấu luôn mang NST tái tổ hợp về hai dấu hiệu tế bào học. Nói cách khác, hoán vị gen đi cùng sự trao đổi đoạn NST có thật.

```mermaid
flowchart TB
  A["Cây dị hợp: một NST 9 có knob và đoạn chuyển vị, NST kia không có"] --> B["Giảm phân: trao đổi chéo giữa hai NST tương đồng"]
  B --> C["Đời con có kiểu hình tái tổ hợp"]
  B --> D["Đời con có kiểu hình bố mẹ"]
  C --> E["Quan sát NST: tổ hợp mới của knob và đoạn chuyển vị"]
  D --> F["Quan sát NST: giống NST bố mẹ"]
```

### Từ một tế bào đến tần số f

Ở kỳ đầu I, mỗi cặp NST tương đồng gồm bốn chromatid. Một trao đổi chéo xảy ra giữa hai chromatid không chị em, nên trong bốn sản phẩm giảm phân chỉ có hai mang tổ hợp mới. Nếu trong một nhóm tế bào sinh giao tử, mỗi tế bào có nhiều nhất một trao đổi chéo giữa hai locus đang xét, thì

$$f = \tfrac{1}{2} \times \text{tỉ lệ tế bào có trao đổi chéo giữa hai locus}.$$

Ví dụ, nếu 40% tế bào sinh tinh có trao đổi chéo giữa A và B thì f = 20%. Ngay cả khi mọi tế bào đều có trao đổi chéo giữa hai locus, f chỉ đạt 50% (Bộ GD&ĐT, n.d.). Bài toán số loại giao tử từ một tế bào (xem [Nguyên phân, giảm phân](/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/)) cũng dựa trên lập luận này: một tế bào sinh tinh dị hợp hai cặp có trao đổi chéo giữa hai locus cho bốn loại giao tử, mỗi loại ¼. Một tế bào sinh trứng thì chỉ cho một trứng, nên chỉ có một loại giao tử.

## 7. Giới hạn: f ≤ 50%, "1% = 1 cM", mapping function và interference

### Vì sao f không vượt quá 50%

Khi hai locus cách xa nhau, giữa chúng có thể có hai, ba trao đổi chéo trở lên. Hãy theo dõi một chromatid. Nếu giữa hai locus nó tham gia hai trao đổi chéo, lần thứ hai đổi alen trở lại, nên chromatid đó vẫn mang tổ hợp alen của bố mẹ. Nói chung, một chromatid có số điểm trao đổi chéo chẵn giữa hai locus không lộ ra là tái tổ hợp; chỉ số lẻ mới lộ ra. Điều này không có nghĩa là trao đổi chéo kép không bao giờ tạo giao tử tái tổ hợp: khi hai trao đổi chéo dùng ba hoặc bốn chromatid khác nhau, một số chromatid trong bốn sản phẩm vẫn mang tổ hợp mới. Mather (1938) tổng hợp lập luận rằng, khi không có chromatid interference (các chromatid tham gia các trao đổi chéo được chọn ngẫu nhiên), xác suất tái tổ hợp tiến dần tới ½ khi số trao đổi chéo tăng nhưng không vượt quá ½.

### Khoảng cách bản đồ và tần số hoán vị là hai đại lượng khác nhau

Khoảng cách bản đồ d (cM) được định nghĩa là số trao đổi chéo trung bình giữa hai locus trên một chromatid, nhân 100. Đại lượng này cộng được và có thể lớn hơn 50 cM; một NST dài có thể dài hàng trăm cM. Tần số hoán vị r (ký hiệu f ở các mục trước) thì không cộng được và bị chặn ở 50% (Indira Gandhi National Open University [IGNOU], n.d.).

Hàm chuyển đổi (mapping function) nối hai đại lượng. Hàm Haldane giả định các trao đổi chéo xảy ra độc lập với nhau (không có interference):

$$d = -\tfrac12 \ln(1 - 2r), \qquad r = \tfrac12\left(1 - e^{-2d}\right)$$

(Haldane, 1919/2022), trong bài về cách cộng các giá trị liên kết. Hàm Kosambi (1943) cho phép interference, tức một trao đổi chéo làm giảm khả năng có trao đổi chéo khác ở gần:

$$d = \tfrac14 \ln\frac{1 + 2r}{1 - 2r}, \qquad r = \tfrac12 \tanh(2d).$$

| r | Haldane (cM) | Kosambi (cM) |
|---|---|---|
| 0,01 | 1,0 | 1,0 |
| 0,05 | 5,3 | 5,0 |
| 0,10 | 11,2 | 10,1 |
| 0,17 | 20,8 | 17,7 |
| 0,20 | 25,5 | 21,2 |
| 0,30 | 45,8 | 34,7 |
| 0,40 | 80,5 | 54,9 |
| 0,45 | 115,1 | 73,6 |

*Bảng 5. Đổi tần số hoán vị r sang khoảng cách bản đồ theo hai hàm.*

![Tần số hoán vị r theo khoảng cách bản đồ d](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-4-d6a9cb6c.webp)
*Hình 4. Tần số hoán vị r theo khoảng cách bản đồ d. Đường chấm r = d chỉ trùng hai đường cong ở đoạn gần gốc; cả hai hàm tiệm cận 0,5.*

Với r dưới khoảng 10%, cả hai hàm cho d ≈ r, nên quy tắc "1% hoán vị = 1 cM" là xấp xỉ tốt cho khoảng cách ngắn. Với r = 17% (số liệu ruồi giấm), Haldane cho 20,8 cM và Kosambi cho 17,7 cM. Từ r = 30% trở lên, chênh lệch rất lớn, và tần số hoán vị đo trực tiếp luôn **nhỏ hơn** khoảng cách thật vì bỏ sót các trao đổi chéo chẵn.

```python
import numpy as np
for r in [0.01, 0.05, 0.10, 0.17, 0.20, 0.30, 0.40, 0.45]:
    haldane = -0.5 * np.log(1 - 2 * r) * 100
    kosambi = 0.25 * np.log((1 + 2 * r) / (1 - 2 * r)) * 100
    print(f"r = {r:.2f}: Haldane {haldane:.1f} cM, Kosambi {kosambi:.1f} cM")
```

### Interference và hệ số trùng hợp

Muller (1916) mô tả hiện tượng một trao đổi chéo cản trở sự xuất hiện đồng thời của một trao đổi chéo khác ở gần nó trên cùng cặp NST, gọi là nhiễu (interference). Trong lai ba điểm, nếu hai đoạn trao đổi chéo độc lập với nhau thì tần số DCO kỳ vọng bằng tích f của hai đoạn. **Hệ số trùng hợp** (coefficient of coincidence) c = DCO quan sát / DCO kỳ vọng; **interference** I = 1 − c (IGNOU, n.d.).

Quy tắc "f kép = tích f đơn" vì thế chỉ đúng khi c = 1. Ở phần lớn sinh vật, crossover interference là dương (c < 1): các trao đổi chéo có xu hướng cách xa nhau trên NST (Berchowitz & Copenhaver, 2010). Cơ chế phân tử và ý nghĩa tiến hóa của interference vẫn đang được nghiên cứu (Otto & Payseur, 2019).

<div class="callout callout-example">
<p class="callout-title">Bài tập</p>

Ba gen theo thứ tự A–B–C, f(A–B) = 10%, f(B–C) = 20%. Không có interference: DCO kỳ vọng = 0,1 × 0,2 = 2%. Nếu c = 0,5 thì DCO quan sát = 1%, tức 10 trên 1 000 con lai phân tích thay vì 20. Tần số hoán vị đo trực tiếp giữa A và C bằng 0,1 + 0,2 − 2 × 0,01 = 0,28, nhỏ hơn tổng 0,30 vì lớp DCO trông như không tái tổ hợp khi chỉ xét A và C.

</div>

## 8. Ruồi đực không hoán vị và tái tổ hợp khác nhau giữa hai giới

Ở *Drosophila melanogaster*, giảm phân của ruồi đực bỏ qua cả tái tổ hợp lẫn sự tiếp hợp (synapsis) của NST tương đồng; thay vào đó, một phức hệ protein gồm SNM và MNM giữ các NST tương đồng với nhau trong giảm phân I để chúng phân li đúng (McKee et al., 2012). Vì không có trao đổi chéo, mọi gen trên cùng NST ở ruồi đực liên kết hoàn toàn, đúng như Morgan (1912) đã quan sát. Đây là lý do lai phân tích ruồi đực F1 cho 1 : 1 còn lai phân tích ruồi cái F1 cho bốn lớp.

Sự khác biệt tái tổ hợp giữa hai giới (heterochiasmy) không chỉ có ở ruồi giấm. Lenormand và Dutheil (2005) ghi nhận tần số tái tổ hợp khác nhau giữa hai giới ở hầu hết các loài đã khảo sát và đề xuất chọn lọc ở pha đơn bội như một giải thích. Sardell và Kirkpatrick (2020) tổng quan nhiều giả thuyết và kết luận chưa giả thuyết nào giải thích được mọi trường hợp. Ở người, bản đồ tái tổ hợp mật độ cao của Kong et al. (2002) cho thấy NST có nguồn gốc từ mẹ và từ bố có các điểm tái tổ hợp cực đại ở vị trí khác nhau, và mức tái tổ hợp của NST từ mẹ thay đổi giữa các người mẹ. Chiều hướng "giới nào tái tổ hợp nhiều hơn" thay đổi theo loài, nên không có quy tắc chung.

### Hệ quả cho bài toán nghịch

Nếu một giới không hoán vị, giao tử ab của giới đó là 0,5 (dị hợp đều) hoặc 0 (dị hợp chéo), nên:

| Trường hợp | aabb | Suy ra f |
|---|---|---|
| Hoán vị hai bên, f bằng nhau, dị hợp đều | $\left(\frac{1-f}{2}\right)^2$ | $f = 1 - 2\sqrt{aabb}$ |
| Hoán vị hai bên, f bằng nhau, dị hợp chéo | $\left(\frac{f}{2}\right)^2$ | $f = 2\sqrt{aabb}$ |
| Hoán vị một bên; bên không hoán vị dị hợp đều | $0,5 \times x$ | $x = 2 \cdot aabb$ |
| Hoán vị một bên; bên không hoán vị dị hợp chéo | 0 | không suy ra được từ aabb |

*Bảng 6. Tỉ lệ aabb theo số giới có hoán vị (x là tần số giao tử ab của bên có hoán vị).*

Với ruồi giấm, giả định "f như nhau ở hai giới" là sai, nên công thức $x^2$ không áp dụng cho phép lai F1 × F1. Trước khi dùng bài toán $x^2$, cần biết loài đó có hoán vị ở cả hai giới hay không.

## 9. Ứng dụng, đọc thêm và kết luận

Trong chọn giống, liên kết gen giúp giữ các nhóm tính trạng quý đi cùng nhau, nhưng cũng kéo theo gen bất lợi nằm gần gen mong muốn; hoán vị gen tạo ra tổ hợp mới để chọn lọc (xem [Ứng dụng di truyền học vào chọn giống](/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)). SGK nêu bản đồ di truyền giúp dự đoán tần số các tổ hợp gen mới trong phép lai, có giá trị trong chọn giống và nghiên cứu khoa học (Bộ GD&ĐT, n.d.).

Ở người không thể làm phép lai có kiểm soát, nên liên kết được phát hiện qua phả hệ: LOD score của Morton (1955) ra đời chính cho bài toán này, cộng dồn bằng chứng qua nhiều gia đình. Bản đồ tái tổ hợp mật độ cao của Kong et al. (2002) cho thấy phương pháp đếm tái tổ hợp đã được mở rộng tới hàng nghìn chỉ thị phân tử. Các hướng xa hơn như mất cân bằng liên kết (linkage disequilibrium) trong quần thể, lập bản đồ QTL hay GWAS đều dựa trên cùng ý tưởng: gen nằm gần nhau thì ít bị tái tổ hợp tách ra.

Lần tới gặp một bài liên kết hai cặp gen, bạn có thể làm theo thứ tự này: viết pha của từng bố mẹ, tính tần số giao tử ab của mỗi bên, nhân lại để có aabb, rồi suy ba lớp còn lại bằng Định lý 1. Thấy 9 : 3 : 3 : 1 thì đừng vội kết luận phân li độc lập. Khi tự làm thí nghiệm hoặc đọc một bài báo, hãy tìm số đếm từng lớp chứ không chỉ tỉ lệ, rồi chạy đoạn code ở mục 4 để có $\hat f$, khoảng tin cậy và LOD. Còn khi đổi f sang cM, dùng Bảng 5 thay vì quy tắc 1% = 1 cM nếu f vượt khoảng 10%. Bài sau trong series chuyển sang [di truyền ngoài nhân](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/), nơi các quy luật dựa trên NST trong nhân không còn áp dụng.

## Câu hỏi thường gặp

**Tần số hoán vị gen tối đa là bao nhiêu?** 50%. Một chromatid có số điểm trao đổi chéo chẵn giữa hai locus vẫn mang tổ hợp alen của bố mẹ, nên dù hai gen cách xa đến đâu, tỉ lệ giao tử hoán vị cũng không vượt quá một nửa (Bộ GD&ĐT, n.d.; Mather, 1938). Khoảng cách bản đồ tính bằng cM thì có thể lớn hơn 50.

**Tỉ lệ 9 : 3 : 3 : 1 có chắc là phân li độc lập không?** Không. Tỉ lệ này chỉ cho biết aabb = 1/16. Phép lai AB/ab (liên kết hoàn toàn) × Ab/aB (f = 25%) cũng cho aabb = 1/16. Muốn kết luận, cần lai phân tích hoặc biết f như nhau và cùng pha ở hai bên.

**Vì sao thí nghiệm của Morgan lai phân tích ruồi đực F1?** Ruồi giấm đực không có trao đổi chéo trong giảm phân (McKee et al., 2012), nên lai phân tích ruồi đực cho thấy liên kết hoàn toàn, còn lai phân tích ruồi cái cho thấy hoán vị.

**1% hoán vị có đúng bằng 1 cM không?** Chỉ gần đúng khi tần số hoán vị nhỏ, dưới khoảng 10%. Với f = 17%, hàm Haldane cho 20,8 cM và hàm Kosambi cho 17,7 cM.

**Cần bao nhiêu con lai để ước lượng f?** Phụ thuộc độ chính xác mong muốn: SE = $\sqrt{f(1-f)/N}$. Với f khoảng 0,17, 100 con cho SE ≈ 0,038, còn 2 300 con cho SE ≈ 0,0078. Mô phỏng ở mục 3 cho thấy 50 con không đủ để phân biệt f = 20% với f = 30%.

## Tài liệu tham khảo

Agresti, A., & Coull, B. A. (1998). Approximate is better than "exact" for interval estimation of binomial proportions. *The American Statistician, 52*(2), 119–126. https://doi.org/10.1080/00031305.1998.10480550

Allard, R. W. (1956). Formulas and tables to facilitate the calculation of recombination values in heredity. *Hilgardia, 24*(10), 235–278. https://doi.org/10.3733/hilg.v24n10p235

Berchowitz, L. E., & Copenhaver, G. P. (2010). Genetic interference: Don't stand so close to me. *Current Genomics, 11*(2), 91–102. https://doi.org/10.2174/138920210790886835

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (Bài 11: Liên kết gen và hoán vị gen). NXB Giáo dục Việt Nam.

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

Creighton, H. B., & McClintock, B. (1931). A correlation of cytological and genetical crossing-over in *Zea mays*. *Proceedings of the National Academy of Sciences, 17*(8), 492–497. https://doi.org/10.1073/pnas.17.8.492

Fisher, R. A., & Balmukand, B. (1928). The estimation of linkage from the offspring of selfed heterozygotes. *Journal of Genetics, 20*(1), 79–92. https://doi.org/10.1007/BF02983317

Haldane, J. B. S. (1919). The probable errors of calculated linkage values, and the most accurate method of determining gametic from certain zygotic series. *Journal of Genetics, 8*(4), 291–297. https://doi.org/10.1007/BF02983270

Haldane, J. B. S. (2022). The combination of linkage values, and the calculation of distances between the loci of linked factors. In *Selected genetic papers of J.B.S. Haldane* (pp. 385–395). Routledge. https://doi.org/10.4324/9781315768694-37 (Original work published 1919)

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 2: Gene mapping* (Unit 6: Linkage, crossing over and mapping techniques). IGNOU. https://egyankosh.ac.in/bitstream/123456789/88455/3/Block-2.pdf

Kong, A., Gudbjartsson, D. F., Sainz, J., Jonsdottir, G. M., Gudjonsson, S. A., Richardsson, B., Sigurdardottir, S., Barnard, J., Hallbeck, B., Masson, G., Shlien, A., Palsson, S. T., Frigge, M. L., Thorgeirsson, T. E., Gulcher, J. R., & Stefansson, K. (2002). A high-resolution recombination map of the human genome. *Nature Genetics, 31*(3), 241–247. https://doi.org/10.1038/ng917

Kosambi, D. D. (1943). The estimation of map distances from recombination values. *Annals of Eugenics, 12*(1), 172–175. https://doi.org/10.1111/j.1469-1809.1943.tb02321.x

Koszul, R., Meselson, M., Van Doninck, K., Vandenhaute, J., & Zickler, D. (2012). The centenary of Janssens's chiasmatype theory. *Genetics, 191*(2), 309–317. https://doi.org/10.1534/genetics.112.139733

Lenormand, T., & Dutheil, J. (2005). Recombination difference between sexes: A role for haploid selection. *PLoS Biology, 3*(3), e63. https://doi.org/10.1371/journal.pbio.0030063

Mather, K. (1938). Crossing-over. *Biological Reviews, 13*(3), 252–292. https://doi.org/10.1111/j.1469-185X.1938.tb00516.x

McKee, B. D., Yan, R., & Tsai, J.-H. (2012). Meiosis in male *Drosophila*. *Spermatogenesis, 2*(3), 167–184. https://doi.org/10.4161/spmg.21800

Morgan, T. H. (1911). Random segregation versus coupling in Mendelian inheritance. *Science, 34*(873), 384. https://doi.org/10.1126/science.34.873.384

Morgan, T. H. (1912). Complete linkage in the second chromosome of the male of *Drosophila*. *Science, 36*(934), 719–720. https://doi.org/10.1126/science.36.934.719

Morton, N. E. (1955). Sequential tests for the detection of linkage. *American Journal of Human Genetics, 7*(3), 277–318. https://pmc.ncbi.nlm.nih.gov/articles/PMC1716611/

Muller, H. J. (1916). The mechanism of crossing-over. *The American Naturalist, 50*(592), 193–221. https://doi.org/10.1086/279534

Otto, S. P., & Payseur, B. A. (2019). Crossover interference: Shedding light on the evolution of recombination. *Annual Review of Genetics, 53*, 19–44. https://doi.org/10.1146/annurev-genet-040119-093957

Sardell, J. M., & Kirkpatrick, M. (2020). Sex differences in the recombination landscape. *The American Naturalist, 195*(2), 361–379. https://doi.org/10.1086/704943

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953
