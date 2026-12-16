---
title: 'Quản lý dự án dựa trên bằng chứng: tỷ lệ thất bại, cấu trúc ma trận và PMO'
type: article
tags:
  - article
  - business
  - project-management
  - evidence-based-management
  - project-failure
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 01 - Foundations of
  Project Management.md
url: /blog/foundations-of-project-management/
topic: business
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 1
translationUrl: /en/blog/foundations-of-project-management/
translationTitle: 'Evidence-Based Project Management: Failure Rates, Matrix Structures, and PMOs'
description: >-
  48% dự án trễ hạn đến từ đâu? Tổng quan bằng chứng về tỷ lệ thất bại dự án,
  giá trị quản lý dự án, cấu trúc ma trận và PMO, kèm code tự kiểm tra.
isIndex: false
---
Bộ ba con số "48% dự án trễ hạn, 43% vượt ngân sách, 31% không đạt mục tiêu" khớp với khảo sát *Pulse of the Profession 2018* của Project Management Institute (PMI), không phải với dữ liệu đo trên dự án. Đó là phần bù của các tỷ lệ trung bình mà 4.455 người làm dự án tự **ước tính** cho các dự án trong tổ chức của họ (PMI, 2018), nên nó phản ánh cảm nhận của nghề nhiều hơn là tỷ lệ thất bại thật. Bài tổng quan này đặt con số đó cạnh các nghiên cứu bình duyệt về số liệu CHAOS, về giá trị của quản lý dự án, về cấu trúc ma trận (546 dự án) và về văn phòng quản lý dự án (500 PMO). Bài viết cho người mới học hoặc đang ôn CAPM, PM mới vào nghề và data analyst; phần code Python và SQL giúp bạn tự kiểm tra một chỉ số "đúng hạn".

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- 48/43/31 là phần bù của 52% đúng hạn, 57% trong ngân sách và 69% đạt mục tiêu trong Pulse 2018: trung bình ước tính của người trả lời, không phải số đo trên dự án.
- "87,7 triệu người" là dự báo mô hình cho 11 quốc gia đến năm 2027, gồm cả công việc chỉ có một phần là quản lý dự án.
- Quản lý dự án có bằng chứng tạo ra giá trị, nhưng giá trị đó nhiều chiều và phụ thuộc bối cảnh; chưa có con số chung kiểu "tiết kiệm X%".
- "Ma trận" là cả một dải cấu trúc: project matrix gắn với kết quả tốt, functional matrix gắn với kết quả kém hơn.
- PMO rất đa dạng; giới nghiên cứu chưa có đồng thuận về chức năng hay giá trị của PMO.

</div>

## 1. Định nghĩa: dự án, chương trình, danh mục và vòng đời dự án

### 1.1. Dự án, chương trình và danh mục

Theo PMI (2021), dự án (project) là một nỗ lực **tạm thời** nhằm tạo ra một sản phẩm, dịch vụ hoặc kết quả **duy nhất**. "Tạm thời" nghĩa là có điểm bắt đầu và kết thúc, không có nghĩa là ngắn: dự án xây cầu kéo dài nhiều năm vẫn là tạm thời. "Duy nhất" phân biệt dự án với vận hành (operations), vốn lặp lại theo chu kỳ. Làm bản 1.0 của một ứng dụng là dự án; sửa lỗi hằng tuần sau khi ra mắt là vận hành. Quản lý dự án (project management) là việc áp dụng kiến thức, kỹ năng, công cụ và kỹ thuật vào các hoạt động của dự án để đáp ứng yêu cầu của dự án.

Hai khái niệm lớn hơn hay bị dùng lẫn là chương trình (program) và danh mục (portfolio). Dự án nhắm đến đầu ra, chương trình nhắm đến lợi ích, danh mục nhắm đến chiến lược.

**Bảng 1.** Dự án, chương trình và danh mục theo cách dùng của PMI (2021)

| Cấp | Là gì | Mục tiêu chính | Ví dụ |
|---|---|---|---|
| Dự án | Nỗ lực tạm thời tạo đầu ra duy nhất | Giao đúng đầu ra | Ra mắt một ứng dụng từ điển |
| Chương trình | Các dự án và hoạt động liên quan, quản lý phối hợp | Lợi ích mà quản lý riêng lẻ không đạt được | Bộ ứng dụng học ngoại ngữ dùng chung tài khoản |
| Danh mục | Dự án, chương trình và vận hành, quản lý như một nhóm | Mục tiêu chiến lược của tổ chức | Mọi khoản đầu tư sản phẩm của một công ty trong năm |

### 1.2. Vòng đời dự án và PMBOK 7

Nhiều tài liệu nhập môn dùng vòng đời 4 pha: khởi tạo (initiate), lập kế hoạch (plan), thực thi (execute) và kết thúc (close). Các bản PMBOK Guide trước bản 7 tổ chức kiến thức theo 5 nhóm quy trình (process groups), trong đó nhóm giám sát và kiểm soát chạy song song với các nhóm còn lại. PMBOK Guide bản 7 (PMI, 2021) đổi cách tiếp cận: thay vì quy trình, bản này nêu 12 nguyên tắc (principles) và 8 lĩnh vực hiệu suất (performance domains), và coi vòng đời là lựa chọn phụ thuộc cách phát triển (development approach): dự đoán trước (predictive), thích ứng (adaptive) hay kết hợp (hybrid). Theo trang giới thiệu của PMI (n.d.), bản 8 mới hơn giữ khung nguyên tắc và lĩnh vực nhưng rút gọn số lượng; bài này dùng bản 7 vì đó là bản mà phần lớn nghiên cứu hiện có trích dẫn.

### 1.3. Thành công dự án là khái niệm nhiều chiều

