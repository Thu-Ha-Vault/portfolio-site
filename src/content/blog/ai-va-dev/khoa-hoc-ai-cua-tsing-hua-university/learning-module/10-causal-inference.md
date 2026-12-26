---
title: >-
  Suy luận nhân quả trong giáo dục: RCT, IV, DID, RD và PSM qua nghiên cứu kinh
  điển
type: article
tags:
  - article
  - ai-development
  - causal-inference
  - econometrics
  - economics-of-education
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: Projects/Portfolio Website/Bài viết/AI và DEV/BV - 10 - Causal Inference.md
url: /blog/causal-inference/
topic: ai-development
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 10
translationUrl: /en/blog/causal-inference/
translationTitle: >-
  Causal Inference in Education: RCT, IV, DID, RD and PSM Through Classic
  Studies
description: >-
  Hướng dẫn suy luận nhân quả cho nghiên cứu giáo dục: giả định, kiểm định, cạm
  bẫy của RCT, IV, DID, RD, PSM qua nghiên cứu kinh điển, kèm mã Python.
isIndex: false
---
Suy luận nhân quả (causal inference) là bộ thiết kế nghiên cứu giúp tách tác động thật của một can thiệp giáo dục khỏi phần chênh lệch do chọn lọc, vì với mỗi học sinh chỉ quan sát được một trong hai kết quả tiềm năng. Năm họ phương pháp chính là thử nghiệm ngẫu nhiên có đối chứng (RCT), biến công cụ (IV), sai phân trong sai phân (DID), hồi quy gián đoạn (RD) và nhóm dựa trên biến quan sát được (phân tầng, PSM, IPW, AIPW); chúng khác nhau ở nguồn biến thiên ngoại sinh và ở giả định không kiểm định được mà mỗi phương pháp phải chấp nhận. Ba con số từ chính các nghiên cứu kinh điển cho thấy giới hạn đó: chênh lệch học vấn theo quý sinh trong nghiên cứu của Angrist và Krueger chỉ khoảng 0,1 năm học; ước lượng DID của Dynarski là 0,182 (SE 0,096), chỉ có ý nghĩa ở mức 10%; còn hiệu ứng sĩ số lớp theo quy tắc Maimonides không tái hiện được trên dữ liệu Israel 2002–2011. Bài dành cho học viên cao học viết luận văn định lượng, người đánh giá chính sách giáo dục và data analyst đã quen hồi quy OLS, kèm bảng giả định, mô phỏng và mã Python chạy được.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Chênh lệch trung bình giữa hai nhóm = tác động trên nhóm được can thiệp + chệch do chọn lọc; mọi thiết kế nhân quả đều tìm cách triệt tiêu số hạng thứ hai.
- Không phương pháp nào là "tiêu chuẩn vàng" tuyệt đối: mỗi thiết kế đổi một giả định không kiểm được lấy một giả định khác.
- IV và RD thường chỉ ước lượng tác động cục bộ (LATE), không phải tác động trung bình cho toàn dân.
- Chẩn đoán bắt buộc: F của first stage, xu hướng trước can thiệp, mật độ biến chạy, cân bằng hiệp biến, độ nhạy với biến ẩn.
- Cuối bài có checklist 12 câu để tự rà một nghiên cứu trước khi viết chữ "tác động".

</div>

## 1. Suy luận nhân quả là gì: vì sao chênh lệch trung bình chưa phải là tác động

Học sinh trường chất lượng cao thường có điểm cao hơn học sinh trường thường. Câu hỏi chính sách không phải là "chênh bao nhiêu" mà là "bao nhiêu phần của khoảng chênh đó là nhờ trường". Lấy ví dụ một học sinh từ vùng nông thôn được nhận vào một trường đô thị tốt. Dữ liệu cho biết điểm của em sau ba năm học ở trường mới, nhưng không bao giờ quan sát được điểm của chính em nếu em ở lại trường cũ. Kết quả không quan sát được đó gọi là phản thực tế (counterfactual). Holland (1986) gọi việc không thể quan sát cả hai kết quả trên cùng một cá nhân là vấn đề cơ bản của suy luận nhân quả (fundamental problem of causal inference).

Vì không có phản thực tế của từng người, nghiên cứu phải so sánh trung bình giữa các nhóm. Angrist và Pischke (2009) viết phép so sánh này thành một đẳng thức đơn giản:

$$E[Y_i \mid D_i=1] - E[Y_i \mid D_i=0] = \underbrace{E[Y_{1i} - Y_{0i} \mid D_i=1]}_{\text{ATT}} + \underbrace{E[Y_{0i} \mid D_i=1] - E[Y_{0i} \mid D_i=0]}_{\text{chệch do chọn lọc}}$$

Vế trái là thứ tính được từ dữ liệu. Số hạng đầu ở vế phải là tác động trung bình trên những người được can thiệp (ATT). Số hạng thứ hai là chệch do chọn lọc (selection bias): khác biệt giữa hai nhóm *ngay cả khi không ai được can thiệp*. Với ví dụ trường học, gia đình có điều kiện vừa dễ đưa con vào trường tốt, vừa đầu tư nhiều hơn cho việc học ở nhà. Khi đó $E[Y_{0i} \mid D_i=1] > E[Y_{0i} \mid D_i=0]$, chệch do chọn lọc dương, và chênh lệch thô phóng đại tác động của trường.

Trong ngôn ngữ hồi quy, đây là chệch do bỏ sót biến (omitted variable bias, OVB). Giả sử lương phụ thuộc vào học vấn và năng lực, nhưng năng lực không đo được nên nằm trong sai số. Hệ số OLS của học vấn khi đó hội tụ về $\beta + \text{Cov}(X, \varepsilon)/\text{Var}(X)$, tức tác động thật cộng thêm một phần do năng lực tương quan với học vấn. Sơ đồ nhân quả có hướng (DAG) dưới đây, theo cách ký hiệu của Pearl (2000), cho thấy cấu trúc đó: năng lực là một "cửa sau" (backdoor path) nối học vấn với lương.

```mermaid
flowchart TB
    A["Năng lực (không quan sát được)"] --> S["Học vấn"]
    A --> W["Lương"]
    S --> W
```

Từ thập niên 1990, kinh tế học thực nghiệm chuyển trọng tâm từ kỹ thuật ước lượng sang thiết kế nghiên cứu. Angrist và Pischke (2010) gọi đó là cuộc "cách mạng độ tin cậy" (credibility revolution): một ước lượng đáng tin vì nguồn biến thiên của nó gần với thí nghiệm, không phải vì mô hình có nhiều biến kiểm soát. Còn một ranh giới nữa, giữa dự báo và can thiệp. Bài toán dự báo, như các mô hình [khai phá dữ liệu](/blog/data-mining/), hỏi "điều gì sẽ xảy ra"; tương quan ổn định là đủ dùng. Bài toán can thiệp hỏi "điều gì sẽ xảy ra nếu thay đổi X"; câu hỏi này đòi hỏi biết được phần biến thiên nào của X là ngoại sinh.

## 2. Khung chung: potential outcomes, ATE/ATT/LATE và bảng giả định

### 2.1. Kết quả tiềm năng

Khung kết quả tiềm năng (potential outcomes) của Rubin (1974) gán cho mỗi cá nhân $i$ hai kết quả: $Y_{1i}$ nếu được can thiệp và $Y_{0i}$ nếu không. Gọi $D_i \in \{0, 1\}$ là trạng thái can thiệp, kết quả quan sát được là

$$Y_i = Y_{0i} + (Y_{1i} - Y_{0i})\,D_i .$$

Tác động cá nhân $Y_{1i} - Y_{0i}$ không bao giờ quan sát được, nên mọi phương pháp đều nhắm tới một trung bình nào đó của nó.

### 2.2. Ba tham số: ATE, ATT và LATE

- **ATE** (average treatment effect): $E[Y_{1i} - Y_{0i}]$ trên toàn tổng thể.
- **ATT** (average treatment effect on the treated): trung bình trên những người thực sự được can thiệp.
- **LATE** (local average treatment effect): trung bình trên nhóm tuân thủ (compliers), tức những người thay đổi trạng thái can thiệp vì công cụ. Imbens và Angrist (1994) chỉ ra IV ước lượng tham số này khi có thêm giả định đơn điệu (monotonicity): công cụ không đẩy ai theo chiều ngược lại.

Ba tham số trùng nhau khi tác động như nhau cho mọi người, hoặc khi RCT hoàn hảo với tuân thủ đầy đủ (lúc đó ATE = ATT). Khi tác động khác nhau giữa các cá nhân, chọn phương pháp cũng là chọn tham số. Một nghiên cứu IV có thể đúng hoàn toàn về mặt nhận diện nhưng chỉ nói về nhóm compliers, và nhóm này có thể rất khác người mà chính sách định nhắm tới.

### 2.3. SUTVA và spillover

Khung trên ngầm giả định SUTVA (stable unit treatment value assumption): kết quả của một học sinh chỉ phụ thuộc vào can thiệp của chính em. Trong trường học, giả định này dễ vỡ. Nếu học sinh nhóm can thiệp chia sẻ phần mềm học tập cho bạn cùng lớp ở nhóm đối chứng, nhóm đối chứng cũng được hưởng một phần can thiệp và chênh lệch giữa hai nhóm đánh giá thấp tác động. Cách xử lý thường gặp là ngẫu nhiên hoá ở cấp lớp hoặc trường thay vì cấp học sinh, đổi lại phải chấp nhận các vấn đề của thiết kế cụm ở mục 3.

### 2.4. Bảng giả định của năm phương pháp

