---
title: 'Bằng chứng và cơ chế tiến hoá: năm nhân tố, loài và hình thành loài'
type: article
tags:
  - article
  - biology
  - evolutionary-biology
  - population-genetics
  - speciation
section: Sinh học
folder: Sinh học / Kiến thức chung / E - Tiến hoá
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 17 - Bằng chứng và cơ chế
  tiến hoá.md
url: /blog/bang-chung-va-co-che-tien-hoa/
topic: biology
updated: '2026-12-06'
date: '2026-12-06'
status: draft
order: 17
translationUrl: /en/blog/bang-chung-va-co-che-tien-hoa/
translationTitle: 'Evidence and Mechanisms of Evolution: Five Forces, Species, and Speciation'
description: >-
  Bằng chứng tiến hoá, năm nhân tố tiến hoá, Hardy–Weinberg, khái niệm loài Mayr
  và đa bội hoá, đối chiếu nguồn hiện đại, có số liệu và code.
isIndex: false
---
Tiến hoá nhỏ (microevolution) là sự thay đổi tần số alen trong quần thể qua các thế hệ, do năm nhân tố gây ra: đột biến, chọn lọc tự nhiên, dòng gen, phiêu bạt di truyền và giao phối không ngẫu nhiên. Bằng chứng cho quá trình này đến từ hoá thạch được định tuổi tuyệt đối, giải phẫu so sánh, sinh học phân tử và cả những thí nghiệm theo dõi được trong một đời người, như thí nghiệm tiến hoá dài hạn ở *E. coli* đã vượt 60.000 thế hệ (Good et al., 2017). Bài này đặt khung kiến thức phổ thông "bằng chứng – nhân tố – loài – hình thành loài" cạnh các nguồn hiện đại, kèm con số cụ thể: carbon-14 chỉ dùng được cho mẫu trẻ hơn khoảng 55 nghìn năm, tốc độ đột biến ở người khoảng 2,5 × 10⁻⁸ mỗi nucleotide mỗi thế hệ, và đa bội hoá đi kèm khoảng 15% sự kiện hình thành loài ở thực vật hạt kín. Bài dành cho học sinh chuyên Sinh, sinh viên năm đầu và giáo viên muốn hiểu phần tiến hoá ở mức chính xác của giáo trình đại học.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- ✔ **Được hỗ trợ:** bốn nhóm bằng chứng; định nghĩa tiến hoá nhỏ là thay đổi cấu trúc di truyền quần thể; năm nhân tố đặt đối xứng với năm điều kiện Hardy–Weinberg; khái niệm loài dựa trên cách li sinh sản.
- ≈ **Cần nói kỹ hơn:** phiêu bạt xảy ra ở mọi quần thể hữu hạn chứ không chỉ khi có thiên tai; tốc độ đột biến phải kèm đơn vị; giao phối không ngẫu nhiên có thể tăng hoặc giảm dị hợp; thuyết trung tính bổ sung cho học thuyết tổng hợp.
- ✘ **Cách nói rút gọn dễ sai:** "định tuổi hoá thạch khủng long bằng carbon-14", "ruột thừa vô chức năng", "chọn lọc tự nhiên luôn làm nghèo vốn gen", "đa bội là con đường chủ yếu tạo loài ở cây có hoa".

</div>

## 1. Tiến hoá nhỏ và khung "bằng chứng – nhân tố – loài"

Ở bậc phổ thông, phần tiến hoá thường được dạy theo bốn khối: bằng chứng (hoá thạch, giải phẫu so sánh, tế bào học, sinh học phân tử); cơ chế, tóm trong "năm nhân tố tiến hoá" đặt đối xứng với năm điều kiện Hardy–Weinberg; khái niệm loài sinh học của Ernst Mayr; và ba con đường hình thành loài (khác khu vực địa lí, cùng khu vực, đa bội hoá). Giáo trình đại học như *Campbell Biology* và *Evolution* của Futuyma và Kirkpatrick vẫn dùng đúng bộ xương ấy (Campbell et al., n.d.; Futuyma & Kirkpatrick, 2017). Khác biệt nằm ở độ phân giải: bằng chứng hiện đại có số đo, mô hình có giả thuyết không, và có những lớp mà chương trình phổ thông chỉ lướt qua, như thuyết tiến hoá trung tính.

Bài tách mỗi khối thành những mệnh đề kiểm chứng được, đặt từng mệnh đề cạnh giáo trình chuẩn và ít nhất một nghiên cứu sơ cấp hoặc tổng quan, rồi xếp vào một trong ba mức: **được hỗ trợ**, **cần nói kỹ hơn**, hoặc **cách nói rút gọn dễ sai**.

```mermaid
flowchart TB
    A["Khung kiến thức phổ thông"] --> B["Tách thành mệnh đề kiểm chứng được"]
    B --> C["Đối chiếu giáo trình chuẩn"]
    B --> D["Đối chiếu nghiên cứu sơ cấp / tổng quan"]
    C --> E["Xếp mức"]
    D --> E
    E --> F["Được hỗ trợ"]
    E --> G["Cần nói kỹ hơn"]
    E --> H["Cách nói rút gọn dễ sai"]
```

Nguồn trong bài là công trình kinh điển hoặc tổng quan có uy tín. Phần toán di truyền quần thể chỉ dùng mức cần thiết (p² + 2pq + q² = 1 và công thức dòng gen); phần chi tiết hơn nằm ở bài [Di truyền học quần thể](/blog/di-truyen-hoc-quan-the/). Tiến hoá lớn và niên đại địa chất để sang bài [Sự phát sinh và phát triển của sự sống](/blog/su-phat-sinh-va-phat-trien-cua-su-song/).

## 2. Bằng chứng tiến hoá: từ hoá thạch đến genome

### 2.1. Hoá thạch và định tuổi phóng xạ

Hoá thạch là bằng chứng trực tiếp: di tích của sinh vật được giữ trong đá. Muốn dùng nó làm bằng chứng tiến hoá, cần biết hoá thạch nào cổ hơn. Thứ tự tương đối đến từ địa tầng, lớp dưới thường cổ hơn lớp trên. Tuổi tuyệt đối đến từ đồng hồ phóng xạ: một đồng vị mẹ phân rã thành đồng vị con với thời gian bán rã cố định, nên tỉ lệ con/mẹ cho biết đã trôi qua bao lâu (Campbell et al., n.d.).

