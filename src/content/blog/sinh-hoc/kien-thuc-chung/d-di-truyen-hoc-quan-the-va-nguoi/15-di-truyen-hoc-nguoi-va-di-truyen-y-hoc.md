---
title: >-
  Di truyền học người và di truyền y học: phả hệ, trẻ đồng sinh, hội chứng và
  liệu pháp gen
type: article
tags:
  - article
  - biology
  - human-genetics
  - medical-genetics
  - evidence-based-review
section: Sinh học
folder: Sinh học / Kiến thức chung / D - Di truyền học quần thể và người
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 15 - Di truyền học người và
  di truyền y học.md
url: /blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/
topic: biology
updated: '2026-12-06'
date: '2026-12-06'
status: draft
order: 15
translationUrl: /en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/
translationTitle: 'Human and Medical Genetics: Pedigrees, Twins, Syndromes and Gene Therapy'
description: >-
  Phả hệ và xác suất 1/3 AA : 2/3 Aa, trẻ đồng sinh và hệ số di truyền, hội
  chứng NST, bệnh đơn gen, ung thư di truyền và liệu pháp gen theo y văn.
isIndex: false
---
Di truyền học người nghiên cứu sự di truyền ở người bằng ba nhóm phương pháp chính: phả hệ, trẻ đồng sinh, và tế bào – phân tử; di truyền y học dùng các phương pháp đó để tìm cơ chế, chẩn đoán, phòng ngừa và điều trị bệnh di truyền. Gộp 50 năm nghiên cứu sinh đôi, hệ số di truyền trung bình của các tính trạng người là 49% (Polderman et al., 2015), nên hầu như không tính trạng nào thuần "do gen" hay thuần "do môi trường". Nhiều ví dụ cổ điển đã được cập nhật: tai có túm lông không liên kết Y (Lee et al., 2004), hồng cầu hình liềm là bệnh lặn trên NST thường, liệu pháp gen đã qua thử nghiệm pha 3 (Russell et al., 2017; Frangoul et al., 2024). Bài dành cho học sinh chuyên Sinh, sinh viên Sinh học, Y – Dược và giáo viên THPT, kèm code Python kiểm tra xác suất phả hệ và bảng tra nhanh.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Phả hệ**: vẽ theo ký hiệu chuẩn NSGC; dãy xác suất 1/3 AA : 2/3 Aa → 2/5 : 3/5 → 1/2 : 1/2 suy ra từ xác suất có điều kiện.
- **Trẻ đồng sinh** dùng để ước lượng hệ số di truyền, một tham số của quần thể; chiều cao người trưởng thành có hệ số di truyền 0,87–0,93 ở nam (Silventoinen et al., 2003).
- **NST Y**: chưa có tính trạng hình thái nào ở người được chứng minh là liên kết Y; tật dính ngón kiểu 1 là bệnh trội trên NST thường.
- **Bệnh và liệu pháp**: hồng cầu hình liềm lặn trên NST thường; bệnh bạch cầu tủy mạn gắn với chuyển đoạn t(9;22); liệu pháp bổ sung gen và chỉnh sửa gen đã có kết quả thử nghiệm pha 3.

</div>

## 1. Di truyền học người là gì và nghiên cứu bằng cách nào

Di truyền học người (human genetics) nghiên cứu cách các tính trạng và bệnh truyền qua các thế hệ người. Ở người không thể chọn cặp lai như với ruồi giấm hay đậu Hà Lan; một thế hệ kéo dài hai đến ba chục năm, mỗi gia đình chỉ có vài con. Vì thế phải suy luận gián tiếp từ dữ liệu sẵn có.

| Nhóm phương pháp | Trả lời câu hỏi gì | Giới hạn chính |
|---|---|---|
| Phả hệ (pedigree) | Tính trạng trội hay lặn, gen trên NST thường hay NST giới tính | Gia đình nhỏ, ít thế hệ, dễ lệch do ngẫu nhiên |
| Trẻ đồng sinh (twin study) | Bao nhiêu phần biến dị của một tính trạng trong quần thể gắn với khác biệt di truyền | Dựa trên giả định về môi trường chung của hai trẻ |
| Tế bào – phân tử | Bộ NST (karyotype), gen, protein cụ thể gây bệnh | Cần phòng thí nghiệm, nhưng cho bằng chứng trực tiếp nhất |

Ba nhóm bổ sung cho nhau: phả hệ đặt giả thuyết, dữ liệu phân tử kiểm tra nó (mục 4 có một ví dụ rõ). Di truyền y học (medical genetics) là phần ứng dụng: tìm cơ chế gây bệnh di truyền, chẩn đoán, tư vấn, phòng ngừa và chữa trị. Phần băng NST và karyotype có trong [bài về băng NST, karyotype và hemoglobin](/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/).

## 2. Phương pháp phả hệ: ký hiệu, suy luận và xác suất

Phương pháp phả hệ theo dõi một tính trạng qua nhiều thế hệ trong một dòng họ để biết tính trạng trội hay lặn, do một hay nhiều gen, và gen nằm trên NST thường hay NST giới tính.

### 2.1. Ký hiệu chuẩn

Ký hiệu phả hệ có chuẩn quốc tế do Hội Tư vấn Di truyền Quốc gia Hoa Kỳ (National Society of Genetic Counselors, NSGC) khuyến nghị từ năm 1995. Bản đánh giá năm 2008 kết luận đây là chuẩn duy nhất được thừa nhận nhất quán để vẽ tiền sử bệnh gia đình (Bennett et al., 2008). Bản cập nhật năm 2022 không thêm ký hiệu mới; nó làm rõ cách ghi giới tính khi sinh và bản dạng giới, và điều chỉnh cách thể hiện người mang gen. Khi vẽ phả hệ lâm sàng, bạn nên tra trực tiếp bản này (Bennett et al., 2022).

![Ký hiệu phả hệ cơ bản và một phả hệ mẫu, tự vẽ theo University of Iowa (n.d.) dựa trên khuyến nghị NSGC](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-1-c5352a9b.webp)
*Hình 1. Ký hiệu phả hệ cơ bản và một phả hệ mẫu, tự vẽ theo University of Iowa (n.d.) dựa trên khuyến nghị NSGC.*

Hai chi tiết dễ quên khi vẽ: sinh đôi cùng trứng có thêm vạch ngang nối hai nhánh, và người đầu dò (proband), tức người bệnh đầu tiên đưa gia đình đến với thầy thuốc, được đánh dấu bằng mũi tên (University of Iowa, n.d.). Thế hệ đánh số La Mã, từng người đánh số Ả Rập từ trái sang phải; "II-2" là người thứ hai của thế hệ thứ hai.

### 2.2. Suy luận kiểu di truyền

Với bệnh do một gen có hai alen, có ba quy tắc suy luận chắc chắn:

1. **Bố mẹ đều không bệnh mà sinh con bệnh** → bệnh do alen lặn. Nếu alen gây bệnh là trội, ít nhất một trong hai bố mẹ phải mang nó và biểu hiện bệnh.
2. **Bệnh lặn, con gái bị bệnh mà bố không bệnh** → gen nằm trên NST thường. Nếu gen nằm trên X, con gái bệnh có kiểu gen $X^aX^a$ và phải nhận một $X^a$ từ bố; bố chỉ có một X nên sẽ là $X^aY$ và bị bệnh.
3. **Mẹ bị bệnh lặn mà có con trai không bệnh** → gen nằm trên NST thường. Nếu gen trên X, mẹ $X^aX^a$ chỉ cho được $X^a$, và con trai nhận X từ mẹ sẽ là $X^aY$.