Bảng 1 là xương sống của bài. Mỗi dòng là một họ phương pháp; cột "kiểm được" liệt kê những gì dữ liệu cho phép kiểm tra, cột "chỉ biện luận được" là giả định phải dựa vào hiểu biết về bối cảnh.

**Bảng 1. Năm họ phương pháp nhân quả theo nguồn biến thiên và giả định (tự tổng hợp từ Imbens & Wooldridge, 2009; Angrist & Pischke, 2009)**

| Phương pháp | Nguồn biến thiên | Giả định chỉ biện luận được | Phần kiểm được bằng dữ liệu | Tham số | Nghiên cứu gốc trong bài |
|---|---|---|---|---|---|
| RCT | Bốc thăm | Không có spillover, không mất mẫu có chọn lọc | Cân bằng hiệp biến, tỷ lệ tuân thủ | ATE (ITT khi không tuân thủ) | Krueger (1999); Angrist và cs. (2009) |
| IV | Công cụ tác động lên can thiệp | Exclusion restriction, monotonicity | First stage (F, partial R²), placebo | LATE | Angrist & Krueger (1991) |
| DID | Chính sách thay đổi theo thời gian ở một nhóm | Xu hướng song song sau can thiệp | Xu hướng trước can thiệp, event study | ATT | Dynarski (2003); Gruber (1994) |
| RD | Ngưỡng của biến chạy | Không có thay đổi nào khác tại ngưỡng | Mật độ biến chạy, liên tục của hiệp biến | Tác động cục bộ tại ngưỡng | Angrist & Lavy (1999) |
| Phân tầng, PSM, IPW, AIPW | Biến quan sát được | Unconfoundedness (không có biến ẩn gây nhiễu) | Overlap, cân bằng sau ghép | ATE hoặc ATT | Rosenbaum & Rubin (1983) |

<div class="callout callout-warning">
<p class="callout-title">Biến kiểm soát tốt và biến kiểm soát xấu</p>

Chỉ kiểm soát những biến được xác định *trước* can thiệp. Một biến chịu ảnh hưởng của can thiệp, như nghề nghiệp hay chức vụ khi nghiên cứu tác động của học vấn lên lương, là "biến kiểm soát xấu" (bad control). Trong DAG, nếu nghề nghiệp chịu tác động của cả học vấn lẫn năng lực, đưa nó vào hồi quy là điều kiện trên một collider: nó mở ra một đường liên hệ giả giữa học vấn và năng lực, và tạo chệch ngay cả khi ban đầu không có (Pearl, 2000). Kiểm soát nhiều hơn không phải lúc nào cũng an toàn hơn.

</div>

## 3. RCT: chuẩn tham chiếu và các vết nứt ngoài thực địa

### 3.1. Vì sao bốc thăm hiệu quả

Khi can thiệp được phân bổ ngẫu nhiên, $D_i$ độc lập với $(Y_{1i}, Y_{0i})$. Số hạng chệch do chọn lọc trong đẳng thức ở mục 1 bằng 0, và chênh lệch trung bình giữa hai nhóm ước lượng đúng tác động (Angrist & Pischke, 2009). Thêm hiệp biến đo trước can thiệp vào hồi quy không làm đổi kỳ vọng của hệ số can thiệp nhưng làm nhỏ phương sai phần dư, nên sai số chuẩn giảm. Trong giáo dục, điểm kiểm tra đầu kỳ (pretest) thường là hiệp biến mạnh nhất. Hiệp biến đo *sau* bốc thăm thì không được đưa vào, vì lý do của hộp "biến kiểm soát xấu" ở trên.

Tennessee STAR là ví dụ kinh điển. Từ năm học 1985–1986, khoảng 11.600 học sinh mẫu giáo và giáo viên được phân ngẫu nhiên vào ba loại lớp: lớp nhỏ, lớp thường, và lớp thường có trợ giảng (Krueger, 1999). Thực tế ngoài thực địa không sạch như trên giấy: một số học sinh chuyển lớp sau khi bốc thăm, nên phân tích dựa vào lớp được phân ban đầu thay vì lớp học sinh thực sự ngồi.

### 3.2. Khi người tham gia không tuân thủ: ITT và ước lượng Wald

Phần lớn thí nghiệm giáo dục chỉ *mời* tham gia. Một số người được mời không đến (no-show), một số người ở nhóm đối chứng tìm được cách tham gia. So sánh theo nhóm được phân (intention-to-treat, ITT) vẫn giữ nguyên lợi ích của bốc thăm, nhưng đo tác động của *lời mời*, không phải của chương trình. Bloom (1984) đề xuất chia ITT cho chênh lệch tỷ lệ thực sự tham gia giữa hai nhóm:

$$\text{Wald} = \frac{E[Y \mid Z=1] - E[Y \mid Z=0]}{E[D \mid Z=1] - E[D \mid Z=0]},$$

trong đó $Z$ là phân bổ ngẫu nhiên và $D$ là việc thực nhận can thiệp. Angrist, Imbens và Rubin (1996) cho thấy đây chính là một ước lượng IV, với bốc thăm là công cụ, và nó đo tác động trên nhóm compliers.

```mermaid
flowchart TB
    Z["Phân bổ ngẫu nhiên Z"] --> C["Compliers: tham gia khi được mời"]
    Z --> AT["Always-takers: luôn tham gia"]
    Z --> NT["Never-takers: không bao giờ tham gia"]
    C --> E["Wald = ITT / chênh lệch tỷ lệ tham gia = tác động trên compliers"]
```

Student Achievement and Retention Project của Angrist, Lang và Oreopoulos (2009) minh hoạ cả hai lớp vấn đề. Sinh viên năm nhất ở một trường đại học Canada được phân ngẫu nhiên vào nhóm dịch vụ hỗ trợ học tập, nhóm tiền thưởng theo điểm, nhóm kết hợp cả hai, hoặc nhóm đối chứng. Gói kết hợp nâng điểm và tình trạng học tập của nữ sinh, nhưng không có tác động với nam sinh (Angrist et al., 2009). Vì sinh viên được *mời* dùng dịch vụ chứ không bị bắt buộc, cần tách rõ tác động của việc được mời và tác động của việc thực sự tham gia. Dù tên viết tắt dễ nhầm, đây là dự án khác với thí nghiệm Tennessee STAR về sĩ số lớp.

### 3.3. Thử nghiệm ngẫu nhiên theo cụm

Can thiệp giáo dục thường được phân theo lớp hay trường. Học sinh cùng lớp giống nhau hơn học sinh khác lớp, đo bằng hệ số tương quan nội cụm (intraclass correlation, ICC, ký hiệu $\rho$). Nếu bỏ qua cấu trúc này, OLS đánh giá thấp sai số chuẩn (Moulton, 1986). Mức phóng đại phương sai, gọi là design effect, với cụm cỡ $m$:

$$\text{DE} = 1 + (m - 1)\rho .$$

**Bảng 2. Design effect với lớp 30 học sinh (minh hoạ số học, tự tính)**

| ICC ($\rho$) | Design effect | Sai số chuẩn phóng đại | 1.000 học sinh tương đương |
|---|---|---|---|
| 0,05 | 2,45 | 1,57 lần | ≈ 408 quan sát độc lập |
| 0,10 | 3,90 | 1,97 lần | ≈ 256 quan sát độc lập |
| 0,20 | 6,80 | 2,61 lần | ≈ 147 quan sát độc lập |

Bảng cho thấy hệ quả thực tế: với ICC chỉ 0,10, một nghìn học sinh trong 33 lớp chứa lượng thông tin của khoảng 256 học sinh độc lập. Raudenbush (1997) chỉ ra công suất của thử nghiệm cụm phụ thuộc chủ yếu vào số cụm, nên tăng số trường thường có lợi hơn tăng số học sinh mỗi trường. Để lập kế hoạch, giá trị ICC nên lấy từ tổng hợp thực nghiệm như của Hedges và Hedberg (2007) cho thành tích học tập, thay vì đoán.

Thử nghiệm Success for All là một cluster RCT quy mô lớn. Năm đầu, 41 trường được bốc thăm; tác động cấp trường gần 1/4 độ lệch chuẩn trên bài kiểm tra Word Attack, không có khác biệt ở ba thước đo đọc còn lại (Borman et al., 2005). Kết quả cuối kỳ, với mẫu nằm trong 35 trường, cho tác động lên tới khoảng 1/3 độ lệch chuẩn (Borman et al., 2007).

### 3.4. Các mối đe doạ

Ngoài không tuân thủ và cụm, RCT giáo dục còn gặp spillover giữa nhóm; hiệu ứng Hawthorne (nhóm can thiệp thay đổi hành vi vì biết đang được quan sát); hiệu ứng John Henry (nhóm đối chứng cố gắng hơn để "không thua"); crossover (học sinh chuyển nhóm); mất mẫu khác nhau giữa hai nhóm; giới hạn đạo đức khi can thiệp có thể gây hại; và chi phí. Những giới hạn này là lý do các phương pháp ở mục 4–7 tồn tại. Người quen A/B testing trong [đo lường marketing](/blog/assess-for-success-marketing-analytics-and-measurement/) sẽ nhận ra cùng logic, chỉ khác là trong giáo dục đơn vị bốc thăm thường là lớp hay trường chứ không phải từng người dùng. Các thử nghiệm EdTech, như hệ thống [gia sư thông minh](/blog/artificial-intelligence-in-education/), cũng nên được đọc qua đúng những câu hỏi này: ai được bốc thăm, ai thực sự dùng sản phẩm, và sai số chuẩn có tính đến cụm không.

## 4. Biến công cụ: Angrist & Krueger (1991) và bài học công cụ yếu

