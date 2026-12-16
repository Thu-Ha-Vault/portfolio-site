---
title: >-
  Vì sao dự án trễ hạn: planning fallacy, đường găng và cách ước lượng có bằng
  chứng
type: article
tags:
  - article
  - business
  - project-management
  - planning-fallacy
  - risk-management
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 03 - Project Planning -
  Putting It All Together.md
url: /blog/project-planning-putting-it-all-together/
topic: business
updated: '2026-11-30'
date: '2026-11-30'
status: draft
order: 3
translationUrl: /en/blog/project-planning-putting-it-all-together/
translationTitle: >-
  Why Projects Run Late: The Planning Fallacy, the Critical Path, and
  Evidence-Based Estimates
description: >-
  Planning fallacy là gì, vì sao dự án trễ hạn và vượt chi phí, cách ước lượng
  bằng lớp tham chiếu và tự tính đường găng CPM bằng Python.
isIndex: false
---
Planning fallacy (ngụy biện lập kế hoạch) là xu hướng tin rằng việc của chính ta sẽ xong đúng kế hoạch, dù biết phần lớn những việc tương tự trước đó đều trễ (Buehler et al., 1994). Trong thí nghiệm kinh điển, sinh viên viết luận văn dự đoán trung bình khoảng 34 ngày nhưng thực tế mất khoảng 55 ngày; ở dự án thật, 86% trong 258 dự án hạ tầng giao thông bị vượt chi phí, trung bình 28% (Flyvbjerg et al., 2002). Cách chữa có bằng chứng tốt nhất là nhìn từ bên ngoài, tức đặt dự án vào phân phối kết quả của các dự án tương tự; đường găng (critical path) cho biết việc nào trễ thì cả dự án trễ, nhưng không sửa được một ước lượng đã lệch. Bài tổng quan thứ ba của series *Quản lý dự án dựa trên bằng chứng* viết cho PM mới, người ôn CAPM hoặc PMP và developer hay bị hỏi "việc này mất bao lâu?". Code Python trong bài giúp bạn tự tính đường găng.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Ước lượng thời gian và chi phí lệch **có hệ thống** về phía lạc quan; ngay cả kịch bản xấu nhất mà người ta tự nghĩ ra cũng chưa đủ xấu.
- Nguyên nhân gồm cách nhìn từ bên trong (inside view), trí nhớ lệch về thời lượng quá khứ, và ở dự án lớn có cạnh tranh để được duyệt là trình bày sai có chủ đích (strategic misrepresentation).
- Cách chữa có bằng chứng: lớp tham chiếu (reference class), log thật thay cho trí nhớ, liệt kê việc con; buffer và reserve định cỡ theo dữ liệu, không theo một tỷ lệ cố định.
- Đường găng là đường **dài nhất** qua mạng công việc; float = LS − ES. Lịch tất định vẫn lạc quan ở các điểm hội tụ.
- Ma trận xác suất–tác động hợp để sàng lọc và giao tiếp, không hợp để phân bổ ngân sách.

</div>

## 1. Planning fallacy là gì và khái niệm đến từ đâu

### 1.1. Định nghĩa gốc: niềm tin về thời gian hoàn thành

Buehler, Griffin và Ross (1994) diễn đạt planning fallacy là xu hướng giữ niềm tin lạc quan rằng dự án của chính ta sẽ diễn ra đúng kế hoạch, dù biết rằng phần lớn các dự án tương tự đã trễ. Định nghĩa này đặt hai niềm tin vào cùng một người. Người ta **biết** về quá khứ, nhưng không **áp** hiểu biết đó vào dự đoán lần này. Định nghĩa gốc nói về thời gian hoàn thành, không nói về chi phí hay rủi ro.

Phạm vi rộng hơn xuất hiện về sau. Theo cách Flyvbjerg (2006) tóm lược, Lovallo và Kahneman (2003) dùng tên planning fallacy cho khuynh hướng đánh giá thấp chi phí, thời gian hoàn thành và rủi ro của các hành động đã lên kế hoạch, đồng thời đánh giá cao lợi ích của chúng. Phiên bản "thời gian, chi phí và rủi ro" mà nhiều tài liệu quản lý dự án dùng ngày nay là phiên bản mở rộng này.

### 1.2. Ba mốc của cùng một công trình

Daniel Kahneman và Amos Tversky là nhà tâm lý học; công trình của họ thuộc tâm lý học về phán đoán và ra quyết định, về sau mới được xếp vào kinh tế học hành vi. Ý tưởng gốc có ba mốc xuất bản:

- **1977**: báo cáo kỹ thuật *Intuitive prediction: Biases and corrective procedures* của Decision Research, do DARPA tài trợ (Kahneman & Tversky, 1977).
- **1979**: bản in trong *TIMS Studies in Management Science*, tập 12. Đây là bản Buehler et al. (1994) dẫn khi gắn thuật ngữ planning fallacy với hai tác giả. Bài này không dẫn trực tiếp bản 1979 mà trích ý của nó qua Flyvbjerg (2006).
- **1982**: bản in lại thành một chương trong sách *Judgment under uncertainty: Heuristics and biases* (Kahneman & Tversky, 1982).

Vì vậy nói khái niệm có từ năm 1977 là đúng nếu hiểu đó là năm của báo cáo kỹ thuật; trong tài liệu học thuật, bản thường được dẫn là bản 1979 hoặc chương sách 1982.

### 1.3. Ngay từ đầu đã có cách chữa

Tên báo cáo có hai vế: thiên kiến (biases) và quy trình hiệu chỉnh (corrective procedures). Theo Flyvbjerg (2006), Kahneman và Tversky cho rằng việc xem nhẹ hoặc bỏ qua thông tin phân phối (distributional information) có lẽ là nguồn sai số lớn nhất trong dự báo, và người phân tích nên đặt bài toán sao cho dùng được mọi thông tin phân phối sẵn có. Quy trình hiệu chỉnh của họ bắt đầu từ việc chọn một lớp tham chiếu gồm các trường hợp tương tự, rồi kéo ước lượng trực giác về phía trung bình của lớp và nới rộng khoảng tin cậy theo khoảng của lớp đó (Kahneman & Tversky, 1979, như được trích trong Flyvbjerg, 2006).

Cũng theo đoạn được Flyvbjerg trích, hai tác giả nhận xét rằng biết một ảo giác nhận thức tồn tại không tự làm cho nhận thức chính xác hơn. Với người làm dự án, câu này có hệ quả trực tiếp. Lời nhắc kiểu "hãy lạc quan một cách thực tế" chạm đúng vấn đề nhưng không phải là một quy trình. Phải có một thao tác cụ thể buộc người ước lượng nhìn vào dữ liệu nằm ngoài dự án.

### 1.4. Inside view và outside view

