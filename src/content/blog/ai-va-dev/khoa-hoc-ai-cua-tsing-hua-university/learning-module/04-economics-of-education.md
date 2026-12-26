---
title: >-
  Học thêm tăng lương vì kỹ năng hay vì tấm bằng? Bằng chứng về lợi suất giáo
  dục
type: article
tags:
  - article
  - ai-development
  - economics-of-education
  - causal-inference
  - labor-economics
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 04 - Economics of
  Education.md
url: /blog/economics-of-education/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 4
translationUrl: /en/blog/economics-of-education/
translationTitle: >-
  Does More Schooling Pay Off Through Skills or the Diploma? The Evidence on
  Returns
description: >-
  Lợi suất giáo dục khoảng 9%/năm học: vốn nhân lực hay tín hiệu? Tổng quan
  sheepskin, hàm Mincer, employer learning và bằng chứng Mỹ, Colombia, Trung
  Quốc.
isIndex: false
---
Lợi suất giáo dục (returns to education) là mức tăng thu nhập gắn với một năm học thêm; tổng hợp 1.120 ước lượng ở 139 nước trong giai đoạn 1950–2014 cho con số trung bình khoảng 9% mỗi năm học (Psacharopoulos & Patrinos, 2018). Con số đó khớp với cả ba lý thuyết: vốn nhân lực (học làm tăng năng suất), tín hiệu (tấm bằng chứng nhận năng lực sẵn có) và phân khúc thị trường lao động (bằng cấp mở cửa vào khu vực trả lương cao). Muốn biết lương tăng vì năng suất hay vì tín hiệu thì phải có thiết kế tách được tấm bằng khỏi kỹ năng, và bài này xếp tám hướng thực nghiệm thành năm nhóm theo thứ mà mỗi thiết kế giữ cố định. Kết quả không đồng nhất: ở Mỹ giá trị tín hiệu của bằng phổ thông nhỏ và nhà tuyển dụng học nhanh, ở một đại học Colombia giảm khối lượng học làm giảm lương, còn một số bằng chứng ở Trung Quốc và ở một trường đại học danh tiếng tại Colombia gợi ý vai trò tín hiệu lớn hơn, nhưng các ước lượng đó kém chắc chắn hơn (nghiên cứu Trung Quốc ước tính phần tín hiệu 5,5 điểm phần trăm so với 4,0 điểm của vốn nhân lực mà không báo khoảng tin cậy).

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Lợi suất tư nhân trung bình khoảng 9% mỗi năm học; lợi suất đại học tăng theo thời gian và phụ nữ có lợi suất trung bình cao hơn nam (Psacharopoulos & Patrinos, 2018).
- Một ước lượng nhân quả tốt (biến công cụ, sinh đôi) cho biết học thêm có làm tăng lương cá nhân không, nhưng không cho biết vì sao.
- Muốn phân biệt vốn nhân lực với tín hiệu, thiết kế phải giữ kỹ năng và đổi tấm bằng, giữ tấm bằng và đổi kỹ năng, hoặc đổi lượng thông tin nhà tuyển dụng có.
- Bằng chứng Mỹ nghiêng về vai trò tín hiệu nhỏ hoặc ngắn hạn. Một số bằng chứng ở Trung Quốc và ở trường đại học danh tiếng tại Colombia gợi ý vai trò tín hiệu lớn hơn, nhưng các ước lượng kém chắc chắn hơn; tỉ trọng phụ thuộc thể chế.
- Với quyết định cá nhân, cơ chế ít quan trọng; với chính sách giáo dục, cơ chế quyết định nên mở rộng bằng cấp hay cải thiện thông tin tuyển dụng.

</div>

## 1. Lợi suất giáo dục là gì và vì sao cơ chế lại quan trọng

Lợi suất giáo dục thường được đo bằng phần trăm thu nhập tăng thêm khi một người học thêm một năm, so với người giống họ ở các đặc điểm quan sát được. Trong tổng hợp 1.120 ước lượng ở 139 nước, giai đoạn 1950–2014, của Psacharopoulos và Patrinos (2018), lợi suất tư nhân trung bình khoảng 9% mỗi năm học. Lợi suất tư nhân của giáo dục đại học đã tăng, và phụ nữ có lợi suất trung bình cao hơn nam giới. "Tư nhân" (private) là phần lợi người học nhận sau khi trừ chi phí họ trả; "xã hội" (social) tính thêm chi phí công và lợi ích cho người khác.

Giả sử bạn đang cân nhắc học thạc sĩ. Câu hỏi thực tế là chi phí có được bù lại không. Chi phí gồm học phí và thu nhập bỏ lỡ (chi phí cơ hội) trong thời gian học. Lợi ích là phần lương cao hơn trong những năm làm việc sau đó. Tiền hôm nay và tiền ba mươi năm sau không cùng giá trị, nên phải chiết khấu về hiện tại, tức tính giá trị hiện tại ròng (NPV).

<div class="callout callout-example">
<p class="callout-title">Ví dụ giả định: học thạc sĩ hai năm có đáng không?</p>

Giả định (không phải dữ liệu thật): học phí 100 triệu đồng mỗi năm, thu nhập bỏ lỡ 150 triệu đồng mỗi năm, cả hai phát sinh đầu năm học thứ nhất và thứ hai; sau khi tốt nghiệp, lương cao hơn 60 triệu đồng mỗi năm trong 30 năm. Tổng chi phí danh nghĩa là 500 triệu đồng.

</div>

```python
import pandas as pd

# Ví dụ giả định: chương trình thạc sĩ 2 năm (đơn vị: triệu đồng)
hoc_phi = 100        # học phí mỗi năm, trả đầu năm (t = 0, 1)
thu_nhap_bo_lo = 150 # thu nhập bỏ lỡ mỗi năm khi đi học (t = 0, 1)
chenh_luong = 60     # chênh lệch lương mỗi năm sau khi tốt nghiệp
so_nam_lam = 30      # số năm hưởng chênh lệch (t = 2 ... 31)

dong_tien = [-(hoc_phi + thu_nhap_bo_lo)] * 2 + [chenh_luong] * so_nam_lam

def npv(r, cf):
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))

def irr(cf, lo=-0.99, hi=1.0, tol=1e-7):
    # tìm r sao cho NPV = 0 bằng chia đôi (NPV giảm dần theo r)
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(mid, cf) > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return (lo + hi) / 2

bang = pd.DataFrame({"lai_suat": [0.03, 0.06, 0.10]})
bang["NPV_trieu_dong"] = bang["lai_suat"].apply(lambda r: round(npv(r, dong_tien), 1))
print(bang.to_string(index=False))
print("Tổng chi phí:", 2 * (hoc_phi + thu_nhap_bo_lo), "triệu đồng")
print("IRR ≈", round(irr(dong_tien) * 100, 2), "%")
```

NPV bằng 649,1 triệu đồng với lãi suất chiết khấu 3%, 293,3 triệu với 6% và chỉ còn 36,9 triệu với 10%; tỉ suất hoàn vốn nội bộ (IRR) khoảng 10,87%. Chi phí dồn vào hai năm đầu còn lợi ích trải ra ba mươi năm, nên kết luận đổi khá mạnh theo lãi suất chiết khấu. Phép tính này cũng **không cần biết** vì sao lương cao hơn. Người học vẫn nhận thêm 60 triệu mỗi năm, dù nhà tuyển dụng trả cho kỹ năng mới hay cho tấm bằng.

