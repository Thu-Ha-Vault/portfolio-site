---
title: >-
  Đánh giá cảnh quan xã hội trước khi khoanh nuôi: các bên liên quan, quyền và
  FPIC
type: article
tags:
  - article
  - biology
  - forest-restoration
  - natural-regeneration
  - stakeholder-analysis
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 3 Conducting baseline site and landscape assessments
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 6 Conducting
  assessments of the social landscape.md
url: /blog/conducting-assessments-of-the-social-landscape/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
translationUrl: /en/blog/conducting-assessments-of-the-social-landscape/
translationTitle: >-
  Social Landscape Assessment Before Natural Regeneration: Stakeholders, Rights,
  FPIC
description: >-
  Hướng dẫn 5 bước đánh giá cảnh quan xã hội cho ANR: phân tích các bên liên
  quan, bản đồ tenure, bản đồ có sự tham gia, FPIC và đạo đức thực địa.
isIndex: false
---
Đánh giá cảnh quan xã hội (social landscape assessment) cho tái sinh tự nhiên có trợ giúp (assisted natural regeneration, ANR) là việc thu thập có hệ thống thông tin về những người sống quanh khu định khoanh nuôi: ai có quyền, ai dùng tài nguyên gì và ở đâu, theo luật lệ nào, ai kết nối với ai. Việc này cần làm vì ba trong năm rào cản tái sinh mà Shono et al. (2007) kể ra là hành vi của con người: cháy, chăn thả và khai thác gỗ. Tài liệu tập huấn ANR năm 2026 chia việc đánh giá thành 4 thành phần (tenure và quyền; thể chế và luật lệ; tham gia, hoà nhập và lợi ích; mạng lưới xã hội) và 5 phương pháp (PRA, thảo luận nhóm, khảo sát hộ, phỏng vấn người am hiểu, lập bản đồ mạng lưới) (Wilson et al., 2026). Bài này dành cho sinh viên lâm nghiệp, cán bộ khu bảo tồn và người làm dự án phục hồi rừng. Bạn sẽ có quy trình 5 bước, bảng chỉ số baseline xã hội, checklist FPIC và một đoạn code Python phân tích mạng lưới các bên.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Lửa, trâu bò và dao rựa là rào cản do người: muốn gỡ thì phải biết ai gây ra, ai kiểm soát.
- Tách người **có quyền** (rights-holder) khỏi người **có lợi ích** (stakeholder). Ma trận lợi ích – ảnh hưởng dễ che mất nhóm có quyền nhưng yếu thế.
- Lập bản đồ **access thực tế**, không chỉ ranh giới pháp lý.
- Bản đồ có sự tham gia bổ sung thông tin mà ảnh vệ tinh và kiểm kê nhà nước không có, nhưng ai cầm bút cũng là câu hỏi quyền lực.
- FPIC là quy trình nhiều bước, có quyền từ chối và rút lại đồng thuận, không phải một chữ ký.

</div>

## 1. Đánh giá cảnh quan xã hội là gì và vì sao ANR cần nó

ANR đẩy nhanh diễn thế tự nhiên bằng cách gỡ bỏ những thứ đang chặn nó. Shono et al. (2007) kể ra các rào cản đó: đất thoái hoá, cỏ dại cạnh tranh, và các nhiễu động lặp lại như cháy, chăn thả, khai thác gỗ. Hai rào cản đầu thuộc về sinh thái. Ba rào cản sau là việc người ta làm hằng năm, ở những chỗ cụ thể, vì những lý do cụ thể. Ô mẫu đo kỹ đến đâu cũng chỉ cho thấy vết cháy. Nó không nói ai đốt, đốt để làm gì, và ai có thể ngồi lại thương lượng để ngừng.

Tài liệu tập huấn ANR nói thẳng điều này. Ở cảnh quan đa mục đích, nhiều chủ thể, chăn thả, chặt củi và lửa được quản lý chủ yếu bằng **quy ước được thương lượng** (negotiated by-laws) và **social fencing** (hàng rào xã hội). Cả hai chỉ chạy được khi dựa trên gắn kết xã hội sẵn có và sự tham gia công bằng (Wilson et al., 2026). Ở tầm rộng hơn, Chazdon và Guariguata (2016) xếp các yếu tố kinh tế, xã hội và pháp lý vào nhóm thách thức của tái sinh tự nhiên quy mô lớn; Chazdon et al. (2020) cho thấy kết quả tái sinh trên đất nông nghiệp cũ phụ thuộc vào chính sách, và có chính sách gây hiệu ứng ngược. Các rào cản thể chế ở cấp quốc gia có trong [bài về rào cản kinh tế – xã hội](/blog/socio-economic-and-policy-barriers-and-enabling-factors-for-assisted-natural-reg/); bài này làm việc ở cấp khu vực và cảnh quan.

Vì vậy đánh giá cảnh quan xã hội là một nửa của baseline. Nửa kia là [khảo sát sinh thái – vật lý](/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/). Tài liệu tập huấn minh hoạ bằng cách chồng lớp xã hội lên lớp sinh thái để tìm nơi vừa có tiềm năng tái sinh vừa khả thi về mặt xã hội (Wilson et al., 2026). Hình 1 là quy trình 5 bước được dùng trong bài.

```mermaid
flowchart TB
    A["1. Các bên liên quan: xác định, phân loại, quan hệ"] --> B["2. Bản đồ tenure và resource-use"]
    B --> C["3. Bản đồ có sự tham gia, PPGIS"]
    C --> D["4. FPIC: đồng thuận tự do, trước, đủ thông tin"]
    D --> E["5. Đạo đức thực địa xuyên suốt"]
    E --> F["Thiết kế ANR, quản trị và giám sát"]
    D -.->|"cộng đồng từ chối hoặc đổi điều kiện"| A
```

*Hình 1. Quy trình 5 bước đánh giá cảnh quan xã hội cho ANR. Bước 5 áp dụng từ đầu đến cuối; mũi tên đứt: FPIC có thể buộc quay lại từ đầu.*

## 2. Khung khái niệm: những thuật ngữ cần phân biệt

### Stakeholder và rights-holder

