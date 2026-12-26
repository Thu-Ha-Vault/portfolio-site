---
title: 'Khảo sát nền cho tái sinh tự nhiên có trợ giúp: từ ô dạng bản đến viễn thám'
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - restoration-ecology
  - field-methods
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 3 Conducting baseline site and landscape assessments
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 5 Conducting
  biophysical assessments at site and landscape scale.md
url: /blog/conducting-biophysical-assessments-at-site-and-landscape-scale/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
translationUrl: /en/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/
translationTitle: >-
  Baseline surveys for assisted natural regeneration: from quadrats to remote
  sensing
description: >-
  Thiết kế khảo sát nền cho ANR: chỉ tiêu cần đo, ô dạng bản, cỡ mẫu, metadata
  và viễn thám, kèm ví dụ Việt Nam và code Python kiểm tra dữ liệu.
isIndex: false
---
Khảo sát nền sinh thái – vật lý (baseline biophysical assessment) cho tái sinh tự nhiên có trợ giúp (assisted natural regeneration, ANR) là phép đo có mục tiêu điều kiện ban đầu của khu đất: cây tái sinh, đất, dấu hiệu nhiễu loạn và bối cảnh cảnh quan, ghi trước khi can thiệp. Nó cho biết khu đất có tự tái sinh được không, cần gỡ rào cản nào, và là mốc so sánh khi giám sát về sau. Cẩm nang ANR của FAO (2019, tr. 13) lấy khoảng 800 cây tái sinh/ha làm mức tối thiểu để ANR có hiệu quả; từ 3.000 cây/ha trở lên, tán có thể khép trong hai mùa mưa mà không cần trồng bổ sung. Bài trình bày quy trình 6 bước cho sinh viên lâm học, sinh thái học và cán bộ dự án phục hồi rừng, kèm ví dụ ở Vũ Quang, Yên Mô, Lang Biang và code Python tính mật độ, cỡ mẫu, kiểm tra dữ liệu.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Baseline cho ANR đo các chỉ thị dự báo khả năng tái sinh, không phải kiểm kê đa dạng sinh học chung.
- Phân tầng khu đất trước, rồi đặt ô lồng nhau: ô lớn cho cây gỗ, ô dạng bản nhỏ cho cây tái sinh.
- Số ô phụ thuộc phương sai: cây tái sinh mọc cụm thì cần nhiều ô hơn hẳn.
- Mỗi ô cần toạ độ, ngày, người đo, đơn vị; ô trống ghi NA, không ghi 0.
- Viễn thám cho bối cảnh và nơi ưu tiên; ô mẫu cho mật độ tái sinh và rào cản mà ảnh không thấy.

</div>

## 1. Khảo sát nền cho ANR là gì và đo để làm gì

Trong bộ tiêu chuẩn quốc tế của Hiệp hội Phục hồi Sinh thái (Society for Ecological Restoration, SER), baseline là **điều kiện của khu đất lúc bắt đầu phục hồi**. Bản kiểm kê nền (baseline inventory) mô tả các yếu tố sinh vật và phi sinh vật hiện có cùng các đe doạ từ bên ngoài, và chính các chỉ tiêu này được đo lại sau khi triển khai để biết dự án có đạt mục tiêu không (Gann et al., 2019). Bộ tiêu chuẩn dùng sáu thuộc tính then chốt: không còn đe doạ, điều kiện vật lý, thành phần loài, đa dạng cấu trúc, chức năng hệ sinh thái và trao đổi với cảnh quan bên ngoài.

ANR thu hẹp câu hỏi đó lại. Shono et al. (2007) mô tả ANR là tăng tốc diễn thế tự nhiên bằng cách gỡ bỏ hoặc giảm rào cản như đất thoái hoá, cỏ dại cạnh tranh, cháy, chăn thả và khai thác gỗ. Muốn biết rào cản nào cần gỡ thì phải đo (xem [bài về rào cản tái sinh](/blog/biophysical-barriers-and-enabling-factors-for-assisted-natural-regeneration/)). Tài liệu tập huấn ANR năm 2026 nêu ba yếu tố quyết định thành công: tiềm năng sinh thái, khả năng bảo vệ và điều kiện xã hội thuận lợi (Ford et al., 2026). Bài này lo yếu tố thứ nhất và phần kiểm soát nhiễu loạn của yếu tố thứ hai; điều kiện xã hội có ở [bài về cảnh quan xã hội](/blog/conducting-assessments-of-the-social-landscape/).

Khảo sát nền giúp chọn cách phục hồi cho từng phần khu đất, biết nên bắt đầu ở đâu, đặt khung giám sát từ ngày đầu và tiết kiệm tiền (Ford et al., 2026). Nó còn giữ cho các so sánh về sau công bằng. Reid et al. (2018) chỉ ra các meta-analysis so sánh tái sinh tự nhiên với trồng rừng bị **thiên lệch chọn điểm dương** (positive site selection bias): nghiên cứu tái sinh tự nhiên thường làm ở nơi đã có rừng thứ sinh, còn nghiên cứu trồng rừng làm cả ở nơi chưa có gì. Vì thế baseline phải ghi điều kiện ban đầu ở mọi điểm, kể cả nơi "không có gì mọc".

Hình 1 tóm tắt quy trình 6 bước, dựa trên trang tổng kết của Ford et al. (2026), sắp lại theo thứ tự làm việc.

```mermaid
flowchart TB
    A["1. Bàn giấy: bản đồ, ảnh vệ tinh, lịch sử đất"] --> B["2. Phân tầng khu đất"]
    B --> C["3. Thiết kế ô, tuyến, cỡ mẫu"]
    C --> D["4. Đo chỉ tiêu trong ô"]
    D --> E["5. GPS, metadata, kiểm tra dữ liệu"]
    E --> F["6. Ghép ô mẫu với viễn thám, cảnh quan"]
    F --> G["Chọn cách phục hồi cho từng vùng"]
    E -.->|"pilot cho biết thiếu ô"| C
```

