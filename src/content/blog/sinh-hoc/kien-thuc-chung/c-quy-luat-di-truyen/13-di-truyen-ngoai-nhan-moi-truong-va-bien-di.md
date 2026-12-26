---
title: >-
  Di truyền ngoài nhân, mức phản ứng và thường biến: khi kiểu gen trong nhân
  chưa đủ
type: article
tags:
  - article
  - biology
  - extranuclear-inheritance
  - phenotypic-plasticity
  - gene-environment-interaction
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 13 - Di truyền ngoài nhân,
  môi trường và biến dị.md
url: /blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 13
translationUrl: /en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/
translationTitle: >-
  Extranuclear Inheritance, Reaction Norms and Plasticity: When Nuclear Genes
  Aren't Enough
description: >-
  Di truyền ngoài nhân là gì: thí nghiệm hoa phấn 1909, ti thể và LHON, thỏ
  Himalaya, cẩm tú cầu, PKU, mức phản ứng và thường biến, có mô phỏng Python.
isIndex: false
---
Di truyền ngoài nhân (extranuclear inheritance) là sự di truyền của gene nằm trong ti thể và lục lạp; vì bào quan đi theo tế bào chất của trứng, phép lai thuận nghịch cho kết quả khác nhau và đời con thường giống mẹ. Thí nghiệm công bố năm 1909 trên cây hoa phấn *Mirabilis jalapa* cho thấy kiểu hình đời con phụ thuộc vào cành mẹ: cành xanh cho con xanh, cành bạc cho con bạc, còn cành lá đốm cho cả ba loại xanh, bạc và đốm. Bên cạnh gene ngoài nhân, môi trường cũng thay đổi kiểu hình của cùng một kiểu gen, như tyrosinase nhạy nhiệt ở thỏ Himalaya, ion Al³⁺ ở hoa cẩm tú cầu và chế độ ăn ở bệnh phenylketonuria (khoảng 1/10 000 trẻ sơ sinh). Bài dành cho học sinh chuyên Sinh, sinh viên và giáo viên, kèm mô phỏng Python về sự phân li plastid và bảng đọc nhanh kết quả lai thuận nghịch.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Gene ngoài nhân nằm trong ti thể và lục lạp, đi theo tế bào chất của trứng, nên lai thuận nghịch cho kết quả khác nhau và không theo tỉ lệ Mendel.
- Cành hoa phấn lá đốm không cho "100% con lá đốm": đời con có xanh, bạc và đốm, vì plastid được chia ngẫu nhiên khi phân bào.
- "Theo mẹ" là xu hướng mạnh, không tuyệt đối: plastid ở *Pelargonium* đi theo cả hai bố mẹ; ở người, các ca "mtDNA của bố" gần đây phần lớn được giải thích bằng đoạn mtDNA đã chèn vào nhân (NUMT).
- Môi trường tác động vào một bước cụ thể của chuỗi gene → protein → tính trạng; bước đó xác định được bằng thực nghiệm.
- Mức phản ứng do kiểu gen quy định, có biến dị di truyền và tiến hoá được, nên câu "thường biến không di truyền" cần nói kèm điều kiện.

</div>

Các quy luật đã gặp trong series, từ [quy luật Mendel](/blog/quy-luat-mendel/), [tương tác gen](/blog/tuong-tac-gen/), [di truyền liên kết với giới tính](/blog/di-truyen-lien-ket-voi-gioi-tinh/) đến [liên kết gen và hoán vị gen](/blog/lien-ket-gen-va-hoan-vi-gen/), dựa trên hai giả định. Thứ nhất, gene nằm trên nhiễm sắc thể (NST) trong nhân và được chia đều cho giao tử qua giảm phân. Thứ hai, biết kiểu gen là đọc được kiểu hình. Bài này xét hai trường hợp giả định đó không đủ: gene nằm ngoài nhân, và môi trường làm cùng một kiểu gen cho ra nhiều kiểu hình. Mục 7 đặt lại cạnh bằng chứng những câu tóm tắt quen thuộc trong chương trình phổ thông, như "thường biến không di truyền" hay "thường biến không là nguyên liệu của tiến hoá", còn câu "con luôn giống mẹ" được xét ở mục 3, mục 4 và trong Bảng 3.

## 1. Di truyền ngoài nhân là gì và nhận biết bằng cách nào

Ti thể và lục lạp (gọi chung với các dạng plastid khác là bào quan có DNA) mang hệ gene riêng. Gene của chúng không nằm trên NST trong nhân nên không tham gia sự phân li có trật tự của giảm phân. Chúng đi theo bào quan, và bào quan đi theo tế bào chất. Sách giáo khoa Sinh học 12 đưa ra hai dấu hiệu để nhận biết một tính trạng do gene ngoài nhân quy định: kết quả lai thuận và lai nghịch khác nhau, trong đó đời con mang tính trạng của mẹ; và khi thay nhân của tế bào bằng nhân có kiểu gen khác, tính trạng do gene tế bào chất quy định vẫn giữ nguyên (Bộ GD&ĐT, n.d.).

Vì sao lại theo mẹ? Lý do đầu tiên là kích thước: tế bào trứng chứa rất nhiều tế bào chất, còn tinh trùng hay nhân tinh của hạt phấn hầu như chỉ mang nhân. Lý do thứ hai thường bị bỏ qua: ở nhiều loài còn có những cơ chế chủ động loại bỏ bào quan của bố, nên số ti thể ít ỏi của tinh trùng thường không tồn tại được trong hợp tử (Birky, 2001; Greiner et al., 2015). Greiner và cộng sự (2015) tổng quan về câu hỏi vì sao phần lớn hệ gene bào quan truyền theo mẹ và đề xuất rằng giao tử đực mang tải đột biến cao hơn, còn di truyền một phía giúp hạn chế sự lan truyền của các yếu tố tế bào chất "ích kỷ".

```mermaid
flowchart TB
    A["Trứng: nhiều tế bào chất,<br/>nhiều ti thể và plastid"] --> C["Hợp tử: bào quan<br/>gần như toàn bộ từ mẹ"]
    B["Tinh trùng / nhân tinh:<br/>rất ít tế bào chất,<br/>ti thể thường bị phân huỷ"] --> C
    C --> D["Đời con mang gene<br/>bào quan của mẹ"]
    C --> E["Nếu trứng mang hỗn hợp<br/>plastid xanh và bạc"]
    E --> F["Phân bào chia plastid<br/>ngẫu nhiên → xanh, bạc, đốm"]
```

Mỗi tế bào có nhiều bào quan, và mỗi bào quan có nhiều bản sao DNA. Vì thế đời con không nhận "một alen" ngoài nhân như với gene trong nhân, mà nhận một quần thể nhỏ các phân tử DNA. Chi tiết này giải thích được cả cây lá đốm lẫn bệnh ti thể ở người.

