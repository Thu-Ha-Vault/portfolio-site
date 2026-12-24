---
title: 'Ô nhiễm lao động do nhiều yếu tố: chỉ số trọng lượng ô nhiễm bền đến đâu?'
type: article
tags:
  - article
  - biology
  - ecology
  - occupational-health
  - environmental-pollution
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Ecology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Ô nhiễm môi trường lao
  động do nhiều yếu tố.md
url: >-
  /blog/xac-dinh-muc-do-o-nhiem-moi-truong-lao-dong-do-tac-dong-dong-thoi-cua-nhieu-yeu/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
description: >-
  Cách tính chỉ số trọng lượng ô nhiễm R tổng cho phơi nhiễm đồng thời CO, SO₂,
  H₂S, HF và bụi, hai tính chất khiến nó giảm khi ô nhiễm tăng.
isIndex: false
---
Tiêu chuẩn vệ sinh lao động viết cho từng chất, còn người lao động thì hít cả năm chất trong cùng một ca. Chỉ số trọng lượng ô nhiễm (pollution weight index) gộp mức phản ứng với nhiều yếu tố thành một con số R_tổng qua bảy bước, đi từ tỉ lệ người cảm nhận được yếu tố (a_i) và mức phản ứng (R_i) tới trọng lượng ô nhiễm G_i rồi phần dư R_dư. Trên bộ số liệu thực hành 5 yếu tố × 3 điểm dùng trong bài, R_tổng là 4,23 ở Tam Hiệp, 5,11 ở Vĩnh Quỳnh và 1,29 ở Vạn Phúc; nhưng chỉ cần đổi quy tắc chọn yếu tố chính, cùng bộ số liệu ấy cho 2,70–4,23, 3,31–5,11 và 1,29–1,97. Bài dành cho sinh viên sinh học, khoa học môi trường và người mới làm an toàn vệ sinh lao động.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Phương pháp**: bảy bước a_i → R_i → G_i = a_i·R_i → ΔG → R_dư → R_tổng, với một yếu tố được chọn làm "yếu tố chính".
- **Tính chất 1**: R_dư là trung bình có trọng số của các yếu tố phụ trừ đi một số hạng hiệu chỉnh, nên R_tổng luôn nhỏ hơn 2R_c.
- **Tính chất 2**: chỉ số không đơn điệu. Tăng mức phản ứng của một yếu tố phụ có thể làm R_tổng giảm từ 4,23 xuống 3,53; thêm một chất nhẹ cũng làm nó giảm.
- **Kiểm tra chéo**: tổng tỉ số C/TCCP là 7,63 (Tam Hiệp), 7,85 (Vĩnh Quỳnh) và ít nhất 1,51 (Vạn Phúc), cả ba đều vượt ngưỡng 1 của quy tắc cộng tỉ số.
- **Khuyến nghị**: báo cáo R_tổng kèm quy tắc chọn yếu tố chính và khoảng độ nhạy, không báo cáo một con số trần trụi.

</div>

## 1. Vì sao cần một chỉ số riêng cho hỗn hợp

Các nhân tố sinh thái không tác động riêng lẻ mà gắn bó với nhau thành tổ hợp tác động lên sinh vật ([nhân tố sinh thái](/blog/ca-the-va-quan-the-sinh-vat/)). Trong môi trường lao động, điều đó rất cụ thể: cùng một ca làm việc, đường hô hấp nhận SO₂, bụi và hơi acid, còn máu nhận CO và H₂S. Kết luận "mỗi chất đều đạt" bỏ qua đúng phần mà cơ thể phải gánh chung.

Lý thuyết hỗn hợp có ba giả định nền. **Cộng gộp liều** (dose addition) coi các chất như những nồng độ pha loãng của nhau, chỉ khác về độ mạnh. **Tác động độc lập** (independent action) coi xác suất gây hại của từng chất là độc lập với nhau. **Tương tác** (interaction) là phần còn lại: cộng hưởng (synergy) khi hỗn hợp mạnh hơn dự đoán, đối kháng (antagonism) khi yếu hơn.

Mặc định ở bước sàng lọc là cộng gộp liều, và lựa chọn đó có cơ sở thực nghiệm. Tổng quan hệ thống của Cedergreen (2014) về các hỗn hợp nhị phân trong độc học môi trường cho thấy cộng hưởng thật sự (lệch ít nhất hai lần so với dự đoán của concentration addition) chỉ gặp ở 7% trong 194 hỗn hợp thuốc bảo vệ thực vật, 3% trong 21 hỗn hợp ion kim loại và 26% trong 136 hỗn hợp chất chống bám bẩn. Tổng quan này thuộc độc học môi trường, không phải khí nơi làm việc, nên chỉ cho biết cộng hưởng mạnh là ngoại lệ.

Khung của WHO/IPCS tổ chức việc đánh giá phơi nhiễm kết hợp theo bậc: bậc thấp dùng ít dữ liệu và giả định thận trọng, bậc cao chính xác hơn nhưng đòi hỏi nhiều dữ liệu hơn (Meek et al., 2011). Ở bậc sàng lọc, hai công thức được dùng nhiều nhất đều là phép cộng.

