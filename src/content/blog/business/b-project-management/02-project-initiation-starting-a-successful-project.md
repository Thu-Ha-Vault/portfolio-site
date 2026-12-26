---
title: 'Từ SMART đến OKR: đặt mục tiêu và đo thành công khi khởi tạo dự án'
type: article
tags:
  - article
  - business
  - project-management
  - goal-setting
  - okr
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 02 - Project Initiation -
  Starting a Successful Project.md
url: /blog/project-initiation-starting-a-successful-project/
topic: business
updated: '2026-11-30'
date: '2026-11-30'
status: draft
order: 2
translationUrl: /en/blog/project-initiation-starting-a-successful-project/
translationTitle: 'From SMART to OKRs: Setting Goals and Measuring Success at Project Kickoff'
description: >-
  SMART, OKR hay learning goal? Goal-setting theory, stretch goal, tiêu chí
  thành công dự án, HEART, RACI và ROI có chiết khấu, kèm checklist.
isIndex: false
---
SMART và OKR là hai khung đặt mục tiêu phổ biến nhất khi khởi tạo dự án, nhưng chúng kéo về hai phía: SMART đòi mục tiêu khả thi, còn tài liệu OKR của Google chấp nhận rằng OKR tham vọng chỉ đạt trung bình 0.7 trên thang 1.0. Goal-setting theory của Locke và Latham, xây dựng từ hàng trăm nghiên cứu trong hơn nửa thế kỷ, cho biết khi nào mục tiêu khó giúp ích, khi nào nên đặt mục tiêu học hỏi (learning goal) thay cho mục tiêu kết quả. Hai con số làm mốc cho bài: mục tiêu nhóm cụ thể và khó cho hiệu ứng d = 0,80 so với mục tiêu không cụ thể (Kleingeld et al., 2011), còn việc làm đúng hạn, đúng ngân sách, đúng phạm vi chỉ tương quan r = 0,6 với thành công tổng thể trên 1.386 dự án (Serrador & Turner, 2015). Bài dành cho PM mới, product owner, founder và người ôn CAPM, kèm bảng chọn loại mục tiêu, hộp tính ROI có chiết khấu và checklist một trang.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Mục tiêu **cụ thể và khó** thường cho kết quả tốt hơn "cố hết sức", nhưng hiệu ứng yếu đi khi nhiệm vụ phức tạp; với việc mới, learning goal có thể tốt hơn.
- SMART giữ được phần "cụ thể, đo được, có hạn"; chữ "A" dễ kéo mục tiêu về mức dễ.
- OKR có hai loại: **cam kết** (kỳ vọng 1.0) và **tham vọng** (kỳ vọng trung bình 0.7). Stretch goal làm kết quả phân tán hơn chứ không làm trung bình cao hơn.
- Thành công dự án là "land" (người dùng nhận giá trị), không chỉ "launch" (bàn giao đúng hạn).
- Power–interest grid, RACI và ngưỡng ROI là quy ước điều phối, gần như chưa có bằng chứng thực nghiệm về hiệu quả.

</div>

## 1. Goal-setting theory: điều đã được chứng minh

Câu hỏi "mục tiêu tốt nên chắc chắn đạt hay nên khó" có thể trả lời bằng bằng chứng. Goal-setting theory (lý thuyết đặt mục tiêu) của Edwin Locke và Gary Latham là thước đo cho mọi công cụ ở các mục sau.

### 1.1. Phát hiện lõi

Bài tổng kết 35 năm của Locke và Latham (2002) gom lại các phát hiện lõi, cơ chế, điều kiện điều tiết (moderator) và giới hạn của lý thuyết. Phát hiện trung tâm: người được giao mục tiêu cụ thể và khó bỏ ra nhiều nỗ lực hơn và bền bỉ hơn so với người có mục tiêu dễ hoặc chỉ được dặn "cố hết sức" (do your best). Hiệu ứng lớn cỡ nào thì hai meta-analysis ở mục 1.3 và 1.4 trả lời bằng con số.

Bài nhìn lại nửa thế kỷ của Locke và Latham (2019) nhấn mạnh hai điểm. Thứ nhất, lý thuyết được xây bằng **quy nạp**: tổng hợp từ hàng trăm nghiên cứu rồi mới khái quát, không suy ra từ một tiên đề. Thứ hai, kết quả lặp lại qua nhiều kiểu người tham gia, nhiệm vụ, quốc gia, thiết kế nghiên cứu và cấp phân tích, từ cá nhân tới nhóm, bộ phận và tổ chức.

### 1.2. Cơ chế và điều kiện điều tiết

Mục tiêu tác động qua một số cơ chế (mediator): hướng sự chú ý vào việc liên quan, huy động nỗ lực, kéo dài sự bền bỉ, và thúc đẩy người ta tìm chiến lược làm việc tốt hơn (Locke & Latham, 2002). Cơ chế thứ tư quan trọng với dự án: Seijts và Latham (2001) thấy số chiến lược phù hợp mà người tham gia tìm ra tương quan dương với hiệu suất.

Hiệu ứng mạnh hay yếu phụ thuộc moderator. Locke và Latham (2002) nêu ba moderator chính: cam kết với mục tiêu (goal commitment), được nâng lên khi kết quả quan trọng với người làm và khi họ tin vào năng lực bản thân (self-efficacy); phản hồi (feedback) về tiến độ; và độ phức tạp của nhiệm vụ (task complexity).

```mermaid
flowchart TB
    G["Mục tiêu cụ thể và khó"] --> M["Cơ chế: chú ý, nỗ lực,<br/>bền bỉ, chiến lược"]
    M --> P["Hiệu suất"]
    C["Moderator: cam kết (tăng nhờ tầm quan trọng,<br/>self-efficacy) và phản hồi"] -.-> M
    T["Độ phức tạp nhiệm vụ"] -.-> P
```
*Hình 1. Mô hình rút gọn của goal-setting theory: mục tiêu tác động lên hiệu suất qua các cơ chế, mạnh hay yếu tuỳ moderator. Tự vẽ theo Locke và Latham (2002) và Wood et al. (1987).*

Trong thực hành dự án, nhiều thói quen quen thuộc chính là moderator: công bố OKR cho cả đội (tăng cam kết), giao người chịu trách nhiệm từng key result (cam kết), họp check-in định kỳ (phản hồi). Moderator ít được nhắc nhất lại là độ phức tạp nhiệm vụ.