Với chính sách thì khác. Nếu giáo dục chủ yếu làm tăng năng suất (vốn nhân lực), lợi suất xã hội không thấp hơn lợi suất tư nhân, và mở rộng giáo dục làm tăng sản lượng. Nếu giáo dục chủ yếu là tín hiệu, một phần lợi suất tư nhân chỉ là phân phối lại vị trí giữa người có bằng và người không có; lợi suất xã hội có thể thấp hơn, và khi ai cũng có bằng thì bằng mất khả năng phân biệt, dễ dẫn tới lạm phát bằng cấp (credential inflation). Đây là hệ quả logic của mô hình (mục 2.2), không phải một con số đo được. Còn nếu thị trường bị phân khúc, giáo dục là vé vào khu vực tốt, và chính sách nên nhắm vào rào cản giữa các khu vực (Doeringer & Piore, 1971; Reich et al., 1973).

Các mục sau lần lượt so dự đoán của ba lý thuyết (mục 2), giải thích vì sao hồi quy lương thông thường không phân xử được (mục 3), xếp các hướng thực nghiệm theo thứ chúng giữ cố định (mục 4, 5) và bàn về giới hạn của thước đo "số năm đi học" (mục 6). Đây là tổng quan có chọn lọc (narrative review), không phải systematic review hay meta-analysis: nghiên cứu được chọn vì là công trình kinh điển của từng hướng hoặc là bằng chứng hiếm hoi cho Trung Quốc và Colombia, và nhiều nghiên cứu được tóm tắt theo phần tóm tắt đã công bố.

## 2. Ba lý thuyết và các dự đoán khác nhau của chúng

### 2.1. Vốn nhân lực: học làm tăng năng suất

Lý thuyết vốn nhân lực (human capital theory) coi giáo dục là khoản đầu tư vào chính con người. Schultz (1961) đưa ý này vào bài diễn văn chủ tịch Hiệp hội Kinh tế Mỹ. Becker (1962) phân tích lý thuyết của việc đầu tư vào vốn nhân lực. Mincer (1958) dùng nó để giải thích phân phối thu nhập cá nhân, và về sau (1974) đưa ra hàm thu nhập mang tên ông. Schultz nhận giải Nobel kinh tế năm 1979 cùng Arthur Lewis cho nghiên cứu về phát triển kinh tế; Becker nhận giải năm 1992 (NobelPrize.org, n.d.).

Logic của lý thuyết là chi phí – lợi ích ở biên. Mỗi năm học thêm có tỉ suất lợi ích biên (marginal rate of return, MRR) giảm dần: năm học sau thường đắt hơn vì thu nhập bỏ lỡ lớn hơn, và thời gian còn lại để hưởng lợi ngắn hơn. Chi phí biên của vốn (MC) là lãi suất người học phải trả hoặc bỏ lỡ. Người học dừng ở số năm $S^*$ tại đó MRR = MC (Hình 1). Người có năng lực cao hơn hoặc vay được vốn rẻ hơn sẽ có $S^*$ lớn hơn.

![Quy tắc biên của đầu tư giáo dục: người học dừng khi lợi suất biên bằng chi phí biên của vốn](/vault-assets/bv-04-economics-of-education-1-d09321e1.webp)
*Hình 1. Quy tắc biên của đầu tư giáo dục: người học dừng khi lợi suất biên bằng chi phí biên của vốn. Đường minh hoạ, không phải dữ liệu.*

Lý thuyết này có ba dự đoán riêng. Học thêm làm tăng năng suất ngay cả khi không có thêm bằng. Năm học bỏ dở vẫn có giá trị gần như năm học hoàn thành. Lợi suất xã hội không thấp hơn lợi suất tư nhân.

### 2.2. Tín hiệu và sàng lọc: tấm bằng chứng nhận năng lực sẵn có

Lý thuyết tín hiệu (signaling) bắt đầu từ thông tin bất đối xứng: người lao động biết năng lực của bản thân, nhà tuyển dụng thì không. Spence (1973) chỉ ra rằng giáo dục có thể làm tín hiệu ngay cả khi không làm tăng năng suất, với một điều kiện: chi phí lấy tín hiệu phải khác nhau đủ nhiều giữa người gửi. Nhà tuyển dụng chỉ phân biệt được người năng suất cao nếu việc học rẻ hơn với họ, rẻ đến mức người năng suất thấp chọn học ít hơn (Royal Swedish Academy of Sciences, 2001).

Hình 2 minh hoạ cân bằng phân tách (separating equilibrium) bằng số đơn giản. Người năng suất thấp tạo ra 1 đơn vị, người năng suất cao tạo ra 2. Chi phí học e là e với người năng suất thấp và e/2 với người năng suất cao. Nhà tuyển dụng trả 2 cho ai có học vấn ít nhất $e^*$, trả 1 cho người còn lại. Người năng suất thấp không bắt chước nếu $2 - e^* \le 1$, tức $e^* \ge 1$; người năng suất cao muốn học nếu $2 - e^*/2 \ge 1$, tức $e^* \le 2$. Mọi ngưỡng trong khoảng 1 đến 2 đều giữ được phân tách, và trong mô hình này học vấn không làm ai giỏi hơn. Nếu không ai lấy tín hiệu, nhà tuyển dụng trả mọi người cùng một mức bằng năng suất trung bình. Đó là cân bằng gộp (pooling equilibrium).

![Cân bằng phân tách trong mô hình Spence](/vault-assets/bv-04-economics-of-education-2-78b7b2dc.webp)
*Hình 2. Cân bằng phân tách trong mô hình Spence. Với ngưỡng e\* = 1,5, người năng suất thấp không học vì chi phí (1,5) vượt phần lương tăng thêm (1); người năng suất cao học vì chi phí chỉ 0,75. Số minh hoạ.*

Arrow (1973) mô tả giáo dục đại học như một bộ lọc (filter), còn Stiglitz (1975) phát triển lý thuyết sàng lọc (screening) và hệ quả của nó với phân phối thu nhập. Hai khái niệm khác nhau ở bên chủ động. Tín hiệu do người có thông tin gửi đi. Sàng lọc do bên thiếu thông tin thiết kế, ví dụ đưa ra một thực đơn hợp đồng để người lao động tự chọn (Royal Swedish Academy of Sciences, 2001). Akerlof, Spence và Stiglitz cùng nhận giải Nobel năm 2001 cho phân tích thị trường có thông tin bất đối xứng (NobelPrize.org, n.d.).

Nếu tín hiệu là cơ chế chính, ta sẽ thấy lương nhảy bậc ở năm lấy bằng (sheepskin effect), thấy vai trò của bằng giảm dần khi nhà tuyển dụng quan sát được năng suất thật (employer learning), và lợi suất tư nhân có thể lớn hơn lợi suất xã hội. Điểm cốt lõi, theo Weiss (1995), là doanh nghiệp suy ra những đặc điểm không quan sát được của người lao động từ học vấn, kinh nghiệm hay thước đo trực tiếp về hiệu quả công việc.

### 2.3. Phân khúc thị trường lao động: bằng cấp là vé vào khu vực tốt

Lý thuyết phân khúc (labor market segmentation) cho rằng thị trường lao động không phải một thị trường cạnh tranh duy nhất. Doeringer và Piore (1971) mô tả thị trường lao động nội bộ (internal labor market), nơi lương và thăng tiến theo quy tắc của doanh nghiệp. Họ phân biệt thị trường sơ cấp (việc ổn định, lương cao, có lộ trình) với thị trường thứ cấp (việc bấp bênh, lương thấp). Reich, Gordon và Edwards (1973) đưa ra một lý thuyết phân khúc rộng hơn.

