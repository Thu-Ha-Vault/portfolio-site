---
title: 'Ước lượng ba điểm và PERT: công thức, giả định và độ tin cậy của ước lượng'
type: article
tags:
  - article
  - business
  - project-management
  - pert
  - estimation
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 06 - Capstone - Applying
  Project Management in the Real World.md
url: /blog/capstone-applying-project-management-in-the-real-world/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 6
translationUrl: /en/blog/capstone-applying-project-management-in-the-real-world/
translationTitle: >-
  Three-Point Estimating and PERT: Formulas, Assumptions, and Estimate
  Confidence
description: >-
  Ước lượng ba điểm và PERT: công thức (o+4m+p)/6, giả định beta, ví dụ tính, mô
  phỏng Monte Carlo bằng Python và đo độ tin cậy bằng hit rate.
isIndex: false
---
Ước lượng ba điểm (three-point estimating) hỏi mỗi công việc ba con số: lạc quan $o$, hay gặp nhất $m$ và bi quan $p$, rồi tính kỳ vọng bằng công thức tam giác $(o + m + p)/3$ hoặc công thức PERT $(o + 4m + p)/6$. Con số $E$ thu được là giá trị kỳ vọng dưới một giả định phân phối, không phải mốc an toàn: với $o = 4$, $m = 6$, $p = 48$ giờ, mô phỏng cho thấy chỉ khoảng 58% khả năng công việc xong trước $E$ của PERT. Các mục dưới đây đi lần lượt qua cách tính đúng đơn vị, cách chọn công thức theo bằng chứng, cách chạy mô phỏng Monte Carlo để báo cáo P50 và P80, và cách đo độ tin cậy của ước lượng bằng tỷ lệ trúng khoảng (hit rate) thay cho cảm giác. Người đọc phù hợp là người học quản lý dự án, PM mới vào nghề và người làm phần mềm, dữ liệu.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- $E = (o + 4m + p)/6$ và $\sigma \approx (p - o)/6$ là **xấp xỉ** cho một phân phối beta bị ràng buộc khá chặt (Grubbs, 1962), không phải "ước lượng thực tế nhất".
- Chọn PERT hay tam giác ít quan trọng hơn cách lấy $o$, $p$: cả hai công thức đều kém xấp xỉ dựa trên phân vị (Keefer & Bodily, 1983).
- Ba con số phải cùng đơn vị và cùng đại lượng: effort (giờ công) khác duration (thời gian lịch).
- Gộp nhiều việc thì mô phỏng, không cộng $E$ hay cộng $m$; báo cáo P50 và P80.
- Khoảng ước lượng chủ quan thường quá hẹp (Soll & Klayman, 2004; Teigen & Jørgensen, 2005); mức tin cậy nên là hit rate đo được.

</div>

## 1. Ước lượng ba điểm là gì: o, m, p và hai công thức

### Ba con số và hình dạng phân phối
Ước lượng một điểm chỉ trả lời "mất bao lâu". Ước lượng ba điểm trả lời thêm "chắc chắn đến đâu". Người ước lượng đưa ra $o$ (optimistic), thời gian nếu mọi thứ thuận lợi; $p$ (pessimistic), thời gian nếu nhiều thứ trục trặc; và $m$ (most likely), thời gian hay gặp nhất. Về mặt thống kê, $o$ và $p$ là hai cận của một phân phối xác suất. Còn $m$ là **mode**, tức giá trị xuất hiện nhiều nhất, không phải trung vị hay trung bình (Bruce & Bruce, 2017).

Phân biệt này quan trọng vì thời gian công việc thường **lệch phải**. Việc không thể nhanh hơn một mức tối thiểu, nhưng có thể trễ rất lâu. Ở phân phối lệch phải, thứ tự thường gặp là mode < trung vị < trung bình. Ví dụ ở mục 5 cho thấy rõ: với $o = 4$, $m = 6$, $p = 48$ giờ theo giả định PERT-beta, mode là 6 giờ, trung vị khoảng 11,2 giờ và trung bình 12,67 giờ. Ai báo cáo "$m$" là đang báo cáo con số nhỏ nhất trong ba thước đo trung tâm.

Giá trị kỳ vọng (expected value) là trung bình có trọng số theo xác suất (Bruce & Bruce, 2017). Hai công thức dưới đây đều tính hoặc xấp xỉ giá trị kỳ vọng ấy, mỗi công thức dựa trên một giả định về hình dạng phân phối. Nếu cần ôn lại khái niệm phân phối, xem biến ngẫu nhiên và phân phối.

### Công thức tam giác
Nếu coi thời gian công việc theo **phân phối tam giác** (triangular distribution) với cận dưới $o$, đỉnh $m$ và cận trên $p$, thì kỳ vọng và độ lệch chuẩn là:

$$E_{tri} = \frac{o + m + p}{3}, \qquad \sigma_{tri} = \sqrt{\frac{o^2 + m^2 + p^2 - om - op - mp}{18}}$$

Đây là công thức chính xác của phân phối tam giác, không phải xấp xỉ. Công thức độ lệch chuẩn ít được nhắc tới, nhưng bạn sẽ cần nó khi muốn biết khoảng dao động.

### Công thức PERT (beta)
Công thức PERT giả định thời gian theo một **phân phối beta** trên đoạn $[o, p]$ và dùng hai xấp xỉ:

$$E_{PERT} = \frac{o + 4m + p}{6}, \qquad \sigma_{PERT} \approx \frac{p - o}{6}$$

Trọng số 4 cho $m$ kéo kỳ vọng về phía mode. Vì vậy khi $p$ nằm xa $m$, $E_{PERT}$ nhỏ hơn $E_{tri}$ khá nhiều. Có thể hình dung quy tắc $(p - o)/6$ qua phân phối chuẩn, nơi gần như toàn bộ xác suất nằm trong ±3σ, tức sáu độ lệch chuẩn phủ hết đoạn từ $o$ đến $p$.

Để mô phỏng, bài dùng cách tham số hoá sau, gọi tắt là PERT-beta: $\alpha = 1 + 4(m - o)/(p - o)$ và $\beta = 1 + 4(p - m)/(p - o)$. Với tham số này, trung bình của beta đúng bằng $E_{PERT}$, nhưng độ lệch chuẩn thường khác $(p - o)/6$. Đây là một lựa chọn mô hình, không phải định nghĩa duy nhất của "phân phối PERT".

