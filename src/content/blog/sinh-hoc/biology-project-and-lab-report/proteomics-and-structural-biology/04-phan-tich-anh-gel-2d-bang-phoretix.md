---
title: 'Phân tích ảnh gel 2D bằng Phoretix: volume, %V và cạm bẫy khi so sánh gel'
type: article
tags:
  - article
  - biology
  - proteomics
  - image-analysis
  - biostatistics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Phân tích ảnh gel 2D
  bằng Phoretix.md
url: /blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
translationUrl: >-
  /en/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/
translationTitle: >-
  2D Gel Image Analysis with Phoretix: Spot Volume, %V and Gel-Comparison
  Pitfalls
description: >-
  Phân tích ảnh gel 2D bằng Phoretix: volume spot, trừ nền, chuẩn hoá %V,
  matching và hiệu chỉnh FDR, kèm ví dụ 718 spot và code Python.
isIndex: false
---
Phoretix 2D là phần mềm phân tích ảnh gel điện di hai chiều (2-DE): nó phát hiện spot, đo volume của từng spot bằng đo mật độ điểm ảnh, ghép spot giữa các gel và chuẩn hoá volume thành %V để so sánh mẫu. Phoretix do công ty Nonlinear ở Newcastle (Anh) giới thiệu năm 1989 và là phần mềm phân tích gel 2D đầu tiên chạy trên máy tính cá nhân (Berth et al., 2007). Con số volume mà phần mềm trả về cũng không phải lượng protein đo trực tiếp. Chỉ cần dịch nhẹ vùng cắt ảnh, cùng một ảnh gel đã cho hệ số biến thiên khoảng 4 % với Phoretix 2D Expression v2004 và khoảng 8 % với PDQuest 7.2 (Wheelock & Buckpitt, 2005). Bài dành cho sinh viên và học viên dùng 2-DE, gồm từng bước xử lý ảnh, một ví dụ thật với 718 spot và cách thống kê khi so sánh hàng trăm spot.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Volume là tổng cường độ điểm ảnh trong ranh giới spot sau khi trừ nền, tính bằng đơn vị tuỳ ý của phần mềm.
- Ranh giới spot, cách trừ nền và vùng cắt ảnh đều làm volume thay đổi; cắt một spot làm đôi có thể làm tổng volume tăng gần một nửa.
- %V = volume của spot chia tổng volume mọi spot × 100, với giả định tổng protein trên mọi gel như nhau.
- Ghép spot tự động giữa các gel hay sai; người phân tích vẫn phải kiểm tra và sửa tay.
- Kiểm định 718 spot ở α = 0,05 mà không hiệu chỉnh sẽ cho khoảng 36 dương tính giả; cần lặp sinh học và FDR.

</div>

## 1. Phân tích ảnh gel 2D là gì và Phoretix làm gì

Điện di hai chiều tách protein theo điểm đẳng điện (pI) ở chiều thứ nhất và theo khối lượng phân tử (Mr) ở chiều thứ hai, nên mỗi spot trên gel ứng với một dạng protein (protein species) có toạ độ riêng (Görg et al., 2004). Nguyên lý và quy trình chạy gel được trình bày ở bài [điện di hai chiều 2D-PAGE](/blog/dien-di-hai-chieu-2d-page/). Một gel có từ hàng trăm đến hàng nghìn spot, nhiều spot chồng nhau hoặc mờ sát nền, nên không thể so bằng mắt. Phần mềm phân tích ảnh biến ảnh quét thành bảng số: mỗi spot một dòng, có số hiệu, toạ độ, volume và %V.

Phoretix là một trong những hệ thống sớm nhất của loại này; cùng thời có PDQuest và Melanie (Berth et al., 2007). Các tài liệu sau đó gắn Phoretix 2-D với Nonlinear Dynamics, PDQuest với Bio-Rad và Melanie với GenBio SA (Stanislaus et al., 2005). Marengo et al. (2005) tổng quan cả phần mềm thương mại (Melanie, PDQuest, Z3, Phoretix, Progenesis) lẫn các hệ thống do phòng thí nghiệm tự xây dựng.

Dù khác giao diện, các phần mềm này đi theo cùng một chuỗi xử lý: thu ảnh, tiền xử lý, phát hiện và định lượng spot, ghép spot giữa các gel (matching), chuẩn hoá, rồi thống kê (Berth et al., 2007; Dowsey et al., 2003). Ở mỗi mũi tên trong Hình 1, người phân tích phải chọn thông số, và mỗi lựa chọn có thể đổi con số cuối cùng.

```mermaid
flowchart TB
    A[Quét gel, kiểm tra bão hoà] --> B[Phát hiện spot]
    B --> C[Trừ nền]
    C --> D[Chỉnh sửa thủ công: cắt, nối, xoá, vẽ thêm]
    D --> E[Ghép spot với gel tham chiếu]
    E --> F[Chuẩn hoá %V]
    F --> G[Kiểm định có hiệu chỉnh so sánh bội]
    G --> H[Cắt spot, thuỷ phân trong gel, khối phổ]
```
*Hình 1. Chuỗi xử lý ảnh 2-DE, từ ảnh quét đến danh sách spot đem đi nhận dạng (tổng hợp theo Berth et al., 2007).*

## 2. Từ pixel đến volume: phát hiện spot, trừ nền và chỉnh sửa thủ công

Bốn bước đầu của Hình 1 tạo ra con số volume, và bước nào cũng có thể làm nó lệch.

### 2.1. Thu ảnh