Thứ nhất là quy tắc cộng tỉ số của OSHA. Với hỗn hợp chất ô nhiễm không khí, phơi nhiễm tương đương được tính bằng $E_m = C_1/L_1 + C_2/L_2 + \dots + C_n/L_n$, trong đó $C_i$ là nồng độ đo được và $L_i$ là giới hạn của chất đó, và $E_m$ không được vượt 1 (OSHA, n.d.). Thứ hai là Hazard Index của US EPA: tổng các tỉ số giữa mức phơi nhiễm và giá trị tham chiếu của từng thành phần, lập riêng cho từng đường phơi nhiễm và từng cơ quan đích, nên một hỗn hợp thường có nhiều HI chứ không chỉ một (U.S. EPA, 2000).

Cả hai công thức đều kèm điều kiện. Phép cộng tỉ số chỉ dùng khi các chất tác động lên cùng cơ quan đích; không dùng khi cơ chế khác nhau, khi các chất có thể cộng hưởng hoặc ức chế lẫn nhau, với chất gây ung thư, và với hỗn hợp phức tạp như khí thải diesel (CCOHS, n.d.). Do thường thiếu thông tin về mode of action, EPA cũng chấp nhận nới điều kiện "giống nhau về độc tính" thành "giống nhau về cơ quan đích" (U.S. EPA, 2000).

Quy chuẩn Việt Nam đi theo hướng từng chất, như QCVN 03:2019/BYT (xem mục 5.4). Chỉ số trọng lượng ô nhiễm nằm ở một chỗ khác hẳn: nó không cộng nồng độ đã chuẩn hoá, mà cộng "trọng lượng" của mức phản ứng, và nó chọn ra một yếu tố làm trục. Các mục sau viết phương pháp ấy thành công thức và kiểm tra xem kết quả của nó bền đến đâu.

## 2. Bảy bước, viết dưới dạng công thức

Quy trình gồm bảy bước:

1. **B1**: đo nồng độ $C_i$ của từng yếu tố và so với tiêu chuẩn cho phép $TCCP_i$, được tỉ số $k_i = C_i / TCCP_i$, tức số lần vượt tiêu chuẩn.
2. **B2**: hỏi người lao động và tính $a_i$ = (số người cảm nhận đúng) / (số người được hỏi).
3. **B3**: tra $k_i$ ra mức phản ứng $R_i$. Yếu tố có $R$ lớn nhất là **yếu tố chính** (tác động đặc hiệu), ký hiệu $c$; nếu hai yếu tố hoà nhau thì chọn yếu tố có $a_i$ lớn hơn. Các yếu tố còn lại là tác động không đặc hiệu.
4. **B4**: trọng lượng ô nhiễm $G_i = a_i \cdot R_i$.
5. **B5**: $\Delta G = \sum_{i \neq c} G_i - G_c$. Nếu $\Delta G \le 0$ thì dừng: $R_{tổng} = R_c$.
6. **B6**: trọng lượng ô nhiễm dư quy về thang $R$: $R_{dư} = \Delta G / \sum_{i \neq c} a_i$.
7. **B7**: $R_{tổng} = R_c + R_{dư}$.

```mermaid
flowchart TB
    B1["B1 · Đo C_i, so với TCCP<br/>k_i = C_i / TCCP_i"] --> B3
    B2["B2 · Hỏi người lao động<br/>a_i = cảm nhận đúng / được hỏi"] --> B3
    B3["B3 · Tra k_i → R_i<br/>Yếu tố chính c: R lớn nhất,<br/>hoà thì a lớn nhất"] --> B4["B4 · G_i = a_i · R_i"]
    B4 --> B5{"B5 · ΔG = ΣG phụ − G_c<br/>ΔG ≤ 0 ?"}
    B5 -->|"có"| KQ["R_tổng = R_c"]
    B5 -->|"không"| B6["B6 · R_dư = ΔG / Σa phụ"]
    B6 --> B7["B7 · R_tổng = R_c + R_dư"]
```

**Hình 1.** Bảy bước của phương pháp chỉ số trọng lượng ô nhiễm.

Ý tưởng đằng sau: yếu tố chính đặt mức nền $R_c$, các yếu tố phụ chỉ đẩy mức đó lên khi tổng trọng lượng của chúng vượt trọng lượng của yếu tố chính, và phần vượt được quy về thang $R$ bằng cách chia cho tổng $a_i$ của nhóm phụ. Cấu trúc ấy nghe hợp lý, nhưng nó kéo theo vài hệ quả không hiển nhiên.

### 2.1. R_dư thực chất đo cái gì

Đặt $A = \sum_{i \neq c} a_i$ và $\bar{R}_w = \dfrac{\sum_{i \neq c} a_i R_i}{A}$, tức trung bình mức phản ứng của các yếu tố phụ với trọng số $a_i$. Vì $\sum_{i \neq c} G_i = A \cdot \bar{R}_w$ nên

$$R_{dư} = \frac{A \cdot \bar{R}_w - a_c R_c}{A} = \bar{R}_w - \frac{a_c}{A} R_c.$$

Từ đó có hai hệ quả.

**Chỉ số bị chặn trên.** Với $a_c > 0$ ta có $R_{dư} < \bar{R}_w \le \max_{i \neq c} R_i \le R_c$, nên $R_{tổng} < 2R_c$. Hỗn hợp có 5 chất hay 20 chất thì chỉ số cũng không vượt hai lần mức phản ứng của yếu tố chính. Mười chất cùng sát ngưỡng vẫn bị ép vào cùng khoảng giá trị với hai chất.