## 2. Cách tính từng bước: ví dụ buổi đào tạo nhân viên

### Kịch bản giả định
Một chuỗi nhà hàng thí điểm máy tính bảng gọi món tại hai cơ sở. Trước ngày chạy thử, nhân viên cần một buổi đào tạo. Đây là kịch bản giả định để minh hoạ phương pháp, không phải dữ liệu từ một dự án thật. Người phụ trách đào tạo ước lượng:

- Lạc quan: 4 giờ (2 giờ đào tạo, 1 giờ chuẩn bị, 1 giờ tổng kết), diễn ra đúng ngày dự kiến.
- Hay gặp nhất: khoảng 6 giờ, và ngày đào tạo có thể lùi 2–3 ngày vì lịch ca.
- Bi quan: buổi đào tạo vẫn khoảng 6 giờ, nhưng có thể lùi tới một tuần (khoảng 6 ngày làm việc, tức 7 ngày lịch).

Khi chép vào bảng tính, rất dễ ra dòng "o = 4 giờ, m = 6 giờ, p = 6 ngày". Cắm thẳng ba con số này vào công thức thì kết quả vô nghĩa.

### Hai lỗi hay gặp: đơn vị và đại lượng
Lỗi thứ nhất là **trộn đơn vị**: $o$, $m$ tính bằng giờ, $p$ tính bằng ngày. Lỗi thứ hai sâu hơn là **trộn đại lượng**. $o$ và $m$ đo **effort**, tức số giờ công để làm xong việc. Còn $p$ đo **độ trễ lịch**, tức ngày đào tạo bị lùi bao lâu. Effort và duration (thời gian lịch, từ lúc bắt đầu đến lúc xong) là hai câu hỏi khác nhau. Theo chính người phụ trách, effort bi quan vẫn là 6 giờ; cái bất định lớn nằm ở lịch.

### Bốn cách đọc và kết quả
Bảng dưới tính lại theo bốn cách đọc. Cách B và C là hai kiểu "sửa đơn vị" thường thấy, lấy p = 6 ngày làm việc rồi đổi ra giờ. Cách A và D tách effort khỏi lịch. Riêng cách D đo độ trễ theo ngày lịch, nên cận trên là 7 ngày (một tuần).

| Cách đọc | o | m | p | E tam giác | E PERT | σ = (p − o)/6 | σ beta |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A. Effort (p vẫn 6 giờ) | 4 giờ | 6 giờ | 6 giờ | 5,33 giờ | 5,67 giờ | 0,33 giờ | 0,28 giờ |
| B. p = 6 ngày × 8 giờ làm việc | 4 giờ | 6 giờ | 48 giờ | 19,33 giờ | 12,67 giờ | 7,33 giờ | 6,61 giờ |
| C. p = 6 ngày lịch × 24 giờ | 4 giờ | 6 giờ | 144 giờ | 51,33 giờ | 28,67 giờ | 23,33 giờ | 20,16 giờ |
| D. Tách riêng: độ trễ lịch | 0 ngày | 2,5 ngày | 7 ngày | 3,17 ngày | 2,83 ngày | 1,17 ngày | 1,30 ngày |

Code tính bảng (Python thuần, chạy được ngay):

```python
import math

def ba_diem(o, m, p):
    """Trả về E tam giác, E PERT, σ theo quy tắc (p − o)/6 và σ của beta tương ứng."""
    e_tri = (o + m + p) / 3
    e_pert = (o + 4 * m + p) / 6
    sd_rule = (p - o) / 6
    a = 1 + 4 * (m - o) / (p - o)          # tham số beta α
    b = 1 + 4 * (p - m) / (p - o)          # tham số beta β
    sd_beta = (p - o) * math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
    return round(e_tri, 2), round(e_pert, 2), round(sd_rule, 2), round(sd_beta, 2)

cach_doc = {
    "A. effort, p = 6 giờ": (4, 6, 6),
    "B. p = 6 ngày × 8 giờ": (4, 6, 48),
    "C. p = 6 ngày × 24 giờ": (4, 6, 144),
    "D. độ trễ lịch (ngày)": (0, 2.5, 7),
}
for ten, (o, m, p) in cach_doc.items():
    print(ten, ba_diem(o, m, p))
# B. p = 6 ngày × 8 giờ (19.33, 12.67, 7.33, 6.61)
```

### Đọc kết quả
Khi phân phối lệch mạnh, hai công thức chênh nhau nhiều. Ở cách B, tam giác cho 19,33 giờ, PERT cho 12,67 giờ. Cả hai dùng đúng ba con số như nhau, nên chênh lệch này đến từ giả định về hình dạng phân phối chứ không từ dữ liệu.

Quy tắc $(p - o)/6$ có thể lệch cả hai phía so với độ lệch chuẩn của beta: lớn hơn ở cách B (7,33 so với 6,61) và nhỏ hơn ở cách D (1,17 so với 1,30). Đó là minh hoạ bằng số cho phê bình của Grubbs (1962) và MacCrimmon và Ryavec (1964) ở mục 3.

Cách đọc hợp lý nhất là **tách hai ước lượng**. Effort khoảng 4–6 giờ, bất định nhỏ (cách A). Độ trễ lịch 0–7 ngày, bất định lớn (cách D). PM cần cả hai: effort để tính giờ công và chi phí, độ trễ lịch để đặt ngày chạy thử.

Cách B và C cho thấy "quy đổi đơn vị" chưa đủ. Cùng một câu "lùi tới sáu ngày làm việc", đổi theo giờ làm việc thì $E_{PERT}$ là 12,67 giờ, đổi theo giờ lịch thì thành 28,67 giờ, gấp hơn hai lần. Không cách đổi nào đúng. Sáu ngày lùi lịch không phải sáu ngày ngồi đào tạo: phần lớn thời gian đó nhân viên vẫn phục vụ khách như thường. Khi đổi đơn vị mà kết quả nhảy gấp đôi, nhiều khả năng con số đang đo một đại lượng khác.

<div class="callout callout-example">
<p class="callout-title">Hỏi lại để tách hai ước lượng</p>