Nguyên tắc đó đúng, nhưng chọn đồng vị nào thì quan trọng. Carbon-14 có thời gian bán rã khoảng 5.730 năm (Campbell et al., n.d.). Sau khoảng mười chu kỳ bán rã, lượng carbon-14 còn lại quá ít để đo tin cậy. Đường chuẩn hiệu chỉnh quốc tế IntCal20 cho tuổi carbon phóng xạ chỉ bao phủ 0–55 nghìn năm trước (Reimer et al., 2020). Carbon-14 hợp với xương, gỗ, than trong khảo cổ học và kỷ Đệ tứ muộn, không hợp với hoá thạch khủng long hay trilobite.

Hoá thạch hàng triệu đến hàng trăm triệu năm được định tuổi gián tiếp. Đá trầm tích chứa hoá thạch thường không định tuổi trực tiếp được, nhưng các lớp tro núi lửa xen giữa thì được: tinh thể zircon kết tinh trong magma chứa uranium và gần như không chứa chì lúc hình thành. Uranium-238 có thời gian bán rã khoảng 4,5 tỷ năm (Campbell et al., n.d.). Định tuổi U–Pb trên zircon có thể cho tuổi của lớp tro kẹp trong đá chứa hoá thạch với độ chính xác 0,1% hoặc tốt hơn; phương pháp chính còn lại cho lớp tro là Ar–Ar trên các khoáng như feldspar hay biotite (Bowring et al., 2006). Hoá thạch nằm giữa hai lớp tro đã định tuổi thì có tuổi nằm giữa hai giá trị đó.

**Bảng 1.** Một số đồng hồ phóng xạ dùng trong cổ sinh vật học

| Hệ đồng vị | Thời gian bán rã | Khoảng tuổi dùng được | Mẫu thường dùng | Nguồn |
|---|---|---|---|---|
| ¹⁴C → ¹⁴N | ≈ 5.730 năm | 0–55 nghìn năm (theo IntCal20) | Xương, gỗ, than, vỏ | Campbell et al. (n.d.); Reimer et al. (2020) |
| ²³⁸U → ²⁰⁶Pb | ≈ 4,5 tỷ năm | Hàng triệu đến hàng tỷ năm | Zircon trong tro núi lửa | Campbell et al. (n.d.); Bowring et al. (2006) |
| ⁴⁰Ar/³⁹Ar | Không áp dụng trực tiếp (phương pháp đo tỉ lệ đồng vị argon) | Hàng triệu năm trở lên | Feldspar, biotite trong tro núi lửa | Bowring et al. (2006) |

Thứ tự hoá thạch còn là một dự đoán kiểm chứng được: nếu tetrapod tiến hoá từ cá, hoá thạch cá phải xuất hiện ở tầng cổ hơn hoá thạch tetrapod trên cạn, và thực tế đúng như vậy (Campbell et al., n.d.).

### 2.2. Giải phẫu so sánh: tương đồng, tương tự, tiêu giảm và tương đồng sâu

Cơ quan tương đồng (homologous structure) có cùng nguồn gốc nhưng có thể khác chức năng. Chi trước của người, mèo, cá voi và dơi cùng một kiểu xương: xương cánh tay, hai xương cẳng tay, xương cổ tay và các ngón. Kiểu cấu trúc chung đó phản ánh tổ tiên chung, còn sự khác biệt phản ánh tiến hoá phân li (divergent evolution). Kiểu chi năm ngón có thể thấy rõ trên [bộ xương ếch](/blog/bo-xuong-ech-va-nguon-goc-luong-cu/). Tương đồng còn thấy ở phôi: mọi phôi động vật có xương sống đều có đuôi sau hậu môn và túi hầu ở một giai đoạn phát triển (Campbell et al., n.d.).

Cơ quan tương tự (analogous structure) có chức năng giống nhau nhưng khác nguồn gốc, như cánh chim và cánh côn trùng. Chúng là sản phẩm của tiến hoá đồng quy (convergent evolution): các dòng dõi khác nhau chịu áp lực chọn lọc giống nhau.