**Chỉ số không đơn điệu.** $R_{dư}$ là một trung bình, nên thêm một yếu tố có $R$ nhỏ hơn $R_{dư}$ hiện tại sẽ kéo trung bình xuống và làm chỉ số **giảm**. Ngoài ra, yếu tố chính được chọn theo $R_i$: tăng $R$ của một yếu tố phụ tới lúc nó chiếm ngôi sẽ đổi hẳn cách tính (ví dụ bằng số ở mục 4.1).

## 3. Bộ số liệu dùng trong bài

Bảng 1 là bộ số liệu thực hành gồm 5 yếu tố (CO, SO₂, H₂S, HF, bụi lơ lửng) tại ba địa điểm. Đây là số liệu minh hoạ cách tính, **không phải kết quả quan trắc**, nên đừng đọc chúng như hiện trạng môi trường của ba nơi này.

**Bảng 1.** Bộ số liệu đầu vào: số lần vượt tiêu chuẩn $k$, mức phản ứng $R$, tỉ lệ cảm nhận $a$ và trọng lượng ô nhiễm $G = a \cdot R$.

| Điểm | Yếu tố | $k$ | $R$ | $a$ (%) | $G$ (%) |
| --- | --- | --- | --- | --- | --- |
| Tam Hiệp | CO | 1,125 | 2 | 29,5 | 59,0 |
| Tam Hiệp | SO₂ | 0,696 | 1 | 29,2 | 29,2 |
| Tam Hiệp | H₂S | 2,125 | 3 | 12,7 | 38,1 |
| Tam Hiệp | HF | 0,850 | 1 | 7,78 | 7,78 |
| Tam Hiệp | Bụi lơ lửng | 2,835 | 2 | 30,7 | 61,4 |
| Vĩnh Quỳnh | CO | 1,0876 | 2 | 14,3 | 28,6 |
| Vĩnh Quỳnh | SO₂ | 0,648 | 1 | 21,0 | 21,0 |
| Vĩnh Quỳnh | H₂S | 2,750 | 4 | 21,9 | 87,6 |
| Vĩnh Quỳnh | HF | 0,950 | 1 | 6,31 | 6,31 |
| Vĩnh Quỳnh | Bụi lơ lửng | 2,415 | 3 | 41,2 | 123,6 |
| Vạn Phúc | CO | 0,22 | 1 | 9,0 | 9,0 |
| Vạn Phúc | SO₂ | 0,64 | 1 | 12,6 | 12,6 |
| Vạn Phúc | H₂S | — | 1 | 4,9 | 4,9 |
| Vạn Phúc | HF | — | 1 | 1,54 | 1,54 |
| Vạn Phúc | Bụi lơ lửng | 0,65 | 1 | 20,0 | 20,0 |

Bốn điều cần nói rõ trước khi tính.

Cột $k$ là số lần vượt TCCP theo bộ số liệu; nồng độ đo được và văn bản làm căn cứ TCCP đều không có, nên không truy ngược lại được. Ở Vạn Phúc, $k$ của H₂S và HF khuyết, chỉ biết mức phản ứng của chúng là 1.

$a_i$ là tỉ lệ người cảm nhận đúng, nhưng không có mẫu số (số người được hỏi), nên không tính được sai số chuẩn. So sánh kiểu 41,2% với 30,7% chỉ là so sánh điểm.

Bảng tra $k \rightarrow R$ và thang đánh giá $R_{tổng}$ (mức nào gọi là hợp vệ sinh, mức nào là ô nhiễm nặng) không có trong các tài liệu tiếp cận được. Vì vậy bài không gán nhãn định tính cho ba điểm.

Cuối cùng, quan hệ $k \rightarrow R$ trong bộ số liệu không đơn điệu: $k = 2{,}125$ và $k = 2{,}415$ đều ứng với $R = 3$, trong khi $k = 2{,}835$ lại ứng với $R = 2$. Mục 4.1 vì thế xét cả ba khả năng $R \in \{2, 3, 4\}$ cho bụi lơ lửng ở Tam Hiệp.

## 4. Kết quả

Áp dụng B3 cho Bảng 1: ở Tam Hiệp và Vĩnh Quỳnh, H₂S có $R$ lớn nhất (3 và 4) nên thành yếu tố chính; ở Vạn Phúc cả năm yếu tố đều $R = 1$, nên quy tắc phụ chọn yếu tố có $a$ lớn nhất là bụi lơ lửng (20,0%).

**Bảng 2.** Kết quả tính theo bảy bước, quy tắc chọn yếu tố chính như B3.

| Điểm | Yếu tố chính | $R_c$ | $\sum G$ phụ (%) | $\Delta G$ (%) | $\sum a$ phụ (%) | $R_{dư}$ | $R_{tổng}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tam Hiệp | H₂S | 3 | 157,38 | 119,28 | 97,18 | 1,227 | **4,227** |
| Vĩnh Quỳnh | H₂S | 4 | 179,51 | 91,91 | 82,81 | 1,110 | **5,110** |
| Vạn Phúc | Bụi lơ lửng | 1 | 28,04 | 8,04 | 28,04 | 0,287 | **1,287** |