### 4.1. Hai điều kiện của một công cụ

Biến công cụ $Z$ phải thoả hai điều kiện. Thứ nhất, liên quan (relevance): $Z$ tác động lên biến nội sinh $X$; điều kiện này kiểm được bằng hồi quy giai đoạn đầu (first stage). Thứ hai, loại trừ (exclusion restriction): $Z$ chỉ tác động lên kết quả $Y$ thông qua $X$ và không tương quan với sai số. Khi số công cụ bằng số biến nội sinh, điều kiện thứ hai không kiểm định được; nó chỉ có thể được biện luận bằng hiểu biết về bối cảnh và các kiểm tra gián tiếp.

### 4.2. Thiết kế quý sinh

Angrist và Krueger (1991) khai thác một chi tiết hành chính. Ở Mỹ, trẻ vào lớp 1 theo năm dương lịch của ngày sinh, còn luật bắt buộc đi học cho phép bỏ học khi đủ một độ tuổi nhất định. Người sinh đầu năm vào học muộn hơn so với tuổi, nên khi đủ tuổi được bỏ học họ đã học ít hơn một chút. Quý sinh vì vậy tác động lên số năm đi học, và nếu bản thân quý sinh không ảnh hưởng thu nhập theo kênh khác, nó là một công cụ cho học vấn.

**Bảng 3. Ước lượng Wald theo quý sinh: người sinh quý 1 so với quý 2–4 (Angrist & Krueger, 1991, Bảng III)**

| Mẫu | Chênh lệch học vấn (năm) | Wald (lợi suất) | OLS | N |
|---|---|---|---|---|
| Nam sinh 1920–1929, Điều tra dân số 1970 | −0,1256 (0,0155) | 0,0715 (0,0219) | 0,0801 (0,0004) | 247.199 |
| Nam sinh 1930–1939, Điều tra dân số 1980 | −0,1088 (0,0132) | 0,1020 (0,0239) | 0,0709 (0,0003) | 327.509 |

*Ghi chú: sai số chuẩn trong ngoặc. Wald = chênh lệch log lương tuần chia chênh lệch số năm học.*

Có ba chỗ đáng đọc kỹ trong bảng. Thứ nhất, first stage rất nhỏ: người sinh quý 1 chỉ học ít hơn khoảng 0,1 năm, chưa tới hai tháng học. Thứ hai, cái giá của IV là độ chính xác: sai số chuẩn của Wald lớn gấp khoảng 55–80 lần OLS dù cỡ mẫu hơn hai trăm nghìn người. Thứ ba, IV không phải lúc nào cũng lớn hơn OLS: ở cohort 1930–1939 Wald lớn hơn OLS, nhưng ở cohort 1920–1929 thì nhỏ hơn. Không có quy luật chung "2SLS ≥ OLS"; chiều chênh lệch phụ thuộc vào cấu trúc chệch và vào việc compliers là ai.

### 4.3. Kiểm tra gián tiếp cho exclusion restriction

Exclusion restriction không kiểm định được trực tiếp, nhưng có thể kiểm tra một hệ quả của nó. Người tốt nghiệp đại học không bị luật bắt buộc đi học ràng buộc. Nếu quý sinh chỉ tác động lên thu nhập qua kênh học vấn bắt buộc, thì trong nhóm này quý sinh không được liên quan đến thu nhập. Angrist và Krueger (1991) không tìm thấy quan hệ giữa mùa sinh và thu nhập ở người tốt nghiệp đại học. Đây là dạng kiểm tra placebo mẫu mực: tìm một nhóm mà kênh tác động bị "tắt", rồi xem công cụ có còn tương quan với kết quả không.

### 4.4. IV ước lượng tác động cho ai

Theo khung LATE (Imbens & Angrist, 1994; Angrist et al., 1996), IV quý sinh đo lợi suất giáo dục của những người *bị luật giữ lại trường thêm một thời gian*, tức nhóm có ý định rời trường sớm. Đó không phải lợi suất của mọi người lao động, cũng không phải của người học đại học. Khi so sánh với OLS, cần nhớ hai con số đang nói về hai tổng thể khác nhau. Phần lý thuyết về lợi suất giáo dục (vốn con người hay tín hiệu) nằm ở bài [kinh tế học giáo dục](/blog/economics-of-education/); ở đây quý sinh chỉ là một ca kỹ thuật.

### 4.5. Công cụ yếu và tiến hoá của chẩn đoán

Bound, Jaeger và Baker (1993, 1995) chỉ ra một vấn đề nghiêm trọng: khi công cụ giải thích rất ít biến thiên của biến nội sinh, chỉ một tương quan nhẹ giữa công cụ và sai số cũng đủ làm IV bất nhất; trong mẫu hữu hạn, ước lượng IV chệch về phía OLS. Quý sinh vì vậy vừa là một thiết kế khéo, vừa thành ví dụ kinh điển về công cụ yếu. Nhóm tác giả áp phê bình này vào chính nghiên cứu quý sinh, nhất là các đặc tả dùng hàng chục tương tác quý sinh × năm sinh, và khuyến nghị luôn báo cáo partial R² và F của first stage.

Hình 1 tái hiện hiện tượng này bằng mô phỏng (dữ liệu giả lập, không phải dữ liệu của bài báo gốc). Lợi suất thật được đặt là 0,10; năng lực ẩn làm OLS chệch lên khoảng 0,23. Với một công cụ mạnh, 2SLS dao động quanh giá trị thật. Với một công cụ yếu, phân phối của 2SLS rất rộng (khoảng 90% số lần lặp nằm giữa −2,3 và 3,0). Với 30 công cụ yếu, trong đó 29 công cụ hoàn toàn là nhiễu, trung vị của 2SLS là 0,226, gần như trùng OLS.

![Mô phỏng 2.000 lần, mỗi lần n = 2.000: phân phối của OLS và 2SLS với công cụ mạnh, một công cụ yếu và 30 công cụ yếu (dữ liệu giả lập, seed 2026)](/vault-assets/bv-10-causal-inference-1-7f9fe372.webp)
*Hình 1. Mô phỏng 2.000 lần, mỗi lần n = 2.000: phân phối của OLS và 2SLS với công cụ mạnh, một công cụ yếu và 30 công cụ yếu (dữ liệu giả lập, seed 2026).*

Thực hành chẩn đoán đã thay đổi qua ba giai đoạn. Staiger và Stock (1997) đưa ra quy tắc kinh nghiệm F > 10 cho first stage. Stock và Yogo (2005) xây bảng giá trị tới hạn theo mức chệch hoặc mức méo kích thước kiểm định chấp nhận được. Andrews, Stock và Sun (2019) tổng quan thực hành hiện đại và khuyến nghị dùng suy luận vững với công cụ yếu (weak-IV-robust), như khoảng tin cậy Anderson–Rubin, thay vì chỉ sàng lọc bằng F. Lee và cộng sự (2022) chỉ ra kiểm định t 2SLS thông thường bị méo ngay cả khi F vượt 10 và đề xuất điều chỉnh theo F của first stage (thủ tục tF); áp vào 61 bài đăng trên *American Economic Review*, với 1/4 số đặc tả, sai số chuẩn đã hiệu chỉnh lớn hơn sai số 2SLS thông thường ít nhất 49% ở mức ý nghĩa 5% và ít nhất 136% ở mức 1%.

Một báo cáo IV tối thiểu hiện nay gồm: hệ số first stage và F hiệu quả; ước lượng 2SLS kèm khoảng tin cậy vững với công cụ yếu; và so sánh với LIML khi có nhiều công cụ.

### 4.6. Nhiều công cụ, kiểm định overidentification và kiểm định nội sinh

Dee (2004) nghiên cứu lợi ích công dân của giáo dục bằng hai nguồn biến thiên: mức sẵn có của các trường cao đẳng cộng đồng (junior/community college) và thay đổi trong luật lao động trẻ em, và thấy học vấn có tác động lớn, có ý nghĩa lên việc đi bầu. Khi số công cụ nhiều hơn số biến nội sinh, có thể chạy kiểm định Hansen J. Nhưng cần đọc đúng: bác bỏ giả thuyết chỉ cho biết *ít nhất một* công cụ không hợp lệ, không nói đó là công cụ nào; không bác bỏ cũng không chứng minh tất cả đều hợp lệ, vì các công cụ có thể cùng chệch theo một hướng.

Kiểm định nội sinh Durbin–Wu–Hausman so sánh OLS với IV. Giả thuyết được viết trên tham số: $H_0: \text{plim}\,\hat\beta_{OLS} = \text{plim}\,\hat\beta_{IV}$, không viết trên hai con số ước lượng. Không bác bỏ $H_0$ không có nghĩa là $X$ ngoại sinh; với công cụ yếu, kiểm định này có công suất thấp.

<div class="callout callout-warning">
<p class="callout-title">Cạm bẫy 2SLS thủ công</p>

Chạy hai lần OLS bằng tay (hồi quy $X$ theo $Z$, lấy $\hat X$, rồi hồi quy $Y$ theo $\hat X$) cho hệ số đúng nhưng sai số chuẩn sai, vì phần dư ở bước hai được tính với $\hat X$ thay cho $X$ (Angrist & Pischke, 2009). Nên dùng lệnh chuyên dụng: `ivregress 2sls` trong Stata, `fixest::feols()` hoặc `ivreg::ivreg()` trong R, hay hàm 2SLS ở mục 8.

</div>

## 5. Sai phân trong sai phân: từ bảng 2×2 của Dynarski đến staggered DID

### 5.1. Bảng 2×2