Máy quét và thuốc nhuộm đều có dải động giới hạn; khi spot đậm vượt mức xám cao nhất mà ảnh ghi được, đỉnh spot bị cắt phẳng và volume bị đo thiếu. Berth et al. (2007) lưu ý bão hoà làm sai định lượng chuẩn hoá, và ảnh 16-bit chỉ có số mức xám hữu hạn. Vì vậy mọi gel trong một thí nghiệm nên được quét cùng máy, cùng thông số, và spot đậm nhất cần được kiểm tra xem đã chạm trần chưa.

### 2.2. Phát hiện spot

Để biết điểm ảnh nào thuộc spot nào, có hai họ phương pháp (Berth et al., 2007). Phân đoạn ảnh (image segmentation) chia ảnh thành các vùng không chồng lấn, mỗi điểm ảnh thuộc về một spot hoặc thuộc về nền. Định lượng dựa trên mô hình coi mỗi spot là một phân bố Gauss hai chiều và khớp mô hình vào ảnh, nhờ đó tách được spot chồng nhau. Delta2D dùng cách lai giữa hai họ (Berth et al., 2007; Dowsey et al., 2003).

Kích thước spot dự kiến, ngưỡng cường độ và bộ lọc làm mịn quyết định phần mềm thấy bao nhiêu spot thật, bao nhiêu spot giả. Rosengren et al. (2003) thấy cả PDQuest lẫn Progenesis đều nhạy với thông số và bộ lọc, và chất lượng gel ảnh hưởng quyết định đến kết quả phát hiện và ghép spot.

### 2.3. Volume là gì

Volume của một spot là tổng cường độ các điểm ảnh trong ranh giới spot sau khi trừ nền. Gọi $S$ là tập điểm ảnh trong ranh giới, $I(x,y)$ là cường độ và $B(x,y)$ là nền ước lượng tại điểm ảnh đó:

$$V = \sum_{(x,y)\in S} \big(I(x,y) - B(x,y)\big)$$

Đây là phép đo mật độ (densitometry) trên ảnh số, phụ thuộc cả kích thước lẫn độ đậm của spot. Đơn vị là đơn vị tuỳ ý của phần mềm, không phải microgam protein. Công thức cũng chỉ ra ba nguồn thay đổi: ranh giới $S$, mô hình nền $B$ và chất lượng ảnh $I$. Cách từng phần mềm dựng mặt nền nằm trong tài liệu của nhà phát triển; các nghiên cứu dưới đây chỉ đo hậu quả.

### 2.4. Trừ nền: giúp hay hại?

Hai nghiên cứu đánh giá chính Phoretix cho thấy trừ nền không làm độ lặp lại tốt hơn. Mahon và Dupree (2001) phân tích gel protein *Arabidopsis thaliana* nhuộm colloidal Coomassie Brilliant Blue G-250 bằng Phoretix 2D Full: đáp ứng tuyến tính với thay đổi lượng protein trên hơn ba bậc độ lớn. Việc người dùng tự đặt điểm khởi đầu cho spot (user seeding) cải thiện rõ độ lặp lại, còn các thuật toán trừ nền làm nó giảm.

Wheelock và Buckpitt (2005) đo phương sai do riêng phần mềm khi xử lý lại cùng một ảnh. Chỉ dịch nhẹ vùng cắt ảnh (cropping) đã cho hệ số biến thiên (CV) trung bình khoảng 8 % với PDQuest 7.2 và khoảng 4 % với Phoretix 2D Expression v2004, dù dữ liệu điểm ảnh không đổi. Bỏ hẳn trừ nền cho phương sai do phần mềm thấp nhất.

Như vậy không có nghĩa là bỏ hẳn bước trừ nền. Gel có vệt dọc hay vùng nhuộm loang vẫn cần nó. Có điều trừ nền thêm một nguồn biến thiên, nên hãy định lượng cả khi bật và khi tắt trên gel lặp rồi mới chọn.

### 2.5. Chỉnh sửa thủ công: cắt, nối, xoá, vẽ thêm

Phát hiện spot tự động là một quy tắc kinh nghiệm (heuristic). Ở vùng spot chồng lấn hay mờ sát nền, nó có thể gộp hai spot, tách một spot, nhận nhiễu là spot hoặc bỏ sót spot mờ, nên người dùng phải sửa bằng bốn công cụ: cắt (split), nối (merge), xoá (delete) và vẽ thêm (add) (Berth et al., 2007).

Nhưng Millioni et al. (2010a) cho thấy phân đoạn spot thủ công biến thiên giữa các người vận hành và cả trong cùng một người khi làm lại, và có xu hướng ước lượng thừa cường độ spot mờ. Nhóm tác giả đề xuất phân tích riêng các spot đã chỉnh tay, chỉ coi là khác biệt khi chênh lệch ít nhất 3 lần kèm kiểm định thống kê. Cách làm an toàn là giới hạn chỉnh tay, ghi lại mọi thao tác và đánh dấu spot đã sửa trong bảng dữ liệu.

Hình 2 minh hoạ vì sao cắt một spot có thể làm tổng volume thay đổi. Trong ảnh mô phỏng, hai spot Gauss chồng nhau trên nền dốc, volume thật cộng lại là 738. Ranh giới được vẽ ở mức 20 % chiều cao đỉnh của chính spot đó; nền lấy bằng giá trị thấp nhất trên viền ranh giới.

![Mô phỏng khái niệm. A: ranh giới gộp (nét đứt) và hai ranh giới sau khi cắt (nét liền). B: volume theo chế độ trừ nền; volume thật là 738.](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-1-e406a661.webp)
*Hình 2. Mô phỏng khái niệm. A: ranh giới gộp (nét đứt) và hai ranh giới sau khi cắt (nét liền). B: volume theo chế độ trừ nền; volume thật là 738.*