*Hình 1. Quy trình 6 bước của khảo sát nền sinh thái – vật lý cho ANR. Mũi tên đứt: số liệu đợt thử có thể buộc thiết kế lại cỡ mẫu.*

## 2. Bước 1 – Phân tích trên bàn giấy

Việc đầu tiên làm ở văn phòng. Bảng 1 sắp lại danh mục dữ liệu không gian của Ford et al. (2026) theo mục đích sử dụng.

**Bảng 1.** Dữ liệu cần chuẩn bị trước khi ra thực địa

| Dữ liệu | Dùng để |
| --- | --- |
| Ranh giới, đất liền kề, quy hoạch | vẽ khung lấy mẫu |
| Khí hậu, địa chất, đất | dự đoán tốc độ tái sinh |
| Địa hình, hướng phơi, độ cao | tiêu chí phân tầng |
| Lịch sử khu đất | dự đoán nguồn tái sinh tại chỗ |
| Thảm thực vật bản địa | chọn hệ sinh thái tham chiếu |
| Khoảng cách tới rừng khác | ước lượng khả năng hạt tới |
| Lịch sử nhiễu loạn | xác định rào cản cần kiểm tra |

Lịch sử sử dụng đất đáng đầu tư nhất. Jakovac et al. (2021) cho thấy nó giữ vai trò trung tâm trong việc định hướng con đường diễn thế ở rừng nhiệt đới, tuỳ cường độ, quy mô, tần suất và thời gian sử dụng. Ảnh vệ tinh nhiều thời điểm là cách rẻ nhất để dựng lại lịch sử đó; bản đồ biến động rừng toàn cầu của Hansen et al. (2013), từ ảnh Landsat 30 m cho giai đoạn 2000–2012, là điểm xuất phát khi chưa có bản đồ địa phương.

Khảo sát cơ sở đa dạng sinh học ở Khu dự trữ sinh quyển Lang Biang (Lâm Đồng) là một ví dụ Việt Nam: bản đồ thảm thực vật các năm 1990, 2000, 2010 và 2017 lập từ ảnh SPOT và Landsat 30 m, ảnh Pleiades 0,5 m làm khoá giải đoán, phân loại theo hệ thống LCCS của FAO (Viện Sinh thái học miền Nam, 2017). Khảo sát này cũng cho thấy giới hạn của dữ liệu bàn giấy: bản đồ hiện trạng rừng năm 2014 ghi rừng hỗn giao lá rộng – lá kim ở một số vị trí, nhưng ngoài thực địa nhóm chỉ gặp rừng thông. Bản đồ là giả thuyết; mọi lớp bàn giấy cần được kiểm chứng thực địa (ground truthing) trước khi dùng để phân tầng.

## 3. Bước 2 – Phân tầng khu đất

Tiềm năng ANR có thể thay đổi theo không gian trong một khu đất lớn (Ford et al., 2026). Rải ô đều trên khu không đồng nhất sẽ trộn đồi trọc với ven rừng thành một con số trung bình không mô tả nơi nào. Phân tầng (stratification) chia khu đất thành các đơn vị tương đối đồng nhất trước khi đặt ô, thường theo trạng thái thảm thực vật, độ dốc, hướng phơi, khoảng cách tới rừng và lịch sử cháy hay chăn thả. Mỗi tầng cần đủ ô để tính phương sai riêng, nên vài tầng rõ ràng có ích hơn nhiều tầng chỉ có một hai ô.

Ba nghiên cứu Việt Nam phân tầng theo ba cách khác nhau:

- Ở gò đồi huyện Yên Mô (Ninh Bình), mỗi trạng thái thảm thực vật có một tuyến điều tra ngẫu nhiên, trên mỗi tuyến đặt 3 ô ở 3 cấp độ dốc (Vũ Quang Nam & Đào Ngọc Chương, 2017).
- Ở Vườn Quốc gia Vũ Quang (Hà Tĩnh), mỗi trạng thái rừng IIIA1, IIIA2, IIIB (phân theo hệ thống của Loetschau) có 2 ô tiêu chuẩn điển hình tạm thời (Đỗ Hữu Huy et al., 2020).
- Ở Lang Biang, 80 ô chia đều cho 5 kiểu thảm thực vật, 16 ô mỗi kiểu, một nửa ở vùng lõi và một nửa ở vùng đệm (Viện Sinh thái học miền Nam, 2017).

Cách chọn vị trí trong mỗi tầng quyết định kết luận suy rộng được tới đâu. Ô ngẫu nhiên hoặc theo hệ thống (lưới đều) cho phép ước lượng trung bình của cả tầng kèm sai số. Ô "điển hình" do người điều tra chọn mô tả tốt một trạng thái rừng nhưng không cho biết nó biến động ra sao trong khu.

Chọn điểm theo thuận tiện là lỗi rất hay gặp, và nhiều khi khó tránh vì chi phí. Báo cáo Lang Biang ghi rõ đã chọn khu vực thuận lợi để giảm chi phí hậu cần (Viện Sinh thái học miền Nam, 2017); ghi thẳng như vậy giúp người đọc biết dữ liệu đại diện cho phần nào. Với khảo sát nhanh, cẩm nang FAO đề nghị chọn trước phương la bàn và khoảng cách giữa các điểm, rồi giữ đúng quy tắc đó suốt đợt (FAO, 2019), để người đo không vô thức né bụi rậm hay dốc đứng.

## 4. Bước 3 – Thiết kế ô, tuyến và cỡ mẫu

### 4.1. Ô lồng nhau và ô dạng bản

Cây gỗ thưa và lớn, cây tái sinh dày và nhỏ, nên hai nhóm cần ô khác cỡ. Giải pháp chung là **ô lồng nhau** (nested plots): cây gỗ đo trên toàn ô tiêu chuẩn, cây tái sinh đếm trong các **ô dạng bản** (regeneration subplots) nhỏ đặt cố định bên trong.