Năm 1982, Quốc hội Mỹ bãi bỏ Social Security Student Benefit (SSSB), khoản trợ cấp cho con của người hưởng an sinh xã hội đã mất, nghỉ hưu hoặc khuyết tật khi các em học đại học. Dynarski dùng việc cha đã mất làm biến đại diện cho tư cách hưởng trợ cấp, và so sánh trước với sau khi bãi bỏ.

**Bảng 4. Tỷ lệ vào đại học trước 23 tuổi (Dynarski, 2001, Bảng 1–2)**

| Nhóm | Học sinh năm cuối 1979–1981 (còn trợ cấp) | 1982–1983 (đã bãi bỏ) | Chênh lệch |
|---|---|---|---|
| Cha đã mất | 0,560 | 0,352 | −0,208 |
| Cha còn sống | 0,502 | 0,476 | −0,026 |
| **Sai phân trong sai phân** | | | **−0,182** |

Ước lượng DID cho tác động của trợ cấp là 0,182 với sai số chuẩn 0,096 (N = 3.986, có trọng số mẫu NLSY); thêm hiệp biến cho 0,219 (SE 0,102) (Dynarski, 2001). Với t ≈ 1,9, kết quả chính chỉ có ý nghĩa ở mức 10%. Đó vẫn là bằng chứng có giá trị, nhưng nên mô tả đúng mức chắc chắn.

```python
# Bảng 2×2 của Dynarski (2001): tỷ lệ vào đại học trước 23 tuổi
bang = {("cha_mat", "truoc"): 0.560, ("cha_mat", "sau"): 0.352,
        ("cha_song", "truoc"): 0.502, ("cha_song", "sau"): 0.476}
did = (bang[("cha_mat", "sau")] - bang[("cha_mat", "truoc")]) \
    - (bang[("cha_song", "sau")] - bang[("cha_song", "truoc")])
print(f"DID = {did:.3f}")            # -0.182: mất trợ cấp làm giảm tỷ lệ vào đại học
print(f"t ≈ {0.182 / 0.096:.2f}")     # SE = 0,096 → chỉ có ý nghĩa ở mức 10%

# DDD của Gruber (1994), log lương giờ
dd_can_thiep, dd_doi_chung = -0.062, -0.008
print(f"DDD = {dd_can_thiep - dd_doi_chung:.3f}")   # -0.054

# Design effect của thiết kế cụm: m học sinh mỗi lớp, ICC = rho
def design_effect(m, rho):
    return 1 + (m - 1) * rho
for rho in (0.05, 0.10, 0.20):
    de = design_effect(30, rho)
    print(f"rho={rho:.2f}: DE={de:.2f}, SE phóng đại {de ** 0.5:.2f} lần, "
          f"1.000 học sinh ≈ {1000 / de:.0f} quan sát độc lập")
```

Khi quy ra đơn vị chính sách, bản working paper 2001 (đô la năm 2000) cho khoảng 3,6 điểm phần trăm xác suất vào đại học cho mỗi $1.000 trợ cấp; trợ cấp trung bình cho con của người đã mất là $6.700 năm 1980 (Dynarski, 2001). Bản đăng trên *American Economic Review* (đô la năm 1998) ghi khoảng 4 điểm phần trăm xác suất vào đại học và 0,16 năm học vấn tăng thêm cho mỗi $1.000 (Dynarski, 2003). Con số 0,16 ở đây là *số năm học*, không phải hệ số DID. Khi trích, nên nói rõ dùng phiên bản nào và đơn vị nào.

### 5.2. Giả định và ba cách kiểm tra

DID dựa trên ba giả định: cú sốc chính sách ngoại sinh với kết quả; không có cú sốc nào khác xảy ra đồng thời và chỉ tác động lên một nhóm; và xu hướng song song (parallel trends), tức nếu không có chính sách, hai nhóm sẽ thay đổi như nhau. Giả định cuối nói về phản thực tế *sau* can thiệp nên không kiểm định được trực tiếp. Có ba cách kiểm tra gián tiếp: vẽ xu hướng của hai nhóm trong nhiều kỳ trước can thiệp; chạy event study với các biến trễ và biến dẫn (leads) để xem hệ số trước can thiệp có gần 0 không; và chạy placebo với các biến không thể bị chính sách tác động.

Event study đặc biệt hữu ích khi chính sách được áp dụng vào các thời điểm khác nhau. Autor (2003) nghiên cứu việc tòa án các bang Mỹ lần lượt công nhận ngoại lệ đối với nguyên tắc sa thải tuỳ ý (employment at will), và đóng góp của thay đổi này vào sự tăng trưởng lao động thuê ngoài. Thời điểm áp dụng so le giữa các bang cho phép vẽ tác động theo từng năm trước và sau khi ngoại lệ có hiệu lực.

Về sai số chuẩn, Bertrand, Duflo và Mullainathan (2004) chỉ ra phần lớn nghiên cứu DID dùng chuỗi dữ liệu nhiều năm với kết quả tự tương quan nhưng bỏ qua chệch của sai số chuẩn thông thường, dẫn tới bác bỏ giả thuyết không quá thường xuyên. Cách xử lý tối thiểu là phân cụm sai số chuẩn theo đơn vị áp dụng chính sách (bang, tỉnh, trường).

### 5.3. Staggered DID: khi TWFE không còn đọc được như tác động

Thực hành phổ biến trong nhiều năm là ước lượng mô hình hiệu ứng cố định hai chiều (two-way fixed effects, TWFE): $Y_{it} = \alpha_i + \lambda_t + \delta D_{it} + \varepsilon_{it}$. Goodman-Bacon (2021) chỉ ra khi thời điểm can thiệp so le, $\hat\delta$ là trung bình có trọng số của mọi so sánh 2×2 trong dữ liệu, kể cả so sánh dùng nhóm *đã* được can thiệp làm nhóm đối chứng. Muốn đọc $\hat\delta$ như tác động nhân quả, cần cả xu hướng song song lẫn tác động không đổi theo thời gian. Khi tác động tăng dần, các so sánh "đã can thiệp làm đối chứng" có thể kéo ước lượng lệch mạnh, thậm chí đổi dấu.

Hình 2 minh hoạ bằng mô phỏng. Hai nhóm đơn vị bắt đầu can thiệp ở kỳ 3 và kỳ 7, tác động tăng thêm 0,5 mỗi kỳ. ATT trung bình thật là 1,92, nhưng TWFE tĩnh cho −0,14. Ước lượng theo nhóm–thời điểm, chỉ dùng các đơn vị *chưa* được can thiệp làm đối chứng theo tinh thần Callaway và Sant'Anna (2021), bám sát đường tác động thật.

![Mô phỏng 400 đơn vị, 10 kỳ, hai nhóm can thiệp ở kỳ 3 và kỳ 7, không có nhóm không bao giờ can thiệp (seed 7)](/vault-assets/bv-10-causal-inference-2-9fee7428.webp)
*Hình 2. Mô phỏng 400 đơn vị, 10 kỳ, hai nhóm can thiệp ở kỳ 3 và kỳ 7, không có nhóm không bao giờ can thiệp (seed 7). TWFE tĩnh cho dấu sai dù mọi tác động thật đều dương.*

Các ước lượng thay thế đã có sẵn trong phần mềm: Callaway và Sant'Anna (2021) tính tác động theo nhóm–thời điểm rồi gộp lại; Sun và Abraham (2021) sửa event study khi tác động khác nhau giữa các nhóm; de Chaisemartin và D'Haultfœuille (2020) đề xuất ước lượng dựa trên các thay đổi trạng thái. Roth và cộng sự (2023) tổng hợp toàn bộ dòng tài liệu này, còn Rambachan và Roth (2023) đề xuất phân tích độ nhạy khi xu hướng song song chỉ đúng gần đúng.

### 5.4. DDD: thêm một chiều so sánh

Gruber (1994) nghiên cứu ai chịu chi phí khi các bang bắt buộc bảo hiểm y tế chi trả đầy đủ cho thai sản. Nhóm can thiệp là phụ nữ đã kết hôn 20–40 tuổi; nhóm đối chứng là người trên 40 tuổi và nam độc thân 20–40 tuổi. Phép so sánh lấy DID giữa bang áp dụng và không áp dụng, trước và sau, cho từng nhóm, rồi trừ cho nhau thành sai phân ba lần (DDD). Kết quả đo trên log lương giờ.

**Bảng 5. DDD của Gruber (1994), log lương giờ (Bảng 3, tr. 632)**

| Thành phần | Ước lượng (SE) |
|---|---|
| DD của nhóm can thiệp (phụ nữ đã kết hôn 20–40) | −0,062 (0,022) |
| DD của nhóm đối chứng | −0,008 (0,014) |
| **DDD** | **−0,054 (0,026)** |

Kết luận của Gruber (1994) là chi phí của quy định được chuyển phần lớn sang lương của nhóm mục tiêu, còn tác động lên tổng lượng lao động nhỏ. Bảng 4 của bài củng cố kết luận này: với phụ nữ đã kết hôn 20–40 tuổi, log lương giờ giảm 0,043 (0,023), log số giờ làm mỗi tuần tăng 0,049 (0,022), còn hệ số việc làm −0,047 (0,048) không có ý nghĩa thống kê.

<div class="callout callout-example">
<p class="callout-title">Synthetic control: khi chỉ có một đơn vị được can thiệp</p>

Khi chỉ có một vùng chịu cú sốc, có thể dựng một "vùng tổng hợp" từ tổ hợp có trọng số của các vùng khác sao cho khớp với vùng được can thiệp trước cú sốc. Abadie và Gardeazabal (2003) dùng cách này cho xứ Basque: sau khi khủng bố bùng phát cuối thập niên 1960, GDP bình quân đầu người của vùng giảm khoảng 10 điểm phần trăm so với vùng tổng hợp không có khủng bố. Suy luận thống kê dùng placebo hoán vị: lần lượt giả vờ mỗi vùng đối chứng là vùng được can thiệp, rồi xem khoảng chênh thật có nổi bật không (Abadie et al., 2010).

