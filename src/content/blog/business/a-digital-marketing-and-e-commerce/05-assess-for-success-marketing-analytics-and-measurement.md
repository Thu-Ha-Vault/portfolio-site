---
title: 'Đo lường marketing: A/B test, attribution, MMM và cái bẫy ROAS'
type: article
tags:
  - article
  - business
  - marketing-analytics
  - ab-testing
  - attribution
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 05 - Assess for Success -
  Marketing Analytics and Measurement.md
url: /blog/assess-for-success-marketing-analytics-and-measurement/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 5
translationUrl: /en/blog/assess-for-success-marketing-analytics-and-measurement/
translationTitle: 'Marketing Measurement: A/B Tests, Attribution, MMM, and the ROAS Trap'
description: >-
  Phân biệt doanh số được quy công với doanh số tăng thêm: cỡ mẫu A/B test theo
  power, peeking, attribution model, MMM và ROAS hoà vốn, kèm code chạy được.
isIndex: false
---
Đo lường marketing gồm ba việc khác nhau: báo cáo chuyện đã xảy ra, quy công (attribution) cho từng kênh, và ước lượng phần doanh số mà marketing thật sự gây ra. Chỉ có thí nghiệm có nhóm đối chứng như A/B test, holdout hay geo experiment trả lời trực tiếp câu cuối; attribution và ROAS trong Google Ads, GA4 trả lời câu thứ hai. Với conversion rate 3%, muốn phát hiện mức tăng tương đối 10% bạn cần khoảng 53.211 người mỗi nhóm; xem kết quả 20 lần rồi dừng khi thấy "có ý nghĩa" đẩy tỉ lệ dương tính giả từ 5% lên khoảng 25%. ROAS hoà vốn thì bằng 1 chia biên lợi nhuận gộp. Bài này dành cho marketer, chủ shop online và người học phân tích dữ liệu, kèm code Python và SQL chạy được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Attribution trả lời "kênh nào được ghi công", không trả lời "kênh nào gây ra doanh số".
- A/B test chỉ đáng tin khi định trước chỉ số chính, tính cỡ mẫu theo power, kiểm tra sample ratio mismatch và không dừng sớm.
- Các nghiên cứu so sánh với thí nghiệm lớn cho thấy phương pháp quan sát thường ước lượng sai tác động quảng cáo, nhiều khi theo hướng thổi phồng.
- ROAS là tỉ số doanh thu, không phải lợi nhuận: biên gộp 30% thì ROAS phải trên 3,33 mới có lãi.
- Bốn mô hình attribution theo quy tắc đã bị Google gỡ năm 2023; Google Optimize ngừng từ 30/9/2023.

</div>

## 1. Ba câu hỏi đo lường: báo cáo, quy công và nhân quả

Ba kênh có ROAS lần lượt 3, 4 và 2 không thể cho ROAS gộp bằng 5. ROAS gộp là tổng doanh thu chia tổng chi phí, nên nó luôn nằm giữa giá trị nhỏ nhất và lớn nhất của các kênh, tức giữa 2 và 4 (mục 6.2). Phép tính nhỏ này dẫn tới chuyện lớn hơn. Trong báo cáo marketing, nhiều con số trông giống nhau nhưng trả lời những câu hỏi khác nhau.

Câu hỏi thứ nhất là **báo cáo** (reporting): chuyện gì đã xảy ra? Số lượt hiển thị (impressions), tỉ lệ nhấp (click-through rate, CTR), số chuyển đổi (conversions), doanh thu trong GA4 hay Google Ads thuộc nhóm này. Chúng mô tả chứ không giải thích.

Câu hỏi thứ hai là **quy công** (attribution): khi một khách hàng chạm vào display, email và search trước khi mua, mỗi kênh được ghi bao nhiêu phần đơn hàng? Attribution model là quy tắc hoặc mô hình thống kê chia phần ghi công đó. ROAS mà nền tảng quảng cáo báo cáo là ROAS **được quy công**: doanh thu mà mô hình attribution gán cho chiến dịch, chia chi phí chiến dịch.

Câu hỏi thứ ba là **nhân quả** (causation): nếu không chạy chiến dịch, doanh số sẽ là bao nhiêu? Phần chênh lệch là doanh số **tăng thêm** (incremental). Về nguyên tắc, chỉ thí nghiệm có nhóm đối chứng được chia ngẫu nhiên, hoặc các thiết kế bán thực nghiệm (quasi-experiment) có giả định rõ ràng, mới trả lời được câu này. Kohavi et al. (2009) gọi thí nghiệm có kiểm soát là thiết kế khoa học tốt nhất để xác lập quan hệ nhân quả giữa một thay đổi và hành vi người dùng. Khung lý thuyết đầy đủ nằm ở [bài về suy luận nhân quả](/blog/causal-inference/).

Từ ba câu hỏi này có thể xếp các phương pháp đo thành một thang bằng chứng:

```mermaid
flowchart TB
  A["Thí nghiệm ngẫu nhiên<br/>A/B test, holdout, geo experiment"] --> B["Bán thực nghiệm và MMM<br/>hiệu chỉnh bằng thí nghiệm"]
  B --> C["Attribution trên dữ liệu quan sát<br/>rule-based, data-driven"]
  C --> D["Báo cáo mô tả<br/>impressions, CTR, conversions"]
```

Càng lên cao, bằng chứng nhân quả càng mạnh và càng tốn kém. Càng xuống thấp, số liệu càng sẵn và càng chi tiết, nhưng cũng càng dễ nhầm tương quan thành nhân quả. Hanssens và Pauwels (2016) ghi nhận một khó khăn khác: chỉ số thái độ, hành vi và tài chính của marketing không tương quan cao với nhau, và các mô hình phản hồi với thí nghiệm hiếm khi được kết hợp. Phần còn lại của bài đi lần lượt từ đỉnh thang xuống, rồi quay lại các chỉ số tài chính.

## 2. A/B test đúng chuẩn thống kê

A/B test chia ngẫu nhiên người dùng thành nhóm đối chứng (control) và nhóm thử (treatment), rồi so một chỉ số giữa hai nhóm. Vì việc chia nhóm là ngẫu nhiên, khác biệt có hệ thống giữa hai nhóm chỉ có thể đến từ thay đổi đang thử, cộng với nhiễu ngẫu nhiên mà thống kê đo được. Nguyên lý thì đơn giản. Cái khó nằm ở những chi tiết nhỏ có thể làm hỏng kết quả.

### 2.1. Hypothesis và chỉ số đánh giá chính (OEC)

Một hypothesis tốt nêu bốn thứ: insight dẫn tới ý tưởng, thay đổi cụ thể, chỉ số sẽ đo và hướng tác động dự kiến. Ví dụ: "Khách đọc email trên điện thoại ít khi cuộn xuống cuối; đưa link sản phẩm lên đầu email sẽ làm tăng click-to-open rate."

Bước hay bị bỏ qua là chọn trước **một** chỉ số chính, thường gọi là Overall Evaluation Criterion (OEC). Một thí nghiệm theo dõi hai mươi chỉ số thì gần như chắc chắn có vài chỉ số "có ý nghĩa" do ngẫu nhiên; nếu chọn chỉ số sau khi xem kết quả, bạn đang tìm câu chuyện cho số liệu. Kohavi et al. (2012) xếp OEC vào nhóm vấn đề đầu tiên khi giải thích những kết quả thí nghiệm khó hiểu ở các công ty lớn. Bên cạnh OEC nên có vài chỉ số bảo vệ (guardrail metrics) như tỉ lệ huỷ đăng ký email hay thời gian tải trang, để chắc rằng thay đổi không làm hỏng thứ khác.

