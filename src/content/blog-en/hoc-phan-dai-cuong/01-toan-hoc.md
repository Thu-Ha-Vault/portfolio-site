---
title: 'Linear algebra for biological data: least squares, PCA, and SVD'
type: article
tags:
  - article
  - university-courses
  - linear-algebra
  - bioinformatics
  - gene-expression
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 01 - Toán học
  (EN).md
url: /en/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 1
lang: en
translationUrl: /blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/
translationTitle: 'Đại số tuyến tính trong sinh học dữ liệu: bình phương tối thiểu, PCA và SVD'
description: >-
  PCA, SVD, and regression in gene expression analysis are first-year linear
  algebra: theorems, conditions, and an R demo on the airway RNA-seq dataset.
isIndex: false
---
Linear regression on a design matrix, principal component analysis (PCA), and singular value decomposition (SVD) are the three tools you will use most often on gene expression data, and all three come straight out of a first-year linear algebra course: orthogonal projection, orthogonal diagonalization of symmetric matrices, and SVD. This article ties each tool to the theorem behind it and spells out the conditions that tend to get skipped. The least-squares solution is unique only when the columns of the design matrix are linearly independent. A matrix is orthogonally diagonalizable if and only if it is symmetric. Data must be centered before PCA. The hands-on part uses R and the public airway RNA-seq dataset (8 samples from 4 human airway smooth muscle cell lines, with or without 1 µM dexamethasone for 18 hours): `eigen`, `svd`, and `prcomp` return the same seven nonzero eigenvalues, and PC1 holds 40.8% of the variance and separates the samples by drug. It is written for biology students and bioinformatics newcomers who call `prcomp()` or `plotPCA()` without being sure what happens inside.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Fitting a linear model to one gene means solving the least-squares problem $X\beta \approx y$; the solution satisfies the normal equations $X^TX\hat\beta = X^Ty$ and is unique when the columns of $X$ are linearly independent.
- PCA is the orthogonal diagonalization of the covariance matrix; PC1 is the eigenvector with the largest eigenvalue, and each eigenvalue is the variance along its PC.
- The SVD of the centered matrix gives both PCA and the least-squares solution; R's `prcomp` computes PCA through SVD.
- With $n$ samples there are at most $n-1$ PCs with nonzero variance: airway has 8 samples, so it has 7.

</div>

## 1. Gene expression data is a matrix

After reads are aligned and counted, an RNA-seq experiment produces a table of numbers: one row per gene, one column per sample, and each cell holds the read count of that gene in that sample. The airway dataset has 63,677 genes × 8 samples; dropping genes with a total count of 1 or less leaves 29,391 genes (Love et al., 2015; Love, n.d.). The eight samples come from four airway smooth muscle cell lines, each with one dexamethasone-treated sample and one control (Himes et al., 2014).

A row of the table is a gene's profile across samples. After the VST transformation, for example, the gene DUSP1 sits between 9.4 and 10.1 in the four control samples and between 12.2 and 12.8 in the four treated ones. A column tells you what one sample looks like across tens of thousands of genes.

Three common questions about this table map onto three tools (Figure 1).

```mermaid
flowchart TB
    A["Expression matrix<br/>samples × genes"] --> B["Does this gene change<br/>expression?"]
    A --> C["What factor do the<br/>samples group by?"]
    A --> D["Are there shared<br/>expression patterns?"]
    B --> E["Regression:<br/>least squares"]
    C --> F["PCA:<br/>orthogonal diagonalization"]
    D --> G["SVD:<br/>eigengenes"]
```
*Figure 1. Three questions about an expression matrix and the matching linear algebra tool.*

**Rows and columns.** Statistics writes the data matrix $X$ as $n \times p$: rows are observations (samples), columns are variables (genes). Bioconductor data objects store it the other way around, genes × samples. `prcomp` treats rows as observations, so you have to transpose before calling it (R Core Team, n.d.-b). Skip that step and the software treats each gene as an observation and returns a PCA of the genes, not of the samples.

**Centering and scaling.** Centering means subtracting each gene's mean from its column, which gives $X_c$. PCA measures variance around the mean, so centering is mandatory. Scaling additionally divides each column by its standard deviation; that choice has consequences, discussed in Section 6.

