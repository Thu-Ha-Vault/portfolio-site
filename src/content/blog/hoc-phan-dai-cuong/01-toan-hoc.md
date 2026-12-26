---
title: 'Đại số tuyến tính trong sinh học dữ liệu: bình phương tối thiểu, PCA và SVD'
type: article
tags:
  - article
  - university-courses
  - linear-algebra
  - bioinformatics
  - gene-expression
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 01 - Toán học.md
url: /blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 1
translationUrl: /en/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/
translationTitle: 'Linear algebra for biological data: least squares, PCA, and SVD'
description: >-
  PCA, SVD và hồi quy trong phân tích biểu hiện gen là đại số tuyến tính năm
  nhất: định lý, điều kiện và demo R trên bộ RNA-seq airway.
isIndex: false
---
Hồi quy tuyến tính theo design matrix, phân tích thành phần chính (principal component analysis, PCA) và phân tích giá trị kỳ dị (singular value decomposition, SVD) là ba công cụ dùng nhiều nhất khi phân tích dữ liệu biểu hiện gen, và cả ba đều là Đại số tuyến tính năm nhất: chiếu trực giao, chéo hoá trực giao ma trận đối xứng, SVD. Bài này nối từng công cụ với định lý đứng sau nó và nêu các điều kiện hay bị bỏ qua. Nghiệm bình phương tối thiểu chỉ duy nhất khi các cột của design matrix độc lập tuyến tính. Ma trận chéo hoá trực giao được khi và chỉ khi nó đối xứng. Dữ liệu phải căn giữa trước PCA. Phần thực hành bằng R dùng bộ RNA-seq công khai airway (8 mẫu từ 4 dòng tế bào cơ trơn đường thở người, có hoặc không có dexamethasone 1 µM trong 18 giờ): `eigen`, `svd` và `prcomp` cho cùng bảy trị riêng khác 0, PC1 giữ 40,8% phương sai và tách mẫu theo thuốc. Bài viết cho sinh viên sinh học và người mới vào bioinformatics đang dùng `prcomp()` hay `plotPCA()` mà chưa rõ bên trong chúng tính gì.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Khớp mô hình tuyến tính cho một gen là giải bài toán bình phương tối thiểu $X\beta \approx y$; nghiệm thoả phương trình chuẩn $X^TX\hat\beta = X^Ty$ và duy nhất khi các cột của $X$ độc lập tuyến tính.
- PCA là chéo hoá trực giao ma trận hiệp phương sai; PC1 là vector riêng ứng với trị riêng lớn nhất, trị riêng là phương sai dọc PC đó.
- SVD của ma trận đã căn giữa cho cả PCA lẫn nghiệm bình phương tối thiểu; `prcomp` trong R tính PCA bằng SVD.
- Với $n$ mẫu, có tối đa $n-1$ PC có phương sai khác 0: airway có 8 mẫu nên có 7.

</div>

## 1. Dữ liệu biểu hiện gen là một ma trận

Sau khi gióng hàng read và đếm, một thí nghiệm RNA-seq cho một bảng số: mỗi gen một hàng, mỗi mẫu một cột, ô là số read của gen trong mẫu. Bộ airway có 63.677 gen × 8 mẫu; bỏ những gen tổng số read không quá 1 còn 29.391 gen (Love et al., 2015; Love, n.d.). Tám mẫu đến từ bốn dòng tế bào cơ trơn đường thở, mỗi dòng có một mẫu xử lý dexamethasone và một mẫu đối chứng (Himes et al., 2014).

Một hàng của bảng là profile của một gen qua các mẫu. Sau biến đổi VST, chẳng hạn, gen DUSP1 có giá trị 9,4 đến 10,1 ở bốn mẫu đối chứng và 12,2 đến 12,8 ở bốn mẫu xử lý. Một cột cho biết một mẫu trông thế nào qua hàng chục nghìn gen.

Ba câu hỏi thường gặp trên bảng này ứng với ba công cụ (Hình 1).

```mermaid
flowchart TB
    A["Ma trận biểu hiện<br/>mẫu × gen"] --> B["Gen này có đổi<br/>biểu hiện không?"]
    A --> C["Mẫu nhóm theo<br/>yếu tố nào?"]
    A --> D["Có mẫu hình biểu<br/>hiện chung không?"]
    B --> E["Hồi quy:<br/>bình phương tối thiểu"]
    C --> F["PCA:<br/>chéo hoá trực giao"]
    D --> G["SVD:<br/>eigengenes"]
```
*Hình 1. Ba câu hỏi trên ma trận biểu hiện và công cụ đại số tuyến tính tương ứng.*

**Quy ước hàng và cột.** Thống kê viết ma trận dữ liệu $X$ cỡ $n \times p$: hàng là quan sát (mẫu), cột là biến (gen). Đối tượng dữ liệu của Bioconductor lưu ngược lại, gen × mẫu. Hàm `prcomp` coi hàng là quan sát, nên phải chuyển vị trước khi gọi (R Core Team, n.d.-b). Quên bước này thì phần mềm coi mỗi gen là một quan sát và trả về PCA của gen, không phải của mẫu.

**Căn giữa và chuẩn hoá.** Căn giữa (centering) là trừ trung bình của mỗi gen khỏi cột của nó, thu được $X_c$. PCA đo phương sai quanh trung bình, nên căn giữa là bắt buộc. Chuẩn hoá phương sai (scaling) chia thêm mỗi cột cho độ lệch chuẩn; đây là lựa chọn có hậu quả, bàn ở mục 6.

**Biến đổi trước khi đo khoảng cách.** Với dữ liệu đếm, phương sai tăng theo trung bình, nên PCA trên số đếm thô bị vài gen biểu hiện rất mạnh chi phối. Workflow RNA-seq của Bioconductor khuyên biến đổi ổn định phương sai (variance stabilizing transformation, VST) hoặc rlog trước khi tính khoảng cách mẫu hay PCA (Love et al., 2014, 2015).

