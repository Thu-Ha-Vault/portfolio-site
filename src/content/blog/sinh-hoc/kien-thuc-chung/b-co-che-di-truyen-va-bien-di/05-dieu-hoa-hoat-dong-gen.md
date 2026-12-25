---
title: >-
  Operon lac và điều hoà hoạt động gen: từ thí nghiệm Jacob–Monod đến
  allolactose
type: article
tags:
  - article
  - biology
  - genetics
  - gene-regulation
  - molecular-biology
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Điều hoà hoạt động
  gen.md
url: /blog/dieu-hoa-hoat-dong-gen/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 5
translationUrl: /en/blog/dieu-hoa-hoat-dong-gen/
translationTitle: 'The lac operon and gene regulation: from Jacob and Monod to allolactose'
description: >-
  Operon lac là gì, allolactose và CAP–cAMP điều khiển nó ra sao, thí nghiệm
  Jacob–Monod chứng minh mô hình thế nào: giải thích có dẫn nguồn.
isIndex: false
---
Điều hoà hoạt động gen là việc tế bào quyết định gen nào được phiên mã, dịch mã và ở mức nào. Ở vi khuẩn *Escherichia coli*, ví dụ kinh điển là operon lac, cụm ba gen lacZ, lacY, lacA giúp tế bào sử dụng đường lactose. Operon này bị khoá bởi protein ức chế LacI, và phân tử mở khoá trong tế bào là allolactose chứ không phải chính lactose: khoảng một nửa số phân tử lactose phản ứng với β-galactosidase được chuyển thành allolactose (Juers et al., 2012). Bài dành cho học sinh chuyên Sinh và sinh viên năm đầu, đi lần lượt qua cơ chế bật–tắt, các thí nghiệm của Jacob và Monod (Nobel 1965) đứng sau sơ đồ, vai trò của glucose và CAP–cAMP, tính lưỡng ổn và điều hoà ở nhân thực.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Operon lac** gồm promoter, operator và ba gen lacZ, lacY, lacA được phiên mã thành **một mRNA**; gen điều hoà lacI nằm ngoài operon.
- **Khoá âm:** protein ức chế LacI gắn operator; **allolactose** gắn LacI làm nó rời operator.
- **Chìa dương:** CAP–cAMP giúp RNA polymerase khởi đầu phiên mã; glucose kìm operon chủ yếu bằng cách chặn chất cảm ứng đi vào tế bào.
- Mô hình được suy ra từ đột biến và thể lưỡng bội từng phần trước khi ai nhìn thấy protein ức chế, rồi được hoá sinh và cấu trúc tinh thể xác nhận.

</div>

## 1. Điều hoà hoạt động gen là gì và operon lac gồm những gì

Gần như mọi tế bào trong một cơ thể đa bào mang cùng một bộ gen, nhưng tại một thời điểm chỉ một phần nhỏ số gen hoạt động. Gen nào bật phụ thuộc loại tế bào, giai đoạn phát triển và [điều kiện môi trường](/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/). Tế bào có thể điều chỉnh sản phẩm của gen ở nhiều cấp: nhiễm sắc thể, phiên mã, sau phiên mã, dịch mã và sau dịch mã. Ở vi khuẩn, cấp chủ yếu là **phiên mã**, tức RNA polymerase có bắt đầu tổng hợp mRNA từ một đoạn DNA hay không (ôn lại ở bài [nhân đôi DNA, phiên mã và dịch mã](/blog/nhan-doi-dna-phien-ma-va-dich-ma/)).

Với *E. coli*, bài toán rất cụ thể. Không có lactose thì đừng tốn năng lượng làm enzyme phân giải nó; lactose xuất hiện thì phải có enzyme thật nhanh. Lời giải là **operon**: một nhóm gen cấu trúc nằm kề nhau, cùng chịu kiểm soát của một operator và được phiên mã thành một mRNA chung (Jacob, 1965).

**Bảng 1.** Thành phần của operon lac và gen điều hoà đi kèm

| Thành phần | Bản chất | Chức năng |
|---|---|---|
| lacI (gen điều hoà, ký hiệu R) | gen nằm ngoài operon, có promoter riêng | mã hoá protein ức chế LacI, phiên mã liên tục |
| P (promoter, vùng khởi động) | trình tự DNA | nơi RNA polymerase nhận biết và gắn vào |
| O (operator, vùng vận hành) | trình tự DNA | nơi protein ức chế gắn vào |
| lacZ | gen cấu trúc | β-galactosidase: thuỷ phân lactose, tạo allolactose |
| lacY | gen cấu trúc | lactose permease: đưa lactose vào tế bào |
| lacA | gen cấu trúc | galactoside acetyltransferase: vai trò sinh lý chưa rõ |

