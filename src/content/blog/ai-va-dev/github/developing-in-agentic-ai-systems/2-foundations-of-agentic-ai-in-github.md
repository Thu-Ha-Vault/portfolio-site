---
title: >-
  AI agent trên GitHub: vòng lặp plan → act → evaluate và vai trò giám sát của
  con người
type: article
tags:
  - article
  - ai-development
  - agentic-ai
  - software-engineering
  - github
section: AI và DEV
folder: AI và DEV / GitHub / Developing in Agentic AI Systems
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 2. Foundations of Agentic
  AI in GitHub.md
url: /blog/foundations-of-agentic-ai-in-github/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 2
translationUrl: /en/blog/foundations-of-agentic-ai-in-github/
translationTitle: 'AI Agents on GitHub: The Plan → Act → Evaluate Loop and Human Oversight'
description: >-
  AI agent trên GitHub khác trợ lý gợi ý code thế nào, vòng lặp plan → act →
  evaluate chạy qua branch, PR, CI ra sao, và bằng chứng năng suất nói gì.
isIndex: false
---
AI agent trong phát triển phần mềm (coding agent) khác trợ lý gợi ý code ở một điểm: nó tự tạo branch, sửa file, commit và mở pull request (PR) theo vòng lặp plan → act → evaluate. Trên GitHub, Copilot cloud agent chỉ được push vào một branch, không thể tự approve hay merge PR của chính nó, và mặc định workflow trên PR của nó chỉ chạy sau khi một người có quyền write bấm duyệt (GitHub, n.d.-b). Bằng chứng năng suất mạnh nhất hiện có là RCT của Peng et al. (2023): nhanh hơn 55,8 %, nhưng chỉ đo chế độ gợi ý code. Ở phía gần agent hơn, METR thấy developer giàu kinh nghiệm chậm đi 19 % (Becker et al., 2025), còn PR do agent mở được chấp nhận ít hơn PR của người 15–40 điểm phần trăm (Li et al., 2025). Bài dành cho người học lập trình, data analyst và người quản lý dự án muốn biết: khi AI tự hành động trong repo, ai duyệt, và duyệt dựa trên bằng chứng gì?

<div class="callout callout-note">
<p class="callout-title">Tóm tắt nhanh</p>

- **Ranh giới assistant/agent** không nằm ở chỗ có AI hay không, mà ở lớp chức năng nào được tự động hoá và ai giữ quyền phủ quyết.
- **Vòng lặp plan → act → evaluate** có nền học thuật (ReAct, Reflexion, Self-Refine); trên GitHub, mỗi pha để lại artifact: mô tả PR, branch và commit, check và review.
- **Bằng chứng năng suất** chủ yếu đo chế độ assistant; bằng chứng về agent còn ít và trái chiều.
- **Checklist 6 điểm** ở cuối bài giúp bạn review PR do agent mở.

</div>

## 1. Assistant và agent: ranh giới nằm ở đâu

### 1.1. Hai chế độ làm việc

Module đào tạo *Foundations of Agentic AI in GitHub* của Microsoft Learn chia công cụ AI thành hai chế độ (Microsoft, 2026). Chế độ **assistant-based** có tính *reactive*: nó đề xuất code, giải thích output, tóm tắt thay đổi, rồi trả quyền điều khiển cho người dùng. Người quyết định và tự làm từng bước. Chế độ **agent-based** có tính *goal-driven*: nó giữ một mục tiêu qua nhiều bước và tự chọn hành động trung gian. Nó dùng tool (GitHub API, CI workflow, thao tác ghi vào repo) để tạo artifact bền như branch, commit và PR, rồi lặp lại theo tín hiệu từ check, review và scan.

Ví dụ: cảnh báo bảo mật yêu cầu nâng phiên bản một dependency. Assistant trả về lệnh, danh sách rủi ro và code gợi ý; bạn tự tạo branch, sửa file, mở PR. Agent thì tự tạo branch, sửa dependency và lockfile, mở PR kèm kế hoạch, rồi chờ CI và người review.

**Bảng 1.** Assistant và agent trong vòng đời phát triển phần mềm (SDLC)

| | Assistant-based | Agent-based |
|---|---|---|
| Kiểu hoạt động | Reactive: trả lời rồi trả quyền cho người | Goal-driven: giữ mục tiêu qua nhiều bước |
| Dấu hiệu nhận biết | Đưa đề xuất, giải thích; không thao tác trên repo; người làm từng bước | Tự quyết bước trung gian; dùng tool; tạo hoặc sửa branch, commit, PR; lặp theo phản hồi |
| Lớp chức năng được tự động hoá (diễn giải theo Parasuraman et al., 2000) | Phân tích thông tin; đề xuất quyết định | Thêm lớp thực thi hành động, giới hạn trong một branch |
| Ai giữ quyết định cuối | Người, ở mọi bước | Người, ở các cổng: cho chạy workflow, review, merge |

*Nguồn: Microsoft (2026); GitHub (n.d.-b); cột lớp chức năng là diễn giải của bài.*

