---
title: >-
  Chi phí thực của tái sinh tự nhiên có trợ giúp (ANR): bốn nhóm chi phí và cách
  ghi chép
type: article
tags:
  - article
  - biology
  - forest-restoration
  - restoration-economics
  - cost-analysis
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 5 Assessing the costs and benefits of ANR implementation
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 9 Assessing the costs
  of ANR.md
url: /blog/assessing-the-costs-of-anr/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
translationUrl: /en/blog/assessing-the-costs-of-anr/
translationTitle: >-
  The Real Cost of Assisted Natural Regeneration: Four Cost Groups and How to
  Track Them
description: >-
  Chi phí ANR gồm những khoản nào, con số 257 USD/ha nghĩa là gì, vì sao chi phí
  cơ hội có thể vượt chi phí triển khai, kèm mẫu ghi chi phí theo đơn vị.
isIndex: false
---
Chi phí của tái sinh tự nhiên có trợ giúp (assisted natural regeneration, ANR) gồm bốn nhóm: chi phí thiết lập (establishment), chi phí duy trì (maintenance), chi phí cơ hội (opportunity cost) và chi phí giao dịch (transaction cost). Con số hay được trích, trung bình 257 USD/ha (khoảng 20–579 USD/ha), chỉ là chi phí thiết lập năm đầu ở vùng nhiệt đới, tổng hợp từ một số ít nghiên cứu (Shono et al., 2020). Ở Brazil, ANR tốn trung bình 344 USD/ha theo giá tháng 12/2018, chưa bằng một phần sáu chi phí trồng cây con toàn diện tích (2.328 USD/ha), và một nửa số tiền đó rơi vào giai đoạn duy trì (Brancalion et al., 2019). Nếu bạn học lâm sinh, sinh thái hoặc đang lập dự toán phục hồi rừng, phần dưới chỉ cách tách các nhóm chi phí, đọc đúng một con số USD/ha và ghi chi phí theo đơn vị, kèm code Python.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Bốn nhóm chi phí**: thiết lập (năm 1–3), duy trì (từ năm 3), cơ hội (suốt đời dự án), giao dịch (chủ yếu trước khi can thiệp).
- **Đọc đúng phạm vi**: 257 USD/ha là chi phí năm 1; duy trì 31–213 USD/ha/năm (năm 1–5) và 14–17 USD/ha/năm (năm 5–15), không có trung bình (Shono et al., 2020).
- **Chi phí cơ hội** ở Rừng Đại Tây Dương (Brazil) khoảng 1.200–2.700 USD/ha/năm, cộng dồn bằng khoản tiết kiệm một lần của ANR sau khoảng 1,6–3,5 năm (tính từ Crouzeilles et al., 2020).
- **Hệ quả**: hỏi chi phí cho mỗi đơn vị kết quả ở từng vị trí, và ghi chi phí theo công, theo ha ngay từ ngày đầu.

</div>

## 1. ANR tốn bao nhiêu: ba câu hỏi trước mọi con số USD/ha

Chi phí phục hồi thường được chia thành ba loại: chi phí trực tiếp ban đầu (khoản đầu tư một lần cho các hoạt động phục hồi), chi phí vận hành cho quản lý và giám sát hằng năm, và chi phí cơ hội, tức lợi ích kinh tế bị bỏ qua của các cách dùng đất khác ở chính nơi phục hồi (ANR Practitioner Training Program, 2026). ANR rẻ ở loại thứ nhất, vì giảm hoặc bỏ hẳn chi phí nhân giống, ươm và trồng cây con (Shono et al., 2007). Tổng quan của Pacheco et al. (2024) về sáu phương án phục hồi cũng xếp tái sinh tự nhiên rẻ nhất, rồi đến rừng trồng; nông lâm kết hợp đắt nhất vì cần vốn ban đầu lớn.

Cái khó nằm ở số liệu. Theo Bodin et al. (2022), tài chính cho phục hồi còn thiếu một phần vì thiếu số liệu chi phí, lợi ích nhất quán: các dự án quá khác nhau và chưa có chuẩn thu thập chung. Trước khi dùng bất kỳ con số USD/ha nào, bạn nên hỏi ba câu:

1. **Khoản nào được tính?** Chỉ công làm cỏ và bảo vệ, hay cả khảo sát nền, họp dân, giám sát, lương quản lý, phí giấy phép, thu nhập từ đất bị bỏ qua, công lao động tình nguyện?
2. **Trong bao lâu, theo giá năm nào?** Năm đầu, ba năm hay mười lăm năm? Đô la năm 2011 khác đô la năm 2018.
3. **So với phương án nào, trên loại đất nào?** "Rẻ hơn 50%" so với trồng toàn diện tích trên đồng cỏ tranh khác với "rẻ hơn" so với để tự nhiên trên đất bỏ hoang sát rừng.

## 2. Bốn nhóm chi phí và hai cách phân loại

Khung phân loại và mốc thời gian trong mục này theo ANR Practitioner Training Program (2026).

### 2.1. Chi phí thiết lập (năm 1–3)

Chi phí thiết lập gồm bốn cấu phần:

- **Khảo sát nền và chọn địa điểm** (phần lớn cố định): bản đồ, GPS, máy ảnh, đi thực địa, kiểm tra đất, thuê người dẫn đường; xem bài về [khảo sát nền sinh thái – vật lý](/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/).
- **Gắn kết cộng đồng** (cố định và biến đổi): họp thôn, hội thảo, tờ rơi, xây dựng quy chế, lương cán bộ bám địa bàn.
- **Thực hiện biện pháp ANR** (phần lớn biến đổi): làm cỏ quanh cây tái sinh, xử lý đất, đường băng cản lửa, rào chắn gia súc, đồ bảo hộ, dụng cụ.
- **Trồng bổ sung nếu cần** (phần lớn biến đổi): cây con, vật tư vườn ươm, vận chuyển, đào hố, trồng, chăm sóc.

### 2.2. Chi phí duy trì (từ năm 3)

Chi phí duy trì gồm chi phí vận hành, báo cáo cho nhà tài trợ, bảo vệ khu đất, làm cỏ lặp lại, giám sát và quản lý thích ứng; khung lý tưởng kéo dài tới năm thứ 30. Thực tế ngắn hơn nhiều. Ở Brazil, nơi phần lớn dự án là trồng cây, gần 80% dự án kết thúc duy trì trong vòng 30 tháng. Hợp đồng với công ty phục hồi thường chỉ kéo dài tới khi tán cây đủ che cỏ, trong khi ở nhiều nơi đất thoái hoá và cỏ cạnh tranh khiến cây chưa kịp lớn (Brancalion et al., 2019). Dự toán ANR nên có khoản dự phòng cho việc chưa lường trước, và ghi rõ ai trả tiền duy trì sau năm thứ ba.

### 2.3. Chi phí cơ hội (suốt đời dự án)

Chi phí cơ hội là thu nhập bị bỏ qua khi đất dành cho phục hồi thay vì trồng trọt, chăn nuôi hay khai thác. Nó không nằm trong bảng chi tiêu của dự án nhưng có thật với người giữ đất (xem mục 5).

### 2.4. Chi phí giao dịch

Chi phí giao dịch là chi phí hành chính để đưa dự án vào hoạt động: thời gian và phí pháp lý khi thương lượng thoả thuận sử dụng đất, thiết kế dự án, xin giấy phép, tham vấn các bên, phí tham gia thị trường carbon hay xác minh tín chỉ. Phần lớn phát sinh trước khi có can thiệp ngoài thực địa. Với chính sách môi trường nói chung, Coggan et al. (2010) cho thấy chi phí giao dịch có mặt ở mọi khâu, từ thiết kế, ký hợp đồng, giám sát tới thực thi. Độ lớn của nó tuỳ vào đặc điểm của hàng hoá môi trường, các bên tham gia và thể chế. Riêng dự án ANR thì chưa có số liệu công bố.

### 2.5. Chi phí cố định và chi phí biến đổi

Cách phân loại thứ hai cắt ngang bốn nhóm trên. **Chi phí cố định** không đổi theo khối lượng công việc: thuê văn phòng, bảo hiểm, thuế, lương quản lý. **Chi phí biến đổi** tăng giảm theo quy mô: vật tư, vận chuyển, công nhật.

Khi phần cố định lớn, chi phí mỗi ha giảm khi quy mô tăng. Một khoản cố định giả định 100 triệu đồng chia cho 10 ha là 10 triệu đồng/ha; chia cho 100 ha chỉ còn 1 triệu đồng/ha. USD/ha của dự án nhỏ và dự án lớn vì thế khó đặt cạnh nhau, nhất là khi chỉ một bên tính lương quản lý.

**Bảng 1.** Bốn nhóm chi phí của ANR

| Nhóm | Thời điểm | Ai chịu | Đo bằng |
| --- | --- | --- | --- |
| Thiết lập | năm 1–3 | dự án, nhà tài trợ | công, vật tư, thiết bị |
| Duy trì | từ năm 3 | dự án, cộng đồng | công/ha/năm |
| Cơ hội | suốt đời dự án | hộ dân, chủ đất, doanh nghiệp, chính quyền | thu nhập ròng bỏ qua/ha/năm |
| Giao dịch | trước can thiệp, rồi định kỳ | dự án, các bên ký kết | giờ công, phí |

![Bốn nhóm chi phí của ANR theo thời gian](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-1-cc1058bf.webp)

**Hình 1.** Bốn nhóm chi phí của ANR theo thời gian. Mốc thời gian theo ANR Practitioner Training Program (2026); đường nét đứt đánh dấu tháng 30, khi gần 80% dự án ở Brazil đã dừng duy trì (Brancalion et al., 2019). Hình tự vẽ.

## 3. Các con số đang được trích: đọc đúng phạm vi

### 3.1. 257 USD/ha là chi phí năm đầu

Con số phổ biến nhất về chi phí ANR đến từ Table 1 của Shono et al. (2020) trên tạp chí *Unasylva* của FAO. Bảng ghi chi phí trực tiếp của ANR ở vùng nhiệt đới: thiết lập năm 1 trung bình 257 USD/ha (khoảng 20–579); duy trì và giám sát 31–213 USD/ha/năm cho năm 1–5 và 14–17 USD/ha/năm cho năm 5–15, cả hai không có trung bình. Số liệu tổng hợp từ nghiên cứu điển hình, ý kiến chuyên gia, mô hình chi phí và thí nghiệm ở Australia, Brazil, Malaysia, Niger, Philippines và South Africa. Chúng đã gồm làm cỏ và bảo vệ khỏi lửa, chăn thả, khai thác củi; trồng bổ sung và rào chắn thì làm chi phí tăng thêm. Nói gọn, 257 USD/ha là chi phí năm đầu của một ANR cơ bản, tính trên một mẫu nhỏ.

