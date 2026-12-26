---
title: 'Tám mega-breach 2013–2021: nguyên nhân gốc và bài học cho an ninh AI'
type: article
tags:
  - article
  - ai-development
  - cybersecurity
  - data-breach
  - ai-governance
section: AI và DEV
folder: AI và DEV / AI Cybersecurity and Governance (Columbia University)
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 01 - Cybersecurity
  Primer.md
url: /blog/cybersecurity-primer/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 1
translationUrl: /en/blog/cybersecurity-primer/
translationTitle: 'Eight Mega-Breaches, 2013–2021: Root Causes and Lessons for AI Security'
description: >-
  Tám vụ rò rỉ dữ liệu lớn 2013–2021 đọc từ nguồn sơ cấp: nguyên nhân gốc lặp
  lại (MFA, bản vá, bên thứ ba) và bài học cho AI agent, AI-BOM.
isIndex: false
---
Mega-breach là những vụ rò rỉ dữ liệu từ hàng chục triệu tới hàng tỷ bản ghi. Tám vụ lớn nhất liên quan tới Mỹ giai đoạn 2013–2021 (Target, JPMorgan Chase, OPM, Yahoo, Equifax, Capital One, SolarWinds, Colonial Pipeline) giống nhau nhiều hơn là khác nhau. Đọc từ báo cáo Quốc hội, cơ quan quản lý, toà án và hồ sơ nộp SEC, phần lớn các vụ đi qua những lỗ hổng "vệ sinh" ai cũng biết: credential không có xác thực đa yếu tố (MFA), bản vá chưa áp dụng, nhà cung cấp có quyền quá rộng, dữ liệu không mã hoá. Lỗi thực thi của quản lý có bằng chứng sơ cấp ở 6 trong 8 vụ. Ở Equifax, lỗ hổng được công bố ngày 7/3/2017, kẻ tấn công vào từ 13/5/2017 và ở lại 76 ngày. Bài viết cho người học an ninh mạng, product manager và lãnh đạo đang triển khai AI agent, vì những cánh cửa ấy đang mở lại trong hệ thống AI.

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- Tám vụ được đọc lại bằng nguồn sơ cấp và mã hoá theo 9 nguyên nhân gốc phỏng theo Daswani và Elbayadi (2021).
- Mã lặp lại nhiều nhất: lỗi thực thi của quản lý (6/8 vụ có bằng chứng sơ cấp), credential bị chiếm hoặc thiếu MFA (4/8), bên thứ ba và malware (mỗi loại 3/8).
- Kích thước breach có đuôi dày: mega-breach cho biết cơ chế, không cho biết tần suất.
- Mỗi pattern cũ có bản tương ứng trong AI: thư viện và model bên thứ ba, agent cầm credential, dữ liệu không đáng tin đi vào context.

</div>

## 1. Mega-breach là gì và vì sao nên đọc lại bằng nguồn sơ cấp

Mega-breach không có định nghĩa pháp lý. Thuật ngữ chỉ các vụ rò rỉ có số bản ghi bị lộ lớn bất thường. Mỹ ghi chép các vụ này kỹ nhất vì luật buộc công bố, và California đi trước: dự luật SB 1386 ký ngày 25/9/2002, có hiệu lực từ 1/7/2003, nay nằm ở Civil Code § 1798.82, yêu cầu doanh nghiệp thông báo cho cư dân khi dữ liệu cá nhân của họ bị lộ (Cal. Civ. Code § 1798.82, 2022). Ba năm sau, Federal Trade Commission (FTC) dàn xếp với CardSystems Solutions, công ty xử lý thanh toán bị cáo buộc để lộ "tens of millions" số thẻ; công ty phải kiểm toán an ninh độc lập hai năm một lần trong 20 năm (Federal Trade Commission [FTC], 2006).

Con số về mega-breach rất hay bị nhắc lại sai. Capital One năm 2019 ảnh hưởng khoảng 100 triệu người ở Mỹ, nhưng số an sinh xã hội (SSN) bị lộ là khoảng 140.000 (Capital One Financial Corp., 2019). SolarWinds năm 2020 có dưới 18.000 khách hàng có thể đã cài bản Orion chứa mã độc; công ty sau đó ước tính dưới 100 khách hàng thực sự bị khai thác (SolarWinds Corporation, 2020, 2021). Đọc sai con số thì rút ra bài học sai. SolarWinds là một chiến dịch chọn lọc: cửa sau được cài ở nhiều nơi nhưng chỉ được dùng ở số ít mục tiêu.

**Bảng 1.** Tám mega-breach theo nguồn sơ cấp

| Vụ | Xảy ra / công bố | Quy mô đã xác nhận | Vector ban đầu |
| --- | --- | --- | --- |
| Target | 2013 / 12/2013 | ~40 triệu thẻ; liên lạc tới 70 triệu người | credential nhà thầu điện lạnh |
| JPMorgan Chase | 2014 / 10/2014 | 76 triệu hộ + 7 triệu doanh nghiệp nhỏ | chưa có nguồn sơ cấp |
| OPM | 2014–2015 / 2015 | 21,5 triệu hồ sơ lý lịch; 5,6 triệu dấu vân tay | credential nhà thầu KeyPoint |
| Yahoo | 2013 và 2014 / 2016–2017 | toàn bộ ~3 tỷ tài khoản (vụ 2013) | chưa có nguồn sơ cấp |
| Equifax | 2017 / 2017 | ~147–148 triệu người | Apache Struts chưa vá |
| Capital One | 2019 / 7/2019 | ~100 triệu (Mỹ) + 6 triệu (Canada); ~140.000 SSN | cấu hình cloud sai |
| SolarWinds | từ 3/2020 / 12/2020 | < 18.000 có thể cài; < 100 bị khai thác | bản cập nhật Orion bị cài mã độc |
| Colonial Pipeline | 2021 / 2021 | đường ống cung cấp 45% nhiên liệu Bờ Đông (phát biểu tại điều trần) | VPN cũ chỉ có mật khẩu |

*Nguồn: các mục 3.1–3.8.*

Đáng đọc lại lúc này vì tổ chức đang trao cho AI agent credential, quyền gọi tool và quyền đọc dữ liệu nội bộ. Đó đúng là những bề mặt đã bị khai thác trong mega-breach (→ rủi ro của agentic AI). Mục 2 trình bày cách đọc và mã hoá, mục 3 đi qua từng vụ, mục 4 so sánh, mục 5 đặt các vụ vào số liệu thống kê, mục 6 chuyển sang AI.

## 2. Phương pháp: chọn case, thứ bậc nguồn và codebook

### 2.1. Chọn case

Tám vụ là một mẫu tiện lợi (convenience sample). Đây là những vụ được nhắc nhiều nhất trong tài liệu nhập môn về an ninh mạng, có quy mô lớn và có điều tra công khai. Cách chọn đó tạo selection bias, nên mọi con số đếm trong bài chỉ mô tả mẫu tám vụ này.

### 2.2. Thứ bậc nguồn