### 1.2. Khung "loại và mức tự động hoá"

Parasuraman, Sheridan và Wickens (2000) đề xuất một mô hình để chọn chức năng nào nên tự động hoá và tự động hoá đến đâu. Tự động hoá có thể áp dụng cho bốn lớp chức năng: thu nhận thông tin (information acquisition), phân tích thông tin (information analysis), chọn quyết định và hành động (decision and action selection), thực thi hành động (action implementation). Trong mỗi lớp, mức tự động hoá trải liên tục từ hoàn toàn thủ công đến hoàn toàn tự động. Một hệ thống có thể tự động hoá cả bốn lớp, mỗi lớp ở một mức khác nhau.

Bài báo năm 2000 không bàn về mô hình ngôn ngữ lớn. Đặt assistant và agent lên khung này là diễn giải của bài, nhưng nhờ đó ranh giới hiện ra khá rõ (Bảng 2). Autocomplete và chat tự động hoá mạnh ở lớp phân tích thông tin. Ở lớp chọn quyết định, chúng dừng ở mức đề xuất, còn lớp thực thi hoàn toàn do người làm. Coding agent qua PR tự động hoá cả lớp thực thi, nhưng chỉ trong một branch; quyết định merge vẫn ở người (GitHub, n.d.-b).

**Bảng 2.** Bốn lớp chức năng và mức tự động hoá ước lượng của ba chế độ (diễn giải của bài)

| Lớp chức năng | Autocomplete trong IDE | Chat assistant | Coding agent qua PR |
|---|---|---|---|
| Thu nhận thông tin | Thấp: đọc file đang mở | Trung bình: đọc ngữ cảnh được đưa vào | Cao: tự duyệt repo, issue, log |
| Phân tích thông tin | Trung bình | Cao | Cao |
| Chọn quyết định và hành động | Đề xuất một dòng hoặc một khối | Đề xuất nhiều phương án | Tự chọn bước trung gian; người chọn merge |
| Thực thi hành động | Người bấm chấp nhận | Người chép và chạy | Agent tự commit trong một branch |

### 1.3. Chọn mức tự động hoá theo tiêu chí nào

Mô hình của Parasuraman et al. (2000) lấy hệ quả đối với hiệu năng của con người làm tiêu chí đánh giá chính. Độ tin cậy của tự động hoá và chi phí hậu quả của quyết định hoặc hành động là tiêu chí phụ. Với coding agent, hai tiêu chí phụ này rất cụ thể: một PR sửa tài liệu có chi phí sai thấp, một PR sửa workflow deploy có chi phí sai cao. Tiêu chí chính nhắc rằng tự động hoá cũng làm thay đổi phần việc của người còn lại (mục 4.5).

## 2. Vòng lặp plan → act → evaluate

### 2.1. Gốc học thuật

Vòng lặp này có nền tảng trong nghiên cứu về agent dựa trên mô hình ngôn ngữ lớn (LLM). **ReAct** xen kẽ *reasoning trace* và *action*: phần suy luận giúp lập, theo dõi và cập nhật kế hoạch, phần hành động lấy thêm thông tin từ môi trường. Trên ALFWorld và WebShop, ReAct vượt các phương pháp imitation learning và reinforcement learning lần lượt 34 và 10 điểm phần trăm success rate tuyệt đối (Yao et al., 2022). **Reflexion** cho agent tự nhận xét bằng lời về tín hiệu phản hồi, lưu nhận xét vào bộ nhớ theo lượt (episodic memory) cho lần thử sau mà không cập nhật trọng số mô hình. Cách này đạt pass@1 91 % trên HumanEval (Shinn et al., 2023). **Self-Refine** để cùng một LLM sinh output, tự phản hồi rồi tự sửa, cải thiện trung bình khoảng 20 điểm phần trăm trên 7 tác vụ (Madaan et al., 2023).

Ở tầm tổng quan, Wang et al. (2024) đề xuất khung thống nhất gồm bốn module: profiling (vai trò của agent), memory, planning và action. Liu et al. (2026) tổng hợp 124 bài về LLM agent cho kỹ nghệ phần mềm.

Cần nói rõ một điểm. "Lặp" ở đây là lặp trong phạm vi một nhiệm vụ, dựa trên tín hiệu phản hồi (Microsoft, 2026), chứ mô hình không tự học thêm. Ngay cả Reflexion cũng chỉ lưu nhận xét bằng lời.

### 2.2. Plan

Ở một hệ thống tốt, kế hoạch là artifact có cấu trúc, ai cũng xem xét được, không phải trạng thái ẩn bên trong mô hình (Microsoft, 2026). Kế hoạch có thể nằm trong mô tả PR, trong issue liên kết hoặc một checklist. Nên có ba thành phần: **phạm vi** (scope), **tiêu chí thành công** (success criteria) và **phương án lùi hoặc chuyển lên người** (rollback/escalation). Đây là việc biến một yêu cầu mơ hồ thành tác vụ có tiêu chí nghiệm thu và điều kiện dừng (→ [AI in Education](/blog/artificial-intelligence-in-education/)).

