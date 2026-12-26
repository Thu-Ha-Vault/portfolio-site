---
title: 'Kỹ thuật vi sinh vật học nền tảng: nhuộm Gram, đếm CFU, MPN và chuẩn ISO'
type: article
tags:
  - article
  - biology
  - microbiology
  - food-microbiology
  - lab-methods
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Microbiology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Thí nghiệm vi sinh vật
  học.md
url: /blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
translationUrl: /en/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/
translationTitle: >-
  Core Microbiology Lab Techniques: Gram Staining, CFU Counts, MPN, and ISO
  Methods
description: >-
  Cơ chế nhuộm Gram, cách tính CFU/g có trọng số, MPN kèm khoảng tin cậy, thử
  kháng sinh, enzyme trên đĩa và bảng đối chiếu chỉ tiêu vi sinh với ISO.
isIndex: false
---
Các kỹ thuật vi sinh vật học nền tảng (nhuộm Gram, đếm khuẩn lạc CFU, MPN, thử kháng sinh và enzyme trên đĩa thạch) đúng về nguyên lý, nhưng con số chúng tạo ra chỉ so sánh được khi ghi kèm khoảng đếm, công thức tính và điều kiện ủ. Kết quả MPN 3-1-0 tra bảng ra 43 MPN/g, nhưng khoảng tin cậy 95% của nó trải từ 9 đến 180 MPN/g (Blodgett, 2023). Một đĩa 26 khuẩn lạc mang sai số Poisson khoảng ±38%, gấp ba lần đĩa 235 khuẩn lạc. Bài dành cho sinh viên thực hành vi sinh và kỹ thuật viên kiểm nghiệm thực phẩm: cơ chế của từng kỹ thuật, bằng chứng gốc, cách tính có code chạy được và bảng đối chiếu với tiêu chuẩn ISO.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- Chỉ đếm đĩa trong khoảng hợp lệ và tính CFU/g bằng trung bình có trọng số theo lượng mẫu mỗi đĩa nhận.
- Báo cáo MPN luôn kèm khoảng tin cậy 95%; kết hợp ống không có trong bảng là dấu hiệu lỗi kỹ thuật.
- Nhuộm Gram từ canh trường non, canh thời gian tẩy màu, luôn có tiêu bản đối chứng Gram dương và Gram âm.
- Ghi rõ tiêu chuẩn đã theo, môi trường, nhiệt độ và thời gian ủ: ủ 30 °C 72 giờ và 35 °C 48 giờ là hai phép đo khác nhau.

</div>

## 1. Kỹ thuật vi sinh nền tảng là gì và vì sao cần chuẩn hoá

Kỹ thuật vi sinh vật học nền tảng là bộ thao tác mà phòng thí nghiệm vi sinh nào cũng dùng: pha và tiệt trùng môi trường, phân lập thuần khiết, nhuộm soi, định lượng (buồng đếm, đếm khuẩn lạc, MPN), phát hiện kháng sinh và enzyme, kiểm chỉ tiêu vi sinh trong thực phẩm và bảo quản giống. Bộ thực hành vi sinh vật học của Lê Xuân Phương (n.d.) gói các kỹ thuật này trong mười bài; bài viết đi theo khung đó và dùng lại vài ví dụ số.

Mỗi kỹ thuật được xét qua ba câu hỏi: cơ chế là gì, bằng chứng gốc nằm ở đâu, và chuẩn hiện hành yêu cầu thêm điều gì. Câu thứ ba hay bị bỏ qua trong phòng thí nghiệm giảng dạy, nơi mục tiêu là thấy hiện tượng; phòng kiểm nghiệm thì cần con số so sánh được với phòng khác.

Một ví dụ nhỏ: bốn đĩa thạch đếm được 235 và 246 khuẩn lạc ở độ pha loãng 10⁻³, 26 và 21 khuẩn lạc ở 10⁻⁴. Trung bình có trọng số cho 2,40 · 10⁵ CFU/g; trung bình cộng kết quả của hai độ pha loãng cho 2,38 · 10⁵ CFU/g. Ở đây hai số gần nhau; mục 2.3 cho thấy khi nào chúng tách xa.

Phần ISO dựa trên mô tả công khai của từng tiêu chuẩn. Khi áp dụng, hãy đối chiếu bản toàn văn.

## 2. Định lượng vi sinh vật: buồng đếm, CFU và MPN

Ba phương pháp này đo ba đại lượng khác nhau. Buồng đếm cho tổng số tế bào nhìn thấy, sống hay chết. Đếm khuẩn lạc cho số đơn vị tạo khuẩn lạc (colony-forming unit, CFU) mọc được trong điều kiện đã chọn. MPN (most probable number) cho mật độ có xác suất lớn nhất, suy từ việc ống nào mọc và ống nào không.

### 2.1. Buồng đếm: hình học và giới hạn

Ô lớn của buồng đếm hồng cầu (hemocytometer) có diện tích 1/25 mm², buồng sâu 0,1 mm, nên mỗi ô chứa 0,004 mm³, tức 4 · 10⁻⁶ ml. Nếu trung bình mỗi ô có $a$ tế bào:

$$N\ (\text{tế bào/ml}) = \frac{a}{4\cdot10^{-6}} = 0{,}25\cdot a\cdot10^{6}$$

rồi nhân hệ số pha loãng nếu có (Lê Xuân Phương, n.d.). Trung bình 12 tế bào nấm men mỗi ô trên dịch pha loãng 10 lần cho 3 · 10⁷ tế bào/ml. Nhớ rằng 1 mm³ là 10⁻³ ml: quên đổi đơn vị là lệch đúng ba bậc.

Buồng đếm không phân biệt tế bào sống với tế bào chết và dễ nhầm tế bào với hạt lạ. Mẫu thường được pha với dung dịch có formalin để cố định, nên con số là tổng số tế bào. Muốn biết tế bào còn sống cần phép đánh giá riêng; Kwolek-Mirek và Zadrag-Tecza (2014) còn tách hai khái niệm hay bị gộp: tỉ lệ sống (viability, phần trăm tế bào sống) và sức sống (vitality, khả năng sinh lý của tế bào), mỗi khái niệm cần phương pháp đo khác nhau.

### 2.2. Đếm khuẩn lạc: khoảng đếm và sai số Poisson

Một khuẩn lạc có thể mọc từ một tế bào hoặc một cụm, một chuỗi tế bào, nên đơn vị là CFU chứ không phải "số tế bào". Chỉ đĩa có số khuẩn lạc trong một khoảng nhất định mới được dùng để tính, và khoảng này không thống nhất. Theo FDA Bacteriological Analytical Manual (BAM), USDA và AOAC dùng 30–300 khuẩn lạc mỗi đĩa, APHA dùng 25–250, ISO dùng 15–300; chính BAM đã đổi từ 25–250 sang 15–300 vào tháng 3/2025 (Zhang et al., 2026). Câu hỏi này đã được nghiên cứu từ Breed và Dotterrer (1916) và được xét lại bởi Tomasiewicz et al. (1980).

