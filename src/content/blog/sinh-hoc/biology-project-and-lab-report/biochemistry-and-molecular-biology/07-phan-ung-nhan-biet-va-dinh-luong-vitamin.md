---
title: 'Định lượng vitamin C trong thìa là bằng chuẩn độ iodine: tính lại và đối chiếu'
type: article
tags:
  - article
  - biology
  - biochemistry
  - vitamin-c
  - analytical-chemistry
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 07 - Phản ứng nhận biết và
  định lượng vitamin.md
url: /blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 7
translationUrl: /en/blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/
translationTitle: >-
  Measuring Vitamin C in Dill by Iodine Titration: A Recalculation and
  Comparison
description: >-
  Công thức chuẩn độ iodine định lượng vitamin C, hằng số 0,88 mg/ml, đối chiếu
  thìa là với USDA, nguồn sai số và phản ứng riboflavin, vitamin D.
isIndex: false
---
Chuẩn độ iodine định lượng ascorbic acid (vitamin C) dựa trên một phản ứng đơn giản: ascorbic acid nhường hai electron cho I₂, và khi ascorbate đã hết, iodine dư gặp hồ tinh bột thì cho màu xanh. Với dung dịch I₂ 0,01 N, mỗi ml ứng với 0,88 mg ascorbic acid; chiết 5 g mẫu thành 50 ml rồi chuẩn 20 ml thì hàm lượng tính bằng mg/100 g đúng bằng 44 nhân số ml iodine tiêu tốn. Trong một bộ số liệu thực hành của năm nhóm, lá thìa là cho 101–185 mg/100 g, cao hơn giá trị 85 mg/100 g của dill tươi trong USDA FoodData Central 1,2–2,2 lần, còn thân chỉ khoảng 40 mg/100 g. Nếu bạn đang viết báo cáo thực hành vitamin, bài này đi qua cách dựng công thức, cách đối chiếu với dữ liệu tham chiếu, lý do chưa thể kết luận lá già nhiều vitamin C hơn lá non, và cách đọc hai phản ứng định tính đi kèm của riboflavin và vitamin D.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- 1 ml I₂ 0,01 N ứng với khoảng 0,88 mg ascorbic acid (M = 176,12 g/mol, hai electron mỗi phân tử).
- Với 5 g mẫu, 50 ml dịch chiết và 20 ml đem chuẩn: X (mg/100 g) = 44 × V (ml).
- Lá thìa là 101–185 mg/100 g, thân 40 mg/100 g; USDA ghi 85 mg/100 g cho dill tươi.
- Hai mẫu lá non chênh nhau 1,74 lần, nên chưa phân biệt được lá già với lá non. Thân thấp hơn lá là kết luận chắc hơn.
- Chuẩn độ iodine đo mọi chất khử được iodine trong dịch chiết, không riêng ascorbic acid; HPLC chọn lọc hơn.

</div>

## 1. Chuẩn độ iodine định lượng vitamin C như thế nào

### 1.1. Ascorbic acid: một chất khử hai electron

Ascorbic acid (C₆H₈O₆) bị oxy hoá qua gốc monodehydroascorbate thành dehydroascorbic acid (DHA). Các vai trò sinh học của nó đều xuất phát từ khả năng nhường electron này: dập gốc tự do, và khử sắt về Fe²⁺ để giữ trung tâm phản ứng của các 2-oxoglutarate-dependent dioxygenase (2-ODD) (Smirnoff, 2018). Thực vật và protist quang hợp có thêm họ enzyme ascorbate peroxidase (APX). Enzyme này dùng ascorbate để loại H₂O₂ sinh ra từ chuỗi chuyền điện tử quang hợp và từ quang hô hấp. Người và một số nhóm động vật khác, trong đó có linh trưởng, không tổng hợp được ascorbate vì không còn gulonolactone oxidase hoạt động, nên vitamin C phải đến từ thức ăn (Smirnoff, 2018).

Lượng vitamin C trong rau quả thay đổi nhiều. Lee và Kader (2000) tổng hợp các yếu tố ảnh hưởng: giống, khí hậu và kỹ thuật canh tác trước thu hoạch, độ chín, cách thu hoạch và cách xử lý sau thu hoạch. Cường độ ánh sáng trong mùa trồng càng cao thì vitamin C trong mô càng nhiều. Bón nhiều đạm thường làm giảm vitamin C. Rau bị mất nước sau thu hoạch thì mất vitamin C nhanh, rau ăn lá càng rõ.

### 1.2. Phản ứng chuẩn độ và chỉ thị tinh bột

Trong môi trường acid, ascorbic acid khử I₂ thành I⁻:

$$\mathrm{C_6H_8O_6 + I_2 \rightarrow C_6H_6O_6 + 2\,I^- + 2\,H^+}$$