Ở Vũ Quang, mỗi ô tiêu chuẩn rộng 5.000 m² (50 × 100 m), chia thành 50 phân ô 100 m². Ô dạng bản 2 × 2 m đặt ở 6 phân ô số 1, 5, 10, 41, 45 và 50, tổng 36 ô dạng bản cho 6 ô tiêu chuẩn; cây tái sinh là cây có đường kính ngang ngực dưới 6 cm (Đỗ Hữu Huy et al., 2020). Hình 2 vẽ lại bố cục này.

![Ô tiêu chuẩn lồng nhau theo mô tả của Đỗ Hữu Huy et al](/vault-assets/bv-lesson-5-conducting-biophysical-assessme-1-4bbcf6c9.webp)

*Hình 2. Ô tiêu chuẩn lồng nhau theo mô tả của Đỗ Hữu Huy et al. (2020), vẽ lại; giả định phân ô đánh số theo hàng 10 ô.*

Ở Yên Mô, ô tiêu chuẩn rộng 1.000 m² (25 × 40 m), với 5 ô dạng bản 2 × 2 m, một ở tâm và bốn ở bốn góc, tổng 30 ô dạng bản (Vũ Quang Nam & Đào Ngọc Chương, 2017). Ở Lang Biang, ô có dạng dải 5 × 100 m; mỗi tuyến dài 1 km có 4 ô cách nhau 150 m, các tuyến cách nhau ít nhất 500 m, và ô được đánh dấu vĩnh viễn bằng sơn hoặc dây quanh cây lớn (Viện Sinh thái học miền Nam, 2017).

Cho khảo sát nhanh, cẩm nang FAO dùng ô tròn bán kính 5 m (khoảng 78,5 m²) dựng bằng một cọc tre và sợi dây dài 5 m, ít nhất 10 ô dọc tuyến, các ô cách nhau ít nhất 20 bước chân (FAO, 2019).

**Bảng 2.** Ba thiết kế ô cho cây tái sinh đã công bố

| Thiết kế | Ô lớn | Ô cho cây tái sinh | Diện tích đếm tái sinh |
| --- | --- | --- | --- |
| Vũ Quang | 50 × 100 m | 6 ô 2 × 2 m | 24 m² mỗi ô lớn |
| Yên Mô | 25 × 40 m | 5 ô 2 × 2 m | 20 m² mỗi ô lớn |
| FAO, khảo sát nhanh | không có | ô tròn r = 5 m | ≥ 785 m² cho 10 ô |

Hãy để ý cột cuối. Cùng mật độ, chẳng hạn 9.375 cây/ha như khu mô phỏng ở mục 4.3, ước lượng từ 20 m² kém chắc hơn nhiều so với từ 785 m², nên mật độ luôn đi kèm tổng diện tích đã đếm. Kích thước trong bảng là ví dụ, không phải khuyến nghị tối ưu. Ở Việt Nam, dự án cần đối chiếu Thông tư 33/2018/TT-BNNPTNT về điều tra, kiểm kê và theo dõi diễn biến rừng (Bộ Nông nghiệp và Phát triển nông thôn, 2018b).

### 4.2. Tuyến và phương pháp đường cắt

Cây bụi và cỏ khó đếm từng cá thể, nên người ta đo độ che phủ. Canfield (1941) mô tả phương pháp đường cắt (line interception) để đo mật độ và thành phần cây thân thảo, cây bụi, và cho rằng có thể dùng cho cả lớp cây tái sinh trong rừng: căng thước dây, cộng chiều dài các đoạn bị cây che, chia cho tổng chiều dài.

Ở Yên Mô, nhóm nghiên cứu căng thước dây theo hai đường chéo của mỗi ô dạng bản, cộng đoạn bị cây bụi, thảm tươi che, chia cho chiều dài đường chéo rồi lấy trung bình hai đường (Vũ Quang Nam & Đào Ngọc Chương, 2017). Ví dụ, đường chéo ô 2 × 2 m dài khoảng 2,83 m; nếu 1,70 m bị che thì độ che phủ theo đường đó khoảng 60 %. Ở ô lớn, tuyến dùng thước dây 50–100 m (Ford et al., 2026).

### 4.3. Cần bao nhiêu ô

Số ô chủ yếu phụ thuộc vào biến động của chỉ tiêu, không phải diện tích khu đất. Nếu muốn ước lượng số cây trung bình mỗi ô $\bar{x}$ với sai số tương đối $D$ ở độ tin cậy khoảng 95 %, số ô cần là

$$N = \frac{t^2 s^2}{D^2 \bar{x}^2} \approx \frac{4 s^2}{D^2 \bar{x}^2} = \frac{4\,CV^2}{D^2},$$

trong đó $s^2$ là phương sai giữa các ô, $CV = s/\bar{x}$ là hệ số biến động và $t \approx 2$. Nền thống kê của công thức có ở [bài về thống kê mẫu](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/) và [bài về phương pháp lấy mẫu](/blog/phuong-phap-lay-mau/).

$s^2$ chưa biết trước khi đo, nên cần một **đợt thử (pilot)**: đếm khoảng 10–15 ô dạng bản, tính $s^2$ rồi mới chốt số ô. Cây tái sinh thường mọc cụm quanh cây mẹ hoặc trong khoảng trống, làm phương sai tăng mạnh. Ở Vũ Quang, cây tái sinh phân bố cụm ở 4 trong 6 ô tiêu chuẩn theo chỉ số $s^2/\bar{x}$ (Đỗ Hữu Huy et al., 2020). Đoạn code sau so sánh hai khu mô phỏng có cùng tổng số cây (45 cây trên 12 ô 4 m², tức 9.375 cây/ha) nhưng khác cách phân bố.

