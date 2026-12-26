---
title: >-
  Hệ thống học tập cá nhân hoá và gia sư AI: kiến trúc, knowledge tracing và
  bằng chứng
type: article
tags:
  - article
  - ai-development
  - ai-in-education
  - knowledge-tracing
  - intelligent-tutoring-systems
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 13 - Artificial
  Intelligence in Education.md
url: /blog/artificial-intelligence-in-education/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 13
translationUrl: /en/blog/artificial-intelligence-in-education/
translationTitle: >-
  Personalized Learning Systems and AI Tutors: Architecture, Knowledge Tracing,
  Evidence
description: >-
  Hệ thống học tập cá nhân hoá gồm ba mô hình. Tổng quan BKT, DKT, meta-analysis
  gia sư thông minh và RCT gia sư GPT-4: khi nào AI giúp học tốt hơn.
isIndex: false
---
Hệ thống học tập cá nhân hoá (personalized learning system) gồm ba mô hình: knowledge model trả lời "học gì", student model ước lượng "học sinh đang ở đâu", instructional model chọn "hỗ trợ gì tiếp theo". Bằng chứng tốt nhất về gia sư thông minh (intelligent tutoring system, ITS) đến từ meta-analysis: VanLehn (2011) thấy ITS đạt d = 0,76 so với không có gia sư, sát mức gia sư người (d = 0,79). Với gia sư dùng GPT-4, thiết kế quyết định kết quả: giao diện kiểu ChatGPT làm điểm luyện tập tăng 48 % nhưng khiến học sinh làm bài kém hơn 17 % khi bị lấy công cụ (Bastani et al., 2025), còn một gia sư AI có scaffold sư phạm đạt effect size 0,63 trong một lớp vật lý đại học (Kestin et al., 2025). Bài dành cho giáo viên đang thử chatbot trong lớp, sinh viên sư phạm, người làm EdTech và người học data science.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Ba mô hình nối nhau bằng vòng bằng chứng – quyết định – phản hồi; giáo viên giữ quyền bác bỏ ở cả ba chỗ.
- Trong meta-analysis, ITS có hiệu ứng từ 0,32 đến 0,76 tuỳ phạm vi và nhóm đối chứng.
- DKT từng báo cáo AUC 0,86 so với 0,67 của BKT; tính lại công bằng, BKT có thêm cơ chế quên đạt 0,83.
- Gia sư LLM giúp khi không đưa sẵn đáp án và dẫn học sinh từng bước; thiếu những thứ đó, học sinh dễ dựa dẫm.
- Checklist 9 câu ở mục 8 giúp bạn chấm một công cụ cụ thể.

</div>

## 1. Hệ thống học tập cá nhân hoá là gì: ba mô hình và một vòng lặp

Kho bài tập có thêm nút gợi ý chưa phải hệ thống học tập cá nhân hoá. Hệ thống thật là một vòng lặp biến mục tiêu dạy học thành hành động cho từng học sinh: đặt mục tiêu, thu bằng chứng, điều chỉnh hỗ trợ. Bài này chia hệ thống thành ba mô hình.

- **Knowledge model** (mô hình kiến thức) trả lời "học gì, học gì trước, đã phủ đủ chưa", gồm khái niệm, kỹ năng, mục tiêu và quan hệ giữa chúng.
- **Student model** (mô hình người học) trả lời "học sinh đã tiến đến đâu", ước lượng trạng thái từ câu trả lời, quá trình làm bài và sản phẩm.
- **Instructional model** (mô hình sư phạm) trả lời "hỗ trợ gì tiếp theo", đề xuất nội dung, trình tự hoặc can thiệp.

Ba mô hình nối nhau qua vòng **bằng chứng – quyết định – phản hồi** (evidence – decision – feedback). Câu trả lời của học sinh tạo bằng chứng mới, student model cập nhật ước lượng, instructional model đổi đề xuất, học sinh làm tiếp. Mọi mắt xích phải khớp mục tiêu môn học và phán xét của giáo viên: ước lượng chỉ dựa trên một phần bằng chứng nên không phải chẩn đoán đầy đủ, còn đề xuất phải tính đến bối cảnh lớp học.

```mermaid
flowchart TB
  K["Knowledge model<br/>học gì, học gì trước?"] --> S["Student model<br/>học sinh đang ở đâu?"]
  S --> I["Instructional model<br/>hỗ trợ gì tiếp theo?"]
  I --> H["Học sinh làm bài, trả lời"]
  H -->|bằng chứng mới| S
  T["Giáo viên: chấp nhận, sửa hoặc bác bỏ"] -.-> K
  T -.-> S
  T -.-> I
```

**Hình 1.** Vòng bằng chứng – quyết định – phản hồi giữa ba mô hình. Nét đứt là chỗ giáo viên can thiệp.

Khung này có gốc rõ trong văn liệu. Kiến trúc ITS điển hình gồm bốn thành phần: domain model lưu tri thức môn học, student model lưu trạng thái từng học sinh để chọn bài phù hợp, tutor model quyết định khi nào và can thiệp thế nào, cùng giao diện người dùng (Nwana, 1990, được dẫn trong Alkhatlan & Kalita, 2018). Cùng tổng quan đó lưu ý rằng hiếm khi gặp hai ITS có kiến trúc giống nhau; điểm chung nằm ở hành vi. Theo VanLehn, ITS có **vòng ngoài** chọn nhiệm vụ tiếp theo và **vòng trong** theo dõi từng bước giải để phản hồi, gợi ý (dẫn theo Alkhatlan & Kalita, 2018).

**Bảng 1.** Ba mô hình của hệ thống học tập cá nhân hoá

| Mô hình | Đầu ra | Cài đặt phổ biến | Ai kiểm duyệt | Rủi ro chính |
|---|---|---|---|---|
| Knowledge | đồ thị khái niệm, kho học liệu | luật chuyên gia, knowledge graph, RAG | chuyên gia môn học | quan hệ sai, học liệu lỗi thời |
| Student | ước lượng có bất định | BKT, DKT, mô hình logistic | người phân tích, giáo viên | đánh giá sai quy trình, khó diễn giải |
| Instructional | đề xuất bài, trình tự, gợi ý | luật, tối ưu trên mô hình, hội thoại | giáo viên | đưa sẵn đáp án, không bác bỏ được |

Chỗ khác kiến trúc cổ điển là vị trí của con người. Hệ thống ở đây không phải gia sư tự động; giáo viên có mặt ở cả ba mô hình. Luận điểm của bài là thế này: độ chính xác của student model và năng lực của mô hình ngôn ngữ chỉ là điều kiện cần. Hiệu quả học tập còn cần knowledge model có nguồn kiểm duyệt, student model được đánh giá đúng quy trình và diễn giải được, instructional model giữ nỗ lực nhận thức của học sinh.

