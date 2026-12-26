---
title: >-
  Proteomics túi ngoại bào trong ung thư gan: mười nghiên cứu, một quy luật lặp
  lại
type: article
tags:
  - article
  - biology
  - proteomics
  - extracellular-vesicles
  - hepatocellular-carcinoma
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Hệ protein exosome ung
  thư gan (Tiểu luận).md
url: >-
  /blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 8
translationUrl: >-
  /en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/
translationTitle: >-
  Plasma extracellular vesicle proteomics in liver cancer: ten studies, one
  recurring pattern
description: >-
  Proteomics túi ngoại bào (exosome) huyết tương trong ung thư gan: quy trình 5
  bước, 10 nghiên cứu, 4 protein bổ thể, chuẩn AFP và GALAD.
isIndex: false
---
Proteomics túi ngoại bào (EV, extracellular vesicle) huyết tương dùng khối phổ để tìm dấu ấn ung thư biểu mô tế bào gan (HCC, hepatocellular carcinoma) trong những túi màng nhỏ mà tế bào thả vào máu. Hướng này nhắm vào một khoảng trống có thật: hơn 40% ca HCC có AFP bình thường (Singal et al., 2023), trong khi ung thư gan gây 732.489 ca tử vong năm 2024, đứng thứ 3 về số ca tử vong do ung thư (Ervik et al., 2026). Trong mười nghiên cứu proteomics EV huyết tương có nhóm HCC từ 2017 đến 2026, tín hiệu lặp lại nhiều nhất là fibrinogen, VWF và bổ thể, mỗi nhóm có mặt ở bốn nghiên cứu; bốn protein bổ thể C1QB, C1QC, C4BPA, C4BPB của Dong et al. (2022) chỉ xuất hiện ở một nghiên cứu và chưa có AUC. Bài dành cho sinh viên và học viên mới làm proteomics hoặc EV. Bạn sẽ có quy trình năm bước, bảng so sánh mười nghiên cứu, và một bậc thang để tự đánh giá khi gặp một dấu ấn được giới thiệu là mới.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Năm bước: tách EV, đặc trưng hoá, chuẩn bị mẫu, LC-MS/MS, thống kê. Cách tách ảnh hưởng mạnh nhất đến danh sách protein.
- Dong et al. (2022): kết tủa PEG, 3 mẫu gộp so với 3, 335 protein, 27 protein khác biệt có ý nghĩa; bốn protein bổ thể được xác nhận bằng Western blot, chưa có ROC/AUC.
- Fibrinogen, VWF và bổ thể lặp lại, nhưng đều là protein huyết tương nhiều: có thể là sinh học, có thể là chất lẫn.
- Trong mười nghiên cứu, chỉ một nghiên cứu báo cáo AUC trên nhóm validation độc lập (Cao et al., 2024).
- Theo khung Pepe et al. (2001), hầu hết ứng viên EV ở giai đoạn 1–2; GALAD đã có dữ liệu pha III.

</div>

## 1. Túi ngoại bào: định nghĩa, danh pháp và vai trò trong HCC

### 1.1. EV, sEV và exosome

Túi ngoại bào là tên chung cho các hạt có màng lipid kép do tế bào giải phóng và không tự nhân lên được. Đây là thuật ngữ mà Hiệp hội Túi ngoại bào Quốc tế (ISEV) khuyến nghị. MISEV2023 không khuyến khích gọi "exosome" trừ khi chứng minh được nguồn gốc endosome (Welsh et al., 2024). MISEV2018 đề nghị chia theo kích thước thành EV nhỏ (sEV, small EV, ví dụ < 100 nm hoặc < 200 nm) và EV trung bình/lớn, kèm khoảng kích thước cụ thể (Théry et al., 2018). Dong et al. (2022) cũng gọi là sEV; bài này dùng "EV" hoặc "sEV", chỉ giữ chữ "exosome" trong tên nghiên cứu.

Exosome theo nghĩa hẹp hình thành từ đường endosome. Màng endosome lõm vào trong tạo các túi nội khoang (ILV, intraluminal vesicle), biến endosome thành thể đa túi (MVB, multivesicular body). MVB dung hợp với lysosome thì bị phân huỷ; dung hợp với màng sinh chất thì thả ILV ra ngoài thành exosome. Việc tạo ILV có con đường phụ thuộc bộ máy ESCRT (endosomal sorting complex required for transport) và con đường không phụ thuộc ESCRT (Wang et al., 2019).

Các review thường mô tả exosome có đường kính khoảng 30–150 nm (Wang et al., 2019), nhưng dải này chồng lấn với túi nảy chồi trực tiếp từ màng sinh chất (ectosome). Chỉ nhìn kích thước thì không biết túi đến từ đường nào, nên chế phẩm huyết tương "đúng cỡ exosome" vẫn nên gọi là sEV (Théry et al., 2018).

```mermaid
flowchart TB
    A["Màng sinh chất lõm vào<br/>→ endosome sớm"] --> B["ILV hình thành trong endosome<br/>(phụ thuộc hoặc không phụ thuộc ESCRT)"]
    B --> C["Thể đa túi (MVB)"]
    C --> D["Dung hợp lysosome<br/>→ phân huỷ"]
    C --> E["Dung hợp màng sinh chất<br/>→ exosome ra ngoài"]
    F["Nảy chồi trực tiếp<br/>từ màng sinh chất"] --> G["Ectosome (vi túi)"]
    E --> H["EV trong huyết tương<br/>(hỗn hợp mọi nguồn)"]
    G --> H
```
*Hình 1. Hai đường tạo EV; EV huyết tương là hỗn hợp của cả hai. Vẽ theo Wang et al. (2019) và Welsh et al. (2024).*

Từ "exosome" ra đời từ nghiên cứu hồng cầu lưới. Pan và Johnstone (1983) thấy thụ thể transferrin bị đẩy ra ngoài một cách chọn lọc khi hồng cầu lưới cừu trưởng thành in vitro; Johnstone et al. (1987) dùng chữ "exosomes" ngay trong tiêu đề bài báo để gọi các túi được giải phóng.

### 1.2. EV trong HCC: bằng chứng cơ chế

Li et al. (2019) cho thấy LOXL4 được tiết qua exosome và thúc đẩy tế bào HCC xâm lấn và di căn. Fu et al. (2018) báo cáo exosome từ khối u nguyên phát mang SMAD3 giúp tế bào u lưu hành bám dính; mức exosome giàu SMAD3 trong máu bệnh nhân tương quan với giai đoạn bệnh. Mao et al. (2020) thấy EV từ dòng tế bào HCC di căn mang yếu tố bổ thể H (CFH, complement factor H), giúp tế bào u tránh bị bổ thể tiêu diệt và thúc đẩy di căn. Chi tiết về bổ thể này sẽ quay lại ở mục 3.

Với sinh thiết lỏng (liquid biopsy), EV hấp dẫn vì màng lipid bảo vệ protein bên trong, túi mang dấu vết của tế bào gốc, và có thể làm giàu từ ít máu (Bandu et al., 2019; Wang et al., 2019). Cơ sở dữ liệu ExoCarta tập hợp protein, RNA và lipid đã được báo cáo trong exosome (Keerthikumar et al., 2016). Bài này chỉ bàn protein; miRNA và DNA trong EV là hướng riêng.