"Riêng buổi đào tạo, kể cả chuẩn bị và tổng kết, nhanh thì mấy giờ, thường thì mấy giờ, chậm thì mấy giờ?" → effort 4 / 6 / 6 giờ.
"Tính từ ngày dự kiến, buổi đào tạo thường bị lùi mấy ngày, và tệ thì lùi bao lâu?" → độ trễ 0 / 2,5 / 7 ngày.

</div>

## 3. Giả định thống kê và bằng chứng so sánh

### PERT đúng khi nào
Grubbs (1962) chỉ ra rằng muốn dùng trung bình và phương sai của PERT, phân phối beta phải chịu những ràng buộc mà ông gọi là "rather restrictive", và các ràng buộc này thu hẹp phạm vi áp dụng. Ông cũng nhấn mạnh tính chủ quan của chính bài toán ước lượng. MacCrimmon và Ryavec (1964) tách sai số ở mức một hoạt động thành ba nguồn: giả định beta, giả định về độ lệch chuẩn cùng công thức xấp xỉ trung bình, và độ không chính xác của chính các ước lượng thời gian. Golenko-Ginzburg (1988) phân tích các giả định ấy và đề xuất cách ước lượng trung bình, phương sai tốt hơn.

### Hỏi phân vị thay vì cực trị
Moder và Rodgers (1968) cho thấy dùng phân vị 5% và 95% tốt hơn cận 0% và 100% của PERT cổ điển. Ước lượng ổn định hơn khi hình dạng phân phối thay đổi, và có bằng chứng thực nghiệm rằng người ta ước lượng các phân vị này từ kinh nghiệm chính xác hơn. Nghiên cứu này cũng thấy một ước lượng đơn kiểu CPM cho trung bình hơi thiên lệch, còn ba ước lượng kiểu PERT cho trung bình không thiên lệch. Đó là bằng chứng ủng hộ việc hỏi ba điểm.

### Tam giác hay PERT chính xác hơn?
Keefer và Bodily (1983) so sánh nhiều xấp xỉ khi ước lượng trung bình và phương sai của một tập phân phối beta. Các xấp xỉ phổ biến, gồm PERT và tam giác, đều kém. Một xấp xỉ ba điểm mở rộng từ Pearson–Tukey, dùng phân vị, tốt hơn hẳn. Keefer và Verdini (1993) đề xuất xấp xỉ mới chính xác hơn công thức PERT nhiều bậc độ lớn nếu đầu vào được đánh giá chính xác, và dùng các điểm xác suất mà con người đánh giá đáng tin hơn. Johnson (1997) cho rằng phân phối tam giác có thể thay beta trong phân tích rủi ro, vì khác biệt giữa hai hàm phân phối hiếm khi đáng kể; ông đề xuất ước lượng tham số tam giác từ hai phân vị cực và trung vị.

Hệ quả cho người làm dự án: chọn tam giác hay PERT ít quan trọng hơn hai câu hỏi khác. $o$, $p$ là cực trị tuyệt đối hay phân vị, và chúng có được hiệu chỉnh theo dữ liệu thực tế không? P10 là mức mà chỉ khoảng 10% số lần việc xong nhanh hơn; P90 là mức mà chỉ khoảng 10% số lần việc kéo dài hơn. "Nhanh nhất có thể" không có giới hạn rõ ràng, còn "1 trên 10 lần" thì người có kinh nghiệm hình dung được.

### Thời gian công việc thực tế phân phối ra sao
Beta và tam giác đều là giả định tiện dụng. Trietsch và cộng sự (2012) đề xuất mô hình hoá thời gian hoạt động bằng phân phối Parkinson với lõi lognormal và có phần kiểm định. Bài này chỉ dẫn hướng đề xuất ấy, không dẫn kết quả kiểm định. Một điểm cần để ý: cả beta lẫn tam giác đều có cận trên cố định tại $p$, trong khi một việc thật có thể kéo dài vượt mọi mức người ta nghĩ tới. Nếu nhật ký cho thấy kết quả thực thường vượt $p$, nên thử một phân phối có đuôi dài hơn, như lognormal.

**Bảng 1.** So sánh ba cách xấp xỉ

| Cách | Kỳ vọng | Độ lệch chuẩn | Hỏi gì | Ưu | Nhược |
| --- | --- | --- | --- | --- | --- |
| Tam giác | (o + m + p)/3 | công thức chính xác | cận tuyệt đối, mode | đơn giản, chính xác với giả định tam giác | kỳ vọng bị đuôi kéo mạnh |
| PERT-beta | (o + 4m + p)/6 | ≈ (p − o)/6 | cận tuyệt đối, mode | phổ biến, trọng số mode | giả định beta chặt; σ có thể lệch |
| Phân vị | công thức có trọng số theo phân vị | theo phân vị | P5/P95 hoặc P10/P90, trung vị | chính xác hơn, người hỏi đáng tin hơn | cần hiểu phân vị |

## 4. Nguồn gốc PERT: chương trình Polaris
PERT ra đời cuối thập niên 1950 trong chương trình tên lửa Polaris Fleet Ballistic Missile của Special Projects Office, Hải quân Mỹ (Malcolm et al., 1959). Dự án nghiên cứu có tên Program Evaluation Research Task. Chương trình nghiên cứu và phát triển được mô hình hoá thành một mạng sự kiện. Thời gian các hoạt động lấy từ người phụ trách kỹ thuật và được biểu diễn bằng xác suất.

Clark (1962) sau đó viết thư cho tạp chí để giải thích các phát biểu về phân phối thời gian một hoạt động trong bài 1959 đến từ đâu. Lịch sử này cho thấy hai điều. Ba con số ra đời để biểu diễn phán đoán của kỹ sư dưới dạng xác suất, nên ngay từ đầu chúng là ước lượng chủ quan, không phải số đo. Và phần giả định phân phối phải giải thích thêm ngay sau khi công bố, rồi bị phân tích kỹ trong vài năm tiếp theo (Grubbs, 1962; MacCrimmon & Ryavec, 1964).

Cùng thời, phương pháp đường găng CPM ra đời độc lập. Khác biệt cốt lõi: CPM coi thời gian mỗi việc là tất định, PERT coi là ngẫu nhiên. Cách tính đường găng có trong [bài về planning fallacy và đường găng](/blog/project-planning-putting-it-all-together/).