Bên liên quan (stakeholder) là bất kỳ ai có lợi ích, ảnh hưởng hoặc chịu tác động. Người có quyền (rights-holder) là người có quyền theo luật hoặc luật tục đối với đất, cây và tài nguyên. Quy tắc đầu tiên trong mười quy tắc lấy con người làm trung tâm cho phục hồi hệ sinh thái của Elias et al. (2022) là ghi nhận sự đa dạng và quan hệ giữa hai nhóm này; quy tắc thứ tư là củng cố tenure cho nhóm yếu thế. Người có quyền vì thế khác một bên có lợi ích ngồi cùng bàn với doanh nghiệp hay NGO. Quyết định của họ có giá trị pháp lý hoặc đạo lý mà bên khác không có.

**Bảng 1.** Ba vai trò quanh một khu ANR giả định ở vùng đồi trung du

| Vai trò | Ví dụ | Điều bài đánh giá phải ghi |
| --- | --- | --- |
| Rights-holder | hộ nhận khoán bảo vệ rừng, cộng đồng có rừng theo luật tục | quyền gì, giấy tờ hay luật tục, ai trong hộ giữ quyền |
| Stakeholder | kiểm lâm, UBND xã, thương lái, NGO | lợi ích, ảnh hưởng, quan hệ với nhau |
| Người chịu tác động | nhóm chăn thả, phụ nữ hái măng và củi | mất gì nếu khoanh nuôi, có phương án thay thế không |

### Property và access

Ribot và Peluso (2003) định nghĩa **access** là *khả năng* hưởng lợi từ một thứ, khác với **property** là *quyền* hưởng lợi. Access giống một "bó quyền lực" (bundle of powers) hơn là một "bó quyền" (bundle of rights). Sikor và Lund (2009) bổ sung rằng cả quyền lẫn access đều gắn với việc thực thi quyền lực và thẩm quyền. Ra thực địa, chuyện này rất dễ gặp. Trên giấy, mảnh đồi thuộc ban quản lý rừng. Người hưởng lợi thật lại là nhóm chăn thả, vì họ có trâu bò và có đường đi vào.

### Tenure và tenure security

Tài liệu tập huấn mô tả **tenure** là bó quyền đối với đất và cây: tiếp cận, thu hái, quản lý và loại trừ (Wilson et al., 2026). **Tenure security** là mức độ các quyền đó được bảo đảm. Phân tích tổng hợp (meta-analysis) của Robinson et al. (2014) trên 36 công trình, 118 trường hợp cho thấy tenure an toàn hơn đi kèm mất rừng ít hơn, bất kể hình thức tenure là gì. Phần chính sách của tenure có trong bài về rào cản kinh tế – xã hội.

### Social fencing, enclosure và exclosure

**Social fencing** là bảo vệ khu tái sinh bằng thoả thuận cộng đồng thay cho hàng rào vật lý. Tài liệu tập huấn đề nghị dùng phỏng vấn người am hiểu để tìm hiểu cơ chế này đã có chưa và có khả thi không (Wilson et al., 2026). Yirdaw và Monge (2018) đề nghị dùng **enclosure** thay cho exclosure trong phục hồi, vì enclosure không loại trừ hoàn toàn tác động bên ngoài và có thể dung hoà nhu cầu sinh kế của người dân.

### Tiếp cận cảnh quan

Sayer et al. (2013) đưa ra 10 nguyên tắc cho tiếp cận cảnh quan (landscape approach), nhấn mạnh quản lý thích ứng, sự tham gia của nhiều bên và đa mục tiêu. Họ ghi nhận thể chế và quản trị là trở ngại lớn. Mansourian (2017) đề xuất một khung hỗ trợ ra quyết định về quản trị cho phục hồi cảnh quan rừng (forest landscape restoration, FLR). Kết quả đánh giá xã hội là dữ liệu đầu vào cho các khung đó.

## 3. Bước 1 – Xác định, phân loại và phân tích quan hệ các bên liên quan

Reed et al. (2009) chia phương pháp phân tích các bên liên quan (stakeholder analysis) trong quản lý tài nguyên thiên nhiên thành ba nhóm: **xác định** các bên, **phân biệt và phân loại** họ, và **phân tích quan hệ** giữa họ. Một danh sách phẳng chỉ làm được nhóm thứ nhất.

**Bảng 2.** Ba nhóm phương pháp và đầu ra

| Nhóm | Câu hỏi | Công cụ thường dùng | Đầu ra | Rủi ro |
| --- | --- | --- | --- | --- |
| Xác định | Ai liên quan? | hội thảo, KII, giới thiệu dây chuyền | danh sách có lý do | bỏ sót người vắng mặt |
| Phân loại | Họ khác nhau thế nào? | ma trận lợi ích – ảnh hưởng, phân nhóm theo quyền | ma trận, Bảng 1 | che mất nhóm yếu thế |
| Quan hệ | Ai nối với ai? | Net-Map, social network analysis | sơ đồ mạng, chỉ số trung tâm | dữ liệu quan hệ nhạy cảm |

Grimble và Wellard (1997) đã tổng quan các phương pháp stakeholder trong quản lý tài nguyên thiên nhiên. Reed (2008) nhắc rằng tham gia không tự động cho kết quả tốt. Chất lượng quyết định phụ thuộc nhiều vào quá trình. Vì vậy nên coi tham gia là một quá trình, không phải một bộ công cụ: bắt đầu càng sớm càng tốt, chọn đại diện các bên có hệ thống, đặt mục tiêu rõ và cần người facilitation có kỹ năng.

### Ma trận lợi ích – ảnh hưởng

Công cụ phân loại phổ biến nhất là ma trận lợi ích – ảnh hưởng (interest–influence matrix), chia các bên thành bốn ô: key players (lợi ích và ảnh hưởng đều cao), context setters (ảnh hưởng cao, lợi ích thấp), subjects (lợi ích cao, ảnh hưởng thấp) và crowd. Hình 2 là ví dụ với dữ liệu mô phỏng.

![Ma trận lợi ích – ảnh hưởng cho một khu ANR giả định (điểm 1–5, dữ liệu mô phỏng)](/vault-assets/bv-lesson-6-conducting-assessments-of-the-s-1-903884e3.webp)

*Hình 2. Ma trận lợi ích – ảnh hưởng cho một khu ANR giả định (điểm 1–5, dữ liệu mô phỏng). Chấm xanh: bên có quyền theo luật hoặc luật tục. Nhóm chăn thả và NGO hỗ trợ cùng điểm (4; 2) nên chung một chấm.*