### 2.2. Ngẫu nhiên hoá, sample ratio mismatch và A/A test

Đơn vị ngẫu nhiên hoá có thể là người dùng, cookie, phiên hay lượt tìm kiếm. Chia theo người dùng hoặc cookie giữ cho một người luôn thấy cùng phiên bản; chia theo lượt tìm kiếm tích luỹ mẫu nhanh hơn nhưng một người có thể thấy cả hai phiên bản.

Sau khi chia, hãy kiểm tra **sample ratio mismatch (SRM)**: tỉ lệ người thực tế giữa hai nhóm có khớp tỉ lệ dự kiến không. Thiết kế 50/50 mà ra 10.000 so với 9.700 nghe có vẻ chấp nhận được. Thế nhưng kiểm định chi-square goodness-of-fit cho p ≈ 0,033. Với hàng chục nghìn người, lệch 3% như vậy khó xảy ra do ngẫu nhiên. Fabijan et al. (2019) ví SRM như cơn sốt: nó là triệu chứng của nhiều loại lỗi dữ liệu khác nhau (bot bị lọc không đều, redirect làm mất người dùng, lỗi ghi log), và bỏ qua SRM khi chưa biết nguyên nhân có thể dẫn tới quyết định sai.

```python
import math

def srm_p_value(n_a, n_b, ti_le_a=0.5):
    """Chi-square goodness-of-fit, 1 bậc tự do: số người thực tế có khớp tỉ lệ chia dự kiến không?"""
    tong = n_a + n_b
    e_a, e_b = tong * ti_le_a, tong * (1 - ti_le_a)
    chi2 = (n_a - e_a) ** 2 / e_a + (n_b - e_b) ** 2 / e_b
    return chi2, math.erfc(math.sqrt(chi2 / 2))   # p-value của chi-square 1 bậc tự do

chi2, p = srm_p_value(10_000, 9_700)
print(f"chi2 = {chi2:.2f}, p = {p:.4f}")   # p < 0,05: dừng lại, tìm lỗi chia nhóm trước khi đọc kết quả
```

Một công cụ kiểm tra khác là **A/A test**: chia hai nhóm nhưng cho cả hai thấy cùng một phiên bản. Hệ thống tốt sẽ cho khác biệt "có ý nghĩa" ở khoảng 5% số A/A test khi dùng ngưỡng 0,05; nhiều hơn hẳn nghĩa là cách chia nhóm, cách ghi dữ liệu hoặc cách tính phương sai có vấn đề (Kohavi et al., 2009).

### 2.3. Cỡ mẫu theo statistical power và MDE

Câu hỏi "A/B test cần bao nhiêu người" cần bốn đầu vào: conversion rate hiện tại (baseline), mức thay đổi nhỏ nhất bạn muốn phát hiện (minimum detectable effect, MDE), mức ý nghĩa α (thường 0,05) và **statistical power**, xác suất thí nghiệm phát hiện được tác động khi tác động đó thật sự tồn tại (thường 80%). Thiếu power, thí nghiệm có thể "không thấy khác biệt" chỉ vì nó quá nhỏ.

Với z-test so sánh hai tỉ lệ $p_1$ và $p_2$, hai phía, cỡ mẫu mỗi nhóm xấp xỉ:

$$n = \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}, \quad \bar p = \frac{p_1+p_2}{2}$$

```python
from statistics import NormalDist
import math

def n_moi_nhom(p1, p2, alpha=0.05, power=0.80):
    """Cỡ mẫu mỗi nhóm cho z-test hai tỉ lệ, hai phía."""
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_tb = (p1 + p2) / 2
    tu = z_a * math.sqrt(2 * p_tb * (1 - p_tb)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(tu ** 2 / (p2 - p1) ** 2)

for mde in (0.05, 0.10, 0.20):
    print(f"MDE {mde:.0%}: {n_moi_nhom(0.03, 0.03 * (1 + mde)):,} người mỗi nhóm")

# So sánh: cỡ mẫu khảo sát để ước lượng MỘT tỉ lệ với sai số ±5%
z = NormalDist().inv_cdf(0.975)
print("Khảo sát 95%/±5%:", math.ceil(z ** 2 * 0.25 / 0.05 ** 2))
```

Với baseline 3%, α = 0,05 hai phía và power 80%, kết quả là 207.938 người mỗi nhóm để phát hiện mức tăng tương đối 5% (3,0% lên 3,15%), 53.211 người cho 10% (lên 3,3%) và 13.914 người cho 20% (lên 3,6%). Mức tăng muốn phát hiện giảm một nửa thì cỡ mẫu tăng khoảng bốn lần. Hình 1 vẽ power theo cỡ mẫu cho ba mức MDE.

![Statistical power theo số người mỗi nhóm, baseline 3%, α = 0,05 hai phía](/vault-assets/bv-05-assess-for-success-marketing-analytic-1-6cbece1a.webp)
*Hình 1. Statistical power theo số người mỗi nhóm, baseline 3%, α = 0,05 hai phía. Đường đứt nét là mức power 80%. Tính bằng công thức xấp xỉ chuẩn.*

Nhiều máy tính cỡ mẫu trên mạng giải một bài toán khác: ước lượng **một** tỉ lệ trong khảo sát với sai số cho trước, theo $n = z^2 p(1-p)/E^2$. Với độ tin cậy 95%, sai số ±5% và p = 0,5, công thức này cho 385 người; với 99% là 664 người. Con số đó đúng cho khảo sát, nhưng dùng cho A/B test conversion rate 3% thì thiếu mẫu hơn một trăm lần. Quy tắc "mẫu từ 30 trở lên là đủ" cũng không áp dụng: với tỉ lệ thấp như 3%, ba mươi người thường không có lấy một conversion (xem thêm [bài về làm sạch dữ liệu và quy tắc n ≥ 30](/blog/process-data-from-dirty-to-clean/)).

Lưu lượng nhỏ thì có hai lối ra. Một là chấp nhận chỉ phát hiện thay đổi lớn. Hai là giảm phương sai: CUPED dùng dữ liệu của chính người dùng trước thí nghiệm làm biến kiểm soát, nhờ đó cùng số người mà thí nghiệm nhạy hơn (Deng et al., 2013).

### 2.4. Đọc kết quả: khoảng tin cậy, p-value và ý nghĩa thống kê

Giả sử nhóm đối chứng có 600 conversion trên 20.000 người (3,00%) và nhóm thử có 690 trên 20.000 (3,45%). Chênh lệch là 0,45 điểm phần trăm, tức tăng tương đối 15%. Khoảng tin cậy 95% của chênh lệch là khoảng 0,10 đến 0,80 điểm phần trăm, z ≈ 2,55, p ≈ 0,011.

Độ tin cậy 95% (confidence level) **không** có nghĩa "chạy 100 lần thì 95 lần cho cùng kết quả", cũng không có nghĩa "95% khả năng giá trị thật nằm trong khoảng này". Diễn giải đúng nói về quy trình: nếu lặp lại việc lấy mẫu và tính khoảng nhiều lần, khoảng 95% số khoảng tạo ra sẽ chứa giá trị thật.

