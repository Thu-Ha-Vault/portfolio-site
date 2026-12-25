---
title: >-
  Tách túi ngoại bào từ huyết tương bằng sắc ký loại trừ kích thước Sepharose
  CL-4B
type: article
tags:
  - article
  - biology
  - proteomics
  - extracellular-vesicles
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Phân tách exosome và
  bóng ngoại bào từ huyết tương.md
url: /blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
translationUrl: /en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/
translationTitle: >-
  Plasma Extracellular Vesicle Isolation with Sepharose CL-4B Size-Exclusion
  Chromatography
description: >-
  Tách túi ngoại bào (exosome) từ huyết tương bằng SEC Sepharose CL-4B: quy
  trình cột 3 ml, đọc gel SDS-PAGE, so với siêu ly tâm, PEG và MISEV2023.
isIndex: false
---
Sắc ký loại trừ kích thước (SEC, size-exclusion chromatography) trên cột Sepharose tách túi ngoại bào (EV, extracellular vesicle) khỏi phần lớn protein hoà tan của huyết tương trong một bước, không cần máy siêu ly tâm (Böing et al., 2014). Bài này hướng dẫn một quy trình thu nhỏ: 90 µl huyết tương pha loãng 1:1, lọc 0,22 µm, cột Sepharose CL-4B 3 ml chạy theo trọng lực, thu 20 phân đoạn 150 µl và kiểm tra bằng SDS-PAGE 10% nhuộm Coomassie Brilliant Blue (CBB) R-250. Phân đoạn 8–12 ứng với khoảng 35–60% thể tích cột, trùng với dải 40–60% của phân đoạn 9–12 giàu EV trong quy trình gốc của Böing et al. (2014). Trên gel, phân đoạn 8–10 không có băng thấy được, còn 11–12 có băng mờ sát giếng. Nếu bạn mới bắt đầu làm EV, đọc xong bạn sẽ biết cách chạy cột, cách đọc gel, và vì sao theo MISEV2023 phân đoạn 8–10 mới chỉ được gọi là "nghèo protein hoà tan, có khả năng giàu EV nhỏ".

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Quy trình: huyết tương → ly tâm 1500 × g rồi 10.000 × g → pha loãng 1:1 với PBS → lọc 0,22 µm → cột Sepharose CL-4B 3 ml → 20 phân đoạn × 150 µl.
- Gel SDS-PAGE 10%/CBB của phân đoạn 8–12: làn 8–10 không có băng rõ, làn 11–12 có băng mờ sát giếng.
- Dải phân đoạn 8–12 (35–60% thể tích cột) là bản thu nhỏ của dải EV trong Böing et al. (2014), nên "EV nằm ở phân đoạn 8–12" là kỳ vọng suy từ quy trình, không phải điều gel đo được.
- Gel trống không có nghĩa là sạch: lipoprotein và protein dưới ngưỡng nhuộm CBB vẫn có thể có mặt.
- Kết luận đúng mực cho phân đoạn 8–10: nghèo protein hoà tan, có khả năng giàu EV nhỏ. Chưa có NTA, TEM hay Western blot nên chưa thể nói đã tách được exosome.

</div>

## 1. Túi ngoại bào là gì và vì sao huyết tương khó tách

### 1.1. EV, exosome và ectosome

Túi ngoại bào là các hạt có màng lipid kép do tế bào giải phóng ra ngoài và không tự nhân lên được. Chúng có trong máu, nước tiểu, nước bọt, dịch não tuỷ, mang theo protein, RNA, DNA, lipid và chất chuyển hoá tới tế bào khác. EV trong máu được quan tâm như nguồn dấu ấn sinh học (biomarker) của bệnh (Karimi et al., 2018).

