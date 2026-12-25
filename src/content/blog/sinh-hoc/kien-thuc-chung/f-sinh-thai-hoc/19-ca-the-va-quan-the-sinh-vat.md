---
title: 'Cá thể và quần thể sinh vật: giới hạn sinh thái, ổ sinh thái và hiệu ứng Allee'
type: article
tags:
  - article
  - biology
  - ecology
  - population-ecology
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 19 - Cá thể và quần thể sinh
  vật.md
url: /blog/ca-the-va-quan-the-sinh-vat/
topic: biology
updated: '2026-12-07'
date: '2026-12-07'
status: draft
order: 19
translationUrl: /en/blog/ca-the-va-quan-the-sinh-vat/
translationTitle: 'Individuals and Populations: Tolerance Limits, the Niche and the Allee Effect'
description: >-
  Giới hạn sinh thái, ổ sinh thái, kiểu phân bố s²/x̄, hiệu ứng Allee và tăng
  trưởng J/S: năm khái niệm nền về quần thể, có nguồn gốc và code.
isIndex: false
---
Sinh thái học quần thể đứng trên năm khái niệm nền: giới hạn sinh thái, ổ sinh thái, các đặc trưng của quần thể, kích thước tối thiểu và tăng trưởng theo đường cong J/S. Đặt cạnh nghiên cứu gốc, cả năm đều đúng ở mức định tính nhưng cần thêm điều kiện: ở động vật biến nhiệt trên cạn, độ rộng chịu nhiệt tăng theo vĩ độ chủ yếu vì giới hạn lạnh hạ xuống, còn giới hạn nóng gần như không đổi (Addo-Bediako et al., 2000; Sunday et al., 2011). Không có "kích thước tối thiểu" chung cho mọi loài: tổng hợp 212 loài cho trung vị 4169 cá thể, biến thiên rất lớn (Traill et al., 2007). Bài dành cho học sinh chuyên Sinh, sinh viên năm đầu và giáo viên, kèm ví dụ tính kiểu phân bố từ số mọt trong 18 cốc và code Python.

## 1. Năm khái niệm nền

Môi trường sống thường chia thành bốn loại: đất, nước, trên cạn và sinh vật. Nhân tố sinh thái (ecological factor) gồm nhóm vô sinh (abiotic) như nhiệt độ, ánh sáng, độ ẩm và nhóm hữu sinh (biotic) là các sinh vật khác. Năm khái niệm của bài chia thành hai tầng: cá thể với môi trường, rồi quần thể.

```mermaid
flowchart TB
    A["Cá thể và môi trường"] --> B["Giới hạn sinh thái (mục 2)"]
    A --> C["Ổ sinh thái (mục 3)"]
    B --> D["Quần thể"]
    C --> D
    D --> E["Mật độ, phân bố, tuổi (mục 4)"]
    D --> F["Kích thước tối thiểu (mục 5)"]
    D --> G["Tăng trưởng J/S (mục 6)"]
```

Mỗi mục đi qua định nghĩa, nguồn gốc, bằng chứng, rồi một câu phát biểu đầy đủ hơn. Hai bộ số liệu đi cùng bài là bài thực hành lấy mẫu với 275 con mọt chia vào 26 cốc (→ [bài thực hành đếm mọt](/blog/phuong-phap-lay-mau/)) và thiết kế ô tiêu chuẩn ở rừng ngập mặn Phù Long, Cát Bà (→ [ô tiêu chuẩn ở Phù Long](/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)).

## 2. Giới hạn sinh thái: từ "quy luật" đến đường cong chịu nhiệt

### 2.1. Định nghĩa