Shenhar et al. (2001), dựa trên dữ liệu 127 dự án ở Israel, đề xuất ít nhất bốn chiều đánh giá thành công dự án (project success): hiệu quả dự án (đúng hạn, đúng ngân sách), tác động lên khách hàng, thành công kinh doanh và tổ chức trực tiếp, và chuẩn bị cho tương lai. Nhóm tác giả coi định nghĩa thành công là một quyết định chiến lược, vì trọng số của các chiều thay đổi theo loại dự án và thời điểm đánh giá. Một sản phẩm trễ ba tháng nhưng chiếm được thị trường có thể thành công hơn một sản phẩm đúng hạn mà không ai dùng. Nhớ ý này khi đọc mục 2: "trễ hạn" và "vượt ngân sách", dù đo tốt đến đâu, cũng chỉ chạm vào chiều thứ nhất.

## 2. "48% trễ hạn, 43% vượt ngân sách, 31% không đạt mục tiêu" đến từ đâu?

### 2.1. Truy nguồn gốc: Pulse 2018, không phải 2017

PMI công bố khảo sát *Pulse of the Profession* hằng năm, còn bộ ba 48/43/31 thường được trích không kèm năm. Muốn biết nó thuộc năm nào, cách nhanh nhất là mở phụ lục từng báo cáo và tính phần bù. Hai báo cáo 2017 và 2018 dùng cùng một câu hỏi, đại ý: "Theo ước tính của bạn, bao nhiêu phần trăm dự án hoàn thành trong tổ chức của bạn trong 12 tháng qua…" đạt mục tiêu, trong ngân sách, đúng hạn, bị phình phạm vi (scope creep) hoặc bị coi là thất bại.

Phụ lục Pulse 2017, nhãn *Mean Percentages*: đạt mục tiêu 69%, trong ngân sách 57%, đúng hạn 51%, phình phạm vi 49%, bị coi là thất bại 14% (PMI, 2017a, tr. 20). Phần bù của "đúng hạn" là 49%, không phải 48%. Phụ lục Pulse 2018, cột tổng toàn cầu: đạt mục tiêu 69%, trong ngân sách 57%, đúng hạn 52%, phình phạm vi 52%, bị coi là thất bại 15%, và trung bình 32% ngân sách bị mất khi dự án thất bại (PMI, 2018, tr. 25). Phần bù đúng bằng 31%, 43% và 48%. Bộ ba quen thuộc thuộc về **Pulse 2018**.

![Tỷ lệ dự án hoàn thành trong 12 tháng qua theo ước tính trung bình của người trả lời, Pulse 2017 và 2018](/vault-assets/bv-01-foundations-of-project-management-1-eb73ca96.webp)
*Hình 1. Tỷ lệ dự án hoàn thành trong 12 tháng qua theo ước tính trung bình của người trả lời, Pulse 2017 và 2018. Vẽ lại từ bảng phụ lục (PMI, 2017a, tr. 20; PMI, 2018, tr. 25).*

### 2.2. Các con số này thực chất đo gì?

**Đơn vị phân tích là người trả lời, không phải dự án.** Mỗi người ước tính tỷ lệ cho tổ chức của họ, rồi PMI báo cáo trung bình của các ước tính. Không ai đếm dự án.

**Mẫu không phải mẫu xác suất.** Pulse 2018 có 4.455 người làm dự án (practitioner), 447 lãnh đạo cấp cao và 800 giám đốc PMO (PMI, 2018); Pulse 2017 có 3.234, 200 và 510 người (PMI, 2017a). Báo cáo không mô tả cách chọn mẫu ngẫu nhiên từ một tổng thể xác định. Người trả lời khảo sát của một hiệp hội nghề thường là người quan tâm đến quản lý dự án và nằm trong mạng lưới của hiệp hội: điều kiện điển hình của thiên lệch chọn mẫu (selection bias).

**Sai số chọn mẫu không phải vấn đề chính.** Giả sử đây là mẫu ngẫu nhiên đơn với n = 4.455, biên sai số (margin of error) 95% cho một tỷ lệ, ở trường hợp xấu nhất p = 0,5, là:

$$\text{MOE} = 1{,}96 \times \sqrt{\frac{0{,}5 \times 0{,}5}{4455}} \approx 0{,}0147$$

tức khoảng ±1,5 điểm phần trăm. Con số nhỏ này dễ tạo cảm giác chính xác, nhưng công thức chỉ đúng khi mẫu ngẫu nhiên và biến đo không thiên lệch. Cỡ mẫu lớn làm sai số ngẫu nhiên nhỏ đi chứ không làm thiên lệch nhỏ đi. Nếu 4.455 người cùng ước tính lệch một hướng, trung bình vẫn lệch, chỉ là lệch rất "chắc chắn".

```python
import math

n = 4455
moe = 1.96 * math.sqrt(0.5 * 0.5 / n)   # trường hợp xấu nhất p = 0,5
print(f"Biên sai số 95%: ±{moe * 100:.2f} điểm phần trăm")   # ±1.47
```

**Trung bình của các ước tính.** Trung bình cộng (mean) nhạy với giá trị cực đoan, trung vị (median) thì bền hơn (Bruce & Bruce, 2017). Trung bình cho biết "người trả lời trung bình nghĩ gì", nhưng không cho biết phân bố: bao nhiêu tổ chức gần như luôn đúng hạn, bao nhiêu gần như luôn trễ.

**Không có định nghĩa chuẩn cho "đúng hạn".** So với kế hoạch ban đầu hay kế hoạch đã điều chỉnh (re-baseline)? Trễ một ngày có tính là trễ không? Dự án bị huỷ giữa chừng có được tính không? Mỗi người trả lời tự áp định nghĩa riêng. Ở mục 2.5, chỉ riêng việc chọn mẫu số đã kéo tỷ lệ "đúng hạn" của cùng một dự án từ 83% xuống 33%.

**Xung đột lợi ích.** PMI vừa là hiệp hội nghề nghiệp vừa cấp chứng chỉ PMP và CAPM. Số liệu không vì thế mà sai, và PMI công khai cả câu hỏi lẫn cỡ mẫu, nhưng vẫn cần một nguồn kiểm chứng độc lập.

### 2.3. "Hàng nghìn tỷ USD bị lãng phí": phép ngoại suy hai bước