Vài khái niệm năm nhất dùng ngay ở đây: chuyển vị, tích vô hướng, chuẩn, và nhận xét rằng $A^TA$ luôn đối xứng (Chasnov, 2022, Lecture 4). Tích vô hướng của hai cột gen đã căn giữa, chia cho $n-1$, là hiệp phương sai của hai gen đó; chuẩn của hiệu hai hàng là khoảng cách Euclid giữa hai mẫu. Nhận xét về $A^TA$ sẽ dẫn thẳng tới ma trận hiệp phương sai ở mục 3. Còn mục tiếp theo đi vào câu hỏi đầu tiên trong Hình 1: một gen có đổi biểu hiện không.

## 2. Hệ phương trình, bình phương tối thiểu và hồi quy tuyến tính

### 2.1. Từ $Ax = b$ đến $X\beta \approx y$

Câu hỏi "gen DUSP1 có tăng khi xử lý dexamethasone không, sau khi đã tính đến khác biệt giữa các dòng tế bào?" được viết thành mô hình tuyến tính $y = X\beta + \varepsilon$. $y$ là vector 8 giá trị biểu hiện của gen (đã biến đổi VST), $X$ là design matrix 8 × 5 (Bảng 1): một cột hệ số chặn, ba cột biến giả cho ba dòng tế bào so với dòng tham chiếu, một cột cho dexamethasone.

**Bảng 1.** Design matrix `~ cell + dex` của airway (dòng tham chiếu N052611, mức tham chiếu "không xử lý")

| Mẫu | Hệ số chặn | N061011 | N080611 | N61311 | dex |
| --- | --- | --- | --- | --- | --- |
| SRR1039508 | 1 | 0 | 0 | 1 | 0 |
| SRR1039509 | 1 | 0 | 0 | 1 | 1 |
| SRR1039512 | 1 | 0 | 0 | 0 | 0 |
| SRR1039513 | 1 | 0 | 0 | 0 | 1 |
| SRR1039516 | 1 | 0 | 1 | 0 | 0 |
| SRR1039517 | 1 | 0 | 1 | 0 | 1 |
| SRR1039520 | 1 | 1 | 0 | 0 | 0 |
| SRR1039521 | 1 | 1 | 0 | 0 | 1 |

Hệ $X\beta = y$ có 8 phương trình, 5 ẩn. Theo định lý Kronecker–Capelli, hệ $Ax = b$ có nghiệm khi và chỉ khi hạng của ma trận bổ sung $\bar A = [A \mid b]$ bằng hạng của $A$ (Bùi, 2009, Định lý 2.6). Dữ liệu đo có nhiễu nên $y$ gần như không bao giờ nằm đúng trong không gian cột của $X$. Với DUSP1 trên airway, hạng của $[X \mid y]$ là 6, lớn hơn hạng 5 của $X$, nên hệ vô nghiệm. Không có bộ năm hệ số nào tái tạo đúng cả tám giá trị đo. Thí nghiệm có lặp lại hầu như luôn rơi vào cảnh này, vì số mẫu thường lớn hơn số tham số. Vậy câu hỏi phải đổi: tìm $\hat\beta$ sao cho $X\hat\beta$ gần $y$ nhất, tức làm nhỏ nhất tổng bình phương phần dư $\|y - X\beta\|^2$.

### 2.2. Hình học: chiếu trực giao và phương trình chuẩn

Các vector dạng $X\beta$ lấp đầy không gian cột $C(X)$. Điểm gần $y$ nhất trong $C(X)$ là hình chiếu trực giao của $y$ lên $C(X)$; phần dư $y - X\hat\beta$ vuông góc với mọi cột của $X$, tức $X^T(y - X\hat\beta) = 0$. Sắp xếp lại được **phương trình chuẩn** (normal equations):

$$X^TX\hat\beta = X^Ty.$$

