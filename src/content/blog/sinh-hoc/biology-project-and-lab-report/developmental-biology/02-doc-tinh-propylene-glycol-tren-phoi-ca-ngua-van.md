---
title: 'Độc tính propylene glycol trên phôi cá ngựa vằn: đọc lại một bộ dữ liệu FET'
type: article
tags:
  - article
  - biology
  - developmental-biology
  - toxicology
  - zebrafish
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Developmental Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Độc tính Propylene
  Glycol trên phôi cá ngựa vằn.md
url: >-
  /blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
translationUrl: >-
  /en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/
translationTitle: 'Propylene glycol toxicity in zebrafish embryos: re-reading an FET dataset'
description: >-
  Phân tích lại một bộ dữ liệu FET propylene glycol 0–500 mg/L trên phôi cá ngựa
  vằn: LC50 probit, khoảng tin cậy, tiêu chí OECD TG 236, đối chiếu y văn.
isIndex: false
---
Phép thử độc cấp trên phôi cá (fish embryo acute toxicity, FET) theo OECD TG 236 thường được tóm lại thành một con số để báo cáo: LC50, nồng độ gây chết 50 % số phôi. Bài này phân tích lại một bộ dữ liệu FET với propylene glycol (PG) gồm sáu nồng độ danh nghĩa 0–500 mg/L, 15 phôi mỗi nồng độ, quan sát ở 24, 48, 72 và 96 giờ. Mô hình probit nhị thức cho LC50 ≈ 77 mg/L ở 24 giờ và ≈ 72 mg/L từ 48 giờ, khoảng tin cậy 95 % profile lần lượt 54–107 và 51–99 mg/L, trong khi các nghiên cứu đã công bố chỉ ghi nhận tác động của PG ở mức 1,25–2,5 % (12 500–25 900 mg/L). Bài dành cho sinh viên đang làm thực hành độc học phôi và cho ai cần một ví dụ về cách đọc dữ liệu liều–đáp ứng trước khi công bố một con số.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Dữ liệu tỷ lệ chết là dữ liệu nhị thức: phân tích bằng GLM nhị thức (probit/logit) trên log nồng độ, không bằng ANOVA trên phần trăm.
- Với n = 15 phôi, khoảng tin cậy của một tỷ lệ 6,7 % trải từ 0,2 % đến 31,9 %: một phôi chết không phải là một hiệu ứng.
- Chỉ một nồng độ cho đáp ứng từng phần thì LC50 vẫn tính ra được, nhưng độ chính xác là ảo: toàn bộ độ dốc do đúng một phôi chết quyết định.
- LC50 tính từ bộ dữ liệu này thấp hơn ngưỡng tác động đã công bố của PG khoảng 150–350 lần, nên câu hỏi đầu tiên phải đặt ra là về dung dịch gốc và môi trường pha loãng.

</div>

## 1. Propylene glycol, phôi cá ngựa vằn và phép thử FET

### 1.1. Propylene glycol là chất gì

Propylene glycol (propane-1,2-diol, CAS 57-55-6, khối lượng mol 76,09 g/mol) là một diol tan vô hạn trong nước, được dùng làm dung môi, chất giữ ẩm và chất mang trong thực phẩm, dược phẩm, mỹ phẩm, và là thành phần chính của dịch thuốc lá điện tử; ở Liên minh châu Âu, nó mang mã phụ gia E 1520.

Năm 2018, Hội đồng ANS của EFSA đánh giá lại E 1520 và giữ nguyên lượng ăn vào hằng ngày chấp nhận được (acceptable daily intake, ADI) 25 mg/kg thể trọng/ngày mà SCF đặt từ năm 1996 (EFSA ANS Panel, 2018). Tổng quan của Fowles et al. (2013) không tìm thấy bằng chứng propylene glycol gây ung thư, gây đột biến hay độc tính sinh sản – phát triển ở người.

Dữ liệu còn mỏng ở giai đoạn phôi sớm và ở các chỉ tiêu dưới ngưỡng gây chết: tăng trưởng, thời điểm nở, hành vi vận động, phát triển mắt. Đó là phần việc của mô hình phôi cá ngựa vằn.

### 1.2. Vì sao dùng phôi *Danio rerio*

Phôi cá ngựa vằn phát triển ngoài cơ thể mẹ, trong suốt, đủ nhỏ để nuôi trong đĩa nhiều giếng và xong giai đoạn tạo cơ quan trong vài ngày. Bảng giai đoạn chuẩn của Kimmel et al. (1995) gắn mỗi mốc quan sát với một giai đoạn cụ thể: pharyngula quanh 24–48 giờ sau thụ tinh, nở khoảng 48–72 giờ, ấu thể sớm từ khoảng 72 giờ. Khoảng 70 % gene người có ít nhất một orthologue ở cá ngựa vằn (Howe et al., 2013), nên nhiều con đường phát triển ở hai loài so sánh được với nhau.

Như [phôi gà](/blog/su-phat-trien-phoi-som-o-chim/), phôi cá ngựa vằn thuộc kiểu trứng nhiều noãn hoàng, phân cắt đĩa; khác biệt là phôi cá trong suốt và nuôi được trong 5 mL môi trường, nên quan sát được từng phôi mà không phải mở trứng.