Kahneman và Lovallo (1993) gọi tên hai cách dự báo. **Inside view** (cách nhìn từ bên trong) dựa vào kế hoạch và kịch bản của chính dự án: các bước, nguồn lực, trở ngại có thể thấy trước. **Outside view** (cách nhìn từ bên ngoài) bỏ qua chi tiết đó và hỏi: các dự án thuộc cùng loại đã kết thúc ra sao? Theo hai tác giả, dự báo quá lạc quan đến từ inside view, vì nó neo dự đoán vào kế hoạch và kịch bản.

<div class="callout callout-note">
<p class="callout-title">Thuật ngữ</p>

- **Planning fallacy**: tin việc của chính ta sẽ xong đúng hạn dù biết việc tương tự thường trễ (Buehler et al., 1994).
- **Optimism bias / unrealistic optimism**: tin bản thân ít gặp chuyện xấu và nhiều gặp chuyện tốt hơn người khác (Weinstein, 1980).
- **Inside view / outside view**: dự báo từ kịch bản của dự án / từ kết quả của các dự án tương tự (Kahneman & Lovallo, 1993).
- **Strategic misrepresentation**: cố ý trình bày chi phí thấp, lợi ích cao để dự án được duyệt (Flyvbjerg et al., 2002).
- **Reference class**: tập các dự án đã hoàn thành đủ giống dự án đang xét để so sánh (Flyvbjerg, 2006).

</div>

## 2. Bằng chứng thực nghiệm: người ta ước lượng sai như thế nào và vì sao

### 2.1. Năm nghiên cứu của Buehler, Griffin và Ross (1994)

Nghiên cứu được dẫn nhiều nhất về planning fallacy gồm năm thí nghiệm, kiểm tra ba giả thuyết: người ta đánh giá thấp thời gian hoàn thành; họ tập trung vào kịch bản tương lai thay vì quá khứ; và họ giải thích các lần trễ trước đây theo cách khiến quá khứ có vẻ không liên quan.

**Study 1** khảo sát 37 sinh viên tâm lý học năm cuối ở University of Waterloo đang viết luận văn tốt nghiệp. Mỗi người đưa ba dự đoán: dự đoán "tốt nhất", kịch bản mọi thứ suôn sẻ, và kịch bản mọi thứ tệ nhất. Tính trên 33 người đã nộp bài, dự đoán trung bình là 33,9 ngày, thực tế là 55,5 ngày; chỉ 29,7% nộp kịp mốc tự dự đoán. Kịch bản suôn sẻ trung bình 27,4 ngày (10,8% kịp). Kịch bản tệ nhất trung bình 48,6 ngày, **vẫn sớm hơn thực tế**, và chỉ 48,7% kịp mốc đó (Hình 1).

![Dự đoán và thực tế thời gian hoàn thành luận văn trong Study 1](/vault-assets/bv-03-project-planning-putting-it-all-toget-1-d00d3c6b.webp)
*Hình 1. Dự đoán và thực tế thời gian hoàn thành luận văn trong Study 1. Số liệu: Buehler et al. (1994); giá trị thực tế tính trên 33 người đã nộp.*

Ngay cả "kịch bản xấu nhất" mà một người tự nghĩ ra cũng được dựng từ bên trong, từ chính kế hoạch của họ. Vì vậy nó chưa đủ xấu.

**Study 2 và 3** lặp lại thiên kiến với nhiều loại việc trong và ngoài học tập. Khi được yêu cầu nghĩ thành lời (think-aloud) trong lúc dự đoán, người tham gia chủ yếu nói về kế hoạch tương lai và rất ít nhắc kinh nghiệm quá khứ. Khi được hỏi về các lần trễ trước đây, họ quy nguyên nhân cho yếu tố bên ngoài, nhất thời và cụ thể, kiểu "tuần đó bị ốm", nên không thấy quá khứ dự báo được gì cho lần này.

**Study 4** (123 sinh viên, bài tập trên máy tính, hạn một hoặc hai tuần) thử một can thiệp. Nhóm được yêu cầu **liên hệ** kinh nghiệm quá khứ với dự đoán hiện tại thì hết thiên kiến lạc quan: 60,0% hoàn thành đúng mốc dự đoán, so với 38,1% và 29,3% ở hai nhóm kia. Chỉ nhớ lại quá khứ mà không liên hệ thì không đủ. Có một chi tiết hay bị bỏ qua: dự đoán của nhóm này **ít lệch hơn nhưng không chính xác hơn**, nghĩa là sai số tuyệt đối không khác các nhóm còn lại.

**Study 5** so người làm với người quan sát. Người quan sát dự đoán việc của người khác sẽ xong muộn hơn so với dự đoán của chính người làm, và họ dùng thông tin quá khứ nhiều hơn. Nhưng sai số tuyệt đối của hai bên không khác nhau có ý nghĩa: 1,8 ngày ở người làm, 2,7 ngày ở người quan sát, p > .10. Người làm lạc quan, người ngoài thiên về bi quan, và không bên nào tự động đúng hơn.

### 2.2. Các tổng quan về sau: hai cơ chế và một ảo ảnh thống kê

Halkjelsvik và Jørgensen (2012) tổng hợp nghiên cứu về dự đoán thời gian thực hiện công việc, từ gấp giấy origami đến phát triển phần mềm. Ba kết quả của họ đáng nhớ. Thứ nhất, trong tài liệu kỹ thuật và quản trị, đánh giá thấp được báo cáo thường xuyên hơn đánh giá cao; trong tài liệu tâm lý học thì không như vậy. Thứ hai, nhận định quen thuộc "việc nhỏ bị ước dư, việc lớn bị ước thiếu" có thể một phần là ảo ảnh thống kê do sai số ngẫu nhiên. Thứ ba, nhiều nghiên cứu không phân biệt dự đoán **thời gian thực hiện** (performance time, ví dụ số giờ công) với dự đoán **thời điểm hoàn thành** (completion time, ví dụ ngày giao). Trong quản lý dự án, cặp này tương ứng với ước lượng công sức (effort estimation) và ước lượng thời gian (time estimation).

Roy, Christenfeld và McKenzie (2005) đưa ra một giải thích khác, có thể đúng song song với giải thích của Buehler et al. Theo họ, người ta **có** dựa vào trí nhớ khi dự đoán, nhưng trí nhớ về thời lượng của những việc đã làm cũng bị đánh giá thấp một cách hệ thống. Hệ quả thực hành rất cụ thể: thay trí nhớ bằng dữ liệu ghi chép như timesheet, log commit hay lịch sử ticket.

### 2.3. Optimism bias khác planning fallacy thế nào

Weinstein (1980) cho 258 sinh viên ước lượng khả năng chính họ gặp 42 sự kiện trong đời so với bạn cùng lớp. Tính trung bình, họ đánh giá khả năng của bản thân cao hơn trung bình với sự kiện tích cực và thấp hơn trung bình với sự kiện tiêu cực. Weinstein gọi đây là unrealistic optimism.