Giới hạn sinh thái (ecological tolerance range) là khoảng giá trị của một nhân tố mà trong đó sinh vật tồn tại và phát triển ổn định. Ở giữa là khoảng thuận lợi, hai bên là khoảng chống chịu, nơi hoạt động sống bị ức chế; ra ngoài giới hạn thì sinh vật chết (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Ví dụ hay gặp là cá rô phi ở Việt Nam sống được trong khoảng 5,6–41,5 °C (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 8). Con số này lấy từ tài liệu giáo khoa, chưa có nghiên cứu sinh lý gốc đối chiếu, nên chỉ là ví dụ minh hoạ.

Ý tưởng mỗi loài chỉ sống trong một khoảng chịu đựng thường được gọi là quy luật chống chịu (law of tolerance) và thường được gắn với Shelford (1913). Ngày nay người ta đo nó bằng **đường cong hiệu năng nhiệt** (thermal performance curve): trục hoành là nhiệt độ, trục tung là một chỉ số hoạt động như tốc độ chạy hay tốc độ sinh trưởng. Hai đầu đường cong là **nhiệt độ tới hạn dưới** (CTmin) và **nhiệt độ tới hạn trên** (CTmax). Khoảng giữa là **độ rộng chịu nhiệt** (thermal tolerance breadth).

### 2.2. Sinh vật ôn đới có giới hạn nhiệt rộng hơn không?

Sách phổ thông hay viết: ôn đới chênh lệch nhiệt độ lớn nên sinh vật ở đó có giới hạn nhiệt rộng hơn sinh vật nhiệt đới. Ý này có gốc từ Janzen (1967). Nhiệt đới ít dao động nhiệt theo mùa nên loài ở đó chịu nhiệt hẹp, và một đèo núi nhiệt đới là rào cản lớn hơn đèo cùng độ cao ở ôn đới. Ghalambor et al. (2006) rà lại giả thuyết này.

Dữ liệu trên nhiều loài làm bức tranh cụ thể hơn. Addo-Bediako et al. (2000) tổng hợp nhiệt độ gây chết của côn trùng: giới hạn trên ít thay đổi theo địa lý, giới hạn dưới giảm dần về vĩ độ cao. Sunday et al. (2011) mở rộng ra động vật biến nhiệt (ectotherm) toàn cầu. Độ rộng chịu nhiệt nói chung tăng theo vĩ độ, nhưng lý do khác nhau tuỳ môi trường. Trên cạn, phần tăng chủ yếu đến từ giới hạn dưới hạ thấp, giới hạn trên gần như đứng yên. Ở biển, cả hai giới hạn cùng giảm về phía cực.

![Sơ đồ định tính giới hạn nhiệt của động vật biến nhiệt trên cạn theo vĩ độ, vẽ theo mô tả của Addo-Bediako et al](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-1-adde317e.webp)
*Hình 1. Sơ đồ định tính giới hạn nhiệt của động vật biến nhiệt trên cạn theo vĩ độ, vẽ theo mô tả của Addo-Bediako et al. (2000) và Sunday et al. (2011); không phải dữ liệu.*

Chi tiết "giới hạn trên đứng yên" kéo theo một hệ quả. Loài nhiệt đới sống ở nơi nóng quanh năm, nên chúng đã ở sát giới hạn trên hơn. Deutsch et al. (2008) dùng đường cong fitness theo nhiệt độ và dự báo khí hậu để chỉ ra côn trùng nhiệt đới sống gần nhiệt độ tối ưu, do đó dễ tổn thương khi khí hậu ấm lên.

Phát biểu đầy đủ: **ở động vật biến nhiệt, độ rộng chịu nhiệt thường tăng theo vĩ độ; trên cạn, phần tăng chủ yếu do giới hạn lạnh mở rộng, còn giới hạn nóng gần như không đổi.** Độ rộng lớn hơn không có nghĩa là chịu nóng tốt hơn. Kết quả này cũng không suy thẳng sang động vật hằng nhiệt được.

## 3. Nơi ở và ổ sinh thái: từ "không gian sinh thái" đến siêu khối n chiều

### 3.1. Nơi ở, ổ sinh thái và siêu khối Hutchinson

Nơi ở (habitat) là địa điểm cư trú, như một khu rừng hay một bãi triều. Ổ sinh thái (ecological niche) là tổ hợp các điều kiện và nguồn sống mà trong đó loài tồn tại lâu dài. Hai loài có thể chung nơi ở mà khác ổ: trên một cây to, loài chim này ăn sâu trên lá, loài kia bắt côn trùng dưới vỏ thân (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 32).

Hutchinson (1957) cho khái niệm ổ một hình thức hình học. Mỗi nhân tố là một trục, và giới hạn sinh thái trên mỗi trục là một đoạn. Ghép n trục lại, vùng mà mọi nhân tố cùng nằm trong giới hạn cho phép là một "siêu khối" (hypervolume) n chiều. Định nghĩa "không gian sinh thái" trong sách phổ thông chính là ý tưởng này. Hutchinson tách **ổ cơ bản** (fundamental niche), vùng loài sống được khi không bị loài khác cản trở, khỏi **ổ thực tế** (realized niche), phần loài thật sự chiếm khi có cạnh tranh và thường nhỏ hơn.

![Ổ sinh thái trên hai trục nhiệt độ và độ ẩm (minh hoạ): ổ thực tế nằm trong ổ cơ bản, tránh vùng mà loài cạnh tranh chiếm ưu thế](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-2-973590dd.webp)
*Hình 2. Ổ sinh thái trên hai trục nhiệt độ và độ ẩm (minh hoạ): ổ thực tế nằm trong ổ cơ bản, tránh vùng mà loài cạnh tranh chiếm ưu thế.*

Holt (2009) nối khái niệm này với động thái quần thể. Theo ông, ổ là vùng trong không gian môi trường mà ở đó quần thể tự duy trì, tức tỉ lệ sinh ít nhất bằng tỉ lệ tử mà không cần nhập cư. Ngoài ổ, quần thể vẫn có thể xuất hiện nhờ nhập cư, nhưng tự nó sẽ suy giảm. Nhờ vậy ổ đo được bằng số sinh và số tử.

### 3.2. Bằng chứng: hà *Chthamalus* trên bãi triều Scotland

Connell (1961) làm thí nghiệm ở Millport, đảo Cumbrae, Scotland. Trên bãi triều, hà (barnacle) *Chthamalus stellatus* sống ở dải cao, *Balanus balanoides* ở dải thấp hơn. Ấu trùng *Chthamalus* vẫn bám xuống dải thấp, nghĩa là ổ cơ bản của nó rộng hơn dải nó thường chiếm. Khi Connell gỡ *Balanus* khỏi một số mảng đá, *Chthamalus* sống được ở dải thấp. Ở chỗ còn *Balanus*, loài này mọc nhanh, đè lên, chèn ép hoặc bẩy bật *Chthamalus* non. Ranh giới dưới của *Chthamalus* vì vậy do cạnh tranh đặt ra, không phải do giới hạn sinh lý.

### 3.3. Phân hoá ổ sinh thái: năm loài chim chích

MacArthur (1958) nghiên cứu năm loài chim chích (warbler) cùng sống trong rừng cây lá kim ở đông bắc Bắc Mỹ và cùng ăn côn trùng. Ông chia mỗi cây thành các vùng theo độ cao và khoảng cách từ thân ra đầu cành, rồi ghi lại nơi từng loài kiếm ăn. Mỗi loài tập trung ở một phần khác nhau của tán. Cùng nơi ở nhưng khác vị trí kiếm ăn, đó là **phân hoá ổ sinh thái** (niche partitioning).

Hai ổ giao nhau càng nhiều thì cạnh tranh càng mạnh, nhưng chỉ khi nguồn sống chung bị giới hạn. Quan hệ giữa các loài được bàn trong bài [Quần xã sinh vật](/blog/quan-xa-sinh-vat/).

## 4. Đặc trưng của quần thể: tuổi, mật độ và kiểu phân bố

Quần thể (population) là tập hợp cá thể cùng loài, sống trong một khoảng không gian và thời gian xác định, có khả năng giao phối sinh ra thế hệ mới.

### 4.1. Tỉ lệ giới tính, cấu trúc tuổi và mật độ

Tỉ lệ giới tính (đực/cái) thay đổi theo loài, giai đoạn sống và môi trường. Cấu trúc tuổi chia quần thể thành nhóm trước sinh sản, đang sinh sản và sau sinh sản, xếp thành ba dạng tháp: **phát triển** (đáy rộng), **ổn định** (đáy vừa phải) và **suy thoái** (đáy hẹp). Ở tháp suy thoái, lớp trước sinh sản ít, không bù đủ số tử vong, nên số lượng giảm. Cấu trúc tuổi thay đổi theo chu kì ngày đêm, theo mùa và theo biến động môi trường (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 42).

Mật độ (density) là số cá thể trên một đơn vị diện tích hoặc thể tích, $D = N/S$. Mật độ liên quan trực tiếp đến cạnh tranh, sinh sản và tử vong: mật độ tăng thì mỗi cá thể có ít thức ăn và chỗ ở hơn, bệnh cũng dễ lây hơn. Cách ước lượng mật độ bằng lấy mẫu, cỡ mẫu và khoảng tin cậy có trong bài [đặc trưng thống kê mẫu và ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

### 4.2. Kiểu phân bố: đo bằng tỉ số phương sai/trung bình

Cá thể phân bố theo ba kiểu. **Theo nhóm** (clumped) phổ biến nhất, gặp khi nguồn sống tập trung hoặc cá thể sống thành bầy. **Đồng đều** (uniform) gặp khi cạnh tranh gay gắt hoặc có tính lãnh thổ. **Ngẫu nhiên** (random) gặp khi môi trường đồng nhất và cá thể không hút cũng không đẩy nhau. Kiểu ngẫu nhiên không phải "trung gian" giữa hai kiểu kia mà có định nghĩa định lượng riêng.

Chia vùng sống thành các đơn vị mẫu bằng nhau và đếm cá thể trong từng đơn vị. Nếu cá thể phân bố ngẫu nhiên và độc lập, số đếm theo phân bố Poisson, có phương sai bằng trung bình. Từ đó (Lloyd, 1967; Taylor, 1961): s²/x̄ ≈ 1 là ngẫu nhiên; s²/x̄ > 1 là theo nhóm; s²/x̄ < 1 là đồng đều. Phân bố đồng đều **không** đòi hỏi s² = 0, chỉ cần s² nhỏ hơn x̄. s² = 0 chỉ xảy ra khi mọi đơn vị có đúng cùng số cá thể.

Để biết độ lệch khỏi 1 có ý nghĩa hay chỉ do may rủi:

1. Tính x̄ và phương sai mẫu s² (chia cho n − 1).
2. Tính χ² = (n − 1)·s²/x̄, so với phân bố chi bình phương n − 1 bậc tự do.
3. Lấy p ở đuôi dưới để kiểm tra lệch về đồng đều, đuôi trên để kiểm tra lệch về theo nhóm.
4. Diễn giải kèm cỡ mẫu: với n nhỏ, "không có ý nghĩa" không có nghĩa là "chắc chắn ngẫu nhiên".

Để so sánh quần thể có mật độ khác nhau, có thể dùng thêm chỉ số tụ đám trung bình (mean crowding) của Lloyd (1967) hoặc định luật Taylor: phương sai tăng theo hàm lũy thừa của trung bình (Taylor, 1961).

### 4.3. Case study: mọt trong 26 cốc

Bài thực hành có 275 con mọt trong 26 cốc, trung bình thật μ ≈ 10,57 con mỗi cốc. Lần 1 lấy ngẫu nhiên 10 cốc, đếm được 11, 13, 15, 9, 16, 12, 10, 11, 16, 9 con. Lần 2 lấy 8 cốc, đếm được 12, 7, 10, 11, 9, 13, 11, 13 con. Bảng 4.1 là kết quả theo bốn bước trên (code ở phụ lục).

**Bảng 4.1.** Tỉ số phương sai/trung bình của số mọt mỗi cốc

| Bộ số | n | x̄ | s² | s²/x̄ | χ² (df) | p đuôi dưới |
| --- | --- | --- | --- | --- | --- | --- |
| Lần 1 | 10 | 12,20 | 7,29 | 0,60 | 5,38 (9) | 0,20 |
| Lần 2 | 8 | 10,75 | 4,21 | 0,39 | 2,74 (7) | 0,09 |
| Gộp hai lần | 18 | 11,56 | 6,14 | 0,53 | 9,04 (17) | 0,06 |

Cả ba tỉ số đều nhỏ hơn 1: số mọt mỗi cốc ít biến động hơn mức Poisson. Trên hình 3, các cột quan sát dồn vào khoảng 9–16 con, hẹp hơn đường Poisson cùng trung bình. Dù vậy, không bộ nào đạt p < 0,05. Bộ gộp gần ngưỡng nhất (p ≈ 0,06), và chỉ hợp lệ khi hai lần lấy từ cùng 26 cốc và có thể coi là các quan sát độc lập.

![Số mọt mỗi cốc trong 18 lần đếm (cột xám) so với số cốc kỳ vọng nếu mọt phân bố ngẫu nhiên theo Poisson cùng trung bình 11,56 (đường đỏ)](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-3-e28df46d.webp)
*Hình 3. Số mọt mỗi cốc trong 18 lần đếm (cột xám) so với số cốc kỳ vọng nếu mọt phân bố ngẫu nhiên theo Poisson cùng trung bình 11,56 (đường đỏ).*

Mọt trong cốc là quần thể nhân tạo. Số mọt mỗi cốc do người chia nên có thể khá đều, và "nghiêng về đồng đều" ở đây phản ánh cách chia chứ không phải hành vi lãnh thổ của mọt.

Ví dụ này còn cho thấy điểm yếu của tính tay. Phương sai thường tính bằng công thức rút gọn s² = [Σx² − (Σx)²/n]/(n − 1). Với lần 1, Σx = 122 và Σx² đúng là 1554. Giả sử một phép cộng ở cột x² bị nhầm thành 1891: khi đó s² = 44,73 thay vì 7,29, s²/x̄ = 3,67, χ² = 33,0 (df 9), p đuôi trên ≈ 0,0001. Kết luận lật ngược, từ "nghiêng về đồng đều, không có ý nghĩa" thành "theo nhóm rất rõ". Cách phòng: tính s² bằng hai cách hoặc bằng máy, và nhìn biểu đồ trước khi tin một con số.

### 4.4. Ô tiêu chuẩn ngoài thực địa

Ở Phù Long, thiết kế khảo sát dùng ba kích thước ô, mỗi kích thước 5 ô, để ước lượng mật độ và chọn cỡ ô có sai số nhỏ nhất. Muốn tính thêm kiểu phân bố, bạn cần ghi đủ các mục trong bảng 4.2.

**Bảng 4.2.** Giao thức đề xuất khi muốn tính kiểu phân bố từ ô tiêu chuẩn

| Hạng mục | Cần ghi | Dùng để |
| --- | --- | --- |
| Kích thước ô | Cạnh và diện tích (m²) từng cỡ | Quy đổi mật độ |
| Số đếm | Số cá thể từng loài **trong từng ô** | Tính x̄, s², s²/x̄ |
| Số ô | Từ 10 ô mỗi cỡ nếu có thể | Tăng lực kiểm định |
| Vị trí ô | Toạ độ, cách chọn ô | Kiểm tra tính độc lập |
| Môi trường | Độ mặn kèm đơn vị (‰ hoặc PSU), pH, thời điểm triều | Giải thích phân bố |

Kiểu phân bố còn tuỳ kích thước ô, nên hãy tính s²/x̄ riêng cho từng cỡ ô.

## 5. Kích thước quần thể: tối thiểu, tối đa và hiệu ứng Allee

### 5.1. Phương trình cân bằng và kích thước tối thiểu

Kích thước quần thể là tổng số cá thể (hoặc sinh khối) của quần thể, thay đổi theo phương trình:

$$N_t = N_0 + B - D + I - E$$

với B là số sinh, D số chết, I số nhập cư, E số xuất cư. Kích thước tối đa là giới hạn số lượng phù hợp với nguồn sống của môi trường. Kích thước tối thiểu là số cá thể ít nhất để quần thể duy trì và phát triển; dưới mức đó, quần thể dễ suy giảm tới diệt vong. Tê giác Java, tê giác Sumatra, bò xám, hổ và gà lôi trắng là các ví dụ ở Việt Nam mà tài liệu chuyên Sinh nêu (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 38–39). Vậy vì sao chỉ riêng việc ít cá thể đã là nguy hiểm?

### 5.2. Hiệu ứng Allee

Câu trả lời thứ nhất là hiệu ứng Allee (Allee effect). Ở mật độ thấp, tốc độ tăng trưởng quần thể hoặc một thành phần thích nghi của cá thể **tăng** khi mật độ tăng, ngược chiều phụ thuộc mật độ thông thường. Courchamp et al. (1999) gọi đây là phụ thuộc mật độ nghịch (inverse density dependence) và nhấn mạnh rằng nó làm tăng nguy cơ tuyệt chủng của quần thể nhỏ.

Stephens et al. (1999) phân biệt hai mức. **Hiệu ứng Allee thành phần** (component Allee effect) là tương quan dương giữa một thành phần fitness cá thể, như xác suất tìm được bạn tình, với mật độ. **Hiệu ứng Allee nhân khẩu** (demographic Allee effect) là tương quan dương giữa tốc độ tăng trưởng bình quân đầu cá thể của cả quần thể với mật độ. Hiệu ứng thành phần không nhất thiết sinh ra hiệu ứng nhân khẩu, vì các thành phần fitness khác có thể giảm theo mật độ và bù trừ cho nhau.

Cơ chế gồm khó tìm bạn tình, mất lợi ích phòng vệ hay săn mồi theo nhóm, thụ phấn kém ở thực vật mọc thưa (Courchamp et al., 2008). "Hiệu quả nhóm" trong quan hệ hỗ trợ cùng loài là mặt dương của cùng cơ chế: nhóm đủ đông thì cá thể được lợi, nhóm quá nhỏ thì mất lợi ích đó.

![Tốc độ tăng trưởng bình quân đầu cá thể theo N trong ba mô hình mô phỏng (K = 100): logistic giảm đều](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-4-69f0a567.webp)
*Hình 4. Tốc độ tăng trưởng bình quân đầu cá thể theo N trong ba mô hình mô phỏng (K = 100): logistic giảm đều; Allee yếu thấp ở N nhỏ nhưng vẫn dương; Allee mạnh âm dưới một ngưỡng (≈ 16,5 trong mô phỏng này).*

Với Allee mạnh, dưới ngưỡng quần thể tự đi xuống dù nguồn sống còn dư. Ngưỡng này là dạng chính xác nhất của "kích thước tối thiểu" (con số 16,5 chỉ do tham số mô phỏng mà ra).

### 5.3. Rủi ro ngẫu nhiên và quần thể khả thi tối thiểu

Shaffer (1981) liệt kê bốn nguồn bất định đe doạ quần thể nhỏ: **ngẫu nhiên nhân khẩu** (may rủi trong sinh, tử của từng cá thể), **ngẫu nhiên môi trường** (năm tốt năm xấu), **thảm hoạ tự nhiên**, và **ngẫu nhiên di truyền** (mất biến dị do phiêu bạt di truyền và giao phối gần; xem [bằng chứng và cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/), [di truyền học quần thể](/blog/di-truyen-hoc-quan-the/)). Từ đó ông định nghĩa quần thể khả thi tối thiểu (minimum viable population, MVP): quần thể cô lập nhỏ nhất có 99% khả năng tồn tại trong 1000 năm dù chịu cả bốn nguồn bất định. Mức 99% và 1000 năm là lựa chọn tạm thời; MVP luôn đi kèm một xác suất và một khung thời gian.

Có con số chung nào không? Traill et al. (2007) tổng hợp 30 năm ước lượng MVP từ 141 nguồn, 212 loài: trung vị 4169 cá thể (khoảng tin cậy 95%: 3577–5129), nhưng biến thiên rất lớn theo loài và bối cảnh, và không quy tắc rút gọn nào thay được ước lượng riêng. Flather et al. (2011) phản biện đề xuất ngưỡng chung khoảng 5000 cá thể trưởng thành; theo họ, cả dữ liệu lẫn lý thuyết đều không ủng hộ một "con số thần kỳ".

Phát biểu đầy đủ: **kích thước tối thiểu là đặc trưng riêng của từng loài và bối cảnh, ước lượng bằng mô hình sống sót có xác suất và khung thời gian cụ thể; cơ chế gồm hiệu ứng Allee và rủi ro ngẫu nhiên của quần thể nhỏ.**

## 6. Tăng trưởng J/S và điều hoà số lượng

### 6.1. Hai mô hình và giả định

Khi nguồn sống không giới hạn, quần thể tăng theo **mô hình mũ** $dN/dt = rN$, với r là tốc độ tăng trưởng nội tại; đồ thị là đường cong chữ J. Khi nguồn sống có hạn, tốc độ tăng chậm dần khi N tiến tới sức chứa K, theo **mô hình logistic**:

$$\frac{dN}{dt} = rN\,\frac{K - N}{K}$$

và đồ thị là đường cong chữ S. Pearl và Reed (1920) dùng đường cong logistic để mô tả dân số Hoa Kỳ từ năm 1790. Mô hình logistic giả định K không đổi, quần thể phản ứng với mật độ ngay lập tức, mọi cá thể như nhau và không có cấu trúc tuổi (Begon et al., 2005; Krebs, 2009).

### 6.2. Khi đường cong S không xuất hiện

Ở nhiều loài, mật độ hôm nay chỉ ảnh hưởng tới số con sinh ra sau một khoảng trễ τ (hình 5). Với rτ = 1,2, quần thể vượt K rồi dao động tắt dần. Với rτ = 2,0, dao động kéo dài: số lượng lên gần 290 rồi tụt dưới 10.

![Mô phỏng tăng trưởng logistic không trễ và có trễ (r = 1, K = 100, N₀ = 5)](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-5-0e79e5d0.webp)
*Hình 5. Mô phỏng tăng trưởng logistic không trễ và có trễ (r = 1, K = 100, N₀ = 5); không phải dữ liệu của loài nào.*

Hassell et al. (1976) cho thấy, tuỳ cường độ phụ thuộc mật độ, cùng một khung mô hình đơn loài có thể cho cân bằng ổn định, dao động có chu kì hoặc biến động hỗn loạn. Đó là khả năng của mô hình, chưa phải tần suất ngoài tự nhiên.

Chu kì thỏ rừng và mèo rừng Canada (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 57) là tương tác hai loài, thuộc bài quần xã. Một ví dụ biến động không theo chu kì có trong bài [chọn lọc tự nhiên ở chim sẻ Darwin](/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/).

### 6.3. Phụ thuộc mật độ có phổ biến không?

Brook và Bradshaw (2006) kiểm tra chuỗi số lượng của 1198 loài. Với suy luận đa mô hình, mức hỗ trợ trung vị cho mô hình phụ thuộc mật độ là 74,7–92,2%. Với kiểm định giả thuyết cổ điển, phụ thuộc mật độ chỉ được phát hiện ở 32,6–49,8% số chuỗi. Khi trích, bạn nên nêu cả hai con số vì kết quả tuỳ phương pháp.

### 6.4. Vô sinh, hữu sinh và phụ thuộc mật độ là hai cách chia khác nhau

Cách chia nhanh hay gặp ghép nhân tố vô sinh với "không phụ thuộc mật độ", hữu sinh với "phụ thuộc mật độ". Ví dụ điển hình của nhóm đầu là những năm giá rét kéo dài làm chết nhiều chim ăn sâu bọ, gặm nhấm, bò sát, ếch nhái (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., tr. 58), với tỉ lệ chết gần như nhau dù quần thể đông hay thưa. Ví dụ của nhóm sau là cạnh tranh cùng loài, ăn thịt đồng loại, kí sinh, dịch bệnh.

Cách ghép này đúng ở ví dụ điển hình nhưng sai về nguyên tắc. Herrando-Pérez et al. (2012) mô tả phụ thuộc mật độ là cách thay đổi kích thước quần thể ảnh hưởng tới các tỉ lệ nhân khẩu như sinh và tử, phản ánh các tương tác như cạnh tranh, hợp tác, kí sinh, săn bắt; họ đếm được hơn 60 thuật ngữ từng được dùng cho khái niệm này. Phụ thuộc mật độ là thuộc tính của **cách tác động**, không phải của **loại nhân tố**. Thức ăn khi dồi dào ít ảnh hưởng tới tỉ lệ tử; khi có hạn, mỗi cá thể thêm vào làm phần của cá thể khác nhỏ đi, và tác động **tăng theo mật độ**. Ngược lại, nếu chỉ có một số hốc trú rét nhất định thì quần thể càng đông, tỉ lệ chết rét càng cao: nhân tố vô sinh cũng có thể tác động phụ thuộc mật độ.

Phát biểu đầy đủ: **một nhân tố tác động phụ thuộc mật độ khi tỉ lệ sinh hoặc tử mà nó gây ra thay đổi theo kích thước quần thể; nhân tố vô sinh thường, nhưng không luôn luôn, tác động không phụ thuộc mật độ.**

## 7. Bảng tổng kết và kết luận

**Bảng 7.1.** Năm khái niệm nền: cách nói gọn và phát biểu đầy đủ hơn

| Khái niệm | Cách nói gọn | Phát biểu đầy đủ hơn | Nguồn chính |
| --- | --- | --- | --- |
| Giới hạn sinh thái | Ôn đới → giới hạn nhiệt rộng | Ở động vật biến nhiệt, độ rộng tăng theo vĩ độ; trên cạn chủ yếu do giới hạn lạnh | Addo-Bediako et al. (2000); Sunday et al. (2011) |
| Ổ sinh thái | Không gian sinh thái cho loài tồn tại | Siêu khối n chiều; ổ thực tế nằm trong ổ cơ bản | Hutchinson (1957); Connell (1961) |
| Kiểu phân bố | Ngẫu nhiên là trung gian | s²/x̄ ≈ 1, > 1, < 1; kiểm định χ² kèm cỡ mẫu | Lloyd (1967); Taylor (1961) |
| Kích thước tối thiểu | Dưới mức tối thiểu → diệt vong | Hiệu ứng Allee và rủi ro ngẫu nhiên; MVP riêng từng loài | Shaffer (1981); Traill et al. (2007); Flather et al. (2011) |
| Điều hoà số lượng | Vô sinh = không phụ thuộc mật độ | Phụ thuộc mật độ là cách tác động | Herrando-Pérez et al. (2012) |

Cả năm cách nói gọn đều có hạt nhân đúng; phần bị mất khi rút gọn là điều kiện: nhóm sinh vật nào, môi trường nào, giới hạn nào, xác suất và khung thời gian nào. Nếu bạn có số đếm theo ô của một quần thể thật, đoạn code ở phụ lục cho s²/x̄ và p trong vài giây; hãy so kết quả với biểu đồ trước khi viết kết luận sinh học.

Bài này dừng ở quần thể đơn loài. Cạnh tranh khác loài, vật ăn thịt và con mồi, diễn thế thuộc về [Quần xã sinh vật](/blog/quan-xa-sinh-vat/); dòng năng lượng và chu trình vật chất thuộc về [Hệ sinh thái và sinh quyển](/blog/he-sinh-thai-va-sinh-quyen/).

## Phụ lục: code tính lại

Đoạn code dưới đây (Python 3, pandas, scipy) tính bảng 4.1, phép thử độ nhạy với Σx² và ba đường tăng trưởng của hình 4. Thay hai danh sách số đếm bằng số đếm ô tiêu chuẩn là tính được kiểu phân bố cho từng kích thước ô.

```python
import math
import pandas as pd
from scipy import stats

# Số mọt đếm trong từng cốc
lan1 = [11, 13, 15, 9, 16, 12, 10, 11, 16, 9]
lan2 = [12, 7, 10, 11, 9, 13, 11, 13]

def phan_bo(x):
    """Tỉ số phương sai/trung bình và kiểm định chi bình phương."""
    s = pd.Series(x)
    n, m, v = len(s), s.mean(), s.var(ddof=1)   # s² mẫu, chia n - 1
    chi2 = (n - 1) * v / m
    return {"n": n, "x̄": m, "s²": v, "s²/x̄": v / m, "χ²": chi2, "df": n - 1,
            "p dưới": stats.chi2.cdf(chi2, n - 1),   # kiểm tra lệch về đồng đều
            "p trên": stats.chi2.sf(chi2, n - 1)}    # kiểm tra lệch về theo nhóm

bang = pd.DataFrame({"Lần 1": phan_bo(lan1), "Lần 2": phan_bo(lan2),
                     "Gộp": phan_bo(lan1 + lan2)}).T
print(bang.round(3))

# Độ nhạy: s² tính bằng công thức rút gọn khi Σx² bị cộng nhầm thành 1891
n, tong, tong_bp = 10, 122, 1891
s2 = (tong_bp - tong**2 / n) / (n - 1)
print("Σx² = 1891 → s² =", round(s2, 2), "; s²/x̄ =", round(s2 / (tong / n), 2))

# Tốc độ tăng trưởng bình quân đầu cá thể: logistic (c = 0), Allee yếu (0 < c < 1), Allee mạnh (c > 1)
def g(N, r=0.5, K=100, c=0.0, d=15):
    return r * (1 - N / K) * (1 - c * math.exp(-N / d))

for N in (5, 20, 50, 100):
    print(N, round(g(N), 3), round(g(N, c=0.6), 3), round(g(N, c=3), 3))
print("Ngưỡng Allee mạnh:", round(15 * math.log(3), 1))
```

## Tài liệu tham khảo

Addo-Bediako, A., Chown, S. L., & Gaston, K. J. (2000). Thermal tolerance, climatic variability and latitude. *Proceedings of the Royal Society of London. Series B: Biological Sciences, 267*(1445), 739–745. https://doi.org/10.1098/rspb.2000.1065

Begon, M., Townsend, C. R., & Harper, J. L. (2005). *Ecology: From individuals to ecosystems* (4th ed.). Blackwell Publishing.

Brook, B. W., & Bradshaw, C. J. A. (2006). Strength of evidence for density dependence in abundance time series of 1198 species. *Ecology, 87*(6), 1445–1451. https://doi.org/10.1890/0012-9658(2006)87[1445:SOEFDD]2.0.CO;2

Connell, J. H. (1961). The influence of interspecific competition and other factors on the distribution of the barnacle *Chthamalus stellatus*. *Ecology, 42*(4), 710–723. https://doi.org/10.2307/1933500

Courchamp, F., Berec, L., & Gascoigne, J. (2008). *Allee effects in ecology and conservation*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780198570301.001.0001

Courchamp, F., Clutton-Brock, T., & Grenfell, B. (1999). Inverse density dependence and the Allee effect. *Trends in Ecology & Evolution, 14*(10), 405–410. https://doi.org/10.1016/S0169-5347(99)01683-3

Deutsch, C. A., Tewksbury, J. J., Huey, R. B., Sheldon, K. S., Ghalambor, C. K., Haak, D. C., & Martin, P. R. (2008). Impacts of climate warming on terrestrial ectotherms across latitude. *Proceedings of the National Academy of Sciences, 105*(18), 6668–6672. https://doi.org/10.1073/pnas.0709472105

Flather, C. H., Hayward, G. D., Beissinger, S. R., & Stephens, P. A. (2011). Minimum viable populations: Is there a 'magic number' for conservation practitioners? *Trends in Ecology & Evolution, 26*(6), 307–316. https://doi.org/10.1016/j.tree.2011.03.001

Ghalambor, C. K., Huey, R. B., Martin, P. R., Tewksbury, J. J., & Wang, G. (2006). Are mountain passes higher in the tropics? Janzen's hypothesis revisited. *Integrative and Comparative Biology, 46*(1), 5–17. https://doi.org/10.1093/icb/icj003

Hassell, M. P., Lawton, J. H., & May, R. M. (1976). Patterns of dynamical behaviour in single-species populations. *Journal of Animal Ecology, 45*(2), 471–486. https://doi.org/10.2307/3886

Herrando-Pérez, S., Delean, S., Brook, B. W., & Bradshaw, C. J. A. (2012). Density dependence: An ecological Tower of Babel. *Oecologia, 170*(3), 585–603. https://doi.org/10.1007/s00442-012-2347-3

Holt, R. D. (2009). Bringing the Hutchinsonian niche into the 21st century: Ecological and evolutionary perspectives. *Proceedings of the National Academy of Sciences, 106*(Suppl. 2), 19659–19665. https://doi.org/10.1073/pnas.0905137106

Hutchinson, G. E. (1957). Concluding remarks. *Cold Spring Harbor Symposia on Quantitative Biology, 22*, 415–427. https://doi.org/10.1101/SQB.1957.022.01.039

Janzen, D. H. (1967). Why mountain passes are higher in the tropics. *The American Naturalist, 101*(919), 233–249. https://doi.org/10.1086/282487

Krebs, C. J. (2009). *Ecology: The experimental analysis of distribution and abundance* (6th ed.). Pearson Benjamin Cummings.

Lloyd, M. (1967). 'Mean crowding'. *Journal of Animal Ecology, 36*(1), 1–30. https://doi.org/10.2307/3012

MacArthur, R. H. (1958). Population ecology of some warblers of northeastern coniferous forests. *Ecology, 39*(4), 599–619. https://doi.org/10.2307/1931600

Mai Sỹ Tuấn (Chủ biên), & Cù Huy Quảng. (n.d.). *Tài liệu chuyên Sinh học THPT: Sinh thái học* (Tái bản lần thứ năm). Nhà xuất bản Giáo dục Việt Nam.

Pearl, R., & Reed, L. J. (1920). On the rate of growth of the population of the United States since 1790 and its mathematical representation. *Proceedings of the National Academy of Sciences, 6*(6), 275–288. https://doi.org/10.1073/pnas.6.6.275

Shaffer, M. L. (1981). Minimum population sizes for species conservation. *BioScience, 31*(2), 131–134. https://doi.org/10.2307/1308256

Shelford, V. E. (1913). *Animal communities in temperate America*. University of Chicago Press. https://openlibrary.org/works/OL255457W

Stephens, P. A., Sutherland, W. J., & Freckleton, R. P. (1999). What is the Allee effect? *Oikos, 87*(1), 185–190. https://doi.org/10.2307/3547011

Sunday, J. M., Bates, A. E., & Dulvy, N. K. (2011). Global analysis of thermal tolerance and latitude in ectotherms. *Proceedings of the Royal Society B: Biological Sciences, 278*(1713), 1823–1830. https://doi.org/10.1098/rspb.2010.1295

Taylor, L. R. (1961). Aggregation, variance and the mean. *Nature, 189*(4766), 732–735. https://doi.org/10.1038/189732a0

Traill, L. W., Bradshaw, C. J. A., & Brook, B. W. (2007). Minimum viable population size: A meta-analysis of 30 years of published estimates. *Biological Conservation, 139*(1–2), 159–166. https://doi.org/10.1016/j.biocon.2007.06.011