## 2. Quy trình proteomics EV huyết tương: năm bước và các lựa chọn

Mọi nghiên cứu ở mục 4 đi qua cùng năm bước; lựa chọn ở từng bước giải thích phần lớn chuyện mười nghiên cứu cho ra mười danh sách. Dong et al. (2022) là ví dụ xuyên suốt.

### 2.1. Bước 1: tiền phân tích và tách EV

Dong et al. (2022) lấy máu chống đông EDTA, ly tâm 500 × g rồi 2000 × g để bỏ tế bào và tiểu cầu, sau đó ly tâm 10.000 × g và 12.000 × g để bỏ mảnh vụn và túi lớn. EV được kết tủa bằng thuốc thử PEG thương mại (RiboBio) trong 30 phút ở 4 °C rồi thu bằng ly tâm 15.000 × g.

Các nghiên cứu HCC khác chọn những cách tách khác hẳn (Bảng 1).

**Bảng 1.** Các cách tách EV trong những nghiên cứu proteomics HCC ở mục 4

| Cách tách | Nghiên cứu | Chi tiết |
|---|---|---|
| Kết tủa PEG (RiboBio) | Dong et al. (2022) | 30 phút ở 4 °C, ly tâm 15.000 × g |
| Kết tủa ExoQuick-TC | Huang et al. (2023) | 500 µL huyết thanh, 4 °C qua đêm, ly tâm 1500 × g |
| SEC (cột Exosupur) | Ye et al. (2022) | từ 1 mL huyết tương |
| Vi cầu TiO2 | Zhao et al. (2021) | từ 1 µL huyết thanh |
| Hạt từ phủ chitosan | Cao et al. (2024) | chọn sau khi so với năm cách khác |
| Bắt giữ miễn dịch EV tế bào gan | Figueiras et al. (2026) | ASGR1, ASGR2, TFR2, SLCO1B1; không bắt EV tiểu cầu, bạch cầu |