Pulse 2018 ước tính 9,9% mỗi đô la đầu tư vào dự án bị lãng phí do hiệu quả thực hiện kém, tức 99 triệu USD trên mỗi 1 tỷ USD (PMI, 2018, tr. 2). Quy lên tổng đầu tư vốn toàn cầu, báo cáo đưa ra khoảng 2 nghìn tỷ USD mỗi năm, kèm chú thích nguồn Brightline Initiative. Báo cáo cũng ghi tỷ lệ lãng phí giảm từ 13,5% năm 2013 xuống 9,9% (tr. 3). Pulse 2017 dùng con số 97 triệu USD trên mỗi 1 tỷ USD (PMI, 2017a).

Như vậy, 2 nghìn tỷ USD là một tỷ lệ ước tính từ khảo sát tự báo cáo, nhân với tổng đầu tư toàn cầu lấy từ nguồn khác. Báo cáo không trình bày đủ phép ngoại suy, nên cách trích an toàn là "ước tính của PMI dựa trên Brightline Initiative", không phải số liệu kinh tế. Báo cáo quy lãng phí cho hiệu quả thực hiện dự án kém nói chung; gán toàn bộ cho "quản lý dự án kém" là một bước diễn giải xa hơn.

### 2.4. Bài học từ cuộc tranh luận về báo cáo CHAOS

Báo cáo CHAOS 1994 của Standish Group từng nêu chỉ 16% dự án phần mềm thành công và chi phí vượt trung bình 189%, hai con số được trích suốt nhiều năm. Jørgensen và Moløkken-Østvold (2006) xem lại con số 189% và kết luận nó có lẽ quá cao để đại diện cho dự án phần mềm điển hình thập niên 1990; tiếp tục dùng nó làm mốc có thể dẫn đến quyết định kém về ước lượng. Eveleens và Verhoef (2010) chỉ ra bốn vấn đề trong định nghĩa thành công của Standish: chỉ dựa trên độ chính xác của ước lượng chi phí, thời gian và chức năng; thước đo một phía; khuyến khích ước lượng bị méo; và gộp số liệu có thiên lệch không rõ. Áp định nghĩa đó lên 5.457 dự báo của 1.211 dự án thật, họ thấy các con số của Standish không phản ánh thực tế. Glass (2006) thì hỏi thẳng báo cáo này có thật sự mô tả một "khủng hoảng phần mềm" hay không.

Một ví dụ cùng kiểu đến từ quản trị thay đổi: Hughes (2011) xem xét năm nguồn công bố con số "70% sáng kiến thay đổi tổ chức thất bại" và không tìm thấy bằng chứng thực nghiệm hợp lệ, tin cậy cho nó. Mẫu hình giống nhau: một con số tròn phục vụ lập luận khủng hoảng, được trích lại nhiều đến mức không ai quay về nguồn.

Điều đó không có nghĩa là dự án không trễ hạn hay vượt chi phí. Flyvbjerg (2014) tổng hợp dữ liệu **đo trên dự án thật** ở các megaproject và gọi mẫu hình lặp lại là "iron law of megaprojects": vượt ngân sách, vượt thời gian, hết lần này đến lần khác. Vấn đề nằm ở loại bằng chứng. Câu hỏi "dự án lệch bao nhiêu" cần dữ liệu đo; khảo sát tự báo cáo chỉ trả lời "người trong nghề cảm nhận thế nào". Vì sao dự án trễ hạn được bàn sâu trong bài về [lập kế hoạch dự án](/blog/project-planning-putting-it-all-together/).

### 2.5. Hộp ví dụ: một dữ liệu, ba mẫu số

Vấn đề định nghĩa mà Eveleens và Verhoef nêu ra có ngay trên bảng tiến độ của một dự án nhỏ. Ví dụ dưới đây dùng **dữ liệu mô phỏng**: 12 việc của một dự án ứng dụng, chốt số liệu ngày 01/03/2026. Mỗi việc có cấp (mốc chính *Main* hoặc việc con *Sub*), ngày đến hạn, ngày hoàn thành (nếu có) và trạng thái. Dự án "đúng hạn" bao nhiêu phần trăm? Có ít nhất ba cách trả lời hợp lý:

1. **Cách A**: chỉ xét việc đã xong và có đủ hai ngày. Hay dùng nhất vì dễ tính.
2. **Cách B**: xét mọi việc đã đến hạn, kể cả việc chưa xong (tính là trễ) và việc ghi "đã hoàn thành" nhưng thiếu ngày hoàn thành (không chứng minh được là đúng hạn).
3. **Cách C**: như B nhưng chỉ xét mốc chính, vì người tài trợ quan tâm đến mốc hơn việc con.

```python
import io, sqlite3, unicodedata
import pandas as pd

# Dữ liệu mô phỏng: 12 việc của một dự án nhỏ, ngày chốt số liệu 2026-03-01
csv = """task,level,due,done,status
T01,Main,2026-01-10,2026-01-09,Ðã hoàn thành
T02,Sub,2026-01-15,2026-01-14,Ðã hoàn thành
T03,Sub,2026-01-20,2026-01-20,Ðã hoàn thành
T04,Sub,2026-01-25,2026-01-24,Ðã hoàn thành
T05,Main,2026-02-01,,Đang thực hiện
T06,Sub,2026-02-05,2026-02-04,Đã hoàn thành
T07,Sub,2026-02-10,2026-02-15,Đã hoàn thành
T08,Sub,2026-02-15,,Đã hoàn thành
T09,Main,2026-02-20,,Đang thực hiện
T10,Sub,2026-02-25,,Chưa bắt đầu
T11,Main,2026-03-10,,Chưa bắt đầu
T12,Sub,2026-03-15,,Chưa bắt đầu
"""
df = pd.read_csv(io.StringIO(csv), parse_dates=["due", "done"])

# Bước 0: chuẩn hoá trạng thái. "Ð" (U+00D0) trông giống "Đ" (U+0110) nhưng là ký tự khác
print("Khớp trước khi chuẩn hoá:", (df["status"] == "Đã hoàn thành").sum())
df["status"] = (df["status"].str.replace("Ð", "Đ", regex=False)
                .map(lambda s: unicodedata.normalize("NFC", s).strip()))
print("Khớp sau khi chuẩn hoá:", (df["status"] == "Đã hoàn thành").sum())

cutoff = pd.Timestamp("2026-03-01")
on_time = df["done"].notna() & (df["done"] <= df["due"])

def rate(mask):
    n, d = int((on_time & mask).sum()), int(mask.sum())
    return f"{n}/{d} = {100 * n / d:.1f}%"

print("A. Việc đã xong, có đủ hai ngày:", rate(df["done"].notna()))
print("B. Mọi việc đã đến hạn:        ", rate(df["due"] <= cutoff))
print("C. Chỉ mốc Main đã đến hạn:    ", rate((df["due"] <= cutoff) & (df["level"] == "Main")))

# Cách B viết bằng SQL (sqlite3 có sẵn trong Python)
con = sqlite3.connect(":memory:")
df.assign(due=df["due"].dt.date.astype(str),
          done=df["done"].dt.date.astype(str).where(df["done"].notna())).to_sql("tasks", con, index=False)
print(con.execute("""
    SELECT SUM(done IS NOT NULL AND done <= due) AS on_time,
           COUNT(*) AS due_tasks,
           ROUND(100.0 * SUM(done IS NOT NULL AND done <= due) / COUNT(*), 1) AS pct
    FROM tasks WHERE due <= '2026-03-01'
""").fetchone())
```

