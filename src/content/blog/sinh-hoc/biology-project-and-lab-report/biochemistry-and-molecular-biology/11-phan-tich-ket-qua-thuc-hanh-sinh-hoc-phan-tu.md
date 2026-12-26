---
title: 'Đọc đĩa thạch và gel để tìm lỗi biến nạp, tách plasmid và PCR'
type: article
tags:
  - article
  - biology
  - molecular-biology
  - pcr
  - troubleshooting
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 11 - Phân tích kết quả thực
  hành Sinh học phân tử.md
url: /blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 11
translationUrl: /en/blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/
translationTitle: >-
  Reading Agar Plates and Gels to Troubleshoot Transformation, Plasmid Prep, and
  PCR
description: >-
  Đọc đĩa LB và gel agarose để định vị lỗi biến nạp, tách plasmid, PCR: bảng
  chẩn đoán, dạng plasmid, nhiễm đối chứng âm, dữ liệu năm nhóm.
isIndex: false
---
Chuỗi thực hành biến nạp – tách plasmid – cắt enzyme giới hạn – PCR có thể hỏng ở bất kỳ bước nào, và nếu mỗi bước có đối chứng riêng thì kiểu mọc trên đĩa LB cùng kiểu băng trên gel agarose thường đủ để chỉ ra bước hỏng. Đĩa LB không kháng sinh mọc kín trong khi đĩa ampicillin trống nghĩa là tế bào còn sống nhưng không tế bào nào nhận plasmid; plasmid chưa cắt không đo được kích thước bằng thang DNA thẳng; một băng trong đối chứng không khuôn làm mất giá trị cả mẻ PCR. Bài phân tích lại dữ liệu năm nhóm của một ca thực hành: cả năm cắt plasmid ra hai băng ~3 kb và ~1 kb, khớp vector pGEM-T Easy 3015 bp mang đoạn chèn ~1 kb, nhưng ba nhóm có băng trong đối chứng âm PCR. Bài dành cho sinh viên và trợ giảng, kèm bảng chẩn đoán, checklist và code.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- LB− (không kháng sinh) kiểm sự sống, LB+ (ampicillin) chọn lọc. LB− mọc, LB+ trống: khâu nhận plasmid hỏng.
- Hiệu suất biến nạp tính theo số khuẩn lạc trên 1 µg DNA (cfu/µg).
- Plasmid chưa cắt gồm nhiều dạng (siêu xoắn, vòng hở, thẳng) chạy khác nhau; chỉ đọc kích thước sau khi cắt thành dạng thẳng.
- Băng trong đối chứng không khuôn là dấu hiệu nhiễm DNA; băng dương cùng mẻ không còn đáng tin.
- Với năm nhóm, báo tỷ lệ kèm khoảng tin cậy 95% Clopper–Pearson.

</div>

## 1. Mỗi bước một đối chứng

Chuỗi bài tách dòng gồm sáu bước nối nhau: biến nạp plasmid vào *Escherichia coli*, tách plasmid, cắt bằng enzyme giới hạn, PCR, multiplex PCR và điện di. Một kết quả lạ ở cuối chuỗi có thể bắt nguồn từ bất kỳ bước nào trước đó. Vì vậy mỗi bước cần một đối chứng, và mỗi đối chứng chỉ trả lời một câu hỏi.

### 1.1. Biến nạp hoá học và hai đĩa đối chứng

Biến nạp (transformation) là đưa DNA ngoại lai vào tế bào vi khuẩn. Mandel và Higa (1970) cho thấy *E. coli* xử lý bằng CaCl₂ nhận được DNA của phage; hai năm sau, Cohen et al. (1972) dùng cách này để đưa plasmid mang gen kháng kháng sinh vào *E. coli*. Hanahan (1983) mô tả điều kiện mà khoảng một trong 400 phân tử plasmid tạo được một tế bào biến nạp. Inoue et al. (1990) đạt 1–3 × 10⁹ cfu/µg plasmid pBR322. Chung et al. (1989) dùng dung dịch TSS và không cần sốc nhiệt, vẫn đạt 10⁷–10⁸ transformant/µg với tế bào thu ở OD₆₀₀ 0,3–0,4.

Đến nay vẫn chưa ai giải thích trọn vẹn vì sao sốc nhiệt có tác dụng. Panja et al. (2006) thấy chuyển từ 0 lên 42 °C làm giảm điện thế màng trong, và chất làm mất điện thế màng CCCP có thể thay cho sốc nhiệt. Panja et al. (2008) ghi nhận sốc nhiệt làm giảm độ lỏng của màng ngoài do giải phóng lipid. Quy trình thông dụng ủ ngắn hỗn hợp tế bào – DNA trong đá, giữ ở 42 °C trong 45 giây rồi đưa lại vào đá, sau đó thêm SOC và phục hồi ở 37 °C trong 30 phút có lắc (Froger & Hall, 2007). Một giáo trình của Đại học Mở Quốc gia Indira Gandhi ghi 42 °C trong 90 giây (Indira Gandhi National Open University [IGNOU], n.d.).