### 1.3. Khi mục tiêu khó không giúp: task complexity và learning goal

Wood, Mento và Locke (1987) gộp 125 nghiên cứu từ 1966 đến 1985 và thấy hiệu ứng mục tiêu mạnh nhất ở nhiệm vụ dễ như đo thời gian phản xạ hay brainstorm (d = 0,76) và yếu nhất ở nhiệm vụ phức tạp như mô phỏng kinh doanh, công việc khoa học và kỹ thuật, năng suất nghiên cứu của giảng viên (d = 0,42). Mục tiêu vẫn có ích với việc phức tạp, nhưng hiệu ứng chỉ còn khoảng một nửa.

Kanfer và Ackerman (1989) làm ba thí nghiệm với 1.010 học viên Không quân Mỹ học nhiệm vụ điều phối không lưu, thay đổi thời điểm đặt mục tiêu (đầu hay muộn trong quá trình luyện tập) trong một khung lý thuyết gắn động lực với tài nguyên chú ý. Hàm ý thường được rút ra: lúc mới học một kỹ năng phức tạp, mục tiêu hiệu suất có thể chiếm phần chú ý lẽ ra dành cho việc học.

Seijts và Latham (2001) kiểm tra trực tiếp ý này với 96 người làm một nhiệm vụ xếp lịch lớp học, loại nhiệm vụ cần học cách làm. Mục tiêu kết quả cụ thể và khó cho hiệu suất **thấp hơn** lời dặn "cố hết sức", còn mục tiêu học hỏi cụ thể và khó (ví dụ "tìm ra N chiến lược") cho hiệu suất **cao hơn** "cố hết sức". Cam kết với mục tiêu cũng cao hơn ở nhóm learning goal. Locke và Latham (2019) coi câu hỏi "khi nào đặt learning goal thay cho performance goal" là một trong những phát hiện mới của lý thuyết sau năm 1990.

Hàm ý cho dự án: nếu đội chưa biết cách làm (công nghệ mới, sản phẩm mới), đặt mục tiêu kết quả thật khó ngay từ đầu có thể phản tác dụng. Giai đoạn khám phá cần mục tiêu học hỏi; khi cách làm đã rõ thì mới chuyển sang mục tiêu kết quả khó. Ý này cũng xuất hiện trong tâm lý học giáo dục, nơi đặt mục tiêu là một phần của tự điều chỉnh việc học ([Educational Psychology](/blog/educational-psychology/)).

<div class="callout callout-example">
<p class="callout-title">Learning goal trông như thế nào</p>

Mục tiêu kết quả: "giảm thời gian phản hồi API xuống 200 ms trong sprint này". Mục tiêu học hỏi tương ứng khi đội chưa từng tối ưu hệ thống này: "trong hai tuần, đo và xếp hạng ba nguồn gây chậm lớn nhất, thử ít nhất hai cách xử lý cho mỗi nguồn". Mục tiêu học hỏi vẫn cụ thể, vẫn có hạn và vẫn khó; chỉ khác là nó đo **hiểu biết và chiến lược**, không đo con số đầu ra.

</div>

### 1.4. Ở cấp nhóm

Dự án là việc của nhóm, nên kết quả của Kleingeld, van Mierlo và Arends (2011) sát với thực tế hơn. Meta-analysis này cho thấy mục tiêu nhóm cụ thể và khó cho hiệu suất nhóm cao hơn hẳn mục tiêu không cụ thể (d = 0,80; k = 23 effect size); tính chung mọi loại mục tiêu nhóm, d = 0,56 (k = 49). Con số lớn nhất của meta-analysis lại thuộc về mục tiêu cá nhân trong nhóm phụ thuộc lẫn nhau: mục tiêu "egocentric" (tối đa hoá thành tích cá nhân) cho hiệu ứng âm rất lớn, d = −1,75 (k = 6), còn mục tiêu "groupcentric" (tối đa hoá đóng góp cho nhóm) cho d = 1,20 (k = 4).

![Effect size của mục tiêu theo hai meta-analysis](/vault-assets/bv-02-project-initiation-starting-a-success-2-1f3fccbe.webp)
*Hình 2. Effect size của mục tiêu theo hai meta-analysis. Số liệu từ abstract của Wood et al. (1987) và Kleingeld et al. (2011).*

Cấp nhóm khác cấp cá nhân ở một điểm: Kleingeld et al. không thấy task complexity điều tiết hiệu ứng, trong khi Wood et al. thấy rõ điều đó ở cấp cá nhân. Nhóm tác giả cũng ghi nhận rất ít nghiên cứu thực địa gần đây về mục tiêu nhóm trong tổ chức. Vì vậy suy rộng từ thí nghiệm sang mục tiêu cấp dự án là ngoại suy có lý, chưa phải kết luận chắc chắn.

**Bảng 1. Goal-setting theory tóm tắt cho người làm dự án**

| Phát hiện | Bằng chứng | Giới hạn | Áp dụng khi khởi tạo dự án |
|---|---|---|---|
| Cụ thể + khó > "cố hết sức" hoặc dễ | Tổng kết 35 và 50 năm; d = 0,80 ở cấp nhóm | Chủ yếu thí nghiệm, nhiệm vụ ngắn | Viết mục tiêu có con số, có hạn |
| Cần cam kết và phản hồi | Tổng kết lý thuyết | Khó đo cam kết thật | Công bố mục tiêu, check-in định kỳ |
| Hiệu ứng yếu ở nhiệm vụ phức tạp | d = 0,76 vs 0,42 (cá nhân) | Cấp nhóm không thấy điều tiết | Giai đoạn mới dùng learning goal |
| Mục tiêu cá nhân phải gắn với nhóm | d = −1,75 vs 1,20 | k nhỏ (6 và 4) | KR cá nhân đo đóng góp cho kết quả dự án |

## 2. SMART, OKR hay learning goal: chọn loại mục tiêu nào

Bốn loại mục tiêu dưới đây khác nhau chủ yếu ở **độ khó mong đợi** và **cách đọc kết quả**.

**Bảng 2. Bốn loại mục tiêu khi khởi tạo dự án**