Kết quả khi chạy:

```text
Khớp trước khi chuẩn hoá: 3
Khớp sau khi chuẩn hoá: 7
A. Việc đã xong, có đủ hai ngày: 5/6 = 83.3%
B. Mọi việc đã đến hạn:         5/10 = 50.0%
C. Chỉ mốc Main đã đến hạn:     1/3 = 33.3%
(5, 10, 50.0)
```

![Tỷ lệ "đúng hạn" của cùng một dự án theo ba mẫu số, trên dữ liệu mô phỏng 12 việc](/vault-assets/bv-01-foundations-of-project-management-2-e18247e1.webp)
*Hình 2. Tỷ lệ "đúng hạn" của cùng một dự án theo ba mẫu số, trên dữ liệu mô phỏng 12 việc.*

Cùng một bảng, chỉ đổi mẫu số, tỷ lệ đúng hạn đi từ 83% xuống 50% rồi 33%. Cách A đẹp nhất vì nó bỏ qua đúng những việc có vấn đề. Việc quá hạn mà chưa xong không có ngày hoàn thành nên tự rơi khỏi mẫu số, một dạng thiên lệch sống sót (survivorship bias) thu nhỏ. Cách C thấp nhất vì hai trong ba mốc chính còn mở dù phần lớn việc con đã xong; đây là chuyện cấp độ phân tích. Một dự án đã có thể "đúng hạn 83%" hay "33%" tuỳ cách đếm. Trung bình từ hàng nghìn người, mỗi người tự chọn cách đếm, càng phải đọc thận trọng.

<div class="callout callout-warning">
<p class="callout-title">Lỗi dữ liệu dễ bỏ sót</p>

Bốn dòng trong dữ liệu mẫu ghi "Ðã hoàn thành" với chữ Ð (U+00D0, chữ eth) thay cho Đ (U+0110). Hai chữ trông giống hệt nhau, nên lọc theo chuỗi gõ tay chỉ khớp 3 thay vì 7 dòng. Chuẩn hoá trước khi đếm và ghi lại bước chuẩn hoá; quy trình làm sạch có ghi chép được trình bày trong bài [làm sạch dữ liệu](/blog/process-data-from-dirty-to-clean/).

</div>

## 3. "87,7 triệu": đọc đúng một dự báo thị trường lao động

Con số thứ hai hay đi kèm lập luận "nghề quản lý dự án đang thiếu người" đến từ báo cáo *Project Management Job Growth and Talent Gap 2017–2027*, do Anderson Economic Group (AEG) thực hiện cho PMI. Đây là lần đánh giá thứ ba, sau các bản 2008 và 2012, với phạm vi 11 quốc gia gồm Mỹ và 10 nền kinh tế khác (PMI, 2017b, tr. 8).

Đến năm 2027, nhà tuyển dụng cần 87,7 triệu người trong các vị trí định hướng quản lý dự án (project management-oriented) (tr. 2). Năm 2017 có khoảng 65,9 triệu (tr. 6). Mức tăng là 33% (tr. 4); phép tính 87,7 / 65,9 ≈ 1,33 khớp, tức tăng ròng khoảng 21,8 triệu người. Mỗi năm cần lấp gần 2,2 triệu vị trí mới (tr. 6). Báo cáo cũng ước tính thiếu hụt nhân lực có thể làm mất 207,9 tỷ USD GDP đến năm 2027 ở các nước được khảo sát (tr. 2).

**87,7 triệu không phải 87,7 triệu chức danh "project manager".** Báo cáo nói rõ con số gồm cả công việc mà quản lý dự án là trách nhiệm **toàn phần hoặc một phần** (tr. 6). Một kỹ sư điều phối thi công hay một chuyên viên marketing chạy chiến dịch đều có thể nằm trong nhóm này. Con số nói về nhu cầu kỹ năng, không phải số ghế PM đang trống.

**Đây là dự báo mô hình, không phải số đếm.** Kết quả phụ thuộc vào giả định của mô hình, và bản báo cáo 8 trang không trình bày đầy đủ phương pháp, nên người đọc không tự kiểm tra được độ nhạy với các giả định. Cũng cần để ý phép cộng: 2,2 triệu mỗi năm xấp xỉ 21,8 triệu chia đều cho 10 năm. Theo phép tính này, hai con số nhiều khả năng là cùng một mức tăng ròng nhìn theo năm, không phải hai nhu cầu cộng dồn.

**Tăng trưởng không đều.** Báo cáo liệt kê sáu ngành dẫn đầu về việc làm định hướng dự án: sản xuất và xây dựng; dịch vụ thông tin và xuất bản; tài chính và bảo hiểm; quản lý và dịch vụ chuyên môn; tiện ích (utilities); dầu khí (tr. 3). Ngành y tế ở Mỹ được nhắc riêng với mức tăng 17%. Báo cáo không có số liệu riêng cho Việt Nam, nên dùng nó để nói về thị trường lao động trong nước là suy rộng ngoài phạm vi.