## 2. Gia sư thông minh có hiệu quả không: bằng chứng từ Bloom đến meta-analysis

### 2.1. Mốc tham chiếu: bài toán 2 sigma

Bloom (1984) tổng kết luận án của Anania và Burke ở Đại học Chicago. Học sinh được phân ngẫu nhiên vào ba điều kiện: **lớp thường** khoảng 30 em một giáo viên; **mastery learning**, cùng lớp nhưng thêm bài kiểm tra hình thành, phản hồi và sửa lỗi; và **dạy kèm**, một gia sư cho một (hoặc hai, ba) học sinh, cũng có kiểm tra và sửa lỗi. Nghiên cứu lặp lại với bốn mẫu học sinh lớp 4, 5 và 8, hai môn xác suất và bản đồ học, mỗi lần 11 tiết trong ba tuần.

Tính theo độ lệch chuẩn của lớp thường, học sinh trung bình được dạy kèm cao hơn khoảng **2 độ lệch chuẩn**, vượt 98 % học sinh lớp thường; nhóm mastery learning cao hơn khoảng 1 độ lệch chuẩn, vượt 84 % (Bloom, 1984, tr. 4). Bloom không kết luận "mỗi em một gia sư", vì dạy kèm quá tốn kém để làm đại trà. Ông đặt bài toán tìm cách dạy nhóm hiệu quả gần bằng dạy kèm. ITS và gia sư LLM là những lời giải bằng công nghệ cho bài toán đó. Đây là thí nghiệm ngắn, chỉ hai môn. Con số 2 sigma là mức chênh thường gặp trong các nghiên cứu ấy, không phải hằng số của giáo dục.

### 2.2. Bốn meta-analysis

VanLehn (2011) xem lại niềm tin phổ biến rằng gia sư người đạt d = 2,0 và ITS khoảng d = 1,0. Số liệu khiêm tốn hơn nhiều: gia sư người d = 0,79, ITS d = 0,76 so với không gia sư. ITS tốt gần bằng gia sư người, nhưng cả hai xa mức 2 sigma.

Kulik và Fletcher (2016) tổng hợp 50 đánh giá có đối chứng, hiệu ứng trung vị 0,66 độ lệch chuẩn, tức đưa học sinh từ bách phân vị 50 lên 75. Hiệu ứng lớn hơn hẳn khi đo bằng bài kiểm tra tự soạn so với bài chuẩn hoá; sáu đánh giá có nhóm đối chứng bất thường và bốn đánh giá triển khai lỗi đều cho hiệu ứng nhỏ.

Ma et al. (2014) gộp 107 effect size từ 14.321 người. ITS cho kết quả tốt hơn lớp lớn do giáo viên dẫn dắt (g = 0,42), phần mềm dạy học không phải ITS (g = 0,57) và sách giáo khoa hoặc sách bài tập (g = 0,35). So với gia sư người (g = −0,11) hay học nhóm nhỏ (g = 0,05), chênh lệch không có ý nghĩa thống kê. Steenbergen-Hu và Cooper (2014) xét riêng sinh viên đại học: 39 nghiên cứu, 22 loại ITS, g = 0,32 đến 0,37; ITS kém gia sư người nhưng hơn các cách so sánh khác, và nghiên cứu cũ cho hiệu ứng lớn hơn nghiên cứu mới.

**Bảng 2.** Bốn meta-analysis về ITS

| Nghiên cứu | Phạm vi, quy mô | Kết quả chính | Lưu ý khi đọc |
|---|---|---|---|
| VanLehn (2011) | nhiều cấp học | ITS d = 0,76; gia sư người d = 0,79 | so với không gia sư |
| Kulik & Fletcher (2016) | 50 đánh giá | trung vị 0,66 SD | phụ thuộc bài kiểm tra, đối chứng, triển khai |
| Ma et al. (2014) | 107 ES, 14.321 người | g = 0,42 so với lớp do giáo viên dẫn dắt | ngang gia sư người, nhóm nhỏ |
| Steenbergen-Hu & Cooper (2014) | đại học, 39 nghiên cứu | g = 0,32–0,37 | nghiên cứu cũ cho hiệu ứng lớn hơn |

![Effect size trong bốn tổng quan, đặt cạnh nhau và không gộp, vì nhóm đối chứng, tiêu chí chọn nghiên cứu và loại bài kiểm tra khác nhau](/vault-assets/bv-13-artificial-intelligence-in-education-3-f1539f2e.webp)

**Hình 2.** Effect size trong bốn tổng quan, đặt cạnh nhau và không gộp, vì nhóm đối chứng, tiêu chí chọn nghiên cứu và loại bài kiểm tra khác nhau.

### 2.3. Một RCT quy mô lớn: hiệu quả cần thời gian

Pane et al. (2014) làm một thử nghiệm ngẫu nhiên có đối chứng (RCT) trong điều kiện thật với Cognitive Tutor Algebra I, ở trường THCS và THPT tại bảy bang của Mỹ. Trường được ghép cặp rồi phân ngẫu nhiên. Năm đầu không thấy hiệu quả. Năm thứ hai có hiệu quả dương, có ý nghĩa thống kê ở THPT nhưng không ở THCS, đủ đưa học sinh trung vị lên khoảng tám bách phân vị. Tám bách phân vị nhỏ hơn hẳn mức từ 50 lên 75 của meta-analysis. Trường cần thời gian để đưa công cụ vào nếp dạy, và ngoài thực tế hiệu quả thường nhỏ hơn trong thí nghiệm có kiểm soát.

### 2.4. Đọc các con số thế nào

Effect size của meta-analysis không chuyển thẳng thành kết quả ở trường của bạn. Nhóm đối chứng và chất lượng triển khai làm đổi kết quả (Kulik & Fletcher, 2016), triển khai cần thời gian (Pane et al., 2014), nghiên cứu mới cho hiệu ứng nhỏ hơn (Steenbergen-Hu & Cooper, 2014). Mốc so sánh cũng khác: d của VanLehn so với "không gia sư", g của Ma et al. so với "lớp do giáo viên dẫn dắt". Vì vậy Hình 2 không có cột "trung bình chung". RCT ngẫu nhiên theo cụm được trình bày trong bài [Suy luận nhân quả](/blog/causal-inference/); cách đọc effect size có trong [Thống kê và hồi quy](/blog/statistic-and-regression/).

## 3. Knowledge model: knowledge graph, quan hệ tiên quyết và RAG

Knowledge model biến chương trình học thành cấu trúc kiểm tra được. Ba cách cài đặt thường gặp là luật chuyên gia, **knowledge graph** (đồ thị tri thức) và kho học liệu đã kiểm duyệt. Cách nào cũng cần chuyên gia chương trình kiểm tra quan hệ nội dung và cập nhật khi môn học thay đổi.