| Loại | Độ khó | Cách chấm | Dùng khi | Rủi ro |
|---|---|---|---|---|
| SMART | Khả thi | Đạt / không đạt | Việc quen, cam kết với khách hàng | Đặt dễ để chắc đạt |
| OKR cam kết | Phải đạt | Kỳ vọng 1.0 | Mốc hợp đồng, ngân sách cố định | Thiếu tham vọng |
| OKR tham vọng | Có vẻ quá sức | Trung bình 0.7 là tốt | Danh mục nhiều dự án, chi phí thất bại thấp | Phương sai cao, gaming nếu gắn thưởng |
| Learning goal | Khó về hiểu biết | Số chiến lược, giả thuyết đã kiểm | Việc mới, chưa biết cách làm | Khó nối với kết quả kinh doanh |

Quy trình chọn có thể tóm trong bốn câu hỏi:

1. Đội đã biết cách làm việc này chưa? Chưa thì bắt đầu bằng learning goal (Seijts & Latham, 2001).
2. Có bên ngoài phụ thuộc vào kết quả không (khách hàng, hợp đồng, phòng ban khác)? Có thì dùng SMART hoặc OKR cam kết.
3. Tổ chức có chịu được nhiều lần không đạt không? Có thì mới thêm OKR tham vọng (Sitkin et al., 2011).
4. Điểm OKR có bị nối với thưởng phạt cá nhân không? Có thì không đặt OKR tham vọng cho người đó (Ordóñez et al., 2009).

Thử áp bốn câu hỏi vào hai dự án cùng khởi động một quý. Dự án thứ nhất chuyển dữ liệu khách hàng sang hệ thống CRM mới: đội đã làm việc tương tự, phòng kinh doanh phụ thuộc vào ngày chuyển, và trượt hạn thì tốn kém. Câu trả lời dẫn tới SMART hoặc OKR cam kết, ví dụ "chuyển 100% hồ sơ khách hàng đang hoạt động trước ngày 31/3, lỗi dữ liệu dưới 0,5%". Dự án thứ hai thử một tính năng gợi ý bằng AI cho sản phẩm: đội chưa biết mô hình nào hợp với dữ liệu, chưa ai phụ thuộc vào kết quả, và thất bại chỉ tốn vài tuần. Câu trả lời dẫn tới learning goal cho tháng đầu, rồi OKR tham vọng khi đã có nguyên mẫu. Cùng một đội, cùng một quý, hai dự án cần hai loại mục tiêu khác nhau.

Các mục 3 và 4 xem kỹ từng công cụ: SMART giữ được gì, OKR và stretch goal thật sự làm gì với kết quả.

## 3. SMART dưới kính lúp

SMART là từ viết tắt quen thuộc nhất trong quản lý: Specific (cụ thể), Measurable (đo được), Attainable hoặc Achievable (khả thi), Relevant (liên quan), Time-bound (có thời hạn). Chữ "A" và "R" có nhiều biến thể (achievable, actionable, assignable, realistic, relevant), và chính sự trôi nghĩa đó cho thấy SMART là một quy ước thực hành chứ không phải một mô hình đã chuẩn hoá.

Ví dụ: "tăng doanh thu 5% trong năm, khi năm trước tăng 3%". Mục tiêu này cụ thể, đo được, có hạn. Nó khả thi nếu chia đều thành khoảng 1,25% mỗi quý (tính theo tăng trưởng kép thì khoảng 1,23% mỗi quý) và thị trường không biến động mạnh.

### 3.1. Chỗ SMART khớp lý thuyết

S và M khớp với lõi goal-setting theory: mục tiêu cụ thể và có thước đo thì có phản hồi, và có phản hồi thì người làm điều chỉnh được nỗ lực (Locke & Latham, 2002). T tạo mốc kiểm tra. Ba chữ này là phần đáng giữ.

### 3.2. Chỗ SMART lệch

Swann et al. (2023) tổng quan phản biện việc dùng SMART trong thúc đẩy vận động thể lực và kết luận SMART không dựa trên lý thuyết khoa học, không nhất quán với bằng chứng thực nghiệm, không xét loại mục tiêu, không được áp dụng nhất quán, thiếu hướng dẫn chi tiết, có tiêu chí trùng lặp, không được dùng như ý định ban đầu và có nguy cơ gây hại. Đây là bằng chứng từ lĩnh vực sức khoẻ; áp dụng sang quản lý dự án là lập luận tương tự, không phải bằng chứng trực tiếp.

Hai chữ đáng lo nhất trong bối cảnh dự án:

- **A (Attainable)**, và **R** khi hiểu là realistic, kéo mục tiêu về phía dễ, ngược với phát hiện "khó hơn thì hiệu suất cao hơn, nếu có cam kết". Người đặt mục tiêu biết sẽ bị đánh giá theo đạt/không đạt sẽ có động cơ chọn mức chắc ăn.
- **M (Measurable)** đẩy sự chú ý về thứ dễ đo. Kerr (1975) mô tả hệ thống thưởng "trả công" cho hành vi A trong khi người thưởng thật ra mong hành vi B. Campbell (1979) đưa ra nhận định thường được gọi là định luật Campbell: một chỉ số định lượng càng được dùng để ra quyết định xã hội thì càng chịu áp lực bị làm méo và càng dễ làm méo chính quá trình nó đo. Đo "số cuộc họp mỗi tuần" là vô nghĩa; đổi sang "số tính năng mỗi kỹ sư" thì có nghĩa hơn nhưng lại mời gọi việc chia nhỏ tính năng.

### 3.3. Dùng SMART cho đúng

Giữ S, M, T làm bộ lọc rõ ràng. Thay câu hỏi "có khả thi không?" bằng hai câu: "đây là mục tiêu kết quả hay mục tiêu học hỏi?" và "nhiệm vụ có phức tạp, có mới với đội không?". Với chữ M, luôn ghi kèm một chỉ số đối trọng để bắt hành vi lách chỉ số.

## 4. OKR, stretch goal và con số 0.7

### 4.1. OKR là gì và ai tạo ra nó

OKR (Objectives and Key Results) gồm một **objective** định tính, truyền cảm hứng, và thường 2–3 **key result** đo được cho biết objective đã đạt tới đâu. Chu kỳ thường là một quý đến nửa năm, mỗi key result được chấm từ 0.0 đến 1.0.

Phương pháp này do Andy Grove xây dựng ở Intel; John Doerr học từ Grove, đặt tên "OKRs" và giới thiệu cho các nhà sáng lập Google năm 1999 (What Matters, n.d.; Doerr, 2018). Grove trình bày cách quản lý theo mục tiêu ở Intel trong *High Output Management* (Grove, 1983).