### 1.3. FET và các đại lượng cần báo cáo

FET đo bốn chỉ tiêu chết, quan sát mỗi 24 giờ: trứng đông tụ, không hình thành thể tiết, đuôi không tách khỏi khối noãn hoàng, và không có nhịp tim. Lammer et al. (2009) so sánh 143 chất và cho thấy kết quả FET tương quan tốt với thử độc cấp trên cá trưởng thành; nghiên cứu xác nhận liên phòng của OECD trên 20 chất cho thấy độ lặp lại đủ tốt để chuẩn hoá phép thử (Busquet et al., 2014), và TG 236 ra đời năm 2013 (OECD, 2013). Giới hạn cũng đã được tổng kết: chất phân tử lớn khó qua màng chorion, chất cần hoạt hoá chuyển hoá dễ bị đánh giá thấp (Braunbeck et al., 2015).

Ba đại lượng thường gặp: **LC50** là nồng độ gây chết 50 % cá thể, **EC50** là nồng độ gây dị dạng ở 50 % cá thể, và chỉ số gây quái thai $TI = LC_{50}/EC_{50}$. Chỉ số này chỉ tính được khi có ít nhất một nồng độ gây dị dạng mà chưa gây chết.

## 2. Bộ dữ liệu và cách phân tích lại

### 2.1. Thiết kế thí nghiệm

Bộ dữ liệu phân tích lại ở đây đến từ một thí nghiệm FET năm 2023 tại Phòng thí nghiệm Công nghệ Tế bào Động vật, Khoa Sinh học, Trường Đại học Khoa học Tự nhiên – ĐHQGHN. Phôi thu ngay sau khi đẻ được rửa, soi dưới kính hiển vi soi nổi (từ 20×) để loại phôi chết, không thụ tinh và bất thường, rồi chia ngẫu nhiên vào đĩa 6 giếng: 15 phôi và 5 mL dung dịch mỗi giếng. Phơi nhiễm bắt đầu ở giai đoạn phân cắt sớm, khoảng 1–2,5 giờ sau thụ tinh (Kimmel et al., 1995). Dải nồng độ danh nghĩa là 0, 10, 50, 150, 350 và 500 mg/L, pha từ dung dịch gốc ghi nhãn 500 mg/L với nước cất; quan sát sống/chết và dị dạng ở 24, 48, 72 và 96 giờ.

Hai điểm thiết kế quyết định cách đọc phần sau: dung môi pha loãng là nước cất, và mỗi nồng độ chỉ có một giếng, tức không có lặp sinh học.

**Bảng 1.** Số phôi chết tích luỹ trên tổng 15 phôi mỗi nồng độ

| Thời điểm | 0 mg/L | 10 mg/L | 50 mg/L | 150 mg/L | 350 mg/L | 500 mg/L |
| --- | --- | --- | --- | --- | --- | --- |
| 24 giờ | 1 | 1 | 0 | 14 | 15 | 15 |
| 48 giờ | 1 | 1 | 0 | 15 | 15 | 15 |
| 72 giờ | 1 | 1 | 0 | 15 | 15 | 15 |
| 96 giờ | 3 | 1 | 0 | 15 | 15 | 15 |

### 2.2. Các bước phân tích

```mermaid
flowchart TB
    A["Số phôi chết tích luỹ / 15<br/>theo nồng độ và thời gian"] --> B["Tỷ lệ chết + CI Clopper–Pearson"]
    A --> C["Fisher exact test<br/>từng nồng độ với đối chứng"]
    A --> D["GLM nhị thức probit và logit<br/>trên log10 nồng độ"]
    D --> E["LC50 + CI delta<br/>và CI profile likelihood"]
    D --> F["Phân tích độ nhạy:<br/>Abbott, Spearman–Kärber"]
```

Mỗi ô trong Bảng 1 là một biến nhị thức: k phôi chết trong n = 15. Khoảng tin cậy chính xác cho một tỷ lệ nhị thức là khoảng Clopper–Pearson (Clopper & Pearson, 1934), dựng từ phân phối beta:

```python
from scipy import stats

def clopper_pearson(k, n, alpha=0.05):
    """Khoảng tin cậy chính xác cho tỷ lệ nhị thức."""
    lo = 0.0 if k == 0 else stats.beta.ppf(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - alpha / 2, k + 1, n - k)
    return lo * 100, hi * 100

for k in (0, 1, 3, 14, 15):
    print(k, "/15 ->", [round(v, 1) for v in clopper_pearson(k, 15)])
```

Để ước lượng LC50, dùng mô hình liều–đáp ứng dạng chuẩn: xác suất chết là hàm phân phối tích luỹ của phân phối chuẩn (probit) hoặc logistic (logit) theo log10 nồng độ,

$$P(\text{chết} \mid c) = \Phi\!\big(\beta\,(\log_{10} c - \mu)\big),$$