</div>

## 6. Hồi quy gián đoạn: quy tắc Maimonides và cuộc tái kiểm

### 6.1. Ý tưởng

Khi can thiệp được quyết định bởi một ngưỡng của biến chạy (running variable), như điểm thi, tuổi hay số học sinh, các đối tượng ngay hai bên ngưỡng gần như giống nhau, chỉ khác ở trạng thái can thiệp. Giả định nhận diện là các kết quả tiềm năng thay đổi liên tục tại ngưỡng; bước nhảy của kết quả tại đó vì vậy là tác động của can thiệp (Lee & Lemieux, 2010). Với RD sắc nét (sharp RD), mọi người vượt ngưỡng đều được can thiệp. Với RD mờ (fuzzy RD), ngưỡng chỉ làm xác suất được can thiệp nhảy lên; tác động được ước lượng bằng tỷ số giữa bước nhảy của kết quả và bước nhảy của xác suất can thiệp, tức một ước lượng IV tại ngưỡng:

$$\tau_{FRD} = \frac{\lim_{x \downarrow c} E[Y \mid X=x] - \lim_{x \uparrow c} E[Y \mid X=x]}{\lim_{x \downarrow c} E[D \mid X=x] - \lim_{x \uparrow c} E[D \mid X=x]} .$$

Cũng như IV, tham số này là cục bộ hai lần: chỉ đúng tại ngưỡng $c$, và chỉ cho những người mà ngưỡng thực sự làm đổi trạng thái can thiệp. Một học bổng xét theo điểm 8,0 cho biết tác động với học sinh quanh 8,0, không cho biết tác động với học sinh 6,5.

### 6.2. Quy tắc Maimonides

Ở Israel, sĩ số lớp tối đa là 40. Một khối có 40 học sinh học một lớp 40; khối có 41 học sinh phải tách thành hai lớp khoảng 20–21. Angrist và Lavy (1999) dùng quy tắc này để dựng công cụ cho sĩ số: quan hệ giữa số học sinh của khối (enrollment) và sĩ số dự kiến có hình răng cưa, phi tuyến và không đơn điệu. Biến chạy ở đây là **số học sinh của khối**, không phải sĩ số lớp. Kết quả: lớp nhỏ hơn nâng điểm đáng kể ở lớp 4 và lớp 5, không ở lớp 3 (Angrist & Lavy, 1999). Chính các tác giả coi đây là một ứng dụng của RD, và vì quy tắc không được tuân thủ tuyệt đối, đây là một thiết kế fuzzy.

### 6.3. Cuộc tái kiểm năm 2019

Hai thập kỷ sau, Angrist, Lavy, Leder-Luis và Shany (2019) quay lại với dữ liệu Israel 2002–2011. Họ không tìm thấy tác động của sĩ số lên điểm số. Họ cũng phát hiện số học sinh được báo cáo bị thao túng gần các ngưỡng: có dấu hiệu nhà trường đẩy số học sinh lên vừa qua ngưỡng để được thêm lớp. Khi dùng ngày sinh để dựng lại enrollment, một đại lượng khó thao túng hơn, ước lượng vẫn gần 0 và chính xác. Cuộc tái kiểm này không làm nghiên cứu năm 1999 trở thành "sai"; nó cho thấy một ước lượng nhân quả gắn với một bối cảnh, một thời kỳ và một cơ chế phân bổ cụ thể. Từ đây rút ra hai điều. Một thiết kế RD đẹp vẫn có thể hỏng khi các bên liên quan biết ngưỡng và có động cơ né nó. Và một kết quả kinh điển, dù được trích nhiều tới đâu, vẫn cần được kiểm lại trên dữ liệu mới.

### 6.4. Ước lượng và chẩn đoán

Đa thức bậc cao trên toàn bộ miền dữ liệu dễ tạo ra bước nhảy giả. Thực hành hiện nay ưu tiên hồi quy tuyến tính cục bộ (local linear) với kernel tam giác quanh ngưỡng. Bandwidth được chọn theo tiêu chí sai số bình phương trung bình (MSE), như thủ tục của Imbens và Kalyanaraman (2012). Calonico, Cattaneo và Titiunik (2014) chỉ ra khoảng tin cậy thông thường với bandwidth tối ưu theo MSE bị lệch vì chệch làm trơn, và đề xuất khoảng tin cậy hiệu chỉnh chệch vững (robust bias-corrected), có sẵn trong gói `rdrobust`.

Ba chẩn đoán cần báo cáo: kiểm định mật độ của biến chạy tại ngưỡng để phát hiện thao túng (McCrary, 2008); tính liên tục của các hiệp biến xác định trước tại ngưỡng; và ngưỡng giả (placebo cutoff), nơi không được có bước nhảy. Thêm vào đó là bảng hoặc hình độ nhạy theo bandwidth, ví dụ với một nửa, đúng bằng và gấp đôi bandwidth tối ưu.

![Trên: RD sắc nét mô phỏng (n = 1.000, bước nhảy thật = 2, seed 11) với đường local linear kernel tam giác](/vault-assets/bv-10-causal-inference-3-eff746e5.webp)
*Hình 3. Trên: RD sắc nét mô phỏng (n = 1.000, bước nhảy thật = 2, seed 11) với đường local linear kernel tam giác. Dưới: ước lượng và khoảng tin cậy 95% theo bandwidth.*

Trong Hình 3, các ước lượng dao động từ 1,96 tới 2,15 khi bandwidth đi từ 0,25 tới 2; khoảng tin cậy rộng hơn khi bandwidth hẹp (ít quan sát hơn) và hẹp lại khi bandwidth rộng (nhiều quan sát hơn nhưng rủi ro chệch do dạng hàm tăng lên). Một kết quả ổn định trên dải bandwidth hợp lý đáng tin hơn một con số duy nhất.

Thiết kế RD còn có một ứng dụng nổi tiếng ngoài giáo dục: Lee (2008) so sánh các ứng viên thắng và thua sát nút trong bầu cử Hạ viện Mỹ để ước lượng lợi thế của người đương nhiệm, xem kết quả bầu cử sát nút gần như bốc thăm.

## 7. Khi chỉ có biến quan sát được: phân tầng, PSM, IPW và AIPW

### 7.1. Điểm xu hướng

Khi không có thí nghiệm, công cụ hay ngưỡng, nhà nghiên cứu chỉ còn cách điều chỉnh theo các biến quan sát được. Hai giả định là bắt buộc. Unconfoundedness: với cùng giá trị hiệp biến $X$, việc được can thiệp độc lập với các kết quả tiềm năng. Overlap: với mọi giá trị $X$, xác suất được can thiệp nằm hẳn giữa 0 và 1. Rosenbaum và Rubin (1983) chứng minh điểm xu hướng (propensity score) $e(X) = P(D=1 \mid X)$ là một balancing score: với cùng điểm xu hướng, phân phối của các hiệp biến quan sát được giống nhau giữa hai nhóm (Austin, 2011). Nhờ vậy, thay vì khớp trên nhiều biến, có thể khớp trên một con số.

Điểm xu hướng thường được ước lượng bằng logit hay probit, tức một mô hình tham số. PSM vì vậy không "phi tham số" theo nghĩa không giả định dạng hàm. Giới hạn lớn hơn nằm ở chỗ khác: mọi phương pháp trong mục này đều bó tay trước biến gây nhiễu không quan sát được.

### 7.2. Phân tầng

Cách đơn giản nhất là chia mẫu thành vài tầng theo một biến gây nhiễu (hoặc theo điểm xu hướng), tính chênh lệch trong từng tầng, rồi lấy trung bình có trọng số. Trọng số theo cỡ tầng của toàn mẫu cho ATE; trọng số theo số người được can thiệp trong tầng cho ATT. Ví dụ số giả định: ba tầng thu nhập có chênh lệch điểm 2, 3 và 4; số người được can thiệp lần lượt 300, 150 và 50; tổng cỡ tầng 1.000, 500 và 500. Khi đó ATT = (300×2 + 150×3 + 50×4)/500 = 2,5, còn ATE = (1.000×2 + 500×3 + 500×4)/2.000 = 2,75. Hai con số khác nhau vì người được can thiệp tập trung ở tầng có tác động thấp.

### 7.3. Ghép theo điểm xu hướng (PSM)

PSM ghép mỗi người được can thiệp với một hay vài người đối chứng có điểm xu hướng gần nhất (nearest neighbour), có thể kèm giới hạn khoảng cách tối đa (caliper), hoặc dùng trọng số kernel. Sau khi ghép, kiểm cân bằng bằng chênh lệch chuẩn hoá (standardized mean difference) của từng hiệp biến; mốc 0,1 thường được dùng trong thực hành (Austin, 2011). Hai điểm kỹ thuật thường bị bỏ qua: sai số chuẩn phải tính đến việc điểm xu hướng là đại lượng ước lượng (Abadie & Imbens, 2016); và King và Nielsen (2019) chỉ ra PSM có thể làm tăng mất cân bằng, kém hiệu quả và phụ thuộc mô hình hơn, vì nó cố mô phỏng một thí nghiệm ngẫu nhiên hoàn toàn thay vì một thí nghiệm phân khối.

### 7.4. RA, IPW và AIPW