## 4. Quản lý dự án tạo ra giá trị gì? Bằng chứng học thuật

Lập luận khủng hoảng đi theo chuỗi: dự án thất bại nhiều → lãng phí lớn → cần quản lý dự án. Kể cả khi mắt xích đầu đúng, vẫn còn một mắt xích chưa được chứng minh: quản lý dự án có **làm giảm** thất bại hay **tạo ra** giá trị không? Các mô tả quen thuộc về vai trò của PM, như sắp xếp ưu tiên, giao việc, giao tiếp với các bên liên quan và gỡ rào cản cho nhóm, cho biết PM làm gì, không cho biết làm vậy thì kết quả tốt hơn bao nhiêu.

### 4.1. Giá trị khó chứng minh, thậm chí nghịch lý

Thomas và Mullaly (2007) mở đầu một chương trình nghiên cứu quốc tế lớn về giá trị của quản lý dự án bằng nhận định thẳng thắn: giống quản lý chất lượng toàn diện (TQM), hệ thống thông tin, đào tạo hay quản trị nhân sự, quản lý dự án gặp khó khi phải chứng minh giá trị cụ thể cho tổ chức, và việc chứng minh đó đến nay vẫn khó nắm bắt, thậm chí nghịch lý. Bài báo trình bày mô hình khái niệm và thiết kế nghiên cứu; kết quả đầy đủ được công bố thành sách do chính PMI xuất bản (Thomas & Mullaly, 2008).

### 4.2. Liên kết hiệu quả quản lý dự án với thành công dự án

Mir và Pinnington (2014) xuất phát từ một nghịch lý: quy trình, công cụ và hệ thống quản lý dự án ngày càng tốt, nhưng theo tài liệu, thành công dự án chưa cải thiện đáng kể. Họ phân tích 154 bảng hỏi từ người làm quản lý dự án tại các tổ chức dựa trên dự án ở Các Tiểu vương quốc Ả Rập Thống nhất (UAE). Hiệu quả quản lý dự án được đo bằng khung PMPA (Project Management Performance Assessment); thành công dự án được đo bằng mô hình nhiều chiều của Shenhar et al. (2001), có điều chỉnh. Phân tích tương quan và hồi quy bội cho thấy hiệu quả quản lý dự án có ảnh hưởng dương đến thành công dự án.

Đây là bằng chứng ủng hộ, với giới hạn rõ. Mẫu ở một quốc gia, và chính nhóm tác giả lưu ý cần nghiên cứu thêm ở nước khác. Cả hai biến đều do cùng người trả lời tự đánh giá, nên có nguy cơ thiên lệch phương pháp chung (common method bias): người thấy tổ chức của họ quản lý dự án tốt cũng dễ thấy dự án thành công. Thiết kế cắt ngang không cho phép kết luận nhân quả.

### 4.3. Giá trị nhìn từ nhiều phía cùng lúc

Aubry và Hobbs (2011) không tìm một chỉ số giá trị duy nhất. Họ dùng Competing Values Framework, một khung lý thuyết về hiệu quả tổ chức, để phân tích 11 nghiên cứu tình huống, và thấy nhiều góc nhìn đồng thời, có khi nghịch lý, về đóng góp của quản lý dự án và PMO vào hiệu quả tổ chức. Nhóm tác giả đề xuất một bộ chỉ số sơ bộ để đo đóng góp này theo nhiều chiều.

Tổng hợp lại: bằng chứng ủng hộ việc quản lý dự án **có thể** tạo ra giá trị, và giá trị đó rộng hơn nhiều so với "đúng hạn, đúng ngân sách" (Shenhar et al., 2001). Nhưng không nghiên cứu nào ở đây cho một con số chung kiểu "quản lý dự án tiết kiệm X%". Gặp con số như vậy, bạn nên hỏi: đo trên dự án nào, so với nhóm đối chứng nào.

## 5. Tổ chức chức năng hay ma trận: cấu trúc nào cho PM quyền hạn?

### 5.1. Một dải lựa chọn, không phải hai ô

Cách so sánh phổ biến đặt hai mô hình cạnh nhau. Ở tổ chức chức năng (functional organization), nhân sự thuộc các phòng ban chuyên môn, PM có ít quyền và quyết định phải đi qua chuỗi phê duyệt của trưởng phòng. Ở tổ chức ma trận (matrix organization), nhân sự báo cáo cho cả trưởng phòng và PM, và PM được cho là tự chủ hơn.

Galbraith (1971), trong một bài kinh điển trên *Business Horizons*, bàn các thiết kế ma trận như cách kết hợp dạng chức năng và dạng dự án. Theo tóm tắt của bài, không phải tổ chức nào cũng cần ma trận thuần; tác giả mô tả các phương án nằm giữa hai cực và các yếu tố giúp chọn phương án. Nghiên cứu thực nghiệm về sau thường dùng năm điểm trên dải đó:

```mermaid
flowchart TB
    A["Tổ chức chức năng<br/>PM gần như không có quyền"] --> B["Functional matrix<br/>trưởng phòng giữ quyền chính, PM điều phối"]
    B --> C["Balanced matrix<br/>PM và trưởng phòng chia quyền"]
    C --> D["Project matrix<br/>PM giữ quyền chính, phòng ban cung cấp người"]
    D --> E["Project team<br/>nhóm dự án riêng, PM toàn quyền"]
```

*Hình 3. Dải cấu trúc tổ chức dự án và mức quyền của PM, tổng hợp theo Galbraith (1971); năm điểm theo Larson và Gobeli (1989).*

### 5.2. Bằng chứng từ khảo sát nhà quản lý

Larson và Gobeli (1987) nhận thấy các lập luận ủng hộ và phản đối ma trận chủ yếu dựa trên giai thoại, và thường bỏ qua việc có nhiều loại ma trận. Họ khảo sát 500 nhà quản lý có kinh nghiệm phát triển sản phẩm về functional matrix, balanced matrix và project matrix. Ma trận vẫn là cách tiếp cận chủ đạo; ba loại được dùng với mức tương đương, nhưng **project matrix được đánh giá hiệu quả nhất**.