Sau khi cắt, spot nhỏ có ngưỡng riêng thấp hơn nên ranh giới của nó lan ra phần đuôi mà ranh giới gộp bỏ qua; tổng volume tăng khoảng 12 % (từ 358 lên 401 khi trừ nền, từ 834 lên 931 khi không trừ nền). Mức nền lấy ở viền còn ăn vào phần đuôi spot, nên khi trừ nền, volume chỉ còn khoảng một nửa giá trị thật (358 và 401 so với 738). Phần mềm thật không nhất thiết dùng quy tắc này; mô phỏng chỉ cho thấy volume là sản phẩm của quy tắc vẽ ranh giới và mô hình nền.

## 3. Ví dụ thực hành: 718 spot và bốn thao tác chỉnh sửa

Ví dụ trong mục này là một lượt phân tích ảnh gel "example 1a", so với gel tham chiếu "example 1_Ref", trên một bản Phoretix năm 2004. Loại mẫu và cách nhuộm không được ghi kèm, nên ví dụ chỉ minh hoạ cách phần mềm xử lý, không cho kết luận sinh học. Sau khi phát hiện tự động và chỉnh sửa, gel example 1a có **718 spot**; spot phát hiện được tô xanh, vùng khác biệt so với gel tham chiếu được tô đỏ.

Phoretix hiển thị volume theo kiểu Anh–Mỹ, ví dụ "112,836.000": dấu phẩy phân cách hàng nghìn, dấu chấm là dấu thập phân. Viết theo kiểu Việt Nam, giá trị đó là 112 836, không phải 112,836; đọc nhầm sẽ lệch ba bậc độ lớn.

**Bảng 1.** Bốn thao tác chỉnh sửa trên gel example 1a (volume, đơn vị tuỳ ý của phần mềm)

| Thao tác | Trước | Sau | Chênh lệch | Chênh lệch (%) |
|---|---|---|---|---|
| Cắt spot 229 thành hai | 112 836 | 49 137 + 116 403 = 165 540 | +52 704 | +46,7 |
| Nối spot 365 vào spot 361 | 47 597 + 29 844 = 77 441 | 80 454 | +3 013 | +3,9 |
| Xoá spot 235 | 8 921 | – | tổng volume của gel giảm 8 921 | – |
| Vẽ thêm một spot | – | 11 622 | tổng volume của gel tăng 11 622 | – |

Đoạn code dưới đây tính lại hai dòng đầu bằng pandas để bạn kiểm tra phép tính.

```python
import pandas as pd

thao_tac = pd.DataFrame({
    "thao_tac": ["Cắt spot 229", "Nối spot 365 + 361"],
    "truoc": [112_836, 47_597 + 29_844],
    "sau":   [49_137 + 116_403, 80_454],
})
thao_tac["chenh"] = thao_tac["sau"] - thao_tac["truoc"]
thao_tac["chenh_%"] = (100 * thao_tac["chenh"] / thao_tac["truoc"]).round(1)
print(thao_tac.to_string(index=False))
#           thao_tac  truoc    sau  chenh  chenh_%
#       Cắt spot 229 112836 165540  52704     46.7
# Nối spot 365 + 361  77441  80454   3013      3.9
```

![Volume trước và sau hai thao tác cắt và nối trên gel example 1a (dữ liệu phân tích thật, vẽ lại từ Bảng 1)](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-2-6884052c.webp)
*Hình 3. Volume trước và sau hai thao tác cắt và nối trên gel example 1a (dữ liệu phân tích thật, vẽ lại từ Bảng 1).*

Tổng volume **không được bảo toàn** khi ranh giới thay đổi. Cắt spot 229 làm tổng tăng 52 704 đơn vị, tức 46,7 %. Nối hai spot 365 và 361 cũng làm tổng tăng, nhưng ít hơn nhiều: 3 013 đơn vị, tức 3,9 %. Cắt hay nối không sinh thêm protein, nên volume không thể là lượng protein.

Không có tài liệu kỹ thuật của phần mềm thì chưa thể khẳng định cơ chế bên trong Phoretix, chỉ có thể nêu hai giả thuyết. Thứ nhất, mỗi spot mới được dựng ranh giới riêng và bao thêm điểm ảnh ở vùng đuôi, giống mô phỏng ở Hình 2. Thứ hai, mỗi spot mới có mặt nền riêng, thấp hơn mặt nền của spot cũ. Hai giả thuyết này kiểm tra được: lặp lại đúng thao tác cắt trên cùng spot với trừ nền bật rồi tắt, so diện tích (số điểm ảnh) của spot trước và sau. Nếu chênh lệch gần như biến mất khi tắt trừ nền, nguyên nhân nằm ở mô hình nền; nếu diện tích tăng, nguyên nhân nằm ở ranh giới.

Hai thao tác còn lại không đổi volume của spot nào khác nhưng đổi tổng volume của gel. Xoá spot 235 làm mẫu số của %V giảm 8 921, nên %V của mọi spot còn lại tăng nhẹ; vẽ thêm một spot 11 622 làm mẫu số tăng và %V của mọi spot khác giảm nhẹ. Dữ liệu của ví dụ không có tổng volume của gel nên chưa tính được %V cụ thể; mục 4 minh hoạ hiệu ứng bằng gel giả lập.

Về thiết kế, một gel mẫu so với một gel tham chiếu chỉ cho phép **so sánh định tính**: spot nào có, spot nào vắng, vùng nào khác. Vùng tô đỏ là kết quả so ảnh, không phải kết luận thống kê, vì không có lặp để ước lượng biến thiên giữa các gel.

## 4. Chuẩn hoá %V: công thức, giả định và khi nào nó sai