Hai khái niệm này liên quan nhưng không trùng nhau. Optimism bias là thiên kiến về **khả năng xảy ra** của sự kiện; planning fallacy là thiên kiến về **thời gian hoàn thành** của việc chính ta làm. Buehler et al. (1994) cố ý không giải thích planning fallacy bằng khác biệt tính cách lạc quan giữa các cá nhân, mà tìm các quá trình nhận thức có ở mọi người. Nói planning fallacy xảy ra "do optimism bias" là gộp quá nhanh.

### 2.4. Hệ quả cho lời khuyên "hãy hỏi người làm việc"

Lời khuyên quen thuộc là để người được giao việc tự ước lượng, vì họ hiểu việc nhất. Về **thông tin**, điều này đúng: người làm biết các bước, công cụ, chỗ khó. Nhưng Study 5 cho thấy họ cũng là người lạc quan nhất về việc của chính họ. Một cách làm hợp với bằng chứng hơn là kết hợp ba nguồn: người làm liệt kê các bước; dữ liệu quá khứ cho thời lượng; một người ngoài ước lượng song song để so.

## 3. Ngoài phòng thí nghiệm: vượt chi phí ở dự án thật

### 3.1. 258 dự án hạ tầng giao thông

Bằng chứng ở dự án thật được dẫn nhiều nhất là nghiên cứu của Flyvbjerg, Holm và Buhl (2002) trên 258 dự án hạ tầng giao thông, tổng trị giá 90 tỷ USD, thuộc nhiều loại, nhiều khu vực và nhiều giai đoạn lịch sử. Chi phí ước tính được lấy **tại thời điểm quyết định xây**, chi phí thực tế lấy khi hoàn thành. Kết quả:

- Xác suất chi phí thực tế lớn hơn ước tính là 86%, tức gần 9 trong 10 dự án bị vượt.
- Chi phí thực tế cao hơn ước tính trung bình 28% (độ lệch chuẩn 39).
- Theo loại dự án: đường sắt 44,7%, cầu và hầm 33,8%, đường bộ 20,4%; khác biệt giữa các loại có ý nghĩa thống kê.
- Mức đánh giá thấp không giảm theo thời gian: trên 111 dự án có dữ liệu năm quyết định xây, mức sai lệch ngày nay cùng cỡ với 10, 30 và 70 năm trước.

Dòng cuối đáng nghĩ nhất. Nếu sai lệch chỉ do thiếu kinh nghiệm thì sau 70 năm ngành đã phải học được. Nhóm tác giả kết luận sai lệch không giải thích được bằng sai số ngẫu nhiên, và được giải thích tốt nhất bằng **strategic misrepresentation**: người đề xuất cố ý trình bày chi phí thấp để dự án được duyệt.

### 3.2. Thiên kiến hay nói dối: một tranh luận chưa ngã ngũ

Love và Ahiaga-Dagbui (2018) phê phán phương pháp và kết luận đó. Theo họ, chia vấn đề thành "sai số hay nói dối" là một lưỡng phân giả, không khớp với thực tế mua sắm hạ tầng lớn, và việc ước tính chi phí giai đoạn đầu nên dựa vào nghiên cứu có bằng chứng. Flyvbjerg và 13 đồng tác giả (2018) phản hồi bằng năm điểm: định nghĩa và đo vượt chi phí nhất quán, không trộn các baseline khác nhau; thu thập đủ dữ liệu hợp lệ; thừa nhận phân phối vượt chi phí có đuôi dày (fat-tailed); coi thiên kiến hành vi là nguyên nhân gốc thay vì thay đổi phạm vi hay độ phức tạp; và khử lệch bằng reference class forecasting.

Bài này không chọn phe. Điểm thực dụng cho PM là **mốc baseline quyết định con số "vượt bao nhiêu phần trăm"**. Lấy một dự án giả định: so với ước tính lúc xin duyệt, nó có thể vượt 40%; so với ngân sách đã điều chỉnh lại (re-baselining) sau khi ký hợp đồng, nó có thể chỉ vượt 5%. Khi đọc một báo cáo vượt chi phí, câu hỏi đầu tiên là: so với baseline nào?

### 3.3. Bối cảnh phần mềm và sản phẩm số

Dữ liệu của Flyvbjerg là dự án hạ tầng, không áp thẳng sang dự án văn phòng hay phần mềm. Nhưng tổng quan của Halkjelsvik và Jørgensen (2012) cho thấy trong tài liệu kỹ thuật và quản trị, gồm cả ước lượng công sức phần mềm, đánh giá thấp phổ biến hơn đánh giá cao. Ở [bài 01](/blog/foundations-of-project-management/), các con số kiểu "x% dự án trễ hạn" của PMI là số tự báo cáo qua khảo sát; dữ liệu đo trên dự án thật như của Flyvbjerg có giá trị bằng chứng cao hơn.

**Bảng 1.** Ba nguồn giải thích cho ước lượng lạc quan

| Giải thích | Cơ chế | Bằng chứng chính | Mạnh nhất khi | Cách chữa tương ứng |
| --- | --- | --- | --- | --- |
| Inside view, planning fallacy | Dựa vào kịch bản của dự án, quy lỗi quá khứ ra ngoài | Buehler et al. (1994); Kahneman & Lovallo (1993) | Việc cá nhân, nhóm nhỏ | Liên hệ quá khứ, outside view |
| Trí nhớ lệch | Nhớ thời lượng quá khứ ngắn hơn thật | Roy et al. (2005) | Việc lặp lại, không có log | Dùng log, timesheet |
| Strategic misrepresentation | Cố ý trình bày thấp để được duyệt | Flyvbjerg et al. (2002) | Dự án lớn, có cạnh tranh ngân sách | Thẩm định độc lập, reference class forecasting |

## 4. Giải pháp có bằng chứng và chỗ đứng của buffer, reserve

### 4.1. Outside view và reference class forecasting

Flyvbjerg (2006, 2008) biến outside view thành một quy trình ba bước gọi là reference class forecasting:

1. Chọn một **lớp tham chiếu** gồm các dự án đã hoàn thành, đủ rộng để có ý nghĩa thống kê nhưng đủ hẹp để thật sự so sánh được.
2. Lập **phân phối xác suất** của kết quả (ví dụ mức vượt chi phí) trong lớp đó, từ dữ liệu đáng tin của đủ nhiều dự án.
3. Đặt dự án đang xét vào phân phối đó để xác định kết quả khả dĩ nhất và mức dự phòng tương ứng với mức rủi ro chấp nhận được.