Vạn Phúc là ví dụ tính tay gọn nhất vì mọi $R$ đều bằng 1, nên $G_i = a_i$. Tổng trọng lượng của bốn yếu tố phụ là $9{,}0 + 12{,}6 + 4{,}9 + 1{,}54 = 28{,}04\%$; $\Delta G = 28{,}04 - 20{,}0 = 8{,}04\%$; $\sum a$ phụ cũng là 28,04%; $R_{dư} = 8{,}04/28{,}04 = 0{,}287$ và $R_{tổng} = 1 + 0{,}287 = 1{,}287$. Mọi $R$ đều ở mức thấp nhất, vậy mà chỉ số tổng hợp vẫn vượt 1.

Hai tính chất ở mục 2.1 kiểm được ngay trên bảng. Trung bình có trọng số $\bar{R}_w$ của nhóm phụ ở Tam Hiệp là 1,620, nhỏ hơn mức phản ứng lớn nhất trong nhóm ($R = 2$), và $R_{dư} = 1{,}227$ lại nhỏ hơn $\bar{R}_w$. Ở Vĩnh Quỳnh, $\bar{R}_w = 2{,}168$ và $R_{dư} = 1{,}110$. Cả hai điểm đều thoả $R_{tổng} < 2R_c$.

Đoạn mã dưới đây tính lại Tam Hiệp từ dữ liệu thô, và cho phép ép một yếu tố khác làm yếu tố chính để dùng ở mục 4.1.

```python
import pandas as pd

# Bộ số liệu Tam Hiệp, a_i tính theo phần trăm
th = pd.DataFrame({
    "chat": ["CO", "SO2", "H2S", "HF", "bui"],
    "R": [2, 1, 3, 1, 2],
    "a": [29.5, 29.2, 12.7, 7.78, 30.7],
})
th["G"] = th["a"] * th["R"]                      # B4

def r_tong(df, chinh=None):
    """B3-B7. chinh=None: chọn R lớn nhất, hoà thì a lớn nhất."""
    if chinh is None:                            # B3
        ung_vien = df[df["R"] == df["R"].max()]
        chinh = ung_vien.sort_values("a").iloc[-1]["chat"]
    c = df[df["chat"] == chinh].iloc[0]
    phu = df[df["chat"] != chinh]
    delta_g = phu["G"].sum() - c["G"]            # B5
    if delta_g <= 0:
        return chinh, float(c["R"])
    r = c["R"] + delta_g / phu["a"].sum()        # B6, B7
    return chinh, round(float(r), 3)

print(r_tong(th))                       # ('H2S', 4.227)
print(r_tong(th, chinh="bui"))          # ('bui', 2.918)
```

![R{tổng} theo quy tắc gốc (cột) và khoảng giá trị khi lần lượt cho từng yếu tố làm yếu tố chính (vạch đỏ)](/vault-assets/bv-01-o-nhiem-moi-truong-lao-ong-do-nhieu-y-1-b76e4970.webp)

**Hình 2.** $R_{tổng}$ theo quy tắc gốc (cột) và khoảng giá trị khi lần lượt cho từng yếu tố làm yếu tố chính (vạch đỏ).

### 4.1. Đổi R của bụi và đổi quy tắc chọn yếu tố chính

**Bảng 3.** $R_{tổng}$ tại Tam Hiệp khi mức phản ứng của bụi lơ lửng nhận các giá trị khác nhau.

| $R$ của bụi | Yếu tố chính là H₂S | Yếu tố chính là bụi | Theo quy tắc B3 |
| --- | --- | --- | --- |
| 2 | 4,227 | 2,918 | **4,227** (H₂S) |
| 3 | 4,543 | 3,530 | **3,530** (bụi, vì $a$ = 30,7 > 12,7) |
| 4 | 4,859 | 4,143 | **4,143** (bụi) |

Dòng thứ hai là chỗ đáng dừng lại. Khi mức phản ứng của bụi tăng từ 2 lên 3, bụi hoà với H₂S ở $R = 3$; quy tắc phụ chọn yếu tố có $a$ lớn hơn, tức bụi (30,7% so với 12,7%), nên yếu tố chính đổi và $R_{tổng}$ **giảm** từ 4,227 xuống 3,530. Môi trường bẩn hơn mà chỉ số nhỏ đi. Đây là hệ quả trực tiếp của cấu trúc "yếu tố trội cộng phần dư": đổi trục thì đổi cả mức nền lẫn tập hợp yếu tố phụ.

Vét cạn cả năm lựa chọn yếu tố chính cho thấy biên độ thật của chỉ số: Tam Hiệp 2,699–4,227, Vĩnh Quỳnh 3,313–5,110, Vạn Phúc 1,287–1,967. Đó là khoảng rộng cỡ 1,5 đơn vị trên một thang mà $R$ chỉ chạy từ 1 đến 4. Riêng ở Vạn Phúc, quy tắc "a lớn nhất" lại cho giá trị **nhỏ nhất** trong năm lựa chọn, nên quy tắc phụ của B3 không phải là lựa chọn thận trọng.