**Transform before measuring distance.** In count data, variance grows with the mean, so PCA on raw counts is dominated by a handful of very highly expressed genes. The Bioconductor RNA-seq workflow recommends a variance stabilizing transformation (VST) or rlog before computing sample distances or PCA (Love et al., 2014, 2015).

A few first-year concepts come into play right away: transpose, dot product, norm, and the observation that $A^TA$ is always symmetric (Chasnov, 2022, Lecture 4). The dot product of two centered gene columns, divided by $n-1$, is the covariance of those two genes; the norm of the difference between two rows is the Euclidean distance between two samples. The fact about $A^TA$ leads directly to the covariance matrix in Section 3. The next section takes up the first question in Figure 1: does a gene change expression?

## 2. Linear systems, least squares, and linear regression

### 2.1. From $Ax = b$ to $X\beta \approx y$

The question "does DUSP1 go up with dexamethasone once you account for differences between cell lines?" becomes the linear model $y = X\beta + \varepsilon$. Here $y$ is the vector of the gene's 8 expression values (VST-transformed), and $X$ is an 8 × 5 design matrix (Table 1): one intercept column, three dummy columns for three cell lines compared with a reference line, and one column for dexamethasone.

**Table 1.** Design matrix `~ cell + dex` for airway (reference line N052611, reference level "untreated")

| Sample | Intercept | N061011 | N080611 | N61311 | dex |
| --- | --- | --- | --- | --- | --- |
| SRR1039508 | 1 | 0 | 0 | 1 | 0 |
| SRR1039509 | 1 | 0 | 0 | 1 | 1 |
| SRR1039512 | 1 | 0 | 0 | 0 | 0 |
| SRR1039513 | 1 | 0 | 0 | 0 | 1 |
| SRR1039516 | 1 | 0 | 1 | 0 | 0 |
| SRR1039517 | 1 | 0 | 1 | 0 | 1 |
| SRR1039520 | 1 | 1 | 0 | 0 | 0 |
| SRR1039521 | 1 | 1 | 0 | 0 | 1 |

The system $X\beta = y$ has 8 equations and 5 unknowns. By the Kronecker–Capelli theorem (known in English-language texts as the Rouché–Capelli theorem), $Ax = b$ has a solution if and only if the rank of the augmented matrix $\bar A = [A \mid b]$ equals the rank of $A$ (Bùi, 2009, Theorem 2.6). Measured data are noisy, so $y$ almost never lies exactly in the column space of $X$. For DUSP1 in airway, $[X \mid y]$ has rank 6, greater than the rank 5 of $X$, so the system has no solution. No set of five coefficients reproduces all eight measured values. Experiments with replicates nearly always land here, because there are usually more samples than parameters. So the question has to change: find $\hat\beta$ that makes $X\hat\beta$ as close to $y$ as possible, which means minimizing the residual sum of squares $\|y - X\beta\|^2$.

### 2.2. The geometry: orthogonal projection and the normal equations

Vectors of the form $X\beta$ fill the column space $C(X)$. The point in $C(X)$ closest to $y$ is the orthogonal projection of $y$ onto $C(X)$; the residual $y - X\hat\beta$ is perpendicular to every column of $X$, so $X^T(y - X\hat\beta) = 0$. Rearranging gives the **normal equations**:

$$X^TX\hat\beta = X^Ty.$$