### 3.1. Knowledge graph và quan hệ tiên quyết

Knowledge graph biểu diễn khái niệm thành nút, quan hệ thành cạnh. Ba loại cạnh hay dùng là **tiên quyết** (prerequisite: phải biết A trước B), **bao hàm** (containment: B là một phần của A) và **dễ nhầm** (easily confused).

```mermaid
flowchart TB
  A["Phép cộng"] -->|tiên quyết| B["Phép nhân"]
  N["Cảm nhận số"] -->|tiên quyết| B
  B -->|tiên quyết| C["Phân số"]
  C -.-|dễ nhầm| D["Tỉ số"]
```

**Hình 3.** Đồ thị kiến thức nhỏ cho mạch số học. Mũi tên liền là quan hệ tiên quyết, nét đứt là cặp dễ nhầm.

Quan hệ tiên quyết gợi ý trình tự và giảm nhảy cóc. Nó không tự sinh ra một lộ trình tối ưu cho mọi học sinh. Cách dùng hợp lý: xác nhận quan hệ trong chương trình trước, rồi kết hợp với bằng chứng của từng học sinh để đề xuất bước tiếp; giáo viên chấp nhận, sửa hoặc bác bỏ tuỳ mục tiêu và thời gian. Cạnh "dễ nhầm" có công dụng khác: khi học sinh sai ở tỉ số, hệ thống nên kiểm tra lại phân số thay vì chỉ giao thêm bài tỉ số.

Đồ thị cũng có thể suy ra từ dữ liệu. Piech et al. (2015) định nghĩa độ ảnh hưởng $J_{ij}$ giữa hai bài tập từ dự báo của DKT (mục 4.3), dựng đồ thị cho 69 dạng bài toán lớp 8 trên Khan Academy và cho rằng nó khôi phục được quan hệ tiên quyết, rõ hơn hai đồ thị nền dựng từ xác suất chuyển và xác suất có điều kiện. Nhưng nhãn cụm chủ đề do tác giả gắn tay, và đồ thị suy từ dữ liệu vẫn là giả thuyết cho đến khi chuyên gia đối chiếu với chương trình.

### 3.2. RAG: truy xuất trước, sinh sau

Khi knowledge model gặp LLM, kỹ thuật hay nhắc nhất là **retrieval-augmented generation** (RAG). Lewis et al. (2020) kết hợp bộ nhớ tham số (kiến thức trong trọng số của một mô hình seq2seq tiền huấn luyện) với bộ nhớ phi tham số (chỉ mục vector dày của văn bản); một động cơ là cung cấp nguồn gốc (provenance) cho câu trả lời và cập nhật tri thức không cần huấn luyện lại. Trong lớp học, hai quy tắc giữ RAG phục vụ việc học: chỉ truy xuất từ học liệu đã kiểm duyệt, và giữ nguồn để giáo viên xem lại.

```mermaid
flowchart TB
  Q["Câu hỏi của học sinh"] --> R["Truy xuất đoạn liên quan<br/>từ kho học liệu đã kiểm duyệt"]
  R --> G["LLM viết giải thích<br/>dựa trên đoạn truy xuất"]
  G --> V["Kiểm tra: trung thành với nguồn?<br/>trả lời đủ câu hỏi?"]
  V --> O["Trả lời kèm nguồn<br/>để giáo viên xem lại"]
```

**Hình 4.** RAG trong giáo dục: truy xuất, sinh, rồi kiểm tra.

RAG không tự bảo đảm câu trả lời trung thành với nguồn: mô hình vẫn có thể hiểu sai đoạn truy xuất hoặc tự điền phần còn thiếu. Đầu ra vẫn phải được kiểm tra độ trung thành (faithfulness) và độ bao phủ câu hỏi. Kestin et al. (2025) làm việc tương tự bằng tay: thay vì để GPT-4 tự giải bài vật lý, nhóm đưa lời giải từng bước do giảng viên soạn vào prompt để tăng độ chính xác.

## 4. Student model: từ BKT đến DKT, và bài học về đánh giá

### 4.1. Knowledge tracing là gì

**Knowledge tracing** là bài toán: cho chuỗi tương tác của một học sinh, dự báo lượt trả lời tiếp theo; mỗi tương tác thường là cặp (bài tập hoặc kỹ năng, đúng hoặc sai) (Piech et al., 2015). Bài này so sánh BKT và DKT. Để xem cả các mô hình logistic và những mô hình mới hơn, bạn có thể đọc tổng quan của Pelánek (2017) và Abdelrahman et al. (2023).

### 4.2. Bayesian Knowledge Tracing (BKT)

BKT bắt nguồn từ Corbett và Anderson (1995). Mỗi kỹ năng có một mô hình riêng; với mỗi kỹ năng, học sinh ở một trong hai trạng thái ẩn "đã thành thạo" hoặc "chưa". Về hình thức đây là hidden Markov model với bốn tham số (Khajah et al., 2016): $P(L_0)$ thành thạo ban đầu, $P(T)$ chuyển sang thành thạo sau mỗi lần luyện, $P(G)$ đoán đúng khi chưa thành thạo, $P(S)$ sơ suất khi đã thành thạo. BKT cổ điển còn giả định **không quên**: đã thành thạo thì ở đó mãi (Piech et al., 2015; Khajah et al., 2016).

Sau mỗi câu trả lời, BKT cập nhật bằng định lý Bayes rồi cộng khả năng học được:

$$P(L_t \mid \text{đúng}) = \frac{P(L_t)\,(1-P(S))}{P(L_t)\,(1-P(S)) + (1-P(L_t))\,P(G)}$$

$$P(L_t \mid \text{sai}) = \frac{P(L_t)\,P(S)}{P(L_t)\,P(S) + (1-P(L_t))\,(1-P(G))}$$

$$P(L_{t+1}) = P(L_t \mid \text{quan sát}) + \big(1 - P(L_t \mid \text{quan sát})\big)\,P(T)$$

Dự báo trước khi thấy câu trả lời ở lượt $t$:

$$P(\text{đúng}_t) = P(L_t)\,(1-P(S)) + (1-P(L_t))\,P(G)$$

Hình 5 chạy các công thức trên một chuỗi mô phỏng tám lượt với $P(L_0) = 0{,}2$, $P(T) = 0{,}15$, $P(G) = 0{,}2$, $P(S) = 0{,}1$. Hai lần sai đầu kéo xác suất thành thạo về khoảng 0,17. Lần đúng thứ ba đẩy lên 0,56, nhưng lần sai thứ tư kéo về 0,27, vì với $P(S) = 0{,}1$ người đã thành thạo hiếm khi sai. Sau bốn lần đúng liên tiếp, xác suất vượt 0,99.