```python
import math
import pandas as pd

# Dữ liệu MÔ PHỎNG: số cây tái sinh trong 12 ô dạng bản 2 × 2 m (4 m²) của hai khu khảo sát thử (pilot).
# Hai khu có cùng tổng số cây, khác nhau ở cách phân bố.
pilot = pd.DataFrame({
    "khu":    ["A_phan_bo_cum"] * 12 + ["B_phan_bo_deu"] * 12,
    "so_cay": [0, 3, 1, 12, 0, 2, 7, 0, 1, 15, 4, 0,
               3, 4, 5, 2, 4, 3, 6, 4, 3, 5, 2, 4],
})
DIEN_TICH_O = 4  # m² mỗi ô dạng bản

def tom_tat(x: pd.Series) -> pd.Series:
    x_tb, s2 = x.mean(), x.var(ddof=1)
    return pd.Series({
        "cay_ha": 10_000 * x.sum() / (DIEN_TICH_O * len(x)),  # N/ha = 10.000 × n / S
        "x_tb": x_tb,
        "s2": s2,
        "s2_chia_x": s2 / x_tb,                   # > 1: phân bố cụm
        "CV": math.sqrt(s2) / x_tb,
        "N_D30": math.ceil(4 * s2 / (0.3 ** 2 * x_tb ** 2)),  # N = 4 s² / (D² x̄²)
        "N_D20": math.ceil(4 * s2 / (0.2 ** 2 * x_tb ** 2)),
    })

print(pilot.groupby("khu")["so_cay"].apply(tom_tat).unstack().round(2))
# khu            cay_ha  x_tb     s2  s2_chia_x    CV  N_D30  N_D20
# A_phan_bo_cum  9375.0  3.75  25.48       6.79  1.35   81.0  182.0
# B_phan_bo_deu  9375.0  3.75   1.48       0.39  0.32    5.0   11.0
```

Cùng mật độ 9.375 cây/ha, khu phân bố đều chỉ cần khoảng 5 ô dạng bản để đạt sai số 30 %, còn khu phân bố cụm cần khoảng 81 ô (Hình 3). Khi con số vượt ngân sách, bạn có ba lựa chọn: chấp nhận sai số lớn hơn và nói rõ; phân tầng kỹ hơn để giảm phương sai trong từng tầng; hoặc rải nhiều ô nhỏ trên diện rộng thay vì ít ô lớn (lập luận từ thống kê lấy mẫu, không phải kết quả thí nghiệm).

![Số ô dạng bản cần theo hệ số biến động, tính từ công thức (đường cong là hàm số, không phải dữ liệu)](/vault-assets/bv-lesson-5-conducting-biophysical-assessme-2-148dd089.webp)

*Hình 3. Số ô dạng bản cần theo hệ số biến động, tính từ công thức (đường cong là hàm số, không phải dữ liệu); hai điểm là hai khu mô phỏng trong đoạn code.*

## 5. Bước 4 – Đo gì trong ô

Ford et al. (2026) gọi các chỉ tiêu báo trước khả năng tái sinh là **chỉ thị dẫn dắt** (leading indicators): cây con, cây non tái sinh tự phát; tầng đất còn nguyên; ngân hàng hạt trong đất (soil seed bank) còn sống; thảm thực vật hay cây đơn lẻ gần đó làm nơi đậu cho động vật phát tán và nguồn hạt; và khả năng kiểm soát các đe doạ đang diễn ra. Mỗi chỉ tiêu dưới đây gắn với ít nhất một chỉ thị đó (tóm tắt ở Bảng 3).

### 5.1. Cây tái sinh và cây gỗ

Với mỗi cây tái sinh, nghiên cứu ở Vũ Quang ghi tên loài (loài chưa xác định thì ghi mã và lấy tiêu bản), chiều cao, nguồn gốc hạt hay chồi và chất lượng tốt, trung bình hay xấu (Đỗ Hữu Huy et al., 2020). Cẩm nang FAO chia bốn nhóm: cây có chu vi ngang ngực trên 30 cm; cây non cao trên 1,3 m, chu vi dưới 30 cm; cây con cao 20 cm đến 1,3 m; và gốc cây còn sống có chồi xanh (FAO, 2019). Gốc sống dễ bị bỏ sót vì không giống "cây con", nên cần một cột riêng trên phiếu.

Mật độ tính bằng $N/\text{ha} = 10.000 \times n / S$, với $n$ là số cây đếm được và $S$ là tổng diện tích ô dạng bản (m²) (Đỗ Hữu Huy et al., 2020). Ở Yên Mô, 64 cây trong 5 ô 4 m² (20 m²) cho 32.000 cây/ha; cả khu dao động 29.500–41.000 cây/ha (Vũ Quang Nam & Đào Ngọc Chương, 2017). Ở Vũ Quang, mật độ thấp hơn hẳn: 2.500–10.833 cây/ha (Đỗ Hữu Huy et al., 2020).

Con số chỉ có ý nghĩa khi so với ngưỡng. FAO (2019) lấy khoảng 800 cây tái sinh/ha làm mức tối thiểu cho ANR; thấp hơn thì cần trồng bổ sung hoặc trồng rừng, còn từ 3.000 cây/ha thì không cần trồng thêm. Thông tư 29/2018/TT-BNNPTNT áp dụng khoanh nuôi xúc tiến tái sinh tự nhiên khi có trên 500 cây tái sinh mục đích/ha cao trên 0,5 m, và nuôi dưỡng rừng tự nhiên khi có từ 500 cây mục đích/ha cao trên 1 m (Bộ Nông nghiệp và Phát triển nông thôn, 2018a); đây là ngưỡng của bản ban hành năm 2018, cần đối chiếu văn bản hiện hành. Ngưỡng tính theo loài mục đích và chiều cao, nên phiếu phải ghi loài và chiều cao từng cây. Cách đọc kết quả theo ngưỡng có ở [bài về các ca ANR không trồng bổ sung](/blog/case-studies-of-anr-part-1-without-enrichment-planting/).

Với cây gỗ, Yên Mô đo đường kính ngang ngực (D1.3), chiều cao vút ngọn và dưới cành, đường kính tán theo hai hướng Đông – Tây và Nam – Bắc (Vũ Quang Nam & Đào Ngọc Chương, 2017); khi cần sinh khối, có thể dùng mô hình allometric pantropical của Chave et al. (2014).

### 5.2. Cây bụi, cỏ và loài ngoại lai