Chừng nào bình chuẩn còn ascorbate, mỗi giọt iodine nhỏ vào đều bị khử ngay và dung dịch không đổi màu. Khi ascorbate hết, I₂ dư (dưới dạng I₃⁻ trong dung dịch có I⁻) chui vào lòng xoắn amylose của hồ tinh bột, tạo phức màu xanh. Đó là điểm cuối. Cơ chế màu của phức iodine – amylose có ở bài [phản ứng định tính polysaccharide](/blog/cac-phan-ung-dinh-tinh-polysaccharide/). Môi trường acid còn giúp giữ mẫu, vì ascorbate kém bền hơn khi pH tăng (Nováková et al., 2008).

```mermaid
flowchart TB
    A["Mẫu thìa là 5 g + HCl 5%"] --> B["Nghiền, định mức 50 ml, lọc"]
    B --> C["Lấy 20 ml dịch lọc + 10 giọt tinh bột 1%"]
    C --> D["Nhỏ I₂ từ buret: ascorbate + I₂ → DHA + 2 I⁻"]
    D --> E{"Còn ascorbate?"}
    E -- "còn" --> D
    E -- "hết" --> F["I₂ dư + amylose → màu xanh: ghi V"]
```

### 1.3. Hằng số 0,00088 và công thức X

Công thức dùng trong quy trình là:

$$X(\%) = \frac{V \cdot V_1 \cdot 0{,}00088 \cdot 100}{V_2 \cdot a}$$

trong đó V là số ml I₂ 0,01 N tiêu tốn, V₁ là tổng thể tích dịch chiết (50 ml), V₂ là thể tích đem chuẩn (20 ml), a là khối lượng mẫu (5 g).

Hằng số 0,00088 tính được từ khối lượng mol. Ascorbic acid có M = 176,12 g/mol (National Center for Biotechnology Information [NCBI], n.d.). Mỗi phân tử nhường 2 electron, nên đương lượng gam là 176,12 / 2 = 88,06 g. Dung dịch 0,01 N chứa 0,01 đương lượng trong 1 lít, tức 0,01 mili-đương lượng trong 1 ml. Lượng đó ứng với 0,8806 mg ascorbic acid, làm tròn thành 0,00088 g/ml.

<div class="callout callout-example">
<p class="callout-title">Từ công thức đến "44 × V"</p>

Lượng mẫu thực sự nằm trong bình chuẩn là 5 g × 20/50 = 2 g. Thay V₁ = 50, V₂ = 20, a = 5: X(%) = V × 50 × 0,00088 × 100 / (20 × 5) = 0,044 × V. Đổi sang mg/100 g (nhân 1000): X = 44 × V. Một phép chuẩn tốn 3 ml iodine nghĩa là 132 mg ascorbic acid trong 100 g mẫu tươi.

</div>

<div class="callout callout-warning">
<p class="callout-title">Nhầm N với M</p>

I₂ nhận 2 electron (I₂ + 2e⁻ → 2 I⁻), nên dung dịch 0,01 N chỉ là 0,005 M. Pha I₂ 0,01 M (tức 0,02 N) mà vẫn dùng hằng số 0,00088 thì kết quả thấp đi một nửa; hằng số đúng cho dung dịch đó là 0,00176 g/ml.

</div>

Hằng số chỉ đúng khi nồng độ iodine thật sự là 0,01 N. Dung dịch loãng hơn thì phải tốn nhiều ml hơn cho cùng một lượng ascorbate, và X bị đẩy lên đúng theo tỷ lệ đó. I₂ dễ bay hơi, nên dung dịch iodine dùng để định lượng thường được chuẩn lại trước mỗi lần dùng.

## 2. Bộ số liệu và cách phân tích lại

### 2.1. Quy trình

Bộ số liệu đến từ một buổi thực hành hoá sinh, trong đó năm nhóm sinh viên cùng định lượng vitamin C ở ba bộ phận của cây thìa là (*Anethum graveolens*, họ Apiaceae): hai nhóm đo lá non, hai nhóm đo lá già, một nhóm đo thân. Mỗi nhóm nghiền 5 g mẫu với 5 ml HCl 5 %, thêm nước cất, định mức 50 ml, lọc, lấy 20 ml dịch lọc, thêm 10 giọt hồ tinh bột 1 % rồi chuẩn bằng dung dịch iodine đến khi xuất hiện màu xanh. Mỗi nhóm chuẩn một lần.

Cùng buổi có hai phép thử định tính. Phép thử vitamin D gồm 4 giọt dầu cá, 1 ml chloroform và 3 giọt aniline, lắc rồi đun sôi 30 giây. Phép thử riboflavin gồm 1 ml riboflavin 0,015 % (giữ trong chai tối), 10 giọt HCl đặc và một viên kẽm; màu được quan sát theo thời gian.

### 2.2. Thông tin còn thiếu

