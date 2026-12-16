---
title: 'SEO và quảng cáo tìm kiếm: Google xếp hạng, đấu giá và doanh số tăng thêm thật'
type: article
tags:
  - article
  - business
  - seo
  - paid-search
  - incrementality
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 02 - Attract and Engage
  Customers with Digital Marketing.md
url: /blog/attract-and-engage-customers-with-digital-marketing/
topic: business
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 2
translationUrl: /en/blog/attract-and-engage-customers-with-digital-marketing/
translationTitle: >-
  SEO and Search Ads: How Google Ranks, Runs Ad Auctions, and What Ads Really
  Add
description: >-
  Google xếp hạng organic và đấu giá quảng cáo thế nào, Ad Rank là gì, và quảng
  cáo tìm kiếm tạo thêm bao nhiêu doanh số theo các thí nghiệm.
isIndex: false
---
Google Search đưa một trang lên kết quả theo hai cơ chế tách biệt. Kết quả miễn phí (organic) được xếp qua ba giai đoạn crawling, indexing và serving, dựa trên hàng trăm tín hiệu; quảng cáo được xếp bằng một phiên đấu giá, trong đó giá đặt được cân với chất lượng. Google nói rõ không nhận tiền để xếp hạng organic cao hơn, và Quality Score (thang 1–10) không phải đầu vào của phiên đấu giá. Câu hỏi khó hơn là quảng cáo tạo thêm được bao nhiêu: khi eBay tắt quảng cáo cho các truy vấn có chữ "eBay", khoảng 99,5% lượt click mất đi được kết quả organic ngay bên dưới bù lại (Blake et al., 2014). Bài này viết cho marketer và chủ doanh nghiệp nhỏ đang chạy Google Ads: giải thích hai cơ chế bằng ví dụ số chạy được, rồi tổng hợp bằng chứng về phần doanh số quảng cáo tìm kiếm thực sự tạo thêm.

<div class="callout callout-summary">
<p class="callout-title">Tóm tắt nhanh</p>

- **Organic**: crawl, index rồi xếp hạng theo năm nhóm yếu tố; link là tín hiệu chất lượng từ thời PageRank (Brin & Page, 1998).
- **Paid**: mỗi vị trí quảng cáo là một phiên đấu giá; Ad Rank gồm sáu yếu tố, giá mỗi click thường thấp hơn giá đặt tối đa.
- **Incrementality**: doanh số "được quy cho quảng cáo" không phải doanh số do quảng cáo tạo ra.
- **Ngoại lệ quan trọng**: khi đối thủ đặt giá trên tên bạn, không quảng cáo có thể mất 18–42% click (Simonov et al., 2018).
- **Cách làm**: tắt quảng cáo theo vùng, so với nhóm đối chứng bằng difference-in-differences.

</div>

## 1. Hai cơ chế trên cùng một trang kết quả

Tối ưu hoá công cụ tìm kiếm (search engine optimization, SEO) là làm cho trang của bạn xuất hiện trong kết quả miễn phí. Marketing trên công cụ tìm kiếm (search engine marketing, SEM) thường được hiểu là trả tiền để quảng cáo hiện ở các vị trí có nhãn "Sponsored". Hai loại nằm chung một trang kết quả (search engine results page, SERP) nhưng theo hai logic khác nhau. Organic xếp theo mức liên quan và chất lượng ước lượng. Paid xếp theo đấu giá.

Lấy ví dụ một tiệm hoa địa phương. Khi ai đó gõ tên tiệm, trang web của tiệm đã đứng đầu kết quả organic, vậy mà tiệm vẫn trả tiền quảng cáo cho chính cái tên đó. Báo cáo Google Ads trông rất đẹp: tỉ lệ click cao, nhiều đơn, chi phí mỗi click rẻ. Câu hỏi không ai đặt ra là nếu tắt quảng cáo thì bao nhiêu người vẫn bấm vào kết quả organic ngay bên dưới và vẫn mua. Người gõ đúng tên tiệm thường đã định mua ở tiệm. Nhưng nếu một chuỗi hoa lớn đang đặt giá trên tên tiệm, tắt quảng cáo có thể nhường vị trí đầu cho chính đối thủ đó.

Mục 2 giải thích Google xếp hạng kết quả organic thế nào. Mục 3 nói về đấu giá quảng cáo. Mục 4 tổng hợp bằng chứng thí nghiệm về phần quảng cáo thực sự tạo thêm, và mục 5 biến bằng chứng đó thành quy trình tự kiểm tra. Mục 6 ghi nguồn và phạm vi của năm con số hay được trích. [Bài về phễu marketing](/blog/foundations-of-digital-marketing-and-e-commerce/) đã bàn về customer journey; bài này đi vào đúng khoảnh khắc người mua gõ truy vấn.

## 2. Organic search: từ PageRank đến các hệ thống xếp hạng hiện nay

### 2.1. Ba giai đoạn: crawling, indexing, serving

Không có danh bạ trung tâm nào chứa mọi trang web. Google tìm URL mới bằng cách xem lại các trang đã biết, đi theo link từ các trang đó và đọc sitemap mà chủ site gửi lên. Googlebot render trang và chạy JavaScript bằng một phiên bản Chrome gần đây (Google Search Central, n.d.-a).

Ở giai đoạn indexing, Google phân tích văn bản, hình ảnh và thẻ của trang. Các trang có nội dung giống nhau bị gom thành cụm, và Google chọn một trang đại diện gọi là canonical. Index không được bảo đảm: trang được crawl chưa chắc đã vào index. Khi có truy vấn, Google tìm các trang khớp trong index và xếp theo mức liên quan, dựa trên "hàng trăm yếu tố", trong đó có vị trí, ngôn ngữ và thiết bị của người dùng (Google Search Central, n.d.-a).