Bậc 1 là văn bản chính phủ và hồ sơ pháp lý: báo cáo của Quốc hội Mỹ và Government Accountability Office (GAO); thông cáo của FTC, Securities and Exchange Commission (SEC), Office of the Comptroller of the Currency (OCC) và Bộ Tư pháp (DOJ); advisory của CISA; hồ sơ nộp SEC (8-K, 10-K); Executive Order 14028; biên bản điều trần. Bậc 2 là sách chuyên khảo và bài báo khoa học. Bậc 3 là báo chí, chỉ dùng khi thiếu hai bậc trên và luôn ghi rõ. Ba báo cáo Quốc hội về Target, OPM và Equifax do Majority Staff (nhân viên của đảng chiếm đa số trong uỷ ban) soạn, nên có thể nghiêng về một phía.

### 2.3. Codebook

Daswani và Elbayadi (2021) chia nguyên nhân gốc của breach thành hai tầng. Tầng quản lý gồm ba thất bại: không ưu tiên an ninh, không đầu tư cho an ninh, và không thực thi các sáng kiến an ninh đã có. Tầng kỹ thuật gồm sáu nguyên nhân: phishing, malware, lỗ hổng phần mềm, bên thứ ba bị xâm nhập hoặc lạm dụng quyền, dữ liệu không mã hoá, và lỗi vô ý của nhân viên. Bài dùng khung này với một điều chỉnh: mã T1 mở rộng "phishing" thành "credential bị chiếm hoặc lạm dụng". Lý do là ở nhiều vụ, nguồn sơ cấp chỉ xác nhận một credential hợp lệ đã bị dùng, không nói nó lộ bằng cách nào.

**Bảng 2.** Codebook chín mã (định nghĩa diễn đạt lại, phỏng theo Daswani & Elbayadi, 2021)

| Mã | Nguyên nhân | Dấu hiệu trong văn bản điều tra |
| --- | --- | --- |
| T1 | Credential bị chiếm hoặc lạm dụng (account takeover, gồm phishing, thiếu MFA) | kẻ tấn công đăng nhập bằng tài khoản hợp lệ; tài khoản chỉ có mật khẩu |
| T2 | Malware (gồm ransomware, backdoor) | phần mềm độc hại được cài hoặc phát tán |
| T3 | Lỗ hổng phần mềm chưa vá | CVE đã công bố, bản vá có sẵn nhưng chưa áp dụng |
| T4 | Bên thứ ba bị xâm nhập hoặc lạm dụng | nhà thầu, nhà cung cấp phần mềm là đường vào |
| T5 | Dữ liệu hoặc credential không mã hoá | dữ liệu nhạy cảm, mật khẩu lưu dạng rõ |
| T6 | Lỗi vô ý của nhân viên (gồm cấu hình sai) | misconfiguration, gửi nhầm, để lộ |
| M1 | Không ưu tiên an ninh | lãnh đạo coi nhẹ, văn hoá tổ chức |
| M2 | Không đầu tư | thiếu ngân sách, hệ thống cũ không được thay |
| M3 | Không thực thi | công cụ, quy trình đã có nhưng không được dùng |

Mỗi ô của ma trận nhận một trong ba mức: P (có bằng chứng sơ cấp), S (chỉ có nguồn thứ cấp), hoặc để trống (chưa đủ bằng chứng). Việc gán mã là diễn giải của bài, do một người mã hoá trong một lượt; bạn có thể kiểm lại từng ô qua nguồn ở mục 3. Hai thiên lệch cần nhớ. Một là hindsight bias: sau sự cố, tín hiệu nào cũng trông như "lẽ ra phải thấy". Hai là vụ được điều tra kỹ hơn sẽ có nhiều ô P hơn.

<div class="callout callout-example">
<p class="callout-title">Áp codebook cho một câu trong báo cáo điều tra</p>

Câu "dữ liệu điều tra lý lịch không được mã hoá" trong báo cáo về OPM cho ô T5 mức P. Câu "OPM chưa thực hiện yêu cầu của OMB về MFA" cho hai ô: T1 (tài khoản chỉ có mật khẩu) và M3 (yêu cầu đã có nhưng không thực thi). Câu "theo báo chí, một server chưa bật 2FA" ở JPMorgan Chase chỉ cho ô T1 mức S.

</div>

Một vụ có thể mang nhiều mã kỹ thuật vì breach là một chuỗi bước (vào bằng credential, cài malware, leo quyền, lấy dữ liệu), đúng cách nhìn "kill chain" mà báo cáo của Thượng viện về Target dùng. Mã quản lý chỉ gán khi văn bản điều tra nói về quyết định, quy trình hoặc văn hoá của chính tổ chức nạn nhân.

## 3. Tám case, đọc lại từ nguồn sơ cấp

Mỗi vụ đi theo cùng một khung: thời điểm, quy mô, vector ban đầu, điểm thất bại, hậu quả, mã nguyên nhân.

### 3.1. Target (2013)

Báo cáo phân tích "kill chain" của Uỷ ban Thương mại Thượng viện (Majority Staff) cho rằng kẻ tấn công vào mạng Target bằng credential đánh cắp từ nhà thầu điện lạnh Fazio Mechanical Services, rồi cài malware lên hệ thống thanh toán tại quầy (U.S. Senate Committee on Commerce, Science, and Transportation, 2014). Theo báo cáo, Target có thể đã chặn được ngay bước đầu nếu yêu cầu two-factor authentication cho nhà cung cấp. Báo cáo cũng dẫn Bloomberg Businessweek rằng hệ thống phát hiện xâm nhập FireEye đã phát cảnh báo mà đội an ninh không phản ứng. Chi tiết này báo cáo Quốc hội lấy từ báo chí.

Ngày 19/12/2013 Target xác nhận khoảng 40 triệu tài khoản thẻ bị lộ; ngày 10/1/2014 công ty công bố thêm thông tin liên lạc của tới 70 triệu người (Target Corporation, 2014). Hai tập có thể trùng nhau một phần. Đến 31/1/2015, chi phí liên quan breach cộng dồn là $252 triệu, trừ $90 triệu bảo hiểm dự kiến, còn $162 triệu ròng (Target Corporation, 2015).

Một nhà thầu điện lạnh không có lý do gì để chạm tới hệ thống thanh toán. Bài học từ Target: quyền của bên thứ ba phải hẹp và có MFA, còn cảnh báo chỉ có giá trị khi có người được giao xử lý.

Mã: T1, T4, T2 (P); M3 (P, cảnh báo bị bỏ qua và không yêu cầu 2FA cho nhà cung cấp).

### 3.2. JPMorgan Chase (2014)

Form 8-K ngày 2/10/2014 cho biết tên, địa chỉ, số điện thoại và email của khoảng 76 triệu hộ gia đình và 7 triệu doanh nghiệp nhỏ bị lộ; ngân hàng không thấy bằng chứng lộ số tài khoản, mật khẩu, ngày sinh hay SSN (JPMorgan Chase & Co., 2014). Theo báo chí, kẻ tấn công vào qua một server chưa bật 2FA; chưa có nguồn sơ cấp xác nhận chi tiết này. Dữ liệu bị lộ là thông tin liên lạc, nên rủi ro dễ thấy nhất là email lừa đảo nhắm đúng vào khách hàng thật của ngân hàng. Vì vậy JPMorgan Chase chỉ có một ô, ở mức S. Ô M3 để trống: chưa nguồn nào cho biết ngân hàng có quy trình mà không làm theo.