Ranh giới giữa hai khái niệm này không cố định mà tuỳ cấp độ so sánh. Mắt ruồi giấm và mắt chuột khác hẳn nhau về cấu tạo. Nhưng khi Halder et al. (1995) cho gene *eyeless* của ruồi giấm, đồng đẳng với gene *Small eye*/*Pax6* ở chuột, biểu hiện ở sai vị trí, ruồi mọc thêm mắt trên cánh, chân và râu. Hiện tượng các cấu trúc khác nguồn gốc về hình thái dùng chung một mạng gene điều hoà cổ xưa được gọi là tương đồng sâu (deep homology) (Shubin et al., 2009). Mắt ruồi và mắt chuột tương tự ở cấp cơ quan nhưng có thành phần tương đồng ở cấp gene.

Cơ quan thoái hoá, hay chính xác hơn là cơ quan tiêu giảm (vestigial structure), là cấu trúc nhỏ đi so với dạng tương đồng ở loài họ hàng. Ví dụ hay được nêu là ruột thừa người so với manh tràng lớn của thú ăn cỏ. Gọi ruột thừa là tiêu giảm so với manh tràng thì đúng; gọi nó "không còn chức năng" thì không khớp dữ liệu. Smith et al. (2009) so sánh giải phẫu nhiều loài thú và thấy ruột thừa đã tiến hoá độc lập ít nhất hai lần và được duy trì ít nhất 80 triệu năm. Một cấu trúc vô dụng khó tồn tại lâu như thế. Giả thuyết được các tác giả nêu là ruột thừa làm nơi trú ẩn cho vi khuẩn cộng sinh đường ruột.

**Bảng 2.** Các cặp cơ quan và cách xếp loại hiện đại

| Ví dụ | Xếp loại kinh điển | Cách hiểu hiện nay |
|---|---|---|
| Chi trước người – cánh dơi – vây cá voi | Tương đồng | Tương đồng; tiến hoá phân li từ chi năm ngón |
| Cánh chim – cánh côn trùng | Tương tự | Tương tự ở cấp cơ quan; tiến hoá đồng quy |
| Mắt ruồi giấm – mắt chuột | Tương tự | Tương tự về cấu tạo, tương đồng sâu ở cấp gene điều hoà (Halder et al., 1995; Shubin et al., 2009) |
| Ruột thừa người – manh tràng thú ăn cỏ | Thoái hoá | Tiêu giảm về kích thước nhưng có giả thuyết chức năng, duy trì ≥ 80 triệu năm (Smith et al., 2009) |

### 2.3. Tế bào học và sinh học phân tử

Thuyết tế bào nói mọi sinh vật được cấu tạo từ tế bào và tế bào chỉ sinh ra từ tế bào có trước. Ở cấp phân tử, mọi sinh vật dùng DNA làm vật chất di truyền, dùng bốn loại nucleotide, dùng mã di truyền gần như chung và dựng protein từ khoảng 20 loại amino acid (Campbell et al., n.d.). Theobald (2010) đưa ý tưởng nguồn gốc chung vào một kiểm định thống kê chính thức: so sánh mô hình tổ tiên chung phổ quát (universal common ancestry) với các mô hình nhiều nguồn gốc trên dữ liệu trình tự protein, và kết quả ủng hộ tổ tiên chung.

Mức độ giống nhau về trình tự DNA hay protein phản ánh quan hệ họ hàng: hai loài tách nhau càng gần đây thì trình tự càng giống. Từ đây sinh ra phát sinh chủng loại phân tử (molecular phylogenetics), dựng cây tiến hoá từ trình tự. Hug et al. (2016) dựng cây sự sống từ dữ liệu genome, gồm hơn 1.000 sinh vật chưa nuôi cấy được trong phòng thí nghiệm, và thấy vi khuẩn chiếm phần lớn đa dạng tiến hoá, trong đó có một nhánh phát xạ lớn gồm toàn sinh vật chưa có đại diện phân lập.

```mermaid
flowchart TB
    LUCA["Tổ tiên chung phổ quát"] --> B["Vi khuẩn (Bacteria)"]
    LUCA --> AE["Archaea + Eukarya"]
    AE --> A["Archaea"]
    AE --> E["Sinh vật nhân thực (Eukarya)"]
```

Sơ đồ chỉ là khung ý tưởng; cây đầy đủ của Hug et al. (2016) có hàng nghìn nhánh, và vị trí chính xác của sinh vật nhân thực so với Archaea vẫn đang được nghiên cứu.

Tốc độ tích luỹ khác biệt trình tự còn cho phép ước lượng thời gian phân li, gọi là đồng hồ phân tử (molecular clock). Đồng hồ này chạy tương đối đều chính vì phần lớn thay thế ở cấp phân tử là trung tính, ý tưởng của Kimura (1968) sẽ bàn ở mục 3.3.

## 3. Năm nhân tố tiến hoá dưới lăng kính di truyền quần thể

### 3.1. Hardy–Weinberg là giả thuyết không

Hardy (1908) chỉ ra rằng trong một quần thể giao phối ngẫu nhiên, tần số alen không tự thay đổi qua các thế hệ, và tần số kiểu gen ổn định ở tỉ lệ p² : 2pq : q². Trạng thái này chỉ giữ được khi năm điều kiện cùng thoả mãn: không đột biến, giao phối ngẫu nhiên, không chọn lọc, quần thể rất lớn và không có dòng gen (Campbell et al., n.d.). Chính vì thế định luật được dùng như một giả thuyết không (null model): nếu tần số kiểu gen quan sát lệch khỏi kỳ vọng, có ít nhất một điều kiện bị vi phạm, tức là có một nhân tố tiến hoá đang tác động hoặc giao phối không ngẫu nhiên.

Cách đặt năm nhân tố đối xứng với năm điều kiện là đúng về cấu trúc, kèm hai lưu ý. Thứ nhất, "quần thể rất lớn" trong mô hình nghĩa là vô hạn; mọi quần thể thật đều hữu hạn nên đều có phiêu bạt ở một mức nào đó. Thứ hai, giao phối ngẫu nhiên đưa tần số kiểu gen về p² : 2pq : q² chỉ sau một thế hệ, nhưng tự nó không tạo ra tiến hoá.

**Bảng 3.** Năm nhân tố tiến hoá theo bốn tiêu chí

| Điều kiện Hardy–Weinberg bị vi phạm | Nhân tố | Đổi tần số alen? | Có hướng? | Tác động lên đa dạng di truyền |
|---|---|---|---|---|
| Không đột biến | Đột biến | Có (rất chậm) | Vô hướng | Tăng |
| Không chọn lọc | Chọn lọc tự nhiên | Có | Có hướng (theo thích nghi) | Giảm (có hướng, thanh lọc) hoặc duy trì (cân bằng) |
| Không có dòng gen | Dòng gen | Có | Kéo về tần số quần thể cho | Tăng trong quần thể nhận, giảm khác biệt giữa các quần thể |
| Quần thể vô hạn | Phiêu bạt di truyền | Có | Vô hướng | Giảm |
| Giao phối ngẫu nhiên | Giao phối không ngẫu nhiên | Không (chỉ đổi tần số kiểu gen) | — | Cận huyết, lựa chọn dương: tăng đồng hợp; lựa chọn âm: tăng dị hợp |

Muốn dùng Hardy–Weinberg như giả thuyết không, bạn tính tần số alen từ số liệu, suy ra số kiểu gen kỳ vọng, rồi so bằng kiểm định χ². Đoạn code dưới đây chạy trên một mẫu giả định gồm 100 cá thể.

```python
# Cần scipy: pip install scipy
from scipy.stats import chi2

# Dữ liệu giả định: số cá thể mỗi kiểu gen, n = 100
obs = {"AA": 50, "Aa": 30, "aa": 20}
n = sum(obs.values())
p = (2*obs["AA"] + obs["Aa"]) / (2*n)       # tần số alen A
q = 1 - p
exp = {"AA": p**2*n, "Aa": 2*p*q*n, "aa": q**2*n}
x2 = sum((obs[g] - exp[g])**2 / exp[g] for g in obs)
pval = chi2.sf(x2, df=1)   # 3 lớp − 1 − 1 tham số ước lượng (p)
print(f"p = {p:.2f}; kỳ vọng = { {g: round(v, 1) for g, v in exp.items()} }")
print(f"chi2 = {x2:.2f}; p-value = {pval:.4f}")
# p = 0.65; kỳ vọng = {'AA': 42.3, 'Aa': 45.5, 'aa': 12.2}
# chi2 = 11.60; p-value = 0.0007
```

Số dị hợp quan sát (30) ít hơn hẳn kỳ vọng (45,5), p-value nhỏ, nên bác bỏ giả thuyết quần thể đang ở cân bằng. Thiếu dị hợp kiểu này gợi ý cận huyết hoặc quần thể bị chia nhỏ. Kiểm định chỉ nói "có lệch", không nói nhân tố nào gây lệch. Hai lỗi hay gặp: dùng bậc tự do 2 thay vì 1 (quên trừ tham số p ước lượng từ chính dữ liệu), và kết luận "quần thể không tiến hoá" khi không bác bỏ được giả thuyết không. Với mẫu nhỏ, hoặc khi một lớp kiểu gen có số kỳ vọng dưới 5, kiểm định χ² cũng kém tin cậy.

### 3.2. Từng nhân tố

**Đột biến** là nguồn biến dị sơ cấp, xảy ra ngẫu nhiên, không theo hướng có lợi cho sinh vật (Campbell et al., n.d.). Con số tốc độ đột biến nào cũng phải đi kèm đơn vị: tính theo nucleotide hay theo cả gene, mỗi thế hệ hay mỗi lần phân bào. Đo theo từng vị trí nucleotide, Nachman và Crowell (2000) ước lượng tốc độ ở người khoảng 2,5 × 10⁻⁸ mỗi nucleotide mỗi thế hệ, tương đương khoảng 175 đột biến mới trong mỗi bộ gen lưỡng bội. Một gene dài hàng nghìn nucleotide, nên tốc độ tính trên cả gene sẽ lớn hơn tốc độ theo nucleotide nhiều bậc. Hai con số thuộc hai đơn vị khác nhau thì không đặt cạnh nhau để so được. Chi tiết về các dạng đột biến có ở bài [Đột biến gen](/blog/dot-bien-gen/).

**Chọn lọc tự nhiên** là cơ chế duy nhất liên tục tạo ra tiến hoá thích nghi (Campbell et al., n.d.). Có ba kiểu thường được phân biệt: chọn lọc ổn định giữ kiểu hình trung bình, chọn lọc có hướng đẩy giá trị trung bình về một phía, chọn lọc phân hoá ưu tiên hai cực.

Câu "chọn lọc tự nhiên làm nghèo vốn gen" chỉ đúng với vài kiểu chọn lọc. Chọn lọc có hướng và chọn lọc thanh lọc (loại alen có hại) quả thật làm giảm biến dị. Nhưng chọn lọc cân bằng (balancing selection) lại giữ nhiều alen trong quần thể. Ví dụ kinh điển là ưu thế dị hợp ở gene hemoglobin: người mang một alen HbS được bảo vệ phần nào trước sốt rét do *Plasmodium falciparum* (Allison, 1954), nên ở vùng có sốt rét, alen HbS được giữ lại dù người đồng hợp HbS bị bệnh hồng cầu hình liềm. Kiểu thứ hai là chọn lọc phụ thuộc tần số: ở một loài cá ăn vảy, cá thể miệng lệch trái và lệch phải luân phiên chiếm ưu thế, nên tỉ lệ hai dạng dao động quanh 50% (Campbell et al., n.d.). Charlesworth (2006) tổng quan cách chọn lọc cân bằng duy trì đa hình và để lại dấu vết trên trình tự DNA lân cận.

Chọn lọc nhân tạo theo cùng logic, chỉ khác người chọn là con người; ứng dụng trong nông nghiệp có ở bài [Ứng dụng di truyền học vào chọn giống](/blog/ung-dung-di-truyen-hoc-vao-chon-giong/).

**Dòng gen (gene flow)**, hay di – nhập gen, là sự di chuyển alen giữa các quần thể qua cá thể hoặc giao tử. Gọi m là tỉ lệ cá thể nhập cư trong quần thể sau khi trộn, tần số alen sau trộn là:

$$p' = (1 - m)\,p_{nhận} + m\,p_{cho}$$

Biến đổi đại số cho công thức tính m từ tần số quan sát: $m = \dfrac{p' - p_{nhận}}{p_{cho} - p_{nhận}}$. Ví dụ quần thể nhận có p = 0,2, quần thể cho có p = 0,8, m = 0,1 thì p' = 0,26: dòng gen kéo hai quần thể về gần nhau. Nó làm giàu vốn gen quần thể nhận và giảm khác biệt giữa các quần thể; nó cũng có thể đưa alen kém thích nghi vào và cản trở thích nghi cục bộ.

**Phiêu bạt di truyền (genetic drift)** là thay đổi ngẫu nhiên tần số alen do lấy mẫu giao tử ở mỗi thế hệ. Thiên tai, dịch bệnh làm quần thể giảm đột ngột là hiệu ứng thắt cổ chai (bottleneck effect); một nhóm nhỏ rời đi lập quần thể mới là hiệu ứng kẻ sáng lập (founder effect) (Campbell et al., n.d.). Cả hai là trường hợp đặc biệt. Phiêu bạt xảy ra ở mọi thế hệ của mọi quần thể hữu hạn, và cường độ của nó tăng khi kích thước quần thể giảm (Wright, 1931).

![Dữ liệu mô phỏng theo mô hình Wright–Fisher: 10 dòng lặp, tần số ban đầu 0,5, không có chọn lọc](/vault-assets/bv-17-bang-chung-va-co-che-tien-hoa-1-8b0ba250.webp)
*Hình 1. Dữ liệu mô phỏng theo mô hình Wright–Fisher: 10 dòng lặp, tần số ban đầu 0,5, không có chọn lọc. Ở N = 20, phần lớn dòng mất hẳn hoặc cố định alen trong 100 thế hệ; ở N = 500, tần số chỉ trôi chậm quanh giá trị ban đầu.*

Mô hình ở Hình 1 không có chọn lọc, chỉ có lấy mẫu ngẫu nhiên 2N bản sao gene mỗi thế hệ. Dị hợp kỳ vọng giảm theo công thức $H_t = H_0 \left(1 - \frac{1}{2N}\right)^t$, nên quần thể nhỏ mất biến dị nhanh hơn nhiều. Nei et al. (1975) phân tích hiệu ứng thắt cổ chai lên biến dị di truyền theo hướng này. Mức thiệt hại phụ thuộc vào quần thể bị thu nhỏ đến đâu và giữ ở kích thước nhỏ bao lâu: theo công thức trên, mỗi thế hệ ở kích thước nhỏ là thêm một lần nhân với hệ số $(1 - 1/2N)$.

**Giao phối không ngẫu nhiên** làm thay đổi tần số kiểu gen nhưng không làm thay đổi tần số alen (Futuyma & Kirkpatrick, 2017). Tự phối và cận huyết tăng tỉ lệ đồng hợp, làm lộ alen lặn có hại và gây suy thoái cận huyết (inbreeding depression) (Charlesworth & Willis, 2009). Giao phối lựa chọn dương (cá thể giống nhau ưu tiên kết đôi) cũng tăng đồng hợp ở gene liên quan. Ngược lại, giao phối lựa chọn âm (cá thể khác nhau ưu tiên kết đôi) làm tăng dị hợp (Futuyma & Kirkpatrick, 2017). Câu "giao phối không ngẫu nhiên làm tăng đồng hợp" vì thế đúng với cận huyết và lựa chọn dương, nhưng sai với lựa chọn âm.

### 3.3. Thuyết trung tính và "tổng hợp mở rộng"

Đến cuối thập niên 1960, dữ liệu trình tự protein cho thấy tốc độ thay thế amino acid khá đều và cao. Kimura (1968) lập luận rằng tốc độ ấy quá cao để giải thích hoàn toàn bằng chọn lọc; phần lớn thay thế ở cấp phân tử là trung tính, không có lợi cũng không có hại, và được cố định nhờ phiêu bạt. Ohta (1973) mở rộng thành thuyết gần trung tính: nhiều đột biến hơi có hại, số phận của chúng tuỳ kích thước quần thể; ở quần thể nhỏ, phiêu bạt lấn át chọn lọc yếu.

Thuyết trung tính hay bị trình bày như một giai đoạn kế tiếp, thay thế học thuyết tổng hợp hiện đại. Thực ra nó bổ sung ở cấp phân tử: phần lớn thay đổi trình tự có thể trung tính, còn tiến hoá thích nghi của hình thái và chức năng vẫn do chọn lọc (Futuyma & Kirkpatrick, 2017).

**Bảng 4.** Ba khung giải thích tiến hoá

| Tiêu chí | Darwin | Học thuyết tổng hợp hiện đại | Thuyết trung tính (Kimura) |
|---|---|---|---|
| Đơn vị tiến hoá | Cá thể, loài | Quần thể | Quần thể, xét ở cấp gene và trình tự |
| Nguyên liệu | Biến dị cá thể (chưa rõ cơ chế) | Đột biến, biến dị tổ hợp | Đột biến trung tính, gần trung tính |
| Cơ chế chính | Chọn lọc tự nhiên | Năm nhân tố, chọn lọc là nhân tố định hướng | Phiêu bạt cố định alen trung tính |
| Cấp độ áp dụng mạnh nhất | Hình thái, thích nghi | Quần thể, hình thành loài | Trình tự DNA và protein, đồng hồ phân tử |

Có cần một khung mới không? Laland et al. (2015) đề xuất "tổng hợp tiến hoá mở rộng" (extended evolutionary synthesis), nhấn mạnh thiên lệch phát triển, các dạng di truyền ngoài gene và xây dựng ổ sinh thái. Đây là một đề xuất trong tranh luận còn mở, chưa phải đồng thuận của ngành. Câu hỏi đặt ra là các hiện tượng ấy cần khung mới hay vẫn đặt vừa vào năm nhân tố quen thuộc.

## 4. Tiến hoá nhỏ đo được: LTEE và chim sẻ Darwin

Tiến hoá nhỏ diễn ra ở quy mô quần thể, trong thời gian tương đối ngắn, nên nghiên cứu được bằng thực nghiệm. Hai chương trình dài hạn dưới đây là ví dụ rõ nhất.

Thí nghiệm tiến hoá dài hạn ở *E. coli* (Long-Term Evolution Experiment, LTEE) do Richard Lenski khởi động năm 1988 với 12 quần thể xuất phát từ cùng một tổ tiên, nuôi trong môi trường giống nhau. Sau 2.000 thế hệ, độ thích nghi trung bình tăng khoảng 37% so với tổ tiên và các quần thể đã khác nhau (Lenski et al., 1991). Khoảng thế hệ 31.500, một quần thể tiến hoá được khả năng dùng citrate làm nguồn carbon trong điều kiện có oxy (Cit⁺), điều mà *E. coli* hoang dại không làm được. Blount et al. (2008) cho thấy đổi mới này phụ thuộc lịch sử (historical contingency): nó cần những đột biến "chuẩn bị" xảy ra trước đó trong chính dòng ấy. Good et al. (2017) phân tích genome qua 60.000 thế hệ và mô tả động học tiến hoá phân tử phức tạp hơn mô hình đơn giản.

```mermaid
flowchart TB
    A["1988: 12 quần thể từ một tổ tiên"] --> B["2.000 thế hệ: thích nghi tăng ≈ 37%"]
    B --> C["≈ 31.500 thế hệ: Cit⁺ ở một quần thể"]
    C --> D["60.000 thế hệ: phân tích động học phân tử"]
```

Ở ngoài tự nhiên, Peter và Rosemary Grant theo dõi chim sẻ Darwin trên quần đảo Galápagos. Sau 30 năm, họ thấy chọn lọc lên kích thước và hình dạng mỏ dao động theo năm, theo điều kiện khí hậu, nên tiến hoá khó dự đoán dài hạn (Grant & Grant, 2002). Họ ghi nhận dịch chuyển đặc điểm (character displacement) ở *Geospiza fortis* khi cạnh tranh với *G. magnirostris* (Grant & Grant, 2006). Một dòng lai trong quần thể đạt cách li sinh sản chỉ sau ba thế hệ (Lamichhaney et al., 2018). Phân tích dữ liệu đợt hạn hán năm 1977 có ở [báo cáo chọn lọc tự nhiên ở chim sẻ Darwin](/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/).

Ở cả hai nơi đều có đủ ba thứ để một quần thể thích nghi hình thành: biến dị di truyền, áp lực chọn lọc và thời gian để alen có lợi tăng tần số. LTEE còn cho thấy phần của lịch sử: cùng một môi trường, chỉ một trong 12 quần thể tiến hoá được Cit⁺ (Blount et al., 2008).

Tiến hoá nhỏ vì thế là thứ quan sát được trực tiếp, không chỉ suy ra. Nhưng nó không tất yếu dẫn đến loài mới. Cả 12 quần thể LTEE sau hàng chục nghìn thế hệ vẫn là *E. coli*; quần thể chim sẻ thay đổi mỏ qua lại theo năm. Hình thành loài cần thêm một điều: cách li sinh sản, và để nói cách li với ai thì trước hết phải nói loài là gì.

## 5. Loài là gì? Mayr và tranh luận khái niệm loài

Khái niệm loài sinh học (biological species concept, BSC) được Ernst Mayr trình bày trong bài báo năm 1940 và cuốn sách năm 1942 (Mayr, 1940, 1942). Theo BSC, loài là nhóm quần thể có thể giao phối với nhau trong tự nhiên, sinh ra con có sức sống và có khả năng sinh sản, và cách li sinh sản với nhóm khác. Điểm cốt lõi là cách li sinh sản, không phải sự giống nhau về hình thái hay sinh lí. Hai loài có thể rất giống nhau về hình dạng nhưng không giao phối với nhau; ngược lại, một loài có thể rất đa dạng về kiểu hình.

BSC có những giới hạn đã biết: không áp dụng được cho sinh vật sinh sản vô tính, cho loài hoá thạch, và khó kiểm tra với các quần thể sống tách biệt nhau (Campbell et al., n.d.). Vì thế có nhiều khái niệm khác: khái niệm hình thái, khái niệm sinh thái, khái niệm phát sinh chủng loại (Coyne & Orr, 2004).

De Queiroz (2007) đề xuất một cách hoà giải gọi là khái niệm loài thống nhất (unified species concept). Loài được định nghĩa là dòng dõi siêu quần thể tiến hoá riêng biệt (separately evolving metapopulation lineage). Cách li sinh sản, khác biệt hình thái, đơn phát sinh hay khác biệt sinh thái không còn là định nghĩa mà là các dòng bằng chứng để phân định loài. Nhiều dòng bằng chứng cùng chỉ một hướng thì kết luận càng chắc. Các tiêu chuẩn phân biệt hai loài thân thuộc quen thuộc ở bậc phổ thông (hình thái, địa lí – sinh thái, sinh lí – hoá sinh, cách li sinh sản) vì vậy nên được đọc là bốn dòng bằng chứng, không phải bốn định nghĩa.

**Bảng 5.** Các cơ chế cách li sinh sản (Campbell et al., n.d.)

| Trước hợp tử (ngăn thụ tinh) | Sau hợp tử (con lai kém) |
|---|---|
| Cách li nơi ở, cách li tập tính (tiếng hót, điệu ve vãn), cách li thời gian (mùa sinh sản lệch nhau) | Con lai giảm sức sống, chết sớm |
| Cách li cơ học (cơ quan sinh sản không khớp), cách li giao tử (tinh trùng không thụ tinh được trứng) | Con lai bất thụ, như con la (ngựa × lừa); con lai thế hệ sau suy thoái |

## 6. Hình thành loài: khác khu, cùng khu và đa bội hoá

Hình thành loài khác khu vực địa lí (allopatric speciation) xảy ra khi một quần thể bị chia cắt bởi rào cản địa lí. Mỗi phần chịu đột biến, chọn lọc và phiêu bạt riêng, dần dần khác nhau đến mức cách li sinh sản. Đây là con đường phổ biến. Hình thành loài cùng khu (sympatric speciation) hiếm hơn nhưng vẫn xảy ra khi dòng gen bị giảm bởi đa bội hoá, chuyển sang nơi ở mới, hoặc chọn lọc giới tính (Campbell et al., n.d.).

Chim sẻ Darwin là ví dụ quen thuộc của hình thành loài khác khu trên quần đảo. Nhưng ngay trên Galápagos cũng có nhiều con đường: bên cạnh phân li khác khu và dịch chuyển đặc điểm (Grant & Grant, 2006) còn có hình thành loài do lai ở cùng mức bội (Lamichhaney et al., 2018).

**Đa bội hoá** là con đường nhanh nhất. Ở tự đa bội (autopolyploidy), bộ nhiễm sắc thể của chính một loài được nhân đôi, ví dụ do giảm phân lỗi tạo giao tử 2n. Cây tứ bội (4n) lai với cây lưỡng bội (2n) cho con tam bội (3n) bất thụ, nên cây 4n cách li sinh sản với quần thể gốc ngay từ thế hệ đầu. Ở dị đa bội (allopolyploidy), hai loài khác nhau lai với nhau cho con lai thường bất thụ; nếu bộ nhiễm sắc thể của con lai được nhân đôi, mỗi nhiễm sắc thể có cặp tương đồng để giảm phân, và con lai trở thành loài mới hữu thụ (Campbell et al., n.d.). Cơ chế nhiễm sắc thể của đa bội có ở bài [Đột biến nhiễm sắc thể](/blog/dot-bien-nhiem-sac-the/).

```mermaid
flowchart TB
    A["Loài A (2n)"] --> B["Giao tử 2n do giảm phân lỗi"]
    B --> C["Tự đa bội 4n: cách li với 2n"]
    D["Loài A (2n) × Loài B (2n)"] --> E["Con lai bất thụ"]
    E --> F["Nhân đôi bộ NST: dị đa bội hữu thụ"]
```

Đa bội phổ biến đến đâu? Wood et al. (2009) kết hợp cơ sở dữ liệu tế bào học và phát sinh chủng loại, ước lượng khoảng 15% sự kiện hình thành loài ở thực vật hạt kín và 31% ở dương xỉ đi kèm tăng mức bội; trung bình 35% loài trong một chi là đa bội. Họ không thấy bằng chứng dòng đa bội đa dạng hoá nhanh hơn sau khi hình thành. Otto và Whitton (2000) tổng quan tần suất và tiến hoá của đa bội.

![Tỉ lệ sự kiện hình thành loài đi kèm tăng mức bội ở thực vật hạt kín và dương xỉ, và tỉ lệ loài đa bội trung bình trong một chi](/vault-assets/bv-17-bang-chung-va-co-che-tien-hoa-2-7474179b.webp)
*Hình 2. Tỉ lệ sự kiện hình thành loài đi kèm tăng mức bội ở thực vật hạt kín và dương xỉ, và tỉ lệ loài đa bội trung bình trong một chi. Số liệu: Wood et al. (2009).*

Như vậy, đa bội là con đường quan trọng, nhất là cho hình thành loài cùng khu ở thực vật, nhưng không phải con đường chủ yếu của mọi sự hình thành loài ở cây có hoa: khoảng 85% sự kiện còn lại ở hạt kín không đi kèm tăng mức bội.

**Bảng 6.** So sánh ba con đường hình thành loài

| Tiêu chí | Khác khu vực địa lí | Cùng khu vực (không đa bội) | Đa bội hoá |
|---|---|---|---|
| Điều kiện ban đầu | Rào cản địa lí chia cắt quần thể | Dòng gen giảm do nơi ở, chọn lọc giới tính | Nhân đôi bộ NST (tự đa bội) hoặc lai + nhân đôi (dị đa bội) |
| Cơ chế cách li chính | Tích luỹ khác biệt khi tách biệt | Cách li nơi ở, tập tính | Khác mức bội: con lai với loài gốc bất thụ |
| Tốc độ | Thường chậm, nhiều thế hệ | Biến thiên | Có thể trong một thế hệ |
| Ví dụ trong bài | Phân li giữa các quần thể chim sẻ trên các đảo | Dòng lai chim sẻ cách li sau ba thế hệ (Lamichhaney et al., 2018) | ≈ 15% sự kiện ở hạt kín, 31% ở dương xỉ (Wood et al., 2009) |

## 7. Mười cách nói rút gọn cần hiểu chính xác hơn

<div class="callout callout-warning">
<p class="callout-title">Cách nói hay gặp → cách hiểu chính xác hơn</p>

1. "Định tuổi hoá thạch bằng bán rã carbon" → carbon-14 chỉ dùng cho mẫu dưới khoảng 55 nghìn năm; hoá thạch cổ dùng U–Pb hoặc Ar–Ar trên lớp tro núi lửa (mục 2.1).
2. "Ruột thừa không còn chức năng" → tiêu giảm nhưng có giả thuyết chức năng, duy trì ≥ 80 triệu năm (mục 2.2).
3. "Chọn lọc tự nhiên làm nghèo vốn gen" → chọn lọc cân bằng duy trì đa hình (mục 3.2).
4. "Yếu tố ngẫu nhiên là thiên tai" → phiêu bạt xảy ra ở mọi quần thể hữu hạn (mục 3.2).
5. "Giao phối không ngẫu nhiên làm tăng đồng hợp" → lựa chọn âm làm tăng dị hợp (mục 3.2).
6. "Tần số đột biến rất thấp" (không nói đơn vị) → phải ghi theo nucleotide hay theo gene, mỗi thế hệ hay mỗi lần phân bào; ở người ≈ 2,5 × 10⁻⁸ mỗi nucleotide mỗi thế hệ (mục 3.2).
7. "Thuyết trung tính thay thế học thuyết tổng hợp" → nó bổ sung ở cấp phân tử (mục 3.3).
8. "Loài là nhóm cá thể giống nhau về hình thái" → khái niệm loài sinh học dựa trên cách li sinh sản (mục 5).
9. "Đa bội là con đường chủ yếu tạo loài ở cây có hoa" → khoảng 15% sự kiện ở hạt kín (mục 6).
10. "Tiến hoá nhỏ cho kết quả là loài mới" → cần thêm cách li sinh sản (mục 4).

</div>

## 8. Kết luận và gợi ý học, dạy

Khung "bốn bằng chứng – năm nhân tố – loài – ba con đường" là giàn giáo tốt. Phần lớn mệnh đề được hỗ trợ; chỗ cần thêm chủ yếu là độ chính xác và con số đi kèm. Khi dạy hoặc ôn, nên: trình bày Hardy–Weinberg như giả thuyết không và cho học sinh tự chạy kiểm định χ²; phân loại nhân tố theo câu hỏi "đổi tần số alen hay chỉ kiểu gen, có hướng hay vô hướng, tăng hay giảm đa dạng"; bổ sung phiêu bạt liên tục, chọn lọc cân bằng và thuyết trung tính; thay ví dụ "ruột thừa vô chức năng" bằng cách nói "cơ quan tiêu giảm".

Giới hạn của bài cũng cần nói rõ: nguồn được chọn lọc chứ không quét hệ thống, phần toán được giữ ở mức tối thiểu, và tranh luận về đơn vị chọn lọc (gene, cá thể hay nhóm) nằm ngoài phạm vi.

Bài tiếp theo của series đi sang tiến hoá lớn: [sự phát sinh và phát triển của sự sống](/blog/su-phat-sinh-va-phat-trien-cua-su-song/) qua các đại địa chất.

## Câu hỏi thường gặp

**Vì sao không dùng carbon-14 để định tuổi hoá thạch khủng long?** Carbon-14 có thời gian bán rã khoảng 5.730 năm, đường chuẩn IntCal20 chỉ phủ 0–55 nghìn năm. Hoá thạch khủng long hàng chục triệu năm tuổi được định tuổi qua lớp tro núi lửa kẹp trên và dưới, bằng U–Pb trên zircon hoặc Ar–Ar (Bowring et al., 2006; Reimer et al., 2020).

**Có quan sát được tiến hoá trong đời người không?** Có. LTEE ở *E. coli* ghi nhận thích nghi tăng khoảng 37% sau 2.000 thế hệ và khả năng dùng citrate xuất hiện quanh thế hệ 31.500 (Lenski et al., 1991; Blount et al., 2008); chim sẻ Darwin cho thấy chọn lọc dao động qua 30 năm (Grant & Grant, 2002).

**Ruột thừa có chức năng không?** Ruột thừa là cơ quan tiêu giảm so với manh tràng thú ăn cỏ, nhưng nó đã tiến hoá độc lập ít nhất hai lần ở thú và được duy trì ít nhất 80 triệu năm (Smith et al., 2009). Chức năng được đề xuất là nơi trú ẩn cho vi khuẩn cộng sinh đường ruột; đây vẫn là giả thuyết.

**Định luật Hardy–Weinberg dùng để làm gì?** Nó là giả thuyết không: từ tần số alen tính số kiểu gen kỳ vọng theo p² : 2pq : q², rồi so với số quan sát bằng kiểm định χ² một bậc tự do. Lệch có ý nghĩa nghĩa là có ít nhất một điều kiện bị vi phạm (mục 3.1).

## Tài liệu tham khảo

Allison, A. C. (1954). Protection afforded by sickle-cell trait against subtertian malarial infection. *BMJ, 1*(4857), 290–294. https://doi.org/10.1136/bmj.1.4857.290

Blount, Z. D., Borland, C. Z., & Lenski, R. E. (2008). Historical contingency and the evolution of a key innovation in an experimental population of *Escherichia coli*. *Proceedings of the National Academy of Sciences, 105*(23), 7899–7906. https://doi.org/10.1073/pnas.0803151105

Bowring, S. A., Schoene, B., Crowley, J. L., Ramezani, J., & Condon, D. J. (2006). High-precision U-Pb zircon geochronology and the stratigraphic record: Progress and promise. *The Paleontological Society Papers, 12*, 25–45. https://doi.org/10.1017/S1089332600001339

Campbell, N. A., Reece, J. B., et al. (n.d.). *Campbell Biology* (bản dịch tiếng Việt), Phần 4: Các cơ chế tiến hoá.

Charlesworth, D. (2006). Balancing selection and its effects on sequences in nearby genome regions. *PLoS Genetics, 2*(4), e64. https://doi.org/10.1371/journal.pgen.0020064

Charlesworth, D., & Willis, J. H. (2009). The genetics of inbreeding depression. *Nature Reviews Genetics, 10*(11), 783–796. https://doi.org/10.1038/nrg2664

Coyne, J. A., & Orr, H. A. (2004). *Speciation*. Sinauer Associates.

de Queiroz, K. (2007). Species concepts and species delimitation. *Systematic Biology, 56*(6), 879–886. https://doi.org/10.1080/10635150701701083

Futuyma, D. J., & Kirkpatrick, M. (2017). *Evolution* (4th ed.). Sinauer Associates.

Good, B. H., McDonald, M. J., Barrick, J. E., Lenski, R. E., & Desai, M. M. (2017). The dynamics of molecular evolution over 60,000 generations. *Nature, 551*(7678), 45–50. https://doi.org/10.1038/nature24287

Grant, P. R., & Grant, B. R. (2002). Unpredictable evolution in a 30-year study of Darwin's finches. *Science, 296*(5568), 707–711. https://doi.org/10.1126/science.1070315

Grant, P. R., & Grant, B. R. (2006). Evolution of character displacement in Darwin's finches. *Science, 313*(5784), 224–226. https://doi.org/10.1126/science.1128374

Halder, G., Callaerts, P., & Gehring, W. J. (1995). Induction of ectopic eyes by targeted expression of the *eyeless* gene in *Drosophila*. *Science, 267*(5205), 1788–1792. https://doi.org/10.1126/science.7892602

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hug, L. A., Baker, B. J., Anantharaman, K., Brown, C. T., Probst, A. J., Castelle, C. J., et al. (2016). A new view of the tree of life. *Nature Microbiology, 1*(5), Article 16048. https://doi.org/10.1038/nmicrobiol.2016.48

Kimura, M. (1968). Evolutionary rate at the molecular level. *Nature, 217*(5129), 624–626. https://doi.org/10.1038/217624a0

Laland, K. N., Uller, T., Feldman, M. W., Sterelny, K., Müller, G. B., Moczek, A., Jablonka, E., & Odling-Smee, J. (2015). The extended evolutionary synthesis: Its structure, assumptions and predictions. *Proceedings of the Royal Society B: Biological Sciences, 282*(1813), 20151019. https://doi.org/10.1098/rspb.2015.1019

Lamichhaney, S., Han, F., Webster, M. T., Andersson, L., Grant, B. R., & Grant, P. R. (2018). Rapid hybrid speciation in Darwin's finches. *Science, 359*(6372), 224–228. https://doi.org/10.1126/science.aao4593

Lenski, R. E., Rose, M. R., Simpson, S. C., & Tadler, S. C. (1991). Long-term experimental evolution in *Escherichia coli*. I. Adaptation and divergence during 2,000 generations. *The American Naturalist, 138*(6), 1315–1341. https://doi.org/10.1086/285289

Mayr, E. (1940). Speciation phenomena in birds. *The American Naturalist, 74*(752), 249–278. https://doi.org/10.1086/280892

Mayr, E. (1942). *Systematics and the origin of species*. Columbia University Press.

Nachman, M. W., & Crowell, S. L. (2000). Estimate of the mutation rate per nucleotide in humans. *Genetics, 156*(1), 297–304. https://doi.org/10.1093/genetics/156.1.297

Nei, M., Maruyama, T., & Chakraborty, R. (1975). The bottleneck effect and genetic variability in populations. *Evolution, 29*(1), 1–10. https://doi.org/10.1111/j.1558-5646.1975.tb00807.x

Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. *Nature, 246*(5428), 96–98. https://doi.org/10.1038/246096a0

Otto, S. P., & Whitton, J. (2000). Polyploid incidence and evolution. *Annual Review of Genetics, 34*, 401–437. https://doi.org/10.1146/annurev.genet.34.1.401

Reimer, P. J., Austin, W. E. N., Bard, E., Bayliss, A., Blackwell, P. G., Bronk Ramsey, C., et al. (2020). The IntCal20 Northern Hemisphere radiocarbon age calibration curve (0–55 cal kBP). *Radiocarbon, 62*(4), 725–757. https://doi.org/10.1017/RDC.2020.41

Shubin, N., Tabin, C., & Carroll, S. (2009). Deep homology and the origins of evolutionary novelty. *Nature, 457*(7231), 818–823. https://doi.org/10.1038/nature07891

Smith, H. F., Fisher, R. E., Everett, M. L., Thomas, A. D., Bollinger, R. R., & Parker, W. (2009). Comparative anatomy and phylogenetic distribution of the mammalian cecal appendix. *Journal of Evolutionary Biology, 22*(10), 1984–1999. https://doi.org/10.1111/j.1420-9101.2009.01809.x

Theobald, D. L. (2010). A formal test of the theory of universal common ancestry. *Nature, 465*(7295), 219–222. https://doi.org/10.1038/nature09014

Wood, T. E., Takebayashi, N., Barker, M. S., Mayrose, I., Greenspoon, P. B., & Rieseberg, L. H. (2009). The frequency of polyploid speciation in vascular plants. *Proceedings of the National Academy of Sciences, 106*(33), 13875–13879. https://doi.org/10.1073/pnas.0811575106

Wright, S. (1931). Evolution in Mendelian populations. *Genetics, 16*(2), 97–159. https://doi.org/10.1093/genetics/16.2.97