Hãy nhìn góc dưới bên phải. Phụ nữ hái măng và củi có lợi ích cao (5/5) nhưng ảnh hưởng thấp nhất, trong khi họ có quyền thu hái theo tập quán. Nếu làm theo công thức quen thuộc, quản lý chặt key players và chỉ thông báo cho subjects, dự án sẽ gạt ra ngoài đúng những người mất nhiều nhất. Đó là lý do quy tắc 1 và 4 của Elias et al. (2022) đòi tách rights-holder ra trước khi xếp ô. Tài liệu tập huấn cũng yêu cầu đưa vào nhóm ít được nhìn thấy: phụ nữ, thanh niên, người di cư, người thuê đất (Wilson et al., 2026).

### Phân tích mạng lưới

Prell et al. (2009) cho thấy social network analysis bổ sung cho stakeholder analysis bằng cách chỉ ra ai ở trung tâm và ai ở rìa mạng lưới, giúp tránh củng cố tình trạng bị gạt ra lề. Tài liệu tập huấn gợi ý hội thảo nhiều bên để vẽ quan hệ hợp tác, tìm **tổ chức kết nối** (bridging organizations), ví dụ người môi giới giữa nông dân và người chăn thả, và đo mức tin cậy (Wilson et al., 2026). Hướng dẫn của Viện Tài nguyên Thế giới (WRI) dùng Net-Map và bảng hỏi để lập bản đồ quan hệ, ưu tiên và giá trị của các bên trong phục hồi (Buckingham et al., 2018).

Đoạn code sau xếp ô ma trận, tính số liên kết (degree) và độ trung gian (betweenness centrality) cho mạng lưới giả định, rồi in các bên có quyền nhưng ảnh hưởng thấp.

```python
import pandas as pd
import networkx as nx

# Dữ liệu mô phỏng: điểm 1–5 do nhóm đánh giá chấm sau hội thảo và KII
ben = pd.DataFrame({
    "ben": ["UBND xã", "Hạt kiểm lâm", "BQL rừng phòng hộ", "Trưởng thôn",
            "Hộ nhận khoán", "Nhóm chăn thả", "Phụ nữ hái măng, củi",
            "Hộ trồng keo giáp ranh", "Hội Phụ nữ xã", "NGO hỗ trợ",
            "Thương lái keo", "Thanh niên đi làm xa"],
    "loi_ich":   [3, 4, 5, 4, 5, 4, 5, 4, 3, 4, 2, 2],
    "anh_huong": [5, 5, 4, 4, 3, 2, 1, 3, 3, 2, 3, 1],
    "co_quyen":  [0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1],  # quyền theo luật hoặc luật tục
})

def o_ma_tran(r, nguong=3):
    if r.loi_ich > nguong and r.anh_huong > nguong:
        return "key player"
    if r.loi_ich > nguong:
        return "subject"
    if r.anh_huong > nguong:
        return "context setter"
    return "crowd"

ben["o"] = ben.apply(o_ma_tran, axis=1)

# Quan hệ hợp tác ghi được từ bài tập Net-Map (vô hướng)
lien_ket = [
    ("Hạt kiểm lâm", "UBND xã"), ("Hạt kiểm lâm", "BQL rừng phòng hộ"),
    ("BQL rừng phòng hộ", "Hộ nhận khoán"), ("UBND xã", "Trưởng thôn"),
    ("Trưởng thôn", "Hộ nhận khoán"), ("Trưởng thôn", "Nhóm chăn thả"),
    ("Trưởng thôn", "Hội Phụ nữ xã"), ("Hội Phụ nữ xã", "Phụ nữ hái măng, củi"),
    ("Nhóm chăn thả", "Hộ trồng keo giáp ranh"),
    ("Hộ trồng keo giáp ranh", "Thương lái keo"),
    ("NGO hỗ trợ", "Hội Phụ nữ xã"), ("NGO hỗ trợ", "BQL rừng phòng hộ"),
    ("UBND xã", "Hội Phụ nữ xã"),
]
G = nx.Graph()
G.add_nodes_from(ben["ben"])
G.add_edges_from(lien_ket)

ben["so_lien_ket"] = ben["ben"].map(dict(G.degree()))
ben["betweenness"] = ben["ben"].map(nx.betweenness_centrality(G)).round(2)
print(f"Mật độ mạng lưới: {nx.density(G):.2f}")
print(ben.sort_values("betweenness", ascending=False).to_string(index=False))

# Cảnh báo: bên có quyền nhưng rơi vào ô "subject" hoặc "crowd"
bo_sot = ben[(ben.co_quyen == 1) & ben.o.isin(["subject", "crowd"])]
print("\nCó quyền nhưng ảnh hưởng thấp:", ", ".join(bo_sot["ben"]))
print("Không có liên kết:", ", ".join(n for n in G if G.degree(n) == 0))
```

Kết quả: trưởng thôn có betweenness cao nhất (0,44), là tác nhân kết nối duy nhất giữa nhóm chăn thả với chính quyền và kiểm lâm. Hội Phụ nữ xã nằm ở ô crowd của ma trận nhưng có 4 liên kết và betweenness 0,25, là kênh duy nhất tới phụ nữ hái măng. Thanh niên đi làm xa, trong ví dụ là người thừa kế đất của gia đình, không có liên kết nào. Ma trận cho biết ai mạnh, ai yếu. Mạng lưới cho biết thông tin đi qua ai. Hai câu hỏi khác nhau, nên bạn cần cả hai.

![Mạng lưới hợp tác giả định](/vault-assets/bv-lesson-6-conducting-assessments-of-the-s-2-c7e3075b.webp)

*Hình 3. Mạng lưới hợp tác giả định; cỡ nút tỷ lệ với betweenness, chấm xanh là bên có quyền.*

Một ví dụ thật từ tài liệu tập huấn là mạng lưới ANR ở Philippines: chính quyền địa phương ban hành nghị quyết công nhận "khu ANR"; Bộ Môi trường và Tài nguyên (DENR) cung cấp khung pháp lý và bản tin kỹ thuật để chuyển trọng tâm từ trồng cây sang ANR; nông dân và nhóm dân sự tuần tra, làm đường băng cản lửa; tổ chức xã hội dân sự đào tạo; nhóm nghiên cứu xác nhận hiệu quả chi phí (Wilson et al., 2026).

## 4. Bước 2 – Bản đồ tenure và resource-use

Bước này đưa câu hỏi ai dùng gì, ở đâu, theo luật nào lên bản đồ. Các lớp tối thiểu: ranh giới pháp lý (đất giao, rừng đặc dụng, phân khu chức năng); quyền theo luật tục; khu chăn thả và lối đi gia súc; khu lấy củi và lâm sản ngoài gỗ; điểm hay cháy và nguồn lửa (đốt nương, đốt cỏ); khu tranh chấp.