Volume thô không so được giữa hai gel vì lượng nạp, nhuộm, phơi và máy quét đều khác nhau. Cách chuẩn hoá phổ biến nhất là chia volume của mỗi spot cho tổng volume của mọi spot trên cùng gel, gọi là thể tích chuẩn hoá (normalized volume, %V):

$$\%V = \frac{V_{spot}}{\sum V_{\text{tất cả spot}}} \times 100$$

Phép chia này giả định **tổng lượng protein trên mọi gel như nhau**. Khi giả định đúng, chuẩn hoá bù được các khác biệt kể trên; khi sai, %V có thể tạo khác biệt giả hoặc che khác biệt thật, trong ba tình huống chính (Berth et al., 2007).

Tình huống thứ nhất là vài spot rất mạnh chiếm phần lớn tổng volume. Mọi thay đổi ở các spot này kéo theo %V của toàn bộ spot còn lại. Một cách xử lý là loại một phần spot mạnh nhất, ví dụ 10 %, khỏi phép tính mẫu số. Tình huống thứ hai là bão hoà tín hiệu: spot bão hoà bị đo thiếu, sai cả tử số của chính nó lẫn mẫu số của mọi spot khác. Tình huống thứ ba là tập spot phát hiện khác nhau giữa các gel, nên mẫu số của hai gel không cộng trên cùng một tập protein.

Đoạn code sau minh hoạ ba hiệu ứng trên một gel giả lập sáu spot, trong đó spot A rất đậm.

```python
import pandas as pd

# Gel giả lập 6 spot (đơn vị volume tuỳ ý); spot A rất đậm
gel = pd.Series({"A": 50_000, "B": 12_000, "C": 9_000,
                 "D": 6_000, "E": 2_000, "F": 1_000})

def pct_v(v):
    return (100 * v / v.sum()).round(2)

print(pct_v(gel).to_dict())
# {'A': 62.5, 'B': 15.0, 'C': 11.25, 'D': 7.5, 'E': 2.5, 'F': 1.25}

# Xoá spot F: mẫu số giảm, %V của mọi spot còn lại tăng
print(pct_v(gel.drop("F")).to_dict())
# {'A': 63.29, 'B': 15.19, 'C': 11.39, 'D': 7.59, 'E': 2.53}

# Spot A bão hoà: phần mềm chỉ đo được 30 000 thay vì 50 000
bao_hoa = gel.copy()
bao_hoa["A"] = 30_000
print(pct_v(bao_hoa).to_dict())
# {'A': 50.0, 'B': 20.0, 'C': 15.0, 'D': 10.0, 'E': 3.33, 'F': 1.67}

# Biến thể: bỏ 10 % spot mạnh nhất (ở đây là 1 spot) khỏi mẫu số
def pct_v_bo_dinh(v, ti_le=0.10):
    k = max(1, int(round(ti_le * len(v))))
    mau_so = v.sort_values(ascending=False).iloc[k:].sum()
    return (100 * v / mau_so).round(2)

print(pct_v_bo_dinh(gel)["B"], pct_v_bo_dinh(bao_hoa)["B"])
# 40.0 40.0
```

Hãy nhìn spot B. Lượng thật của B không đổi trong cả hai gel, nhưng khi A bão hoà, %V của B tăng từ 15 lên 20, tức tăng một phần ba. So gel thường với gel bão hoà, phần mềm sẽ báo B tăng biểu hiện dù không có gì đổi. Khi bỏ spot mạnh nhất khỏi mẫu số, giá trị chuẩn hoá của B là 40 ở cả hai gel. Giá trị này không còn là phần trăm của tổng, nhưng ổn định trước sai số của spot A.

Với huyết tương, vấn đề này có thể nặng hơn. Nồng độ các protein huyết tương trải hơn 10 bậc độ lớn, từ albumin đến các protein hiếm nhất (Anderson & Anderson, 2002), nên gel huyết tương chưa loại protein nhiều có vài spot lớn chiếm phần đáng kể tổng volume. Vì vậy mẫu số %V của gel huyết tương nhiều khả năng bị các spot này chi phối. Đây là suy luận từ hai nguồn trên, chưa phải kết quả đo trực tiếp trên gel huyết tương. Cách thận trọng là thử cả %V thường lẫn %V bỏ spot mạnh nhất và xem danh sách spot khác biệt có ổn định không.

Chuẩn hoá theo tổng không phải lựa chọn duy nhất. Berth et al. (2007) mô tả chuẩn hoá dựa trên phân bố, ví dụ DeCyder khớp tham số của một phân bố chuẩn vào dữ liệu tỉ lệ. Với 2D-DIGE, Karp et al. (2004) cho thấy dùng riêng DeCyder không xác định được ngưỡng tỉ lệ ứng với độ tin cậy 90 % hay 95 %, và đề xuất một cách chuẩn hoá thay thế kèm một hàm chuẩn hoá (standardizing function) để đặt ngưỡng 90 % độc lập với từng gel.

## 5. Matching và độ lặp lại giữa các gel

Từ một gel sang nhiều gel, bài toán mới là ghép spot (matching): spot số 229 trên gel A ứng với spot nào trên gel B. Vị trí của cùng một protein không bao giờ trùng hẳn giữa hai gel. Phần mềm phải nắn ảnh (warping) để đưa các gel về cùng hệ toạ độ. Warping làm biến dạng ảnh, nên Berth et al. (2007) khuyên định lượng trên ảnh gốc, chỉ dùng ảnh đã nắn để ghép.

Clark và Gutstein (2008) thử năm phần mềm thương mại trên 18 gel lặp. Dưới 3 % tổng thời gian xử lý là tự động; tổng thời gian dao động từ 22 đến 84 giờ tuỳ phần mềm; tỉ lệ ghép đúng tự động chỉ từ 1 đến 62 %, và độ chính xác giảm khi số gel tăng. Nếu định so sánh hàng chục gel, hãy tính trước thời gian kiểm tra ghép spot bằng tay.