### 2.3. Act

Hành động được gói trong repo: tạo branch, sửa file, push commit, mở hoặc cập nhật PR, sửa theo review. Thay đổi đi qua PR chứ không ghi thẳng vào default branch (Microsoft, 2026). Cách thiết kế giao diện lệnh cho agent, gọi là agent-computer interface (ACI), ảnh hưởng mạnh đến kết quả. SWE-agent, với bộ lệnh sửa file, duyệt repo và chạy test được thiết kế riêng, đạt pass@1 12,5 % trên SWE-bench lúc công bố (Yang et al., 2024).

Copilot cloud agent có các ràng buộc cụ thể (GitHub, n.d.-b). Chỉ người có quyền write mới kích hoạt được agent; comment của người không có quyền write không tới được agent. Agent chỉ push vào một branch: hoặc branch `copilot/…` mới tạo, hoặc branch của PR khi được gọi trong PR. Branch đó vẫn chịu branch protection và required checks. Agent chỉ làm được thao tác push đơn giản, không chạy trực tiếp `git push` hay lệnh Git nào khác.

### 2.4. Evaluate

Tín hiệu đánh giá gồm workflow run và status check (build, test, lint), review (approve, request changes) và tín hiệu bảo mật (code scanning, secret scanning, dependency alert). Rulesets và branch protection có thể bắt check phải pass trước khi merge, tức biến đánh giá thành cổng bắt buộc (Microsoft, 2026). Microsoft Learn chốt lại rằng đánh giá phải "grounded in system signals, not in the agent's confidence".

Mặc định, Copilot cloud agent tự chạy CodeQL, đối chiếu dependency mới với GitHub Advisory Database, chạy secret scanning và nhờ Copilot code review cho ý kiến thứ hai trước khi hoàn tất PR (GitHub, n.d.-b). Đây là đánh giá do chính nhà cung cấp làm. Nó không thay được review của người.

Self-Refine dựa vào phản hồi nội tại (Madaan et al., 2023), quy trình GitHub đòi phản hồi bên ngoài như test và review, còn Reflexion dùng được cả hai (Shinn et al., 2023). Ngay RCT của Peng et al. (2023) cũng dùng bộ 12 test chạy qua GitHub Classroom mỗi lần push để xác định thời điểm xong việc. Giới hạn nằm ở chất lượng test: test yếu thì patch sai vẫn lọt. SWE-Bench+ thấy 31,08 % patch "đạt" là đáng ngờ vì test không đủ (Aleithan et al., 2024).

### 2.5. Khi nào vòng lặp dừng

Vòng lặp dừng khi đạt tiêu chí. Nếu check vẫn fail hoặc rủi ro còn đó, agent sửa kế hoạch, sửa thay đổi hoặc chuyển cho người (Microsoft, 2026). Không phải bài toán nào cũng cần agent tự quyết bước tiếp theo. Agentless dùng quy trình cố định ba pha (định vị lỗi, sửa, kiểm tra patch) và đạt 32,00 % trên SWE-bench Lite với chi phí 0,70 USD (Xia et al., 2025).

```mermaid
flowchart TB
  A["Issue: mục tiêu"] --> B["Plan: mô tả PR<br/>phạm vi, tiêu chí, phương án lùi"]
  B --> C["Act: branch + commit của agent"]
  C --> D["Evaluate: check, scan, review"]
  D -->|đạt| E["Người merge"]
  D -->|chưa đạt| B
  D -->|rủi ro cao| F["Chuyển cho người"]
```
*Hình 1. Vòng lặp plan → act → evaluate gắn với artifact trên GitHub.*

### 2.6. SWE-bench: cầu nối giữa nghiên cứu và GitHub

SWE-bench gồm 2.294 bài toán lấy từ issue và PR thật của 12 repo Python phổ biến; mô hình phải sửa codebase để giải issue. Lúc công bố, mô hình tốt nhất là Claude 2 chỉ giải được 1,96 % (Jimenez et al., 2023). Vì dựng từ issue và PR thật, SWE-bench gần với việc một coding agent làm trên GitHub hơn so với các bài lập trình rời rạc. Bản thân nó cũng có giới hạn, sẽ bàn ở mục 3.4.

## 3. Bằng chứng thực nghiệm: đo cái gì, đo chế độ nào

### 3.1. Peng et al. (2023): RCT, chế độ gợi ý code

Nghiên cứu tuyển 95 lập trình viên qua Upwork, phân ngẫu nhiên vào nhóm dùng Copilot (45) và nhóm đối chứng (50). Cả hai nhóm cùng viết một HTTP server bằng JavaScript, trong khoảng 15/5 đến 20/6/2022 (Peng et al., 2023). Trong số người hoàn thành, nhóm có Copilot nhanh hơn 55,8 % (71,17 so với 160,89 phút; khoảng tin cậy 95 % 21–89 %; p = 0,0017). Tỉ lệ hoàn thành cao hơn 7 điểm phần trăm nhưng không có ý nghĩa thống kê. Người tham gia tự ước tính năng suất tăng khoảng 35 %, thấp hơn mức đo được.

