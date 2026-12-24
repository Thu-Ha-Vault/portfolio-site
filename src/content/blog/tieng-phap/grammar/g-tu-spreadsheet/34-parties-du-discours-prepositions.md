---
title: 'Giới từ tiếng Pháp qua một bảng 72 dòng: 24 quy tắc và cột ví dụ không nên bỏ'
type: article
tags:
  - article
  - french
  - grammar
  - prepositions
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / G - Từ spreadsheet
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 34 - Parties du discours -
  prépositions.md
url: /blog/parties-du-discours-prepositions-tu-loai-gioi-tu/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 34
translationUrl: /en/blog/parties-du-discours-prepositions-tu-loai-gioi-tu/
translationTitle: 'French Prepositions Through a 72-Row Table: 24 Rules and the Example Column'
description: >-
  Giới từ thời gian, nơi chốn tiếng Pháp: dès khác depuis, sur khác au-dessus,
  vì sao phải học près de, loin de chứ không học près, loin.
isIndex: false
---
Trong bảng giới từ tiếng Pháp trên trang *Prepositions in French* của Lingolia có một dòng trông rất vô hại: *près – near – physical proximity*, ví dụ *J'habite près de la gare*. Chữ *de* chỉ nằm ở cột ví dụ. Bỏ cột này đi thì người học nhớ *près* = near và viết ra *près la gare*. Bảng có 72 dòng, 39 giới từ; đối chiếu 24 quy tắc của nó với từ điển và giáo trình thì phần lớn đúng, trừ bốn chỗ sai nghĩa và 12 mục chỉ đủ chữ ở ví dụ. Phần dưới đây dành cho người Việt học tiếng Pháp A2–B1 muốn tự chép một bảng giới từ mà không đánh rơi ngữ pháp.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Sai nghĩa (4 quy tắc)**: *dès* không "kéo dài đến nay"; *sur* không phải "over"; *à* không chỉ chất liệu; *entre* không chỉ dành cho hai người hay vật.
- **Đúng một phần (7)**: *avant*, *jusque*, *vers*, *sous/au-dessous*, tên nước, *dans* + phương tiện, "except bicycle".
- **Đúng (11)**: *à* + giờ, *en* + tháng, *chez*, *par* bị động và các quy tắc còn lại.
- **Lỗi hình thức (2)**: 12 mục như *près, loin, au-dessus, jusque* chỉ có *de* hoặc *à* trong ví dụ; ví dụ của quy tắc lặp giới từ là mạo từ bộ phận.

</div>

## 1. Bảng giới từ 72 dòng: nguồn và cách chấm

Trang nguồn gồm một phần giới thiệu ngắn và ba bảng: thời gian (15 dòng), nơi chốn (31 dòng), "các giới từ quan trọng khác" (26 dòng), mỗi bảng bốn cột French, English, Usage, Example (Lingolia, n.d.). Nội dung trùng với bản lưu trên Wayback Machine ngày 18/02/2025 và không đổi tới ngày 24/12/2026, chỉ khác tên trang.

Giả sử bạn chép bảng vào Excel hay Notion và bỏ cột Example cho gọn:

```mermaid
flowchart TB
    A["Bảng nguồn: French, English, Usage, Example"] --> B["Bản rút gọn: bỏ cột Example"]
    B --> C["Mất de, à sau près, loin, jusque"]
    B --> D["Cột English thành từ điển một-một"]
    B --> E["Không còn ví dụ để thấy dòng sai"]
```

*Sơ đồ 1. Ba hệ quả của việc bỏ cột ví dụ, được kiểm ở các mục 2, 5 và 6.*

Bảng được tách thành 24 quy tắc (mã R1–R24 để dò ở Bảng 3), chấm bốn mức: **đúng**; **đúng một phần** (phải thêm điều kiện); **sai**; **lỗi hình thức** (thiếu chữ, hoặc ví dụ minh hoạ hiện tượng khác). Nguồn đối chiếu là *Dictionnaire de l'Académie française*, TLFi, Banque de dépannage linguistique của OQLF (đều tra miễn phí) và hai giáo trình *Grammaire progressive du français*, trình độ avancé (Boularès & Frérot, 1997) và intermédiaire (Grégoire & Thiévenaz, 2013).

## 2. Bảng như một bộ dữ liệu: ánh xạ Pháp–Anh nhiều-nhiều

Đếm bằng Python, ba bảng có 39 dạng giới từ (tính *excepté/sauf* là một): bảng thời gian 10, nơi chốn 23, "khác" 15. *À, de, en* có ở cả ba bảng; *dans, contre, par* ở hai. *À* chiếm 9 dòng, *en* 6, *dans* 5, *de* 5, *par* và *pour* mỗi giới từ 4. Riêng bốn giới từ *à, en, dans, de* đã chiếm 25/72 dòng, khoảng 35%.

Chỗ gây hiểu sai nằm ở chiều Anh → Pháp. Tách cột English theo dấu phẩy và gạch chéo, bỏ phần trong ngoặc, sẽ thấy 9 nghĩa tiếng Anh ứng với từ hai giới từ Pháp trở lên. *By* ứng với bốn (*à, de, en, par*). *For* (*depuis, pendant, pour*), *in* (*à, dans, en*) và *to* (*à, en, chez*) ứng với ba. *At, since, through, near, according to* ứng với hai. Đoạn code dưới đây làm phép tách trên 9 dòng mẫu; chạy trên đủ 72 dòng thì ra Hình 1.

```python
import re
from collections import defaultdict

# Một phần bảng: (giới từ, cột English)
bang = [("à", "at"), ("à", "in, to"), ("dans", "in, into"), ("en", "in, to"),
        ("depuis", "since, for"), ("dès", "since"), ("pendant", "during, for…"),
        ("pour", "for"), ("chez", "at/to (someone's place)")]

nghia = defaultdict(set)
for gt, en in bang:
    en = re.sub(r"\(.*?\)", "", en).replace("…", "")   # bỏ phần trong ngoặc
    for s in re.split(r"[,/]", en):
        if s.strip():
            nghia[s.strip()].add(gt)

for s, gts in sorted(nghia.items()):
    if len(gts) > 1:
        print(s, "→", ", ".join(sorted(gts)))
# at → chez, à
# for → depuis, pendant, pour
# in → dans, en, à
# since → depuis, dès
# to → chez, en, à
```

![Chín nghĩa tiếng Anh trong bảng ứng với từ hai giới từ tiếng Pháp trở lên (đếm trên 72 dòng](/vault-assets/bv-34-parties-du-discours-prepositions-1-8c3f212d.webp)
*Hình 1. Chín nghĩa tiếng Anh trong bảng ứng với từ hai giới từ tiếng Pháp trở lên (đếm trên 72 dòng; số trong ngoặc là số giới từ).*

Tra "in = ?" sẽ ra ba đáp án, và tiêu chí chọn rõ nhất ở ví dụ. Mất ví dụ, bảng thành từ điển một-một, dù chính trang nguồn nhắc rằng giới từ "can't be translated literally" (Lingolia, n.d.). Spang-Hanssen (1963) gọi những giới từ nghĩa rất nhạt là *prépositions incolores*, "giới từ không màu"; nhóm này thường được hiểu là *à, de, en*, nghĩa phụ thuộc vào cấu trúc hơn là vào bản thân từ.

## 3. Phần mở đầu: *à, de, en*, *avant/devant* và *il y a*

**Giới từ đơn và cụm giới từ (R1)** → **đúng**. Cụm như *près de, à côté de* gọi là *locution prépositive*; Adler (2001) bàn về cách định nghĩa nhóm này. OQLF cho một tiêu chí dễ dùng: giới từ phải có bổ ngữ theo sau. *Il marche devant elle* dùng giới từ. *Il marche devant* không có bổ ngữ, nên *devant* ở đây là trạng từ (OQLF, n.d.-c). Tiêu chí này sẽ quay lại ở mục 5.

**Lặp *à, de, en* trước mỗi thành phần liệt kê (R2)** → **quy tắc đúng, ví dụ đặt sai chỗ**. OQLF xác nhận quy tắc, cho phép bỏ lặp khi các bổ ngữ tạo một khối nghĩa, và bắt buộc lặp sau *excepté, sauf* (OQLF, n.d.-g). Trang nguồn có hai ví dụ: *Elle a donné un mouchoir à Pierre et à Zoé* và *Il faut de l'eau, de la farine et du sel*. Chỉ ví dụ đầu là giới từ; *de l', de la, du* ở ví dụ sau là mạo từ bộ phận (article partitif), lặp theo quy tắc khác. Một ví dụ đúng chỗ: *Posez vos questions à l'agence ou au propriétaire.*

**Rút gọn *au, aux, du, des* (R3)** → **đúng**; bảng đủ có ở [bài về danh từ và mạo từ](/blog/parties-du-discours-noms-et-articles-tu-loai-danh-tu-va-mao-tu/).

***Avant* chỉ thời gian, *devant* chỉ không gian (R4)** → **đúng một phần**. TLFi xếp cho *avant* cả nghĩa không gian theo thứ tự trên một lộ trình: *la maison située juste avant le bois* (TLFi, n.d.-a). Dễ nhớ nhất là *devant* = "trước mặt", *avant* = "trước theo thứ tự" (*Tournez juste avant le pont*). Xem thêm Vandeloise (1998).

***À/a*, *sur/sûr* (R5)** → **đúng**: *Il a pris froid* / *Il est allé à Reims*.

***Il y a* = ago (R6)** → **đúng**. Ví dụ trên trang nguồn in nhầm *Il es parti*; câu đúng là *Il est parti il y a une heure*. Khuôn *il y a… que* và trục *depuis / pendant / pour* có ở [bài về giới từ tiếng Pháp](/blog/les-prepositions-gioi-tu/).

## 4. Bảng thời gian: *dès* không phải *depuis*, *jusque* không đứng một mình

***À* + giờ, tuổi, thời đại; *au printemps* (R7)** → **đúng**: *se lever à six heures*, *à l'âge de vingt ans* (Académie française, n.d.-a). Mùa dùng *en*, riêng mùa xuân là *au printemps* (Académie française, n.d.-b). Ví dụ *au XXème siècle* của nguồn nên viết *au XXe siècle* (OQLF, n.d.-a).

***En* + tháng, mùa (trừ xuân), năm (R8)** → **đúng**: *en février, en été* (Académie française, n.d.-b). Với năm, OQLF dùng *Les Jeux olympiques d'Atlanta ont eu lieu en 1996* (OQLF, n.d.-b).

***Dès* = "since… starting at a certain point and continuing until now" (R9)** → **sai**. Phần Usage của *dès* giống hệt dòng *depuis*. TLFi định nghĩa *dès* là mốc bắt đầu, "à partir de, aussitôt après", hay mang sắc thái sớm: *dès l'aube*, *dès le berceau* (TLFi, n.d.-b), không kéo dài tới hiện tại. *Dès 8 heures* là "ngay từ 8 giờ (trở đi)". Dịch thành "since" dễ dẫn tới câu sai *J'habite ici dès 2020*. Câu đúng là *J'habite ici depuis 2020*.

**Bảng 1.** *Dès*, *depuis* và *à partir de* (ví dụ tự viết)

| Giới từ | Nghĩa | Ví dụ |
| --- | --- | --- |
| *dès* | ngay từ (mốc bắt đầu, thường sớm) | *La boulangerie ouvre dès 6 heures.* |
| *depuis* | từ… đến nay; được (bao lâu) | *J'apprends le français depuis 2023.* |
| *à partir de* | kể từ (mốc trở đi, trung tính) | *Le tarif change à partir du 1er janvier.* |

***Jusque* = until (R10)** → **đúng một phần**. TLFi ghi ngay đầu mục từ rằng *jusque* không bao giờ đứng một mình, trừ trong tiếng Pháp vùng miền, mà luôn đi với giới từ khác hoặc trạng từ: *jusqu'à la nuit, jusque vers la plage, jusqu'ici* (TLFi, n.d.-d). Ví dụ *jusqu'en février* của nguồn có đủ *en*; chỉ cột French ghi *jusque* trơn.

***Depuis, pendant, dans* + khoảng thời gian (R11)** → **đúng**. Cách chọn thì đi kèm có ở [bài về giới từ](/blog/les-prepositions-gioi-tu/).

## 5. Bảng nơi chốn: 12 giới từ mất *de*, và *sur* không phải "over"

**12 mục ghi thiếu *de* hoặc *à* (R12)** → **lỗi hình thức**. Mười một mục nơi chốn (*à côté, à droite, à gauche, au-delà, au-dessous, au-dessus, en dehors, en face, hors, loin, près*) và *jusque* ghi ở dạng trơn. Ví dụ thì đủ chữ: *à côté de la voiture, au-delà des montagnes, loin de la gare, en face de chez moi* (Lingolia, n.d.), nên thiếu sót chỉ gây hại khi ví dụ bị bỏ.

TLFi xếp *près* là trạng từ, *près de* là locution prépositive; *près* đặt thẳng trước danh từ chỉ còn trong văn hành chính, pháp lý (*expert près les tribunaux*) hoặc lối nói cũ (TLFi, n.d.-f). Theo tiêu chí ở mục 3, *Il habite tout près* là trạng từ; có bổ ngữ thì phải thành *près de* (OQLF, n.d.-c). Giáo trình ghi luôn *de* trong ngoặc: « AU-DESSUS (de) », « À CÔTÉ (de) », « LOIN (de) » (Grégoire & Thiévenaz, 2013, tr. 46). Riêng *hors* đứng thẳng trước danh từ trong một số cụm cố định (*hors service, hors saison*) và thành *hors de* trong các trường hợp khác (*hors de la ville, hors de question*) (TLFi, n.d.-c).

**Bảng 2.** 12 mục ở dạng đầy đủ (ví dụ tự viết)

| Dạng đầy đủ | Không có bổ ngữ | Ví dụ |
| --- | --- | --- |
| *à côté de* | *à côté* | *La pharmacie est à côté de la banque.* |
| *à droite de* / *à gauche de* | *à droite* / *à gauche* | *Le café est à droite de la poste.* |
| *au-delà de* | *au-delà* | *Le village est au-delà du fleuve.* |
| *au-dessous de* | *au-dessous* | *Il fait cinq degrés au-dessous de zéro.* |
| *au-dessus de* | *au-dessus* | *L'avion vole au-dessus de la ville.* |
| *en dehors de* | *dehors* | *Le marché est en dehors du centre.* |
| *en face de* | *en face* | *L'arrêt de bus est en face de l'école.* |
| *hors de*; *hors* + cụm cố định | *dehors* | *L'ascenseur est hors service.* |
| *loin de* | *loin* | *Mon bureau est loin du métro.* |
| *près de* | *près* | *L'hôtel est près de la plage.* |
| *jusqu'à, jusqu'en* | không có | *Le musée est ouvert jusqu'à 18 heures.* |

Tiếng Việt nói *ở gần* và *ở gần nhà ga* mà không cần từ nối như *de*. Có thể vì vậy người Việt dễ bỏ *de*, nhưng đây chỉ là phỏng đoán.

***Sur* = over (R13)** → **sai nghĩa**. Ví dụ của chính nguồn, *sur la tête*, là "trên đầu", có tiếp xúc, như chiếc mũ. Giáo trình tách rõ: *sur* đi với bề mặt, còn *au-dessus (de)* là ở mức cao hơn: *Nous volons au-dessus de l'Atlantique* (Grégoire & Thiévenaz, 2013, tr. 46). "Over" theo nghĩa không chạm là *au-dessus de*.

***Vers* = near, ví dụ *Versailles se trouve vers Paris* (R14)** → **đúng một phần**. TLFi có nghĩa "du côté de, aux environs de" khi không có chuyển động, bên cạnh nghĩa chỉ hướng và giờ ước chừng (*vers le soir*) (TLFi, n.d.-g). Nhưng để nói Versailles ở gần Paris, giáo trình dùng *Versailles est près de Paris* (Grégoire & Thiévenaz, 2013, tr. 46). Chưa có dữ liệu ngữ liệu để chấm câu dùng *vers*, nên khi nói vị trí, *près de* an toàn hơn.

***Sous* "directly under", *au-dessous* "not immediately beneath" (R15)** → **đúng một phần**. Giáo trình ghi *sous* cũng có thể mang nghĩa *au-dessous de* (Grégoire & Thiévenaz, 2013, tr. 46), nên ranh giới "trực tiếp / không trực tiếp" là quá cứng. Chưa tìm được nguồn chuẩn cho ranh giới này; Vandeloise (1986) là chỗ nên đọc tiếp.

***À* + nước giống đực, *en* + nước giống cái (R16)** → **đúng một phần**. Nước giống đực bắt đầu bằng nguyên âm cũng dùng *en* (*en Iran*); *au* chỉ dành cho nước giống đực bắt đầu bằng phụ âm (*au Vietnam*) (OQLF, n.d.-e). Bảng đầy đủ có ở [bài về giới từ](/blog/les-prepositions-gioi-tu/).

***Dans* + phương tiện (R17)** → **đúng một phần, thiếu đối lập**. Bảng có cả *dans le train* và *en train* mà không nói khác nhau ở đâu. Giáo trình avancé phân biệt: *en* + danh từ không mạo từ cho nghĩa chung, *dans* + danh từ có từ hạn định cho nơi cụ thể (Boularès & Frérot, 1997). Suy ra cho phương tiện (chưa có nguồn riêng): *aller à Lyon en train* nói cách đi, còn *Je suis dans le train* (Grégoire & Thiévenaz, 2013, tr. 46) nói vị trí trong một chuyến tàu.

***Chez* + người, + nơi làm việc của người làm nghề (R18)** → **đúng**. OQLF ghi *aller chez le boucher*; *aller au coiffeur, au médecin* bị phần lớn nhà ngữ pháp xem là khẩu ngữ thân mật (OQLF, n.d.-d). Bảng thiếu nhóm phương tiện truyền thông: *sur Internet* nhưng *à la radio* (Grégoire & Thiévenaz, 2013, tr. 46).

## 6. Bảng "khác": "material", "except bicycle" và *entre*

***À* = material, purpose (R19)** → **sai nhãn "material"**. Académie française mô tả *à* chỉ thành phần đặc trưng (*un gâteau au chocolat*) và công dụng (*une tasse à thé, une machine à coudre*) (Académie française, n.d.-a). Giáo trình avancé cũng tách *tarte aux fraises* (thành phần) khỏi *tasse à thé* (công dụng) (Boularès & Frérot, 1997). Chất liệu dùng *en*, có *de* cạnh tranh: *une table en marbre* (Académie française, n.d.-b), *une bague en or* (Boularès & Frérot, 1997). Ví dụ *le gâteau au chocolat* của nguồn là thành phần, nên chỉ cần bỏ chữ "material".

***À* + đi bộ, xe đạp; *en* + phương tiện "except bicycle" (R20)** → **đúng một phần**. Académie française ghi ngoại lệ là *à bicyclette* và *à moto* (Académie française, n.d.-b), không chỉ xe đạp. OQLF cho tiêu chí: *à* khi người đi ngồi lên trên (*à cheval*), *en* khi ngồi bên trong (*en train*); với *vélo, moto, skis*, ngày nay dùng cả hai, dù một số sách phê phán *en* (OQLF, n.d.-f). *À vélo* là chuẩn, *en vélo* phổ biến và được chấp nhận.

***Entre* chỉ "giữa hai người hoặc vật được nêu" (R21)** → **sai (quá hẹp)**. Ví dụ của chính nguồn là *entre les arbres*. Académie française ghi *entre* cho quan hệ trong một nhóm (*Entre amis, pas de cérémonie*) và nghĩa "trong số" (*plusieurs d'entre nous*) (Académie française, n.d.-c), nên quy tắc "*entre* cho hai, *parmi* cho ba trở lên" không đứng vững.

***Par*: phương tiện, tác nhân bị động, phân phối (R22)** → **đúng**: *envoyer par avion*, *Ce tableau a été peint par mon père*, *deux fois par semaine*; thêm *commencer par, finir par* (Boularès & Frérot, 1997). Xem thêm [bài về thể bị động](/blog/la-voix-passive-the-bi-dong/).

***Pour*: lý do, mục đích, người nhận, tán thành (R23)** → **đúng**. Giáo trình ghi lý do (*fermé pour travaux*), mục đích, thời gian dự định (Boularès & Frérot, 1997); nghĩa tán thành có trong TLFi: *être pour qqn*, "être en sa faveur" (TLFi, n.d.-e).

***Avec, contre, d'après, de, excepté/sauf, grâce à, malgré, parmi, sans, selon* (R24)** → **đúng**. Chỉ cần ghi thêm: sau *excepté, sauf* phải lặp lại giới từ (OQLF, n.d.-g).

Bảng còn thiếu ba nhóm hay gặp: *à* chỉ người nhận (*donner une bague à sa femme*; Académie française, n.d.-a), *sur* với nghĩa "về" (*un sondage sur le logement*), và các cụm như *à cause de, afin de, au lieu de*.

## 7. Thử bảng trên 12 câu mẫu

Bảng giúp được bao nhiêu khi bạn tự viết? Thử với 12 câu B1 tự viết về nhà ở và đi lại trong thành phố lớn:

1. *J'habite à Hanoï depuis 2019, dans un petit appartement près de la gare.*
2. *Le matin, je vais au bureau à vélo, mais en hiver je prends le bus.*
3. *Pendant les heures de pointe, il faut parfois une heure pour traverser le pont.*
4. *À cause des embouteillages, beaucoup de familles s'installent loin du centre.*
5. *Avant de signer un bail, demandez conseil à l'agence ou au propriétaire.*
6. *Il est difficile de trouver un logement dans un quartier agréable à vivre sans passer par une agence.*
7. *Selon un sondage récent sur le logement, les habitants veulent plus de parcs.*
8. *On en parle beaucoup sur les réseaux sociaux.*
9. *La ville pourrait commencer par élargir les trottoirs afin d'aider les piétons à se déplacer.*
10. *Grâce à ces travaux, les enfants pourraient aller à l'école à pied, malgré la chaleur en été.*
11. *Si je gagnais au loto, je donnerais une partie de l'argent à ma famille.*
12. *Je voyagerais aussi en France pendant deux mois pour découvrir la culture.*

Tiêu chí đặt trước khi đếm. **Tra được**: bảng có đúng nghĩa và đủ hình thức. **Một phần**: có nghĩa nhưng thiếu chữ hoặc điều kiện (có *avant*, không có *avant de* + nguyên thể). **Không có**: bảng không có nghĩa này. Không tính *de* mạo từ, *de* trong từ chỉ lượng (*beaucoup de*) và *en* đại từ.

Kết quả: 36 lượt, 17 tra được, 7 một phần, 12 không có. Con số phụ thuộc vào cách chọn câu; đáng xem hơn là nhóm nào rơi vào nhãn nào. Hình 2 chia hai nhóm: **quan hệ cụ thể** (giới từ tự mang nghĩa thời gian, nơi chốn, phương tiện: *à Hanoï, en hiver*) và **giới từ ngữ pháp** (do động từ, tính từ hay cụm cố định đòi hỏi: *difficile de, aider à*).

![Phép thử bảng 72 dòng trên 36 lượt dùng giới từ trong 12 câu mẫu tự viết](/vault-assets/bv-34-parties-du-discours-prepositions-2-63a3fe64.webp)
*Hình 2. Phép thử bảng 72 dòng trên 36 lượt dùng giới từ trong 12 câu mẫu tự viết. Xanh: quan hệ cụ thể; cam: giới từ ngữ pháp.*

Cả 17 lượt tra được đều là quan hệ cụ thể: thành phố, nước, mùa, thời gian, toà nhà, phương tiện, cùng *grâce à, malgré, selon*. Trong 7 lượt một phần, hai lượt mất *de* (*près de la gare, loin du centre*), năm lượt có giới từ trong bảng nhưng khác cấu trúc (*pour, avant de, sans* + nguyên thể; *passer par une agence*). Cả 12 lượt không có đều là giới từ ngữ pháp: *à* chỉ người nhận (*à ma famille*), động từ hoặc tính từ + giới từ + nguyên thể (*difficile de trouver, aider à*), *gagner au loto*, *sur* = về, *à cause de*, *afin de*.

Trang nguồn cũng khuyên đúng như vậy: tra từ điển, đọc nhiều, học thuộc các cụm giới từ quan trọng (Lingolia, n.d.). Assiakh (2021) thấy lỗi giới từ và locution prépositive của người học tiếng Pháp ở Algeria có cả loại do tiếng mẹ đẻ chen vào (interlingual) lẫn loại phát sinh trong chính tiếng Pháp (intralingual). Phép thử 12 câu chỉ để minh hoạ, không cho biết tỉ lệ lỗi ở người học Việt Nam.

## 8. Kết luận: chép bảng ngữ pháp mà không mất ngữ pháp

Chính cột ví dụ để lộ hai lỗi nghĩa: *sur la tête* không phải "over", *entre les arbres* không phải "giữa hai". Bảng phủ tốt quan hệ cụ thể nhưng không thay được việc học giới từ đi theo động từ, tính từ và cụm cố định.

**Bảng 3.** Tổng hợp 24 quy tắc theo mức

| Mức | Quy tắc |
| --- | --- |
| Đúng (11) | định nghĩa giới từ (R1); *au, aux, du, des* (R3); *à/a, sur/sûr* (R5); *il y a* (R6); *à* + giờ, tuổi (R7); *en* + tháng, mùa, năm (R8); *depuis, pendant, dans* (R11); *chez* (R18); *par* (R22); *pour* (R23); mười giới từ còn lại (R24) |
| Đúng một phần (7) | *avant/devant* (R4); *jusque* (R10); *vers* (R14); *sous/au-dessous* (R15); *à/en* + tên nước (R16); *dans* + phương tiện (R17); *à/en* + phương tiện, "except bicycle" (R20) |
| Sai (4) | *dès* (R9); *sur* = over (R13); *à* = material (R19); *entre* = giữa hai (R21) |
| Lỗi hình thức (2) | ví dụ lặp *à, de, en* (R2); mười hai mục thiếu *de/à* (R12) |

Ba nguyên tắc khi chép bảng ngữ pháp:

1. **Không bỏ cột ví dụ**, vì ví dụ chứa hình thức mà các cột khác không ghi (*de*, *à*, mạo từ).
2. **Ghi giới từ ở dạng đầy đủ**: *près de*, *jusqu'à*, *hors de*.
3. **Thay cột dịch tiếng Anh bằng cột điều kiện dùng** khi nhiều giới từ chung một nghĩa.

**Bảng 4.** Mẫu bảng 4 cột (6 dòng điền sẵn, ví dụ tự viết)

| Giới từ đầy đủ | Nghĩa | Điều kiện dùng | Ví dụ |
| --- | --- | --- | --- |
| *près de* | gần | có bổ ngữ; không có thì *près* | *près de la plage* |
| *dès* | ngay từ | mốc bắt đầu; không thay *depuis* | *dès 6 heures* |
| *sur* / *au-dessus de* | trên / phía trên | chạm bề mặt / không chạm | *sur la table* / *au-dessus de la ville* |
| *à* / *en* + phương tiện | bằng | cưỡi lên / ngồi trong; *à vélo*, *en vélo* đều dùng | *à moto*, *en train* |
| *à* + người nhận | cho | sau *donner, demander, écrire* | *Il écrit à sa sœur.* |
| *entre* | giữa, trong số | hai hay nhiều | *entre les arbres* |

Các bài cùng nhóm: [danh từ và mạo từ](/blog/parties-du-discours-noms-et-articles-tu-loai-danh-tu-va-mao-tu/), [đại từ và từ hạn định](/blog/parties-du-discours-pronoms-et-determinants-tu-loai-dai-tu-va-tu-han-dinh/) và [tính từ và trạng từ](/blog/parties-du-discours-adjectifs-et-adverbes-tu-loai-tinh-tu-va-trang-tu/). Giới từ theo cấu trúc có ở [bài về giới từ](/blog/les-prepositions-gioi-tu/); cách thay cụm giới từ bằng *y* và *en* có ở [bài về *y* và *en*](/blog/les-pronoms-personnels-y-et-en-dai-tu-nhan-xung-y-va-en/).

## Tài liệu tham khảo

Académie française. (n.d.-a). À, préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9A0004

Académie française. (n.d.-b). En [I], préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9E1238

Académie française. (n.d.-c). Entre [I], préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9E1924

Adler, S. (2001). Les locutions prépositives : questions de méthodologie et de définition. *Travaux de linguistique, 42–43*(1), 157–170. https://doi.org/10.3917/tl.042.157

Assiakh, S. (2021). Constructions prépositionnelles et usage des prépositions chez les apprenants algériens : approches linguistique et contrastive. *Multilinguales, 16*. https://doi.org/10.4000/multilinguales.6557

Boularès, M., & Frérot, J.-L. (1997). *Grammaire progressive du français: Niveau avancé*. CLE International.

Grégoire, M., & Thiévenaz, O. (2013). *Grammaire progressive du français: Niveau intermédiaire* (3e éd.). CLE International.

Lingolia. (n.d.). *Prepositions in French*. Retrieved December 24, 2026, from https://francais.lingolia.com/en/grammar/prepositions (bản lưu 18/02/2025: https://web.archive.org/web/20250218095854/https://francais.lingolia.com/en/grammar/prepositions)

Office québécois de la langue française. (n.d.-a). *Abréviation de l'adjectif ordinal*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24271/les-abreviations-et-les-symboles/les-abreviations/cas-particuliers-dabreviations/abreviation-de-ladjectif-numeral-ordinal

Office québécois de la langue française. (n.d.-b). *Écriture des années*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21606/la-typographie/nombres/ecriture-des-annees

Office québécois de la langue française. (n.d.-c). *La préposition et le groupe prépositionnel : mode d'emploi*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24327/la-grammaire/la-grammaire-actuelle/les-classes-de-mots-et-les-groupes/la-preposition-et-le-groupe-prepositionnel

Office québécois de la langue française. (n.d.-d). *Prépositions à employer après le verbe aller*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/22018/la-syntaxe/les-prepositions/preposition-apres-un-verbe/prepositions-a-employer-apres-le-verbe-aller

Office québécois de la langue française. (n.d.-e). *Les prépositions devant un nom de pays*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23897/la-syntaxe/les-prepositions/preposition-devant-un-nom/les-prepositions-devant-un-nom-de-pays

Office québécois de la langue française. (n.d.-f). *Les prépositions introduisant un moyen de transport*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24306/la-syntaxe/les-prepositions/preposition-devant-un-nom/les-prepositions-introduisant-un-moyen-de-transport

Office québécois de la langue française. (n.d.-g). *Répétition des prépositions : obligatoire, facultative ou omise?* Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21101/la-syntaxe/les-prepositions/preposition-devant-un-nom/repetition-des-prepositions-obligatoire-facultative-ou-omise

Spang-Hanssen, E. (1963). *Les prépositions incolores du français moderne*. G.E.C. Gad.

Trésor de la langue française informatisé. (n.d.-a). Avant, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/avant/préposition

Trésor de la langue française informatisé. (n.d.-b). Dès. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/dès

Trésor de la langue française informatisé. (n.d.-c). Hors. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/hors

Trésor de la langue française informatisé. (n.d.-d). Jusque, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/jusque/préposition

Trésor de la langue française informatisé. (n.d.-e). Pour. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/pour

Trésor de la langue française informatisé. (n.d.-f). Près. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/près

Trésor de la langue française informatisé. (n.d.-g). Vers, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/vers/préposition

Vandeloise, C. (1986). *L'espace en français: Sémantique des prépositions spatiales*. Seuil.

Vandeloise, C. (1998). Les domaines des prépositions *avant/après*. *Verbum, 20*(4), 383–394. https://doi.org/10.3406/verbu.1998.1593