Ribot và Peluso (2003) đề xuất phân tích access bằng cách lần theo các phương tiện, quan hệ và quá trình cho phép từng chủ thể hưởng lợi. Áp vào bản đồ, mỗi vùng sử dụng cần ghi thêm: ai hưởng lợi thật, nhờ đâu (vốn, lao động, quan hệ với chính quyền, đường đi), dù họ có quyền chính thức hay không.

Cách làm thực tế là đi từ giấy tờ ra thực địa. Bắt đầu bằng bản đồ ranh giới và hồ sơ giao đất, giao rừng do xã và kiểm lâm giữ; in khu vực lên ảnh vệ tinh khổ lớn; rồi đi lát cắt cùng người chăn thả, người lấy củi và người trồng keo giáp ranh, đánh dấu trực tiếp lên bản in. Những câu hỏi mở như "trâu bò nhà anh mùa khô ăn ở đâu?" thường cho câu trả lời đúng hơn câu hỏi về quyền. Chỗ nào bản đồ giấy và bản đồ đi bộ lệch nhau, chỗ đó access khác property. Đó cũng thường là chỗ xung đột khi bắt đầu khoanh nuôi.

Tài liệu tập huấn đề xuất ba chỉ số tenure: tỷ lệ hộ có quyền được công nhận trong khu ANR, tách theo giới của người giữ thửa; mức rõ ràng của quy định về sở hữu cây, thu hái và chia lợi ích; và cảm nhận về mức an toàn của quyền, tách theo nam, nữ và thanh niên (Wilson et al., 2026).

Mỗi nhiễu động do con người trong danh sách của Shono et al. (2007) cần một lớp bản đồ tương ứng, từ đó mới suy ra biện pháp (Bảng 3).

**Bảng 3.** Từ rào cản đến biện pháp

| Rào cản | Hành vi, người liên quan | Lớp bản đồ | Biện pháp gợi ý |
| --- | --- | --- | --- |
| Cháy | đốt nương, đốt cỏ cho trâu bò ăn | nguồn lửa, mùa đốt | đường băng cản lửa, quy ước về lửa |
| Chăn thả | nhóm chăn thả, hộ có gia súc | bãi chăn, lối đi | thoả thuận chăn thả, enclosure |
| Khai thác gỗ, củi | hộ thiếu chất đốt, người bán gỗ | khu lấy củi | khu lấy củi thay thế, social fencing |

Biện pháp lấy từ tài liệu tập huấn (Wilson et al., 2026) và Yirdaw và Monge (2018).

Ví dụ Niger trong tài liệu tập huấn cho thấy tenure của cây quyết định thế nào: khi nhà nước sở hữu toàn bộ cây, nông dân không có động lực để cây mọc; tài liệu ghi rằng một luật năm 2020 đã trao quyền rõ cho chủ đất (chưa đối chiếu với văn bản luật), và các uỷ ban liên làng được cả chính quyền lẫn lãnh đạo truyền thống công nhận (Wilson et al., 2026). Sendzimir et al. (2011) ghi nhận hơn 5 triệu ha được phục hồi rừng ở Maradi và Zinder. Chi tiết về FMNR có trong [bài về tích hợp ANR với sản xuất](/blog/integrating-anr-with-crop-timber-or-livestock-production/).

Một ví dụ Việt Nam: báo cáo phân vùng Khu bảo tồn Saola Quảng Nam ghi nhận lửa rừng và lấn chiếm đất rừng xảy ra ở phân khu phục hồi sinh thái, tại những diện tích tiếp giáp rừng trồng của người dân và dễ tiếp cận; cũng báo cáo đó khuyến nghị khoanh nuôi xúc tiến tái sinh tự nhiên cho chính phân khu này (WWF-Việt Nam, n.d.). Nói cách khác, khu được đề xuất cho ANR lại là nơi chồng lấn sử dụng đất rõ nhất. Ở những chỗ như vậy, phải có bản đồ tenure và resource-use trước rồi mới bàn tới khoanh nuôi.

Hình 4 tóm tắt cách chồng lớp, theo ý tưởng của tài liệu tập huấn.

```mermaid
flowchart TB
    S["Lớp sinh thái: thoái hoá, sử dụng đất, thảm thực vật, mưa và đất"] --> X["Phân tích cơ hội và rủi ro ANR"]
    H["Lớp xã hội: tenure, luật lệ, tham gia, mạng lưới"] --> X
    X --> P1["Khả thi cao: bắt đầu ở đây"]
    X --> P2["Tiềm năng cao, xung đột cao: ưu tiên facilitation"]
    X --> P3["Rủi ro xung đột cao: chưa khoanh nuôi"]
```

*Hình 4. Chồng lớp xã hội lên lớp sinh thái để chia khu vực thành ba nhóm, vẽ lại theo tài liệu tập huấn ANR (Wilson et al., 2026).*

## 5. Bước 3 – Bản đồ có sự tham gia và PPGIS

Bản đồ có sự tham gia (participatory mapping) đưa tri thức không gian của người dân lên bản đồ. Các dạng thường gặp: vẽ phác trên mặt đất hoặc giấy (sketch mapping), vẽ trên ảnh vệ tinh in, mô hình ba chiều có sự tham gia (participatory 3D modelling, P3DM) và PPGIS (public participation GIS) số. Tài liệu tập huấn xếp social and resource mapping vào bộ công cụ PRA (Wilson et al., 2026).

**Bảng 4.** Chọn dạng bản đồ có sự tham gia

| Dạng | Chi phí | Kỹ năng | Độ chính xác không gian | Ghi chú |
| --- | --- | --- | --- | --- |
| Sketch map | thấp | facilitation | thấp | nhanh, hợp cho bước chẩn đoán |
| Vẽ trên ảnh vệ tinh in | thấp – vừa | đọc ảnh, GIS | vừa | số hoá được |
| P3DM | cao | facilitation, thủ công | vừa | hợp cho cảnh quan dốc, tranh luận nhóm |
| PPGIS số | vừa – cao | GIS, thiết bị | cao | khó với người ít dùng điện thoại |

Bảng do bài tổng hợp; mức chi phí là so sánh tương đối.