Ghép không đủ sinh ra giá trị thiếu (missing values): một spot có số đo trên gel này nhưng trống trên gel khác, và không rõ là protein vắng thật hay phần mềm bỏ sót. Giải pháp là mẫu spot đồng thuận (consensus spot pattern): nắn ảnh trước, dựng một tập ranh giới chung rồi áp lên mọi gel để định lượng, cho bảng dữ liệu không có ô trống (Berth et al., 2007; Bandow et al., 2008). Bandow et al. (2008) dùng quy trình này để so huyết tương của 24 người hút thuốc mắc bệnh phổi tắc nghẽn mạn tính (COPD) với 24 người hút thuốc không mắc bệnh và tìm được tám dấu ấn sinh học ứng viên. Karp et al. (2008) so phần mềm SameSpots, dùng cùng nguyên tắc ranh giới chung, với cách phân tích truyền thống: trên gel nhuộm Deep Purple, SameSpots cho nhiễu thấp hơn rõ rệt, còn với DIGE không có khác biệt. Theo nhóm tác giả, ranh giới chung làm diện tích spot ổn định, điều DIGE vốn đã có nhờ phát hiện đồng thời các kênh.

Phương sai do phần mềm nằm chồng lên phương sai của chính kỹ thuật. Molloy et al. (2003) ghi nhận biến thiên kỹ thuật của 2-DE khoảng 20–30 % CV. Trên bộ năm gel lặp, phương sai do phần mềm chiếm tới 25 % tổng phương sai quan sát với PDQuest 7.2 (Wheelock & Buckpitt, 2005). Millioni et al. (2012) tổng quan các nguồn sai số do người vận hành và do phần mềm. Điện di vi sai (2D-DIGE), chạy nhiều mẫu đánh dấu huỳnh quang trên cùng một gel, giảm được biến thiên giữa gel nhưng vẫn cần chuẩn hoá và ngưỡng phù hợp (Karp et al., 2004).

## 6. Thống kê cho hàng trăm spot

Sau xử lý ảnh, bạn có bảng %V: mỗi spot một dòng, mỗi gel một cột. Bài toán kiểm định ở đây khác bài toán quen thuộc trong kiểm định và p-value: số lặp thường rất ít, và số phép kiểm định bằng số spot.

**Lặp sinh học quan trọng hơn lặp kỹ thuật.** Lặp kỹ thuật (cùng mẫu trên nhiều gel) chỉ đo biến thiên của quy trình; lặp sinh học (nhiều cá thể độc lập) mới cho suy rộng ra quần thể. Horgan (2007) cho thấy cỡ mẫu cần tính theo độ lớn thay đổi muốn phát hiện. Hunt et al. (2005) phân tích thiết kế hai mức (số mẫu sinh học, số gel mỗi mẫu) để tìm cách lặp tối ưu. Loại lặp (kỹ thuật, sinh học, mẫu gộp) quyết định phép phân tích nào được phép làm, nên không được trộn chúng rồi coi như mẫu độc lập (Karp et al., 2005a; Karp & Lilley, 2007).