## 5. Mô phỏng Monte Carlo: E không phải mốc an toàn

### Phương pháp
Mô phỏng Monte Carlo lấy rất nhiều mẫu ngẫu nhiên từ phân phối giả định rồi đếm tần suất. Van Slyke (1963) dùng Monte Carlo cho mạng PERT dưới các giả định ít chặt hơn và định nghĩa criticality index, xác suất một hoạt động nằm trên đường găng. Ở đây lấy 100.000 mẫu từ PERT-beta và tam giác cho cách B, seed 2026. Xem thêm phương pháp mô phỏng.

```python
import numpy as np

rng = np.random.default_rng(2026)
N = 100_000
o, m, p = 4, 6, 48                                   # giờ, cách đọc B
a = 1 + 4 * (m - o) / (p - o)
b = 1 + 4 * (p - m) / (p - o)
pert = o + (p - o) * rng.beta(a, b, N)               # PERT-beta
tri = rng.triangular(o, m, p, N)                     # tam giác
E = (o + 4 * m + p) / 6
sd = (p - o) / 6

for ten, x in (("PERT-beta", pert), ("Tam giác", tri)):
    p10, p50, p80, p90 = np.percentile(x, [10, 50, 80, 90])
    print(f"{ten}: TB {x.mean():.2f}, P10 {p10:.1f}, P50 {p50:.1f}, "
          f"P80 {p80:.1f}, P90 {p90:.1f}; P(≤m) {np.mean(x <= m):.0%}, "
          f"P(≤E) {np.mean(x <= E):.0%}, P(≤E+σ) {np.mean(x <= E + sd):.0%}")

noi_tiep = (o + (p - o) * rng.beta(a, b, (N, 10))).sum(axis=1)
hoi_tu = (o + (p - o) * rng.beta(a, b, (N, 3))).max(axis=1)
print(f"10 việc nối tiếp: TB {noi_tiep.mean():.1f}, nhỏ nhất {noi_tiep.min():.1f}, "
      f"P(≤60) {np.mean(noi_tiep <= 60):.0%}")
print(f"3 việc hội tụ: TB {hoi_tu.mean():.1f}, P(cả 3 ≤ E) {np.mean(hoi_tu <= E):.0%}")
```

### Kết quả cho một việc

| Phân phối | Trung bình | P10 | P50 | P80 | P90 | P(≤ m = 6) | P(≤ E PERT = 12,67) | P(≤ E + σ = 20) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PERT-beta | 12,67 | 5,5 | 11,2 | 18,0 | 22,1 | 14% | 58% | 86% |
| Tam giác | 19,30 | 7,2 | 17,5 | 28,7 | 34,4 | 5% | 33% | 58% |

![Mật độ PERT-beta và tam giác cho o = 4, m = 6, p = 48 giờ (mô phỏng, seed 2026)](/vault-assets/bv-06-capstone-applying-project-management-1-78e04a76.webp)
*Hình 1. Mật độ PERT-beta và tam giác cho o = 4, m = 6, p = 48 giờ (mô phỏng, seed 2026).*

![Đường S (CDF): xác suất xong trước các mốc m, E và E + σ](/vault-assets/bv-06-capstone-applying-project-management-2-c4ae8ffd.webp)
*Hình 2. Đường S (CDF): xác suất xong trước các mốc m, E và E + σ.*

Báo cáo "6 giờ" (mode) cho cấp trên tương ứng xác suất đúng hạn khoảng 14%. Báo cáo $E$ PERT tương ứng khoảng 58%. Một câu báo cáo tốt hơn sẽ nói theo phân vị: "P50 khoảng 11 giờ, P80 khoảng 18 giờ, nếu chấp nhận giả định PERT-beta".

Lựa chọn phân phối tác động mạnh nhất ở đuôi. Trung vị của hai mô hình chênh khoảng 6 giờ (11,2 so với 17,5), nhưng P90 chênh hơn 12 giờ (22,1 so với 34,4). Nếu dự án bị phạt nặng khi trễ, đuôi mới là phần cần quan tâm, và chạy cả hai mô hình là cách rẻ để thấy kết luận nhạy với giả định đến đâu. Quy tắc "$E + \sigma$ là an toàn" cũng phụ thuộc giả định: mốc 20 giờ cho xác suất khoảng 86% dưới PERT-beta nhưng chỉ khoảng 58% dưới tam giác.

### Từ một việc đến cả dự án
Lấy mười việc độc lập nối tiếp, mỗi việc như cách B. Tổng các mode là 60 giờ, còn trung bình tổng khoảng 126,6 giờ. Trong 100.000 lần chạy, không lần nào tổng ≤ 60 giờ (nhỏ nhất khoảng 61 giờ). Khi phân phối lệch phải, cộng các $m$ luôn cho lịch quá lạc quan.

Với ba việc song song hội tụ, việc sau phải chờ cả ba. Thời gian chờ trung bình khoảng 18,5 giờ, so với $E$ một việc là 12,67 giờ; xác suất cả ba xong trước 12,67 giờ chỉ khoảng 20%. Hiện tượng này gọi là merge bias. Fulkerson (1962) chứng minh phương pháp xấp xỉ cận dưới của ông cho ước lượng thời gian dự án thường tốt hơn nhiều và không bao giờ kém hơn cách thay mỗi thời gian ngẫu nhiên bằng giá trị kỳ vọng. MacCrimmon và Ryavec (1964) phân tích sai số ở mức toàn mạng.

![Trên: tổng 10 việc nối tiếp so với tổng các mode](/vault-assets/bv-06-capstone-applying-project-management-3-771d23db.webp)
*Hình 3. Trên: tổng 10 việc nối tiếp so với tổng các mode. Dưới: thời gian chờ ở điểm hội tụ của 3 việc song song.*

Hai kết quả này đưa ra con số cho điều [bài về đường găng](/blog/project-planning-putting-it-all-together/) nói bằng lời: lịch tất định luôn lạc quan ở điểm hội tụ.

Mô phỏng ở đây giả định các việc độc lập. Thực tế nhiều việc cùng phụ thuộc một đội, một nhà cung cấp hay một mùa cao điểm, nên việc này trễ kéo việc kia trễ theo. Tương quan dương làm phương sai của tổng lớn hơn, vì phương sai của tổng cộng thêm các hiệp phương sai. Nên coi P80 và P90 ở trên là cận lạc quan; có dữ liệu thì thêm một hệ số nhân chung cho cả đợt để xem đuôi dày lên bao nhiêu.