```mermaid
flowchart TB
    A[Crawling: tìm URL qua link, sitemap] --> B[Indexing: phân tích, chọn canonical]
    B --> C[Serving: xếp hạng theo truy vấn]
    A -.-> X[Không crawl được]
    B -.-> Y[Không vào index]
```

Mỗi giai đoạn hỏng theo một kiểu riêng. Trang sản phẩm mới không có link nội bộ, lại không có trong sitemap, có thể không bao giờ được tìm thấy. Ba URL cho cùng một sản phẩm sẽ bị gom thành một cụm, và URL Google chọn làm canonical chưa chắc là URL bạn muốn. Vì vậy câu hỏi "tại sao trang không lên top" nên tách thành ba: Google đã tìm thấy trang chưa, đã index chưa, và trang có phải câu trả lời tốt nhất cho truy vấn không.

Với người làm marketing, có một câu cần nhớ: Google viết rằng họ không nhận tiền để crawl một site thường xuyên hơn hay xếp hạng nó cao hơn (Google Search Central, n.d.-a). Đó là ranh giới giữa organic và paid. Tiền mua được chỗ trong khung quảng cáo, không mua được thứ hạng ở phần kết quả bên dưới.

### 2.2. Link như một lá phiếu: ý tưởng PageRank

Năm 1998, Brin và Page công bố kiến trúc của nguyên mẫu Google cùng thuật toán PageRank. Ý tưởng gốc khá gọn: một trang quan trọng nếu được nhiều trang quan trọng khác trỏ tới. Mỗi trang chia đều "điểm" của nó cho các trang nó link tới. Mô hình hình dung một người lướt web ngẫu nhiên (random surfer), cứ bấm link ngẫu nhiên và thỉnh thoảng nhảy sang một trang bất kỳ. PageRank của một trang là xác suất người đó đang ở trang ấy. Hệ số tắt dần (damping factor) $d$ là xác suất tiếp tục bấm link; Brin và Page thường đặt $d = 0{,}85$ (Brin & Page, 1998).

Dạng chuẩn hoá thường dùng, với $N$ trang và $C(T)$ là số link đi ra từ trang $T$:

$$PR(A) = \frac{1-d}{N} + d \sum_{T \to A} \frac{PR(T)}{C(T)}$$

Bài báo gốc viết số hạng đầu là $1-d$, không chia $N$; hai cách chỉ khác nhau một hằng số nhân. Đoạn code dưới đây tính PageRank cho một đồ thị bốn trang giả định.

```python
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": ["C"]}
pages = sorted(links)
N, d = len(pages), 0.85
pr = {p: 1 / N for p in pages}          # vòng 0: chia đều
for _ in range(30):
    new = {p: (1 - d) / N for p in pages}
    for src, outs in links.items():
        for dst in outs:
            new[dst] += d * pr[src] / len(outs)
    pr = new
print({p: round(v, 3) for p, v in pr.items()})
# {'A': 0.373, 'B': 0.196, 'C': 0.394, 'D': 0.038}
```

![PageRank qua các vòng lặp trên đồ thị bốn trang giả định (minh hoạ, tự tính)](/vault-assets/bv-02-attract-and-engage-customers-with-dig-1-f62d2a34.webp)
*Hình 1. PageRank qua các vòng lặp trên đồ thị bốn trang giả định (minh hoạ, tự tính).*

C nhận link từ ba trang nên điểm cao nhất. A chỉ nhận một link, nhưng link đó đến từ C, trang quan trọng nhất, nên A đứng thứ hai. D không được ai trỏ tới, chỉ còn phần nền $(1-d)/N$. PageRank vì thế khác với việc đếm link. Một link từ trang quan trọng nặng hơn nhiều link từ trang vô danh, và trang nào link ra càng nhiều thì mỗi link chia được càng ít điểm.

Google hiện vẫn liệt kê PageRank trong các hệ thống xếp hạng cốt lõi, kèm lời lưu ý rằng cách nó vận hành đã thay đổi nhiều từ khi ra đời (Google Search Central, n.d.-b). Trang giải thích cách tạo kết quả của Google coi việc các trang nổi bật khác link tới hoặc nhắc tới một nội dung là dấu hiệu nội dung đó đáng tin (Google, n.d.). Còn link chiếm bao nhiêu phần trong xếp hạng hiện nay thì không nguồn công khai nào cho biết.

### 2.3. Năm nhóm yếu tố, page experience và truy vấn chưa từng thấy

Google công bố năm nhóm yếu tố quyết định kết quả: ý nghĩa của truy vấn (meaning of your query), mức liên quan (relevance), chất lượng (quality), khả năng sử dụng (usability), ngữ cảnh và cài đặt (context and settings). Phản hồi từ quy trình đánh giá chất lượng tìm kiếm (search quality evaluation) được dùng để cải thiện cách hệ thống đánh giá chất lượng (Google, n.d.). Với truy vấn "hoa sinh nhật giao trong ngày", nhóm cuối thường quyết định tất cả: tiệm ở thành phố khác, trang có tốt đến đâu, cũng không giao trong ngày được.

Trải nghiệm trang (page experience) hay bị hiểu là một yếu tố xếp hạng riêng. Google hiện viết rằng không có một tín hiệu page experience duy nhất. Các hệ thống cốt lõi xem xét nhiều tín hiệu liên quan; Core Web Vitals có được dùng trong xếp hạng, nhưng điểm tốt không bảo đảm thứ hạng cao (Google Search Central, n.d.-c). Hệ thống helpful content cũng đã được nhập vào hệ thống cốt lõi từ tháng 3/2024 (Google Search Central, n.d.-b). "Viết cho người đọc trước" giờ là một phần của cách xếp hạng chung, không còn là một bản cập nhật tách riêng.

Năm 2018, Ben Gomes của Google viết rằng 15% truy vấn mỗi ngày là truy vấn Google chưa từng thấy (never seen before) (Gomes, 2018). Không bảng tra từ khoá cố định nào xếp hạng được những truy vấn đó; hệ thống phải hiểu ý định đằng sau câu chữ. Đây là số năm 2018 do Google tự công bố, và hệ quả của nó lan sang cả quảng cáo (mục 3.4).