Ghi loài chính, độ che phủ và chiều cao bình quân của lớp cây bụi, thảm tươi (Vũ Quang Nam & Đào Ngọc Chương, 2017). Độ che phủ và chiều cao cỏ đo trực tiếp rào cản cạnh tranh, là cơ sở để chọn làm cỏ quanh gốc hay ép cỏ (xem [bài về các biện pháp ANR](/blog/modalities-and-practices-of-anr-in-the-context/)). Với loài ngoại lai, ghi mức xâm lấn, mức cản trở tái sinh và loài cần ưu tiên kiểm soát (Ford et al., 2026).

### 5.3. Đất, địa hình và seed bank

Mỗi ô cần độ dốc, hướng phơi, độ cao; mẫu đất lấy bằng khoan (auger), độ ẩm, pH; và dấu hiệu xói mòn, nén đất, tích luỹ thảm mục (Ford et al., 2026). Ở Lang Biang, nhiệt độ, độ ẩm, pH đất và độ dày thảm mục được đo ở mỗi ô ba lần trong năm (Viện Sinh thái học miền Nam, 2017).

Seed bank cho biết khu đất còn nguồn tái sinh ẩn dù trên mặt chưa thấy cây. Cách phổ biến là ủ mẫu đất cho hạt nảy mầm (seedling emergence); ter Heerdt et al. (1996) cải tiến bằng cách sàng loại bớt đất trước khi ủ. Theo tổng quan 97 bài giai đoạn 2010–2020 của Padonou et al. (2022), lõi tròn đường kính 5 cm hoặc ô vuông 10 × 10 đến 25 × 25 cm hay được dùng nhất, độ sâu phổ biến là 5 cm và 10 cm, và mẫu thường được ủ trong nhà kính.

### 5.4. Dấu hiệu nhiễu loạn và động vật

Cần ghi xói mòn, nén đất, chế độ cháy không phù hợp, lấy củi, canh tác, xâm nhập trái phép, thay đổi thuỷ văn và dấu vết động vật (Ford et al., 2026). Cẩm nang FAO đánh dấu "gia súc" khi thấy phân, dấu chân hay vết gặm, và "cháy" khi thấy tro hay vết cháy đen ở gốc cây (FAO, 2019). Chưa có thang điểm bình duyệt chung cho các dấu hiệu này; bài đề xuất ghi có/không, kèm mô tả ngắn và một ảnh có toạ độ.

Về phát tán, bẫy ảnh, quan sát bằng đèn và ống nhòm hay máy ghi siêu âm cho dơi đều dùng được, nhưng hai chỉ thị rẻ hơn nằm ngay trong ô: loài cây quả lớn trong lớp tái sinh cho thấy có động vật phát tán, loài cây ngon miệng bị gặm cho thấy mức gặm (Ford et al., 2026).

**Bảng 3.** Chỉ tiêu và câu hỏi ANR mà chỉ tiêu trả lời

| Chỉ tiêu | Câu hỏi ANR |
| --- | --- |
| Mật độ tái sinh theo loài, chiều cao | đủ cây để chỉ cần bảo vệ? |
| Nguồn gốc hạt/chồi, gốc sống | tái sinh từ hạt tới hay tại chỗ? |
| Che phủ, chiều cao cỏ | cần làm cỏ, ép cỏ? |
| Loài ngoại lai | loài nào kiểm soát trước? |
| Đất, seed bank | còn nguồn tái sinh và nền đất? |
| Dấu hiệu cháy, gia súc | cần đường băng, rào? |
| Động vật phát tán | hạt từ rừng tới được không? |

## 6. Bước 5 – GPS, metadata và kiểm soát chất lượng dữ liệu

Một phép đo chỉ thành baseline khi người khác quay lại được đúng chỗ và hiểu đúng con số. Metadata tối thiểu cho mỗi ô gồm mã ô và tuyến, toạ độ kèm hệ quy chiếu, độ cao, độ dốc, hướng phơi, loại đất, kiểu thảm thực vật, ngày đo và người đo; số đo môi trường cần kèm đơn vị và thiết bị.

Cẩm nang FAO đề nghị chụp bốn ảnh từ cọc tâm theo bốn hướng và bắt đầu giám sát bằng ảnh trước mọi can thiệp (FAO, 2019). Phiếu in sẵn hoặc nhập trên máy tính bảng có ứng dụng GIS giúp mọi người ghi theo cùng một mẫu (Ford et al., 2026).

Kiểm tra trước khi phân tích là bước hay bị bỏ. Ba báo cáo đã công bố có những giá trị cần kiểm tra lại:

- Báo cáo Lang Biang ghi nhiệt độ không khí 57,75–60,60 °C ở 4 ô tuyến CF-C1 lần đo thứ hai, 95,20 °C ở một ô tuyến EF-B2, và nhiệt độ đất 0,00 ở vài ô (Viện Sinh thái học miền Nam, 2017). Các giá trị này không hợp lý với rừng núi cao; theo nhận định của bài, nhiều khả năng do nhập liệu hoặc ô trống bị ghi thành 0.
- Ở Yên Mô, độ dốc trung bình tuyến 1 ghi 30,5° trong khi ba giá trị 6°, 24°, 31° cho trung bình khoảng 20,3°; tuyến 2 ghi 32° trong khi 11°, 19°, 34° cho khoảng 21,3° (tính lại từ Vũ Quang Nam & Đào Ngọc Chương, 2017).
- Ở Vũ Quang, tỷ lệ cây xấu ở ô 5 ghi 48,0 %, nhưng 833 trên 10.417 cây/ha chỉ khoảng 8 %, khiến tổng các tỷ lệ vượt 100 % (tính lại từ Đỗ Hữu Huy et al., 2020).

Các sai lệch này không đổi hướng kết luận chính, nhưng gợi ý ba quy tắc nên chạy ngay sau khi nhập: kiểm tra phạm vi giá trị, kiểm tra tổng và tỷ lệ, tính lại trung bình từ giá trị thành phần. Ô không đo được để trống (NA): số 0 là một phép đo, NA là không có phép đo. Đoạn code dưới đây chạy các quy tắc đó trên một phiếu mô phỏng; giới hạn phạm vi chỉ là ví dụ.