## 2. Cây hoa phấn lá đốm và năm 1909

### Correns, Baur và hai cách giải thích

Năm 1909, trong tập đầu tiên của tạp chí *Zeitschrift für Induktive Abstammungs- und Vererbungslehre*, Carl Correns công bố các phép lai trên cây hoa phấn *Mirabilis jalapa* có cành lá xanh, cành lá bạc (xanh nhạt, gần như trắng) và cành lá đốm (Correns, 1909). Cùng tập đó, Erwin Baur công bố công trình về giống phong lữ *Pelargonium zonale* lá viền trắng (Baur, 1909).

Hai người giải thích kết quả theo hai cách khác nhau. Theo phân tích của Hagemann (2000), Baur nêu ba ý: plastid mang các nhân tố di truyền có thể đột biến; ở cây lá đốm, plastid được phân chia ngẫu nhiên; và ở *Pelargonium*, plastid được truyền qua cả tế bào trứng lẫn tinh tử. Correns thì cho rằng tế bào chất của cây lá đốm ở một trạng thái "không ổn định" truyền theo mẹ, về sau chuyển hẳn sang trạng thái "khoẻ" (plastid hoá lục lạp xanh) hoặc "bệnh" (plastid trắng). Hagemann kết luận chính Baur mới là người đặt nền cho lý thuyết di truyền plastid, và ý tưởng này về sau được Otto Renner củng cố bằng nghiên cứu trên chi *Oenothera*. Hai bài báo gốc viết bằng tiếng Đức; phần trình bày dưới đây dựa trên các bản tổng hợp thứ cấp, không dẫn lại số đếm cụ thể của từng phép lai.

### Kết quả phép lai theo cành mẹ

Điều quyết định kiểu hình đời con là **cành mẹ** mang hoa được thụ phấn; hạt phấn lấy từ cành nào hầu như không ảnh hưởng (Correns, 1909; Hagemann, 2000).

**Bảng 1.** Phép lai trên *Mirabilis jalapa* theo loại cành mang hoa cái (phỏng theo Correns, 1909; Hagemann, 2000).

| Hoa cái trên cành | Hạt phấn từ cành | Đời con |
|---|---|---|
| Xanh | xanh, bạc hoặc đốm | xanh |
| Bạc | xanh, bạc hoặc đốm | bạc |
| Đốm | xanh, bạc hoặc đốm | xanh, bạc và đốm, tỉ lệ không cố định |

<div class="callout callout-example">
<p class="callout-title">Đọc Bảng 1 bằng một cặp lai thuận nghịch</p>

Lai thuận: hoa trên cành bạc nhận hạt phấn từ cành xanh, đời con toàn bạc. Lai nghịch: hoa trên cành xanh nhận hạt phấn từ cành bạc, đời con toàn xanh. Hai phép lai dùng đúng hai loại "bố mẹ" nhưng cho hai kết quả trái ngược, và kết quả nào cũng trùng với cây mẹ. Với gene trong nhân trên NST thường, lai thuận và lai nghịch phải cho cùng kết quả.

</div>

Dòng cuối của bảng là chỗ quan trọng. Một cây có lá đốm không cho "100% đời con lá đốm". Hoa mọc trên cành đốm cho ra ba loại cây con, vì tế bào trứng trên cành đó có thể nhận toàn plastid xanh, toàn plastid bạc, hoặc cả hai. Sách giáo khoa cũng nhấn mạnh rằng sự phân li kiểu hình của gene tế bào chất "rất phức tạp" (Bộ GD&ĐT, n.d.).

### Cơ chế: phân li sinh dưỡng

NST được thoi phân bào chia đều cho hai tế bào con. Bào quan thì không: plastid, ti thể và hệ gene của chúng được nhân lên và chia cho tế bào con theo kiểu ngẫu nhiên. Birky (2001) gọi hệ quả của sự chia ngẫu nhiên này là phân li sinh dưỡng (vegetative segregation): một tế bào mang hỗn hợp hai loại bào quan, sau nhiều lần phân bào, sinh ra các dòng tế bào chỉ còn một loại. Dòng thuần plastid xanh tạo mảng lá xanh, dòng thuần plastid bạc tạo mảng bạc; khi cả một cành bắt nguồn từ dòng thuần thì cả cành xanh hoặc cả cành bạc.

Có thể thấy quá trình này bằng một mô phỏng đơn giản. Mỗi tế bào có một số plastid cố định; trước khi phân bào, mọi plastid nhân đôi; rồi tế bào con được theo dõi nhận ngẫu nhiên một nửa.

```python
import random

def phan_bao(xanh, tong):
    """Nhân đôi mọi plastid rồi chia ngẫu nhiên một nửa cho tế bào con được theo dõi."""
    kho = ["X"] * (2 * xanh) + ["B"] * (2 * (tong - xanh))
    return random.sample(kho, tong).count("X")

def mo_phong(tong=10, xanh_ban_dau=5, so_lan=30, so_dong=10_000, seed=1):
    random.seed(seed)
    dong = [xanh_ban_dau] * so_dong      # số plastid xanh trong mỗi dòng tế bào
    ket_qua = []
    for lan in range(so_lan + 1):
        thuan_xanh = sum(x == tong for x in dong) / so_dong
        thuan_bac = sum(x == 0 for x in dong) / so_dong
        ket_qua.append((lan, thuan_xanh, thuan_bac, 1 - thuan_xanh - thuan_bac))
        dong = [phan_bao(x, tong) for x in dong]
    return ket_qua

for lan, xanh, bac, hon_hop in mo_phong():
    if lan in (0, 5, 10, 20, 30):
        print(f"sau {lan:>2} lần phân bào: thuần xanh {xanh:.1%}, "
              f"thuần bạc {bac:.1%}, còn hỗn hợp {hon_hop:.1%}")
```

Với 10 plastid mỗi tế bào và tỉ lệ ban đầu 5 xanh : 5 bạc, sau 10 lần phân bào có 12,0% dòng thuần xanh, 12,0% thuần bạc và 76,1% còn hỗn hợp; sau 30 lần, các con số là 37,0%, 36,4% và 26,7%. Tế bào càng có nhiều plastid thì quá trình thuần hoá càng chậm (Hình 1).

![Mô phỏng phân li sinh dưỡng: tỉ lệ dòng tế bào còn mang cả plastid xanh lẫn bạc giảm dần qua các lần phân bào](/vault-assets/bv-13-di-truyen-ngoai-nhan-moi-truong-va-bi-1-f73623ee.webp)
*Hình 1. Mô phỏng phân li sinh dưỡng: tỉ lệ dòng tế bào còn mang cả plastid xanh lẫn bạc giảm dần qua các lần phân bào; tế bào có 20 plastid thuần hoá chậm hơn tế bào có 10 plastid. Số liệu mô phỏng, không phải số đo trên cây thật.*