Nếu đổi hẳn quy tắc thành "chọn yếu tố có $G$ lớn nhất" (cũng hợp lý, vì $G$ mới là trọng lượng ô nhiễm) thì cả ba điểm đều chọn bụi lơ lửng, và $R_{tổng}$ thành 2,918 (Tam Hiệp), 3,313 (Vĩnh Quỳnh) và 1,287 (Vạn Phúc).

![R{tổng} tại Tam Hiệp theo mức phản ứng của bụi (hàng) và yếu tố được chọn làm yếu tố chính (cột)](/vault-assets/bv-01-o-nhiem-moi-truong-lao-ong-do-nhieu-y-2-962599d7.webp)

**Hình 3.** $R_{tổng}$ tại Tam Hiệp theo mức phản ứng của bụi (hàng) và yếu tố được chọn làm yếu tố chính (cột). Dấu * đánh dấu ô mà quy tắc B3 chọn ở mỗi hàng.

### 4.2. Thêm hoặc bớt một chất

**Bảng 4.** $R_{tổng}$ khi bỏ lần lượt từng yếu tố khỏi hỗn hợp (quy tắc B3).

| Điểm | Đủ 5 yếu tố | Bỏ CO | Bỏ SO₂ | Bỏ H₂S | Bỏ HF | Bỏ bụi |
| --- | --- | --- | --- | --- | --- | --- |
| Tam Hiệp | 4,227 | 3,891 | **4,325** | 2,520 | **4,247** | 3,871 |
| Vĩnh Quỳnh | 5,110 | 4,924 | **5,147** | 3,000 | **5,119** | 4,000 |
| Vạn Phúc | 1,287 | 1,000 | 1,000 | 1,136 | 1,245 | 1,184 |

Các ô in đậm là nghịch lý đã dự đoán ở mục 2.1: bỏ SO₂ khỏi hỗn hợp Tam Hiệp làm $R_{tổng}$ **tăng** từ 4,227 lên 4,325, bỏ HF làm nó tăng lên 4,247; Vĩnh Quỳnh cũng vậy. Đọc theo chiều ngược lại: thêm một chất ô nhiễm nhẹ vào không khí làm chỉ số tổng hợp **giảm**, vì chất đó có $R$ thấp hơn $R_{dư}$ hiện tại và kéo trung bình có trọng số xuống. Với một chỉ số dùng để cảnh báo, đây là hành vi khó biện hộ.

Các ô 3,000 và 4,000 ở Vĩnh Quỳnh minh hoạ nhánh $\Delta G \le 0$ của B5: mất một trong hai yếu tố nặng thì tổng trọng lượng nhóm phụ không còn vượt trọng lượng của yếu tố chính, nên chỉ số rơi về đúng $R_c$ và phần dư biến mất. Ở Vạn Phúc, bỏ CO hoặc SO₂ cũng đưa chỉ số về 1,000.

### 4.3. So với quy tắc cộng tỉ số

Nếu coi cột $k$ là tỉ số $C/TCCP$ thì tính được ngay tổng kiểu OSHA. Tam Hiệp cho 7,63 và Vĩnh Quỳnh cho 7,85, tức vượt gần tám lần ngưỡng 1. Tách theo cơ chế tác động, nhóm kích thích hô hấp (SO₂, HF, bụi) cho 4,38 và 4,01; nhóm gây ngạt hoá học (CO, H₂S) cho 3,25 và 3,84. Mọi nhóm đều trên 1, nên kết luận "vượt giới hạn hỗn hợp" không phụ thuộc vào cách nhóm.

Vạn Phúc thiếu tỉ số của H₂S và HF, nhưng ba yếu tố có số liệu đã cộng lại được 1,51, dù không yếu tố nào trong ba vượt TCCP. Mọi số hạng đều dương, nên tổng đầy đủ chỉ có thể lớn hơn.

![R{tổng} đặt cạnh tổng tỉ số C/TCCP cho toàn bộ hỗn hợp và theo hai nhóm cơ chế](/vault-assets/bv-01-o-nhiem-moi-truong-lao-ong-do-nhieu-y-3-3909e4f1.webp)

**Hình 4.** $R_{tổng}$ đặt cạnh tổng tỉ số $C/TCCP$ cho toàn bộ hỗn hợp và theo hai nhóm cơ chế. Đường đứt là ngưỡng 1 của quy tắc cộng tỉ số.

Hai chỉ số khác thang nên không so trực tiếp được. Chỗ cần nhìn ở Hình 4 là Vạn Phúc: $R_{tổng}$ vượt mức 1 của từng yếu tố và tổng tỉ số vượt ngưỡng 1, dù xét riêng ba chất có số liệu thì không chất nào vượt TCCP.

## 5. Thảo luận

### 5.1. Chỉ số này đo cái gì

$R_{tổng}$ không phải một phép cộng gộp độc tính. Nó là "mức của yếu tố trội cộng một phụ phí", và phụ phí ấy bị chặn trên bởi chính mức của yếu tố trội. Giả định ngầm ở đây gần với "yếu tố nguy hiểm nhất quyết định, phần còn lại chỉ điều chỉnh" hơn là với cộng gộp liều.

Vì thế một con số $R_{tổng}$ đứng một mình không diễn giải được nếu thiếu quy tắc chọn yếu tố chính và khoảng dao động như 2,70–4,23 hay 3,31–5,11 ở trên.