![BKT cập nhật xác suất thành thạo sau từng câu trả lời (dữ liệu mô phỏng)](/vault-assets/bv-13-artificial-intelligence-in-education-1-e3051789.webp)

**Hình 5.** BKT cập nhật xác suất thành thạo sau từng câu trả lời (dữ liệu mô phỏng).

Mọi tham số của BKT có nghĩa sư phạm: giáo viên hiểu được "tỉ lệ đoán đúng 0,2" hay "mỗi lần luyện có 15 % cơ hội nắm bài". Đổi lại, giả định đơn giản: một kỹ năng một mô hình, không quên, không tính khác biệt năng lực giữa học sinh.

### 4.3. Deep Knowledge Tracing (DKT)

Piech et al. (2015) coi knowledge tracing là bài toán dự báo chuỗi và dùng mạng nơ-ron hồi quy (RNN). Bài gốc thử hai loại, RNN thường dùng đơn vị sigmoid và **LSTM**; kết quả chính là của LSTM với 200 đơn vị ẩn.

- **Đầu vào** $x_t$: one-hot của cặp (bài tập, đúng/sai), vector độ dài $2M$ với $M$ là số bài tập; khi $M$ lớn, tác giả nén bằng vector Gauss ngẫu nhiên, ý tưởng từ compressed sensing.
- **Trạng thái ẩn** $h_t$: tóm tắt lịch sử trả lời đến lượt $t$, một vector liên tục không gắn nghĩa với từng kỹ năng.
- **Đầu ra** $y_t$: vector dài bằng số bài tập, mỗi phần tử là **xác suất trả lời đúng bài tập đó ở lượt sau**. Muốn nói về "thành thạo" phải diễn giải thêm.

```mermaid
flowchart TB
  X["Đầu vào x_t<br/>one-hot (bài tập, đúng/sai), độ dài 2M"] --> H["Trạng thái ẩn h_t<br/>RNN hoặc LSTM, nhận cả h_(t-1)"]
  H --> Y["Đầu ra y_t<br/>xác suất trả lời đúng từng bài tập ở lượt sau"]
  H -->|sang lượt t+1| H
```

**Hình 6.** Ba tầng của DKT, vẽ lại theo mô tả của Piech et al. (2015).

Trên ASSISTments, bộ dữ liệu công khai của một nền tảng luyện toán, DKT đạt AUC 0,86, so với 0,67 của BKT và 0,69 là kết quả BKT tốt nhất tác giả dẫn từ văn liệu. Trên dữ liệu Khan Academy, DKT đạt 0,85 so với 0,68 (Piech et al., 2015). Tác giả cũng nêu nhược điểm: RNN cần nhiều dữ liệu, hợp với nền tảng trực tuyến lớn hơn lớp học nhỏ. Các kết quả dùng DKT để thiết kế chương trình trong bài là mô phỏng; thí nghiệm có đối chứng với Khan Academy mới ở dạng dự định.

### 4.4. Phản biện: "How deep is knowledge tracing?"

Khajah, Lindsey và Mozer (2016) chạy lại BKT trên đúng cách chia train/test của Piech et al. Trên ASSISTments, BKT cổ điển đạt AUC **0,73**, không phải 0,67; trên bộ mô phỏng Synthetic đạt 0,62 thay vì 0,54.

Khajah et al. nói rõ họ không chắc vì sao lệch, và đưa ra giả thuyết. Con số "BKT tốt nhất 0,69" lấy từ một nghiên cứu tính AUC **trung bình theo từng kỹ năng**, còn mã của DKT **gộp mọi lượt trả lời** rồi tính một AUC. Cách thứ nhất cho mọi kỹ năng trọng số bằng nhau, kể cả kỹ năng ít dữ liệu và khó dự báo, nên kéo điểm xuống; 0,67 cũng gần với điểm Khajah et al. thu được khi tính theo kỹ năng rồi lấy trung bình.

Theo phân tích của họ, khoảng 31,6 % chênh lệch được báo cáo giữa DKT và BKT có vẻ do cách tính AUC. Thêm 50,6 % biến mất khi cho BKT khả năng quên: BKT+F đạt 0,83 trên ASSISTments. Khi thêm phát hiện kỹ năng (skill discovery) và năng lực tiềm ẩn của học sinh (latent ability), BKT mở rộng đạt hiệu năng trung bình **không phân biệt được** với DKT trên bốn bộ dữ liệu (ASSISTments, Synthetic, Statics, Spanish); riêng trên ASSISTments, BKT mở rộng vẫn kém DKT khoảng 0,03 AUC. Kết luận của nhóm: lợi thế của DKT đến từ **tính linh hoạt**, không phải từ một biểu diễn kiến thức mới; BKT mở rộng thì giữ tham số có nghĩa tâm lý học như tốc độ quên và năng lực học sinh.

![AUC trên ASSISTments](/vault-assets/bv-13-artificial-intelligence-in-education-2-ee0c364b.webp)

**Hình 7.** AUC trên ASSISTments. Cột xám là số báo cáo năm 2015; ba cột còn lại tính trên mọi lượt gộp lại (Piech et al., 2015; Khajah et al., 2016).

**Bảng 3.** BKT, BKT mở rộng và DKT

| Tiêu chí | BKT cổ điển | BKT mở rộng (Khajah et al., 2016) | DKT (Piech et al., 2015) |
|---|---|---|---|
| Giả định | mỗi kỹ năng một HMM, không quên | thêm quên, phát hiện kỹ năng, năng lực học sinh | RNN/LSTM học từ chuỗi |
| Đầu ra | P(thành thạo), P(đúng) | như BKT | P(đúng) mọi bài tập ở lượt sau |
| Dữ liệu cần, diễn giải | ít; cao | vừa; cao | nhiều; thấp |
| AUC ASSISTments | 0,67 (báo cáo 2015); 0,73 (tính lại) | 0,83 (chỉ thêm quên, BKT+F) | 0,86 |

### 4.5. Thực hành: một chỉ số, hai cách tính

Code dưới đây cài BKT theo bốn công thức ở mục 4.2 và tính AUC theo hai cách trên dữ liệu mô phỏng ba kỹ năng khác độ khó và khác số học sinh. **AUC** ở đây có nghĩa đơn giản: lấy ngẫu nhiên một lượt đúng và một lượt sai, AUC là xác suất mô hình dự báo lượt đúng cao hơn. AUC = 0,5 là đoán mò, AUC = 1 là xếp hạng hoàn hảo. Code chỉ cần `numpy` và `pandas`.