## 6. Độ tin cậy của ước lượng: từ cảm giác đến hit rate

### Ba cách chấm mức tin cậy hay gặp
Sau khi có ba điểm, nhiều nhóm gắn thêm cho ước lượng một nhãn mức tin cậy (confidence level rating): cao, trung bình hay thấp. Ba cách chấm hay gặp trong thực tế là:

1. Ước lượng nào đã dùng ba điểm thì chấm "cao", vì đã tính đến tình huống xấu.
2. Mỗi người trong nhóm nói họ tự tin bao nhiêu phần trăm, rồi lấy trung bình: khoảng 90% là cao, khoảng 60% là trung bình.
3. Xếp theo số lần nhóm đã làm việc tương tự, từ chưa bao giờ, một lần, vài lần đến rất nhiều lần.

### Bằng chứng: khoảng chủ quan thường quá hẹp
Cả ba cách đều dễ dùng, nhưng chúng có dự báo được ước lượng nào sẽ trúng không? Một khoảng được gọi là **hiệu chỉnh tốt** (well calibrated) khi khoảng "80%" chứa kết quả thật khoảng 80% số lần. Các nghiên cứu về khoảng chủ quan cho thấy điều ngược lại khá nhất quán.

Soll và Klayman (2004) cho người tham gia đưa ra khoảng mà họ "chắc X%". Tỷ lệ đáp án đúng rơi vào khoảng thấp hơn X% rất nhiều. Nguyên nhân chính là khoảng quá hẹp: có trường hợp khoảng chủ quan chỉ rộng khoảng 40% so với độ rộng cần để được hiệu chỉnh tốt. Mức quá tự tin cũng thay đổi mạnh theo cách đặt câu hỏi, nghĩa là cách hỏi là một đòn bẩy dùng được.

Teigen và Jørgensen (2005) đặt tên bài báo theo phát hiện chính: khoảng "90%" có thể chỉ được chính người đưa ra tin ở mức khoảng 50% hoặc thấp hơn, và tỷ lệ trúng thực tế còn thấp hơn nữa. Độ rộng của khoảng gần như không đổi dù yêu cầu mức tin cậy 50%, 75% hay 90%. Khoảng chỉ rộng ra khi đổi sang hỏi kiểu **loại trừ**, tức hỏi giá trị nào trên và dưới thì "khó xảy ra", hoặc hỏi riêng câu "nhiều hơn mức nào" và "ít hơn mức nào".

Bằng chứng gần với ước lượng công việc nhất đến từ phần mềm. Connolly và Dean (1997) cho sinh viên lập trình nâng cao ước lượng effort cho bài lập trình của chính họ. Khoảng ước lượng chặt đến mức gần một nửa kết quả thực rơi vào hai đuôi 1% của phân phối ước lượng. Chia nhỏ công việc, đổi cách hỏi, đổi thứ tự câu hỏi hay luyện tập đều không sửa được tình trạng này. Chỉ một thủ tục yêu cầu đặt giới hạn trên dưới "rộng rãi" mới giảm được đáng kể. Ở người làm nghề, Jørgensen và cộng sự (2004) nghiên cứu khoảng dự đoán effort do chuyên gia phần mềm đưa ra, với tiêu đề nói thẳng về hiện tượng quá tự tin; bài này không dẫn số liệu cụ thể từ nghiên cứu đó.

### Ba cách chấm đứng đến đâu
"Đã dùng ba điểm nên tin cậy cao" nhầm **quy trình** với **độ chính xác**. Hỏi ba con số không tự làm khoảng rộng đúng mức. Connolly và Dean (1997) cho thấy ngay cả khi người ước lượng đưa ra cả phân phối, khoảng vẫn quá chặt.

"Trung bình phần trăm tự tin" đo cảm giác chứ không đo kết quả. Teigen và Jørgensen (2005) cho thấy con số phần trăm người ta gán và mức họ thật sự tin có thể cách nhau rất xa. Jørgensen (2005), trong bộ hướng dẫn dựa trên bằng chứng cho việc đánh giá độ bất định chi phí phần mềm, khuyên kết hợp đánh giá của nhiều người qua **thảo luận nhóm** thay vì gộp cơ học.

"Số lần đã làm việc tương tự" đi đúng hướng nhất. Nó gần với **outside view**, tức nhìn vào kết quả của các việc cùng loại thay vì chỉ nhìn vào việc trước mắt, một chiến lược Jørgensen (2005) cũng khuyên dùng. Bản nâng cấp của cách này là ghi lại những lần đó mất bao lâu so với ước lượng, chứ không chỉ đếm số lần. Phần thiên kiến hành vi đằng sau outside view có trong [bài về planning fallacy](/blog/project-planning-putting-it-all-together/).

### Quy trình hiệu chỉnh bốn bước
Mục tiêu: mức tin cậy báo cáo phải là một con số đo được.

1. **Hỏi phân vị, hỏi riêng hai đầu.** Thay vì "nhanh nhất và chậm nhất là bao nhiêu", hỏi "chỉ khoảng 1 trong 10 lần việc này xong nhanh hơn mức nào?" và, trong một câu hỏi riêng, "chỉ khoảng 1 trong 10 lần việc này lâu hơn mức nào?". Câu trả lời là P10 và P90. Hỏi riêng và hỏi theo kiểu loại trừ giúp khoảng rộng ra (Teigen & Jørgensen, 2005); dùng phân vị thay cho cực trị giúp ước lượng ổn định hơn (Moder & Rodgers, 1968; Keefer & Verdini, 1993).
2. **Ghi lại mọi khoảng và mọi kết quả.** Mỗi việc một dòng: P10, P50, P90, đơn vị, người ước lượng, ngày ước lượng, thời gian thực tế. Ghi cả việc chưa xong.
3. **Tính hit rate và hệ số nới.** Hit rate là tỷ lệ việc có kết quả thực nằm trong khoảng P10–P90. Nếu hiệu chỉnh tốt, con số này quanh 80%. Nếu thấp hơn nhiều, nới khoảng theo hệ số rút ra từ chính dữ liệu, ví dụ nhân P90 với tỷ lệ "thực tế / P90" điển hình của các việc bị vượt.
4. **Báo cáo mức tin cậy bằng hit rate.** "Khoảng P10–P90 của nhóm cho loại việc này trúng 7 trên 10 lần gần nhất" nói lên nhiều hơn hẳn câu "nhóm tự tin 90%".