Giá trị trên của khoảng, 579 USD/ha, trùng với ước tính của Dugan (2011) cho ANR ở Philippines mà FAO (2019, tr. 42–43) trích lại. Ước tính đó giả định đồng cỏ tranh (*Imperata cylindrica*) có khoảng 800 cây tái sinh/ha, 1.000 m² đường băng cản lửa mỗi ha và khung triển khai ba năm. Cùng một con số mà hai tài liệu gắn với hai khung thời gian khác nhau: đó là lúc phải mở nguồn gốc ra đọc trước khi đưa vào dự toán.

### 3.2. Brazil: so sánh có hệ thống nhất

Brancalion et al. (2019) là đánh giá chi phí phục hồi có hệ thống nhất ở quy mô một nước: 58 phiếu khảo sát dự án ở Amazon, Atlantic Forest và Cerrado, đơn giá lấy từ phiếu hỏi lại, báo giá thị trường và 27 bảng dự toán, quy về giá tháng 12/2018 (1 USD = 3,87 R$). Ba kết quả chính:

- Tái sinh tự nhiên và tái sinh có trợ giúp rẻ hơn khoảng một bậc độ lớn nhưng chỉ có ở dưới 15% dự án; 60–90% phiếu khảo sát vẫn báo cáo trồng hoặc gieo trên toàn diện tích.
- Với ANR, tổng chi phí chia đều giữa giai đoạn triển khai và giai đoạn duy trì; với các phương pháp khác, phần lớn rơi vào giai đoạn triển khai.
- Tái sinh tự nhiên chỉ tốn bảo vệ; ANR chủ yếu tốn làm cỏ; các phương pháp đưa cây vào chủ yếu tốn gieo hoặc trồng.

![Chi phí trung bình (± độ lệch chuẩn) của năm phương pháp phục hồi ở Brazil, USD/ha theo giá tháng 12/2018, thang log](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-2-7cb89bde.webp)

**Hình 2.** Chi phí trung bình (± độ lệch chuẩn) của năm phương pháp phục hồi ở Brazil, USD/ha theo giá tháng 12/2018, thang log. Vẽ lại từ số liệu Table 1 của Brancalion et al. (2019).

Theo Table 1, ANR tốn 344 ± 156 USD/ha, gấp khoảng 7 lần tái sinh tự nhiên không rào (49 USD/ha) và bằng khoảng 15% trồng cây con toàn diện tích (2.328 ± 465 USD/ha); trồng bổ sung nằm giữa, 789 ± 478 USD/ha. Thứ tự giữa các phương pháp không cố định: độ lệch chuẩn của gieo hạt thẳng (± 991 USD/ha) lớn hơn khoảng cách giữa nó và trồng cây con, và gieo hạt ở Amazon rẻ hơn ở các biome khác.

### 3.3. FAO và Rừng Đại Tây Dương: hai so sánh khác

Dự án FAO khởi động năm 2006 ở Philippines kết luận chi phí ANR khoảng một nửa trồng cây thông thường (FAO, 2019, tr. 8). Ong (2011) ước tính 70–100 USD/ha cho ANR ở rừng thoái hoá của Malaysia, chủ yếu cắt dây leo và giải phóng cây mục đích. Cả Dugan (2011) và Ong (2011) ước tính trồng rừng tốn khoảng 1.000 USD/ha, nên ANR rẻ hơn ít nhất 50% (FAO, 2019, tr. 43).

Crouzeilles et al. (2020) ước tính 18,8 triệu ha ở Rừng Đại Tây Dương có thể phục hồi bằng tái sinh có trợ giúp, cộng 2,8 triệu ha tự tái sinh tới năm 2035, giảm 90,6 tỷ USD (77%) chi phí triển khai so với trồng cây. Con số 77% này là kết quả mô hình, không phải chi phí đo ngoài thực địa. Nó thuộc kịch bản tối đa trong bốn kịch bản, theo tỉ giá năm 2018. Kịch bản thận trọng nhất chỉ gồm đất có chi phí cơ hội dưới 1.289 USD/ha/năm, với 0,89 triệu ha và 3,7 tỷ USD tiết kiệm (xem mục 5).

### 3.4. Khi phục hồi không hề rẻ: Hole-in-the-Donut

Hole-in-the-Donut là khu đất ngập nước 6.600 acre (khoảng 2.670 ha) trong Vườn quốc gia Everglades (Florida, Mỹ). Sau hơn 50 năm canh tác, đất bỏ hoang từ năm 1975 bị cây tiêu Brazil (*Schinus terebinthifolius*) chiếm. Từ năm 1997, máy ủi san gần một nửa rừng tiêu nhưng cây mọc lại từ rễ và hạt; bước quyết định là bóc đất tới tận đá gốc. Đến tháng 7/2007, 4.000 acre đã được bóc, khoảng 7 triệu tấn đất bị đào lên, và nhiều cây bản địa tự quay lại. Tổng chi phí ước tính khoảng 90–120 triệu USD, phần lớn từ bán tín chỉ bù đắp đất ngập nước cho chủ đầu tư xây dựng (National Park Service, n.d.).