```python
import numpy as np
import pandas as pd

def bkt_predict(correct, L0, T, G, S):
    """Dự báo P(trả lời đúng) trước mỗi lượt cho một chuỗi 0/1
    (một học sinh, một kỹ năng), theo BKT bốn tham số."""
    pL, preds = L0, []
    for c in correct:
        preds.append(pL * (1 - S) + (1 - pL) * G)       # dự báo lượt này
        if c:                                            # cập nhật posterior
            post = pL * (1 - S) / (pL * (1 - S) + (1 - pL) * G)
        else:
            post = pL * S / (pL * S + (1 - pL) * (1 - G))
        pL = post + (1 - post) * T                       # có thể học, không quên
    return preds

def auc(y, p):
    """AUC = xác suất một lượt đúng được xếp hạng cao hơn một lượt sai (Mann–Whitney)."""
    y = np.asarray(y)
    r = pd.Series(p).rank().to_numpy()
    n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

# Dữ liệu mô phỏng: ba kỹ năng khác độ khó và khác số học sinh
rng = np.random.default_rng(13)
skills = {  # tên: (L0, T, G, S, số học sinh, số lượt mỗi học sinh)
    "phan_so":      (0.60, 0.20, 0.25, 0.10, 200, 8),
    "phuong_trinh": (0.30, 0.10, 0.20, 0.10, 60, 8),
    "ham_so":       (0.10, 0.05, 0.15, 0.15, 20, 8),
}
rows = []
for name, (L0, T, G, S, n_st, n_q) in skills.items():
    for st in range(n_st):
        known = rng.random() < L0
        seq = []
        for _ in range(n_q):
            p_correct = 1 - S if known else G
            seq.append(int(rng.random() < p_correct))
            known = known or (rng.random() < T)
        for c, p in zip(seq, bkt_predict(seq, L0, T, G, S)):
            rows.append({"skill": name, "correct": c, "pred": p})
df = pd.DataFrame(rows)

pooled = auc(df["correct"], df["pred"])
per_skill = df.groupby("skill").apply(lambda d: auc(d["correct"], d["pred"]), include_groups=False)
print(df.groupby("skill")["correct"].agg(["size", "mean"]).round(2))
print("AUC gộp mọi lượt:        ", round(pooled, 3))
print("AUC từng kỹ năng:        ", per_skill.round(3).to_dict())
print("AUC trung bình kỹ năng:  ", round(per_skill.mean(), 3))

# Kết quả (pandas 3.0, numpy seed 13):
#               size  mean
# ham_so         160  0.28
# phan_so       1600  0.76
# phuong_trinh   480  0.55
# AUC gộp mọi lượt:         0.813
# AUC từng kỹ năng:         {'ham_so': 0.67, 'phan_so': 0.771, 'phuong_trinh': 0.788}
# AUC trung bình kỹ năng:   0.743
```

Cùng mô hình, cùng dữ liệu, AUC gộp là 0,813 còn AUC trung bình theo kỹ năng là 0,743. Chênh 0,07 đến từ phép đo. Khi gộp, AUC được cộng điểm cả cho việc phân biệt kỹ năng dễ (phân số, 76 % đúng) với kỹ năng khó (hàm số, 28 % đúng). Khi lấy trung bình, hàm số chỉ có 160 lượt nhưng nặng ngang phân số 1.600 lượt, và lại khó dự báo nhất. Đó là cơ chế Khajah et al. (2016) đưa ra để giải thích khoảng cách giữa 0,67 và 0,73. Muốn lặp lại trên dữ liệu thật, bạn có thể dùng ASSISTments 2009–2010 skill builder, bộ dữ liệu công khai mà cả hai nghiên cứu dùng: ước lượng tham số cho từng kỹ năng, chia train/test theo học sinh, và đọc điều khoản sử dụng trước khi công bố.

### 4.6. Ý nghĩa cho người thiết kế hệ thống

Câu chuyện BKT – DKT để lại bốn bài học. Thứ nhất, dự báo tốt không đồng nghĩa với giải thích được; student model phải được kiểm chứng trên dữ liệu giữ lại (held-out data) và diễn giải về mặt giáo dục. Thứ hai, một báo cáo AUC không ghi cách tính thì chưa so sánh được với báo cáo khác. Thứ ba, đầu ra của student model là **ước lượng có bất định**: "P(thành thạo) = 0,92" phụ thuộc cách chia kỹ năng và giả định mô hình, là một mảnh bằng chứng chứ không phải phán quyết. Thứ tư, dữ liệu quyết định khả năng tái lập: Khajah et al. (2016) không xin được dữ liệu Khan Academy nên chỉ tái lập được trên hai trong ba bộ dữ liệu gốc (ASSISTments, Synthetic), rồi bổ sung hai bộ mới là Statics và Spanish (mục 7).

## 5. Instructional model: gợi ý, trình tự và gia sư hội thoại

Instructional model nối ước lượng của student model với hành động sư phạm. Đề xuất thường thuộc ba loại:

1. **Gợi ý nội dung** (content recommendation): tài liệu, ví dụ, bài luyện theo mục tiêu hiện tại; kỹ thuật gần với hệ gợi ý trong [Khai phá dữ liệu](/blog/data-mining/).
2. **Gợi ý trình tự** (sequence suggestion): thứ tự học dựa trên quan hệ tiên quyết và bằng chứng.
3. **Can thiệp sư phạm** (instructional intervention): gợi ý, phản hồi, giải thích bổ sung, nhiệm vụ mở rộng.

Nguyên tắc chung: đề xuất phải **giải thích được và bác bỏ được**. Giáo viên cần biết vì sao hệ thống chọn bài này và cần từ chối được mà không phá vỡ hệ thống.

### 5.1. Tối ưu trên mô hình chưa phải hiệu quả trên người

Piech et al. (2015) dùng DKT để chọn bài: chiến lược expectimax chọn bài sao cho "kiến thức dự báo" của mô hình cao nhất, so với hai quy tắc kinh điển **blocking** (làm liền các bài cùng loại) và **mixing** (xen kẽ). Đánh giá bằng particle filter trên chính mô hình đã huấn luyện cho thấy blocking tốt hơn mixing, còn expectimax nhìn trước 8 bước cho kiến thức dự báo cao hơn cả hai. Có điều đây là tối ưu trên mô hình, chưa đo trên học sinh thật. Một instructional model có thể rất giỏi tối đa hoá con số do chính student model của nó dự báo.

### 5.2. AutoTutor và mức độ chi tiết của tương tác