trong đó $\mu = \log_{10} LC_{50}$ và $\beta$ là độ dốc. Lô đối chứng không vào mô hình vì $\log_{10} 0$ không xác định; tỷ lệ chết nền được xử lý riêng bằng hiệu chỉnh Abbott (Abbott, 1925) như một phân tích độ nhạy. Hai đối chiếu khác: ước lượng Spearman–Kärber cắt tỉa (Hamilton et al., 1977) và Fisher exact test cho từng bảng 2 × 2 so với đối chứng. Gói `drc` trong R làm các mô hình này tiện hơn (Ritz & Streibig, 2005); đoạn code dưới đây viết thẳng hàm hợp lý để thấy rõ từng bước.

```python
import numpy as np
from scipy import stats, optimize

N = 15
conc = np.array([10, 50, 150, 350, 500], float)      # bỏ lô đối chứng
x = np.log10(conc)
k24 = np.array([1, 0, 14, 15, 15], float)            # số phôi chết ở 24 giờ

def neg_loglik(par, k):
    mu, beta = par                                   # mu = log10(LC50)
    p = np.clip(stats.norm.cdf(beta * (x - mu)), 1e-12, 1 - 1e-12)
    return -np.sum(k * np.log(p) + (N - k) * np.log(1 - p))

fit = optimize.minimize(neg_loglik, [2.0, 3.0], args=(k24,), method="Nelder-Mead")
mu, beta = fit.x
print(f"LC50 24 giờ = {10 ** mu:.1f} mg/L, độ dốc = {beta:.2f}")
```

### 2.3. Vì sao không phân tích bảng tỷ lệ bằng ANOVA

Cách làm quen thuộc với một bảng 4 × 6 như Bảng 1 là đổi sang phần trăm rồi chạy ANOVA hai yếu tố không lặp. Làm vậy trên bảng tỷ lệ này cho F = 1211,70 với yếu tố nồng độ (p gần 0) và F = 1,34 với yếu tố thời gian (p = 0,299). Ba vấn đề khiến các con số đó không mang ý nghĩa mà người đọc tưởng:

1. **Biến đáp ứng là tỷ lệ bị chặn hai đầu.** Phương sai của một tỷ lệ nhị thức phụ thuộc vào chính kỳ vọng, nên giả định phương sai đồng nhất sai ngay từ đầu; chuyển đổi arcsine không cứu được, hồi quy logistic mới là cách đúng (Warton & Hui, 2011).
2. **Bốn mốc thời gian là đo lặp trên cùng 15 phôi.** Tỷ lệ chết tích luỹ ở 48 giờ chứa cả số phôi đã chết ở 24 giờ, nên các hàng không độc lập.
3. **Mỗi ô chỉ có một giếng.** Không có lặp thật, phần dư không phải sai số thí nghiệm mà là tương tác nồng độ × thời gian.

Thêm nữa, kết luận thời gian không ảnh hưởng là thứ ANOVA không kiểm được: thời gian phải vào mô hình như một quá trình tích luỹ, không phải như một yếu tố khối. Điều kiện áp dụng của ANOVA nằm trong [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/), còn ý nghĩa thật của một p-value nhỏ nằm ở hypothesis testing và p-value.

## 3. Kết quả phân tích lại

### 3.1. Lô đối chứng phát triển đúng lịch

Trước khi đọc bất kỳ con số nào về tỷ lệ chết, cần biết lô đối chứng phát triển bình thường hay không. Theo biên bản quan sát của bộ dữ liệu, ở 24 giờ phôi đối chứng đã chuyển động tự phát, mắt và đá tai nhìn rõ, đuôi tách khỏi khối noãn hoàng; ở 48 giờ thấy nhịp tim, dòng máu chạy dọc trục cơ thể và sắc tố ở mắt lẫn dọc thân; đến 96 giờ, ấu thể thoát màng, bơi tự do, vây bơi rõ. Chuỗi này khớp trình tự pharyngula → nở → ấu thể sớm trong bảng giai đoạn chuẩn (Kimmel et al., 1995): về hình thái, lô đối chứng đi đúng lịch. Vấn đề của nó nằm ở chỗ khác: số phôi còn sống đến 96 giờ.

### 3.2. Tỷ lệ chết và độ bất định của nó

**Bảng 2.** Tỷ lệ chết (%) kèm khoảng tin cậy 95 % Clopper–Pearson, n = 15

| Nồng độ | 24 giờ | 48 và 72 giờ | 96 giờ |
| --- | --- | --- | --- |
| 0 mg/L | 6,7 (0,2–31,9) | 6,7 (0,2–31,9) | 20,0 (4,3–48,1) |
| 10 mg/L | 6,7 (0,2–31,9) | 6,7 (0,2–31,9) | 6,7 (0,2–31,9) |
| 50 mg/L | 0 (0–21,8) | 0 (0–21,8) | 0 (0–21,8) |
| 150 mg/L | 93,3 (68,1–99,8) | 100 (78,2–100) | 100 (78,2–100) |
| 350 mg/L | 100 (78,2–100) | 100 (78,2–100) | 100 (78,2–100) |
| 500 mg/L | 100 (78,2–100) | 100 (78,2–100) | 100 (78,2–100) |