Chia thô con số đó cho 6.600 acre được khoảng 34.000–45.000 USD/ha, gấp hơn mười lần trồng cây con ở Brazil. Fact sheet không ghi năm tiền tệ, nên phép chia chỉ để hình dung độ lớn. Ví dụ này không cho thấy "ANR đắt". Nó cho thấy khi rào cản tái sinh nằm ở chính lớp đất, chi phí gỡ rào cản quyết định tổng chi phí; tái sinh tự nhiên chỉ làm phần việc rẻ sau đó.

**Bảng 2.** Hồ sơ các con số chi phí

| Con số | Nguồn | Phạm vi và đơn vị |
| --- | --- | --- |
| 257 USD/ha (20–579) | Shono et al., 2020 | thiết lập năm 1, nhiệt đới |
| 31–213; 14–17 USD/ha/năm | Shono et al., 2020 | duy trì năm 1–5; 5–15 |
| 344 ± 156 USD/ha | Brancalion et al., 2019 | cả dự án, Brazil, giá 12/2018 |
| 579 USD/ha | Dugan, 2011, dẫn theo FAO, 2019 | khung 3 năm, Philippines |
| 90,6 tỷ USD (77%) | Crouzeilles et al., 2020 | tiết kiệm mô hình, kịch bản tối đa |
| 90–120 triệu USD | National Park Service, n.d. | tổng dự án Everglades |

## 4. Yếu tố đẩy chi phí

Các con số ở mục 3 chênh nhau hàng chục lần. Phần lớn chênh lệch đến từ vài yếu tố đo được trước khi bỏ tiền. Các yếu tố dưới đây theo ANR Practitioner Training Program (2026).

**Mức suy thoái và cỏ dại.** Đất nén chặt hoặc cỏ phủ dày cần nhiều công hơn. Làm cỏ thường là khoản lớn nhất của ANR ở vùng nhiệt đới, và số liệu Brazil cũng cho thấy như vậy (Brancalion et al., 2019). Kỹ thuật cũng tạo khác biệt: cắt cỏ bằng dao có thể mất tới 12 công/ha, còn ép cỏ (grass pressing) chỉ cần 5–6 công/ha vì một người ép được khoảng 2.000 m² mỗi ngày (FAO, 2019, tr. 42; Shono et al., 2007).

**Nguồn hạt và lịch sử sử dụng đất.** Đất gần rừng còn sót tái sinh nhanh và rẻ vì hạt tự đến. Đất cô lập, thoái hoá phải gieo hoặc trồng. Đất từng thâm canh tốn thời gian và tiền hơn đất bỏ hoang ở vùng biên. Hai yếu tố này quyết định có cần trồng bổ sung không. FAO (2019, tr. 9) lấy khoảng 800 cây tái sinh/ha làm mức tối thiểu để ANR hiệu quả; với khoảng 3.000 cây/ha, tán khép trong hai đến ba năm. Dưới ngưỡng đó, trồng bổ sung đẩy chi phí lên: ở Brazil là 789 so với 344 USD/ha của ANR (Brancalion et al., 2019). Ví dụ thực tế có ở bài về [ANR có trồng bổ sung](/blog/case-studies-of-anr-part-2-with-enrichment-planting/).

**Khảo sát nền giúp tránh chi tiêu thừa.** Một khu đất có thể cần nhiều mức can thiệp, nên đo trước để chỉ trồng bổ sung ở nơi tái sinh không đủ. Ở gò đồi huyện Yên Mô (Ninh Bình), mật độ cây tái sinh đo được 29.500–41.000 cây/ha; các tác giả đề xuất chủ yếu khoanh nuôi, chỉ kết hợp trồng bổ sung hoặc trồng rừng ở một số lâm phần (Vũ Quang Nam & Đào Ngọc Chương, 2017). Nghiên cứu không tính chi phí, nhưng minh hoạ đúng cách làm: đo trước, chọn biện pháp theo từng lô.

**Bảo vệ khỏi lửa, gia súc, khai thác trái phép.** Đây là chi phí duy trì kéo dài. Làm đường băng cản lửa cần thêm khoảng 16 công/ha, và trong năm thứ hai, thứ ba, đường băng được phát lại hai lần mỗi năm (FAO, 2019, tr. 42).

**Quản trị, xã hội và áp lực kinh tế.** Thiếu tài trợ dài hạn, chính sách hỗ trợ yếu và chi phí gắn kết cộng đồng cao làm tăng tổng chi phí. Đất càng màu mỡ thì đưa ra khỏi sản xuất càng đắt. Xem bài về [rào cản kinh tế – xã hội và chính sách](/blog/socio-economic-and-policy-barriers-and-enabling-factors-for-assisted-natural-reg/).

Brancalion et al. (2019) tóm lại rằng chi phí phục hồi dao động theo giá nhân công, thời gian duy trì và mức suy thoái. Holl và Aide (2011) khuyên, trước khi chọn cách phục hồi, hãy ước đoán kết quả của tái sinh tự nhiên dựa trên sức phục hồi của hệ sinh thái, lịch sử sử dụng đất và cảnh quan xung quanh, rồi đối chiếu với mục tiêu và nguồn lực. Ở quy mô lớn hơn, xác định và mô hình hoá những nơi mà điều kiện sinh thái và kinh tế cho phép tái sinh tự nhiên là một ưu tiên nghiên cứu lớn (Chazdon & Guariguata, 2016).

**Bảng 3.** Yếu tố đẩy chi phí và biến cần đo ở khảo sát nền