Bằng chứng về phần thông tin mà bản đồ có sự tham gia thêm vào đến từ nhiều nơi. Ở Indonesia, 21 bản đồ vẽ cùng cộng đồng ở 7 làng, phủ 270.000 ha, bổ sung 39 loại lớp phủ vào 8 loại của đánh giá viễn thám ban đầu, kèm thông tin về nguyên nhân thay đổi, tranh chấp lãnh thổ và tình trạng đất (Beaudoin et al., 2016). Ở Ghana, cộng đồng xác định được vị trí các mối đe doạ trong rừng và ai gây ra chúng, thông tin không có trong kiểm kê của cơ quan nhà nước (Somuah et al., 2021). Ở một cảnh quan phục hồi tại miền Tây Rwanda, khảo sát PPGIS ghi được 3.047 điểm giá trị: người không có đất ưu tiên sản xuất cây trồng, chủ đất khá giả nhấn mạnh nguồn nước, và người dân lo rằng loài ngoại lai trong phục hồi có thể làm giảm khả năng tiếp cận tài nguyên (Ndayizeye et al., 2026). Ở Đông Amazon, Brazil, phỏng vấn bán cấu trúc (n = 79), tri thức sinh thái truyền thống và ô rừng tham chiếu được kết hợp để thiết kế phục hồi rừng ven sông cùng cộng đồng tái định cư (Celentano et al., 2014). Damastuti và de Groot (2019) dùng bản đồ dịch vụ hệ sinh thái có sự tham gia cho phục hồi rừng ngập mặn dựa vào cộng đồng ở Demak, Indonesia. Fagerholm et al. (2013) kết hợp tri thức chuyên gia và tri thức địa phương để mô tả cảnh quan cho quản lý rừng cộng đồng ở Zanzibar. Ở Suriname, Best et al. (2021) dùng P3DM, trò chơi và xây dựng kịch bản cho quản trị cảnh quan bao trùm, và thấy kỹ năng facilitation quyết định nhiều tới kết quả.

Nhưng bản đồ cũng là công cụ quyền lực. Chambers (2006) chỉ ra rằng phương tiện vẽ và cách facilitation ảnh hưởng tới ai tham gia, kết quả ra sao, và đề nghị luôn hỏi: bản đồ của ai, ai được trao quyền và ai mất quyền, ai được và ai mất. Somuah et al. (2021) lưu ý tri thức không gian phải được tạo và dùng theo cách bao trùm.

Báo cáo Saola Quảng Nam là chỗ để đặt câu hỏi thiết kế. Lớp đe doạ ở đó được lập từ thảo luận với Ban quản lý và kết quả điều tra thực địa của chuyên gia; báo cáo đề xuất tổ chức hội thảo với sáu xã vùng đệm để công bố ranh giới sau khi UBND tỉnh phê duyệt (WWF-Việt Nam, n.d.). Nếu bản đồ đe doạ được vẽ cùng người dân trước khi phân khu, như ở Ghana hay Indonesia, nhóm lập kế hoạch có thể biết thêm ai đốt, vì sao và ở đâu.

## 6. Hộp công cụ: năm phương pháp và bộ chỉ số baseline xã hội

Tài liệu tập huấn nêu năm phương pháp, cần kết hợp và điều chỉnh theo bối cảnh (Wilson et al., 2026):

- **PRA** (participatory rural appraisal, đánh giá nông thôn có sự tham gia): bản đồ xã hội và tài nguyên, đi lát cắt (transect walk), lịch mùa vụ, xếp hạng ưu tiên, các phiên riêng theo giới, tuổi và sinh kế. Cho biết ai dùng đất, cây, bãi chăn và ANR sẽ thay đổi access, khối lượng công việc của họ ra sao.
- **FGD** (focus group discussion, thảo luận nhóm tập trung): nhóm riêng cho phụ nữ, nam giới, thanh niên và cộng đồng bản địa; tìm hiểu vai trò giới và thế hệ, quy chuẩn về sử dụng cây.
- **Khảo sát hộ** (household survey): bảng hỏi cấu trúc, dữ liệu tách theo giới và tuổi; cho chỉ số định lượng về tenure, phân công lao động, chia lợi ích, và đưa thẳng vào khung giám sát.
- **KII** (key informant interview, phỏng vấn người am hiểu): lãnh đạo truyền thống, uỷ ban, chính quyền; ghi lại quy ước và cách thực thi, cơ chế giải quyết tranh chấp, social fencing.
- **Social network mapping**: xem mục 3.

Không phương pháp nào đủ một mình. Con số từ khảo sát hộ cần thảo luận nhóm để giải thích. Lời của người am hiểu cần nguồn khác để kiểm tra chéo.

**Bảng 5.** Bộ chỉ số baseline xã hội (rút gọn)

| Thành phần | Chỉ số ví dụ | Phương pháp chính |
| --- | --- | --- |
| Tenure và quyền | % hộ có quyền được công nhận, theo giới | khảo sát hộ |
| Thể chế và luật lệ | uỷ ban chăn thả, lửa, cây có họp và thực thi không; tần suất xung đột | KII, FGD |
| Tham gia | % phụ nữ, thanh niên, người bản địa trong họp và vị trí lãnh đạo | danh sách dự họp, KII |
| Vai trò, tri thức | phân công tuần tra, tỉa cành theo giới và tuổi; tri thức về loài | FGD, xếp hạng loài |
| Lợi ích | sản phẩm ưu tiên theo nhóm; cảm nhận về công bằng | FGD, khảo sát hộ |
| Mạng lưới | mật độ liên kết; có tác nhân kết nối không; mức tin cậy | SNA, FGD |

Diễn giải lại từ bảng chỉ số của Wilson et al. (2026).

Chỉ số baseline xã hội là điểm xuất phát để đo thay đổi khi [giám sát ANR](/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/).

## 7. Bước 4 – FPIC: đồng thuận là một quy trình

Sổ tay của FAO (2016) coi đồng thuận tự do, trước và đầy đủ thông tin (free, prior and informed consent, FPIC) là quyền của người bản địa, được Tuyên bố của Liên Hợp Quốc về quyền của người bản địa (UNDRIP) công nhận, và là thực hành tốt với cộng đồng địa phương. Nghĩa từng chữ:

- **Free**: tự nguyện, không ép buộc, không thao túng.
- **Prior**: trước khi ra quyết định và trước khi hoạt động bắt đầu.
- **Informed**: đủ thông tin, khách quan, bằng ngôn ngữ và hình thức phù hợp.
- **Consent**: quyết định tập thể của người có quyền theo cách ra quyết định của chính cộng đồng, gồm cả quyền từ chối và rút lại đồng thuận.