Bộ số liệu chỉ có thể tích iodine. Không có nồng độ đã chuẩn lại của dung dịch iodine (0,01 N chỉ là giả định nằm sẵn trong hằng số), vạch chia buret, thời gian từ lúc nghiền đến lúc chuẩn, khối lượng thật của mẫu thân (bài giả định 5 g như mẫu lá), mẫu trắng hay lần lặp. "Lá non" và "lá già" cũng không có tiêu chí ghi lại; giống, nguồn và tuổi bó thìa là đều không rõ. Vì vậy mọi phép tính dưới đây đều có điều kiện: chúng đúng nếu các giả định đúng.

### 2.3. Dữ liệu tham chiếu

USDA FoodData Central, bộ SR Legacy, mục "Dill weed, fresh" (FDC ID 172233) ghi 85,0 mg vitamin C và 85,95 g nước trong 100 g dill tươi (U.S. Department of Agriculture, Agricultural Research Service [USDA ARS], n.d.). Đây là giá trị trung bình của một loại thực phẩm, không phải mức mà bó thìa là nào cũng phải đạt. Lệch khỏi con số này không chứng minh phép đo sai.

Nguồn thứ hai là dill dạng rau mầm (microgreen): khoảng 151 mg total ascorbic acid trong 100 g tươi, chiết bằng TCA 6 %, n = 3, đo bằng phương pháp quang phổ của Kampfenkel và cộng sự (Giordano et al., 2022; Kampfenkel et al., 1995). Rau mầm là cây non vài tuần tuổi, khác lá thìa là bán ngoài chợ, và phương pháp này đo cả DHA. Hai nguồn cho một khoảng tham chiếu, không cho một con số "đúng".

### 2.4. Phân tích lại

Phân tích có bốn bước. Bước một: tính lại X và quy ra mg/100 g cho cả năm nhóm (mã ở phụ lục). Bước hai: tính thể tích kỳ vọng. Nếu mẫu có đúng 85 mg/100 g, 2 g mẫu trong bình chứa 1,7 mg ascorbic acid và cần 1,7 / 0,88 = 1,93 ml I₂ 0,01 N. Bước ba: ước lượng sai số đọc buret, giả định ± 0,05 ml mỗi lần đọc (nửa vạch 0,1 ml) và hai lần đọc mỗi phép chuẩn; cách làm giống phần lan truyền sai số trong bài [các chỉ số của lipid](/blog/xac-dinh-mot-so-chi-so-cua-lipid/). Bước bốn: so sánh các bộ phận bằng biểu đồ điểm và khoảng giá trị, không dùng p-value. Với n = 2 mỗi loại lá, kiểm định t gần như không có sức mạnh thống kê (xem [đặc trưng thống kê mẫu và ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)).

Kết quả được đánh giá theo các chỉ tiêu quen thuộc của phép đo hoá sinh: độ chụm (precision), độ đúng (accuracy), giới hạn phát hiện (detection limit) và độ đặc hiệu phân tích (analytical specificity), tức mức độ phép đo chỉ phản ứng với chất cần đo (Hofmann & Clokie, 2018).

## 3. Kết quả

### 3.1. Vitamin C tính lại

**Bảng 1.** Vitamin C tính lại từ thể tích iodine (giả định I₂ 0,01 N, mẫu 5 g)

| Nhóm | Bộ phận | V (ml) | X (%) | mg/100 g tươi | So với USDA (85) |
|---|---|---|---|---|---|
| 1 | Lá non | 4,0 | 0,1760 | 176,0 | 2,07 lần |
| 2 | Lá già | 4,2 | 0,1848 | 184,8 | 2,17 lần |
| 3 | Lá non | 2,3 | 0,1012 | 101,2 | 1,19 lần |
| 4 | Lá già | 3,8 | 0,1672 | 167,2 | 1,97 lần |
| 5 | Thân | 0,9 | 0,0396 | 39,6 | 0,47 lần |

Bốn mẫu lá tốn 2,3–4,2 ml iodine, nhiều hơn mức kỳ vọng 1,93 ml. Quy ra hàm lượng, lá nằm trong khoảng 101–185 mg/100 g, cao hơn USDA 1,19–2,17 lần và nằm quanh giá trị khoảng 151 mg/100 g của dill rau mầm (Hình 1). Thân chỉ bằng 0,47 lần USDA.

![Hàm lượng ascorbic acid tính từ chuẩn độ iodine theo bộ phận cây](/vault-assets/bv-07-phan-ung-nhan-biet-va-inh-luong-vitam-1-36b3ded5.webp)
*Hình 1. Hàm lượng ascorbic acid tính từ chuẩn độ iodine theo bộ phận cây. Đường đứt: USDA FDC cho dill tươi (85 mg/100 g); dải xanh: dill rau mầm khoảng 151 mg/100 g, đo bằng phương pháp khác (Giordano et al., 2022).*

### 3.2. Biến thiên giữa nhóm và sai số đọc buret