**AutoTutor** là ví dụ kinh điển của gia sư hội thoại. Graesser et al. (2005) mô tả đây là ITS mô phỏng gia sư người bằng hội thoại ngôn ngữ tự nhiên mà cả hai bên đều có thể chủ động, có tác tử hoạt hình và mô phỏng 3D, dựa trên thuyết kiến tạo; các đánh giá báo cáo mức tăng học tập khoảng 0,8 sigma tuỳ thước đo và điều kiện so sánh. Can thiệp của AutoTutor gồm phản hồi tích cực, trung tính, tiêu cực và các nước đi pump (khơi thêm ý), prompt (nhắc từ còn thiếu), hint (gợi ý), elaboration (bổ sung), splice/correction (sửa và nối lại câu trả lời) (Graesser et al., 1999, được dẫn trong Alkhatlan & Kalita, 2018).

```mermaid
flowchart TB
  A["Gia sư đặt câu hỏi"] --> B["Học sinh trả lời"]
  B --> C["Hệ thống đánh giá câu trả lời<br/>và đưa phản hồi (+, 0, −)"]
  C --> D["Nước đi tiếp: pump, prompt, hint,<br/>elaboration, splice/correction"]
  D --> B
  C --> E["Đề xuất thiết kế: giáo viên xem lại<br/>nhật ký hội thoại (không thuộc AutoTutor gốc)"]
```

**Hình 8.** Chu trình hội thoại kiểu AutoTutor. Ô cuối là bước giáo viên xem lại do bài này đề xuất thêm, không phải thành phần của hệ thống gốc.

VanLehn (2011) chia hệ thống theo mức chi tiết tương tác: answer-based (chỉ chấm đáp số), step-based (phản hồi từng bước) và substep-based (đi vào từng suy luận nhỏ trong một bước); phần lớn ITS là step-based hoặc substep-based. LLM đối thoại được ở mức substep bằng ngôn ngữ tự nhiên, thứ mà AutoTutor phải xây rất công phu. Cái khó là giữ kỷ luật sư phạm: hỏi gợi mở thay vì đưa đáp án. Nền lý thuyết của kỷ luật đó là scaffolding và học tập tự điều chỉnh, trình bày trong bài [Tâm lý học giáo dục](/blog/educational-psychology/).

## 6. Thời LLM: cái gì thay đổi trong ba mô hình?

LLM không đổi đều cả ba mô hình. Knowledge model đổi nhờ RAG. Instructional model đổi nhiều nhất vì hội thoại tự do trở nên rẻ. Student model đổi ít nhất: ước lượng trạng thái học sinh từ bằng chứng vẫn là bài toán cũ. Nền tảng kỹ thuật của LLM có trong Hướng tới AGI; mục này chỉ xét LLM làm gia sư.

### 6.1. Prompt như một đặc tả kiểm thử được

Gõ một dòng "thiết kế một hoạt động khởi động" thường nhận về thứ chung chung, vì mô hình phải tự đoán lớp nào, bài nào, bao lâu. Cách làm có kỷ luật hơn là coi prompt như **đặc tả tác vụ** (task specification) có tiêu chí nghiệm thu, gồm bốn phần:

- **Background** (bối cảnh): lớp 8, bài "Âm thanh được tạo ra như thế nào".
- **Task** (nhiệm vụ): hoạt động khởi động 3 phút với đồ vật có sẵn trong lớp.
- **Standard** (tiêu chuẩn): tiêu chí nghiệm thu, giới hạn; ví dụ "nếu không chắc về hiện tượng thì nói rõ".
- **Format** (định dạng): câu hỏi gợi mở của giáo viên và hiện tượng học sinh sẽ quan sát.

Yêu cầu tốt là yêu cầu quan sát được: rõ đối tượng, sản phẩm, tiêu chí nghiệm thu. Tác vụ trích xuất, tóm tắt cần ràng buộc chặt; tác vụ tìm ý tưởng cần ràng buộc mở. Prompt rõ làm đầu ra cụ thể hơn và giảm rủi ro bịa thông tin, nhưng không loại bỏ được rủi ro đó. Để cải thiện prompt, làm như kiểm thử phần mềm:

1. Đặt tiêu chuẩn: đầu ra thế nào là đạt.
2. Chạy trên bộ mẫu gồm trường hợp dễ, phổ biến và dễ lỗi.
3. So kết quả với tiêu chuẩn.
4. Lưu phiên bản; mỗi phiên bản chỉ đổi **một** yếu tố.

Khi nhà cung cấp nâng cấp mô hình hoặc đem prompt sang lớp khác, chạy lại cả bộ mẫu. Không đưa thông tin định danh của học sinh vào mô hình công cộng.

Với gia sư dạy cả bài, prompt tốt vẫn chưa đủ. Kestin et al. (2025) viết system prompt theo các nguyên tắc học tập chủ động, quản lý tải nhận thức (cognitive load) và tư duy phát triển (growth mindset), nhưng thấy system prompt không đủ để dẫn học sinh qua bài nhiều phần một cách ổn định; nhóm phải xây nền tảng dẫn học sinh qua từng phần theo thứ tự. Soạn prompt cho một bài mất vài ngày, xây nền tảng mất vài tháng.

### 6.2. Hai RCT, hai kết quả

Bastani et al. (2025) thực nghiệm với gần một nghìn học sinh trung học học toán, dùng hai phiên bản GPT-4: **GPT Base** là giao diện kiểu ChatGPT, **GPT Tutor** có prompt được thiết kế để bảo vệ việc học (guardrail). Trong buổi luyện tập, GPT Base làm điểm tăng 48 %, GPT Tutor tăng 127 %. Khi quyền truy cập bị lấy lại, nhóm từng dùng GPT Base làm bài kém hơn nhóm chưa từng dùng 17 %; guardrail của GPT Tutor giảm phần lớn tác động tiêu cực này. Nhóm tác giả cho rằng học sinh đã dùng GPT-4 như chiếc nạng (crutch).

Kestin et al. (2025) nghiên cứu lớp vật lý PS2 tại Đại học Harvard, học kỳ thu 2023, thiết kế crossover: mỗi sinh viên trải qua cả hai điều kiện ở hai bài khác nhau; 194 trên 233 sinh viên đủ điều kiện phân tích. Học tại nhà với gia sư AI có thiết kế sư phạm được so với buổi học chủ động (active learning) trên lớp. Điểm hậu kiểm trung vị là 4,5 so với 3,5; thời gian học trung vị với gia sư AI là 49 phút. Effect size là 0,63 theo hồi quy tuyến tính và 0,73 đến 1,3 độ lệch chuẩn theo hồi quy phân vị (quantile regression), được dùng vì nhiều sinh viên chạm điểm trần. Sinh viên cũng thấy gắn kết và có động lực hơn. Nhóm tác giả nhấn mạnh họ không cho rằng gia sư AI có cấu trúc luôn thắng ở mọi bối cảnh.

**Bảng 4.** Ba nghiên cứu về AI trong dạy học thời LLM