Cách EPA xử lý tính bất định của Hazard Index đáng mượn ở đây. Hướng dẫn năm 2000 mô tả bốn biến thể công thức tuỳ dữ liệu sẵn có, lấy RfD/RfC làm mặc định, khuyến nghị làm tròn HI không quá một chữ số có nghĩa vì bản thân RfD chỉ chính xác tới cỡ một bậc độ lớn, và nhắc rằng HI không phải xác suất: HI tăng gấp đôi không có nghĩa nguy cơ tăng gấp đôi (U.S. EPA, 2000). Chiếu sang $R_{tổng}$, viết 4,227 là gợi một độ chính xác mà dữ liệu không có; "khoảng 4" đã là tất cả những gì nói được.

Ngưỡng diễn giải thì chỉ một bên có. Với HI, mọi HI theo cơ quan đích đều dưới 1 nghĩa là phơi nhiễm ít khả năng gây độc đáng kể, còn một HI vượt 1 là có quan ngại (U.S. EPA, 2000). Với $R_{tổng}$, thang tương ứng chưa có nguồn công bố.

### 5.2. Trọng số dựa trên cảm nhận

Điểm riêng của phương pháp là trọng số $a_i$ lấy từ cảm nhận của người lao động. Cách này rẻ và phản ánh trải nghiệm thật trong ca làm việc. Nhược điểm nằm ở sinh lý khứu giác.

Với H₂S, phơi nhiễm ở nồng độ cao có thể gây mất khứu giác, một hiệu ứng độc thần kinh thường được gọi là "olfactory paralysis"; ngoài ra độ nhạy với mùi nói chung giảm nhanh khi phơi nhiễm lặp lại, và việc ngửi thấy mùi cũng không đồng nghĩa với có hại (Elwood, 2021). Vì vậy $a_i$ có thể thấp đúng lúc nồng độ nguy hiểm nhất, và chỉ số hạ trọng số của đúng yếu tố cần cảnh báo.

Bụi lơ lửng thì ngược lại, nhận ra được bằng mắt, nên $a_i$ của bụi cao (30,7% và 41,2% ở hai điểm đầu). Chỉ số vì thế ưu ái yếu tố dễ nhận biết, không hẳn là yếu tố độc nhất.

<div class="callout callout-warning">
<p class="callout-title">Hệ quả khi thiết kế khảo sát</p>

Nếu $a_i$ làm trọng số, bảng hỏi phải ghi thời điểm hỏi so với ca làm việc và số người được hỏi. Thiếu mẫu số thì không ai kiểm được trọng số và các $G_i$ phía sau.

</div>

### 5.3. Tương tác trong chính hỗn hợp này

Cặp SO₂ và bụi là nơi có bằng chứng rõ nhất. Trong các thí nghiệm trên chuột lang, hạt zinc oxide siêu mịn sinh ra cùng SO₂ trong điều kiện ẩm mang một lớp sulfuric acid trên bề mặt, và gây hiệu ứng phổi ở nồng độ khoảng 20 µg/m³, thấp hơn nhiều so với acid ở dạng sương mù (Amdur & Chen, 1989). Tăng phản ứng đường thở chỉ xuất hiện ở nhóm hít hạt phủ acid; nhóm chỉ hít SO₂ hoặc chỉ hít hạt metal oxide không khác nhóm chứng (Chen et al., 1992). Dịch rửa phổi của nhóm hạt phủ acid cũng tăng số tế bào, protein và các enzyme chỉ thị tổn thương so với nhóm chỉ có ZnO (Conner et al., 1989). Hạt ở đây giống như phương tiện đưa acid xuống sâu hơn trong đường thở. Đây là bằng chứng trên động vật, nên dùng để nêu một cơ chế có thể xảy ra, không ngoại suy thẳng sang người.

CO và H₂S thì cùng thuộc nhóm gây ngạt hoá học. CO không chỉ gắn hemoglobin tạo carboxyhemoglobin mà còn gắn myoglobin và cytochrome c oxidase, tức phức hệ IV của chuỗi hô hấp ty thể, nên nó cản trở cả việc vận chuyển lẫn việc sử dụng oxygen (Rose et al., 2017). H₂S được mô tả trong y văn nghề nghiệp là mối nguy tương đối phổ biến và thường gây tử vong (Guidotti, 2010). Khi hai chất cùng nhắm vào khâu cung cấp oxygen cho mô, giả định cộng gộp ở bậc sàng lọc là hợp lý, và đó là lý do tách nhóm cơ chế ở mục 4.3.

HF khác hẳn: độc tính gắn với ion fluoride và có phần hệ thống rõ rệt, nên nguyên tắc xử trí nhấn mạnh calcium (Steverlynck et al., 2017; đây là báo cáo ca hít đồng thời hydrofluoric acid và nitric acid, không phải HF đơn thuần). Gộp HF vào cùng một chỉ số với CO hay bụi là một giả định mạnh mà phương pháp không nêu ra.

Năm yếu tố này vì thế gồm một cặp có bằng chứng tương tác (SO₂ – bụi), một cặp cùng cơ quan đích (CO – H₂S) và một chất đứng riêng (HF). Một chỉ số duy nhất không thể hiện được cấu trúc đó, trong khi bộ HI theo cơ quan đích thì có.