Hai mẫu lá già cho 167,2 và 184,8 mg/100 g, chênh 10 %. Hai mẫu lá non cho 101,2 và 176,0, chênh tới 1,74 lần. Trung bình lá già là 176,0, lá non 138,6. Nhưng khoảng của lá non trùm lên khoảng của lá già: độ phân tán ngay trong nhóm lá non lớn hơn khoảng cách giữa hai trung bình.

Sai số đọc buret không giải thích được độ chênh này. Với ± 0,05 ml mỗi lần đọc, sai số cực đại của một phép chuẩn là ± 0,1 ml; nếu coi sai số đọc phân bố chữ nhật, độ không đảm bảo chuẩn là 0,041 ml. Tính theo phần trăm, sai số cực đại là 2,4 % với V = 4,2 ml, 4,3 % với 2,3 ml và 11 % với 0,9 ml (Hình 2). Khoảng chênh 1,7 ml giữa hai mẫu lá non gấp 17 lần sai số cực đại. Phần chênh vì thế phải đến từ mẫu hoặc thao tác (thời gian chờ, cách nhận điểm cuối), không phải từ việc đọc vạch.

![Sai số tương đối do đọc buret theo thể tích chuẩn độ, giả định ± 0,05 ml mỗi lần đọc](/vault-assets/bv-07-phan-ung-nhan-biet-va-inh-luong-vitam-2-953e82b6.webp)
*Hình 2. Sai số tương đối do đọc buret theo thể tích chuẩn độ, giả định ± 0,05 ml mỗi lần đọc. Điểm đỏ: năm phép chuẩn.*

Hình 2 cũng cho thấy mẫu thân rơi vào đoạn đường cong dốc. Với 39,6 mg/100 g, tăng mẫu thân lên 15 g (giữ 50 ml dịch chiết và 20 ml đem chuẩn) sẽ cho V khoảng 2,7 ml, và sai số cực đại còn khoảng 3,7 %.

Một phép tính ngược cho thấy kết quả nhạy với nồng độ iodine đến đâu. Để các mẫu lá khớp đúng 85 mg/100 g, dung dịch iodine phải có nồng độ thật khoảng 0,0046–0,0084 N, tức loãng hơn nhãn 16–54 %. Phép tính này không chứng minh iodine đã loãng. Nó chỉ cho thấy một sai lệch nồng độ cỡ đó là đủ để giải thích toàn bộ khoảng cách với USDA.

### 3.3. Riboflavin với Zn/HCl

Khi thả viên kẽm vào dung dịch riboflavin đã acid hoá bằng HCl đặc, khí H₂ sủi lên quanh viên kẽm. Màu dung dịch đổi dần: vàng lúc đầu, lục nhạt sau khoảng 15 giây, hồng nhạt sau khoảng 1 phút, gần như mất màu sau khoảng 2 phút. Để yên một lúc, dung dịch vàng trở lại. Đây là quan sát bằng mắt, không đo quang, nên tên màu chỉ có giá trị mô tả.

### 3.4. Vitamin D với aniline

Sau khi đun, phần dung dịch ở đáy ống có màu đỏ nâu. Phép thử không có ống đối chứng: không có ống dầu thực vật không chứa vitamin D, cũng không có ống chloroform và aniline không có dầu.

## 4. Thảo luận

### 4.1. Vì sao lá cao hơn USDA

Bảng 2 xếp các nguyên nhân có thể theo chiều tác động lên X. Có nguồn đẩy lên, có nguồn kéo xuống, nên một kết quả trông hợp lý vẫn có thể là tổng của hai sai số ngược chiều.

**Bảng 2.** Các nguồn sai lệch và chiều tác động

| Nguồn | Chiều tác động lên X | Cách kiểm |
|---|---|---|
| Biến thiên sinh học: giống, ánh sáng, mùa, độ chín, bảo quản (Lee & Kader, 2000) | tăng hoặc giảm | lấy mẫu từ nhiều bó, ghi nguồn và ngày |
| Iodine loãng hơn 0,01 N | tăng | chuẩn lại iodine bằng Na₂S₂O₃ chuẩn hoặc ascorbic acid tinh khiết |
| Chất khử khác trong dịch chiết (polyphenol) | tăng | chia dịch lọc, phá ascorbate ở một phần rồi chuẩn lại |
| Điểm cuối khó thấy trên nền xanh lục | tăng (chuẩn quá) | chuẩn mẫu thêm chuẩn; dùng điểm cuối điện thế |
| Ascorbate bị oxy hoá khi nghiền, lọc | giảm | chuẩn ngay; giữ lạnh; acid hoá |
| Chuẩn độ không đo DHA | giảm so với "total ascorbic acid" | khử DHA trước khi đo, hoặc dùng HPLC |