Hồi quy điều chỉnh (regression adjustment, RA) ước lượng một mô hình kết quả cho mỗi nhóm rồi lấy trung bình chênh lệch dự báo. Trọng số nghịch đảo xác suất (inverse probability weighting, IPW) cân lại mẫu: người được can thiệp có điểm xu hướng thấp, tức "hiếm" trong nhóm được can thiệp, được nhân trọng số lớn. AIPW (augmented IPW) kết hợp cả hai, và có tính vững kép (doubly robust): ước lượng nhất quán nếu *ít nhất một* trong hai mô hình (kết quả hoặc điểm xu hướng) đúng. Vững kép không có nghĩa là không chệch; nếu cả hai mô hình đều sai, AIPW cũng sai.

Bảng 6 chạy bốn phương pháp trên bộ dữ liệu ví dụ `cattaneo2` của Stata, trích từ dữ liệu của Cattaneo (2010): 4.642 ca sinh, trong đó 864 bà mẹ hút thuốc khi mang thai; kết quả là cân nặng sơ sinh (gam). Bộ hiệp biến dùng chung cho cả mô hình kết quả và điểm xu hướng: mẹ đã kết hôn, tuổi mẹ và bình phương, con đầu lòng, số năm học của mẹ, khám thai trong ba tháng đầu.

**Bảng 6. Tác động trung bình (ATE) của việc mẹ hút thuốc lên cân nặng sơ sinh, dữ liệu `cattaneo2` (tự chạy, sai số chuẩn bootstrap 300 lần)**

| Phương pháp | ATE (gam) | SE bootstrap |
|---|---|---|
| Chênh lệch thô | −275,3 | 20,1 |
| Hồi quy điều chỉnh (RA) | −234,6 | 24,5 |
| IPW | −233,0 | 24,3 |
| PSM 1-1 có hoàn lại | −196,0 | 43,1 |
| AIPW | −233,0 | 25,4 |

Ba phương pháp RA, IPW, AIPW gần như trùng nhau ở khoảng −233 g; điều chỉnh theo hiệp biến làm khoảng chênh nhỏ đi khoảng 40 g so với chênh lệch thô. PSM cho con số nhỏ hơn và sai số chuẩn gần gấp đôi, đúng như phê bình về tính kém hiệu quả của ghép một-một. Hình 4 cho thấy cân bằng hiệp biến: trước điều chỉnh, chênh lệch chuẩn hoá của tình trạng hôn nhân và học vấn của mẹ lên tới 0,60 và 0,55; sau trọng số IPW, học vấn của mẹ vẫn còn 0,14, vượt mốc 0,1.

![Chênh lệch chuẩn hoá tuyệt đối của sáu hiệp biến trước điều chỉnh, sau trọng số IPW và sau ghép 1-1 theo điểm xu hướng, dữ liệu cattaneo2 (tự chạy)](/vault-assets/bv-10-causal-inference-4-562931f4.webp)
*Hình 4. Chênh lệch chuẩn hoá tuyệt đối của sáu hiệp biến trước điều chỉnh, sau trọng số IPW và sau ghép 1-1 theo điểm xu hướng, dữ liệu `cattaneo2` (tự chạy).*

### 7.5. Độ nhạy với biến ẩn

Unconfoundedness không kiểm định được, nhưng có thể hỏi "biến ẩn phải mạnh tới mức nào mới xoá được kết quả". Altonji, Elder và Taber (2005) dùng mức chọn lọc theo biến quan sát được làm thước đo cho mức chọn lọc theo biến ẩn khi đánh giá trường Công giáo ở Mỹ. Oster (2019) phát triển ý tưởng này và chỉ ra phải xét cả độ dịch chuyển của hệ số lẫn của R² khi thêm biến kiểm soát. Cinelli và Hazlett (2020) đưa ra "robustness value": cường độ liên hệ tối thiểu mà biến ẩn phải có với cả can thiệp lẫn kết quả để thay đổi kết luận.

Hai biến thể khác cũng thường gặp. Clotfelter, Ladd và Vigdor (2010) dùng hiệu ứng cố định học sinh, so sánh cùng một học sinh qua các môn có giáo viên khác nhau, để ước lượng tác động của bằng cấp giáo viên THPT; mọi đặc điểm không đổi của học sinh bị loại khỏi so sánh. Mô hình chọn mẫu kiểu Heckman (1979), trong Stata là `etregress`, chỉ đáng tin khi có một biến loại trừ thật sự (tác động lên việc được can thiệp nhưng không lên kết quả); không có biến đó, nhận diện dựa hoàn toàn vào giả định phân phối chuẩn.

## 8. Hộp tái lập: chạy lại Angrist & Krueger (1991)

Angrist Data Archive của MIT công bố dữ liệu và mã cho bài quý sinh, gồm tệp NEW7080, các tệp ASCII gốc và các do-file kèm log cho các bảng IV, V, VI. Cùng trang còn có dữ liệu Maimonides (final4, final5) và dữ liệu của Student Achievement and Retention Project, nên bạn có thể dùng chung quy trình cho mục 3 và 6.

**Bước 1. Lọc mẫu và tính Wald bằng tay.** Chọn nam sinh 1930–1939 trong Điều tra dân số 1980. Tạo biến chỉ báo sinh quý 1. Tính trung bình log lương tuần và số năm học cho nhóm quý 1 và nhóm quý 2–4, rồi lấy tỷ số hai chênh lệch.

**Bước 2. 2SLS và chẩn đoán.** Chạy 2SLS với một công cụ, rồi với các tương tác quý sinh × năm sinh như các bảng sau của bài báo gốc. Báo cáo F của first stage, partial R², so 2SLS với LIML, và khoảng tin cậy Anderson–Rubin.

**Bước 3. Mô phỏng công cụ ngẫu nhiên.** Theo tinh thần Bound và cộng sự (1995), thay quý sinh thật bằng quý sinh gán ngẫu nhiên, lặp nhiều lần, và quan sát 2SLS với nhiều công cụ trôi về OLS.

**Bảng 7. Đích so sánh cho bước 1 (Angrist & Krueger, 1991, Bảng III, Panel B)**

| Đại lượng | Giá trị gốc |
|---|---|
| Cỡ mẫu | 327.509 |
| Chênh lệch số năm học (Q1 − Q2–4) | −0,1088 (0,0132) |
| Wald | 0,1020 (0,0239) |
| OLS | 0,0709 (0,0003) |

Đoạn mã dưới đây giả định bạn đã đọc dữ liệu vào một DataFrame với tên cột `qob`, `educ`, `lwklywge` (đặt tên theo do-file đi kèm dữ liệu). Mã được chạy thử trên dữ liệu giả lập cùng cấu trúc; với dữ liệu thật, kết quả cần khớp Bảng 7.

```python
import numpy as np
import pandas as pd

def wald_qob(df):
    """Ước lượng Wald: Q1 so với Q2–Q4 (như Bảng III của Angrist & Krueger, 1991)."""
    q1 = df["qob"] == 1
    dy = df.loc[q1, "lwklywge"].mean() - df.loc[~q1, "lwklywge"].mean()
    ds = df.loc[q1, "educ"].mean() - df.loc[~q1, "educ"].mean()
    return dy, ds, dy / ds

def two_sls(y, x, z):
    """2SLS một công cụ, có hằng số; sai số chuẩn tính với phần dư từ x thật."""
    Z = np.column_stack([np.ones_like(z), z]); X = np.column_stack([np.ones_like(x), x])
    b = np.linalg.solve(Z.T @ X, Z.T @ y)
    u = y - X @ b                                    # phần dư dùng x, không dùng x̂
    ZX_inv = np.linalg.inv(Z.T @ X)
    V = ZX_inv @ (Z.T * u**2) @ Z @ ZX_inv.T          # sai số chuẩn vững với phương sai thay đổi
    return b[1], np.sqrt(V[1, 1])

# Dữ liệu giả lập nhỏ, cùng tên cột, chỉ để chạy thử mã
rng = np.random.default_rng(1)
n = 50_000
df = pd.DataFrame({"qob": rng.integers(1, 5, n)})
ability = rng.normal(size=n)
df["educ"] = 12.8 - 0.11 * (df["qob"] == 1) + ability + rng.normal(size=n)
df["lwklywge"] = 5.0 + 0.10 * df["educ"] + 0.2 * ability + rng.normal(scale=0.6, size=n)

dy, ds, wald = wald_qob(df)
b, se = two_sls(df["lwklywge"].to_numpy(), df["educ"].to_numpy(),
                (df["qob"] == 1).astype(float).to_numpy())
print(f"Δlog lương = {dy:.4f}; Δhọc vấn = {ds:.4f}; Wald = {wald:.4f}")
print(f"2SLS = {b:.4f} (SE {se:.4f})")
# First stage: F của công cụ
z = (df["qob"] == 1).astype(float); Zc = np.column_stack([np.ones(n), z])
g, res, *_ = np.linalg.lstsq(Zc, df["educ"], rcond=None)
e = df["educ"] - Zc @ g; se_g = np.sqrt(e.var(ddof=2) / (z.var() * n))
print(f"First stage: {g[1]:.4f} (SE {se_g:.4f}), F ≈ {(g[1] / se_g) ** 2:.1f}")
```

Với dữ liệu giả lập 50.000 người và seed 1, mã in ra first stage −0,0928 (SE 0,0146, F ≈ 40,5), còn Wald và 2SLS cùng bằng −0,0016 (SE 0,0751). Con số gần 0, lại âm, không phải do mã lỗi: lợi suất thật được đặt là 0,10, nhưng khoảng tin cậy 95% của ước lượng, từ khoảng −0,15 tới 0,15, trùm cả 0 lẫn 0,10. Chạy lại với 200 seed khác, trung vị của 2SLS là 0,11 và 90% số lần nằm giữa 0,01 và 0,19. F khoảng 40 đã vượt xa mốc 10, vậy mà sai số chuẩn vẫn lớn gần bằng chính hệ số cần tìm. Bài báo gốc cần hơn 300.000 quan sát là vì thế.