Larson và Gobeli (1989) sau đó phân tích đa biến 546 dự án phát triển. Dự án dùng tổ chức chức năng hoặc functional matrix **kém thành công hơn** dự án dùng balanced matrix, project matrix hoặc project team. Project matrix vượt balanced matrix về tiến độ, và vượt project team về kiểm soát chi phí.

Ford và Randolph (1992) tổng quan tài liệu về cấu trúc liên chức năng (cross-functional structures) từ năm 1976, gộp hai mảng nghiên cứu ma trận và quản lý dự án. Họ kết luận ưu nhược điểm của các cấu trúc này còn nhiều nghịch lý, và lĩnh vực rất cần thêm nghiên cứu thực nghiệm.

### 5.3. Hệ quả: hỏi "ma trận loại nào?"

Câu "ma trận cho PM nhiều quyền hơn" chỉ đúng với **project matrix**. Trong **functional matrix**, PM ít quyền, phải xin người từ các trưởng phòng, và kết quả dự án kém hơn (Larson & Gobeli, 1989). Đây cũng là lý do kỹ năng ảnh hưởng không cần quyền hạn (influencing without authority) được nhấn mạnh trong nghề: nó bù đắp cho ma trận yếu, không phải đặc điểm chung của mọi ma trận. Mô tả ma trận vừa "cho PM tự chủ hơn" vừa "buộc PM đàm phán với nhiều quản lý" là mâu thuẫn nếu không nói rõ loại ma trận.

Bằng chứng này có giới hạn: đó là nhận định của nhà quản lý ở Mỹ cuối thập niên 1980, chỉ về dự án phát triển sản phẩm. Đem nguyên kết luận sang tổ chức số, làm việc từ xa hay nhóm sản phẩm hiện nay là không an toàn, và nghiên cứu sau năm 2000 về chủ đề này còn là khoảng trống.

## 6. PMO: trung tâm chiến lược hay tầng quan liêu?

### 6.1. PMO là gì, và vì sao khó trả lời

Văn phòng quản lý dự án (Project Management Office, PMO) là đơn vị trong tổ chức phụ trách chuẩn hoá và hỗ trợ việc quản lý dự án. Các mô tả phổ biến gán cho PMO hoạch định chiến lược và quản trị (governance), chia sẻ thực hành tốt, thiết lập quy trình và công cụ chung, đào tạo, hỗ trợ trực tiếp các dự án. Đó là danh sách PMO nên làm, chưa chắc là việc PMO thật sự làm.

Hobbs và Aubry (2007) ghi nhận PMO đã trở thành đặc điểm nổi bật ở nhiều tổ chức trong thập niên trước đó, nhưng hiểu biết về hiện tượng này còn sơ sài: **không có đồng thuận** về cách PMO được hoặc nên được cấu trúc, về chức năng PMO làm hoặc nên làm, và về giá trị của PMO. Nghiên cứu về chủ đề này rất ít, nên nhóm tác giả khởi động một chương trình nghiên cứu ba pha.

### 6.2. Năm trăm PMO, rất nhiều kiểu

Hobbs và Aubry (2008) dùng cơ sở dữ liệu mô tả 500 PMO. Mức đa dạng giữa các PMO lớn đến mức cản trở việc lập chuẩn chính thức. Họ tìm cơ sở cho một hệ phân loại (typology) bằng các liên hệ thống kê giữa đặc điểm PMO, bối cảnh tổ chức và hiệu quả của PMO, rồi tích hợp kết quả thành một mô hình.

Hobbs, Aubry và Thuillier (2008) nhìn PMO như một **đổi mới tổ chức** (organisational innovation), qua phân tích 11 cuộc chuyển đổi tổ chức xoay quanh việc lập mới hoặc cấu hình lại PMO. Cách nhìn này giải thích vì sao PMO hiếm khi đứng yên: nó được lập, mở rộng, thu hẹp, sáp nhập theo các đợt thay đổi của tổ chức. Muốn đánh giá một PMO, bạn phải biết nó đang ở giai đoạn nào trong vòng đời đó.

### 6.3. PMO có làm dự án tốt hơn?

Dai và Wells (2004) khám phá các đặc điểm của PMO và mối liên hệ với hiệu quả dự án. Theo tóm tắt của bài, kết quả nhìn chung ủng hộ việc dùng các đặc điểm PMO, trong đó **chuẩn và phương pháp quản lý dự án** (project standards and methods) có tương quan cao nhất với hiệu quả ở cả hai nhóm mẫu.

Số liệu ngành chỉ ra hướng tương tự. Pulse 2017 báo cáo các tổ chức có PMO cấp doanh nghiệp (EPMO) gắn chặt với chiến lược có nhiều hơn 38% dự án đạt mục tiêu và ít hơn 33% dự án bị coi là thất bại (PMI, 2017a, tr. 3, 9). Trong nhóm tổ chức hiệu quả cao ("champions"), 81% có PMO, so với 59% ở nhóm hiệu quả thấp ("underperformers") (tr. 9).

Các con số này là **tương quan trong khảo sát tự báo cáo**, không phải quan hệ nhân quả. Tổ chức giàu nguồn lực, quản trị tốt vừa dễ có PMO vừa dễ có dự án thành công, nên PMO có thể là hệ quả của năng lực tổ chức chứ không nhất thiết là nguyên nhân. Thêm nữa, tỷ lệ đạt mục tiêu ở đây vẫn là ước tính của người trả lời, với mọi giới hạn đã nêu ở mục 2.

**Bảng 2.** Năm câu hỏi nên đặt khi làm việc trong hoặc với một PMO

| Câu hỏi | Vì sao cần hỏi | Cơ sở |
|---|---|---|
| PMO này thực sự làm những chức năng nào? | Chức năng thực tế khác nhau rất nhiều | Hobbs & Aubry (2007, 2008) |
| PMO có quyền quyết định hay chỉ hỗ trợ? | Cùng tên PMO có thể là đơn vị kiểm soát hoặc dịch vụ | Hobbs & Aubry (2008) |
| PMO được lập hay cấu hình lại khi nào, vì sao? | PMO thay đổi theo các đợt chuyển đổi tổ chức | Hobbs et al. (2008) |
| Chuẩn và phương pháp chung có được dùng thật không? | Đặc điểm này tương quan cao nhất với hiệu quả | Dai & Wells (2004) |
| Giá trị của PMO được đo bằng gì, theo góc nhìn của ai? | Đóng góp của PMO có nhiều góc nhìn, có khi nghịch lý | Aubry & Hobbs (2011) |