| Yếu tố | Nhóm chi phí tăng theo | Biến đo ở khảo sát nền |
| --- | --- | --- |
| Suy thoái, cỏ dại | thiết lập, duy trì | độ che phủ cỏ, độ nén đất |
| Nguồn hạt | thiết lập (trồng bổ sung) | khoảng cách tới rừng, mật độ tái sinh |
| Lịch sử sử dụng đất | thiết lập, duy trì | số năm canh tác, thời gian bỏ hoang |
| Lửa, gia súc | duy trì | dấu vết cháy, dấu vết chăn thả |
| Quản trị, xã hội | giao dịch, duy trì | tình trạng quyền sử dụng đất, mức đồng thuận |
| Áp lực kinh tế | cơ hội | thu nhập ròng từ cách dùng đất hiện tại |

## 5. Chi phí cơ hội: khoản lớn nhất thường không nằm trong dự toán

Mỗi bên chịu chi phí cơ hội theo cách riêng: nông hộ mất thu nhập ròng từ đất canh tác và cả việc làm; chủ đất mất lợi nhuận trồng trọt, chăn nuôi; doanh nghiệp mất lợi nhuận xây dựng hay khai khoáng; chính quyền địa phương mất nguồn thu thuế và khoản ngân sách lẽ ra chi cho chương trình khác (ANR Practitioner Training Program, 2026). Naidoo et al. (2006) lập luận rằng khi quy hoạch đưa phân bố không gian của chi phí vào cùng lợi ích sinh học, một ngân sách giới hạn đạt lợi ích lớn hơn đáng kể.

Table 1 của Crouzeilles et al. (2020) cho thấy độ lớn của khoản này. Ba kịch bản đầu chỉ gồm đất có xác suất tái sinh tự nhiên ít nhất 50% và chi phí cơ hội dưới 1.289, 2.577 hoặc 5.155 USD/ha/năm; kịch bản tối đa gồm mọi đất có xác suất tái sinh trên 0,5. Mỗi kịch bản có một khoản tiết kiệm một lần so với trồng cây và một khoản chi phí cơ hội mỗi năm. Đoạn code dưới đây quy hai con số về mỗi ha và tính số năm để chi phí cơ hội cộng dồn bằng khoản tiết kiệm.

```python
import pandas as pd

# Table 1 của Crouzeilles et al. (2020), Rừng Đại Tây Dương
kb = pd.DataFrame({
    "kich_ban": ["Thấp", "Trung bình", "Cao", "Tối đa"],
    "dien_tich_trieu_ha": [0.89, 7.97, 15.7, 21.6],
    "tiet_kiem_ti_usd": [3.7, 33.6, 65.6, 90.6],        # một lần
    "co_hoi_ti_usd_nam": [1.07, 16.4, 41.7, 49.1],      # mỗi năm
})
kb["tiet_kiem_usd_ha"] = kb.tiet_kiem_ti_usd * 1e9 / (kb.dien_tich_trieu_ha * 1e6)
kb["co_hoi_usd_ha_nam"] = kb.co_hoi_ti_usd_nam * 1e9 / (kb.dien_tich_trieu_ha * 1e6)
kb["nam_hoa"] = kb.tiet_kiem_ti_usd / kb.co_hoi_ti_usd_nam   # không chiết khấu
print(kb.round(1).to_string(index=False))
```

Kết quả: khoản tiết kiệm khoảng 4.200 USD/ha ở cả bốn kịch bản, còn chi phí cơ hội khoảng 1.200 USD/ha/năm ở kịch bản thấp và 2.100–2.700 USD/ha/năm ở ba kịch bản còn lại. Cộng dồn không chiết khấu, chi phí cơ hội bằng khoản tiết kiệm sau khoảng 3,5 năm ở kịch bản thấp, và sau 1,6–2,0 năm ở ba kịch bản kia.

![Khoản tiết kiệm chi phí triển khai (một lần) và chi phí cơ hội (mỗi năm) trong bốn kịch bản ở Rừng Đại Tây Dương](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-3-c964f186.webp)

**Hình 3.** Khoản tiết kiệm chi phí triển khai (một lần) và chi phí cơ hội (mỗi năm) trong bốn kịch bản ở Rừng Đại Tây Dương. Số năm trên cột là thời gian để chi phí cơ hội cộng dồn, không chiết khấu, bằng khoản tiết kiệm. Vẽ từ Table 1 của Crouzeilles et al. (2020).

Hai lưu ý của chính các tác giả cần đọc kèm. Chi phí cơ hội họ báo cáo là ước tính cao, vì chưa tính lợi nhuận từ lâm nghiệp bền vững, lâm sản và chi trả dịch vụ môi trường. Ngoài ra, chuyển từ nông nghiệp sang rừng quản lý bền vững có thể mất 20 năm hoặc hơn, nên cần cơ chế giữ sinh kế trong thời gian đó (Crouzeilles et al., 2020). Dù vậy, ở cảnh quan nông nghiệp, chi phí cơ hội có thể vượt khoản tiết kiệm của ANR chỉ sau vài năm.

Nơi đặt ANR vì thế quan trọng không kém cách làm ANR. Molin et al. (2018) so sánh kịch bản giảm chi phí với cách ưu tiên phục hồi ven sông theo luật ở ba cảnh quan của Rừng Đại Tây Dương. Tính cả chi phí triển khai lẫn chi phí cơ hội, kịch bản này tiết kiệm nhiều nhất (20,9%) ở cảnh quan nông nghiệp cơ giới hoá; chỉ tính chi phí triển khai, mức tiết kiệm cao nhất (38,4%) thuộc về cảnh quan còn nhiều rừng, nơi tiềm năng tái sinh cao nhất.