Đoạn code dưới tính hit rate trên một nhật ký ước lượng giả định gồm mười việc, trong đó một việc chưa xong:

```python
import pandas as pd

# Nhật ký ước lượng giả định: khoảng P10–P90 và thời gian thực tế (giờ)
log = pd.DataFrame({
    "viec":   ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10"],
    "p10":    [3, 5, 2, 8, 4, 6, 1, 10, 3, 5],
    "p90":    [6, 9, 4, 14, 7, 10, 3, 18, 6, 8],
    "thucte": [5, 12, 3.5, 20, 6, 9, 4, 17, 9, None],   # T10 chưa xong
})
xong = log.dropna(subset=["thucte"])
trung = xong["thucte"].between(xong["p10"], xong["p90"])
print(f"Hit rate: {trung.mean():.0%} trên {len(xong)} việc đã xong (mục tiêu 80%)")
print(xong.loc[~trung, ["viec", "p10", "p90", "thucte"]])
# Hệ số nới: tỷ lệ thực tế / P90 ở các việc vượt cận trên
vuot = (xong["thucte"] / xong["p90"]).where(xong["thucte"] > xong["p90"])
print("Thực tế / P90 ở các việc vượt:", vuot.dropna().round(2).tolist())
# Hit rate: 56% trên 9 việc đã xong (mục tiêu 80%)
# Thực tế / P90 ở các việc vượt: [1.33, 1.43, 1.33, 1.5]
```

Nếu nhật ký nằm trong cơ sở dữ liệu, cùng phép tính viết bằng SQL (chạy được trên SQLite):

```sql
SELECT ROUND(AVG(thucte BETWEEN p10 AND p90), 2) AS hit_rate,
       COUNT(*) AS so_viec
FROM log
WHERE thucte IS NOT NULL;
```

Trong dữ liệu giả định này, hit rate là 56%, thấp hơn nhiều so với 80%. Cả bốn việc trượt đều trượt về phía trên, với kết quả thực bằng 1,33–1,5 lần P90. Hai tín hiệu đó cho thấy khoảng vừa quá hẹp vừa lệch về phía lạc quan. Cách sửa đơn giản cho lần ước lượng sau là nới P90 khoảng 1,4 lần rồi đo lại. Chín việc còn quá ít để kết luận chắc; hệ số nới chỉ đáng tin khi nhật ký đủ dài.

<div class="callout callout-warning">
<p class="callout-title">Việc chưa xong cũng là dữ liệu</p>

Nếu chỉ tính những việc đã xong, hit rate và tỷ lệ "xong sớm" sẽ đẹp hơn thực tế, vì việc trễ nhất thường chính là việc còn dang dở. Hiện tượng này gọi là dữ liệu bị cắt (censoring). Một việc đã vượt P90 dù chưa xong thì chắc chắn đã trượt khoảng; hãy ghi nó là trượt thay vì bỏ ra khỏi bảng.

</div>

### Đừng nhầm với khoảng tin cậy thống kê
Chữ "confidence" có hai nghĩa khác hẳn nhau. Khoảng tin cậy thống kê (confidence interval) cho trung bình tổng thể, ví dụ $\bar{x} \pm t_{n-1,\alpha/2}\, s/\sqrt{n}$ với $s$ là độ lệch chuẩn mẫu, là một thủ tục tính từ dữ liệu mẫu: nếu lặp lại việc lấy mẫu nhiều lần, khoảng 95% số khoảng tính được sẽ chứa trung bình thật. Phần này có trong [bài về ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/). Mức tin cậy của một ước lượng dự án nói về một khoảng do con người đưa ra cho một việc cụ thể. Hit rate kéo nghĩa thứ hai về gần nghĩa thứ nhất: đo tần suất trúng thay vì tin cảm giác.

## 7. Thương lượng ước lượng mà vẫn giữ khách quan

### Bốn kỹ thuật và nguồn gốc
Khi PM và người làm việc (task expert) không đồng ý về một ước lượng, bốn kỹ thuật thường được khuyên dùng: nói "không" mà không cần nói thẳng chữ "không" (đưa ra điều kiện để có thể đồng ý); tập trung vào lợi ích, không vào lập trường; đưa ra phương án cùng có lợi; và dựa trên tiêu chí khách quan. Ba kỹ thuật sau gần trùng với các nguyên tắc của **thương lượng theo nguyên tắc** (principled negotiation) trong *Getting to Yes* của Fisher và Ury (1991). Bộ nguyên tắc ấy còn một ý nữa: tách con người khỏi vấn đề, tức xử lý cảm xúc và quan hệ riêng với nội dung đang bàn.

Ở đây cần nói rõ mục đích của thương lượng: hai bên cùng tìm một **ước lượng khách quan chung**, không phải bên nào thuyết phục được bên kia.

### Tiêu chí khách quan là cầu nối với dữ liệu
Trong bốn kỹ thuật, tiêu chí khách quan khớp nhất với mục tiêu ước lượng đúng. Với ước lượng thời gian, đó là thời gian thực tế của các việc tương tự đã ghi lại, hit rate của người hoặc nhóm ước lượng, và hệ số nới rút ra ở mục 6. Một câu như "lần trước việc tương tự mất 9 giờ trong khi khoảng của ta là 3–6 giờ" ít cảm tính hơn nhiều so với "chắc 5 giờ là đủ".

### Rút ngắn ước lượng hay cắt phạm vi?
Khi thương lượng, người ta hay hỏi "bạn chấp nhận bỏ bớt gì để làm nhanh hơn?". Câu hỏi này hợp lý, nhưng kết quả của nó là **thay đổi phạm vi**, không phải sửa ước lượng. Nếu buổi đào tạo ở mục 2 bỏ phần tổng kết để rút từ 6 xuống 5 giờ, đó là một buổi đào tạo khác với phạm vi khác. Lập luận của bài này, chưa phải kết luận từ một nghiên cứu cụ thể, là nên ghi rõ đây là quyết định về phạm vi, kèm ước lượng mới cho phạm vi mới. Nếu không, con số bị ép xuống trở thành mục tiêu và mất giá trị dự báo, còn nhật ký ở mục 6 sẽ ghi một việc "trượt khoảng" mà thật ra là đổi phạm vi.