Mã: T1 (S).

### 3.3. OPM (2014–2015)

Báo cáo của Uỷ ban Giám sát Hạ viện (Majority Staff, 7/9/2016) là văn bản điều tra chi tiết nhất trong mẫu (U.S. House Committee on Oversight and Government Reform, 2016). Credential của nhà thầu điều tra lý lịch KeyPoint là vector ban đầu; kẻ tấn công sau đó leo lên quyền domain administrator. Dữ liệu điều tra lý lịch không được mã hoá, và Office of Personnel Management (OPM) chưa thực hiện yêu cầu lâu năm của Office of Management and Budget (OMB) về MFA cho nhân viên và nhà thầu. Báo cáo kết luận đây là thất bại về "culture and leadership, not technology".

Quy mô: hồ sơ điều tra lý lịch của 21,5 triệu người; dấu vân tay của 5,6 triệu người, con số OPM nâng từ khoảng 1,1 triệu ngày 23/9/2015 (U.S. Office of Personnel Management, 2015); và một vụ riêng với 4,2 triệu hồ sơ nhân sự. Báo cáo viết giá trị tình báo của dữ liệu bị lấy "cannot be overstated, nor will it ever be fully known".

OPM khớp với nhiều mã của codebook nhất. Số thẻ tín dụng bị lộ thì cấp thẻ mới; hồ sơ lý lịch an ninh và dấu vân tay thì không có cách nào "cấp lại".

Mã: T1, T4, T5, M1, M3 (P). M2 để trống vì chưa có bằng chứng về ngân sách.

### 3.4. Yahoo (2013 và 2014, công bố 2016–2017)