Theo lý thuyết này, lợi suất giáo dục khác nhau giữa các phân khúc, chuyển từ phân khúc này sang phân khúc khác rất khó, và người cùng trình độ có thu nhập khác nhau theo ngành, khu vực, loại hình sở hữu. Ở Trung Quốc, đăng ký hộ khẩu (hukou) tạo ra đúng loại ranh giới này. Meng và Zhang (2001) dùng hai khảo sát ở Thượng Hải; riêng khảo sát dân nhập cư có 6.609 người, trong đó 5.614 người từ nông thôn. Họ thấy chênh lệch lớn về nghề nghiệp và tiền lương giữa lao động nhập cư từ nông thôn và dân đô thị, phần lớn không giải thích được bằng khác biệt năng suất.

### 2.4. Một cầu nối: vốn nhân lực mang tính phân phối

Wang (2009) đề xuất tách vốn nhân lực theo hai chiều: sản xuất (productive) hay phân phối (distributive), và tư nhân (private) hay tập thể (collective). Ý "vốn nhân lực phân phối" gần với lập luận của lý thuyết tín hiệu. Có những năng lực giúp cá nhân giành phần lớn hơn trong chiếc bánh mà không làm bánh to hơn.

**Bảng 1.** Ba lý thuyết, dự đoán phân biệt và thiết kế kiểm định

| | Vốn nhân lực | Tín hiệu / sàng lọc | Phân khúc |
| --- | --- | --- | --- |
| Giáo dục làm gì | tăng năng suất | chứng nhận năng lực sẵn có | mở cửa vào khu vực tốt |
| Tác giả nền | Schultz, Becker, Mincer | Spence, Arrow, Stiglitz | Doeringer & Piore; Reich, Gordon & Edwards |
| Tương quan học vấn – lương | dương | dương | dương |
| Dự đoán phân biệt | năm bỏ dở có giá trị; giảm kỹ năng thì giảm lương | lương nhảy ở năm lấy bằng; vai trò bằng giảm theo kinh nghiệm | lợi suất khác theo khu vực; khó chuyển khu vực |
| Lợi suất xã hội so với tư nhân | không thấp hơn | có thể thấp hơn | tuỳ rào cản |
| Thiết kế kiểm định | giữ bằng, đổi kỹ năng | giữ kỹ năng, đổi bằng; employer learning | so sánh khu vực, mức khớp nghề |

## 3. Hàm Mincer và bài toán nhận diện

Hàm thu nhập Mincer (Mincer earnings function) là công cụ thực nghiệm phổ biến nhất của kinh tế học giáo dục (Mincer, 1974):

$$\ln w_i = \beta_0 + \beta_1 S_i + \beta_2 X_i + \beta_3 X_i^2 + u_i$$

trong đó $w$ là lương, $S$ là số năm đi học, $X$ là số năm kinh nghiệm. Hệ số $\beta_1$ thường được đọc là "lợi suất của một năm học". Cách đọc đó dựa trên hai giả định. Thứ nhất, $\beta_1$ chỉ bằng tỉ suất hoàn vốn nội bộ khi chấp nhận một số giả định về dạng hàm, học phí, thuế, và việc học không tương tác với kinh nghiệm; nới các giả định này thì ước lượng IRR thay đổi (Heckman et al., 2006). Thứ hai, $\beta_1$ chỉ là tác động nhân quả nếu số năm học không tương quan với $u$.

Giả định thứ hai hiếm khi đúng. Người có năng lực cao hơn ($A$) vừa học nhiều hơn vừa được trả cao hơn. Nếu $A$ bị bỏ sót, theo công thức biến bỏ sót (omitted variable bias, xem [bài suy luận nhân quả](/blog/causal-inference/)), hệ số OLS hội tụ về $\beta_1 + \gamma\,\mathrm{Cov}(S,A)/\mathrm{Var}(S)$, với $\gamma$ là tác động của năng lực lên lương. Kết quả là chệch lên (ability bias). Ngược lại, số năm học tự khai có sai số, và sai số ngẫu nhiên kéo hệ số về 0 (attenuation bias, xem [bài thống kê và hồi quy](/blog/statistic-and-regression/)). Hai độ chệch ngược chiều nhau. Mô phỏng nhỏ dưới đây cho thấy chúng có thể gần như triệt tiêu nhau.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
n = 200_000
A = rng.normal(0, 1, n)                      # năng lực, không quan sát được
S = 12 + 1.5 * A + rng.normal(0, 2, n)       # số năm học thật, tương quan với năng lực
lnw = 1.0 + 0.08 * S + 0.10 * A + rng.normal(0, 0.4, n)   # lợi suất thật = 8 %
S_khai = S + rng.normal(0, 1.2, n)           # số năm học tự khai, có sai số

def ols_slope(y, x):
    x = x - x.mean()
    return float((x * (y - y.mean())).sum() / (x ** 2).sum())

# Hệ số OLS chỉ dùng S (bỏ sót A): chệch lên theo công thức OVB
b_ovb = ols_slope(lnw, S)
ovb_lt = 0.08 + 0.10 * np.cov(S, A)[0, 1] / S.var()
# Hệ số OLS dùng S tự khai: thêm attenuation
b_both = ols_slope(lnw, S_khai)
# Nếu quan sát được A: hồi quy đa biến lnw ~ S + A
X = np.column_stack([np.ones(n), S, A])
b_full = np.linalg.lstsq(X, lnw, rcond=None)[0][1]

print(pd.Series({
    "lợi suất thật": 0.08,
    "OLS kiểm soát A": round(b_full, 4),
    "OLS bỏ sót A": round(b_ovb, 4),
    "OVB lý thuyết": round(ovb_lt, 4),
    "OLS bỏ sót A + S tự khai": round(b_both, 4),
}).to_string())
```

Với lợi suất thật 8%, hồi quy bỏ sót năng lực cho 0,1041 (công thức cho 0,1039). Thêm sai số khai báo, hệ số rơi xuống 0,0847. Con số này gần giá trị thật, nhưng là vì hai lỗi bù nhau, không phải vì mô hình đúng.

Có một vấn đề còn khó hơn hai độ chệch kia. Giả sử một thiết kế loại được cả hai. Thứ thu được là **lợi suất nhân quả của việc học thêm đối với cá nhân**. Trong mô hình tín hiệu, học thêm cũng làm lương cá nhân tăng một cách nhân quả, vì nhà tuyển dụng trả theo tấm bằng. Riley (1979) nói rõ điều này: tương quan giữa thu nhập, học vấn và năng lực cũng phù hợp với việc giáo dục được dùng để sàng lọc. Vì vậy biến công cụ và sinh đôi không tự phân xử được vốn nhân lực và tín hiệu.

```mermaid
flowchart TB
    A[Năng lực bẩm sinh] --> S[Số năm đi học]
    A --> W[Lương]
    S --> K[Kỹ năng]
    S --> D[Tấm bằng]
    K --> W
    D --> I[Niềm tin của nhà tuyển dụng]
    I --> W