Đáp ứng gần như tất cả hoặc không có gì. Ở 50 mg/L không phôi nào chết; ở 150 mg/L, 14 trong 15 phôi chết ngay trong 24 giờ đầu và cả 15 phôi chết từ 48 giờ. Sau mốc 48 giờ, tỷ lệ chết hầu như đứng yên ở mọi giếng.

Cột khoảng tin cậy mới là phần đáng đọc. Tỷ lệ 6,7 % (1/15) có khoảng tin cậy 0,2–31,9 %, và ngay cả 100 % (15/15) cũng chỉ cho biết tỷ lệ chết thật ít nhất 78,2 %. Chênh lệch giữa 0 % ở 50 mg/L và 6,7 % ở 10 mg/L vì thế không phải tín hiệu. Fisher exact test xác nhận: 10 và 50 mg/L không khác đối chứng ở mọi mốc (p = 1,000 ở 24–72 giờ; p = 0,598 và p = 0,224 ở 96 giờ), còn 150–500 mg/L khác đối chứng với p < 0,001.

![Tỷ lệ chết tích luỹ theo log10 nồng độ ở 24 và 96 giờ: thanh sai số là khoảng tin cậy 95 % Clopper–Pearson (n = 15), đường liền là mô hình probit khớp từ dữ…](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-1-b6023afb.webp)
*Hình 1. Tỷ lệ chết tích luỹ theo log10 nồng độ ở 24 và 96 giờ: thanh sai số là khoảng tin cậy 95 % Clopper–Pearson (n = 15), đường liền là mô hình probit khớp từ dữ liệu, đường chấm dọc là LC50 ước lượng. Các điểm dịch ngang nhẹ để không chồng nhau.*

### 3.3. LC50 và khoảng tin cậy

**Bảng 3.** LC50 (mg/L) ước lượng bằng ba cách, kèm khoảng tin cậy 95 %

| Phương pháp | 24 giờ | 48–96 giờ |
| --- | --- | --- |
| GLM nhị thức, liên kết probit | 77,2 (delta 54,6–109,0; profile 53,6–107,0) | 71,6 (delta 50,9–100,6; profile 50,5–99,3) |
| GLM nhị thức, liên kết logit | 85,3 (delta 62,7–115,9) | 78,9 (delta 58,7–106,0) |
| Spearman–Kärber cắt tỉa | 79,6 | 74,6 |

Ba phương pháp cho giá trị trong khoảng 72–85 mg/L. Chênh lệch giữa probit và logit là khoảng 10 %: riêng việc chọn hàm liên kết đã dịch kết quả nhiều hơn mức mà hai chữ số sau dấu phẩy gợi ý.

Khoảng tin cậy nói nhiều hơn giá trị điểm. Khoảng profile likelihood ở 24 giờ là 53,6–107,0 mg/L, đầu trên gấp đôi đầu dưới. Và nó **có điều kiện vào giả định nhị thức trong một giếng**: chỉ mô tả biến thiên giữa 15 phôi cùng giếng, không mô tả biến thiên giữa các lô phôi. Với một giếng mỗi nồng độ, thành phần thứ hai không ước lượng được.

![Đường profile likelihood của LC50: mức tăng deviance khi cố định LC50 ở từng giá trị và tối ưu lại độ dốc](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-2-4090ee90.webp)
*Hình 2. Đường profile likelihood của LC50: mức tăng deviance khi cố định LC50 ở từng giá trị và tối ưu lại độ dốc; giao điểm với ngưỡng χ²(1) = 3,84 cho khoảng tin cậy 95 %.*

### 3.4. Độ chính xác đến từ đâu

Độ dốc probit là 3,2 ở 24 giờ (khoảng tin cậy profile 2,2–4,6) và 3,4 từ 48 giờ (2,3–4,9). Trong dải thử không có nồng độ nào giữa 50 và 150 mg/L, nên độ dốc không do vùng chuyển tiếp của đường cong quyết định. Nó gần như hoàn toàn do một chi tiết: đúng một phôi chết trong giếng 10 mg/L.

Thử bỏ phôi đó ra, coi nó chết vì nguyên nhân nền: ở 48 giờ, dữ liệu còn lại là 0/15 ở 10 và 50 mg/L, 15/15 từ 150 mg/L. Đây là **tách hoàn toàn** (complete separation): một ngưỡng chia dữ liệu thành phần không chết con nào và phần chết hết, không nồng độ nào nằm vắt ngang. Đường cong càng dựng đứng thì càng khớp, nên hợp lý cực đại không đạt tại giá trị hữu hạn. Độ dốc chạy ra vô cùng, mọi LC50 trong khoảng 50–150 mg/L khớp dữ liệu như nhau và khoảng tin cậy profile ở 48 giờ trải gần hết 50–149 mg/L. Phần mềm thường không báo lỗi khi gặp tình huống này.

Nói cách khác, 71,6 mg/L không sai về tính toán, nhưng thông tin thật trong bộ dữ liệu chỉ là: **LC50 nằm đâu đó giữa 50 và 150 mg/L trong điều kiện đã dùng**. Muốn hẹp hơn thì phải thử thêm nồng độ trong khoảng đó.