Câu chuyện Kahneman hay kể, được Flyvbjerg (2006) thuật lại từ Lovallo và Kahneman (2003), cho thấy khác biệt giữa hai cách nhìn. Một nhóm soạn chương trình học mới cho trung học ở Israel tự ước lượng cần 18 đến 30 tháng. Khi được hỏi các nhóm tương tự trước đây đã mất bao lâu, chính chuyên gia trong nhóm nhớ ra khoảng 40% số nhóm bỏ dở, số còn lại mất từ bảy đến mười năm. Nhóm vẫn làm tiếp theo kế hoạch cũ và hoàn thành sau tám năm. Cùng một người, hai câu hỏi khác nhau, cho hai câu trả lời cách nhau nhiều năm.

Theo Flyvbjerg (2006), phương pháp này không cố dự báo từng sự kiện bất định sẽ xảy ra với dự án, mà đặt dự án vào phân phối kết quả của lớp. Vì không đòi người dự báo dựng kịch bản hay tự đánh giá năng lực, nó tránh được cả optimism bias lẫn strategic misrepresentation.

Bài báo năm 2006 cho số liệu cụ thể của lần áp dụng đầu tiên, cho Bộ Giao thông Anh (UK Department for Transport). Với đường bộ, lớp tham chiếu gồm 172 dự án đã hoàn thành: 40% dự án vượt tối đa 10%, 80% dự án vượt tối đa 32%. Từ đó tính ra mức cộng thêm (uplift) vào ngân sách: chấp nhận 50% rủi ro vượt chi phí thì đường bộ cần cộng 15%, chỉ chấp nhận 10% rủi ro thì cần 45%; với đường sắt, hai mức tương ứng là 40% và 68%. Bộ Giao thông Anh thường chấp nhận 20% rủi ro vượt chi phí, tức dùng bách phân vị 80 (Flyvbjerg, 2006).

Ví dụ áp dụng thực tế đầu tiên là tuyến Edinburgh Tram Line 2. Hồ sơ dự án ước chi phí gốc 255 triệu bảng, cộng 64 triệu bảng (25%) cho dự phòng và optimism bias. Áp mức uplift của Bộ Giao thông, đơn vị thẩm định tính tổng chi phí ở bách phân vị 80 là 400 triệu bảng và ở bách phân vị 50 là 357 triệu bảng, cao hơn đáng kể con số trong hồ sơ (Flyvbjerg, 2006). Phương pháp sau đó được dùng cho các dự án lớn hơn, kể cả Crossrail trị giá 15 tỷ bảng (Flyvbjerg, 2008).

Ở quy mô nhỏ, nguyên lý vẫn vậy. Một nhóm phần mềm có lịch sử 30 tính năng đã làm có thể tính tỷ lệ "thời gian thực tế / ước lượng ban đầu" của từng tính năng, rồi dùng trung vị hoặc bách phân vị 80 của tỷ lệ đó để điều chỉnh ước lượng mới. Phần định lượng chi tiết hơn (ước lượng ba điểm, mô phỏng) nằm ở [bài 06](/blog/capstone-applying-project-management-in-the-real-world/).

### 4.2. Unpacking: liệt kê việc con

Kruger và Evans (2004) cho thấy yêu cầu người dự đoán liệt kê các thành phần của một công việc (unpacking) làm giảm planning fallacy. Thử với một ví dụ tự đặt: "lập danh sách khách hàng" nghe như việc một ngày. Tách ra thành thu thập nguồn, làm sạch, gộp trùng, kiểm tra với bộ phận bán hàng, và bạn thấy ngay có bốn việc chứ không phải một. Cấu trúc phân rã công việc (WBS) vì thế là đầu vào chung cho cả ước lượng lẫn CPM.

Không nên coi chia nhỏ là giải pháp vạn năng. Halkjelsvik và Jørgensen (2012) xếp task decomposition vào nhóm nhiều yếu tố ảnh hưởng tới dự đoán, bên cạnh hiệu ứng neo (anchoring), ước lượng theo nhóm và cách đặt câu hỏi. Chia nhỏ giúp không bỏ sót việc, nhưng thời lượng của từng việc con vẫn có thể bị ước thấp.

### 4.3. Log thật và người quan sát

Từ Study 4, Study 5 (Buehler et al., 1994) và Roy et al. (2005), có thể rút ra hai thao tác. Trước khi chốt một ước lượng, hỏi "lần gần nhất làm việc tương tự mất bao lâu, **theo log**?", không theo trí nhớ. Và nhờ một người ngoài ước lượng song song, rồi xem chênh lệch như tín hiệu cần bàn, không lấy trung bình cho xong.

### 4.4. Task buffer, project buffer và critical chain

Buffer là khoảng thời gian dự phòng. Task buffer đặt sau từng việc có rủi ro nằm ngoài tầm kiểm soát (chờ phê duyệt, chờ nhà cung cấp); project buffer là một khoảng chung đặt ở cuối dự án. Ý tưởng gom dự phòng thành buffer chung gắn với Critical Chain Project Management (CCPM), phương pháp bắt nguồn từ cuốn tiểu thuyết kinh doanh *Critical chain* của Goldratt (1997).

Hai đánh giá học thuật về CCPM nên đọc trước khi áp dụng. Raz, Barnes và Dvir (2003) phân tích các nguyên lý của CCPM (giảm ước lượng thời gian, tính buffer, báo hoàn thành việc, đo tiến độ, ưu tiên) và kết luận phương pháp có nhiều ý có giá trị nhưng không phải lời giải trọn vẹn, tổ chức nên thận trọng khi bỏ các kỹ thuật truyền thống. Herroelen và Leus (2001) thử nghiệm trên bộ bài toán chuẩn và thấy quy tắc 50% để định cỡ buffer có thể ước dư nghiêm trọng lượng bảo vệ cần thiết; cập nhật lịch baseline và critical chain thường xuyên cho ước lượng trung gian tốt nhất và thời gian dự án ngắn nhất.

Kết luận thực hành: đặt buffer ở đúng chỗ (cuối chuỗi găng, trước điểm hội tụ, sau việc phụ thuộc bên ngoài) là hợp lý; còn **kích thước** buffer nên dựa trên dữ liệu của lớp tham chiếu, không dựa vào cảm tính hay một tỷ lệ cố định.

### 4.5. Contingency reserve và management reserve

Trong thuật ngữ quản lý chi phí dự án, **contingency reserve** (dự phòng rủi ro) thường dành cho các rủi ro đã nhận diện, có trong danh mục rủi ro (risk register), còn **management reserve** (dự phòng quản lý) dành cho những rủi ro chưa nhận diện được và thường do cấp quản lý cao hơn kiểm soát. Nhiều tổ chức đặt các khoản này theo một tỷ lệ phần trăm cố định của ngân sách. Các nghiên cứu được tổng quan trong bài không đưa ra cơ sở thực nghiệm cho một tỷ lệ chung áp dụng được cho mọi loại dự án.

Logic của reference class forecasting cho một cách khác: mức dự phòng nên lấy từ phân phối vượt chi phí của lớp tham chiếu và mức rủi ro chấp nhận được. Số liệu ở mục 4.1 cho thấy chênh lệch có thể rất lớn: cùng mức chấp nhận 50% rủi ro, đường bộ cần cộng 15% còn đường sắt cần 40% (Flyvbjerg, 2006). Đó là số của dự án hạ tầng; thứ nên mang về dự án của bạn là cách làm, không phải con số.