Hai nhóm thường được nhắc là exosome và ectosome (còn gọi là microvesicle). Exosome hình thành bên trong tế bào: màng endosome lõm vào tạo các túi nhỏ trong lòng thể đa bóng (MVB, multivesicular body), và khi thể đa bóng dung hợp với màng sinh chất, các túi ấy được thả ra ngoài (Hessvik & Llorente, 2018). Ectosome thì nảy chồi trực tiếp từ màng sinh chất. Quá trình sinh tổng hợp được bàn kỹ hơn trong [tiểu luận về hệ protein exosome ung thư gan](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

Sản phẩm của hai cơ chế chồng lấn cả về kích thước lẫn protein bề mặt. Trong tế bào HeLa, CD63 cư trú chủ yếu ở endosome muộn, CD9 ở màng sinh chất, nhưng hai protein đồng định vị tạm thời ở cả hai nơi (Mathieu et al., 2021). Câu "exosome mang CD63, ectosome mang CD9 hoặc CD81" vì thế chỉ nên hiểu là xu hướng, không phải marker phân biệt tuyệt đối.

Đó cũng là lý do Hiệp hội Túi ngoại bào Quốc tế (ISEV) khuyến nghị dùng "EV" làm thuật ngữ chung. MISEV2023 không khuyến khích gọi "exosome" trừ khi chứng minh được nguồn gốc endosome (Welsh et al., 2024). MISEV2018 đề nghị chia theo kích thước thành **EV nhỏ** (ví dụ < 100 nm hoặc < 200 nm) và **EV trung bình/lớn** (> 200 nm); đây là thuật ngữ vận hành, người báo cáo phải nêu khoảng kích thước cụ thể (Théry et al., 2018). Màng lọc 0,22 µm trong quy trình bên dưới loại phần lớn hạt lớn hơn 220 nm, nên sản phẩm thiên về EV nhỏ.

### 1.2. Vì sao huyết tương khó

Huyết tương chứa rất nhiều protein hoà tan, nhiều nhất là albumin và immunoglobulin. Trên gel, chúng lấn át hầu hết mọi thứ khác, như thấy trên [bản đồ điện di hai chiều của huyết tương](/blog/dien-di-hai-chieu-2d-page/).

Lipoprotein là vấn đề khó hơn, vì chúng chồng lấn với EV về kích thước hoặc về tỉ trọng. Theo số liệu Böing et al. (2014) tổng hợp, HDL có đường kính 7–12 nm, LDL 18–23 nm, IDL 23–27 nm, VLDL 27–200 nm và chylomicron 100–2.000 nm (Hình 1). VLDL và chylomicron trùng dải kích thước với EV nhỏ, nên phương pháp tách theo kích thước không loại được chúng. HDL nhỏ hơn nhiều nhưng trùng tỉ trọng với EV, nên gradient tỉ trọng lại không tách được (Böing et al., 2014). Sódar et al. (2016) còn cho thấy LDL "giả dạng" EV cả trong khâu tách lẫn khâu phát hiện. Mỗi cách tách để lọt một nhóm lipoprotein, nên các quy trình sạch nhất thường kết hợp cả hai (mục 6).

![Dải kích thước của lipoprotein và EV trong huyết tương (trục log), với giới hạn loại trừ của Sepharose CL-4B (~42 nm), CL-2B (~75 nm) và màng lọc 0,22 µm](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-1-03ecb405.webp)
*Hình 1. Dải kích thước của lipoprotein và EV trong huyết tương (trục log), với giới hạn loại trừ của Sepharose CL-4B (~42 nm), CL-2B (~75 nm) và màng lọc 0,22 µm. Nguồn số liệu: Böing et al. (2014), Benedikter et al. (2017), Théry et al. (2018); đầu mút ngoài của hai dải EV chỉ có tính minh hoạ.*

### 1.3. Bốn họ phương pháp tách

Có bốn họ phương pháp chính: siêu ly tâm phân đoạn, kết tủa bằng polymer như polyethylene glycol (PEG), lọc hoặc siêu lọc qua màng, và SEC. Theo khảo sát toàn cầu của Gardiner et al. (2016), siêu ly tâm phổ biến nhất (81% người trả lời) và 59% kết hợp nhiều phương pháp. SEC được chọn nhiều vì dễ làm và ít tác động cơ học lên túi. So với ly tâm phân đoạn, SEC không làm EV kết tụ và không bị độ nhớt của huyết tương làm giảm hiệu suất (Böing et al., 2014).

## 2. Quy trình SEC trên cột Sepharose CL-4B 3 ml

```mermaid
flowchart TB
    A[Máu chống đông EDTA hoặc citrate] --> B[Ly tâm 1500 × g, 5 phút]
    B --> C[Ly tâm 10.000 × g, 10 phút]
    C --> D[Pha loãng 1:1 với PBS, lọc 0,22 µm]
    D --> E[Nạp 90 µl lên cột Sepharose CL-4B 3 ml]
    E --> F[Rửa giải bằng PBS, thu 20 phân đoạn × 150 µl]
    F --> G[SDS-PAGE 10%, nhuộm CBB R-250]
    F --> H[Đặc trưng hoá EV: NTA, TEM, Western blot]
```

### 2.1. Nguyên lý

Hạt gel Sepharose là agarose khâu mạng có lỗ xốp quanh co. Hạt chui được vào lỗ phải đi đường dài hơn nên ra muộn; hạt lớn hơn lỗ chỉ đi theo phần dịch giữa các hạt gel, tức thể tích rỗng (V0, void volume), nên ra sớm nhất. Böing et al. (2014) ước tính lỗ Sepharose CL-2B có đường kính khoảng 75 nm: mọi hạt lớn hơn, kể cả lipoprotein lớn, đi theo thể tích rỗng. CL-4B có giới hạn loại trừ nhỏ hơn, khoảng 42 nm (Benedikter et al., 2017).

Kết quả là thứ tự ngược với lọc thông thường: hạt lớn ra trước. EV nằm ở các phân đoạn đầu, còn protein hoà tan và HDL bị giữ lâu hơn. Cùng nguyên lý được dùng trong tinh sạch enzyme, ví dụ [tinh sạch protease từ nọc nhện](/blog/tinh-sach-enzyme/).

### 2.2. Chuẩn bị huyết tương

1. Lấy 3–5 ml máu vào ống chống đông EDTA hoặc citrate.
2. Ly tâm 1500 × g trong 5 phút, thu huyết tương phía trên, bỏ cặn tế bào.
3. Ly tâm 10.000 × g trong 10 phút để loại mảnh tế bào và EV lớn, thu dịch nổi.
4. Pha loãng 45 µl huyết tương với 45 µl PBS 1x, lọc qua màng 0,22 µm.

Böing et al. (2014) khuyến nghị dùng máu lấy lúc đói để giảm chylomicron và VLDL, hai loại lipoprotein lớn sẽ đi cùng EV qua cột. Nên ghi cả thời gian từ lúc lấy máu đến lúc xử lý (mục 7).

### 2.3. Nhồi và cân bằng cột

Lót đáy ống tiêm hoặc cột rỗng bằng một lớp chặn gel để pha tĩnh không trôi ra. Đổ huyền phù Sepharose CL-4B 1 ml mỗi lần, để gel lắng rồi mở van cho dung dịch chảy tới sát mặt gel, lặp lại tới khi đủ 3 ml gel. Cân bằng cột bằng ít nhất hai thể tích cột PBS 1x chạy theo trọng lực.

Ghi lại đường kính, chiều cao lớp gel, tốc độ chảy và nhiệt độ: bốn thông số này quyết định độ phân giải. Để so sánh, cột của Böing et al. (2014) là ống tiêm 10 ml, đường kính 1,6 cm, lớp gel cao 6,2 cm.

**Bảng 1.** Tham số của quy trình thu nhỏ so với Böing et al. (2014)

| Tham số | Quy trình thu nhỏ | Böing et al. (2014) |
|---|---|---|
| Gel | Sepharose CL-4B | Sepharose CL-2B |
| Thể tích gel | 3 ml | 10 ml (1,6 × 6,2 cm) |
| Mẫu | 90 µl huyết tương pha loãng 1:1 | 1,5 ml dịch nổi không tiểu cầu |
| Mẫu / thể tích gel | 3% | 15% |
| Phân đoạn | 20 × 150 µl | 26 × 0,5 ml |
| Phân đoạn / thể tích gel | 5% | 5% |
| Đệm rửa giải | PBS 1x | PBS/0,32% citrate |

### 2.4. Thu phân đoạn

1. Đánh số 20 ống, vạch sẵn mức 150 µl.
2. Nạp mẫu nhẹ nhàng lên mặt gel, hứng dịch chảy ra vào ống 1.
3. Khi mẫu vừa thấm hết vào gel, thêm PBS bằng thể tích mẫu, hứng vào ống 2.
4. Tiếp tục thêm PBS và hứng các phân đoạn 150 µl tới ống 20.

Nếu giữ đúng tỉ lệ của Böing et al. (2014), EV được kỳ vọng ra ở khoảng phân đoạn 8–12 (mục 3.2).

<div class="callout callout-warning">
<p class="callout-title">Lỗi hay gặp khi chạy cột</p>

- **Để mặt gel khô**: không khí lọt vào lớp gel tạo kênh chảy tắt, phá thứ tự rửa giải. Luôn thêm dung dịch kế tiếp ngay khi dung dịch trước vừa thấm hết.
- **Thể tích phân đoạn lệch**: hứng theo vạch kẻ tay, mỗi ống có thể lệch vài chục µl; nếu cùng lệch một chiều, sau 8 phân đoạn dải EV có thể dịch sang phân đoạn bên cạnh. Cân ống trước và sau khi hứng để biết thể tích thật (1 µl dung dịch loãng nặng xấp xỉ 1 mg).

</div>

### 2.5. SDS-PAGE kiểm tra

Trộn 10 µl mỗi phân đoạn với 10 µl đệm mẫu Laemmli 2x có chất khử, nạp lên gel polyacrylamide 10% có SDS và chạy ở 180 V trong đệm TGS 1x. Cố định protein 15 phút, nhuộm CBB R-250 lắc qua đêm, rồi tẩy màu tới khi nền trong và chụp ảnh. Một công thức dung dịch tẩy phổ biến là ethanol 40%, acetic acid băng 10% và nước 50% (theo thể tích), lắc nhẹ khoảng 1–2 giờ (QIAGEN, n.d.). Böing et al. (2014) dùng đúng tỉ lệ 10 µl phân đoạn + 10 µl đệm mẫu khử 2x, nhưng trên gel gradient 8–16% nhuộm Coomassie G-250.

**Bảng đệm.** Thành phần các dung dịch chính (Thermo Fisher Scientific, n.d.)

| Dung dịch | Thành phần (nồng độ dùng) |
|---|---|
| PBS 1x, pH 7,4 | Đẳng trương; công thức 10x thông dụng chứa 80 g NaCl/L, tức khoảng 137 mM NaCl ở 1x |
| Laemmli 2x | 125 mM Tris-HCl pH 6,8, 20% glycerol, 4% SDS, 0,005% bromophenol blue; thêm chất khử (ví dụ DTT) trước khi dùng |
| TGS 1x | 25 mM Tris base, 192 mM glycine, 0,1% SDS, pH 8,3 |

Böing et al. (2014) in thành phần PBS là 12,4 mmol/L Na2HPO4, 2,05 mmol/L NaH2PO4 và NaCl 1,54 mol/L. Con số NaCl này gấp mười lần dung dịch đẳng trương (0,9% NaCl tương đương khoảng 154 mM). Phosphate cũng ở mức 10x: 12,4 mM Na2HPO4 pha loãng mười lần còn 1,24 mM. Nếu dùng công thức này, hãy coi đó là dung dịch gốc 10x và pha loãng trước khi nạp lên cột. Đệm TGS 10x (29 g Tris base, 144 g glycine, 10 g SDS trong 1 L) chứa 1,92 M glycine và 1% SDS, cũng cần pha loãng 10 lần.

### 2.6. Rửa và bảo quản cột

Sau khi thu đủ phân đoạn, rửa cột bằng một thể tích cột PBS để đẩy hết protein còn lại, rồi một thể tích nước khử ion để loại muối, cuối cùng nạp ethanol 20% (3 ml, 1 ml mỗi lần) để chống vi sinh vật. Đậy hai đầu, bảo quản ở 4 °C. Cột rửa kỹ có thể dùng lại; dùng được bao nhiêu lần tuỳ độ sạch của mẫu đã chạy.

## 3. Kết quả: gel SDS-PAGE phân đoạn 8–12

### 3.1. Điều gel cho thấy

Hình 2A là ảnh gel của năm phân đoạn 8–12 từ một lần chạy. Làn 8, 9 và 10 không có băng nào thấy được bằng mắt. Làn 11 và 12 có băng mờ ngay dưới giếng, và vùng màu xanh nhạt phía dưới đậm dần từ trái sang phải.

![(A) Gel SDS-PAGE 10% nhuộm CBB R-250 của phân đoạn 8–12, không có thang chuẩn](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-2-2140cbe3.webp)
*Hình 2. (A) Gel SDS-PAGE 10% nhuộm CBB R-250 của phân đoạn 8–12, không có thang chuẩn. (B) Màu nhuộm dư ở dải sát giếng, tính bằng chênh lệch kênh xanh lam trừ kênh đỏ (B − R) của ảnh, so với dải ngay bên dưới và với vùng giữa gel trong cùng làn.*

Để so sánh khách quan hơn mắt nhìn, màu nhuộm được đo trên ảnh: CBB hấp thụ ánh sáng đỏ, nên chỗ có protein có B − R cao hơn nền. Phần dư ở dải sát giếng của làn 8–10 nằm trong khoảng 7,2–10,1 (so với dải ngay bên dưới) và 13,7–15,3 (so với vùng giữa gel). Làn 11 đạt 13,1 và 17,9, làn 12 đạt 17,3 và 21,7, tức cao hơn trung bình làn 8–10 khoảng 1,2–1,9 lần tuỳ vùng tham chiếu (Hình 2B). Ảnh có độ sáng không đều và các làn không có ranh giới rõ, nên con số chỉ dùng để xếp thứ tự, không dùng để định lượng. Đo mật độ băng nghiêm túc cần ảnh máy soi gel nền đồng đều và phần mềm chuyên dụng, như khi [phân tích ảnh gel 2D bằng Phoretix](/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/).

### 3.2. Phân đoạn 8–12 nằm ở đâu trên cột

Gel năm làn chưa trả lời được EV có thật nằm ở phân đoạn 8–12 không. Việc làm được là tính xem phân đoạn 8–12 ứng với phần nào của thể tích cột, rồi so với cột của Böing et al. (2014). Đoạn code dưới đây tính thể tích rửa giải cộng dồn cho hai kịch bản: mọi phân đoạn đều 150 µl (A), hoặc phân đoạn 1 và 2 bằng thể tích mẫu 90 µl như cách mô tả ở bước 2–3 mục 2.4 (B). Cột 10 ml của Böing et al. (2014) được tính với giả định phân đoạn 1 bắt đầu từ lúc nạp mẫu.

```python
import pandas as pd

def cua_so(kich_thuoc_ml, the_tich_cot_ml, dau, cuoi):
    """Thể tích rửa giải cộng dồn (ml và % thể tích cột) của phân đoạn dau..cuoi."""
    s = pd.Series(kich_thuoc_ml, index=range(1, len(kich_thuoc_ml) + 1))
    het = s.cumsum()                  # thể tích đã chảy ra khi phân đoạn kết thúc
    bat_dau = het - s                 # thể tích lúc phân đoạn bắt đầu
    lo, hi = bat_dau[dau], het[cuoi]
    return round(lo, 2), round(hi, 2), f"{lo / the_tich_cot_ml * 100:.0f}–{hi / the_tich_cot_ml:.0%}"

bang = pd.DataFrame(
    [("3 ml, kịch bản A (mọi phân đoạn 150 µl)", *cua_so([0.15] * 20, 3, 8, 12)),
     ("3 ml, kịch bản B (phân đoạn 1–2 = 90 µl)", *cua_so([0.09, 0.09] + [0.15] * 18, 3, 8, 12)),
     ("Böing et al. (2014), 10 ml, phân đoạn 9–12", *cua_so([0.5] * 26, 10, 9, 12))],
    columns=["Quy trình", "Từ (ml)", "Đến (ml)", "% thể tích cột"])
print(bang.to_string(index=False))
```

**Bảng 2.** Thể tích rửa giải cộng dồn (kết quả của đoạn code; cột đầu ghi thêm dải phân đoạn)

| Quy trình | Từ (ml) | Đến (ml) | % thể tích cột |
|---|---|---|---|
| 3 ml, kịch bản A (mọi phân đoạn 150 µl), phân đoạn 8–12 | 1,05 | 1,80 | 35–60% |
| 3 ml, kịch bản B (phân đoạn 1–2 = 90 µl), phân đoạn 8–12 | 0,93 | 1,68 | 31–56% |
| Böing et al. (2014), 10 ml, phân đoạn 9–12 | 4,00 | 6,00 | 40–60% |

![Dải thu phân đoạn tính theo phần trăm thể tích gel](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-3-2ae85532.webp)
*Hình 3. Dải thu phân đoạn tính theo phần trăm thể tích gel. Tính từ thể tích danh nghĩa, chưa đo thể tích rỗng thật của cột.*

Hai dải gần như trùng nhau, vì tỉ lệ thể tích phân đoạn trên thể tích cột của hai quy trình bằng nhau (150 µl/3 ml và 0,5 ml/10 ml, đều 5%). Quy trình 3 ml là bản thu nhỏ của Böing et al. (2014), nên dải 8–12 là kỳ vọng suy ra từ tỉ lệ, chưa phải điều đã đo. Nếu áp đúng tỉ lệ, phân đoạn 9–12 của cột 3 ml mới tương ứng với 9–12 của cột 10 ml; phân đoạn 8 là một phân đoạn "an toàn" thêm vào phía trước. Kịch bản B dịch cả dải sớm khoảng nửa phân đoạn, nên thể tích hai phân đoạn đầu cần được ghi chính xác. Muốn biết EV ra ở đâu, cần đo thể tích rỗng của chính cột hoặc đo số hạt ở từng phân đoạn.

### 3.3. Điều gel không cho biết

Gel không có thang protein chuẩn, nên không gán được khối lượng phân tử cho băng mờ ở làn 11–12. Gel cũng không có làn huyết tương chưa phân đoạn để so sánh, và không có phân đoạn 1–7 hay 13–20. Với hai làn có protein, chưa thể nói protein tăng dần sau phân đoạn 11 hay đỉnh protein ở đâu.

Giới hạn thứ hai nằm ở thuốc nhuộm. Theo QIAGEN (n.d.), nhuộm Coomassie thường thấy được băng chứa khoảng 50 ng protein, còn nhuộm bạc phát hiện được 2–5 ng mỗi băng. Mỗi giếng chỉ nhận 10 µl của một phân đoạn đã bị pha loãng trên cột. Protein của EV, nếu có, rất có thể nằm dưới ngưỡng CBB. Làn trống vì thế chỉ cho biết phân đoạn đó **ít protein hoà tan**, không cho biết nó có EV hay không.

## 4. Kết quả khớp với các quy trình đã công bố đến đâu

Böing et al. (2014) chạy dịch nổi không tiểu cầu trên CL-2B. Phân đoạn 9–12 chứa nhiều hạt lớn hơn 70 nm và EV có nguồn gốc tiểu cầu nhất, nhưng dưới 5% HDL và dưới 1% protein. HDL tập trung ở phân đoạn 18–20, protein ở 19–21. Hiệu suất thu EV ở phân đoạn 9–12 là 43 ± 23%, làm giàu 8 lần so với HDL và 70 lần so với protein. Trên gel Coomassie, protein xuất hiện với lượng thấp từ phân đoạn 8 hoặc 9 và phần lớn ra từ phân đoạn 15 trở đi. Mẫu chính là dịch tiểu cầu; với huyết tương người, nhóm chỉ ghi kết quả tương tự mà không trình bày số liệu.

Karimi et al. (2018) chạy SEC với huyết tương và huyết thanh người: phần lớn hạt ở phân đoạn 8–12, phần lớn protein huyết tương ở 11–28, marker EV đạt đỉnh ở 7–11 nhưng chính các phân đoạn này cũng chứa lipoprotein. Welton et al. (2015) dùng cột SEC thương mại với huyết tương người khoẻ mạnh: đỉnh CD9, CD81 đi trước đỉnh albumin, chỉ lấy đỉnh này đã loại được hơn 95% protein.

Mẫu hình "làn 8–10 trống, protein bắt đầu xuất hiện ở 11–12" phù hợp với cả ba báo cáo: protein huyết tương bắt đầu ra ở rìa sau của dải EV. Nhưng đó chỉ là phù hợp về hình dạng. Các báo cáo kia đo số hạt và marker, còn dữ liệu ở đây chỉ có một gel nhuộm protein.

## 5. CL-4B hay CL-2B: được gì, mất gì

Böing et al. (2014) dùng CL-2B, lỗ khoảng 75 nm. Quy trình thu nhỏ dùng CL-4B, giới hạn loại trừ khoảng 42 nm (Benedikter et al., 2017). Lỗ nhỏ hơn có hai hệ quả ngược chiều.

**Được.** Böing et al. (2014) cho rằng trên CL-2B, EV nhỏ hơn 75 nm có lẽ nằm lẫn trong các phân đoạn giàu HDL (18–20), và ước tính chỉ khoảng một nửa số EV lớn hơn 75 nm. Nhóm tác giả tự gợi ý Sepharose lỗ nhỏ hơn có thể giữ được EV nhỏ hơn 75 nm ở phần ra sớm, đổi lại nhiễm lipoprotein nhiều hơn. Baranyai et al. (2015) so sánh nhiều loại cột với huyết tương: Sepharose CL-4B và Sephacryl S-400 cho được một phần nhỏ exosome không kèm albumin đáng kể, Sepharose 2B thì không, dù phần lớn exosome vẫn đồng rửa giải với albumin.

**Mất.** Benedikter et al. (2017), nhóm dùng CL-4B cho môi trường nuôi cấy tế bào, tự cảnh báo matrix này có thể kém phân giải EV với HDL khi dùng cho huyết tương. Hiệu suất EV ở phân đoạn sớm của họ là 40%, gần với 43% của CL-2B trong Böing et al. (2014), nhưng hai con số đến từ hai loại mẫu và hai cách đo khác nhau.

Trên cột CL-4B, hệ quả thực tế là phân đoạn 8–10 có thể chứa lẫn VLDL và chylomicron (lớn hơn lỗ gel, đi theo thể tích rỗng), cùng một phần LDL. Lipoprotein có thành phần protein (apolipoprotein), nhưng lượng apolipoprotein trong 10 µl phân đoạn có thể dưới ngưỡng CBB. **Gel trống không có nghĩa là sạch**: SEC đơn thuần không tách hết lipoprotein khỏi EV huyết tương (Karimi et al., 2018; Takov et al., 2019), và LDL có thể bị nhận nhầm là EV (Sódar et al., 2016).

Về băng mờ sát giếng ở làn 11–12: không có thang chuẩn, nên đó có thể là protein khối lượng rất lớn, phức hợp, hoặc vật liệu không vào được gel. Một ứng viên đáng kiểm tra là apolipoprotein B-100 của LDL và VLDL, chuỗi có tiền chất dài 4.563 amino acid, khối lượng khoảng 515 kDa (UniProt Consortium, n.d.), đủ lớn để nằm sát đỉnh gel 10%. Đây chỉ là giả thuyết; Western blot với kháng thể ApoB mới trả lời được.

Tải mẫu cũng khác: 3% thể tích gel, so với 15% ở Böing et al. (2014). Tải thấp giúp phân giải tốt hơn nhưng làm giảm lượng EV tuyệt đối trong mỗi phân đoạn.

## 6. So sánh SEC với siêu ly tâm, kết tủa PEG và lọc màng

**Siêu ly tâm.** Trên huyết tương chuột, Takov et al. (2019) thấy SEC cho nhiều hạt và tín hiệu marker EV nhỏ cao hơn, nhưng chứa nhiều lipoprotein APOB+ và protein không phải EV; siêu ly tâm cho hiệu suất thấp hơn nhưng sạch hơn hẳn. Böing et al. (2014) thêm một nhược điểm của ly tâm lực cao: nguy cơ tạo phức hợp protein và làm EV kết tụ.

**Kết tủa PEG.** Dong et al. (2022) tách EV nhỏ từ huyết tương bệnh nhân ung thư biểu mô tế bào gan bằng thuốc thử kết tủa PEG thương mại, sau đó xác nhận bằng TEM, NTA và Western blot CD63, CD81, TSG101, Calnexin. Sau khi ủ với thuốc thử 30 phút ở 4 °C, EV được thu bằng ly tâm 15.000 × g trong 2 phút. Kết tủa nhanh nhưng kéo theo protein. Gámez-Valero et al. (2016) thấy SEC loại được phần lớn protein hoà tan của huyết tương còn PEG thì không, và chỉ chế phẩm SEC phát hiện được CD9, CD63, CD81. Lobb et al. (2015) cũng thấy kết tủa cho chế phẩm kém sạch nhất, còn SEC tương đương gradient tỉ trọng. Trong 27 protein khác biệt (trên 335 protein nhận dạng) mà Dong et al. (2022) báo cáo, nổi bật là protein bổ thể và đông máu, vốn dồi dào trong huyết tương; chúng nằm trong EV hay chỉ đồng kết tủa là câu hỏi của bài tiếp theo.

**Lọc và siêu lọc màng.** Benedikter et al. (2017) kết hợp siêu lọc với SEC CL-4B để tách EV từ môi trường nuôi cấy. Brennan et al. (2020) so sánh các phương pháp phổ biến, đơn lẻ và kết hợp, trên 200 µl huyết thanh người và kết luận lựa chọn phương pháp ảnh hưởng rõ đến hiệu suất cũng như mức nhiễm lipoprotein và protein.

**Kết hợp.** Karimi et al. (2018) thêm một lớp đệm tỉ trọng (density cushion) vào quy trình SEC, giảm nhiễm lipoprotein khoảng 100 lần và nhận dạng được 1187 protein trong EV huyết tương. Tách theo kích thước rồi theo tỉ trọng, mỗi bước bù chỗ hở của bước kia (mục 1.2).

**Bảng 3.** So sánh các phương pháp tách EV từ huyết tương (chỉ ghi điều nguồn trích dẫn báo cáo)

| Tiêu chí | SEC | Siêu ly tâm | Kết tủa PEG | SEC + đệm tỉ trọng |
|---|---|---|---|---|
| Thiết bị chính | cột gel, trọng lực | máy siêu ly tâm | máy ly tâm thường | máy siêu ly tâm và cột gel |
| Số hạt thu được | cao hơn siêu ly tâm | thấp hơn SEC | – | – |
| Protein hoà tan | loại phần lớn | độ sạch cao hơn SEC | còn nhiều, kém sạch nhất | – |
| Lipoprotein | còn đáng kể (APOB+) | ít hơn SEC | – | giảm ~100 lần |
| Nguồn | Gámez-Valero 2016; Takov 2019 | Takov 2019 | Gámez-Valero 2016; Lobb 2015 | Karimi 2018 |

Nếu mục tiêu là proteomics EV, độ sạch khỏi protein hoà tan quan trọng hơn hiệu suất, vì protein huyết tương đồng tách sẽ lấn át tín hiệu khối phổ. SEC là điểm xuất phát hợp lý; nên cân nhắc thêm một bước tách theo tỉ trọng.

## 7. Đối chiếu MISEV: được phép kết luận gì

MISEV2018 và MISEV2023 yêu cầu báo cáo nguồn mẫu và cách xử lý, quy trình tách, định lượng (số hạt, protein), marker dương và marker âm hoặc chất nhiễm, và ảnh đơn hạt (Théry et al., 2018; Welsh et al., 2024). Cả hai dùng khung năm nhóm protein: nhóm 1–2 (protein màng và protein trong lòng túi) chứng minh có EV, nhóm 3 đánh giá chất nhiễm. Với EV huyết tương, MISEV2018 đề xuất apolipoprotein A1/2, apolipoprotein B và albumin làm marker âm.

**Bảng 4.** Checklist MISEV cho lần chạy

| Yêu cầu | Trạng thái | Phép đo bổ sung |
|---|---|---|
| Nguồn mẫu, chất chống đông, các bước ly tâm | có | – |
| Thời gian từ lấy máu đến xử lý, lúc đói hay không | chưa ghi | ghi vào phiếu mẫu |
| Tham số cột (kích thước, tốc độ chảy) | thiếu một phần | đo và ghi |
| Định lượng số hạt | chưa có | NTA |
| Định lượng protein | chưa có | BCA hoặc Bradford |
| Marker dương nhóm 1–2 | chưa có | Western blot CD63, CD81, TSG101 |
| Marker âm/chất nhiễm | chưa có | Western blot ApoA1, ApoB, albumin |
| Ảnh đơn hạt | chưa có | TEM nhuộm âm |
| Lặp lại | chưa (n = 1) | lặp lại nhiều lần chạy |

Phần lớn mục còn "chưa có". Câu kết luận đúng mực vì thế là: phân đoạn 8–10 **nghèo protein hoà tan, có khả năng giàu EV nhỏ**. Chưa thể nói "đã tách được exosome", thậm chí "đã tách được EV", vì chưa phép đo nào cho thấy túi có mặt. Cách gọi này vẫn cho biết cột hoạt động đúng mô hình ở phía protein, và chỉ rõ phép đo nào còn thiếu.

## 8. Nếu làm lại: các thí nghiệm kiểm chứng

<div class="callout callout-example">
<p class="callout-title">Nếu làm lại</p>

1. Chạy gel cả 20 phân đoạn, kèm thang chuẩn và một làn huyết tương chưa phân đoạn, như Böing et al. (2014) đã nạp mẫu ban đầu bên cạnh các phân đoạn; đo protein từng phân đoạn bằng BCA hoặc Bradford để vẽ đường rửa giải.
2. Đo NTA từng phân đoạn để thấy đỉnh hạt (Böing et al., 2014; Karimi et al., 2018).
3. Chụp TEM nhuộm âm phân đoạn ở đỉnh hạt (Böing et al., 2014).
4. Western blot CD63, CD81, TSG101 (dương) và Calnexin (âm) như Dong et al. (2022); thêm ApoB, ApoA1 để đo lipoprotein (Karimi et al., 2018; Takov et al., 2019).
5. Chạy song song CL-2B và CL-4B trên cùng một mẫu.
6. Lấy máu lúc đói (Böing et al., 2014).

</div>

Danh sách đi từ rẻ đến đắt: bước 1 chỉ cần thêm gel và thuốc thử đo protein; bước 2–4 cần thiết bị chuyên dụng và là các phép đo MISEV đòi hỏi.

Cột Sepharose 3 ml tự nhồi chạy theo trọng lực, không cần máy siêu ly tâm, nên hợp với phòng thí nghiệm giảng dạy. Gel của phân đoạn 8–12 phù hợp với mô hình tách EV khỏi protein hoà tan; muốn đi xa hơn, hãy bắt đầu từ bước 1 của danh sách trên, rồi lần lượt lấp các ô "chưa có" trong Bảng 4. Bài tiếp theo của series đi từ tách sang đọc proteome EV huyết tương trong ung thư gan, dựa trên [tiểu luận exosome ung thư gan](/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 9. Câu hỏi thường gặp

**SEC hay siêu ly tâm tốt hơn?** SEC cho nhiều hạt hơn, siêu ly tâm sạch hơn (Takov et al., 2019); chọn theo mục tiêu phân tích sau đó.

**Phân đoạn nào chứa EV?** Với cột Sepharose tự nhồi theo tỉ lệ của Böing et al. (2014), EV được kỳ vọng ở khoảng 35–60% thể tích cột. Cột của bạn có thể khác; chỉ NTA hoặc marker ở từng phân đoạn mới xác định được.

**Nên chọn Sepharose CL-2B hay CL-4B?** CL-2B (~75 nm) tách lipoprotein nhỏ tốt hơn nhưng để lọt EV nhỏ vào vùng HDL; CL-4B (~42 nm) giữ được EV nhỏ hơn ở phần ra sớm nhưng có thể kém tách với HDL trong huyết tương (Benedikter et al., 2017; Böing et al., 2014).

**Gel trống có nghĩa là chế phẩm sạch?** Không. CBB chỉ thấy băng chứa khoảng 50 ng protein trở lên (QIAGEN, n.d.), và lipoprotein có thể đồng rửa giải với EV (Karimi et al., 2018).

## Tài liệu tham khảo

Baranyai, T., Herczeg, K., Onódi, Z., Voszka, I., Módos, K., Marton, N., Nagy, G., Mäger, I., Wood, M. J., El Andaloussi, S., Pálinkás, Z., Kumar, V., Nagy, P., Kittel, Á., Buzás, E. I., Ferdinandy, P., & Giricz, Z. (2015). Isolation of exosomes from blood plasma: Qualitative and quantitative comparison of ultracentrifugation and size exclusion chromatography methods. *PLoS ONE, 10*(12), e0145686. https://doi.org/10.1371/journal.pone.0145686

Benedikter, B. J., Bouwman, F. G., Vajen, T., Heinzmann, A. C. A., Grauls, G., Mariman, E. C., Wouters, E. F. M., Savelkoul, P. H., Lopez-Iglesias, C., Koenen, R. R., Rohde, G. G. U., & Stassen, F. R. M. (2017). Ultrafiltration combined with size exclusion chromatography efficiently isolates extracellular vesicles from cell culture media for compositional and functional studies. *Scientific Reports, 7*(1), 15297. https://doi.org/10.1038/s41598-017-15717-7

Böing, A. N., van der Pol, E., Grootemaat, A. E., Coumans, F. A. W., Sturk, A., & Nieuwland, R. (2014). Single-step isolation of extracellular vesicles by size-exclusion chromatography. *Journal of Extracellular Vesicles, 3*, 23430. https://doi.org/10.3402/jev.v3.23430

Brennan, K., Martin, K., FitzGerald, S. P., O'Sullivan, J., Wu, Y., Blanco, A., Richardson, C., & Mc Gee, M. M. (2020). A comparison of methods for the isolation and separation of extracellular vesicles from protein and lipid particles in human serum. *Scientific Reports, 10*(1), 1039. https://doi.org/10.1038/s41598-020-57497-7

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Gámez-Valero, A., Monguió-Tortajada, M., Carreras-Planella, L., Franquesa, M., Beyer, K., & Borràs, F. E. (2016). Size-exclusion chromatography-based isolation minimally alters extracellular vesicles' characteristics compared to precipitating agents. *Scientific Reports, 6*, 33641. https://doi.org/10.1038/srep33641

Gardiner, C., Di Vizio, D., Sahoo, S., Théry, C., Witwer, K. W., Wauben, M., & Hill, A. F. (2016). Techniques used for the isolation and characterization of extracellular vesicles: Results of a worldwide survey. *Journal of Extracellular Vesicles, 5*, 32945. https://doi.org/10.3402/jev.v5.32945

Hessvik, N. P., & Llorente, A. (2018). Current knowledge on exosome biogenesis and release. *Cellular and Molecular Life Sciences, 75*(2), 193–208. https://doi.org/10.1007/s00018-017-2595-9

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Lobb, R. J., Becker, M., Wen Wen, S., Wong, C. S. F., Wiegmans, A. P., Leimgruber, A., & Möller, A. (2015). Optimized exosome isolation protocol for cell culture supernatant and human plasma. *Journal of Extracellular Vesicles, 4*, 27031. https://doi.org/10.3402/jev.v4.27031

Mathieu, M., Névo, N., Jouve, M., Valenzuela, J. I., Maurin, M., Verweij, F. J., Palmulli, R., Lankar, D., Dingli, F., Loew, D., Rubinstein, E., Boncompain, G., Perez, F., & Théry, C. (2021). Specificities of exosome versus small ectosome secretion revealed by live intracellular tracking of CD63 and CD9. *Nature Communications, 12*(1), 4389. https://doi.org/10.1038/s41467-021-24384-2

QIAGEN. (n.d.). *Visualization of proteins in SDS-PAGE gels*. Truy cập ngày 25/12/2026, từ https://www.qiagen.com/kr/knowledge-and-support/knowledge-hub/bench-guide/protein/protein-analysis/visualization-of-proteins-in-sds-page-gels

Sódar, B. W., Kittel, Á., Pálóczi, K., Vukman, K. V., Osteikoetxea, X., Szabó-Taylor, K., Németh, A., Sperlágh, B., Baranyai, T., Giricz, Z., Wiener, Z., Turiák, L., Drahos, L., Pállinger, É., Vékey, K., Ferdinandy, P., Falus, A., & Buzás, E. I. (2016). Low-density lipoprotein mimics blood plasma-derived exosomes and microvesicles during isolation and detection. *Scientific Reports, 6*, 24316. https://doi.org/10.1038/srep24316

Takov, K., Yellon, D. M., & Davidson, S. M. (2019). Comparison of small extracellular vesicles isolated from plasma by ultracentrifugation or size-exclusion chromatography: Yield, purity and functional potential. *Journal of Extracellular Vesicles, 8*(1), 1560809. https://doi.org/10.1080/20013078.2018.1560809

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Thermo Fisher Scientific. (n.d.). *Protein electrophoresis and western blot recipes* [PDF]. Truy cập ngày 25/12/2026, từ https://documents.thermofisher.com/TFS-Assets/BID/Reference-Materials/protein-electrophoresis-western-blot-recipes-protocol.pdf

UniProt Consortium. (n.d.). *P04114 · APOB_HUMAN: Apolipoprotein B-100*. UniProtKB. Truy cập ngày 25/12/2026, từ https://www.uniprot.org/uniprotkb/P04114/entry

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Welton, J. L., Webber, J. P., Botos, L.-A., Jones, M., & Clayton, A. (2015). Ready-made chromatography columns for extracellular vesicle isolation from plasma. *Journal of Extracellular Vesicles, 4*, 27269. https://doi.org/10.3402/jev.v4.27269