### 3.5. Hiệu chỉnh tỷ lệ chết nền và bẫy đơn điệu

Khi lô đối chứng có phôi chết, thực hành chuẩn là hiệu chỉnh Abbott: tách tỷ lệ chết quan sát được thành phần nền và phần do chất thử. Với mô hình probit, nền 6,67 % ở 24 giờ đẩy LC50 từ 77,2 lên 125,0 mg/L; nền 20 % ở 96 giờ cho LC50 hiệu chỉnh 83,6 mg/L.

Hai điều rút ra. Khi chỉ có một nồng độ cho đáp ứng từng phần, một hiệu chỉnh nhỏ ở phần nền đẩy LC50 đi hơn 60 %. Và vì tỷ lệ chết tích luỹ không bao giờ giảm, đường cong 96 giờ phải nằm bên trái hoặc trùng đường cong 24 giờ, tức **LC50 không được tăng theo thời gian**. Một bảng LC50 có giá trị 96 giờ cao hơn giá trị 48 giờ là dấu hiệu của cách tính chứ không của sinh học: thường do hiệu chỉnh nền chỉ áp cho vài mốc, hoặc do nội suy tuyến tính trên thang nồng độ thay vì thang log. Đây là phép kiểm nội tại rẻ nhất.

### 3.6. Không có dị dạng thì không có EC50

Ở 10 và 50 mg/L, ấu thể sống sót phát triển bình thường đến 96 giờ và không có dị dạng theo các chỉ tiêu quan sát (hoại tử, phù noãn hoàng, phù màng tim, tụ máu, cong cột sống hoặc cong đuôi, phù não, phù mắt, mất sắc tố). Từ 150 mg/L không còn cá thể sống để đánh giá hình thái.

Vậy là EC50 không ước lượng được, và TI cũng không. Đó là hệ quả của dải nồng độ chứ không phải đặc tính của PG: giữa 50 mg/L không hiệu ứng và 150 mg/L chết gần hết không có bậc trung gian, nên vùng gây dị dạng mà chưa gây chết, nếu tồn tại, rơi trọn vào khoảng trống đó. Không thấy dị dạng dưới ngưỡng gây chết cũng gợi ý tác động, nếu có, không nằm ở các bước quy định số phận tế bào mà [cell commitment](/blog/cell-commitment-and-differential-gene-expression/) mô tả.

## 4. Đối chiếu với y văn về propylene glycol

Một ước lượng LC50 chỉ có nghĩa khi đặt cạnh những gì đã biết về chất đó. Y văn về PG trên phôi cá ngựa vằn khá nhất quán, và đều làm việc ở nồng độ mức phần trăm.

Massarsky et al. (2017) phơi nhiễm phôi cá ngựa vằn với 1,25 % và 2,5 % 1,2-propanediol từ 6 đến 72 giờ sau thụ tinh và không ghi nhận khác biệt có ý nghĩa về tỷ lệ chết; tỷ lệ nở thấp hơn ở nhóm 2,5 % tại 48 giờ nhưng khác biệt biến mất ở 72 giờ; nhóm phơi nhiễm giảm tăng trưởng, tăng phù màng tim và phù noãn hoàng, và 1,25 % gây tăng vận động ở ấu thể. Shen et al. (2022) thử cả ba dạng R-, S- và RS-PG: không dạng nào ảnh hưởng tới các chỉ tiêu phát triển cơ bản (vận động phôi, nở, tỷ lệ chết, dị dạng, nhịp tim, chiều dài thân); chỉ liều cao mới đổi đường kính mắt và hoạt động vận động. Luo et al. (2024) dùng PG 2 % làm nhóm chứng dung môi và vẫn ghi nhận giảm tỷ lệ nở cùng biến đổi hình thái. Maes et al. (2012) xếp PG vào nhóm dung môi được dung nạp tương đối tốt trong 14 dung môi và chất mang khảo sát; Bhattacharya et al. (2021) cho thấy PG và glycerin thực vật không ảnh hưởng tới phát triển mạch, sụn và xương.

Quy đổi sang cùng đơn vị: 1,25 % là 12 500 mg/L (w/v) hoặc 12 950 mg/L (v/v, khối lượng riêng 1,036 g/mL); 2 % là 20 000–20 720 mg/L; 2,5 % là 25 000–25 900 mg/L. Các bài báo không nói rõ w/v hay v/v, nhưng chênh lệch 3,6 % giữa hai cách hiểu không đổi kết luận nào ở đây.

Nồng độ cao nhất của bộ dữ liệu này là 500 mg/L, tức 0,05 % w/v hay 6,57 mM, thấp hơn 25–50 lần nồng độ mà Massarsky et al. (2017) báo cáo là **không** làm tăng tỷ lệ chết. LC50 ước lượng 72–85 mg/L thấp hơn ngưỡng tác động đã công bố khoảng 150–350 lần (12 500/85 ≈ 147; 25 000/72 ≈ 347).