Có hai chi tiết hay bị lướt qua. Thứ nhất, gen lacI **không thuộc operon**. Nó có promoter riêng, một promoter yếu, và được phiên mã liên tục ở mức thấp, nên tế bào lúc nào cũng có sẵn protein ức chế (Calos, 1978). Thứ hai, ba gen cấu trúc không cùng làm việc "phân giải lactose". Chỉ LacZ cắt lactose; LacY là protein vận chuyển; còn vai trò sinh học của LacA đến nay vẫn bỏ ngỏ (Roderick, 2005).

## 2. Operon lac bật và tắt thế nào

### 2.1. Khi không có lactose

Gen lacI phiên mã, dịch mã tạo **protein ức chế (repressor)** LacI. Protein này gắn vào operator, nằm ngay sau promoter, nên RNA polymerase không phiên mã được lacZ, lacY, lacA.

Tuy vậy, operon không tắt tuyệt đối. Theo dõi từng phân tử permease gắn huỳnh quang, Choi và cộng sự (2008) thấy tế bào chưa cảm ứng vẫn có vài permease trên màng, do protein ức chế thỉnh thoảng buông một phần khỏi DNA. Mức nền này là "cửa" để lactose lọt vào khi nó xuất hiện; nếu operon tắt tuyệt đối, lactose không vào được để mở khoá chính operon đó.

### 2.2. Khi có lactose: allolactose mới là chìa khoá

Lactose vào tế bào qua số ít LacY có sẵn. Lượng nhỏ β-galactosidase có sẵn làm một trong hai việc: thuỷ phân lactose thành glucose và galactose, hoặc chuyển gốc galactose sang vị trí O6 của chính glucose vừa tách ra, tạo **allolactose**. Khoảng 50% số phân tử lactose phản ứng với enzyme đi theo đường thứ hai (Juers et al., 2012). Lactose và allolactose cùng gồm galactose và glucose, chỉ khác liên kết (β-1,4 và β-1,6), và chính allolactose gắn vào protein ức chế.

Khi allolactose gắn vào, protein ức chế đổi cấu hình (biến đổi dị lập thể, allosteric) và giảm ái lực với operator (Lewis, 2005). Nó rời DNA, RNA polymerase phiên mã lacZ, lacY, lacA thành một mRNA, ribosome dịch mã ra ba protein. Nhiều LacY kéo nhiều lactose vào hơn, nhiều LacZ tạo nhiều allolactose hơn. Đó là một vòng phản hồi dương, và mục 6 sẽ quay lại với nó.

Lactose tự nó không đủ để mở khoá. Chủng hỏng hẳn lacZ vẫn tạo LacY khi nuôi với IPTG nhưng không tạo khi nuôi với lactose (Juers et al., 2012). Từ thập niên 1950, khi so sánh nhiều galactoside, nhóm của Monod đã thấy lactose là cơ chất tốt của enzyme nhưng tự nó không có hoạt tính cảm ứng (Monod, 1965). Lời giải đến năm 1972, khi Jobe và Bourgeois xác định chất cảm ứng tự nhiên là allolactose (Jobe & Bourgeois, 1972).

**IPTG** (isopropyl-β-D-thiogalactoside) là chất cảm ứng "gratuitous": gắn protein ức chế nhưng không bị β-galactosidase phân giải, nên nồng độ giữ ổn định (Lewis et al., 1996). Từ năm 1954 nhóm Monod đã dùng thiogalactoside theo cách này để tách việc cảm ứng khỏi việc chuyển hoá đường (Monod, 1965); ngày nay IPTG được dùng để bật biểu hiện protein tái tổ hợp.

```mermaid
flowchart TB
    A[Không có lactose] --> B[LacI gắn operator]
    B --> C[lacZ, lacY, lacA chỉ phiên mã ở mức nền]
    D[Có lactose] --> E[LacZ chuyển một phần lactose thành allolactose]
    E --> F[Allolactose gắn LacI, LacI rời operator]
    F --> G[RNA polymerase phiên mã lacZ, lacY, lacA thành một mRNA]
```

### 2.3. Số lần phiên mã của Z, Y, A và của lacI

Z, Y, A nằm trên một mRNA nên mỗi lần operon mở, cả ba cùng được phiên mã: số lần phiên mã bằng nhau. Bằng chứng di truyền sớm là mọi đột biến làm operon biểu hiện liên tục, dù ở gen điều hoà hay operator, đều ảnh hưởng **cùng lúc và cùng mức** đến cả ba protein (Jacob, 1965).