"PMO giúp dự án tốt hơn" vì vậy đúng với một số PMO, trong một số bối cảnh. Việc xếp một chức năng cụ thể, như hoạch định chiến lược, lên hàng quan trọng nhất cho mọi PMO chưa có bằng chứng chung.

## 7. Văn hoá tổ chức và quản trị thay đổi

### 7.1. "Culture eats strategy for breakfast" không phải của Drucker

Câu "văn hoá ăn chiến lược thay bữa sáng" thường được gán cho Peter Drucker. Quote Investigator (2017) truy được bản khớp sớm nhất là bài của hai nhà tư vấn Bill Moore và Jerry Rose trên tạp chí ngành giấy *PIMA's North American Papermaker*, số tháng 9/2000, trong đó họ dẫn một tiêu đề của Giga Information Group từ tháng 3/2000. Drucker, mất năm 2005, không xuất hiện trong các trích dẫn sớm nhất; tên ông chỉ được gắn vào câu này từ khoảng năm 2011. Quote Investigator cũng ghi nhận một cách diễn đạt tiền thân trong sách về văn hoá tổ chức của Edgar Schein năm 1985.

Cách trích đúng: "câu nói thường được gán cho Peter Drucker, nhưng không có căn cứ".

### 7.2. Quản trị thay đổi và con số "70%"

Dự án thường kết thúc bằng một thay đổi: hệ thống mới, quy trình mới, sản phẩm mới. Quản trị thay đổi (change management) giúp tổ chức thật sự dùng thứ dự án tạo ra. Các nguyên tắc hay được dạy, như để người bị ảnh hưởng tham gia sớm, chọn đúng người dẫn dắt và giao tiếp liên tục, gần với mô hình tám bước của Kotter (1996), bắt đầu bằng tạo cảm giác cấp bách và kết thúc bằng gắn cách làm mới vào văn hoá tổ chức. Đây là đối chiếu ở mức khái quát, không phải ánh xạ từng bước.

Con số "70% sáng kiến thay đổi thất bại" hay mở đầu các bài về chủ đề này không có bằng chứng hợp lệ (Hughes, 2011; xem mục 2.4).

## 8. Thảo luận và kết luận

### 8.1. Trả lời câu hỏi chính

Các tuyên bố nền tảng thường dùng để giới thiệu nghề quản lý dự án được bằng chứng ủng hộ đến mức nào? Bảng 3 tóm tắt.

**Bảng 3.** Tóm tắt mức bằng chứng cho từng tuyên bố

| Tuyên bố phổ biến | Mức bằng chứng | Nên nói thế nào |
|---|---|---|
| 48% trễ hạn, 43% vượt ngân sách, 31% không đạt mục tiêu | Thấp cho câu hỏi "tỷ lệ thật" | "Theo ước tính trung bình của người trả lời PMI Pulse 2018…" |
| Hàng nghìn tỷ USD lãng phí mỗi năm | Thấp; ngoại suy hai bước | "PMI ước tính khoảng 2 nghìn tỷ USD/năm, dựa trên Brightline" |
| 87,7 triệu người đến 2027 | Trung bình; dự báo có nguồn rõ | "Dự báo của PMI cho 11 nước, gồm cả vị trí có một phần là quản lý dự án" |
| Quản lý dự án tạo ra giá trị | Trung bình; chủ yếu tương quan | "Có thể tạo giá trị; phụ thuộc bối cảnh và cách đo" |
| Ma trận cho PM nhiều quyền hơn | Đúng một phần | "Project matrix thì có; functional matrix thì không" |
| PMO giúp dự án tốt hơn | Thấp đến trung bình | "Một số đặc điểm PMO, như chuẩn và phương pháp chung, gắn với hiệu quả tốt hơn" |
| "Culture eats strategy for breakfast" (Drucker) | Không có căn cứ về tác giả | "Thường được gán cho Drucker, không có căn cứ" |
| 70% thay đổi tổ chức thất bại | Không có bằng chứng hợp lệ | Không dùng như số liệu |

Quản lý dự án **có** bằng chứng về giá trị, nhưng giá trị đó nhiều chiều, phụ thuộc bối cảnh và khó lượng hoá (Aubry & Hobbs, 2011; Shenhar et al., 2001; Thomas & Mullaly, 2007). Trớ trêu là các con số khủng hoảng hay được dùng để mở đầu lại là bằng chứng yếu nhất cho luận điểm này. Bài không khẳng định tỷ lệ thất bại thật cao hay thấp. Điều bài khẳng định là các con số đang lưu hành không đủ tin cậy để làm căn cứ định lượng.

### 8.2. Bốn thói quen cho người làm quản lý dự án

1. **Khi trích số liệu ngành, ghi năm, tổ chức và cách đo.** "PMI Pulse 2018, trung bình ước tính của người trả lời" dài hơn "48% dự án trễ hạn", nhưng đúng hơn và khó bị bác hơn.
2. **Phân biệt "đúng hạn" với "thành công".** Trong báo cáo dự án, ghi rõ mẫu số và ngày chốt như ở mục 2.5, và báo thêm ít nhất một chiều thành công ngoài thời gian và chi phí.
3. **Ở tổ chức ma trận, hỏi đó là loại ma trận nào.** Quyền quyết định nhân sự và ngân sách nằm ở PM hay trưởng phòng cho biết bạn đang ở điểm nào trên dải ở Hình 3.
4. **Khi vào một PMO, hỏi PMO đó làm gì và đo giá trị ra sao.** Năm câu hỏi ở Bảng 2 là điểm bắt đầu.

### 8.3. Giới hạn và hướng mở