```python
import numpy as np
import pandas as pd

# Phiếu ô mẫu MÔ PHỎNG sau khi nhập liệu; ô trống phải để trống (NA), không gõ 0
o_mau = pd.DataFrame({
    "ma_o":       ["T1-O1", "T1-O2", "T1-O3", "T2-O1"],
    "ngay":       ["2026-03-10", "2026-03-10", "2026-03-11", None],
    "vi_do":      [12.05, 12.06, 12.06, 21.30],
    "kinh_do":    [108.45, 108.46, 108.47, 108.46],
    "do_doc_do":  [6, 24, 31, 95],
    "t_kk_C":     [18.5, 58.2, 19.1, 17.9],
    "t_dat_C":    [16.2, 0.0, np.nan, 15.8],
    "pct_tot":    [40.0, 35.0, 50.0, 30.0],
    "pct_tb":     [45.0, 40.0, 42.0, 36.0],
    "pct_xau":    [15.0, 25.0, 8.0, 48.0],
})

# Quy tắc kiểm tra: (tên cột, giá trị nhỏ nhất, giá trị lớn nhất) theo hiểu biết về khu khảo sát
pham_vi = [("vi_do", 11.8, 12.3), ("kinh_do", 108.3, 108.7),
           ("do_doc_do", 0, 60), ("t_kk_C", 0, 35), ("t_dat_C", 5, 30)]

loi = []
for cot, lo, hi in pham_vi:
    sai = o_mau[(o_mau[cot] < lo) | (o_mau[cot] > hi)]
    loi += [(r.ma_o, f"{cot} = {r[cot]} ngoài [{lo}, {hi}]") for _, r in sai.iterrows()]

for _, r in o_mau[o_mau["ngay"].isna()].iterrows():
    loi.append((r.ma_o, "thiếu ngày đo"))

tong = o_mau[["pct_tot", "pct_tb", "pct_xau"]].sum(axis=1)
for ma, t in zip(o_mau["ma_o"], tong):
    if abs(t - 100) > 1:
        loi.append((ma, f"tổng tỷ lệ chất lượng = {t:.0f} %"))

# Giá trị trung bình báo cáo phải khớp giá trị thành phần
doc_tb_bao_cao = 30.5
doc_tb_tinh = o_mau.loc[o_mau.ma_o.str.startswith("T1"), "do_doc_do"].mean()
if abs(doc_tb_tinh - doc_tb_bao_cao) > 0.5:
    loi.append(("T1", f"độ dốc TB báo cáo {doc_tb_bao_cao} ≠ tính lại {doc_tb_tinh:.1f}"))

print(pd.DataFrame(loi, columns=["ma_o", "van_de"]).to_string(index=False))
#  ma_o                                 van_de
# T2-O1        vi_do = 21.3 ngoài [11.8, 12.3]
# T2-O1           do_doc_do = 95 ngoài [0, 60]
# T1-O2            t_kk_C = 58.2 ngoài [0, 35]
# T1-O2            t_dat_C = 0.0 ngoài [5, 30]
# T2-O1                          thiếu ngày đo
# T2-O1          tổng tỷ lệ chất lượng = 114 %
#    T1 độ dốc TB báo cáo 30.5 ≠ tính lại 20.3
```

Ô T1-O3 để NA nên không bị báo lỗi. Ở đây số 0 giả bị quy tắc phạm vi bắt được, nhưng với chỉ tiêu mà 0 là giá trị hợp lệ (số cây, độ che phủ), số 0 gõ thay cho ô trống sẽ lẫn vào trung bình mà không ai thấy. Bảng lỗi không dùng để sửa số tự động: mỗi dòng cần đối chiếu với phiếu giấy, và việc sửa ghi vào nhật ký thay đổi (xem [bài về dữ liệu bẩn](/blog/process-data-from-dirty-to-clean/)).

Ở quy mô nhiều dự án, bước tiếp theo là chuẩn hoá giao thức: giao thức giám sát của Hiệp ước Phục hồi Rừng Đại Tây Dương (Brazil) được xây dựng cùng hơn 200 bên liên quan để các dự án so sánh được với nhau (Viani et al., 2017). Cơ sở dữ liệu dài hạn, ô đối chứng và hệ sinh thái tham chiếu có ở [bài về baseline và đối chứng](/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/).

## 7. Bước 6 – Từ ô mẫu đến cảnh quan

Tiềm năng tái sinh phụ thuộc vào những gì xung quanh khu đất. Ford et al. (2026) đề nghị phân tích kết nối cảnh quan theo bốn câu hỏi: gần đó có hệ sinh thái tham chiếu cùng kiểu không (nên dùng nhiều điểm tham chiếu, không chỉ một); kích thước và khoảng cách các mảnh rừng có cho hạt di chuyển không; tác nhân phát tán nào đang hoạt động (chim, dơi, gió, nước, trọng lực, lông động vật); và có hành lang, hoặc khôi phục được hành lang không.

Ở Lang Biang, hơn 550 điểm GPS, mỗi điểm đại diện khoảng 2.500–7.000 m², được ghi kiểu rừng, tầng tán, chiều cao, loài chính để lập khoá giải đoán và hiệu chỉnh kết quả phân loại ảnh (Viện Sinh thái học miền Nam, 2017).

Thiết bị bay không người lái (UAV) lấp khoảng trống giữa ô và ảnh vệ tinh. Ở Costa Rica, Zahawi et al. (2015) dùng UAV nhẹ, máy ảnh phổ thông và phần mềm dựng mô hình 3D (phương pháp Ecosynth) trên các ô phục hồi 7–9 năm tuổi. Chiều cao tán đo từ UAV tương quan chặt với đo thực địa (R² ≥ 0,85), sinh khối R² ≥ 0,81, độ mở tán R² = 0,82; độ gồ ghề tán yếu hơn (R² = 0,53). Nhóm tác giả đề xuất dùng UAV cùng ô hiệu chỉnh thực địa.