Đĩa quá dày thì khuẩn lạc chồng lấn và ức chế nhau; BAM coi cận trên là ngưỡng mà vượt qua thì nghi có ức chế. Đĩa quá thưa thì sai số thống kê lớn. Số khuẩn lạc trên một đĩa xấp xỉ phân bố Poisson, phương sai bằng trung bình, nên nửa khoảng tin cậy 95% tương đối xấp xỉ $1{,}96/\sqrt{C}$. Đĩa 235 khuẩn lạc cho ±12,8%; đĩa 26 khuẩn lạc cho ±38,4%. Sai số pipet và pha loãng còn cộng thêm vào đó. Jennison và Wadsworth (1940) là một trong những công trình đầu tiên phân tích các nguồn sai số này.

![Nửa độ rộng khoảng tin cậy 95% của một số đếm Poisson theo số khuẩn lạc trên đĩa, so với hai khoảng đếm 15–300 và 25–250](/vault-assets/bv-01-thi-nghiem-vi-sinh-vat-hoc-1-5b5cc390.webp)
*Hình 1. Nửa độ rộng khoảng tin cậy 95% của một số đếm Poisson theo số khuẩn lạc trên đĩa, so với hai khoảng đếm 15–300 và 25–250. Tính lý thuyết theo 1,96/√C, không phải dữ liệu đo.*

Hạ cận dưới từ 25 xuống 15 nghĩa là chấp nhận sai số khoảng ±51% thay vì ±39%, đổi lại ít phải bỏ dữ liệu của mẫu mật độ thấp; vì vậy báo cáo cần ghi khoảng đếm đã dùng.

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của phương pháp đếm khuẩn lạc</p>

CFU thấp hơn số tế bào khi tế bào kết cụm hoặc mọc thành chuỗi. Tế bào bị tổn thương có thể không mọc trên môi trường chọn lọc. Quy trình đếm coliform trên thạch VRB của Lê Xuân Phương (n.d.) xử lý điểm này bằng cách cho mẫu phục hồi 1–2 giờ trên lớp thạch TSA trước khi phủ VRB.

</div>

### 2.3. Hai cách tính CFU/g trên cùng bốn đĩa

Khi hai độ pha loãng liên tiếp đều có đĩa trong khoảng đếm, có hai cách gộp. Cách thứ nhất là trung bình có trọng số:

$$N = \frac{\sum C}{V\,(n_1 + 0{,}1\,n_2)\,d}$$

với $\sum C$ là tổng khuẩn lạc trên mọi đĩa giữ lại, $V$ thể tích cấy mỗi đĩa (ml), $n_1$ và $n_2$ số đĩa ở độ pha loãng thấp và cao, $d$ độ pha loãng thấp (ở đây 10⁻³). Cách thứ hai tính CFU/g riêng từng độ pha loãng rồi lấy trung bình cộng. Cả hai cách đều gặp trong thực hành.

**Bảng 2.** Hai cách tính trên cùng bốn đĩa (235, 246 khuẩn lạc ở 10⁻³; 26, 21 ở 10⁻⁴; cấy 1 ml mỗi đĩa)

| | Trung bình có trọng số | Trung bình cộng các độ pha loãng |
| --- | --- | --- |
| Phép tính | 528 / [1 × (2 + 0,1 × 2) × 10⁻³] | (2,405 · 10⁵ + 2,35 · 10⁵) / 2 |
| Kết quả | 2,40 · 10⁵ CFU/g | 2,38 · 10⁵ CFU/g |
| Mỗi đĩa đóng góp | theo lượng mẫu nó nhận | hai độ pha loãng ngang nhau |

Trung bình có trọng số thực chất là tổng khuẩn lạc chia tổng lượng mẫu gốc mà các đĩa nhận: 528 khuẩn lạc trên 0,0022 g. BAM chỉ ra rằng khi không có đĩa quá dày, ước lượng hợp lý cực đại (maximum likelihood) của mật độ theo mô hình Poisson đúng bằng trung bình này (Zhang et al., 2026). Trung bình cộng thì cho 10⁻⁴ trọng số ngang với 10⁻³, dù độ pha loãng này chỉ nhận một phần mười lượng mẫu và có sai số tương đối gấp ba.

Khác biệt lộ ra khi hai độ pha loãng không ăn khớp. Ví dụ mô phỏng: 168 và 152 khuẩn lạc ở 10⁻², 29 và 25 ở 10⁻³. Riêng 10⁻² cho 16 000 CFU/g, riêng 10⁻³ cho 27 000 CFU/g. Trung bình có trọng số cho 17 000 CFU/g, bám sát độ pha loãng nhiều thông tin hơn; trung bình cộng cho 21 500 CFU/g, cao hơn khoảng 26%. Việc 10⁻² không gấp khoảng mười lần 10⁻³ cũng là tín hiệu nên xem lại thao tác pha loãng.

```python
import pandas as pd

dia = pd.DataFrame({
    "do_pha_loang": [1e-3, 1e-3, 1e-4, 1e-4],   # 10^-3 và 10^-4
    "V_ml":         [1, 1, 1, 1],               # thể tích cấy mỗi đĩa
    "khuan_lac":    [235, 246, 26, 21],
})
dia["mau_g"] = dia["do_pha_loang"] * dia["V_ml"]   # lượng mẫu gốc mỗi đĩa nhận (g)

# Cách 1: tổng khuẩn lạc / tổng lượng mẫu (trung bình có trọng số)
co_trong_so = dia["khuan_lac"].sum() / dia["mau_g"].sum()

# Cách 2: CFU/g riêng từng độ pha loãng rồi lấy trung bình cộng
theo_dpl = dia.groupby("do_pha_loang")[["khuan_lac", "mau_g"]].sum()
trung_binh_cong = (theo_dpl["khuan_lac"] / theo_dpl["mau_g"]).mean()

print(f"Có trọng số:     {co_trong_so:,.0f} CFU/g")      # 240,000
print(f"Trung bình cộng: {trung_binh_cong:,.0f} CFU/g")  # 237,750
```

Thay số liệu mô phỏng ở trên vào cột `khuan_lac` và `do_pha_loang` để thấy hai cách tách xa nhau. Khi báo cáo, BAM chỉ giữ hai chữ số có nghĩa và làm tròn ở bước cuối (Zhang et al., 2026), nên 240 000 được ghi là 2,4 · 10⁵ CFU/g; ghi 237 750 CFU/g tạo cảm giác chính xác mà phép đếm không có. Ở cấp quốc tế, yêu cầu chung cho phép thử vi sinh thực phẩm nằm trong ISO 7218; bản ISO 7218:2024 đã thay ISO 7218:2007 và sửa đổi Amd 1:2013 (ISO, 2024). Khi trích, hãy dùng bản 2024.

### 2.4. MPN: hợp lý cực đại và khoảng tin cậy