**So sánh bội.** Nếu kiểm định 718 spot ở α = 0,05 trong khi không spot nào thật sự khác, số dương tính giả kỳ vọng là 718 × 0,05 = 35,9, tức khoảng 36 spot vượt ngưỡng chỉ do ngẫu nhiên. Hiệu chỉnh Bonferroni đặt ngưỡng 0,05 / 718 ≈ 7,0 × 10⁻⁵ cho mỗi spot; cách này kiểm soát xác suất có dù chỉ một dương tính giả, nhưng rất khắt khe. Benjamini và Hochberg (1995) đề xuất kiểm soát tỉ lệ phát hiện sai (false discovery rate, FDR), tức tỉ lệ dương tính giả trong số các spot được báo là khác biệt; Storey và Tibshirani (2003) đưa ra q-value như phiên bản FDR cho từng phép kiểm định. FDR đã được đề xuất cho dữ liệu biểu hiện 2-DE (Berth et al., 2007); lý thuyết kiểm định có ở [kiểm định giả thiết thống kê trong nghiên cứu sinh học](/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

Đoạn code dưới đây là mô phỏng: 718 spot, 20 spot thật sự tăng 2 lần, CV sinh học 25 %, ba gel mỗi nhóm, kiểm định t trên log2 %V.

```python
import numpy as np
from scipy import stats

def bh_reject(p, q=0.05):
    """Benjamini–Hochberg: True cho các giả thuyết bị bác bỏ ở FDR = q."""
    p = np.asarray(p)
    m = len(p)
    thu_tu = np.argsort(p)
    dat = p[thu_tu] <= q * np.arange(1, m + 1) / m
    k = np.max(np.nonzero(dat)[0]) + 1 if dat.any() else 0
    ket_qua = np.zeros(m, dtype=bool)
    ket_qua[thu_tu[:k]] = True
    return ket_qua

rng = np.random.default_rng(2026)
n_spot, n_doi, n_lap, cv, fold = 718, 20, 3, 0.25, 2.0
sigma = np.sqrt(np.log(1 + cv**2))           # CV 25 % trên thang log
muc_nen = rng.lognormal(8, 1, n_spot)          # mức biểu hiện nền của mỗi spot
ty_le = np.ones(n_spot); ty_le[:n_doi] = fold  # 20 spot đầu thật sự tăng 2 lần
nhom1 = muc_nen[:, None] * rng.lognormal(0, sigma, (n_spot, n_lap))
nhom2 = (muc_nen * ty_le)[:, None] * rng.lognormal(0, sigma, (n_spot, n_lap))
_, p = stats.ttest_ind(np.log2(nhom1), np.log2(nhom2), axis=1)

that = np.arange(n_spot) < n_doi
for ten, chon in [("p < 0,05", p < 0.05),
                  ("Bonferroni", p < 0.05 / n_spot),
                  ("BH, FDR 5 %", bh_reject(p))]:
    print(f"{ten:12s} phát hiện {chon.sum():3d} | đúng {(chon & that).sum():2d} | sai {(chon & ~that).sum():2d}")
# p < 0,05     phát hiện  51 | đúng 15 | sai 36
# Bonferroni   phát hiện   0 | đúng  0 | sai  0
# BH, FDR 5 %  phát hiện   0 | đúng  0 | sai  0
```

Với ba gel mỗi nhóm, không hiệu chỉnh cho 51 spot có p < 0,05, trong đó 36 là dương tính giả, đúng như phép tính 718 × 0,05; có hiệu chỉnh thì không còn phát hiện nào. Hàm `bh_reject` cho kết quả trùng với `scipy.stats.false_discovery_control`. Hình 4 lặp mô phỏng 200 lần cho mỗi mức từ 3 đến 10 gel mỗi nhóm.

![Mô phỏng (dữ liệu giả lập, 200 lần mỗi mức): số spot thật được phát hiện (trái) và số dương tính giả (phải) theo số gel lặp sinh học mỗi nhóm](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-3-fa2f6983.webp)
*Hình 4. Mô phỏng (dữ liệu giả lập, 200 lần mỗi mức): số spot thật được phát hiện (trái) và số dương tính giả (phải) theo số gel lặp sinh học mỗi nhóm.*

Không hiệu chỉnh luôn cho khoảng 35 dương tính giả. Với BH ở FDR 5 %, số spot thật phát hiện được trung bình chỉ 0,1 khi có 3 gel mỗi nhóm, tăng lên 5,4 với 5 gel, 11,9 với 6 gel, 18,3 với 8 gel và 19,7 với 10 gel, trong khi dương tính giả trung bình không quá khoảng 1. Bonferroni chậm hơn: 16,5 spot thật ở 10 gel. Con số phụ thuộc giả định CV và độ lớn thay đổi, nhưng xu hướng rõ: muốn hiệu chỉnh mà vẫn thấy thay đổi 2 lần, cần nhiều hơn ba lặp sinh học, và cần tính cỡ mẫu trước khi chạy gel (Horgan, 2007).

Ngưỡng fold-change đơn thuần (1,5 hay 2 lần) không thay được kiểm định vì bỏ qua biến thiên giữa các lặp. Với spot đã chỉnh tay, Millioni et al. (2010a) đề xuất kết hợp ngưỡng ít nhất 3 lần với kiểm định. Phân tích đa biến như PLS-DA (partial least squares discriminant analysis) xét đồng thời mọi spot, là hướng bổ sung giúp giảm nguy cơ dương tính giả (Karp et al., 2005b).

## 7. So sánh các phần mềm phân tích ảnh 2-DE

Bảng 2 chỉ đưa phần mềm có bài đánh giá đã xác minh, ghi theo phiên bản được thử. Nhiều phần mềm đã đổi tên hoặc ngừng phát triển sau giai đoạn 2001–2011 của các nghiên cứu này.

**Bảng 2.** Phần mềm phân tích ảnh 2-DE trong các nghiên cứu đánh giá

| Phần mềm | Nhà phát triển (theo nguồn) | Phiên bản được thử | Kết quả chính | Nguồn |
|---|---|---|---|---|
| Phoretix 2D (Full, Expression) | Nonlinear Dynamics | 2D Full; 2D Expression v2004 | Tuyến tính hơn 3 bậc độ lớn; trừ nền giảm độ lặp lại; CV do cắt ảnh khoảng 4 % | Mahon & Dupree (2001); Wheelock & Buckpitt (2005); Stanislaus et al. (2005) |
| PDQuest | Bio-Rad | 7.2; 6.1 và 8.0 | CV do cắt ảnh khoảng 8 %; khác nhau giữa các phiên bản; ổn định hơn Progenesis nhưng cần can thiệp nhiều hơn | Wheelock & Buckpitt (2005); Stessl et al. (2009); Arora et al. (2005) |
| Progenesis | không nêu trong các nguồn đã dùng | không ghi trong tóm tắt | Định lượng rất chính xác; nhạy với thông số | Rosengren et al. (2003) |
| Melanie | GenBio SA | 3.0 | Định lượng tốt hơn Z3 ở tỉ lệ volume cao | Raman et al. (2002); Stanislaus et al. (2005) |
| Z3 | Compugen | không ghi | Phát hiện khoảng 89 % spot thật; ghép đúng 99 % (biến dạng hình học), 95 % (không) | Raman et al. (2002); Berth et al. (2007) |
| Delta2D | Decodon | 3.6 (Stessl et al., 2009) | So với Proteomweaver (Bio-Rad): âm tính giả thấp hơn 50 %, dương tính giả thấp hơn 77 %, thời gian bằng 30 % | Millioni et al. (2010b); Stessl et al. (2009); Berth et al. (2007) |
| DeCyder (DIGE) | GE Healthcare | không ghi | Dùng riêng không đặt được ngưỡng tin cậy 90–95 % | Karp et al. (2004); Berth et al. (2007) |
| SameSpots | Nonlinear | không ghi | Nhiễu thấp hơn với Deep Purple, không khác với DIGE | Karp et al. (2008); Berth et al. (2007) |
| Pinnacle | MD Anderson (phi thương mại) | giao diện miễn phí | Phát hiện và định lượng spot tự động | Morris & Gutstein (2016) |

Mỗi nghiên cứu dùng bộ gel và tiêu chí riêng, nên không thể xếp hạng tổng các phần mềm từ bảng. Stessl et al. (2009) cho thấy ngay cùng một bộ ảnh, PDQuest 6.1, PDQuest 8.0 và Delta2D 3.6 đã cho kết quả định lượng khác nhau; nghĩa là đổi phiên bản giữa chừng thí nghiệm cũng là đổi phương pháp. Chất lượng gel cũng ảnh hưởng quyết định đến kết quả (Rosengren et al., 2003). Nếu không có phần mềm thương mại, Pinnacle là lựa chọn miễn phí có phương pháp được công bố (Morris & Gutstein, 2016).

## 8. Checklist thực hành

1. Quét mọi gel cùng máy, cùng thông số; kiểm tra spot đậm nhất không bão hoà (Berth et al., 2007).
2. Dùng cùng vùng phân tích và cùng bộ thông số phát hiện spot cho mọi gel; ghi bộ thông số vào phần phương pháp.
3. Định lượng thử với trừ nền bật và tắt trên gel lặp, chọn cách cho độ lặp lại tốt hơn.
4. Giới hạn chỉnh sửa thủ công, ghi lại mọi thao tác, đánh dấu và phân tích riêng spot đã sửa (Millioni et al., 2010a).
5. Định lượng trên ảnh gốc, chỉ dùng ảnh đã nắn để ghép spot; dành thời gian kiểm tra ghép bằng tay.
6. Kiểm tra giả định của %V; thử thêm %V bỏ spot mạnh nhất với mẫu như huyết tương.
7. Tính cỡ mẫu trước, ưu tiên lặp sinh học.
8. Kiểm định có hiệu chỉnh so sánh bội bằng FDR.
9. Xác nhận spot khác biệt bằng phương pháp độc lập.

Spot nào qua được chín bước này mới đáng đem cắt khỏi gel, [thuỷ phân bằng trypsin trong gel](/blog/thuy-phan-protein-trong-gel-dien-di/) và nhận dạng bằng [khối phổ MALDI-TOF MS](/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/), hai bước tiếp theo của quy trình proteomics dựa trên gel.

## Câu hỏi thường gặp

**Có nên bật trừ nền khi phân tích gel 2D bằng Phoretix không?** Không có câu trả lời chung. Trên các phiên bản Phoretix được đánh giá, trừ nền làm giảm độ lặp lại (Mahon & Dupree, 2001; Wheelock & Buckpitt, 2005); hãy thử cả hai chế độ trên gel lặp rồi chọn.

**Vì sao cắt hay nối spot làm tổng volume thay đổi?** Ở ví dụ trong mục 3, cắt spot 229 (112 836) thành hai spot làm tổng thành 165 540, tăng 46,7 %. Chưa có tài liệu kỹ thuật để khẳng định cơ chế, nên chỉ có hai giả thuyết: spot mới có ranh giới riêng bao thêm vùng đuôi, hoặc có mặt nền riêng thấp hơn. Lặp lại thao tác với trừ nền bật rồi tắt sẽ phân biệt được hai khả năng này.

**Cần bao nhiêu gel lặp?** Tuỳ độ lớn thay đổi muốn phát hiện và biến thiên của hệ (Horgan, 2007). Mô phỏng ở mục 6 (CV 25 %, thay đổi 2 lần) cho thấy ba gel mỗi nhóm gần như không phát hiện được gì sau hiệu chỉnh FDR, còn tám gel mỗi nhóm phát hiện trung bình 18 trên 20 spot thật.

## Tài liệu tham khảo

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Arora, P. S., Yamagiwa, H., Srivastava, A., Bolander, M. E., & Sarkar, G. (2005). Comparative evaluation of two two-dimensional gel electrophoresis image analysis software applications using synovial fluids from patients with joint disease. *Journal of Orthopaedic Science, 10*(2), 160–166. https://doi.org/10.1007/s00776-004-0878-0

Bandow, J. E., Baker, J. D., Berth, M., Painter, C., Sepulveda, O. J., Clark, K. A., Kilty, I., & VanBogelen, R. A. (2008). Improved image analysis workflow for 2-D gels enables large-scale 2-D gel-based proteomics studies – COPD biomarker discovery study. *Proteomics, 8*(15), 3030–3041. https://doi.org/10.1002/pmic.200701184

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological), 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Berth, M., Moser, F. M., Kolbe, M., & Bernhardt, J. (2007). The state of the art in the analysis of two-dimensional gel electrophoresis images. *Applied Microbiology and Biotechnology, 76*(6), 1223–1243. https://doi.org/10.1007/s00253-007-1128-0