## 3. Paid search: đấu giá vị trí hoạt động thế nào

### 3.1. Từ "trả giá cao nhất thì thắng" đến đấu giá giá thứ hai tổng quát

Mỗi truy vấn có vài vị trí quảng cáo, vị trí càng cao càng nhận nhiều click. Nhà quảng cáo được xếp theo giá đặt nhân với chất lượng. Mỗi người chỉ trả mức tối thiểu đủ giữ vị trí của mình, và mức đó do người xếp ngay dưới quyết định. Cơ chế này gọi là đấu giá giá thứ hai tổng quát (generalized second-price auction, GSP) (Edelman et al., 2007; Varian, 2007).

GSP trông giống cơ chế Vickrey–Clarke–Groves (VCG), nơi trả giá thật là chiến lược tốt nhất, nhưng tính chất thì khác hẳn. Edelman et al. (2007) chỉ ra GSP thường không có cân bằng chiến lược trội, và trả giá thật không phải là cân bằng. Phiên bản "đấu giá kiểu Anh tổng quát" tương ứng có cân bằng duy nhất, với payoff giống VCG. Varian (2007) độc lập mô hình hoá cùng bài toán bằng cân bằng Nash đối xứng (symmetric Nash equilibrium). Mô hình của ông có tính việc Google xếp quảng cáo theo tích chất lượng và giá đặt, và được so với giá quan sát được của Google.

Ví dụ dưới đây dùng ba nhà quảng cáo, hai vị trí và điểm chất lượng giả định. Đây là minh hoạ, không phải công thức chính thức của Google.

```python
import pandas as pd
ads = pd.DataFrame({
    "advertiser": ["A", "B", "C"],
    "bid": [4.00, 2.50, 3.00],      # giá đặt tối đa (USD/click)
    "quality": [0.5, 0.9, 0.6],     # điểm chất lượng giả định
})
ads["score"] = ads["bid"] * ads["quality"]
ads = ads.sort_values("score", ascending=False).reset_index(drop=True)
slots = 2
cpc = []
for i in range(len(ads)):
    if i >= slots:
        cpc.append(None)            # không có vị trí
    else:
        nxt = ads.loc[i + 1, "score"] if i + 1 < len(ads) else 0
        cpc.append(round(nxt / ads.loc[i, "quality"] + 0.01, 2))
ads["position"] = pd.array([i + 1 if i < slots else None for i in range(len(ads))], dtype="Int64")
ads["cpc"] = cpc
print(ads)
```

| Nhà quảng cáo | Giá đặt (USD) | Chất lượng | Điểm = giá × chất lượng | Vị trí | CPC phải trả (USD) |
| --- | --- | --- | --- | --- | --- |
| B | 2,50 | 0,9 | 2,25 | 1 | 2,23 |
| A | 4,00 | 0,5 | 2,00 | 2 | 3,61 |
| C | 3,00 | 0,6 | 1,80 | không | – |

*Bảng 1. Ví dụ đấu giá giá thứ hai có trọng số chất lượng (tự tính, minh hoạ).*

A đặt giá cao nhất nhưng chỉ đứng thứ hai, và trả 3,61 USD mỗi click, đắt hơn B ở vị trí đầu (2,23 USD). Giá B trả bằng điểm của A chia cho chất lượng của B, cộng một cent. Có hai bài học ở đây. Giá bạn trả phụ thuộc vào người đứng ngay dưới. Và chất lượng thay thế được một phần giá đặt: nếu A giữ giá 4,00 USD nhưng nâng chất lượng lên 0,6, điểm thành 2,40, A lên vị trí đầu và trả 2,25 / 0,6 + 0,01 = 3,76 USD, vẫn thấp hơn giá đặt 4,00 USD.

Vì sao trả giá thật không phải chiến lược tốt nhất? Giả sử một nhà quảng cáo lãi gộp 4 USD mỗi click. Vị trí 1 mang 100 click với giá 3,50 USD, lãi 100 × (4 − 3,50) = 50 USD. Vị trí 2 mang 60 click với giá 2,00 USD, lãi 60 × (4 − 2,00) = 120 USD. Người này có lợi khi đặt giá thấp hơn giá trị thật để rơi xuống vị trí 2. Mô hình của hai bài báo vẫn là bản đơn giản hoá. Đấu giá thật của Google có ngưỡng, có phiên riêng cho từng vị trí, và giá thường do máy đặt (Google Ads Help, n.d.-a, n.d.-c).

### 3.2. Ad Rank và Quality Score theo mô tả hiện tại của Google

Google chạy phiên đấu giá riêng cho từng vị trí: quảng cáo ở vị trí trên cùng được chọn bằng một phiên khác với quảng cáo ở vị trí bên dưới. Ad Rank quyết định quảng cáo có được hiển thị không và hiển thị ở đâu. Nó gồm sáu yếu tố: giá đặt; chất lượng quảng cáo và landing page; ngưỡng Ad Rank; mức cạnh tranh của phiên đấu giá; ngữ cảnh của lượt tìm kiếm; và tác động dự kiến của ad assets cùng các định dạng khác (Google Ads Help, n.d.-a). Giá mỗi click thực tế thường thấp hơn giá đặt tối đa, đúng với logic GSP.

| Ad Rank | Vượt ngưỡng 0? | Vượt ngưỡng 40? | Kết quả |
| --- | --- | --- | --- |
| 80, 50 | có | có | vị trí trên cùng |
| 30, 10 | có | không | vị trí bên dưới |
| −10, −30, −35 | không | không | không hiển thị |

*Bảng 2. Ví dụ ngưỡng Ad Rank của Google: ngưỡng hiển thị 0, ngưỡng vị trí trên cùng 40 (vẽ lại từ Google Ads Help, n.d.-a).*