Đây là tổng quan tường thuật, không có protocol tìm kiếm hệ thống. Một số nguồn chỉ được đọc ở mức tóm tắt (Dai & Wells, 2004; Galbraith, 1971; Hobbs et al., 2008), nên mô tả về chúng được giữ ở mức đó. Bằng chứng về ma trận đã cũ và chỉ từ Mỹ. Ví dụ ở mục 2.5 dùng dữ liệu mô phỏng, chỉ để minh hoạ cách định nghĩa chỉ số.

Khoảng trống lớn nhất là thiếu dữ liệu **đo khách quan, độc lập, có mẫu xác suất** về tỷ lệ thành công của dự án thông thường, ngoài megaproject. Cho đến khi có loại dữ liệu đó, câu trả lời trung thực cho câu hỏi "bao nhiêu phần trăm dự án thất bại" là: chưa ai biết chắc, và câu trả lời phụ thuộc vào định nghĩa thất bại.

Các bài tiếp theo của loạt đi sâu vào từng mắt xích: định nghĩa thành công và mục tiêu trong bài về [khởi tạo dự án](/blog/project-initiation-starting-a-successful-project/), vì sao dự án trễ hạn trong bài về [lập kế hoạch](/blog/project-planning-putting-it-all-together/), nhóm và an toàn tâm lý trong bài về [thực thi dự án](/blog/project-execution-running-the-project/), và Agile so với Waterfall trong bài [Agile có hiệu quả hơn Waterfall?](/blog/agile-project-management/).

## Tài liệu tham khảo

Aubry, M., & Hobbs, B. (2011). A fresh look at the contribution of project management to organizational performance. *Project Management Journal, 42*(1), 3–16. https://doi.org/10.1002/pmj.20213

Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists: 50 essential concepts*. O'Reilly Media.

Dai, C. X., & Wells, W. G. (2004). An exploration of project management office features and their relationship to project performance. *International Journal of Project Management, 22*(7), 523–532. https://doi.org/10.1016/j.ijproman.2004.04.001

Eveleens, J. L., & Verhoef, C. (2010). The rise and fall of the Chaos report figures. *IEEE Software, 27*(1), 30–36. https://doi.org/10.1109/MS.2009.154

Flyvbjerg, B. (2014). What you should know about megaprojects and why: An overview. *Project Management Journal, 45*(2), 6–19. https://doi.org/10.1002/pmj.21409

Ford, R. C., & Randolph, W. A. (1992). Cross-functional structures: A review and integration of matrix organization and project management. *Journal of Management, 18*(2), 267–294. https://doi.org/10.1177/014920639201800204

Galbraith, J. R. (1971). Matrix organization designs: How to combine functional and project forms. *Business Horizons, 14*(1), 29–40. https://doi.org/10.1016/0007-6813(71)90037-1

Glass, R. L. (2006). The Standish report: Does it really describe a software crisis? *Communications of the ACM, 49*(8), 15–16. https://doi.org/10.1145/1145287.1145301

Hobbs, B., & Aubry, M. (2007). A multi-phase research program investigating project management offices (PMOs): The results of phase 1. *Project Management Journal, 38*(1), 74–86. https://doi.org/10.1177/875697280703800108

Hobbs, B., & Aubry, M. (2008). An empirically grounded search for a typology of project management offices. *Project Management Journal, 39*(S1), S69–S82. https://doi.org/10.1002/pmj.20061

Hobbs, B., Aubry, M., & Thuillier, D. (2008). The project management office as an organisational innovation. *International Journal of Project Management, 26*(5), 547–555. https://doi.org/10.1016/j.ijproman.2008.05.008

Hughes, M. (2011). Do 70 per cent of all organizational change initiatives really fail? *Journal of Change Management, 11*(4), 451–464. https://doi.org/10.1080/14697017.2011.630506

Jørgensen, M., & Moløkken-Østvold, K. (2006). How large are software cost overruns? A review of the 1994 CHAOS report. *Information and Software Technology, 48*(4), 297–301. https://doi.org/10.1016/j.infsof.2005.07.002

Kotter, J. P. (1996). *Leading change*. Harvard Business School Press.

Larson, E. W., & Gobeli, D. H. (1987). Matrix management: Contradictions and insights. *California Management Review, 29*(4), 126–138. https://doi.org/10.2307/41162135

Larson, E. W., & Gobeli, D. H. (1989). Significance of project management structure on development success. *IEEE Transactions on Engineering Management, 36*(2), 119–125. https://doi.org/10.1109/17.18828

Mir, F. A., & Pinnington, A. H. (2014). Exploring the value of project management: Linking project management performance and project success. *International Journal of Project Management, 32*(2), 202–217. https://doi.org/10.1016/j.ijproman.2013.05.012

Project Management Institute. (n.d.). *The standard for project management and PMBOK guide*. Retrieved November 29, 2026, from https://www.pmi.org/standards/pmbok

Project Management Institute. (2017a). *Pulse of the profession 2017: Success rates rise — Transforming the high cost of low performance*. https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/pulse-of-the-profession-2017.pdf

Project Management Institute. (2017b). *Project management job growth and talent gap 2017–2027*. https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/job-growth-report.pdf

Project Management Institute. (2018). *Success in disruptive times: Expanding the value delivery landscape to address the high cost of low performance* (Pulse of the Profession 2018). https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/pulse-of-the-profession-2018.pdf

Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide) – Seventh edition and The standard for project management*. Project Management Institute.

Quote Investigator. (2017, May 23). *Culture eats strategy for breakfast*. Updated April 17, 2025. https://quoteinvestigator.com/2017/05/23/culture-eats/

Shenhar, A. J., Dvir, D., Levy, O., & Maltz, A. C. (2001). Project success: A multidimensional strategic concept. *Long Range Planning, 34*(6), 699–725. https://doi.org/10.1016/S0024-6301(01)00097-8

Thomas, J., & Mullaly, M. (2007). Understanding the value of project management: First steps on an international investigation in search of value. *Project Management Journal, 38*(3), 74–89. https://doi.org/10.1002/pmj.20007

Thomas, J., & Mullaly, M. (2008). *Researching the value of project management*. Project Management Institute.