Khi không tránh được đất có chi phí cơ hội cao, có bốn nhóm cơ chế bù đắp: chi trả dịch vụ hệ sinh thái (payments for ecosystem services, PES), tài chính carbon, hỗ trợ về quyền sử dụng đất, và các mô hình ANR tạo sinh kế như nông lâm kết hợp, lâm sản ngoài gỗ hay chăn thả luân phiên (ANR Practitioner Training Program, 2026); xem bài về [ANR kết hợp sản xuất](/blog/integrating-anr-with-crop-timber-or-livestock-production/). Ở Việt Nam, chính sách chi trả dịch vụ môi trường rừng (DVMTR) thu 16.746 tỷ đồng trong giai đoạn 2011–2020 (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021). Có điều DVMTR chỉ chi trả cho diện tích đã đạt tiêu chí rừng (Quốc hội, 2017; Chính phủ, 2018), nên trong những năm đầu khoanh nuôi, người giữ đất chịu chi phí cơ hội mà chưa có khoản bù này.

## 6. Rẻ hơn chưa chắc cho kết quả tương đương

Nếu ANR rẻ hơn mà cho kết quả như trồng cây thì chẳng có gì phải bàn. Bằng chứng phức tạp hơn thế. Phân tích tổng hợp (meta-analysis) 133 nghiên cứu ở rừng nhiệt đới của Crouzeilles et al. (2017) thấy mức thành công phục hồi của tái sinh tự nhiên cao hơn phục hồi chủ động 34–56% về đa dạng sinh học và 19–56% về cấu trúc thảm thực vật, sau khi kiểm soát độ che phủ rừng, lượng mưa, thời gian từ khi phục hồi và nhiễu loạn trước đó.

Reid et al. (2018) chỉ ra thiên lệch chọn vị trí theo hướng có lợi (positive site selection bias) trong các phân tích tổng hợp kiểu này. Nghiên cứu về tái sinh tự nhiên thường làm ở nơi đã có rừng thứ sinh, còn nghiên cứu trồng cây làm trên đủ loại điều kiện, kể cả đất trống có thể không bao giờ tự tái sinh, nên phía tái sinh tự nhiên gần như được bảo đảm sẵn một mức thành công. Thí nghiệm ghép cặp trên cùng địa điểm cho kết luận khác: tái sinh tự nhiên biến động lớn, và hai cách tiếp cận bổ trợ cho nhau. Câu "ANR rẻ hơn x% mà cho kết quả tương đương" vì vậy chưa có cơ sở chung.

Khi đổi đơn vị kết quả sang carbon, câu trả lời phụ thuộc vị trí. Busch et al. (2024) ước tính chi phí giảm phát thải (USD/tCO2) của tái sinh tự nhiên và rừng trồng ở 138 nước thu nhập thấp và trung bình, tính cả chi phí thực hiện, chi phí cơ hội và carbon lưu trong sản phẩm gỗ. Tái sinh tự nhiên rẻ hơn trên 46% diện tích phù hợp, rừng trồng rẻ hơn trên 54% còn lại; Đông Nam Á lục địa và Philippines thuộc nhóm nơi rừng trồng có lợi hơn. Chọn phương án rẻ hơn ở từng vị trí cho tiềm năng 31,4 GtCO2 với giá dưới 50 USD/tCO2, nhiều hơn 44% so với chỉ dùng tái sinh tự nhiên.

Kimball et al. (2015) đề xuất chỉ số trực tiếp hơn: kết quả trên mỗi đô la. Với 120 phương pháp phục hồi, họ tính phần trăm che phủ của cây bản địa trên mỗi đô la và thấy phương pháp cho độ che phủ cao nhất thường khác phương pháp phục hồi được nhiều diện tích nhất với cùng ngân sách. Báo cáo chi phí vì vậy cần đi kèm chỉ số kết quả như số cây tái sinh/ha, độ che phủ tán hay tấn CO2; cách đo có ở bài về [đánh giá kết quả và quản lý thích ứng](/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/).

## 7. Ghi chi phí theo đơn vị: mẫu cho dự án nhỏ

Số liệu chi phí dùng được chỉ có khi được ghi từ ngày đầu. Việc quan trọng nhất là ghi đơn giá và số đơn vị, không chỉ tổng tiền: đơn giá một công ép cỏ, diện tích xử lý mỗi ngày, bao nhiêu ngày công trên bao nhiêu ha. Bốn nguyên tắc đi kèm (ANR Practitioner Training Program, 2026):

1. Tách chi phí triển khai khỏi chi phí cơ hội, chi phí trực tiếp (rào, làm cỏ) khỏi chi phí cấp chương trình (giám sát, nhân sự); ghi rõ cố định hay biến đổi.
2. Quy công lao động tình nguyện hoặc không trả lương thành tiền, vì công lao động có thể là khoản lớn nhất của ANR.
3. Ghi đặc điểm lô (diện tích, mật độ tái sinh, độ che phủ cỏ), nguồn chính của biến động chi phí.
4. Dùng mẫu chuẩn để so sánh được giữa các dự án, ví dụ khung TEER (The Economics of Ecosystem Restoration) của Bodin et al. (2022).