p-value cũng hay bị hiểu sai. Tuyên bố của Hiệp hội Thống kê Hoa Kỳ (ASA) nêu rằng p-value không đo xác suất giả thuyết đang xét là đúng, và p-value hay ý nghĩa thống kê cũng không đo độ lớn hay tầm quan trọng của một kết quả (Wasserstein & Lazar, 2016). Một mức tăng 0,05 điểm phần trăm có thể "có ý nghĩa thống kê" với vài triệu người nhưng không đáng bỏ công triển khai; ngược lại, một mức tăng lớn có thể không đạt ngưỡng vì thí nghiệm quá nhỏ. Vì vậy hãy đọc khoảng tin cậy trước p-value, vì khoảng tin cậy cho biết cả hướng lẫn độ lớn hợp lý của tác động.

Trong Google Ads experiments, khoảng tin cậy mặc định là **80%** và người dùng có thể chọn mức khác như 95%; kết quả có ý nghĩa thống kê được đánh dấu bằng dấu sao xanh (Google Ads Help, n.d.). Ở mức 80%, khoảng tin cậy của ví dụ trên hẹp lại còn 0,22 đến 0,68 điểm phần trăm, và cứ mười thí nghiệm không có tác động thì khoảng hai thí nghiệm vẫn hiện "khác biệt". Muốn ra quyết định ở chuẩn 95% thì cần chỉnh mức này trước khi đọc kết quả.

### 2.5. Thời gian chạy, chu kỳ tuần và hiệu ứng mới lạ

Thời gian chạy nên tính từ cỡ mẫu cần thiết chia cho lưu lượng mỗi ngày, rồi làm tròn lên số tuần trọn vẹn. Hành vi mua sắm khác nhau giữa ngày thường và cuối tuần; dừng thí nghiệm vào thứ Tư sau mười ngày là cho thứ Hai, thứ Ba gấp đôi trọng số. Không có con số "tối thiểu bốn tuần" cố định đúng cho mọi trường hợp.

Hai hiệu ứng làm lệch kết quả theo thời gian là hiệu ứng mới lạ (novelty effect, người dùng nhấp vào thứ mới chỉ vì nó mới) và hiệu ứng quen thuộc (primacy effect, người dùng cũ cần thời gian làm quen với giao diện mới). Khuyến mãi, ngày lễ hay sự cố kỹ thuật trùng thời gian thí nghiệm cũng làm kết quả khó khái quát.

### 2.6. Peeking: nhìn trộm rồi dừng sớm

Phần mềm A/B test cập nhật kết quả liên tục, nên người dùng có xu hướng xem mỗi ngày và dừng khi thấy dấu "có ý nghĩa". Johari et al. (2017) chỉ ra rằng p-value và khoảng tin cậy truyền thống trở nên không đáng tin khi bị theo dõi liên tục như vậy.

Mô phỏng sau cho thấy vấn đề lớn tới đâu. Chạy 10.000 A/A test, mỗi nhóm 20.000 người, conversion rate thật của cả hai nhóm đều là 3%, nghĩa là không có tác động nào. Chia thí nghiệm thành 20 đợt bằng nhau; ở mỗi lần nhìn, nếu |z| > 1,96 thì dừng và tuyên bố thắng.

```python
import numpy as np

rng = np.random.default_rng(2026)
R, N, B, p = 10_000, 20_000, 20, 0.03      # số lần mô phỏng, người mỗi nhóm, số đợt, conversion rate
a = rng.binomial(N // B, p, size=(R, B)).cumsum(axis=1)   # A/A: hai nhóm giống hệt nhau
b = rng.binomial(N // B, p, size=(R, B)).cumsum(axis=1)
n = np.arange(1, B + 1) * (N // B)
p_chung = (a + b) / (2 * n)
z = (b / n - a / n) / np.sqrt(p_chung * (1 - p_chung) * 2 / n)

for k in (1, 5, 10, 20):                    # số lần nhìn, cách đều nhau
    lan_nhin = [B * j // k - 1 for j in range(1, k + 1)]
    fp = (np.abs(z[:, lan_nhin]) > 1.96).any(axis=1).mean()
    print(f"{k:>2} lần nhìn: {fp:.1%} dương tính giả")
```

Nhìn một lần ở cuối cho 5,3% dương tính giả, gần mức danh nghĩa 5%. Nhìn 5 lần cho 14,8%, 10 lần cho 19,9%, 20 lần cho 25,2%: cứ bốn thí nghiệm vô tác dụng thì một thí nghiệm được tuyên bố thắng.

![Tỉ lệ dương tính giả trong 10.000 A/A test mô phỏng (conversion rate 3%, 20.000 người mỗi nhóm) khi dừng ngay lần đầu z > 1,96, theo số lần xem kết quả](/vault-assets/bv-05-assess-for-success-marketing-analytic-2-af5a4038.webp)
*Hình 2. Tỉ lệ dương tính giả trong 10.000 A/A test mô phỏng (conversion rate 3%, 20.000 người mỗi nhóm) khi dừng ngay lần đầu |z| > 1,96, theo số lần xem kết quả.*

Có hai cách xử lý. Cách đơn giản nhất là cố định cỡ mẫu trước và chỉ đọc kết quả một lần khi đủ mẫu. Cách thứ hai là dùng kiểm định tuần tự (sequential test). Johari et al. (2022) đề xuất p-value và khoảng tin cậy "luôn hợp lệ" (always-valid), cho phép theo dõi liên tục mà vẫn kiểm soát dương tính giả, và phương pháp này đã được triển khai trên nền tảng Optimizely.

### 2.7. Checklist A/B test

**Bảng 1.** Checklist A/B test

| Bước | Việc cần làm | Vì sao |
| --- | --- | --- |
| 1 | Viết hypothesis: insight, thay đổi, chỉ số, hướng | Tránh thử ngẫu hứng |
| 2 | Chọn một OEC và vài guardrail metrics | Tránh chọn chỉ số sau khi xem kết quả |
| 3 | Chọn đơn vị ngẫu nhiên hoá | Một người thấy một phiên bản |
| 4 | Tính cỡ mẫu theo baseline, MDE, α, power | Tránh thí nghiệm quá nhỏ |
| 5 | Đổi cỡ mẫu thành số tuần trọn vẹn | Tránh lệch theo ngày trong tuần |
| 6 | Chạy A/A test khi dùng hệ thống mới | Kiểm tra hệ thống |
| 7 | Kiểm tra SRM khi bắt đầu và khi kết thúc | Phát hiện lỗi dữ liệu |
| 8 | Không dừng sớm, hoặc dùng sequential test | Giữ dương tính giả ở mức đã chọn |
| 9 | Đọc khoảng tin cậy, rồi mới đến p-value | Biết độ lớn tác động |
| 10 | Ghi lại kết quả, kể cả thí nghiệm "thua" | Học từ thí nghiệm |

## 3. Attribution: ai được ghi công

### 3.1. Năm mô hình theo quy tắc trên cùng một hành trình