Cả ba quy tắc suy ra từ cơ chế di truyền liên kết X (xem [bài Di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/)). Chiều ngược lại thì không chắc: con gái bị bệnh lặn mà bố cũng bị bệnh thì gen trên X hay trên NST thường đều giải thích được.

Dấu hiệu "tính trạng lặn gặp nhiều ở nam thì gen nằm trên X" chỉ là **gợi ý**, vì một phả hệ thật chỉ có vài người bệnh. Giả sử bệnh lặn trên NST thường, mỗi người bệnh là nam với xác suất 1/2. Với bốn người bệnh, xác suất để ít nhất ba người là nam bằng bao nhiêu?

```python
from math import comb

# Bệnh lặn trên NST thường: mỗi người bệnh là nam với xác suất 1/2
n = 4                                   # số người bệnh trong phả hệ
for k in range(n + 1):
    p = comb(n, k) * 0.5 ** n
    print(f"{k}/{n} người bệnh là nam: {p:.4f}")
p_it_nhat_3 = sum(comb(n, k) for k in (3, 4)) * 0.5 ** n
print(f"P(ít nhất 3/4 là nam) = {p_it_nhat_3:.4f}")
# ... 4/4 người bệnh là nam: 0.0625
# P(ít nhất 3/4 là nam) = 0.3125
```

Gần một phần ba số phả hệ bốn người bệnh do gen trên NST thường vẫn "trông như" ưu thế nam. Muốn kết luận chặt hơn phải gộp nhiều gia đình và kiểm định tỉ lệ phân li (xem [bài Kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)). Trong một phả hệ đơn lẻ, chỉ ba quy tắc chắc chắn ở trên là căn cứ đáng tin.

Ghép lại, một bài tập phả hệ giải theo bốn bước:

```mermaid
flowchart TB
    A["B1. Trội hay lặn?<br/>Tìm cặp bố mẹ cùng kiểu hình<br/>sinh con khác kiểu hình"] --> B["B2. Quy ước gen<br/>A: bình thường, a: bệnh (nếu bệnh lặn)"]
    B --> C["B3. NST thường hay X?<br/>Dùng ba quy tắc chắc chắn,<br/>coi ưu thế nam chỉ là gợi ý"]
    C --> D["B4. Kiểu gen từng người<br/>Bắt đầu từ người có kiểu hình lặn,<br/>suy ngược lên bố mẹ và xuống con"]
    D --> E["Tính xác suất<br/>cho người được hỏi"]
```

### 2.3. Xác suất có điều kiện trong bài tập phả hệ

Bảng sau là kết quả quen thuộc khi giải bài tập phả hệ với gen trên NST thường. Dưới đây là cách suy ra từng dòng.

| Bố | Mẹ | Con có kiểu hình trội có xác suất kiểu gen |
|---|---|---|
| Aa | Aa | 1/3 AA : 2/3 Aa |
| Aa | 1/3 AA : 2/3 Aa | 2/5 AA : 3/5 Aa |
| 1/3 AA : 2/3 Aa | 1/3 AA : 2/3 Aa | 1/2 AA : 1/2 Aa |

**Dòng 1.** Phép lai Aa × Aa cho AA : Aa : aa = 1/4 : 1/2 : 1/4. Biết người con có kiểu hình trội nghĩa là đã loại khả năng aa, nên phải chia lại cho xác suất kiểu hình trội 3/4. Theo định lý Bayes:

$$P(AA \mid \text{trội}) = \frac{P(AA)}{P(\text{trội})} = \frac{1/4}{3/4} = \frac{1}{3}, \qquad P(Aa \mid \text{trội}) = \frac{1/2}{3/4} = \frac{2}{3}$$

Đây là chỗ hay nhầm. Người anh không bệnh của một người bệnh lặn có xác suất mang gen là 2/3, không phải 1/2. Con số 1/2 là xác suất Aa của một đứa con *chưa biết kiểu hình*.

**Dòng 2.** Người thứ hai có kiểu gen 1/3 AA : 2/3 Aa. Cách nhanh nhất là đổi sang tỉ lệ giao tử: $A = 1/3 + (2/3)(1/2) = 2/3$, $a = 1/3$. Người Aa cho A = a = 1/2. Đời con có AA = (1/2)(2/3) = 1/3; Aa = (1/2)(1/3) + (1/2)(2/3) = 1/2; aa = (1/2)(1/3) = 1/6. Xác suất con có kiểu hình trội là 1 − 1/6 = 5/6, nên:

$$P(AA \mid \text{trội}) = \frac{1/3}{5/6} = \frac{2}{5}, \qquad P(Aa \mid \text{trội}) = \frac{1/2}{5/6} = \frac{3}{5}$$

**Dòng 3.** Mỗi bên cho A = 2/3, a = 1/3. Đời con có AA = 4/9, Aa = 2 × (2/3)(1/3) = 4/9, aa = 1/9. Chia cho 8/9 được AA = Aa = 1/2.

Quy tắc chung: tính tỉ lệ kiểu gen đời con, bỏ kiểu gen trái với thông tin đã biết, rồi chia cho tổng còn lại. Code dưới đây kiểm tra cả ba dòng bằng phân số chính xác; nền tảng định lý Bayes có trong [bài Probability](/blog/probability-biology/).

```python
from fractions import Fraction as F

def giao_tu(p_AA, p_Aa):
    """Tỉ lệ giao tử A và a của một người có xác suất kiểu gen (AA, Aa)."""
    A = p_AA + p_Aa * F(1, 2)
    return A, 1 - A

def con_kieu_hinh_troi(bo, me):
    """bo, me: (P(AA), P(Aa)). Trả về P(AA | trội), P(Aa | trội), P(trội)."""
    A1, a1 = giao_tu(*bo)
    A2, a2 = giao_tu(*me)
    AA, Aa, aa = A1 * A2, A1 * a2 + a1 * A2, a1 * a2
    troi = AA + Aa
    return AA / troi, Aa / troi, troi

Aa = (F(0), F(1))               # dị hợp chắc chắn
nghi = (F(1, 3), F(2, 3))       # 1/3 AA : 2/3 Aa
for ten, bo, me in [("Aa x Aa", Aa, Aa),
                    ("Aa x (1/3 AA : 2/3 Aa)", Aa, nghi),
                    ("(1/3:2/3) x (1/3:2/3)", nghi, nghi)]:
    pAA, pAa, troi = con_kieu_hinh_troi(bo, me)
    print(f"{ten:26s} P(trội)={troi}  AA={pAA}  Aa={pAa}")
# Aa x Aa                    P(trội)=3/4  AA=1/3  Aa=2/3
# Aa x (1/3 AA : 2/3 Aa)     P(trội)=5/6  AA=2/5  Aa=3/5
# (1/3:2/3) x (1/3:2/3)      P(trội)=8/9  AA=1/2  Aa=1/2
```

![Xác suất kiểu gen của người con có kiểu hình trội trong ba phép lai, tính bằng code ở trên](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-2-078ca8fc.webp)
*Hình 2. Xác suất kiểu gen của người con có kiểu hình trội trong ba phép lai, tính bằng code ở trên.*

<div class="callout callout-warning">
<p class="callout-title">Bẫy hay gặp: nhiều con của cùng một cặp vợ chồng</p>