Biến thiên sinh học là lời giải thích hợp lý nhưng chưa kiểm được: thìa là bán ở chợ Việt Nam có thể khác mẫu của USDA về giống, ánh sáng, phân đạm và thời gian từ ruộng tới bàn thí nghiệm (Lee & Kader, 2000). Nồng độ iodine là nghi vấn dễ kiểm nhất; như phép tính ở mục 3.2 cho thấy, một lần chuẩn lại iodine trong buổi là đủ để loại hoặc xác nhận nó.

Chất khử khác là chuyện độ đặc hiệu. Nováková và cộng sự (2008) ghi nhận HPLC được ưa dùng vì chọn lọc hơn các phương pháp quang phổ, chuẩn độ hay enzyme. Dịch chiết dill chứa nhiều polyphenol; trong 18 chất định lượng bằng HPLC, chlorogenic acid có hàm lượng cao nhất, 22526,51 μg/mL (Mashraqi, 2023). Nếu các chất này khử được iodine trong điều kiện chuẩn thì X bị nâng lên. Chưa có nguồn nào định lượng mức nhiễu này, và dung môi chiết trong nghiên cứu kia khác HCl 5 %, nên đây vẫn là giả thuyết.

Điểm cuối cũng đáng ngờ. Màu xanh của phức iodine – tinh bột phải được nhận ra trên nền xanh lục của chlorophyll, trong dịch lọc đục, nên người chuẩn dễ chờ màu đậm hơn mức cần. Đây là suy luận từ thao tác, chưa có nguồn đo. Cách kiểm đơn giản là thêm một lượng ascorbic acid biết trước vào một phần dịch lọc rồi xem thu hồi được bao nhiêu.

Ở chiều ngược lại, ascorbate và DHA kém bền trong dung dịch nước. Ánh sáng, nhiệt độ cao, pH tăng, O₂ và ion kim loại đều làm chúng phân huỷ nhanh hơn (Nováková et al., 2008). Các quy trình HPLC vì vậy thường đông lạnh và acid hoá mẫu ngay (Spínola et al., 2014). HCl 5 % hạ pH và làm chậm oxy hoá, nhưng chưa tìm được nguồn so sánh trực tiếp nó với metaphosphoric acid hay TCA. Chuẩn độ cũng chỉ đo dạng khử, còn "total ascorbic acid" có thể gồm cả DHA, nên hai con số chưa chắc cùng một đại lượng.

### 4.2. Iodine, DCPIP và HPLC

**Bảng 3.** So sánh ba nhóm phương pháp

| | Chuẩn độ iodine | Chuẩn độ DCPIP | HPLC |
|---|---|---|---|
| Nguyên lý | I₂ oxy hoá ascorbate; tinh bột báo I₂ dư | ascorbate khử thuốc nhuộm 2,6-dichloroindophenol thành không màu; thuốc nhuộm dư cho màu hồng trong acid | tách ascorbate khỏi chất khác trên cột, đo UV hoặc điện hoá |
| Đo DHA | không | không | có, sau bước khử DHA |
| Độ chọn lọc | thấp: mọi chất khử được iodine đều được tính | thấp: vẫn là phản ứng oxy hoá – khử | cao (Nováková et al., 2008) |
| Mẫu có màu | khó thấy điểm cuối | khó thấy điểm cuối | không phụ thuộc điểm cuối bằng mắt |

DCPIP là phương pháp chuẩn độ chính thức AOAC 967.21 cho nước quả (Nielsen, 2017), và nó cũng dựa vào màu. Spínola và cộng sự (2013) so sánh trực tiếp UHPLC-PDA với chuẩn độ iodometric trên rau quả ở đảo Madeira. Cả hai đều đo được L-ascorbic acid, nhưng UHPLC được ưu tiên vì chọn lọc, nhanh và chính xác hơn. Cũng trong nghiên cứu đó, dịch chiết bền ít nhất 24 giờ ở 4 °C và 4 tuần khi trữ ở −80 °C. Một tổng quan về thẩm định các phương pháp HPLC đo vitamin C trong thực phẩm cho thấy độ thu hồi thường đạt 81–109 % (Spínola et al., 2014). Phương pháp quang phổ của Kampfenkel và cộng sự (1995), dùng trong nghiên cứu dill rau mầm, đo cả ascorbate lẫn DHA trong mô thực vật (Giordano et al., 2022).

Với lớp thực hành, chuẩn độ iodine vẫn đáng dùng: rẻ, và cho thấy rõ hoá học lượng pháp. Chỉ cách đọc kết quả cần đổi. Cho tới khi có đối chứng hoặc một phương pháp chọn lọc hơn xác nhận, con số nên được gọi là "chất khử iodine tính theo ascorbic acid".

### 4.3. Lá già, lá non và thân

Dữ liệu chỉ ủng hộ một kết luận yếu: thân thấp hơn lá. Khoảng cách 2,5–4,7 lần lớn hơn nhiều so với mọi sai số đọc, nhưng cũng chỉ có một mẫu thân. Giữa lá già và lá non thì không rút ra được kết luận nào.