Ở cấp vùng đã có bản đồ tiềm năng tái sinh tự nhiên. Tại Rừng Đại Tây Dương (Brazil), 2,7 triệu ha rừng đã tái sinh tự nhiên trong giai đoạn 1996–2015, thêm 2,8 triệu ha có thể tái sinh đến năm 2035 và 18,8 triệu ha nữa có thể phục hồi bằng tái sinh có trợ giúp (Crouzeilles et al., 2020). Mô hình pantropical 30 m của Williams et al. (2024) ước tính 215 triệu ha có tiềm năng tái sinh tự nhiên ở vùng nhiệt đới bị mất rừng. Mô hình học từ tái sinh trong quá khứ, nên theo nhận định của bài, khó thấy rào cản tại chỗ như cỏ dày, chăn thả, cháy. Bản đồ chỉ nơi khảo sát trước; ô mẫu cho biết lô nào làm ANR được.

Bước cuối là chọn cách phục hồi. Ford et al. (2026) dùng một cây quyết định do Jen Ford và Terry Harper (TerraForm Design) lập cho Úc; Hình 4 diễn đạt lại.

```mermaid
flowchart TB
    Q1{"Còn thảm thực vật bản địa?"}
    Q1 -->|Không| N["Đất bị biến đổi đáng kể? Không: đưa loài trở lại một phần hoặc toàn phần. Có: cải tạo"]
    Q1 -->|Có| Q2{"Giống kiểu hệ sinh thái ban đầu?"}
    Q2 -->|Có| Q3{"Suy thoái đang chặn tái sinh?"}
    Q2 -->|Không| Q4{"Loài bản địa tự tái sinh được, ví dụ nhờ seed bank?"}
    Q3 -->|Không| R1["Tái sinh không trợ giúp"]
    Q3 -->|Có| R2["ANR"]
    Q4 -->|Có| R2
    Q4 -->|Không| R3["ANR kèm trồng bổ sung"]
```

*Hình 4. Chọn cách phục hồi từ dữ liệu khảo sát nền, diễn đạt lại theo Ford et al. (2026). Đi từ tái sinh không trợ giúp tới cải tạo, khả năng tự phục hồi của khu đất giảm dần.*

Mỗi câu hỏi trong cây ứng với một nhóm chỉ tiêu ở mục 5 (thảm thực vật bản địa, mật độ tái sinh, seed bank, đất, nhiễu loạn); thiếu nhóm nào, câu hỏi đó chỉ còn phỏng đoán. Khung này gần với câu hỏi của Holl và Aide (2011): nên phục hồi chủ động ở đâu và khi nào. Ford et al. (2026) còn nêu ví dụ khu bảo tồn Numinbah (Queensland, Úc) rộng 598 ha, nơi phân tích kỹ cho phép áp dụng tái sinh tự nhiên hoặc ANR trên hơn 92 % diện tích; con số này chưa thấy trong công bố bình duyệt.

## 8. Kết luận và checklist mang ra thực địa

Baseline tốt cho ANR không cần đo thật nhiều chỉ tiêu. Nó đo đúng các chỉ thị báo trước khả năng tái sinh, trên đủ ô để biết sai số, và ghi đủ kỹ để vài năm sau nhóm khác tìm lại ô mà đo.

**Trước khi đi:** bản đồ và ảnh nhiều thời điểm; lớp phân tầng; quy tắc đặt ô có ghi lý do; phiếu in sẵn có cột đơn vị; GPS, thước dây, cọc, bộ thử đất đã kiểm tra.

**Tại mỗi ô:** mã ô, toạ độ, độ cao, độ dốc, hướng phơi, ngày, người đo; ảnh bốn hướng; đánh dấu ô; cây tái sinh theo loài, chiều cao, nguồn gốc; che phủ cỏ, cây bụi; dấu hiệu cháy, gia súc.

**Sau khi về:** nhập liệu trong ngày; kiểm tra phạm vi, tổng, tỷ lệ; NA cho ô không đo; sao lưu bản gốc; tính $s^2$ từ đợt thử để quyết định có cần thêm ô không.

Nếu chỉ kịp làm một việc trước đợt chính, hãy đếm thử 10–15 ô dạng bản và tính $s^2$: con số đó quyết định số ô, số ngày công và sai số phải báo cáo. Bài tiếp theo của series bàn về khảo sát cảnh quan xã hội.

## Câu hỏi thường gặp

**Bao nhiêu cây tái sinh mỗi hecta thì làm ANR được?** Cẩm nang FAO lấy khoảng 800 cây/ha làm mức tối thiểu và 3.000 cây/ha là mức không cần trồng bổ sung (FAO, 2019). Thông tư 29/2018 dùng ngưỡng trên 500 cây tái sinh mục đích/ha cao trên 0,5 m cho khoanh nuôi xúc tiến tái sinh (Bộ Nông nghiệp và Phát triển nông thôn, 2018a).

**UAV hay ảnh vệ tinh có thay được ô mẫu không?** Chưa. UAV đo tốt chiều cao và độ mở tán (Zahawi et al., 2015), nhưng không đếm được cây con dưới cỏ hay thấy dấu vết gia súc; mật độ tái sinh vẫn phải đếm trong ô.

## Tài liệu tham khảo

Bộ Nông nghiệp và Phát triển nông thôn. (2018a). *Thông tư 29/2018/TT-BNNPTNT quy định về các biện pháp lâm sinh* (ngày 16/11/2018). https://english.luatvietnam.vn/circular-no-29-2018-tt-bnnptnt-dated-november-16-2018-of-the-ministry-of-agriculture-and-rural-development-on-silvicultural-measures-169543-doc1.html

Bộ Nông nghiệp và Phát triển nông thôn. (2018b). *Thông tư 33/2018/TT-BNNPTNT quy định về điều tra, kiểm kê và theo dõi diễn biến rừng* (ngày 16/11/2018; sửa đổi, bổ sung bởi Thông tư 16/2023/TT-BNNPTNT). https://thuvienphapluat.vn/van-ban/tai-nguyen-moi-truong/thong-tu-33-2018-tt-bnnptnt-kiem-ke-theo-doi-dien-bien-rung-402802.aspx