FAO (2019, tr. 42) cho một bộ năng suất để đối chiếu: làm vòng cỏ quanh cây khoảng 1.000 m²/ngày; nhóm ba người ép cỏ và làm vòng cỏ xong 1 ha trong 5 ngày; duy trì cần khoảng một nửa số công thiết lập; tổng cộng khoảng 49 công/ha cho năm đầu và 31 công/ha mỗi năm cho năm thứ hai, thứ ba (Friday et al., 1999, dẫn theo FAO, 2019).

**Bảng 4.** Mẫu ghi chi phí theo hoạt động (số liệu giả định; trích bốn dòng của nhật ký dùng trong code bên dưới)

| Ngày | Lô | Hoạt động | Nhóm | Người × ngày | Đơn giá (đ/công) | Ha | Ghi chú lô |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 03/3 | A | ép cỏ | thiết lập, biến đổi | 3 × 2 | 250.000 | 1,2 | cỏ tranh 80%, 900 cây/ha |
| 05/3 | A | làm vòng cỏ | thiết lập, biến đổi | 3 × 3 | 250.000 | 1,2 | |
| 10/3 | A | đường băng | thiết lập, biến đổi | 4 × 4 | 250.000 | 1,2 | vật tư 300.000 đ |
| 12/3 | C | ép cỏ | thiết lập, biến đổi | 3 × 1 | 250.000 | 0,6 | 3.500 cây/ha |

Từ nhật ký này có thể suy ra công/ha và đồng/ha theo từng lô:

```python
import pandas as pd

# Nhật ký hoạt động giả định của một dự án ANR 3 lô (số minh hoạ)
log = pd.DataFrame({
    "lo":        ["A", "A", "A", "B", "B", "C"],
    "hoat_dong": ["ép cỏ", "làm vòng cỏ", "đường băng", "ép cỏ", "làm vòng cỏ", "ép cỏ"],
    "nhom":      ["thiết lập"] * 6,
    "so_nguoi":  [3, 3, 4, 3, 2, 3],
    "so_ngay":   [2, 3, 4, 3, 5, 1],
    "don_gia":   [250_000] * 6,            # VND/công
    "ha_xu_ly":  [1.2, 1.2, 1.2, 1.5, 1.5, 0.6],
    "vat_tu":    [0, 0, 300_000, 0, 0, 0],  # VND
})
log["cong"] = log.so_nguoi * log.so_ngay
log["chi_phi"] = log.cong * log.don_gia + log.vat_tu
log["cong_ha"] = log.cong / log.ha_xu_ly

theo_lo = log.groupby("lo").agg(cong=("cong", "sum"), chi_phi=("chi_phi", "sum"),
                                ha=("ha_xu_ly", "max"))
theo_lo["cong_ha"] = theo_lo.cong / theo_lo.ha
theo_lo["vnd_ha"] = theo_lo.chi_phi / theo_lo.ha
print(log[["lo", "hoat_dong", "cong", "cong_ha"]].round(1).to_string(index=False))
print(theo_lo.round({"cong_ha": 1, "vnd_ha": 0}).to_string())
```

Trong ví dụ, lô A tốn 25,8 công/ha (khoảng 6,7 triệu đồng/ha) vì cần cả đường băng, còn lô C chỉ 5 công/ha (1,25 triệu đồng/ha) vì tái sinh dày, chỉ cần ép cỏ. Riêng ép cỏ ở lô A tốn 5 công/ha, khớp mức 5–6 công/ha của FAO (2019). Đặt công/ha cạnh số liệu khảo sát nền, bạn giải thích được vì sao lô này đắt hơn lô kia.

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp khi ghi chi phí</p>

- Chỉ ghi tổng tiền theo đợt giải ngân, không ghi số công và diện tích.
- Bỏ qua công của người dân tự nguyện hoặc cán bộ hưởng lương từ nguồn khác.
- Gộp trồng bổ sung vào "chi phí ANR", nên không so được với Shono et al. (2020).
- Không ghi năm và loại tiền, nên vài năm sau không quy đổi được.

</div>

## 8. Kết luận

Hỏi "ANR có rẻ không" thì chưa đủ. Câu cần hỏi là: chi phí cho mỗi đơn vị kết quả, ở vị trí cụ thể này, gồm những khoản nào, trong bao lâu và so với phương án nào. Mỗi con số hiện có chỉ đúng trong phạm vi của nó: 257 USD/ha là năm đầu, 344 USD/ha là Brazil, 77% là mô hình. Không con số nào gồm chi phí cơ hội.

Với một dự án sắp làm, có thể bắt đầu bằng ba việc: khảo sát nền để biết lô nào cần trồng bổ sung, ước tính thu nhập ròng của đất trước khi khoanh, và mở nhật ký công theo mẫu ở mục 7. Số liệu chi phí ANR toàn cầu còn mỏng, và Việt Nam chưa có bộ số liệu công bố riêng cho khoanh nuôi xúc tiến tái sinh. Một dự án nhỏ ghi công theo lô, theo hoạt động, kèm mật độ tái sinh, đã có thể góp phần lấp khoảng trống này. Bài tiếp theo đặt các chi phí này cạnh lợi ích, chiết khấu dòng tiền và tính NPV: [định giá lợi ích của ANR](/blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/).

## Tài liệu tham khảo

ANR Practitioner Training Program. (2026). *Lesson 9: Assessing the costs of ANR* [Slide bài giảng; R. Soriaga, P. Durst, & R. Chazdon, contributors]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-9-English.pdf