### 4.2. OKR cam kết và OKR tham vọng

Lời khuyên "điểm trung bình 0.6–0.7 là tốt, đạt 1.0 nghĩa là đặt quá dễ" hay được nhắc như quy tắc chung. Tài liệu OKR của Google phân biệt rõ hơn (Google, n.d.):

- **OKR cam kết (committed)**: đội đồng ý làm bằng được, điều chỉnh lịch và nguồn lực để đạt; điểm kỳ vọng là 1.0, thấp hơn thì phải giải thích.
- **OKR tham vọng (aspirational)**: thể hiện điều muốn đạt dù chưa biết cách làm hay chưa đủ nguồn lực; điểm kỳ vọng trung bình 0.7, phương sai cao.

Như vậy mức 0.7 chỉ đúng cho loại thứ hai. Áp nó lên một mốc bàn giao hợp đồng là sai loại.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp khi chấm OKR</p>

Một đội có ba key result: KR1 cam kết (phát hành bản 2.0 đúng hạn) đạt 0.6, KR2 và KR3 tham vọng đạt 0.8 và 0.7. Điểm trung bình 0.7 trông "đúng chuẩn", nhưng nó che mất việc KR1, thứ khách hàng đang chờ, đã trượt. Tính trung bình chung hai loại OKR làm mất tín hiệu quan trọng nhất. Cách an toàn hơn là báo cáo riêng: OKR cam kết theo đạt/chưa đạt kèm lý do, OKR tham vọng theo điểm và bài học rút ra.

</div>

Phân biệt này cũng giải thích vì sao SMART và OKR không mâu thuẫn như vẻ ngoài. SMART gần với OKR cam kết: mục tiêu mà người khác dựa vào. OKR tham vọng là một loại mục tiêu khác, có chủ ý cho phép không đạt trọn.

### 4.3. Stretch goal trong lý thuyết

Sitkin et al. (2011) định nghĩa stretch goal là mục tiêu "có vẻ bất khả thi" với tổ chức và xây một khung contingency cho câu hỏi: tổ chức nào có vị thế để hưởng lợi từ loại mục tiêu cực đoan này, tổ chức nào hay theo đuổi nó nhất. Kết luận là một nghịch lý: stretch goal hấp dẫn nhất với chính những tổ chức ít chịu nổi rủi ro của nó nhất.

Theo cách đọc của bài này, việc Google coi 0.7 là điểm tốt cho OKR tham vọng có thể xem như một cách giảm chi phí thất bại: không đạt trọn thì không bị tính là thất bại.

### 4.4. Bằng chứng thực nghiệm: phương sai, không phải trung bình

Gary et al. (2017) làm hai thí nghiệm, giao cho người tham gia mục tiêu vừa phải hoặc stretch goal để quản lý một mô phỏng kinh doanh. So với mục tiêu vừa phải, stretch goal giúp một số ít người đạt kết quả rất cao, nhưng nhiều người bỏ stretch goal để tự đặt mục tiêu thấp hơn, hoặc chuyển sang mục tiêu "sống sót" khi đứng trước nguy cơ phá sản. Kết quả là phương sai hiệu suất cao hơn, phân phối lệch phải, và **không có tác động chính dương** lên hiệu suất. Khoảng cách lớn giữa mục tiêu và kết quả làm người tham gia chấp nhận rủi ro nhiều hơn, giảm cam kết, và cho hiệu suất điều chỉnh theo rủi ro thấp hơn.

![Hình khái niệm với dữ liệu mô phỏng (5.000 điểm mỗi nhóm, cùng trung bình): stretch goal làm phân phối kết quả rộng hơn và lệch phải](/vault-assets/bv-02-project-initiation-starting-a-success-1-97992de3.webp)
*Hình 3. Hình khái niệm với dữ liệu mô phỏng (5.000 điểm mỗi nhóm, cùng trung bình): stretch goal làm phân phối kết quả rộng hơn và lệch phải. Hình minh hoạ mô tả trong abstract của Gary et al. (2017), không dùng số liệu của bài báo.*

Hàm ý: OKR tham vọng hợp với danh mục nhiều dự án, nơi vài thành công lớn bù cho nhiều lần trượt và chi phí trượt thấp. Với một dự án đơn lẻ, ngân sách cố định, hạn chót cứng, nên dùng OKR cam kết.

### 4.5. OKR trong nghiên cứu

Bằng chứng học thuật trực tiếp về OKR còn mỏng. Stray et al. (2022) nghiên cứu tình huống hai đội trong một dự án Agile quy mô lớn làm việc phân tán, quan sát cuộc họp và phỏng vấn 17 người. OKR giúp chia sẻ kiến thức, căn chỉnh mục tiêu giữa các đội và cho cái nhìn liên đội; điểm khó là viết key result sao cho căn chỉnh và tạo động lực. Bài viết này chưa tìm thấy thử nghiệm có đối chứng nào về hiệu quả của OKR; sách thực hành như Doerr (2018) dựa chủ yếu trên câu chuyện doanh nghiệp.

## 5. Khi mục tiêu "đi hoang": tác dụng phụ và tranh luận

Ordóñez et al. (2009) lập luận rằng lợi ích của đặt mục tiêu đã bị thổi phồng và tác hại có hệ thống bị bỏ qua. Họ liệt kê sáu tác dụng phụ: tập trung hẹp bỏ quên những mảng không có mục tiêu, lệch khẩu vị rủi ro, hành vi phi đạo đức tăng, cản trở việc học, ăn mòn văn hoá tổ chức, và giảm động lực nội tại. Họ đề nghị coi mục tiêu như thuốc kê đơn cần liều lượng và theo dõi.

Bằng chứng thí nghiệm cho tác dụng phụ thứ ba đến từ Schweitzer et al. (2004): người có mục tiêu chưa đạt dễ gian lận hơn người chỉ được dặn cố hết sức, có hay không có thưởng tiền, và mạnh nhất khi họ **suýt** đạt mục tiêu.

Locke và Latham (2009) phản biện gay gắt: Ordóñez et al. dựa vào giai thoại, trích dẫn không đại diện, và hầu hết các cạm bẫy đã được chính họ công bố trước đó. Latham và Locke (2006) có riêng một bài về cách tăng lợi ích và tránh cạm bẫy của đặt mục tiêu.