Clark, B. N., & Gutstein, H. B. (2008). The myth of automated, high-throughput two-dimensional gel analysis. *Proteomics, 8*(6), 1197–1203. https://doi.org/10.1002/pmic.200700709

Dowsey, A. W., Dunn, M. J., & Yang, G.-Z. (2003). The role of bioinformatics in two-dimensional gel electrophoresis. *Proteomics, 3*(8), 1567–1596. https://doi.org/10.1002/pmic.200300459

Görg, A., Weiss, W., & Dunn, M. J. (2004). Current two-dimensional electrophoresis technology for proteomics. *Proteomics, 4*(12), 3665–3685. https://doi.org/10.1002/pmic.200401031

Horgan, G. W. (2007). Sample size and replication in 2D gel electrophoresis studies. *Journal of Proteome Research, 6*(7), 2884–2887. https://doi.org/10.1021/pr070114a

Hunt, S. M. N., Thomas, M. R., Sebastian, L. T., Pedersen, S. K., Harcourt, R. L., Sloane, A. J., & Wilkins, M. R. (2005). Optimal replication and the importance of experimental design for gel-based quantitative proteomics. *Journal of Proteome Research, 4*(3), 809–819. https://doi.org/10.1021/pr049758y

Karp, N. A., Feret, R., Rubtsov, D. V., & Lilley, K. S. (2008). Comparison of DIGE and post-stained gel electrophoresis with both traditional and SameSpots analysis for quantitative proteomics. *Proteomics, 8*(5), 948–960. https://doi.org/10.1002/pmic.200700812