Xét một hành trình tự đặt: khách hàng nhấp quảng cáo display 10 ngày trước khi mua, nhấp email 3 ngày trước khi mua, rồi nhấp quảng cáo search và mua đơn hàng $100 ngay trong ngày.

**Bảng 2.** Phần ghi công của năm mô hình rule-based cho cùng hành trình Display → Email → Search, đơn $100

| Mô hình | Quy tắc | Display | Email | Search |
| --- | --- | --- | --- | --- |
| Last click | Toàn bộ cho điểm chạm cuối | $0 | $0 | $100 |
| First click | Toàn bộ cho điểm chạm đầu | $100 | $0 | $0 |
| Linear | Chia đều | $33,3 | $33,3 | $33,3 |
| Position-based | 40% đầu, 40% cuối, 20% chia cho phần giữa | $40 | $20 | $40 |
| Time decay (half-life 7 ngày) | Trọng số $2^{-t/7}$, t = số ngày trước khi mua | $17,6 | $35,1 | $47,3 |

Với time decay, trọng số của display là $2^{-10/7} ≈ 0,371$, email $2^{-3/7} ≈ 0,743$, search $2^0 = 1$; chuẩn hoá về tổng 100% cho 17,6%, 35,1% và 47,3%. Half-life 7 ngày nghĩa là một lượt nhấp 8 ngày trước khi mua nhận một nửa trọng số của lượt nhấp 1 ngày trước.

Cùng một đơn hàng, display nhận từ $0 đến $100 tuỳ mô hình. Không mô hình nào trong số này được rút ra từ dữ liệu. Chúng là quy ước, và chọn quy ước nào thì gần như đã quyết định trước kênh nào trông hiệu quả.

### 3.2. Data-driven attribution

Data-driven attribution (DDA) học cách chia phần ghi công từ dữ liệu của nhiều hành trình, gồm cả hành trình có và không dẫn tới chuyển đổi. Shao và Li (2011) đề xuất một mô hình xác suất đơn giản để định lượng đóng góp của từng kênh, cùng mô hình bagged logistic regression cho ước lượng đóng góp ổn định hơn. Dalessandro et al. (2012) lập luận rằng attribution nên dựa trên lập luận nhân quả: đóng góp của một kênh là chênh lệch xác suất chuyển đổi khi có và khi không có kênh đó; khi các giả định nhân quả không thoả, kết quả nên được hiểu như mức độ quan trọng của biến, không phải tác động. Li và Kannan (2014) mô hình hoá hiệu ứng kéo dài (carryover) và lan toả (spillover) giữa các kênh, rồi kiểm tra mô hình bằng một thí nghiệm thực địa. Anderl et al. (2016) dùng mô hình dựa trên đồ thị để biểu diễn hành trình khách hàng.

Berman (2018) dùng lý thuyết trò chơi để phân tích chính sách ghi công. Last-touch khuyến khích nhà quảng cáo trả cho quá nhiều lượt hiển thị; ghi công theo Shapley value, chia đóng góp biên trung bình của mỗi kênh qua mọi thứ tự xuất hiện, giúp tăng lợi nhuận của nhà quảng cáo so với last-touch.

Google đưa DDA thành mô hình mặc định cho mọi conversion action **mới** trong Google Ads, triển khai từ tháng 10/2021 (Srinivasan, 2021). Trong GA4, các mô hình còn lại để chọn là data-driven, paid and organic last click và Google paid channels last click (Google Analytics Help, n.d.-a). Chi tiết thuật toán của Google không được công bố đầy đủ. Có một điểm cần nhớ: DDA vẫn học từ dữ liệu quan sát. Nó so sánh hành trình có và không có một điểm chạm, nhưng người có điểm chạm đó vốn có thể khác người không có (mục 4).

### 3.3. Tương tác giữa các kênh

Quảng cáo display có thể làm người dùng tìm kiếm thương hiệu nhiều hơn, rồi họ nhấp quảng cáo search và mua. Kireyev et al. (2016) cho thấy các chỉ số như CTR hay CPA bị ảnh hưởng bởi vấn đề attribution, bỏ qua hiệu ứng cộng hưởng (synergy) và tác động trễ giữa các kênh, nên có thể dẫn tới chi quá tay ở kênh này và chi thiếu ở kênh khác.

Mô phỏng sau cho thấy cơ chế này. 200.000 người dùng được chia ngẫu nhiên: một nửa được phép thấy display, nửa kia không. Display không trực tiếp tạo đơn hàng nhưng làm xác suất tìm kiếm tăng từ 10% lên 15%; người tìm kiếm mua với xác suất 20%, người không tìm kiếm mua với xác suất 0,5%; 30% người thấy display có nhấp và được ghi lại. Vì có nhóm đối chứng, ta biết display thật sự tạo thêm khoảng 940 conversion. Code mô phỏng dưới đây tái lập đúng bốn con số trong Hình 3.

```python
import numpy as np

rng = np.random.default_rng(7)
U = 200_000
D = rng.random(U) < 0.5                        # nhóm được phép thấy display (chia ngẫu nhiên)
d_click = D & (rng.random(U) < 0.30)           # lượt nhấp display được ghi lại
S = rng.random(U) < np.where(D, 0.15, 0.10)    # display làm tăng tìm kiếm thương hiệu
conv = np.where(S, rng.random(U) < 0.20, rng.random(U) < 0.005)

last = (conv & d_click & ~S).sum()             # display chỉ là điểm cuối khi không có search
first = (conv & d_click).sum()
linear = (conv & d_click & S).sum() / 2 + (conv & d_click & ~S).sum()
tang_them = (conv[D].mean() - conv[~D].mean()) * D.sum()
print(f"Last {last}, First {first}, Linear {linear:.0f}, Thí nghiệm {tang_them:.0f}")
```

![Số conversion ghi cho display theo ba mô hình attribution so với số conversion tăng thêm đo bằng thí nghiệm](/vault-assets/bv-05-assess-for-success-marketing-analytic-3-763990eb.webp)
*Hình 3. Số conversion ghi cho display theo ba mô hình attribution so với số conversion tăng thêm đo bằng thí nghiệm. Dữ liệu mô phỏng (200.000 người, seed 7).*

Last click chỉ ghi cho display 144 conversion, vì gần như mọi đơn hàng kết thúc ở search. First click ghi 1.056, nhiều hơn mức thật, vì nó ghi cả những người đằng nào cũng tìm kiếm và mua. Linear ghi 600. Không mô hình nào đúng. Sai theo hướng nào lại tuỳ vào cấu trúc hành vi mà mô hình không nhìn thấy. So first click với last click giúp thấy display hay đứng đầu hành trình, nhưng đó vẫn là phân tích quan sát, không phải bằng chứng display gây ra đơn hàng.

### 3.4. Cập nhật 2023: các mô hình theo quy tắc đã bị gỡ

Ngày 6/4/2023, Google thông báo gỡ first click, linear, time decay và position-based khỏi Google Ads và GA4. Trong Google Ads, các mô hình này không còn chọn được từ tháng 6/2023 và conversion action đang dùng chúng được chuyển sang data-driven từ tháng 9/2023; theo thông báo, dưới 3% web conversion trong Google Ads dùng các mô hình này (Rasson, 2023). Trang trợ giúp GA4 ghi bốn mô hình "no longer available as of November 2023" (Google Analytics Help, n.d.-a). Bảng 2 vì thế là công cụ để hiểu logic ghi công, và là cách bạn vẫn có thể tự tính trên dữ liệu xuất ra (mục 7), không còn là tuỳ chọn trong giao diện Google.