lacI và Z, Y, A cùng trên nhiễm sắc thể vi khuẩn nên nhân đôi cùng số lần. Nhưng lacI có promoter riêng nên số lần phiên mã của nó nhìn chung **khác** Z, Y, A và không phụ thuộc lactose. Lưu ý thêm: số lần phiên mã bằng nhau chưa có nghĩa lượng protein bằng nhau, vì lượng protein còn tuỳ hiệu quả dịch mã và độ bền của từng protein.

## 3. Mô hình được suy ra thế nào: logic thí nghiệm của Jacob và Monod

Jacob và Monod suy ra sơ đồ ở mục 2 khi chưa ai tinh sạch được protein ức chế. Công cụ của họ chỉ có đột biến, tiếp hợp vi khuẩn và logic di truyền.

### 3.1. Từ "enzyme thích nghi" đến hai loại đột biến

Khoảng năm 1940, Monod thấy *E. coli* nuôi với một số cặp đường có đường cong tăng trưởng hai pha, ngăn cách bởi một khoảng ngừng: hiện tượng **diauxie**. André Lwoff gợi ý nó liên quan đến "enzyme thích nghi", tức enzyme chỉ xuất hiện khi có cơ chất (Monod, 1965). Đến thập niên 1950, người ta biết hai loại đột biến: một loại làm mất enzyme hoạt động, loại kia làm enzyme được tạo cả khi không có chất cảm ứng, gọi là **biểu hiện liên tục** (constitutive) (Jacob, 1965).

### 3.2. Thí nghiệm PaJaMo: "ức chế cái ức chế"

Pardee, Jacob và Monod (1959) dùng tiếp hợp: tế bào cho chuyển đoạn nhiễm sắc thể mang alen lac sang tế bào nhận mang alen đột biến, tạo hợp tử lưỡng bội tạm thời. Thí nghiệm PaJaMo cho hai kết quả bất ngờ (Monod, 1965):

1. Gen z vừa được đưa vào tạo β-galactosidase gần như ngay lập tức và ở tốc độ tối đa, một nguồn gốc của giả thuyết mRNA ngắn hạn.
2. Alen "cảm ứng được" của gen i trội so với alen "biểu hiện liên tục", nhưng tính trội hiện ra chậm.

Kết quả thứ hai được giải thích nếu gen i tạo một **sản phẩm trong tế bào chất** ngăn tổng hợp enzyme, cần thời gian để tích luỹ. Nhóm gọi nó là **repressor**; chất cảm ứng không ra lệnh tạo enzyme mà **ức chế cái ức chế** (Monod, 1965).

### 3.3. Thể lưỡng bội từng phần và phép thử cis/trans

Có chất ức chế thì phải có nơi nhận nó trên DNA. Jacob (1965) giải thích bằng hình ảnh hai cánh cửa, mỗi cửa có một máy thu, và hai máy phát cùng phát tín hiệu "đóng cửa". Hỏng một máy phát, máy kia vẫn phát, cả hai cửa vẫn đóng: máy phát hỏng là **lặn**. Hỏng một máy thu, chỉ riêng cửa của nó mở: máy thu hỏng là **trội**, nhưng tác động chỉ ở **cis** (cùng phân tử DNA), không ở **trans** (sang phân tử khác).

Phép thử cần vi khuẩn lưỡng bội ổn định cho vùng lac. Nhóm Jacob tách được episome F đã mang theo một đoạn nhiễm sắc thể kề bên; vi khuẩn mang episome này (F′ lac) là **thể lưỡng bội từng phần** ổn định, ghép được mọi tổ hợp alen. Các đột biến biểu hiện liên tục chia đúng thành hai nhóm như dự đoán (Jacob, 1965):

- Nhóm **lặn**, xác định "máy phát": gen điều hoà i (nay là lacI), đột biến ký hiệu i⁻.
- Nhóm **trội** nhưng chỉ làm các gen cùng nhiễm sắc thể (cis) biểu hiện liên tục, xác định "máy thu": **operator**, đột biến ký hiệu o^c.

Bảng 2 tóm tắt logic này bằng vài kiểu gen minh hoạ, dựng lại từ mô tả của Jacob (1965) và Monod (1965).

**Bảng 2.** Phép thử cis/trans: β-galactosidase có được tổng hợp không

| Kiểu gen (F′ / nhiễm sắc thể) | Không chất cảm ứng | Có chất cảm ứng | Kết luận |
|---|---|---|---|
| i⁺ o⁺ z⁺ (kiểu dại) | không | có | cảm ứng được |
| i⁻ o⁺ z⁺ | có | có | biểu hiện liên tục |
| F′ i⁺ o⁺ z⁻ / i⁻ o⁺ z⁺ | không | có | i⁺ trội, sản phẩm tác động trans |
| F′ i⁺ o^c z⁺ / i⁺ o⁺ z⁻ | có | có | o^c làm z⁺ cùng phân tử biểu hiện liên tục |
| F′ i⁺ o^c z⁻ / i⁺ o⁺ z⁺ | không | có | o^c không ảnh hưởng phân tử kia: tác động cis |
| F′ i^s o⁺ z⁺ / i⁺ o⁺ z⁺ | không | không | i^s trội, không cảm ứng được |