Áp lực lên người ước lượng cũng cần dùng thận trọng. Jørgensen (2005) khuyên chỉ dùng cơ chế động viên khi nỗ lực thêm thật sự giúp đánh giá tốt hơn.

### Buffer và sự đồng cảm
Nên hỏi người làm đã cộng buffer cho nghỉ lễ, ốm đau hay việc chen ngang chưa. Đây chính là câu hỏi tách effort với duration ở mục 2. Thương lượng với sự đồng cảm (empathy) là hiểu vì sao người làm đưa ra con số đó, không phải chấp nhận mọi con số, vì chính người làm cũng thường cho khoảng quá hẹp (mục 6).

## 8. Checklist một trang
Quy trình dưới đây gom các mục trên thành một vòng lặp.

```mermaid
flowchart TB
    A[Tách effort và duration, ghi đơn vị] --> B[Hỏi P10, P50, P90 theo kiểu loại trừ]
    B --> C[Chọn phân phối, ghi giả định]
    C --> D[Mô phỏng Monte Carlo khi gộp nhiều việc]
    D --> E[Báo cáo P50 và P80]
    E --> F[Ghi thời gian thực tế, cả việc chưa xong]
    F --> G[Tính hit rate và hệ số nới]
    G --> B
```

1. **Ghi đơn vị** và tách effort (giờ công) với duration (thời gian lịch).
2. **Hỏi phân vị**, P10 và P90 hoặc P5 và P95, hỏi riêng cận dưới và cận trên theo kiểu loại trừ.
3. **PERT hay tam giác đều được**, miễn ghi rõ giả định; đuôi dài thì thử cả hai.
4. **Báo cáo P50 và P80**, không chỉ $E$, càng không chỉ $m$.
5. **Gộp nhiều việc bằng mô phỏng**, không cộng $E$ hay cộng $m$; chú ý điểm hội tụ.
6. **Ghi kết quả thực tế**, kể cả việc chưa xong; dùng hit rate làm mức tin cậy.
7. **Thương lượng bằng dữ liệu**; giảm phạm vi thì ghi là giảm phạm vi, kèm ước lượng mới.

**Bảng 2.** Lời khuyên phổ biến về ước lượng và đánh giá theo bằng chứng

| Lời khuyên phổ biến | Đánh giá | Cơ sở |
| --- | --- | --- |
| Hỏi ba điểm thay vì một điểm | giữ | ba ước lượng cho trung bình không thiên lệch (Moder & Rodgers, 1968) |
| PERT chính xác hơn tam giác trong hầu hết trường hợp | sửa: cả hai đều kém xấp xỉ dựa trên phân vị | Keefer & Bodily (1983); Johnson (1997) |
| $E$ là ước lượng cuối cùng, thực tế nhất | sửa: $E$ là kỳ vọng; báo cáo P50, P80 | mô phỏng mục 5 |
| Chia nhỏ việc rồi cộng các ước lượng | giữ để phát hiện việc bị sót; không đủ để khoảng rộng đúng mức | Connolly & Dean (1997) |
| Đã dùng ba điểm thì mức tin cậy cao | bỏ: thay bằng hit rate | Soll & Klayman (2004); Teigen & Jørgensen (2005) |
| Lấy trung bình phần trăm tự tin của nhóm | sửa: kết hợp qua thảo luận, kiểm bằng hit rate | Jørgensen (2005) |
| Chấm theo số lần đã làm việc tương tự | giữ, nâng cấp thành dữ liệu quá khứ | Jørgensen (2005) |
| Thương lượng dựa trên tiêu chí khách quan | giữ | Fisher & Ury (1991) |

## 9. Giới hạn và kết luận
Ước lượng ba điểm có ích thật. Nó buộc người ước lượng nói về độ bất định, và có bằng chứng rằng ba ước lượng cho trung bình ít thiên lệch hơn một ước lượng đơn (Moder & Rodgers, 1968). Nhưng giá trị thống kê của con số $E$ phụ thuộc vào giả định phân phối và vào chất lượng của $o$, $p$, mà hai thứ này thường là chỗ yếu nhất.

Bài có mấy giới hạn. Thứ nhất, ví dụ nhà hàng là kịch bản giả định; các con số chỉ minh hoạ phương pháp. Thứ hai, mô phỏng dùng phân phối giả định (PERT-beta và tam giác) và giả định các việc độc lập; kết quả cho thấy hệ quả của giả định, không kiểm chứng giả định. Thứ ba, phần lớn bằng chứng về quá tự tin đến từ ước lượng phần mềm và câu hỏi kiến thức chung; suy rộng sang công việc vận hành như đào tạo nhân viên nhà hàng cần thận trọng. Cuối cùng, đây là bài hướng dẫn phương pháp, không phải tổng quan hệ thống.