## 4. Vì sao attribution quan sát thường lệch

### 4.1. Selection bias và activity bias

Người thấy quảng cáo không phải là mẫu ngẫu nhiên. Quảng cáo retargeting nhắm vào người vừa xem sản phẩm; quảng cáo search thương hiệu hiện ra cho người đã gõ tên thương hiệu. Những người này vốn có xác suất mua cao hơn. So người thấy với người không thấy quảng cáo vì vậy gộp hai thứ: tác động thật của quảng cáo và khác biệt sẵn có giữa hai nhóm. Theo cách phân rã trong [bài suy luận nhân quả](/blog/causal-inference/), chênh lệch quan sát được bằng tác động trên nhóm được can thiệp (ATT) cộng với selection bias.

Lewis, Rao và Reiley (2011) mô tả thêm một dạng lệch gọi là activity bias: các hành vi online tương quan với nhau theo thời gian. Người đang hoạt động nhiều trên mạng trong một tuần thì vừa thấy nhiều quảng cáo hơn, vừa tìm kiếm và mua sắm nhiều hơn, dù quảng cáo không gây ra việc mua. Dùng ba thí nghiệm có đối chứng, họ cho thấy dữ liệu quan sát thường cho ước lượng sai về tác động quảng cáo, có trường hợp thổi phồng rất lớn.

### 4.2. Đặt cạnh kết quả thí nghiệm

Gordon et al. (2019) dùng các thí nghiệm ngẫu nhiên quy mô lớn trên Facebook làm chuẩn, rồi áp dụng các phương pháp quan sát phổ biến lên cùng dữ liệu. Kết luận của họ: các phương pháp quan sát thường không khôi phục chính xác tác động mà thí nghiệm đo được.

Ở eBay, Blake, Nosko và Tadelis (2015) chạy một loạt thí nghiệm thực địa với quảng cáo paid search. Vì lượt nhấp search và ý định mua tương quan với nhau, lợi nhuận thật của paid search chỉ bằng một phần nhỏ so với ước lượng không thực nghiệm. Quảng cáo trên từ khoá thương hiệu không mang lại lợi ích ngắn hạn đo được. Với từ khoá không phải thương hiệu, quảng cáo có tác động tích cực lên người dùng mới và người ít mua, nhưng phần lớn chi phí lại rơi vào người mua thường xuyên vốn không bị quảng cáo tác động, nên lợi nhuận trung bình là âm. Chi tiết về paid search ở [bài về quảng cáo tìm kiếm](/blog/attract-and-engage-customers-with-digital-marketing/).

### 4.3. Kinh tế học của việc đo

Thí nghiệm tốt như vậy, sao không phải ai cũng làm? Lewis và Rao (2015) phân tích 25 thí nghiệm thực địa với tổng chi quảng cáo $2,8 triệu. Doanh số của từng người biến động rất mạnh so với tác động của một chiến dịch, hệ số biến thiên khoảng 10. Kết quả là khoảng tin cậy trung vị của ROI rộng hơn 100 điểm phần trăm, và một thí nghiệm có thể cần hơn 10 triệu person-week để đo ROI đủ chính xác.

Hàm ý cho shop nhỏ: một thí nghiệm ở cấp người dùng gần như không đo được ROI chính xác, nên đừng chờ dấu sao xanh trên mọi chiến dịch. Thí nghiệm nhỏ vẫn có ích để phát hiện chiến dịch gần như vô tác dụng, nhưng khó phân biệt mức tăng 2% với 4%.

### 4.4. Ghost ads, holdout và iROAS

Thí nghiệm quảng cáo truyền thống có hai cách tạo nhóm đối chứng. Cách thứ nhất cho nhóm đối chứng xem quảng cáo dịch vụ công (public service announcement, PSA), tốn tiền mua chỗ. Cách thứ hai so toàn bộ nhóm được chia (intent-to-treat), nhưng nhiều người trong nhóm thử không bao giờ thấy quảng cáo nên tín hiệu bị pha loãng. Johnson, Lewis và Nubbemeyer (2017) đề xuất ghost ads: hệ thống ghi lại người trong nhóm đối chứng **lẽ ra** đã thấy quảng cáo, rồi so đúng những người đó với người thấy quảng cáo ở nhóm thử. So với PSA và intent-to-treat, ghost ads giảm chi phí thí nghiệm và tăng độ chính xác. Trong ví dụ retargeting của họ, quảng cáo làm lượt truy cập website tăng 17,2% và lượt mua tăng 10,5%.

Trong thực hành, dạng thí nghiệm này thường có tên conversion lift hay holdout test trên các nền tảng quảng cáo. Kết quả của nó cho phép tính **iROAS** (incremental ROAS) = doanh thu tăng thêm ÷ chi phí quảng cáo. iROAS thường thấp hơn ROAS được quy công, vì phần doanh thu "đằng nào cũng có" đã bị trừ ra. Với email, cách tương tự là giữ một nhóm holdout không nhận email (xem [bài về email marketing](/blog/think-outside-the-inbox-email-marketing/)).

## 5. Marketing mix modeling

Marketing mix modeling (MMM) là mô hình hồi quy chuỗi thời gian của doanh số theo chi tiêu từng kênh, thường theo tuần, có thể gồm cả kênh offline như TV, biển quảng cáo, và các biến ngoài như mùa vụ, giá, khuyến mãi. MMM không cần dữ liệu từng người dùng, nên không bị ảnh hưởng khi cookie bên thứ ba mất dần.

Jin et al. (2017) mô tả một MMM Bayes với hai thành phần chính. **Carryover** (adstock) mô tả tác động quảng cáo kéo dài sang các tuần sau; **shape** mô tả lợi suất giảm dần (diminishing returns), tức chi thêm mỗi đồng mang về ít doanh số hơn đồng trước. Nhóm tác giả cũng nói rõ giới hạn: với lượng dữ liệu thường có trong thực tế, prior chi phối posterior và có thể gây chệch; phân bổ ngân sách tối ưu suy ra từ mô hình có phương sai lớn do bất định của tham số. Nói cách khác, MMM cho bức tranh tổng thể, nhưng con số "kênh X có ROI 2,7" từ MMM nên kèm khoảng bất định.

Vì MMM là mô hình hồi quy trên dữ liệu quan sát, nó gặp lại các vấn đề của [hồi quy](/blog/statistic-and-regression/): kênh nào cũng tăng chi vào mùa cao điểm thì mô hình khó tách tác động của kênh khỏi tác động của mùa. Cách giảm vấn đề này là hiệu chỉnh MMM bằng thí nghiệm. Meridian, MMM mã nguồn mở của Google, cho phép dùng kết quả thí nghiệm làm prior; Meridian GeoX dùng geo experiment để hiệu chỉnh mô hình (Google for Developers, n.d.-b).

Thứ tự hợp lý cho một doanh nghiệp vừa và nhỏ: chạy thí nghiệm cho các kênh chi nhiều nhất, dùng MMM để nhìn toàn bộ ngân sách theo thời gian, và coi attribution như công cụ tối ưu hằng ngày bên trong từng kênh.