### 5.4. Đối chiếu quy chuẩn

QCVN 03:2019/BYT đặt giá trị giới hạn tiếp xúc cho 50 yếu tố hoá học tại nơi làm việc (Bộ Y tế, 2019). Vì bộ số liệu không ghi TCCP theo văn bản nào, không thể nói các tỉ số $k$ trong Bảng 1 ứng với giới hạn hiện hành hay một văn bản cũ hơn; đây là lý do bài không quy đổi $k$ ra nồng độ.

Giới hạn tiếp xúc cũng không phải hằng số vật lý mà là khuyến nghị, và mỗi tổ chức khuyến nghị một khác. Với H₂S, ACGIH năm 2010 đề xuất 1 ppm cho phơi nhiễm dài hạn và 5 ppm cho ngắn hạn, trong khi SCOEL năm 2007 đề xuất 5 ppm và 10 ppm (Elwood, 2021). Cùng một nồng độ đo được có thể cho $k$ chênh nhau năm lần tuỳ chọn giới hạn nào, mà $k$ lại là đầu vào của $R$. Báo cáo nào dùng chỉ số này cũng nên ghi nguồn TCCP ngay cạnh con số.

Chuẩn môi trường lao động và chuẩn không khí xung quanh cũng là hai hệ khác nhau, khác cả đối tượng bảo vệ lẫn thời gian phơi nhiễm. Chỉ số tính cho nơi làm việc không dùng để kết luận về khu dân cư xung quanh.

### 5.5. Ý nghĩa thực hành

Tam Hiệp và Vĩnh Quỳnh ở mức cao theo mọi cách tính đã thử, và H₂S cùng bụi lơ lửng là hai yếu tố đáng ưu tiên kiểm soát: chúng có mức phản ứng và trọng lượng ô nhiễm cao nhất, và bỏ chúng ra khỏi hỗn hợp làm chỉ số rơi mạnh nhất (Bảng 4).

Vạn Phúc đáng suy nghĩ hơn. Mọi $R$ đều bằng 1 và ba chất có số liệu đều dưới TCCP, nhưng tổng tỉ số của ba chất đó đã là 1,51, tức vượt giới hạn hỗn hợp theo quy tắc cộng tỉ số (OSHA, n.d.; CCOHS, n.d.). Xét từng chất thì đạt, xét cả hỗn hợp thì không, và đó là lý do các chỉ số hỗn hợp tồn tại.

Từ đó rút ra ba việc nên làm khi dùng phương pháp này cho một báo cáo thật:

1. Ghi lại nguồn TCCP, bảng tra $k \rightarrow R$ và thang đánh giá đã dùng, ngay trong báo cáo.
2. Tính kèm $\sum C/TCCP$ cho toàn bộ hỗn hợp và theo nhóm cơ quan đích, làm kiểm tra chéo rẻ tiền.
3. Báo cáo một khoảng thay vì một con số: tối thiểu là khoảng khi đổi quy tắc chọn yếu tố chính.

### 5.6. Giới hạn của phân tích này

Số liệu là bộ dữ liệu thực hành, nên mọi kết luận ở trên là về **phương pháp**, không phải về ba địa điểm.

$a_i$ không có mẫu số nên không có sai số chuẩn; bảng tra $k \rightarrow R$ và thang đánh giá không có nguồn công bố nên không kiểm tra được bước B3. Ở Vạn Phúc thiếu hai tỉ số, nên tổng $C/TCCP$ của điểm này là chặn dưới chứ không phải giá trị đầy đủ.

Bộ số liệu cũng không cho biết $k$ ứng với trung bình cả ca hay giá trị tức thời, trong khi hai cách lấy mẫu dẫn tới hai kết luận rất khác nhau về nguy cơ; đây là chỗ mà [phương pháp lấy mẫu](/blog/phuong-phap-lay-mau/) quyết định ý nghĩa của mọi con số phía sau. Việc tách hai nhóm cơ chế cũng là phân nhóm thô: H₂S có thể xếp vào cả hai, và bụi lơ lửng là một hỗn hợp chứ không phải một chất.

## 6. Kết luận

Trên bộ số liệu dùng trong bài, chỉ số trọng lượng ô nhiễm cho $R_{tổng}$ = 4,23 ở Tam Hiệp, 5,11 ở Vĩnh Quỳnh và 1,29 ở Vạn Phúc.

Chỉ số bị chặn trên bởi $2R_c$ và không đơn điệu, nên có thể giảm khi môi trường bẩn hơn. Khi áp cùng một quy tắc cho cả ba điểm, thứ hạng giữa chúng không đổi qua mọi cách tính đã thử; giá trị tuyệt đối thì đổi.

Nếu bạn dùng chỉ số này cho một báo cáo, hãy coi nó là lời nhắc nghĩ tới tác động đồng thời, và đặt cạnh nó quy tắc chọn yếu tố chính, khoảng độ nhạy và một phép cộng tỉ số theo nhóm cơ quan đích (OSHA, n.d.; U.S. EPA, 2000).

## Câu hỏi thường gặp

**$R_{tổng}$ bằng bao nhiêu thì gọi là ô nhiễm nặng?** Chưa có thang đánh giá nào có nguồn công bố cho chỉ số này. Mốc có nguồn gần nhất là ngưỡng 1 của quy tắc cộng tỉ số: $\sum C_i/L_i$ vượt 1 là vượt giới hạn hỗn hợp (OSHA, n.d.).