MPN dùng khi mật độ quá thấp để đếm đĩa, hoặc khi vi sinh vật đích chỉ nhận ra qua phản ứng trong ống như sinh khí. Mẫu được pha loãng đến mức một số ống nhận được tế bào, một số không; kiểu ống dương tính cho phép suy ra mật độ. Phép suy luận đứng trên bốn giả định: vi sinh vật phân bố ngẫu nhiên, không kết cụm, ống nào nhận dù một tế bào sống cũng cho phản ứng, các ống độc lập (Blodgett, 2023).

MPN là mật độ $\lambda$ làm kết quả quan sát có xác suất lớn nhất. Với $K$ độ pha loãng, $g_j$ ống dương tính trên $t_j$ ống, mỗi ống nhận $m_j$ gam mẫu, $\lambda$ là nghiệm của:

$$\sum_{j=1}^{K}\frac{g_j\,m_j}{1-e^{-\lambda m_j}} = \sum_{j=1}^{K} t_j\,m_j$$

McCrady (1915) công bố cách ước lượng chính xác đầu tiên bằng MPN; Cochran (1950) trình bày cơ sở thống kê của nó (Blodgett, 2023).

**Ví dụ tính lại.** Cấy 3 ống × 1 ml ở 10⁻¹, 10⁻², 10⁻³, tức mỗi ống nhận 0,1, 0,01 và 0,001 g mẫu. Kết quả 3-1-0 cho nghiệm 42,7 MPN/g; bảng FDA BAM làm tròn thành 43 MPN/g, khoảng tin cậy 95% từ 9 đến 180 MPN/g (Blodgett, 2023). Cận trên gấp 20 lần cận dưới: "43" cho biết bậc độ lớn, không phân biệt được hai mẫu 30 và 60 MPN/g.

Đổi đơn vị là chỗ dễ nhầm. Bảng cho nước thường dùng 10, 1 và 0,1 ml mẫu, biểu thị theo MPN/100 ml; lượng mẫu gấp 100 lần nhưng đơn vị cũng tính trên 100 ml, nên 3-1-0 vẫn là 43, lần này là 43 MPN/100 ml. Nguyên tắc chung: nhân MPN và cả hai giới hạn tin cậy với hệ số đưa lượng mẫu thật về lượng mẫu của bảng. Cấy 0,01, 0,001 và 0,0001 g thì nhân 10: 3-1-0 thành 430 MPN/g (Blodgett, 2023).

```python
import math

def mpn(duong_tinh, so_ong, luong_mau):
    """Ước lượng hợp lý cực đại của mật độ (MPN/đơn vị của luong_mau)."""
    def f(lam):   # vế trái trừ vế phải của phương trình MPN
        trai = sum(g * m / (1 - math.exp(-lam * m))
                   for g, m in zip(duong_tinh, luong_mau) if g > 0)
        phai = sum(t * m for t, m in zip(so_ong, luong_mau))
        return trai - phai
    lo, hi = 1e-6, 1e9          # f giảm dần theo lambda: chia đôi trên thang log
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return mid

print(mpn([3, 1, 0], [3, 3, 3], [0.1, 0.01, 0.001]))   # 42.7 MPN/g (bảng: 43)
print(mpn([3, 2, 0], [3, 3, 3], [0.1, 0.01, 0.001]))   # 93.3 MPN/g (bảng: 93)
print(mpn([3, 1, 0], [3, 3, 3], [10, 1, 0.1]) * 100)  # 42.7 MPN/100 ml
```

Hàm cho 23,1, 42,7, 93,3 và 239,8 MPN/g với 3-0-0, 3-1-0, 3-2-0 và 3-3-0, khớp với 23, 43, 93 và 240 trong bảng BAM. Hàm không tính khoảng tin cậy: bảng BAM dùng một biến thể của phương pháp de Man (1983), còn bảng tính Excel đi kèm dùng xấp xỉ chuẩn trên log(MPN), nên hai cách có thể cho giới hạn hơi khác nhau (Blodgett, 2023).

![Hàm log-likelihood tương đối của mật độ λ cho kết quả MPN 3-1-0 (3 ống × 0,1, 0,01, 0,001 g)](/vault-assets/bv-01-thi-nghiem-vi-sinh-vat-hoc-2-2917c42a.webp)
*Hình 2. Hàm log-likelihood tương đối của mật độ λ cho kết quả MPN 3-1-0 (3 ống × 0,1, 0,01, 0,001 g). Đỉnh tại 42,7 MPN/g; vùng tô là khoảng tin cậy 95% 9–180 MPN/g theo bảng FDA BAM. Tính từ mô hình, không phải dữ liệu đo.*