Ví dụ minh hoạ (số tự tính): vợ và chồng đều không bệnh, mỗi người có một anh hoặc chị ruột mắc cùng một bệnh lặn trên NST thường, nên mỗi người có xác suất Aa là 2/3. Xác suất để **cả hai con đầu** đều không bệnh là bao nhiêu? Cách sai là tính cho một con, $1 - (4/9)(1/4) = 8/9$, rồi bình phương thành 64/81 ≈ 0,790. Sai vì kiểu gen của bố mẹ là **chung** cho mọi đứa con. Nếu bố mẹ không cùng là Aa thì chắc chắn không con nào bệnh; nếu cả hai là Aa (xác suất 4/9) thì mỗi con có 3/4 khả năng không bệnh. Cách đúng là chia trường hợp theo kiểu gen bố mẹ: $5/9 + (4/9)(3/4)^2 = 29/36 \approx 0{,}806$.

</div>

```python
from fractions import Fraction as F

# Vợ và chồng đều bình thường, mỗi người có anh/chị/em ruột mắc bệnh lặn
p_ca_hai_Aa = F(2, 3) * F(2, 3)          # = 4/9

# Cách đúng: chia theo trường hợp kiểu gen của bố mẹ
dung = (1 - p_ca_hai_Aa) * 1 + p_ca_hai_Aa * F(3, 4) ** 2
# Cách sai: coi hai con độc lập
p_mot_con_binh_thuong = 1 - p_ca_hai_Aa * F(1, 4)  # = 8/9
sai = p_mot_con_binh_thuong ** 2

print("Đúng:", dung, float(round(dung, 4)))   # Đúng: 29/36 0.8056
print("Sai :", sai, float(round(sai, 4)))     # Sai : 64/81 0.7901
```

## 3. Phương pháp nghiên cứu trẻ đồng sinh: từ "gen hay môi trường" đến hệ số di truyền

Chiều cao hay huyết áp biến thiên liên tục và chịu ảnh hưởng của nhiều gen lẫn môi trường; trẻ đồng sinh là cách cổ điển để tách hai nguồn biến dị này.

### 3.1. Sinh đôi cùng trứng và khác trứng

Sinh đôi cùng trứng (monozygotic, MZ) bắt nguồn từ một hợp tử tách thành hai phôi, nên hai trẻ cùng giới và có bộ gen gần như giống hệt nhau. Sinh đôi khác trứng (dizygotic, DZ) bắt nguồn từ hai trứng thụ tinh riêng; hai trẻ giống nhau về di truyền như anh chị em ruột, trung bình chung khoảng một nửa số alen.

Chữ "gần như" có cơ sở. Giải trình tự các cặp sinh đôi cùng trứng ở Iceland cùng bố mẹ và con của họ cho thấy hai trẻ khác nhau trung bình 5,2 đột biến phát sinh sớm trong phát triển phôi, và khoảng 15% số cặp có nhiều đột biến loại này chỉ ở một người (Jonsson et al., 2021). "Cùng kiểu gen" là phép xấp xỉ tốt, không tuyệt đối.

### 3.2. Hệ số di truyền là gì và không là gì

Hệ số di truyền (heritability, $h^2$) cho biết bao nhiêu phần phương sai kiểu hình của một tính trạng **trong một quần thể** gắn với khác biệt di truyền. Từ thời Sewall Wright và Ronald Fisher, nó được định nghĩa là một **tham số của quần thể**, không đơn vị, dùng để so sánh vai trò tương đối của gen và môi trường (Visscher et al., 2008).

Hai loại cặp sinh đôi được giả định chung môi trường gia đình như nhau, nên phần cặp cùng trứng giống nhau hơn được quy cho di truyền. Công thức Falconer cổ điển (Falconer & Mackay, 1996):

$$h^2 = 2\,(r_{MZ} - r_{DZ}), \qquad c^2 = r_{MZ} - h^2, \qquad e^2 = 1 - r_{MZ}$$

trong đó $c^2$ là phần môi trường chung của hai trẻ (gia đình, chế độ ăn thời nhỏ) và $e^2$ là phần môi trường riêng, gồm cả sai số đo. Ví dụ với số liệu giả định:

```python
# Ví dụ minh hoạ công thức Falconer, số liệu giả định
r_MZ, r_DZ = 0.80, 0.45                 # tương quan trong cặp cùng trứng / khác trứng
h2 = 2 * (r_MZ - r_DZ)                  # hệ số di truyền ước lượng
c2 = r_MZ - h2                          # phần môi trường chung
e2 = 1 - r_MZ                           # phần môi trường riêng (gồm sai số đo)
print(f"h2 = {h2:.2f}, c2 = {c2:.2f}, e2 = {e2:.2f}")
# h2 = 0.70, c2 = 0.10, e2 = 0.20
```

Vì $h^2$ là tham số của quần thể, có ba hệ quả dễ bị hiểu sai:

- **Không áp dụng cho một người.** $h^2 = 0{,}8$ về chiều cao không có nghĩa 80% chiều cao của bạn "do gen"; nó nói về *sự khác nhau giữa các người* trong quần thể được nghiên cứu.
- **Thay đổi theo quần thể và môi trường**, ví dụ giữa nam và nữ (mục 3.3).
- **Cao không có nghĩa là không thay đổi được.** Nó không dự báo trung bình khi môi trường đổi, đúng ý khái niệm mức phản ứng trong [bài Di truyền ngoài nhân, môi trường và biến dị](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

### 3.3. Năm mươi năm nghiên cứu sinh đôi nói gì

Phân tích gộp lớn nhất về chủ đề này tổng hợp 17.804 tính trạng từ 2.748 công bố về sinh đôi trong khoảng 50 năm. Hệ số di truyền trung bình qua mọi tính trạng là 49%. Với 69% số tính trạng, mức giống nhau giữa hai trẻ sinh đôi giải thích được bằng một mô hình đơn giản, trong đó sự giống nhau chỉ đến từ biến dị di truyền cộng gộp (Polderman et al., 2015).

Chiều cao là ví dụ rõ. Silventoinen và cộng sự phân tích 30.111 cặp sinh đôi trọn vẹn ở tám nước. Hệ số di truyền của chiều cao người trưởng thành ở nam là 0,87–0,93 và gần như không khác giữa các nước; ở nữ thấp hơn và dao động nhiều hơn, 0,68–0,84 theo mô hình có thành phần môi trường chung (Silventoinen et al., 2003). Chiều cao trung bình của nam vẫn chênh từ 177 cm (Ý) đến 184 cm (Hà Lan), với số đo phần lớn do người tham gia tự khai (bảy trên tám quần thể). Hai điều không mâu thuẫn: hệ số di truyền mô tả biến dị *trong* từng quần thể, còn chênh lệch *giữa* các quần thể có thể do môi trường.

![Hệ số di truyền của chiều cao theo giới ở tám nước (Silventoinen et al., 2003), so với trung bình mọi tính trạng (Polderman et al., 2015)](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-3-e8448513.webp)
*Hình 3. Hệ số di truyền của chiều cao theo giới ở tám nước (Silventoinen et al., 2003), so với trung bình mọi tính trạng (Polderman et al., 2015).*

Màu mắt thì từng được dạy như chuỗi trội lặn một gen. Nghiên cứu liên kết toàn hệ gen (GWAS) trên gần 195.000 người tìm thấy 61 vùng gen liên quan, 50 vùng chưa từng biết; các biến thể phổ biến giải thích 53,2% biến dị màu mắt (Simcoe et al., 2021). Màu mắt là tính trạng đa gen. Nhóm máu ABO thì vẫn là ví dụ tốt về một gen nhiều alen ([bài Quy luật Mendel](/blog/quy-luat-mendel/)).

## 4. Có tính trạng nào thật sự liên kết Y?

Hai ví dụ hay được nêu cho di truyền liên kết Y ở người là tai có túm lông và tật dính ngón. Cả hai đều không đứng vững trước dữ liệu hiện nay.

### 4.1. Tai có túm lông

Tai có túm lông (lông mọc dài ở vành tai) thành ví dụ kinh điển vì trong các phả hệ được mô tả nó chỉ gặp ở nam; Stern, Centerwall và Sarkar đã công bố dữ liệu mới về "vấn đề liên kết Y" của tính trạng này từ năm 1964 (Stern et al., 1964). Phần lớn NST Y không tái tổ hợp với X, nên được truyền nguyên khối từ bố sang con trai, và đột biến tích luỹ dần chia nó thành các nhánh gọi là haplogroup. Nếu túm lông tai do gen trên vùng này, mọi người mang tính trạng phải thuộc cùng một nhánh hoặc vài nhánh gần nhau.

Lee và cộng sự định kiểu haplotype NST Y ở những người đàn ông Nam Ấn Độ có túm lông tai. Haplotype của họ rải trên **nhiều nhánh** của cây phả hệ NST Y, và phổ haplogroup không khác nhóm đối chứng. Nhóm tác giả kết luận tính trạng không thể liên kết Y trong quần thể này, và khó có khả năng liên kết Y ở bất kỳ quần thể nào (Lee et al., 2004). Thứ bị bác bỏ ở đây là ví dụ hình thái, không phải vai trò của NST Y: chính việc truyền nguyên khối theo dòng cha biến nó thành công cụ để kiểm tra giả thuyết.

### 4.2. Tật dính ngón kiểu 1

Bosse và cộng sự nghiên cứu một phả hệ lớn ở Đức mắc tật dính ngón kiểu 1 (syndactyly type 1), có màng nối giữa **ngón tay 3 và 4** và/hoặc **ngón chân 2 và 3**. Tật di truyền **trội trên NST thường**; phân tích liên kết định vị gen ở **2q34–q36** với điểm LOD tối đa 12,40 (Bosse et al., 2000), rất cao so với ngưỡng 3 thường dùng.

Câu "dính ngón 2–3, gen trên Y, chỉ gặp ở nam" vì thế cần viết lại thành "dính ngón chân 2–3 và/hoặc ngón tay 3–4, trội trên NST thường, gặp ở cả hai giới".

## 5. Hội chứng và bệnh di truyền: cơ chế và kiểu di truyền

Bệnh di truyền ở người chia thành bệnh do đột biến NST (số lượng hoặc cấu trúc) và bệnh di truyền phân tử do đột biến gen; Bảng 1 ở cuối mục tóm tắt các ví dụ.

### 5.1. Bất thường số lượng NST

Lệch bội (aneuploidy), tức thừa hoặc thiếu một NST, là bất thường NST được phát hiện nhiều nhất ở người, gặp ở ít nhất 5% số thai được nhận biết lâm sàng. Phần lớn thai lệch bội chết trong tử cung, nên đây là nguyên nhân di truyền hàng đầu gây sảy thai; một số vẫn sống đến khi sinh (Hassold & Hunt, 2001). Cơ chế chung là **không phân li** (nondisjunction) của một cặp NST trong giảm phân, tạo giao tử n+1 hoặc n−1; cơ chế giảm phân được trình bày trong [bài Đột biến nhiễm sắc thể](/blog/dot-bien-nhiem-sac-the/).

Hội chứng Down gặp ở khoảng 1/700 trẻ sơ sinh, phần lớn là trisomy 21 tự do. Sai sót thường xảy ra khi tạo trứng, đôi khi khi tạo tinh trùng, và khả năng sinh con mắc Down tăng theo tuổi mẹ. Một số ca ít hơn do một phần NST 21 chuyển đoạn sang NST khác (MedlinePlus Genetics, n.d.-c). Trisomy 13 (hội chứng Patau) gặp ở khoảng 1/16.000 trẻ sơ sinh, trisomy 18 (hội chứng Edwards) ở khoảng 1/5.000 trẻ sinh sống. Phần lớn ca của cả hai không thừa hưởng mà do không phân li khi tạo trứng hoặc tinh trùng (MedlinePlus Genetics, n.d.-l, n.d.-m).

Bất thường số lượng NST giới tính thường biểu hiện nhẹ hơn. Klinefelter (47,XXY) gặp ở khoảng 1/650 trẻ nam, là rối loạn NST giới tính phổ biến nhất (MedlinePlus Genetics, n.d.-f). Turner (45,X hoặc một X biến đổi) gặp ở khoảng 1/2.000 trẻ nữ, thường phát sinh ngẫu nhiên khi tạo giao tử hoặc ở phôi sớm (MedlinePlus Genetics, n.d.-i). Hội chứng 3X (47,XXX) và 47,XYY mỗi loại gặp ở khoảng 1/1.000 trẻ cùng giới; nhiều người không có biểu hiện đặc biệt, và với 3X ước tính chỉ khoảng 10% được chẩn đoán (MedlinePlus Genetics, n.d.-a, n.d.-j). Vì vậy nên gọi theo bộ NST thay cho tên cũ "siêu nữ", "siêu nam", vốn gợi ý sai về một người "vượt trội".

### 5.2. Bất thường cấu trúc NST

**Bệnh bạch cầu tủy mạn (chronic myeloid leukemia, CML).** Năm 1973, Janet Rowley dùng phương pháp nhuộm huỳnh quang quinacrine và nhuộm Giemsa để nhận ra một bất thường NST nhất quán trong tế bào CML (Rowley, 1973). Ngày nay, bất thường đó được mô tả là **chuyển đoạn tương hỗ** t(9;22)(q34;q11) giữa NST 9 và NST 22. NST 22 bị rút ngắn sau chuyển đoạn được gọi là NST Philadelphia. Chỗ nối tạo ra gen dung hợp BCR-ABL1, mã hoá một tyrosine kinase hoạt động liên tục, giữ cho tế bào tăng sinh, ức chế biệt hoá và chống chết tế bào (Kang et al., 2016). Như vậy "ung thư máu do mất đoạn NST 21" hay "mất đoạn 22" đều không đúng: NST 22 ngắn đi vì đổi đoạn với NST 9, còn NST 21 không liên quan. Karyotype der(22) có trong [bài về băng NST và karyotype](/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/).

**Hội chứng DiGeorge.** Tên chính xác hơn là hội chứng mất đoạn 22q11.2, một **vi mất đoạn** quá nhỏ để thấy bằng karyotype thông thường. Đây là hội chứng vi mất đoạn NST phổ biến nhất, ước tính khoảng 1/1.000 thai, và phần lớn ca phát sinh mới (de novo) chứ không thừa hưởng từ bố mẹ (McDonald-McGinn et al., 2015).

**Hội chứng tiếng mèo kêu (cri du chat).** Mất đoạn đầu mút cánh ngắn NST số 5 (5p−) khiến trẻ có tiếng khóc cao giống tiếng mèo, kèm chậm phát triển và đầu nhỏ. Tần suất ước tính 1/20.000 đến 1/50.000 trẻ sơ sinh. Khoảng 10% ca thừa hưởng bất thường từ bố hoặc mẹ không bệnh mang một sắp xếp lại NST cân bằng (MedlinePlus Genetics, n.d.-b).

### 5.3. Bệnh đơn gen

**Hồng cầu hình liềm: lặn ở mức bệnh.** Bệnh hồng cầu hình liềm (sickle cell disease) do đột biến gen HBB mã hoá tiểu đơn vị β-globin. Hemoglobin mang β-globin đột biến (HbS) polymer hoá khi thiếu oxygen, làm hồng cầu biến dạng hình liềm. Mỗi năm có khoảng 300.000 đến 400.000 trẻ sinh ra mắc bệnh trên thế giới (Kato et al., 2018). Bệnh di truyền theo kiểu **lặn trên NST thường**: phải có biến thể ở cả hai bản sao gen mới gây bệnh, còn bố mẹ của người bệnh thường mỗi người mang một bản sao và không có triệu chứng (MedlinePlus Genetics, n.d.-h).

Chữ "trội" hay bị gắn vào bệnh này vì người ta nhìn ở mức protein: người dị hợp tạo cả HbA lẫn HbS, nên hai alen đồng trội. Ở mức bệnh, người dị hợp thường không mắc bệnh, nên alen gây bệnh là lặn. HbS cũng là ví dụ kinh điển của **gen đa hiệu**: một đột biến điểm gây thiếu máu, tắc mạch và tổn thương nhiều cơ quan. Cơ chế đột biến thay thế ở HBB có trong [bài Đột biến gen](/blog/dot-bien-gen/).

**Phenylketonuria (PKU).** Năm 1934, Asbjørn Følling mô tả việc bài tiết phenylpyruvic acid trong nước tiểu đi kèm chậm phát triển trí tuệ (Følling, 1934). Nay PKU được hiểu là thiếu phenylalanine hydroxylase (PAH): phenylalanine không chuyển thành tyrosine mà tích tụ, gây độc cho não. Bệnh lặn trên NST thường, gặp ở khoảng 1/10.000 trẻ sơ sinh, phát hiện sớm nhờ sàng lọc sơ sinh (van Spronsen et al., 2021). Phương pháp sàng lọc hàng loạt đầu tiên do Guthrie và Susi công bố năm 1963 (Guthrie & Susi, 1963). Trẻ được phát hiện sớm và ăn kiêng phát triển gần bình thường.

**Các bệnh lặn khác.** Bạch tạng da – mắt (oculocutaneous albinism) và galactosemia đều di truyền lặn trên NST thường (MedlinePlus Genetics, n.d.-d, n.d.-g). Hemophilia A do biến thể ở gen F8, hemophilia B do biến thể ở gen F9; cả hai di truyền **lặn liên kết X**. Ở nam, chỉ một bản sao đột biến là đủ gây bệnh, và bố không truyền tính trạng liên kết X cho con trai (MedlinePlus Genetics, n.d.-e).

**Bệnh trội: không gộp các tật khác nhau.** Loạn sản sụn (achondroplasia) di truyền trội trên NST thường; khoảng 80% người bệnh có bố mẹ không bệnh và mang biến thể mới ở gen FGFR3 (MedlinePlus Genetics, n.d.-k). Tật thừa ngón (polydactyly) và tật ngón ngắn (brachydactyly) là những nhóm riêng với nhiều thể, cần tra kiểu di truyền từng thể.

### 5.4. Bệnh ti thể

DNA ti thể (mtDNA) truyền theo dòng mẹ, và một tế bào có thể chứa cả mtDNA đột biến lẫn bình thường (dị tế bào chất, heteroplasmy). Ở MERRF (động kinh giật cơ kèm sợi cơ đỏ rách), Shoffner và cộng sự tìm thấy đột biến A→G ở nucleotide 8344 trong gen tRNA^Lys^ của mtDNA, ở trạng thái dị tế bào chất trong ba phả hệ (Shoffner et al., 1990). Ở MELAS, Goto và cộng sự tìm thấy đột biến A→G ở vị trí 3243 trong gen tRNA^Leu(UUR)^ ở 26 trong 31 bệnh nhân độc lập, không gặp ở 50 người đối chứng (Goto et al., 1990).

"Động kinh do đột biến điểm ở ti thể" vì vậy chỉ đúng với **một số** thể có nguyên nhân ti thể như MERRF, không phải với động kinh nói chung. Cơ sở di truyền theo dòng mẹ được trình bày trong [bài Di truyền ngoài nhân](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

**Bảng 1. Một số hội chứng và bệnh di truyền ở người**

| Hội chứng / bệnh | Cơ chế | Kiểu di truyền hoặc nguồn gốc | Tần suất (nếu có) |
|---|---|---|---|
| Down | Trisomy 21 (47,+21); ít hơn: chuyển đoạn | Thường không phân li ở trứng, đôi khi ở tinh trùng | ~1/700 trẻ sơ sinh |
| Patau / Edwards | Trisomy 13 / trisomy 18 | Thường không phân li khi tạo trứng hoặc tinh trùng, không thừa hưởng | ~1/16.000 trẻ sơ sinh / ~1/5.000 trẻ sinh sống |
| Klinefelter | 47,XXY (nam) | Không phân li ở bố hoặc mẹ | ~1/650 trẻ nam |
| Turner | 45,X hoặc một X biến đổi (nữ) | Thường phát sinh ngẫu nhiên khi tạo giao tử hoặc ở phôi sớm, không thừa hưởng | ~1/2.000 trẻ nữ |
| Hội chứng 3X | 47,XXX (nữ) | Không phân li | ~1/1.000 trẻ nữ |
| Hội chứng 47,XYY | 47,XYY (nam) | Không phân li khi tạo tinh trùng | ~1/1.000 trẻ nam |
| Bệnh bạch cầu tủy mạn | Chuyển đoạn tương hỗ t(9;22)(q34;q11), gen BCR-ABL1 | Đột biến soma | – |
| DiGeorge | Vi mất đoạn 22q11.2 | Chủ yếu de novo | ~1/1.000 thai |
| Tiếng mèo kêu | Mất đoạn 5p− | ~10% thừa hưởng từ bố/mẹ mang sắp xếp lại | 1/20.000–1/50.000 |
| Hồng cầu hình liềm | Đột biến HBB (HbS) | Lặn trên NST thường | 300.000–400.000 trẻ/năm |
| Phenylketonuria | Thiếu PAH | Lặn trên NST thường | ~1/10.000 trẻ sơ sinh |
| Bạch tạng da – mắt, galactosemia | Đột biến gen enzyme | Lặn trên NST thường | – |
| Hemophilia A / B | Đột biến F8 / F9 | Lặn liên kết X | – |
| Loạn sản sụn | Đột biến FGFR3 | Trội trên NST thường, ~80% mới phát sinh | – |
| MERRF / MELAS | A8344G ở tRNA^Lys^ / A3243G ở tRNA^Leu(UUR)^ (mtDNA) | Theo dòng mẹ | – |

## 6. Ung thư, HIV và gánh nặng di truyền

### 6.1. Ung thư có di truyền không?

Ung thư là sự tăng sinh không kiểm soát của một dòng tế bào. Câu hỏi trên cần tách hai loại đột biến. Đột biến soma xảy ra trong tế bào sinh dưỡng, nằm trong khối u và không truyền cho con. Đột biến dòng mầm (germline) có từ hợp tử, nên có trong mọi tế bào, kể cả giao tử.

Năm 1971, Alfred Knudson phân tích 48 ca u nguyên bào võng mạc (retinoblastoma) và đề xuất bệnh cần **hai biến cố đột biến**. Ở thể di truyền trội, đột biến thứ nhất thừa hưởng qua tế bào sinh dục, đột biến thứ hai xảy ra ở tế bào soma; ở thể không di truyền, cả hai đều là soma (Knudson, 1971). Người thừa hưởng một alen đột biến chỉ cần thêm một biến cố, nên nguy cơ cao hơn hẳn. Đây là nền tảng của khái niệm gen ức chế khối u.

Ung thư vú là ví dụ quen thuộc nhất. BRCA1 trên cánh dài NST 17 được tìm bằng nhân dòng định vị (Miki et al., 1994). BRCA2 ở vùng 13q12–q13 mang đột biến dòng mầm trong các gia đình có nhiều người ung thư vú; một phần nhỏ ca ung thư vú do khuynh hướng di truyền **trội trên NST thường, độ thấm cao** (Wooster et al., 1995). Câu "ung thư không di truyền" vì thế bỏ sót các gia đình mang đột biến dòng mầm như vậy. Với họ, phả hệ và xét nghiệm gen có giá trị thực tế.

### 6.2. HIV và "biện pháp di truyền"

Gen CCR5 mã hoá thụ thể mà phần lớn chủng HIV-1 dùng để vào tế bào; alen CCR5Δ32 mất 32 cặp base, lệch khung đọc, tạo thụ thể không chức năng. Samson và cộng sự ghi nhận tần số alen 0,092 ở quần thể người da trắng được khảo sát, không thấy ở các quần thể Tây và Trung Phi hay Nhật Bản được khảo sát. Nhóm nhiễm HIV không có người đồng hợp, và tần số dị hợp thấp hơn 35% so với quần thể chung (Samson et al., 1996). Tần số alen khác nhau giữa các quần thể là chủ đề của [bài Di truyền học quần thể](/blog/di-truyen-hoc-quan-the/).

Năm 2009, Hütter và cộng sự báo cáo một bệnh nhân nhiễm HIV mắc bệnh bạch cầu tủy cấp được ghép tế bào gốc từ người hiến đồng hợp CCR5Δ32. Sau khi ngừng thuốc kháng virus, virus không tái xuất hiện trong 20 tháng theo dõi (Hütter et al., 2009). Đó là **một ca**, ở bệnh nhân vốn cần ghép tủy vì ung thư máu, không phải phương pháp điều trị HIV đại trà.

### 6.3. Gánh nặng di truyền

Gánh nặng di truyền (genetic load) chỉ việc vốn gen của quần thể mang nhiều alen gây hại, làm giảm sức sống trung bình; khái niệm này gắn với chọn lọc và đột biến, bàn trong [bài Di truyền học quần thể](/blog/di-truyen-hoc-quan-the/).

## 7. Tư vấn di truyền và liệu pháp gen: từ "tương lai" đến lâm sàng

Khi một gia đình đã có người mắc bệnh di truyền, họ thường hỏi ba điều: con tiếp theo có nguy cơ bao nhiêu, có phát hiện được trước khi sinh không, và bệnh có chữa được không.

Tư vấn di truyền trả lời câu đầu bằng phân tích phả hệ (mục 2), xét nghiệm sinh hoá và xét nghiệm di truyền, rồi đưa ra lời khuyên về kết hôn, sinh con, phòng ngừa. Câu thứ hai thuộc về chẩn đoán trước sinh; hai kỹ thuật cổ điển là chọc dò dịch ối và sinh thiết tua nhau thai, cho phép phân tích NST và DNA của thai. Đây là thủ thuật xâm lấn, nên chỉ định cần theo hướng dẫn chuyên môn hiện hành.

Câu thứ ba thay đổi nhiều nhất: liệu pháp gen nay đã có kết quả pha 3 theo hai hướng.

**Bổ sung gen lành.** Trong thử nghiệm pha 3 ngẫu nhiên, có đối chứng, nhãn mở cho bệnh loạn dưỡng võng mạc do đột biến hai alen RPE65, bệnh nhân được tiêm dưới võng mạc voretigene neparvovec, vector AAV2 mang bản sao RPE65 bình thường (Russell et al., 2017). Gen đột biến vẫn còn, nhưng tế bào có thêm một bản sao hoạt động.

**Chỉnh sửa gen.** Ở hồng cầu hình liềm và β-thalassemia, tế bào gốc tạo máu CD34+ của chính người bệnh được chỉnh sửa bằng CRISPR-Cas9 tại vùng tăng cường (enhancer) đặc hiệu hồng cầu của gen BCL11A rồi truyền trở lại. BCL11A bị bất hoạt trong dòng hồng cầu làm hemoglobin bào thai (HbF) tăng trở lại, bù cho β-globin hỏng. Hai bệnh nhân đầu tiên, một β-thalassemia phụ thuộc truyền máu và một hồng cầu hình liềm, không còn phụ thuộc truyền máu sau hơn một năm (Frangoul et al., 2021). Thử nghiệm pha 3 một nhóm, nhãn mở của exagamglogene autotemcel (exa-cel) cho hồng cầu hình liềm nặng tuyển 44 bệnh nhân; trong 30 người đủ thời gian theo dõi, 29 người (97%) không còn cơn tắc mạch nặng ít nhất 12 tháng liên tiếp (Frangoul et al., 2024).

Chỉnh sửa BCL11A không sửa đột biến HBB mà kích hoạt lại một gen có sẵn. Vì thế nên phân biệt ít nhất **bổ sung gen**, **thay thế hoặc sửa gen**, và **chỉnh sửa để đổi điều hoà gen**, thay vì chỉ hai loại "bổ sung gen lành" và "thay gen bệnh".

![Một số mốc di truyền y học nhắc trong bài, 1934–2024 (tự vẽ từ các nguồn đã trích)](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-4-57ab78e8.webp)
*Hình 4. Một số mốc di truyền y học nhắc trong bài, 1934–2024 (tự vẽ từ các nguồn đã trích).*

## 8. Kết luận và bảng tra nhanh

Khung kiến thức nền vẫn đứng vững; ví dụ và con số thì đã đổi. Bảng 2 gom những điểm hay viết sai để bạn ôn tập.

**Bảng 2. Tra nhanh: cách nói cũ và cách nói đúng**

| Cách nói cũ | Cách nói đúng | Nguồn |
|---|---|---|
| Tai có túm lông do gen trên NST Y | Dữ liệu haplogroup Y không ủng hộ liên kết Y | Lee et al. (2004) |
| Dính ngón 2–3, gen trên Y, chỉ gặp ở nam | Dính ngón kiểu 1: ngón chân 2–3 và/hoặc ngón tay 3–4, trội trên NST thường (2q34–q36) | Bosse et al. (2000) |
| Chiều cao là tính trạng do môi trường | Hệ số di truyền 0,87–0,93 ở nam, 0,68–0,84 ở nữ trong các quần thể được nghiên cứu | Silventoinen et al. (2003) |
| Màu mắt: nâu trội so với đen, đen trội so với xanh | Tính trạng đa gen, 61 vùng gen | Simcoe et al. (2021) |
| Ung thư máu do mất đoạn NST 21 | CML: chuyển đoạn tương hỗ t(9;22)(q34;q11), gen BCR-ABL1 | Rowley (1973); Kang et al. (2016) |
| Hồng cầu hình liềm là bệnh trội | Lặn trên NST thường (ở mức bệnh) | MedlinePlus Genetics (n.d.-h) |
| Động kinh do đột biến điểm ở ti thể | Chỉ một số thể, ví dụ MERRF (A8344G) | Shoffner et al. (1990) |
| Ung thư không di truyền | Có khuynh hướng dòng mầm (hai cú đánh; BRCA1/2 ở một phần nhỏ ca ung thư vú) | Knudson (1971); Wooster et al. (1995) |
| Biện pháp di truyền chống AIDS | CCR5Δ32; ca ghép tế bào gốc đồng hợp Δ32 (một ca) | Samson et al. (1996); Hütter et al. (2009) |
| Liệu pháp gen là kỹ thuật của tương lai | Đã có thử nghiệm pha 3: bổ sung gen RPE65, chỉnh sửa BCL11A (exa-cel) | Russell et al. (2017); Frangoul et al. (2024) |

Khi gặp một ví dụ di truyền nghe "quá gọn", hãy hỏi nó dựa trên dữ liệu nào và đã được kiểm tra lại bằng phương pháp mới chưa. Bài tiếp theo, [Ứng dụng di truyền học vào chọn giống](/blog/ung-dung-di-truyen-hoc-vao-chon-giong/), dùng lại hệ số di truyền và công nghệ gen trong chọn giống.

## Câu hỏi thường gặp

**Bệnh hồng cầu hình liềm trội hay lặn?**
Lặn trên NST thường ở mức bệnh; ở mức protein, người dị hợp tạo cả HbA và HbS (mục 5.3).

**Chiều cao do gen hay do môi trường?**
Cả hai. Hệ số di truyền của chiều cao người trưởng thành là 0,87–0,93 ở nam và 0,68–0,84 ở nữ trong các quần thể sinh đôi ở tám nước (Silventoinen et al., 2003), nhưng con số đó nói về sự khác nhau giữa người với người trong một quần thể, không về chiều cao của riêng bạn (mục 3.2 và 3.3).

**Ung thư có di truyền không?**
Đột biến soma trong khối u không truyền cho con. Một phần nhỏ ca ung thư vú gắn với khuynh hướng dòng mầm BRCA1/2, trội trên NST thường; người mang một alen đột biến chỉ cần thêm một biến cố (mục 6.1).

**Có tính trạng nào ở người liên kết NST Y không?**
Các ví dụ hình thái kinh điển như túm lông tai và dính ngón không đứng vững trước dữ liệu hiện nay (mục 4). NST Y vẫn mang gen thật, ví dụ SRY, gen mã hoá một yếu tố phiên mã khởi động quá trình hình thành tinh hoàn ở thai (MedlinePlus Genetics, n.d.-n).

**Liệu pháp gen đã được dùng trên người chưa?**
Rồi. Đã có thử nghiệm pha 3 cho bệnh võng mạc do RPE65 (bổ sung gen) và cho hồng cầu hình liềm bằng chỉnh sửa BCL11A (mục 7).

## Tài liệu tham khảo

Bennett, R. L., French, K. S., Resta, R. G., & Austin, J. (2022). Practice resource-focused revision: Standardized pedigree nomenclature update centered on sex and gender inclusivity: A practice resource of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 31*(6), 1238–1248. https://doi.org/10.1002/jgc4.1621

Bennett, R. L., French, K. S., Resta, R. G., & Doyle, D. L. (2008). Standardized human pedigree nomenclature: Update and assessment of the recommendations of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 17*(5), 424–433. https://doi.org/10.1007/s10897-008-9169-9

Bosse, K., Betz, R. C., Lee, Y.-A., Wienker, T. F., Reis, A., Kleen, H., Propping, P., Cichon, S., & Nöthen, M. M. (2000). Localization of a gene for syndactyly type 1 to chromosome 2q34-q36. *American Journal of Human Genetics, 67*(2), 492–497. https://doi.org/10.1086/303028

Falconer, D. S., & Mackay, T. F. C. (1996). *Introduction to quantitative genetics* (4th ed.). Longman.

Følling, A. (1934). Über Ausscheidung von Phenylbrenztraubensäure in den Harn als Stoffwechselanomalie in Verbindung mit Imbezillität. *Hoppe-Seyler's Zeitschrift für physiologische Chemie, 227*(1–4), 169–181. https://doi.org/10.1515/bchm2.1934.227.1-4.169

Frangoul, H., Altshuler, D., Cappellini, M. D., Chen, Y.-S., Domm, J., Eustace, B. K., Foell, J., de la Fuente, J., Grupp, S., Handgretinger, R., Ho, T. W., Kattamis, A., Kernytsky, A., Lekstrom-Himes, J., Li, A. M., Locatelli, F., Mapara, M. Y., de Montalembert, M., Rondelli, D., … Corbacioglu, S. (2021). CRISPR-Cas9 gene editing for sickle cell disease and β-thalassemia. *New England Journal of Medicine, 384*(3), 252–260. https://doi.org/10.1056/NEJMoa2031054

Frangoul, H., Locatelli, F., Sharma, A., Bhatia, M., Mapara, M., Molinari, L., Wall, D., Liem, R. I., Telfer, P., Shah, A. J., Cavazzana, M., Corbacioglu, S., Rondelli, D., Meisel, R., Dedeken, L., Lobitz, S., de Montalembert, M., Steinberg, M. H., Walters, M. C., … Grupp, S. A. (2024). Exagamglogene autotemcel for severe sickle cell disease. *New England Journal of Medicine, 390*(18), 1649–1662. https://doi.org/10.1056/NEJMoa2309676

Goto, Y., Nonaka, I., & Horai, S. (1990). A mutation in the tRNA^Leu(UUR)^ gene associated with the MELAS subgroup of mitochondrial encephalomyopathies. *Nature, 348*(6302), 651–653. https://doi.org/10.1038/348651a0

Guthrie, R., & Susi, A. (1963). A simple phenylalanine method for detecting phenylketonuria in large populations of newborn infants. *Pediatrics, 32*(3), 338–343. https://doi.org/10.1542/peds.32.3.338

Hassold, T., & Hunt, P. (2001). To err (meiotically) is human: The genesis of human aneuploidy. *Nature Reviews Genetics, 2*(4), 280–291. https://doi.org/10.1038/35066065

Hütter, G., Nowak, D., Mossner, M., Ganepola, S., Müßig, A., Allers, K., Schneider, T., Hofmann, J., Kücherer, C., Blau, O., Blau, I. W., Hofmann, W. K., & Thiel, E. (2009). Long-term control of HIV by CCR5 Delta32/Delta32 stem-cell transplantation. *New England Journal of Medicine, 360*(7), 692–698. https://doi.org/10.1056/NEJMoa0802905

Jonsson, H., Magnusdottir, E., Eggertsson, H. P., Stefansson, O. A., Arnadottir, G. A., Eiriksson, O., Zink, F., Helgason, E. A., Jonsdottir, I., Gylfason, A., Jonasdottir, A., Jonasdottir, A., Beyter, D., Steingrimsdottir, T., Norddahl, G. L., Magnusson, O. T., Masson, G., Halldorsson, B. V., Thorsteinsdottir, U., … Stefansson, K. (2021). Differences between germline genomes of monozygotic twins. *Nature Genetics, 53*(1), 27–34. https://doi.org/10.1038/s41588-020-00755-1

Kang, Z.-J., Liu, Y.-F., Xu, L.-Z., Long, Z.-J., Huang, D., Yang, Y., Liu, B., Feng, J.-X., Pan, Y.-J., Yan, J.-S., & Liu, Q. (2016). The Philadelphia chromosome in leukemogenesis. *Chinese Journal of Cancer, 35*, 48. https://doi.org/10.1186/s40880-016-0108-0

Kato, G. J., Piel, F. B., Reid, C. D., Gaston, M. H., Ohene-Frempong, K., Krishnamurti, L., Smith, W. R., Panepinto, J. A., Weatherall, D. J., Costa, F. F., & Vichinsky, E. P. (2018). Sickle cell disease. *Nature Reviews Disease Primers, 4*, 18010. https://doi.org/10.1038/nrdp.2018.10

Knudson, A. G. (1971). Mutation and cancer: Statistical study of retinoblastoma. *Proceedings of the National Academy of Sciences, 68*(4), 820–823. https://doi.org/10.1073/pnas.68.4.820

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

McDonald-McGinn, D. M., Sullivan, K. E., Marino, B., Philip, N., Swillen, A., Vorstman, J. A. S., Zackai, E. H., Emanuel, B. S., Vermeesch, J. R., Morrow, B. E., Scambler, P. J., & Bassett, A. S. (2015). 22q11.2 deletion syndrome. *Nature Reviews Disease Primers, 1*, 15071. https://doi.org/10.1038/nrdp.2015.71

MedlinePlus Genetics. (n.d.-a). *47,XYY syndrome*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/47xyy-syndrome/

MedlinePlus Genetics. (n.d.-b). *Cri-du-chat syndrome*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/cri-du-chat-syndrome/

MedlinePlus Genetics. (n.d.-c). *Down syndrome*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/down-syndrome/

MedlinePlus Genetics. (n.d.-d). *Galactosemia*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/galactosemia/

MedlinePlus Genetics. (n.d.-e). *Hemophilia*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/hemophilia/

MedlinePlus Genetics. (n.d.-f). *Klinefelter syndrome*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/klinefelter-syndrome/

MedlinePlus Genetics. (n.d.-g). *Oculocutaneous albinism*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/oculocutaneous-albinism/

MedlinePlus Genetics. (n.d.-h). *Sickle cell disease*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/sickle-cell-disease/

MedlinePlus Genetics. (n.d.-i). *Turner syndrome*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/turner-syndrome/

MedlinePlus Genetics. (n.d.-j). *Trisomy X*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/triple-x-syndrome/

MedlinePlus Genetics. (n.d.-k). *Achondroplasia*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/achondroplasia/

MedlinePlus Genetics. (n.d.-l). *Trisomy 13*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/trisomy-13/

MedlinePlus Genetics. (n.d.-m). *Trisomy 18*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/condition/trisomy-18/

MedlinePlus Genetics. (n.d.-n). *SRY gene*. National Library of Medicine. Truy cập ngày 6/12/2026, từ https://medlineplus.gov/genetics/gene/sry/

Miki, Y., Swensen, J., Shattuck-Eidens, D., Futreal, P. A., Harshman, K., Tavtigian, S., Liu, Q., Cochran, C., Bennett, L. M., Ding, W., Bell, R., Rosenthal, J., Hussey, C., Tran, T., McClure, M., Frye, C., Hattier, T., Phelps, R., Haugen-Strano, A., … Skolnick, M. H. (1994). A strong candidate for the breast and ovarian cancer susceptibility gene BRCA1. *Science, 266*(5182), 66–71. https://doi.org/10.1126/science.7545954

Polderman, T. J. C., Benyamin, B., de Leeuw, C. A., Sullivan, P. F., van Bochoven, A., Visscher, P. M., & Posthuma, D. (2015). Meta-analysis of the heritability of human traits based on fifty years of twin studies. *Nature Genetics, 47*(7), 702–709. https://doi.org/10.1038/ng.3285

Rowley, J. D. (1973). A new consistent chromosomal abnormality in chronic myelogenous leukaemia identified by quinacrine fluorescence and Giemsa staining. *Nature, 243*(5405), 290–293. https://doi.org/10.1038/243290a0

Russell, S., Bennett, J., Wellman, J. A., Chung, D. C., Yu, Z.-F., Tillman, A., Wittes, J., Pappas, J., Elci, O., McCague, S., Cross, D., Marshall, K. A., Walshire, J., Kehoe, T. L., Reichert, H., Davis, M., Raffini, L., George, L. A., Hudson, F. P., … Maguire, A. M. (2017). Efficacy and safety of voretigene neparvovec (AAV2-hRPE65v2) in patients with RPE65-mediated inherited retinal dystrophy: A randomised, controlled, open-label, phase 3 trial. *The Lancet, 390*(10097), 849–860. https://doi.org/10.1016/S0140-6736(17)31868-8

Samson, M., Libert, F., Doranz, B. J., Rucker, J., Liesnard, C., Farber, C.-M., Saragosti, S., Lapouméroulie, C., Cognaux, J., Forceille, C., Muyldermans, G., Verhofstede, C., Burtonboy, G., Georges, M., Imai, T., Rana, S., Yi, Y., Smyth, R. J., Collman, R. G., … Parmentier, M. (1996). Resistance to HIV-1 infection in Caucasian individuals bearing mutant alleles of the CCR-5 chemokine receptor gene. *Nature, 382*(6593), 722–725. https://doi.org/10.1038/382722a0

Shoffner, J. M., Lott, M. T., Lezza, A. M. S., Seibel, P., Ballinger, S. W., & Wallace, D. C. (1990). Myoclonic epilepsy and ragged-red fiber disease (MERRF) is associated with a mitochondrial DNA tRNA^Lys^ mutation. *Cell, 61*(6), 931–937. https://doi.org/10.1016/0092-8674(90)90059-N

Silventoinen, K., Sammalisto, S., Perola, M., Boomsma, D. I., Cornes, B. K., Davis, C., Dunkel, L., de Lange, M., Harris, J. R., Hjelmborg, J. V. B., Luciano, M., Martin, N. G., Mortensen, J., Nisticò, L., Pedersen, N. L., Skytthe, A., Spector, T. D., Stazi, M. A., Willemsen, G., & Kaprio, J. (2003). Heritability of adult body height: A comparative study of twin cohorts in eight countries. *Twin Research, 6*(5), 399–408. https://doi.org/10.1375/136905203770326402

Simcoe, M., Valdes, A., Liu, F., Furlotte, N. A., Evans, D. M., Hemani, G., Ring, S. M., Smith, G. D., Duffy, D. L., Zhu, G., Gordon, S. D., Medland, S. E., Vuckovic, D., Girotto, G., Sala, C., Catamo, E., Concas, M. P., Brumat, M., Gasparini, P., … Hysi, P. G. (2021). Genome-wide association study in almost 195,000 individuals identifies 50 previously unidentified genetic loci for eye color. *Science Advances, 7*(11), eabd1239. https://doi.org/10.1126/sciadv.abd1239

Stern, C., Centerwall, W. R., & Sarkar, S. S. (1964). New data on the problem of Y-linkage of hairy pinnae. *American Journal of Human Genetics, 16*(4), 455–471. https://pubmed.ncbi.nlm.nih.gov/14250426/

University of Iowa, Iowa Institute of Human Genetics. (n.d.). *How to draw a pedigree*. Truy cập ngày 6/12/2026, từ https://humangenetics.medicine.uiowa.edu/resources/how-draw-pedigree

van Spronsen, F. J., Blau, N., Harding, C., Burlina, A., Longo, N., & Bosch, A. M. (2021). Phenylketonuria. *Nature Reviews Disease Primers, 7*, 36. https://doi.org/10.1038/s41572-021-00267-0

Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics, 9*(4), 255–266. https://doi.org/10.1038/nrg2322

Wooster, R., Bignell, G., Lancaster, J., Swift, S., Seal, S., Mangion, J., Collins, N., Gregory, S., Gumbs, C., Micklem, G., Barfoot, R., Hamoudi, R., Patel, S., Rices, C., Biggs, P., Hashim, Y., Smith, A., Connor, F., Arason, A., … Stratton, M. R. (1995). Identification of the breast cancer susceptibility gene BRCA2. *Nature, 378*(6559), 789–792. https://doi.org/10.1038/378789a0