<div class="callout callout-warning">
<p class="callout-title">Cách tóm tắt đúng thí nghiệm hoa phấn</p>

Kết quả của hoa trên cành đốm không gói gọn được trong một tỉ lệ cố định. Cách tóm tắt chính xác gồm hai ý: đời con phụ thuộc cành mẹ, và cành đốm cho đời con không đồng nhất (xanh, bạc, đốm). Cũng không thể dùng tỉ lệ 3 : 1 hay 1 : 2 : 1 để dự đoán, vì không có hai "alen" được chia đều như ở gene trong nhân.

</div>

Mô hình này cố ý đơn giản: số plastid thật mỗi tế bào thay đổi theo mô, và plastid đột biến có thể nhân lên nhanh hoặc chậm hơn plastid bình thường. Dù vậy, nó cho thấy chỉ riêng sự chia ngẫu nhiên đã đủ sinh ra mảng xanh, mảng bạc và đời con không đồng nhất. Birky (2001) cũng nhận xét rằng một mô hình xác suất nhị thức đơn giản là cách xấp xỉ hữu ích khi chưa đo được các tham số thật.

## 3. Đặc điểm của gene ngoài nhân, nói kèm điều kiện

Hệ gene ti thể người là một phân tử DNA vòng dài khoảng 16,6 kb (16 569 cặp base), mã hoá 13 protein, 22 tRNA và 2 rRNA (Anderson et al., 1981). Mỗi tế bào người chứa hàng trăm đến hàng nghìn bản sao, trong khi nhân chỉ có hai bản của mỗi gene (Bogenhagen, 2012). Bốn đặc điểm thường được tóm tắt cho gene ngoài nhân đều đúng, nhưng mỗi đặc điểm cần một điều kiện.

**DNA vòng, không có histone.** Đúng với mtDNA động vật và DNA lục lạp. Nhưng "không histone" không có nghĩa là "DNA trần": mtDNA được đóng gói trong các nucleoid, mỗi nucleoid chứa một hoặc vài phân tử DNA gắn với protein (Bogenhagen, 2012).

