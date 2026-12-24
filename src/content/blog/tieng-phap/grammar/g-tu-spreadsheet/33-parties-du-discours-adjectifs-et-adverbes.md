---
title: 'Tính từ và trạng từ tiếng Pháp: 18 quy tắc rút gọn và những ngoại lệ hay bị bỏ'
type: article
tags:
  - article
  - french
  - adjectives
  - adverbs
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / G - Từ spreadsheet
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 33 - Parties du discours -
  adjectifs et adverbes.md
url: /blog/parties-du-discours-adjectifs-et-adverbes-tu-loai-tinh-tu-va-trang-tu/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 33
translationUrl: >-
  /en/blog/parties-du-discours-adjectifs-et-adverbes-tu-loai-tinh-tu-va-trang-tu/
translationTitle: >-
  French adjectives and adverbs: 18 shortcut rules and the exceptions they leave
  out
description: >-
  Kiểm 18 quy tắc về tính từ, trạng từ tiếng Pháp (giống, số, màu, chic, sympa,
  moindre, tout, bon/bien) với OQLF, Académie, TLFi.
isIndex: false
---
Phần lớn quy tắc rút gọn về tính từ và trạng từ tiếng Pháp đúng ở phần lõi: thêm *-e* cho giống cái, *-s* cho số nhiều, *-al → -aux*, *plus/aussi/moins … que*, *bon → meilleur*. Chỗ sai nằm ở những câu tuyệt đối có chữ "luôn", "không bao giờ", "chỉ". Đối chiếu 18 quy tắc hay gặp với OQLF, Académie française và từ điển TLFi thì thấy *meilleur* thành *meilleure* chứ không theo đuôi *-euse*, *final* có cả *finals* lẫn *finaux*, *sympa* được khuyên viết *sympas*, và trạng từ *tout* đổi thành *toute* trước *surprise*. Bài dành cho người Việt học tiếng Pháp trình độ A2–B1, kèm một phép thử bằng Python và bảng tổng hợp 18 dòng để ôn.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Đúng**: thêm *-e/-s*, *bel/vieil/nouvel*, so sánh *plus/aussi/moins … que*, *meilleur* và *pire*.
- **Đúng một phần**: bảng đuôi giống cái (thiếu *-trice*, *-eure*), số nhiều *-al*, "không nối thì kẹp danh từ", "trạng từ không bao giờ đổi", *bon* chỉ làm trạng từ sau *sentir, faire*.
- **Chưa đủ hoặc lỗi thời**: attribut chỉ nói về chủ ngữ; ngoại lệ màu chỉ có ba từ; *chic, sympa* "bất biến".
- **Đúng nhưng phải có ví dụ** (vẫn tính là mức đúng): *moindre* và *plus petit*, *drôle de*, *grand homme*.

</div>

## 1. 18 quy tắc, bốn mức đánh giá và ba tầng nguồn

Mười tám quy tắc trong bài là những dòng hay gặp trên các trang tóm tắt ngữ pháp tiếng Pháp viết bằng tiếng Anh: hai về chức năng của tính từ, bảy về giống và số, ba về tính từ bất biến, hai về so sánh, hai về vị trí, hai về trạng từ. Khi một trang ngữ pháp bị rút thành một dòng, ngoại lệ là thứ bị cắt trước. Mỗi quy tắc được chấm theo bốn mức: **đúng** (khớp chuẩn mực), **đúng một phần** (phải ghi kèm ngoại lệ mới dùng an toàn), **chưa đủ hoặc lỗi thời** (thiếu một trường hợp quan trọng, hoặc chuẩn mực đã đổi) và **sai**.

Nguồn đối chiếu chia ba tầng. Tầng chuẩn mực gồm Banque de dépannage linguistique của Office québécois de la langue française (OQLF), mục *Dire, ne pas dire* của Académie française và *Trésor de la langue française informatisé* (TLFi); cả ba tra miễn phí. Tầng giáo trình là hai cuốn *Grammaire progressive du français*, trình độ intermédiaire (Grégoire & Thiévenaz, 2013) và avancé (Boulares & Frérot, 1997). Tầng nghiên cứu giải thích vì sao quy tắc như vậy và người học vấp ở đâu: Abeillé và Godard (1999) về vị trí tính từ, An và Abeillé (2022) về hợp giống với danh từ gần nhất, Bartning (2000) cùng Dewaele và Véronique (2001) về lỗi hợp giống của người học. Sơ đồ dưới đây là các bước kiểm một quy tắc, dùng lại được với tài liệu ngữ pháp nào cũng được.

```mermaid
flowchart TB
    A["Quy tắc trong bảng tóm tắt"] --> B{"Có chữ luôn, không bao giờ, chỉ?"}
    B -->|Có| C["Tra OQLF, Académie, TLFi"]
    B -->|Không| D["Thử trên vài từ quen"]
    C --> E["Ghi ngoại lệ, ví dụ và nguồn"]
    D --> E
```

Trang ngữ pháp trực tuyến cũng thay đổi theo thời gian. Trang tính từ tiếng Anh của Lingolia, bản lưu trên Wayback Machine ngày 28/03/2025, viết rằng tính từ épithète "cannot be separated by another word". Bản xem ngày 13/11/2026 đã bỏ câu này, thêm ví dụ *une marque très française* và đổi "stative verb" thành "linking verb" (Lingolia, n.d.-b). Ai chép quy tắc từ bản cũ sẽ giữ một câu mà chính trang nguồn đã rút lại. Khi chép ngữ pháp từ web, ghi luôn URL và ngày truy cập, hoặc dẫn bản lưu Wayback.

## 2. Épithète và attribut: hai câu tuyệt đối

**Quy tắc 1: "tính từ épithète không thể bị tách khỏi danh từ bởi từ khác"** → **đúng một phần**. Épithète là tính từ gắn trực tiếp với danh từ, không qua động từ: *une pièce humide*, *ce petit chat*. OQLF chia tính từ làm hai loại (OQLF, n.d.-e). Tính từ chỉ tính chất (adjectif qualifiant) nhận được trạng từ cường độ như *très*: *une très sage décision*. Tính từ phân loại (adjectif classifiant) như *bovin* thì không: *des fermes très bovines* là cụm không chấp nhận được; loại này còn luôn đứng sau danh từ và không làm attribut. Câu tuyệt đối ở trên vì thế chỉ gần đúng với nhóm classifiant. Với tính từ qualifiant, chen trạng từ vào giữa là bình thường: *une maison très ancienne*. *Français* thường là tính từ phân loại (*la cuisine française*), nhưng trong *une marque très française* nó mang nghĩa tính chất, "đậm chất Pháp", nên nhận được *très*.

**Quy tắc 2: "attribut luôn đi với động từ trạng thái và nói về chủ ngữ"** → **chưa đủ**. OQLF gọi nhóm động từ này là động từ nối (verbe attributif): *être, rester, sembler, demeurer, paraître, devenir, avoir l'air* (OQLF, n.d.-g). "Stative verb" là cách gọi mượn từ ngữ pháp tiếng Anh; tài liệu tiếng Pháp dùng *verbe attributif*. Chỗ thiếu lớn hơn nằm ở vế "nói về chủ ngữ": attribut còn có thể nói về bổ ngữ trực tiếp (attribut du complément direct), sau *rendre, trouver, nommer*: *Son attitude rend ses collègues confiants*, *J'ai trouvé étrange son comportement* (OQLF, n.d.-g). Ở câu đầu, *confiants* hợp với *collègues*, không với chủ ngữ *attitude*.

Hai động từ trong danh sách hay bị hiểu sai nghĩa. *Demeurer* đi với attribut nghĩa là "rester, continuer d'être", tức "vẫn, vẫn còn" (TLFi, n.d.-b): *La situation demeure difficile*; nghĩa "cư trú" chỉ có khi không có attribut. *Passer pour* nghĩa là "être considéré comme", "bị coi là, được xem là" (TLFi, n.d.-e): *Il passe pour un expert*. Phần động từ có thêm ở [bài về động từ](/blog/parties-du-discours-les-verbes-tu-loai-dong-tu/).

## 3. Giống và số: bảng đuôi phủ được bao nhiêu

**Quy tắc 3: thêm *-e* cho giống cái; tính từ đã tận cùng bằng *-e* giữ nguyên** → **đúng** (Grégoire & Thiévenaz, 2013, tr. 12): *petit/petite*, *rouge/rouge*.

**Quy tắc 4: bảng 7 đuôi giống cái** (*-el → -elle, -er → -ère, -g → -gue, -en → -enne, -on → -onne, -eur → -euse, -f → -ve*) → **đúng một phần**. Dòng *-eur → -euse* chỉ là trường hợp thường gặp. OQLF ghi thêm *-teur* thành *-trice* (*rémunératrice*) hoặc *-teuse* (*sauteuse*), và *-eure* cho nhóm *supérieur, meilleur* (OQLF, n.d.-h).

**Quy tắc 5: bảng các tính từ tận cùng bằng *-x, -c, -et, -s*** → **đúng, nhưng chỉ là danh sách**. Các cặp *faux/fausse, doux/douce, public/publique, grec/grecque, franc/franche, violet/violette, inquiet/inquiète, frais/fraîche* đều đúng, nhưng một bảng ví dụ dễ bị đọc thành quy tắc. Với *-et*, nhớ nhóm nhỏ *-ète* ở Bảng 1 dễ hơn nhớ từng từ *-ette*.

**Bảng 1.** Đuôi giống cái: bản rút gọn và phần bổ sung (OQLF, n.d.-h)

| Đuôi giống đực | Bản rút gọn | Bổ sung |
| --- | --- | --- |
| -eur | -euse (*flatteuse*) | -trice (*créatrice*), -teuse (*sauteuse*), -eure (*supérieure, meilleure*) |
| -et | không có quy tắc | phần lớn -ette (*violette*); -ète cho *(in)complet, concret, désuet, (in)discret, inquiet, replet, secret* |
| -x | không có quy tắc | -se/-sse (*heureuse, jalouse, fausse*); *doux → douce* |

Để thấy bảng 7 đuôi phủ được tới đâu, có thể biến nó thành một hàm nhỏ và chạy trên một danh sách tính từ. Danh sách mẫu gồm 63 tính từ thông dụng A1–B1, do bài tự chọn sao cho dòng nào của bảng cũng có ít nhất hai từ, cộng các nhóm bảng không nhắc tới. Danh sách được chọn có chủ đích, nên tỉ lệ đúng chung không phản ánh tần suất thật; điều đáng xem là nhóm nào sai.

```python
# Bảng 7 đuôi rút gọn, xét đuôi dài trước
BANG = [("eur", "euse"), ("el", "elle"), ("er", "ère"), ("en", "enne"),
        ("on", "onne"), ("g", "gue"), ("f", "ve")]

def giong_cai(duc):
    if duc.endswith("e"):
        return duc                      # đã có -e: giữ nguyên
    for duoi, cai in BANG:
        if duc.endswith(duoi):
            return duc[: -len(duoi)] + cai
    return duc + "e"                    # quy tắc chung: thêm -e

mau = {"naturel": "naturelle", "premier": "première", "flatteur": "flatteuse",
       "meilleur": "meilleure", "créateur": "créatrice", "heureux": "heureuse",
       "violet": "violette", "inquiet": "inquiète", "gentil": "gentille"}
for duc, dung in mau.items():
    doan = giong_cai(duc)
    print(f"{duc:10s} → {doan:12s} {'đúng' if doan == dung else 'sai, phải là ' + dung}")
# Kết quả: meilleur → meilleuse (sai, phải là meilleure),
# créateur → créateuse (sai, phải là créatrice), heureux → heureuxe (sai) ...
```

![Áp bảng 7 đuôi và quy tắc "thêm -e" lên 63 tính từ mẫu (danh sách do bài tự chọn](/vault-assets/bv-33-parties-du-discours-adjectifs-et-adve-1-fa6eeba0.webp)
*Hình 1. Áp bảng 7 đuôi và quy tắc "thêm -e" lên 63 tính từ mẫu (danh sách do bài tự chọn; xanh = đoán đúng, cam = đoán sai).*

Hàm đoán đúng 36 trên 63 từ. Quy tắc chung, nhóm đã có *-e* và sáu dòng *-el, -er, -g, -en, -on, -f* đúng hết. Dòng *-eur* chỉ đúng 3 trên 7: *flatteur, travailleur, menteur* đúng, còn *créateur, meilleur, supérieur, extérieur* sai. Toàn bộ nhóm *-x, -c, -et, -s*, cặp *gentil/gentille*, *pareil/pareille* và *beau, vieux, fou, nouveau* đều sai. Bảng 7 đuôi đáng học thuộc, nhưng phải đi kèm phần bổ sung ở Bảng 1 và một danh sách từ riêng cho *-x, -c, -et*.

**Quy tắc 6: *beau, vieux, nouveau, fou*** → **đúng, thiếu *mou***. Trước danh từ giống đực bắt đầu bằng nguyên âm hoặc *h* câm, năm tính từ đổi dạng thành *bel, fol, mol, nouvel, vieil* (OQLF, n.d.-h): *un bel arbre, un vieil immeuble, un nouvel arrivant, un mol oreiller*. Riêng *fol* bị coi là vieilli từ thế kỷ XVII, nay hiếm và mang màu văn chương (TLFi, n.d.-d); nhận ra khi đọc là đủ.

**Quy tắc 7: số nhiều thêm *-s*, tính từ tận cùng bằng *-s* hoặc *-x* giữ nguyên** → **đúng, thiếu *-eau → -eaux***: *beaux, nouveaux* (Grégoire & Thiévenaz, 2013, tr. 14).

**Quy tắc 8: *-al → -aux*, ngoại lệ *bancal, fatal, final, natal, naval, banal*** → **đúng một phần**. OQLF chia tính từ *-al* thành ba nhóm chứ không phải hai.

**Bảng 2.** Giống đực số nhiều của tính từ *-al* (OQLF, n.d.-i)

| Nhóm | Ví dụ | Giống đực số nhiều |
| --- | --- | --- |
| Đa số | *normal, national, social* | *normaux* |
| Chỉ thêm *-s* (7 từ) | *banal, bancal, fatal, fractal, natal, naval, tonal* | *banals* |
| Hai dạng (18 từ) | *final, glacial, idéal, jovial* … | *finals* hoặc *finaux* |

Giáo trình xếp *final* vào nhóm chỉ thêm *-s* (Grégoire & Thiévenaz, 2013, tr. 14), còn OQLF chấp nhận cả *finaux*. Trong bài thi theo giáo trình, *finals* là lựa chọn an toàn; gặp *finaux* trong văn bản thì đó không phải lỗi. Giống cái số nhiều luôn là *-ales*.

**Quy tắc 9: tính từ bổ nghĩa cho nhiều danh từ khác giống thì dùng giống đực số nhiều** → **đúng**. OQLF khuyên đặt danh từ giống đực gần tính từ (OQLF, n.d.-b): *des chaises et des fauteuils anciens* nghe tự nhiên hơn *des fauteuils et des chaises anciens*. Theo phần tóm tắt của An và Abeillé (2022), tiếng Pháp hiện đại cũng có cách hợp với danh từ gần nhất, được ưa dùng khi tính từ đứng trước các danh từ được nối.

Hợp giống không phải lỗi của riêng người mới học. Bartning (2000) thấy ở nhóm người học trình độ cao, hợp giống khi tính từ đứng trước danh từ là khó nhất; Dewaele và Véronique (2001) đếm được 519 lỗi về giống trên 9.378 từ bổ nghĩa của 27 người học trình độ cao. Tính từ tiếng Việt không đổi theo giống hay số, nhưng chưa thấy nghiên cứu riêng về người Việt học hợp giống tính từ tiếng Pháp, nên ý cho rằng tiếng mẹ đẻ làm việc này khó thêm chỉ là giả thuyết. Phần phát âm của dạng giống cái có ở [bài về tính từ](/blog/les-adjectifs-tinh-tu/).

## 4. Tính từ bất biến: màu sắc và *chic, super, sympa*

**Quy tắc 10: tính từ màu gốc danh từ thì bất biến, trừ *rose, fauve, mauve*** → **chưa đủ**. Quy tắc gốc đúng: *des tasses orange*, *des chaussures marron*. Danh sách ngoại lệ thì dài hơn: OQLF liệt kê bảy từ hợp giống số là *écarlate, fauve, incarnat, mauve, pourpre, rose, vermeil*, còn *orange, marron, turquoise* bất biến và *orangé* hợp bình thường (OQLF, n.d.-f). Giáo trình cũng xếp *violette* và *châtain* vào nhóm hợp (Grégoire & Thiévenaz, 2013, tr. 14).

**Quy tắc 11: màu ghép bất biến** → **đúng** (Grégoire & Thiévenaz, 2013, tr. 14): *des tasses jaune citron*, *des yeux bleu foncé*.

**Quy tắc 12: *chic, super, sympa* bất biến** → **lỗi thời với *chic* và *sympa***. *Chic* bất biến về giống, nhưng ở số nhiều thường thêm *-s*: *des gens chics*, dù dạng *chic* vẫn được chấp nhận và các từ điển chưa thống nhất (OQLF, n.d.-c). *Sympa* có trong danh sách chỉnh sửa chính tả (rectifications de l'orthographe) với dạng *sympas*; OQLF khuyên dùng dạng này và coi cả hai cách viết đều đúng (OQLF, n.d.-j). Trang đuôi tính từ của Lingolia, ở cả bản 2025 lẫn bản 11/2026, vẫn ghi *sont très sympa* và đánh dấu *sympas* là sai (Lingolia, n.d.-a). Với *super*, danh sách của OQLF không nhắc tới và bài này chưa đối chiếu được với từ điển chuẩn; khi viết trang trọng, hãy tra từ điển hiện hành hoặc dùng *excellent*.

**Bảng 3.** Biến đổi hay bất biến ở số nhiều

| Từ | Số nhiều | Nguồn |
| --- | --- | --- |
| *rose, mauve, fauve, écarlate, pourpre, incarnat, vermeil* | *des robes roses* | OQLF (n.d.-f) |
| *orange, marron, turquoise*; màu ghép | bất biến | OQLF (n.d.-f) |
| *chic* | *chics* (chấp nhận *chic*) | OQLF (n.d.-c) |
| *sympa* | *sympas* (khuyên dùng) hoặc *sympa* | OQLF (n.d.-j) |
| *super* | chưa kết luận | — |

## 5. So sánh: *pire*, *moindre* và *plus petit*

**Quy tắc 13: so sánh bằng *aussi … que*, *plus … que*, *moins … que*; *inférieur, supérieur, antérieur, postérieur* đi với *à*** → **đúng**: *Lan est aussi rapide que Minh*; *Cette note est inférieure à la moyenne* (Lingolia, n.d.-d). Tính từ trong câu so sánh vẫn hợp với danh từ: *Ces chaises sont moins confortables que le canapé*.

**Quy tắc 14: *bon → meilleur*, *mauvais → pire*, *petit → moindre / plus petit*** → **đúng nhưng cần chú thích**. Dòng *petit* có hai dạng vì hai nghĩa. *Moindre* nghĩa là "plus petit, plus faible", dùng chủ yếu cho mức độ và nghĩa trừu tượng: *un problème de moindre importance*, *Il n'a pas le moindre intérêt*. Với kích thước, OQLF khuyên dùng *plus petit*: *le plus petit mammifère du monde*, không viết *le moindre mammifère* (OQLF, n.d.-d).

Académie française giải thích *pire* đã mang nghĩa *plus mauvais*, nên *plus pire* và *moins pire* là lỗi nặng (Académie française, n.d.). *Plus mauvais* cũng tồn tại; số liệu so sánh hai dạng có ở [bài về tính từ](/blog/les-adjectifs-tinh-tu/). Cặp *bon → meilleur* là tính từ, còn *bien → mieux* là trạng từ: *un meilleur résultat* nhưng *Il travaille mieux*. Cách kiểm nhanh: bổ nghĩa cho danh từ thì dùng *meilleur*, cho động từ thì dùng *mieux*.

## 6. Vị trí: không phải lúc nào cũng "kẹp" danh từ

**Quy tắc 15: tính từ thường đứng sau danh từ; màu đứng sau; tính từ ngắn thường gặp đứng trước; hai tính từ được nối bằng liên từ thì đứng sau; không nối thì "kẹp" danh từ** → **đúng một phần**. Ba vế đầu đúng ở mức mặc định: *une voiture rouge*, *un petit chat*. Số liệu corpus và giới hạn của danh sách "tính từ ngắn đứng trước" có ở [bài về tính từ](/blog/les-adjectifs-tinh-tu/). Abeillé và Godard (1999) giải thích vị trí bằng "trọng lượng": tính từ ngắn, "nhẹ" có thể đứng trước, trừ khi được nối với tính từ khác hoặc có bổ ngữ. Vì thế *un beau jardin* nhưng *un jardin beau mais petit*, và *un homme fier de son fils*.

Vế cuối thì quá rộng. Hai tính từ không nối vẫn có thể cùng đứng trước: *les trois petits cochons*, *les dix dernières années*, với số đếm đứng trước (Grégoire & Thiévenaz, 2013, tr. 54). Kiểu "kẹp" như *une jolie robe rouge* chỉ xảy ra khi một tính từ thuộc nhóm đứng trước và tính từ kia thuộc nhóm đứng sau.

**Quy tắc 16: bảng tính từ đổi nghĩa theo vị trí** → **đúng, nhưng cần ví dụ mới dùng được**. *Drôle* đứng trước danh từ thì đi với *de*: *une drôle d'idée*, *un drôle de type*, nghĩa là "kỳ lạ" (TLFi, n.d.-c); đứng sau thì nghĩa "buồn cười": *une histoire drôle*. *Grand* với nghĩa "lớn, vĩ đại" cũng không chỉ đi với *homme*: *grand, petit, vieux* đứng trước mang giá trị mức độ với nhiều danh từ, như *un grand voyageur* (người đi nhiều), *un petit consommateur* (người tiêu dùng ít), *un vieux client* (khách quen lâu năm) (Grégoire & Thiévenaz, 2013, tr. 56).

**Bảng 4.** Một số tính từ đổi nghĩa theo vị trí (ví dụ tự viết)

| Tính từ | Đứng trước | Đứng sau |
| --- | --- | --- |
| ancien | *son ancien bureau* (trước đây) | *un meuble ancien* (cổ) |
| cher | *mon cher ami* (thân mến) | *un hôtel cher* (đắt) |
| propre | *sa propre voiture* (của riêng) | *une chemise propre* (sạch) |
| seul | *le seul problème* (duy nhất) | *un homme seul* (lẻ loi) |
| drôle | *une drôle d'histoire* (kỳ lạ) | *une histoire drôle* (buồn cười) |
| grand | *un grand homme* (vĩ đại) | *un homme grand* (cao) |

## 7. Trạng từ "không bao giờ đổi" và *bon/bien*

**Quy tắc 17: trạng từ bất biến** → **đúng một phần**. Là quy tắc chung thì đúng: *Elles travaillent bien*. Tính từ dùng như trạng từ cũng bất biến: *Ces fleurs sentent bon* (OQLF, n.d.-a). Trang trạng từ của Lingolia bản 11/2026 viết mạnh hơn rằng trạng từ "never change" (Lingolia, n.d.-c), và câu tuyệt đối này bỏ sót hai ngoại lệ.

Ngoại lệ thứ nhất là *tout* dùng như trạng từ với nghĩa "hoàn toàn". Trước tính từ giống cái bắt đầu bằng phụ âm hoặc *h* aspiré, *tout* hợp giống số: *Elle était toute surprise*, *Elles sont toutes déçues*; trước nguyên âm hoặc *h* câm thì giữ nguyên: *Elle est tout heureuse* (OQLF, n.d.-k). Giáo trình avancé cho phép cả hai dạng trước nguyên âm hoặc *h* câm (Boulares & Frérot, 1997, tr. 104), còn OQLF chỉ ghi dạng bất biến; *tout heureuse* là lựa chọn an toàn. Đừng lẫn với *tout* từ hạn định (déterminant) trong *toutes les parties*, luôn hợp với danh từ, xem [bài về đại từ và từ hạn định](/blog/parties-du-discours-pronoms-et-determinants-tu-loai-dai-tu-va-tu-han-dinh/). Ngoại lệ thứ hai là *frais* dùng như trạng từ với nghĩa "vừa mới": *des roses fraîches écloses* (OQLF, n.d.-a).

**Bảng 5.** *Tout* (trạng từ) + tính từ (OQLF, n.d.-k)

| Tính từ sau *tout* | Dạng của *tout* | Ví dụ |
| --- | --- | --- |
| giống đực | *tout* | *Ils sont tout contents* |
| giống cái, nguyên âm hoặc *h* câm | *tout* | *Elle est tout heureuse* |
| giống cái, phụ âm hoặc *h* aspiré | *toute, toutes* | *Elles sont toutes déçues* |

**Quy tắc 18: *bon* là tính từ, *bien* là trạng từ; *bon* chỉ làm trạng từ sau *sentir, faire*** → **đúng một phần**. Vế đầu đúng. *Bien* có nhiều giá trị hơn nghĩa "well": cách thức (*Il travaille bien*), số lượng (*Il fait bien des erreurs*, "khá nhiều lỗi"), cường độ (*Il est bien aimable*) và khẳng định (*C'est bien lui*, "đúng là anh ấy") (Boulares & Frérot, 1997). Danh sách cho *bon* thì nên mở rộng: TLFi xếp *sentir bon*, *faire bon* (*il fait bon ce soir*) và *tenir bon* ("giữ vững, không lùi") vào phần dùng như trạng từ (TLFi, n.d.-a). Chữ "chỉ" trong quy tắc vì thế quá hẹp, nên quy tắc này đúng một phần.

Sau *être*, cả hai làm attribut được nhưng khác nghĩa. *Bon* dùng cho vật cụ thể và cảm giác: *L'eau est bonne*. *Bien* dùng cho đánh giá chung, trừu tượng hoặc đạo đức: *Ce film est vraiment bien*, *C'est bien d'aider ses amis* (Lingolia, n.d.-c, bản lưu 28/03/2025). Cách tạo trạng từ *-ment* và vị trí trạng từ có ở [bài về trạng từ](/blog/les-adverbes-trang-tu/).

## 8. Kết luận: dùng bảng tóm tắt về tính từ thế nào

Trong 18 quy tắc, chín được chấm đúng (vài quy tắc cần thêm một dòng hoặc một ví dụ), sáu đúng một phần, hai chưa đủ, một lỗi thời. Không quy tắc nào sai hẳn. Lỗi dồn vào câu tuyệt đối: "không thể bị tách", "luôn nói về chủ ngữ", "bất biến", "không bao giờ đổi", "chỉ sau *sentir, faire*". Loại lỗi thứ hai đến từ chỗ thiếu ví dụ: dòng *moindre / plus petit* và bảng đổi nghĩa chỉ dùng đúng được khi có câu minh hoạ.

Khi tự lập hoặc dùng một bảng tóm tắt, có năm việc nên làm:

1. Ghi URL và ngày truy cập khi chép quy tắc từ web.
2. Chép cả ví dụ, không chỉ chép quy tắc.
3. Đánh dấu mọi câu có "luôn", "không bao giờ", "chỉ".
4. Đối chiếu từng câu đã đánh dấu với OQLF hoặc Académie.
5. Thử quy tắc trên danh sách từ bạn đang học, như phép thử ở mục 3.

**Bảng 6.** Tổng hợp 18 quy tắc

| # | Quy tắc | Mức | Cần nhớ thêm |
| --- | --- | --- | --- |
| 1 | Épithète không tách được | đúng một phần | qualifiant nhận *très* |
| 2 | Attribut nói về chủ ngữ | chưa đủ | attribut của bổ ngữ trực tiếp |
| 3 | Thêm *-e* | đúng | |
| 4 | Bảng 7 đuôi giống cái | đúng một phần | *-trice*, *-eure* |
| 5 | Bảng *-x, -c, -et, -s* | đúng | *-ète* cho 7 từ |
| 6 | *bel, vieil, nouvel, fol* | đúng | thêm *mol* |
| 7 | Số nhiều *-s* | đúng | *-eau → -eaux* |
| 8 | *-al → -aux* | đúng một phần | 7 từ *-als*; *finals/finaux* |
| 9 | Nhiều danh từ → giống đực | đúng | danh từ giống đực đặt gần |
| 10 | Màu gốc danh từ bất biến | chưa đủ | 7 từ hợp giống số |
| 11 | Màu ghép bất biến | đúng | |
| 12 | *chic, super, sympa* bất biến | lỗi thời | *chics*, *sympas* |
| 13 | *aussi/plus/moins … que* | đúng | *supérieur à* |
| 14 | *meilleur, pire, moindre* | đúng | *moindre* trừu tượng |
| 15 | Vị trí, "kẹp danh từ" | đúng một phần | hai tính từ cùng đứng trước |
| 16 | Bảng đổi nghĩa | đúng | *drôle de* |
| 17 | Trạng từ bất biến | đúng một phần | *toute surprise* |
| 18 | *bon/bien* | đúng một phần | *tenir bon* |

## Tài liệu tham khảo

Abeillé, A., & Godard, D. (1999). La position de l'adjectif épithète en français : le poids des mots. *Recherches linguistiques de Vincennes, 28*, 9–32. https://doi.org/10.4000/rlv.1211

Académie française. (n.d.). *Plus pire, moins pire* [Dire, ne pas dire]. https://www.dictionnaire-academie.fr/article/DNP0191

An, A., & Abeillé, A. (2022). Closest conjunct agreement with attributive adjectives. *Journal of French Language Studies, 32*(3), 273–300. https://doi.org/10.1017/s0959269521000193

Bartning, I. (2000). Gender agreement in L2 French: Pre-advanced vs advanced learners. *Studia Linguistica, 54*(2), 225–237. https://doi.org/10.1111/1467-9582.00062

Boulares, M., & Frérot, J.-L. (1997). *Grammaire progressive du français: Niveau avancé*. CLE International.

Dewaele, J.-M., & Véronique, D. (2001). Gender assignment and gender agreement in advanced French interlanguage: A cross-sectional study. *Bilingualism: Language and Cognition, 4*(3), 275–297. https://doi.org/10.1017/s136672890100044x

Grégoire, M., & Thiévenaz, O. (2013). *Grammaire progressive du français: Niveau intermédiaire* (3e éd.). CLE International.

Lingolia. (n.d.-a). *Adjective endings in French*. Retrieved November 13, 2026, from https://francais.lingolia.com/en/grammar/adjectives/endings (bản lưu 17/03/2025: https://web.archive.org/web/20250317092232/https://francais.lingolia.com/en/grammar/adjectives/endings)

Lingolia. (n.d.-b). *Adjectives in French*. Retrieved November 13, 2026, from https://francais.lingolia.com/en/grammar/adjectives (bản lưu 28/03/2025: https://web.archive.org/web/20250328085030/https://francais.lingolia.com/en/grammar/adjectives)

Lingolia. (n.d.-c). *Adverbs in French*. Retrieved November 13, 2026, from https://francais.lingolia.com/en/grammar/adverbs (bản lưu 28/03/2025: https://web.archive.org/web/20250328084904/https://francais.lingolia.com/en/grammar/adverbs)

Lingolia. (n.d.-d). *Comparatives & superlatives of adjectives in French*. Retrieved November 13, 2026, from https://francais.lingolia.com/en/grammar/adjectives/comparative (bản lưu 01/04/2025: https://web.archive.org/web/20250401035436/https://francais.lingolia.com/en/grammar/adjectives/comparative)

Office québécois de la langue française. (n.d.-a). *Accord de frais employé comme adverbe*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/index.php?id=24719

Office québécois de la langue française. (n.d.-b). *Accord de l'adjectif avec des noms joints par et*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21740/la-grammaire/ladjectif/accord-de-ladjectif/accord-de-ladjectif-employe-avec-des-noms-coordonnes/accord-de-ladjectif-avec-des-noms-joints-par-et

Office québécois de la langue française. (n.d.-c). *Accord de l'adjectif chic*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24109/la-grammaire/ladjectif/accord-de-ladjectif/cas-particuliers-daccord-de-ladjectif/accord-de-ladjectif-chic

Office québécois de la langue française. (n.d.-d). *Accord de l'adjectif moindre*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23432/la-grammaire/ladjectif/accord-de-ladjectif/cas-particuliers-daccord-de-ladjectif/accord-de-ladjectif-moindre

Office québécois de la langue française. (n.d.-e). *L'adjectif et le groupe adjectival : mode d'emploi*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24304/la-grammaire/la-grammaire-actuelle/les-classes-de-mots-et-les-groupes/ladjectif-et-le-groupe-adjectival

Office québécois de la langue française. (n.d.-f). *Adjectifs de couleur de forme simple : règles d'accord*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21721/la-grammaire/ladjectif/accord-de-ladjectif/adjectifs-de-couleur/accord-des-adjectifs-de-couleur-de-forme-simple

Office québécois de la langue française. (n.d.-g). *L'attribut : mode d'emploi*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24285/la-grammaire/la-grammaire-actuelle/les-fonctions-et-roles-syntaxiques/lattribut

Office québécois de la langue française. (n.d.-h). *Formation de l'adjectif au féminin*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/25840/banque-de-depannage-linguistique/la-grammaire/ladjectif/formation-de-ladjectif-au-feminin

Office québécois de la langue française. (n.d.-i). *Masculin pluriel des adjectifs en -al*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/index.php?id=21819

Office québécois de la langue française. (n.d.-j). *Rectifications liées à la préférence donnée au singulier et au pluriel plutôt qu'à l'invariabilité*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24750/lorthographe/rectifications-de-lorthographe/rectifications-liees-aux-mots-ayant-plus-dune-orthographe/rectifications-liees-a-la-preference-donnee-au-singulier-et-au-pluriel-plutot-qua-linvariabilite

Office québécois de la langue française. (n.d.-k). *Tout employé comme adverbe*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/22907/la-grammaire/ladverbe/tout-employe-comme-adverbe

Trésor de la langue française informatisé. (n.d.-a). Bon. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/bon

Trésor de la langue française informatisé. (n.d.-b). Demeurer. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/demeurer

Trésor de la langue française informatisé. (n.d.-c). Drôle. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/drôle

Trésor de la langue française informatisé. (n.d.-d). Fou. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/fou

Trésor de la langue française informatisé. (n.d.-e). Passer. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/passer