Đỉnh của hàm hợp lý rất bẹt trên thang log: với mật độ thật 20 hay 90 MPN/g, xác suất quan sát được 3-1-0 vẫn bằng khoảng 60% xác suất ở 42,7 MPN/g. Ngược lại, có những kết hợp gần như không thể xảy ra nếu giả định đúng, như ống ít mẫu dương tính trong khi ống nhiều mẫu âm tính. Bảng BAM chỉ giữ các kết hợp thuộc nhóm 99,985% kết quả có khả năng nhất; kết hợp không có trong bảng là cảnh báo rằng giả định của MPN có thể không đứng vững, và làm lại phép thử là cách đáng tin nhất (Blodgett, 2023). Jarvis et al. (2010) đưa ra cách tính độ lệch chuẩn, giới hạn tin cậy và chỉ số rarity (mức độ hiếm của kết hợp ống) cho các phương pháp MPN của ISO. Khái niệm khoảng tin cậy ở đây giống trong [ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của MPN</p>

Với thiết kế 3 ống, cận trên của khoảng tin cậy 95% thường gấp hàng chục lần cận dưới. Vi khuẩn kết cụm hoặc chất ức chế ở độ pha loãng thấp làm MPN lệch mà không báo trước. Kết hợp ống hiếm (rarity thấp) gợi ý lỗi kỹ thuật hoặc nhiễm.

</div>

## 3. Nhuộm Gram và nhuộm bào tử

### 3.1. Các bước và cơ chế nhuộm Gram

Nhuộm Gram chia vi khuẩn thành hai nhóm theo khả năng giữ phức thuốc nhuộm sau bước tẩy màu.

**Bảng 1.** Các bước nhuộm Gram: chức năng và lỗi hay gặp

| Bước | Thời gian (Lê Xuân Phương, n.d.) | Chức năng | Lỗi hay gặp |
| --- | --- | --- | --- |
| Crystal violet | 1 phút | Nhuộm mọi tế bào màu tím | Vết bôi quá dày |
| Lugol (iodine) | 1 phút | Chất cắn màu (mordant), tạo phức với crystal violet | Dung dịch cũ, đã nhạt màu |
| Cồn | khoảng 30 giây | Tẩy phức khỏi tế bào Gram âm | Quá lâu: Gram dương thành Gram âm; quá ngắn: Gram âm còn tím |
| Fuchsin hoặc safranin | 10–30 giây | Nhuộm lại tế bào đã mất màu | Nhuộm quá lâu che màu tím |

Theo hướng dẫn của Hiệp hội Phòng thí nghiệm Y tế Công cộng Hoa Kỳ (APHL), crystal violet thấm vào lớp peptidoglycan và iodine kết hợp với nó thành phức; khi tẩy, vi khuẩn có lớp peptidoglycan dày giữ phức và vẫn tím, vi khuẩn có lớp mỏng mất phức và chỉ hiện màu hồng của thuốc nhuộm bổ sung (APHL, n.d.). Peptidoglycan chiếm 30–95% khối lượng khô thành tế bào vi khuẩn Gram dương, so với 5–20% ở vi khuẩn Gram âm (Nguyễn Lân Dũng, n.d.). Vi khuẩn Gram âm còn có màng ngoài bọc lớp peptidoglycan mỏng.

```mermaid
flowchart TB
    A["Vết bôi đã cố định"] --> B["Crystal violet:<br/>mọi tế bào tím"]
    B --> C["Iodine: tạo phức<br/>crystal violet–iodine"]
    C --> D["Tẩy bằng cồn"]
    D --> E["Peptidoglycan dày:<br/>giữ phức, vẫn tím"]
    D --> F["Peptidoglycan mỏng + màng ngoài:<br/>mất phức, không màu"]
    E --> G["Sau safranin: tím<br/>= Gram dương"]
    F --> H["Sau safranin: hồng đỏ<br/>= Gram âm"]
```

Bằng chứng ở mức tế bào đến từ Beveridge và Davies (1983), những người theo dõi *Bacillus subtilis* và *Escherichia coli* qua từng bước nhuộm bằng kính hiển vi điện tử. Để phức hiện được dưới kính điện tử, họ thay iodine bằng một muối platinum (TPt), nên đây là mô hình thay thế cho chất cắn màu thật. Phức crystal violet–chất cắn màu hình thành ở cả hai loài. Khác biệt nằm ở bước tẩy: thành tế bào *B. subtilis* giữ phức lại, còn ở *E. coli* dung môi rửa trôi phức và phá vỡ màng ngoài. Như vậy, kết quả Gram không quyết định ở chỗ thuốc nhuộm có vào tế bào hay không, mà ở chỗ thành tế bào có giữ được phức khi gặp dung môi hay không. Bartholomew và Mittwer (1952) tổng quan lịch sử nhuộm Gram tính đến đầu thập niên 1950.

### 3.2. Khi Gram dương nhuộm ra Gram âm

Có hai lý do chính: lỗi thao tác và đặc tính sinh học.

Lỗi thao tác phổ biến nhất là tẩy màu quá lâu. APHL khuyến nghị nhỏ dung dịch tẩy rồi rửa nước gần như ngay, lặp lại đến khi màu tím ngừng chảy ra; tẩy quá thời gian cần thiết có nguy cơ làm tế bào Gram dương hiện Gram âm hoặc Gram biến đổi, và thời gian thích hợp phụ thuộc công thức dung dịch tẩy (APHL, n.d.). "30 giây" vì vậy chỉ là mốc tham khảo: ethanol 95% và hỗn hợp ethanol–acetone tẩy với tốc độ khác nhau.

Lý do sinh học là hiện tượng Gram biến đổi (Gram variability). Beveridge (1990) nhuộm mười loài vi khuẩn Gram biến đổi bằng quy trình quan sát được dưới kính hiển vi điện tử và thấy hai kiểu. Ở nhóm *Actinomyces*–*Arthrobacter*–*Corynebacterium*–*Mycobacterium*–*Propionibacterium*, đến giữa pha log đã có 10–30% tế bào nhuộm Gram âm; đó là những tế bào đang hình thành vách ngăn, dễ tổn thương tại vị trí phân chia. Ở pha tĩnh, tỉ lệ này tăng nhẹ lên 15–40%. Ở nhóm *Bacillus*–*Butyrivibrio*–*Clostridium*, lớp thành tế bào dưới lớp S (S layer) mỏng dần khi thời gian nhân đôi kéo dài; đến pha tĩnh, canh trường gần như toàn bộ là Gram âm.

Hệ quả thực hành: nhuộm từ canh trường non, ở pha sinh trưởng sớm, và luôn nhuộm kèm một chủng Gram dương và một chủng Gram âm đã biết trong cùng đợt. Nếu đối chứng Gram dương ra hồng, lỗi nằm ở thao tác hoặc thuốc nhuộm chứ không phải ở mẫu.

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của nhuộm Gram</p>

Kết quả Gram phản ánh cấu trúc thành tế bào tại thời điểm nhuộm, không phải nhãn phân loại tuyệt đối. Một số chi Gram dương nhuộm ra Gram âm khi canh trường già (Beveridge, 1990). Định danh cần thêm hình thái, sinh hoá hoặc phương pháp phân tử.

</div>

### 3.3. Nhuộm bào tử: Ozheshko và Schaeffer–Fulton

Bào tử (endospore) của *Bacillus* và *Clostridium* có vỏ dày, khó bắt màu ở nhiệt độ phòng. Các phương pháp nhuộm bào tử đều dùng nhiệt để đẩy thuốc nhuộm chính vào bào tử, rồi tẩy khỏi tế bào sinh dưỡng và nhuộm tế bào bằng màu tương phản.

Phương pháp Ozheshko trong bộ thực hành của Lê Xuân Phương (n.d.) gồm bốn bước: xử lý vết bôi bằng HCl 0,5% có hơ nóng 2 phút, nhuộm fuchsin Ziehl có hơ nóng 5 phút, tẩy bằng H₂SO₄ 1% trong 2 phút, rồi nhuộm nền bằng xanh methylene Loeffler 5–15 phút. Mẫu là *B. subtilis* khoảng hai tuần tuổi để có nhiều bào tử. Bào tử bắt màu đỏ, tế bào sinh dưỡng màu xanh.

Schaeffer và Fulton (1933) công bố một phương pháp nhuộm bào tử đơn giản hoá. Theo mô tả phổ biến trong giáo trình vi sinh, phương pháp này dùng malachite green có hơ nóng, tẩy bằng nước và nhuộm nền bằng safranin, nên màu đảo ngược so với Ozheshko: bào tử xanh lục, tế bào đỏ hồng. Báo cáo cần ghi rõ phương pháp để người đọc không đọc ngược màu.

## 4. Môi trường, tiệt trùng và phân lập

pH môi trường được chỉnh bằng dung dịch HCl 10% hoặc NaOH 10% và kiểm lại bằng pH-mét hoặc chỉ thị bromothymol blue (Lê Xuân Phương, n.d.). Tiệt trùng bằng nồi hấp ở 121 °C là chuẩn chung, nhưng thời gian thay đổi: thạch PCA được hấp 15 phút, còn môi trường bán rắn cám–trấu để nuôi nấm mốc sinh enzyme được hấp 30 phút (Lê Xuân Phương, n.d.). Khác biệt này phù hợp với việc nhiệt truyền vào tâm một khối rắn, xốp chậm hơn vào một thể tích chất lỏng nhỏ; thời gian giữ ở 121 °C chỉ có hiệu lực khi toàn bộ khối đã đạt nhiệt độ đó.

Ba kỹ thuật cấy cơ bản phục vụ ba mục đích khác nhau:

```mermaid
flowchart TB
    A["Dịch mẫu đã pha loãng"] --> B["Cấy ria:<br/>kéo vệt trên mặt thạch"]
    A --> C["Trải đĩa:<br/>0,1 ml dàn đều bằng que gạt"]
    A --> D["Đổ đĩa:<br/>1 ml trộn với thạch ~45 °C"]
    B --> E["Khuẩn lạc rời ở cuối vệt:<br/>phân lập, không định lượng"]
    C --> F["Khuẩn lạc trên mặt thạch:<br/>đếm được, giới hạn phát hiện cao hơn"]
    D --> G["Khuẩn lạc trên mặt và trong thạch:<br/>đếm được; tế bào phải chịu nhiệt thạch ~45 °C"]
```

Cấy ria (streak) dùng để tách khuẩn lạc đơn, không dùng để đếm. Trải đĩa (spread plate) và đổ đĩa (pour plate) đều dùng để đếm. Với đổ đĩa, thạch phải đủ lỏng để trộn đều nhưng không quá nóng; BAM giữ thạch trong bể ổn nhiệt 45 ± 1 °C trước khi đổ (Zhang et al., 2026).

Giới hạn phát hiện tính thẳng từ lượng mẫu mỗi đĩa nhận. Với dịch đồng nhất 10⁻¹ (10 g mẫu trong 90 ml dịch pha loãng), đổ đĩa 1 ml cho mỗi đĩa 0,1 g mẫu: một khuẩn lạc tương ứng 10 CFU/g. Trải đĩa 0,1 ml cùng dịch chỉ nhận 0,01 g: một khuẩn lạc tương ứng 100 CFU/g.

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của các kỹ thuật phân lập</p>

Đổ đĩa nhận nhiều mẫu hơn và đếm cả khuẩn lạc trong lòng thạch, nhưng tế bào nhạy nhiệt phải chịu nhiệt độ của thạch lỏng. Trải đĩa tránh được điều đó nhưng chỉ nhận 0,1 ml, nên giới hạn phát hiện cao gấp mười lần với cùng độ pha loãng.

</div>

## 5. Sản phẩm bậc hai: kháng sinh và enzyme

### 5.1. Thử kháng sinh: sàng lọc chủng khác thử độ nhạy

Bộ thực hành của Lê Xuân Phương (n.d.) giới thiệu bốn cách phát hiện hoạt tính kháng sinh của một chủng: cấy vạch vuông góc (vạch chủng sinh kháng sinh trước, rồi cấy các chủng thử vuông góc với nó), thỏi thạch, ống trụ, và khoanh giấy đường kính 6 mm tự cắt tẩm dịch nuôi cấy. Đĩa được ủ ở 37 °C trong 16–18 giờ rồi đo vòng ức chế.

Hai việc dùng chung hiện tượng vòng ức chế nhưng khác logic. Các cách trên là **sàng lọc chủng sinh kháng sinh**: chất thử và nồng độ chưa biết, câu hỏi là "chủng này có sinh chất ức chế không". Phép thử Kirby–Bauer là **thử độ nhạy kháng sinh** (antimicrobial susceptibility testing): kháng sinh đã biết với hàm lượng cố định trên khoanh giấy chuẩn, câu hỏi là "vi khuẩn này nhạy hay kháng". Bauer et al. (1966) chuẩn hoá phép thử khoanh giấy đơn liều, nhờ đó đường kính vòng mới đọc được thành kết luận lâm sàng.

Ngày nay phép thử khoanh giấy theo CLSI M02, ấn bản 14 năm 2024 (CLSI, 2024), hoặc hướng dẫn khuếch tán khoanh giấy của EUCAST, phiên bản 13.0 năm 2025, kèm bảng kiểm chuẩn chất lượng (QC tables) cập nhật định kỳ (EUCAST, 2025). Các tiêu chuẩn này cố định ba biến mà phép sàng lọc thường để tự do: môi trường thạch, mật độ vi khuẩn cấy, và chủng kiểm chuẩn có khoảng đường kính vòng chấp nhận được. Không có chủng kiểm chuẩn thì không biết một vòng 18 mm phản ánh chủng mạnh hay chỉ phản ánh thạch mỏng. Với khoanh giấy tự cắt, vòng chỉ so được giữa các chủng trong cùng đợt.

### 5.2. Enzyme vi sinh vật: nuôi cấy và đo hoạt độ

Enzyme ngoại bào của nấm mốc thường được thu bằng nuôi cấy bề mặt trên môi trường bán rắn. Một công thức điển hình gồm cám 70%, trấu 25% và 5% cơ chất cảm ứng, độ ẩm 60–65%, hấp 121 °C trong 30 phút, cấy *Aspergillus oryzae* và ủ 37 °C trong 36 giờ; enzyme của *B. subtilis* thì thu từ nuôi cấy chìm (Lê Xuân Phương, n.d.). Cơ chất cảm ứng chọn theo enzyme cần thu: tinh bột cho amylase, protein cho protease, cellulose cho cellulase.

**Amylase** được đo theo phương pháp Wohlgemuth, dựa trên dãy pha loãng bậc hai của dịch enzyme và phản ứng màu của tinh bột còn lại với iodine (Lê Xuân Phương, n.d.). Cách đo theo thời gian thuỷ phân tinh bột với Lugol có trong bài [hoạt độ amylase](/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/).

**Protease** được đo theo phương pháp Anson cải tiến: enzyme thuỷ phân hemoglobin hoặc casein, phản ứng dừng bằng trichloroacetic acid (TCA), phần peptide tan trong TCA được hiện màu bằng thuốc thử Folin–Ciocalteu và quy ra tyrosine theo đường chuẩn (Lê Xuân Phương, n.d.). Phương pháp gốc của Anson (1938) dùng hemoglobin để định lượng pepsin, trypsin, papain và cathepsin; một ứng dụng của nhóm assay này có trong bài [tinh sạch protease](/blog/tinh-sach-enzyme/).

**Cellulase** có hai cách đo. Cách thứ nhất định lượng đường khử sinh ra bằng phương pháp Nelson. Cách thứ hai nhỏ dịch enzyme lên thạch Na-carboxymethyl cellulose (CMC) 0,5%, pH 5,0, rồi đo đường kính vòng thuỷ phân (Lê Xuân Phương, n.d.). Vòng trên thạch CMC thường mờ. Teather và Wood (1982) dựa vào tương tác của Congo red với β-D-glucan còn nguyên để dựng một phép thử nhanh và nhạy cho các chủng có hoạt tính β-glucanase: nơi polysaccharide đã bị cắt, Congo red không còn bám, nên vùng thuỷ phân hiện thành vòng sáng trên nền đỏ.

**Bảng 3.** Đường kính vòng không phải đơn vị hoạt độ

| Cách biểu thị | Định nghĩa | Dùng khi | So sánh được giữa phòng thí nghiệm? |
| --- | --- | --- | --- |
| U (μmol/phút) | lượng enzyme chuyển hoá 1 μmol cơ chất mỗi phút ở điều kiện xác định | assay có đường chuẩn | có, nếu ghi đủ điều kiện |
| katal (mol/s) | đơn vị SI; 1 U = 16,67 nkat | báo cáo theo SI | có |
| Đơn vị Anson | sản phẩm tan trong TCA quy theo tyrosine, thời gian và điều kiện cố định | protease | có điều kiện: phụ thuộc cơ chất |
| Đơn vị Wohlgemuth | quy ước theo dãy pha loãng bậc hai và phản ứng iodine | amylase, sàng lọc | hạn chế |
| mm vòng thuỷ phân | đường kính vùng sáng quanh giếng hoặc khuẩn lạc | sàng lọc chủng | không |

Cách viết công thức U/ml đủ thứ nguyên được trình bày trong bài [đo hoạt độ lipase bằng p-NPP](/blog/hoat-do-enzyme/).

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của phép đo vòng trên đĩa</p>

Đường kính vòng phụ thuộc khuếch tán của enzyme trong thạch (độ dày thạch, khối lượng phân tử enzyme, nồng độ cơ chất) và không tăng tuyến tính với hoạt độ. Chỉ dùng vòng để sàng lọc; định lượng thì dùng assay có đường chuẩn và đơn vị U.

</div>

## 6. Chỉ tiêu vi sinh trong thực phẩm và đối chiếu ISO

**Tổng vi khuẩn hiếu khí (TPC).** Quy trình thực hành dùng thạch PCA, đổ đĩa, ủ 30 °C trong 72 giờ, đếm đĩa có 25–250 khuẩn lạc (Lê Xuân Phương, n.d.). ISO 4833-1:2013 cũng là phương pháp đổ đĩa ở 30 °C, có sửa đổi Amd 1:2022 làm rõ phạm vi (ISO, 2013). FDA BAM lại ủ ở 35 °C trong 48 ± 2 giờ, đếm 15–300 (Zhang et al., 2026). Nhiệt độ và thời gian ủ quyết định vi sinh vật nào kịp mọc thành khuẩn lạc, nên "tổng vi khuẩn hiếu khí" là đại lượng được định nghĩa bởi phương pháp.

**Coliform.** Coliform không phải một nhóm phân loại. Theo FDA BAM, đây là định nghĩa làm việc cho nhóm trực khuẩn Gram âm, kỵ khí tuỳ nghi, lên men lactose sinh acid và khí trong 48 giờ ở 35 °C; nhóm gồm *E. coli* cùng các vi khuẩn đường ruột có kiểu hình tương tự như *Citrobacter*, *Klebsiella* và *Enterobacter* (Feng et al., 2020). Quy trình thực hành định lượng coliform bằng MPN 3 × 3 ống canh thang lactose (LSB), khẳng định trên canh thang BGLB (brilliant green lactose bile) ở 37 °C trong 48 giờ, hoặc đếm khuẩn lạc trên thạch VRB (Lê Xuân Phương, n.d.). Hai cách này tương ứng ISO 4831:2006 (MPN, phù hợp khi mật độ khoảng 1–100/g) và ISO 4832:2006 (đếm khuẩn lạc, khuyến nghị khi trên 100/g); theo mô tả công khai, cả hai cho phép ủ ở 30 °C hoặc 37 °C (ISO, 2006a, 2006b). BAM dùng canh thang LST ủ 35 ± 0,5 °C, đọc ở 24 ± 2 và 48 ± 3 giờ, rồi khẳng định trên BGLB ở 35 °C (Feng et al., 2020). Ba nhiệt độ 30, 35 và 37 °C đều hợp lệ theo chuẩn riêng của chúng, nhưng một báo cáo chỉ ghi một nhiệt độ ủ, theo chuẩn đã chọn.

**Coliform chịu nhiệt và *E. coli*.** Coliform chịu nhiệt (thermotolerant, hay coliform phân) là phần coliform lên men lactose ở nhiệt độ cao. Phần lớn là *E. coli*, nhưng *Klebsiella* cũng làm được, nên giá trị chỉ thị ô nhiễm phân giảm và *E. coli* trở lại làm chỉ thị chính (Feng et al., 2020). Trong BAM, ống EC được ủ ở 44,5 ± 0,2 °C; nhiệt độ này đổi từ 45,5 °C vào tháng 7/2017, một phần vì chủng đối chứng ATCC 25922 mọc kém ở 45,5 °C, và khuẩn lạc nghi ngờ được khẳng định bằng nhuộm Gram và phản ứng IMViC (Feng et al., 2020). ISO 16649-2:2001 đếm *E. coli* dương tính β-glucuronidase trên thạch TBX ở 44 °C; phương pháp này không phát hiện chủng không mọc ở 44 °C và chủng β-glucuronidase âm tính như *E. coli* O157 (ISO, 2001). Với dung sai ±0,2 °C, 44 °C và 44,5 °C là hai điều kiện khác nhau; một báo cáo chỉ nên có một con số, lấy theo tiêu chuẩn đã chọn.

**Nấm men và nấm mốc.** Quy trình thực hành dùng thạch DRBC cho mẫu nhiều nước và DG18 cho mẫu khô (Lê Xuân Phương, n.d.). Cách chia này trùng với bộ ISO 21527: phần 1 dành cho sản phẩm có hoạt độ nước (a_w) lớn hơn 0,95, dùng DRBC và ủ 25 °C (ISO, 2008); phần 2 dành cho sản phẩm có a_w ≤ 0,95.

```mermaid
flowchart TB
    A["10 g mẫu + 90 ml dịch pha loãng<br/>= độ pha loãng 10⁻¹"] --> B["Dãy pha loãng thập phân"]
    B --> C["TPC: PCA, đổ đĩa, 30 °C<br/>ISO 4833-1"]
    B --> D["Coliform: MPN hoặc đếm khuẩn lạc<br/>ISO 4831 / ISO 4832"]
    B --> E["Nấm men, nấm mốc: DRBC / DG18<br/>ISO 21527-1 / -2"]
    D --> F["E. coli: 44 °C<br/>ISO 16649-2, hoặc EC + IMViC"]
```

**Bảng 4.** Quy trình thực hành và chuẩn tham chiếu

| Chỉ tiêu | Quy trình thực hành (Lê Xuân Phương, n.d.) | Chuẩn tham chiếu | Cần ghi rõ |
| --- | --- | --- | --- |
| Tổng vi khuẩn hiếu khí | PCA, đổ đĩa, 30 °C 72 giờ, đếm 25–250 | ISO 4833-1:2013 + Amd 1:2022: đổ đĩa 30 °C; BAM: 35 °C, 48 ± 2 giờ, đếm 15–300 | nhiệt độ, thời gian, khoảng đếm, công thức |
| Coliform (MPN) | 3 × 3 ống LSB, khẳng định BGLB 37 °C 48 giờ | ISO 4831:2006, 1–100/g, 30 °C hoặc 37 °C; BAM: LST, BGLB 35 °C | nhiệt độ ủ; MPN kèm khoảng tin cậy |
| Coliform (đếm khuẩn lạc) | lớp TSA 1–2 giờ, phủ VRB | ISO 4832:2006, trên 100/g, 30 °C hoặc 37 °C | nhiệt độ ủ; bước phục hồi |
| *E. coli* | canh thang EC ở nhiệt độ cao, khẳng định IMViC | BAM: EC 44,5 ± 0,2 °C + IMViC; ISO 16649-2:2001: TBX 44 °C | chủng β-glucuronidase âm (O157) bị bỏ sót |
| Nấm men, nấm mốc | DRBC (mẫu nhiều nước), DG18 (mẫu khô) | ISO 21527-1 (a_w > 0,95; DRBC; 25 °C); ISO 21527-2 (a_w ≤ 0,95) | a_w của mẫu, môi trường |

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của chỉ tiêu vi sinh</p>

Coliform và tổng vi khuẩn hiếu khí là vi sinh vật **chỉ thị**: chúng phản ánh điều kiện vệ sinh và chế biến, không trực tiếp cho biết có mầm bệnh. Mối liên hệ giữa coliform và mầm bệnh được ghi nhận là còn nhiều tranh cãi (Lê Xuân Phương, n.d.), và một số coliform có sẵn tự nhiên trong môi trường (Feng et al., 2020).

</div>

## 7. Bảo quản giống vi sinh vật

Cách đơn giản nhất để giữ chủng là cấy truyền định kỳ sang môi trường mới. Cách tiếp theo là phủ dầu khoáng: parafin lỏng hoặc vaseline trung tính được hấp 121 °C trong 2 giờ, sấy 170 °C trong 1–2 giờ để loại nước, rồi rót lên ống thạch nghiêng đã mọc tốt sao cho lớp dầu cao hơn đỉnh mặt thạch khoảng 1 cm (Lê Xuân Phương, n.d.). Lớp dầu nhằm hạn chế mặt thạch khô đi và giảm trao đổi khí.

Cả hai cách đều giữ tế bào ở trạng thái còn trao đổi chất, và mỗi lần cấy truyền là một lần chọn lọc, nên chủng có thể mất dần đặc tính như khả năng sinh enzyme hay kháng sinh. Prakash, Nimonkar và Shouche (2013) tổng quan các phương pháp bảo quản với trọng tâm là trữ lạnh sâu (cryopreservation) và đông khô (lyophilization), hai cách đưa tế bào về trạng thái gần như ngừng trao đổi chất. Nhóm tác giả phân tích các yếu tố ảnh hưởng tới tỉ lệ sống sau bảo quản và tới sự ổn định kiểu gen, kiểu hình.

**Bảng 5.** So sánh định tính bốn phương pháp bảo quản

| Phương pháp | Thiết bị | Trạng thái tế bào | Rủi ro chính |
| --- | --- | --- | --- |
| Cấy truyền định kỳ | tủ ấm, tủ lạnh | còn sinh trưởng chậm | nhiễm tạp, biến đổi đặc tính qua nhiều lần cấy |
| Phủ dầu khoáng | nồi hấp, tủ sấy | trao đổi chất chậm | vẫn cần kiểm tra định kỳ |
| Đông khô | máy đông khô | gần như ngừng trao đổi chất | tổn thương khi làm khô; chi phí thiết bị |
| Trữ lạnh sâu có chất bảo vệ lạnh (ví dụ glycerol) | tủ âm sâu hoặc nitrogen lỏng | gần như ngừng trao đổi chất | tổn thương khi đông và rã đông; sự cố mất điện |

Bảng không ghi thời gian bảo quản vì con số này thay đổi theo loài và quy trình. Chủng cần giữ lâu dài nên có bản lưu đông khô hoặc trữ lạnh; cấy truyền dùng cho bản làm việc.

## 8. Checklist cho một báo cáo vi sinh so sánh được

Trước khi nộp báo cáo, kiểm mười điểm sau:

1. Khoảng đếm đã dùng (ví dụ 15–300 hay 25–250) và đĩa nào bị loại.
2. Công thức tính: trung bình có trọng số theo lượng mẫu.
3. Đơn vị đúng loại: CFU/g, CFU/ml, MPN/g hay MPN/100 ml; tế bào/ml chỉ cho buồng đếm.
4. MPN kèm khoảng tin cậy 95% và bảng hoặc phần mềm đã dùng.
5. Chủng kiểm chuẩn (QC) và kết quả của nó.
6. Môi trường, nhiệt độ và thời gian ủ, kèm dung sai.
7. Đối chứng âm (môi trường không cấy) và đối chứng dương (chủng đã biết).
8. Số đĩa mỗi độ pha loãng và số mẫu độc lập.
9. Tiêu chuẩn đã theo, đủ số hiệu và năm (ví dụ ISO 4833-1:2013, ISO 7218:2024).
10. Giới hạn phát hiện, và cách báo cáo khi mọi đĩa đều không có khuẩn lạc.

**Hướng hiện đại.** Các phương pháp nuôi cấy trên mất một đến vài ngày và chỉ thấy vi sinh vật mọc được trên môi trường đã chọn. Bên cạnh chúng có phương pháp nhanh như môi trường tạo màu, hệ thống tự động và phương pháp phân tử như PCR định lượng (qPCR). qPCR đếm bản sao DNA chứ không đếm tế bào sống, nên nó trả lời một câu hỏi khác với CFU. Muốn so một phương pháp mới với nuôi cấy, bạn vẫn phải hiểu nuôi cấy đo cái gì và sai ở đâu.

Lần tới khi so hai con số CFU/g từ hai phòng thí nghiệm, hãy hỏi trước ba câu: họ đếm trong khoảng nào, tính theo công thức nào, ủ ở nhiệt độ nào.

## Câu hỏi thường gặp

**CFU/g có bằng số vi khuẩn trong một gam không?** Không hẳn. Một CFU có thể là một cụm hoặc chuỗi tế bào, và tế bào không mọc trên môi trường đã chọn sẽ không được đếm. CFU/g là số đơn vị mọc được trong điều kiện của phương pháp.

**Coliform có phải là *E. coli* không?** Không. Coliform là định nghĩa làm việc cho nhóm trực khuẩn Gram âm lên men lactose sinh khí trong 48 giờ ở 35 °C; *E. coli* chỉ là một thành viên và cần bước khẳng định riêng như EC kèm IMViC hoặc ISO 16649-2.

**MPN 43 nghĩa là mẫu có đúng 43 vi khuẩn mỗi gam?** Không. Đó là mật độ có khả năng nhất; với kết quả 3-1-0 trong thiết kế 3 ống, khoảng tin cậy 95% là 9–180 MPN/g. MPN cho biết bậc độ lớn, không phân biệt được hai mẫu chênh nhau dưới vài lần.

**Nên đếm 15–300 hay 25–250 khuẩn lạc mỗi đĩa?** Cả hai đều có chuẩn đứng sau: ISO và BAM (từ tháng 3/2025) dùng 15–300, APHA dùng 25–250 (Zhang et al., 2026). Cận dưới 15 giữ được nhiều dữ liệu hơn cho mẫu mật độ thấp nhưng chấp nhận sai số Poisson khoảng ±51% thay vì ±39%. Chọn theo chuẩn mà phòng thí nghiệm của bạn áp dụng, và ghi khoảng đó vào báo cáo.

## Tài liệu tham khảo

Anson, M. L. (1938). The estimation of pepsin, trypsin, papain, and cathepsin with hemoglobin. *Journal of General Physiology, 22*(1), 79–89. https://doi.org/10.1085/jgp.22.1.79

Association of Public Health Laboratories. (n.d.). *Gram stain bench guide: A reference guide to Gram stain preparation, interpretation and troubleshooting*. https://aphl.org/resources/resource-detail/gram-stain-bench-guide

Bartholomew, J. W., & Mittwer, T. (1952). The Gram stain. *Bacteriological Reviews, 16*(1), 1–29. https://doi.org/10.1128/br.16.1.1-29.1952

Bauer, A. W., Kirby, W. M. M., Sherris, J. C., & Turck, M. (1966). Antibiotic susceptibility testing by a standardized single disk method. *American Journal of Clinical Pathology, 45*(4_ts), 493–496. https://doi.org/10.1093/ajcp/45.4_ts.493

Beveridge, T. J. (1990). Mechanism of gram variability in select bacteria. *Journal of Bacteriology, 172*(3), 1609–1620. https://doi.org/10.1128/jb.172.3.1609-1620.1990

Beveridge, T. J., & Davies, J. A. (1983). Cellular responses of *Bacillus subtilis* and *Escherichia coli* to the Gram stain. *Journal of Bacteriology, 156*(2), 846–858. https://doi.org/10.1128/jb.156.2.846-858.1983

Blodgett, R. (2023). *BAM Appendix 2: Most probable number from serial dilutions* (August 2023 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-appendix-2-most-probable-number-serial-dilutions

Breed, R. S., & Dotterrer, W. D. (1916). The number of colonies allowable on satisfactory agar plates. *Journal of Bacteriology, 1*(3), 321–331. https://doi.org/10.1128/jb.1.3.321-331.1916

Clinical and Laboratory Standards Institute. (2024). *M02: Performance standards for antimicrobial disk susceptibility tests* (14th ed.). https://clsi.org/shop/standards/m02/

Cochran, W. G. (1950). Estimation of bacterial densities by means of the "most probable number". *Biometrics, 6*(2), 105–116. https://doi.org/10.2307/3001491

European Committee on Antimicrobial Susceptibility Testing. (2025). *EUCAST disk diffusion method for antimicrobial susceptibility testing* (Version 13.0). https://www.eucast.org/ast_of_bacteria/disk_diffusion_methodology

Feng, P., Weagant, S. D., Grant, M. A., & Burkhardt, W. (2020). *BAM Chapter 4: Enumeration of Escherichia coli and the coliform bacteria* (October 2020 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-chapter-4-enumeration-escherichia-coli-and-coliform-bacteria

International Organization for Standardization. (2001). *ISO 16649-2:2001 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of beta-glucuronidase-positive Escherichia coli — Part 2: Colony-count technique at 44 °C using 5-bromo-4-chloro-3-indolyl beta-D-glucuronide*. ISO.

International Organization for Standardization. (2006a). *ISO 4831:2006 Microbiology of food and animal feeding stuffs — Horizontal method for the detection and enumeration of coliforms — Most probable number technique*. ISO. https://www.iso.org/standard/38280.html

International Organization for Standardization. (2006b). *ISO 4832:2006 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of coliforms — Colony-count technique*. ISO. https://www.iso.org/standard/38282.html

International Organization for Standardization. (2008). *ISO 21527-1:2008 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of yeasts and moulds — Part 1: Colony count technique in products with water activity greater than 0,95*. ISO. https://www.iso.org/standard/38275.html

International Organization for Standardization. (2013). *ISO 4833-1:2013 Microbiology of the food chain — Horizontal method for the enumeration of microorganisms — Part 1: Colony count at 30 °C by the pour plate technique* (Amd 1:2022). ISO. https://www.iso.org/standard/53728.html

International Organization for Standardization. (2024). *ISO 7218:2024 Microbiology of the food chain — General requirements and guidance for microbiological examinations*. ISO.

Jarvis, B., Wilrich, C., & Wilrich, P.-T. (2010). Reconsideration of the derivation of Most Probable Numbers, their standard deviations, confidence bounds and rarity values. *Journal of Applied Microbiology, 109*(5), 1660–1667. https://doi.org/10.1111/j.1365-2672.2010.04792.x

Jennison, M. W., & Wadsworth, G. P. (1940). Evaluation of the errors involved in estimating bacterial numbers by the plating method. *Journal of Bacteriology, 39*(4), 389–397. https://doi.org/10.1128/jb.39.4.389-397.1940

Kwolek-Mirek, M., & Zadrag-Tecza, R. (2014). Comparison of methods used for assessing the viability and vitality of yeast cells. *FEMS Yeast Research, 14*(7), 1068–1079. https://doi.org/10.1111/1567-1364.12202

Lê Xuân Phương. (n.d.). *Thí nghiệm vi sinh vật học* (Phần II) [Tài liệu thực hành].

McCrady, M. H. (1915). The numerical interpretation of fermentation-tube results. *Journal of Infectious Diseases, 17*(1), 183–212. https://doi.org/10.1093/infdis/17.1.183

Nguyễn Lân Dũng. (n.d.). *Giáo trình vi sinh vật học*.

Prakash, O., Nimonkar, Y., & Shouche, Y. S. (2013). Practice and prospects of microbial preservation. *FEMS Microbiology Letters, 339*(1), 1–9. https://doi.org/10.1111/1574-6968.12034

Schaeffer, A. B., & Fulton, M. D. (1933). A simplified method of staining endospores. *Science, 77*(1990), 194. https://doi.org/10.1126/science.77.1990.194

Teather, R. M., & Wood, P. J. (1982). Use of Congo red–polysaccharide interactions in enumeration and characterization of cellulolytic bacteria from the bovine rumen. *Applied and Environmental Microbiology, 43*(4), 777–780. https://doi.org/10.1128/aem.43.4.777-780.1982

Tomasiewicz, D. M., Hotchkiss, D. K., Reinbold, G. W., Read, R. B., & Hartman, P. A. (1980). The most suitable number of colonies on plates for counting. *Journal of Food Protection, 43*(4), 282–286. https://doi.org/10.4315/0362-028X-43.4.282

Zhang, G., Ferguson, M., & Blodgett, R. J. (2026). *BAM Chapter 3: Aerobic plate count* (January 2026 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-chapter-3-aerobic-plate-count