Bảng 2 cho thấy hai điều mô hình GSP không có. Quảng cáo phải vượt ngưỡng mới được hiện. Ngưỡng cho vị trí trên cùng lại cao hơn, nên quảng cáo có Ad Rank 30 đủ để hiện nhưng không lên được đầu trang, dù chỉ có hai quảng cáo đứng trên nó. Ad Rank còn tính tác động dự kiến của ad assets (tên hiện tại của ad extensions), như số điện thoại hay link phụ.

Quality Score là thang 1–10 ở cấp từ khoá, gồm ba thành phần: tỉ lệ click dự kiến (expected CTR), mức liên quan của quảng cáo (ad relevance) và trải nghiệm landing page. Mỗi thành phần được so với các nhà quảng cáo khác có quảng cáo hiện cho cùng truy vấn trong 90 ngày gần nhất. Google viết: "Quality Score is not an input in the ad auction" (Google Ads Help, n.d.-b). Nên tách hai thứ hay bị gộp làm một. Chất lượng ước lượng tại thời điểm đấu giá là một đầu vào của Ad Rank. Quality Score là chỉ báo chẩn đoán, giống đèn báo trên bảng đồng hồ xe: nó cho biết từ khoá nào có quảng cáo hay landing page yếu, nhưng chỉnh đèn báo không làm xe chạy nhanh hơn.

### 3.3. Smart Bidding và AI Max: ai đặt giá?

Smart Bidding là nhóm chiến lược dùng AI của Google để tối ưu conversion hoặc giá trị conversion trong từng phiên đấu giá ("auction-time bidding"). Có bốn chiến lược: Target CPA, Target ROAS, Maximize conversions và Maximize conversion value. Tín hiệu đầu vào gồm thiết bị, vị trí, thời điểm, danh sách remarketing, trình duyệt, hệ điều hành và truy vấn thực tế. Từ tháng 6/2026, "Maximize conversions with a Target CPA" đổi nhãn thành "Target CPA", Target ROAS cũng vậy; cách đặt giá không đổi (Google Ads Help, n.d.-c).

AI Max for Search campaigns gom ba việc: khớp truy vấn rộng hơn, tuỳ chỉnh tiêu đề và mô tả, mở rộng final URL. Nền của nó là broad match và công nghệ không cần từ khoá. Theo số Google tự công bố, nhà quảng cáo bật AI Max thường có thêm 14% conversion ở mức CPA hoặc ROAS tương tự; số này lấy từ dữ liệu nội bộ năm 2025, không tính ngành bán lẻ (Google Ads Help, n.d.-d).

Chỗ đáng nghĩ kỹ là mục tiêu tối ưu. Hệ thống tối ưu conversion được quy cho quảng cáo, tức conversion xảy ra sau một click. Mà người dễ chuyển đổi nhất sau click thường là người đã định mua sẵn. Từ đó có một giả thuyết đáng kiểm tra: hệ thống có thể dồn ngân sách vào đúng nhóm mà thí nghiệm eBay ở mục 4.2 cho thấy quảng cáo gần như không tác động (Blake et al., 2015). Chưa có nghiên cứu công khai nào đo trực tiếp điều này với Smart Bidding. Với tài khoản của bạn, chỉ nhóm đối chứng (mục 5) mới trả lời được.

### 3.4. Từ khoá, match type và close variants

Broad, phrase, exact match và negative keyword vẫn là công cụ cơ bản. Ranh giới giữa chúng thì ngày càng lỏng, một phần vì tỉ lệ truy vấn mới cao (Gomes, 2018), một phần vì các hệ thống như AI Max cần không gian truy vấn rộng hơn (Google Ads Help, n.d.-d). Báo cáo search terms vì vậy đáng xem không kém danh sách từ khoá: nó cho biết quảng cáo của bạn thực sự hiện cho những câu nào.

## 4. Paid search thực sự tạo thêm bao nhiêu? Tổng quan bằng chứng

### 4.1. Doanh số được quy cho quảng cáo không phải doanh số do quảng cáo tạo ra

Báo cáo Google Ads đếm một conversion khi người dùng click quảng cáo rồi mua. Con số đó trả lời "bao nhiêu đơn đi qua quảng cáo". Nó không trả lời "bao nhiêu đơn sẽ mất nếu không có quảng cáo".

Lý do là click quảng cáo và hành vi mua đi cùng nhau. Người đã định mua vừa hay tìm kiếm vừa hay mua, nên các ước lượng phi thực nghiệm phóng đại lợi nhuận của paid search (Blake et al., 2015). Đo đúng cũng khó về mặt thống kê. Lewis và Rao (2015) phân tích 25 thí nghiệm lớn với nhà bán lẻ và công ty môi giới Mỹ, tổng chi 2,8 triệu USD. Khoảng tin cậy trung vị của ROI rộng hơn 100 điểm phần trăm, vì doanh số từng người biến động rất mạnh so với số tiền quảng cáo chi cho mỗi người. Một thí nghiệm đủ thông tin có thể cần hơn 10 triệu person-weeks.

Định nghĩa dùng trong bài này và các bài sau của loạt: tác động gia tăng (incremental effect) là chênh lệch kết quả giữa có và không có quảng cáo, đo bằng một nhóm đối chứng không thấy quảng cáo. Các thiết kế để tạo nhóm đối chứng, như difference-in-differences hay regression discontinuity, được trình bày kỹ hơn ở [Causal Inference](/blog/causal-inference/).

### 4.2. Thí nghiệm eBay (Blake, Nosko và Tadelis, 2015)