![Thang nồng độ log: dải nồng độ của bộ dữ liệu này (10–500 mg/L), LC50 ước tính, và các nồng độ PG đã công bố trong y văn trên phôi cá ngựa vằn](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-3-2dd44588.webp)
*Hình 3. Thang nồng độ log: dải nồng độ của bộ dữ liệu này (10–500 mg/L), LC50 ước tính, và các nồng độ PG đã công bố trong y văn trên phôi cá ngựa vằn.*

Khoảng chênh hai đến ba bậc độ lớn quá lớn để quy cho dòng cá, lô phôi hay điều kiện nuôi. Với chất có cơ chế độc đặc hiệu, chênh vài lần giữa các phòng là chuyện thường; PG lại tác động kiểu dung môi phi đặc hiệu, nên chênh cỡ này không có lời giải sinh học.

## 5. Năm giả thuyết và cách kiểm chứng

Khi kết quả lệch y văn hai bậc độ lớn, việc cần làm là liệt kê giả thuyết kèm dự đoán phân biệt được chúng, không phải chọn ngay một lời giải thích.

**Bảng 4.** Các giả thuyết cho khoảng chênh với y văn, xếp theo mức khả dĩ

| # | Giả thuyết | Dự đoán kiểm được | Cách kiểm chứng |
| --- | --- | --- | --- |
| H1 | Dung dịch gốc đậm hơn nhãn (ví dụ tính theo g/L hoặc theo phần trăm thể tích) | Các giếng ghi 150–500 mg/L thực ra chứa vài phần trăm PG, đúng vùng gây chết đã biết | Đối chiếu cách pha gốc; đo khối lượng riêng dung dịch còn lưu |
| H2 | Nước cất làm dung môi pha loãng đẩy nền tỷ lệ chết lên | Nền cao ở mọi giếng, kể cả đối chứng | Lặp lại với nước pha loãng tái tạo, so tỷ lệ sống của đối chứng |
| H3 | Tạp chất đi kèm dung dịch gốc hoặc dụng cụ | Hiệu ứng tăng theo thể tích dung dịch gốc, đúng kiểu gradient quan sát được | Phân tích hoá học dung dịch gốc; chạy lô trắng chỉ có dung môi |
| H4 | Khác biệt lô phôi, nhiệt độ, mật độ phôi | Dao động vài chục phần trăm giữa các lần lặp | Ba lần lặp độc lập kèm nhật ký nhiệt độ |
| H5 | PG thật sự độc hơn trong điều kiện này | Lặp lại cho LC50 cùng cỡ khi nồng độ đã được xác nhận | Lặp lại có đo nồng độ thực; tái lập được thì báo cáo như ngoại lệ |

H2 giải thích phần nền nhưng không giải thích gradient, vì nước cất giống nhau ở mọi giếng. Về thẩm thấu, PG ở 150 mg/L chỉ là 1,97 mM (khoảng 2 mOsm/kg), quá nhỏ để tạo chênh lệch giữa các giếng. Chỉ H1 và H3 cho đúng kiểu gradient quan sát được, và H1 rẻ nhất để kiểm.

## 6. Hiệu lực thí nghiệm và cách thiết kế lại

### 6.1. Đối chiếu với tiêu chí của TG 236

TG 236 quy định 20 phôi mỗi nồng độ, mỗi phôi một giếng, ít nhất năm nồng độ cộng lô đối chứng, kèm các tiêu chí hiệu lực mà phép thử phải đạt thì kết quả mới dùng được (OECD, 2013). Các thông số trong bảng dưới đây được đối chiếu qua tài liệu tóm lược của OECD và qua Pinto et al. (2025), chưa qua bản toàn văn TG 236.

**Bảng 5.** Tiêu chí của TG 236 và trạng thái của bộ dữ liệu này

| Tiêu chí | Yêu cầu | Bộ dữ liệu này |
| --- | --- | --- |
| Số phôi mỗi nồng độ | 20 phôi, mỗi phôi một giếng | 15 phôi chung một giếng — không đạt |
| Số nồng độ | ít nhất 5 nồng độ và một lô đối chứng | 5 nồng độ và đối chứng — đạt |
| Tỷ lệ sống của lô đối chứng | ≥ 90 % | 80 % ở 96 giờ — không đạt |
| Đối chứng dương | 3,4-dichloroaniline, tỷ lệ chết ≥ 30 % | không có — không rõ độ nhạy của lô phôi |
| Nước pha loãng | nước pha loãng tái tạo theo thực hành chuẩn của FET | nước cất — sai lệch so với chuẩn |
| Nồng độ thực | nên xác nhận bằng phân tích | không có; mọi nồng độ là danh nghĩa |
| Tỷ lệ thụ tinh, nhiệt độ, pH, oxy hoà tan | ≥ 70 %; 26 ± 1 °C; ghi nhận suốt phép thử | không ghi nhận |

Riêng tỷ lệ sống 80 % của lô đối chứng ở 96 giờ đã đủ để kết luận bộ dữ liệu không đạt hiệu lực: khi 20 % phôi đối chứng chết, phần chết do chất thử không tách được khỏi phần do điều kiện nuôi.