Cũng không có cơ sở để coi mẫu lá non 176,0 là "sai" còn mẫu 101,2 là "đúng": cả hai đi qua cùng quy trình, và không phép kiểm nào (mẫu trắng, lặp, thu hồi) phân biệt được chúng. Loại một điểm chỉ vì nó không khớp giả thuyết là biến dữ liệu yếu thành kết luận sai.

Về sinh học, lá là mô quang hợp, nơi APX dùng ascorbate để loại H₂O₂ (Smirnoff, 2018), và ánh sáng mạnh làm tăng vitamin C trong mô (Lee & Kader, 2000). Điều đó khớp với việc thân thấp hơn lá. Còn giữa lá già và lá non thì nó không cho dự đoán rõ, và chưa tìm được nghiên cứu nào so sánh trực tiếp tuổi lá ở dill. Thiết kế để trả lời câu hỏi này có trong hộp "Làm lại thế nào" ở mục 5.

### 4.4. Riboflavin: một electron, hai electron

Flavin nhận được một hoặc hai electron. Nhờ vậy FMN và FAD làm cầu nối giữa phản ứng oxy hoá hai electron của phần lớn cơ chất hữu cơ và các bước chuyển một electron của chuỗi hô hấp (Massey, 2000). Dạng oxy hoá có màu vàng. Dạng khử hoàn toàn (leucoflavin, dihydroflavin) gần như không màu. Dạng mới nhận một electron là semiquinone, một gốc tự do có màu riêng.

```mermaid
flowchart TB
    A["Riboflavin oxy hoá (vàng)"] -->|"+1 e⁻, +H⁺"| B["Semiquinone (đỏ trong acid mạnh)"]
    B -->|"+1 e⁻, +H⁺"| C["Leucoflavin (gần như không màu)"]
    C -->|"O₂ hoà tan oxy hoá lại"| A
```

Trong ống nghiệm, kẽm kim loại là chất khử. Trong môi trường acid, Zn nhường electron cho H⁺ thành H₂ (khí sủi) và cho cả riboflavin. Michaelis và cộng sự (1936) mô tả rằng flavin hoà trong HCl mạnh, khi bị khử, đi từ vàng đậm qua đỏ tới vàng nhạt; dạng trung gian là semiquinone, màu đỏ ở pH < 1 và màu lục ở pH > 2. Họ cũng ghi rằng khi lắc với không khí, chuỗi màu chạy ngược lại qua đúng các bước ấy. Mười giọt HCl đặc trong 1 ml dung dịch cho môi trường rất acid, nên màu hồng ở khoảng 1 phút phù hợp với semiquinone đỏ. Màu lục ở 15 giây thì chưa gán được nếu không có phổ hấp thụ: có thể đó là hỗn hợp nhiều dạng, hoặc một vùng pH khác ngay quanh viên kẽm.

Leucoflavin vàng trở lại vì bị O₂ hoà tan oxy hoá. Phản ứng của flavin khử với O₂ có thể tạo superoxide (Massey, 2000). Riboflavin còn nhạy sáng: ánh sáng xanh khử quang được flavin (Penzkofer, 2012), nên dung dịch gốc cần giữ trong chai tối, như quy trình đã làm.

### 4.5. Vitamin D và aniline

Phản ứng màu của Shear dùng aniline và hydrochloric acid. Levine và cộng sự (1933) công bố một nghiên cứu phê phán phản ứng này, khảo sát furan, các dẫn xuất furan và terpene. Ba năm sau, Halden và Tzoni (1936) đề xuất một phản ứng màu khác để xác định vitamin D khi có mặt ergosterol và các sterol khác.

Dầu cá chứa nhiều chất ngoài vitamin D, như acid béo không no, vitamin A và sản phẩm oxy hoá lipid. Chưa có cơ sở để loại trừ khả năng một trong số đó cho màu khi đun với aniline. Không có ống đối chứng thì không thể nói màu đỏ nâu là do vitamin D. Phản ứng gốc của Shear có HCl, nên báo cáo cần ghi rõ có dùng acid hay không. Ba ống đối chứng nên có là: dầu thực vật làm cùng quy trình; chloroform và aniline không có dầu; và, nếu có sẵn, dung dịch vitamin D chuẩn.

Ngày nay LC-MS/MS là phương pháp được ưu tiên để đo các chất liên quan vitamin D vì nhạy và đặc hiệu (Alonso et al., 2023); nguyên lý của kỹ thuật này có ở bài [sắc ký lỏng – khối phổ LC-MS/MS](/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/). Nguồn này nói về mẫu lâm sàng; đo vitamin D trong dầu cá cần quy trình riêng.

### 4.6. Giới hạn

Năm phép đo, mỗi phép chuẩn một lần, không mẫu trắng; nồng độ iodine thật không biết, khối lượng mẫu thân là giả định. Hai phép thử định tính thiếu đối chứng và chỉ có quan sát bằng mắt. USDA và dill rau mầm dùng phương pháp và loại mẫu khác.