Yahoo có hai vụ riêng. Vụ tháng 8/2013 được công bố ngày 14/12/2016 với hơn 1 tỷ tài khoản; ngày 3/10/2017, Yahoo (khi đó thuộc Oath, công ty con của Verizon) xác định tất cả khoảng 3 tỷ tài khoản tồn tại năm 2013 đều bị ảnh hưởng (Yahoo/Oath, 2017). Vụ 2014 được DOJ truy tố ngày 15/3/2017: hai sĩ quan FSB của Nga và hai đồng phạm lấy bản sao User Database khoảng tháng 11–12/2014, rồi dùng dữ liệu đó để tự tạo ("mint") cookie xác thực và vào ít nhất 6.500 tài khoản (U.S. Attorney's Office, Northern District of California, 2017).

Với Yahoo, hậu quả tài chính được ghi chép rõ hơn chi tiết kỹ thuật. Verizon giảm giá mua mảng kinh doanh của Yahoo $350 triệu, còn khoảng $4,48 tỷ (Verizon Communications Inc., 2017). SEC phạt Altaba (tên mới của phần còn lại của Yahoo) $35 triệu vì không công bố breach cho nhà đầu tư (U.S. Securities and Exchange Commission, 2018). Năm 2016 là năm công bố, không phải năm xảy ra. Khoảng cách ba năm đó chính là lý do của khoản phạt: doanh nghiệp niêm yết còn phải chịu trách nhiệm với nhà đầu tư khi chậm công bố breach.

Mã: T1 (P, giả mạo cookie ở vụ 2014, xảy ra sau khi đã lấy được database); M3 (P, khâu công bố thông tin). Vector ban đầu của cả hai vụ chưa có nguồn sơ cấp.

### 3.5. Equifax (2017)

Báo cáo của Uỷ ban Giám sát Hạ viện (Majority Staff, 12/2018) dựng lại dòng thời gian (U.S. House Committee on Oversight and Government Reform, 2018). Lỗ hổng Apache Struts CVE-2017-5638 được công bố ngày 7/3/2017; cảnh báo nội bộ yêu cầu vá trong 48 giờ, nhưng hệ thống ACIS không được vá. Tấn công bắt đầu 13/5/2017 và kéo dài 76 ngày. Kẻ tấn công tìm thấy một file chứa credential không mã hoá, nhờ đó đi ra ngoài môi trường ACIS. Thiết bị giám sát lưu lượng của ACIS đã không hoạt động 19 tháng vì chứng chỉ hết hạn. Báo cáo kết luận vụ breach "entirely preventable". GAO tóm tắt bốn yếu tố theo điều tra của chính Equifax: nhận diện, phát hiện, phân đoạn truy cập cơ sở dữ liệu và quản trị dữ liệu (U.S. Government Accountability Office [GAO], 2018).

Quy mô lệch nhau theo nguồn: báo cáo Hạ viện ghi 148 triệu, FTC dùng khoảng 147 triệu, GAO ghi ít nhất 145,5 triệu. Con số thay đổi vì Equifax công bố ban đầu 143 triệu rồi điều chỉnh dần, nên viết "khoảng 147–148 triệu" là an toàn. Ngày 22/7/2019, Equifax dàn xếp với FTC, Consumer Financial Protection Bureau (CFPB) và 50 bang, vùng lãnh thổ với số tiền ít nhất $575 triệu, có thể tới $700 triệu (FTC, 2019).

Equifax là ví dụ rõ nhất cho khoảng cách giữa biết và làm. Bản vá có sẵn, cảnh báo nội bộ đã phát, thiết bị giám sát đã có. Không khâu nào được làm tới nơi.

Mã: T3, T5, M3 (P).

### 3.6. Capital One (2019)

Theo thông cáo ngày 29/7/2019, vụ breach ảnh hưởng khoảng 100 triệu người ở Mỹ và 6 triệu ở Canada; dữ liệu bị lộ gồm khoảng 140.000 SSN, 80.000 số tài khoản ngân hàng liên kết và khoảng 1 triệu số bảo hiểm xã hội Canada (SIN); chi phí dự kiến $100–150 triệu trong năm 2019 (Capital One Financial Corp., 2019). DOJ mô tả kẻ tấn công dùng công cụ tự viết để dò tài khoản cloud Amazon Web Services cấu hình sai, rồi tải dữ liệu của hơn 30 tổ chức, trong đó có Capital One (U.S. Attorney's Office, Western District of Washington, 2022).

Ngày 6/8/2020, OCC phạt ngân hàng $80 triệu vì không thiết lập quy trình đánh giá rủi ro hiệu quả trước khi chuyển phần lớn hạ tầng IT lên public cloud (Office of the Comptroller of the Currency, 2020). Kẻ tấn công bị bồi thẩm đoàn kết tội tháng 6/2022 với bảy tội danh liên bang; ngày 4/10/2022 bị tuyên án bằng thời gian đã giam (time served) và 5 năm quản chế có giám sát vị trí và máy tính. Văn phòng công tố tuyên bố "very disappointed" với bản án (U.S. Attorney's Office, Western District of Washington, 2022).

Ngân hàng không bị phạt vì dùng cloud. Lý do là họ lên cloud trước khi có quy trình đánh giá rủi ro tương xứng. Cấu hình sai là lỗi của một nhóm; không có quy trình để phát hiện nó là lỗi của cả tổ chức.

Mã: T6 (P, cấu hình sai), M3 (P). Kẻ tấn công không phải nhân viên Capital One, nên không gán insider.

### 3.7. SolarWinds (2020)

CISA phát hành advisory AA20-352A ngày 17/12/2020 và sửa lần cuối ngày 15/4/2021: hoạt động xâm nhập bắt đầu muộn nhất từ tháng 3/2020, và bản sửa quy trách nhiệm cho SVR, cơ quan tình báo đối ngoại của Nga (Cybersecurity and Infrastructure Security Agency, 2021). Form 8-K của SolarWinds ngày 14/12/2020 cho biết khoảng 33.000 khách hàng Orion được thông báo, dưới 18.000 có thể đã cài bản chứa mã độc; 8-K ngày 7/5/2021 ước tính dưới 100 khách hàng thực sự bị khai thác qua SUNBURST (SolarWinds Corporation, 2020, 2021).

Phản ứng chính sách là Executive Order 14028 ký ngày 12/5/2021 (Exec. Order No. 14028, 2021). Section 4 giao xây dựng hướng dẫn bảo mật chuỗi cung ứng phần mềm, trong đó có việc nhà cung cấp cung cấp software bill of materials (SBOM) cho bên mua (Sec. 4(e)(vii)); NTIA công bố các thành phần tối thiểu của SBOM (Sec. 4(f)); Sec. 10(j) định nghĩa SBOM và ví nó như nhãn thành phần trên bao bì thực phẩm. Sec. 3(d) yêu cầu cơ quan liên bang áp dụng MFA và mã hoá dữ liệu trong 180 ngày. Sắc lệnh không trực tiếp buộc mọi phần mềm mua về phải có SBOM.

Ở Target, một nhà thầu nhỏ dẫn tới một nạn nhân. SolarWinds đi theo chiều ngược lại: xâm nhập một nhà cung cấp để có chỗ đứng trong hàng nghìn tổ chức cùng lúc, qua một bản cập nhật chính thức đã bị cài mã độc. Peisert et al. (2021) tập hợp góc nhìn của nhiều nhà nghiên cứu về vụ này.

Mã: T4, T2 (P). Mã quản lý của các nạn nhân để trống vì thiếu nguồn.

### 3.8. Colonial Pipeline (2021)

Trong phiên điều trần của Uỷ ban An ninh Nội địa Thượng viện ngày 8/6/2021, CEO Joseph Blount khai rằng kẻ tấn công vào qua một legacy VPN profile không còn dùng, chỉ có single-factor authentication; ông nói mật khẩu không đơn giản và cách nó bị lộ vẫn đang được Mandiant điều tra (U.S. Senate Committee on Homeland Security and Governmental Affairs, 2021). Một thượng nghị sĩ trong phiên nêu Colonial cung cấp 45% nhiên liệu cho Bờ Đông.

Colonial báo FBI đã trả khoảng 75 bitcoin. Ngày 7/6/2021 DOJ thu giữ 63,7 bitcoin, trị giá khoảng $2,3 triệu tại thời điểm thu giữ, từ nhóm DarkSide (U.S. Department of Justice, 2021).

Thông cáo không nêu giá trị USD của khoản tiền chuộc. Nguồn sơ cấp cũng chưa trả lời mật khẩu VPN lộ bằng cách nào. Điều đã rõ là một tài khoản không còn ai dùng vẫn mở được cửa vào mạng, và cửa đó chỉ có một lớp khoá.

Mã: T1, T2 (P); M3 (P, tài khoản VPN cũ chưa bị vô hiệu hoá).

Sơ đồ dưới tóm tắt chuỗi từ đường vào tới hậu quả của ba vụ rõ nhất, theo nguồn ở các mục 3.1, 3.5 và 3.8.

```mermaid
flowchart TB
  subgraph A["Target 2013"]
    A1["Credential nhà thầu điện lạnh"] --> A2["Vào mạng nội bộ, không có 2FA cho nhà cung cấp"]
    A2 --> A3["Malware trên hệ thống thanh toán"]
    A3 --> A4["Cảnh báo không được xử lý"]
    A4 --> A5["~40 triệu thẻ"]
  end
  subgraph B["Equifax 2017"]
    B1["CVE-2017-5638 chưa vá"] --> B2["Vào hệ thống ACIS từ 13/5/2017"]
    B2 --> B3["File credential không mã hoá"]
    B3 --> B4["Giám sát đã tắt 19 tháng nên không phát hiện"]
    B4 --> B5["~147–148 triệu người"]
  end
  subgraph C["Colonial 2021"]
    C1["Mật khẩu của VPN cũ"] --> C2["Chỉ một yếu tố xác thực"]
    C2 --> C3["Ransomware"]
    C3 --> C4["~75 BTC tiền chuộc"]
  end
```
*Hình 1. Đường xâm nhập của ba vụ: vector ban đầu → điểm thất bại → hậu quả.*

## 4. Ma trận so sánh và pattern xuyên case

**Bảng 3.** Ma trận mã hoá

| Vụ | T1 | T2 | T3 | T4 | T5 | T6 | M1 | M2 | M3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Target | P | P |  | P |  |  |  |  | P |
| JPMorgan Chase | S |  |  |  |  |  |  |  |  |
| OPM | P |  |  | P | P |  | P |  | P |
| Yahoo | P |  |  |  |  |  |  |  | P |
| Equifax |  |  | P |  | P |  |  |  | P |
| Capital One |  |  |  |  |  | P |  |  | P |
| SolarWinds |  | P |  | P |  |  |  |  |  |
| Colonial | P | P |  |  |  |  |  |  | P |

![Ma trận mã hoá nguyên nhân gốc](/vault-assets/bv-01-cybersecurity-primer-1-652f3836.webp)
*Hình 2. Ma trận mã hoá nguyên nhân gốc. Dữ liệu: Bảng 3.*

Đếm theo cột, lỗi thực thi (M3) có bằng chứng sơ cấp ở 6 trong 8 vụ. Credential bị chiếm hoặc lạm dụng (T1) đứng thứ hai với 4 vụ (5 nếu tính JPMorgan Chase với nguồn thứ cấp). Riêng Yahoo, T1 là bước sau (giả mạo cookie), không phải đường vào ban đầu. Malware (T2) và bên thứ ba (T4) mỗi mã 3 vụ; dữ liệu không mã hoá (T5) 2 vụ; lỗ hổng chưa vá (T3), cấu hình sai (T6) và không ưu tiên (M1) mỗi mã 1 vụ; M2 không có vụ nào. Đây là đếm trong mẫu, không phải tỉ lệ trong quần thể breach.

Từ ma trận có thể thấy ba pattern. Thứ nhất, credential đi cùng bên thứ ba. Target và OPM bị vào bằng credential của nhà thầu, Colonial bằng một tài khoản VPN hợp lệ chỉ có mật khẩu; ở bước đầu, kẻ tấn công không cần tới lỗ hổng kỹ thuật phức tạp. Thứ hai, bản vá và cấu hình: Equifax và Capital One hỏng ở khâu vận hành thường ngày. Thứ ba, thực thi nổi bật hơn hẳn ưu tiên và đầu tư. Cảnh báo không được xử lý ở Target, yêu cầu MFA của OMB chưa thực hiện ở OPM, thiết bị giám sát chết 19 tháng ở Equifax. SolarWinds là ngoại lệ một phần (đối thủ cấp quốc gia), nhưng vector vẫn là bên thứ ba.

Khung mã hoá cũng có chỗ yếu: không có mã riêng cho kiểm kê tài sản và tài khoản (VPN cũ của Colonial), cho cấu hình sai trên cloud (phải gộp vào T6), hay cho nghĩa vụ công bố (Yahoo). Ô M2 trống không có nghĩa các tổ chức đã đầu tư đủ; văn bản điều tra hiếm khi công bố ngân sách an ninh, nên M2 là mã khó quan sát nhất.

Vì sao lỗi quản lý lặp lại? Anderson và Moore (2006) chỉ ra incentive lệch: bên quyết định đầu tư an ninh thường không phải bên chịu thiệt khi breach xảy ra, như người có hồ sơ ở Equifax không tự chọn Equifax. Gordon và Loeb (2002) mô hình hoá mức đầu tư tối ưu và cho thấy, với các lớp hàm xác suất bị tấn công mà họ xét, mức đó không vượt quá khoảng 37% (1/e) tổn thất kỳ vọng; không phải rủi ro nào cũng đáng loại bỏ bằng mọi giá.

## 5. Đối chiếu với bằng chứng thực nghiệm: tần suất, chi phí và đuôi dày

### 5.1. Kích thước breach có đuôi dày

Edwards, Hofmeyr và Forrest (2016) dùng mô hình Bayesian trên một bộ dữ liệu breach công khai: kích thước breach theo phân phối log-normal, số breach theo ngày theo negative binomial. Họ không thấy xu hướng tăng về kích thước hay tần suất trong thập kỷ khảo sát; các "đợt tăng" gây chú ý giải thích được bằng đuôi dày. Wheatley, Maillart và Sornette (2016), với dữ liệu 2000–2015, lại thấy phân phối Pareto cắt cụt (truncated Pareto) có số mũ đuôi giảm từ 0,57 năm 2007 xuống 0,37 năm 2015, tức đuôi dày thêm. Maillart và Sornette (2010) trước đó ghi nhận đuôi power-law ổn định với b ≈ 0,7. Các nhóm cùng thấy đuôi rất dày, nhưng chưa thống nhất về xu hướng theo thời gian. Câu hỏi đó còn mở.

### 5.2. Chi phí: điển hình khác trung bình

Romanosky (2016) phân tích hơn 12.000 sự kiện an ninh mạng: chi phí của một sự cố điển hình dưới $200.000, khoảng 0,4% doanh thu năm của công ty. Eling và Wirfs (2019) dùng lý thuyết giá trị cực trị để tách rủi ro thường ngày khỏi rủi ro cực đoan.

Báo cáo ngành cho con số lớn hơn nhiều. Báo cáo năm 2025 của IBM, do Ponemon Institute thực hiện, khảo sát 600 tổ chức bị breach từ 3/2024 đến 2/2025: chi phí trung bình toàn cầu $4,44 triệu, ở Mỹ $10,22 triệu (IBM, 2025). Hai con số không mâu thuẫn. Một bên là mức điển hình trên mọi sự cố, bên kia là trung bình trên mẫu breach đã xác nhận, bị vài vụ khổng lồ kéo lên.

Verizon Data Breach Investigations Report (DBIR) 2025 phân tích hơn 22.000 sự cố, trong đó 12.195 breach đã xác nhận: lạm dụng credential (22%) và khai thác lỗ hổng (20%) dẫn đầu các vector ban đầu; breach có bên thứ ba tăng gấp đôi lên 30%; ransomware có mặt trong 44% breach (Verizon, 2025). Bản tóm tắt DBIR 2026 cho thấy khai thác lỗ hổng vươn lên vector ban đầu phổ biến nhất (31%), lạm dụng credential giảm còn 13%, breach có bên thứ ba lên 48% và ransomware 48% (Verizon, 2026). Mẫu của DBIR không ngẫu nhiên và định nghĩa có thể đổi giữa các năm, nên so hai năm chỉ nên đọc như xu hướng. Dù vậy, cả hai năm đều cho thấy đúng ba vector của tám case: credential, lỗ hổng và bên thứ ba.

**Bảng 4.** Năm nghiên cứu định lượng về kích thước và chi phí breach

| Nghiên cứu | Dữ liệu | Phương pháp | Phát hiện chính |
| --- | --- | --- | --- |
| Maillart & Sornette (2010) | sự kiện lộ danh tính | phân tích đuôi | đuôi power-law ổn định, b ≈ 0,7 |
| Edwards et al. (2016) | breach công khai, ~một thập kỷ | Bayesian GLM | kích thước log-normal, tần suất negative binomial, không có xu hướng tăng |
| Wheatley et al. (2016) | breach 2000–2015 | truncated Pareto | số mũ đuôi 0,57 (2007) → 0,37 (2015), đuôi dày hơn |
| Romanosky (2016) | hơn 12.000 sự kiện cyber | chi phí và nguyên nhân sự cố | chi phí điển hình < $200.000, ~0,4% doanh thu |
| Eling & Wirfs (2019) | sự kiện tổn thất do rủi ro cyber | extreme value theory (peaks-over-threshold) | tách rủi ro thường ngày và cực đoan; hành vi con người là nguồn chính |

### 5.3. Đọc thống kê đúng

Với phân phối đuôi dày, trung bình là thước đo dễ gây hiểu lầm. Trung vị và percentile vững hơn trước giá trị ngoại lai (Bruce & Bruce, 2017), và một vài quan sát cực lớn đủ kéo trung bình xa khỏi mức thường gặp (Wheelan, 2013). Hình 3 minh hoạ bằng dữ liệu mô phỏng (xem thêm [bài về thống kê mô tả](/blog/data-exploration-using-descriptive-statistics/)).

![Dữ liệu mô phỏng: 10.000 sự kiện từ phân phối log-normal (σ = 2, tham số minh hoạ, không phải dữ liệu breach thật)](/vault-assets/bv-01-cybersecurity-primer-2-9886cad9.webp)
*Hình 3. Dữ liệu mô phỏng: 10.000 sự kiện từ phân phối log-normal (σ = 2, tham số minh hoạ, không phải dữ liệu breach thật). Trung vị ≈ 10.401 bản ghi, trung bình ≈ 71.331; 1% sự kiện lớn nhất chiếm ≈ 37% tổng số bản ghi.*

```python
import numpy as np
import pandas as pd

# Ma trận mã hoá ở Bảng 3: P = bằng chứng sơ cấp, S = chỉ nguồn thứ cấp, "" = chưa đủ bằng chứng
codes = ["T1", "T2", "T3", "T4", "T5", "T6", "M1", "M2", "M3"]
m = pd.DataFrame({
    "Target":         ["P", "P", "",  "P", "",  "",  "",  "", "P"],
    "JPMorgan Chase": ["S", "",  "",  "",  "",  "",  "",  "", ""],
    "OPM":            ["P", "",  "",  "P", "P", "",  "P", "", "P"],
    "Yahoo":          ["P", "",  "",  "",  "",  "",  "",  "", "P"],
    "Equifax":        ["",  "",  "P", "",  "P", "",  "",  "", "P"],
    "Capital One":    ["",  "",  "",  "",  "",  "P", "",  "", "P"],
    "SolarWinds":     ["",  "P", "",  "P", "",  "",  "",  "", ""],
    "Colonial":       ["P", "P", "",  "",  "",  "",  "",  "", "P"],
}, index=codes).T

summary = pd.DataFrame({
    "chi_so_cap": (m == "P").sum(),   # chỉ tính ô có bằng chứng sơ cấp
    "ke_ca_thu_cap": (m != "").sum(),  # tính cả ô chỉ có nguồn thứ cấp
})
print(summary.sort_values("chi_so_cap", ascending=False))

# Đuôi dày: 10.000 "sự kiện" MÔ PHỎNG từ log-normal (tham số minh hoạ, không phải dữ liệu thật)
rng = np.random.default_rng(2026)
x = rng.lognormal(mean=np.log(10_000), sigma=2.0, size=10_000)
top1 = np.sort(x)[::-1][:100].sum() / x.sum()
print(f"trung vị {np.median(x):,.0f} | trung bình {x.mean():,.0f} | "
      f"P99 {np.percentile(x, 99):,.0f} | 1% lớn nhất chiếm {top1:.0%} tổng")
```

Mega-breach là các điểm ở đuôi. Chúng cho biết cơ chế có thể xảy ra, không cho biết xác suất. Việc "có lỗi X" đi cùng "bị breach" trong mẫu case cũng không phải bằng chứng nhân quả (Wheelan, 2013; → [suy luận nhân quả](/blog/causal-inference/)).

## 6. Từ mega-breach đến AI: dự đoán lỗ hổng

Mục này là suy luận theo phép tương tự, không phải bằng chứng về breach AI đã xảy ra (các vụ thực tế được bàn ở bài về breach trên và bằng AI). Nếu tám vụ đi qua một tập nhỏ nguyên nhân gốc, thì trong hệ thống AI agent các nguyên nhân đó sẽ hiện ra ở đâu?

**Bảng 5.** Ánh xạ nguyên nhân cổ điển sang bề mặt AI

| Mã và vụ minh hoạ | Bề mặt tương ứng trong hệ thống AI | Kiểm soát gợi ý | Nguồn |
| --- | --- | --- | --- |
| T4 bên thứ ba (Target, OPM, SolarWinds) | model weights, dataset, thư viện ML, tool và server bên thứ ba mà agent gọi | AI-BOM; quản lý rủi ro chuỗi cung ứng | Bennet et al., 2025; Boyens et al., 2022; Souppaya et al., 2022 |
| T1 credential, thiếu MFA (Target, OPM, Colonial) | agent cầm token, bị điều khiển qua indirect prompt injection | quyền tối thiểu; tách dữ liệu không tin cậy; người duyệt hành động rủi ro cao | Greshake et al., 2023; Beurer-Kellner et al., 2025 |
| T3 lỗ hổng chưa vá (Equifax) | framework, runtime của agent, thư viện ML | kiểm kê phiên bản, vá theo hạn | Verizon, 2026; Vassilev et al., 2025 |
| T5 không mã hoá (OPM, Equifax) | log prompt, vector store, file cấu hình chứa API key | mã hoá khi lưu; không để secret dạng rõ | Exec. Order No. 14028, 2021 |
| T2 ransomware (Colonial) | dữ liệu huấn luyện, vector store, cấu hình agent | sao lưu tách khỏi mạng chính, thử khôi phục | Oz et al., 2022 |
| M3 thực thi (6/8 vụ) | không rõ ai sở hữu agent, ai duyệt quyền, ai đọc log | chức năng Govern | National Institute of Standards and Technology, 2024; Tabassi, 2023 |

### 6.1. Chuỗi cung ứng: từ SBOM đến AI-BOM

Trong hệ thống AI, bên thứ ba nhiều hơn hẳn: model tải từ kho công khai, dataset do người khác gán nhãn, thư viện ML mã nguồn mở, các tool và server mà agent được phép gọi. Tấn công chuỗi cung ứng mã nguồn mở đã được phân loại kỹ, từ chèn mã độc vào gói phổ biến tới đặt tên gói gần giống (Ohm et al., 2020; Ladisa et al., 2023). SBOM giúp biết phần mềm gồm thành phần nào, dù việc áp dụng còn nhiều khó khăn về công cụ và chất lượng dữ liệu (Xia et al., 2023; Stalnaker et al., 2024). Bản mở rộng cho AI là AI bill of materials (AI-BOM): SPDX 3.0 đã có profile cho AI và dataset (Bennet et al., 2025), và cộng đồng đang xây dựng chuẩn AI-BOM mở (Rajbahadur et al., 2025). Phần quy định được bàn tiếp ở bài về quản trị và quy định AI.

### 6.2. Credential và MFA: khi kẻ tấn công không cần mật khẩu

MFA là kiểm soát đúng cho bài toán credential: trong dữ liệu của Google, thách thức đăng nhập dựa trên thiết bị chặn hơn 94% số lần chiếm tài khoản bắt nguồn từ phishing (Doerfler et al., 2019), và 7–25% mật khẩu bị lộ khớp với tài khoản Google của nạn nhân (Thomas et al., 2017). Với AI agent, bài toán đổi chỗ. Agent đã đăng nhập sẵn và đang cầm token. Kẻ tấn công chỉ cần đặt chỉ dẫn vào dữ liệu mà agent sẽ đọc (một trang web, một email, một tài liệu) để agent tự dùng quyền của nó; Greshake et al. (2023) gọi đây là indirect prompt injection và minh hoạ trên các ứng dụng tích hợp mô hình ngôn ngữ lớn thực tế. MFA bảo vệ lúc con người đăng nhập, không kiểm tra từng hành động của agent sau đó. Các design pattern được đề xuất tách phần xử lý dữ liệu không đáng tin khỏi phần có quyền hành động (Beurer-Kellner et al., 2025); hành động rủi ro cao như chuyển tiền, gửi dữ liệu ra ngoài hay xoá vẫn cần người duyệt (→ rủi ro của agentic AI).

### 6.3. Bản vá và quản trị

Bài học Equifax áp dụng nguyên vẹn cho framework và runtime của agent, khi khai thác lỗ hổng đang dẫn đầu các vector ban đầu (Verizon, 2026). Hệ thống AI còn có các kiểu tấn công riêng như đầu độc dữ liệu, trích xuất model hay prompt injection, được NIST hệ thống hoá (Vassilev et al., 2025).

Phiên bản AI của mã M3 là agent được triển khai mà không ai sở hữu, không ai rà quyền, không ai đọc log. Cybersecurity Framework 2.0 thêm chức năng Govern (National Institute of Standards and Technology, 2024), và AI Risk Management Framework đặt Govern làm chức năng xuyên suốt bên cạnh Map, Measure, Manage (Tabassi, 2023). Trong khảo sát của IBM năm 2025, 13% tổ chức báo cáo breach liên quan tới model hoặc ứng dụng AI, và 97% trong số đó thiếu kiểm soát truy cập phù hợp cho AI (IBM, 2025). Đây là số tự báo cáo trên mẫu không ngẫu nhiên, nên chỉ là tín hiệu.

## 7. Hạn chế và kết luận

Trong mẫu tám vụ, nguyên nhân gốc tập trung vào một nhóm nhỏ lỗi vệ sinh an ninh, và lỗi thực thi có mặt ở hầu hết các vụ được điều tra công khai đầy đủ. Kết luận đó có giới hạn: mẫu nhỏ và chọn vì nổi tiếng, nguồn gần như toàn bộ từ Mỹ, ba báo cáo Quốc hội do Majority Staff soạn, một người mã hoá, vector ban đầu của Yahoo và JPMorgan Chase còn thiếu nguồn sơ cấp. Bài không nói có MFA thì không bị breach. Điều nói được là thiếu MFA là điểm chung của nhiều vụ trong mẫu, và trong dữ liệu độc lập, MFA dựa trên thiết bị chặn phần lớn các vụ chiếm tài khoản từ phishing (Doerfler et al., 2019). Bài cũng không dự báo AI agent sẽ bị khai thác theo đúng các đường đã mô tả, chỉ cho thấy các đường đó đã có sẵn. Việc làm được ngay là trả lời năm câu hỏi dưới đây trước khi cấp quyền cho agent.

<div class="callout callout-note">
<p class="callout-title">Checklist 5 câu hỏi trước khi cho AI agent quyền truy cập</p>

1. Agent dùng những model, thư viện, tool và server bên thứ ba nào, và danh sách đó (AI-BOM) có được cập nhật khi thay đổi không?
2. Agent cầm credential nào, phạm vi quyền có hẹp nhất có thể không, token có hết hạn và thu hồi được không?
3. Dữ liệu không đáng tin (web, email, file người ngoài gửi) có được tách khỏi phần có quyền hành động không?
4. Hành động nào bắt buộc có người duyệt, và ai đọc log hành động của agent?
5. Ai sở hữu agent, ai rà lại quyền và tắt agent hoặc tài khoản không còn dùng?

</div>

### Câu hỏi thường gặp

**SolarWinds có làm 18.000 tổ chức bị hack?** Không. Dưới 18.000 khách hàng có thể đã cài bản Orion chứa mã độc; dưới 100 bị khai thác thực sự (SolarWinds Corporation, 2020, 2021).

**MFA có bảo vệ được AI agent không?** MFA bảo vệ bước con người đăng nhập. Agent bị điều khiển qua prompt injection dùng chính phiên đăng nhập hợp lệ của nó, nên cần thêm kiểm soát kiến trúc và người duyệt hành động rủi ro cao (Greshake et al., 2023; Beurer-Kellner et al., 2025).

## Tài liệu tham khảo

Anderson, R., & Moore, T. (2006). The economics of information security. *Science, 314*(5799), 610–613. https://doi.org/10.1126/science.1130992

Bennet, K., Rajbahadur, G. K., Suriyawongkul, A., & Stewart, K. (2025). *Implementing AI bill of materials (AI BOM) with SPDX 3.0: A comprehensive guide to creating AI and dataset bill of materials* (arXiv:2504.16743) [Preprint]. arXiv. https://arxiv.org/abs/2504.16743

Beurer-Kellner, L., Buesser, B., Creţu, A.-M., Debenedetti, E., Dobos, D., Fabian, D., Fischer, M., Froelicher, D., Grosse, K., Naeff, D., Ozoani, E., Paverd, A., Tramèr, F., & Volhejn, V. (2025). *Design patterns for securing LLM agents against prompt injections* (arXiv:2506.08837) [Preprint]. arXiv. https://arxiv.org/abs/2506.08837

Boyens, J., Smith, A., Bartol, N., Winkler, K., Holbrook, A., & Fallon, M. (2022). *Cybersecurity supply chain risk management for systems and organizations* (NIST SP 800-161r1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-161r1

Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists*. O'Reilly Media.

Cal. Civ. Code § 1798.82 (2022). https://law.justia.com/codes/california/2022/code-civ/division-3/part-4/title-1-81/section-1798-82/

Capital One Financial Corp. (2019, July 29). *Capital One announces data security incident* [Press release; Exhibit 99.1 to Form 8-K]. https://www.sec.gov/Archives/edgar/data/927628/000092762819000262/exhibit991-pressrelease72919.htm

Cybersecurity and Infrastructure Security Agency. (2021). *Advanced persistent threat compromise of government agencies, critical infrastructure, and private sector organizations* (Alert AA20-352A; original release December 17, 2020; revised April 15, 2021). https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a

Daswani, N., & Elbayadi, M. (2021). *Big breaches: Cybersecurity lessons for everyone*. Apress. https://doi.org/10.1007/978-1-4842-6655-7

Doerfler, P., Thomas, K., Marincenko, M., Ranieri, J., Jiang, Y., Moscicki, A., & McCoy, D. (2019). Evaluating login challenges as a defense against account takeover. In *The World Wide Web Conference* (pp. 372–382). ACM. https://doi.org/10.1145/3308558.3313481

Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1), 3–14. https://doi.org/10.1093/cybsec/tyw003

Eling, M., & Wirfs, J. (2019). What are the actual costs of cyber risk events? *European Journal of Operational Research, 272*(3), 1109–1119. https://doi.org/10.1016/j.ejor.2018.07.021

Exec. Order No. 14028, 86 Fed. Reg. 26633 (May 17, 2021). https://www.govinfo.gov/content/pkg/FR-2021-05-17/html/2021-10460.htm

Federal Trade Commission. (2006, February 23). *CardSystems Solutions settles FTC charges* [Press release]. http://web.archive.org/web/2009/http://www.ftc.gov/opa/2006/02/cardsystems_r.shtm

Federal Trade Commission. (2019, July 22). *Equifax to pay $575 million as part of settlement with FTC, CFPB, and states related to 2017 data breach* [Press release]. https://www.ftc.gov/news-events/news/press-releases/2019/07/equifax-pay-575-million-part-settlement-ftc-cfpb-states-related-2017-data-breach

Gordon, L. A., & Loeb, M. P. (2002). The economics of information security investment. *ACM Transactions on Information and System Security, 5*(4), 438–457. https://doi.org/10.1145/581271.581274

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). ACM. https://doi.org/10.1145/3605764.3623985

IBM. (2025, July 30). *IBM report: 13% of organizations reported breaches of AI models or applications, 97% of which reported lacking proper AI access controls* [Press release]. https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls

JPMorgan Chase & Co. (2014, October 2). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/19617/000119312514362173/d799478d8k.htm

Ladisa, P., Plate, H., Martinez, M., & Barais, O. (2023). SoK: Taxonomy of attacks on open-source software supply chains. In *2023 IEEE Symposium on Security and Privacy (SP)* (pp. 1509–1526). IEEE. https://doi.org/10.1109/SP46215.2023.10179304

Maillart, T., & Sornette, D. (2010). Heavy-tailed distribution of cyber-risks. *The European Physical Journal B, 75*(3), 357–364. https://doi.org/10.1140/epjb/e2010-00120-8

National Institute of Standards and Technology. (2024). *The NIST Cybersecurity Framework (CSF) 2.0* (NIST CSWP 29). https://doi.org/10.6028/NIST.CSWP.29

Office of the Comptroller of the Currency. (2020, August 6). *OCC assesses $80 million civil money penalty against Capital One* (News Release 2020-101). https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html

Ohm, M., Plate, H., Sykosch, A., & Meier, M. (2020). Backstabber's knife collection: A review of open source software supply chain attacks. In *Detection of Intrusions and Malware, and Vulnerability Assessment (DIMVA 2020)* (pp. 23–43). Springer. https://doi.org/10.1007/978-3-030-52683-2_2

Oz, H., Aris, A., Levi, A., & Uluagac, A. S. (2022). A survey on ransomware: Evolution, taxonomy, and defense solutions. *ACM Computing Surveys, 54*(11s), 1–37. https://doi.org/10.1145/3514229

Peisert, S., Schneier, B., Okhravi, H., Massacci, F., Benzel, T., Landwehr, C., Mannan, M., Mirkovic, J., Prakash, A., & Michael, J. B. (2021). Perspectives on the SolarWinds incident. *IEEE Security & Privacy, 19*(2), 7–13. https://doi.org/10.1109/MSEC.2021.3051235

Rajbahadur, G. K., Gallaba, K., Rashno, E., Suriyawongkul, A., Bennet, K., Stewart, K., & Hassan, A. E. (2025). *Building an open AIBOM standard in the wild* (arXiv:2510.07070) [Preprint]. arXiv. https://arxiv.org/abs/2510.07070

Romanosky, S. (2016). Examining the costs and causes of cyber incidents. *Journal of Cybersecurity, 2*(2), 121–135. https://doi.org/10.1093/cybsec/tyw001

SolarWinds Corporation. (2020, December 14). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1739942/000162828020017451/swi-20201214.htm

SolarWinds Corporation. (2021, May 7). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1739942/000173994221000076/swi-20210507.htm

Souppaya, M., Scarfone, K., & Dodson, D. (2022). *Secure Software Development Framework (SSDF) version 1.1* (NIST SP 800-218). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-218

Stalnaker, T., Wintersgill, N., Chaparro, O., Di Penta, M., German, D. M., & Poshyvanyk, D. (2024). BOMs away! Inside the minds of stakeholders: A comprehensive study of bills of materials for software systems. In *Proceedings of the IEEE/ACM 46th International Conference on Software Engineering* (pp. 1–13). ACM. https://doi.org/10.1145/3597503.3623347

Tabassi, E. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1

Target Corporation. (2014, January 10). *Target provides update on data breach and financial performance* [Press release]. https://corporate.target.com/press/release/2014/01/target-provides-update-on-data-breach-and-financial-performance

Target Corporation. (2015, March 13). *Form 10-K for the fiscal year ended January 31, 2015*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/27419/000002741915000012/tgt-20150131x10k.htm

Thomas, K., Li, F., Zand, A., Barrett, J., Ranieri, J., Invernizzi, L., Markov, Y., Comanescu, O., Eranti, V., Moscicki, A., Margolis, D., Paxson, V., & Bursztein, E. (2017). Data breaches, phishing, or malware? Understanding the risks of stolen credentials. In *Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security* (pp. 1421–1434). ACM. https://doi.org/10.1145/3133956.3134067

U.S. Attorney's Office, Northern District of California. (2017, March 15). *U.S. charges Russian FSB officers and their criminal conspirators for hacking Yahoo and millions of email accounts* [Press release]. https://www.justice.gov/usao-ndca/pr/us-charges-russian-fsb-officers-and-their-criminal-conspirators-hacking-yahoo-and

U.S. Attorney's Office, Western District of Washington. (2022, October 4). *Former hacker sentenced for stealing computer power to mine cryptocurrency and stealing the personal information of more than 100 million people* [Press release]. https://www.justice.gov/usao-wdwa/pr/former-hacker-sentenced-stealing-computer-power-mine-cryptocurrency-and-stealing

U.S. Department of Justice, Office of Public Affairs. (2021, June 7). *Department of Justice seizes $2.3 million in cryptocurrency paid to the ransomware extortionists DarkSide* [Press release]. https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside

U.S. Government Accountability Office. (2018, August 30). *Data protection: Actions taken by Equifax and federal agencies in response to the 2017 breach* (GAO-18-559). https://www.gao.gov/products/gao-18-559

U.S. House Committee on Oversight and Government Reform, Majority Staff. (2016, September 7). *The OPM data breach: How the government jeopardized our national security for more than a generation*. https://oversight.house.gov/wp-content/uploads/2016/09/The-OPM-Data-Breach-How-the-Government-Jeopardized-Our-National-Security-for-More-than-a-Generation.pdf

U.S. House Committee on Oversight and Government Reform, Majority Staff. (2018, December). *The Equifax data breach*. https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf

U.S. Office of Personnel Management. (2015, September 23). *Statement by OPM Press Secretary Sam Schumach on background investigations incident*. http://web.archive.org/web/20150925082506/https://www.opm.gov/news/releases/2015/09/cyber-statement-923/

U.S. Securities and Exchange Commission. (2018, April 24). *Altaba, formerly known as Yahoo!, charged with failing to disclose massive cybersecurity breach; agrees to pay $35 million* (Press Release 2018-71). https://www.sec.gov/newsroom/press-releases/2018-71

U.S. Senate Committee on Commerce, Science, and Transportation, Majority Staff. (2014, March 26). *A "kill chain" analysis of the 2013 Target data breach*. https://www.commerce.senate.gov/services/files/24d3c229-4f2f-405d-b8db-a3a67f183883

U.S. Senate Committee on Homeland Security and Governmental Affairs. (2021, June 8). *Threats to critical infrastructure: Examining the Colonial Pipeline cyberattack* (S. Hrg. 117-429). https://www.govinfo.gov/content/pkg/CHRG-117shrg46569/html/CHRG-117shrg46569.htm

Vassilev, A., Oprea, A., Fordyce, A., Anderson, H., Davies, X., & Hamin, M. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-2e2025

Verizon. (2025, April 23). *2025 Data Breach Investigations Report* [Press release]. https://www.verizon.com/about/news/2025-data-breach-investigations-report

Verizon. (2026). *2026 Data Breach Investigations Report: Executive summary*. https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf

Verizon Communications Inc. (2017, February 21). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/732712/000119312517049434/d331353d8k.htm

Wheatley, S., Maillart, T., & Sornette, D. (2016). The extreme risk of personal data breaches and the erosion of privacy. *The European Physical Journal B, 89*(1), Article 7. https://doi.org/10.1140/epjb/e2015-60754-4

Wheelan, C. (2013). *Naked statistics: Stripping the dread from the data*. W. W. Norton & Company.

Xia, B., Bi, T., Xing, Z., Lu, Q., & Zhu, L. (2023). An empirical study on software bill of materials: Where we stand and the road ahead. In *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE)* (pp. 2630–2642). IEEE. https://doi.org/10.1109/ICSE48619.2023.00219

Yahoo/Oath. (2017, October 3). *Yahoo provides notice to additional users affected by previously disclosed 2013 data theft* [Press release; Exhibit 99.1 to Verizon Communications Inc. Form 8-K]. https://www.sec.gov/Archives/edgar/data/732712/000073271217000003/a2017_10x3xoathxexhibitx991.htm