### 6.2. Thiết kế lại

Năm thay đổi, xếp theo mức ảnh hưởng:

1. **Dải nồng độ cách đều trên thang log** với hệ số khoảng 1,8–2,2, phủ vùng 50–150 mg/L, hoặc phủ 0,5–5 % nếu đi theo y văn. Cần ít nhất hai đến ba nồng độ cho tỷ lệ chết từng phần.
2. **Đủ phôi và đủ lặp**: 20 phôi mỗi nồng độ và ít nhất ba lần lặp độc lập trên các lô phôi khác nhau, để khoảng tin cậy phản ánh được biến thiên giữa các lô.
3. **Đối chứng dương 3,4-dichloroaniline** mỗi lần chạy, để biết lô phôi có nhạy bình thường hay không.
4. **Nước pha loãng tái tạo**, nhật ký nhiệt độ, pH, oxy hoà tan, và xác nhận nồng độ thực ở ít nhất hai đầu dải.
5. **Thêm chỉ tiêu dưới ngưỡng gây chết**: thời điểm nở, nhịp tim, chiều dài thân, vận động — những chỉ tiêu bắt được tác động của PG khi tỷ lệ chết không đổi (Massarsky et al., 2017; Shen et al., 2022).

Về phân tích, dùng mô hình liều–đáp ứng ngay từ đầu (Ritz & Streibig, 2005) và báo cáo LC50 kèm khoảng tin cậy, phương pháp ước lượng và hàm liên kết. Một con số LC50 không kèm phương pháp thì không ai kiểm lại được.

## 7. Dữ liệu FET nói được gì về an toàn của PG

Một bộ dữ liệu FET không trả lời được câu hỏi an toàn cho người, càng không khi nó chưa đạt tiêu chí hiệu lực. Phép so sánh hay gặp là đặt lượng PG người ăn vào cạnh nồng độ gây chết phôi cá rồi kết luận an toàn. Hai con số đó không so thẳng được: liều ăn vào tính bằng mg/kg thể trọng/ngày, nồng độ trong giếng tính bằng mg/L môi trường, và chỉ bắc cầu được qua liều nội bộ, tức nồng độ trong máu hoặc trong mô. Phôi ngâm trong dung dịch suốt 96 giờ cũng không tương đương với người ăn một lượng chất rồi chuyển hoá và thải ra.

Mức tham chiếu đúng là đánh giá của cơ quan quản lý: ADI 25 mg/kg thể trọng/ngày, phơi nhiễm P95 cao nhất 23,3 mg/kg thể trọng/ngày ở trẻ 3–9 tuổi và không nhóm dân số nào vượt ADI (EFSA ANS Panel, 2018), cùng tổng quan không tìm thấy bằng chứng độc tính sinh sản – phát triển ở người (Fowles et al., 2013). Giá trị của dữ liệu FET nằm ở chỗ khác: so sánh tương đối giữa các chất trong cùng một hệ thử, và bắt được tác động ở giai đoạn phát triển mà thử nghiệm trên con trưởng thành bỏ sót.

## 8. Kết luận

Bộ dữ liệu này đủ để nói một điều: trong điều kiện đã dùng có một ranh giới rất sắc giữa 50 và 150 mg/L, và ranh giới đó phụ thuộc nồng độ chứ không ngẫu nhiên. Nó không đủ để gắn một con số LC50 vào tên propylene glycol, vì ba lý do cộng lại: không nồng độ nào rơi vào vùng chuyển tiếp, lô đối chứng không đạt tiêu chí hiệu lực, và kết quả lệch y văn 150–350 lần theo hướng sinh học không giải thích được.

Ba thói quen dưới đây chuyển được sang bất kỳ phép thử liều–đáp ứng nào, và không thói quen nào tốn thêm một phôi. Đặt dải nồng độ trên thang log sao cho có ít nhất hai điểm đáp ứng từng phần. Chọn mô hình theo kiểu dữ liệu, không theo thói quen của bảng tính. Trước khi báo cáo, kiểm tính đơn điệu theo thời gian, độ rộng khoảng tin cậy và khoảng cách với y văn.

## Tài liệu tham khảo

Abbott, W. S. (1925). A method of computing the effectiveness of an insecticide. *Journal of Economic Entomology, 18*(2), 265–267. https://doi.org/10.1093/jee/18.2.265a

Bhattacharya, B., Narain, V., & Bondesson, M. (2021). E-cigarette vaping liquids and the flavoring chemical cinnamaldehyde perturb bone, cartilage and vascular development in zebrafish embryos. *Aquatic Toxicology, 240*, 105995. https://doi.org/10.1016/j.aquatox.2021.105995

Braunbeck, T., Kais, B., Lammer, E., Otte, J., Schneider, K., Stengel, D., & Strecker, R. (2015). The fish embryo test (FET): Origin, applications, and future. *Environmental Science and Pollution Research, 22*(21), 16247–16261. https://doi.org/10.1007/s11356-014-3814-7