**Bảng 6.** Sáu bước FPIC theo FAO (2016), diễn giải lại

| Bước | Việc chính | Nối với bước nào trong bài |
| --- | --- | --- |
| 1 | Xác định cộng đồng liên quan và người đại diện | Bước 1 |
| 2 | Ghi nhận thông tin địa lý, dân số bằng bản đồ có sự tham gia | Bước 2–3 |
| 3 | Kế hoạch truyền thông có sự tham gia, thảo luận lặp lại | Hộp công cụ |
| 4 | Đạt đồng thuận, ghi nhu cầu, thống nhất cơ chế phản hồi và khiếu nại | — |
| 5 | Giám sát, đánh giá thoả thuận có sự tham gia | Mục 9 |
| 6 | Ghi lại bài học | Mục 9 |

Ở Việt Nam, Pham et al. (2015) phân tích ba thử nghiệm FPIC trong REDD+ và thấy FPIC dễ được chấp nhận hơn khi dựa trên khung pháp lý quốc gia về quyền công dân, và nên được thiết kế như một quá trình học hỏi theo nhu cầu địa phương. Với các khu như Saola Quảng Nam, nơi vùng đệm có sáu dân tộc thiểu số và người Cơ Tu chiếm ưu thế (WWF-Việt Nam, n.d.), chữ "prior" có nghĩa cụ thể: tham vấn trước khi phân khu, không phải công bố sau khi đã phê duyệt.

<div class="callout callout-warning">
<p class="callout-title">Những cách hiểu sai FPIC thường gặp</p>

- Coi một buổi họp thôn có chữ ký là đã có đồng thuận. Theo FAO (2016), đồng thuận là kết quả của thảo luận lặp lại và phải theo cách ra quyết định của chính cộng đồng.
- Chỉ làm việc với trưởng thôn. Trong ví dụ ở Hình 3, trưởng thôn là kênh kết nối tốt nhưng không đại diện cho phụ nữ hái măng hay thanh niên đi làm xa.
- Chỉ thông tin bằng tiếng phổ thông và văn bản, trong khi chữ "informed" đòi ngôn ngữ và hình thức phù hợp với người nghe.
- Không nói trước điều gì xảy ra nếu cộng đồng từ chối. Quyền nói "không" chỉ có thật khi phương án đó được chấp nhận từ đầu.

</div>

## 8. Bước 5 – Đạo đức khi phỏng vấn cộng đồng

Brittain et al. (2020) nêu ba nhóm thách thức khi nghiên cứu bảo tồn có con người tham gia: thủ tục thẩm định đạo đức (ethical review), xung đột giá trị và quan hệ quyền lực. Khuyến nghị chính là **reflexivity**, tức nhận thức được chính người nghiên cứu tác động thế nào tới nghiên cứu.

Sổ tay FAO (2016) có những thực hành cụ thể: cho cộng đồng biết họ có quyền nói "không" (tr. 24); với vấn đề nhạy cảm, hỏi cộng đồng điều gì được phép ghi lại (tr. 25); cho người trả lời được ẩn danh và chia sẻ lại kết quả (tr. 29). Nên áp dụng nguyên tắc đó cho dữ liệu vị trí nhạy cảm như điểm săn bắt hay khai thác trái phép. Một bản đồ như vậy có thể bị dùng để xử phạt chính người đã chỉ chỗ. Đây là suy luận của bài, không phải ví dụ của FAO.

**Bảng 7.** Checklist đạo đức thực địa

| Thời điểm | Việc cần làm |
| --- | --- |
| Trước | xin phép chính quyền và lãnh đạo cộng đồng; dịch phiếu đồng ý sang ngôn ngữ địa phương; quyết định dữ liệu nào không thu |
| Trong | giải thích quyền từ chối; hỏi điều gì được ghi, chụp, định vị; tách nhóm khi có người quyền lực ngồi cùng |
| Sau | ẩn danh, làm thô toạ độ nhạy cảm; trả kết quả cho cộng đồng; giữ dữ liệu an toàn |

## 9. Từ đánh giá đến kế hoạch ANR và giám sát

Phương pháp đánh giá cơ hội phục hồi (Restoration Opportunities Assessment Methodology, ROAM) của IUCN và WRI là khung linh hoạt, chi phí thấp để xác định cơ hội FLR ở cấp quốc gia hoặc dưới quốc gia (Laestadius et al., 2014). Hướng dẫn Mapping Social Landscapes của WRI bổ sung phần xã hội, nhất là quản trị cảnh quan mà bản ROAM thử nghiệm chưa có, và đã được thử ở Brazil, Ấn Độ, Indonesia, Kenya, Mexico và Rwanda (Buckingham et al., 2018).

Tài liệu tập huấn đưa ra quy trình 8 bước để ANR thuộc về cộng đồng, công bằng và bền vững; ba bước đầu thuộc nhóm đánh giá xã hội (Hình 5).

```mermaid
flowchart TB
    subgraph SA["Đánh giá xã hội"]
        A1["1. Scoping: nhóm sử dụng, nhóm ít được thấy"] --> A2["2. Chẩn đoán có sự tham gia"]
        A2 --> A3["3. Nâng nhận thức, trình diễn"]
    end
    subgraph CE["Gắn kết cộng đồng thực chất"]
        B4["4. Cùng lập kế hoạch, chọn điểm"] --> B5["5. Cùng soạn quy ước lửa, chăn thả, thu hái"]
        B5 --> B6["6. Khuyến khích, lồng ghép sinh kế"]
        B6 --> B7["7. Nâng năng lực"]
        B7 --> B8["8. Củng cố vốn xã hội, giám sát cùng dân"]
    end
    A3 --> B4
```

*Hình 5. Quy trình 8 bước gắn kết cộng đồng trong ANR, vẽ lại theo Wilson et al. (2026).*