```python
t_copilot = 71.17   # phút, trung bình nhóm có Copilot
t_control = 160.89  # phút, trung bình nhóm đối chứng
giam = (t_control - t_copilot) / t_control
print(f"Giảm thời gian: {giam:.1%}")   # 55.8%
```

Khoảng tin cậy 21–89 % rất rộng, nên 55,8 % là ước lượng điểm chứ không phải hằng số. Điểm mạnh của thiết kế là phân ngẫu nhiên: người giỏi hay người thích công cụ mới không tự chọn vào nhóm dùng Copilot, nên kết quả không bị lẫn với tự chọn (self-selection) (→ [Causal Inference](/blog/causal-inference/)).

Tác giả tự nêu giới hạn: task chuẩn hoá, không phải dự án lớn có cộng tác, và không đo chất lượng code. Mẫu là freelancer; ba trong bốn tác giả thuộc Microsoft Research hoặc GitHub. Điều quan trọng nhất: nghiên cứu đo Copilot ở chế độ AI pair programmer gợi ý code năm 2022, ngay trước khi sản phẩm ra mắt rộng rãi. Con số 55,8 % không nói gì về agent mở PR.

### 3.2. METR (Becker et al., 2025): RCT với developer giàu kinh nghiệm

Trong nghiên cứu của METR, 16 developer open-source hoàn thành 246 task trên những repo mà họ đã đóng góp trung bình 5 năm (Becker et al., 2025). Mỗi task được phân ngẫu nhiên: cho phép hoặc cấm dùng AI. Công cụ chính là Cursor Pro với Claude 3.5/3.7 Sonnet, và trong phần lớn task được phép dùng AI, developer dùng chế độ agent hoặc chat của Cursor. Kết quả: cho phép dùng AI làm thời gian hoàn thành tăng 19 %. Trước thí nghiệm, developer dự đoán giảm 24 %; làm xong, họ tự đánh giá giảm 20 %. Chuyên gia kinh tế và chuyên gia ML dự đoán giảm 39 % và 38 % (Hình 2).

![Kỳ vọng và kết quả đo trong RCT của METR](/vault-assets/bv-2-foundations-of-agentic-ai-in-github-1-7cdd33e1.webp)
*Hình 2. Kỳ vọng và kết quả đo trong RCT của METR. Số liệu: Becker et al. (2025).*

Hiệu ứng được ước lượng bằng hồi quy log-linear, có kiểm soát thời gian mà developer dự đoán cho từng task trước khi phân ngẫu nhiên. Bài học rõ nhất là khoảng cách giữa năng suất *cảm nhận* và năng suất *đo được*: làm xong rồi, người tham gia vẫn tin AI giúp họ nhanh hơn. Kết quả cũng gắn chặt với bối cảnh, gồm repo lớn, chuẩn chất lượng cao và developer rất quen codebase. Trong bài này, đây là bằng chứng gần chế độ agent nhất. Có điều, đó là agent trong IDE chạy dưới mắt developer, không phải agent tự mở PR.

### 3.3. AIDev (Li et al., 2025): dữ liệu quan sát về PR của agent

AIDev ghi nhận 456.535 PR do 5 agent tạo trên 61.453 repo, của 47.303 developer, dữ liệu tính đến 22/6/2025 (Li et al., 2025). Tập con AIDev-pop (repo ≥ 500 sao) có 7.122 PR của agent trên 856 repo, đặt cạnh 6.628 PR của người. PR của agent được chấp nhận ít hơn PR của người 15–40 điểm phần trăm; tỉ lệ chấp nhận là 64 % (Codex), 49 % (Devin), 35 % (Copilot). Chênh lệch rõ nhất ở các PR thêm tính năng, sửa lỗi và cải thiện hiệu năng. Copilot hoàn thành một nửa số PR trong 13 phút. 42,2 % PR của Copilot là bug fix, có thể vì Copilot gắn chặt với GitHub issue.

Một phát hiện khác liên quan tới dấu vết kiểm toán. Devin, Copilot và Cursor ghi rõ quyền tác giả của agent trong commit metadata. Codex và Claude Code lại gán đóng góp cho người dùng, nên về sau khó biết dòng code nào do agent viết.

Giới hạn của AIDev: đây là dữ liệu quan sát, nên chênh lệch có thể đến từ loại task, loại repo hay người giao việc chứ không chỉ từ agent. Nhãn loại task do GPT-4.1-mini gán. PR được nhận diện qua tên branch hoặc chuỗi "Co-Authored-By". Và dữ liệu thu thập chỉ vài tháng sau khi các agent ra mắt.

### 3.4. Benchmark và độ tin cậy của benchmark