## 6. ROI, ROAS, iROAS, LTV và cái bẫy ROAS

### 6.1. Định nghĩa

**Bảng 3.** Các chỉ số tài chính trong đo lường marketing

| Chỉ số | Công thức | Đơn vị | Trả lời câu hỏi |
| --- | --- | --- | --- |
| ROAS | Doanh thu quy cho quảng cáo ÷ chi phí quảng cáo | Tỉ số (4; 4:1; 400%) | Mỗi đồng quảng cáo đi kèm bao nhiêu doanh thu được ghi công |
| iROAS | Doanh thu tăng thêm (đo bằng thí nghiệm) ÷ chi phí | Tỉ số | Mỗi đồng quảng cáo **tạo thêm** bao nhiêu doanh thu |
| ROI marketing | (Lợi nhuận gộp tăng thêm − chi phí marketing) ÷ chi phí marketing | Tỉ số hoặc % | Có lãi không, lãi bao nhiêu trên mỗi đồng |
| CPA | Chi phí ÷ số conversion | Tiền | Trung bình tốn bao nhiêu cho một conversion |
| LTV (CLV) | Tổng lợi nhuận gộp kỳ vọng từ một khách, có chiết khấu | Tiền | Một khách đáng giá bao nhiêu |

Doanh thu trong ROAS là số đơn vị bán nhân **giá bán**, không phải nhân giá vốn. ROAS là tỉ số không có đơn vị: bán 50 sản phẩm giá $100 với chi phí quảng cáo $1.250 cho ROAS = 5.000 ÷ 1.250 = 4, viết là 4, 4:1 hoặc 400%, không viết "$4". Câu "ROAS 3,75 nghĩa là mỗi $1 quảng cáo mang về $3,75" đúng nếu hiểu $3,75 là doanh thu được ghi công, chưa trừ giá vốn, phí vận chuyển hay chính $1 quảng cáo.

ROI và ROAS khác nhau ở hai chỗ: ROI dùng lợi nhuận thay cho doanh thu, và ROI trừ chi phí ở tử số. Hoà vốn theo ROI là **ROI = 0**, không phải 1. ROI = 1 nghĩa là lợi nhuận gộp tăng thêm gấp đôi chi phí. Nếu bạn tính "ROI" bằng doanh thu tăng thêm ÷ chi phí, thì đó thực chất là ROAS, và cần gọi đúng tên để không ai nhầm nó là lợi nhuận.

Gupta et al. (2006) tổng quan các mô hình giá trị vòng đời khách hàng (customer lifetime value, CLV). Dạng cơ bản cộng lợi nhuận gộp kỳ vọng của từng kỳ, nhân với xác suất khách còn ở lại, chiết khấu về hiện tại, rồi trừ chi phí thu hút. Công thức "giá trị đơn trung bình × tần suất mua" chỉ là doanh thu thô, chưa có biên lợi nhuận, tỉ lệ giữ chân và chiết khấu. Ví dụ: khách mua $200 mỗi năm, biên gộp 40%, tỉ lệ giữ chân 70%, chiết khấu 10%; năm năm doanh thu thô là $1.000, nhưng LTV theo lợi nhuận chỉ khoảng $197 (năm đầu tính ở hiện tại, chưa chiết khấu; tỉ lệ giữ chân áp từ năm thứ hai).

### 6.2. ROAS gộp là trung bình có trọng số

Gọi chi phí và ROAS của kênh i là $C_i$ và $R_i$. ROAS gộp bằng:

$$\text{ROAS}_{gộp} = \frac{\sum_i R_i C_i}{\sum_i C_i}$$

Đây là trung bình của các $R_i$ có trọng số theo chi phí, nên luôn nằm giữa ROAS nhỏ nhất và lớn nhất. Ba kênh search 3, display 4, social 2: chia đều ngân sách cho ROAS gộp 3,0; phân bổ 30% search, 60% display, 10% social cho 0,3 × 3 + 0,6 × 4 + 0,1 × 2 = 3,5. Không cách phân bổ nào cho ra 5. Muốn ROAS gộp đạt 5 thì phải có ít nhất một kênh trên 5.

Phép lập ngân sách ngược cũng cần cẩn thận. Muốn doanh thu tăng thêm $50.000 với ROAS 4 thì cần $50.000 ÷ 4 = $12.500 quảng cáo, nhưng chỉ khi 4 là iROAS và còn giữ được khi tăng chi. Nếu 4 là ROAS được quy công, phần doanh thu đằng nào cũng có đã nằm trong đó và $12.500 sẽ không mang về đủ $50.000.

### 6.3. ROAS hoà vốn

Gọi m là biên lợi nhuận gộp (doanh thu trừ giá vốn và chi phí biến đổi, chia doanh thu). Mỗi đồng quảng cáo đi kèm ROAS đồng doanh thu, tức ROAS × m đồng lợi nhuận gộp. Hoà vốn khi ROAS × m = 1, nên:

$$\text{ROAS}_{hoà\ vốn} = \frac{1}{m}$$

Biên gộp 20% cần ROAS 5,0; 30% cần 3,33; 40% cần 2,5; 50% cần 2,0. ROAS 3,75 là lỗ nếu biên gộp dưới khoảng 26,7%. Và công thức này áp dụng cho iROAS: nếu chỉ có ROAS được quy công, mức hoà vốn thật còn cao hơn.

### 6.4. "Lợi nhuận" phải trừ giá vốn

Bảng sau dùng một đường doanh thu giả định có lợi suất giảm dần, R = 150.000 × (1 − e^(−s/15.000)), với s là chi phí quảng cáo.

| Chi phí quảng cáo | Doanh thu | Doanh thu − chi phí QC | Lợi nhuận gộp − chi phí QC (biên 40%) |
| --- | --- | --- | --- |
| $10.000 | $72.987 | $62.987 | $19.195 |
| $20.000 | $110.460 | $90.460 | $24.184 |
| $30.000 | $129.700 | $99.700 | $21.880 |
| $40.000 | $139.577 | $99.577 | $15.831 |

Nếu gọi "doanh thu − chi phí quảng cáo" là lợi nhuận, mức chi tốt nhất khoảng $34.500. Trừ cả giá vốn với biên 40%, mức chi tốt nhất chỉ khoảng $20.800. Quên giá vốn, bạn sẽ chi gần gấp rưỡi mức tối ưu. Các bảng lợi suất giảm dần trong [ghi chú về bán hàng thương mại điện tử](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) cũng nên đọc theo cách này.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp với ROAS và ROI</p>

- Viết ROAS kèm ký hiệu tiền ("$4"): ROAS là tỉ số.
- Tính doanh thu bằng giá vốn nhân số đơn vị: doanh thu dùng giá bán.
- Cộng ROAS các kênh để ra ROAS tổng: phải chia tổng doanh thu cho tổng chi phí.
- Coi ROI = 1 là hoà vốn: hoà vốn là ROI = 0.
- Dùng ROAS được quy công để lập ngân sách tăng trưởng: cần iROAS.

</div>

### 6.5. Nhiều chỉ số, không cùng chiều