Hai đĩa thạch trả lời hai câu hỏi khác nhau. LB− hỏi tế bào có sống sót qua CaCl₂, sốc nhiệt và phục hồi không; LB+ hỏi có tế bào nào nhận plasmid kháng ampicillin không. Đĩa LB− chỉ cần mọc; muốn đếm tế bào sống thì phải pha loãng trước khi cấy, như phép đếm khuẩn lạc trong [thực hành vi sinh vật](/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/). Hiệu suất biến nạp được biểu thị bằng số khuẩn lạc trên đĩa chọn lọc chia cho lượng DNA tương ứng với phần đã cấy, đơn vị cfu/µg (Chung et al., 1989; Inoue et al., 1990). Đây là đơn vị chuẩn để đối chiếu với tài liệu; phần trăm tế bào biến nạp là một đại lượng khác.

$$\text{Hiệu suất (cfu/µg)} = \frac{\text{số khuẩn lạc trên LB+}}{\text{µg DNA đưa vào} \times \dfrac{V_\text{cấy}}{V_\text{tổng}} \times \dfrac{1}{\text{hệ số pha loãng}}}$$

Ví dụ: 1 ng plasmid, phục hồi trong 1000 µl, cấy 100 µl không pha loãng, đếm được 150 khuẩn lạc. Phần đã cấy chứa 0,0001 µg DNA, nên hiệu suất là 1,5 × 10⁶ cfu/µg.

### 1.2. Tách plasmid và ba dạng topology

Ly giải kiềm (alkaline lysis) của Birnboim và Doly (1979) dựa trên biến tính chọn lọc: DNA nhiễm sắc thể phân tử lớn bị tách sợi, còn DNA vòng đóng cộng hoá trị của plasmid vẫn giữ sợi đôi; khi trung hoà, DNA nhiễm sắc thể kết lại thành khối không tan và bị loại cùng phần cặn. Sản phẩm thu được không đồng nhất về hình dạng. Trong điều kiện điện di thường gặp, plasmid siêu xoắn (supercoiled) gọn nhất nên chạy nhanh nhất, sau đó là dạng thẳng (linear) cùng kích thước, chậm nhất là dạng vòng hở (open circular, nicked) (Lee et al., 2012). Chỉ cần một chỗ đứt trên một sợi là plasmid siêu xoắn mở thành vòng hở.

Thứ tự này không cố định. Tốc độ di chuyển của DNA phụ thuộc kích thước, nồng độ agarose, cấu hình phân tử, điện thế, ethidium bromide, loại agarose và dung dịch đệm (Lee et al., 2012). Thang DNA (ladder) gồm toàn đoạn thẳng, nên nó chỉ dùng để đọc kích thước đoạn thẳng. So băng siêu xoắn với thang sẽ ra kích thước "biểu kiến" nhỏ hơn thật; so băng vòng hở sẽ ra con số lớn hơn. Điện di DNA nói chung có ở bài [tách chiết DNA thực vật bằng CTAB](/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/).

Cắt bằng enzyme giới hạn biến mọi dạng thành đoạn thẳng. Với vector có vị trí cắt ở hai bên đoạn chèn, một enzyme cho hai băng, vector và đoạn chèn, và tổng hai băng bằng kích thước plasmid tái tổ hợp. Về độ đặc hiệu của enzyme, xem [độ bền và tính đặc hiệu của enzyme](/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/).

### 1.3. PCR, multiplex PCR và nhiễm

PCR nhạy tới mức chỉ một lượng rất nhỏ DNA lạ cũng đủ cho băng. Kwok và Higuchi (1989) cảnh báo nhiễm DNA có thể làm hỏng cả thí nghiệm. Đối chứng không khuôn (no-template control, NTC) đủ thành phần trừ khuôn; nó có băng nghĩa là có DNA lạ. Phản ứng có khuôn của sinh viên là phản ứng thử, còn đối chứng dương là phản ứng với khuôn đã biết chắc cho băng; Elnifro et al. (2000) yêu cầu cả mẫu đối chứng âm và một đối chứng dương cho mỗi đích. Nguyên lý PCR có ở bài [PCR – các vấn đề cơ bản](/blog/cac-van-de-co-ban-polymerase-chain-reaction/).

Multiplex PCR khó hơn, vì nhiều đích được khuếch đại trong cùng một ống. Henegariu et al. (1997) nêu nồng độ tương đối của các cặp mồi, nồng độ dung dịch đệm, nhiệt độ chu kỳ và cân bằng MgCl₂/dNTP là các yếu tố quyết định. Sơ đồ dưới đây gắn mỗi bước với đối chứng của nó.

```mermaid
flowchart TB
    A["1. Biến nạp<br/>LB− (sống sót) · LB+ không DNA · plasmid chuẩn"] --> B["2. Tách plasmid<br/>đo nồng độ · giếng P"]
    B --> C["3. Cắt enzyme giới hạn<br/>P chưa cắt chạy cạnh RE"]
    C --> D["4. PCR<br/>NTC (S−) · khuôn chuẩn"]
    D --> E["5. Multiplex PCR<br/>NTC (M−) · khuôn chuẩn cho mỗi đích"]
    E --> F["6. Điện di<br/>thang DNA · sơ đồ giếng ghi trước"]
```

## 2. Bộ dữ liệu và cách phân tích lại

### 2.1. Năm nhóm, sáu giếng, hai đĩa

Bộ dữ liệu đến từ một ca thực hành sinh học phân tử với năm nhóm sinh viên (nhóm 1–5) làm cùng chuỗi bài. Mỗi nhóm chạy gel agarose 1% gồm sáu giếng mẫu và một giếng thang: P (plasmid chưa cắt), RE (plasmid cắt bằng enzyme giới hạn), S− và S+ (PCR không khuôn và có khuôn), M− và M+ (multiplex PCR không khuôn và có khuôn), L (thang 75 bp – 20 kb). Dữ liệu biến nạp gồm ảnh hai đĩa của nhóm 1; các nhóm khác chỉ có mô tả, không có số khuẩn lạc. Hình 1 là kiểu băng kỳ vọng khi mọi bước đều đạt.

![Kiểu băng kỳ vọng (sơ đồ minh hoạ, không theo tỷ lệ)](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-1-74b8abb4.webp)
*Hình 1. Kiểu băng kỳ vọng (sơ đồ minh hoạ, không theo tỷ lệ). Ở giếng P, vị trí dạng thẳng thay đổi theo điều kiện chạy; S− và M− không được có băng.*

### 2.2. Vector

Vector là pGEM-T Easy, dài 3015 bp, có vị trí EcoRI và NotI ở hai bên vị trí chèn; cắt bằng một trong hai enzyme sẽ giải phóng đoạn chèn (Promega Corporation, n.d.). Vector mang gen kháng ampicillin, nên tế bào nhận plasmid mọc được trên LB+. Kích thước vector là mốc để kiểm tổng kích thước các băng RE.

### 2.3. Mã hoá dữ liệu và thống kê

Bảng đếm băng được mã hoá thành tám biến có/không (Bảng 1).

Với n = 5, khoảng tin cậy Wald có độ rộng bằng 0 khi tỷ lệ là 0/5 hay 5/5. Bài dùng khoảng tin cậy 95% Clopper–Pearson, tính chính xác từ phân phối nhị thức (Clopper & Pearson, 1934); cách hiểu khoảng tin cậy có ở bài [đặc trưng thống kê mẫu và ước lượng tham số](/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/). Bài không kiểm định so sánh giữa các nhóm, vì mỗi nhóm chỉ làm một lần (xem [kiểm định giả thiết thống kê](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

Định chuẩn kích thước băng thẳng: đo khoảng di chuyển của các băng thang, khớp log₁₀(bp) theo khoảng di chuyển, rồi nội suy. Trên số đo mô phỏng ở phụ lục, đường thẳng lệch tới khoảng 13% ở hai đầu thang, đường bậc hai lệch dưới 3%. Cách này chỉ dùng cho băng thẳng (RE, S+, M+). Ảnh gel của bộ dữ liệu chụp bằng điện thoại, độ tương phản thấp, nên kích thước trong bài là ước lượng bằng mắt.

<div class="callout callout-warning">
<p class="callout-title">Thông tin còn thiếu</p>

Chủng *E. coli*, lượng plasmid, thể tích cấy, nồng độ ampicillin, enzyme giới hạn, trình tự mồi, chương trình nhiệt, điện thế và thời gian chạy gel, thứ tự giếng trên một gel. Mọi suy luận về nguồn gốc các băng dưới đây là giả thuyết.

</div>

## 3. Kết quả

Mục này chỉ mô tả những gì thấy trên đĩa và gel; phần giải thích để ở mục 4.

### 3.1. Biến nạp

Ở nhóm 1, đĩa LB− mọc dày đến mức không phân biệt được khuẩn lạc riêng, còn đĩa LB+ không có khuẩn lạc nào. Số transformant bằng 0. Theo mô tả, nhóm 2 và nhóm 4 có khuẩn lạc trên LB+, nhóm 3 có LB− mọc kín, nhóm 5 không có thông tin về đĩa.

### 3.2. Plasmid chưa cắt và plasmid đã cắt

Giếng P có hai băng ở bốn nhóm và một băng ở nhóm 3. Ở nhóm 1, hai băng nằm sát nhau ở vị trí tương ứng khoảng 3,5 kb (đậm) và 6 kb (nhạt) của thang. Đây là kích thước biểu kiến (mục 1.2).

Giếng RE cho hai băng rõ, khoảng 3 kb và 1 kb, ở cả năm nhóm (5/5; KTC 95% 0,48–1,00). Băng ~3 kb trùng với vector 3015 bp, băng ~1 kb là đoạn chèn, và tổng khoảng 4 kb là kích thước plasmid tái tổ hợp. Không thấy băng nào còn ở vị trí của giếng P, nên phản ứng cắt nhiều khả năng đã hoàn toàn.

### 3.3. PCR và multiplex PCR

S+ có băng đậm khoảng 1,25 kb ở bốn nhóm; nhóm 4 có một băng đậm ở khoảng 5 kb. S+ của nhóm 1 và 2 có thêm hai băng rất nhạt lớn hơn 1,25 kb, ở nhóm 1 cong thành hình chữ U. S− có băng ở ba nhóm: nhóm 2 mờ, nhóm 3 và nhóm 5 đậm. M− có băng ở nhóm 3.

M+ có băng 1,25 kb ở cả năm nhóm, băng 500 bp chỉ ở nhóm 1, và cả năm nhóm có một băng nhạt ngoài kích thước kỳ vọng, khoảng 3 kb. DNA sáng ở miệng giếng thấy ở S+ và M+ của nhóm 4, M+ của nhóm 5. Một gel chạy chung nhiều nhóm có vệt sáng khuếch tán ở vùng phân tử nhỏ; gel này không ghi thứ tự giếng nên bài không diễn giải.

**Bảng 1.** Ma trận dấu hiệu của năm nhóm (1 = có, 0 = không)

| Dấu hiệu | N1 | N2 | N3 | N4 | N5 | Tỷ lệ | KTC 95% |
|---|---|---|---|---|---|---|---|
| P có 2 băng | 1 | 1 | 0 | 1 | 1 | 4/5 | 0,28–0,99 |
| RE: ~3 kb + ~1 kb | 1 | 1 | 1 | 1 | 1 | 5/5 | 0,48–1,00 |
| S− có băng | 0 | 1 | 1 | 0 | 1 | 3/5 | 0,15–0,95 |
| S+ có băng 1,25 kb | 1 | 1 | 1 | 0 | 1 | 4/5 | 0,28–0,99 |
| M− có băng | 0 | 0 | 1 | 0 | 0 | 1/5 | 0,005–0,72 |
| M+ đủ 1,25 kb và 500 bp | 1 | 0 | 0 | 0 | 0 | 1/5 | 0,005–0,72 |
| M+ có băng nhạt ~3 kb | 1 | 1 | 1 | 1 | 1 | 5/5 | 0,48–1,00 |
| DNA kẹt ở giếng | 0 | 0 | 0 | 1 | 1 | 2/5 | 0,05–0,85 |

![Ma trận tám dấu hiệu của năm nhóm](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-2-b9eccd0e.webp)
*Hình 2. Ma trận tám dấu hiệu của năm nhóm.*

Hình 2 tách hai kiểu dấu hiệu. Dấu hiệu có ở mọi nhóm (RE đúng, băng ~3 kb ở M+) nhiều khả năng đến từ thứ dùng chung: vector, mồi, chương trình nhiệt. Dấu hiệu lẻ tẻ (băng ở S−, DNA kẹt giếng) nhiều khả năng đến từ thao tác hoặc thuốc thử riêng của nhóm.

![Tỷ lệ nhóm có từng dấu hiệu, kèm khoảng tin cậy 95% Clopper–Pearson](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-3-4a2eb337.webp)
*Hình 3. Tỷ lệ nhóm có từng dấu hiệu, kèm khoảng tin cậy 95% Clopper–Pearson.*

Với năm nhóm, khoảng nào cũng rộng (Hình 3): "cả năm nhóm cắt đúng" vẫn tương thích với tỷ lệ thành công thật chỉ khoảng 48%, và 3/5 nhóm có băng ở S− tương thích với tỷ lệ thật từ 15% đến 95%.

## 4. Thảo luận

### 4.1. Biến nạp: chẩn đoán phân biệt

Hai đĩa cho bốn kiểu kết hợp. Mỗi kiểu thu hẹp nguyên nhân về một nhóm riêng (Bảng 2).

**Bảng 2.** Kiểu mọc trên hai đĩa, cách hiểu và phép thử tiếp theo

| LB− | LB+ | Cách hiểu | Phép thử tiếp theo |
|---|---|---|---|
| mọc | trống | tế bào sống; không tế bào nào nhận và biểu hiện plasmid | biến nạp song song một plasmid chuẩn, lượng biết trước |
| trống | trống | tế bào chết, hoặc cấy sai đĩa, sai môi trường | kiểm nhiệt độ bể, thời gian, môi trường; cấy tế bào chưa xử lý |
| mọc | mọc kín | kháng sinh thiếu, sai nồng độ hoặc mất hoạt tính | cấy tế bào không DNA lên LB+ |
| mọc | có khuẩn lạc rời | bình thường | đếm, tính cfu/µg |

Nhóm 1 thuộc dòng đầu: LB− mọc kín nên giả thuyết "tế bào chết vì nhiệt" bị loại. Các nguyên nhân còn lại đều thuộc khâu nhận plasmid: không có hoặc quá ít DNA trong ống, tế bào khả biến kém, thời gian sốc nhiệt sai, bỏ qua bước phục hồi, hoặc ampicillin quá đặc. Không có đĩa đối chứng dương biến nạp thì không chọn được giữa các khả năng này.

Một giả thuyết hay được nêu trong tình huống này là nhiệt độ bể vọt lên khoảng 44 °C trong vài giây cuối của bước sốc nhiệt. Quy trình chuẩn dùng 42 °C (Froger & Hall, 2007; IGNOU, n.d.), và bước nhiệt tác động qua màng tế bào (Panja et al., 2006, 2008), nên lệch nhiệt độ có thể làm giảm hiệu suất. Nhưng chưa có số liệu đã kiểm về mức giảm khi lên 44 °C trong vài giây, và phương pháp TSS đạt 10⁷–10⁸ transformant/µg không cần sốc nhiệt (Chung et al., 1989), nên không thể kết luận vài giây ở 44 °C đủ đưa hiệu suất về 0. Phép thử: cùng mẻ tế bào, cùng lượng plasmid chuẩn, một ống ở 42 °C và một ống ở 44 °C, đo nhiệt bằng nhiệt kế độc lập trong bể.

Số 0 khuẩn lạc cũng mang thông tin định lượng. Nếu số khuẩn lạc tuân theo phân phối Poisson, quan sát được 0 khuẩn lạc tương thích với giá trị kỳ vọng tối đa khoảng 3 ở mức tin cậy 95% một phía. Giả sử đã cấy phần chứa 0,0001 µg DNA (1 ng, cấy 1/10 thể tích), hiệu suất thật của ống đó nhiều nhất khoảng 3 × 10⁴ cfu/µg. Mức này thấp hơn tế bào TSS (10⁷–10⁸) hơn hai bậc. Đó là thất bại thật, không phải do lấy mẫu kém may. Khi chưa biết lượng DNA thật, đây chỉ là minh hoạ cho lý do cần ghi lượng DNA và thể tích cấy.

Đĩa LB− mọc kín ở nhóm 3 là kết quả bình thường của đối chứng sống sót. Bộ đĩa nên có gồm bốn đĩa: LB− (sống sót), LB+ với tế bào không DNA (kiểm kháng sinh), LB+ với plasmid chuẩn lượng biết trước (kiểm độ khả biến), và LB+ với mẫu thật.

### 4.2. Đọc lại giếng P

Từ giếng RE, plasmid dài khoảng 4 kb. Theo thứ tự di chuyển thường gặp (Lee et al., 2012), dạng siêu xoắn của nó nằm ở vị trí biểu kiến nhỏ hơn 4 kb, dạng vòng hở ở vị trí lớn hơn 4 kb. Băng đậm ~3,5 kb và băng nhạt ~6 kb ở nhóm 1 khớp với mô hình này: băng dưới là dạng siêu xoắn, băng trên là dạng vòng hở của chính plasmid. Băng trên cũng có thể là dimer của plasmid.

Cách hiểu băng trên là DNA nhiễm sắc thể ít phù hợp hơn, vì ba lý do. Thứ nhất, ly giải kiềm loại phần lớn DNA nhiễm sắc thể ở bước trung hoà (Birnboim & Doly, 1979). Thứ hai, phần còn sót gồm những mảnh dài ngắn khác nhau, nên khó tạo một băng gọn ở đúng một vị trí. Thứ ba, ở giếng RE của cả năm nhóm chỉ còn hai băng 3 kb và 1 kb; nếu băng trên là DNA nhiễm sắc thể, enzyme giới hạn sẽ cắt nó thành nhiều mảnh và tạo vệt nền, chứ không làm nó biến mất. Đây vẫn là suy luận từ ảnh chất lượng thấp. Phép thử trực tiếp: cắt mẫu P bằng enzyme chỉ cắt plasmid một lần; nếu hai băng gộp thành một băng thẳng ~4 kb, cả hai đều là plasmid.

Dạng vòng hở sinh ra khi bất kỳ yếu tố nào làm đứt một liên kết phosphodiester trên một sợi; thời gian ly giải kiềm là một yếu tố cần kiểm soát, và QIAGEN (2006) khuyến cáo không để phản ứng ly giải kéo dài quá 5 phút. Với biến nạp, tỷ lệ siêu xoắn không quá quan trọng: Hanahan (1983) thấy plasmid dạng relaxed và siêu xoắn biến nạp với xác suất tương đương.

Một băng duy nhất ở giếng P của nhóm 3 có hai cách hiểu: mẫu gần như toàn dạng siêu xoắn, hoặc lượng DNA thấp đến mức dạng phụ không nhìn thấy. Phải nạp cùng khối lượng DNA rồi so cường độ mới phân biệt được; số băng ở giếng P không phải thước đo chất lượng tách.

### 4.3. Nhiễm trong đối chứng âm

Một băng trong NTC nghĩa là trong phản ứng có DNA lạ, và các băng dương cùng mẻ thuốc thử không còn đáng tin (Kwok & Higuchi, 1989). Kết quả PCR của ba nhóm có băng ở S− vì vậy là chưa xác định, dù S+ có băng đúng kích thước.

Nguồn DNA lạ thường thuộc ba nhóm: thuốc thử dùng chung (master mix, nước, mồi), pipet và đầu tip, và sản phẩm PCR của lần chạy trước bay thành aerosol hoặc dính găng tay (carry-over) (Aslanzadeh, 2004; Kwok & Higuchi, 1989). Băng ở S− nằm đúng 1,25 kb như S+ chỉ ra khuôn hoặc sản phẩm khuếch đại; nằm chỗ khác thì có thể là DNA lạ, hoặc dimer mồi nếu băng rất nhỏ. Bộ dữ liệu không ghi vị trí băng trong S−, nên chưa thể phân loại.

Cách băng phân bố giữa các nhóm cũng là một manh mối. Nhóm 3 có băng ở cả S− và M−, gợi ý một nguồn chung trong nhóm, như ống nước hoặc master mix dùng cho cả hai phản ứng. Nếu nhiễm nằm trong một lọ thuốc thử cả lớp dùng chung, NTC của mọi nhóm dùng lọ đó đều có băng; hai nhóm không có băng ở S−, nên nguồn riêng từng nhóm có khả năng cao hơn.

Biện pháp phòng nhiễm gồm tách khu vực trước PCR khỏi khu vực mở ống sản phẩm, pipet và đầu tip có lọc riêng cho mỗi khu, chia nhỏ thuốc thử, và một NTC cho mỗi ống master mix (Aslanzadeh, 2004). Ở quy mô lớn hơn, có thể thay dTTP bằng dUTP trong mọi phản ứng và xử lý hỗn hợp mới bằng uracil DNA glycosylase (UNG) trước khi chạy: enzyme phá các sản phẩm cũ chứa uracil nhưng không động tới khuôn tự nhiên (Longo et al., 1990).

### 4.4. Multiplex, băng lạ và lỗi điện di

Chỉ một trong năm nhóm thấy băng 500 bp trong M+, trong khi băng 1,25 kb có ở cả năm. Khi các đích trong một ống tranh nhau thuốc thử, một đích có thể được khuếch đại ưu tiên hơn đích kia (Elnifro et al., 2000), và nồng độ tương đối của các cặp mồi là yếu tố quyết định (Henegariu et al., 1997). Mất một băng ở bốn nhóm vì vậy gợi ý mất cân bằng mồi, khuôn hoặc chu kỳ nhiệt dùng chung, hơn là sai sót từng nhóm. Phép thử: chạy riêng từng cặp mồi (singleplex) trên cùng khuôn.

Băng nhạt ~3 kb trong M+ của cả năm nhóm cũng có tính hệ thống. Elnifro et al. (2000) lưu ý sản phẩm không đặc hiệu trong multiplex có thể được khuếch đại hiệu quả hơn cả đích. Băng này nằm gần vị trí băng vector 3 kb của giếng RE, nên hai giả thuyết đáng kiểm là khuôn plasmid còn sót và sản phẩm từ vị trí bắt cặp phụ của mồi trên vector. Không có trình tự mồi thì chưa thể chọn; cách kiểm là chạy thêm một phản ứng dùng vector rỗng làm khuôn.

Băng đậm duy nhất ở khoảng 5 kb trong S+ của nhóm 4 giống nạp nhầm mẫu hơn là sản phẩm phụ, vốn thường nhạt và đi kèm băng đúng; chỉ sơ đồ giếng ghi trước khi nạp mới kiểm được.

**Bảng 3.** Dấu hiệu trên gel, nguyên nhân khả dĩ và phép thử

| Dấu hiệu | Nguyên nhân khả dĩ | Phép thử |
|---|---|---|
| Băng trong S− hoặc M− | nhiễm khuôn, sản phẩm cũ, thuốc thử | so vị trí với S+; NTC cho từng ống thuốc thử |
| Mất một băng trong multiplex | mất cân bằng mồi, khuôn, chu kỳ | singleplex từng cặp mồi |
| Băng sai kích thước xuất hiện ở mọi nhóm | thiết kế mồi, khuôn còn sót | so với giếng P, RE; khuôn là vector rỗng |
| Một băng đậm sai kích thước | nạp nhầm mẫu | đối chiếu sơ đồ giếng |
| DNA sáng ở miệng giếng | nạp quá nhiều, mẫu lẫn protein hoặc mảnh tế bào | giảm lượng nạp, tinh sạch lại |
| Băng cong chữ U | nhiệt và điện trường không đều trên bề rộng gel | giảm điện thế, đủ đệm, gel phẳng |

Với DNA sáng ở miệng giếng, Thermo Fisher Scientific (n.d.) liệt kê bốn nguyên nhân: nạp quá nhiều, mẫu chứa protein và mảnh tế bào, không có dòng điện, dung dịch đệm sai. Các giếng khác cùng gel chạy bình thường, nên còn lại lượng nạp và độ sạch mẫu. Nạp quá nhiều DNA còn làm băng nhoè thành vệt, và điện thế quá cao gây kéo đuôi (QIAGEN, n.d.).

Băng cong chữ U (smiling) được Thermo Fisher Scientific (n.d.) quy cho nhiệt và điện trường phân bố không đều trên bề rộng gel; điện thế rất cao và sinh nhiệt quá mức cũng gây di chuyển bất thường. Riêng việc chạy quá lâu (over-run) là một nguyên nhân làm băng mờ (Thermo Fisher Scientific, n.d.). Khuyến nghị điện thế là 1–5 V/cm theo Lee et al. (2012), 1–10 V/cm theo QIAGEN (n.d.), và giảm điện thế nếu dung dịch đệm nóng lên.

### 4.5. Giới hạn

Bộ dữ liệu chỉ có năm nhóm, mỗi nhóm làm một lần. Số băng được đếm bằng mắt, không phải cường độ đo được. Thiếu gần hết thông số quy trình, nên mọi diễn giải về nguồn gốc băng là giả thuyết. Ảnh gel có độ tương phản thấp, một gel không có sơ đồ giếng, và chỉ một nhóm có ảnh đĩa biến nạp.

## 5. Danh sách kiểm tra cho lần làm sau

**Bảng 4.** Checklist theo bước

| Bước | Việc cần làm |
|---|---|
| Biến nạp | nhiệt kế độc lập trong bể; đồng hồ bấm giây; bốn đĩa (LB−, LB+ không DNA, LB+ plasmid chuẩn, LB+ mẫu); ghi lượng DNA và thể tích cấy; tính cfu/µg |
| Tách plasmid | bấm giờ bước ly giải kiềm (≤ 5 phút); đo nồng độ DNA trước khi nạp |
| Cắt enzyme giới hạn | chạy P chưa cắt ngay cạnh RE; kiểm tổng kích thước các băng với bản đồ vector |
| PCR | khu vực trước và sau PCR riêng; đầu tip có lọc; chia nhỏ thuốc thử; một NTC cho mỗi ống master mix; một đối chứng dương với khuôn đã biết |
| Multiplex PCR | chạy singleplex song song khi một băng mất; ghi trình tự và nồng độ từng cặp mồi |
| Điện di | ghi sơ đồ giếng trước khi nạp; nạp cùng khối lượng DNA; điện thế trong khoảng khuyến nghị; không chạy quá lâu; chụp ảnh có thang và nhãn giếng |

Trước buổi thực hành sau, in bảng này và đánh dấu từng ô khi làm xong. Một kết quả hỏng có đối chứng đi kèm vẫn là dữ liệu, vì nó cho biết bước nào cần sửa; một kết quả đẹp thiếu đối chứng thì không cho kết luận chắc chắn nào.

## 6. Câu hỏi thường gặp

**Đĩa LB không kháng sinh mọc kín có phải lỗi không?** Không. LB− là đối chứng sống sót, chỉ cần có mọc. Muốn đếm tế bào sống thì pha loãng loạt rồi cấy riêng.

**Vì sao plasmid chưa cắt cho hai, ba băng?** Một plasmid tồn tại ở nhiều dạng topology: siêu xoắn, vòng hở, thẳng, đôi khi cả dimer. Các dạng chạy khác nhau dù cùng trình tự.

**Có thể đọc kích thước plasmid từ giếng chưa cắt không?** Không. Thang DNA gồm các đoạn thẳng; chỉ đọc kích thước sau khi cắt plasmid thành dạng thẳng, rồi cộng các đoạn.

**Đối chứng âm PCR có băng mờ thì có dùng được kết quả không?** Không nên. Băng mờ vẫn là DNA lạ; lặp lại với thuốc thử mới đã chia nhỏ.

## Phụ lục: code tính tỷ lệ, khoảng tin cậy, kích thước băng và hiệu suất

Code chạy với Python 3, pandas, numpy và scipy. Phần 2 dùng số đo mô phỏng để minh hoạ cách định chuẩn; phần 3 dùng số giả định.

```python
import numpy as np
import pandas as pd
from scipy.stats import beta, chi2

# 1) Ma trận dấu hiệu của 5 nhóm (1 = có, 0 = không)
cols = ["P_2bang", "RE_dung", "Sneg_bang", "Spos_dung",
        "Mneg_bang", "Mpos_du2", "Mpos_3kb", "ket_gieng"]
M = pd.DataFrame([[1, 1, 0, 1, 0, 1, 1, 0],
                  [1, 1, 1, 1, 0, 0, 1, 0],
                  [0, 1, 1, 1, 1, 0, 1, 0],
                  [1, 1, 0, 0, 0, 0, 1, 1],
                  [1, 1, 1, 1, 0, 0, 1, 1]],
                 index=[f"Nhom{i}" for i in range(1, 6)], columns=cols)

def clopper_pearson(k, n, alpha=0.05):
    """KTC chính xác cho tỷ lệ nhị thức k/n."""
    lo = 0.0 if k == 0 else beta.ppf(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - alpha / 2, k + 1, n - k)
    return lo, hi

n = len(M)
for c in cols:
    k = int(M[c].sum())
    lo, hi = clopper_pearson(k, n)
    print(f"{c:10s} {k}/{n}  KTC95% {lo:.3f}-{hi:.3f}")

# 2) Ước lượng kích thước băng thẳng từ đường chuẩn của thang
#    Số đo dưới đây là SỐ MÔ PHỎNG để minh hoạ cách làm, không phải số đo thật.
ladder_bp = np.array([10000, 7000, 5000, 4000, 3000, 2000, 1500, 1000, 700, 500])
dist_mm = np.array([9.8, 12.6, 15.1, 17.0, 19.6, 23.7, 26.8, 31.2, 35.4, 39.3])
b1, b0 = np.polyfit(dist_mm, np.log10(ladder_bp), 1)   # log10(bp) = b0 + b1*d
pred = 10 ** (b0 + b1 * dist_mm)
print("sai số tương đối, đường thẳng (%):", np.round(100 * (pred / ladder_bp - 1), 1))

q = np.polyfit(dist_mm, np.log10(ladder_bp), 2)           # thử bậc hai
pred2 = 10 ** np.polyval(q, dist_mm)
print("sai số tương đối, bậc hai (%):", np.round(100 * (pred2 / ladder_bp - 1), 1))

def size_from_distance(d, coef=q):
    return 10 ** np.polyval(coef, d)

for d in (19.9, 31.0, 28.4):   # ba băng thẳng giả định: vector, đoạn chèn, sản phẩm PCR
    print(f"băng ở {d} mm ≈ {size_from_distance(d):,.0f} bp")

# 3) Hiệu suất biến nạp (cfu/µg) với số giả định
colonies = 150        # khuẩn lạc trên LB+amp
dna_ng = 1.0          # plasmid đưa vào ống (ng)
plated_ul, total_ul = 100, 1000
dilution = 1          # 1 = không pha loãng
dna_plated_ug = dna_ng / 1000 * (plated_ul / total_ul) / dilution
print(f"hiệu suất = {colonies / dna_plated_ug:.2e} cfu/µg")

# Khi đếm được 0 khuẩn lạc: cận trên 95% (một phía) của kỳ vọng Poisson
upper = chi2.ppf(0.95, 2) / 2          # ≈ 3,0 khuẩn lạc
print(f"0 khuẩn lạc → hiệu suất ≤ {upper / dna_plated_ug:.1e} cfu/µg")
```

Kết quả: KTC như Bảng 1; sai số của đường thẳng từ −12,8% đến +9,0%, của đường bậc hai trong ±2,6%; ba băng giả định khoảng 2971, 998 và 1262 bp; hiệu suất ví dụ 1,5 × 10⁶ cfu/µg; với 0 khuẩn lạc, cận trên 3,0 × 10⁴ cfu/µg.

## Tài liệu tham khảo

Aslanzadeh, J. (2004). Preventing PCR amplification carryover contamination in a clinical laboratory. *Annals of Clinical and Laboratory Science, 34*(4), 389–396. https://pubmed.ncbi.nlm.nih.gov/15648778/

Birnboim, H. C., & Doly, J. (1979). A rapid alkaline extraction procedure for screening recombinant plasmid DNA. *Nucleic Acids Research, 7*(6), 1513–1523. https://doi.org/10.1093/nar/7.6.1513

Chung, C. T., Niemela, S. L., & Miller, R. H. (1989). One-step preparation of competent *Escherichia coli*: Transformation and storage of bacterial cells in the same solution. *Proceedings of the National Academy of Sciences, 86*(7), 2172–2175. https://doi.org/10.1073/pnas.86.7.2172

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

Cohen, S. N., Chang, A. C. Y., & Hsu, L. (1972). Nonchromosomal antibiotic resistance in bacteria: Genetic transformation of *Escherichia coli* by R-factor DNA. *Proceedings of the National Academy of Sciences, 69*(8), 2110–2114. https://doi.org/10.1073/pnas.69.8.2110

Elnifro, E. M., Ashshi, A. M., Cooper, R. J., & Klapper, P. E. (2000). Multiplex PCR: Optimization and application in diagnostic virology. *Clinical Microbiology Reviews, 13*(4), 559–570. https://doi.org/10.1128/CMR.13.4.559

Froger, A., & Hall, J. E. (2007). Transformation of plasmid DNA into *E. coli* using the heat shock method. *Journal of Visualized Experiments, (6)*, e253. https://doi.org/10.3791/253

Hanahan, D. (1983). Studies on transformation of *Escherichia coli* with plasmids. *Journal of Molecular Biology, 166*(4), 557–580. https://doi.org/10.1016/S0022-2836(83)80284-8

Henegariu, O., Heerema, N. A., Dlouhy, S. R., Vance, G. H., & Vogt, P. H. (1997). Multiplex PCR: Critical parameters and step-by-step protocol. *BioTechniques, 23*(3), 504–511. https://doi.org/10.2144/97233rr01

Indira Gandhi National Open University. (n.d.). *MBC-006 Recombinant DNA technology, Block II: Formation of recombinants* (Unit 5: Introduction of foreign DNA into host cells). eGyanKosh. https://egyankosh.ac.in/bitstream/123456789/107182/1/Block-2.pdf

Inoue, H., Nojima, H., & Okayama, H. (1990). High efficiency transformation of *Escherichia coli* with plasmids. *Gene, 96*(1), 23–28. https://doi.org/10.1016/0378-1119(90)90336-P

Kwok, S., & Higuchi, R. (1989). Avoiding false positives with PCR. *Nature, 339*(6221), 237–238. https://doi.org/10.1038/339237a0

Lee, P. Y., Costumbrado, J., Hsu, C.-Y., & Kim, Y. H. (2012). Agarose gel electrophoresis for the separation of DNA fragments. *Journal of Visualized Experiments, (62)*, e3923. https://doi.org/10.3791/3923

Longo, M. C., Berninger, M. S., & Hartley, J. L. (1990). Use of uracil DNA glycosylase to control carry-over contamination in polymerase chain reactions. *Gene, 93*(1), 125–128. https://doi.org/10.1016/0378-1119(90)90145-H

Mandel, M., & Higa, A. (1970). Calcium-dependent bacteriophage DNA infection. *Journal of Molecular Biology, 53*(1), 159–162. https://doi.org/10.1016/0022-2836(70)90051-3

Panja, S., Aich, P., Jana, B., & Basu, T. (2008). How does plasmid DNA penetrate cell membranes in artificial transformation process of *Escherichia coli*? *Molecular Membrane Biology, 25*(5), 411–422. https://doi.org/10.1080/09687680802187765

Panja, S., Saha, S., Jana, B., & Basu, T. (2006). Role of membrane potential on artificial transformation of *E. coli* with plasmid DNA. *Journal of Biotechnology, 127*(1), 14–20. https://doi.org/10.1016/j.jbiotec.2006.06.008

Promega Corporation. (n.d.). *pGEM®-T and pGEM®-T Easy Vector Systems* (Technical Manual TM042). https://promega.com/resources/protocols/technical-manuals/0/pgem-t-and-pgem-t-easy-vector-systems-protocol

QIAGEN. (n.d.). *DNA analysis using analytical gels*. https://www.qiagen.com/us/knowledge-and-support/knowledge-hub/bench-guide/dna/analysing-dna/dna-analysis-using-analytical-gels

QIAGEN. (2006). *QIAprep Miniprep handbook* (2nd ed.). https://kirschner.med.harvard.edu/files/protocols/QIAGEN_QIAprepMiniprepKit_EN.pdf

Thermo Fisher Scientific. (n.d.). *Nucleic acid gel electrophoresis troubleshooting*. https://www.thermofisher.com/us/en/home/life-science/cloning/cloning-learning-center/invitrogen-school-of-molecular-biology/na-electrophoresis-education/na-electrophoresis-troubleshooting.html