## 5. Kết luận

Công thức và hằng số 0,00088 đúng về hoá học; với quy trình 5 g – 50 ml – 20 ml, hàm lượng bằng 44 nhân thể tích iodine. Lá thìa là cho 101–185 mg/100 g, cao hơn giá trị 85 mg/100 g của USDA nhưng cùng bậc với dill rau mầm đo bằng phương pháp khác. Thân thấp rõ, khoảng 40 mg/100 g. Lá già và lá non chưa phân biệt được, vì hai mẫu lá non chênh nhau nhiều hơn khoảng cách giữa hai loại lá.

Bài thực hành này là một ví dụ gọn về độ đặc hiệu: phép chuẩn đúng về hoá học lượng pháp vẫn cho số lệch nếu trong dịch chiết, ascorbic acid không phải chất khử iodine duy nhất. Phản ứng riboflavin với Zn/HCl cho thấy hoá học một và hai electron của flavin. Còn phản ứng aniline cho vitamin D nên được xem như bài học lịch sử phương pháp hơn là một phép nhận biết.

<div class="callout callout-tip">
<p class="callout-title">Làm lại thế nào</p>

1. Chuẩn lại dung dịch iodine ngay trong buổi, bằng Na₂S₂O₃ chuẩn hoặc ascorbic acid tinh khiết.
2. Định nghĩa lá theo vị trí trên thân (ví dụ ba lá ngọn là lá non, ba lá gốc còn xanh là lá già); ba mẫu lặp sinh học từ ba cây cho mỗi bộ phận, mỗi dịch lọc chuẩn hai lần, mẫu trắng là 20 ml HCl pha loãng như mẫu cộng tinh bột.
3. Tăng mẫu thân để V ≥ 2,5 ml.
4. Chia dịch lọc làm hai phần, phá ascorbate ở một phần rồi chuẩn lại để đo phần nhiễu; thêm ascorbic acid biết trước vào phần khác để đo độ thu hồi.
5. Thêm ống đối chứng cho phép thử vitamin D.

</div>

## Câu hỏi thường gặp

**1 ml iodine 0,01 N ứng với bao nhiêu mg vitamin C?** Khoảng 0,88 mg. Đương lượng gam của ascorbic acid là 176,12 / 2 = 88,06 g, và 1 ml dung dịch 0,01 N chứa 0,01 mili-đương lượng.

**Thìa là có bao nhiêu vitamin C?** USDA FoodData Central ghi 85,0 mg trong 100 g dill tươi; dill rau mầm khoảng 151 mg/100 g (Giordano et al., 2022). Mẫu thực tế dao động theo giống, ánh sáng, độ chín và bảo quản (Lee & Kader, 2000).

**Vì sao chuẩn độ iodine có thể cho kết quả cao hơn thực tế?** Có ba khả năng chính: dung dịch iodine loãng hơn nhãn; chất khử khác trong dịch chiết (ví dụ polyphenol) cũng khử iodine; và điểm cuối khó thấy trong dịch có màu nên dễ chuẩn quá.

**Vì sao riboflavin mất màu rồi lại vàng?** Zn trong HCl khử riboflavin (vàng) qua semiquinone thành leucoflavin gần như không màu. Sau đó O₂ hoà tan oxy hoá leucoflavin trở lại dạng vàng (Massey, 2000; Michaelis et al., 1936).

## Phụ lục: mã Python

Mã dưới đây tính lại Bảng 1, sai số đọc buret cực đại, nồng độ iodine cần để khớp USDA và thể tích kỳ vọng; chạy với Python 3 và pandas.

```python
import pandas as pd

# Bộ số liệu: thể tích I2 0,01 N tiêu tốn (ml)
df = pd.DataFrame({
    "nhom": [1, 2, 3, 4, 5],
    "bo_phan": ["lá non", "lá già", "lá non", "lá già", "thân"],
    "V_ml": [4.0, 4.2, 2.3, 3.8, 0.9],
})

V1, V2, a = 50, 20, 5   # ml dịch chiết, ml đem chuẩn, g mẫu
K = 0.00088             # g ascorbic acid ứng với 1 ml I2 0,01 N
USDA = 85.0             # mg/100 g, dill tươi (FDC 172233)

df["X_pct"] = df["V_ml"] * V1 * K * 100 / (V2 * a)
df["mg_100g"] = df["X_pct"] * 1000
df["lan_USDA"] = df["mg_100g"] / USDA
df["sai_so_max_pct"] = 0.10 / df["V_ml"] * 100   # ±0,05 ml × 2 lần đọc
df["N_khop_USDA"] = 0.01 * USDA / df["mg_100g"]   # nồng độ I2 để khớp USDA

# V kỳ vọng nếu mẫu có đúng 85 mg/100 g
m_binh = a * V2 / V1                       # 2 g mẫu trong bình chuẩn
V_ky_vong = USDA / 100 * m_binh / (K * 1000)

print(df.round(4).to_string(index=False))
print(df.groupby("bo_phan")["mg_100g"].agg(["mean", "min", "max"]).round(1))
print(f"V kỳ vọng: {V_ky_vong:.2f} ml")
```