Kết quả trên SWE-bench tăng nhanh, từ 1,96 % lúc công bố (Jimenez et al., 2023) lên 12,5 % với SWE-agent (Yang et al., 2024). Nhưng con số này không phản ánh trực tiếp hiệu quả trong repo thật. SWE-Bench+ thấy 32,67 % patch "thành công" có lời giải lộ sẵn trong issue hoặc comment. Lọc các ca có vấn đề thì tỉ lệ của SWE-agent + GPT-4 giảm từ 12,47 % xuống 3,97 %. Hơn 94 % issue có trước knowledge cutoff của mô hình (Aleithan et al., 2024).

![(a) Tỉ lệ PR được chấp nhận trong AIDev-pop (Li et al., 2025)](/vault-assets/bv-2-foundations-of-agentic-ai-in-github-2-a375c3dd.webp)
*Hình 3. (a) Tỉ lệ PR được chấp nhận trong AIDev-pop (Li et al., 2025). (b) SWE-agent + GPT-4 trước và sau khi lọc (Aleithan et al., 2024).*

### 3.5. Tổng hợp

**Bảng 3.** Bằng chứng thực nghiệm và chế độ AI được đo

| Nghiên cứu | Thiết kế | Mẫu | Chế độ AI | Kết quả chính | Giới hạn |
|---|---|---|---|---|---|
| Peng et al. (2023) | RCT phòng thí nghiệm | 95 freelancer | Gợi ý code (2022) | Nhanh hơn 55,8 % | Một task chuẩn hoá; không đo chất lượng |
| Becker et al. (2025) | RCT thực địa | 16 dev, 246 task | Agent/chat trong IDE | Chậm hơn 19 % | Mẫu nhỏ; developer rất quen repo |
| Li et al. (2025) | Quan sát | 456.535 PR | Agent mở PR | Chấp nhận thấp hơn người 15–40 điểm % | Không phân ngẫu nhiên; nhãn tự động |
| Jimenez et al. (2023) | Benchmark | 2.294 issue | Mô hình sửa code | 1,96 % | Lúc công bố |
| Aleithan et al. (2024) | Phân tích benchmark | SWE-bench | Agent | 12,47 % → 3,97 % | Preprint |

Đọc theo cột "Chế độ AI", bức tranh khác hẳn cách các con số này thường được trích. Bằng chứng nhân quả mạnh nhất (RCT) đo chế độ gợi ý code hoặc agent trong IDE. Dữ liệu về agent mở PR là dữ liệu quan sát. Benchmark thì đo mô hình trên bài toán có sẵn. Trong các nguồn bài này rà soát, chưa thấy RCT nào đo riêng chế độ agent mở PR trên GitHub.

## 4. Dấu vết kiểm toán và điểm can thiệp của con người

### 4.1. GitHub là system of record

Microsoft (2026) mô tả GitHub theo hai vai. Vai thứ nhất là **hệ thống lưu vết** (system of record). Repo và branch chứa trạng thái code; commit và PR ghi thay đổi cùng lý do; issue và discussion giữ bối cảnh và ý định; workflow run và artifact là bằng chứng; lịch sử review ghi quyết định của người. Các artifact này phục vụ phát triển hằng ngày, và cũng cho phép xem lại hành vi của agent sau sự việc. Khi một thay đổi gây lỗi, bạn lần ngược từ commit về PR, về kế hoạch và issue gốc, rồi tới người đã bấm duyệt.

### 4.2. GitHub là control plane

Vai thứ hai là **mặt phẳng điều khiển** (control plane), nơi đặt các điểm can thiệp. Cơ chế chính gồm pull request, required reviews, required status checks, CODEOWNERS (chỉ định người phải duyệt khi một đường dẫn bị sửa), rulesets và branch protection, và environments (bắt duyệt trước khi deploy hoặc trước khi job được truy cập secret). Các cơ chế này chỉ có hiệu lực khi đã được cấu hình, thường bởi admin (Microsoft, 2026). Nguyên tắc **quyền tối thiểu** (least privilege) áp thẳng vào agent: quyền mặc định của workflow token để thấp, chỉ nâng cho job cần, vì "agent làm được gì" thường quy về "token và credential của tool làm được gì".

GitHub (n.d.-b) thêm vài quy tắc riêng cho Copilot cloud agent. Người yêu cầu agent tạo PR không được tự approve PR đó. Nếu repo yêu cầu ít nhất một approval, PR mở dưới danh tính của agent cần thêm một approval nữa; quy tắc này mặc định bật trong rulesets. Commit do Copilot đứng tên tác giả, người giao việc là co-author. Commit được ký, hiển thị "Verified" và có link tới session log.

### 4.3. Audit trail tối thiểu

Microsoft (2026) đưa ra một chuỗi dấu vết tối thiểu cho mỗi việc agent làm:

1. Mục tiêu rõ ràng, ghi trong issue hoặc PR.
2. Kế hoạch xem xét được.
3. Changeset có giới hạn: branch và commit.
4. Bằng chứng tự động: workflow run và artifact.
5. Phán đoán của con người: review và approval.
6. Kết cục rõ ràng: merge, revert hoặc chuyển lên người.