Định nghĩa trong Bảng 1 vì thế có cơ sở thực nghiệm: gen điều hoà tạo sản phẩm khuếch tán (trans), operator là đoạn DNA không tạo sản phẩm (cis). lacI⁻ và lacO^c cũng là ví dụ điển hình của đột biến điều hoà, loại không làm hỏng enzyme mà làm sai thời điểm và mức biểu hiện (xem bài [đột biến gen](/blog/dot-bien-gen/)).

### 3.4. Đột biến i^s: một dự đoán đúng

Monod (1965) lập luận rằng protein ức chế phải nhận biết hai thứ: chất cảm ứng và operator. Mất khả năng nhận operator cho kiểu i⁻. Nếu một đột biến làm mất khả năng nhận chất cảm ứng mà vẫn nhận operator, vi khuẩn sẽ **không bao giờ cảm ứng được**, và trong thể lưỡng bội đột biến đó trội cả cis lẫn trans, vì protein ức chế "điếc" vẫn khoá operator trên cả hai phân tử DNA. Nhóm phân lập được đúng các đột biến như vậy, nay ký hiệu i^s (siêu ức chế).

### 3.5. Promoter và giải Nobel 1965

Mô hình năm 1961 (Jacob & Monod, 1961) tập trung vào gen điều hoà, protein ức chế và operator. Đến bài giảng Nobel năm 1965, sơ đồ vùng lactose của Jacob đã có thêm **p (promoter)** giữa gen i và operator (Jacob, 1965). Sơ đồ R – P – O – Z – Y – A quen thuộc là kết quả cộng dồn nhiều năm, không phải bản vẽ của riêng một bài báo.

Giải Nobel Sinh lý học hoặc Y học năm 1965 được trao cho François Jacob, André Lwoff và Jacques Monod, cho các phát hiện về kiểm soát di truyền đối với tổng hợp enzyme và virus (Nobel Prize Outreach, n.d.). Phần "virus" là hiện tượng tiềm tan (lysogeny) của phage, nghiên cứu ở phòng thí nghiệm của Lwoff, một hệ cũng dùng gen điều hoà và chất ức chế (Jacob, 1965).

## 4. Từ hộp đen đến phân tử: protein ức chế, operator và vòng DNA

Năm 1966, Gilbert và Müller-Hill tinh sạch được protein ức chế lac, biến một khái niệm di truyền thành protein đo đếm được (Gilbert & Müller-Hill, 1966). Ba mươi năm sau, Lewis và cộng sự (1996) công bố cấu trúc tinh thể của nó ở ba trạng thái: đứng riêng, gắn IPTG, và gắn một đoạn operator đối xứng dài 21 cặp base. Protein ức chế lac là một **tetramer**, và operon lac có **ba vị trí nhận biết** nó trong khoảng 500 cặp base; một tetramer có thể gắn đồng thời hai vị trí, làm đoạn DNA giữa chúng cong thành vòng.

Chữ "O" trong sơ đồ thực ra là operator chính O1, đi cùng hai operator phụ O2 và O3. Oehler và cộng sự (1990) lần lượt phá các operator trên nhiễm sắc thể và thấy:

- Mất O2 hoặc O3: mức ức chế giảm khoảng 2–3 lần.
- Mất cả hai: mức ức chế giảm hơn 50 lần.
- Chỉ còn O1: protein ức chế chỉ kìm được khoảng 20 lần; dạng dimer, không tạo được vòng, cũng chỉ ức chế yếu như vậy.

Nhóm kết luận sự hợp tác giữa các operator đến từ vòng DNA do tetramer tạo ra.

```mermaid
flowchart TB
    T[Một tetramer LacI có hai đầu gắn DNA] --> A[Một đầu gắn O1]
    T --> B[Đầu kia gắn O2 hoặc O3]
    A --> L[DNA giữa hai operator cong thành vòng]
    B --> L
    L --> K[Ức chế mạnh hơn nhiều so với chỉ có O1]
```

Vòng DNA cũng giải thích mức nền ở mục 2.1: tetramer buông một operator nhưng vẫn bám DNA, và trong khoảng ngắn đó một ít mRNA được tạo (Choi et al., 2008). Sau năm mươi năm kiểm tra bằng di truyền, hoá sinh và cấu trúc, các nguyên lý của mô hình operon và chuyển đổi dị lập thể về cơ bản không đổi (Lewis, 2013).

