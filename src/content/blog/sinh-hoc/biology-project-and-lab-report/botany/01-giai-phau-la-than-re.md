---
title: >-
  Giải phẫu lá, thân, rễ: phân biệt cây Một lá mầm và Hai lá mầm trên lát cắt
  ngang
type: article
tags:
  - article
  - biology
  - botany
  - plant-anatomy
  - microscopy
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Botany
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Giải phẫu lá, thân,
  rễ.md
url: /blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
translationUrl: /en/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/
translationTitle: 'Leaf, stem and root anatomy: telling monocots from eudicots in cross section'
description: >-
  Phân biệt lá, thân, rễ cây Một lá mầm và Hai lá mầm trên lát cắt ngang: kiểu
  bó mạch, cực xylem, Kranz, sinh trưởng thứ cấp và cách đọc màu nhuộm kép.
isIndex: false
---
Trên lát cắt ngang, cách chắc nhất để phân biệt cây Một lá mầm với cây Hai lá mầm là nhìn cách sắp xếp mô dẫn. Thân Một lá mầm có bó mạch rải rác trong mô cơ bản, thân Hai lá mầm có bó mạch xếp thành một vòng; rễ Một lá mầm có mô dẫn xếp vòng quanh tuỷ, rễ Hai lá mầm có lõi xylem hình chữ X (Clark et al., 2018). Thân rỗng hay đặc, lá có cuống hay không thì không đủ để kết luận, vì nhóm nào cũng có cả thân rỗng lẫn thân đặc. Bài đi qua lá, thân, rễ của các mẫu quen thuộc (Ngô, Lúa, Trúc Đào, Bí Ngô, Hướng Dương), cách làm tiêu bản cắt tay nhuộm kép, bằng chứng nào mới đủ để nói "sinh trưởng thứ cấp", và một khoá kiểm tra nhãn mẫu viết bằng Python, dành cho sinh viên sắp vào buổi thực tập giải phẫu thực vật và giáo viên dạy phần cấu tạo thực vật.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Thân: bó mạch rải rác là Một lá mầm, bó mạch xếp một vòng là Hai lá mầm.
- Rễ: mô dẫn xếp vòng quanh tuỷ là Một lá mầm; lõi xylem hình chữ X, không có tuỷ là Hai lá mầm.
- Lá: lá Hai lá mầm thường có mô giậu và mô xốp; lá Ngô có giải phẫu Kranz.
- Chỉ ghi "sinh trưởng thứ cấp" khi thấy cambium, xylem thứ cấp xếp dãy có tia và chu bì.
- Màu nhuộm chỉ có nghĩa khi biết cặp thuốc nhuộm đã dùng.

</div>

## 1. Đọc một lát cắt ngang: ba hệ mô và hai câu hỏi

Lát cắt ngang của lá, thân hay rễ đều gồm ba hệ mô. **Mô bì** (dermal tissue) bọc bên ngoài: biểu bì ở cơ quan còn non, **chu bì** (periderm) ở thân và rễ đã sinh trưởng thứ cấp. **Mô cơ bản** (ground tissue) chiếm phần lớn thể tích, gồm mô mềm (parenchyma), mô dày (collenchyma) và mô cứng (sclerenchyma). **Mô dẫn** (vascular tissue) gồm xylem dẫn nước và ion khoáng, phloem dẫn sản phẩm quang hợp; xylem và phloem đi cùng nhau thành từng cụm gọi là bó mạch (Evert, 2006; Clark et al., 2018).

Hai nhóm cây khác nhau ở cách sắp xếp ba hệ mô này. Trước khi chú thích, nên tách riêng hai câu hỏi. Câu thứ nhất: mẫu thuộc nhóm nào? Câu này trả lời bằng cách sắp xếp mô dẫn ở thân và rễ, bằng thịt lá và gân lá ở lá. Câu thứ hai: mẫu đang ở sinh trưởng sơ cấp hay thứ cấp? Câu này trả lời bằng việc có hay không mô phân sinh bên và các mô nó tạo ra. Hai câu độc lập với nhau. Thân Hai lá mầm còn non chỉ có cấu tạo sơ cấp, còn Bí Ngô hay Hướng Dương là Hai lá mầm thân thảo, nên câu "Hai lá mầm là cây thân gỗ" không đúng.

**Bảng 1.** Tiêu chí phân biệt Một lá mầm và Hai lá mầm nhìn được trên lát cắt ngang

| Cơ quan | Một lá mầm | Hai lá mầm | Nguồn |
| --- | --- | --- | --- |
| Thân | bó mạch rải rác trong mô cơ bản | bó mạch xếp một vòng, bên trong là tuỷ | Clark et al. (2018) |
| Rễ | mô dẫn xếp vòng quanh tuỷ | xylem và phloem xen kẽ, xylem tạo lõi chữ X | Clark et al. (2018) |
| Lá | gân song song; Ngô có Kranz | gân mạng; thịt lá phân hoá mô giậu và mô xốp | Clark et al. (2018); Slewinski et al. (2012) |

![Bốn kiểu sắp xếp mô dẫn](/vault-assets/bv-01-giai-phau-la-than-re-1-dc69fac5.webp)

**Hình 1.** Bốn kiểu sắp xếp mô dẫn. (a) Thân Một lá mầm: bó mạch rải rác. (b) Thân Hai lá mầm: một vòng bó mạch quanh tuỷ; đường đứt là vị trí cambium nếu có. (c) Rễ Hai lá mầm: lõi xylem chữ X, phloem giữa các cánh. (d) Rễ Một lá mầm: nhiều cực xylem quanh tuỷ. Sơ đồ tự vẽ, không theo tỉ lệ, theo Clark et al. (2018) và Kimball (n.d.).

## 2. Làm tiêu bản cắt tay và đọc màu nhuộm kép

### 2.1. Các bước làm tiêu bản tạm

Buổi thực tập giải phẫu thực vật thường dùng lát cắt tay, nhuộm kép và tiêu bản tạm (Ruzin, 1999). Kỹ thuật không khó, nhưng có vài chỗ dễ hỏng:

1. **Chọn đoạn mẫu.** Thân lấy ở lóng. Với rễ, ghi khoảng cách tới chóp, vì đoạn non và đoạn già của cùng một rễ có cấu tạo khác nhau.
2. **Cắt.** Kẹp mẫu (lá mỏng thì kẹp giữa hai lát cà rốt hoặc hai miếng xốp), cắt vuông góc với trục cơ quan bằng dao lam sắc, cắt nhiều lát và thả ngay vào nước.
3. **Chọn lát** mỏng, trong, trọn tiết diện. Lát cắt xiên kéo bó mạch thành hình bầu dục và dễ đọc sai.
4. **Nhuộm** theo đúng quy trình của phòng thí nghiệm: làm trong mô, rửa, nhuộm thuốc thứ nhất, rửa, nhuộm thuốc thứ hai.
5. **Lên tiêu bản** trong giọt nước hoặc glycerin. Xem toàn lát cắt ở vật kính nhỏ trước, rồi mới chuyển sang vật kính lớn.

### 2.2. Nhuộm kép nhuộm cái gì

Nhuộm kép (double staining) dùng hai thuốc nhuộm có ái lực khác nhau với vách tế bào: một thuốc bắt vào vách cellulose chưa hoá gỗ, thuốc kia bắt vào vách đã hoá lignin (Ruzin, 1999). Trên cùng một lát cắt, mô mềm và mô dày hiện một màu, xylem và sợi mô cứng hiện màu khác.

Màu cụ thể thì **phụ thuộc vào cặp thuốc nhuộm**, và chỗ này hay bị bỏ qua. Nhiều phòng thực tập dùng cặp thuốc cho vách cellulose màu hồng và vách hoá lignin màu xanh. Hỗn hợp alcian blue, Bismarck brown và safranin O mà Graham và Trentham (1998) mô tả lại cho kết quả ngược lại: vách không hoá gỗ màu xanh, vách hoá gỗ màu đỏ. Vì vậy câu "xylem bắt màu xanh nên vách đã hoá lignin" phải đi kèm tên thuốc nhuộm. Thiếu tên thuốc, đó chỉ là mô tả màu.

Khi cần phân biệt chắc chắn, Kitin et al. (2020) kết hợp tự phát huỳnh quang của lignin với thuốc nhuộm huỳnh quang Congo red và fluorol yellow để tách vách lignin, vách suberin và vách không hoá gỗ trên lát cắt rễ và thân, rõ hơn hẳn nhuộm màu.

### 2.3. Ghi chép để ảnh còn dùng được

Mỗi ảnh nên kèm tên mẫu và đoạn lấy mẫu, tên thuốc nhuộm, vật kính đã dùng, cùng một ảnh trắc vi vật kính chụp ở cùng độ phóng đại để dựng thước tỉ lệ. Mỗi mẫu nên xem ít nhất ba lát: chỉ một lát thì không biết đặc điểm thấy được là điển hình hay do lát cắt xấu. Không có thước tỉ lệ thì chỉ mô tả và đếm, không ghi kích thước tuyệt đối.

## 3. Lá: thịt lá, Kranz và cấu tạo chịu hạn

### 3.1. Mô giậu, mô xốp và gân lá

Ở lá Hai lá mầm, ngay dưới biểu bì trên là **mô giậu** (palisade mesophyll) gồm tế bào hình cột xếp sít. Bên dưới là **mô xốp** (spongy mesophyll), tế bào hình dạng không đều, xếp lỏng, chừa khoảng gian bào để trao đổi khí (Clark et al., 2018). Lát cắt lá Trúc Đào (*Nerium oleander*) cho thấy rõ hai lớp này. Trong bó mạch ở gân lá Hai lá mầm, xylem thường nằm về phía mặt trên lá, phloem về phía mặt dưới (Evert, 2006).

Lá Một lá mầm có gân song song, lá Hai lá mầm có gân mạng (Clark et al., 2018). Trên lát cắt ngang, gân song song hiện thành một hàng bó mạch gần cùng cỡ chạy dọc phiến lá. Tiêu chí hình thái như "lá có cuống hay không" có thể dùng được ngoài vườn, nhưng không thấy được trên lát cắt phiến lá, nên không dùng để chú thích tiêu bản.

### 3.2. Lá Ngô và giải phẫu Kranz

Ngô (*Zea mays*) là cây C4 (Häusler et al., 2002). Lá Ngô có **giải phẫu Kranz** (tiếng Đức *Kranz* là vòng hoa): quanh mỗi bó mạch là một vòng tế bào **bao bó mạch** (bundle sheath) lớn, ngoài cùng là một vòng tế bào thịt lá, hai vòng xếp đồng tâm (Slewinski et al., 2012). Tế bào thịt lá cố định CO₂ trước, tế bào bao bó mạch giải phóng lại CO₂ cho chu trình Calvin (Häusler et al., 2002). Vì thịt lá xếp vòng quanh bó mạch, lá Ngô không có một lớp mô giậu và một lớp mô xốp như Trúc Đào. Ý nghĩa sinh lý của con đường này nằm trong bài [quang hợp C3, C4 và CAM](/blog/quang-hop-va-ho-hap-o-thuc-vat/).

Có bao bó mạch chưa chắc đã là cây C4. Häusler et al. (2002) nêu những trường hợp cơ chế cô đặc CO₂ kiểu C4 vận hành chỉ trong một loại tế bào, và theo Sage et al. (2014), các dòng tiến hoá lên C4 có những dạng trung gian gọi là proto-Kranz.

### 3.3. Lá Lúa và tế bào bọt

Lúa (*Oryza sativa*) là cây C3 (Häusler et al., 2002), nên lá không có cấu tạo Kranz như Ngô. Biểu bì mặt trên lá Lúa có những nhóm **tế bào bọt** (bulliform cells) lớn, nhiều nước, nằm gần gân giữa. Khi tế bào bọt mất sức trương, phiến lá cuộn lại; nhiều gene điều khiển cuộn lá ở Lúa tác động lên chính các tế bào này (Xu et al., 2018). Trên lát cắt, chúng to hơn hẳn các tế bào biểu bì bên cạnh.

### 3.4. Lá Trúc Đào: hốc lỗ khí và câu hỏi "chịu hạn"

Khí khổng của Trúc Đào không nằm trên mặt lá mà nằm trong **hốc lỗ khí** (stomatal crypt) ở mặt dưới, xung quanh có nhiều lông (Bashir et al., 2020). Trên lát cắt, hốc hiện thành những chỗ lõm sâu vào thịt lá, miệng hốc có lông.

Ở mức chung, cây sống nơi khô có thể có biểu bì nhiều lớp, khí khổng chìm và lông chắn dòng không khí để giảm thoát hơi nước (Clark et al., 2018). Riêng với khí khổng chìm, tổng quan của Šantrůček (2022), có cả thí nghiệm trên *N. oleander*, cho thấy ý nghĩa sinh lý của nó vẫn còn tranh luận, không đơn giản là "giảm thoát hơi nước".

Cũng nên tách quan sát khỏi suy luận. "Lá có hốc lỗ khí có lông" là quan sát. "Cấu tạo này thường gặp ở cây chịu hạn" là diễn giải, cần nguồn. Còn nơi sống của cây là dữ liệu thu mẫu, không đọc được từ lát cắt: một cây Trúc Đào trồng trong sân trường vẫn có hốc lỗ khí.

## 4. Thân: kiểu sắp xếp bó mạch quyết định, rỗng hay đặc thì không

### 4.1. Bó mạch rải rác và bó mạch xếp vòng

Cắt ngang thân Hai lá mầm, các bó mạch xếp thành một vòng; ở thân Một lá mầm, bó mạch nằm rải rác khắp mô cơ bản (Clark et al., 2018). Thân Ngô là ví dụ điển hình: ngoài là lớp vỏ cứng (rind), trong đầy mô mềm tuỷ, bó mạch rải rác trong đó (Kimball, n.d.).

Thân Hướng Dương (*Helianthus annuus*) là ví dụ thường dùng cho thân Hai lá mầm sơ cấp. Theo mô tả chung cho kiểu thân này, lát cắt có biểu bì, vỏ mô mềm, một vòng bó mạch rời nhau và tuỷ lớn ở giữa; mỗi bó có phloem phía ngoài, xylem phía trong (Evert, 2006; Clark et al., 2018). Số bó mạch thay đổi theo loài, đường kính thân và vị trí lát cắt, nên chỉ mô tả cho mẫu đó. Nếu ảnh không chụp trọn tiết diện, ghi "≥ n bó" thay vì "n bó".

### 4.2. Rỗng ruột không phải dấu hiệu của nhóm cây

Câu "thân Một lá mầm thường rỗng" không đúng như một quy tắc. Thân Ngô đặc (Kimball, n.d.). Thân tre rỗng ở lóng, trong khi phần cổ thân lại đặc (Guo et al., 2023). Ngược lại, thân Bí Ngô và dưa lưới, đều là Hai lá mầm, có một khoang rỗng thay cho vùng tuỷ (Camalle et al., 2021). Tuỷ rỗng nói lên đặc điểm của loài hay của đoạn thân, không nói lên nhóm cây.

### 4.3. Thân Bí Ngô: bó mạch chồng kép và hai hệ phloem

Thân Bí Ngô (*Cucurbita*) có bó mạch **chồng kép** (bicollateral): phloem nằm ở cả hai phía của xylem (Dannenhoffer et al., 2001; Evert, 2006). Trên lát cắt nhuộm kép, mỗi bó trông như một chiếc bánh kẹp: khối xylem có mạch rất to ở giữa, hai cụm phloem ở hai đầu. Họ Bầu bí (Cucurbitaceae) còn có **phloem ngoài bó** (extrafascicular phloem) nằm ngoài các bó mạch chính; ở dưa chuột, phloem trong bó và phloem ngoài bó đóng góp khác nhau vào vận chuyển và tiết dịch (Schnieder et al., 2022). Bài về [*Bidens pilosa*](/blog/morphological-and-anatomical-study-of-bidens-pilosa-var-minor-blume-sher-from-tr/) dùng lại khung "bó mạch chồng / chồng kép" này.

### 4.4. Hai mẫu dễ lẫn: thân Ngô và thân Bí Ngô

Lát cắt thân Ngô và thân Bí Ngô đều có mạch xylem to, bắt màu rõ, nên dễ lẫn khi nhãn bị chép nhầm. Bảng 2 giúp tách chúng.

**Bảng 2.** Phân biệt lát cắt ngang thân Ngô và thân Bí Ngô

| Đặc điểm | Thân Ngô (Một lá mầm) | Thân Bí Ngô (Hai lá mầm) | Nguồn |
| --- | --- | --- | --- |
| Vùng giữa thân | đầy mô mềm tuỷ | khoang rỗng thay vùng tuỷ | Kimball (n.d.); Camalle et al. (2021) |
| Sắp xếp bó mạch | rải rác khắp tiết diện | xếp vòng | Clark et al. (2018) |
| Phloem trong một bó | một cụm, phía ngoài xylem | hai cụm, hai phía xylem | Dannenhoffer et al. (2001) |
| Phloem ngoài bó | nguồn không mô tả | có (đặc điểm của họ Bầu bí) | Schnieder et al. (2022), chỉ cho họ Bầu bí |
| Cambium trong bó | không có | có thể có | Evert (2006) |

Một tiêu chí đơn lẻ chưa đủ chắc. Nhưng khi thân rỗng, bó mạch xếp vòng và phloem nằm ở hai phía xylem cùng xuất hiện, cả ba đều chỉ về Bí Ngô; lúc đó nhãn "thân Ngô" cần xem lại.

## 5. Sinh trưởng thứ cấp: bằng chứng nào mới đủ

### 5.1. Cambium là mô, không phải chất

Sinh trưởng thứ cấp làm thân và rễ to ra theo chiều ngang, do hai **mô phân sinh bên** (lateral meristems) đảm nhận (Clark et al., 2018). **Tầng phát sinh mạch** (vascular cambium), thường gọi tắt là cambium, nằm ngay ngoài xylem sơ cấp và ngay trong phloem sơ cấp; tế bào gốc cambium phân chia tạo **xylem thứ cấp** vào trong và **phloem thứ cấp** ra ngoài (Fischer et al., 2019). **Tầng phát sinh bần** (cork cambium, phellogen) ở cây thân gỗ, cùng lớp bần nó tạo ra phía ngoài và lớp lục bì (phelloderm) phía trong, gọi chung là **chu bì**; chu bì thay thế biểu bì ở cây trưởng thành (Clark et al., 2018).

Cambium là một lớp tế bào sống đang phân chia, không phải một "chất" làm cây cứng. Thân gỗ cứng là nhờ xylem thứ cấp, vì vách tế bào xylem thứ cấp chứa lignin (Clark et al., 2018).

```mermaid
flowchart TB
    PC["Mô phân sinh bên"] --> VC["Tầng phát sinh mạch<br/>(vascular cambium)"]
    PC --> CC["Tầng phát sinh bần<br/>(phellogen)"]
    VC --> X2["Xylem thứ cấp<br/>vào trong, vách hoá lignin"]
    VC --> P2["Phloem thứ cấp<br/>ra ngoài"]
    CC --> CK["Bần (cork)<br/>ra ngoài"]
    CC --> PD["Lục bì (phelloderm)<br/>vào trong"]
    CK --> PE["Chu bì thay biểu bì"]
    PD --> PE
```

**Hình 2.** Hai mô phân sinh bên và các mô thứ cấp chúng tạo ra. Vẽ theo Clark et al. (2018) và Fischer et al. (2019).

### 5.2. Ba bằng chứng cần thấy trên ảnh

Tên cây không phải bằng chứng. Câu "đây là cây bụi nên thân có sinh trưởng thứ cấp" chỉ đúng với đoạn thân đủ già; cành non của cùng cây vẫn có cấu tạo sơ cấp. Muốn ghi "sinh trưởng thứ cấp", bạn cần thấy các bằng chứng trong Bảng 3.

**Bảng 3.** Bằng chứng sinh trưởng thứ cấp trên lát cắt ngang

| Bằng chứng | Nhìn thấy gì | Dễ nhầm với |
| --- | --- | --- |
| Cambium | dải vài lớp tế bào dẹt, vách mỏng, xếp dãy xuyên tâm giữa xylem và phloem | dải mô phân sinh trong bó mạch hở của thân còn sơ cấp |
| Xylem thứ cấp | tế bào xếp dãy xuyên tâm đều, có tia (ray) mô mềm chạy từ trong ra ngoài | xylem sơ cấp, mạch xếp thành cụm không theo dãy |
| Chu bì | nhiều lớp tế bào bần dẹt xếp dãy, thay vị trí biểu bì | biểu bì có cutin dày, hoặc mô dày ngay dưới biểu bì |

Nguồn: Evert (2006); Clark et al. (2018).

Dòng đầu của bảng là chỗ dễ sai nhất. Bó mạch ở thân Hai lá mầm sơ cấp đã là bó hở, nghĩa là giữa xylem và phloem còn một dải mô phân sinh (Evert, 2006). Chỉ thấy dải này thì chưa đủ. Phải thấy xylem thứ cấp xếp dãy có tia, tốt nhất là thấy cả chu bì. Đoạn thân cây thân gỗ đủ già cho đủ bộ: chu bì ngoài cùng, rồi phloem thứ cấp, vòng cambium, xylem thứ cấp có tia toả tròn, và tuỷ ở giữa (Evert, 2006).

## 6. Rễ: cực xylem, tuỷ và nội bì

### 6.1. Chữ X hay vòng quanh tuỷ

Trụ dẫn ở rễ là chỗ phân biệt hai nhóm rõ nhất. Rễ Hai lá mầm có xylem và phloem xếp xen kẽ, xylem tạo lõi đặc hình chữ X ở trung tâm, phloem nằm giữa các cánh. Rễ Một lá mầm có mô dẫn xếp thành một vòng quanh **tuỷ** (Clark et al., 2018).

Mỗi cánh của lõi xylem là một **cực xylem** (xylem pole). Rễ hai cực gọi là diarch, ba cực là triarch, bốn cực là tetrarch, nhiều cực là **polyarch**. Rễ Hai lá mầm thường ít cực, rễ Một lá mầm thường polyarch. Số cực thay đổi giữa các loài và tài liệu không thống nhất ngưỡng "nhiều", nên ở đây không đưa con số cứng.

Câu "xylem trong rễ tạo một lõi rắn đặc" vì thế chỉ đúng với rễ Hai lá mầm. Rễ Ngô, một cây Một lá mầm, có mô dẫn xếp thành vòng quanh tuỷ (Clark et al., 2018), nên chính giữa lát cắt là mô mềm chứ không phải một khối xylem. Ở cả hai nhóm, phloem đều nằm xen kẽ với các cực xylem (Evert, 2006).

### 6.2. Đếm mạch metaxylem ở rễ Ngô

Số mạch metaxylem dễ đếm trên ảnh rễ Ngô, kể cả khi ảnh không có thước tỉ lệ. Nhưng con số này không cố định cho loài. Trên rễ đốt Ngô trồng ngoài đồng, Yang et al. (2019) thấy giải phẫu rễ, trong đó có số mạch metaxylem, thay đổi theo đường kính rễ, theo đốt mọc rễ và theo kiểu gen; ảnh hưởng của thiếu nitrogen cũng khác nhau giữa các đốt. Số mạch bạn đếm được chỉ mô tả mẫu đó. Muốn so sánh, phải ghi đốt và đường kính rễ. Khi đếm, đánh số từng mạch trên ảnh và nhờ người thứ hai đếm độc lập.

### 6.3. Nội bì và đai Caspary

Lớp trong cùng của vỏ rễ là **nội bì** (endodermis), chỉ có ở rễ, làm nhiệm vụ trạm kiểm soát chất đi vào hệ mạch (Clark et al., 2018). Vách xuyên tâm của tế bào nội bì có **đai Caspary** (Casparian strip), một dải vách biến đổi chặn con đường apoplast (đi theo vách tế bào và khoảng gian bào), buộc nước và ion đi qua màng sinh chất trước khi vào trụ dẫn (Geldner, 2013). Cơ chế này có trong bài [trao đổi nước và khoáng ở thực vật](/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/).

Đai Caspary rất mảnh, khó thấy trên lát cắt tay nhuộm thường. Nếu ảnh chỉ cho thấy một vòng tế bào ở vị trí nội bì, chú thích nên ghi "nội bì" và nói rõ chưa quan sát trực tiếp đai. Hiển vi huỳnh quang như trong Kitin et al. (2020) tách vách lignin và vách suberin rõ hơn nhiều.

### 6.4. Rễ có sinh trưởng thứ cấp khi nào

Ngay trong nội bì là **vỏ trụ** (pericycle), lớp ngoài cùng của trụ dẫn, nơi có thể sinh ra rễ bên (Clark et al., 2018). Tổng quan của Zhang et al. (2022) cho thấy khả năng phân chia của pericycle còn tham gia tạo cambium và chu bì ở rễ. Ở rễ Hai lá mầm có sinh trưởng thứ cấp, cambium hình thành từ tế bào nằm giữa xylem và phloem cùng phần pericycle đối diện cực xylem, và phellogen của rễ thường bắt nguồn từ pericycle (Evert, 2006; Zhang et al., 2022).

Với việc đọc ảnh, điều này có nghĩa: rễ chỉ có lõi xylem chữ X, phloem xen kẽ, nội bì và vỏ mô mềm là rễ sơ cấp, kể cả khi lấy từ cây có rễ già đã sinh trưởng thứ cấp.

## 7. Kiểm tra nhãn mẫu trước khi chú thích

### 7.1. Ba lớp nhãn, ba lần có thể sai

Một tiêu bản đi qua ít nhất ba lớp nhãn: tên trên giếng khay ngâm, tên file ảnh và tên trong báo cáo. Chú thích kỹ đến đâu mà mẫu sai nhãn thì kết quả vẫn sai, nên bước kiểm tra phải làm trước khi chú thích.

```mermaid
flowchart TB
    A["Chụp nhãn giếng<br/>ngay trước ảnh mẫu"] --> B["Ghi đặc điểm quan sát<br/>trước khi xem nhãn"]
    B --> C["So với tiêu chí<br/>Bảng 1–3"]
    C --> D{"Kết luận"}
    D --> E["Khớp:<br/>giữ nhãn"]
    D --> F["Không khớp:<br/>gán lại có dấu (?) hoặc loại"]
    D --> G["Không đủ bằng chứng:<br/>ghi rõ, chụp thêm"]
```

**Hình 3.** Quy trình kiểm tra nhãn một tiêu bản trước khi chú thích.

Bước ghi đặc điểm nên làm trước khi xem nhãn: cơ quan, kiểu sắp xếp mô dẫn, vùng giữa rỗng hay đặc, phloem ở một hay hai phía xylem, có hay không cambium, xylem thứ cấp, chu bì.

### 7.2. Khoá kiểm tra viết bằng Python

Khi có nhiều mẫu, bạn có thể ghi đặc điểm vào một bảng rồi để máy áp tiêu chí. Đoạn code dưới chạy trên năm mẫu **minh hoạ** S1–S5; các quan sát được đặt ra để kiểm tra code, không phải dữ liệu của tiêu bản thật. Khoá chỉ dùng cách sắp xếp mô dẫn để suy ra nhóm cây, và chỉ trả lời "thứ cấp" khi có đủ ba bằng chứng của Bảng 3.

```python
import io
import pandas as pd

# Dữ liệu MINH HOẠ (tự đặt để chạy thử khoá), không phải quan sát trên tiêu bản thật
csv = """mau,nhan,co_quan,bo_mach,tuy,cambium,xylem_thu_cap,chu_bi
S1,Một lá mầm,than,rai_rac,dac,khong,khong,khong
S2,Một lá mầm,than,vong,rong,khong,khong,khong
S3,Hai lá mầm,than,vong,dac,co,co,co
S4,Hai lá mầm,re,chu_X,khong_tuy,khong_ro,khong_ro,khong_ro
S5,Một lá mầm,re,vong_quanh_tuy,co_tuy,khong,khong,khong
"""
df = pd.read_csv(io.StringIO(csv))

def nhom_cay(r):
    """Suy ra nhóm cây chỉ từ cách sắp xếp mô dẫn (không dùng tuỷ rỗng/đặc)."""
    if r.co_quan == "than":
        return {"rai_rac": "Một lá mầm", "vong": "Hai lá mầm"}.get(r.bo_mach, "?")
    if r.co_quan == "re":
        return {"vong_quanh_tuy": "Một lá mầm", "chu_X": "Hai lá mầm"}.get(r.bo_mach, "?")
    return "?"

def sinh_truong(r):
    """Thứ cấp chỉ khi có đủ cambium, xylem thứ cấp và chu bì."""
    bang_chung = [r.cambium, r.xylem_thu_cap, r.chu_bi]
    if all(x == "co" for x in bang_chung):
        return "thứ cấp"
    if all(x == "khong" for x in bang_chung):
        return "sơ cấp"
    return "chưa đủ bằng chứng"

df["nhom_suy_ra"] = df.apply(nhom_cay, axis=1)
df["sinh_truong"] = df.apply(sinh_truong, axis=1)
df["ket_luan"] = df.apply(
    lambda r: "khớp" if r.nhom_suy_ra == r.nhan
    else ("không đủ bằng chứng" if r.nhom_suy_ra == "?" else "không khớp"), axis=1)
print(df[["mau", "nhan", "co_quan", "nhom_suy_ra", "sinh_truong", "ket_luan"]].to_string(index=False))
```

```text
mau       nhan co_quan nhom_suy_ra        sinh_truong   ket_luan
 S1 Một lá mầm    than  Một lá mầm             sơ cấp       khớp
 S2 Một lá mầm    than  Hai lá mầm             sơ cấp không khớp
 S3 Hai lá mầm    than  Hai lá mầm            thứ cấp       khớp
 S4 Hai lá mầm      re  Hai lá mầm chưa đủ bằng chứng       khớp
 S5 Một lá mầm      re  Một lá mầm             sơ cấp       khớp
```

Mẫu S2 là tình huống của mục 4.4: thân rỗng, bó mạch xếp vòng nhưng mang nhãn Một lá mầm, nên khoá báo "không khớp". Cột `tuy` có trong bảng nhưng khoá cố ý không dùng, vì thân rỗng gặp ở cả hai nhóm. Mẫu S4 cho thấy hai câu hỏi ở mục 1 độc lập: nhóm cây khớp nhãn, nhưng ảnh chưa đủ để nói sơ cấp hay thứ cấp. Khoá chỉ tốt bằng dữ liệu đưa vào. Nếu cột `bo_mach` được điền sau khi đã đọc nhãn, khoá chỉ xác nhận lại định kiến.

## 8. Kết luận

Các tiêu chí ổn định nhất đều nằm ở mô dẫn và thịt lá. Thân rỗng hay đặc, lá có cuống hay không, thân gỗ hay thân thảo đều không tách được hai nhóm.

**Bảng 4.** Câu hỏi và câu trả lời theo tài liệu

| Câu hỏi | Câu trả lời | Mức chắc chắn |
| --- | --- | --- |
| Đặc điểm nào phân biệt ổn định hai nhóm? | Sắp xếp bó mạch ở thân; trụ dẫn ở rễ; thịt lá và gân lá | Cao |
| Thân rỗng có phải dấu hiệu Một lá mầm? | Không; Ngô đặc, Bí Ngô rỗng, tre rỗng ở lóng | Cao |
| Khi nào được ghi "sinh trưởng thứ cấp"? | Khi thấy cambium, xylem thứ cấp xếp dãy có tia và chu bì | Cao |
| Số mạch metaxylem rễ Ngô có cố định? | Không; đổi theo đường kính, đốt, kiểu gen | Cao |
| Khí khổng chìm có chắc giảm thoát hơi nước? | Còn tranh luận | Trung bình |

Trước buổi thực tập, bạn có thể in Bảng 1 đến Bảng 3 ra một trang, ghi đặc điểm từng lát trước khi nhìn nhãn, và chỉ viết "thứ cấp" khi ảnh có đủ ba bằng chứng. Bài tiếp theo của series chuyển sang [tảo và vòng đời xen kẽ thế hệ](/blog/thuc-vat-bac-thap-tao-va-vong-doi-xen-ke-the-he/); bài thứ ba về *Bidens pilosa* dùng lại khung cắt tay, nhuộm và bó mạch chồng kép của bài này.

## Câu hỏi thường gặp

**Thân cây Một lá mầm có rỗng không?** Không phải quy tắc. Thân Ngô đặc, bên trong đầy mô mềm tuỷ (Kimball, n.d.); thân tre rỗng ở lóng (Guo et al., 2023); thân Bí Ngô, một cây Hai lá mầm, lại có khoang rỗng thay vùng tuỷ (Camalle et al., 2021).

**Vì sao xylem bắt màu xanh?** Vì cặp thuốc nhuộm đang dùng cho vách hoá lignin màu xanh. Với cặp thuốc khác, vách hoá gỗ có thể bắt màu đỏ (Graham & Trentham, 1998).

**Cambium là gì?** Cambium (tầng phát sinh mạch) là một mô phân sinh bên, gồm các tế bào sống đang phân chia nằm giữa xylem và phloem. Nó tạo xylem thứ cấp vào phía trong và phloem thứ cấp ra phía ngoài, làm thân và rễ to ra theo chiều ngang (Fischer et al., 2019).

**Đai Caspary là gì?** Là một dải vách biến đổi trên vách xuyên tâm của tế bào nội bì rễ. Đai chặn đường đi theo vách tế bào (apoplast), nên nước và ion phải đi qua màng sinh chất trước khi vào trụ dẫn (Geldner, 2013).

## Tài liệu tham khảo

Bashir, K., Sohail, A., Ali, U., Ullah, A., Ul Haq, Z., Gul, B., Ullah, I., Sunera, & Asghar, M. (2020). Foliar micromorphology and its role in identification of the Apocynaceae taxa. *Microscopy Research and Technique, 83*(7), 755–766. https://doi.org/10.1002/jemt.23466

Camalle, M. D., Sikron, N., Zurgil, U., Khadka, J., Pivonia, S., Pěnčík, A., Novák, O., Fait, A., & Tel-Zur, N. (2021). Does scion-rootstock compatibility modulate photoassimilate and hormone trafficking through the graft junction in melon-pumpkin graft combinations? *Plant Science, 306*, Article 110852. https://doi.org/10.1016/j.plantsci.2021.110852

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology 2e* (Chapter 30: Plant form and physiology). OpenStax. https://openstax.org/books/biology-2e/pages/30-introduction

Dannenhoffer, J. M., Suhr, R. C., & Thompson, G. A. (2001). Phloem-specific expression of the pumpkin fruit trypsin inhibitor. *Planta, 212*(2), 155–162. https://doi.org/10.1007/s004250000405

Evert, R. F. (2006). *Esau's plant anatomy: Meristems, cells, and tissues of the plant body: Their structure, function, and development*. Wiley. https://doi.org/10.1002/0470047380

Fischer, U., Kucukoglu, M., Helariutta, Y., & Bhalerao, R. P. (2019). The dynamics of cambial stem cell activity. *Annual Review of Plant Biology, 70*, 293–319. https://doi.org/10.1146/annurev-arplant-050718-100402

Geldner, N. (2013). The endodermis. *Annual Review of Plant Biology, 64*, 531–558. https://doi.org/10.1146/annurev-arplant-050312-120050

Graham, E. T., & Trentham, W. R. (1998). Staining paraffin extracted, alcohol rinsed and air dried plant tissue with an aqueous mixture of three dyes. *Biotechnic & Histochemistry, 73*(4), 178–185. https://doi.org/10.3109/10520299809141108

Guo, L., Chen, T., Chu, X., Sun, K., Yu, F., Que, F., Ahmad, Z., Wei, Q., & Ramakrishnan, M. (2023). Anatomical and transcriptome analyses of moso bamboo culm neck growth: Unveiling key insights. *Plants, 12*(19), Article 3478. https://doi.org/10.3390/plants12193478

Häusler, R. E., Hirsch, H.-J., Kreuzaler, F., & Peterhänsel, C. (2002). Overexpression of C4-cycle enzymes in transgenic C3 plants: A biotechnological approach to improve C3-photosynthesis. *Journal of Experimental Botany, 53*(369), 591–607. https://doi.org/10.1093/jexbot/53.369.591

Kimball, J. W. (n.d.). 16.1.3: Stems. In *Biology (Kimball)*. LibreTexts. https://bio.libretexts.org/Bookshelves/Introductory_and_General_Biology/Biology_(Kimball)/16%3A_The_Anatomy_and_Physiology_of_Plants/16.01%3A_Plant_Anatomy/16.1.03%3A_Stems

Kitin, P., Nakaba, S., Hunt, C. G., Lim, S., & Funada, R. (2020). Direct fluorescence imaging of lignocellulosic and suberized cell walls in roots and stems. *AoB PLANTS, 12*(4), Article plaa032. https://doi.org/10.1093/aobpla/plaa032

Ruzin, S. E. (1999). *Plant microtechnique and microscopy*. Oxford University Press.

Sage, R. F., Khoshravesh, R., & Sage, T. L. (2014). From proto-Kranz to C4 Kranz: Building the bridge to C4 photosynthesis. *Journal of Experimental Botany, 65*(13), 3341–3356. https://doi.org/10.1093/jxb/eru180

Šantrůček, J. (2022). The why and how of sunken stomata: Does the behaviour of encrypted stomata and the leaf cuticle matter? *Annals of Botany, 130*(3), 285–300. https://doi.org/10.1093/aob/mcac055

Schnieder, N., Känel, A., Zimmermann, M., Kriebs, K., Witte, A., Wrobel, L. S., Twyman, R. M., Prüfer, D., Furch, A. C. U., & Noll, G. A. (2022). So similar yet so different: The distinct contributions of extrafascicular and fascicular phloem to transport and exudation in cucumber plants. *Journal of Plant Physiology, 271*, Article 153643. https://doi.org/10.1016/j.jplph.2022.153643

Slewinski, T. L., Anderson, A. A., Zhang, C., & Turgeon, R. (2012). Scarecrow plays a role in establishing Kranz anatomy in maize leaves. *Plant and Cell Physiology, 53*(12), 2030–2037. https://doi.org/10.1093/pcp/pcs147

Xu, P., Ali, A., Han, B., & Wu, X. (2018). Current advances in molecular basis and mechanisms regulating leaf morphology in rice. *Frontiers in Plant Science, 9*, Article 1528. https://doi.org/10.3389/fpls.2018.01528

Yang, J. T., Schneider, H. M., Brown, K. M., & Lynch, J. P. (2019). Genotypic variation and nitrogen stress effects on root anatomy in maize are node specific. *Journal of Experimental Botany, 70*(19), 5311–5325. https://doi.org/10.1093/jxb/erz293

Zhang, Y., Umeda, M., & Kakimoto, T. (2022). Pericycle cell division competence underlies various developmental programs. *Plant Biotechnology, 39*(1), 29–36. https://doi.org/10.5511/plantbiotechnology.21.1202a