Blake, Nosko và Tadelis làm hai thí nghiệm thực địa lớn với eBay. Thí nghiệm thứ nhất nhắm vào từ khoá thương hiệu (brand keyword). eBay ngừng quảng cáo cho các truy vấn chứa chữ "eBay" trên Yahoo! và MSN, nhưng vẫn quảng cáo trên Google để làm đối chứng. Ước lượng difference-in-differences giữa các nền tảng cho thấy khoảng 99,5% click mất đi được organic bù lại. Một thử nghiệm tiếp theo trên Google và một thử nghiệm ở Đức cho kết quả tương tự (Blake et al., 2014). Bản đăng trên Econometrica tóm tắt rằng quảng cáo theo từ khoá thương hiệu "không có lợi ích ngắn hạn đo được" (no measurable short-term benefits) (Blake et al., 2015).

Thí nghiệm thứ hai nhắm vào từ khoá không chứa thương hiệu (non-brand). eBay dừng toàn bộ quảng cáo non-brand ở 68 vùng thị trường (designated market area, DMA) của Mỹ, khoảng 30% số DMA, trong 60 ngày, và so với 65 DMA đối chứng được ghép cặp theo xu hướng lịch sử. Việc chia vùng không hoàn toàn ngẫu nhiên, nên tác giả dùng difference-in-differences: so mức thay đổi doanh số trước và sau ở vùng tắt quảng cáo với mức thay đổi ở vùng đối chứng (Blake et al., 2014).

```mermaid
flowchart TB
    E[eBay] --> B1[Brand: tắt trên Yahoo! và MSN]
    E --> N1[Non-brand: tắt ở 68 DMA]
    B1 --> B2[Google vẫn chạy, làm đối chứng]
    N1 --> N2[65 DMA đối chứng, 60 ngày]
    B2 --> R1[~99,5% click được organic bù]
    N2 --> R2[ROI ước lượng −63%]
```

*Hình 2. Thiết kế hai thí nghiệm của eBay, vẽ lại từ mô tả trong Blake et al. (2014, 2015).*

Với non-brand, quảng cáo có tác động dương với người dùng mới và người ít mua. Với khách mua thường xuyên, nhóm chiếm phần lớn chi phí quảng cáo, thì không có tác động đo được (Blake et al., 2015). Tính chung, lợi nhuận trung bình của quảng cáo non-brand là âm: bản working paper ước lượng ROI −63%, khoảng tin cậy 95% từ −124% đến −3%. Cũng trên dữ liệu đó, một hồi quy OLS thông thường của doanh số theo chi tiêu quảng cáo cho ROI trên 1.400% (Blake et al., 2014). Khoảng cách giữa hai con số này chính là mức phóng đại nói ở mục 4.1, đo bằng tiền.

Kết quả có giới hạn rõ. eBay có độ nhận diện rất cao, và thí nghiệm chỉ đo ngắn hạn. Nó không chứng minh quảng cáo tìm kiếm vô ích. Điều nó cho thấy hẹp hơn: với một thương hiệu đã đứng đầu organic và không bị đối thủ chen vào, quảng cáo trên chính tên thương hiệu chủ yếu mua lại những click vốn đã có.

### 4.3. Bằng chứng ngược chiều và điều kiện biên

Simonov, Nosko và Rao (2018) mở rộng câu hỏi bằng các thí nghiệm lớn trên Bing với dữ liệu của hàng nghìn thương hiệu, và thêm một biến thí nghiệm eBay không có: đối thủ. Khi không đối thủ nào đặt giá trên tên thương hiệu, brand ads làm tăng click 1–4%, có ý nghĩa thống kê; thương hiệu càng lớn thì mức tăng càng nhỏ. Tính ra, chi phí cho mỗi click tăng thêm cao hơn đáng kể so với các từ khoá khác. Bức tranh đổi hẳn khi có đối thủ. Nếu thương hiệu vẫn quảng cáo, đối thủ ở vị trí 2–4 chỉ lấy được 1–5% click. Nếu thương hiệu không tự quảng cáo, đối thủ lấy 18–42% click. Vì vậy ROI của quảng cáo phòng thủ trên chính tên thương hiệu là dương rõ rệt. Tiệm hoa ở mục 1, nếu bị một chuỗi lớn đặt giá trên tên, thuộc đúng trường hợp này.

Dai, Kim và Luca (2023) hỏi loại doanh nghiệp nào được lợi. Trong thí nghiệm với Yelp trên 18.294 nhà hàng, 7.209 nhà hàng được chọn ngẫu nhiên nhận miễn phí gói quảng cáo chuẩn trong 3 tháng. Ý định mua tăng trung bình 7–19%, số review tăng khoảng 5%. Lợi ích lớn hơn ở nhà hàng độc lập, được đánh giá cao, nhiều review và nhiều traffic organic trước thí nghiệm. Kết quả này đi ngược trực giác "mạnh về organic thì quảng cáo vô ích", dù cần nhớ đây là Yelp chứ không phải Google Search.

Chan, Yuan, Koehler và Kumar (2011), nhóm thống kê của Google, đưa ra con số đối lập. Từ hơn 400 nghiên cứu tạm dừng quảng cáo (Search Ads Pause Studies), trung bình 89% click quảng cáo không được organic bù lại khi tạm dừng. Cần đọc con số này kèm bối cảnh: đây là mô hình ước lượng trên các tài khoản tự tạm dừng, không ngẫu nhiên, đo click chứ không đo doanh số, và tác giả làm cho bên bán quảng cáo. Kết quả không nhất thiết mâu thuẫn với eBay. Có thể phần lớn nhà quảng cáo trong mẫu không có vị thế organic như eBay, nhưng bản tóm tắt công khai không đủ chi tiết để khẳng định.

### 4.4. Bằng chứng quan sát: vị trí, organic và từ khoá chung