**Bảng 2.** Lời khuyên quen thuộc và phiên bản có bằng chứng tốt hơn

| Lời khuyên quen thuộc | Bằng chứng nói gì | Phiên bản tốt hơn |
| --- | --- | --- |
| Hỏi người được giao việc | Người làm hiểu việc nhất nhưng cũng lạc quan nhất (Buehler et al., 1994) | Người làm liệt kê bước; log cho thời lượng; người ngoài ước song song |
| Chia thành việc con | Unpacking giảm planning fallacy (Kruger & Evans, 2004) | Chia nhỏ rồi vẫn đối chiếu với dữ liệu quá khứ |
| Thêm buffer | Quy tắc 50% có thể ước dư (Herroelen & Leus, 2001) | Đặt đúng chỗ, định cỡ theo dữ liệu, cập nhật thường xuyên |
| Reserve theo tỷ lệ cố định | Mức cần thiết khác nhiều giữa các loại dự án (Flyvbjerg, 2006) | Lấy từ phân phối của lớp tham chiếu |
| Tham khảo dữ liệu lịch sử khi lập ngân sách | Đây chính là outside view (Kahneman & Lovallo, 1993) | Dùng cả cho thời gian, không chỉ cho chi phí |
| "Lạc quan một cách thực tế" | Biết thiên kiến không tự sửa thiên kiến (Kahneman & Tversky, 1979, như được trích trong Flyvbjerg, 2006) | Thay bằng thao tác cụ thể: lớp tham chiếu, log, thẩm định độc lập |

## 5. Ví dụ tính toán: đường găng cho ngôi nhà 10 công việc

### 5.1. Nguồn gốc CPM

Phương pháp đường găng (Critical Path Method, CPM) được Kelley và Walker (1959) trình bày tại hội nghị máy tính Eastern Joint IRE-AIEE-ACM tháng 12/1959; Kelley (1961) công bố cơ sở toán học hai năm sau. Cùng thời có PERT, kỹ thuật dùng ba điểm ước lượng cho mỗi việc; phần đó để cho [bài 06](/blog/capstone-applying-project-management-in-the-real-world/).

### 5.2. Dữ liệu và cách tính

Ví dụ dùng mười công việc xây một ngôi nhà nhỏ, mọi phụ thuộc là finish-to-start (việc sau chỉ bắt đầu khi việc trước xong):

| Việc | Thời gian (ngày) | Làm sau |
| --- | --- | --- |
| A Excavation (đào móng) | 1 | – |
| B Foundation (đổ móng) | 3 | A |
| C Framing (dựng khung) | 15 | B |
| D Roof (lợp mái) | 3 | C |
| E Plumbing (đường ống nước) | 4 | C |
| F HVAC (điều hoà, thông gió) | 3 | C |
| G Electrical (điện) | 3 | C |
| H Insulation (cách nhiệt) | 2 | D, E, F, G |
| I Drywall + Paint (vách, sơn) | 15 | H |
| J Flooring (lát sàn) | 7 | I |

**Forward pass** (lượt tiến) tính thời điểm bắt đầu sớm nhất (ES) và kết thúc sớm nhất (EF) cho **mọi** việc, theo thứ tự từ đầu đến cuối:

$$ES_j = \max_{i \in \text{trước}(j)} EF_i, \qquad EF_j = ES_j + d_j$$

**Backward pass** (lượt lùi) đi ngược từ mốc kết thúc của dự án để tính thời điểm bắt đầu muộn nhất (LS) và kết thúc muộn nhất (LF):

$$LF_i = \min_{j \in \text{sau}(i)} LS_j, \qquad LS_i = LF_i - d_i$$

**Total float** (độ trễ cho phép) là $LS - ES$: số ngày một việc có thể trễ mà không làm trễ cả dự án. Đường găng gồm các việc có float bằng 0, và là đường **dài nhất** qua mạng.

```python
import pandas as pd

# Mười công việc xây nhà; mọi phụ thuộc là finish-to-start
tasks = pd.DataFrame({
    "id":   list("ABCDEFGHIJ"),
    "ten":  ["Excavation", "Foundation", "Framing", "Roof", "Plumbing",
             "HVAC", "Electrical", "Insulation", "Drywall + Paint", "Flooring"],
    "dur":  [1, 3, 15, 3, 4, 3, 3, 2, 15, 7],
    "pred": ["", "A", "B", "C", "C", "C", "C", "D,E,F,G", "H", "I"],
})

def cpm(df):
    df = df.copy()
    pred = {r.id: [p for p in r.pred.split(",") if p] for r in df.itertuples()}
    dur = dict(zip(df.id, df.dur))
    order = list(df.id)                      # bảng đã xếp theo thứ tự tô-pô
    ES, EF = {}, {}
    for t in order:                          # forward pass
        ES[t] = max((EF[p] for p in pred[t]), default=0)
        EF[t] = ES[t] + dur[t]
    end = max(EF.values())
    succ = {t: [s for s in order if t in pred[s]] for t in order}
    LS, LF = {}, {}
    for t in reversed(order):                # backward pass
        LF[t] = min((LS[s] for s in succ[t]), default=end)
        LS[t] = LF[t] - dur[t]
    df["ES"], df["EF"] = df.id.map(ES), df.id.map(EF)
    df["LS"], df["LF"] = df.id.map(LS), df.id.map(LF)
    df["float"] = df.LS - df.ES
    return df, end

kq, tong = cpm(tasks)
print(kq[["id", "ten", "dur", "ES", "EF", "LS", "LF", "float"]].to_string(index=False))
print("Thời gian dự án:", tong, "ngày")
print("Đường găng:", "-".join(kq.loc[kq["float"] == 0, "id"]))
```

Kết quả:

| Việc | Thời gian | ES | EF | LS | LF | Float |
| --- | --- | --- | --- | --- | --- | --- |
| A Excavation | 1 | 0 | 1 | 0 | 1 | 0 |
| B Foundation | 3 | 1 | 4 | 1 | 4 | 0 |
| C Framing | 15 | 4 | 19 | 4 | 19 | 0 |
| D Roof | 3 | 19 | 22 | 20 | 23 | 1 |
| E Plumbing | 4 | 19 | 23 | 19 | 23 | 0 |
| F HVAC | 3 | 19 | 22 | 20 | 23 | 1 |
| G Electrical | 3 | 19 | 22 | 20 | 23 | 1 |
| H Insulation | 2 | 23 | 25 | 23 | 25 | 0 |
| I Drywall + Paint | 15 | 25 | 40 | 25 | 40 | 0 |
| J Flooring | 7 | 40 | 47 | 40 | 47 | 0 |