Gạt phần tranh cãi về phương pháp sang một bên, cả hai phía đều thừa nhận mục tiêu có tác dụng mạnh, nên dùng sai thì gây hại. Với OKR dự án, điều đó dẫn tới bốn quy tắc:

1. Không gắn điểm OKR tham vọng với đánh giá hay thưởng cá nhân.
2. Chọn key result là **kết quả** (outcome), không chỉ là sản lượng (output).
3. Mỗi key result kèm một chỉ số đối trọng: tăng adoption kèm tỉ lệ lỗi, tăng tốc độ kèm tỉ lệ làm lại.
4. Với việc mới, đặt learning goal trước.

## 6. Từ "launch" đến "land": tiêu chí thành công dự án

"Launch" là bàn giao sản phẩm; "land" là khi người dùng thật sự nhận giá trị. Tiêu chí thành công (success criteria) cần đo cả hai.

### 6.1. Triple constraint và giới hạn của nó

Triple constraint (ràng buộc ba mặt) gồm phạm vi, thời gian và chi phí, với chất lượng thường đặt ở giữa; trong Agile, thời gian và chi phí thường cố định còn phạm vi linh hoạt ([Agile Project Management](/blog/agile-project-management/)). Atkinson (1999) gọi chi phí, thời gian và chất lượng là "hai phỏng đoán và một hiện tượng" và kêu gọi chấp nhận các tiêu chí khác.

Nghiên cứu về thành công dự án tách hai khái niệm: **thành công quản lý dự án** (project management success, làm đúng hạn, ngân sách, phạm vi) và **thành công dự án** (project success, sản phẩm tạo ra giá trị). Jugdev và Müller (2005) mô tả cách hiểu dịch chuyển từ giai đoạn thực thi sang toàn bộ vòng đời dự án và sản phẩm; Ika (2009) phân tích bài trên PMJ và IJPM giai đoạn 1986–2004 và thấy nghiên cứu đa dạng về mọi mặt trừ nhận thức luận và phương pháp. Shenhar et al. (2001) mô tả thành công là khái niệm đa chiều và mang tính chiến lược.

### 6.2. Thành công theo thời gian và theo stakeholder

Turner và Zolin (2012) chỉ ra rằng các stakeholder khác nhau đánh giá thành công khác nhau, và đánh giá thay đổi theo thời gian, có khi vài tháng hay vài năm sau bàn giao. Họ phát triển thang đo với 152 quản lý dự án lớn, gồm hai thang yếu tố thành công và bảy thang hài lòng của stakeholder, như các chỉ báo dẫn trước (leading indicator) vượt khỏi triple constraint. Đây là cơ sở lý thuyết cho "land".

```mermaid
flowchart TB
    A["Khởi tạo: viết success criteria<br/>theo stakeholder và mốc thời gian"] --> B["Launch: bàn giao<br/>(hạn, ngân sách, phạm vi)"]
    B --> C["Vài tuần sau: adoption,<br/>task success"]
    C --> D["Vài tháng sau: retention,<br/>hài lòng của người dùng"]
    D --> E["Vài năm sau: lợi ích<br/>kinh doanh, chiến lược"]
```
*Hình 4. Từ launch đến land: mỗi mốc thời gian có tiêu chí và người đánh giá riêng. Tự vẽ theo Turner và Zolin (2012).*

### 6.3. Hiệu quả thực thi giải thích được bao nhiêu

Serrador và Turner (2015) khảo sát 1.386 dự án: hiệu quả thực thi tương quan với thành công tổng thể ở mức r = 0,6, R² = 0,36. Hiệu quả quan trọng nhưng chỉ giải thích khoảng một phần ba phương sai; khoảng hai phần ba còn lại nằm ở những thứ "launch" không đo. Dữ liệu là tự báo cáo nên cần đọc thận trọng.

### 6.4. Happiness, adoption, engagement: nguồn gốc HEART

Bộ chỉ số happiness, adoption, engagement hay dùng làm success criteria cho sản phẩm số bắt nguồn từ khung HEART của Rodden, Hutchinson và Fu (2010) ở Google, gồm năm nhóm: **H**appiness, **E**ngagement, **A**doption, **R**etention, **T**ask success. Đi kèm là quy trình **Goals – Signals – Metrics**: viết mục tiêu, chọn tín hiệu hành vi cho thấy mục tiêu đạt, rồi mới chọn chỉ số. Bỏ retention đi là bỏ chỉ số trả lời trực tiếp câu "người dùng có quay lại không".

**Bảng 3. Launch và land qua các chiều thành công**

| Mốc | Tiêu chí ví dụ | Chiều thành công |
|---|---|---|
| Launch | Đúng hạn, trong ngân sách, đủ phạm vi | Hiệu quả thực thi (Serrador & Turner, 2015) |
| Land ngắn hạn | Adoption, task success | Tác động lên người dùng (Shenhar et al., 2001) |
| Land trung hạn | Retention, hài lòng | Đánh giá của nhiều stakeholder (Turner & Zolin, 2012) |
| Land dài hạn | Doanh thu, vị thế | Thành công dự án, không chỉ quản lý dự án (Jugdev & Müller, 2005) |

### 6.5. Một nguồn duy nhất cho tiêu chí

Giả sử bản đề xuất dự án ghi "80% khách hài lòng sau 3 tháng" còn project charter ghi "90% sau 6 tháng". Đến tháng thứ ba, đội không biết dự án đã thành công hay chưa. Success criteria nên nằm ở một chỗ, có chữ ký của sponsor, và mọi tài liệu khác chỉ trỏ về chỗ đó.

Goals – Signals – Metrics giúp viết tiêu chí ở chỗ duy nhất ấy cho gọn. Lấy ví dụ một dịch vụ giao cây cảnh định kỳ cho văn phòng:

1. **Goal**: khách văn phòng thấy dịch vụ đáng tiếp tục dùng.
2. **Signal**: khách gia hạn hợp đồng; ít yêu cầu thay cây chết.
3. **Metric**: tỉ lệ gia hạn sau 12 tháng (retention); số yêu cầu thay cây trên 100 cây mỗi quý (task success ngược); điểm hài lòng khảo sát quý (happiness).