Về vị trí quảng cáo, ba nghiên cứu cho ba câu trả lời. Ghose và Yang (2009) dùng panel sáu tháng của một nhà bán lẻ và thấy conversion rate cao nhất ở đầu trang. Agarwal, Hosanagar và Smith (2011) làm thí nghiệm thực địa và thấy CTR giảm theo vị trí nhưng conversion rate tăng, nên vị trí đầu chưa chắc lãi nhất. Narayanan và Kalyanam (2015) dùng regression discontinuity và thấy tác động nhân quả của vị trí nhỏ hơn nhiều so với so sánh trung bình, và mạnh hơn với nhà quảng cáo nhỏ. Lý do: so sánh trung bình trộn lẫn tác động của vị trí với tác động của việc ai đang đứng ở vị trí đó (xem [Statistic and Regression](/blog/statistic-and-regression/) về selection bias).

Yang và Ghose (2010) thấy click organic và paid bổ sung cho nhau, và tác động của organic lên paid mạnh gấp 3,5 lần chiều ngược lại. Kết quả chính đến từ mô hình hierarchical Bayesian trên dữ liệu một chuỗi bán lẻ. Một thí nghiệm thực địa đi kèm cho thấy tổng CTR, conversion rate và doanh thu cao hơn khi có cả hai. Khác eBay, đây là một nhà bán lẻ có thương hiệu bình thường.

Rutz và Bucklin (2011), với dữ liệu một chuỗi khách sạn, thấy tìm kiếm generic làm tăng tìm kiếm có tên thương hiệu về sau, còn chiều ngược lại thì không. Chấm từ khoá generic chỉ bằng conversion trực tiếp vì vậy sẽ đánh giá thấp nó.

### 4.5. Tổng hợp: khi nào paid search có khả năng tạo thêm doanh số

Bảng 3 gom kết quả theo tình huống. Cột thứ hai là mức tương đối, không áp dụng nguyên xi cho mọi tài khoản.

| Tình huống | Mức tạo thêm | Nguồn | Thiết kế |
| --- | --- | --- | --- |
| Brand, không đối thủ, đã đứng đầu organic | rất thấp (~99,5% click được bù; +1–4% click) | Blake et al. (2014, 2015); Simonov et al. (2018) | thí nghiệm, DiD |
| Brand, có đối thủ đặt giá | cao: không quảng cáo mất 18–42% click | Simonov et al. (2018) | thí nghiệm |
| Non-brand, khách mới hoặc ít mua | dương | Blake et al. (2015) | DiD theo vùng |
| Non-brand, khách quen | gần bằng 0 | Blake et al. (2015) | DiD theo vùng |
| Nhà hàng độc lập, nhiều review tốt (Yelp) | dương, lớn hơn nhóm khác | Dai et al. (2023) | RCT |
| Trang chưa có thứ hạng organic | phần lớn click không được bù | Chan et al. (2011) | mô hình, không ngẫu nhiên |

*Bảng 3. Khi nào quảng cáo tìm kiếm có khả năng tạo thêm doanh số (tự tổng hợp).*

Các dòng trong bảng có chung một điểm. Quảng cáo tạo thêm nhiều nhất khi nó chạm tới người chưa định mua của bạn, hoặc khi có người khác sẵn sàng chiếm chỗ nếu bạn rút đi.

## 5. Áp dụng: doanh nghiệp nhỏ tự kiểm tra incrementality thế nào

Logic của thí nghiệm eBay dùng được cả ở quy mô nhỏ, miễn là bạn bán hàng ở nhiều vùng.

1. **Trả lời hai câu hỏi trước.** Trang của bạn đã đứng đầu organic cho tên thương hiệu chưa? Báo cáo Auction Insights trong Google Ads có cho thấy đối thủ đặt giá trên tên bạn không? Nếu có, tắt brand ads là rủi ro (Simonov et al., 2018); nên thử với non-brand trước.
2. **Chia vùng thành hai nhóm.** Ghép các vùng có quy mô và xu hướng giống nhau thành cặp, trong mỗi cặp chọn ngẫu nhiên một vùng tắt quảng cáo (geo holdout). Tạm dừng luân phiên theo tuần cũng được, nhưng yếu hơn.
3. **Ghi vài tuần trước khi tắt**, rồi ước lượng bằng **difference-in-differences**: mức thay đổi của nhóm tắt quảng cáo trừ mức thay đổi của nhóm đối chứng.
4. **Theo dõi click organic** cho tên thương hiệu trong báo cáo Performance của Search Console; phần tăng lên là phần được thay thế.
5. **Tách khách mới và khách quen** nếu có dữ liệu CRM (Blake et al., 2015).

Đoạn code sau mô phỏng thí nghiệm này: 20 vùng, 16 tuần, 10 vùng tắt quảng cáo từ tuần 9. Tác động thật của quảng cáo được đặt là +3% doanh số. Báo cáo "quy cho quảng cáo" thì ghi 25%, vì nó đếm cả người đằng nào cũng mua.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
regions, weeks, pause_week = 20, 16, 9          # tuần 9–16: nhóm thử tắt quảng cáo
rows = []
for r in range(regions):
    group = "test" if r < 10 else "control"
    base = rng.uniform(800, 1200)                # doanh số nền mỗi tuần (USD)
    for w in range(1, weeks + 1):
        ads_on = not (group == "test" and w >= pause_week)
        sales = base * (1 + 0.01 * w)            # xu hướng chung tăng 1%/tuần
        sales *= 1.03 if ads_on else 1.0         # tác động thật của quảng cáo: +3%
        sales *= rng.normal(1, 0.05)             # nhiễu
        attributed = 0.25 * sales if ads_on else 0   # doanh số "được quy cho" quảng cáo
        rows.append((r, group, w, ads_on, sales, attributed))
df = pd.DataFrame(rows, columns=["region", "group", "week", "ads_on", "sales", "attributed"])