Đường găng là A-B-C-E-H-I-J, tổng 1 + 3 + 15 + 4 + 2 + 15 + 7 = **47 ngày**. D, F và G mỗi việc có 1 ngày float, vì H phải chờ E (4 ngày) xong.

```mermaid
flowchart TB
  A["A Excavation · 1 ngày<br/>ES 0 · EF 1"] --> B["B Foundation · 3<br/>ES 1 · EF 4"]
  B --> C["C Framing · 15<br/>ES 4 · EF 19"]
  C --> D["D Roof · 3<br/>float 1"]
  C --> E["E Plumbing · 4<br/>găng"]
  C --> FG["F HVAC · 3 và G Electrical · 3<br/>mỗi việc float 1"]
  D --> H["H Insulation · 2<br/>ES 23 · EF 25"]
  E --> H
  FG --> H
  H --> I["I Drywall + Paint · 15<br/>ES 25 · EF 40"]
  I --> J["J Flooring · 7<br/>ES 40 · EF 47"]
```

![Lịch theo ES/EF của 10 công việc](/vault-assets/bv-03-project-planning-putting-it-all-toget-2-69cdeb0d.webp)
*Hình 2. Lịch theo ES/EF của 10 công việc. Thanh đậm: đường găng; thanh nhạt sọc: float của D, F, G.*

### 5.3. Ba lỗi hay gặp khi dựng mạng

**Việc "lơ lửng" không có việc sau.** Nếu quên nối D (Roof) vào H (Insulation), D không là tiền đề của việc nào, nên LF của D bằng mốc kết thúc dự án và float của D nhảy lên 25 ngày: phần mềm sẽ báo có thể lợp mái vào ngày 44–47, sau khi đã sơn và lát sàn. Đường găng và tổng 47 ngày không đổi, nên lỗi này rất khó thấy. Cách kiểm tra: mọi việc trừ việc cuối đều phải có ít nhất một việc sau; việc có float lớn bất thường thường là dấu hiệu thiếu phụ thuộc.

**Nhầm "bắt buộc" với "găng".** Đường găng là khái niệm về lịch, không phải về phạm vi. F và G đều bắt buộc (nhà không thể thiếu điện), nhưng có float 1 ngày. Một việc "nice-to-have" có thể không thuộc đường găng, nhưng lý do là vị trí của nó trong mạng, không phải mức ưu tiên.

**Nhầm backward pass là tìm đường ngắn nhất.** Forward pass không phải "cộng thời gian các việc trên đường găng", vì ta chưa biết đường găng trước khi tính; nó tính ES và EF cho mọi việc. Backward pass tính LS và LF. Đường găng là **kết quả** của hai lượt tính và là đường **dài nhất**.

### 5.4. Ước lượng lệch thì lịch đổi thế nào

Vì C (Framing) nằm trên đường găng, nếu nó trễ 20% (15 thành 18 ngày) thì dự án kéo dài từ 47 lên **50 ngày**. Nếu F (HVAC) trễ 2 ngày, F dùng hết 1 ngày float và dự án trễ **1 ngày** (48 ngày); khi đó F trở thành việc găng thay cho E.

```python
for viec, moi in [("C", 18), ("F", 5)]:
    t2 = tasks.copy(); t2.loc[t2.id == viec, "dur"] = moi
    k2, n2 = cpm(t2)
    print(viec, "->", moi, "ngày: dự án", n2, "ngày; đường găng",
          "-".join(k2.loc[k2["float"] == 0, "id"]))
# C -> 18 ngày: dự án 50 ngày; đường găng A-B-C-E-H-I-J
# F -> 5 ngày: dự án 48 ngày; đường găng A-B-C-F-H-I-J
```

Có một nguồn lạc quan nữa nằm trong chính cấu trúc mạng. H là **điểm hội tụ**: nó chờ cả D, E, F, G. Khi thời gian của các việc là ngẫu nhiên, thời điểm H bắt đầu là giá trị lớn nhất của nhiều biến ngẫu nhiên, và kỳ vọng của giá trị lớn nhất lớn hơn giá trị lớn nhất của các kỳ vọng. Fulkerson (1962) chỉ ra rằng thay mỗi thời gian ngẫu nhiên bằng giá trị kỳ vọng của nó chỉ cho một cận dưới của thời gian dự án kỳ vọng, tức thiên về lạc quan; Schonberger (1981) dùng mô phỏng thủ công để cho thấy đường găng tất định đánh giá thấp thời gian dự án có khả năng xảy ra.

Một mô phỏng nhỏ (dữ liệu giả lập) minh hoạ điều đó: cho E dao động đều từ 2 đến 6 ngày (trung bình 4), F và G dao động đều từ 1 đến 5 ngày (trung bình 3).

```python
import random, statistics
random.seed(1)
N = 100_000
# Mô phỏng: E ~ U(2, 6) ngày (trung bình 4), F và G ~ U(1, 5) ngày (trung bình 3)
cho_H = [max(random.uniform(2, 6), random.uniform(1, 5), random.uniform(1, 5))
         for _ in range(N)]
print("Lịch tất định: H bắt đầu sau", max(4, 3, 3), "ngày")
print("Trung bình mô phỏng:", round(statistics.mean(cho_H), 2), "ngày")
print("Tỷ lệ lần chạy H phải chờ quá 4 ngày:", round(sum(x > 4 for x in cho_H) / N, 2))
# Lịch tất định: H bắt đầu sau 4 ngày
# Trung bình mô phỏng: 4.46 ngày
# Tỷ lệ lần chạy H phải chờ quá 4 ngày: 0.72
```

Dù từng ước lượng "đúng trung bình", lịch tất định vẫn hứa 4 ngày, còn trung bình mô phỏng là khoảng 4,5 ngày và khoảng 72% số lần chạy H phải chờ lâu hơn 4 ngày. Thiên kiến hành vi ở mục 2 và độ lạc quan cấu trúc này **cộng dồn**. Phần định lượng đầy đủ (PERT, Monte Carlo cho cả mạng) nằm ở [bài 06](/blog/capstone-applying-project-management-in-the-real-world/).

### 5.5. Từ thời gian sang tiền: tổng ngân sách có thể che chênh lệch

<div class="callout callout-example">
<p class="callout-title">Ngân sách cải tạo nhà theo từng hạng mục (số giả định)</p>

Một dự án cải tạo nhà có 8 hạng mục, ngân sách 390 triệu đồng, thực chi 373,5 triệu đồng: thấp hơn ngân sách 4,2%. Nhưng 5/8 hạng mục bị vượt, trung vị chênh lệch theo phần trăm là +4,5%, và hạng mục cây cảnh vượt 80%. Toàn bộ phần "tiết kiệm" đến từ một hạng mục: sửa ống nước (80 → 45 triệu). Bỏ hạng mục này ra, phần còn lại **vượt 6,0%** (Hình 3).

</div>