![Least squares is the orthogonal projection of y onto the column space of X (example with 3 observations and 2 parameters](/vault-assets/bv-01-toan-hoc-1-en-bedf70b5.webp)
*Figure 2. Least squares is the orthogonal projection of $y$ onto the column space of $X$ (example with 3 observations and 2 parameters; illustration).*

Chasnov (2022, Lectures 25–27) walks through exactly this argument, along with a condition that is easy to skim past: the normal equations have a **unique solution when the columns of $X$ are linearly independent**. In that case $X^TX$ is invertible, $\hat\beta = (X^TX)^{-1}X^Ty$, and the projection matrix $P = X(X^TX)^{-1}X^T$ satisfies $P^2 = P$. Projecting twice is the same as projecting once. In statistics, $P$ is the "hat matrix" because it turns $y$ into $\hat y$.

### 2.3. When the columns are not independent: `NA` coefficients

Suppose the design matrix has an intercept and dummy columns for all four cell lines. The four dummy columns add up to exactly the intercept column, so the 6 columns have rank 5. $X^TX$ is singular, and the normal equations have infinitely many solutions. R handles this by dropping the redundant column and reporting `NA` for its coefficient (Step 3, Section 5). So when a coefficient table shows `NA`, the first thing to check is the rank of the design matrix.

DESeq2 fits a negative binomial generalized linear model (GLM) for each gene, not a Gaussian model. The "expanded" design matrix that DESeq2 uses when shrinking log fold changes is not full rank, but it still has a unique solution because a zero-centered prior acts as regularization (Love et al., 2014).

### 2.4. Solving in practice: don't invert $X^TX$

Software does not compute $(X^TX)^{-1}X^Ty$ literally. The condition number of $X^TX$ is the square of the condition number of $X$, $\kappa(X^TX) = \kappa(X)^2$, so forming the normal equations amplifies rounding error when the columns are nearly collinear (Trefethen & Bau, 1997, Lectures 18–19). The first way around this is QR factorization: write $X = QR$ with $Q$ having orthonormal columns and $R$ upper triangular, then solve $R\hat\beta = Q^Ty$; the Gram–Schmidt process is the idea behind QR. The second way is SVD (Section 4; Golub & Reinsch, 1970). R's `lm()` uses QR (R Core Team, n.d.-a). For square systems, solvers rely on Gaussian elimination with row swaps (partial pivoting), written compactly as $PA = LU$ with $P$ a permutation matrix (Chasnov, 2022, Lecture 10; Golub & Van Loan, 2013).

### 2.5. Reading the coefficients biologically

With the design in Table 1, the coefficient on the dex column is the average expression difference between treated and control samples **within the same cell line**. In airway, that coefficient for DUSP1 is 2.88 on the VST scale. According to the DESeq2 vignette, VST data sit on a log2 scale for large counts (Love et al., n.d.), so this number corresponds roughly to a fold increase of about $2^{2.88} \approx 7$; the formal log fold change should still come from DESeq2's negative binomial model. The intercept (9.96) is the estimated expression of the reference line without treatment. The cell-line coefficients are differences from that reference line. Change the reference line and those coefficients change with it, while the dex coefficient and the fitted values $\hat y$ stay the same, because the column space of $X$ does not change. For the statistical properties of least-squares estimators, see Linear and Logistic Regression; a multiple regression example on non-biological data is in [Boston housing data analysis](/en/blog/tieu-luan-van-dung-r-phan-tich-du-lieu-nha-o-boston/).

## 3. Eigenvalues, orthogonal diagonalization, and PCA

### 3.1. Eigenvalues and diagonalization

A real number $\lambda$ is an eigenvalue of a square matrix $A$ if there is a vector $x \neq 0$ with $Ax = \lambda x$; the eigenvalues are the roots of the characteristic equation $\det(A - \lambda I) = 0$ (Bùi, 2009, Definitions 4.24–4.25). A square matrix of order $n$ is diagonalizable, meaning it can be written $A = S\Lambda S^{-1}$ with $\Lambda$ diagonal, if and only if it has $n$ linearly independent eigenvectors (Bùi, 2009, Theorem 4.20; Chasnov, 2022, Lecture 35).

<div class="callout callout-example">
<p class="callout-title">Worked example</p>

For $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, the characteristic equation is $(2-\lambda)^2 - 1 = 0$, giving $\lambda_1 = 3$ and $\lambda_2 = 1$. The corresponding unit eigenvectors are $\tfrac{1}{\sqrt 2}(1, 1)$ and $\tfrac{1}{\sqrt 2}(1, -1)$, whose dot product is 0. If $A$ were the covariance matrix of two genes, PC1 would be the "both genes go up together" direction and would hold $3/(3+1) = 75\%$ of the variance.

</div>

### 3.2. The covariance matrix and the orthogonal diagonalization theorem

The sample covariance matrix of centered data is

$$S = \frac{1}{n-1}X_c^TX_c.$$

$S$ is symmetric (because $A^TA$ is always symmetric) and positive semidefinite: for every $x$, $x^TSx = \|X_cx\|^2/(n-1) \ge 0$. In textbook language, $S$ is the matrix of a nonnegative quadratic form (Bùi, 2009, Chapter 5 §1).

The theorem to remember: a square matrix is **orthogonally diagonalizable if and only if it is symmetric** (Bùi, 2009, Theorem 5.26). That means there is an orthogonal matrix $Q$ ($Q^TQ = I$) with $S = Q\Lambda Q^T$. The procedure has three steps: find a basis for each eigenspace, orthonormalize it with Gram–Schmidt, then place the vectors as the columns of $Q$. For a symmetric matrix, eigenvectors belonging to distinct eigenvalues are automatically orthogonal (Strang, 2016). Because $S$ is positive semidefinite, all its eigenvalues are nonnegative.

PCs are perpendicular to one another, and explained variance is never negative. The software does not impose either property. Both follow from the orthogonal diagonalization theorem applied to a symmetric positive semidefinite matrix.

### 3.3. PCA as an extremum problem for a quadratic form

Linear algebra textbooks include this problem: find the extrema of $Q(x) = x^TAx$ subject to $x^Tx = 1$, with $A$ symmetric. After an orthogonal change of variables, $\lambda_{\min} \le Q(x) \le \lambda_{\max}$, and the maximum is reached at the eigenvector of the largest eigenvalue (Bùi, 2009, Chapter 5 §4.5).

Replace $A$ with $S$: $x^TSx$ is exactly the variance of the data projected onto the unit direction $x$. The direction with the largest variance is PC1, and the variance it captures is $\lambda_1$. PC2 is the direction of largest variance among those perpendicular to PC1, and so on. Jolliffe and Cadima (2016) present PCA in just this way: the PC coefficients are unit eigenvectors of $S$, and each eigenvalue is the variance of the corresponding linear combination.

![Simulated data, 200 points for two genes: PC1 has lambda_1 = 3.35 (91% of the variance), and PC2 is perpendicular to PC1](/vault-assets/bv-01-toan-hoc-2-en-62e90182.webp)
*Figure 3. Simulated data, 200 points for two genes: PC1 has $\lambda_1 = 3.35$ (91% of the variance), and PC2 is perpendicular to PC1.*

The proportion of variance explained by the $k$th PC is $\lambda_k / \sum_j \lambda_j$; plotting these proportions against $k$ gives a scree plot (Figure 4, Section 5). The eigenvalues sum to the trace of $S$, which is the total variance across all genes, so orthogonal diagonalization only redistributes the total variance across new directions. It neither creates nor loses any.

### 3.4. Historical roots and applications

Pearson (1901) looked for the lines and planes that best fit a cloud of points; Hotelling (1933) developed the method from the angle of analyzing variables and gave it the name "principal components." In biology, PCA is mostly put to two uses. The first is quality control: do samples group by experimental condition, or by processing batch? Leek et al. (2010) surveyed many high-throughput datasets and found that surrogates for batch (run date, processing group) correlated strongly with one of the top PCs in every one of them. The second use is in population genetics, where eigenanalysis of a genotype matrix describes population structure (Patterson et al., 2006).

Orthogonal diagonalization needs the $p \times p$ covariance matrix. With 500 genes, that is a 500 × 500 matrix. With 20,000 genes, it has 400 million entries. The next section uses a factorization that works directly on the data matrix and still gives the same result.

## 4. SVD: one factorization that ties it together

### 4.1. Statement

Every real $n \times p$ matrix $X$ can be written as

$$X = U\Sigma V^T,$$

where $U$ ($n \times r$) and $V$ ($p \times r$) have orthonormal columns and $\Sigma$ is diagonal with singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$ (Golub & Van Loan, 2013; Strang, 2016; Trefethen & Bau, 1997). Unlike diagonalization, SVD exists for every matrix, including rectangular ones such as an 8 × 500 expression matrix.

### 4.2. SVD and PCA

If $X_c = U\Sigma V^T$, then

$$X_c^TX_c = V\Sigma U^TU\Sigma V^T = V\Sigma^2V^T.$$

This is exactly the orthogonal diagonalization of $(n-1)S$. So the columns of $V$ are the PC directions, $\sigma_k^2/(n-1)$ are the eigenvalues of $S$, and the sample scores on the PCs are $X_cV = U\Sigma$. Jolliffe and Cadima (2016) put it briefly: PCA is equivalent to the SVD of the column-centered data matrix.

### 4.3. SVD and least squares

Substituting $X = U\Sigma V^T$ into the normal equations gives $\hat\beta = V\Sigma^{+}U^Ty$, where $\Sigma^{+}$ inverts the nonzero singular values. Golub and Reinsch (1970) gave the SVD algorithm for least squares; it stays stable even when $X$ is nearly singular, because singular values that are too small can be dropped instead of inverted.

### 4.4. Low-rank approximation and eigengenes

Keeping the $k$ largest singular values gives $X_k = U_k\Sigma_kV_k^T$, the best rank-$k$ approximation of $X$ in the Frobenius norm (Eckart & Young, 1936). The remaining error is $\|X - X_k\|_F = \sqrt{\sum_{j>k}\sigma_j^2}$.

Alter et al. (2000) brought this idea into genomics: SVD moves the data from gene × array space into "eigengene" × "eigenarray" space; components judged to be noise or artifacts can be filtered out, and genes can be sorted by expression pattern. The same year, Holter et al. (2000) used SVD and found that just a few characteristic patterns captured most of a set of expression profiles.

### 4.5. Why software uses SVD

The `prcomp` documentation is explicit: the calculation uses the SVD of the centered (and possibly scaled) matrix, not `eigen` on the covariance matrix, because that is the preferred method for numerical accuracy; variances use the divisor $N-1$ (R Core Team, n.d.-b). The reason is the same as in Section 2.4: forming $X_c^TX_c$ squares the condition number. On top of that, with 8 samples × 500 genes, SVD works on an 8 × 500 matrix instead of a 500 × 500 covariance matrix.

**Table 2.** Linear algebra concepts, analysis tools, and R functions

| Concept | Used in | R function |
| --- | --- | --- |
| Gaussian elimination, $PA = LU$ | solving square systems | `solve` |
| Orthogonal projection, normal equations | linear regression | `solve(t(X) %*% X, t(X) %*% y)` |
| Gram–Schmidt, QR | stable regression | `qr.solve`, `lm` |
| Orthogonal diagonalization | PCA via the covariance matrix | `eigen(cov(Xc))` |
| SVD | PCA, low-rank approximation, least squares | `svd`, `prcomp` |
| Rank | checking the design matrix, number of nonzero PCs | `qr(X)$rank` |

## 5. Hands-on in R with the airway dataset

This section checks the identities from Sections 2–4 numerically. The code runs on R 4.4.3 with Bioconductor 3.20 (airway 1.26.0, DESeq2 1.46.0, limma 3.62.2). The airway data are GEO series GSE52778 (Love, n.d.).

**Preparing the data.** Set untreated samples as the reference level, drop genes with almost no reads, apply VST, pick the 500 most variable genes (the same as the `ntop = 500` default of DESeq2's `plotPCA`), then transpose and center.

```r
# BiocManager::install(c("airway", "DESeq2", "limma"))
library(airway); library(DESeq2); library(limma)

data(airway)
airway$dex <- relevel(airway$dex, ref = "untrt")   # untreated samples as reference level
dds <- DESeqDataSet(airway, design = ~ cell + dex)
dds <- dds[rowSums(counts(dds)) > 1, ]             # drop genes with almost no reads
vsd <- vst(dds, blind = TRUE)                      # variance stabilizing transformation

v   <- apply(assay(vsd), 1, var)
top <- order(v, decreasing = TRUE)[1:500]          # 500 most variable genes, as in plotPCA
X   <- t(assay(vsd)[top, ])                        # transpose: rows = samples, columns = genes
Xc  <- scale(X, center = TRUE, scale = FALSE)      # center each gene
n   <- nrow(Xc)
```

**Step 1: PCA three ways.**

```r
e <- eigen(cov(Xc), symmetric = TRUE)              # (a) orthogonal diagonalization of S (500 x 500)
s <- svd(Xc)                                       # (b) SVD of Xc (8 x 500)
p <- prcomp(X)                                     # (c) prcomp: centering + SVD

round(cbind(eigen = e$values[1:n], svd = s$d^2 / (n - 1), prcomp = p$sdev^2), 4)
round(100 * p$sdev^2 / sum(p$sdev^2), 1)           # % variance per PC
qr(Xc)$rank                                        # rank of Xc
sum(e$vectors[, 1] * p$rotation[, 1])              # +1 or -1: the sign is arbitrary
```

The three columns agree to four decimal places: 296.72, 190.62, 123.17, 93.76, 11.72, 7.53, 4.00, and 0 (the largest gap between `eigen` and `svd` is about $6 \times 10^{-13}$). The variance proportions are 40.8%, 26.2%, 16.9%, 12.9%, 1.6%, 1.0%, 0.5%, and 0%, matching the `percentVar` that `plotPCA` returns for PC1 and PC2. $X_c$ has rank 7, so the eighth eigenvalue is 0. The dot product between the first eigenvector from `eigen` and the first column from `prcomp` is −1: same direction, opposite sign.

![Scree plot for airway (VST, 500 most variable genes)](/vault-assets/bv-01-toan-hoc-3-en-685d562a.webp)
*Figure 4. Scree plot for airway (VST, 500 most variable genes).*

**Step 2: reading the plot.** In Figure 5 (left), all four dexamethasone-treated samples sit on the right of PC1 and all four controls on the left: PC1 separates the samples by drug. PC2 separates the cell lines, with N080611 at the top and N061011 at the bottom. This matches the Bioconductor workflow: differences between cell lines are substantial but not larger than the dexamethasone effect (Love et al., 2015).

**Step 3: regressing one gene three ways.** DUSP1 is one of the glucocorticoid-responsive genes Himes et al. (2014) named, among the 316 differentially expressed genes they reported.

```r
cd <- as.data.frame(colData(vsd))
y  <- assay(vsd)["ENSG00000120129", ]              # DUSP1
Xd <- model.matrix(~ cell + dex, data = cd)        # 8 x 5 design matrix

b_normal <- solve(t(Xd) %*% Xd, t(Xd) %*% y)       # normal equations
b_qr     <- qr.solve(Xd, y)                        # QR factorization
b_lm     <- coef(lm(y ~ cell + dex, data = cd))    # lm() (QR under the hood)
round(cbind(normal = drop(b_normal), qr = b_qr, lm = b_lm), 4)

# redundant design: intercept + all 4 cell-line dummies
Xbad <- cbind(1, model.matrix(~ 0 + cell, cd), dex = as.numeric(cd$dex == "trt"))
qr(Xbad)$rank                                      # 5, with 6 columns
coef(lm(y ~ 0 + Xbad))                             # one coefficient is NA
```

**Table 3.** Regression coefficients for DUSP1 (VST scale) by three solvers

| Coefficient | Normal equations | QR | `lm()` |
| --- | --- | --- | --- |
| Intercept | 9.9598 | 9.9598 | 9.9598 |
| N061011 | −0.1653 | −0.1653 | −0.1653 |
| N080611 | −0.5602 | −0.5602 | −0.5602 |
| N61311 | −0.4514 | −0.4514 | −0.4514 |
| dex | 2.8811 | 2.8811 | 2.8811 |

The three agree up to rounding error ($\approx 10^{-14}$). Here $\kappa(X)^2 = \kappa(X^TX) \approx 29$, which is small, so the normal equations cause no trouble; with dozens of nearly collinear variables it would be a different story. The redundant design has rank 5 across 6 columns, and `lm()` returns `NA` for the last cell-line column.

**Step 4: removing the cell-line effect.** Regress each gene on cell line, keep the residuals, and run PCA again.

```r
C  <- model.matrix(~ cell, cd)
Xr <- X - C %*% qr.solve(C, X)                     # residuals after regressing each gene on cell
pr <- prcomp(Xr)
round(100 * pr$sdev^2 / sum(pr$sdev^2), 1)

rb <- removeBatchEffect(t(X), batch = cd$cell, design = model.matrix(~ dex, cd))
max(abs(scale(t(rb), scale = FALSE) - scale(Xr, scale = FALSE)))   # ~ 1e-15
```

After the cell-line effect is removed, PC1 holds 92.0% of the variance and only 4 PCs are nonzero. You can predict that 4: the residuals live in the orthogonal complement of the 4-dimensional column space of `C`, so their rank is at most $8 - 4 = 4$. Because each cell line has exactly one treated and one control sample, the design is balanced, and the result matches `limma::removeBatchEffect` (keeping the dex effect) to within $3 \times 10^{-15}$ after centering. The limma documentation notes that this function is meant for plotting and exploratory analysis such as PCA, MDS, and heatmaps; for testing, the batch factor should go into the linear model (Ritchie et al., 2015; Smyth, 2025).

![PC1–PC2 for airway before (left) and after (right) removing the cell-line effect](/vault-assets/bv-01-toan-hoc-4-en-78968fbe.webp)
*Figure 5. PC1–PC2 for airway before (left) and after (right) removing the cell-line effect. Color: treatment; shape: cell line.*

**Step 5: low-rank approximation.**

```r
err <- sapply(1:(n - 1), function(k) {
  Xk <- s$u[, 1:k, drop = FALSE] %*% diag(s$d[1:k], k) %*% t(s$v[, 1:k, drop = FALSE])
  norm(Xc - Xk, "F") / norm(Xc, "F")
})
round(100 * err)                                   # % reconstruction error, k = 1..7
```

The relative error falls from 77% ($k = 1$) to 57%, 40%, 18% ($k = 4$), then 13%, 7%, and 0 at $k = 7$, exactly matching the Eckart–Young formula. The biggest drop is between $k = 3$ and $k = 4$, corresponding to PC4 (12.9% of the variance). The remaining three components add up to only about 3% of the variance. So four patterns are enough to rebuild most of the structure of 500 genes across 8 samples, in line with what Holter et al. (2000) and Alter et al. (2000) observed.

<div class="callout callout-warning">
<p class="callout-title">Limits of the demo</p>

The demo only illustrates the algebra; it does not reproduce the differential expression analysis of Himes et al. (2014). PCA runs on the 500 most variable genes after VST with `blind = TRUE`; a different number of genes or rlog would change the variance proportions. Regression on VST data is used here to check identities, not as a substitute for testing with DESeq2 or limma.

</div>

![Relative reconstruction error X_c - X_k F / X_c F by rank k (airway)](/vault-assets/bv-01-toan-hoc-5-en-b2e8efdd.webp)
*Figure 6. Relative reconstruction error $\|X_c - X_k\|_F / \|X_c\|_F$ by rank $k$ (airway).*

<div class="callout callout-example">
<p class="callout-title">Python version</p>

The same comparison on simulated data, 8 samples × 50 genes:
```python
# pip install numpy scikit-learn
import numpy as np
from sklearn.decomposition import PCA

rng = np.random.default_rng(0)
X = rng.normal(size=(8, 50))              # 8 samples x 50 genes (simulated)
X[4:, :10] += 2.0                         # last 4 samples overexpress the first 10 genes
Xc = X - X.mean(axis=0)                   # center each gene

lam = np.linalg.eigvalsh(np.cov(Xc, rowvar=False))[::-1][:8]   # (a) eigenvalues of S
U, d, Vt = np.linalg.svd(Xc, full_matrices=False)               # (b) SVD
pca = PCA().fit(X)                                              # (c) scikit-learn

print(np.allclose(lam[:7], d[:7]**2 / 7), np.allclose(pca.explained_variance_[:7], lam[:7]))
print(np.round(100 * pca.explained_variance_ratio_, 1))
```
The two lines print `True True` and the variance proportions, with the eighth PC at 0.

</div>

## 6. Common pitfalls and limitations

**Forgetting to transpose or to center.** `prcomp` treats rows as observations and centers by default. If you compute with `svd` or `eigen` yourself, you have to center yourself. Otherwise PC1 usually just approximates the direction of the mean vector rather than the direction of variation. On airway, the SVD of the uncentered matrix gives a first singular vector almost aligned with the mean (cosine of the angle ≈ 0.99999).

**To scale or not to scale.** PCs computed from the covariance matrix change when you change the units of the variables; PCs from the correlation matrix (that is, after scaling each variable) do not (Jolliffe & Cadima, 2016). The `prcomp` documentation keeps `scale. = FALSE` as the default but notes that scaling is generally advisable (R Core Team, n.d.-b). With VST expression data, every gene is already on the same scale, so scaling has a downside. Scaling gives every gene variance 1, so genes with small variation (often mostly noise) get the same weight as genes with large variation.

**PC1 is not necessarily biology.** PCA uses no group labels and does not assign samples to clusters. It only finds the direction of greatest variance. That direction can be batch, run date, or sample quality (Leek et al., 2010). In airway, PC1 lines up with dexamethasone, but that is a result to check, not something to assume.

**$n \ll p$.** The rows of $X_c$ sum to the zero vector, so the rank of $X_c$ is at most $n-1$; there are only that many nonzero eigenvalues, and that many PCs explain all of the variance (Jolliffe & Cadima, 2016). Airway has 8 samples, so it has 7 PCs, even with tens of thousands of genes.

**The normal equations are unstable when variables are nearly collinear**, because $\kappa(X^TX) = \kappa(X)^2$ (Trefethen & Bau, 1997). Use QR or SVD.

**The sign of an eigenvector is arbitrary.** If $v$ is an eigenvector, so is $-v$. The `prcomp` documentation says the signs of the rotation columns are arbitrary and may differ between programs, or even between builds of R (R Core Team, n.d.-b). Don't read "positive PC1" as a biological property; look at which samples fall on the same side as which.

PCA is a linear projection. Nonlinear methods such as t-SNE and UMAP solve a different problem; see [Machine learning and AI in biology](/en/blog/machine-learning-va-ai-trong-sinh-hoc/).

## 7. Frequently asked questions

**How are SVD and PCA different?** PCA is an analysis method: it finds perpendicular directions of greatest variance. SVD is a matrix factorization that applies to any matrix. PCA equals the SVD of the centered matrix: the columns of $V$ are the PC directions and $\sigma_k^2/(n-1)$ are the variances. SVD on an uncentered matrix is no longer PCA.

**Do I need VST before `plotPCA`?** Yes. On raw counts, a few very highly expressed genes dominate the distances between samples; VST or rlog fixes that (Love et al., 2015). `plotPCA` uses the 500 genes with the largest variance by default.

**How many PCs should I keep?** There is no universal cutoff. A scree plot shows where the curve bends; in airway, the first four PCs hold 96.8% of the variance. But at most $n-1$ PCs have nonzero variance.

**Should I scale before PCA?** Yes, when the variables are in different units. With expression data already transformed to a common scale, DESeq2's `plotPCA` calls `prcomp` on the 500 selected genes without scaling, that is, with centering only. If you do scale, say so in your methods section.

## 8. Conclusion

Least squares projects $y$ onto the column space of the design matrix. PCA orthogonally diagonalizes the covariance matrix. SVD factors the data matrix directly and gives both results. The next time you run `prcomp()` or `lm()` on real data, you can check four things with a few lines of R:

1. The matrix is transposed so rows are samples and columns are genes.
2. The data are centered gene by gene.
3. `qr(X)$rank` equals the number of columns in the design matrix; if it is smaller, you will get `NA` coefficients.
4. The number of PCs with nonzero variance does not exceed $n-1$.

Table 2 lists the R function that goes with each theorem.

For further reading, Jolliffe and Cadima (2016) give a thorough review of PCA; Ringnér (2008) and Lever et al. (2017) are two short pieces with plenty of intuition; Alter et al. (2000) is the classic paper on SVD in genomics. More applications of PCA to real data are in [Math and statistics for biology](/en/blog/toan-va-thong-ke-cho-sinh-hoc/) and [Transcriptomics](/en/blog/transcriptomics-rna-seq-va-single-cell/). The next article in the series *Natural science foundations for biology* is [Chemistry](/en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/).

## References

Alter, O., Brown, P. O., & Botstein, D. (2000). Singular value decomposition for genome-wide expression data processing and modeling. *Proceedings of the National Academy of Sciences*, *97*(18), 10101–10106. https://doi.org/10.1073/pnas.97.18.10101

Bùi, X. D. (2009). *Bài giảng Đại số tuyến tính* [Lecture notes on linear algebra]. Viện Toán ứng dụng và Tin học, Trường Đại học Bách khoa Hà Nội.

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

Smyth, G. (2025). *limma: Linear models for microarray and omics data* (R package version 3.62.2; `removeBatchEffect` entry) [Computer software]. Bioconductor. https://doi.org/10.18129/B9.bioc.limma

Strang, G. (2016). *Introduction to linear algebra* (5th ed.). Wellesley-Cambridge Press.

Trefethen, L. N., & Bau, D., III. (1997). *Numerical linear algebra*. Society for Industrial and Applied Mathematics. https://doi.org/10.1137/1.9780898719574