| Nghiên cứu | Bối cảnh, thiết kế | Can thiệp | Kết quả chính | Giới hạn |
|---|---|---|---|---|
| Bastani et al. (2025) | gần 1.000 học sinh trung học, toán; thực nghiệm thực địa | GPT Base và GPT Tutor khi luyện tập | luyện tập +48 % / +127 %; bỏ công cụ: GPT Base −17 % | một môn, một bậc học |
| Kestin et al. (2025) | 194 sinh viên vật lý, Harvard; crossover | gia sư AI có scaffold so với active learning | trung vị 4,5 so với 3,5; ES 0,63 | hai buổi học, một lớp |
| Wang et al. (2024) | 900 gia sư, 1.800 học sinh K-12; RCT đăng ký trước | gợi ý AI cho gia sư người | +4 điểm %; +9 với gia sư điểm thấp | preprint |

Hai RCT đầu cùng dùng GPT-4. Chúng khác nhau ở thiết kế: hệ thống có đưa sẵn đáp án không, có lời giải đã kiểm duyệt không, có dẫn từng bước không. Cùng một mô hình, kết quả đi theo thiết kế sư phạm. Bastani et al. còn đo cả lúc **có** và **không có** công cụ, nên bắt được tác hại mà nghiên cứu chỉ đo lúc có công cụ sẽ bỏ sót. Thiết kế crossover được giải thích trong [Suy luận nhân quả](/blog/causal-inference/); hồi quy phân vị trong [Thống kê và hồi quy](/blog/statistic-and-regression/).

### 6.3. Người – AI: hỗ trợ người dạy thay vì thay thế

Hướng thứ ba đặt AI cạnh người dạy. Tutor CoPilot (Wang et al., 2024) gợi ý cho gia sư người theo thời gian thực. RCT đăng ký trước gồm 900 gia sư và 1.800 học sinh K-12 từ cộng đồng thiệt thòi. Học sinh của gia sư có công cụ có xác suất thành thạo chủ đề cao hơn 4 điểm phần trăm, cao hơn 9 điểm với gia sư được đánh giá thấp, với chi phí khoảng 20 USD mỗi gia sư mỗi năm. Phân tích hơn 550.000 tin nhắn cho thấy gia sư hỏi gợi mở nhiều hơn và ít đưa đáp án hơn; gia sư cũng phản ánh gợi ý đôi khi không hợp trình độ lớp. Nghiên cứu là bản preprint, chưa qua bình duyệt.

Cách làm này khớp với **giáo viên trong vòng lặp** (teacher-in-the-loop): giáo viên như đạo diễn, đặt mục tiêu và bằng chứng trước, để AI sinh nhiều phương án có cấu trúc, rồi thẩm định qua ba chốt: **độ chính xác chuyên môn**, **rủi ro** (thiên lệch, bản quyền, dữ liệu cá nhân) và **độ phù hợp sư phạm**. Kestin et al. (2025) cũng khuyên dùng gia sư AI trước giờ học theo kiểu lớp học đảo ngược (flipped classroom), để dành giờ trên lớp cho kỹ năng bậc cao, chứ không thay dạy trực tiếp.

### 6.4. Nguy cơ dỡ tải nhận thức

**Dỡ tải nhận thức** (cognitive offloading) là khi người học để công cụ làm phần suy nghĩ lẽ ra họ phải tự làm. Kết quả −17 % của Bastani et al. (2025) là bằng chứng thực nghiệm trực tiếp cho nguy cơ này; Kestin et al. (2025) cũng khuyên tránh dùng AI ở chỗ học sinh dễ dùng nó để né tư duy phản biện. Hệ quả thiết kế: AI đưa chất liệu so sánh hoặc câu hỏi phản biện, học sinh tự giải thích vì sao chấp nhận hay bác bỏ đề xuất, và lịch sử hỏi đáp được lưu để giáo viên xem quá trình chứ không chỉ sản phẩm.

## 7. Quyền riêng tư, quản trị và vai trò giáo viên

Gia sư AI xử lý dữ liệu nhạy cảm nhất của trường: bài làm, lỗi sai, nhịp học của từng em. UNESCO ban hành hướng dẫn về AI tạo sinh trong giáo dục và nghiên cứu năm 2023 (Miao & Holmes, 2023). Theo thông cáo phát hành cùng hướng dẫn, văn bản kêu gọi chính phủ áp dụng chuẩn bảo vệ dữ liệu và quyền riêng tư, đặt giới hạn tuổi 13 cho việc dùng công cụ AI trong lớp học và đào tạo giáo viên; thông cáo cũng nhận xét ngành giáo dục phần lớn chưa sẵn sàng tích hợp các công cụ này về mặt đạo đức và sư phạm (UNESCO, 2023). Yêu cầu chi tiết hơn cần đọc trong toàn văn hướng dẫn.

Từ đó có ba nguyên tắc thực hành. Không đưa thông tin định danh cá nhân (PII) hay bài làm nhạy cảm lên nền tảng AI công cộng. AI chỉ đề xuất, không ra quyết định độc lập ở tác vụ tác động cao như chấm thi, đánh giá tâm lý hay định hướng học tập; giáo viên thẩm định và chịu trách nhiệm cuối cùng. Ghi lại dữ liệu nào đi đâu để truy lại khi có sự cố.

Quyền riêng tư còn va chạm với khả năng tái lập. Dữ liệu Khan Academy trong Piech et al. (2015) được ẩn danh và chỉ nhóm tác giả được truy cập theo thoả thuận bảo vệ quyền riêng tư, đúng với lợi ích của học sinh. Hệ quả là Khajah et al. (2016) không thể kiểm tra lại con số 0,85. Bộ dữ liệu công khai như ASSISTments, hoặc dữ liệu mô phỏng kèm mã nguồn, là cách dung hoà. Khung quản trị AI rộng hơn, như EU AI Act, có trong bài Quản trị và điều chỉnh AI.

## 8. Checklist thiết kế và những khoảng trống còn lại

Ba câu hỏi gói lại cả bài: quan hệ nội dung có qua được thẩm định chương trình không; ước lượng về học sinh dựa trên bằng chứng nào, bất định bao nhiêu; giáo viên có hiểu, chỉnh và chịu trách nhiệm về đề xuất không. Bảng 5 tách thành chín câu để bạn chấm một công cụ đang dùng hoặc định mua.

**Bảng 5.** Checklist 9 câu cho một hệ thống học tập cá nhân hoá