## 5. Điều hoà dương: CAP–cAMP và câu chuyện glucose

### 5.1. Chìa dương CAP–cAMP

Protein ức chế chỉ trả lời câu hỏi "có lactose không". Khi môi trường có cả glucose, vi khuẩn dùng glucose trước rồi mới chuyển sang lactose, tạo đường tăng trưởng hai pha. Hiện tượng glucose kìm việc dùng nguồn carbon khác gọi là ức chế dị hoá carbon (carbon catabolite repression), và vi khuẩn có nhiều cơ chế cho nó (Görke & Stülke, 2008).

Zubay, Schwartz và Beckwith (1970) dùng hệ không tế bào tổng hợp β-galactosidase và thấy cAMP cần cho việc khởi đầu tổng hợp mRNA; cAMP cùng một protein gắn nó, **CAP** (còn gọi CRP), tạo thành **hệ điều hoà dương**. Theo tổng quan của Busby và Ebright (1999), ở promoter **lớp I** CAP gắn phía trước RNA polymerase và tiếp xúc đầu C của tiểu đơn vị α, giúp enzyme gắn promoter; ở **lớp II** CAP tiếp xúc thêm đầu N của tiểu đơn vị α, giúp phức hợp chuyển sang trạng thái "mở". Ở mức phổ thông: CAP–cAMP giúp RNA polymerase gắn và khởi đầu phiên mã hiệu quả hơn. Promoter lac là ví dụ kinh điển của một promoter vừa chịu điều hoà dương bởi CRP vừa chịu điều hoà âm bởi LacI (Borukhov & Lee, 2005).

**Bảng 3.** Trạng thái operon lac theo glucose và lactose

| Glucose | Lactose | Protein ức chế | CAP–cAMP | Phiên mã lacZYA |
|---|---|---|---|---|
| có | không | gắn operator | thấp theo mô hình cũ (xem 5.2) | mức nền |
| không | không | gắn operator | cao | mức nền |
| có | có | phần lớn vẫn gắn, vì ít chất cảm ứng vào được | thấp theo mô hình cũ (xem 5.2) | thấp |
| không | có | rời operator | cao | cao |

### 5.2. Cập nhật: glucose chặn ở cửa vào

Mô hình phổ biến giải thích dòng thứ ba bằng cAMP: có glucose thì cAMP thấp, CAP không hoạt hoá. Inada, Kimata và Aiba (1996) kiểm tra trực tiếp trong diauxie glucose–lactose:

1. Mức cAMP và CRP ở pha dùng lactose **không cao hơn** pha dùng glucose.
2. Thêm cAMP từ ngoài xoá được tăng trưởng hai pha nhưng **không xoá** ức chế β-galactosidase của glucose.
3. Phá gen lacI hoặc thêm IPTG thì ức chế của glucose biến mất.

Kết luận: glucose kìm β-galactosidase chủ yếu nhờ **inducer exclusion**: hệ vận chuyển đường phụ thuộc phosphoenolpyruvate (PTS), khi đang đưa glucose vào, chặn hoạt động của LacY, nên ít lactose vào, ít allolactose, và protein ức chế vẫn ngồi trên operator. Kimata và cộng sự (1997) thấy tăng mạnh lượng LacY thì hiệu ứng glucose biến mất, và bổ sung rằng CRP–cAMP vẫn cần cho diauxie nhưng gián tiếp: nó hoạt hoá gen ptsG mã hoá kênh vận chuyển glucose chính.

```mermaid
flowchart TB
    G[Glucose] --> P[Hệ PTS vận chuyển glucose]
    L[Lactose] --> Y[Permease LacY]
    C[cAMP gắn CAP] --> R[CAP hoạt hoá RNA polymerase]
    P -- inducer exclusion --> Y
    Y --> A[Allolactose làm LacI rời operator]
    A --> M[Phiên mã lacZ, lacY, lacA]
    R --> M
```

CAP–cAMP vẫn là chất hoạt hoá cần cho operon biểu hiện mạnh. Nhưng câu "glucose làm giảm cAMP nên operon tắt" chỉ kể một nửa câu chuyện. Ở hệ glucose–lactose, nút chặn chính nằm ở cửa vào của chất cảm ứng.

## 6. Công tắc bật–tắt: tính lưỡng ổn và hiện tượng trễ

Vòng phản hồi dương ở mục 2.2 có một hệ quả mà sơ đồ hai trạng thái không cho thấy. Ngay từ năm 1957, Novick và Weiner đặt tên bài báo là "Enzyme induction as an all-or-none phenomenon": cảm ứng enzyme là hiện tượng **"tất cả hoặc không"** (Novick & Weiner, 1957).