Nếu dùng Stata, lệnh tương ứng là `ivregress 2sls` kèm `estat firststage`; trong R là `fixest::feols()` với phần công thức IV, hoặc gói `ivreg`. Các do-file trên Angrist Data Archive kèm log, nên bạn có thể so từng con số bạn tính được với log gốc. Ghi lại phiên bản phần mềm, seed của mô phỏng và lệnh đầy đủ trong tệp README.

Ba lỗi hay gặp khi tái lập: lọc nhầm cohort (Panel A là nam sinh 1920–1929 trong Điều tra 1970, Panel B là 1930–1939 trong Điều tra 1980); định nghĩa công cụ khác bài báo gốc (Bảng III so quý 1 với ba quý còn lại, không so nửa đầu năm với nửa sau); và quên rằng các bảng sau dùng nhiều công cụ tương tác, nên kết quả không so trực tiếp với Wald của Bảng III được.

## 9. Áp dụng: một nghiên cứu tương quan cần gì để tiến gần nhân quả?

Xét một thiết kế thường gặp trong luận văn: dùng dữ liệu khảo sát hộ gia đình để ước lượng "mức phạt lương" của tình trạng học vấn cao hơn yêu cầu công việc (overeducation). Một chủ đề như vậy đã được nghiên cứu cho sinh viên tốt nghiệp ở Trung Quốc (Jones et al., 2025). Hồi quy log lương theo biến chỉ báo overeducation và các biến kiểm soát cho một hệ số âm. Hệ số đó là gì?

Áp đẳng thức ở mục 1, nó là tác động cộng chệch do chọn lọc. Năng lực, sở thích nghề nghiệp, nguồn lực gia đình, đặc điểm chủ lao động và việc người lao động tự chọn công việc đều có thể ảnh hưởng cả khả năng bị overeducation lẫn mức lương. Nếu thông tin về yêu cầu công việc bị thiếu ở một phần đáng kể mẫu, và nhóm bị thiếu khác nhóm còn lại, mẫu phân tích là mẫu chọn lọc. Nếu khảo sát chọn mẫu theo cụm (huyện, thôn), sai số chuẩn thông thường hoặc HC3 không xử lý phụ thuộc trong cụm (Moulton, 1986); cần phân cụm sai số chuẩn ở cấp chọn mẫu. Các vấn đề chất lượng dữ liệu khảo sát này được bàn kỹ hơn trong bài [thống kê và hồi quy](/blog/statistic-and-regression/).

Bộ công cụ trong bài gợi ý ba hướng. Thứ nhất, nếu có dữ liệu bảng, hiệu ứng cố định cá nhân loại bỏ mọi đặc điểm không đổi theo thời gian như năng lực bẩm sinh; cái giá là chỉ dùng được người có thay đổi trạng thái. Thứ hai, phân tích độ nhạy theo Oster (2019) hoặc Cinelli và Hazlett (2020) cho biết biến ẩn phải mạnh tới đâu mới xoá được hệ số. Thứ ba, chỉ tìm IV hoặc DID khi có một cú sốc chính sách thật, ví dụ mở rộng tuyển sinh đại học ở một số vùng vào một thời điểm; không "chế" công cụ từ biến có sẵn trong dữ liệu. Báo cáo trung thực ghi hệ số là "liên hệ" (association), nói rõ hướng chệch dự kiến và trình bày kết quả độ nhạy.

## 10. Checklist báo cáo và kết luận

Trước khi viết chữ "tác động" trong một báo cáo, hãy trả lời đủ 12 câu sau:

1. Tham số mục tiêu là ATE, ATT hay LATE, và nó nói về nhóm người nào?
2. Nguồn biến thiên ngoại sinh là gì: bốc thăm, công cụ, chính sách theo thời gian, ngưỡng, hay chỉ biến quan sát được?
3. Giả định không kiểm định được đã được biện luận bằng hiểu biết về bối cảnh chưa?
4. Với IV: F của first stage, khoảng tin cậy vững với công cụ yếu, so sánh với LIML?
5. Với DID: hình xu hướng trước can thiệp hoặc event study?
6. Thời điểm can thiệp có so le không; nếu có, đã thay TWFE bằng ước lượng phù hợp chưa?
7. Sai số chuẩn được phân cụm đúng cấp phân bổ can thiệp hoặc cấp chọn mẫu chưa?
8. Với RD: bandwidth, độ nhạy theo bandwidth, kiểm định mật độ biến chạy?
9. Với PSM, IPW: overlap và cân bằng hiệp biến sau điều chỉnh?
10. Đã phân tích độ nhạy với biến ẩn chưa?
11. Dữ liệu và mã có được công khai để người khác chạy lại không?
12. Kết luận có vượt quá những gì thiết kế cho phép không?

Mỗi thiết kế nhân quả là một lập luận, không phải một lệnh phần mềm. Công cụ quý sinh hay về ý tưởng nhưng first stage quá mỏng; DID của Dynarski có giá trị nhưng chỉ đạt mức ý nghĩa 10%; quy tắc Maimonides, một trong những RD được trích nhiều nhất trong kinh tế học giáo dục, không đứng vững trên dữ liệu mới. Việc nên làm tiếp: tải dữ liệu quý sinh từ Angrist Data Archive, chạy lại Bảng 7 theo mục 8, rồi đem 12 câu trên áp vào chính nghiên cứu của bạn trước khi viết chữ "tác động".

## Câu hỏi thường gặp

**PSM có thay được RCT không?** Không. PSM chỉ cân bằng các biến quan sát được; nếu có biến gây nhiễu không đo được, ghép tốt tới đâu cũng không loại bỏ được chệch. RCT cân bằng cả biến quan sát được lẫn biến ẩn, ít nhất về kỳ vọng. PSM nên đi kèm phân tích độ nhạy với biến ẩn.

**F > 10 có còn đủ để kết luận công cụ không yếu?** Không còn đủ. Quy tắc này của Staiger và Stock (1997) vẫn hữu ích như một mốc sàng lọc, nhưng thực hành hiện nay khuyến nghị báo cáo khoảng tin cậy vững với công cụ yếu như Anderson–Rubin, hoặc điều chỉnh sai số chuẩn theo F như Lee và cộng sự (2022).

**Có nên dùng TWFE cho DID nữa không?** Với hai nhóm và hai kỳ, hoặc khi mọi đơn vị được can thiệp cùng lúc, TWFE vẫn đúng. Khi thời điểm can thiệp so le và tác động có thể thay đổi theo thời gian, nên dùng các ước lượng của Callaway và Sant'Anna (2021), Sun và Abraham (2021) hoặc de Chaisemartin và D'Haultfœuille (2020), và trình bày phân rã Goodman-Bacon để thấy TWFE dựa vào những so sánh nào.

**Nên chọn phương pháp nào cho luận văn?** Bắt đầu từ nguồn biến thiên mà bạn thực sự có, không bắt đầu từ phương pháp đang thịnh. Có bốc thăm thì phân tích như RCT; có chính sách áp dụng ở một số nơi vào một thời điểm thì nghĩ tới DID; có ngưỡng xét tuyển rõ ràng thì nghĩ tới RD; chỉ có biến quan sát được thì dùng IPW hoặc AIPW kèm phân tích độ nhạy, và viết kết luận ở mức "liên hệ".

## Tài liệu tham khảo

Abadie, A., Diamond, A., & Hainmueller, J. (2010). Synthetic control methods for comparative case studies: Estimating the effect of California's tobacco control program. *Journal of the American Statistical Association, 105*(490), 493–505. https://doi.org/10.1198/jasa.2009.ap08746

Abadie, A., & Gardeazabal, J. (2003). The economic costs of conflict: A case study of the Basque Country. *American Economic Review, 93*(1), 113–132. https://doi.org/10.1257/000282803321455188

Abadie, A., & Imbens, G. W. (2016). Matching on the estimated propensity score. *Econometrica, 84*(2), 781–807. https://doi.org/10.3982/ECTA11293

Altonji, J. G., Elder, T. E., & Taber, C. R. (2005). Selection on observed and unobserved variables: Assessing the effectiveness of Catholic schools. *Journal of Political Economy, 113*(1), 151–184. https://doi.org/10.1086/426036

Andrews, I., Stock, J. H., & Sun, L. (2019). Weak instruments in instrumental variables regression: Theory and practice. *Annual Review of Economics, 11*(1), 727–753. https://doi.org/10.1146/annurev-economics-080218-025643

Angrist, J. D., Imbens, G. W., & Rubin, D. B. (1996). Identification of causal effects using instrumental variables. *Journal of the American Statistical Association, 91*(434), 444–455. https://doi.org/10.1080/01621459.1996.10476902

Angrist, J. D., & Krueger, A. B. (1991). Does compulsory school attendance affect schooling and earnings? *The Quarterly Journal of Economics, 106*(4), 979–1014. https://doi.org/10.2307/2937954

Angrist, J., Lang, D., & Oreopoulos, P. (2009). Incentives and services for college achievement: Evidence from a randomized trial. *American Economic Journal: Applied Economics, 1*(1), 136–163. https://doi.org/10.1257/app.1.1.136

Angrist, J. D., & Lavy, V. (1999). Using Maimonides' rule to estimate the effect of class size on scholastic achievement. *The Quarterly Journal of Economics, 114*(2), 533–575. https://doi.org/10.1162/003355399556061