![Bình phương tối thiểu là chiếu trực giao y lên không gian cột của X (ví dụ 3 quan sát, 2 tham số](/vault-assets/bv-01-toan-hoc-1-942cefad.webp)
*Hình 2. Bình phương tối thiểu là chiếu trực giao $y$ lên không gian cột của $X$ (ví dụ 3 quan sát, 2 tham số; minh hoạ).*

Chasnov (2022, Lectures 25–27) trình bày đúng lập luận này, kèm một điều kiện dễ bị lướt qua: phương trình chuẩn có **nghiệm duy nhất khi các cột của $X$ độc lập tuyến tính**. Khi đó $X^TX$ khả nghịch, $\hat\beta = (X^TX)^{-1}X^Ty$, và ma trận chiếu $P = X(X^TX)^{-1}X^T$ thoả $P^2 = P$. Chiếu hai lần cũng chỉ như chiếu một lần. Trong thống kê, $P$ là "hat matrix" vì nó biến $y$ thành $\hat y$.

### 2.3. Khi cột không độc lập: hệ số `NA`

Giả sử design matrix có cả hệ số chặn lẫn bốn biến giả cho bốn dòng tế bào. Tổng bốn cột biến giả bằng đúng cột hệ số chặn, nên 6 cột chỉ có hạng 5. $X^TX$ suy biến, và phương trình chuẩn có vô số nghiệm. R xử lý bằng cách bỏ cột thừa và báo `NA` cho hệ số đó (Bước 3, mục 5). Vì vậy, khi bảng hệ số có `NA`, việc đầu tiên nên làm là kiểm hạng của design matrix.

DESeq2 khớp mô hình tuyến tính suy rộng (generalized linear model, GLM) negative binomial cho từng gen chứ không phải mô hình Gauss. Design matrix "mở rộng" mà DESeq2 dùng khi co (shrinkage) log fold change không có hạng đủ, nhưng vẫn có nghiệm duy nhất nhờ prior tâm 0 đóng vai trò regularization (Love et al., 2014).

### 2.4. Giải trong thực tế: không nghịch đảo $X^TX$

Phần mềm không tính $(X^TX)^{-1}X^Ty$ theo đúng công thức. Số điều kiện (condition number) của $X^TX$ bằng bình phương số điều kiện của $X$, $\kappa(X^TX) = \kappa(X)^2$, nên lập phương trình chuẩn khuếch đại sai số làm tròn khi các cột gần cộng tuyến (Trefethen & Bau, 1997, Lectures 18–19). Cách tránh thứ nhất là phân tích QR: viết $X = QR$ với $Q$ có cột trực chuẩn, $R$ tam giác trên, rồi giải $R\hat\beta = Q^Ty$; quy trình Gram–Schmidt chính là ý tưởng của QR. Cách thứ hai là SVD (mục 4; Golub & Reinsch, 1970). Hàm `lm()` trong R dùng QR (R Core Team, n.d.-a). Với hệ vuông, bộ giải dựa trên khử Gauss có đổi hàng (partial pivoting), viết gọn thành $PA = LU$ với $P$ là ma trận hoán vị (Chasnov, 2022, Lecture 10; Golub & Van Loan, 2013).

### 2.5. Đọc hệ số sinh học

Với design ở Bảng 1, hệ số của cột dex là chênh lệch biểu hiện trung bình giữa mẫu xử lý và mẫu đối chứng **trong cùng dòng tế bào**. Trên airway, hệ số này của DUSP1 là 2,88 trên thang VST. Theo vignette của DESeq2, dữ liệu sau VST nằm trên thang log2 khi số đếm lớn (Love et al., n.d.), nên con số này tương ứng thô với mức tăng khoảng $2^{2{,}88} \approx 7$ lần; log fold change chính thức vẫn nên lấy từ mô hình negative binomial của DESeq2. Hệ số chặn (9,96) là mức biểu hiện ước lượng của dòng tham chiếu khi không xử lý. Các hệ số dòng tế bào là chênh lệch so với dòng tham chiếu đó. Đổi dòng tham chiếu thì các hệ số này đổi theo, còn hệ số dex và giá trị khớp $\hat y$ giữ nguyên, vì không gian cột của $X$ không đổi. Tính chất thống kê của ước lượng bình phương tối thiểu xem thêm ở Linear and Logistic Regression; một ví dụ hồi quy bội trên dữ liệu không phải sinh học có ở [Phân tích dữ liệu nhà ở Boston](/blog/tieu-luan-van-dung-r-phan-tich-du-lieu-nha-o-boston/).

## 3. Trị riêng, chéo hoá trực giao và PCA

### 3.1. Trị riêng và chéo hoá

Số thực $\lambda$ là trị riêng của ma trận vuông $A$ nếu có vector $x \neq 0$ với $Ax = \lambda x$; các trị riêng là nghiệm của phương trình đặc trưng $\det(A - \lambda I) = 0$ (Bùi, 2009, Định nghĩa 4.24–4.25). Ma trận vuông cấp $n$ chéo hoá được, tức viết được $A = S\Lambda S^{-1}$ với $\Lambda$ chéo, khi và chỉ khi nó có $n$ vector riêng độc lập tuyến tính (Bùi, 2009, Định lý 4.20; Chasnov, 2022, Lecture 35).

<div class="callout callout-example">
<p class="callout-title">Ví dụ tính tay</p>

Với $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, phương trình đặc trưng là $(2-\lambda)^2 - 1 = 0$, cho $\lambda_1 = 3$ và $\lambda_2 = 1$. Vector riêng đơn vị tương ứng là $\tfrac{1}{\sqrt 2}(1, 1)$ và $\tfrac{1}{\sqrt 2}(1, -1)$, có tích vô hướng bằng 0. Nếu $A$ là ma trận hiệp phương sai của hai gen, PC1 là hướng "cả hai gen cùng tăng" và giữ $3/(3+1) = 75\%$ phương sai.

</div>

### 3.2. Ma trận hiệp phương sai và định lý chéo hoá trực giao

Ma trận hiệp phương sai mẫu của dữ liệu đã căn giữa là

$$S = \frac{1}{n-1}X_c^TX_c.$$

$S$ đối xứng (vì $A^TA$ luôn đối xứng) và nửa xác định dương: với mọi $x$, $x^TSx = \|X_cx\|^2/(n-1) \ge 0$. Nói theo ngôn ngữ giáo trình, $S$ là ma trận của một dạng toàn phương không âm (Bùi, 2009, Chương 5 §1).

Định lý cần nhớ ở đây: ma trận vuông **chéo hoá trực giao được khi và chỉ khi nó đối xứng** (Bùi, 2009, Định lý 5.26). Nghĩa là có ma trận trực giao $Q$ ($Q^TQ = I$) với $S = Q\Lambda Q^T$. Cách làm có ba bước: tìm cơ sở của từng không gian riêng, trực chuẩn hoá bằng Gram–Schmidt, rồi xếp các vector thành cột của $Q$. Với ma trận đối xứng, vector riêng ứng với các trị riêng khác nhau tự động trực giao (Strang, 2016). Vì $S$ nửa xác định dương, các trị riêng đều không âm.

Các PC vuông góc với nhau, và phương sai giải thích không bao giờ âm. Phần mềm không đặt ra hai điều này. Chúng là hệ quả của định lý chéo hoá trực giao áp vào một ma trận đối xứng nửa xác định dương.

### 3.3. PCA là bài toán cực trị của dạng toàn phương

Giáo trình Đại số tuyến tính có một bài toán: tìm cực trị của $Q(x) = x^TAx$ với điều kiện $x^Tx = 1$, $A$ đối xứng. Sau phép đổi biến trực giao, $\lambda_{\min} \le Q(x) \le \lambda_{\max}$, và cực đại đạt tại vector riêng ứng với trị riêng lớn nhất (Bùi, 2009, Chương 5 §4.5).

Thay $A$ bằng $S$: $x^TSx$ chính là phương sai của dữ liệu khi chiếu lên hướng đơn vị $x$. Hướng làm phương sai lớn nhất là PC1, và phương sai đạt được là $\lambda_1$. PC2 là hướng có phương sai lớn nhất trong các hướng vuông góc với PC1, và cứ thế. Jolliffe và Cadima (2016) trình bày PCA đúng như vậy: các hệ số của PC là vector riêng đơn vị của $S$, trị riêng là phương sai của tổ hợp tuyến tính tương ứng.

![Dữ liệu mô phỏng 200 điểm của hai gen: PC1 có lambda_1 = 3{,}35 (91% phương sai), PC2 vuông góc với PC1](/vault-assets/bv-01-toan-hoc-2-143cd7e1.webp)
*Hình 3. Dữ liệu mô phỏng 200 điểm của hai gen: PC1 có $\lambda_1 = 3{,}35$ (91% phương sai), PC2 vuông góc với PC1.*

Tỉ lệ phương sai giải thích của PC thứ $k$ là $\lambda_k / \sum_j \lambda_j$; vẽ các tỉ lệ này theo $k$ được scree plot (Hình 4, mục 5). Tổng các trị riêng bằng vết (trace) của $S$, tức tổng phương sai của mọi gen, nên chéo hoá trực giao chỉ phân phối lại tổng phương sai sang các hướng mới chứ không tạo thêm hay làm mất phương sai.

### 3.4. Gốc lịch sử và ứng dụng

Pearson (1901) tìm đường thẳng và mặt phẳng khớp gần nhất với một đám điểm; Hotelling (1933) phát triển phương pháp theo hướng phân tích biến và đặt tên "principal components". Trong sinh học, PCA thường được dùng vào hai việc. Việc thứ nhất là kiểm tra chất lượng: mẫu nhóm theo điều kiện thí nghiệm, hay theo lô xử lý. Leek et al. (2010) khảo sát nhiều bộ dữ liệu thông lượng cao và thấy biến đại diện cho lô (ngày chạy, nhóm xử lý) tương quan mạnh với một trong các PC đầu ở tất cả các bộ. Việc thứ hai thuộc di truyền quần thể, nơi phân tích trị riêng trên ma trận kiểu gen dùng để mô tả cấu trúc quần thể (Patterson et al., 2006).

Chéo hoá trực giao cần ma trận hiệp phương sai $p \times p$. Với 500 gen, đó là ma trận 500 × 500. Với 20.000 gen, nó có 400 triệu phần tử. Mục tiếp theo dùng một phân tích làm việc thẳng trên ma trận dữ liệu mà vẫn cho cùng kết quả.

## 4. SVD: một phân tích nối tất cả

### 4.1. Phát biểu

Mọi ma trận thực $X$ cỡ $n \times p$ viết được dưới dạng

$$X = U\Sigma V^T,$$

với $U$ ($n \times r$) và $V$ ($p \times r$) có các cột trực chuẩn, $\Sigma$ chéo với các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ (Golub & Van Loan, 2013; Strang, 2016; Trefethen & Bau, 1997). Khác với chéo hoá, SVD tồn tại cho mọi ma trận, kể cả ma trận chữ nhật như ma trận biểu hiện 8 × 500.

### 4.2. SVD và PCA

Nếu $X_c = U\Sigma V^T$ thì

$$X_c^TX_c = V\Sigma U^TU\Sigma V^T = V\Sigma^2V^T.$$

Đây chính là chéo hoá trực giao của $(n-1)S$. Do đó cột của $V$ là hướng các PC, $\sigma_k^2/(n-1)$ là trị riêng của $S$, và điểm số (score) của các mẫu trên PC là $X_cV = U\Sigma$. Jolliffe và Cadima (2016) viết gọn: PCA tương đương với SVD của ma trận dữ liệu đã căn giữa theo cột.

### 4.3. SVD và bình phương tối thiểu

Thay $X = U\Sigma V^T$ vào phương trình chuẩn được $\hat\beta = V\Sigma^{+}U^Ty$, trong đó $\Sigma^{+}$ nghịch đảo các giá trị kỳ dị khác 0. Golub và Reinsch (1970) đưa ra thuật toán SVD cho bình phương tối thiểu; cách này ổn định cả khi $X$ gần suy biến, vì giá trị kỳ dị quá nhỏ có thể bỏ thay vì nghịch đảo.

### 4.4. Xấp xỉ hạng thấp và eigengenes

Giữ $k$ giá trị kỳ dị lớn nhất được $X_k = U_k\Sigma_kV_k^T$, là xấp xỉ hạng $k$ tốt nhất của $X$ theo chuẩn Frobenius (Eckart & Young, 1936). Sai số còn lại là $\|X - X_k\|_F = \sqrt{\sum_{j>k}\sigma_j^2}$.

Alter et al. (2000) đưa ý này vào genomics: SVD chuyển dữ liệu từ không gian gen × array sang không gian "eigengenes" × "eigenarrays"; các thành phần được suy ra là nhiễu hoặc artefact có thể lọc bỏ, và gen có thể sắp xếp theo mẫu hình biểu hiện. Cùng năm, Holter et al. (2000) dùng SVD và thấy chỉ vài mẫu hình đặc trưng đã nắm được phần chính của tập profile biểu hiện.

### 4.5. Vì sao phần mềm dùng SVD

Tài liệu của `prcomp` ghi rõ: phép tính dùng SVD của ma trận đã căn giữa (và có thể đã chuẩn hoá), không dùng `eigen` trên ma trận hiệp phương sai, vì đó là cách được ưa dùng về độ chính xác số học; phương sai dùng mẫu số $N-1$ (R Core Team, n.d.-b). Lý do giống mục 2.4: lập $X_c^TX_c$ bình phương số điều kiện. Ngoài ra, với 8 mẫu × 500 gen, SVD làm việc trên ma trận 8 × 500 thay vì ma trận hiệp phương sai 500 × 500.

**Bảng 2.** Khái niệm Đại số tuyến tính, công cụ phân tích và hàm R

| Khái niệm | Dùng trong | Hàm R |
| --- | --- | --- |
| Khử Gauss, $PA = LU$ | giải hệ vuông | `solve` |
| Chiếu trực giao, phương trình chuẩn | hồi quy tuyến tính | `solve(t(X) %*% X, t(X) %*% y)` |
| Gram–Schmidt, QR | hồi quy ổn định | `qr.solve`, `lm` |
| Chéo hoá trực giao | PCA qua ma trận hiệp phương sai | `eigen(cov(Xc))` |
| SVD | PCA, xấp xỉ hạng thấp, bình phương tối thiểu | `svd`, `prcomp` |
| Hạng | kiểm design matrix, số PC khác 0 | `qr(X)$rank` |

## 5. Thực hành bằng R trên bộ dữ liệu airway

Phần này kiểm bằng số các đẳng thức ở mục 2–4. Code chạy với R 4.4.3, Bioconductor 3.20 (airway 1.26.0, DESeq2 1.46.0, limma 3.62.2). Bộ airway thuộc GEO GSE52778 (Love, n.d.).

**Chuẩn bị dữ liệu.** Đặt mẫu không xử lý làm mức tham chiếu, bỏ gen gần như không có read, biến đổi VST, chọn 500 gen biến thiên nhất (đúng mặc định `ntop = 500` của `plotPCA` trong DESeq2), rồi chuyển vị và căn giữa.

```r
# BiocManager::install(c("airway", "DESeq2", "limma"))
library(airway); library(DESeq2); library(limma)

data(airway)
airway$dex <- relevel(airway$dex, ref = "untrt")   # mẫu không xử lý làm mức tham chiếu
dds <- DESeqDataSet(airway, design = ~ cell + dex)
dds <- dds[rowSums(counts(dds)) > 1, ]             # bỏ gen gần như không có read
vsd <- vst(dds, blind = TRUE)                      # biến đổi ổn định phương sai

v   <- apply(assay(vsd), 1, var)
top <- order(v, decreasing = TRUE)[1:500]          # 500 gen biến thiên nhất, như plotPCA
X   <- t(assay(vsd)[top, ])                        # chuyển vị: hàng = mẫu, cột = gen
Xc  <- scale(X, center = TRUE, scale = FALSE)      # căn giữa từng gen
n   <- nrow(Xc)
```

**Bước 1: PCA ba cách.**

```r
e <- eigen(cov(Xc), symmetric = TRUE)              # (a) chéo hoá trực giao S (500 x 500)
s <- svd(Xc)                                       # (b) SVD của Xc (8 x 500)
p <- prcomp(X)                                     # (c) prcomp: căn giữa + SVD

round(cbind(eigen = e$values[1:n], svd = s$d^2 / (n - 1), prcomp = p$sdev^2), 4)
round(100 * p$sdev^2 / sum(p$sdev^2), 1)           # % phương sai từng PC
qr(Xc)$rank                                        # hạng của Xc
sum(e$vectors[, 1] * p$rotation[, 1])              # +1 hoặc -1: dấu tuỳ ý
```

Ba cột trùng nhau đến bốn chữ số thập phân: 296,72; 190,62; 123,17; 93,76; 11,72; 7,53; 4,00 và 0 (chênh lớn nhất giữa `eigen` và `svd` khoảng $6 \times 10^{-13}$). Tỉ lệ phương sai là 40,8%, 26,2%, 16,9%, 12,9%, 1,6%, 1,0%, 0,5% và 0%, khớp với `percentVar` mà `plotPCA` trả về cho PC1 và PC2. Hạng của $X_c$ là 7, nên trị riêng thứ tám bằng 0. Tích vô hướng giữa vector riêng đầu của `eigen` và cột đầu của `prcomp` là −1: cùng một hướng, ngược dấu.

![Scree plot của airway (VST, 500 gen biến thiên nhất)](/vault-assets/bv-01-toan-hoc-3-d81140e3.webp)
*Hình 4. Scree plot của airway (VST, 500 gen biến thiên nhất).*

**Bước 2: đọc biểu đồ.** Ở Hình 5 (trái), cả bốn mẫu xử lý dexamethasone nằm bên phải PC1, cả bốn mẫu đối chứng nằm bên trái: PC1 tách mẫu theo thuốc. PC2 tách theo dòng tế bào, với N080611 ở trên cùng và N061011 ở dưới cùng. Nhận xét này phù hợp với workflow Bioconductor: khác biệt giữa các dòng tế bào đáng kể nhưng không lớn hơn khác biệt do dexamethasone (Love et al., 2015).

**Bước 3: hồi quy một gen ba cách.** DUSP1 là một trong các gen đáp ứng glucocorticoid được Himes et al. (2014) nêu tên, trong 316 gen biểu hiện khác biệt mà nhóm báo cáo.

```r
cd <- as.data.frame(colData(vsd))
y  <- assay(vsd)["ENSG00000120129", ]              # DUSP1
Xd <- model.matrix(~ cell + dex, data = cd)        # design matrix 8 x 5

b_normal <- solve(t(Xd) %*% Xd, t(Xd) %*% y)       # phương trình chuẩn
b_qr     <- qr.solve(Xd, y)                        # phân tích QR
b_lm     <- coef(lm(y ~ cell + dex, data = cd))    # lm() (bên trong cũng là QR)
round(cbind(normal = drop(b_normal), qr = b_qr, lm = b_lm), 4)

# design thừa cột: hệ số chặn + cả 4 biến giả dòng tế bào
Xbad <- cbind(1, model.matrix(~ 0 + cell, cd), dex = as.numeric(cd$dex == "trt"))
qr(Xbad)$rank                                      # 5, trong khi có 6 cột
coef(lm(y ~ 0 + Xbad))                             # một hệ số là NA
```

**Bảng 3.** Hệ số hồi quy của DUSP1 (thang VST) theo ba cách giải

| Hệ số | Phương trình chuẩn | QR | `lm()` |
| --- | --- | --- | --- |
| Hệ số chặn | 9,9598 | 9,9598 | 9,9598 |
| N061011 | −0,1653 | −0,1653 | −0,1653 |
| N080611 | −0,5602 | −0,5602 | −0,5602 |
| N61311 | −0,4514 | −0,4514 | −0,4514 |
| dex | 2,8811 | 2,8811 | 2,8811 |

Ba cách giống nhau đến sai số làm tròn ($\approx 10^{-14}$). Ở đây $\kappa(X)^2 = \kappa(X^TX) \approx 29$, nhỏ, nên phương trình chuẩn không gặp vấn đề; với hàng chục biến gần cộng tuyến thì khác. Design thừa cột có hạng 5 trên 6 cột, và `lm()` trả `NA` cho cột dòng tế bào cuối cùng.

**Bước 4: loại hiệu ứng dòng tế bào.** Hồi quy mỗi gen theo dòng tế bào, lấy phần dư, rồi chạy lại PCA.

```r
C  <- model.matrix(~ cell, cd)
Xr <- X - C %*% qr.solve(C, X)                     # phần dư sau khi hồi quy từng gen theo cell
pr <- prcomp(Xr)
round(100 * pr$sdev^2 / sum(pr$sdev^2), 1)

rb <- removeBatchEffect(t(X), batch = cd$cell, design = model.matrix(~ dex, cd))
max(abs(scale(t(rb), scale = FALSE) - scale(Xr, scale = FALSE)))   # ~ 1e-15
```

Sau khi loại hiệu ứng dòng tế bào, PC1 giữ 92,0% phương sai và chỉ còn 4 PC khác 0. Con số 4 có thể đoán trước: phần dư nằm trong phần bù trực giao của không gian cột 4 chiều của `C`, nên hạng tối đa là $8 - 4 = 4$. Vì mỗi dòng tế bào có đúng một mẫu xử lý và một mẫu đối chứng, thiết kế cân bằng, kết quả trùng với `limma::removeBatchEffect` (có giữ hiệu ứng dex) đến $3 \times 10^{-15}$ sau khi căn giữa. Tài liệu của limma lưu ý hàm này dành cho vẽ biểu đồ và phân tích thăm dò như PCA, MDS, heatmap; khi kiểm định, nên đưa yếu tố lô vào mô hình tuyến tính (Ritchie et al., 2015; Smyth, 2025).

![PC1–PC2 của airway trước (trái) và sau (phải) khi loại hiệu ứng dòng tế bào](/vault-assets/bv-01-toan-hoc-4-5075662e.webp)
*Hình 5. PC1–PC2 của airway trước (trái) và sau (phải) khi loại hiệu ứng dòng tế bào. Màu: xử lý; hình dạng: dòng tế bào.*

**Bước 5: xấp xỉ hạng thấp.**

```r
err <- sapply(1:(n - 1), function(k) {
  Xk <- s$u[, 1:k, drop = FALSE] %*% diag(s$d[1:k], k) %*% t(s$v[, 1:k, drop = FALSE])
  norm(Xc - Xk, "F") / norm(Xc, "F")
})
round(100 * err)                                   # % sai số tái tạo, k = 1..7
```

Sai số tương đối giảm từ 77% ($k = 1$) xuống 57%, 40%, 18% ($k = 4$), rồi 13%, 7% và 0 ở $k = 7$, khớp chính xác công thức Eckart–Young. Bước nhảy lớn nhất nằm giữa $k = 3$ và $k = 4$, tương ứng với PC4 (12,9% phương sai). Ba thành phần còn lại cộng lại chỉ khoảng 3% phương sai. Như vậy, bốn mẫu hình đã đủ tái tạo phần lớn cấu trúc của 500 gen trên 8 mẫu, giống điều Holter et al. (2000) và Alter et al. (2000) quan sát.

<div class="callout callout-warning">
<p class="callout-title">Giới hạn của demo</p>

Demo chỉ minh hoạ cơ chế đại số, không lặp lại phân tích biểu hiện khác biệt của Himes et al. (2014). PCA chạy trên 500 gen biến thiên nhất sau VST với `blind = TRUE`; chọn số gen khác hay dùng rlog thì tỉ lệ phương sai sẽ khác. Hồi quy trên dữ liệu VST dùng để kiểm các đẳng thức, không thay cho kiểm định của DESeq2 hay limma.

</div>

![Sai số tái tạo tương đối X_c - X_k F / X_c F theo hạng k (airway)](/vault-assets/bv-01-toan-hoc-5-fc9e6fe3.webp)
*Hình 6. Sai số tái tạo tương đối $\|X_c - X_k\|_F / \|X_c\|_F$ theo hạng $k$ (airway).*

<div class="callout callout-example">
<p class="callout-title">Phiên bản Python</p>

Cùng phép so sánh trên dữ liệu mô phỏng 8 mẫu × 50 gen:
```python
# pip install numpy scikit-learn
import numpy as np
from sklearn.decomposition import PCA

rng = np.random.default_rng(0)
X = rng.normal(size=(8, 50))              # 8 mẫu x 50 gen (mô phỏng)
X[4:, :10] += 2.0                         # 4 mẫu cuối tăng biểu hiện 10 gen đầu
Xc = X - X.mean(axis=0)                   # căn giữa từng gen

lam = np.linalg.eigvalsh(np.cov(Xc, rowvar=False))[::-1][:8]   # (a) trị riêng của S
U, d, Vt = np.linalg.svd(Xc, full_matrices=False)               # (b) SVD
pca = PCA().fit(X)                                              # (c) scikit-learn

print(np.allclose(lam[:7], d[:7]**2 / 7), np.allclose(pca.explained_variance_[:7], lam[:7]))
print(np.round(100 * pca.explained_variance_ratio_, 1))
```
Hai dòng in ra `True True` và tỉ lệ phương sai, với PC thứ tám bằng 0.

</div>

## 6. Bẫy thường gặp và giới hạn

**Quên chuyển vị hoặc quên căn giữa.** `prcomp` coi hàng là quan sát và mặc định căn giữa. Tự tính bằng `svd` hay `eigen` thì bạn phải tự căn giữa. Nếu không, PC1 thường chỉ gần đúng hướng của vector trung bình thay vì hướng biến thiên. Trên airway, SVD của ma trận chưa căn giữa cho vector kỳ dị đầu gần như trùng hướng trung bình (cosin góc ≈ 0,99999).

**Có chuẩn hoá hay không.** PC tính từ ma trận hiệp phương sai thay đổi khi đổi đơn vị đo của biến; PC từ ma trận tương quan (tức chuẩn hoá từng biến) thì bất biến (Jolliffe & Cadima, 2016). Tài liệu `prcomp` để mặc định `scale. = FALSE` nhưng ghi rằng nói chung nên chuẩn hoá (R Core Team, n.d.-b). Với dữ liệu biểu hiện đã VST, mọi gen đã cùng thang đo, nên chuẩn hoá có mặt trái. Chuẩn hoá cho mọi gen phương sai 1, nên gen có biến thiên nhỏ (thường chủ yếu là nhiễu) có trọng số ngang với gen biến thiên lớn.

**PC1 không nhất thiết là yếu tố sinh học.** PCA không dùng nhãn nhóm và không gán mẫu vào cụm. Nó chỉ tìm hướng có phương sai lớn nhất. Hướng đó có thể là lô, ngày chạy hay chất lượng mẫu (Leek et al., 2010). Trên airway, PC1 trùng với dexamethasone, nhưng đó là kết quả cần kiểm, không phải điều mặc nhiên.

**$n \ll p$.** Các hàng của $X_c$ cộng lại bằng vector 0, nên hạng của $X_c$ tối đa $n-1$; chỉ có bấy nhiêu trị riêng khác 0 và bấy nhiêu PC giải thích toàn bộ phương sai (Jolliffe & Cadima, 2016). Airway có 8 mẫu nên có 7 PC, dù có hàng chục nghìn gen.

**Phương trình chuẩn kém ổn định khi biến gần cộng tuyến**, vì $\kappa(X^TX) = \kappa(X)^2$ (Trefethen & Bau, 1997). Dùng QR hoặc SVD.

**Dấu của vector riêng là tuỳ ý.** Nếu $v$ là vector riêng thì $-v$ cũng vậy. Tài liệu `prcomp` ghi dấu các cột của ma trận rotation tuỳ ý, có thể khác giữa các chương trình, thậm chí giữa các bản build R (R Core Team, n.d.-b). Đừng diễn giải "PC1 dương" như một tính chất sinh học; hãy xem mẫu nào nằm cùng phía với mẫu nào.

PCA là phép chiếu tuyến tính. Các phương pháp phi tuyến như t-SNE hay UMAP giải quyết bài toán khác, xem [Machine learning và AI trong sinh học](/blog/machine-learning-va-ai-trong-sinh-hoc/).

## 7. Câu hỏi thường gặp

**SVD và PCA khác nhau thế nào?** PCA là một phương pháp phân tích: tìm các hướng vuông góc có phương sai lớn nhất. SVD là một phân tích ma trận, áp dụng cho mọi ma trận. PCA bằng SVD của ma trận đã căn giữa: cột của $V$ là hướng PC, $\sigma_k^2/(n-1)$ là phương sai. SVD trên ma trận chưa căn giữa thì không còn là PCA.

**Có cần VST trước `plotPCA` không?** Có. Trên số đếm thô, vài gen biểu hiện rất mạnh chi phối khoảng cách giữa các mẫu; VST hoặc rlog khắc phục điều này (Love et al., 2015). `plotPCA` mặc định dùng 500 gen có phương sai lớn nhất.

**Giữ bao nhiêu PC?** Không có ngưỡng chung. Scree plot cho thấy điểm gãy; trên airway, bốn PC đầu giữ 96,8% phương sai. Nhưng tối đa chỉ có $n-1$ PC có phương sai khác 0.

**Có nên chuẩn hoá trước PCA?** Nên khi các biến có đơn vị khác nhau. Với dữ liệu biểu hiện đã biến đổi cùng thang, `plotPCA` của DESeq2 gọi `prcomp` trên 500 gen đã chọn mà không chuẩn hoá, tức chỉ căn giữa. Nếu bạn chuẩn hoá, hãy nói rõ trong phần phương pháp.

## 8. Kết luận

Bình phương tối thiểu chiếu $y$ lên không gian cột của design matrix. PCA chéo hoá trực giao ma trận hiệp phương sai. SVD phân tích thẳng ma trận dữ liệu và cho cả hai kết quả đó. Lần tới khi chạy `prcomp()` hay `lm()` trên dữ liệu thật, bạn có thể kiểm bốn điều bằng vài dòng R:

1. Ma trận đã chuyển vị để hàng là mẫu, cột là gen.
2. Dữ liệu đã căn giữa theo từng gen.
3. `qr(X)$rank` bằng số cột của design matrix; nhỏ hơn thì sẽ có hệ số `NA`.
4. Số PC có phương sai khác 0 không vượt quá $n-1$.

Bảng 2 ghi hàm R ứng với từng định lý.

Để đọc tiếp, Jolliffe và Cadima (2016) là tổng quan đầy đủ về PCA; Ringnér (2008) và Lever et al. (2017) là hai bài ngắn giàu trực giác; Alter et al. (2000) là bài kinh điển về SVD trong genomics. Ứng dụng PCA trên dữ liệu thật có thêm ở [Toán và thống kê cho sinh học](/blog/toan-va-thong-ke-cho-sinh-hoc/) và [Transcriptomics](/blog/transcriptomics-rna-seq-va-single-cell/). Bài tiếp theo của loạt *Nền tảng khoa học tự nhiên cho sinh học* là [Hoá học](/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/).

## Tài liệu tham khảo

Alter, O., Brown, P. O., & Botstein, D. (2000). Singular value decomposition for genome-wide expression data processing and modeling. *Proceedings of the National Academy of Sciences*, *97*(18), 10101–10106. https://doi.org/10.1073/pnas.97.18.10101

Bùi, X. D. (2009). *Bài giảng Đại số tuyến tính*. Viện Toán ứng dụng và Tin học, Trường Đại học Bách khoa Hà Nội.

Chasnov, J. R. (2022). *Matrix algebra for engineers* [Lecture notes]. The Hong Kong University of Science and Technology. https://www.math.hkust.edu.hk/~machas/matrix-algebra-for-engineers.pdf

Eckart, C., & Young, G. (1936). The approximation of one matrix by another of lower rank. *Psychometrika*, *1*(3), 211–218. https://doi.org/10.1007/BF02288367

Golub, G. H., & Reinsch, C. (1970). Singular value decomposition and least squares solutions. *Numerische Mathematik*, *14*(5), 403–420. https://doi.org/10.1007/BF02163027

Golub, G. H., & Van Loan, C. F. (2013). *Matrix computations* (4th ed.). Johns Hopkins University Press.

Himes, B. E., Jiang, X., Wagner, P., Hu, R., Wang, Q., Klanderman, B., Whitaker, R. M., Duan, Q., Lasky-Su, J., Nikolos, C., Jester, W., Johnson, M., Panettieri, R. A., Tantisira, K. G., Weiss, S. T., & Lu, Q. (2014). RNA-Seq transcriptome profiling identifies CRISPLD2 as a glucocorticoid responsive gene that modulates cytokine function in airway smooth muscle cells. *PLoS ONE*, *9*(6), e99625. https://doi.org/10.1371/journal.pone.0099625

Holter, N. S., Mitra, M., Maritan, A., Cieplak, M., Banavar, J. R., & Fedoroff, N. V. (2000). Fundamental patterns underlying gene expression profiles: Simplicity from complexity. *Proceedings of the National Academy of Sciences*, *97*(15), 8409–8414. https://doi.org/10.1073/pnas.150242097

Hotelling, H. (1933). Analysis of a complex of statistical variables into principal components. *Journal of Educational Psychology*, *24*(6), 417–441. https://doi.org/10.1037/h0071325

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences*, *374*(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202

Leek, J. T., Scharpf, R. B., Bravo, H. C., Simcha, D., Langmead, B., Johnson, W. E., Geman, D., Baggerly, K., & Irizarry, R. A. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature Reviews Genetics*, *11*(10), 733–739. https://doi.org/10.1038/nrg2825

Lever, J., Krzywinski, M., & Altman, N. (2017). Principal component analysis. *Nature Methods*, *14*(7), 641–642. https://doi.org/10.1038/nmeth.4346

Love, M. (n.d.). *airway: RangedSummarizedExperiment for RNA-Seq in airway smooth muscle cells, by Himes et al PLoS One 2014* [R package]. Bioconductor. https://doi.org/10.18129/B9.bioc.airway

Love, M. I., Anders, S., & Huber, W. (n.d.). *Analyzing RNA-seq data with DESeq2* [Bioconductor vignette]. https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html

Love, M. I., Anders, S., Kim, V., & Huber, W. (2015). RNA-Seq workflow: Gene-level exploratory analysis and differential expression. *F1000Research*, *4*, 1070. https://doi.org/10.12688/f1000research.7035.1

Love, M. I., Huber, W., & Anders, S. (2014). Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology*, *15*(12), 550. https://doi.org/10.1186/s13059-014-0550-8

Patterson, N., Price, A. L., & Reich, D. (2006). Population structure and eigenanalysis. *PLoS Genetics*, *2*(12), e190. https://doi.org/10.1371/journal.pgen.0020190

Pearson, K. (1901). On lines and planes of closest fit to systems of points in space. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science*, *2*(11), 559–572. https://doi.org/10.1080/14786440109462720

R Core Team. (n.d.-a). *Fitter functions for linear models* (`lm.fit`) [R documentation, package stats]. https://stat.ethz.ch/R-manual/R-devel/library/stats/html/lmfit.html

R Core Team. (n.d.-b). *Principal components analysis* (`prcomp`) [R documentation, package stats]. https://stat.ethz.ch/R-manual/R-devel/library/stats/html/prcomp.html

Ringnér, M. (2008). What is principal component analysis? *Nature Biotechnology*, *26*(3), 303–304. https://doi.org/10.1038/nbt0308-303

Ritchie, M. E., Phipson, B., Wu, D., Hu, Y., Law, C. W., Shi, W., & Smyth, G. K. (2015). limma powers differential expression analyses for RNA-sequencing and microarray studies. *Nucleic Acids Research*, *43*(7), e47. https://doi.org/10.1093/nar/gkv007

Smyth, G. (2025). *limma: Linear models for microarray and omics data* (R package version 3.62.2; mục `removeBatchEffect`) [Computer software]. Bioconductor. https://doi.org/10.18129/B9.bioc.limma

Strang, G. (2016). *Introduction to linear algebra* (5th ed.). Wellesley-Cambridge Press.

Trefethen, L. N., & Bau, D., III. (1997). *Numerical linear algebra*. Society for Industrial and Applied Mathematics. https://doi.org/10.1137/1.9780898719574