Còn một câu hỏi mở: AI tạo sinh có giúp ước lượng tốt hơn không? Đã có các thí nghiệm về tác động của AI tạo sinh lên năng suất lao động tri thức nói chung (Noy & Zhang, 2023; Dell'Acqua et al., 2023; Brynjolfsson et al., 2025), nhưng bài này chưa tìm thấy bằng chứng thực nghiệm đặc thù cho ước lượng lịch dự án. Con số do AI gợi ý vẫn cần đi qua cùng vòng hiệu chỉnh.

Việc làm được ngay từ dự án tới: hỏi P10 và P90 thay cho "nhanh nhất, chậm nhất", và mở một nhật ký để sau mười việc có hit rate đầu tiên. Con số đáng báo cáo là một xác suất; mức tin cậy đáng tin là hit rate đo được. Các bài trước trong loạt bàn những mảnh khác của cùng bức tranh: [nền tảng quản lý dự án](/blog/foundations-of-project-management/), [khởi động dự án](/blog/project-initiation-starting-a-successful-project/), [lập kế hoạch và planning fallacy](/blog/project-planning-putting-it-all-together/), [thực thi và theo dõi kế hoạch so với thực tế](/blog/project-execution-running-the-project/) (nơi dữ liệu hiệu chỉnh được thu thập) và [quản lý dự án Agile](/blog/agile-project-management/).

## Câu hỏi thường gặp

**Công thức PERT (o + 4m + p)/6 có nghĩa là gì?**
Đó là xấp xỉ giá trị kỳ vọng của thời gian công việc khi giả định thời gian theo một phân phối beta trên đoạn từ $o$ đến $p$, với $m$ là mode. Trọng số 4 kéo kỳ vọng về phía giá trị hay gặp nhất. Nó không phải mốc an toàn: trong ví dụ o = 4, m = 6, p = 48 giờ, xác suất xong trước $E$ chỉ khoảng 58%.

**Nên dùng công thức tam giác hay PERT?**
Bằng chứng không cho thấy PERT chính xác hơn trong đa số trường hợp; cả hai đều kém xấp xỉ dựa trên phân vị (Keefer & Bodily, 1983), và tam giác có thể thay beta trong phân tích rủi ro (Johnson, 1997). Việc quan trọng hơn là hỏi $o$, $p$ dưới dạng phân vị và hiệu chỉnh theo dữ liệu.

**PERT khác CPM thế nào?**
Hai phương pháp ra đời độc lập cùng thời. CPM coi thời gian mỗi việc là một con số tất định, còn PERT coi đó là biến ngẫu nhiên mô tả bằng ba điểm. Cách tìm đường găng dùng chung cho cả hai, có trong [bài về đường găng](/blog/project-planning-putting-it-all-together/).

**Làm sao tính xác suất hoàn thành dự án?**
Với một việc, dùng hàm phân phối tích luỹ của phân phối đã chọn. Với nhiều việc, nhất là khi có điểm hội tụ, chạy mô phỏng Monte Carlo như mục 5 rồi đọc phân vị của tổng thời gian.

## Tài liệu tham khảo
Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists: 50 essential concepts* (1st ed.). O'Reilly Media.

Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics, 140*(2), 889–942. https://doi.org/10.1093/qje/qjae044

Clark, C. E. (1962). Letter to the editor—The PERT model for the distribution of an activity time. *Operations Research, 10*(3), 405–406. https://doi.org/10.1287/opre.10.3.405

Connolly, T., & Dean, D. (1997). Decomposed versus holistic estimates of effort required for software writing tasks. *Management Science, 43*(7), 1029–1045. https://doi.org/10.1287/mnsc.43.7.1029

Dell'Acqua, F., McFowland, E., III, Mollick, E. R., Lifshitz-Assaf, H., Kellogg, K., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2023). *Navigating the jagged technological frontier: Field experimental evidence of the effects of artificial intelligence on knowledge worker productivity and quality* (SSRN Working Paper). https://doi.org/10.2139/ssrn.4573321

Fisher, R., & Ury, W. (1991). *Getting to yes: Negotiating agreement without giving in* (B. Patton, Ed.; 2nd ed.). Penguin Books.

Fulkerson, D. R. (1962). Expected critical path lengths in PERT networks. *Operations Research, 10*(6), 808–817. https://doi.org/10.1287/opre.10.6.808

Golenko-Ginzburg, D. (1988). On the distribution of activity time in PERT. *Journal of the Operational Research Society, 39*(8), 767–771. https://doi.org/10.1057/jors.1988.132

Grubbs, F. E. (1962). Letter to the editor—Attempts to validate certain PERT statistics or "picking on PERT". *Operations Research, 10*(6), 912–915. https://doi.org/10.1287/opre.10.6.912

Johnson, D. (1997). The triangular distribution as a proxy for the beta distribution in risk analysis. *Journal of the Royal Statistical Society: Series D (The Statistician), 46*(3), 387–398. https://doi.org/10.1111/1467-9884.00091

Jørgensen, M. (2005). Evidence-based guidelines for assessment of software development cost uncertainty. *IEEE Transactions on Software Engineering, 31*(11), 942–954. https://doi.org/10.1109/TSE.2005.128

Jørgensen, M., Teigen, K. H., & Moløkken, K. (2004). Better sure than safe? Over-confidence in judgement based software development effort prediction intervals. *Journal of Systems and Software, 70*(1–2), 79–93. https://doi.org/10.1016/S0164-1212(02)00160-7

Keefer, D. L., & Bodily, S. E. (1983). Three-point approximations for continuous random variables. *Management Science, 29*(5), 595–609. https://doi.org/10.1287/mnsc.29.5.595

Keefer, D. L., & Verdini, W. A. (1993). Better estimation of PERT activity time parameters. *Management Science, 39*(9), 1086–1091. https://doi.org/10.1287/mnsc.39.9.1086

MacCrimmon, K. R., & Ryavec, C. A. (1964). An analytical study of the PERT assumptions. *Operations Research, 12*(1), 16–37. https://doi.org/10.1287/opre.12.1.16

Malcolm, D. G., Roseboom, J. H., Clark, C. E., & Fazar, W. (1959). Application of a technique for research and development program evaluation. *Operations Research, 7*(5), 646–669. https://doi.org/10.1287/opre.7.5.646

Moder, J. J., & Rodgers, E. G. (1968). Judgment estimates of the moments of PERT type distributions. *Management Science, 15*(2), B76–B83. https://doi.org/10.1287/mnsc.15.2.B76

Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science, 381*(6654), 187–192. https://doi.org/10.1126/science.adh2586

Soll, J. B., & Klayman, J. (2004). Overconfidence in interval estimates. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 30*(2), 299–314. https://doi.org/10.1037/0278-7393.30.2.299

Teigen, K. H., & Jørgensen, M. (2005). When 90% confidence intervals are 50% certain: On the credibility of credible intervals. *Applied Cognitive Psychology, 19*(4), 455–475. https://doi.org/10.1002/acp.1085

Trietsch, D., Mazmanyan, L., Gevorgyan, L., & Baker, K. R. (2012). Modeling activity times by the Parkinson distribution with a lognormal core: Theory and validation. *European Journal of Operational Research, 216*(2), 386–396. https://doi.org/10.1016/j.ejor.2011.07.054

Van Slyke, R. M. (1963). Letter to the editor—Monte Carlo methods and the PERT problem. *Operations Research, 11*(5), 839–860. https://doi.org/10.1287/opre.11.5.839
