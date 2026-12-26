---
title: >-
  Bổ thể trong túi ngoại bào ung thư gan: đọc phản biện Dong et al. (2022) theo
  MISEV2023
type: article
tags:
  - article
  - biology
  - extracellular-vesicles
  - proteomics
  - hepatocellular-carcinoma
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 09 - Hệ protein exosome ung
  thư gan (Slide).md
url: >-
  /blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 9
translationUrl: >-
  /en/blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/
translationTitle: 'Complement in Liver Cancer EVs: Reading Dong et al. (2022) Against MISEV2023'
description: >-
  Đọc phản biện nghiên cứu bổ thể trong túi ngoại bào (exosome) huyết tương ung
  thư gan theo MISEV2023: kết tủa PEG, corona, thống kê, 8 câu hỏi.
isIndex: false
---
Dong et al. (2022) báo cáo bốn protein bổ thể C1QB, C1QC, C4BPA và C4BPB tăng trong túi ngoại bào (EV, extracellular vesicle) huyết tương của bệnh nhân ung thư biểu mô tế bào gan (HCC, hepatocellular carcinoma) và đề xuất chúng là dấu ấn phân tử tiềm năng. Vấn đề là bổ thể và fibrinogen nằm trong nhóm "protein corona có nguồn gốc từ máu" của MISEV2023 (Welsh et al., 2024). EV trong nghiên cứu lại được tách bằng kết tủa polyethylene glycol (PEG), cách cho chế phẩm kém tinh sạch nhất trong các phương pháp từng được so sánh (Lobb et al., 2015). Giai đoạn khám phá chỉ có 3 mẫu gộp mỗi nhóm, 27 protein khác biệt được chọn theo p < 0,05 chưa hiệu chỉnh trên 281 protein, và bài báo không báo cáo ROC/AUC. Bài này đọc lại nghiên cứu qua ba câu hỏi, cuối bài có 8 câu hỏi để bạn tự thẩm định một bài biomarker EV huyết tương.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Câu hỏi 1: kết tủa PEG kèm TEM, NTA và ba marker dương tính chưa loại được khả năng bổ thể là protein huyết tương đồng tách hoặc corona.
- Câu hỏi 2: 3 pool so với 3, p chưa hiệu chỉnh, không có AUC: giai đoạn khám phá theo Pepe et al. (2001).
- Câu hỏi 3: F13A1 và COLEC11 "chỉ có ở HCC" có rất ít bằng chứng độc lập và đều có nguồn trong máu.
- Kết luận: bốn protein bổ thể là ứng viên đáng kiểm chứng, chưa phải biomarker.

</div>

## 1. Bối cảnh: vì sao cần đọc lại một bài báo EV huyết tương