Karp, N. A., Griffin, J. L., & Lilley, K. S. (2005b). Application of partial least squares discriminant analysis to two-dimensional difference gel studies in expression proteomics. *Proteomics, 5*(1), 81–90. https://doi.org/10.1002/pmic.200400881

Karp, N. A., Kreil, D. P., & Lilley, K. S. (2004). Determining a significant change in protein expression with DeCyder during a pair-wise comparison using two-dimensional difference gel electrophoresis. *Proteomics, 4*(5), 1421–1432. https://doi.org/10.1002/pmic.200300681

Karp, N. A., & Lilley, K. S. (2007). Design and analysis issues in quantitative proteomics studies. *Proteomics, 7*(Suppl. 1), 42–50. https://doi.org/10.1002/pmic.200700683

Karp, N. A., Spencer, M., Lindsay, H., O'Dell, K., & Lilley, K. S. (2005a). Impact of replicate types on proteomic expression analysis. *Journal of Proteome Research, 4*(5), 1867–1871. https://doi.org/10.1021/pr050084g

Mahon, P., & Dupree, P. (2001). Quantitative and reproducible two-dimensional gel analysis using Phoretix 2D Full. *Electrophoresis, 22*(10), 2075–2085. https://doi.org/10.1002/1522-2683(200106)22:10<2075::AID-ELPS2075>3.0.CO;2-C

Marengo, E., Robotti, E., Antonucci, F., Cecconi, D., Campostrini, N., & Righetti, P. G. (2005). Numerical approaches for quantitative analysis of two-dimensional maps: A review of commercial software and home-made systems. *Proteomics, 5*(3), 654–666. https://doi.org/10.1002/pmic.200401015

Millioni, R., Miuzzo, M., Sbrignadello, S., Murphy, E., Puricelli, L., Tura, A., Bertacco, E., Rattazzi, M., Iori, E., & Tessari, P. (2010b). Delta2D and Proteomweaver: Performance evaluation of two different approaches for 2-DE analysis. *Electrophoresis, 31*(8), 1311–1317. https://doi.org/10.1002/elps.200900766

Millioni, R., Puricelli, L., Sbrignadello, S., Iori, E., Murphy, E., & Tessari, P. (2012). Operator- and software-related post-experimental variability and source of error in 2-DE analysis. *Amino Acids, 42*(5), 1583–1590. https://doi.org/10.1007/s00726-011-0873-7

Millioni, R., Sbrignadello, S., Tura, A., Iori, E., Murphy, E., & Tessari, P. (2010a). The inter- and intra-operator variability in manual spot segmentation and its effect on spot quantitation in two-dimensional electrophoresis analysis. *Electrophoresis, 31*(10), 1739–1742. https://doi.org/10.1002/elps.200900674

Molloy, M. P., Brzezinski, E. E., Hang, J., McDowell, M. T., & VanBogelen, R. A. (2003). Overcoming technical variation and biological variation in quantitative proteomics. *Proteomics, 3*(10), 1912–1919. https://doi.org/10.1002/pmic.200300534

Morris, J. S., & Gutstein, H. B. (2016). Detection and quantification of protein spots by Pinnacle. In *2-D PAGE map analysis* (Methods in Molecular Biology, Vol. 1384, pp. 185–201). Springer New York. https://doi.org/10.1007/978-1-4939-3255-9_11

Raman, B., Cheung, A., & Marten, M. R. (2002). Quantitative comparison and evaluation of two commercially available, two-dimensional electrophoresis image analysis software packages, Z3 and Melanie. *Electrophoresis, 23*(14), 2194–2202. https://doi.org/10.1002/1522-2683(200207)23:14<2194::AID-ELPS2194>3.0.CO;2-#

Rosengren, A. T., Salmi, J. M., Aittokallio, T., Westerholm, J., Lahesmaa, R., Nyman, T. A., & Nevalainen, O. S. (2003). Comparison of PDQuest and Progenesis software packages in the analysis of two-dimensional electrophoresis gels. *Proteomics, 3*(10), 1936–1946. https://doi.org/10.1002/pmic.200300544

Stanislaus, R., Chen, C., Franklin, J., Arthur, J., & Almeida, J. S. (2005). AGML Central: Web based gel proteomic infrastructure. *Bioinformatics, 21*(9), 1754–1757. https://doi.org/10.1093/bioinformatics/bti246

Stessl, M., Noe, C. R., & Lachmann, B. (2009). Influence of image-analysis software on quantitation of two-dimensional gel electrophoresis data. *Electrophoresis, 30*(2), 325–328. https://doi.org/10.1002/elps.200800213

Storey, J. D., & Tibshirani, R. (2003). Statistical significance for genomewide studies. *Proceedings of the National Academy of Sciences, 100*(16), 9440–9445. https://doi.org/10.1073/pnas.1530509100

Wheelock, Å. M., & Buckpitt, A. R. (2005). Software-induced variance in two-dimensional gel electrophoresis image analysis. *Electrophoresis, 26*(23), 4508–4520. https://doi.org/10.1002/elps.200500253