Hanssens và Pauwels (2016) chỉ ra rằng chỉ số thái độ (nhận biết, thiện cảm), hành vi (nhấp, đăng ký) và tài chính (doanh thu, lợi nhuận) không tương quan cao với nhau. Một chiến dịch có thể tăng lượt mở email mà không tăng doanh thu, hoặc một chatbot giảm tải chăm sóc khách hàng mà không đổi tỉ lệ mua. Trước chiến dịch, hãy chọn chỉ số nào là mục tiêu và chỉ số nào là guardrail, giống cách chọn OEC ở mục 2.1.

## 7. Thực hành với dữ liệu GA4 công khai

Google công bố một dataset BigQuery mẫu từ Google Merchandise Store, `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`, với dữ liệu từ 1/11/2020 đến 31/1/2021. Dữ liệu đã được làm nhiễu (obfuscated), có các giá trị giữ chỗ như `<Other>`, NULL hay chuỗi rỗng, độ nhất quán nội bộ hạn chế và không so được với Demo Account (Google for Developers, n.d.-a). Dataset này không chứa thí nghiệm nào, nên chỉ dùng để luyện cách tính, không để kết luận về hiệu quả kênh.

Để tự tính first touch và last touch, trước hết làm phẳng dữ liệu sự kiện thành hai bảng: `touches(user_id, ts, medium)` từ các sự kiện bắt đầu phiên, lấy `medium` trong `event_params`; và `purchases(order_id, user_id, ts, revenue)` từ sự kiện `purchase`. Truy vấn sau ghi công doanh thu cho điểm chạm đầu và cuối trong cửa sổ 30 ngày trước mỗi đơn hàng. Truy vấn đã chạy trên SQLite với dữ liệu mẫu nhỏ; trên BigQuery cú pháp hàm cửa sổ giống hệt. Lưu ý `event_timestamp` trong GA4 export tính bằng micro giây, nên chia cho 1.000.000 khi làm phẳng, hoặc đổi cửa sổ thành `30 * 86400 * 1000000`.

```sql
-- Mỗi đơn hàng: tìm điểm chạm đầu và cuối trong 30 ngày trước đó, rồi ghi công theo medium
WITH hanh_trinh AS (
  SELECT p.order_id, p.revenue, t.medium,
         ROW_NUMBER() OVER (PARTITION BY p.order_id ORDER BY t.ts ASC)  AS thu_tu_dau,
         ROW_NUMBER() OVER (PARTITION BY p.order_id ORDER BY t.ts DESC) AS thu_tu_cuoi
  FROM purchases p
  JOIN touches t
    ON t.user_id = p.user_id
   AND t.ts <= p.ts
   AND t.ts >= p.ts - 30 * 86400          -- cửa sổ 30 ngày, tính bằng giây
)
SELECT medium,
       SUM(CASE WHEN thu_tu_dau  = 1 THEN revenue ELSE 0 END) AS doanh_thu_first_touch,
       SUM(CASE WHEN thu_tu_cuoi = 1 THEN revenue ELSE 0 END) AS doanh_thu_last_touch
FROM hanh_trinh
GROUP BY medium
ORDER BY medium;
```

Kết quả của truy vấn là hai cột doanh thu theo medium. Chênh lệch lớn giữa hai cột, ví dụ `cpm` (display) nhiều ở first touch nhưng ít ở last touch, cho biết kênh đó hay mở đầu hành trình. Như mục 3.3 đã chỉ ra, đó là mô tả hành trình, không phải tác động.

Code Python cho Hình 1 và Hình 2 nằm ở mục 2.3 và 2.6, code cho Hình 3 ở mục 3.3. Nền tảng Python để chạy chúng có ở [bài nhập môn phân tích dữ liệu với Python](/blog/introduction-to-data-analysis-using-python/).

## 8. Cập nhật công cụ 2021–2026

**Bảng 4.** Thay đổi công cụ đo lường của Google

| Công cụ | Thay đổi | Thời điểm | Nguồn |
| --- | --- | --- | --- |
| Universal Analytics | Thuộc tính tiêu chuẩn ngừng xử lý dữ liệu; UA 360 được gia hạn | 1/7/2023; 1/7/2024 | Google Analytics Help (n.d.-b) |
| Google Optimize, Optimize 360 | Ngừng hoạt động | 30/9/2023 | Google Analytics Help (n.d.-c) |
| Data-driven attribution | Mặc định cho conversion action mới trong Google Ads | Từ 10/2021 | Srinivasan (2021) |
| First click, linear, time decay, position-based | Gỡ khỏi Google Ads và GA4 | 6–9/2023 (Ads); 11/2023 (GA4) | Rasson (2023); Google Analytics Help (n.d.-a) |
| FLoC → Topics API | Topics thay đề xuất FLoC | 25/1/2022 | Goel (2022) |
| Topics, Attribution Reporting API | Google dừng nhiều công nghệ Privacy Sandbox | 17/10/2025 | Chavez (2025) |
| Looker Studio → Data Studio | Trở lại tên Data Studio | 4/2026 | Zinsmeister & Skene (2026) |
| Google Ads experiments | Khoảng tin cậy mặc định 80% | Hiện hành | Google Ads Help (n.d.) |

Với người làm A/B test website, thay đổi đáng kể nhất là Google Optimize đã ngừng. Bạn cần một công cụ khác, hoặc tự chia nhóm và phân tích như mục 2.

## 9. Kết luận và checklist

Ba câu hỏi cần ba công cụ. Báo cáo cho biết chuyện gì đã xảy ra. Attribution cho biết kênh nào được ghi công theo một quy ước hay một mô hình. Thí nghiệm, và MMM được hiệu chỉnh bằng thí nghiệm, cho biết marketing đã tạo thêm bao nhiêu.

Checklist cho shop nhỏ:

1. Tính biên lợi nhuận gộp trước khi nhìn ROAS.
2. Tính ROAS hoà vốn = 1 ÷ biên gộp.
3. Tính cỡ mẫu A/B test theo baseline, MDE, α và power.
4. Không dừng thí nghiệm sớm khi chưa đủ mẫu.
5. Kiểm tra SRM trước khi đọc kết quả.
6. Dùng holdout hoặc conversion lift khi nền tảng cho phép.
7. Xem attribution như giả thuyết, không như kết luận.
8. Kiểm tra trang chính thức của công cụ trước khi làm theo hướng dẫn cũ.

Định nghĩa ROAS, iROAS và LTV ở mục 6 áp dụng được cho [ghi chú về bán hàng thương mại điện tử](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) và [ghi chú về khách hàng trung thành](/blog/satisfaction-guaranteed-develop-customer-loyalty-online/).

## Câu hỏi thường gặp

**ROAS bao nhiêu là tốt?** Không có con số chung. ROAS tối thiểu là mức hoà vốn 1 ÷ biên lợi nhuận gộp của chính bạn: shop biên 50% hoà vốn ở ROAS 2, shop biên 20% cần ROAS 5. Trên mức đó, ROAS tốt hay không còn tuỳ phần doanh thu tăng thêm thật.

**LTV:CAC bao nhiêu là đủ?** Tỉ lệ 3:1 hay được nhắc như quy tắc kinh nghiệm, nhưng chưa có cơ sở nghiên cứu chung cho mọi ngành. Điều quan trọng hơn là LTV phải tính bằng lợi nhuận gộp, có tỉ lệ giữ chân và chiết khấu (mục 6.1).

**Có cần A/B test khi đã có data-driven attribution?** Có, nếu câu hỏi là quảng cáo có tạo thêm doanh số không. DDA chia phần ghi công trên dữ liệu quan sát; thí nghiệm đo tác động.