Kết quả stakeholder analysis là đầu vào cho cơ chế điều phối theo tiếp cận cảnh quan (Sayer et al., 2013; Mansourian, 2017). Với ví dụ giả định ở mục 3, kết quả đánh giá chuyển thành quyết định khá thẳng: mời trưởng thôn làm đầu mối hội thảo với nhóm chăn thả vì đó là cầu nối duy nhất; tổ chức phiên riêng cho phụ nữ hái măng qua Hội Phụ nữ xã; tìm cách liên lạc với thanh niên đi làm xa trước khi chốt quy ước, vì họ có quyền đối với đất gia đình nhưng không có mặt trong mạng lưới; đặt thoả thuận chăn thả và khu lấy củi thay thế lên đầu danh sách việc của bước 5. Ở bước 8, giám sát có sự tham gia đáng cân nhắc: Evans et al. (2018) tổng hợp rằng người dân thu thập được dữ liệu chính xác về thay đổi rừng, nguyên nhân và mối đe doạ, với chi phí khoảng một phần ba so với chuyên gia. Tổng quan của Brown và Gabrys (2026) về tái sinh cảnh quan do cộng đồng dẫn dắt sắp các yếu tố gắn kết theo bốn chủ đề: tổ chức cộng đồng, sở hữu đất, gắn kết và giá trị đất.

## 10. Giới hạn và khoảng trống bằng chứng

Bằng chứng về bản đồ có sự tham gia chủ yếu là nghiên cứu trường hợp (Indonesia, Ghana, Rwanda, Brazil, Suriname, Zanzibar), khó khái quát. Trong các tài liệu bài này tham khảo, chưa thấy nghiên cứu bình duyệt nào đo trực tiếp tác động của đánh giá xã hội hay bản đồ có sự tham gia lên tỷ lệ thành công của ANR.

Ngay cả với sự tham gia nói chung, Reed (2008) nhận xét rằng ít tuyên bố về lợi ích của nó đã được kiểm chứng, dù có bằng chứng rằng tham gia giúp quyết định tốt hơn nhờ thông tin đầy đủ hơn. Tham gia hình thức (tokenism) và việc nhóm có thế lực chiếm phần lợi (elite capture) là rủi ro thường trực (Chambers, 2006; Reed, 2008). Facilitation tốn thời gian và cần kỹ năng (Best et al., 2021). Dữ liệu nhạy cảm có thể gây hại cho người tham gia nếu thiếu chuẩn mực đạo đức (Brittain et al., 2020).

Các ví dụ Niger và Philippines lấy từ tài liệu tập huấn, không phải nghiên cứu bình duyệt. Con số hơn 5 triệu ha khớp với Sendzimir et al. (2011); luật năm 2020 về quyền với cây ở Niger mới thấy trong tài liệu tập huấn, chưa đối chiếu được với văn bản luật. Ví dụ ma trận và mạng lưới ở mục 3 dùng dữ liệu mô phỏng để minh hoạ cách đọc kết quả; điểm 1–5 ngoài thực địa là ước lượng chủ quan của nhóm đánh giá, nên cần ghi ai chấm và chấm dựa trên thông tin nào.

## 11. Kết luận: năm câu hỏi trước khi khoanh nuôi

Khảo sát cây xong, bạn mới có một nửa baseline. Trước khi khoanh nuôi, hãy chắc là trả lời được năm câu sau:

1. Ai có quyền đối với đất và cây, theo luật hay luật tục?
2. Ai dùng gì, ở đâu, nhờ đâu mà dùng được?
3. Ai gây ra và ai kiểm soát được lửa, chăn thả, chặt củi?
4. Cộng đồng đã đồng ý chưa, và có thể từ chối không?
5. Ai sẽ giám sát, bằng chỉ số nào?

Các ví dụ triển khai có trong [bài case study ANR không trồng bổ sung](/blog/case-studies-of-anr-part-1-without-enrichment-planting/); cách trình bày kết quả cho cộng đồng và nhà tài trợ có trong [bài về truyền thông lợi ích ANR](/blog/communicating-the-benefits-of-anr/).

## Tài liệu tham khảo

Beaudoin, G., Rafanoharana, S., Boissière, M., Wijaya, A., & Wardhana, W. (2016). Completing the picture: Importance of considering participatory mapping for REDD+ measurement, reporting and verification (MRV). *PLOS ONE, 11*(12), e0166592. https://doi.org/10.1371/journal.pone.0166592

Best, L., Fung-Loy, K., Ilahibaks, N., Ramirez-Gomez, S. O. I., & Speelman, E. N. (2021). Toward inclusive landscape governance in contested landscapes: Exploring the contribution of participatory tools in the Upper Suriname River Basin. *Environmental Management, 68*(5), 683–700. https://doi.org/10.1007/s00267-021-01504-8

Brittain, S., Ibbett, H., de Lange, E., Dorward, L., Hoyte, S., Marino, A., Milner-Gulland, E. J., Newth, J., Rakotonarivo, S., Veríssimo, D., & Lewis, J. (2020). Ethical considerations when conservation research involves people. *Conservation Biology, 34*(4), 925–933. https://doi.org/10.1111/cobi.13464

Brown, D., & Gabrys, J. (2026). Community-led landscape regeneration: A review of and framework for engagement in restoration initiatives. *Ambio, 55*(2), 227–244. https://doi.org/10.1007/s13280-025-02236-3

Buckingham, K., Ray, S., Morales, A. G., Singh, R., Martin, D., Wicaksono, S., Chrysolite, H., Minnick, A., Johnston, L., & Arakwiye, B. (2018). *Mapping social landscapes: A guide to identifying the networks, priorities, and values of restoration actors*. World Resources Institute. https://www.wri.org/research/mapping-social-landscapes-guide-identifying-networks-priorities-and-values-restoration

Celentano, D., Rousseau, G. X., Engel, V. L., Façanha, C. L., de Oliveira, E. M., & de Moura, E. G. (2014). Perceptions of environmental change and use of traditional knowledge to plan riparian forest restoration with relocated communities in Alcântara, Eastern Amazon. *Journal of Ethnobiology and Ethnomedicine, 10*, 11. https://doi.org/10.1186/1746-4269-10-11

Chambers, R. (2006). Participatory mapping and geographic information systems: Whose map? Who is empowered and who disempowered? Who gains and who loses? *The Electronic Journal of Information Systems in Developing Countries, 25*(1), 1–11. https://doi.org/10.1002/j.1681-4835.2006.tb00163.x

Chazdon, R. L., & Guariguata, M. R. (2016). Natural regeneration as a tool for large-scale forest restoration in the tropics: Prospects and challenges. *Biotropica, 48*(6), 716–730. https://doi.org/10.1111/btp.12381

Chazdon, R. L., Lindenmayer, D., Guariguata, M. R., Crouzeilles, R., Rey Benayas, J. M., & Lazos Chavero, E. (2020). Fostering natural forest regeneration on former agricultural land through economic and policy interventions. *Environmental Research Letters, 15*(4), 043002. https://doi.org/10.1088/1748-9326/ab79e6