Mỗi metric cần thêm ba thông tin: ai đo, đo bao lâu một lần, và mốc nào thì tính là đạt. Thiếu ba thông tin này, success criteria chỉ là danh sách mong muốn.

## 7. Stakeholder grid, RACI và ROI: quy ước thực hành, bằng chứng mỏng

### 7.1. Power–interest grid

Ma trận power–interest xếp stakeholder vào bốn ô theo quyền lực và mức quan tâm. Nó thường được gán cho Mendelow (1981), nhưng bài hội nghị gốc mô tả một mô hình contingency nối phạm vi và kỹ thuật quét môi trường với **độ biến động của môi trường** và **quyền lực của stakeholder**; trục "interest" xuất hiện ở các phiên bản về sau. Mitchell, Agle và Wood (1997) đưa ra khung đầy đủ hơn: mức nổi bật (salience) của stakeholder dựa trên ba thuộc tính quyền lực, tính chính đáng và tính cấp bách. Bryson (2004) tổng hợp nhiều kỹ thuật nhận diện và phân tích stakeholder cho khu vực công.

Lưới 2×2 có ích như bước đầu: buộc đội liệt kê ai bị ảnh hưởng và ai có thể chặn dự án. Giới hạn của nó là coi vị trí stakeholder là cố định, trong khi khung salience nhắc rằng một nhóm ít quyền lực có thể đột nhiên trở nên cấp bách. Nên xem lại lưới ở mỗi mốc lớn.

### 7.2. RACI

RACI (Responsible, Accountable, Consulted, Informed) giao vai trò cho từng việc. McGrath và Whitty (2018) tách **responsibility** (nghĩa vụ thực hiện tốt một việc) khỏi **accountability** (trách nhiệm bảo đảm việc đó được làm tốt), và giải quyết một khó khăn khi áp accountability vào bảng RACI. Đây là cơ sở khái niệm cho quy tắc mỗi việc chỉ một "A". Bài viết này chưa tìm thấy nghiên cứu thực nghiệm về hiệu quả của RACI. Với dự án nhỏ, ít người, RACI đầy đủ dễ thành giấy tờ thừa.

### 7.3. ROI: con số cần khung thời gian

ROI = (lợi ích − chi phí) / chi phí. Ví dụ: chi phí ban đầu 6.000 USD cộng phí 25 USD/tháng trong 12 tháng là 6.300 USD; lợi ích 10.000 USD; ROI = 3.700 / 6.300 ≈ 58,7%. Ngưỡng "ROI trên 10% là tốt" thiếu khung thời gian, giá trị thời gian của tiền, rủi ro và chi phí cơ hội.

```python
# ROI đơn và NPV với suất chiết khấu 10%/năm
upfront, monthly, months, gain = 6000, 25, 12, 10000
cost = upfront + monthly * months
roi = (gain - cost) / cost
print(f"Chi phí = {cost} USD; ROI đơn = {roi:.1%}")

r_year = 0.10
r_month = (1 + r_year) ** (1/12) - 1          # suất chiết khấu theo tháng
pv_cost = upfront + sum(monthly / (1 + r_month) ** m for m in range(1, months + 1))
print(f"PV chi phí ≈ {pv_cost:,.0f} USD")
for years in (1, 3):
    pv_gain = gain / (1 + r_year) ** years
    npv = pv_gain - pv_cost
    print(f"Lợi ích về sau {years} năm: NPV ≈ {npv:,.0f} USD; NPV/PV chi phí ≈ {npv/pv_cost:.1%}")
print(f"58,7% trong 3 năm ≈ {(1+roi)**(1/3)-1:.1%}/năm (kép); {roi/3:.1%}/năm (chia đều)")
```

Kết quả: PV chi phí ≈ 6.285 USD. Nếu 10.000 USD về sau 1 năm, NPV ≈ 2.806 USD (≈ 44,6% PV chi phí); sau 3 năm, NPV ≈ 1.228 USD (≈ 19,5%). Cùng ROI 58,7% trải trên 3 năm chỉ tương đương khoảng 16,7%/năm lãi kép. Graham và Harvey (2001) khảo sát 392 CFO và thấy phần lớn doanh nghiệp dùng NPV và IRR để thẩm định dự án; doanh nghiệp nhỏ dùng thời gian hoàn vốn (payback) nhiều hơn.

Ba giả định trong đoạn code cần nói rõ khi trình bày cho sponsor: suất chiết khấu 10%/năm, phí tháng trả cuối mỗi tháng, và lợi ích về một lần vào cuối kỳ. Đổi bất kỳ giả định nào thì NPV đổi theo. ROI vẫn hữu ích để so sánh nhanh hai phương án cùng quy mô và cùng khung thời gian; nó không nên là con số duy nhất trong business case. Phần ROI ở cấp chiến dịch marketing, với các chỉ số như ROAS, là một bài toán khác ([Marketing Analytics](/blog/assess-for-success-marketing-analytics-and-measurement/)).

## 8. Case study: viết mục tiêu cho ứng dụng Dictionaire

Dictionaire là một ứng dụng từ điển cho người học tiếng Anh, do một người phát triển. Kế hoạch sản phẩm nêu vấn đề: giúp người học biết chính xác chỗ phát âm sai, hiểu từ đủ sâu để dùng đúng, và lưu lại để dùng lâu dài. Kế hoạch có MVP, giả định phạm vi (chỉ tiếng Anh, thử với người dùng thật, chưa mở rộng), tiến độ Phase 0–5 theo tuần và nguồn lực một người. Đó là **phạm vi** và **sản phẩm bàn giao**; bước tiếp theo là thêm mục tiêu đo được và tiêu chí "land".

**Bảng 4. Từ kế hoạch sang mục tiêu (bản đề xuất minh hoạ, chưa phải số liệu thật)**

| Thành phần | Kế hoạch hiện có | Viết lại |
|---|---|---|
| Phase 3: ghi âm và so sánh IPA | Danh sách việc | Learning goal: thử ít nhất 3 cách căn chỉnh phoneme trên một bộ từ thử, chọn cách cho kết quả chấp nhận được |
| Phase 5: thử với người dùng | Mốc thời gian | Objective "người học tin phản hồi phát âm"; KR1 (cam kết) 20 người dùng thử hoàn thành 5 bài; KR2 (tham vọng) 60% quay lại sau 7 ngày; KR3 (tham vọng) điểm hài lòng ≥ 4/5 |
| Success criteria | Chưa có | Land: retention 30 ngày, tỉ lệ export sang Anki/CSV, đo hằng tháng |
| RACI | Một chủ sở hữu | Chỉ ghi C (người dùng thử) và I (người theo dõi dự án) |