Canfield, R. H. (1941). Application of the line interception method in sampling range vegetation. *Journal of Forestry, 39*(4), 388–394. https://doi.org/10.1093/jof/39.4.388

Chave, J., Réjou-Méchain, M., Búrquez, A., Chidumayo, E., Colgan, M. S., Delitti, W. B. C., Duque, A., Eid, T., Fearnside, P. M., Goodman, R. C., Henry, M., Martínez-Yrízar, A., Mugasha, W. A., Muller-Landau, H. C., Mencuccini, M., Nelson, B. W., Ngomanda, A., Nogueira, E. M., Ortiz-Malavassi, E., … Vieilledent, G. (2014). Improved allometric models to estimate the aboveground biomass of tropical trees. *Global Change Biology, 20*(10), 3177–3190. https://doi.org/10.1111/gcb.12629

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

Đỗ Hữu Huy, Cao Thị Thu Hiền, & Nguyễn Thúy Hồng. (2020). Một số đặc điểm tái sinh tự nhiên của 3 trạng thái rừng tại Vườn Quốc gia Vũ Quang, tỉnh Hà Tĩnh. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (4), 28–36. https://journal.vnuf.edu.vn/vi/article/download/649/569/1134

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR) – A practical manual*. FAO. https://openknowledge.fao.org/handle/20.500.14283/ca4191en

Ford, J., Forbes, A., & Chazdon, R. (2026). *Lesson 5: Conducting baseline site and landscape assessments* [Slide bài giảng, ANR Practitioner Training Program 2026]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-5-English.pdf

Gann, G. D., McDonald, T., Walder, B., Aronson, J., Nelson, C. R., Jonson, J., Hallett, J. G., Eisenberg, C., Guariguata, M. R., Liu, J., Hua, F., Echeverría, C., Gonzales, E., Shaw, N., Decleer, K., & Dixon, K. W. (2019). International principles and standards for the practice of ecological restoration. Second edition. *Restoration Ecology, 27*(S1). https://doi.org/10.1111/rec.13035

Hansen, M. C., Potapov, P. V., Moore, R., Hancher, M., Turubanova, S. A., Tyukavina, A., Thau, D., Stehman, S. V., Goetz, S. J., Loveland, T. R., Kommareddy, A., Egorov, A., Chini, L., Justice, C. O., & Townshend, J. R. G. (2013). High-resolution global maps of 21st-century forest cover change. *Science, 342*(6160), 850–853. https://doi.org/10.1126/science.1244693

Holl, K. D., & Aide, T. M. (2011). When and where to actively restore ecosystems? *Forest Ecology and Management, 261*(10), 1558–1563. https://doi.org/10.1016/j.foreco.2010.07.004

Jakovac, C. C., Junqueira, A. B., Crouzeilles, R., Peña-Claros, M., Mesquita, R. C. G., & Bongers, F. (2021). The role of land-use history in driving successional pathways and its implications for the restoration of tropical forests. *Biological Reviews, 96*(4), 1114–1134. https://doi.org/10.1111/brv.12694

Padonou, E. A., Akakpo, B. A., Tchigossou, B., & Djossa, B. (2022). Methods of soil seed bank estimation: A literature review proposing further work in Africa. *iForest – Biogeosciences and Forestry, 15*(2), 121–127. https://doi.org/10.3832/ifor3850-015

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

ter Heerdt, G. N. J., Verweij, G. L., Bekker, R. M., & Bakker, J. P. (1996). An improved method for seed-bank analysis: Seedling emergence after removing the soil by sieving. *Functional Ecology, 10*(1), 144–151. https://doi.org/10.2307/2390273

Viani, R. A. G., Holl, K. D., Padovezi, A., Strassburg, B. B. N., Farah, F. T., Garcia, L. C., Chaves, R. B., Rodrigues, R. R., & Brancalion, P. H. S. (2017). Protocol for monitoring tropical forest restoration: Perspectives from the Atlantic Forest Restoration Pact in Brazil. *Tropical Conservation Science, 10*, 1940082917697265. https://doi.org/10.1177/1940082917697265

Viện Sinh thái học miền Nam. (2017). *Khảo sát cơ sở về đa dạng sinh học cho Dự án Quản lý tài nguyên thiên nhiên bền vững (Hợp phần 3)* [Báo cáo cuối cùng]. JICA, Dự án SNRM. https://www.jica.go.jp/project/vietnamese/vietnam/037/materials/c8h0vm0000bky6nr-att/leaflet_31.pdf

Vũ Quang Nam, & Đào Ngọc Chương. (2017). Một số đặc điểm tái sinh tự nhiên của các trạng thái thảm thực vật ở khu vực gò đồi huyện Yên Mô, tỉnh Ninh Bình. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (3), 36–45. https://journal.vnuf.edu.vn/vi/article/download/1072/975/1948

Williams, B. A., Beyer, H. L., Fagan, M. E., Chazdon, R. L., Schmoeller, M., Sprenkle-Hyppolite, S., Griscom, B. W., Watson, J. E. M., Tedesco, A. M., Gonzalez-Roglich, M., Daldegan, G. A., Bodin, B., Celentano, D., Wilson, S. J., Rhodes, J. R., Alexandre, N. S., Kim, D.-H., Bastos, D., & Crouzeilles, R. (2024). Global potential for natural regeneration in deforested tropical regions. *Nature, 636*(8041), 131–137. https://doi.org/10.1038/s41586-024-08106-4

Zahawi, R. A., Dandois, J. P., Holl, K. D., Nadwodny, D., Reid, J. L., & Ellis, E. C. (2015). Using lightweight unmanned aerial vehicles to monitor tropical forest recovery. *Biological Conservation, 186*, 287–295. https://doi.org/10.1016/j.biocon.2015.03.031