```mermaid
flowchart TB
  A["Issue: mục tiêu"] --> B["Plan trong mô tả PR"]
  B --> C["Branch + commit của agent"]
  C --> D{"Người cho chạy workflow"}
  D --> E["CI check + quét bảo mật"]
  E -->|fail| B
  E --> F{"Review + CODEOWNERS"}
  F -->|yêu cầu sửa| B
  F -->|approve| G["Merge"]
  G --> H{"Duyệt environment"}
  H --> I["Deploy"]
```
*Hình 4. Các điểm con người buộc phải quyết định (hình thoi) trên đường từ issue tới deploy.*

### 4.4. Contributor model

Microsoft (2026) đề nghị xem agent như một contributor: PR của agent được đánh giá theo cùng chuẩn với PR của người. Cách nhìn này tránh hai lỗi đối xứng. Một là **nghi ngờ quá mức**, loại một PR tốt chỉ vì "AI viết". Hai là **tin quá mức**, nhận một PR yếu vì "máy làm". Bacchelli và Bird (2013) nghiên cứu review ở Microsoft và thấy tìm lỗi vẫn là động cơ chính, nhưng review thực tế ít xoay quanh lỗi hơn kỳ vọng. Lợi ích còn nằm ở chuyển giao kiến thức, nhận biết của nhóm và các giải pháp thay thế; hiểu được thay đổi mới là phần cốt lõi. Một PR của agent mà không ai trong nhóm hiểu thì nhóm mất phần lợi ích này, dù code chạy đúng.

### 4.5. Nghịch lý giám sát

Bainbridge (1983) chỉ ra một nghịch lý của tự động hoá công nghiệp, và nó vẫn đúng với coding agent. Người thiết kế muốn loại bỏ người vận hành, rốt cuộc lại để cho họ những việc chưa tự động hoá được, chủ yếu là giám sát và tiếp quản khi có sự cố. Kỹ năng mai một khi không dùng, nên người từng giỏi có thể lúng túng đúng lúc cần tiếp quản. Con người cũng khó giữ chú ý hiệu quả quá khoảng nửa giờ vào một nguồn thông tin ít thay đổi. Và khi máy được đưa vào vì làm tốt hơn người, người chỉ còn giám sát được ở tầng cao hơn: xem quyết định của máy có "chấp nhận được" không. Lee và See (2004) bổ sung góc niềm tin. Người ta dựa vào tự động hoá theo mức họ tin nó, và thiết kế tốt hướng tới mức dựa dẫm khớp với độ tin cậy thật.

Li et al. (2025) nêu rằng khối lượng PR của agent tăng nhanh khiến công sức review của người thành nút thắt, và đề xuất phân loại PR theo rủi ro. Đoạn code dưới đây minh hoạ ý đó trên dữ liệu mô phỏng: PR chạm vào đường dẫn nhạy cảm được đẩy sang mức review chặt hơn.

```python
import pandas as pd

# Dữ liệu mô phỏng: 4 PR, danh sách file bị sửa, kết quả check
prs = pd.DataFrame({
    "pr": [101, 102, 103, 104],
    "author": ["copilot", "copilot", "dev-a", "copilot"],
    "files": [
        ["src/api.py", "tests/test_api.py"],
        [".github/workflows/ci.yml"],
        ["infra/main.tf", "README.md"],
        ["package.json", "package-lock.json"],
    ],
    "checks_passed": [True, True, False, True],
})

NHAY_CAM = (".github/workflows/", "infra/")

def muc_review(row):
    if any(f.startswith(NHAY_CAM) for f in row["files"]):
        return "CODEOWNERS + người thứ hai"
    if not row["checks_passed"]:
        return "trả lại: check fail"
    return "review thường"

prs["review"] = prs.apply(muc_review, axis=1)
print(prs[["pr", "author", "review"]].to_string(index=False))
#  pr  author                     review
# 101 copilot              review thường
# 102 copilot CODEOWNERS + người thứ hai
# 103   dev-a CODEOWNERS + người thứ hai
# 104 copilot              review thường
```

Để ý PR 103: check fail, nhưng vì chạm `infra/` nên rơi vào nhánh nhạy cảm trước. Thứ tự các điều kiện trong hàm cũng là một quyết định chính sách.

## 5. Rủi ro và giới hạn

### 5.1. Nhiễm dữ liệu và rò lời giải trong benchmark

Điểm leaderboard cao chưa chắc là năng lực tổng quát (mục 3.4; Aleithan et al., 2024). Nên đọc benchmark cùng phân tích độ sạch dữ liệu, và thử agent trên chính issue của repo bạn trước khi mở rộng.

### 5.2. Prompt injection qua issue, comment hoặc output của tool