**Vì sao chỉ số lại giảm khi môi trường bẩn hơn?** Vì $R_{dư}$ là trung bình có trọng số của các yếu tố phụ, nên thêm một chất có mức phản ứng thấp sẽ kéo nó xuống. Yếu tố chính cũng được chọn lại mỗi khi dữ liệu đổi, nên một yếu tố phụ tăng tới mức chiếm ngôi sẽ đổi luôn mức nền (mục 4.1).

**Có nên dùng Hazard Index thay cho chỉ số này không?** HI đòi hỏi giá trị tham chiếu cho từng chất theo từng đường phơi nhiễm, và được lập riêng cho từng cơ quan đích (U.S. EPA, 2000). Khi có đủ dữ liệu đó, HI hoặc $\sum C/TCCP$ diễn giải được rõ hơn vì có ngưỡng và có tính đơn điệu. Khi chỉ có số lần vượt tiêu chuẩn và khảo sát cảm nhận thì chỉ số trọng lượng ô nhiễm vẫn tính được.

**Không khảo sát được người lao động thì lấy $a_i$ ở đâu?** Không có cách thay thế: $a_i$ chính là trọng số của phương pháp. Khi không khảo sát được, nên chuyển hẳn sang quy tắc cộng tỉ số, vốn chỉ cần nồng độ và giới hạn.

## Tài liệu tham khảo

Amdur, M. O., & Chen, L. C. (1989). Furnace-generated acid aerosols: Speciation and pulmonary effects. *Environmental Health Perspectives*, 79, 147–150. https://doi.org/10.1289/ehp.8979147

Bộ Y tế. (2019). *Thông tư số 10/2019/TT-BYT ban hành QCVN 03:2019/BYT — Quy chuẩn kỹ thuật quốc gia về giá trị giới hạn tiếp xúc cho phép của 50 yếu tố hoá học tại nơi làm việc*. https://english.luatvietnam.vn/circular-no-10-2019-tt-byt-on-promulgating-the-national-technical-regulation-on-permissible-exposure-li-174998-doc1.html

Canadian Centre for Occupational Health and Safety. (n.d.). *Occupational hygiene — Occupational exposure limits* (OSH Answers fact sheet). https://ccohs.ca/oshanswers/hsprograms/occ_hygiene/occ_exposure_limits.html

Cedergreen, N. (2014). Quantifying synergy: A systematic review of mixture toxicity studies within environmental toxicology. *PLoS ONE*, 9(5), e96580. https://doi.org/10.1371/journal.pone.0096580

Chen, L. C., Miller, P. D., Amdur, M. O., & Gordon, T. (1992). Airway hyperresponsiveness in guinea pigs exposed to acid-coated ultrafine particles. *Journal of Toxicology and Environmental Health*, 35(3), 165–174. https://doi.org/10.1080/15287399209531606

Conner, M. W., Flood, W. H., Rogers, A. E., & Amdur, M. O. (1989). Changes in pulmonary lavage fluid of guinea pigs exposed to ultrafine zinc oxide with adsorbed sulfuric acid. *Journal of Toxicology and Environmental Health*, 26(2), 223–234. https://doi.org/10.1080/15287398909531247

Elwood, M. (2021). The scientific basis for occupational exposure limits for hydrogen sulphide — A critical commentary. *International Journal of Environmental Research and Public Health*, 18(6), 2866. https://doi.org/10.3390/ijerph18062866

Guidotti, T. L. (2010). Hydrogen sulfide: Advances in understanding human toxicity. *International Journal of Toxicology*, 29(6), 569–581. https://doi.org/10.1177/1091581810384882

Meek, M. E. B., Boobis, A. R., Crofton, K. M., Heinemeyer, G., Van Raaij, M., & Vickers, C. (2011). Risk assessment of combined exposure to multiple chemicals: A WHO/IPCS framework. *Regulatory Toxicology and Pharmacology*, 60(2), S1–S14. https://doi.org/10.1016/j.yrtph.2011.03.010

Occupational Safety and Health Administration. (n.d.). *Air contaminants*, 29 CFR § 1910.1000(d)(2)(i). U.S. Department of Labor. https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-Z/section-1910.1000

Rose, J. J., Wang, L., Xu, Q., McTiernan, C. F., Shiva, S., Tejero, J., & Gladwin, M. T. (2017). Carbon monoxide poisoning: Pathogenesis, management, and future directions of therapy. *American Journal of Respiratory and Critical Care Medicine*, 195(5), 596–606. https://doi.org/10.1164/rccm.201606-1275CI

Steverlynck, L., Baert, N., Buylaert, W., & De Paepe, P. (2017). Combined acute inhalation of hydrofluoric acid and nitric acid: A case report and literature review. *Acta Clinica Belgica*, 72(4), 278–288. https://doi.org/10.1080/17843286.2016.1229840

U.S. Environmental Protection Agency. (2000). *Supplementary guidance for conducting health risk assessment of chemical mixtures* (EPA/630/R-00/002). Risk Assessment Forum. https://semspub.epa.gov/work/HQ/100000046.pdf