Đánh đổi chính là hiệu suất so với độ sạch. Gámez-Valero et al. (2016) thấy SEC loại được phần lớn protein huyết tương dư thừa còn PEG thì không, và chỉ chế phẩm SEC phát hiện được các marker EV. Nhưng SEC cũng không sạch tuyệt đối: Karimi et al. (2018) cho thấy SEC đơn thuần vẫn để lọt lipoprotein, và thêm một lớp đệm tỉ trọng giúp giảm lipoprotein khoảng 100 lần. Cao et al. (2024) so sáu phương pháp (siêu ly tâm, bắt giữ miễn dịch, gradient tỉ trọng, PEG, SEC, chitosan) trên cùng một mẫu huyết thanh gộp và thấy số protein nhận dạng khác nhau rõ rệt. Cùng một giọt máu, đổi cách tách là đổi danh sách. Cách tự làm SEC trên cột Sepharose CL-4B có ở [bài tách EV bằng SEC](/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

### 2.2. Bước 2: đặc trưng hoá EV

Dong et al. (2022) dùng ba phép đo: phân tích theo dõi hạt nano (NTA) cho kích thước trung bình 147,5 nm (dải 17,5–300 nm), kính hiển vi điện tử truyền qua (TEM) cho hình cầu và hình cốc, Western blot dương tính với CD63, CD81, TSG101 và âm tính với Calnexin.

Ba phép đo này cho thấy có EV, chưa cho biết có lẫn gì. Với EV huyết tương, MISEV2018 đề xuất đo thêm apolipoprotein A1/2, apolipoprotein B và albumin làm marker của chất lẫn (Théry et al., 2018). Dong et al. (2022) không báo cáo các marker này, và chính khoảng trống đó quyết định cách đọc quy luật 1 ở mục 4.

### 2.3. Bước 3: chuẩn bị mẫu protein

Dong et al. (2022) ly giải EV bằng đệm SDT chứa 4% SDS, rồi siêu lọc trong urea 8 M theo kiểu FASP (filter-aided sample preparation). Protein được alkyl hoá bằng iodoacetamide, thuỷ phân bằng trypsin qua đêm ở 37 °C, và peptide được khử muối trên cột C18. Hoá học khử – alkyl hoá – trypsin giống hệt quy trình thuỷ phân trong gel ([bài thuỷ phân protein trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/)); điểm khác là protein nằm trên màng lọc thay vì trong gel.

### 2.4. Bước 4: LC-MS/MS và định lượng

Dong et al. (2022) chạy Q Exactive nối Easy-nLC, gradient 90 phút, chế độ thu nhận phụ thuộc dữ liệu (DDA, data-dependent acquisition) top 10 với phân mảnh HCD. Tra cứu bằng MaxQuant 1.5.3.17 ở FDR < 1%, định lượng không đánh dấu (label-free). Nghiên cứu khác dùng iTRAQ 4-plex (Huang et al., 2023) hoặc thu nhận không phụ thuộc dữ liệu (DIA, data-independent acquisition) (Zhao et al., 2021; Cao et al., 2024).

DDA chọn những ion mạnh nhất để phân mảnh, nên peptide của protein ít dễ bị bỏ qua: Michalski et al. (2011) đếm được hơn 100.000 đặc điểm peptide rửa giải trong một lần chạy, nhưng DDA chỉ chọn khoảng 16% trong số đó để phân mảnh. DIA lần lượt cô lập và phân mảnh mọi ion trong từng cửa sổ m/z định sẵn (Zhang et al., 2013). Huyết tương làm vấn đề nặng thêm, vì nồng độ protein trải hơn 10 bậc độ lớn (Anderson & Anderson, 2002): nếu chế phẩm EV còn lẫn protein huyết tương nhiều, peptide của chúng chiếm phần lớn lượt phân mảnh. Chi tiết ở [bài LC-MS/MS](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/).

### 2.5. Bước 5: thống kê và tin sinh học

Dong et al. (2022) chọn protein khác biệt theo ngưỡng fold change ≥ 1,5 hoặc < 0,66 (xấp xỉ 1/1,5), kiểm định t với p < 0,05 trên 3 mẫu gộp so với 3 mẫu gộp. Làm giàu GO/KEGG dùng kiểm định Fisher có hiệu chỉnh Benjamini–Hochberg, mạng tương tác dựng trên STRING. Hiệu chỉnh đa phép thử chỉ có ở bước làm giàu, không ở bước chọn protein khác biệt (về p-value và đa phép thử, xem kiểm định giả thuyết và p-value).

Cao et al. (2024) dùng học máy, kiểm định chéo 5 lần trên nhóm huấn luyện, rồi đánh giá trên một nhóm validation riêng chưa tham gia huấn luyện (bài toán phân loại). AUC vì vậy được tính trên những người mô hình chưa từng thấy, ít bị thổi phồng do quá khớp (overfitting).

```mermaid
flowchart TB
    S1["1. Tách EV<br/>Dong: kết tủa PEG<br/>Khác: SEC, TiO2, ExoQuick, chitosan, miễn dịch"] --> S2["2. Đặc trưng hoá<br/>NTA, TEM, Western blot<br/>MISEV: thêm ApoA1, ApoB, albumin"]
    S2 --> S3["3. Chuẩn bị mẫu<br/>SDS, FASP, iodoacetamide, trypsin, C18"]
    S3 --> S4["4. LC-MS/MS<br/>Dong: DDA label-free<br/>Khác: iTRAQ, DIA"]
    S4 --> S5["5. Thống kê, tin sinh học<br/>Dong: fold change, t-test, GO/KEGG, STRING<br/>Cao: học máy + nhóm validation riêng"]
```
*Hình 2. Năm bước của proteomics EV huyết tương: lựa chọn của Dong et al. (2022) và của nghiên cứu khác.*

## 3. Nghiên cứu trung tâm: Dong et al. (2022) và bốn protein bổ thể

### 3.1. Thiết kế và kết quả

Dong et al. (2022) thu mẫu của 28 bệnh nhân HCC và 22 người đối chứng tại Quế Lâm (Trung Quốc). Nhóm khám phá gồm 21 HCC và 15 đối chứng, được gộp thành 3 mẫu mỗi nhóm; tác giả nêu lý do là giảm khác biệt giữa cá thể và tiết kiệm chi phí. Nhóm kiểm chứng gồm 7 HCC và 7 đối chứng, đo bằng Western blot.

Từ các mẫu gộp, nghiên cứu nhận dạng 335 protein và định lượng được 281. Có 54 protein đạt ngưỡng fold change (DEP, differentially expressed protein), trong đó 27 có ý nghĩa thống kê (SDEP): 13 tăng, 14 giảm. Con đường KEGG nổi bật nhất là "tầng bổ thể và đông máu" (complement and coagulation cascades). Trong mạng STRING, cụm bổ thể có trung tâm là C1QB, C1QC, C4BPA, C4BPB; cụm đông máu có trung tâm là F13B, FGA, FGB, FGG. Western blot xác nhận cả bốn protein bổ thể tăng trong EV của nhóm HCC, với p từ < 0,05 đến < 0,01 ở mẫu gộp và từ < 0,0001 đến < 0,001 ở nhóm 7 so với 7. Ngoài ra có 24 protein chỉ thấy ở nhóm HCC, trong đó F13A1 và COLEC11 có mặt ở cả 3 mẫu HCC.

### 3.2. C1q và C4BP làm gì trong hệ bổ thể

C1q là phân tử nhận diện mở đầu con đường cổ điển, gồm 18 chuỗi thuộc ba loại A, B, C (C1QA, C1QB, C1QC) tạo sáu đầu hình cầu trên một vùng giống collagen. C1q lưu hành cùng hai protease C1r và C1s thành phức hợp C1; khi được hoạt hoá, C1 cắt C4 và C2 để tạo C3 convertase C4b2a (Merle et al., 2015). C4BP (C4b-binding protein, gồm C4BPA và C4BPB) thì kìm hãm: làm đồng yếu tố để factor I cắt C4b thành C4c và C4d, và làm phân ly C3 convertase (Merle et al., 2015; UniProt Consortium, n.d.-a).

```mermaid
flowchart TB
    A["Phức hợp kháng nguyên – kháng thể<br/>hoặc bề mặt tích điện"] --> B["C1 = C1q + C1r + C1s<br/>(C1q gồm C1QA, C1QB, C1QC)"]
    B --> C["Cắt C4 và C2"]
    C --> D["C3 convertase C4b2a"]
    D --> E["C3b, C5 convertase<br/>→ phức hợp tấn công màng"]
    R["C4BP (C4BPA, C4BPB)<br/>+ factor I"] -. "cắt C4b, phân ly C4b2a" .-> D
```
*Hình 3. Con đường cổ điển của bổ thể: C1q khởi động, C4BP kìm hãm. Vẽ theo Merle et al. (2015).*

Chất khởi động và chất kìm hãm cùng tăng được Dong et al. (2022) giải thích bằng vai trò hai mặt của bổ thể trong ung thư. Phía C4BP có một nguồn độc lập ủng hộ: protein X của virus viêm gan B (HBx) làm tăng C4BPα qua yếu tố phiên mã Sp1, giúp tế bào hepatoma tránh bị bổ thể tấn công (Feng et al., 2016). Đó là dữ liệu trên tế bào, không phải EV huyết tương, nhưng cho thấy giả thuyết "khối u tăng C4BP để tự vệ" có cơ chế cụ thể, giống trường hợp CFH (Mao et al., 2020).

Hai chi tiết khác gợi ý nên thận trọng. Theo Merle et al. (2015), phần lớn protein bổ thể do gan sản xuất, riêng C1q chủ yếu đến từ tế bào tua chưa trưởng thành, monocyte và macrophage; C1q nhận diện các vùng tích điện và gắn được hơn 100 phân tử đích. Vậy C1q có thể chỉ bám lên bề mặt hạt trong lúc tách, chứ không nhất thiết là "hàng hoá" do tế bào u đóng gói. Với C4BPA, UniProt ghi vị trí trong huyết tương là trên chylomicron (UniProt Consortium, n.d.-a), một loại lipoprotein, mà lipoprotein là nguồn lẫn lớn của chế phẩm EV huyết tương (Karimi et al., 2018). Cả hai mới là giả thuyết; muốn phân biệt cần so các chế phẩm tách bằng nhiều cách.

### 3.3. Ba điểm cần dè dặt

**Cách tách.** Kết tủa PEG kéo theo protein huyết tương (Gámez-Valero et al., 2016), mà marker chất lẫn không được báo cáo.

**Thống kê.** Danh sách 27 SDEP dựa trên n = 3 so với n = 3, với p chưa hiệu chỉnh đa phép thử. Nếu kiểm định cả 281 protein ở mức α = 0,05, số kết quả dương tính giả kỳ vọng là $m \times \alpha = 281 \times 0{,}05 \approx 14$ ngay cả khi không có khác biệt thật nào. Con số này không nói 27 SDEP là giả, chỉ nói chưa tách được tín hiệu khỏi nhiễu. Western blot ở phần "mẫu gộp" dùng lại chính các mẫu khám phá, nên chỉ nhóm 7 so với 7 là kiểm chứng trên người khác.

**Thiết kế lâm sàng.** Nghiên cứu không báo cáo ROC/AUC, nhóm đối chứng không phải bệnh nhân viêm gan mạn hay xơ gan, và không đo AFP song song. Bốn protein vì vậy là ứng viên của giai đoạn khám phá, chưa phải dấu ấn chẩn đoán. Phản biện chi tiết theo MISEV2023 nằm ở [bài tiếp theo của series](/blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/).

## 4. Bức tranh rộng: mười nghiên cứu proteomics EV huyết tương trong HCC

Mười nghiên cứu dưới đây được chọn từ tìm kiếm PubMed với "hepatocellular carcinoma", "extracellular vesicle"/"exosome", "proteomics" và "plasma"/"serum". Đây là tổng quan tường thuật, không phải tổng quan hệ thống theo PRISMA. Dấu "—" đánh dấu thông tin không có trong phần tóm tắt, để tránh suy diễn.

**Bảng 2.** Mười nghiên cứu proteomics EV huyết tương/huyết thanh có nhóm HCC (2017–2026)

| Nghiên cứu | Nhóm và cỡ mẫu | Tách EV | MS / định lượng | Ứng viên chính | Kiểm chứng trên mẫu riêng | AUC |
|---|---|---|---|---|---|---|
| Arbelaiz et al. (2017) | HCC 29, CCA 43, PSC 30, khoẻ 32 | — | khối phổ | nhiều DEP, phân biệt HCC với CCA | — | 0,904 (HCC so với khoẻ) |
| Uzzaman et al. (2020) | ung thư gan, xơ gan, khoẻ; thêm EV từ HepG2 và Lo2 | — | label-free | THBS1, FBLN1, FGG | immunoassay | — |
| Zhao et al. (2021) | HCC và người bình thường | vi cầu TiO2, 1 µL huyết thanh | DIA | VWF, LGALS3BP, TGFB1, SERPINC1, HPX, HP, HBA1, FGA, FGB, FGG | không | phân biệt hoàn toàn (theo tóm tắt) |
| Dong et al. (2022) | 21 HCC, 15 đối chứng (gộp 3 vs 3); WB 7 vs 7 | kết tủa PEG | DDA label-free | C1QB, C1QC, C4BPA, C4BPB; F13B, FGA, FGB, FGG | WB 7 vs 7 | không báo cáo |
| Ye et al. (2022) | CHB 10, xơ gan 7, HCC 7, khoẻ 4 | SEC (Exosupur) | LC-MS/MS | C9, LBP, SVEP1, VWF, KV311 | không | 0,857–0,950, trên chính mẫu khám phá |
| Huang et al. (2023) | iTRAQ 10 vs 10; ELISA EV 60 vs 60; ELISA huyết thanh 112 HCC, 50 khoẻ | ExoQuick-TC | iTRAQ 4-plex | VWF↑, PSMB2↑, CAMP↓ | ELISA, cỡ mẫu lớn hơn | không báo cáo |
| Zertuche-Martínez et al. (2024) | khoẻ 8, xơ gan 8, HCC 8 | — | label-free | LRG1, C9, HP, FGA, FGG, FN1, PLG, APOB, ITIH2… | không (thăm dò) | không |
| Cao et al. (2024) | huấn luyện 96, validation 96 (khoẻ, CHB, xơ gan, HCC) | hạt từ phủ chitosan | DIA + học máy | KNG1, F11, KLKB1, CAPNS1, CDH1, CPN2, NME2 | nhóm validation riêng | 0,978 (so CHB), 0,943 (so xơ gan), 0,953 (so non-HCC) |
| Sometani et al. (2026) | 242 CHB dùng thuốc NUC, 44 phát triển HCC, theo dõi trung vị 10,1 năm | — | proteomics EV | fibulin-3, VCAM-1, fibronectin, VWF, FGFBP2 | ELISA trên huyết thanh toàn phần | mô hình Cox |
| Figueiras et al. (2026) | HCC, xơ gan không ung thư, khoẻ | bắt giữ miễn dịch EV tế bào gan | proteomics | PGD, H2AZ1, PRDX5; CFB, PCSK9 | — | không nêu trong tóm tắt |

*—: không nêu trong tóm tắt. CCA: ung thư đường mật; PSC: viêm xơ đường mật nguyên phát; CHB: viêm gan B mạn; NUC: thuốc tương tự nucleos(t)ide; WB: Western blot.*

### 4.1. Quy luật 1: fibrinogen và VWF lặp lại

Chuỗi fibrinogen (FGA, FGB, FGG) là ứng viên ở bốn nghiên cứu: Uzzaman et al. (2020), Zhao et al. (2021), Dong et al. (2022) và Zertuche-Martínez et al. (2024). VWF cũng là ứng viên ở bốn nghiên cứu (Zhao, Ye, Huang, Sometani), và còn nằm trong nhóm protein chung của xơ gan và HCC ở Zertuche-Martínez et al. (2024). Cả hai là protein huyết tương của hệ đông máu: fibrinogen bị thrombin cắt để tạo mạng fibrin, VWF giúp tiểu cầu bám vào chỗ mạch tổn thương (UniProt Consortium, n.d.-b, n.d.-c). Fibrinogen và nhiều protein bổ thể cũng có mặt trên bản đồ gel hai chiều của huyết tương người, nơi chỉ những protein nhiều nhất hiện rõ ([điện di hai chiều](/blog/dien-di-hai-chieu-2d-page/)).

Có hai cách đọc: chúng phản ánh thật trạng thái viêm, đông máu và tổn thương nội mô của bệnh gan; hoặc chúng lẫn vào chế phẩm EV vì cách tách chưa đủ sạch. Uzzaman et al. (2020) đã kết hợp dữ liệu EV từ dòng tế bào HepG2 để chọn ứng viên, và Dong et al. (2022) dẫn Uzzaman như bằng chứng đồng thuận. Nhưng đồng thuận giữa những nghiên cứu cùng dùng cách tách kém tinh sạch không loại được cách đọc thứ hai; muốn loại nó cần chế phẩm sạch hơn hoặc cách tách đặc hiệu mô (Figueiras et al., 2026).

![Protein ứng viên được nêu tên ở chín nghiên cứu (Arbelaiz et al., 2017 không nêu tên protein trong tóm tắt)](/vault-assets/bv-08-he-protein-exosome-ung-thu-gan-tieu-l-1-5011e03d.webp)
*Hình 4. Protein ứng viên được nêu tên ở chín nghiên cứu (Arbelaiz et al., 2017 không nêu tên protein trong tóm tắt). Cột Cao et al. (2024) để trống vì không có protein nào thuộc các nhóm được vẽ (ứng viên của họ là KNG1, F11, KLKB1…). Số trong ngoặc là số nghiên cứu nêu protein đó là ứng viên chính. Dữ liệu tự tổng hợp từ Bảng 2.*

Bạn có thể dựng lại phép đếm của Hình 4 bằng pandas, mỗi dòng là một cặp "nghiên cứu – protein ứng viên chính":

```python
import pandas as pd

# Mỗi dòng: một protein được một nghiên cứu nêu là ứng viên chính
# (tự tổng hợp từ tóm tắt và toàn văn, xem Bảng 2)
ung_vien = pd.DataFrame({
    "nghien_cuu": ["Uzzaman 2020"] + ["Zhao 2021"] * 6 + ["Dong 2022"] * 7
                  + ["Ye 2022"] * 2 + ["Huang 2023"] + ["Zertuche 2024"] * 4
                  + ["Sometani 2026", "Figueiras 2026"],
    "protein": ["FGG",
                "FGA", "FGB", "FGG", "VWF", "HP", "LGALS3BP",
                "FGA", "FGB", "FGG", "C1QB", "C1QC", "C4BPA", "C4BPB",
                "VWF", "C9",
                "VWF",
                "FGA", "FGG", "C9", "HP",
                "VWF", "CFB"],
})

nhom = {"FGA": "fibrinogen", "FGB": "fibrinogen", "FGG": "fibrinogen",
        "VWF": "VWF", "C9": "bổ thể", "C1QB": "bổ thể", "C1QC": "bổ thể",
        "C4BPA": "bổ thể", "C4BPB": "bổ thể", "CFB": "bổ thể"}
ung_vien["nhom"] = ung_vien["protein"].map(nhom).fillna("khác")

# Số nghiên cứu nêu từng protein
print(ung_vien.groupby("protein")["nghien_cuu"].nunique()
      .sort_values(ascending=False).head(6))

# Số nghiên cứu có ít nhất một protein trong từng nhóm
print(ung_vien.groupby("nhom")["nghien_cuu"].nunique())

# Số phép thử dương tính giả kỳ vọng nếu kiểm định 281 protein ở alpha = 0,05
print(281 * 0.05)
```

Kết quả: FGG và VWF có ở 4 nghiên cứu, FGA ở 3; nhóm fibrinogen, VWF và bổ thể đều có ở 4 nghiên cứu; dòng cuối in 14.05. Thêm nghiên cứu mới chỉ cần thêm dòng.

### 4.2. Quy luật 2: bổ thể có mặt, nhưng không cùng protein

Bổ thể xuất hiện ở bốn nghiên cứu, mỗi nơi một kiểu: C9 ở Ye et al. (2022) và Zertuche-Martínez et al. (2024), CFB ở Figueiras et al. (2026), và bốn protein C1QB, C1QC, C4BPA, C4BPB ở Dong et al. (2022). Nhưng C1QB, C1QC, C4BPA, C4BPB không nằm trong danh sách ứng viên chính của nghiên cứu nào khác, theo tóm tắt và phần toàn văn đã đọc. Giả thuyết bổ thể – EV có cơ sở sinh học (Mao et al., 2020; Feng et al., 2016), nhưng bốn protein cụ thể chưa được nhóm độc lập nào lặp lại.

### 4.3. Quy luật 3: thiết kế đang tiến bộ

Theo thời gian, thiết kế tốt dần lên theo bốn hướng. Đối chứng chuyển từ người khoẻ sang bệnh nhân viêm gan B mạn (CHB) và xơ gan (Ye et al., 2022; Zertuche-Martínez et al., 2024; Cao et al., 2024; Figueiras et al., 2026), đúng quần thể cần giám sát (Singal et al., 2023). Cao et al. (2024) có nhóm validation riêng 96 người, báo cáo AUC trên nhóm đó và cho biết mô hình tốt hơn AFP đơn thuần. Sometani et al. (2026) theo dõi 242 bệnh nhân CHB trong trung vị 10,1 năm; 44 người (18,2%) phát triển HCC, và fibulin-3 là yếu tố dự báo độc lập trong phân tích đa biến, cùng với AFP và vài chỉ số lâm sàng. Figueiras et al. (2026) tách riêng EV của tế bào gan bằng bốn marker và nhận dạng nhiều hơn 57% số protein so với tách EV toàn phần, với độ lặp lại cao hơn.

### 4.4. Quy luật 4: lệch tuổi và các yếu tố gây nhiễu

Nhóm iTRAQ của Huang et al. (2023) có tuổi trung bình 63,9 ở bệnh nhân HCC so với 37,6 ở người khoẻ; nhóm ELISA EV là 65,4 so với 39,9. Với hai nhóm chênh nhau khoảng 25–26 tuổi, protein khác biệt có thể phản ánh tuổi chứ không phải HCC. Cỡ mẫu nhỏ làm vấn đề nặng thêm: Ye et al. (2022) chỉ có 4 người khoẻ, Zertuche-Martínez et al. (2024) 8 người mỗi nhóm.

Đếm lại cả bảng: trong mười nghiên cứu, chỉ một (Cao et al., 2024) báo cáo AUC trên nhóm validation độc lập; sáu có đối chứng là CHB hoặc xơ gan; hai đưa AFP vào cùng phân tích (Cao et al., 2024; Sometani et al., 2026). Phần lớn bằng chứng vì vậy vẫn là bằng chứng khám phá.

## 5. Từ ứng viên đến xét nghiệm: chuẩn AFP/GALAD và khung Pepe

### 5.1. Gánh nặng bệnh

Theo GLOBOCAN 2024, ung thư gan và đường mật trong gan có 843.045 ca mới (đứng thứ 7) và 732.489 ca tử vong (đứng thứ 3); châu Á chiếm 591.519 ca, tức 70,2% số ca mới (Ervik et al., 2026; Sung et al., 2026). Bản ước tính trước đó cho năm 2020 ghi khoảng 905.700 ca mới và 830.200 ca tử vong, kèm dự báo số ca mới tăng 55% vào năm 2040 (Rumgay, Arnold, et al., 2022). Hai bộ số đến từ hai phiên bản ước tính khác nhau, nên không nên đọc chênh lệch giữa chúng như một xu hướng. Nhóm "ung thư gan" của GLOBOCAN gồm cả ung thư đường mật trong gan; HCC là thể chiếm đa số, khoảng 80% ung thư gan nguyên phát năm 2018 (Rumgay, Ferlay, et al., 2022).

### 5.2. Công cụ hiện có và giới hạn của chúng

Hướng dẫn của Hiệp hội Nghiên cứu Bệnh gan Hoa Kỳ (AASLD) năm 2023 khuyến nghị giám sát người nguy cơ cao, như bệnh nhân xơ gan, bằng siêu âm gan kết hợp AFP (Singal et al., 2023). Phân tích gộp 32 nghiên cứu với 13.367 bệnh nhân cho thấy siêu âm đơn thuần phát hiện HCC giai đoạn sớm với độ nhạy 47%; trong các nghiên cứu so sánh trực tiếp, thêm AFP nâng độ nhạy từ 45% lên 63% (Tzartzeva et al., 2018).

**Bảng 3.** Marker huyết thanh hiện dùng cho HCC

| Marker | Bản chất | Vai trò hiện nay | Hạn chế chính |
|---|---|---|---|
| AFP | glycoprotein huyết thanh | giám sát, kết hợp siêu âm | hơn 40% HCC có AFP bình thường; cũng tăng ở vài ung thư khác; không còn là tiêu chí chẩn đoán |
| AFP-L3% | phân đoạn AFP gắn lectin *Lens culinaris* | FDA chấp thuận để phân tầng nguy cơ, không để giám sát | dùng riêng không đủ nhạy với HCC sớm |
| DCP (PIVKA-II) | biến thể prothrombin, một phần HCC tiết nhiều | như AFP-L3% | như AFP-L3% |
| GALAD | mô hình gồm giới, tuổi, AFP-L3%, AFP, DCP | đang được đánh giá cho giám sát | bệnh – chứng: độ nhạy 60–80% với HCC sớm; pha III (HEDS): độ nhạy 65%, độ đặc hiệu 82% |

*Nguồn: Singal et al. (2023); Johnson et al. (2014) cho mô hình GALAD.*

AASLD xếp EV vào nhóm sinh thiết lỏng, ghi nhận dấu ấn RNA từ exosome mới được khám phá trong nghiên cứu bệnh – chứng, và khuyên chưa chẩn đoán HCC bằng biomarker hay sinh thiết lỏng khi chưa có kiểm chứng ở nghiên cứu đoàn hệ pha III–IV (Singal et al., 2023). Đó là chuẩn để đo mọi ứng viên EV. AUC cao so với người khoẻ là chưa đủ; ứng viên phải cho thêm thông tin so với AFP hoặc GALAD, trên đúng quần thể đang được giám sát.

### 5.3. Năm giai đoạn Pepe và vị trí các nghiên cứu EV

Pepe et al. (2001) chia việc phát triển biomarker phát hiện sớm ung thư thành năm giai đoạn, từ bằng chứng yếu đến mạnh: (1) khám phá tiền lâm sàng, tìm đặc điểm riêng của khối u; (2) phát triển xét nghiệm lâm sàng cho bệnh đã biểu hiện, ước lượng đường ROC; (3) hồi cứu dọc trên kho mẫu lưu trữ, xem biomarker có lệch khỏi đối chứng từ trước khi chẩn đoán hay không; (4) sàng lọc tiến cứu, đếm số và loại ca phát hiện được cùng số dương tính giả; (5) kiểm soát ung thư, xem sàng lọc có giảm gánh nặng ung thư trong quần thể hay không. Nhóm tác giả cũng lưu ý giai đoạn 2 cần xét các yếu tố như giới và tuổi ở nhóm đối chứng, đúng vấn đề của quy luật 4.

![Năm giai đoạn của Pepe et al](/vault-assets/bv-08-he-protein-exosome-ung-thu-gan-tieu-l-2-0b7b4e1d.webp)
*Hình 5. Năm giai đoạn của Pepe et al. (2001) và vị trí ước tính của các nghiên cứu trong Bảng 2 (diễn giải của bài viết).*

Xếp các nghiên cứu ở Bảng 2 vào thang này là diễn giải của bài viết. Theo cách đọc đó, Uzzaman, Zhao, Dong, Zertuche-Martínez và Figueiras ở giai đoạn 1: mục tiêu là tìm ứng viên, chưa có xét nghiệm hoàn chỉnh. Arbelaiz, Ye và Huang ở ranh giới 1–2: có AUC tính trên chính nhóm khám phá, hoặc có ELISA mà không có AUC. Cao et al. (2024) đạt gần đủ mục tiêu của giai đoạn 2 nhờ nhóm validation riêng. Sometani et al. (2026) gần với giai đoạn 3 vì dùng mẫu lưu trữ trước khi HCC xuất hiện, dù phép đo cuối là ELISA huyết thanh toàn phần chứ không trên EV. Đối chiếu: GALAD đã được đánh giá trong nghiên cứu pha III (Singal et al., 2023).

Còn ba rào cản: tiền phân tích và cách tách phải được chuẩn hoá và báo cáo đầy đủ như MISEV2023 yêu cầu (Welsh et al., 2024); phương pháp nên được đăng ký minh bạch trên EV-TRACK (EV-TRACK Consortium et al., 2017); và ứng viên muốn vào giám sát thường phải chuyển từ khối phổ sang xét nghiệm miễn dịch, như Huang et al. (2023) và Sometani et al. (2026) đã làm với ELISA.

## 6. Khuyến nghị cho nghiên cứu tiếp theo

Danh sách kiểm tra cho một đề tài proteomics EV, kể cả đề tài sinh viên:

1. **Tách sạch và đo độ sạch.** Dùng SEC hoặc kết hợp nhiều phương pháp, và báo cáo ApoA1, ApoB, albumin làm marker chất lẫn (Théry et al., 2018; Karimi et al., 2018). Quy trình SEC đơn giản ở [bài tách EV](/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).
2. **Chọn đúng đối chứng.** Đưa bệnh nhân CHB và xơ gan vào nhóm đối chứng, không chỉ người khoẻ (Singal et al., 2023; Cao et al., 2024). Ghép cặp theo tuổi, giới.
3. **Cân nhắc việc gộp mẫu.** Gộp mẫu làm mất thông tin biến thiên giữa cá thể; nếu phải gộp, kiểm chứng trên mẫu cá thể của người khác.
4. **Hiệu chỉnh đa phép thử ngay khi chọn protein khác biệt**, ví dụ bằng Benjamini–Hochberg, chứ không chỉ ở bước làm giàu chức năng.
5. **Báo cáo ROC/AUC kèm khoảng tin cậy trên nhóm validation riêng**, và so sánh hoặc kết hợp với AFP, GALAD (Johnson et al., 2014; Cao et al., 2024).
6. **Công khai dữ liệu.** Nộp dữ liệu khối phổ thô lên ProteomeXchange và đăng ký phương pháp trên EV-TRACK (EV-TRACK Consortium et al., 2017).

## 7. Kết luận

Proteomics EV huyết tương là hướng có cơ sở để tìm dấu ấn HCC, vì EV từ khối u mang protein có vai trò thật trong xâm lấn, di căn và né tránh miễn dịch (Li et al., 2019; Fu et al., 2018; Mao et al., 2020). Nhưng tín hiệu lặp lại nhiều nhất giữa mười nghiên cứu lại là fibrinogen, VWF và bổ thể, những protein dồi dào trong huyết tương. Bốn protein bổ thể của Dong et al. (2022) vì vậy là một giả thuyết có cơ chế hợp lý, chưa phải dấu ấn chẩn đoán: chưa có AUC, chưa có đối chứng bệnh gan mạn, chưa được nhóm khác lặp lại.

Bước tiếp theo của lĩnh vực phụ thuộc ít vào máy khối phổ mạnh hơn, nhiều vào ba thứ: chế phẩm EV sạch hơn hoặc đặc hiệu mô, đúng quần thể đối chứng, và nhóm validation độc lập so trực tiếp với AFP hay GALAD. Khi đọc một bài proteomics EV mới, bạn có thể hỏi ba câu đó trước khi nhìn vào AUC: tách bằng gì và có đo chất lẫn không, đối chứng là ai, kiểm chứng trên nhóm nào. Bài tiếp theo của series đọc kỹ Dong et al. (2022) theo từng mục của MISEV2023.

## Câu hỏi thường gặp

**Exosome đã dùng để chẩn đoán ung thư gan được chưa?** Chưa. AASLD 2023 khuyên chưa chẩn đoán HCC dựa trên biomarker hay sinh thiết lỏng, kể cả các hướng dựa trên EV, cho đến khi có kiểm chứng pha III–IV (Singal et al., 2023).

**AFP bình thường có loại trừ được HCC không?** Không. Hơn 40% ca HCC có AFP bình thường, và AFP cũng có thể tăng ở một số ung thư khác (Singal et al., 2023). Vì thế AFP đi cùng siêu âm khi giám sát. Bài này không phải lời khuyên y khoa; quyết định xét nghiệm thuộc về bác sĩ điều trị.

## Thuật ngữ nhanh

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| EV, sEV | túi ngoại bào; EV nhỏ, cần nêu khoảng kích thước |
| Exosome | EV nguồn gốc endosome, ra ngoài khi MVB dung hợp màng sinh chất |
| MVB, ILV | thể đa túi; túi nội khoang trong MVB |
| DEP, SDEP | protein khác biệt; protein khác biệt có ý nghĩa thống kê |
| Label-free, iTRAQ | định lượng không đánh dấu; đánh dấu peptide bằng thẻ đồng khối |
| DDA, DIA | chọn ion mạnh nhất để phân mảnh; phân mảnh mọi ion theo cửa sổ m/z |
| FDR | tỉ lệ kết quả dương tính giả trong các kết quả được chấp nhận |
| AUC | diện tích dưới đường ROC; 0,5 là ngẫu nhiên, 1 là hoàn hảo |

## Tài liệu tham khảo

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Arbelaiz, A., Azkargorta, M., Krawczyk, M., Santos-Laso, A., Lapitz, A., Perugorria, M. J., Erice, O., Gonzalez, E., Jimenez-Agüero, R., Lacasta, A., Ibarra, C., Sanchez-Campos, A., Jimeno, J. P., Lammert, F., Milkiewicz, P., Marzioni, M., Macias, R. I., Marin, J. J., Patel, T., … Banales, J. M. (2017). Serum extracellular vesicles contain protein biomarkers for primary sclerosing cholangitis and cholangiocarcinoma. *Hepatology, 66*(4), 1125–1143. https://doi.org/10.1002/hep.29291

Bandu, R., Oh, J. W., & Kim, K. P. (2019). Mass spectrometry-based proteome profiling of extracellular vesicles and their roles in cancer biology. *Experimental & Molecular Medicine, 51*(3), 1–10. https://doi.org/10.1038/s12276-019-0218-2

Cao, L., Zhou, Y., Lin, S., Yang, C., Guan, Z., Li, X., Yang, S., Gao, T., Zhao, J., Fan, N., Song, Y., Li, D., Li, X., Li, Z., Guan, F., & Tan, Z. (2024). The trajectory of vesicular proteomic signatures from HBV-HCC by chitosan-magnetic bead-based separation and DIA-proteomic analysis. *Journal of Extracellular Vesicles, 13*(9), e12499. https://doi.org/10.1002/jev2.12499

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Ervik, M., Laversanne, M., Lam, F., Colombet, M., Ferlay, J., Filho, A. M., & Bray, F. (2026). *Global Cancer Observatory: Cancer Today (2024 estimates, version 1.0) – Liver and intrahepatic bile ducts fact sheet*. International Agency for Research on Cancer. https://gco.iarc.who.int/media/globocan/factsheets/cancers/11-liver-and-intrahepatic-bile-ducts-fact-sheet.pdf

EV-TRACK Consortium, Van Deun, J., Mestdagh, P., Agostinis, P., Akay, Ö., Anand, S., Anckaert, J., Martinez, Z. A., Baetens, T., Beghein, E., Bertier, L., Berx, G., Boere, J., Boukouris, S., Bremer, M., Buschmann, D., Byrd, J. B., Casert, C., Cheng, L., … Hendrix, A. (2017). EV-TRACK: Transparent reporting and centralizing knowledge in extracellular vesicle research. *Nature Methods, 14*(3), 228–232. https://doi.org/10.1038/nmeth.4185

Feng, G., Li, J., Zheng, M., Yang, Z., Liu, Y., Zhang, S., Ye, L., Zhang, W., & Zhang, X. (2016). Hepatitis B virus X protein up-regulates C4b-binding protein α through activating transcription factor Sp1 in protection of hepatoma cells from complement attack. *Oncotarget, 7*(19), 28013–28026. https://doi.org/10.18632/oncotarget.8472

Figueiras, R., Vagueiro, S., Kay, R., Persia, E., de Alwis, R., Hijazi, R., Davidson, B., von Bargen, K., Arsène, P., & Dias, T. (2026). Tissue-specific isolation of hepatocyte extracellular vesicles from human plasma enables tissue-resolved proteomic and miRNA profiling. *Journal of Extracellular Vesicles, 15*(10), e70372. https://doi.org/10.1002/jev2.70372

Fu, Q., Zhang, Q., Lou, Y., Yang, J., Nie, G., Chen, Q., Chen, Y., Zhang, J., Wang, J., Wei, T., Qin, H., Dang, X., Bai, X., & Liang, T. (2018). Primary tumor-derived exosomes facilitate metastasis by regulating adhesion of circulating tumor cells via SMAD3 in liver cancer. *Oncogene, 37*(47), 6105–6118. https://doi.org/10.1038/s41388-018-0391-0

Gámez-Valero, A., Monguió-Tortajada, M., Carreras-Planella, L., Franquesa, M., Beyer, K., & Borràs, F. E. (2016). Size-exclusion chromatography-based isolation minimally alters extracellular vesicles' characteristics compared to precipitating agents. *Scientific Reports, 6*, 33641. https://doi.org/10.1038/srep33641

Huang, L. H., Rau, C. S., Liu, Y. W., Lin, H. P., Wu, Y. C., Tsai, C. W., Chien, P. C., Wu, C. J., Huang, C. Y., Hsieh, T. M., & Hsieh, C. H. (2023). Cathelicidin antimicrobial peptide acts as a tumor suppressor in hepatocellular carcinoma. *International Journal of Molecular Sciences, 24*(21), 15652. https://doi.org/10.3390/ijms242115652

Johnson, P. J., Pirrie, S. J., Cox, T. F., Berhane, S., Teng, M., Palmer, D., Morse, J., Hull, D., Patman, G., Kagebayashi, C., Hussain, S., Graham, J., Reeves, H., & Satomura, S. (2014). The detection of hepatocellular carcinoma using a prospectively developed and validated model based on serological biomarkers. *Cancer Epidemiology, Biomarkers & Prevention, 23*(1), 144–153. https://doi.org/10.1158/1055-9965.EPI-13-0870

Johnstone, R. M., Adam, M., Hammond, J. R., Orr, L., & Turbide, C. (1987). Vesicle formation during reticulocyte maturation. Association of plasma membrane activities with released vesicles (exosomes). *Journal of Biological Chemistry, 262*(19), 9412–9420. https://doi.org/10.1016/S0021-9258(18)48095-7

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Keerthikumar, S., Chisanga, D., Ariyaratne, D., Al Saffar, H., Anand, S., Zhao, K., Samuel, M., Pathan, M., Jois, M., Chilamkurti, N., Gangoda, L., & Mathivanan, S. (2016). ExoCarta: A web-based compendium of exosomal cargo. *Journal of Molecular Biology, 428*(4), 688–692. https://doi.org/10.1016/j.jmb.2015.09.019

Li, R., Wang, Y., Zhang, X., Feng, M., Ma, J., Li, J., Yang, X., Fang, F., Xia, Q., Zhang, Z., Shang, M., & Jiang, S. (2019). Exosome-mediated secretion of LOXL4 promotes hepatocellular carcinoma cell invasion and metastasis. *Molecular Cancer, 18*(1), 18. https://doi.org/10.1186/s12943-019-0948-8

Mao, X., Zhou, L., Tey, S. K., Ma, A. P. Y., Yeung, C. L. S., Ng, T. H., Wong, S. W. K., Liu, B. H. M., Fung, Y. M. E., Patz, E. F., Cao, P., Gao, Y., & Yam, J. W. P. (2020). Tumour extracellular vesicle-derived complement factor H promotes tumorigenesis and metastasis by inhibiting complement-dependent cytotoxicity of tumour cells. *Journal of Extracellular Vesicles, 10*(1), e12031. https://doi.org/10.1002/jev2.12031

Merle, N. S., Church, S. E., Fremeaux-Bacchi, V., & Roumenina, L. T. (2015). Complement system part I – Molecular mechanisms of activation and regulation. *Frontiers in Immunology, 6*, 262. https://doi.org/10.3389/fimmu.2015.00262

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Pan, B. T., & Johnstone, R. M. (1983). Fate of the transferrin receptor during maturation of sheep reticulocytes in vitro: Selective externalization of the receptor. *Cell, 33*(3), 967–978. https://doi.org/10.1016/0092-8674(83)90040-5

Pepe, M. S., Etzioni, R., Feng, Z., Potter, J. D., Thompson, M. L., Thornquist, M., Winget, M., & Yasui, Y. (2001). Phases of biomarker development for early detection of cancer. *Journal of the National Cancer Institute, 93*(14), 1054–1061. https://doi.org/10.1093/jnci/93.14.1054

Rumgay, H., Arnold, M., Ferlay, J., Lesi, O., Cabasag, C. J., Vignat, J., Laversanne, M., McGlynn, K. A., & Soerjomataram, I. (2022). Global burden of primary liver cancer in 2020 and predictions to 2040. *Journal of Hepatology, 77*(6), 1598–1606. https://doi.org/10.1016/j.jhep.2022.08.021

Rumgay, H., Ferlay, J., de Martel, C., Georges, D., Ibrahim, A. S., Zheng, R., Wei, W., Lemmens, V. E. P. P., & Soerjomataram, I. (2022). Global, regional and national burden of primary liver cancer by subtype. *European Journal of Cancer, 161*, 108–118. https://doi.org/10.1016/j.ejca.2021.11.023

Singal, A. G., Llovet, J. M., Yarchoan, M., Mehta, N., Heimbach, J. K., Dawson, L. A., Jou, J. H., Kulik, L. M., Agopian, V. G., Marrero, J. A., Mendiratta-Lala, M., Brown, D. B., Rilling, W. S., Goyal, L., Wei, A. C., & Taddei, T. H. (2023). AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma. *Hepatology, 78*(6), 1922–1965. https://doi.org/10.1097/HEP.0000000000000466

Sometani, E., Murai, K., Hikita, H., Sung, J., Muraoka, S., Toyoda, H., Tanaka, S., Miyake, T., Kuriki, S., Fukumoto, K., Shigeno, S., Myojin, Y., Maesaka, K., Shirai, K., Makino, Y., Tahata, Y., Saito, Y., Kodama, T., Sakamori, R., … Takehara, T. (2026). Proteomic analysis of serum extracellular vesicles revealed fibulin-3 as a novel predictive biomarker for hepatocellular carcinoma in patients with chronic hepatitis B. *Hepatology Research, 56*(11), 1614–1631. https://doi.org/10.1111/hepr.70234

Sung, H., Filho, A. M., Laversanne, M., Ferlay, J., Siegel, R. L., Soerjomataram, I., Jemal, A., & Bray, F. (2026). Global cancer statistics 2024: GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. *CA: A Cancer Journal for Clinicians, 76*(4), e70090. https://doi.org/10.3322/caac.70090

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Tzartzeva, K., Obi, J., Rich, N. E., Parikh, N. D., Marrero, J. A., Yopp, A., Waljee, A. K., & Singal, A. G. (2018). Surveillance imaging and alpha fetoprotein for early detection of hepatocellular carcinoma in patients with cirrhosis: A meta-analysis. *Gastroenterology, 154*(6), 1706–1718.e1. https://doi.org/10.1053/j.gastro.2018.01.064

UniProt Consortium. (n.d.-a). *P04003 · C4BPA_HUMAN: C4b-binding protein alpha chain*. UniProtKB. Truy cập ngày 26/12/2026, từ https://www.uniprot.org/uniprotkb/P04003/entry

UniProt Consortium. (n.d.-b). *P02671 · FIBA_HUMAN: Fibrinogen alpha chain*. UniProtKB. Truy cập ngày 26/12/2026, từ https://www.uniprot.org/uniprotkb/P02671/entry

UniProt Consortium. (n.d.-c). *P04275 · VWF_HUMAN: von Willebrand factor*. UniProtKB. Truy cập ngày 26/12/2026, từ https://www.uniprot.org/uniprotkb/P04275/entry

Uzzaman, A., Zhang, X., Qiao, Z., Zhan, H., Sohail, A., Wahid, A., Shang, Z., Guan, X., Cao, C. X., & Xiao, H. (2020). Discovery of small extracellular vesicle proteins from human serum for liver cirrhosis and liver cancer. *Biochimie, 177*, 132–141. https://doi.org/10.1016/j.biochi.2020.08.013

Wang, H., Lu, Z., & Zhao, X. (2019). Tumorigenesis, diagnosis, and therapeutic potential of exosomes in liver cancer. *Journal of Hematology & Oncology, 12*(1), 133. https://doi.org/10.1186/s13045-019-0806-6

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Ye, B., Shen, Y., Chen, H., Lin, S., Mao, W., Dong, Y., & Li, X. (2022). Differential proteomic analysis of plasma-derived exosomes as diagnostic biomarkers for chronic HBV-related liver disease. *Scientific Reports, 12*(1), 14428. https://doi.org/10.1038/s41598-022-13272-4

Zertuche-Martínez, C., Velázquez-Enríquez, J. M., González-García, K., Santos-Álvarez, J. C., Romero-Tlalolini, M. de los Á., Pina-Canseco, S., Pérez-Campos Mayoral, L., Muriel, P., Villa-Treviño, S., Baltiérrez-Hoyos, R., Arellanes-Robledo, J., & Vásquez-Garzón, V. R. (2024). Discovery of candidate biomarkers from plasma-derived extracellular vesicles of patients with cirrhosis and hepatocellular carcinoma: An exploratory proteomic study. *Molecular Omics, 20*(7), 483–495. https://doi.org/10.1039/d4mo00043a

Zhang, Y., Fonslow, B. R., Shan, B., Baek, M.-C., & Yates, J. R., III. (2013). Protein analysis by shotgun/bottom-up proteomics. *Chemical Reviews, 113*(4), 2343–2394. https://doi.org/10.1021/cr3003533

Zhao, L., Shi, J., Chang, L., Wang, Y., Liu, S., Li, Y., Zhang, T., Zuo, T., Fu, B., Wang, G., Ruan, Y., Zhang, Y., & Xu, P. (2021). Serum-derived exosomal proteins as potential candidate biomarkers for hepatocellular carcinoma. *ACS Omega, 6*(1), 827–835. https://doi.org/10.1021/acsomega.0c05408