![Chênh lệch thực chi so với ngân sách theo hạng mục](/vault-assets/bv-03-project-planning-putting-it-all-toget-3-4e1f9849.webp)
*Hình 3. Chênh lệch thực chi so với ngân sách theo hạng mục. Số liệu giả định, dùng để minh hoạ.*

```python
import pandas as pd
ns = pd.DataFrame({
    "hang_muc": ["Sơn tường", "Sàn gỗ", "Đèn", "Cây cảnh", "Rèm",
                 "Thiết bị bếp", "Sửa ống nước", "Dọn dẹp"],
    "ngan_sach": [30, 90, 20, 10, 25, 120, 80, 15],      # triệu đồng, số giả định
    "thuc_chi":  [33, 94.5, 23, 18, 26, 120, 45, 14],
})
ns["chenh_pct"] = (ns.thuc_chi / ns.ngan_sach - 1) * 100
tong = ns.thuc_chi.sum() / ns.ngan_sach.sum() - 1
print(f"Tổng: {ns.ngan_sach.sum()} -> {ns.thuc_chi.sum()} ({tong:+.1%})")
print("Số hạng mục vượt:", (ns.chenh_pct > 0).sum(), "/", len(ns))
print(f"Trung vị chênh lệch: {ns.chenh_pct.median():+.1f}%")
con_lai = ns[ns.hang_muc != "Sửa ống nước"]
print(f"Bỏ hạng mục ống nước: {con_lai.thuc_chi.sum() / con_lai.ngan_sach.sum() - 1:+.1%}")
# Tổng: 390 -> 373.5 (-4.2%)
# Số hạng mục vượt: 5 / 8
# Trung vị chênh lệch: +4.5%
# Bỏ hạng mục ống nước: +6.0%
```

Từ ví dụ này, hãy theo dõi kế hoạch so với thực tế (planned vs actual) theo từng dòng, không chỉ theo tổng. Và đừng coi "dưới ngân sách" là bằng chứng ước lượng tốt.

## 6. Ma trận xác suất–tác động: hữu ích nhưng có giới hạn

Ma trận xác suất–tác động (probability–impact matrix) xếp mỗi rủi ro theo hai trục, thường ba mức thấp, vừa, cao, rồi tô màu các ô để quyết định rủi ro nào cần xử lý trước. Công cụ này phổ biến vì dễ vẽ, dễ giải thích với stakeholder.

Cox (2008) chỉ ra bốn giới hạn toán học. **Độ phân giải kém**: một ma trận điển hình chỉ so sánh đúng và rõ được một phần nhỏ các cặp rủi ro chọn ngẫu nhiên (ví dụ dưới 10%), và gán cùng mức cho những rủi ro rất khác nhau về định lượng. **Sai thứ tự**: ma trận có thể xếp rủi ro nhỏ hơn về định lượng lên mức cao hơn; khi tần suất và mức nghiêm trọng tương quan âm, ma trận còn có thể tệ hơn vô dụng, tức kém hơn cả việc xếp hạng ngẫu nhiên. **Phân bổ nguồn lực không tối ưu**: không thể dựa vào các ô để chia ngân sách giảm thiểu rủi ro. **Đầu vào và đầu ra mơ hồ**: phân loại mức nghiêm trọng không thể khách quan khi hậu quả còn bất định. Cox cũng ghi nhận các tiêu chuẩn như MIL-STD-882C và AS/NZS 4360:1999 thúc đẩy việc dùng ma trận, trong khi rất ít nghiên cứu kiểm chứng hiệu quả của nó.

Thomas, Bratvold và Bickel (2014) xem xét 30 bài báo của Society of Petroleum Engineers (SPE) và một số tiêu chuẩn quản lý rủi ro trong ngành dầu khí. Họ kết luận ma trận rủi ro tạo ra quyết định tuỳ tiện, vấn đề nằm trong chính cấu trúc nên không sửa được bằng cách chỉnh ô, và khuyên dùng phân tích rủi ro và phân tích quyết định.

**Bảng 3.** Ba rủi ro giả định trên ma trận 3 × 3 (ngưỡng: xác suất thấp dưới 10%, vừa 10–40%, cao trên 40%; thiệt hại thấp dưới 50, vừa 50–300, cao trên 300 triệu đồng)

| Rủi ro | Xác suất | Thiệt hại (triệu đồng) | Ô ma trận | Kỳ vọng thiệt hại (triệu đồng) |
| --- | --- | --- | --- | --- |
| R1 | 38% | 290 | vừa – vừa | 110,2 |
| R2 | 11% | 55 | vừa – vừa | 6,05 |
| R3 | 9% | 3.000 | thấp – cao | 270 |

R1 và R2 cùng một ô, nhưng kỳ vọng thiệt hại chênh khoảng 18 lần. R3 nằm ở ô "xác suất thấp", dễ bị xếp sau R1, dù kỳ vọng thiệt hại lớn gấp đôi R1 và một lần xảy ra có thể đủ làm dự án dừng.

Thực hành đề xuất: dùng ma trận để **sàng lọc ban đầu** và giao tiếp; với nhóm rủi ro hàng đầu thì ước lượng định lượng (xác suất nhân thiệt hại, hoặc một khoảng giá trị), rồi nối với mức reserve ở mục 4.5.

## 7. Quy trình 5 bước, giới hạn và kết luận

**Bảng 4.** Tóm tắt mức bằng chứng

| Nhận định | Mức bằng chứng | Cách nói chính xác hơn |
| --- | --- | --- |
| Ai cũng mắc planning fallacy | Mạnh, tái lập nhiều lần, chủ yếu trên sinh viên | Hiện tượng phổ biến; bằng chứng dự án nhóm còn ít |
| Nguyên nhân là optimism bias | Một phần | Inside view, trí nhớ lệch, và strategic misrepresentation ở dự án lớn |
| Dự án thật vượt chi phí có hệ thống | Mạnh với hạ tầng (258 dự án) | Cách đo còn tranh luận; luôn hỏi baseline |
| Outside view, reference class forecasting | Có cơ sở lý thuyết và ứng dụng chính sách | Phụ thuộc chất lượng dữ liệu lớp tham chiếu |
| Chia nhỏ việc giúp ước lượng tốt hơn | Có, nhưng không vạn năng | Dùng cùng dữ liệu quá khứ |
| Buffer theo tỷ lệ cố định | Yếu | Định cỡ theo dữ liệu, cập nhật thường xuyên |
| CPM cho biết việc nào quyết định tiến độ | Mạnh (toán học) | Lịch tất định lạc quan ở điểm hội tụ |
| Ma trận rủi ro để ra quyết định | Yếu | Chỉ để sàng lọc và giao tiếp |

Từ các bằng chứng trên, một quy trình gọn cho PM mới:

1. Người làm **liệt kê** các việc con (Kruger & Evans, 2004).
2. Tra **log** của các việc tương tự, không dựa vào trí nhớ (Buehler et al., 1994; Roy et al., 2005).
3. Lập **lớp tham chiếu** cho thời gian và chi phí của cả dự án (Flyvbjerg, 2006, 2008).
4. Dựng mạng CPM; đặt buffer ở cuối chuỗi găng và trước điểm hội tụ, định cỡ theo dữ liệu (Kelley & Walker, 1959; Herroelen & Leus, 2001; Schonberger, 1981).
5. Dùng ma trận rủi ro để sàng lọc, rồi định lượng các rủi ro hàng đầu (Cox, 2008; Thomas et al., 2014).

Với dự án có cạnh tranh để được duyệt, thêm **thẩm định độc lập** và trách nhiệm giải trình cho người đưa ra con số (Flyvbjerg et al., 2002; Flyvbjerg, 2006).

Bài này là một tổng quan tường thuật (narrative review), không phải tổng quan hệ thống hay phân tích gộp. Phần lớn thí nghiệm planning fallacy làm trên sinh viên và việc cá nhân; dữ liệu vượt chi phí của Flyvbjerg là dự án hạ tầng giao thông. Bằng chứng về dự án nhóm có hợp đồng ở các nước đang phát triển, kể cả Việt Nam, còn thiếu.

Kế hoạch trễ thường không phải vì người lập kém mà vì họ nhìn dự án từ bên trong. Lần tới khi bị hỏi "việc này mất bao lâu?", trước khi trả lời, hãy mở log của vài việc tương tự gần nhất và xem chúng thật sự mất bao lâu. Rồi dựng mạng công việc để biết float nằm ở đâu. Theo dõi các con số này trong pha thực thi là chủ đề của [bài 04](/blog/project-execution-running-the-project/).

## Tài liệu tham khảo

Buehler, R., Griffin, D., & Ross, M. (1994). Exploring the "planning fallacy": Why people underestimate their task completion times. *Journal of Personality and Social Psychology, 67*(3), 366–381. https://doi.org/10.1037/0022-3514.67.3.366

Cox, L. A. (2008). What's wrong with risk matrices? *Risk Analysis, 28*(2), 497–512. https://doi.org/10.1111/j.1539-6924.2008.01030.x

Flyvbjerg, B. (2006). From Nobel Prize to project management: Getting risks right. *Project Management Journal, 37*(3), 5–15. https://doi.org/10.1177/875697280603700302

Flyvbjerg, B. (2008). Curbing optimism bias and strategic misrepresentation in planning: Reference class forecasting in practice. *European Planning Studies, 16*(1), 3–21. https://doi.org/10.1080/09654310701747936

Flyvbjerg, B., Ansar, A., Budzier, A., Buhl, S., Cantarelli, C., Garbuio, M., Glenting, C., Holm, M. S., Lovallo, D., Lunn, D., Molin, E., Rønnest, A., Stewart, A., & van Wee, B. (2018). Five things you should know about cost overrun. *Transportation Research Part A: Policy and Practice, 118*, 174–190. https://doi.org/10.1016/j.tra.2018.07.013

Flyvbjerg, B., Holm, M. S., & Buhl, S. (2002). Underestimating costs in public works projects: Error or lie? *Journal of the American Planning Association, 68*(3), 279–295. https://doi.org/10.1080/01944360208976273

Fulkerson, D. R. (1962). Expected critical path lengths in PERT networks. *Operations Research, 10*(6), 808–817. https://doi.org/10.1287/opre.10.6.808

Goldratt, E. M. (1997). *Critical chain: A business novel*. North River Press.

Halkjelsvik, T., & Jørgensen, M. (2012). From origami to software development: A review of studies on judgment-based predictions of performance time. *Psychological Bulletin, 138*(2), 238–271. https://doi.org/10.1037/a0025996

Herroelen, W., & Leus, R. (2001). On the merits and pitfalls of critical chain scheduling. *Journal of Operations Management, 19*(5), 559–577. https://doi.org/10.1016/S0272-6963(01)00054-7

Kahneman, D., & Lovallo, D. (1993). Timid choices and bold forecasts: A cognitive perspective on risk taking. *Management Science, 39*(1), 17–31. https://doi.org/10.1287/mnsc.39.1.17

Kahneman, D., & Tversky, A. (1977). *Intuitive prediction: Biases and corrective procedures* (Technical report). Decision Research. https://apps.dtic.mil/sti/pdfs/ADA047747.pdf

Kahneman, D., & Tversky, A. (1982). Intuitive prediction: Biases and corrective procedures. In D. Kahneman, P. Slovic, & A. Tversky (Eds.), *Judgment under uncertainty: Heuristics and biases* (pp. 414–421). Cambridge University Press. https://doi.org/10.1017/CBO9780511809477.031

Kelley, J. E., Jr. (1961). Critical-path planning and scheduling: Mathematical basis. *Operations Research, 9*(3), 296–320. https://doi.org/10.1287/opre.9.3.296

Kelley, J. E., Jr., & Walker, M. R. (1959). Critical-path planning and scheduling. In *Papers presented at the December 1–3, 1959, Eastern Joint IRE-AIEE-ACM Computer Conference* (pp. 160–173). Association for Computing Machinery. https://doi.org/10.1145/1460299.1460318

Kruger, J., & Evans, M. (2004). If you don't want to be late, enumerate: Unpacking reduces the planning fallacy. *Journal of Experimental Social Psychology, 40*(5), 586–598. https://doi.org/10.1016/j.jesp.2003.11.001

Love, P. E. D., & Ahiaga-Dagbui, D. D. (2018). Debunking fake news in a post-truth era: The plausible untruths of cost underestimation in transport infrastructure projects. *Transportation Research Part A: Policy and Practice, 113*, 357–368. https://doi.org/10.1016/j.tra.2018.04.019

Raz, T., Barnes, R., & Dvir, D. (2003). A critical look at critical chain project management. *Project Management Journal, 34*(4), 24–32. https://doi.org/10.1177/875697280303400404

Roy, M. M., Christenfeld, N. J. S., & McKenzie, C. R. M. (2005). Underestimating the duration of future events: Memory incorrectly used or memory bias? *Psychological Bulletin, 131*(5), 738–756. https://doi.org/10.1037/0033-2909.131.5.738

Schonberger, R. J. (1981). Why projects are "always" late: A rationale based on manual simulation of a PERT/CPM network. *Interfaces, 11*(5), 66–70. https://doi.org/10.1287/inte.11.5.66

Thomas, P., Bratvold, R. B., & Bickel, J. E. (2014). The risk of using risk matrices. *SPE Economics & Management, 6*(2), 56–66. https://doi.org/10.2118/166269-PA

Weinstein, N. D. (1980). Unrealistic optimism about future life events. *Journal of Personality and Social Psychology, 39*(5), 806–820. https://doi.org/10.1037/0022-3514.39.5.806