Alpha-fetoprotein (AFP) vẫn là marker huyết thanh chính trong giám sát HCC, nhưng hơn 40% ca HCC có AFP bình thường (Singal et al., 2023); Dong et al. (2022) mở đầu bằng chính khoảng trống này. EV là các hạt có màng lipid kép do tế bào giải phóng (Welsh et al., 2024); tổng quan về proteomics EV trong ung thư gan có ở [bài tổng quan mười nghiên cứu](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

Khó khăn nằm ở nền mẫu. Nồng độ protein huyết tương trải rộng hơn 10 bậc độ lớn, từ albumin đến những protein hiếm nhất được đo trên lâm sàng (Anderson & Anderson, 2002). MISEV2023, bộ hướng dẫn tối thiểu cho nghiên cứu EV của Hiệp hội Túi ngoại bào Quốc tế (ISEV), lưu ý rằng máu chứa tế bào, tiểu cầu, lipoprotein và protein tự do như albumin, immunoglobulin, fibrinogen, tất cả đều có thể đồng tách với EV (Welsh et al., 2024). Một protein "tìm thấy trong EV" vì vậy có ít nhất ba cách để có mặt trong ống nghiệm (Hình 1).

```mermaid
flowchart TB
    P["Protein X tìm thấy<br/>trong chế phẩm EV huyết tương"] --> A["Hàng hoá trong lòng túi<br/>(tế bào đóng gói)"]
    P --> B["Corona bám bề mặt<br/>(gắn sau khi EV vào máu)"]
    P --> C["Đồng tách<br/>(lipoprotein, khối protein,<br/>mảnh tiểu cầu)"]
```
*Hình 1. Ba khả năng cho một protein trong chế phẩm EV huyết tương. Vẽ theo Welsh et al. (2024) và Tóth et al. (2021).*

Về tên gọi, MISEV2023 khuyến nghị dùng "EV" thay "exosome" khi chưa chứng minh được túi đi ra từ đường endosome (Welsh et al., 2024). Dong et al. (2022) gọi đối tượng là EV nhỏ (sEV, small EV); bài này dùng "EV", chỉ giữ chữ "exosome" khi nhắc tên đề tài.

## 2. Nghiên cứu nói gì

Dong et al. (2022) thu huyết tương của 28 bệnh nhân HCC có chẩn đoán mô bệnh học và 22 người đối chứng tại Quế Lâm (Trung Quốc). Máu chống đông EDTA được ly tâm 500 × g rồi 2000 × g để bỏ tế bào, sau đó 10.000 × g và 12.000 × g để bỏ mảnh vụn. EV được kết tủa bằng thuốc thử PEG thương mại (RiboBio) trong 30 phút ở 4 °C và thu bằng ly tâm 15.000 × g trong 2 phút.

Kiểm tra EV gồm kính hiển vi điện tử truyền qua (TEM) cho hình cầu và hình cốc; phân tích theo dõi hạt nano (NTA) cho kích thước trung bình 147,5 nm, dải 17,5–300 nm; Western blot dương tính với CD63, CD81, TSG101 và âm tính với Calnexin, so với lysate tế bào HepG2. Từ ba kết quả này, tác giả kết luận bộ kit đã tách EV "hiệu quả và chính xác".

**Bảng 1.** Thiết kế nghiên cứu của Dong et al. (2022)

| Giai đoạn | Cỡ mẫu | Đơn vị phân tích | Phương pháp | Thống kê |
|---|---|---|---|---|
| Khám phá | 21 HCC, 15 đối chứng | 3 pool mỗi nhóm (7 HCC hoặc 5 đối chứng mỗi pool) | nano-LC-MS/MS label-free | fold change ≥ 1,5 hoặc < 0,66 và t-test p < 0,05 |
| Kiểm tra kỹ thuật | chính các pool trên | pool | Western blot 4 protein bổ thể | p < 0,05 (C4BPB p < 0,01) |
| Kiểm chứng | 7 HCC, 7 đối chứng | từng người | Western blot 4 protein bổ thể | p < 0,0001 đến < 0,001 |

Tác giả gộp mẫu để loại bỏ biến thiên giữa cá thể và tiết kiệm chi phí. Họ nhận dạng 335 protein, định lượng được 281; 54 protein khác biệt (DEP, differentially expressed protein) theo ngưỡng fold change, trong đó 27 có p < 0,05 (SDEP): 13 tăng, 14 giảm. Con đường KEGG nổi bật nhất là "tầng bổ thể và đông máu". Mạng STRING có cụm bổ thể (C1QB, C1QC, C4BPA, C4BPB) và cụm đông máu (F13B, FGA, FGB, FGG).

```mermaid
flowchart TB
    A["28 HCC, 22 đối chứng"] --> B["Khám phá: 21 HCC, 15 đối chứng"]
    A --> C["Kiểm chứng: 7 HCC, 7 đối chứng"]
    B --> D["3 pool mỗi nhóm<br/>LC-MS/MS label-free"]
    D --> E["335 protein, 54 DEP, 27 SDEP<br/>KEGG, STRING"]
    E --> F["Western blot 4 protein bổ thể<br/>trên pool và trên 7 vs 7"]
    C --> F
```
*Hình 2. Thiết kế nghiên cứu Dong et al. (2022), vẽ lại theo phần Phương pháp và Kết quả.*

Tác giả kết luận bốn protein bổ thể "có thể là dấu ấn phân tử tiềm năng". Ba mục dưới đây kiểm tra kết luận đó.

## 3. Câu hỏi 1: bổ thể là hàng hoá EV hay protein huyết tương bám theo?

### 3.1. Kết tủa PEG kéo theo những gì

PEG làm giảm độ tan của các hạt và phân tử lớn để chúng kết tủa; cơ chế này không đặc hiệu cho túi có màng. MISEV2023 nhận xét nhiều bộ kit "tinh sạch exosome" dựa trên kết tủa không cho exosome tinh khiết, cũng không cho EV tinh khiết, mà cho hỗn hợp các hạt ngoại bào (Welsh et al., 2024). Trên huyết tương người, Lobb et al. (2015) thấy kết tủa cho chế phẩm kém tinh sạch nhất, còn sắc ký loại trừ kích thước (SEC, size-exclusion chromatography) tương đương gradient tỷ trọng. Brennan et al. (2020) thấy lựa chọn phương pháp ảnh hưởng rõ đến mức lẫn lipoprotein (APOB, APOE) và protein trong EV từ huyết thanh.

Ly tâm 10.000 và 12.000 × g bỏ được mảnh vụn và túi lớn, không bỏ được protein hoà tan hay lipoprotein; những gì kết tủa cùng EV đi thẳng vào máy khối phổ.

<div class="callout callout-warning">
<p class="callout-title">Ba marker dương tính chưa phải bằng chứng tinh sạch</p>

CD63, CD81 và TSG101 cho biết chế phẩm **có** EV, không cho biết chế phẩm **chỉ có** EV.

</div>

### 3.2. Bổ thể và fibrinogen là nền của huyết tương

C1q là phân tử nhận diện mở đầu con đường cổ điển của bổ thể, gồm ba loại chuỗi A, B, C (C1QA, C1QB, C1QC); nó lưu hành cùng hai protease C1r và C1s thành phức hợp C1. C4BP (C4b-binding protein, gồm chuỗi C4BPA và C4BPB) thì kìm hãm: làm đồng yếu tố để factor I cắt C4b và làm phân ly C3 convertase (Merle et al., 2015). Phần lớn protein bổ thể do gan tổng hợp, riêng C1q chủ yếu đến từ tế bào tua, monocyte và macrophage (Merle et al., 2015). UniProt ghi C4BPA trong huyết tương nằm trên chylomicron (UniProt Consortium, n.d.-a), một loại lipoprotein. Cả bốn protein vì vậy có sẵn trong huyết tương người khoẻ, và C4BPA còn đi cùng đúng loại hạt mà kết tủa PEG kéo theo.

Bổ thể và fibrinogen cũng quen mặt trên bản đồ gel hai chiều tham chiếu của huyết tương người. Theo cơ sở dữ liệu SWISS-2DPAGE (Hoogland et al., 2004), C3, C4, yếu tố B và chuỗi β fibrinogen đều có spot trên bản đồ PLASMA_HUMAN (xem thêm [điện di hai chiều huyết tương](/blog/dien-di-hai-chieu-2d-page/)). Khi danh sách "đặc trưng EV" trùng nhiều với bản đồ huyết tương, câu hỏi đầu tiên nên là chất lẫn.

### 3.3. Corona: khi chất lẫn trở thành một phần của EV

Tóth et al. (2021) ủ EV mới tiết từ tế bào THP1 và từ tiểu cầu trong huyết tương đã loại EV, rồi tách lại. EV sau khi ủ có tỷ trọng cao hơn và mang nhiều protein mới; chín protein corona chung gồm ApoA1, ApoB, ApoC3, ApoE, yếu tố bổ thể 3 và 4B, chuỗi α fibrinogen và hai chuỗi nặng immunoglobulin γ. Ngoài lớp corona mỏng, cả khối protein huyết tương kết tụ cũng bám lên bề mặt EV.

MISEV2023 phản ánh điều này trong Bảng 3: nhóm 3a là lipoprotein (apolipoprotein), nhóm 5a là "protein corona có nguồn gốc từ máu", gồm apolipoprotein, bổ thể và fibrinogen (Welsh et al., 2024). Dong et al. (2022) tìm thấy cả hai cụm đặc trưng của nhóm 5a: bổ thể và fibrinogen.

Phía ngược lại cũng có cơ sở. Karasu et al. (2018) tổng quan nhiều liên hệ chức năng giữa EV và hệ bổ thể. MISEV2023 cho rằng một số phân tử đồng tách có thể là corona mang chức năng (Welsh et al., 2024). Tóth et al. (2021) còn thấy EV mang corona kích hoạt được tế bào tua, trong khi khối protein không có EV thì không. Kết luận đúng mực là dữ liệu **chưa phân biệt được** hàng hoá, corona và chất đồng tách, chứ chưa đủ để nói chắc là tạp nhiễm.

### 3.4. Đối chiếu với checklist MISEV2023

**Bảng 2.** Các kiểm tra theo MISEV2023 trong Dong et al. (2022)

| Hạng mục MISEV2023 | Dong et al. (2022) |
|---|---|
| Marker xuyên màng (nhóm 1) | có: CD63, CD81 |
| Marker tế bào chất (nhóm 2) | có: TSG101 |
| Marker âm lưới nội chất (nhóm 4c) | có: Calnexin âm tính |
| Hình thái và kích thước hạt | có: TEM, NTA |
| Marker lipoprotein, albumin (nhóm 3) | không thấy trong bài |
| Đánh giá mức loại tiểu cầu | không thấy trong bài |
| Phương pháp tách trực giao | không |
| So với huyết tương toàn phần hoặc phần không chứa EV | không |

*Nguồn: Welsh et al. (2024); Dong et al. (2022).*

Bốn ô "có" trả lời câu hỏi "có EV không"; bốn ô "không" mới trả lời "còn gì khác ngoài EV". MISEV2023 coi tiểu cầu là yếu tố gây nhiễu lớn của EV máu, nhận xét mức loại tiểu cầu thường không được báo cáo, và khuyến nghị nghiên cứu biomarker kiểm tra cả chất liệu không làm giàu EV (Welsh et al., 2024). Calnexin âm tính chỉ cho biết ít mảnh lưới nội chất, không nói gì về lipoprotein hay protein huyết tương.

Thêm một chi tiết: NTA cho dải 17,5–300 nm, trong khi MISEV2018 đề nghị gọi EV nhỏ kèm khoảng kích thước cụ thể, ví dụ < 100 nm hoặc < 200 nm (Théry et al., 2018). Một phần chế phẩm vượt ngưỡng "nhỏ".

### 3.5. Giải pháp: SEC và kết hợp phương pháp

SEC tách theo kích thước: hạt lớn hơn lỗ gel ra trước, protein hoà tan ra sau. Böing et al. (2014) dùng Sepharose CL-2B với dịch nổi không tiểu cầu từ khối tiểu cầu và thấy phân đoạn 9–12 chứa EV nhưng chỉ dưới 5% HDL và dưới 1% protein. Karimi et al. (2018) chạy SEC với huyết tương người: phần lớn hạt ra ở phân đoạn 8–12, phần lớn protein ở 11–28. SEC đơn thuần vẫn để lọt lipoprotein. Phải thêm một lớp đệm tỷ trọng (density cushion) thì lipoprotein mới giảm mạnh. Các bước chạy cột SEC với huyết tương có ở bài [tách EV huyết tương bằng SEC](/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

Với Dong et al. (2022), phép thử quyết định là tách lại cùng mẫu bằng SEC, hoặc SEC kèm đệm tỷ trọng, rồi đo C1q và C4BP. Bốn protein vẫn tăng ở nhóm HCC khi protein tự do và lipoprotein đã giảm mạnh thì giả thuyết EV mạnh lên rõ; tín hiệu biến mất thì nhiều khả năng nó đến từ huyết tương đồng kết tủa.

## 4. Câu hỏi 2: thiết kế thống kê đủ cho "biomarker" chưa?

### 4.1. Gộp mẫu

Gộp mẫu làm giảm biến thiên sinh học, nhưng đổi đơn vị thống kê: ở giai đoạn khám phá, n là 3 pool mỗi nhóm, không phải 21 và 15 người. Karp và Lilley (2009) không thấy sai lệch hệ thống do gộp mẫu trong thí nghiệm DIGE. Tuy vậy, họ nhấn mạnh phương sai sinh học và kỹ thuật phải được tách riêng khi tính cỡ mẫu, và gộp càng nhiều người vào một pool thì tổng số người cần càng tăng. Pool còn che mất giá trị cực đoan. Chỉ một bệnh nhân có nhiều protein huyết tương lẫn vào cũng có thể kéo cả pool lên. MISEV2023 yêu cầu báo cáo chi tiết pool và nên kiểm tra lại trên từng mẫu (Welsh et al., 2024); Dong et al. (2022) đã làm việc này cho bốn protein bổ thể.

### 4.2. Đa kiểm định

Protein được chọn theo fold change và Student's t-test p < 0,05; hiệu chỉnh Benjamini–Hochberg chỉ được nêu cho phân tích làm giàu GO/KEGG (Dong et al., 2022). Thủ tục này kiểm soát tỷ lệ phát hiện sai (FDR, false discovery rate), tức tỷ lệ dương tính giả trong các kết quả được chấp nhận (Benjamini & Hochberg, 1995).

Nếu cả 281 protein đều không khác biệt và các phép kiểm định độc lập, số protein có p < 0,05 do ngẫu nhiên kỳ vọng là $m \times \alpha = 281 \times 0{,}05 \approx 14$. Đoạn code dưới đây mô phỏng điều đó 2.000 lần.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(2022)
m, n, alpha, lap = 281, 3, 0.05, 2000   # 281 protein, 3 pool mỗi nhóm

def bh(p):
    """Hiệu chỉnh Benjamini–Hochberg."""
    thu_tu = np.argsort(p)
    q = p[thu_tu] * len(p) / np.arange(1, len(p) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    ra = np.empty_like(q)
    ra[thu_tu] = np.minimum(q, 1)
    return ra

so_p, so_bh = [], []
for _ in range(lap):
    # Giả định: không protein nào khác biệt thật, các protein độc lập
    hcc = rng.normal(0, 1, size=(m, n))
    doi_chung = rng.normal(0, 1, size=(m, n))
    p = stats.ttest_ind(hcc, doi_chung, axis=1).pvalue
    so_p.append((p < alpha).sum())
    so_bh.append((bh(p) < alpha).sum())

so_p, so_bh = np.array(so_p), np.array(so_bh)
print("Trung bình số p < 0,05:", so_p.mean().round(2))
print("Khoảng 95%:", np.percentile(so_p, [2.5, 97.5]))
print("Tỉ lệ lần có >= 27:", (so_p >= 27).mean())
print("Tỉ lệ lần có ít nhất 1 protein qua BH:", (so_bh > 0).mean())
```

Kết quả: trung bình 14,03 protein có p < 0,05 mỗi lần, 95% số lần nằm trong khoảng 7–22, chỉ 0,05% số lần đạt 27 trở lên (Hình 3). Sau hiệu chỉnh Benjamini–Hochberg, chỉ 5,3% số lần mô phỏng còn ít nhất một protein "có ý nghĩa", tức hiệu chỉnh đã loại gần hết dương tính giả.

![Số protein có p < 0,05 trong 2.000 thí nghiệm mô phỏng, khi không có protein nào khác biệt thật (dữ liệu mô phỏng, giả định các protein độc lập)](/vault-assets/bv-09-he-protein-exosome-ung-thu-gan-slide-1-08fa0e27.webp)
*Hình 3. Số protein có p < 0,05 trong 2.000 thí nghiệm mô phỏng, khi không có protein nào khác biệt thật (dữ liệu mô phỏng, giả định các protein độc lập).*

Phép mô phỏng cắt theo cả hai chiều. Con số 27 nằm ngoài dải ngẫu nhiên, nên nhiều khả năng dữ liệu có tín hiệu thật. Nhưng có thể tới khoảng một nửa số đó là dương tính giả, và không biết là những protein nào. Con số 14 là cận trên, ứng với trường hợp mọi protein đều không khác biệt; ngưỡng fold change đi kèm cũng kéo nó xuống. Ngược lại, các protein không độc lập. Bổ thể biến đổi cùng nhau, các chuỗi fibrinogen cũng vậy, nên một nguyên nhân chung như lượng protein huyết tương lẫn vào khác nhau giữa hai nhóm có thể đẩy cả cụm qua ngưỡng. Muốn biết 27 protein còn lại bao nhiêu sau hiệu chỉnh, cần p thô của từng protein, đưa vào hàm `bh()` ở trên.

### 4.3. Kiểm chứng

Western blot trên chính các pool khám phá chỉ là kiểm tra kỹ thuật, đổi phương pháp đo trên cùng mẫu. Nhóm 7 so với 7 thì độc lập với nhóm khám phá (28 = 21 + 7; 22 = 15 + 7), và p rất nhỏ: C1QB, C1QC, C4BPA dưới 0,0001, C4BPB dưới 0,001.

Nhưng bài báo chỉ báo cáo p cho mật độ băng. Không có đường ROC, AUC, độ nhạy, độ đặc hiệu hay khoảng tin cậy. Không có so sánh với AFP. Bài cũng không nêu việc định lượng băng có làm mù hay không. p nhỏ chỉ cho biết trung bình hai nhóm khác nhau. AUC thì cho biết xác suất một bệnh nhân bất kỳ có giá trị cao hơn một người đối chứng bất kỳ, và xét nghiệm cho từng người cần chính con số này. Western blot nạp lượng protein bằng nhau theo BCA. Nếu chế phẩm chứa nhiều protein huyết tương thì tổng protein phản ánh chất lẫn nhiều hơn lượng EV. MISEV2023 yêu cầu báo cáo cách chuẩn hoá, theo tổng protein, thể tích mẫu ban đầu hay số hạt (Welsh et al., 2024).

### 4.4. Nhóm đối chứng

Bài báo gọi nhóm này bằng nhiều tên: "control patients without liver cancer" ở phần Phương pháp, "healthy controls" và "normal controls" ở phần Kết quả (Dong et al., 2022). Đặc điểm người tham gia nằm trong bảng bổ sung. Văn bản chính không nói tới viêm gan mạn hay xơ gan, trong khi đây chính là quần thể cần phân biệt, vì giám sát HCC nhắm vào người xơ gan (Singal et al., 2023). Nếu đối chứng là người khoẻ, protein viêm và pha cấp có thể khác nhau do bệnh gan nền chứ không do ung thư. Đây là giả thuyết cần kiểm tra.

Tác giả tự nêu giới hạn: cỡ mẫu nhỏ và mẫu gộp nên không phân tích được liên hệ với đặc điểm khối u như độ biệt hoá hay giai đoạn TNM (Dong et al., 2022).

### 4.5. Vị trí trên lộ trình biomarker

Pepe et al. (2001) chia việc phát triển biomarker phát hiện sớm ung thư thành năm giai đoạn: khám phá tiền lâm sàng; phát triển xét nghiệm lâm sàng cho bệnh đã biểu hiện, nơi đường ROC được ước lượng; hồi cứu dọc trên kho mẫu; sàng lọc tiến cứu; và kiểm soát ung thư. Dong et al. (2022) nằm ở giai đoạn 1: tìm ứng viên, chưa ước lượng ROC. Rifai et al. (2006) mô tả sáu thành phần: khám phá ứng viên, qualification, verification, tối ưu xét nghiệm, validation và thương mại hoá; theo cách đọc của bài này, bốn protein bổ thể mới qua bước đầu và một phần bước thứ hai.

**Bảng 3.** Những gì đã có và chưa có về thống kê

| Hạng mục | Dong et al. (2022) |
|---|---|
| Đơn vị thống kê ở khám phá | pool, n = 3 mỗi nhóm |
| FDR khi chọn protein | không nêu |
| Kiểm chứng trên người khác | 7 vs 7, Western blot |
| ROC/AUC, độ nhạy, độ đặc hiệu | không |
| Đối chứng bệnh gan mạn | không nêu |
| So sánh với AFP | không |

Độ nhạy và ROC được giải thích ở bài toán phân loại, p-value và đa kiểm định ở kiểm định giả thuyết.

## 5. Câu hỏi 3: F13A1 và COLEC11, hai protein "chỉ có ở HCC"

### 5.1. "Chỉ có" nghĩa là gì trong dữ liệu label-free

Dong et al. (2022) nhận dạng 293 protein ở nhóm đối chứng, 296 ở nhóm HCC, 272 chung cho cả hai. Như vậy 24 protein chỉ thấy ở HCC và 21 chỉ thấy ở đối chứng (Hình 4). Ngay trong một nhóm, chỉ 78,2% (đối chứng) và 79,7% (HCC) số protein có mặt ở cả ba pool; khoảng một phần năm thiếu ở ít nhất một pool.

![Số protein chỉ thấy ở nhóm đối chứng, chung hai nhóm và chỉ thấy ở nhóm HCC, tính từ sơ đồ Venn của Dong et al](/vault-assets/bv-09-he-protein-exosome-ung-thu-gan-slide-2-14f445c9.webp)
*Hình 4. Số protein chỉ thấy ở nhóm đối chứng, chung hai nhóm và chỉ thấy ở nhóm HCC, tính từ sơ đồ Venn của Dong et al. (2022). Tổng trên sơ đồ là 317 protein, ít hơn con số 335 protein nhận dạng trong văn bản; bài báo không giải thích chênh lệch này.*

Không phát hiện không đồng nghĩa với không có. Giá trị thiếu trong proteomics label-free có nhiều bản chất khác nhau, và mỗi bản chất cần cách xử lý riêng (Lazar et al., 2016). Một protein có thể vắng vì nồng độ dưới ngưỡng phát hiện, hoặc chỉ vì peptide của nó không được chọn để phân mảnh trong lần chạy đó: ở chế độ thu nhận phụ thuộc dữ liệu (DDA), máy chỉ chọn một phần nhỏ trong số peptide rửa giải để phân mảnh (Michalski et al., 2011). Trong 24 protein, chỉ F13A1 và COLEC11 có ở cả ba pool HCC. "Có ở 3/3 pool HCC, 0/3 pool đối chứng" là bằng chứng yếu khi mỗi nhóm chỉ có ba pool. Theo chiều ngược lại cũng có 21 protein "chỉ có ở đối chứng", dù không rõ bao nhiêu trong số đó có ở cả ba pool, và không ai coi chúng là dấu ấn của người khoẻ.

### 5.2. COLEC11

Collectin-11 (CL-11, CL-K1) là lectin hoà tan có trong huyết thanh, tham gia con đường lectin của bổ thể (Selman & Hansen, 2012). Bayarri-Olmos et al. (2015) đo được CL-K1 trong huyết thanh người khoẻ, với nồng độ liên quan biến thể di truyền của COLEC11. Protein huyết thanh bình thường xuất hiện trong chế phẩm PEG thì cũng cần được xét như chất đồng tách.

Bằng chứng về COLEC11 trong HCC rất mỏng. Tra PubMed với "COLEC11 hepatocellular carcinoma" (ngày 11 và 12/11/2026) chỉ ra một kết quả: Yu et al. (2021) đưa COLEC11 vào chỉ số tiên lượng 9 gene, dựng từ dữ liệu biểu hiện TCGA/GEO, để dự đoán tái phát sớm sau cắt gan R0. Đó là mRNA trong mô, không phải protein trong EV. Wang et al. (2023) cho thấy CL-11 thúc đẩy tăng sinh tế bào ung thư, chủ yếu trên mô hình melanoma.

### 5.3. F13A1

Tra PubMed với "F13A1 hepatocellular carcinoma" (cùng ngày) không ra kết quả nào. Yếu tố đông máu XIII lưu hành dưới dạng tetramer gồm hai tiểu đơn vị xúc tác A (FXIII-A, gen F13A1) và hai tiểu đơn vị mang B (FXIII-B, gen F13B) (Bagoly et al., 2012; UniProt Consortium, n.d.-b). Dong et al. (2022) cũng thấy F13B trong cụm đông máu, nghĩa là cả hai nửa của phức hợp huyết tương đều có trong chế phẩm.

Hai nguồn Dong et al. (2022) dẫn để nói F13A1 liên quan ung thư lại chỉ ra nguồn ngoài khối u. Ercan et al. (2021) thấy F13A1 trong proteome tiểu cầu của bệnh nhân ung thư phổi, với một mảnh phân cắt 55 kDa tăng lên. Peltier et al. (2018) thấy peptide hoạt hoá AP-F13A1 trong huyết thanh **giảm**, không tăng, ở bệnh nhân ung thư đại trực tràng. Lu et al. (2026) thấy đại thực bào F13A1+ chiếm ưu thế trong gan bị viêm gan nhiễm mỡ liên quan rối loạn chuyển hoá (MASH). F13A1 trong chế phẩm EV huyết tương vì vậy có thể đến từ huyết tương, tiểu cầu hoặc đại thực bào, quay lại đúng câu hỏi 1.

## 6. Điều gì sẽ thuyết phục: thiết kế cho nghiên cứu tiếp theo

Phản biện có ích khi chỉ ra thí nghiệm nào sẽ đổi kết luận. Mỗi đề xuất dưới đây lấp một ô "chưa có" ở Bảng 2 hoặc Bảng 3.

1. **Tách trực giao**: SEC hoặc SEC kết hợp gradient tỷ trọng (Böing et al., 2014; Karimi et al., 2018; Welsh et al., 2024).
2. **Báo cáo chất lẫn**: APOA1, APOB, albumin và mức loại tiểu cầu (Welsh et al., 2024).
3. **Đo C1q và C4BP song song trong huyết tương toàn phần và phần không chứa EV**. Nếu tỷ lệ HCC/đối chứng trong huyết tương toàn phần cũng tăng như trong EV, EV không thêm thông tin gì (Welsh et al., 2024).
4. **Phân tích từng người thay vì pool, hiệu chỉnh FDR** khi chọn protein (Benjamini & Hochberg, 1995; Karp & Lilley, 2009).
5. **Đối chứng gồm xơ gan và viêm gan mạn; báo cáo ROC/AUC kèm khoảng tin cậy; so sánh và kết hợp với AFP; có nhóm kiểm chứng ngoài** (Pepe et al., 2001; Rifai et al., 2006; Singal et al., 2023).
6. **Xác định vị trí protein**: trong lòng túi, trên màng hay bám ngoài. MISEV2023 khuyến nghị cân nhắc cách xác định topology ngay khi thiết kế (Welsh et al., 2024); Cvjetkovic et al. (2016) kết hợp xử lý proteinase và đánh dấu biotin, và thấy nhiều protein có nguồn gốc tế bào chất lại nằm trên bề mặt EV. Protein bổ thể bị proteinase cắt hết khi màng còn nguyên thì nhiều khả năng nằm ngoài túi.

## 7. Kết luận

Dong et al. (2022) cho một danh sách ứng viên đáng theo dõi và một giả thuyết có cơ sở về EV và bổ thể trong HCC. Kết luận "bổ thể trong EV là dấu ấn HCC" thì vượt quá dữ liệu: cách tách chưa loại được protein huyết tương đồng tách, thống kê dừng ở giai đoạn khám phá, và hai protein "chỉ có ở HCC" đều có nguồn trong máu. Khi đọc một bài EV từ máu, hãy hỏi "protein này có nhiều trong huyết tương không?" trước khi hỏi "protein này có ý nghĩa sinh học gì?".

<div class="callout callout-example">
<p class="callout-title">8 câu hỏi khi đọc một bài biomarker EV huyết tương</p>

1. EV được tách bằng gì, có phương pháp trực giao không?
2. Có báo cáo marker lipoprotein và albumin không?
3. Tiểu cầu đã được loại đến mức nào?
4. Đơn vị thống kê là pool hay từng người?
5. Có hiệu chỉnh FDR khi chọn protein không?
6. Nhóm đối chứng là ai: người khoẻ hay bệnh nhân bệnh gan mạn?
7. Có ROC/AUC trên nhóm kiểm chứng riêng không?
8. Protein đó trong huyết tương toàn phần thì sao?

</div>

## Tài liệu tham khảo

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bagoly, Z., Koncz, Z., Hársfalvi, J., & Muszbek, L. (2012). Factor XIII, clot structure, thrombosis. *Thrombosis Research, 129*(3), 382–387. https://doi.org/10.1016/j.thromres.2011.11.040

Bayarri-Olmos, R., Hansen, S., Henriksen, M. L., Storm, L., Thiel, S., Garred, P., & Munthe-Fog, L. (2015). Genetic variation of COLEC10 and COLEC11 and association with serum levels of collectin liver 1 (CL-L1) and collectin kidney 1 (CL-K1). *PLOS ONE, 10*(2), e0114883. https://doi.org/10.1371/journal.pone.0114883

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological), 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Böing, A. N., van der Pol, E., Grootemaat, A. E., Coumans, F. A. W., Sturk, A., & Nieuwland, R. (2014). Single-step isolation of extracellular vesicles by size-exclusion chromatography. *Journal of Extracellular Vesicles, 3*, 23430. https://doi.org/10.3402/jev.v3.23430

Brennan, K., Martin, K., FitzGerald, S. P., O'Sullivan, J., Wu, Y., Blanco, A., Richardson, C., & Mc Gee, M. M. (2020). A comparison of methods for the isolation and separation of extracellular vesicles from protein and lipid particles in human serum. *Scientific Reports, 10*(1), 1039. https://doi.org/10.1038/s41598-020-57497-7

Cvjetkovic, A., Jang, S. C., Konečná, B., Höög, J. L., Sihlbom, C., Lässer, C., & Lötvall, J. (2016). Detailed analysis of protein topology of extracellular vesicles: Evidence of unconventional membrane protein orientation. *Scientific Reports, 6*, 36338. https://doi.org/10.1038/srep36338

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Ercan, H., Mauracher, L. M., Grilz, E., Hell, L., Hellinger, R., Schmid, J. A., Moik, F., Ay, C., Pabinger, I., & Zellner, M. (2021). Alterations of the platelet proteome in lung cancer: Accelerated F13A1 and ER processing as new actors in hypercoagulability. *Cancers, 13*(9), 2260. https://doi.org/10.3390/cancers13092260

Hoogland, C., Mostaguir, K., Sanchez, J.-C., Hochstrasser, D. F., & Appel, R. D. (2004). SWISS-2DPAGE, ten years later. *Proteomics, 4*(8), 2352–2356. https://doi.org/10.1002/pmic.200300830

Karasu, E., Eisenhardt, S. U., Harant, J., & Huber-Lang, M. (2018). Extracellular vesicles: Packages sent with complement. *Frontiers in Immunology, 9*, 721. https://doi.org/10.3389/fimmu.2018.00721

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Karp, N. A., & Lilley, K. S. (2009). Investigating sample pooling strategies for DIGE experiments to address biological variability. *Proteomics, 9*(2), 388–397. https://doi.org/10.1002/pmic.200800485

Lazar, C., Gatto, L., Ferro, M., Bruley, C., & Burger, T. (2016). Accounting for the multiple natures of missing values in label-free quantitative proteomics data sets to compare imputation strategies. *Journal of Proteome Research, 15*(4), 1116–1125. https://doi.org/10.1021/acs.jproteome.5b00981

Lobb, R. J., Becker, M., Wen, S. W., Wong, C. S. F., Wiegmans, A. P., Leimgruber, A., & Möller, A. (2015). Optimized exosome isolation protocol for cell culture supernatant and human plasma. *Journal of Extracellular Vesicles, 4*, 27031. https://doi.org/10.3402/jev.v4.27031

Lu, Q., Ong, M., Yi, X., Xing, M., Tian, X., Zhang, K., Lu, L., Wang, H., Lin, X., Fang, J., Mu, A., Cao, J., Jiang, J., Gao, F., Li, H., Wang, B., & Ling, Q. (2026). F13A1-mediated macrophage activation promotes MASH progression via the PKM2/HIF1A pathway. *Advanced Science, 13*(13), e18128. https://doi.org/10.1002/advs.202518128

Merle, N. S., Church, S. E., Fremeaux-Bacchi, V., & Roumenina, L. T. (2015). Complement system part I – Molecular mechanisms of activation and regulation. *Frontiers in Immunology, 6*, 262. https://doi.org/10.3389/fimmu.2015.00262

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Peltier, J., Roperch, J.-P., Audebert, S., Borg, J.-P., & Camoin, L. (2018). Activation peptide of the coagulation factor XIII (AP-F13A1) as a new biomarker for the screening of colorectal cancer. *Clinical Proteomics, 15*, 15. https://doi.org/10.1186/s12014-018-9191-3

Pepe, M. S., Etzioni, R., Feng, Z., Potter, J. D., Thompson, M. L., Thornquist, M., Winget, M., & Yasui, Y. (2001). Phases of biomarker development for early detection of cancer. *Journal of the National Cancer Institute, 93*(14), 1054–1061. https://doi.org/10.1093/jnci/93.14.1054

Rifai, N., Gillette, M. A., & Carr, S. A. (2006). Protein biomarker discovery and validation: The long and uncertain path to clinical utility. *Nature Biotechnology, 24*(8), 971–983. https://doi.org/10.1038/nbt1235

Selman, L., & Hansen, S. (2012). Structure and function of collectin liver 1 (CL-L1) and collectin 11 (CL-11, CL-K1). *Immunobiology, 217*(9), 851–863. https://doi.org/10.1016/j.imbio.2011.12.008

Singal, A. G., Llovet, J. M., Yarchoan, M., Mehta, N., Heimbach, J. K., Dawson, L. A., Jou, J. H., Kulik, L. M., Agopian, V. G., Marrero, J. A., Mendiratta-Lala, M., Brown, D. B., Rilling, W. S., Goyal, L., Wei, A. C., & Taddei, T. H. (2023). AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma. *Hepatology, 78*(6), 1922–1965. https://doi.org/10.1097/HEP.0000000000000466

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Tóth, E. Á., Turiák, L., Visnovitz, T., Cserép, C., Mázló, A., Sódar, B. W., Försönits, A. I., Petővári, G., Sebestyén, A., Komlósi, Z., Drahos, L., Kittel, Á., Nagy, G., Bácsi, A., Dénes, Á., Gho, Y. S., Szabó-Taylor, K. É., & Buzás, E. I. (2021). Formation of a protein corona on the surface of extracellular vesicles in blood plasma. *Journal of Extracellular Vesicles, 10*(11), e12140. https://doi.org/10.1002/jev2.12140

UniProt Consortium. (n.d.-a). *P04003 · C4BPA_HUMAN: C4b-binding protein alpha chain*. UniProtKB. Truy cập ngày 26/12/2026, từ https://www.uniprot.org/uniprotkb/P04003/entry

UniProt Consortium. (n.d.-b). *P00488 · F13A_HUMAN: Coagulation factor XIII A chain*. UniProtKB. Truy cập ngày 26/12/2026, từ https://www.uniprot.org/uniprotkb/P00488/entry

Wang, J.-X., Cao, B., Ma, N., Wu, K.-Y., Chen, W.-B., Wu, W., Dong, X., Liu, C.-F., Gao, Y.-F., Diao, T.-Y., Min, X.-Y., Yong, Q., Li, Z.-F., Zhou, W., & Li, K. (2023). Collectin-11 promotes cancer cell proliferation and tumor growth. *JCI Insight, 8*(5), e159452. https://doi.org/10.1172/jci.insight.159452

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Yu, B., Liang, H., Ye, Q., & Wang, Y. (2021). Establishment of a genomic-clinicopathologic nomogram for predicting early recurrence of hepatocellular carcinoma after R0 resection. *Journal of Gastrointestinal Surgery, 25*(1), 112–124. https://doi.org/10.1007/s11605-020-04554-1