**Lưu lượng ít, có nên làm A/B test?** Vẫn nên, nhưng chỉ cho thay đổi lớn. Tính cỡ mẫu trước; nếu cần hơn vài tháng lưu lượng thì chọn thay đổi táo bạo hơn hoặc dùng holdout ở cấp chiến dịch.

**MMM có thay được attribution?** Không hoàn toàn. MMM nhìn tổng ngân sách theo tuần và theo kênh, attribution tối ưu chi tiết trong từng kênh. Hai công cụ bổ sung cho nhau, và kết quả của cả hai nên được kiểm tra lại bằng thí nghiệm.

## Tài liệu tham khảo

Anderl, E., Becker, I., von Wangenheim, F., & Schumann, J. H. (2016). Mapping the customer journey: Lessons learned from graph-based online attribution modeling. *International Journal of Research in Marketing, 33*(3), 457–474. https://doi.org/10.1016/j.ijresmar.2016.03.001

Berman, R. (2018). Beyond the last touch: Attribution in online advertising. *Marketing Science, 37*(5), 771–792. https://doi.org/10.1287/mksc.2018.1104

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Chavez, A. (2025, October 17). *Update on plans for Privacy Sandbox technologies*. Privacy Sandbox. https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies

Dalessandro, B., Perlich, C., Stitelman, O., & Provost, F. (2012). Causally motivated attribution for online advertising. In *Proceedings of the Sixth International Workshop on Data Mining for Online Advertising and Internet Economy* (pp. 1–9). ACM. https://doi.org/10.1145/2351356.2351363

Deng, A., Xu, Y., Kohavi, R., & Walker, T. (2013). Improving the sensitivity of online controlled experiments by utilizing pre-experiment data. In *Proceedings of the Sixth ACM International Conference on Web Search and Data Mining* (pp. 123–132). ACM. https://doi.org/10.1145/2433396.2433413

Fabijan, A., Gupchup, J., Gupta, S., Omhover, J., Qin, W., Vermeer, L., & Dmitriev, P. (2019). Diagnosing sample ratio mismatch in online controlled experiments: A taxonomy and rules of thumb for practitioners. In *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining* (pp. 2156–2164). ACM. https://doi.org/10.1145/3292500.3330722

Goel, V. (2022, January 25). *Get to know the new Topics API for Privacy Sandbox*. Google The Keyword. https://blog.google/products-and-platforms/products/chrome/get-know-new-topics-api-privacy-sandbox/

Google Ads Help. (n.d.). *Monitor your experiments*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/6318747

Google Analytics Help. (n.d.-a). *Get started with attribution*. Truy cập ngày 11/11/2026, từ https://support.google.com/analytics/answer/10596866

Google Analytics Help. (n.d.-b). *Google Analytics 4 has replaced Universal Analytics*. Truy cập ngày 11/11/2026, từ https://support.google.com/analytics/answer/11583528

Google Analytics Help. (n.d.-c). *[Sunset September 2023] Google Optimize*. Truy cập ngày 11/11/2026, từ https://support.google.com/analytics/answer/12979939

Google for Developers. (n.d.-a). *BigQuery sample dataset for Google Analytics ecommerce web implementation*. Truy cập ngày 11/11/2026, từ https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset

Google for Developers. (n.d.-b). *Meridian*. Truy cập ngày 11/11/2026, từ https://developers.google.com/meridian

Gordon, B. R., Zettelmeyer, F., Bhargava, N., & Chapsky, D. (2019). A comparison of approaches to advertising measurement: Evidence from big field experiments at Facebook. *Marketing Science, 38*(2), 193–225. https://doi.org/10.1287/mksc.2018.1135

Gupta, S., Hanssens, D., Hardie, B., Kahn, W., Kumar, V., Lin, N., Ravishanker, N., & Sriram, S. (2006). Modeling customer lifetime value. *Journal of Service Research, 9*(2), 139–155. https://doi.org/10.1177/1094670506293810

Hanssens, D. M., & Pauwels, K. H. (2016). Demonstrating the value of marketing. *Journal of Marketing, 80*(6), 173–190. https://doi.org/10.1509/jm.15.0417

Jin, Y., Wang, Y., Sun, Y., Chan, D., & Koehler, J. (2017). *Bayesian methods for media mix modeling with carryover and shape effects* [Technical report]. Google. https://research.google/pubs/bayesian-methods-for-media-mix-modeling-with-carryover-and-shape-effects/

Johari, R., Koomen, P., Pekelis, L., & Walsh, D. (2017). Peeking at A/B tests: Why it matters, and what to do about it. In *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 1517–1525). ACM. https://doi.org/10.1145/3097983.3097992

Johari, R., Koomen, P., Pekelis, L., & Walsh, D. (2022). Always valid inference: Continuous monitoring of A/B tests. *Operations Research, 70*(3), 1806–1821. https://doi.org/10.1287/opre.2021.2135

Johnson, G. A., Lewis, R. A., & Nubbemeyer, E. I. (2017). Ghost ads: Improving the economics of measuring online ad effectiveness. *Journal of Marketing Research, 54*(6), 867–884. https://doi.org/10.1509/jmr.15.0297

Kireyev, P., Pauwels, K., & Gupta, S. (2016). Do display ads influence search? Attribution and dynamics in online advertising. *International Journal of Research in Marketing, 33*(3), 475–490. https://doi.org/10.1016/j.ijresmar.2015.09.007

Kohavi, R., Deng, A., Frasca, B., Longbotham, R., Walker, T., & Xu, Y. (2012). Trustworthy online controlled experiments: Five puzzling outcomes explained. In *Proceedings of the 18th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 786–794). ACM. https://doi.org/10.1145/2339530.2339653

Kohavi, R., Longbotham, R., Sommerfield, D., & Henne, R. M. (2009). Controlled experiments on the web: Survey and practical guide. *Data Mining and Knowledge Discovery, 18*(1), 140–181. https://doi.org/10.1007/s10618-008-0114-1

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Lewis, R. A., Rao, J. M., & Reiley, D. H. (2011). Here, there, and everywhere: Correlated online behaviors can lead to overestimates of the effects of advertising. In *Proceedings of the 20th International Conference on World Wide Web* (pp. 157–166). ACM. https://doi.org/10.1145/1963405.1963431

Li, H. (A.), & Kannan, P. K. (2014). Attributing conversions in a multichannel online marketing environment: An empirical model and a field experiment. *Journal of Marketing Research, 51*(1), 40–56. https://doi.org/10.1509/jmr.13.0050

Rasson, S. (2023, April 6). *First click, linear, time decay, and position-based attribution models are going away*. Google Ads Help. https://support.google.com/google-ads/answer/13427716

Shao, X., & Li, L. (2011). Data-driven multi-touch attribution models. In *Proceedings of the 17th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 258–264). ACM. https://doi.org/10.1145/2020408.2020453

Srinivasan, V. (2021, September 27). *The future of attribution is data-driven*. Google The Keyword. https://blog.google/products/ads-commerce/data-driven-attribution-new-default/

Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108

Zinsmeister, S., & Skene, J. (2026, April 11). *Data Studio returns as new home for Data Cloud assets*. Google Cloud Blog. https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio
