---
title: 'Tế bào động vật và thực vật: đọc đúng hình sơ đồ, dựng mô hình tương tác'
type: article
tags:
  - article
  - biology
  - cell-biology
  - biology-education
  - scientific-visualization
section: Sinh học
folder: Sinh học / Kiến thức chung
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - Mô hình tế bào tương tác.md
url: /blog/mo-hinh-te-bao-tuong-tac/
topic: biology
updated: '2026-12-09'
date: '2026-12-09'
status: draft
translationUrl: /en/blog/mo-hinh-te-bao-tuong-tac/
translationTitle: >-
  Animal and Plant Cells: Reading Diagrams Correctly, Building an Interactive
  Model
description: >-
  So sánh tế bào động vật và thực vật theo bằng chứng hiển vi, những gì hình sơ
  đồ bỏ qua, và cách dựng mô hình tế bào tương tác giúp học sinh nhớ lâu.
isIndex: false
---
Tế bào động vật và tế bào thực vật đều là tế bào nhân thực. Những khác biệt quen thuộc như thành cellulose, lục lạp, không bào trung tâm và trung thể chỉ đúng ở mức "thường gặp", và vài nhãn rút gọn trên hình sơ đồ cần thêm điều kiện. Chẳng hạn, ribosome ti thể người có 80 protein, 36 trong số đó chỉ có ở ti thể (Amunts et al., 2015), và trung tử có mặt ở mọi nhóm sinh vật nhân thực lớn, chỉ mất ở một số dòng như thực vật có hoa (Carvalho-Santos et al., 2011). Dưới đây, hình sơ đồ được đặt cạnh dữ liệu kính hiển vi điện tử 4 nm/voxel và cryo-ET để thấy hình đã lược đi những gì. Phần sau chỉ cách dựng một mô hình tế bào tương tác (SVG + JSON) theo các nguyên lý như retrieval practice và segmenting. Bài dành cho học sinh chuyên sinh, sinh viên năm nhất và giáo viên muốn làm học liệu số; cuối bài có code Python để tự đo hiệu quả bằng normalized gain.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- So sánh động vật – thực vật nên ghi kèm điều kiện: "thực vật có hoa không có trung tử", không phải "chỉ động vật có trung thể".
- Hình sơ đồ là một lập luận về "ai làm gì", không phải ảnh chụp: nó bỏ mật độ phân tử, tính động và tỉ lệ thật.
- Từ ribosome (20–30 nm) đến tế bào (khoảng 30 µm) chênh nhau khoảng ba bậc độ lớn; một thanh tỉ lệ log giúp người học thấy điều đó.
- Chế độ "ẩn nhãn" chỉ có tác dụng tự kiểm tra khi tooltip và danh sách cũng không lộ tên.

</div>

## 1. Mô hình tế bào tương tác là gì và được dựng thế nào

Mô hình tế bào tương tác là một hình sơ đồ tế bào mà người học bấm được: rê chuột vào một bào quan để thấy tên, bấm để mở mặt cắt chi tiết, đọc mô tả cấu tạo và chức năng, rồi theo liên kết sang bài học đầy đủ. Khác với hình in trong sách, mô hình này tách **hình** khỏi **nội dung chữ**, nên có thể sửa một nhãn mà không phải vẽ lại hình.

Cách dựng đơn giản nhất gồm ba lớp. Lớp hình là các file SVG; mỗi phần bấm được mang thuộc tính `data-part="<khoá>"`, và nhóm nhãn chữ mang thuộc tính `data-labels` để có thể ẩn cùng lúc. Lớp nội dung là một file `data.json`: mỗi "view" (toàn tế bào hoặc một mặt cắt) có danh sách thành phần, mỗi thành phần có tên tiếng Việt, tên tiếng Anh, 1–3 dòng mô tả, khoá `open` trỏ tới mặt cắt cần mở và khoá `note` trỏ tới bài học nguồn. Lớp điều khiển là một đoạn JavaScript dựng tab, thanh đường dẫn (breadcrumb), tooltip khi rê chuột, panel mô tả, danh sách chip và nút ẩn nhãn.

```mermaid
flowchart TB
    A["SVG: hình, mỗi phần có data-part"] --> C["Engine JavaScript"]
    B["data.json: tên, mô tả, mặt cắt, link"] --> C
    C --> D["Tab động vật / thực vật"]
    C --> E["Tooltip, panel, chip"]
    C --> F["Mặt cắt và breadcrumb"]
```

Một mô hình mẫu theo kiến trúc này có quy mô như sau.

| Thành phần | Số lượng |
|---|---|
| View (2 view tổng thể + 13 mặt cắt) | 15 |
| Thành phần bấm được | 135 (mỗi view tổng thể 13) |
| Dòng mô tả | 257 |
| Liên kết "mở mặt cắt" | 28 |
| File SVG | 15 |

*Bảng 1. Quy mô một mô hình tế bào tương tác mẫu, đếm từ `data.json` và thư mục SVG.*

Tách nội dung ra JSON có một cái lợi rất thực tế: máy kiểm tra được. Đoạn Python dưới đây đếm view, thành phần, dòng mô tả và tìm các liên kết "mở mặt cắt" trỏ tới một view chưa tồn tại, loại lỗi dễ gặp khi mô hình lớn dần.

```python
import json

# Một file data.json thu nhỏ: 2 view, mỗi thành phần có tên, mô tả, mặt cắt (nếu có)
data = json.loads("""
{"start": "dong-vat",
 "views": {
  "dong-vat": {"title": "Tế bào động vật", "parts": {
     "nhan":  {"name": "Nhân tế bào", "en": "Nucleus", "desc": ["Màng kép có lỗ nhân.", "Chứa DNA."], "open": "nhan"},
     "ti-the": {"name": "Ti thể", "en": "Mitochondrion", "desc": ["Màng kép, màng trong gấp nếp."], "open": "ti-the"},
     "mang":  {"name": "Màng sinh chất", "en": "Plasma membrane", "desc": ["Lớp kép phospholipid."]}}},
  "nhan": {"title": "Mặt cắt nhân", "parts": {
     "lo-nhan": {"name": "Lỗ nhân", "en": "Nuclear pore", "desc": ["Kiểm soát trao đổi chất giữa nhân và tế bào chất."]}}}
 }}
""")

views = data["views"]
parts = [(v, k, p) for v, view in views.items() for k, p in view["parts"].items()]
print("Số view:", len(views))
print("Số thành phần:", len(parts))
print("Số dòng mô tả:", sum(len(p.get("desc", [])) for _, _, p in parts))
print("Liên kết mở mặt cắt:", sum(1 for _, _, p in parts if "open" in p))
# Kiểm tra: mọi khoá "open" phải trỏ tới một view có thật
missing = [(v, k, p["open"]) for v, k, p in parts if "open" in p and p["open"] not in views]
print("Mặt cắt chưa có:", missing)
```

Kết quả: 2 view, 4 thành phần, 5 dòng mô tả, 2 liên kết mở mặt cắt, và một lỗi được bắt: `('dong-vat', 'ti-the', 'ti-the')`, tức nút "mở mặt cắt ti thể" chưa có view đích. Trên một mô hình thật, có thêm vài lỗi cấu trúc đáng chạy kiểm tra định kỳ: khoá `data-part` trong SVG không có trong JSON (bấm vào không hiện gì), khoá trong JSON không có trong SVG (mô tả không bao giờ hiện), và liên kết `note` trỏ tới mục đã đổi tên. Cả ba có thể bắt bằng cùng kiểu so khớp tập khoá như trên.

Kiểm tra cấu trúc bằng máy là phần dễ. Phần khó hơn là kiểm tra **nội dung** của 257 dòng mô tả, việc của mục 2.

## 2. So sánh tế bào động vật và thực vật, và những nhãn cần viết chính xác

### 2.1. Bảng so sánh có điều kiện

Hai tế bào cùng có nhân bao bởi màng kép, lưới nội chất, bộ máy Golgi, ti thể, peroxisome, ribosome, màng sinh chất và khung xương tế bào. Nội dung chi tiết từng bào quan có trong bài [Tế bào chất, bào quan và nhân tế bào](/blog/te-bao-chat-bao-quan-va-nhan-te-bao/); cấu trúc màng ở [Màng tế bào và trao đổi chất qua màng](/blog/mang-te-bao-va-trao-doi-chat-qua-mang/). Bảng dưới đây chỉ ghi các điểm khác nhau, kèm điều kiện cần nói.

| Đặc điểm | Tế bào động vật | Tế bào thực vật | Điều kiện nên ghi |
|---|---|---|---|
| Thành tế bào cellulose | Không | Có | – |
| Lục lạp | Không | Có ở tế bào quang hợp | Không phải tế bào thực vật nào cũng quang hợp |
| Không bào trung tâm lớn | Thường không | Thường có ở tế bào trưởng thành | – |
| Trung tử, thể nền | Có | Không có ở thực vật có hoa | Trung tử có ở mọi nhóm nhân thực lớn (Carvalho-Santos et al., 2011) |
| Lysosome điển hình | Có | Thường không vẽ như ở động vật | Chức năng phân giải thường được gán cho không bào |
| Khung xương tế bào | Có | **Có** | Hay bị bỏ khỏi hình thực vật |

*Bảng 2. So sánh tế bào động vật và tế bào thực vật, kèm điều kiện nên ghi trong nhãn.*

### 2.2. Những nhãn rút gọn cần viết chính xác hơn

Một nhãn trên hình chỉ có chỗ cho một dòng, nên dễ bị rút gọn đến mức sai. Bảng dưới đây là các cách nói rút gọn dễ xuất hiện trong hình sơ đồ, và cách viết theo bằng chứng.

| Cách nói rút gọn | Cách viết chính xác hơn | Nguồn |
|---|---|---|
| "Ribosome ti thể là 70S như vi khuẩn" | Ribosome ti thể khác nhau giữa các nhóm sinh vật; ở người chúng khác xa ribosome vi khuẩn, có 80 protein, 36 protein riêng của ti thể | Amunts et al. (2015) |
| "Màng nhân không tự hàn gắn" | Màng nhân có thể rách trong kì trung gian khi tế bào chui qua chỗ hẹp và được sửa nhờ ESCRT III | Raab et al. (2016) |
| "Người và linh trưởng không có urate oxidase" | Hoạt tính urate oxidase mất ở nhóm hominoid (người và các loài vượn) | Oda et al. (2002) |
| "Trung thể chỉ có ở tế bào động vật" | Trung tử/thể nền có ở mọi nhóm nhân thực lớn; mất ở thực vật có hoa, một số nấm và amip | Carvalho-Santos et al. (2011) |
| "DNA ti thể, lục lạp là DNA trần, dạng vòng" | DNA ti thể động vật có vú đóng gói trong nucleoid khoảng 100 nm; DNA lục lạp trong tế bào phần lớn không ở dạng vòng cỡ bộ gen | Kukat et al. (2011); Bendich (2004) |
| "Lưới hạt gần nhân, lưới trơn xa nhân" | ER là một hệ màng liên tục với miền tấm và miền ống; ER ngoại vi chủ yếu là ma trận ống dày đặc, chuyển động nhanh | Shibata et al. (2006); Nixon-Abell et al. (2016) |

*Bảng 3. Cách nói rút gọn và cách viết theo bằng chứng.*

**Ribosome ti thể.** Câu "70S như vi khuẩn" xuất phát từ thuyết nội cộng sinh: ti thể có nguồn gốc vi khuẩn nên ribosome của nó được hình dung giống ribosome vi khuẩn. Cấu trúc cryo-EM ở độ phân giải 3,5 Å của ribosome ti thể người cho thấy một bộ máy "khác biệt mạnh" (highly divergent): 80 protein liên kết chặt, 36 protein chỉ có ở ti thể, ba phân tử rRNA, và nhiều cầu nối giữa hai tiểu phần không thấy ở vi khuẩn (Amunts et al., 2015). Bộ máy này chỉ tổng hợp 13 protein, tất cả thuộc các phức hệ phosphoryl hoá oxy hoá. Nghiên cứu này nói về ribosome ti thể người; với bào quan khác hay loài khác, nhãn nên ghi đúng đối tượng đã được đo thay vì một hệ số lắng chung cho mọi "ribosome bào quan".

**Màng nhân.** Lớp màng kép này thường chỉ tan tạm thời trong nguyên phân. Raab et al. (2016) thấy nó còn mở ra với tần suất cao ở tế bào động vật có vú đang di chuyển trong kì trung gian, khi nhân bị ép biến dạng qua khe hẹp: protein trong nhân rò ra, protein tế bào chất lọt vào, và chỗ rách được sửa nhanh nhờ cơ chế phụ thuộc ESCRT. Các lần rách trùng với đứt gãy DNA mạch kép, nên tế bào chỉ sống sót tốt khi cả bộ máy sửa màng nhân lẫn sửa DNA hoạt động hiệu quả. Câu "không tự hàn gắn" vì vậy nên bỏ.

**Urate oxidase trong peroxisome.** Oda et al. (2002) so sánh trình tự gen urate oxidase (Uox) ở nhiều loài linh trưởng. Ở nhánh người và vượn lớn, gen bị bất hoạt bởi một đột biến vô nghĩa ở exon 2; ở dòng vượn gibbon, gen bị bất hoạt bởi một đột biến độc lập khác. Các linh trưởng khác vẫn mang gen Uox hoạt động, nên "người và linh trưởng" là phạm vi quá rộng; nhãn đúng là "hominoid".

**Trung thể và trung tử.** Trung tử và thể nền (centriole/basal body) là bào quan hình trụ làm từ vi ống, tạo nên trung thể, lông và roi; chúng là cấu trúc tổ tiên, có ở mọi nhóm nhân thực lớn (Carvalho-Santos et al., 2011). Trong toàn văn, nhóm tác giả nêu thực vật hạt kín (Angiosperms) là ví dụ của các loài đã mất hẳn trung tử và lông, cùng một số nấm và amip. Không phải mọi thực vật đều như vậy: tế bào sinh tinh trùng có roi ở dương xỉ vẫn tạo thể nền mới từ đầu (de novo), với số lượng và thời điểm được kiểm soát chặt (Carvalho-Santos et al., 2011). Vì vậy câu đúng là "tế bào thực vật có hoa không có trung tử", và tế bào thực vật có hoa vẫn phân bào bình thường mà không cần trung tử.

**DNA của ti thể và lục lạp.** Hai chữ "trần" và "vòng" đều cần điều kiện. DNA ti thể không có histone, nhưng không trần trụi trong chất nền: ở động vật có vú, nó nằm trong nucleoid có kích thước khá đồng đều, khoảng 100 nm, trung bình chứa khoảng 1,4 phân tử mtDNA, đóng gói cùng protein TFAM (Kukat et al., 2011). Với lục lạp, Bendich (2004) lập luận rằng chỉ một phần nhỏ DNA thu từ lục lạp ở dạng vòng cỡ bộ gen; phần lớn là các cấu trúc phân nhánh, nhiều bộ gen, và ở ngô dạng thẳng là phổ biến nhất. Theo tác giả, hình ảnh "nhiễm sắc thể vòng" chủ yếu đến từ bản đồ gen, mà bản đồ thì không phân biệt được vòng hay thẳng. Đây là quan điểm của một bài tiểu luận, nên nhãn an toàn là: "DNA không có histone, đóng gói trong nucleoid; bản đồ gen có dạng vòng".

**Lưới nội chất.** Chia "hạt gần nhân, trơn xa nhân" là cách vẽ dễ hiểu, nhưng ER là một hệ màng liên tục; các tấm phẳng thường mang ribosome, các ống thường trơn (Shibata et al., 2006). Ảnh hiển vi siêu phân giải với độ phân giải thời gian cao cho thấy nhiều cấu trúc ở ngoại vi trông như "tấm" thực ra là ma trận ống rất dày, chuyển động nhanh (Nixon-Abell et al., 2016). Nhãn có thể giữ, nhưng nên thêm một dòng: "hạt và trơn là hai miền của cùng một hệ màng".

### 2.3. Điểm giống nhau dễ bị bỏ sót: khung xương tế bào ở thực vật

Hình sơ đồ thường vẽ khung xương tế bào trong tế bào động vật và bỏ khỏi tế bào thực vật, vì hình thực vật đã chật với thành tế bào, lục lạp và không bào. Người học dễ suy ra rằng tế bào thực vật không có khung xương. Thực tế ngược lại: trong tế bào lá *Nicotiana clevelandii*, các chồng Golgi di chuyển nhanh dọc mạng lưới ER vỏ, bám theo các bó actin có hình dạng trùng khớp với mạng ER, và chuyển động dừng lại khi dùng chất ức chế actin (Boevink et al., 1998). Golgi thực vật vì vậy không phải một khối cố định gần nhân như hình động vật, mà là nhiều chồng nhỏ di động. Một mô hình tương tác nên thêm view khung xương vào tab thực vật, ít nhất là các bó actin.

### 2.4. Con số trong nhãn cần có nguồn

Nhãn bào quan hay kèm những con số như bề rộng xoang quanh nhân, phần trăm protein của màng trong ti thể, hay mức tăng diện tích nhờ mào. Con số tạo cảm giác chính xác, nhưng nếu không truy được nguồn thì người học không biết nó đúng cho loại tế bào nào, đo bằng phương pháp gì. Quy tắc thực tế: mỗi con số trong `data.json` có một trường nguồn đi kèm; số nào không tìm được nguồn thì bỏ. Những số có nguồn tốt, như vi ống có đường kính 25 nm (Choi et al., 2009) hay ribosome đường kính 20–30 nm (National Institute of General Medical Sciences [NIGMS], 2021), có thể dùng để dựng thanh tỉ lệ ở mục 3.

## 3. Hình sơ đồ tế bào đơn giản hoá những gì

Sửa nhãn là việc của chữ. Phần còn lại là chính hình vẽ: một hình sơ đồ tế bào đơn giản hoá theo ít nhất năm chiều.

**Số lượng.** View động vật trong mô hình mẫu ở Bảng 1 vẽ 3 ti thể, 2 peroxisome, 10 lysosome và khoảng 20 ribosome tự do. Dữ liệu thật ở một thang khác hẳn: Heinrich et al. (2021) chụp toàn bộ tế bào bằng FIB-SEM ở độ phân giải gần đẳng hướng 4 nm/voxel, chú thích tới 35 lớp bào quan và cấu trúc, từ ER đến vi ống và ribosome, rồi huấn luyện mô hình học sâu để phân đoạn tự động. Kết quả cho phép đo trực tiếp các chỉ số trước đây không đo được, như tương tác không gian giữa các bào quan, và được chia sẻ mở qua kho OpenOrganelle. Đặt hình sơ đồ cạnh một khối dữ liệu như vậy, người học thấy ngay rằng "3 ti thể" là ký hiệu, không phải con số.

**Hình dạng và tính động.** Ti thể thường được vẽ như hạt đậu đứng yên. Ở nhiều loại tế bào, chúng là một mạng lưới phân nhánh, liên tục hợp nhất và phân chia, và hình dạng thay đổi theo nhu cầu năng lượng của tế bào (Friedman & Nunnari, 2014). ER ngoại vi chuyển động nhanh đến mức ảnh chụp thời gian dài làm các ống dày đặc trông như tấm (Nixon-Abell et al., 2016). Golgi thực vật chạy trên đường ray actin (Boevink et al., 1998). Hình tĩnh không thể hiện được những điều này, và Iwasa (2010) nêu đúng giới hạn đó: hình mô hình thường khó truyền đạt chuyển động, cấu trúc và vị trí của phân tử.

**Mật độ phân tử.** Tế bào chất trên hình là nền trơn một màu. Trong tế bào thật, môi trường nội bào chật kín đại phân tử, và sự chật chội này (macromolecular crowding) gây ra những hiệu ứng lớn đến bất ngờ lên cả tốc độ lẫn cân bằng của các tương tác giữa đại phân tử (Ellis, 2001). Ellis còn lưu ý rằng phần lớn các phản ứng này lại được nghiên cứu ngoài tế bào, trong dung dịch đệm loãng; hình sơ đồ trống trải củng cố đúng thói quen hình dung đó. Goodsell et al. (2020) cho thấy một cách vẽ khác: tích hợp dữ liệu cấu trúc, proteomics và hiển vi để dựng tranh tế bào ở mức trung gian (mesoscale), nơi từng phân tử có hình dạng và kích thước tương đối đúng.

**Tỉ lệ.** Trên hình sơ đồ, ribosome, vi ống và ti thể thường được vẽ gần cùng cỡ để nhìn thấy. Hình 1 đặt chúng trên thang log.

![Kích thước điển hình của một số thành phần tế bào trên thang log](/vault-assets/bv-mo-hinh-te-bao-tuong-tac-1-657415f6.webp)
*Hình 1. Kích thước điển hình của một số thành phần tế bào trên thang log. Thanh xanh là khoảng, chấm đỏ là trung bình nhân. Số liệu: NIGMS (2021) cho tế bào, nhân, ti thể, ribosome; Choi et al. (2009) cho vi ống; Kukat et al. (2011) cho nucleoid ti thể.*

Từ ribosome 20–30 nm đến tế bào đường kính trung bình khoảng 30 µm là khoảng ba bậc độ lớn. Nếu vẽ đúng tỉ lệ trên một hình rộng 600 px, tế bào chiếm cả hình thì một ribosome chỉ khoảng nửa pixel. Một mô hình tương tác có thể giải quyết bằng thanh tỉ lệ đổi theo mức phóng, hoặc một chế độ "tỉ lệ thật" riêng.

**Ảnh ở mức phân tử trong tế bào nguyên vẹn.** Cryo-electron tomography (cryo-ET) chụp tế bào đông lạnh nhanh, không nhuộm, không cố định hoá học. Mahamid et al. (2016) dùng kỹ thuật này ở vùng quanh nhân tế bào HeLa và thấy được ribosome, lỗ nhân, chuỗi nucleosome và lamina tại đúng vị trí của chúng. Đây là "ảnh" gần nhất với bức tranh mà hình sơ đồ đang cố tóm tắt.

**Tế bào tổng hợp.** "Tế bào động vật" trên hình không phải loại tế bào nào có thật: nó gom bào quan của nhiều loại tế bào vào một khung. Tế bào cơ, tế bào gan và tế bào lympho khác nhau rõ về lượng ER và ti thể, đúng như ti thể thay đổi theo nhu cầu tế bào (Friedman & Nunnari, 2014). Nhãn nên nói rõ: "tế bào động vật điển hình (sơ đồ tổng hợp)".

**Vì sao vẫn cần sơ đồ.** Những giới hạn trên không phải lý do để bỏ hình sơ đồ. Iwasa (2010) mô tả hình mô hình như cách nhà sinh học tế bào nén kiến thức và giả thuyết thành một hình dễ truyền đạt. Rủi ro nằm ở chỗ quy ước hình ảnh lâu ngày trở thành cách nghĩ: một hội thảo về biểu diễn các condensate trong tế bào kết luận rằng những quy ước vẽ hiện có có thể làm lệch cách người nghiên cứu diễn giải kết quả (Liu et al., 2023). Với người học, cách an toàn là để hình tự nói rằng nó là sơ đồ.

## 4. Thiết kế giao diện theo khoa học học tập

Mỗi tính năng của một mô hình tương tác nên gắn với một nguyên lý học tập có bằng chứng, và mỗi nguyên lý có một cách làm sai dễ gặp.

| Tính năng | Nguyên lý | Nguồn | Cạm bẫy | Cách làm |
|---|---|---|---|---|
| Ẩn nhãn để tự kiểm tra | Retrieval practice, testing effect | Roediger & Karpicke (2006); Karpicke & Blunt (2011); Dunlosky et al. (2013) | Tooltip và chip vẫn hiện tên | Ở chế độ kiểm tra, mọi chỗ hiện tên đổi thành "?" cho đến khi người học bấm "Hiện đáp án" |
| Nhãn gần hình, panel cạnh hình | Spatial contiguity | Ginns (2006); Mayer (2008) | Hover không có trên màn hình cảm ứng | Chạm một lần hiện tên, chạm lần hai mở mặt cắt |
| Mở dần từ toàn tế bào xuống mặt cắt | Segmenting, learner control | Mayer & Chandler (2001); Mayer & Moreno (2003) | Panel dồn quá nhiều chữ | Giữ 1–3 dòng mỗi thành phần, chi tiết để ở bài học liên kết |
| Hai tab động vật / thực vật | Nhiều biểu diễn | Ainsworth (2006) | Cùng bào quan khác màu ở hai tab | Màu thống nhất; chế độ "chỉ hiện điểm khác nhau" |

*Bảng 4. Tính năng, nguyên lý, cạm bẫy và cách làm.*

**Ẩn nhãn để tự kiểm tra.** Roediger và Karpicke (2006) cho sinh viên đọc đoạn văn rồi hoặc làm bài nhớ lại, hoặc đọc lại. Bài kiểm tra cuối sau 5 phút cho thấy đọc lại tốt hơn; sau 2 ngày và 1 tuần thì nhóm đã làm bài kiểm tra nhớ tốt hơn hẳn, dù nhóm đọc lại tự tin hơn về trí nhớ của bản thân. Karpicke và Blunt (2011) cho thấy luyện nhớ lại mang lại hiểu biết sâu hơn cả việc học với bản đồ khái niệm, kể cả khi bài kiểm tra cuối chính là vẽ bản đồ khái niệm. Tổng quan mười kỹ thuật học của Dunlosky et al. (2013) xếp practice testing và distributed practice vào nhóm hữu ích cao.

Ẩn nhãn là cách đưa retrieval practice vào mô hình: nhìn hình, nhớ tên, rồi mới xem đáp án. Cạm bẫy là chỉ ẩn nhóm nhãn trong SVG bằng một dòng CSS như `.ix-nolabels [data-labels] { display: none; }`, trong khi tooltip khi rê chuột và các chip trong panel vẫn lấy `part.name` để hiển thị. Người học rê chuột là thấy tên ngay, không cần nhớ lại. Cách sửa là để mọi chỗ hiện tên đi qua một hàm duy nhất:

```javascript
// Chữ hiện trên tooltip và chip: ở chế độ tự kiểm tra thì không lộ tên
function labelFor(part, quizMode, revealed) {
  if (!quizMode || revealed.has(part.key)) return part.name;
  return "?";
}

// Thử nhanh
const ti = { key: "ti-the", name: "Ti thể" };
const revealed = new Set();
console.log(labelFor(ti, false, revealed)); // Ti thể
console.log(labelFor(ti, true, revealed));  // ?
revealed.add("ti-the");                       // người học bấm "Hiện đáp án"
console.log(labelFor(ti, true, revealed));  // Ti thể
```

**Nhãn gần hình.** Phân tích gộp của Ginns (2006) trên 50 nghiên cứu độc lập cho thấy đặt các thông tin liên quan gần nhau trong không gian hoặc thời gian giúp người mới học, đặc biệt với tài liệu phức tạp. Mayer (2008) đưa nguyên lý này vào bộ 10 nguyên lý thiết kế đa phương tiện. Tooltip cạnh bào quan và panel ngay bên hình là ứng dụng trực tiếp. Hạn chế: trên điện thoại không có thao tác rê chuột, nên cần một quy ước chạm thay thế.

**Mở dần từng lớp.** Bấm vào ti thể để mở mặt cắt ti thể, thanh breadcrumb cho biết đang ở đâu: đây là chia nhỏ nội dung (segmenting) và để người học điều khiển nhịp. Mayer và Chandler (2001) cho người học tự điều khiển nhịp một hoạt hình có lời thuyết minh; nhóm này làm tốt hơn ở bài kiểm tra vận dụng (transfer), dù không khác ở bài nhớ lại. Mayer và Moreno (2003) xếp segmenting vào các cách giảm quá tải nhận thức, dựa trên giả định rằng mỗi kênh xử lý hình và chữ có dung lượng giới hạn, trong mạch lý thuyết tải nhận thức của Sweller (1988).

```mermaid
flowchart TB
    A["Toàn tế bào: nhận diện bào quan"] --> B["Mặt cắt: cấu tạo từng phần"]
    B --> C["Bài học liên kết: chức năng chi tiết"]
    C --> D["Quay lại, ẩn nhãn, tự kiểm tra"]
```

**Hai tab và nhiều biểu diễn.** Hình tổng thể, mặt cắt, chữ mô tả và bài học liên kết là bốn biểu diễn của cùng một nội dung. Khung DeFT của Ainsworth (2006), theo cách thường được tóm tắt, phân biệt ba chức năng của nhiều biểu diễn: bổ sung cho nhau, giới hạn cách hiểu của nhau, và giúp người học xây dựng hiểu biết sâu khi rút ra điểm chung; đổi lại, người học phải dịch được giữa các biểu diễn. Với hai tab động vật – thực vật, việc dịch dễ hơn khi cùng một bào quan có cùng màu, cùng vị trí tương đối ở hai tab.

## 5. Đánh giá nhỏ trước – sau

Một mô hình đẹp chưa chắc giúp người học. Cách rẻ nhất để biết là một phép đo trước – sau nhỏ.

**Thiết kế.** 10–20 học sinh hoặc sinh viên tình nguyện làm bài 12–15 câu trước khi học, học với mô hình 15 phút, rồi làm một bài tương đương sau 1 tuần. Đo sau 1 tuần thay vì ngay sau buổi học, vì như Roediger và Karpicke (2006) cho thấy, kết quả ngay sau học và kết quả trì hoãn có thể ngược nhau.

| Nhóm câu | Ví dụ |
|---|---|
| Nhận diện | Trên hình đã ẩn nhãn, cấu trúc số 4 là gì? |
| Chức năng | Cơ chế nào sửa chỗ rách màng nhân trong kì trung gian? (đáp án: phức hệ ESCRT III) |
| Quan niệm rút gọn | Đúng hay sai: "Tế bào thực vật nào cũng không có trung tử." |
| Tỉ lệ | Một ti thể dài 1–2 µm dài gấp khoảng bao nhiêu lần đường kính ribosome? |

*Bảng 5. Bộ câu hỏi mẫu.*

**Chỉ số.** Hake (1998) đề xuất normalized gain ⟨g⟩ = (điểm sau − điểm trước) / (100 − điểm trước), tính trên điểm trung bình phần trăm của cả lớp. Trong khảo sát 62 khoá vật lý nhập môn với 6.542 sinh viên, các khoá dạy truyền thống đạt ⟨g⟩ trung bình 0,23 ± 0,04, các khoá dùng nhiều phương pháp tương tác đạt 0,48 ± 0,14. Đoạn code sau tính ⟨g⟩ trên dữ liệu **mô phỏng**:

```python
import pandas as pd

# Dữ liệu MÔ PHỎNG: điểm (%) của 8 người học trước và 1 tuần sau khi học với mô hình
df = pd.DataFrame({
    "nguoi_hoc": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "truoc":     [40, 55, 30, 65, 50, 45, 70, 35],
    "sau":       [70, 75, 50, 80, 60, 70, 85, 55],
})

df["g"] = (df["sau"] - df["truoc"]) / (100 - df["truoc"])   # gain của từng người

# Hake (1998) tính <g> từ điểm trung bình của cả lớp
pre, post = df["truoc"].mean(), df["sau"].mean()
g_lop = (post - pre) / (100 - pre)

print(df.round(2).to_string(index=False))
print(f"Trước: {pre:.1f}%  Sau: {post:.1f}%  <g> của nhóm: {g_lop:.2f}")
print(f"Trung bình g từng người: {df['g'].mean():.2f}")
```

Với dữ liệu mô phỏng này, điểm trung bình tăng từ 48,8 % lên 68,1 %, ⟨g⟩ của nhóm là 0,38; trung bình g của từng người là 0,39.

Hai con số gần nhau nhưng không phải lúc nào cũng vậy. ⟨g⟩ theo Hake tính từ điểm trung bình của cả nhóm. Còn g của người có điểm trước cao thì rất nhạy, vì mẫu số 100 − điểm trước nhỏ: chênh vài điểm cũng làm g thay đổi nhiều, kéo trung bình g từng người lệch khỏi ⟨g⟩. Khi báo cáo, hãy ghi rõ đang dùng cách nào. Cũng nên tách điểm theo nhóm câu ở Bảng 5: một mô hình có thể giúp nhận diện bào quan rất tốt nhưng gần như không thay đổi câu về tỉ lệ, và đó chính là thông tin cần để sửa mô hình. Người có điểm trước gần 100 % thì g gần như không có ý nghĩa; loại họ khỏi phép tính theo từng người hoặc báo cáo riêng.

**Giới hạn.** Mẫu nhỏ, không có nhóm đối chứng ngẫu nhiên, và bản thân bài kiểm tra trước đã là một lần luyện nhớ lại (chính testing effect). Kết quả chỉ mang tính mô tả.

**Đạo đức.** Người tham gia đồng ý, không thu thông tin cá nhân, chỉ báo cáo số tổng hợp.

## 6. Kết luận

Hình sơ đồ tế bào là một lập luận về "ai làm gì" trong tế bào, không phải một bức ảnh. Lập luận đó hữu ích khi người xem biết nó đã bỏ những gì: mật độ phân tử, chuyển động, tỉ lệ thật và sự khác nhau giữa các loại tế bào. Với người dựng mô hình tương tác, thứ tự ưu tiên hợp lý là:

1. Sửa nhãn trước. Sửa một dòng chữ rẻ hơn vẽ lại hình, và phần lớn sai lệch nằm ở chữ: ribosome ti thể, trung tử ở thực vật, DNA bào quan, màng nhân.
2. Ghi rõ "sơ đồ tổng hợp" trên mỗi view tổng thể.
3. Thêm thanh tỉ lệ, hoặc một chế độ tỉ lệ thật.
4. Thêm khung xương vào tế bào thực vật.
5. Làm chế độ tự kiểm tra thật sự: không tooltip, không chip lộ tên.
6. Đo bằng một phép trước – sau nhỏ, đo trì hoãn sau một tuần.

## Câu hỏi thường gặp

**Tế bào thực vật có trung thể không?** Tế bào thực vật có hoa không có trung tử, nên không có trung thể theo nghĩa có cặp trung tử; chúng vẫn phân bào bình thường. Trung tử và thể nền có ở mọi nhóm nhân thực lớn và chỉ mất ở một số dòng; tinh trùng có roi của dương xỉ vẫn tạo thể nền (Carvalho-Santos et al., 2011).

**Ribosome ti thể là 70S hay 80S?** Không nên gán một con số chung. Ribosome ti thể người khác xa ribosome vi khuẩn, với 80 protein, 36 trong số đó chỉ có ở ti thể (Amunts et al., 2015). Ribosome trong tế bào chất của tế bào nhân thực là 80S.

**Tế bào thực vật có khung xương tế bào không?** Có. Ví dụ rõ là Golgi ở tế bào lá chạy dọc các bó actin, và dừng lại khi actin bị ức chế (Boevink et al., 1998).

**Vì sao hình sơ đồ hay vẽ ti thể như hạt đậu?** Vì hình sơ đồ cần một ký hiệu dễ nhận ra. Trong nhiều tế bào, ti thể là mạng lưới động, liên tục hợp nhất và phân chia (Friedman & Nunnari, 2014).

**Làm mô hình tế bào tương tác cần công cụ gì?** Một trình vẽ SVG, một file JSON cho nội dung và một đoạn JavaScript nhỏ để nối hai thứ; mục 1 có cấu trúc dữ liệu và đoạn code kiểm tra.

## Tài liệu tham khảo

Ainsworth, S. (2006). DeFT: A conceptual framework for considering learning with multiple representations. *Learning and Instruction, 16*(3), 183–198. https://doi.org/10.1016/j.learninstruc.2006.03.001

Amunts, A., Brown, A., Toots, J., Scheres, S. H. W., & Ramakrishnan, V. (2015). The structure of the human mitochondrial ribosome. *Science, 348*(6230), 95–98. https://doi.org/10.1126/science.aaa1193

Bendich, A. J. (2004). Circular chloroplast chromosomes: The grand illusion. *The Plant Cell, 16*(7), 1661–1666. https://doi.org/10.1105/tpc.160771

Boevink, P., Oparka, K., Santa Cruz, S., Martin, B., Betteridge, A., & Hawes, C. (1998). Stacks on tracks: The plant Golgi apparatus traffics on an actin/ER network. *The Plant Journal, 15*(3), 441–447. https://doi.org/10.1046/j.1365-313x.1998.00208.x

Carvalho-Santos, Z., Azimzadeh, J., Pereira-Leal, J. B., & Bettencourt-Dias, M. (2011). Tracing the origins of centrioles, cilia, and flagella. *The Journal of Cell Biology, 194*(2), 165–175. https://doi.org/10.1083/jcb.201011152

Choi, M. C., Raviv, U., Miller, H. P., Gaylord, M. R., Kiris, E., Ventimiglia, D., Needleman, D. J., Kim, M. W., Wilson, L., Feinstein, S. C., & Safinya, C. R. (2009). Human microtubule-associated-protein tau regulates the number of protofilaments in microtubules: A synchrotron x-ray scattering study. *Biophysical Journal, 97*(2), 519–527. https://doi.org/10.1016/j.bpj.2009.04.047

Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques: Promising directions from cognitive and educational psychology. *Psychological Science in the Public Interest, 14*(1), 4–58. https://doi.org/10.1177/1529100612453266

Ellis, R. J. (2001). Macromolecular crowding: Obvious but underappreciated. *Trends in Biochemical Sciences, 26*(10), 597–604. https://doi.org/10.1016/s0968-0004(01)01938-7

Friedman, J. R., & Nunnari, J. (2014). Mitochondrial form and function. *Nature, 505*(7483), 335–343. https://doi.org/10.1038/nature12985

Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. *Learning and Instruction, 16*(6), 511–525. https://doi.org/10.1016/j.learninstruc.2006.10.001

Goodsell, D. S., Olson, A. J., & Forli, S. (2020). Art and science of the cellular mesoscale. *Trends in Biochemical Sciences, 45*(6), 472–483. https://doi.org/10.1016/j.tibs.2020.02.010

Hake, R. R. (1998). Interactive-engagement versus traditional methods: A six-thousand-student survey of mechanics test data for introductory physics courses. *American Journal of Physics, 66*(1), 64–74. https://doi.org/10.1119/1.18809

Heinrich, L., Bennett, D., Ackerman, D., Park, W., Bogovic, J., Eckstein, N., Petruncio, A., Clements, J., Pang, S., Xu, C. S., Funke, J., Korff, W., Hess, H. F., Lippincott-Schwartz, J., Saalfeld, S., Weigel, A. V., & COSEM Project Team. (2021). Whole-cell organelle segmentation in volume electron microscopy. *Nature, 599*(7883), 141–146. https://doi.org/10.1038/s41586-021-03977-3

Iwasa, J. H. (2010). Animating the model figure. *Trends in Cell Biology, 20*(12), 699–704. https://doi.org/10.1016/j.tcb.2010.08.005

Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science, 331*(6018), 772–775. https://doi.org/10.1126/science.1199327

Kukat, C., Wurm, C. A., Spåhr, H., Falkenberg, M., Larsson, N.-G., & Jakobs, S. (2011). Super-resolution microscopy reveals that mammalian mitochondrial nucleoids have a uniform size and frequently contain a single copy of mtDNA. *Proceedings of the National Academy of Sciences, 108*(33), 13534–13539. https://doi.org/10.1073/pnas.1109263108

Liu, D., Riggi, M., Lee, H. O., Currie, S. L., Goodsell, D. S., Iwasa, J. H., & Rog, O. (2023). Depicting a cellular space occupied by condensates. *Molecular Biology of the Cell, 34*(10), tp2. https://doi.org/10.1091/mbc.E22-11-0519

Mahamid, J., Pfeffer, S., Schaffer, M., Villa, E., Danev, R., Kuhn Cuellar, L., Förster, F., Hyman, A. A., Plitzko, J. M., & Baumeister, W. (2016). Visualizing the molecular sociology at the HeLa cell nuclear periphery. *Science, 351*(6276), 969–972. https://doi.org/10.1126/science.aad8857

Mayer, R. E. (2008). Applying the science of learning: Evidence-based principles for the design of multimedia instruction. *American Psychologist, 63*(8), 760–769. https://doi.org/10.1037/0003-066X.63.8.760

Mayer, R. E., & Chandler, P. (2001). When learning is just a click away: Does simple user interaction foster deeper understanding of multimedia messages? *Journal of Educational Psychology, 93*(2), 390–397. https://doi.org/10.1037/0022-0663.93.2.390

Mayer, R. E., & Moreno, R. (2003). Nine ways to reduce cognitive load in multimedia learning. *Educational Psychologist, 38*(1), 43–52. https://doi.org/10.1207/S15326985EP3801_6

National Institute of General Medical Sciences. (2021, March 17). *Take a tour of your cells' organelles!* Biomedical Beat Blog. https://www.nigms.nih.gov/node/145551

Nixon-Abell, J., Obara, C. J., Weigel, A. V., Li, D., Legant, W. R., Xu, C. S., Pasolli, H. A., Harvey, K., Hess, H. F., Betzig, E., Blackstone, C., & Lippincott-Schwartz, J. (2016). Increased spatiotemporal resolution reveals highly dynamic dense tubular matrices in the peripheral ER. *Science, 354*(6311), aaf3928. https://doi.org/10.1126/science.aaf3928

Oda, M., Satta, Y., Takenaka, O., & Takahata, N. (2002). Loss of urate oxidase activity in hominoids and its evolutionary implications. *Molecular Biology and Evolution, 19*(5), 640–653. https://doi.org/10.1093/oxfordjournals.molbev.a004123

Raab, M., Gentili, M., de Belly, H., Thiam, H. R., Vargas, P., Jimenez, A. J., Lautenschlaeger, F., Voituriez, R., Lennon-Duménil, A. M., Manel, N., & Piel, M. (2016). ESCRT III repairs nuclear envelope ruptures during cell migration to limit DNA damage and cell death. *Science, 352*(6283), 359–362. https://doi.org/10.1126/science.aad7611

Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Shibata, Y., Voeltz, G. K., & Rapoport, T. A. (2006). Rough sheets and smooth tubules. *Cell, 126*(3), 435–439. https://doi.org/10.1016/j.cell.2006.07.019

Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science, 12*(2), 257–285. https://doi.org/10.1207/s15516709cog1202_4