# Difference-in-differences: (thử sau − thử trước) − (đối chứng sau − đối chứng trước)
df["post"] = df["week"] >= pause_week
m = df.groupby(["group", "post"])["sales"].mean().unstack()
did = (m.loc["test", True] - m.loc["test", False]) - (m.loc["control", True] - m.loc["control", False])
counterfactual = m.loc["test", True] - did   # doanh số nhóm thử nếu vẫn bật quảng cáo
print("DiD (USD/vùng/tuần):", round(did, 1))                       # -33.1
print("Tác động tương đối:", round(-did / counterfactual * 100, 1), "%")  # 3.0 %
print("Tỉ lệ doanh số được quy cho quảng cáo:",
      round(df.loc[df.ads_on, "attributed"].sum() / df.loc[df.ads_on, "sales"].sum() * 100, 1), "%")  # 25.0 %
```

![Mô phỏng geo holdout: doanh số trung bình mỗi vùng của nhóm tắt quảng cáo và nhóm đối chứng (dữ liệu mô phỏng)](/vault-assets/bv-02-attract-and-engage-customers-with-dig-2-5901ad35.webp)
*Hình 3. Mô phỏng geo holdout: doanh số trung bình mỗi vùng của nhóm tắt quảng cáo và nhóm đối chứng (dữ liệu mô phỏng).*

Difference-in-differences ước lượng nhóm tắt quảng cáo mất khoảng 33,1 USD mỗi vùng mỗi tuần, tức khoảng 3,0% doanh số, khớp với tác động thật đã đặt trong mô phỏng. Báo cáo "quy cho quảng cáo" vẫn hiện 25%, gấp hơn tám lần. Để ý thêm: nhóm thử vốn bán ít hơn ngay từ trước khi tắt quảng cáo, nên chỉ so được mức thay đổi, không so được mức tuyệt đối.

Mô phỏng này dễ hơn thực tế nhiều: nhiễu chỉ 5% và tác động biết trước. Với doanh số thật, biến động lớn hơn tác động của quảng cáo rất nhiều, nên thí nghiệm nhỏ thường không đủ sức phát hiện tác động (Lewis & Rao, 2015). "Không có khác biệt có ý nghĩa thống kê" có thể chỉ có nghĩa là thí nghiệm quá nhỏ. Attribution, marketing mix modeling và conversion lift được bàn ở bài về [đo lường marketing](/blog/assess-for-success-marketing-analytics-and-measurement/); Gordon et al. (2019) đặt các cách đo này cạnh kết quả của những thí nghiệm lớn trên Facebook.

## 6. Một số con số về search marketing: nguồn và phạm vi

Tài liệu về search marketing hay lặp lại vài con số mà ít ai truy về nguồn. Bảng 4 ghi nguồn và phạm vi của năm con số trong số đó.

| Chủ đề | Nguồn | Nguồn nói gì |
| --- | --- | --- |
| Tốc độ tải trang và conversion | Akamai/SOASTA 4/2017, khoảng 10 tỉ lượt truy cập trong một tháng (Akamai Technologies, 2017), theo Taylor (2017) | Chậm hơn 100 ms: conversion giảm tới 7%; chậm hơn 1 giây: giảm tới khoảng 22%; là tương quan, không phải một tỉ lệ cố định cho mỗi giây |
| Truy vấn mới mỗi ngày | Gomes (2018) | 15% truy vấn mỗi ngày là truy vấn chưa từng thấy, số năm 2018 |
| Mạng hiển thị "hơn 2 triệu website, phủ hơn 90% người dùng Internet" | Google Ads Help (n.d.-e), dẫn Comscore | Số tự công bố, không nêu phương pháp hay năm đo |
| Thị phần tìm kiếm ở Trung Quốc | StatCounter Global Stats (2026) | Tháng 10/2026: Baidu khoảng 49%, Bing khoảng 21,7% |
| Yahoo! và Bing | Microsoft (2009) | Thoả thuận 10 năm công bố ngày 29/7/2009, khi đó còn chờ xét duyệt pháp lý |

*Bảng 4. Nguồn và phạm vi của năm con số về search marketing.*

Với tốc độ trang, "tới 7%" và "tới khoảng 22%" là mức tối đa trong một tương quan quan sát, không phải mức trung bình (Taylor, 2017) (xem thêm bài về [cửa hàng e-commerce](/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/)). StatCounter đo lượt xem trang trên các site cài mã của họ, nên thị phần có thể khác với nguồn đo bằng số truy vấn.

Khi tính tác động của conversion rate lên doanh thu, phần trăm thay đổi luôn tính trên mốc xuất phát. Với 1.000 lượt truy cập và giá trị đơn 500.000 đồng, conversion 2% cho 20 đơn (10 triệu đồng), 3% cho 30 đơn (15 triệu đồng). Từ 2% lên 3%, doanh thu tăng 50% nếu traffic và giá trị đơn không đổi. Đi ngược từ 15 xuống 10 triệu là giảm một phần ba.

## 7. Kết luận và checklist

Organic và paid search chia nhau một trang kết quả nhưng chạy theo hai logic. Organic không có công thức bí mật: viết cho người đọc trước, làm trang dễ crawl và dễ index, kiếm link thật (Google Search Central, n.d.-a, n.d.-c). Với paid, chất lượng là một phần của giá, còn Quality Score là đèn báo chứ không phải đầu vào của đấu giá (Google Ads Help, n.d.-a, n.d.-b).

Phần đáng mang theo nhất là mục 4. Quảng cáo tìm kiếm mua vị trí, không mua khách hàng. Số khách nó thực sự mang thêm phụ thuộc vào ba điều: người tìm đã định mua của bạn chưa, có đối thủ chờ chiếm chỗ không, và trang của bạn đã đứng đầu organic chưa (Blake et al., 2015; Simonov et al., 2018). ROAS trong Google Ads không trả lời được câu hỏi đó. Nhóm đối chứng thì trả lời được. Trước lần tăng ngân sách tới, hãy đi qua sáu câu dưới đây.

<div class="callout callout-note">
<p class="callout-title">Checklist 6 câu hỏi trước khi tăng ngân sách quảng cáo tìm kiếm</p>

1. Từ khoá này là tên thương hiệu của bạn hay từ khoá chung?
2. Trang của bạn đã đứng đầu organic cho từ khoá này chưa?
3. Auction Insights có cho thấy đối thủ đặt giá trên tên bạn không?
4. Phần lớn người click là khách mới hay khách quen?
5. Con số bạn đang nhìn là doanh số được quy cho quảng cáo hay doanh số tăng thêm đo bằng nhóm đối chứng?
6. Bạn có thể tắt quảng cáo ở một nhóm vùng vài tuần để đo không, và thí nghiệm có đủ lớn không?

</div>

## Tài liệu tham khảo

Agarwal, A., Hosanagar, K., & Smith, M. D. (2011). Location, location, location: An analysis of profitability of position in online advertising markets. *Journal of Marketing Research, 48*(6), 1057–1073. https://doi.org/10.1509/jmr.08.0468

Akamai Technologies. (2017). *The state of online retail performance: Spring 2017* [Report]. https://www.igds.org/fileadmin/uploads/igds/Documents/Research_Reports/2017/akamai-state-of-online-retail-performance-spring-2017.pdf

Blake, T., Nosko, C., & Tadelis, S. (2014). *Consumer heterogeneity and paid search effectiveness: A large scale field experiment* (NBER Working Paper No. 20171). National Bureau of Economic Research. https://doi.org/10.3386/w20171

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual Web search engine. *Computer Networks and ISDN Systems, 30*(1–7), 107–117. https://doi.org/10.1016/S0169-7552(98)00110-X

Chan, D. X., Yuan, Y., Koehler, J., & Kumar, D. (2011). Incremental clicks: The impact of search advertising. *Journal of Advertising Research, 51*(4), 643–647. https://doi.org/10.2501/JAR-51-4-643-647

Dai, W., Kim, H., & Luca, M. (2023). Frontiers: Which firms gain from digital advertising? Evidence from a field experiment. *Marketing Science, 42*(3), 429–439. https://doi.org/10.1287/mksc.2023.1436

Edelman, B., Ostrovsky, M., & Schwarz, M. (2007). Internet advertising and the generalized second-price auction: Selling billions of dollars worth of keywords. *American Economic Review, 97*(1), 242–259. https://doi.org/10.1257/aer.97.1.242

Ghose, A., & Yang, S. (2009). An empirical analysis of search engine advertising: Sponsored search in electronic markets. *Management Science, 55*(10), 1605–1622. https://doi.org/10.1287/mnsc.1090.1054

Gomes, B. (2018, September 24). *Improving Search for the next 20 years*. The Keyword. https://blog.google/products-and-platforms/products/search/improving-search-next-20-years/

Google. (n.d.). *How results are automatically generated*. Truy cập ngày 11/11/2026, từ https://www.google.com/search/howsearchworks/how-search-works/ranking-results/

Google Ads Help. (n.d.-a). *About Ad Rank*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/1722122

Google Ads Help. (n.d.-b). *About Quality Score for Search campaigns*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/6167118

Google Ads Help. (n.d.-c). *About Smart Bidding*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/7065882

Google Ads Help. (n.d.-d). *About AI Max for Search campaigns*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/15910366

Google Ads Help. (n.d.-e). *Display Network: Definition*. Truy cập ngày 11/11/2026, từ https://support.google.com/google-ads/answer/117120

Google Search Central. (n.d.-a). *In-depth guide to how Google Search works*. Truy cập ngày 11/11/2026, từ https://developers.google.com/search/docs/fundamentals/how-search-works

Google Search Central. (n.d.-b). *A guide to Google Search ranking systems*. Truy cập ngày 11/11/2026, từ https://developers.google.com/search/docs/appearance/ranking-systems-guide

Google Search Central. (n.d.-c). *Understanding page experience in Google Search results*. Truy cập ngày 11/11/2026, từ https://developers.google.com/search/docs/appearance/page-experience

Gordon, B. R., Zettelmeyer, F., Bhargava, N., & Chapsky, D. (2019). A comparison of approaches to advertising measurement: Evidence from big field experiments at Facebook. *Marketing Science, 38*(2), 193–225. https://doi.org/10.1287/mksc.2018.1135

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Microsoft. (2009, July 29). *Microsoft, Yahoo! change search landscape* [Press release]. https://news.microsoft.com/source/2009/07/29/microsoft-yahoo-change-search-landscape/

Narayanan, S., & Kalyanam, K. (2015). Position effects in search advertising and their moderators: A regression discontinuity approach. *Marketing Science, 34*(3), 388–407. https://doi.org/10.1287/mksc.2014.0893

Rutz, O. J., & Bucklin, R. E. (2011). From generic to branded: A model of spillover in paid search advertising. *Journal of Marketing Research, 48*(1), 87–102. https://doi.org/10.1509/jmkr.48.1.87

Simonov, A., Nosko, C., & Rao, J. M. (2018). Competition and crowd-out for brand keywords in sponsored search. *Marketing Science, 37*(2), 200–215. https://doi.org/10.1287/mksc.2017.1065

StatCounter Global Stats. (2026). *Search engine market share China, October 2026* [Dataset]. Truy cập ngày 11/11/2026, từ https://gs.statcounter.com/search-engine-market-share/all/china

Taylor, G. (2017, May 1). *Milliseconds matter: A 0.1 second delay can hurt conversions 7%*. Retail TouchPoints. https://www.retailtouchpoints.com/topics/digital-commerce/milliseconds-matter-a-0-1-second-delay-can-hurt-conversions-7

Varian, H. R. (2007). Position auctions. *International Journal of Industrial Organization, 25*(6), 1163–1178. https://doi.org/10.1016/j.ijindorg.2006.10.002

Yang, S., & Ghose, A. (2010). Analyzing the relationship between organic and sponsored search advertising: Positive, negative, or zero interdependence? *Marketing Science, 29*(4), 602–623. https://doi.org/10.1287/mksc.1090.0552