Bodin, B., Garavaglia, V., Pingault, N., Ding, H., Wilson, S., Meybeck, A., Gitz, V., d'Andrea, S., & Besacier, C. (2022). A standard framework for assessing the costs and benefits of restoration: Introducing The Economics of Ecosystem Restoration. *Restoration Ecology, 30*(3), e13515. https://doi.org/10.1111/rec.13515

Brancalion, P. H. S., Meli, P., Tymus, J. R. C., Lenti, F. E. B., Benini, R. M., Silva, A. P. M., Isernhagen, I., & Holl, K. D. (2019). What makes ecosystem restoration expensive? A systematic cost assessment of projects in Brazil. *Biological Conservation, 240*, 108274. https://doi.org/10.1016/j.biocon.2019.108274

Busch, J., Bukoski, J. J., Cook-Patton, S. C., Griscom, B., Kaczan, D., Potts, M. D., Yi, Y., & Vincent, J. R. (2024). Cost-effectiveness of natural forest regeneration and plantations for climate mitigation. *Nature Climate Change, 14*(9), 996–1002. https://doi.org/10.1038/s41558-024-02068-1

Chazdon, R. L., & Guariguata, M. R. (2016). Natural regeneration as a tool for large-scale forest restoration in the tropics: Prospects and challenges. *Biotropica, 48*(6), 716–730. https://doi.org/10.1111/btp.12381

Chính phủ. (2018). *Nghị định 156/2018/NĐ-CP quy định chi tiết thi hành một số điều của Luật Lâm nghiệp* (ngày 16/11/2018). https://vnuf.edu.vn/wp-content/uploads/documents/10180/11263474/11263476_Nghi%20dinh_156-2018-N%C4%90-CP..pdf

Coggan, A., Whitten, S. M., & Bennett, J. (2010). Influences of transaction costs in environmental policy. *Ecological Economics, 69*(9), 1777–1784. https://doi.org/10.1016/j.ecolecon.2010.04.015

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

Crouzeilles, R., Ferreira, M. S., Chazdon, R. L., Lindenmayer, D. B., Sansevero, J. B. B., Monteiro, L., Iribarrem, A., Latawiec, A. E., & Strassburg, B. B. N. (2017). Ecological restoration success is higher for natural regeneration than for active restoration in tropical forests. *Science Advances, 3*(11), e1701345. https://doi.org/10.1126/sciadv.1701345

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR): A practical manual*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/ca4191en/ca4191en.pdf

Holl, K. D., & Aide, T. M. (2011). When and where to actively restore ecosystems? *Forest Ecology and Management, 261*(10), 1558–1563. https://doi.org/10.1016/j.foreco.2010.07.004

Kimball, S., Lulow, M., Sorenson, Q., Balazs, K., Fang, Y.-C., Davis, S. J., O'Connell, M., & Huxman, T. E. (2015). Cost-effective ecological restoration. *Restoration Ecology, 23*(6), 800–810. https://doi.org/10.1111/rec.12261

Molin, P. G., Chazdon, R., Frosini de Barros Ferraz, S., & Brancalion, P. H. S. (2018). A landscape approach for cost-effective large-scale forest restoration. *Journal of Applied Ecology, 55*(6), 2767–2778. https://doi.org/10.1111/1365-2664.13263

Naidoo, R., Balmford, A., Ferraro, P. J., Polasky, S., Ricketts, T. H., & Rouget, M. (2006). Integrating economic costs into conservation planning. *Trends in Ecology & Evolution, 21*(12), 681–687. https://doi.org/10.1016/j.tree.2006.10.003

National Park Service. (n.d.). *Hole-in-the-Donut restoration* [Fact sheet]. South Florida Natural Resources Center, Everglades National Park. https://training.ifas.ufl.edu/WaterQuality2011/106_PR_Serra/Hole_in_the_Donut_Fact_Sheet.pdf

Pacheco, P., Beatty, C., & Patel, J. (2024). An economic view on the costs and benefits of forest restoration. In P. Katila, C. J. Pierce Colfer, W. de Jong, G. Galloway, P. Pacheco, & G. Winkel (Eds.), *Restoring forests and trees for sustainable development* (pp. 238–260). Oxford University Press. https://doi.org/10.1093/9780197683958.003.0009

Quốc hội. (2017). *Luật Lâm nghiệp số 16/2017/QH14* (thông qua ngày 15/11/2017; hiệu lực 01/01/2019). https://vnuf.edu.vn/wp-content/uploads/documents/10180/6215612/6215614_Luat%20Lam%20nghiep_16-2017-QH14..pdf

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Shono, K., Chazdon, R., Bodin, B., Wilson, S., & Durst, P. (2020). Assisted natural regeneration: Harnessing nature for restoration. *Unasylva, 71*(252), 71–81. https://doi.org/10.4060/cb1600en

Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường. (2021). *Báo cáo đánh giá hệ sinh thái quốc gia* (sáng kiến BES-Net). Hà Nội. https://files.ipbes.net/ipbes-web-prod-public-files/webform/impact_tracking_database/62518/202244%20Vietnams%20National%20Ecosystem%20Assessment.pdf

Vũ Quang Nam, & Đào Ngọc Chương. (2017). Một số đặc điểm tái sinh tự nhiên của các trạng thái thảm thực vật ở khu vực gò đồi huyện Yên Mô, tỉnh Ninh Bình. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (3), 36–45. https://journal.vnuf.edu.vn/vi/article/download/1072/975/1948