Ozbudak và cộng sự (2004) dựng **sơ đồ pha** của mạng sử dụng lactose và cho thấy mạng kiểu dại **lưỡng ổn**, có **hiện tượng trễ** (hysteresis): trạng thái tế bào phụ thuộc vào việc nó đã bật từ trước hay chưa. Nhóm còn chuyển đáp ứng có trễ thành đáp ứng tăng dần, và nhấn mạnh phản hồi dương tự nó **không bảo đảm** đa ổn định. Choi và cộng sự (2008) tìm ra sự kiện quyết định: ở nồng độ chất cảm ứng trung gian, quần thể giống hệt nhau về di truyền tách thành hai kiểu hình; mức nền đến từ việc tetramer buông **một phần**, còn những lần hiếm hoi nó rời DNA **hoàn toàn** tạo một đợt permease lớn, đẩy tế bào sang trạng thái bật.

Bạn có thể thấy trực giác của hiện tượng trễ qua một mô hình đồ chơi. Gọi x là lượng LacY (chuẩn hoá 0–1), u là nồng độ chất cảm ứng bên ngoài; chất cảm ứng trong tế bào tỉ lệ với u·x:

$$\frac{dx}{dt} = a_0 + (1 - a_0)\,\frac{(u x)^n}{K^n + (u x)^n} - x$$

Tham số tự chọn ($a_0 = 0{,}01$, $K = 1$), không hiệu chỉnh trên số liệu thật; các mô hình định lượng đầy đủ được tổng quan trong Santillán và Mackey (2008). Code dưới đây tăng dần rồi giảm dần u và ghi trạng thái ổn định:

```python
import numpy as np

a0, K = 0.01, 1.0                        # mức nền và ngưỡng (tự chọn)

def on_dinh(x, u, n, dt=0.05, buoc=4000):
    """Chạy dx/dt = a0 + (1 - a0)·s^n/(K^n + s^n) - x đến trạng thái ổn định, với s = u·x."""
    for _ in range(buoc):
        s = u * x                        # chất cảm ứng vào tế bào tỉ lệ với lượng LacY
        x += dt * (a0 + (1 - a0) * s**n / (K**n + s**n) - x)
    return x

us = np.linspace(0.3, 7, 135)            # nồng độ chất cảm ứng bên ngoài
for n in (2, 1):
    di_len, x = [], a0                   # tăng dần, xuất phát từ trạng thái "tắt"
    for u in us:
        x = on_dinh(x, u, n); di_len.append(x)
    di_xuong, x = [], 1.0                # giảm dần, xuất phát từ trạng thái "bật"
    for u in us[::-1]:
        x = on_dinh(x, u, n); di_xuong.append(x)
    di_len, di_xuong = np.array(di_len), np.array(di_xuong[::-1])
    print(f"n = {n}: bật khi u ≈ {us[np.argmax(di_len > 0.5)]:.2f}, "
          f"tắt khi u ≈ {us[np.argmax(di_xuong > 0.5)]:.2f}")
# n = 2: bật khi u ≈ 5.10, tắt khi u ≈ 2.00
# n = 1: bật khi u ≈ 2.00, tắt khi u ≈ 2.00
```

![Mô phỏng minh hoạ (tham số tự chọn, không phải số liệu đo)](/vault-assets/bv-05-ieu-hoa-hoat-ong-gen-1-49644326.webp)
*Hình 1. Mô phỏng minh hoạ (tham số tự chọn, không phải số liệu đo). Trái: với n = 2, tế bào đang tắt chỉ bật khi u vượt khoảng 5,1, còn tế bào đang bật chỉ tắt khi u xuống dưới khoảng 2,0. Phải: với n = 1, cùng vòng phản hồi dương nhưng không có trễ.*

Hình 1 minh hoạ ở mức trực giác hai ý của Ozbudak và cộng sự (2004): phản hồi dương có thể tạo công tắc có "trí nhớ", nhưng không phải lúc nào cũng tạo ra.

## 7. Từ nhân sơ sang nhân thực

Operon lac là hệ **cảm ứng được**: chất chuyển hoá làm bất hoạt protein ức chế để bật gen. Vi khuẩn còn có hệ **ức chế được** như operon tổng hợp tryptophan, nơi sản phẩm cuối hoạt hoá protein ức chế để tắt gen khi đã đủ (Jacob, 1965; Monod, 1965). Hai kiểu dùng chung bộ ba gen điều hoà – protein ức chế – operator, chỉ ngược chiều tín hiệu.