Angrist, J. D., Lavy, V., Leder-Luis, J., & Shany, A. (2019). Maimonides' rule redux. *American Economic Review: Insights, 1*(3), 309–324. https://doi.org/10.1257/aeri.20180120

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.

Angrist, J. D., & Pischke, J.-S. (2010). The credibility revolution in empirical economics: How better research design is taking the con out of econometrics. *Journal of Economic Perspectives, 24*(2), 3–30. https://doi.org/10.1257/jep.24.2.3

Austin, P. C. (2011). An introduction to propensity score methods for reducing the effects of confounding in observational studies. *Multivariate Behavioral Research, 46*(3), 399–424. https://doi.org/10.1080/00273171.2011.568786

Autor, D. H. (2003). Outsourcing at will: The contribution of unjust dismissal doctrine to the growth of employment outsourcing. *Journal of Labor Economics, 21*(1), 1–42. https://doi.org/10.1086/344122

Bertrand, M., Duflo, E., & Mullainathan, S. (2004). How much should we trust differences-in-differences estimates? *The Quarterly Journal of Economics, 119*(1), 249–275. https://doi.org/10.1162/003355304772839588

Bloom, H. S. (1984). Accounting for no-shows in experimental evaluation designs. *Evaluation Review, 8*(2), 225–246. https://doi.org/10.1177/0193841X8400800205

Borman, G. D., Slavin, R. E., Cheung, A., Chamberlain, A. M., Madden, N. A., & Chambers, B. (2005). Success for All: First-year results from the national randomized field trial. *Educational Evaluation and Policy Analysis, 27*(1), 1–22. https://doi.org/10.3102/01623737027001001

Borman, G. D., Slavin, R. E., Cheung, A. C. K., Chamberlain, A. M., Madden, N. A., & Chambers, B. (2007). Final reading outcomes of the national randomized field trial of Success for All. *American Educational Research Journal, 44*(3), 701–731. https://doi.org/10.3102/0002831207306743

Bound, J., Jaeger, D. A., & Baker, R. (1993). *The cure can be worse than the disease: A cautionary tale regarding instrumental variables* (NBER Technical Working Paper No. 137). National Bureau of Economic Research. https://doi.org/10.3386/t0137

Bound, J., Jaeger, D. A., & Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. *Journal of the American Statistical Association, 90*(430), 443–450. https://doi.org/10.1080/01621459.1995.10476536

Callaway, B., & Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics, 225*(2), 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001

Calonico, S., Cattaneo, M. D., & Titiunik, R. (2014). Robust nonparametric confidence intervals for regression-discontinuity designs. *Econometrica, 82*(6), 2295–2326. https://doi.org/10.3982/ECTA11757

Cattaneo, M. D. (2010). Efficient semiparametric estimation of multi-valued treatment effects under ignorability. *Journal of Econometrics, 155*(2), 138–154. https://doi.org/10.1016/j.jeconom.2009.09.023

Cinelli, C., & Hazlett, C. (2020). Making sense of sensitivity: Extending omitted variable bias. *Journal of the Royal Statistical Society Series B: Statistical Methodology, 82*(1), 39–67. https://doi.org/10.1111/rssb.12348

Clotfelter, C. T., Ladd, H. F., & Vigdor, J. L. (2010). Teacher credentials and student achievement in high school: A cross-subject analysis with student fixed effects. *Journal of Human Resources, 45*(3), 655–681. https://doi.org/10.3368/jhr.45.3.655

de Chaisemartin, C., & D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review, 110*(9), 2964–2996. https://doi.org/10.1257/aer.20181169

Dee, T. S. (2004). Are there civic returns to education? *Journal of Public Economics, 88*(9–10), 1697–1720. https://doi.org/10.1016/j.jpubeco.2003.11.002

Dynarski, S. (2001). *Does aid matter? Measuring the effect of student aid on college attendance and completion* (KSG Faculty Research Working Paper No. RWP01-034). John F. Kennedy School of Government, Harvard University. https://www.hks.harvard.edu/publications/does-aid-matter-measuring-effect-student-aid-college-attendance-and-completion

Dynarski, S. M. (2003). Does aid matter? Measuring the effect of student aid on college attendance and completion. *American Economic Review, 93*(1), 279–288. https://doi.org/10.1257/000282803321455287

Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics, 225*(2), 254–277. https://doi.org/10.1016/j.jeconom.2021.03.014

Gruber, J. (1994). The incidence of mandated maternity benefits. *American Economic Review, 84*(3), 622–641. https://ideas.repec.org/a/aea/aecrev/v84y1994i3p622-41.html

Heckman, J. J. (1979). Sample selection bias as a specification error. *Econometrica, 47*(1), 153–161. https://doi.org/10.2307/1912352

Hedges, L. V., & Hedberg, E. C. (2007). Intraclass correlation values for planning group-randomized trials in education. *Educational Evaluation and Policy Analysis, 29*(1), 60–87. https://doi.org/10.3102/0162373707299706

Holland, P. W. (1986). Statistics and causal inference. *Journal of the American Statistical Association, 81*(396), 945–960. https://doi.org/10.1080/01621459.1986.10478354

Imbens, G. W., & Angrist, J. D. (1994). Identification and estimation of local average treatment effects. *Econometrica, 62*(2), 467–475. https://doi.org/10.2307/2951620

Imbens, G., & Kalyanaraman, K. (2012). Optimal bandwidth choice for the regression discontinuity estimator. *The Review of Economic Studies, 79*(3), 933–959. https://doi.org/10.1093/restud/rdr043

Imbens, G. W., & Wooldridge, J. M. (2009). Recent developments in the econometrics of program evaluation. *Journal of Economic Literature, 47*(1), 5–86. https://doi.org/10.1257/jel.47.1.5

Jones, M., Kaya, E., & Nan, J. (2025). Overeducation, earnings and job satisfaction among graduates in China. *China Economic Review, 93*, Article 102448. https://doi.org/10.1016/j.chieco.2025.102448

King, G., & Nielsen, R. (2019). Why propensity scores should not be used for matching. *Political Analysis, 27*(4), 435–454. https://doi.org/10.1017/pan.2019.11

Krueger, A. B. (1999). Experimental estimates of education production functions. *The Quarterly Journal of Economics, 114*(2), 497–532. https://doi.org/10.1162/003355399556052

Lee, D. S. (2008). Randomized experiments from non-random selection in U.S. House elections. *Journal of Econometrics, 142*(2), 675–697. https://doi.org/10.1016/j.jeconom.2007.05.004

Lee, D. S., & Lemieux, T. (2010). Regression discontinuity designs in economics. *Journal of Economic Literature, 48*(2), 281–355. https://doi.org/10.1257/jel.48.2.281

Lee, D. S., McCrary, J., Moreira, M. J., & Porter, J. (2022). Valid *t*-ratio inference for IV. *American Economic Review, 112*(10), 3260–3290. https://doi.org/10.1257/aer.20211063

McCrary, J. (2008). Manipulation of the running variable in the regression discontinuity design: A density test. *Journal of Econometrics, 142*(2), 698–714. https://doi.org/10.1016/j.jeconom.2007.05.005

Moulton, B. R. (1986). Random group effects and the precision of regression estimates. *Journal of Econometrics, 32*(3), 385–397. https://doi.org/10.1016/0304-4076(86)90021-7

Oster, E. (2019). Unobservable selection and coefficient stability: Theory and evidence. *Journal of Business & Economic Statistics, 37*(2), 187–204. https://doi.org/10.1080/07350015.2016.1227711

Pearl, J. (2000). *Causality: Models, reasoning, and inference*. Cambridge University Press.

Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies, 90*(5), 2555–2591. https://doi.org/10.1093/restud/rdad018

Raudenbush, S. W. (1997). Statistical analysis and optimal design for cluster randomized trials. *Psychological Methods, 2*(2), 173–185. https://doi.org/10.1037/1082-989X.2.2.173

Rosenbaum, P. R., & Rubin, D. B. (1983). The central role of the propensity score in observational studies for causal effects. *Biometrika, 70*(1), 41–55. https://doi.org/10.1093/biomet/70.1.41

Roth, J., Sant'Anna, P. H. C., Bilinski, A., & Poe, J. (2023). What's trending in difference-in-differences? A synthesis of the recent econometrics literature. *Journal of Econometrics, 235*(2), 2218–2244. https://doi.org/10.1016/j.jeconom.2023.03.008

Rubin, D. B. (1974). Estimating causal effects of treatments in randomized and nonrandomized studies. *Journal of Educational Psychology, 66*(5), 688–701. https://doi.org/10.1037/h0037350

Staiger, D., & Stock, J. H. (1997). Instrumental variables regression with weak instruments. *Econometrica, 65*(3), 557–586. https://doi.org/10.2307/2171753

Stock, J. H., & Yogo, M. (2005). Testing for weak instruments in linear IV regression. In D. W. K. Andrews & J. H. Stock (Eds.), *Identification and inference for econometric models: Essays in honor of Thomas Rothenberg* (pp. 80–108). Cambridge University Press. https://doi.org/10.1017/CBO9780511614491.006

Sun, L., & Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics, 225*(2), 175–199. https://doi.org/10.1016/j.jeconom.2020.09.006

**Dữ liệu**

Angrist, J. D. (n.d.). *Angrist Data Archive* [Data sets]. MIT Department of Economics. https://economics.mit.edu/people/faculty/josh-angrist/angrist-data-archive

StataCorp. (n.d.). *cattaneo2.dta* [Data set; excerpt from Cattaneo (2010)]. Stata Press. https://www.stata-press.com/data/r18/cattaneo2.dta