Busquet, F., Strecker, R., Rawlings, J. M., Belanger, S. E., Braunbeck, T., Carr, G. J., Cenijn, P., Fochtman, P., Gourmelon, A., Hübler, N., Kleensang, A., Knöbel, M., Kussatz, C., Legler, J., Lillicrap, A., Martínez-Jerónimo, F., Polleichtner, C., Rzodeczko, H., Salinas, E., … Halder, M. (2014). OECD validation study to assess intra- and inter-laboratory reproducibility of the zebrafish embryo toxicity test for acute aquatic toxicity testing. *Regulatory Toxicology and Pharmacology, 69*(3), 496–511. https://doi.org/10.1016/j.yrtph.2014.05.018

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

EFSA Panel on Food Additives and Nutrient Sources added to Food (ANS). (2018). Re-evaluation of propane-1,2-diol (E 1520) as a food additive. *EFSA Journal, 16*(4), e05235. https://doi.org/10.2903/j.efsa.2018.5235

Fowles, J. R., Banton, M. I., & Pottenger, L. H. (2013). A toxicological review of the propylene glycols. *Critical Reviews in Toxicology, 43*(4), 363–390. https://doi.org/10.3109/10408444.2013.792328

Hamilton, M. A., Russo, R. C., & Thurston, R. V. (1977). Trimmed Spearman–Karber method for estimating median lethal concentrations in toxicity bioassays. *Environmental Science & Technology, 11*(7), 714–719. https://doi.org/10.1021/es60130a004

Howe, K., Clark, M. D., Torroja, C. F., Torrance, J., Berthelot, C., Muffato, M., Collins, J. E., Humphray, S., McLaren, K., Matthews, L., McLaren, S., Sealy, I., Caccamo, M., Churcher, C., Scott, C., Barrett, J. C., Koch, R., Rauch, G.-J., White, S., … Stemple, D. L. (2013). The zebrafish reference genome sequence and its relationship to the human genome. *Nature, 496*(7446), 498–503. https://doi.org/10.1038/nature12111

Kimmel, C. B., Ballard, W. W., Kimmel, S. R., Ullmann, B., & Schilling, T. F. (1995). Stages of embryonic development of the zebrafish. *Developmental Dynamics, 203*(3), 253–310. https://doi.org/10.1002/aja.1002030302

Lammer, E., Carr, G. J., Wendler, K., Rawlings, J. M., Belanger, S. E., & Braunbeck, T. (2009). Is the fish embryo toxicity test (FET) with the zebrafish (*Danio rerio*) a potential alternative for the fish acute toxicity test? *Comparative Biochemistry and Physiology Part C: Toxicology & Pharmacology, 149*(2), 196–209. https://doi.org/10.1016/j.cbpc.2008.11.006

Luo, R., He, C., He, J., Li, Z., Wang, Y., Hou, M., Li, P., Yu, W., Cheng, S., & Song, Z. (2024). Acute toxicology on *Danio rerio* embryo and adult from Chinese traditional medicine preparation Danggui Shaoyao san. *Journal of Ethnopharmacology, 321*, 117528. https://doi.org/10.1016/j.jep.2023.117528

Maes, J., Verlooy, L., Buenafe, O. E., de Witte, P. A. M., Esguerra, C. V., & Crawford, A. D. (2012). Evaluation of 14 organic solvents and carriers for screening applications in zebrafish embryos and larvae. *PLoS ONE, 7*(10), e43850. https://doi.org/10.1371/journal.pone.0043850

Massarsky, A., Abdel, A., Glazer, L., Levin, E. D., & Di Giulio, R. T. (2017). Exposure to 1,2-propanediol impacts early development of zebrafish (*Danio rerio*) and induces hyperactivity. *Zebrafish, 14*(3), 216–222. https://doi.org/10.1089/zeb.2016.1400

OECD. (2013). *Test No. 236: Fish embryo acute toxicity (FET) test*. OECD Guidelines for the Testing of Chemicals, Section 2. OECD Publishing. https://doi.org/10.1787/9789264203709-en

Pinto, J. N., Pereira, A., Silva, A. R. R., Cardoso, D. N., Mostafaie, A., Campos, F., Rehan, I., Moreira, O., Lopes, I. G., Murta, D., Afonso, A., Oliveira, M., Silvério, K. S., Santos, M. T., Carvalho, F., Almeida, A., & Loureiro, S. (2025). A comprehensive ecotoxicological evaluation of a treated olive mill wastewater and obtained sludge. *Toxics, 13*(8), 648. https://doi.org/10.3390/toxics13080648

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5), 1–22. https://doi.org/10.18637/jss.v012.i05

Shen, C., Zhao, X., He, C., & Zuo, Z. (2022). Developmental toxicity and neurotoxicity assessment of R-, S-, and RS-propylene glycol enantiomers in zebrafish (*Danio rerio*) larvae. *Environmental Science and Pollution Research, 29*(20), 30537–30547. https://doi.org/10.1007/s11356-021-17538-8

Warton, D. I., & Hui, F. K. C. (2011). The arcsine is asinine: The analysis of proportions in ecology. *Ecology, 92*(1), 3–10. https://doi.org/10.1890/10-0340.1