Lý do của từng dòng nối thẳng về các mục trước. Phase 3 là phần mới nhất về kỹ thuật: so sánh bản ghi âm của người học với phiên âm IPA đòi hỏi chọn cách căn chỉnh âm vị mà người phát triển chưa từng làm. Đặt mục tiêu "độ chính xác 90%" lúc này là đặt mục tiêu kết quả khó cho một nhiệm vụ phức tạp, đúng tình huống mà Seijts và Latham (2001) thấy mục tiêu kết quả thua cả "cố hết sức". Learning goal đo số cách đã thử và tiêu chí chọn, nên vẫn cho phản hồi mà không ép một con số chưa có cơ sở.

Phase 5 thì khác: cách làm đã rõ, và câu hỏi là người dùng có nhận giá trị không. Ở đây OKR có ích, với một KR cam kết (đủ người thử để kết luận được) và hai KR tham vọng theo HEART (Rodden et al., 2010). Tách loại KR theo cách của Google (Google, n.d.) giúp đọc kết quả đúng: KR1 trượt là vấn đề kế hoạch, KR2 đạt 0.6 là thông tin về sản phẩm.

Success criteria "land" đo sau phát hành, khi không còn hạn chót nào để bám vào, nên phải ghi sẵn ai đo và bao lâu một lần. RACI đầy đủ với một người phát triển chỉ toàn R và A; giữ C và I là đủ. Cách viết mục tiêu trong project charter ở dự án tổng kết ([Capstone](/blog/capstone-applying-project-management-in-the-real-world/)) đi theo cùng logic này.

## 9. Kết luận và checklist

**Bảng 5. Công cụ – lý thuyết – mức bằng chứng**

| Công cụ | Lý thuyết nền | Mức bằng chứng |
|---|---|---|
| SMART | Goal-setting theory (phần S, M, T) | Trung bình cho S, M; yếu cho cả acronym |
| OKR | Goal-setting theory, phản hồi | Chỉ thực hành + case study |
| Stretch goal | Sitkin et al.; Gary et al. | Trung bình (thí nghiệm) |
| Triple constraint | Thành công quản lý dự án | Trung bình |
| Success criteria / HEART | Turner & Zolin; Rodden et al. | Trung bình |
| Power–interest grid | Mendelow; Mitchell et al. | Chỉ thực hành |
| RACI | McGrath & Whitty | Chỉ thực hành |
| ROI | Tài chính doanh nghiệp | Mạnh cho NPV; yếu cho ngưỡng 10% |

Phần vững nhất là "mục tiêu cụ thể, đo được, có phản hồi" và "thành công nhiều chiều"; phần yếu nhất là các lưới và bảng phân vai, hữu ích để điều phối nhưng chưa được đo hiệu quả.

<div class="callout callout-note">
<p class="callout-title">Checklist một trang khi khởi tạo dự án</p>

1. Mỗi mục tiêu có S, M, T rõ: con số, cách đo, hạn chót.
2. Hỏi "đội đã biết cách làm chưa?" trước khi hỏi "có khả thi không?". Chưa biết thì đặt learning goal.
3. Ghi rõ từng OKR là cam kết (kỳ vọng 1.0) hay tham vọng (trung bình 0.7); báo cáo riêng hai loại.
4. Không gắn điểm OKR tham vọng với đánh giá hay thưởng cá nhân.
5. Mỗi key result có một chỉ số đối trọng.
6. Success criteria có cả launch và land, theo stakeholder và mốc thời gian, nằm ở một tài liệu duy nhất có chữ ký sponsor.
7. Lưới stakeholder được xem lại ở mỗi mốc lớn.
8. RACI chỉ dùng khi đủ nhiều người và việc; mỗi việc một A.
9. ROI luôn đi kèm khung thời gian; dự án nhiều năm thì tính NPV.

</div>

Mục tiêu khó dễ biến thành mục tiêu bất khả thi khi ước lượng lạc quan; đó là chủ đề của bài tiếp theo về lập kế hoạch ([Project Planning](/blog/project-planning-putting-it-all-together/)). Còn để đội dám báo cáo một OKR chỉ đạt 0.3 mà không sợ, cần môi trường làm việc mà bài về thực thi dự án bàn tới ([Project Execution](/blog/project-execution-running-the-project/)). Câu hỏi "thành công là gì" ở đây nối tiếp câu hỏi "vì sao dự án thất bại" của bài mở đầu loạt ([Foundations of Project Management](/blog/foundations-of-project-management/)).

## Câu hỏi thường gặp

**OKR khác SMART thế nào?** SMART là bộ tiêu chí để viết một mục tiêu; OKR là cách tổ chức mục tiêu thành objective định tính và vài key result đo được, chấm điểm theo chu kỳ. Một key result tốt thường cũng đạt S, M, T. Khác biệt lớn nhất nằm ở độ khó: SMART đòi khả thi, OKR tham vọng cố ý vượt sức.

**Stretch goal có hiệu quả không?** Theo hai thí nghiệm của Gary et al. (2017), stretch goal không làm hiệu suất trung bình cao hơn mục tiêu vừa phải; nó làm kết quả phân tán hơn, vài người rất tốt, nhiều người bỏ cuộc hoặc chơi an toàn. Nó hợp khi tổ chức có nhiều phép thử và chịu được thất bại.

**ROI bao nhiêu là tốt?** Không có ngưỡng chung. Con số ROI chỉ có nghĩa khi kèm khung thời gian, và nên so với chi phí vốn của tổ chức; với dự án kéo dài nhiều năm, NPV và IRR cho bức tranh đúng hơn (Graham & Harvey, 2001).

## Tài liệu tham khảo

Atkinson, R. (1999). Project management: Cost, time and quality, two best guesses and a phenomenon, its time to accept other success criteria. *International Journal of Project Management, 17*(6), 337–342. https://doi.org/10.1016/S0263-7863(98)00069-6

Bryson, J. M. (2004). What to do when stakeholders matter: Stakeholder identification and analysis techniques. *Public Management Review, 6*(1), 21–53. https://doi.org/10.1080/14719030410001675722

Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90. https://doi.org/10.1016/0149-7189(79)90048-X