Nhân thực dùng cùng nguyên lý, nhưng có thêm nhiều cấp điều hoà mà vi khuẩn không có hoặc ít dùng.

**Bảng 4.** Các cấp điều hoà hoạt động gen

| Cấp | Nhân thực (ví dụ) | Nhân sơ (ví dụ) |
|---|---|---|
| Nhiễm sắc thể | biến đổi histone, methyl hoá DNA | ít vai trò |
| Phiên mã | nhân tố phiên mã, vùng tăng cường | cấp chủ yếu: LacI, CAP–cAMP |
| Sau phiên mã | cắt nối thay thế, vận chuyển mRNA ra khỏi nhân | phiên mã và dịch mã cùng một khoang |
| Dịch mã | điều hoà khởi đầu dịch mã | có, ít nổi bật ở hệ lac |
| Sau dịch mã | biến đổi, phân giải protein | điều hoà hoạt tính protein, ví dụ PTS ức chế LacY (inducer exclusion) |

Ở phôi động vật, điều hoà gen còn là "trí nhớ" giữ số phận tế bào qua nhiều lần phân chia; chi tiết về histone, methyl hoá DNA và splicing nằm ở bài [Cell commitment và điều hoà biểu hiện gene](/blog/cell-commitment-and-differential-gene-expression/). Hiện tượng trễ của operon lac cũng là một dạng trí nhớ, nhưng cơ chế khác hẳn.

## 8. Năm cách hiểu sai thường gặp

**Bảng 5.** Cách nói giản lược và cách nói chính xác hơn

| Cách nói giản lược | Chính xác hơn | Nguồn |
|---|---|---|
| Lactose gắn vào protein ức chế | Allolactose, do β-galactosidase tạo từ lactose, gắn vào protein ức chế | Jobe & Bourgeois (1972); Juers et al. (2012) |
| Gen điều hoà R là một phần của operon | lacI nằm ngoài operon, có promoter riêng | Calos (1978) |
| Z, Y, A đều là enzyme phân giải lactose | Chỉ LacZ phân giải; LacY vận chuyển; vai trò LacA chưa rõ | Roderick (2005) |
| Không có lactose thì Z, Y, A hoàn toàn không phiên mã | Có phiên mã nền rất thấp, cần cho cảm ứng | Choi et al. (2008) |
| Glucose ức chế operon lac vì làm giảm cAMP | Trong diauxie glucose–lactose, chủ yếu do inducer exclusion | Inada et al. (1996); Kimata et al. (1997) |

Khi trả lời câu hỏi cơ chế, bạn có thể viết "lactose (thực chất là allolactose, một đồng phân của lactose) gắn vào protein ức chế". Cách viết này giữ cách nói quen thuộc mà vẫn đúng về phân tử.

## Kết luận

Sau hơn sáu mươi năm, phần lõi của mô hình Jacob–Monod vẫn đứng vững: một protein ức chế khuếch tán, tác động trans, khoá một trình tự DNA tác động cis, và chất cảm ứng mở khoá bằng cách đổi hình dạng protein ức chế. Thứ thay đổi là chi tiết. Chìa khoá thật là allolactose, ổ khoá có ba operator và một vòng DNA, operon cần thêm chìa dương CAP–cAMP, và glucose chặn chủ yếu ở cửa vào. Các đột biến lacI⁻, lacO^c và i^s từng giúp dựng mô hình cũng là cầu nối sang bài tiếp theo về [đột biến gen](/blog/dot-bien-gen/).

## Tài liệu tham khảo

Borukhov, S., & Lee, J. (2005). RNA polymerase structure and function at lac operon. *Comptes Rendus Biologies, 328*(6), 576–587. https://doi.org/10.1016/j.crvi.2005.03.007

Busby, S., & Ebright, R. H. (1999). Transcription activation by catabolite activator protein (CAP). *Journal of Molecular Biology, 293*(2), 199–213. https://doi.org/10.1006/jmbi.1999.3161

Calos, M. P. (1978). DNA sequence for a low-level promoter of the lac repressor gene and an 'up' promoter mutation. *Nature, 274*(5673), 762–765. https://doi.org/10.1038/274762a0

Choi, P. J., Cai, L., Frieda, K., & Xie, X. S. (2008). A stochastic single-molecule event triggers phenotype switching of a bacterial cell. *Science, 322*(5900), 442–446. https://doi.org/10.1126/science.1161427

Gilbert, W., & Müller-Hill, B. (1966). Isolation of the lac repressor. *Proceedings of the National Academy of Sciences, 56*(6), 1891–1898. https://doi.org/10.1073/pnas.56.6.1891