**Nhân đôi độc lập với nhân.** Đúng về thời điểm: DNA bào quan nhân đôi không theo chu kỳ của nhân. Nhưng không độc lập về bộ máy. Với chỉ 13 gene mã hoá protein, mtDNA không thể tự mã hoá hết các enzyme sao chép, phiên mã và các protein đóng gói chính nó; phần đó do gene trong nhân cung cấp. Ti thể giữ bản thiết kế cho một phần nhỏ protein của nó và "mượn" nhân phần lớn bộ máy. Vì thế ti thể và lục lạp được gọi là bào quan bán tự chủ, một ý được bàn trong [bài về bào quan và nội cộng sinh](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

**Con giống mẹ vì trứng nhiều tế bào chất.** Đúng nhưng chưa đủ, như đã nói ở mục 1: còn có cơ chế loại bỏ chủ động ti thể của tinh trùng.

**Thay nhân, tính trạng tế bào chất giữ nguyên.** Đây là tiêu chí thực nghiệm mạnh nhất để tách gene ngoài nhân khỏi gene trong nhân (Bộ GD&ĐT, n.d.).

<div class="callout callout-warning">
<p class="callout-title">Di truyền theo dòng mẹ khác hiệu ứng dòng mẹ</p>

**Di truyền theo dòng mẹ (maternal inheritance):** gene nằm trong tế bào chất của trứng; con mang kiểu hình của mẹ ở mọi thế hệ.
**Hiệu ứng dòng mẹ (maternal effect):** gene nằm trong nhân, nhưng kiểu hình của con do **kiểu gen của mẹ** quyết định, vì mẹ nạp sẵn sản phẩm của gene vào trứng. Ví dụ kinh điển là chiều xoắn vỏ ốc *Limnaea* (Sturtevant, 1923).
Cả hai đều cho kết quả lai thuận nghịch khác nhau. Cách tách: với hiệu ứng dòng mẹ, kiểu hình đi theo kiểu gen của mẹ và tỉ lệ Mendel hiện ra ở thế hệ sau, khi các con cái F2 tự đẻ trứng.

</div>

## 4. Ti thể ở người: LHON, heteroplasmy và tranh luận "mtDNA của bố"

### mtDNA người di truyền theo mẹ

Giles và cộng sự (1980) cho thấy các biến thể mtDNA ở người truyền từ mẹ sang con, không thấy đóng góp của bố. Kết quả này trở thành nền cho phả hệ học dòng mẹ và cho chẩn đoán bệnh ti thể.

### LHON: một bệnh, ba biến thể, độ thấm không hoàn toàn

Năm 1988, Wallace và cộng sự lần đầu gắn một đột biến điểm của mtDNA với một bệnh ở người: bệnh thần kinh thị giác di truyền Leber (Leber hereditary optic neuropathy, LHON) (Wallace et al., 1988). Ngày nay, hơn 95% ca LHON do một trong ba biến thể m.11778G>A, m.3460G>A và m.14484T>C (Shamsnajafabadi et al., 2023).

LHON cho thấy di truyền ngoài nhân không đơn giản là "mẹ có thì con có". Bệnh có độ thấm không hoàn toàn: nhiều người mang biến thể không bao giờ phát bệnh, và nam giới bị nhiều hơn nữ (Shamsnajafabadi et al., 2023). Một phân tích gộp về biến thể m.11778G>A ước tính tỉ lệ nam trong số người bệnh khoảng 77% và tuổi khởi phát gộp khoảng 22,1 tuổi (Yuan et al., 2023). Khi cùng một biến thể mtDNA cho kết quả khác nhau theo giới tính, nhất định có thêm yếu tố từ nhân hoặc từ môi trường tham gia; đây là cầu nối sang mục 5.

### Heteroplasmy và nút cổ chai ti thể

Một tế bào có thể chứa đồng thời mtDNA bình thường và mtDNA đột biến, gọi là trạng thái dị tế bào chất (heteroplasmy). Tỉ lệ này không cố định: nó thay đổi giữa các mô và giữa mẹ với con. Stewart và Chinnery (2015) tổng quan bằng chứng về nút cổ chai di truyền mtDNA ở động vật có vú: trong dòng tế bào sinh trứng, chỉ một phần nhỏ phân tử mtDNA được "chọn" làm khuôn cho thế hệ sau, nên một biến thể mới có thể tăng lên mức cao chỉ trong một thế hệ. Đây cùng một nguyên lý với cành lá đốm ở mục 2: lấy mẫu ngẫu nhiên từ một quần thể nhỏ bào quan.

### Tranh luận 2018–2020: mtDNA của bố hay NUMT?

Ngoại lệ đã được ghi nhận từ lâu. Schwartz và Vissing (2002) báo cáo một bệnh nhân có mtDNA của bố trong mô cơ. Năm 2018, Luo và cộng sự mô tả ba gia đình nhiều thế hệ, không liên quan với nhau, có tổng cộng 17 người mang mức heteroplasmy cao (24–76%). Mẫu được giải trình tự sâu ở phòng thí nghiệm của nhóm và ở hai phòng xét nghiệm lâm sàng được công nhận; nhóm tác giả kết luận mtDNA được truyền từ cả bố lẫn mẹ, theo kiểu giống trội trên NST thường (Luo et al., 2018).

Kiểu giống trội trên NST thường chính là manh mối phản biện. Lutz-Bonengel và Parson (2019) cho rằng chưa có bằng chứng mới về sự "rò rỉ" mtDNA của bố. Balciuniene và Balciunas (2019) đề xuất rằng một chuỗi dài nhiều bản mtDNA nối nhau đã chèn vào nhân (Mega-NUMT) có thể tạo tín hiệu giống hệt mtDNA của bố. Luo và cộng sự (2019) phản hồi rằng NUMT khó giải thích được dữ liệu của họ.

Wei và cộng sự (2020) giải quyết câu hỏi bằng dữ liệu lớn. Trong 11 035 bộ ba bố–mẹ–con được giải trình tự toàn hệ gene, họ tìm thấy 7 bộ ba có "kiểu đơn bội dị tế bào chất" tương tự, với tỉ lệ alen 5–25%. Nhưng khi phân tích hệ gene nhân, cả 7 gia đình đều có một mega-NUMT lớn, hiếm, truyền từ bố; mega-NUMT xuất hiện ở 0,13% số người bố và truyền theo kiểu NST thường. Nhóm kết luận không tìm thấy bằng chứng mtDNA của bố được truyền ở người.

```mermaid
flowchart TB
    S["Mẫu máu"] --> M["mtDNA trong ti thể<br/>(hàng trăm–hàng nghìn bản)"]
    S --> N["NUMT trong nhân<br/>(đoạn mtDNA đã chèn vào NST)"]
    M --> R["Read giải trình tự<br/>đều mang trình tự mtDNA"]
    N --> R
    R --> Q["Kiểm tra: tín hiệu phân li<br/>như một locus trong nhân?"]
    Q --> Y["Có: nghi NUMT của bố"]
    Q --> K["Không: xét khả năng<br/>mtDNA của bố thật"]
```

Bài học ở đây nằm ở phương pháp. Máy giải trình tự không biết read đến từ ti thể hay nhân; nếu một "tín hiệu ti thể" lại phân li đúng kiểu Mendel, nhiều khả năng nó nằm trên NST. Nghiên cứu của Wei và cộng sự (2020) cũng cho thấy cách kiểm tra hiệu quả: phân tích song song hệ gene nhân của người bố mỗi khi gặp tín hiệu heteroplasmy bất thường ở con. Greiner và cộng sự (2015) cũng nhắc rằng tính tuyệt đối của di truyền một phía ngày càng bị đặt câu hỏi ở nhiều nhóm sinh vật. "Theo mẹ" vì thế là một quy luật mạnh, chưa phải định luật không có ngoại lệ.

## 5. Cùng kiểu gen, khác môi trường: ba ví dụ ở mức phân tử

Phần trên nói về chỗ gene nằm. Phần này nói về điều xảy ra sau khi gene đã được đọc. Chuỗi gene → mRNA → protein → tính trạng (xem [phiên mã và dịch mã](/blog/nhan-doi-dna-phien-ma-va-dich-ma/)) có nhiều bước, và môi trường có thể chen vào bất kỳ bước nào. Ba ví dụ quen thuộc cho thấy ba bước khác nhau.

### Thỏ Himalaya: enzyme nhạy nhiệt

Thỏ Himalaya có lông trắng ở thân nhưng đen ở tai, mũi, bàn chân và đuôi. Sách giáo khoa mô tả thí nghiệm cạo lông trắng trên lưng rồi chườm nước đá: lông mọc lại ở chỗ đó có màu đen (Bộ GD&ĐT, n.d.).

Gene ở đây mã hoá tyrosinase, enzyme khởi đầu chuỗi tổng hợp sắc tố melanin. Bằng chứng phân tử rõ nhất đến từ chuột Himalaya: mRNA của allele Himalaya bình thường, nhưng enzyme tạo ra kém glycosyl hoá, không bền và nhạy nhiệt (Halaban et al., 1988); thay đổi nằm ở một amino acid, His420Arg (Kwon et al., 1989). Ở người, một dạng bạch tạng có tyrosinase mất hoạt tính trên khoảng 35–37 °C, nên sắc tố chỉ xuất hiện ở vùng da mát (King et al., 1991). Mèo Xiêm có kiểu lông "đầu mút" tương tự, gắn với đột biến TYR G302R (Lyons et al., 2005). Ở thỏ, các dòng khác nhau mang các biến thể khác nhau của gene tyrosinase (Aigner et al., 2000), nhưng bằng chứng trực tiếp về tính nhạy nhiệt hiện rõ nhất ở chuột và người.

Vậy cách nói chính xác là: nhiệt độ thấp không "bật" gene; gene vẫn phiên mã ở mọi nơi. Nhiệt độ quyết định **protein** có giữ được hoạt tính hay không. Vùng thân ấm làm enzyme mất hoạt tính, lông trắng; vùng mút lạnh hơn cho enzyme hoạt động, lông đen. Đây là cùng nguyên lý với thí nghiệm về [nhiệt độ và hoạt tính amylase](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/), chỉ khác là diễn ra ngay trong cơ thể sống.

### Cẩm tú cầu: Al³⁺ và một phức hợp màu

Hoa cẩm tú cầu *Hydrangea macrophylla* có thể đỏ, tím hay xanh trên cùng một giống. Yoshida và cộng sự (2021) tổng quan rằng mọi màu đó đều đến từ cùng một bộ chất hữu cơ: sắc tố 3-O-glucosyldelphinidin và các copigment 5-O-acylquinic acid. Màu xanh xuất hiện khi có thêm ion nhôm: Ito và cộng sự (2019) lập bản đồ trực tiếp "phức hợp xanh cẩm tú cầu" trong mô lá đài và cho thấy nó gồm delphinidin glucoside, Al³⁺ và 5-O-acylquinic acid theo tỉ lệ 1:1:1, nằm ở lớp tế bào thứ hai của lá đài.

Vai trò của pH đất là gián tiếp. Đất chua làm nhôm hoà tan nhiều hơn, cây hấp thu được nhiều Al³⁺ hơn, nên màu xanh đậm hơn (Yoshida et al., 2021). Cây cũng cần protein vận chuyển: Negishi và cộng sự (2012) xác định hai transporter họ aquaporin, VALT trên màng không bào và PALT1 trên màng sinh chất, tham gia đưa nhôm vào tế bào lá đài. Vì thế câu "màu hoa phụ thuộc pH đất" nên nói đầy đủ thành "pH đất quyết định lượng Al³⁺ cây lấy được, và Al³⁺ quyết định sắc tố có tạo phức xanh hay không".

### Phenylketonuria: chế độ ăn là môi trường

Phenylketonuria (PKU) là bệnh di truyền lặn trên NST thường do đột biến gene phenylalanine hydroxylase (PAH), với tần suất trung bình khoảng 1/10 000 trẻ sơ sinh trên thế giới (van Spronsen et al., 2021). Khi thiếu enzyme, phenylalanine tích luỹ ở nồng độ cao và gây rối loạn chức năng não; nếu không điều trị, trẻ bị chậm phát triển trí tuệ nặng, động kinh và rối loạn hành vi.

Lịch sử bệnh bắt đầu khi Følling (1934) phát hiện phenylpyruvic acid trong nước tiểu của trẻ chậm phát triển trí tuệ. Gần hai mươi năm sau, Bickel, Gerrard và Hickmans (1953) báo cáo tác dụng của việc hạn chế phenylalanine trong khẩu phần. Ngày nay, trẻ được phát hiện qua sàng lọc sơ sinh, và chế độ ăn hạn chế phenylalanine bắt đầu sớm ngăn được phần lớn biến chứng thần kinh (Blau et al., 2010). Chế độ ăn là trụ cột điều trị suốt hơn 60 năm (van Spronsen et al., 2021). Khoảng 20% bệnh nhân đáp ứng với tetrahydrobiopterin, chất kích thích hoạt tính PAH còn lại (Blau et al., 2010).

PKU là ví dụ rõ nhất cho câu "kiểu hình là kết quả của kiểu gen và môi trường": kiểu gen không đổi, nhưng môi trường dinh dưỡng quyết định có biểu hiện bệnh hay không. Phần di truyền y học được bàn tiếp trong [di truyền học người](/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

**Bảng 2.** Môi trường tác động ở bước nào của chuỗi gene → tính trạng.

| Ví dụ | Gene / protein | Yếu tố môi trường | Bước bị ảnh hưởng | Nguồn |
|---|---|---|---|---|
| Thỏ Himalaya, mèo Xiêm | tyrosinase | nhiệt độ cơ thể tại chỗ | hoạt tính và độ bền của enzyme | Halaban et al. (1988); King et al. (1991); Lyons et al. (2005) |
| Cẩm tú cầu | các enzyme tạo sắc tố; transporter VALT, PALT1 | Al³⁺ hoà tan, phụ thuộc pH đất | tạo phức sắc tố – kim loại trong không bào | Ito et al. (2019); Negishi et al. (2012) |
| PKU | phenylalanine hydroxylase | lượng phenylalanine trong khẩu phần | nồng độ cơ chất tích luỹ trong máu và não | Blau et al. (2010); van Spronsen et al. (2021) |

## 6. Mức phản ứng và sự mềm dẻo kiểu hình

### Định nghĩa

Mức phản ứng (reaction norm) là tập hợp các kiểu hình của cùng một kiểu gen tương ứng với các môi trường khác nhau. Sự mềm dẻo kiểu hình (phenotypic plasticity) là hiện tượng một kiểu gen thay đổi kiểu hình trước các điều kiện môi trường khác nhau; sách giáo khoa dùng "thường biến" để chỉ những biến đổi kiểu hình như vậy (Bộ GD&ĐT, n.d.). Nói gọn: kiểu gen quy định **giới hạn** phản ứng, môi trường quyết định **điểm cụ thể** trong giới hạn đó.

### Lịch sử khái niệm

Khái niệm *Reaktionsnorm* xuất hiện năm 1909 trong nghiên cứu của Richard Woltereck trên bọ nước *Daphnia* (Sarkar, 1999). Sarkar (1999) lần theo lịch sử khái niệm trong nửa thế kỷ sau đó, từ *Reaktionsnorm* đến "chuẩn thích nghi", qua đó nghĩa của nó hẹp dần thành cách nói "norm of reaction" ngày nay. Cùng năm 1909 có cả thí nghiệm của Correns, Baur về plastid lẫn khái niệm mức phản ứng: hai câu trả lời cho câu hỏi "kiểu gen trong nhân có đủ không?" ra đời cùng lúc.

### Ví dụ cỏ thi và đường mức phản ứng

Sách giáo khoa minh hoạ bằng hai kiểu gen cỏ thi *Achillea millefolium* trồng ở các độ cao khác nhau: chiều cao cây của mỗi kiểu gen thay đổi theo độ cao, và hai kiểu gen thay đổi theo cách khác nhau (Bộ GD&ĐT, n.d.). Khi vẽ kiểu hình theo môi trường cho từng kiểu gen, ta được các đường mức phản ứng (Hình 2).

![Ba dạng đường mức phản ứng: (a) rộng, (b) hẹp, (c) hai đường cắt nhau (tương tác kiểu gen × môi trường)](/vault-assets/bv-13-di-truyen-ngoai-nhan-moi-truong-va-bi-2-42d3d6fb.webp)
*Hình 2. Ba dạng đường mức phản ứng: (a) rộng, (b) hẹp, (c) hai đường cắt nhau (tương tác kiểu gen × môi trường). Sơ đồ minh hoạ, không phải số liệu đo.*

Panel (c) đáng xem kỹ nhất. Khi đường của hai kiểu gen cắt nhau, kiểu gen A tốt hơn ở môi trường 1 nhưng kém hơn ở môi trường 3. Không có kiểu gen "tốt nhất" nói chung; chỉ có kiểu gen tốt nhất ở một môi trường. Đó là tương tác kiểu gen × môi trường (G×E). Via và Lande (1985) dùng chính G×E để mô hình hoá sự tiến hoá của mềm dẻo kiểu hình: nếu các kiểu gen khác nhau về độ dốc của đường mức phản ứng, độ dốc đó là một tính trạng có biến dị di truyền và chọn lọc có thể tác động lên nó. Pigliucci (2005) nhận xét rằng biến dị về mềm dẻo, từng bị xem là "nhiễu" trong nghiên cứu tiến hoá, nay đã thành đối tượng nghiên cứu chính.

Hệ quả thực tiễn có trong chính sách giáo khoa: không nên trồng một giống lúa duy nhất trên diện rộng, vì một kiểu gen có thể cho năng suất cao ở vùng này nhưng kém ở vùng khác (Bộ GD&ĐT, n.d.).

### Tính trạng số lượng và chất lượng

Một khái quát thường gặp là tính trạng số lượng (năng suất, sản lượng sữa, chiều cao) có mức phản ứng rộng, còn tính trạng chất lượng (màu sắc, hình dạng) có mức phản ứng hẹp. Nên hiểu đây là một **xu hướng**. Tính trạng số lượng thường do nhiều gene quy định (xem [tương tác gen](/blog/tuong-tac-gen/)) và chịu tác động cộng dồn của môi trường, nên dao động rộng; nhưng màu lông thỏ Himalaya, một tính trạng chất lượng điển hình, lại phụ thuộc mạnh vào nhiệt độ.

## 7. Ba câu tóm tắt cần nói kèm điều kiện

### "Thường biến không di truyền"

Đúng với một kiểu hình cụ thể: con bò được nuôi tốt cho nhiều sữa không truyền "sản lượng sữa cao" cho bê. Nhưng **khả năng phản ứng**, tức mức phản ứng, do kiểu gen quy định nên di truyền được (Bộ GD&ĐT, n.d.; Via & Lande, 1985).

Có thêm một lớp phức tạp hơn. Agrawal và cộng sự (1999) cho thấy ở cả động vật và thực vật, môi trường mà thế hệ mẹ trải qua có thể gây ra phòng vệ ở thế hệ con, gọi là mềm dẻo xuyên thế hệ (transgenerational plasticity). Bonduriansky và Day (2009) tổng quan các con đường di truyền không qua trình tự gene (epigenetic, tế bào chất, dinh dưỡng, hành vi) và cho rằng chúng có hệ quả tiến hoá. Tuy vậy cần thận trọng: Heard và Martienssen (2014) nhấn mạnh rằng di truyền epigenetic qua nhiều thế hệ đã được ghi nhận rõ ở thực vật, còn ở người thì mức độ và vai trò của môi trường vẫn chưa rõ. Các tuyên bố phổ biến kiểu "chế độ ăn của ông bà thay đổi gene của cháu" thường vượt xa bằng chứng (xem thêm [epigenomics](/blog/epigenomics-metagenomics-va-da-omics/)).

### "Biến đổi đồng loạt, theo một hướng xác định"

Đúng khi xét **cùng một kiểu gen** trước cùng một thay đổi môi trường: mọi cây cùng dòng thuần đều cao hơn khi được bón đủ phân. Ở cấp quần thể gồm nhiều kiểu gen, các đường mức phản ứng có độ dốc khác nhau và có thể cắt nhau, nên cùng một thay đổi môi trường làm cá thể này tăng nhiều, cá thể kia tăng ít hoặc giảm (Via & Lande, 1985). Mềm dẻo cũng không phải lúc nào cũng có lợi: chi phí của mềm dẻo là một trong những câu hỏi đang được nghiên cứu nhiều nhất (Pigliucci, 2005).

### "Không là nguyên liệu cho tiến hoá và chọn giống"

Bản thân một thường biến không được truyền lại nên không bị chọn lọc trực tiếp. Nhưng chọn lọc có thể tác động lên **khả năng** tạo ra kiểu hình đó. Waddington (1953) chọn lọc trên ruồi giấm một biến đổi ở cánh vốn chỉ xuất hiện sau khi xử lý môi trường; sau nhiều thế hệ chọn lọc, biến đổi đó xuất hiện cả khi không còn xử lý. Ông gọi hiện tượng này là đồng hoá di truyền (genetic assimilation): một tính trạng ban đầu do môi trường gây ra trở nên cố định về di truyền, mà không cần di truyền tính trạng thu được kiểu Lamarck.

**Bảng 3.** Câu quen thuộc và cách nói chính xác hơn.

| Câu quen thuộc | Cách nói chính xác hơn | Nguồn |
|---|---|---|
| Con luôn giống mẹ (gene tế bào chất) | Đời con thường mang bào quan của mẹ; có ngoại lệ (plastid hai bố mẹ ở *Pelargonium*, mtDNA của bố hiếm gặp); mẹ dị tế bào chất có thể sinh con khác nhau | Hagemann (2000); Schwartz & Vissing (2002); Stewart & Chinnery (2015) |
| Thường biến không di truyền | Kiểu hình cụ thể không di truyền; mức phản ứng di truyền được; có mềm dẻo xuyên thế hệ | Via & Lande (1985); Agrawal et al. (1999) |
| Thường biến đồng loạt, theo một hướng | Đúng trong một kiểu gen; giữa các kiểu gen, hướng và độ lớn khác nhau (G×E) | Via & Lande (1985) |
| Thường biến không là nguyên liệu tiến hoá | Thường biến không bị chọn trực tiếp, nhưng khả năng mềm dẻo bị chọn lọc và có thể dẫn tới đồng hoá di truyền | Waddington (1953); Pigliucci (2005) |

## 8. Khép lại series: bản đồ quy luật di truyền và các loại biến dị

Đặt năm bài cạnh nhau, có thể vẽ một cây phân loại các quy luật di truyền theo vị trí của gene.

```mermaid
flowchart TB
    G["Gene quy định tính trạng"] --> N["Gene trong nhân<br/>(trên NST)"]
    G --> E["Gene ngoài nhân<br/>(ti thể, lục lạp): bài 13"]
    N --> A["NST thường: phân li,<br/>phân li độc lập (09),<br/>tương tác gen (10),<br/>liên kết, hoán vị (12)"]
    N --> S["NST giới tính:<br/>gene trên X, Y (11)"]
    A --> K["Kiểu hình = kiểu gen<br/>+ môi trường (mức phản ứng)"]
    S --> K
    E --> K
```

Khi gặp kết quả lai thuận nghịch khác nhau, có thể đọc nhanh theo Bảng 4.

**Bảng 4.** Đọc kết quả lai thuận nghịch.

| Dấu hiệu | Cách giải thích | Nguồn |
|---|---|---|
| Lai thuận nghịch giống nhau, tỉ lệ Mendel | gene trên NST thường | Bộ GD&ĐT (n.d.) |
| Khác nhau, kiểu hình phân bố khác nhau giữa con đực và con cái | gene trên NST giới tính | Bộ GD&ĐT (n.d.) |
| Khác nhau, đời con giống mẹ ở cả hai giới, không theo tỉ lệ Mendel | gene ngoài nhân | Bộ GD&ĐT (n.d.); Birky (2001) |
| Khác nhau, đời con theo kiểu gen của mẹ, tỉ lệ Mendel hiện ra trễ một thế hệ | hiệu ứng dòng mẹ (gene trong nhân) | Sturtevant (1923) |

Cuối cùng là phân loại biến dị. Biến dị di truyền gồm biến dị tổ hợp (do sắp xếp lại gene qua giảm phân và thụ tinh, như các bài 09–12) và đột biến (xem [đột biến gen](/blog/dot-bien-gen/) và [đột biến NST](/blog/dot-bien-nhiem-sac-the/)). Biến dị không di truyền là thường biến.

**Bảng 5.** Các loại biến dị.

| Loại | Cơ sở | Di truyền? | Cần nói kèm điều kiện |
|---|---|---|---|
| Biến dị tổ hợp | tổ hợp lại alen có sẵn | có | phụ thuộc liên kết và hoán vị gen |
| Đột biến gen, đột biến NST | thay đổi vật chất di truyền | có, nếu xảy ra ở dòng tế bào sinh dục | đột biến tế bào xôma chỉ di truyền qua sinh sản vô tính |
| Thường biến | cùng kiểu gen, khác môi trường | kiểu hình cụ thể: không | mức phản ứng di truyền; mềm dẻo xuyên thế hệ (mục 7) |

Biến dị di truyền là nguyên liệu cho [di truyền học quần thể](/blog/di-truyen-hoc-quan-the/) và [cơ chế tiến hoá](/blog/bang-chung-va-co-che-tien-hoa/); [chim sẻ Darwin](/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/) là một ví dụ thực tế.

## Câu hỏi thường gặp

**Di truyền theo dòng mẹ và hiệu ứng dòng mẹ khác nhau thế nào?** Di truyền theo dòng mẹ do gene trong tế bào chất; hiệu ứng dòng mẹ do gene trong nhân của mẹ. Muốn phân biệt, theo dõi thêm một thế hệ.

**Con có nhận ti thể của bố không?** Rất hiếm. Đã có một ca được ghi nhận trong mô cơ (Schwartz & Vissing, 2002); các báo cáo về truyền mtDNA của bố trong nhiều gia đình hiện phần lớn được giải thích bằng mega-NUMT trong nhân (Wei et al., 2020).

**Vì sao hoa cẩm tú cầu đổi màu?** Vì lượng Al³⁺ cây hấp thu thay đổi theo pH đất; Al³⁺ tạo phức xanh với sắc tố delphinidin và copigment (Ito et al., 2019; Yoshida et al., 2021).

**Thường biến có di truyền không?** Kiểu hình cụ thể thì không; khả năng phản ứng với môi trường thì có.

## Kết luận

Khi gặp một bài lai mà kết quả thuận nghịch khác nhau, hãy hỏi theo thứ tự của Bảng 4: kiểu hình có khác giữa hai giới không, đời con có giống mẹ ở cả hai giới không, và tỉ lệ Mendel có hiện ra ở thế hệ sau không. Với một tính trạng đổi theo môi trường, câu hỏi tiếp theo là môi trường chen vào bước nào của chuỗi gene → protein → tính trạng, như Bảng 2 đã làm với tyrosinase, Al³⁺ và phenylalanine. Muốn thấy số plastid ảnh hưởng thế nào, chạy lại đoạn mô phỏng ở mục 2 với `mo_phong(tong=20, xanh_ban_dau=10)`: sau 30 lần phân bào vẫn còn 63,6% dòng hỗn hợp, so với 26,7% khi tế bào có 10 plastid. Muốn đọc tiếp, tổng quan của Greiner và cộng sự (2015) về di truyền bào quan, Stewart và Chinnery (2015) về heteroplasmy, và Pigliucci (2005) về tiến hoá của mềm dẻo kiểu hình là ba điểm xuất phát tốt.

## Tài liệu tham khảo

Agrawal, A. A., Laforsch, C., & Tollrian, R. (1999). Transgenerational induction of defences in animals and plants. *Nature, 401*(6748), 60–63. https://doi.org/10.1038/43425

Aigner, B., Besenfelder, U., Müller, M., & Brem, G. (2000). Tyrosinase gene variants in different rabbit strains. *Mammalian Genome, 11*(8), 700–702. https://doi.org/10.1007/s003350010120

Anderson, S., Bankier, A. T., Barrell, B. G., de Bruijn, M. H. L., Coulson, A. R., Drouin, J., Eperon, I. C., Nierlich, D. P., Roe, B. A., Sanger, F., Schreier, P. H., Smith, A. J. H., Staden, R., & Young, I. G. (1981). Sequence and organization of the human mitochondrial genome. *Nature, 290*(5806), 457–465. https://doi.org/10.1038/290457a0

Balciuniene, J., & Balciunas, D. (2019). A nuclear mtDNA concatemer (Mega-NUMT) could mimic paternal inheritance of mitochondrial genome. *Frontiers in Genetics, 10*, 518. https://doi.org/10.3389/fgene.2019.00518

Baur, E. (1909). Das Wesen und die Erblichkeitsverhältnisse der „Varietates albomarginatae hort." von *Pelargonium zonale*. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre, 1*(1), 330–351. https://doi.org/10.1007/BF01990603

Bickel, H., Gerrard, J., & Hickmans, E. M. (1953). Preliminary communication [Influence of phenylalanine intake on phenylketonuria]. *The Lancet, 262*(6790), 812–813. https://doi.org/10.1016/S0140-6736(53)90473-5

Birky, C. W., Jr. (2001). The inheritance of genes in mitochondria and chloroplasts: Laws, mechanisms, and models. *Annual Review of Genetics, 35*, 125–148. https://doi.org/10.1146/annurev.genet.35.102401.090231

Blau, N., van Spronsen, F. J., & Levy, H. L. (2010). Phenylketonuria. *The Lancet, 376*(9750), 1417–1427. https://doi.org/10.1016/S0140-6736(10)60961-0

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (Bài 12: Di truyền liên kết với giới tính và di truyền ngoài nhân; Bài 13: Ảnh hưởng của môi trường lên sự biểu hiện của gen). NXB Giáo dục Việt Nam.

Bogenhagen, D. F. (2012). Mitochondrial DNA nucleoid structure. *Biochimica et Biophysica Acta – Gene Regulatory Mechanisms, 1819*(9–10), 914–920. https://doi.org/10.1016/j.bbagrm.2011.11.005

Bonduriansky, R., & Day, T. (2009). Nongenetic inheritance and its evolutionary implications. *Annual Review of Ecology, Evolution, and Systematics, 40*, 103–125. https://doi.org/10.1146/annurev.ecolsys.39.110707.173441

Correns, C. (1909). Vererbungsversuche mit blass(gelb)grünen und buntblättrigen Sippen bei *Mirabilis Jalapa*, *Urtica pilulifera* und *Lunaria annua*. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre, 1*(1), 291–329. https://doi.org/10.1007/BF01990602

Følling, A. (1934). Über Ausscheidung von Phenylbrenztraubensäure in den Harn als Stoffwechselanomalie in Verbindung mit Imbezillität. *Hoppe-Seyler's Zeitschrift für physiologische Chemie, 227*(1–4), 169–181. https://doi.org/10.1515/bchm2.1934.227.1-4.169

Giles, R. E., Blanc, H., Cann, H. M., & Wallace, D. C. (1980). Maternal inheritance of human mitochondrial DNA. *Proceedings of the National Academy of Sciences, 77*(11), 6715–6719. https://doi.org/10.1073/pnas.77.11.6715

Greiner, S., Sobanski, J., & Bock, R. (2015). Why are most organelle genomes transmitted maternally? *BioEssays, 37*(1), 80–94. https://doi.org/10.1002/bies.201400110

Hagemann, R. (2000). Erwin Baur or Carl Correns: Who really created the theory of plastid inheritance? *Journal of Heredity, 91*(6), 435–440. https://doi.org/10.1093/jhered/91.6.435

Halaban, R., Moellmann, G., Tamura, A., Kwon, B. S., Kuklinska, E., Pomerantz, S. H., & Lerner, A. B. (1988). Tyrosinases of murine melanocytes with mutations at the albino locus. *Proceedings of the National Academy of Sciences, 85*(19), 7241–7245. https://doi.org/10.1073/pnas.85.19.7241

Heard, E., & Martienssen, R. A. (2014). Transgenerational epigenetic inheritance: Myths and mechanisms. *Cell, 157*(1), 95–109. https://doi.org/10.1016/j.cell.2014.02.045

Ito, T., Aoki, D., Fukushima, K., & Yoshida, K. (2019). Direct mapping of hydrangea blue-complex in sepal tissues of *Hydrangea macrophylla*. *Scientific Reports, 9*, 5450. https://doi.org/10.1038/s41598-019-41968-7

King, R. A., Townsend, D., Oetting, W., Summers, C. G., Olds, D. P., White, J. G., & Spritz, R. A. (1991). Temperature-sensitive tyrosinase associated with peripheral pigmentation in oculocutaneous albinism. *Journal of Clinical Investigation, 87*(3), 1046–1053. https://doi.org/10.1172/JCI115064

Kwon, B. S., Halaban, R., & Chintamaneni, C. (1989). Molecular basis of mouse Himalayan mutation. *Biochemical and Biophysical Research Communications, 161*(1), 252–260. https://doi.org/10.1016/0006-291x(89)91588-x

Luo, S., Valencia, C. A., Zhang, J., Lee, N.-C., Slone, J., Gui, B., Wang, X., Li, Z., Dell, S., Brown, J., Chen, S. M., Chien, Y.-H., Hwu, W.-L., Fan, P.-C., Wong, L.-J., Atwal, P. S., & Huang, T. (2018). Biparental inheritance of mitochondrial DNA in humans. *Proceedings of the National Academy of Sciences, 115*(51), 13039–13044. https://doi.org/10.1073/pnas.1810946115

Luo, S., Valencia, C. A., Zhang, J., Lee, N.-C., et al. (2019). Reply to Lutz-Bonengel et al.: Biparental mtDNA transmission is unlikely to be the result of nuclear mitochondrial DNA segments. *Proceedings of the National Academy of Sciences, 116*(6), 1823–1824. https://doi.org/10.1073/pnas.1821357116

Lutz-Bonengel, S., & Parson, W. (2019). No further evidence for paternal leakage of mitochondrial DNA in humans yet. *Proceedings of the National Academy of Sciences, 116*(6), 1821–1822. https://doi.org/10.1073/pnas.1820533116

Lyons, L. A., Imes, D. L., Rah, H. C., & Grahn, R. A. (2005). Tyrosinase mutations associated with Siamese and Burmese patterns in the domestic cat (*Felis catus*). *Animal Genetics, 36*(2), 119–126. https://doi.org/10.1111/j.1365-2052.2005.01253.x

Negishi, T., Oshima, K., Hattori, M., Kanai, M., Mano, S., Nishimura, M., & Yoshida, K. (2012). Tonoplast- and plasma membrane-localized aquaporin-family transporters in blue hydrangea sepals of aluminum hyperaccumulating plant. *PLoS ONE, 7*(8), e43189. https://doi.org/10.1371/journal.pone.0043189

Pigliucci, M. (2005). Evolution of phenotypic plasticity: Where are we going now? *Trends in Ecology & Evolution, 20*(9), 481–486. https://doi.org/10.1016/j.tree.2005.06.001

Sarkar, S. (1999). From the *Reaktionsnorm* to the adaptive norm: The norm of reaction, 1909–1960. *Biology and Philosophy, 14*(2), 235–252. https://doi.org/10.1023/A:1006690502648

Schwartz, M., & Vissing, J. (2002). Paternal inheritance of mitochondrial DNA. *New England Journal of Medicine, 347*(8), 576–580. https://doi.org/10.1056/NEJMoa020350

Shamsnajafabadi, H., MacLaren, R. E., & Cehajic-Kapetanovic, J. (2023). Current and future landscape in genetic therapies for Leber hereditary optic neuropathy. *Cells, 12*(15), 2013. https://doi.org/10.3390/cells12152013

Stewart, J. B., & Chinnery, P. F. (2015). The dynamics of mitochondrial DNA heteroplasmy: Implications for human health and disease. *Nature Reviews Genetics, 16*(9), 530–542. https://doi.org/10.1038/nrg3966

Sturtevant, A. H. (1923). Inheritance of direction of coiling in *Limnaea*. *Science, 58*(1501), 269–270. https://doi.org/10.1126/science.58.1501.269

van Spronsen, F. J., Blau, N., Harding, C., Burlina, A., Longo, N., & Bosch, A. M. (2021). Phenylketonuria. *Nature Reviews Disease Primers, 7*, 36. https://doi.org/10.1038/s41572-021-00267-0

Via, S., & Lande, R. (1985). Genotype-environment interaction and the evolution of phenotypic plasticity. *Evolution, 39*(3), 505–522. https://doi.org/10.1111/j.1558-5646.1985.tb00391.x

Waddington, C. H. (1953). Genetic assimilation of an acquired character. *Evolution, 7*(2), 118–126. https://doi.org/10.1111/j.1558-5646.1953.tb00070.x

Wallace, D. C., Singh, G., Lott, M. T., Hodge, J. A., Schurr, T. G., Lezza, A. M. S., Elsas, L. J., II, & Nikoskelainen, E. K. (1988). Mitochondrial DNA mutation associated with Leber's hereditary optic neuropathy. *Science, 242*(4884), 1427–1430. https://doi.org/10.1126/science.3201231

Wei, W., Pagnamenta, A. T., Gleadall, N., Sanchis-Juan, A., et al. (2020). Nuclear-mitochondrial DNA segments resemble paternally inherited mitochondrial DNA in humans. *Nature Communications, 11*, 1740. https://doi.org/10.1038/s41467-020-15336-3

Yoshida, K., Oyama, K.-I., & Kondo, T. (2021). Insight into chemical mechanisms of sepal color development and variation in hydrangea. *Proceedings of the Japan Academy, Series B, 97*(2), 51–68. https://doi.org/10.2183/pjab.97.003

Yuan, J., Zhao, J., Ye, C., Pang, L., Zhang, X., Luk, A., Du, Y., Fan, K. Y., Zhang, X., Li, B., & Chen, C. (2023). Leber's hereditary optic neuropathy with mitochondrial DNA mutation G11778A: A systematic literature review and meta-analysis. *BioMed Research International, 2023*, 1107866. https://doi.org/10.1155/2023/1107866