## Tài liệu tham khảo

Alonso, N., Zelzer, S., Eibinger, G., & Herrmann, M. (2023). Vitamin D metabolites: Analytical challenges and clinical relevance. *Calcified Tissue International, 112*(2), 158–177. https://doi.org/10.1007/s00223-022-00961-5

Giordano, M., Petropoulos, S. A., Kyriacou, M. C., Graziani, G., Zarrelli, A., Rouphael, Y., & El-Nakhel, C. (2022). Nutritive and phytochemical composition of aromatic microgreen herbs and spices belonging to the Apiaceae family. *Plants, 11*(22), 3057. https://doi.org/10.3390/plants11223057

Halden, W., & Tzoni, H. (1936). A colour reaction for the detection and determination of vitamin D. *Nature, 137*(3474), 909. https://doi.org/10.1038/137909b0

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Kampfenkel, K., Van Montagu, M., & Inzé, D. (1995). Extraction and determination of ascorbate and dehydroascorbate from plant tissue. *Analytical Biochemistry, 225*(1), 165–167. https://doi.org/10.1006/abio.1995.1127

Lee, S. K., & Kader, A. A. (2000). Preharvest and postharvest factors influencing vitamin C content of horticultural crops. *Postharvest Biology and Technology, 20*(3), 207–220. https://doi.org/10.1016/S0925-5214(00)00133-2

Levine, V. E., Seaman, C. le R., & Shaughnessy, E. J. (1933). Critical study of Shear's aniline-hydrochloric acid reaction associated with vitamin D: Furan and derivatives. II. Terpenes. *Biochemical Journal, 27*(6), 2047–2050. https://doi.org/10.1042/bj0272047

Mashraqi, A. (2023). Induction role of chitosan nanoparticles to *Anethum graveolens* extract against food-borne bacteria, oxidant, and diabetic activities in vitro. *Frontiers in Microbiology, 14*, 1209524. https://doi.org/10.3389/fmicb.2023.1209524

Massey, V. (2000). The chemical and biological versatility of riboflavin. *Biochemical Society Transactions, 28*(4), 283–296. https://doi.org/10.1042/bst0280283

Michaelis, L., Schubert, M. P., & Smythe, C. V. (1936). Potentiometric study of the flavins. *Journal of Biological Chemistry, 116*(2), 587–607. https://doi.org/10.1016/S0021-9258(18)74634-6

National Center for Biotechnology Information. (n.d.). *PubChem compound summary for CID 54670067, Ascorbic acid*. Truy cập ngày 26/12/2026, từ https://pubchem.ncbi.nlm.nih.gov/compound/54670067

Nielsen, S. S. (2017). Vitamin C determination by indophenol method. In S. S. Nielsen (Ed.), *Food analysis laboratory manual* (3rd ed., pp. 143–146). Springer. https://doi.org/10.1007/978-3-319-44127-6_15

Nováková, L., Solich, P., & Solichová, D. (2008). HPLC methods for simultaneous determination of ascorbic and dehydroascorbic acids. *TrAC Trends in Analytical Chemistry, 27*(10), 942–958. https://doi.org/10.1016/j.trac.2008.08.006

Penzkofer, A. (2012). Reduction–oxidation photocycle dynamics of flavins in starch films. *International Journal of Molecular Sciences, 13*(7), 9157–9183. https://doi.org/10.3390/ijms13079157

Smirnoff, N. (2018). Ascorbic acid metabolism and functions: A comparison of plants and mammals. *Free Radical Biology and Medicine, 122*, 116–129. https://doi.org/10.1016/j.freeradbiomed.2018.03.033

Spínola, V., Llorent-Martínez, E. J., & Castilho, P. C. (2014). Determination of vitamin C in foods: Current state of method validation. *Journal of Chromatography A, 1369*, 2–17. https://doi.org/10.1016/j.chroma.2014.09.087

Spínola, V., Mendes, B., Câmara, J. S., & Castilho, P. C. (2013). Effect of time and temperature on vitamin C stability in horticultural extracts. UHPLC-PDA vs iodometric titration as analytical methods. *LWT – Food Science and Technology, 50*(2), 489–495. https://doi.org/10.1016/j.lwt.2012.08.020

U.S. Department of Agriculture, Agricultural Research Service. (n.d.). *Dill weed, fresh* (FDC ID 172233, SR Legacy) [Data set]. FoodData Central. Truy cập ngày 26/12/2026, từ https://fdc.nal.usda.gov/fdc-app.html#/food-details/172233/nutrients