| Mô hình | Câu hỏi kiểm tra | Dấu hiệu đạt |
|---|---|---|
| Knowledge | 1. Học liệu và quan hệ khái niệm do ai kiểm duyệt? | có chuyên gia môn học, có ngày cập nhật |
| | 2. Câu trả lời có kèm nguồn truy vết được không? | dẫn đến đoạn học liệu cụ thể |
| | 3. Có kiểm tra độ trung thành với nguồn không? | có quy trình kiểm tra định kỳ |
| Student | 4. Mô hình được đánh giá trên dữ liệu giữ lại chưa? | có báo cáo trên dữ liệu không dùng để huấn luyện |
| | 5. AUC hay độ chính xác được tính thế nào? | ghi rõ gộp mọi lượt hay trung bình theo kỹ năng |
| | 6. Giáo viên có thấy mức bất định của ước lượng không? | hiển thị bằng chứng đi kèm |
| Instructional | 7. Hệ thống có đưa sẵn đáp án không? | hỏi gợi mở, gợi ý từng bước |
| | 8. Giáo viên có sửa, bác bỏ được đề xuất không? | có thao tác bác bỏ và ghi lý do |
| | 9. Hiệu quả có được đo khi học sinh **không** dùng công cụ không? | có bài kiểm tra không có AI |

Câu 9 hay bị bỏ qua nhất. Kết quả của Bastani et al. (2025) cho thấy vì sao không nên bỏ: công cụ làm điểm luyện tập tăng vọt có thể đang làm thay học sinh.

Bằng chứng hiện có còn ba khoảng trống. RCT dài hạn cho gia sư LLM còn rất ít: nghiên cứu của Kestin et al. (2025) chỉ kéo dài hai buổi học, trong khi với ITS, Pane et al. (2014) chỉ thấy hiệu quả từ năm thứ hai. Đo kết quả học sau khi bỏ công cụ nên là việc mặc định, không phải ngoại lệ. Và bối cảnh còn hẹp: một lớp vật lý đại học, học sinh trung học học toán, gia sư trực tuyến K-12; kết quả chưa suy rộng được sang mọi môn, mọi lứa tuổi hay lớp học Việt Nam, nơi sĩ số, chương trình và hạ tầng khác.

## 9. Kết luận

Hơn bốn mươi năm sau bài toán 2 sigma, công nghệ đã đi từ luật chuyên gia sang mạng nơ-ron rồi LLM, nhưng câu hỏi vẫn vậy: làm sao để mỗi học sinh có hỗ trợ gần với một gia sư giỏi. Câu trả lời không nằm ở độ sâu hay kích cỡ của mô hình. DKT không hơn BKT nhiều như từng báo cáo khi được đo công bằng; GPT-4 giúp hay hại tuỳ có guardrail hay không. Điều quyết định là vòng bằng chứng – quyết định – phản hồi có giữ được mục tiêu học tập, có giải thích được, và giáo viên có còn quyền phán xét hay không.

Việc làm được ngay: chọn một công cụ AI đang dùng trong lớp, chấm theo chín câu ở Bảng 5. Nếu chỉ có thời gian cho một việc, hãy thêm một bài kiểm tra ngắn mà học sinh làm không có AI, rồi so với điểm luyện tập có AI.

## Tài liệu tham khảo

Abdelrahman, G., Wang, Q., & Nunes, B. (2023). Knowledge tracing: A survey. *ACM Computing Surveys, 55*(11), 1–37. https://doi.org/10.1145/3569576

Alkhatlan, A., & Kalita, J. K. (2018). *Intelligent tutoring systems: A comprehensive historical survey with recent developments* (arXiv:1812.09628). arXiv. https://arxiv.org/abs/1812.09628

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), Article e2422633122. https://doi.org/10.1073/pnas.2422633122

Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. *Educational Researcher, 13*(6), 4–16. https://doi.org/10.3102/0013189X013006004

Corbett, A. T., & Anderson, J. R. (1995). Knowledge tracing: Modeling the acquisition of procedural knowledge. *User Modeling and User-Adapted Interaction, 4*(4), 253–278. https://doi.org/10.1007/BF01099821

Graesser, A. C., Chipman, P., Haynes, B. C., & Olney, A. (2005). AutoTutor: An intelligent tutoring system with mixed-initiative dialogue. *IEEE Transactions on Education, 48*(4), 612–618. https://doi.org/10.1109/TE.2005.856149

Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: An RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports, 15*, Article 17458. https://doi.org/10.1038/s41598-025-97652-6

Khajah, M., Lindsey, R. V., & Mozer, M. C. (2016). *How deep is knowledge tracing?* (arXiv:1604.02416). arXiv. https://arxiv.org/abs/1604.02416

Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. *Review of Educational Research, 86*(1), 42–78. https://doi.org/10.3102/0034654315581420

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks* (arXiv:2005.11401). arXiv. https://arxiv.org/abs/2005.11401

Ma, W., Adesope, O. O., Nesbit, J. C., & Liu, Q. (2014). Intelligent tutoring systems and learning outcomes: A meta-analysis. *Journal of Educational Psychology, 106*(4), 901–918. https://doi.org/10.1037/a0037123

Miao, F., & Holmes, W. (2023). *Guidance for generative AI in education and research*. UNESCO. https://doi.org/10.54675/EWZM9535

Pane, J. F., Griffin, B. A., McCaffrey, D. F., & Karam, R. (2014). Effectiveness of Cognitive Tutor Algebra I at scale. *Educational Evaluation and Policy Analysis, 36*(2), 127–144. https://doi.org/10.3102/0162373713507480

Pelánek, R. (2017). Bayesian knowledge tracing, logistic models, and beyond: An overview of learner modeling techniques. *User Modeling and User-Adapted Interaction, 27*(3–5), 313–350. https://doi.org/10.1007/s11257-017-9193-2

Piech, C., Spencer, J., Huang, J., Ganguli, S., Sahami, M., Guibas, L., & Sohl-Dickstein, J. (2015). *Deep knowledge tracing* (arXiv:1506.05908). arXiv. https://arxiv.org/abs/1506.05908

Steenbergen-Hu, S., & Cooper, H. (2014). A meta-analysis of the effectiveness of intelligent tutoring systems on college students' academic learning. *Journal of Educational Psychology, 106*(2), 331–347. https://doi.org/10.1037/a0034752

UNESCO. (2023, September 7). *UNESCO: Governments must quickly regulate generative AI in schools* [Press release]. https://www.unesco.org/en/articles/unesco-governments-must-quickly-regulate-generative-ai-schools

VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. *Educational Psychologist, 46*(4), 197–221. https://doi.org/10.1080/00461520.2011.611369

Wang, R. E., Ribeiro, A. T., Robinson, C. D., Loeb, S., & Demszky, D. (2024). *Tutor CoPilot: A human-AI approach for scaling real-time expertise* (arXiv:2410.03017). arXiv. https://arxiv.org/abs/2410.03017