Damastuti, E., & de Groot, R. (2019). Participatory ecosystem service mapping to enhance community-based mangrove rehabilitation and management in Demak, Indonesia. *Regional Environmental Change, 19*(1), 65–78. https://doi.org/10.1007/s10113-018-1378-7

Elias, M., Kandel, M., Mansourian, S., Meinzen-Dick, R., Crossland, M., Joshi, D., Kariuki, J., Lee, L. C., McElwee, P., Sen, A., Sigman, E., Singh, R., Adamczyk, E. M., Addoah, T., Agaba, G., Alare, R. S., Anderson, W., Arulingam, I., Bellis, S. K. V., … Winowiecki, L. (2022). Ten people-centered rules for socially sustainable ecosystem restoration. *Restoration Ecology, 30*(4), e13574. https://doi.org/10.1111/rec.13574

Evans, K., Guariguata, M. R., & Brancalion, P. H. S. (2018). Participatory monitoring to connect local and global priorities for forest restoration. *Conservation Biology, 32*(3), 525–534. https://doi.org/10.1111/cobi.13110

Fagerholm, N., Käyhkö, N., & Van Eetvelde, V. (2013). Landscape characterization integrating expert and local spatial knowledge of land and forest resources. *Environmental Management, 52*(3), 660–682. https://doi.org/10.1007/s00267-013-0121-x

FAO. (2016). *Free prior and informed consent: An indigenous peoples' right and a good practice for local communities – Manual for project practitioners*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/I6190E/i6190e.pdf

Grimble, R., & Wellard, K. (1997). Stakeholder methodologies in natural resource management: A review of principles, contexts, experiences and opportunities. *Agricultural Systems, 55*(2), 173–193. https://doi.org/10.1016/S0308-521X(97)00006-1

Laestadius, L., Maginnis, S., Rietbergen-McCracken, J., Saint-Laurent, C., Shaw, D., & Verdone, M. (2014). *A guide to the Restoration Opportunities Assessment Methodology (ROAM): Assessing forest landscape restoration opportunities at the national or sub-national level* (Working paper, road-test edition). IUCN & WRI. https://portals.iucn.org/library/node/44852

Mansourian, S. (2017). Governance and forest landscape restoration: A framework to support decision-making. *Journal for Nature Conservation, 37*, 21–30. https://doi.org/10.1016/j.jnc.2017.02.010

Ndayizeye, G., Kmoch, L., Baumann, M., Nsengimana, V., Fischer, J., & Plieninger, T. (2026). Participatory mapping of local people's values in restoration landscapes in Western Rwanda. *Restoration Ecology, 34*(1), e70217. https://doi.org/10.1111/rec.70217

Pham, T., Castella, J.-C., Lestrelin, G., Mertz, O., Le, D., Moeliono, M., Nguyen, T., Vu, H., & Nguyen, T. (2015). Adapting free, prior, and informed consent (FPIC) to local contexts in REDD+: Lessons from three experiments in Vietnam. *Forests, 6*(7), 2405–2423. https://doi.org/10.3390/f6072405

Prell, C., Hubacek, K., & Reed, M. (2009). Stakeholder analysis and social network analysis in natural resource management. *Society & Natural Resources, 22*(6), 501–518. https://doi.org/10.1080/08941920802199202

Reed, M. S. (2008). Stakeholder participation for environmental management: A literature review. *Biological Conservation, 141*(10), 2417–2431. https://doi.org/10.1016/j.biocon.2008.07.014

Reed, M. S., Graves, A., Dandy, N., Posthumus, H., Hubacek, K., Morris, J., Prell, C., Quinn, C. H., & Stringer, L. C. (2009). Who's in and why? A typology of stakeholder analysis methods for natural resource management. *Journal of Environmental Management, 90*(5), 1933–1949. https://doi.org/10.1016/j.jenvman.2009.01.001

Ribot, J. C., & Peluso, N. L. (2003). A theory of access. *Rural Sociology, 68*(2), 153–181. https://doi.org/10.1111/j.1549-0831.2003.tb00133.x

Robinson, B. E., Holland, M. B., & Naughton-Treves, L. (2014). Does secure land tenure save forests? A meta-analysis of the relationship between land tenure and tropical deforestation. *Global Environmental Change, 29*, 281–293. https://doi.org/10.1016/j.gloenvcha.2013.05.012

Sayer, J., Sunderland, T., Ghazoul, J., Pfund, J.-L., Sheil, D., Meijaard, E., Venter, M., Boedhihartono, A. K., Day, M., Garcia, C., van Oosten, C., & Buck, L. E. (2013). Ten principles for a landscape approach to reconciling agriculture, conservation, and other competing land uses. *Proceedings of the National Academy of Sciences, 110*(21), 8349–8356. https://doi.org/10.1073/pnas.1210595110

Sendzimir, J., Reij, C. P., & Magnuszewski, P. (2011). Rebuilding resilience in the Sahel: Regreening in the Maradi and Zinder regions of Niger. *Ecology and Society, 16*(3), 1. https://doi.org/10.5751/ES-04198-160301

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Sikor, T., & Lund, C. (2009). Access and property: A question of power and authority. *Development and Change, 40*(1), 1–22. https://doi.org/10.1111/j.1467-7660.2009.01503.x

Somuah, D. P., Ros-Tonen, M. A. F., & Baud, I. (2021). Local spatialized knowledge of threats to forest conservation in Ghana's High Forest Zone. *Environmental Management, 68*(5), 738–754. https://doi.org/10.1007/s00267-021-01455-0

Wilson, S., Karambiri, M., Soriaga, R., & Chazdon, R. (2026). *Lesson 6: Conducting assessments of the social landscape* [Slide bài giảng]. ANR Practitioner Training Program 2026, Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-6-English-.pdf (truy cập ngày 26/12/2026; bản 2026, đường dẫn giữ thư mục tải lên năm 2020)

WWF-Việt Nam. (n.d.). *Báo cáo phân vùng điều tra đa dạng sinh học Khu bảo tồn Saola Quảng Nam, tỉnh Quảng Nam* [Báo cáo dự án; số liệu năm 2018; chưa công bố trực tuyến]. Dự án USAID Trường Sơn Xanh (Green Annamites).

Yirdaw, E., & Monge, A. (2018). Reconsidering what enclosure and exclosure mean in restoration ecology. *Restoration Ecology, 26*(1), 45–47. https://doi.org/10.1111/rec.12569