```
*Hình 3. Hai đường từ học vấn đến lương. Vốn nhân lực đi qua kỹ năng; tín hiệu đi qua tấm bằng và niềm tin của nhà tuyển dụng. Ước lượng nhân quả của S lên lương gộp cả hai đường.*

## 4. Tám hướng thực nghiệm, xếp thành năm nhóm

Tài liệu thực nghiệm thường được kể theo tám hướng: hiệu ứng tấm bằng, so sánh khu vực sàng lọc và không sàng lọc, khớp giáo dục – công việc, sinh đôi, cú sốc chính sách, employer learning, kênh tuyển dụng và bài kiểm tra tuyển dụng. Cách kể đó trộn câu hỏi "có tăng lương không" với câu hỏi "tăng qua đường nào", nên ở đây các hướng được xếp lại theo thứ mà thiết kế giữ cố định (Hình 4).

```mermaid
flowchart TB
    Q[Thiết kế giữ cố định gì?] --> P[Phân xử trực tiếp cơ chế]
    Q --> N["Không phân xử trực tiếp: A. lợi suất nhân quả (quý sinh, sinh đôi, luật học bắt buộc); E. so sánh khu vực, mức khớp nghề"]
    P --> B["B. Giữ kỹ năng, đổi tấm bằng (sheepskin, RD ngưỡng thi, GED)"]
    P --> C["C. Giữ tấm bằng, đổi kỹ năng (cải cách học chế, cải cách chương trình)"]
    P --> D["D. Đổi thông tin của nhà tuyển dụng (employer learning, bài kiểm tra tuyển dụng)"]