Doerr, J. (2018). *Measure what matters*. Portfolio/Penguin.

Gary, M. S., Yang, M. M., Yetton, P. W., & Sterman, J. D. (2017). Stretch goals and the distribution of organizational performance. *Organization Science, 28*(3), 395–410. https://doi.org/10.1287/orsc.2017.1131

Google. (n.d.). *Google's OKR playbook*. What Matters. https://www.whatmatters.com/resources/google-okr-playbook

Graham, J. R., & Harvey, C. R. (2001). The theory and practice of corporate finance: Evidence from the field. *Journal of Financial Economics, 60*(2–3), 187–243. https://doi.org/10.1016/S0304-405X(01)00044-7

Grove, A. S. (1983). *High output management*. Random House.

Ika, L. A. (2009). Project success as a topic in project management journals. *Project Management Journal, 40*(4), 6–19. https://doi.org/10.1002/pmj.20137

Jugdev, K., & Müller, R. (2005). A retrospective look at our evolving understanding of project success. *Project Management Journal, 36*(4), 19–31. https://doi.org/10.1177/875697280503600403

Kanfer, R., & Ackerman, P. L. (1989). Motivation and cognitive abilities: An integrative/aptitude-treatment interaction approach to skill acquisition. *Journal of Applied Psychology, 74*(4), 657–690. https://doi.org/10.1037/0021-9010.74.4.657

Kerr, S. (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal, 18*(4), 769–783. https://doi.org/10.2307/255378

Kleingeld, A., van Mierlo, H., & Arends, L. (2011). The effect of goal setting on group performance: A meta-analysis. *Journal of Applied Psychology, 96*(6), 1289–1304. https://doi.org/10.1037/a0024315

Latham, G. P., & Locke, E. A. (2006). Enhancing the benefits and overcoming the pitfalls of goal setting. *Organizational Dynamics, 35*(4), 332–340. https://doi.org/10.1016/j.orgdyn.2006.08.008

Locke, E. A., & Latham, G. P. (2002). Building a practically useful theory of goal setting and task motivation: A 35-year odyssey. *American Psychologist, 57*(9), 705–717. https://doi.org/10.1037/0003-066X.57.9.705

Locke, E. A., & Latham, G. P. (2009). Has goal setting gone wild, or have its attackers abandoned good scholarship? *Academy of Management Perspectives, 23*(1), 17–23. https://doi.org/10.5465/amp.2009.37008000

Locke, E. A., & Latham, G. P. (2019). The development of goal setting theory: A half century retrospective. *Motivation Science, 5*(2), 93–105. https://doi.org/10.1037/mot0000127

McGrath, S. K., & Whitty, S. J. (2018). Accountability and responsibility defined. *International Journal of Managing Projects in Business, 11*(3), 687–707. https://doi.org/10.1108/IJMPB-06-2017-0058

Mendelow, A. L. (1981). Environmental scanning: The impact of the stakeholder concept. In *ICIS 1981 Proceedings* (Article 20). Association for Information Systems. https://aisel.aisnet.org/icis1981/20

Mitchell, R. K., Agle, B. R., & Wood, D. J. (1997). Toward a theory of stakeholder identification and salience: Defining the principle of who and what really counts. *Academy of Management Review, 22*(4), 853–886. https://doi.org/10.2307/259247

Ordóñez, L. D., Schweitzer, M. E., Galinsky, A. D., & Bazerman, M. H. (2009). Goals gone wild: The systematic side effects of overprescribing goal setting. *Academy of Management Perspectives, 23*(1), 6–16. https://doi.org/10.5465/amp.2009.37007999

Rodden, K., Hutchinson, H., & Fu, X. (2010). Measuring the user experience on a large scale: User-centered metrics for web applications. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 2395–2398). ACM. https://doi.org/10.1145/1753326.1753687

Schweitzer, M. E., Ordóñez, L., & Douma, B. (2004). Goal setting as a motivator of unethical behavior. *Academy of Management Journal, 47*(3), 422–432. https://doi.org/10.2307/20159591

Seijts, G. H., & Latham, G. P. (2001). The effect of distal learning, outcome, and proximal goals on a moderately complex task. *Journal of Organizational Behavior, 22*(3), 291–307. https://doi.org/10.1002/job.70

Serrador, P., & Turner, R. (2015). The relationship between project success and project efficiency. *Project Management Journal, 46*(1), 30–39. https://doi.org/10.1002/pmj.21468

Shenhar, A. J., Dvir, D., Levy, O., & Maltz, A. C. (2001). Project success: A multidimensional strategic concept. *Long Range Planning, 34*(6), 699–725. https://doi.org/10.1016/S0024-6301(01)00097-8

Sitkin, S. B., See, K. E., Miller, C. C., Lawless, M. W., & Carton, A. M. (2011). The paradox of stretch goals: Organizations in pursuit of the seemingly impossible. *Academy of Management Review, 36*(3), 544–566. https://doi.org/10.5465/amr.2008.0038

Stray, V., Moe, N. B., Vedal, H., & Berntzen, M. (2022). Using objectives and key results (OKRs) and Slack: A case study of coordination in large-scale distributed agile. In *Proceedings of the 55th Hawaii International Conference on System Sciences*. https://doi.org/10.24251/hicss.2022.883

Swann, C., Jackman, P. C., Lawrence, A., Hawkins, R. M., Goddard, S. G., Williamson, O., Schweickle, M. J., Vella, S. A., Rosenbaum, S., & Ekkekakis, P. (2023). The (over)use of SMART goals for physical activity promotion: A narrative review and critique. *Health Psychology Review, 17*(2), 211–226. https://doi.org/10.1080/17437199.2021.2023608

Turner, R., & Zolin, R. (2012). Forecasting success on large projects: Developing reliable scales to predict multiple perspectives by multiple stakeholders over multiple time frames. *Project Management Journal, 43*(5), 87–99. https://doi.org/10.1002/pmj.21289

What Matters. (n.d.). *OKR meaning, definition & examples*. https://www.whatmatters.com/faqs/okr-meaning-definition-example

Wood, R. E., Mento, A. J., & Locke, E. A. (1987). Task complexity as a moderator of goal effects: A meta-analysis. *Journal of Applied Psychology, 72*(3), 416–425. https://doi.org/10.1037/0021-9010.72.3.416