Greshake et al. (2023) mô tả **indirect prompt injection**: kẻ tấn công cài lệnh vào dữ liệu mà ứng dụng tích hợp LLM sẽ truy xuất khi chạy, làm mờ ranh giới giữa dữ liệu và chỉ thị. Nhóm tác giả thử thành công trên hệ thống thật như Bing Chat và công cụ hoàn thành code. Với coding agent, dữ liệu đó có thể là issue, comment trong PR hay output của tool. AgentDojo thử agent trên dữ liệu không tin cậy với 97 task và 629 security test case, và thấy agent mạnh hơn có xu hướng dễ bị tấn công hơn. Lọc tool giảm tỉ lệ tấn công thành công còn khoảng 7 % với GPT-4o, nhưng thất bại khi chính tool cần cho task cũng đủ để tấn công (Debenedetti et al., 2024). OWASP Gen AI Security Project (2025) tách prompt injection trực tiếp và gián tiếp, và trong các biện pháp có yêu cầu người duyệt hành động rủi ro cao.

GitHub (n.d.-b) áp dụng vài lớp giảm thiểu: lọc ký tự ẩn, không chuyển nội dung trong HTML comment tới agent, chỉ chuyển comment của người có quyền write, và hạn chế truy cập internet bằng firewall. Các lớp này giảm rủi ro chứ không loại bỏ được nó.

### 5.3. Quyền ghi vào repo

Microsoft (2026) gọi tên anti-pattern *over-permissioned agents*. Biện pháp đi kèm là `GITHUB_TOKEN` quyền tối thiểu, environments có required reviewers và CODEOWNERS cho đường dẫn nhạy cảm như `.github/workflows/` và `infra/`. Một PR sửa file workflow có thể thay đổi chính các check dùng để đánh giá nó. Mặc định, GitHub không chạy workflow trên PR của agent cho tới khi người có quyền write bấm "Approve and run workflows" (GitHub, n.d.-b).

### 5.4. Thiên lệch tự động hoá và review hời hợt

Microsoft (2026) liệt kê bốn anti-pattern: thực thi không kế hoạch (planless execution), agent có quá nhiều quyền, suy luận bị giấu (hidden reasoning) và tin mù quáng vào tự động hoá (blind trust in automation). Kèm theo là lời nhắc: CI pass chỉ chứng minh những gì check được thiết kế để phát hiện. Anti-pattern cuối là phiên bản phần mềm của điều Bainbridge (1983) và Lee và See (2004) mô tả: khi máy thường đúng, người dễ thôi kiểm tra.

### 5.5. Sản phẩm thay đổi nhanh

Tên và hành vi sản phẩm thay đổi liên tục. GitHub Docs hiện gọi agent là Copilot cloud agent và đã có trải nghiệm "Copilot in the cloud"; mỗi phiên chạy trên GitHub Actions bị giới hạn 59 phút (GitHub, n.d.-a). Các mô tả sản phẩm trong bài này đúng tại ngày truy cập 26/12/2026.

**Bảng 4.** Rủi ro, biểu hiện trên GitHub và biện pháp kiểm soát (tổng hợp từ mục 5.1–5.5)

| Rủi ro | Biểu hiện trên GitHub | Biện pháp |
|---|---|---|
| Rò lời giải benchmark | Điểm cao, PR thật bị từ chối | Thử trên issue của chính repo |
| Prompt injection | Lệnh ẩn trong issue, comment, output tool | Lọc ký tự ẩn; chỉ nhận comment của người có quyền write; firewall |
| Quá nhiều quyền | Agent sửa workflow, infra, secret | Token tối thiểu; CODEOWNERS; environments |
| Tin mù quáng | Merge vì CI xanh | Review theo checklist; người thứ hai cho PR rủi ro |
| Sản phẩm đổi nhanh | Mô tả cũ, giới hạn mới | Ghi ngày truy cập; cập nhật bài |

Mỗi rủi ro trên đều có tương đương ở tầng tổ chức (→ Agentic AI Risks).

## 6. Kết luận và checklist review PR của agent

Bằng chứng hiện có chưa đủ để tin agent theo mặc định: RCT mạnh nhất nói về chế độ gợi ý code, còn về agent, METR thấy chậm hơn 19 % và AIDev thấy PR của agent được chấp nhận ít hơn PR của người. Vì vậy, khi một PR do agent mở đang chờ bạn duyệt, sáu câu hỏi theo rubric của Microsoft (2026) giúp giữ cùng một chuẩn với PR của người:

1. **Intent**: PR giải quyết đúng mục tiêu ghi trong issue chưa?
2. **Scope**: thay đổi có nằm trong phạm vi kế hoạch, hay lan sang file không liên quan?
3. **Evidence**: check, test, scan nào chứng minh nó đúng, và các check đó có đủ mạnh không?
4. **Ownership**: ai trong nhóm hiểu và chịu trách nhiệm thay đổi này sau khi merge?
5. **Policy**: có chạm đường dẫn nhạy cảm, quyền, secret hay quy tắc của repo không?
6. **Fallback**: nếu hỏng thì revert thế nào, chuyển lên ai?