```
*Hình 4. Năm nhóm thiết kế, chia theo việc thiết kế có trực tiếp phân biệt vốn nhân lực với tín hiệu hay không. Chỉ B, C, D làm được điều đó.*

### 4.1. Nhóm A: ước lượng lợi suất nhân quả

**Biến công cụ theo quý sinh.** Angrist và Krueger (1991) dùng quý sinh làm biến công cụ. Luật học bắt buộc tính theo tuổi, nên người sinh đầu năm được phép bỏ học khi đã học ít hơn. Khoảng 25% người có khả năng bỏ học vẫn ở lại trường vì luật, và ước lượng IV gần với OLS. Bound, Jaeger và Baker (1995) chỉ ra rằng khi công cụ giải thích rất ít biến thiên của số năm học, ước lượng IV trong mẫu hữu hạn chệch về phía OLS; họ lấy chính quý sinh làm ví dụ.

**Sinh đôi.** Sinh đôi cùng trứng có cùng gen và gia đình, nên chênh lệch trong cặp loại được phần năng lực và hoàn cảnh chung. Ashenfelter và Krueger (1994) thấy năng lực bỏ sót không làm lợi suất chệch lên, còn sai số khai báo làm chệch xuống; sau khi sửa sai số, mỗi năm học tăng lương khoảng 12–16%. Ashenfelter và Rouse (1998), với khoảng 700 người sinh đôi cùng trứng, ước tính lợi suất trung bình 9%, hơi cao hơn ở người năng lực thấp; ước lượng chéo thông thường chỉ chệch lên chút ít. Bound và Solon (1999) cảnh báo rằng việc ai trong cặp học nhiều hơn có thể không ngẫu nhiên (khác biệt cân nặng lúc sinh gắn với khác biệt học vấn và IQ), và sai số đo lường bị khuếch đại khi lấy hiệu trong cặp. Ước lượng sinh đôi vì vậy có thể bất nhất chẳng kém ước lượng chéo.

**Cú sốc chính sách.** Card (2001) điểm lại các nghiên cứu dùng luật học bắt buộc, khoảng cách đến trường và các đặc điểm phía cung làm công cụ. Ước lượng IV thường bằng hoặc lớn hơn OLS. Một cách giải thích: nhóm học vấn thấp, vốn là nhóm bị các cải cách này tác động, có lợi suất biên cao.

Bằng chứng nhóm A ủng hộ lợi suất nhân quả dương. Nhưng như mục 3 đã chỉ ra, nhóm này không phân biệt được cơ chế.

### 4.2. Nhóm B: giữ kỹ năng, đổi tấm bằng

**Sheepskin effect.** Nếu lương chỉ phản ánh kỹ năng, năm học thứ 12 không có lý do đáng giá hơn hẳn năm thứ 11. Layard và Psacharopoulos (1974) từng bác giả thuyết sàng lọc vì lợi suất của người bỏ dở không thấp hơn người hoàn thành. Hungerford và Solon (1987) tìm thấy hiệu ứng tấm bằng đáng kể và có ý nghĩa thống kê, nhưng cũng nói chúng có thể được giải thích mà không cần sàng lọc. Jaeger và Page (1996) dùng dữ liệu CPS tháng 3 năm 1991–1992, có cả số năm học lẫn bằng cấp thực nhận. Hiệu ứng tấm bằng của bằng phổ thông và đại học lớn hơn đáng kể so với các ước lượng chỉ dựa trên số năm học, và ít khác biệt theo chủng tộc và giới. Mối đe doạ chung của hướng này: người hoàn thành bằng có thể khác người bỏ dở ở năng lực, sự kiên trì hay hoàn cảnh không quan sát được.

**Hồi quy gián đoạn quanh ngưỡng thi.** Clark và Martorell (2014) so sánh học sinh vừa đỗ và vừa trượt kỳ thi tốt nghiệp phổ thông. Hai nhóm gần như giống nhau về kỹ năng, chỉ khác tấm bằng. Họ tìm thấy ít bằng chứng rằng bằng phổ thông có giá trị tín hiệu.

**GED.** Tyler, Murnane và Willett (2000) dùng khác biệt ngưỡng đỗ kỳ thi GED giữa các bang. Giá trị tín hiệu làm tăng thu nhập 10–19% cho nam thanh niên da trắng bỏ học, nhưng không có ý nghĩa thống kê với nhóm thiểu số.

**Kiểm định cân bằng.** Lang và Kropp (1986) dùng một dự đoán khác. Theo sàng lọc, luật học bắt buộc khiến cả người không bị luật ràng buộc cũng học thêm để giữ khoảng cách tín hiệu; họ thấy tỉ lệ đi học tăng ở nhóm tuổi mà luật không trực tiếp tác động. Bedard (2001) thấy nơi có trường đại học thì tỉ lệ bỏ học phổ thông cao hơn, phù hợp với tín hiệu và trái với vốn nhân lực thuần tuý.

Ở nhóm B, giá trị tín hiệu thay đổi theo loại bằng, nhóm người và thiết kế.

### 4.3. Nhóm C: giữ tấm bằng, đổi kỹ năng

**Cải cách học chế ở Trung Quốc.** Guan và Sun (2020) khai thác việc một số nơi ở Trung Quốc dùng hệ tiểu học 5 năm + trung học cơ sở 3 năm (5-3), nơi khác dùng 6-3. Cùng tấm bằng trung học cơ sở, người học hệ 6-3 có thêm một năm tiểu học. Dữ liệu là Khảo sát động thái lao động Trung Quốc (CLDS) 2012, người 23–42 tuổi, tổng mẫu 2.393, mẫu có việc làm 1.452. Hệ học chế được suy ra từ năm bắt đầu và kết thúc học do người trả lời khai. Tác giả dùng học chế làm biến công cụ cho số năm học, kết hợp ghép điểm xu hướng, và tự nêu rằng học chế không phân bổ ngẫu nhiên mà có chọn lọc theo vùng.

Phép tách đi như sau (Hình 5). Hệ 6-3 làm tăng số năm học khoảng 1,39 năm: một năm tiểu học cộng phần học cao hơn về sau. Lợi suất một năm học là 9,5%. Nếu mọi năm học đều mang cả vốn nhân lực lẫn tín hiệu, lương phải tăng 1,39 × 9,5 ≈ 13,2%. Tác động thực của hệ 6-3 chỉ khoảng 7,7%. Năm tiểu học thêm không đổi tấm bằng, nên khoảng hụt 13,2 − 7,7 = 5,5 được quy cho tín hiệu, phần còn lại 9,5 − 5,5 = 4,0 cho vốn nhân lực.

![Phép tách của Guan và Sun (2020)](/vault-assets/bv-04-economics-of-education-3-673bd23a.webp)
*Hình 5. Phép tách của Guan và Sun (2020). Các con số là ước lượng điểm; bài không báo khoảng tin cậy cho phần tín hiệu và phần vốn nhân lực.*

Kết quả này cần đọc thận trọng, vì ba lý do. Thứ nhất, đây là phép trừ giữa các ước lượng điểm, không có sai số chuẩn cho hai thành phần; nói tín hiệu "chiếm ưu thế" là mạnh hơn mức bằng chứng cho phép. Thứ hai, phép tách dựa trên hai giả định do chính tác giả nêu: tác động vốn nhân lực của mỗi năm học là như nhau (năm tiểu học bằng năm đại học), và tín hiệu của mỗi bậc sau trung học cơ sở tỉ lệ với số năm của bậc đó. Nếu năm tiểu học có lợi suất kỹ năng thấp hơn năm học bậc cao, phần "tín hiệu" bị thổi phồng. Thứ ba, suy học chế từ năm tự khai gây sai số đo lường do lưu ban, nhảy lớp.

**Colombia.** Arteaga (2018) khai thác việc Đại học Los Andes giảm khối lượng học khoảng 20% ở ngành kinh tế và 14% ở ngành kinh doanh, trong khi tấm bằng giữ nguyên. Lương giảm khoảng 16% và 13%; xác suất được Ngân hàng Trung ương Colombia tuyển giảm 17 điểm phần trăm. Kết quả này ủng hộ vốn nhân lực. Cũng ở Colombia, Barrera-Osorio và Bayona-Rodríguez (2019) dùng hồi quy gián đoạn quanh điểm chuẩn của một đại học tư rất chọn lọc. Được nhận làm tăng xác suất tốt nghiệp 7 điểm phần trăm, việc làm 7,4 điểm và thu nhập 4,6 điểm, nhưng không cải thiện điểm thi chuẩn hoá đầu ra. Tác giả kết luận trường danh tiếng chủ yếu là nguồn tín hiệu.

Cùng logic "giữ bằng, đổi kỹ năng", nhóm C cho kết luận khác nhau tuỳ bậc học, thị trường và mức chắc chắn của ước lượng.

### 4.4. Nhóm D: đổi thông tin của nhà tuyển dụng

Nếu bằng cấp là tín hiệu, giá trị của nó phải giảm khi nhà tuyển dụng quan sát được năng suất thật. Farber và Gibbons (1996) xây mô hình học hỏi về năng lực người lao động. Mô hình dự đoán rằng những biến tương quan với năng lực mà nhà tuyển dụng không thấy, như điểm một số bài kiểm tra, ngày càng tương quan với lương theo kinh nghiệm. Altonji và Pierret (2001) dùng dữ liệu NLSY79. Hệ số của học vấn (dễ quan sát) giảm còn hệ số của điểm AFQT (khó quan sát) tăng khi kinh nghiệm tăng, phù hợp với phân biệt đối xử thống kê dựa trên học vấn lúc mới vào nghề.

Lange (2007) đo tốc độ học của nhà tuyển dụng. Sai số trong kỳ vọng ban đầu giảm khoảng một nửa trong ba năm, nên tín hiệu chiếm dưới 25% lợi ích của việc đi học với phần lớn giá trị tham số. Con số này là cận trên và phụ thuộc lãi suất chiết khấu.

Thông tin thay cho tấm bằng cũng có thể đến từ bài kiểm tra tuyển dụng. Autor và Scarborough (2008) nghiên cứu một chuỗi bán lẻ có 1.363 cửa hàng chuyển từ sàng lọc không chính thức sang bài kiểm tra. Người được tuyển gắn bó lâu hơn 10% trở lên, và việc tuyển lao động thiểu số không giảm. Nghiên cứu không đo giá trị của bằng cấp, nhưng cho thấy thông tin tuyển dụng tốt hơn làm sàng lọc chính xác hơn.

Nhóm D cho thấy tín hiệu quan trọng nhất lúc mới vào nghề và giảm dần khi năng suất bộc lộ.

### 4.5. Nhóm E: so sánh khu vực và mức khớp nghề

Riley (1979) so sánh nghề "được sàng lọc" và "không được sàng lọc", và thấy khác biệt phù hợp với giả thuyết sàng lọc. Mối đe doạ ở đây là ai làm nghề nào không ngẫu nhiên.

Hướng thứ hai là khớp giáo dục – công việc. Hartog (2000) tổng quan tài liệu về học vấn vượt yêu cầu (overeducation) và thu nhập. Jones, Kaya và Nan (2025) dùng dữ liệu dọc của Nghiên cứu Bảng Gia đình Trung Quốc (China Family Panel Studies, CFPS) cho người tốt nghiệp đại học. Ngành học và kỹ năng nhận thức, phi nhận thức chỉ giải thích một phần nhỏ mức phạt lương của overeducation. Khi kiểm soát dị biệt cá nhân bất biến, mức phạt co lại, có trường hợp mất ý nghĩa thống kê. Mức phạt về độ hài lòng với công việc thì nhất quán qua nhiều cách đo overeducation.

Nhóm E gần với lý thuyết phân khúc hơn. Nó cho thấy cách việc làm được phân bổ, chứ không đo trực tiếp giá trị tín hiệu.

**Bảng 2.** Tổng hợp nghiên cứu theo nhóm thiết kế

| Nhóm | Nghiên cứu | Nước, dữ liệu | Kết quả chính | Mối đe doạ |
| --- | --- | --- | --- | --- |
| A | Angrist & Krueger (1991) | Mỹ, điều tra dân số | IV quý sinh gần OLS | công cụ yếu |
| A | Ashenfelter & Krueger (1994) | Mỹ, sinh đôi | 12–16% sau sửa sai số | học vấn trong cặp nội sinh |
| A | Ashenfelter & Rouse (1998) | Mỹ, ~700 sinh đôi | 9% | như trên |
| A | Li, Liu & Zhang (2012) | Trung Quốc, sinh đôi đô thị | 8,4% → 2,7% → 3,8% | như trên |
| A | Fang et al. (2012) | Trung Quốc, luật 1986 | ~20%/năm | bản working paper |
| B | Jaeger & Page (1996) | Mỹ, CPS 1991–92 | sheepskin lớn hơn khi có bằng thật | chọn lọc người hoàn thành |
| B | Clark & Martorell (2014) | Mỹ, RD ngưỡng thi | ít tín hiệu | chỉ bằng phổ thông |
| B | Tyler et al. (2000) | Mỹ, GED | 10–19% nam da trắng | không khái quát |
| B | Lang & Kropp (1986); Bedard (2001) | Mỹ | ủng hộ sàng lọc | dự đoán gián tiếp |
| C | Guan & Sun (2020) | Trung Quốc, CLDS 2012 | 4,0 vốn nhân lực + 5,5 tín hiệu | không CI; hai giả định |
| C | Arteaga (2018) | Colombia, Los Andes | giảm học → giảm lương | một trường |
| C | Barrera-Osorio & Bayona-Rodríguez (2019) | Colombia, RD tuyển sinh | trường danh tiếng là tín hiệu | một trường |
| D | Altonji & Pierret (2001) | Mỹ, NLSY79 | học vấn giảm, AFQT tăng theo kinh nghiệm | mô hình |
| D | Lange (2007) | Mỹ | tín hiệu < 25% lợi ích | cận trên, phụ thuộc lãi suất |
| E | Riley (1979) | nghề sàng lọc và không sàng lọc | phù hợp sàng lọc | chọn nghề không ngẫu nhiên |
| E | Jones et al. (2025) | Trung Quốc, CFPS | mức phạt co lại khi kiểm soát dị biệt cá nhân | tương quan |

## 5. Trường hợp Trung Quốc: lợi suất, tín hiệu và phân khúc

Trung Quốc đáng xem riêng vì thị trường lao động chuyển dần từ phân bổ theo kế hoạch sang thị trường, và vì hệ thống giáo dục có nhiều kỳ thi chọn lọc, đúng loại môi trường mà lý thuyết tín hiệu dự đoán tấm bằng quan trọng.

**Lợi suất nhân quả: hai con số cách xa nhau.** Li, Liu và Zhang (2012) dùng dữ liệu sinh đôi ở đô thị. Hồi quy OLS cho lợi suất 8,4% mỗi năm học. Ước lượng trong cặp sinh đôi chỉ còn 2,7%, và sau khi sửa sai số đo lường là 3,8%. Tác giả kết luận phần lớn lợi suất ước lượng thông thường là do năng lực bỏ sót hoặc hiệu ứng gia đình. Họ cũng cho rằng hệ thống thi cử chọn lọc giải thích vì sao lợi suất thật thấp: trung học phổ thông chủ yếu là cơ chế sàng lọc vào đại học, lợi suất trực tiếp thấp, còn trường nghề và đại học có lợi suất lớn, tương đương mức ở Mỹ. Fang và cộng sự (2012) dùng khác biệt thời điểm các tỉnh thực thi Luật Giáo dục Bắt buộc 1986 làm biến công cụ. Luật làm tăng số năm học trung bình khoảng 0,8 năm, và lợi suất một năm học trong giai đoạn 1997–2006 khoảng 20%. Kết quả này mới ở dạng working paper.

Hai con số 3,8% và 20% không nhất thiết mâu thuẫn. Chúng đo lợi suất cho hai nhóm khác nhau: người sinh đôi ở đô thị, và những người học thêm vì luật bắt buộc, phần lớn ở nơi trước đó học vấn thấp. Card (2001) đã nhận xét với dữ liệu các nước khác rằng ước lượng IV dựa trên cải cách phía cung thường phản ánh lợi suất biên của nhóm học vấn thấp, và lợi suất này có thể cao. Khi gặp một con số "lợi suất giáo dục ở Trung Quốc", bạn nên hỏi trước tiên: ước lượng đó thuộc về nhóm người nào?

**Tách cơ chế.** Guan và Sun (2020) là nghiên cứu hiếm hoi lượng hoá cả hai phần cho Trung Quốc. Như mục 4.3 đã phân tích, kết quả cùng chiều với vai trò sàng lọc của trung học phổ thông, nhưng phụ thuộc hai giả định mạnh và chưa có khoảng tin cậy.

**Phân khúc thể chế.** Ranh giới hộ khẩu ở mục 2.3 là ví dụ rõ nhất. Nếu một người tốt nghiệp đại học có hộ khẩu nông thôn và một người có hộ khẩu đô thị nhận lợi suất khác nhau cho cùng tấm bằng, phần chênh đó không phải vốn nhân lực, cũng không phải tín hiệu về năng lực, mà là rào cản thể chế. Khu vực nhà nước và tư nhân, hay các vùng có mức phát triển khác nhau, cũng có thể là những ranh giới như vậy; đây mới là giả thuyết, chưa có bằng chứng trực tiếp cho từng ranh giới. Mặt khác, mức phạt lương của người làm việc dưới trình độ cũng co lại khi tính đến dị biệt cá nhân bất biến (Jones et al., 2025; mục 4.5), nên không phải mọi chênh lệch đều đến từ cấu trúc thị trường.

## 6. Thảo luận: giới hạn của hàm Mincer và của "số năm đi học"

Hàm Mincer vẫn là công cụ mô tả hữu ích: dễ ước lượng, dễ so sánh giữa nước và thời kỳ, và là nền của tổng hợp 1.120 ước lượng ở mục 1. Nhưng Heckman, Lochner và Todd (2006) kiểm định chính các giả định của nó trên dữ liệu điều tra dân số Mỹ. Các giả định phù hợp với dữ liệu điều tra dân số 1940 và 1950, còn với dữ liệu các thập niên sau thì không. Khi tính đến học phí, thuế, tính phi tuyến theo số năm học và tương tác giữa học vấn và kinh nghiệm, ước lượng IRR thay đổi đáng kể. Khi bất định về lợi ích được giải quyết dần theo thời gian, người học có giá trị quyền chọn (học tiếp hay dừng sau khi biết thêm), và IRR không còn là thước đo tốt cho chính sách.

Lợi suất cũng không đồng nhất. Nó khác theo bậc học và giới (Psacharopoulos & Patrinos, 2018), theo phân khúc (Doeringer & Piore, 1971; Reich et al., 1973), và theo nhóm bị cải cách tác động (Card, 2001). Một con số trung bình che hết những khác biệt đó.

Thước đo "số năm đi học" còn coi mọi năm học như nhau và coi vốn nhân lực là một chiều. Heckman (2006) nhấn mạnh rằng hình thành kỹ năng là quá trình động, trong đó đầu vào sớm ảnh hưởng mạnh đến năng suất của đầu vào về sau, và dùng ý này để bàn về đầu tư cho trẻ em thiệt thòi. Heckman, Stixrud và Urzua (2006) cho thấy một vector nhỏ gồm kỹ năng nhận thức và phi nhận thức giải thích được nhiều kết quả. Kỹ năng phi nhận thức ảnh hưởng mạnh đến quyết định đi học, và vẫn ảnh hưởng đến lương khi đã cho trước học vấn. Weiss (1995) đi xa hơn: ước lượng lợi suất xã hội của giáo dục trung học phần lớn đang đo khác biệt về những đặc điểm như sự kiên trì, hình thành ở tiểu học hoặc ở nhà. Nếu vậy, "năm học" là đại diện cho một gói đặc điểm, và tranh luận vốn nhân lực hay tín hiệu một phần là tranh luận về việc gói đó được tạo ra ở đâu.

**Bảng 3.** Hàm ý chính sách theo cơ chế chiếm ưu thế

| Nếu cơ chế chính là | Lợi suất xã hội so với tư nhân | Chính sách hợp lý |
| --- | --- | --- |
| Vốn nhân lực | không thấp hơn | đầu tư chất lượng dạy học; mở rộng tiếp cận, nhất là cho nhóm có lợi suất biên cao |
| Tín hiệu | có thể thấp hơn | cải thiện thông tin tuyển dụng (bài kiểm tra kỹ năng, chứng nhận năng lực) để giảm chạy đua bằng cấp |
| Phân khúc | tuỳ rào cản | giảm rào cản giữa khu vực (đăng ký cư trú, tuyển dụng khu vực công) |

Bảng 3 không buộc bạn chọn một cột, vì bằng chứng ở mục 4 cho thấy cả ba cơ chế cùng tồn tại. Nếu tín hiệu quan trọng chủ yếu ở bằng đại học danh tiếng (Barrera-Osorio & Bayona-Rodríguez, 2019) còn kỹ năng quan trọng ở chương trình đào tạo chuyên ngành (Arteaga, 2018), chính sách hợp lý là vừa đầu tư vào chương trình vừa làm thông tin tuyển dụng minh bạch hơn.

Một câu hỏi còn bỏ ngỏ: công cụ đánh giá kỹ năng mới, kể cả công cụ dựa trên AI, có làm giảm giá trị tín hiệu của bằng cấp không? Logic của nhóm D gợi ý là có, vì khi nhà tuyển dụng có thông tin tốt hơn ngay từ đầu thì tấm bằng bớt cần thiết. Nhưng đây là giả thuyết, chưa phải phát hiện (xem thêm [AI trong giáo dục](/blog/artificial-intelligence-in-education/)).

## 7. Hộp: chất lượng trường được vốn hoá vào giá nhà

Phụ huynh không chỉ trả học phí; nhiều người trả cho trường tốt qua giá nhà. Tiebout (1956) mô hình hoá việc hộ gia đình chọn nơi ở giữa các địa phương có gói thuế và chi tiêu công khác nhau. Việc gói đó được phản ánh vào giá nhà là một hệ quả được kiểm định riêng, ví dụ bởi Oates (1969).

Black (1999) đưa ra thiết kế được dùng rộng rãi về sau: so sánh những căn nhà nằm hai bên ranh giới khu tuyển sinh trong cùng một quận. Các căn nhà này khác nhau chủ yếu ở trường tiểu học mà trẻ được học, nên khác biệt về khu phố, thuế và chi tiêu trường được loại bỏ. Phụ huynh sẵn lòng trả thêm 2,5% giá nhà cho điểm thi cao hơn 5%. Black và Machin (2011) tổng quan hướng nghiên cứu này.

Bắc Kinh có một quy tắc giúp thiết kế sạch hơn: chỉ chủ sở hữu nhà mới được đăng ký cho con vào trường theo tuyến, người thuê thì không. Zheng, Hu và Wang (2016) ghép dữ liệu bán và cho thuê của cùng khu nhà. Giá thuê phản ánh tiện ích khu phố nhưng không kèm quyền học, nên chênh lệch giữa hai loại giá giúp kiểm soát đặc điểm khu phố không quan sát được. Họ ước tính premium khoảng 2.266 tệ/m² cho nhà trong tuyến của trường tiểu học trọng điểm.

Giá nhà cho biết phụ huynh coi trường tốt đáng bao nhiêu, nhưng không cho biết họ trả cho kỹ năng con học được, cho tên trường như một tín hiệu, hay cho mạng lưới bạn bè. Ba lý do đó ứng với ba lý thuyết ở mục 2.

## 8. Kết luận

Cả ba lý thuyết đều dự đoán học vấn và lương tương quan dương, nên riêng tương quan đó không phân xử được gì. Biến công cụ và sinh đôi cho biết học thêm có làm tăng lương cá nhân không; muốn biết vì sao, cần các thiết kế ở nhóm B, C, D. Các thiết kế đó chưa cho một tỉ trọng chung: tín hiệu nhỏ ở bằng phổ thông Mỹ, kỹ năng thể hiện rõ ở chương trình Los Andes, còn tín hiệu có vẻ lớn hơn ở trường danh tiếng và hệ thống thi cử, với độ chắc chắn thấp hơn.

Ba cảnh báo khi đọc một kết quả về lợi suất giáo dục:

1. Lợi suất cao không chứng minh giáo dục làm tăng năng suất; trong mô hình tín hiệu, lợi suất tư nhân cũng cao.
2. Hiệu ứng tấm bằng không chứng minh tín hiệu; người hoàn thành có thể khác người bỏ dở ở những đặc điểm không quan sát được.
3. Một hiệu số giữa các ước lượng điểm, không có khoảng tin cậy, không chứng minh thành phần nào chiếm ưu thế.

Nếu bạn đang cân nhắc học thêm, phép tính NPV ở mục 1 vẫn là công cụ đúng và không cần biết cơ chế. Nếu bạn làm chính sách, cơ chế quyết định nên mở rộng bằng cấp hay cải thiện thông tin tuyển dụng. Bài này chưa tổng hợp bằng chứng cho Việt Nam; ba câu hỏi đáng bắt đầu là: có cải cách nào thay đổi thời lượng hay nội dung học mà giữ nguyên tấm bằng không; có ngưỡng điểm thi nào tạo ra so sánh "vừa đỗ – vừa trượt" không; và dữ liệu khảo sát lao động có theo dõi được lương theo kinh nghiệm để kiểm định employer learning không.

## Câu hỏi thường gặp

**Học thêm có tăng lương không?** Có, theo phần lớn bằng chứng nhân quả từ biến công cụ và sinh đôi (Ashenfelter & Krueger, 1994; Card, 2001). Độ lớn thì dao động mạnh, từ 2,7–3,8% ở sinh đôi đô thị Trung Quốc (Li et al., 2012) tới 12–16% ở sinh đôi Mỹ, và ước lượng sinh đôi có giới hạn riêng (Bound & Solon, 1999). Con số trung bình thế giới khoảng 9% mỗi năm là tương quan có điều kiện, chưa phải tác động nhân quả (Psacharopoulos & Patrinos, 2018).

**Sheepskin effect là gì?** Là phần lương nhảy bậc ở năm hoàn thành một bằng, lớn hơn mức tăng của các năm học khác. Nó phù hợp với lý thuyết tín hiệu nhưng cũng có cách giải thích khác (Hungerford & Solon, 1987).

**Hệ số của hàm Mincer có phải là lợi suất đầu tư giáo dục không?** Chỉ dưới các giả định mạnh về dạng hàm, học phí, thuế và việc học không tương tác với kinh nghiệm. Ngoài ra, hồi quy OLS còn chịu chệch do năng lực bỏ sót và sai số đo lường (Heckman et al., 2006).

## Tài liệu tham khảo

Altonji, J. G., & Pierret, C. R. (2001). Employer learning and statistical discrimination. *The Quarterly Journal of Economics, 116*(1), 313–350. https://doi.org/10.1162/003355301556329

Angrist, J. D., & Krueger, A. B. (1991). Does compulsory school attendance affect schooling and earnings? *The Quarterly Journal of Economics, 106*(4), 979–1014. https://doi.org/10.2307/2937954

Arrow, K. J. (1973). Higher education as a filter. *Journal of Public Economics, 2*(3), 193–216. https://doi.org/10.1016/0047-2727(73)90013-3

Arteaga, C. (2018). The effect of human capital on earnings: Evidence from a reform at Colombia's top university. *Journal of Public Economics, 157*, 212–225. https://doi.org/10.1016/j.jpubeco.2017.10.007

Ashenfelter, O., & Krueger, A. B. (1994). Estimates of the economic returns to schooling from a new sample of twins. *The American Economic Review, 84*(5), 1157–1173. https://ideas.repec.org/a/aea/aecrev/v84y1994i5p1157-73.html

Ashenfelter, O., & Rouse, C. (1998). Income, schooling, and ability: Evidence from a new sample of identical twins. *The Quarterly Journal of Economics, 113*(1), 253–284. https://doi.org/10.1162/003355398555577

Autor, D. H., & Scarborough, D. (2008). Does job testing harm minority workers? Evidence from retail establishments. *The Quarterly Journal of Economics, 123*(1), 219–277. https://doi.org/10.1162/qjec.2008.123.1.219

Barrera-Osorio, F., & Bayona-Rodríguez, H. (2019). Signaling or better human capital: Evidence from Colombia. *Economics of Education Review, 70*, 20–34. https://doi.org/10.1016/j.econedurev.2019.02.006

Becker, G. S. (1962). Investment in human capital: A theoretical analysis. *Journal of Political Economy, 70*(5, Part 2), 9–49. https://doi.org/10.1086/258724

Bedard, K. (2001). Human capital versus signaling models: University access and high school dropouts. *Journal of Political Economy, 109*(4), 749–775. https://doi.org/10.1086/322089

Black, S. E. (1999). Do better schools matter? Parental valuation of elementary education. *The Quarterly Journal of Economics, 114*(2), 577–599. https://doi.org/10.1162/003355399556070

Black, S. E., & Machin, S. (2011). Housing valuations of school performance. In *Handbook of the economics of education* (Vol. 3, pp. 485–519). Elsevier. https://doi.org/10.1016/B978-0-444-53429-3.00010-7

Bound, J., Jaeger, D. A., & Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. *Journal of the American Statistical Association, 90*(430), 443–450. https://doi.org/10.1080/01621459.1995.10476536

Bound, J., & Solon, G. (1999). Double trouble: On the value of twins-based estimation of the return to schooling. *Economics of Education Review, 18*(2), 169–182. https://doi.org/10.1016/S0272-7757(98)00048-X

Card, D. (2001). Estimating the return to schooling: Progress on some persistent econometric problems. *Econometrica, 69*(5), 1127–1160. https://doi.org/10.1111/1468-0262.00237

Clark, D., & Martorell, P. (2014). The signaling value of a high school diploma. *Journal of Political Economy, 122*(2), 282–318. https://doi.org/10.1086/675238

Doeringer, P. B., & Piore, M. J. (1971). *Internal labor markets and manpower analysis*. Heath.

Fang, H., Eggleston, K., Rizzo, J., Rozelle, S., & Zeckhauser, R. (2012). *The returns to education in China: Evidence from the 1986 compulsory education law* (NBER Working Paper No. 18189). National Bureau of Economic Research. https://doi.org/10.3386/w18189

Farber, H. S., & Gibbons, R. (1996). Learning and wage dynamics. *The Quarterly Journal of Economics, 111*(4), 1007–1047. https://doi.org/10.2307/2946706

Guan, Z., & Sun, Z. (2020). Jiaoyu shouyi zhong de renli ziben yu xinhao xiaoying guji: Jiyu xuezhi gaige de zhengju [Estimation of human capital and signaling effect in the return to education: Evidence from school system reform]. *Laodong Jingji Yanjiu [Studies in Labor Economics], 8*(4), 3–20. https://sle.ajcass.com/Admin/UploadFile/Issue/z3djvvvq.pdf

Hartog, J. (2000). Over-education and earnings: Where are we, where should we go? *Economics of Education Review, 19*(2), 131–147. https://doi.org/10.1016/S0272-7757(99)00050-3

Heckman, J. J. (2006). Skill formation and the economics of investing in disadvantaged children. *Science, 312*(5782), 1900–1902. https://doi.org/10.1126/science.1128898

Heckman, J. J., Lochner, L. J., & Todd, P. E. (2006). Earnings functions, rates of return and treatment effects: The Mincer equation and beyond. In *Handbook of the economics of education* (Vol. 1, pp. 307–458). Elsevier. https://doi.org/10.1016/S1574-0692(06)01007-5

Heckman, J. J., Stixrud, J., & Urzua, S. (2006). The effects of cognitive and noncognitive abilities on labor market outcomes and social behavior. *Journal of Labor Economics, 24*(3), 411–482. https://doi.org/10.1086/504455

Hungerford, T., & Solon, G. (1987). Sheepskin effects in the returns to education. *The Review of Economics and Statistics, 69*(1), 175–177. https://doi.org/10.2307/1937919

Jaeger, D. A., & Page, M. E. (1996). Degrees matter: New evidence on sheepskin effects in the returns to education. *The Review of Economics and Statistics, 78*(4), 733–740. https://doi.org/10.2307/2109960

Jones, M., Kaya, E., & Nan, J. (2025). Overeducation, earnings and job satisfaction among graduates in China. *China Economic Review, 93*, Article 102448. https://doi.org/10.1016/j.chieco.2025.102448

Lang, K., & Kropp, D. (1986). Human capital versus sorting: The effects of compulsory attendance laws. *The Quarterly Journal of Economics, 101*(3), 609–624. https://doi.org/10.2307/1885699

Lange, F. (2007). The speed of employer learning. *Journal of Labor Economics, 25*(1), 1–35. https://doi.org/10.1086/508730

Layard, R., & Psacharopoulos, G. (1974). The screening hypothesis and the returns to education. *Journal of Political Economy, 82*(5), 985–998. https://doi.org/10.1086/260251

Li, H., Liu, P. W., & Zhang, J. (2012). Estimating returns to education using twins in urban China. *Journal of Development Economics, 97*(2), 494–504. https://doi.org/10.1016/j.jdeveco.2011.05.009

Meng, X., & Zhang, J. (2001). The two-tier labor market in urban China: Occupational segregation and wage differentials between urban residents and rural migrants in Shanghai. *Journal of Comparative Economics, 29*(3), 485–504. https://doi.org/10.1006/jcec.2001.1730

Mincer, J. (1958). Investment in human capital and personal income distribution. *Journal of Political Economy, 66*(4), 281–302. https://doi.org/10.1086/258055

Mincer, J. (1974). *Schooling, experience, and earnings*. National Bureau of Economic Research; Columbia University Press.

NobelPrize.org. (n.d.). *All prizes in economic sciences*. Nobel Prize Outreach. Retrieved December 26, 2026, from https://www.nobelprize.org/prizes/lists/all-prizes-in-economic-sciences/

Oates, W. E. (1969). The effects of property taxes and local public spending on property values: An empirical study of tax capitalization and the Tiebout hypothesis. *Journal of Political Economy, 77*(6), 957–971. https://doi.org/10.1086/259584

Psacharopoulos, G., & Patrinos, H. A. (2018). Returns to investment in education: A decennial review of the global literature. *Education Economics, 26*(5), 445–458. https://doi.org/10.1080/09645292.2018.1484426

Reich, M., Gordon, D. M., & Edwards, R. C. (1973). A theory of labor market segmentation. *The American Economic Review, 63*(2), 359–365. https://ideas.repec.org/a/aea/aecrev/v63y1973i2p359-65.html

Riley, J. G. (1979). Testing the educational screening hypothesis. *Journal of Political Economy, 87*(5, Part 2), S227–S252. https://doi.org/10.1086/260830

Royal Swedish Academy of Sciences. (2001). *The 2001 Prize in Economic Sciences: Popular information*. NobelPrize.org. https://www.nobelprize.org/prizes/economic-sciences/2001/popular-information/

Schultz, T. W. (1961). Investment in human capital. *The American Economic Review, 51*(1), 1–17. https://www.jstor.org/stable/1818907

Spence, M. (1973). Job market signaling. *The Quarterly Journal of Economics, 87*(3), 355–374. https://doi.org/10.2307/1882010

Stiglitz, J. E. (1975). The theory of "screening," education, and the distribution of income. *The American Economic Review, 65*(3), 283–300. https://ideas.repec.org/a/aea/aecrev/v65y1975i3p283-300.html

Tiebout, C. M. (1956). A pure theory of local expenditures. *Journal of Political Economy, 64*(5), 416–424. https://doi.org/10.1086/257839

Tyler, J. H., Murnane, R. J., & Willett, J. B. (2000). Estimating the labor market signaling value of the GED. *The Quarterly Journal of Economics, 115*(2), 431–468. https://doi.org/10.1162/003355300554818

Wang, R. (2009). Guojia yu gonggong jiaoyu: Xin renli ziben lilun de fenxi kuangjia [State and public education: A new human capital theory framework]. *Beijing Daxue Jiaoyu Pinglun [Peking University Education Review], 7*(3), 84–98.

Weiss, A. (1995). Human capital vs. signalling explanations of wages. *Journal of Economic Perspectives, 9*(4), 133–154. https://doi.org/10.1257/jep.9.4.133

Zheng, S., Hu, W., & Wang, R. (2016). How much is a good school worth in Beijing? Identifying price premium with paired resale and rental data. *The Journal of Real Estate Finance and Economics, 53*(2), 184–199. https://doi.org/10.1007/s11146-015-9513-4