Görke, B., & Stülke, J. (2008). Carbon catabolite repression in bacteria: Many ways to make the most out of nutrients. *Nature Reviews Microbiology, 6*(8), 613–624. https://doi.org/10.1038/nrmicro1932

Inada, T., Kimata, K., & Aiba, H. (1996). Mechanism responsible for glucose-lactose diauxie in *Escherichia coli*: Challenge to the cAMP model. *Genes to Cells, 1*(3), 293–301. https://doi.org/10.1046/j.1365-2443.1996.24025.x

Jacob, F. (1965). *Genetics of the bacterial cell* [Nobel lecture]. NobelPrize.org. https://www.nobelprize.org/uploads/2018/06/jacob-lecture.pdf

Jacob, F., & Monod, J. (1961). Genetic regulatory mechanisms in the synthesis of proteins. *Journal of Molecular Biology, 3*(3), 318–356. https://doi.org/10.1016/S0022-2836(61)80072-7

Jobe, A., & Bourgeois, S. (1972). lac repressor-operator interaction. VI. The natural inducer of the lac operon. *Journal of Molecular Biology, 69*(3), 397–408. https://doi.org/10.1016/0022-2836(72)90253-7

Juers, D. H., Matthews, B. W., & Huber, R. E. (2012). LacZ β-galactosidase: Structure and function of an enzyme of historical and molecular biological importance. *Protein Science, 21*(12), 1792–1807. https://doi.org/10.1002/pro.2165

Kimata, K., Takahashi, H., Inada, T., Postma, P., & Aiba, H. (1997). cAMP receptor protein-cAMP plays a crucial role in glucose-lactose diauxie by activating the major glucose transporter gene in *Escherichia coli*. *Proceedings of the National Academy of Sciences, 94*(24), 12914–12919. https://doi.org/10.1073/pnas.94.24.12914

Lewis, M. (2005). The lac repressor. *Comptes Rendus Biologies, 328*(6), 521–548. https://doi.org/10.1016/j.crvi.2005.04.004

Lewis, M. (2013). Allostery and the lac operon. *Journal of Molecular Biology, 425*(13), 2309–2316. https://doi.org/10.1016/j.jmb.2013.03.003

Lewis, M., Chang, G., Horton, N. C., Kercher, M. A., Pace, H. C., Schumacher, M. A., Brennan, R. G., & Lu, P. (1996). Crystal structure of the lactose operon repressor and its complexes with DNA and inducer. *Science, 271*(5253), 1247–1254. https://doi.org/10.1126/science.271.5253.1247

Monod, J. (1965, December 11). *From enzymatic adaptation to allosteric transitions* [Nobel lecture]. NobelPrize.org. https://www.nobelprize.org/uploads/2018/06/monod-lecture.pdf

Nobel Prize Outreach. (n.d.). *The Nobel Prize in Physiology or Medicine 1965*. NobelPrize.org. https://www.nobelprize.org/prizes/medicine/1965/summary/

Novick, A., & Weiner, M. (1957). Enzyme induction as an all-or-none phenomenon. *Proceedings of the National Academy of Sciences, 43*(7), 553–566. https://doi.org/10.1073/pnas.43.7.553

Oehler, S., Eismann, E. R., Krämer, H., & Müller-Hill, B. (1990). The three operators of the lac operon cooperate in repression. *The EMBO Journal, 9*(4), 973–979. https://doi.org/10.1002/j.1460-2075.1990.tb08199.x

Ozbudak, E. M., Thattai, M., Lim, H. N., Shraiman, B. I., & van Oudenaarden, A. (2004). Multistability in the lactose utilization network of *Escherichia coli*. *Nature, 427*(6976), 737–740. https://doi.org/10.1038/nature02298

Pardee, A. B., Jacob, F., & Monod, J. (1959). The genetic control and cytoplasmic expression of "inducibility" in the synthesis of β-galactosidase by *E. coli*. *Journal of Molecular Biology, 1*(2), 165–178. https://doi.org/10.1016/S0022-2836(59)80045-0

Roderick, S. L. (2005). The lac operon galactoside acetyltransferase. *Comptes Rendus Biologies, 328*(6), 568–575. https://doi.org/10.1016/j.crvi.2005.03.005

Santillán, M., & Mackey, M. C. (2008). Quantitative approaches to the study of bistability in the lac operon of *Escherichia coli*. *Journal of the Royal Society Interface, 5*(Suppl. 1), S29–S39. https://doi.org/10.1098/rsif.2008.0086.focus

Zubay, G., Schwartz, D., & Beckwith, J. (1970). Mechanism of activation of catabolite-sensitive genes: A positive control system. *Proceedings of the National Academy of Sciences, 66*(1), 104–110. https://doi.org/10.1073/pnas.66.1.104