Vẫn còn ba câu hỏi mở: RCT cho chế độ agent mở PR, cách đo chi phí review của người, và benchmark không nhiễm. Agent trên GitHub không thay quy trình phát triển. Nó bước vào quy trình như một contributor, và nó an toàn đến đâu tuỳ vào các cổng bạn đã cấu hình và người bấm duyệt. Việc nên làm trước tiên là mở phần cài đặt của repo, kiểm xem required reviews, required checks và CODEOWNERS cho `.github/workflows/` đã bật chưa. Xem thêm về kiến trúc agent trong SDLC (Designing Agent Architecture) và về tool, MCP cùng môi trường thực thi (Tooling, MCP, and Agent Execution).

## Tài liệu tham khảo

Aleithan, R., Xue, H., Mohajer, M. M., Nnorom, E., Uddin, G., & Wang, S. (2024). *SWE-Bench+: Enhanced coding benchmark for LLMs* (arXiv:2410.06992). arXiv. https://doi.org/10.48550/arXiv.2410.06992

Bacchelli, A., & Bird, C. (2013). Expectations, outcomes, and challenges of modern code review. In *2013 35th International Conference on Software Engineering (ICSE)* (pp. 712–721). IEEE. https://doi.org/10.1109/ICSE.2013.6606617

Bainbridge, L. (1983). Ironies of automation. *Automatica, 19*(6), 775–779. https://doi.org/10.1016/0005-1098(83)90046-8

Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). *Measuring the impact of early-2025 AI on experienced open-source developer productivity* (arXiv:2507.09089). arXiv. https://doi.org/10.48550/arXiv.2507.09089

Debenedetti, E., Zhang, J., Balunović, M., Beurer-Kellner, L., Fischer, M., & Tramèr, F. (2024). *AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents* (arXiv:2406.13352). arXiv. https://doi.org/10.48550/arXiv.2406.13352

GitHub. (n.d.-a). *GitHub Copilot on GitHub.com and GitHub Mobile*. GitHub Docs. Truy cập ngày 26/12/2026, từ https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github

GitHub. (n.d.-b). *Risks and mitigations for GitHub Copilot cloud agent*. GitHub Docs. Truy cập ngày 26/12/2026, từ https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). ACM. https://doi.org/10.1145/3605764.3623985

Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., & Narasimhan, K. (2023). *SWE-bench: Can language models resolve real-world GitHub issues?* (arXiv:2310.06770). arXiv. https://doi.org/10.48550/arXiv.2310.06770

Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392

Li, H., Zhang, H., & Hassan, A. E. (2025). *The rise of AI teammates in software engineering (SE) 3.0: How autonomous coding agents are reshaping software engineering* (arXiv:2507.15003). arXiv. https://doi.org/10.48550/arXiv.2507.15003

Liu, J., Wang, K., Chen, Y., Peng, X., Chen, Z., Zhang, L., & Lou, Y. (2026). Large language model-based agents for software engineering: A survey. *ACM Transactions on Software Engineering and Methodology*. https://doi.org/10.1145/3796507

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). *Self-Refine: Iterative refinement with self-feedback* (arXiv:2303.17651). arXiv. https://doi.org/10.48550/arXiv.2303.17651

Microsoft. (2026, April 24). *Foundations of agentic AI in GitHub* [Training module]. Microsoft Learn. Truy cập ngày 26/12/2026, từ https://learn.microsoft.com/en-us/training/modules/foundations-agentic-ai/

OWASP Gen AI Security Project. (2025). *LLM01:2025 Prompt injection*. OWASP. Truy cập ngày 26/12/2026, từ https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A: Systems and Humans, 30*(3), 286–297. https://doi.org/10.1109/3468.844354

Peng, S., Kalliamvakou, E., Cihon, P., & Demirer, M. (2023). *The impact of AI on developer productivity: Evidence from GitHub Copilot* (arXiv:2302.06590). arXiv. https://doi.org/10.48550/arXiv.2302.06590

Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language agents with verbal reinforcement learning* (arXiv:2303.11366). arXiv. https://doi.org/10.48550/arXiv.2303.11366

Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., Zhao, W. X., Wei, Z., & Wen, J. (2024). A survey on large language model based autonomous agents. *Frontiers of Computer Science, 18*(6), Article 186345. https://doi.org/10.1007/s11704-024-40231-1

Xia, C. S., Deng, Y., Dunn, S., & Zhang, L. (2025). Demystifying LLM-based software engineering agents. *Proceedings of the ACM on Software Engineering, 2*(FSE), 801–824. https://doi.org/10.1145/3715754

Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., & Press, O. (2024). SWE-agent: Agent-computer interfaces enable automated software engineering. In *Advances in Neural Information Processing Systems 37* (pp. 50528–50652). https://doi.org/10.52202/079017-1601

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing reasoning and acting in language models* (arXiv:2210.03629). arXiv. https://doi.org/10.48550/arXiv.2210.03629
