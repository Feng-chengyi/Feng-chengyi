<p align="center">
  <img src="assets/banner.svg" alt="冯程羿 Feng — 现已开源" width="100%" />
</p>

计算机科学与技术本科（广东工业大学，2026 届），正在从开发转向 **AI 产品经理**。我不把自己限定在某个技术栈上，而是持续跟进前沿 AI 技术——从大模型应用、Agent 工作流到 AI 效果评估，关注的是怎么把新能力做成**可信、可验证、能落地**的产品。

| 2 段实习 | 3 个代表项目 | 2 个已合并的外部 PR |
| :---: | :---: | :---: |
| 银行支付系统 · 企业 AI 知识库 | 产品设计 · 前端工具 · 桌面应用 | 发现问题 → 报告 → 修复 → PR，持续进行中 |

## 产品案例

### [PayKnow AI 知付助手](https://github.com/Feng-chengyi/payknow-ai) — 企业 AI 知识库助手

- **问题**：银行支付运营的知识散落在文档与经验里，人工查询慢；直接上大模型问答，又面临答错没人兜底的信任问题。
- **判断**：AI 助手的关键不是「能答」，而是「知道自己什么时候不该答」——用置信分流决定直接回答还是转人工，用引用溯源和效果评估让每一次回答可验证。
- **结果**：形成完整的产品设计与开源实践：场景拆解、置信分流与人工接管机制、评估体系与迭代路线图，全部在仓库中留痕推进。

### [MyResume](https://github.com/Feng-chengyi/MyResume) — 纯前端在线简历工具

- **问题**：简历工具要么收费、要么要注册上传个人信息，改一版简历的成本被工具本身放大。
- **判断**：简历制作应该是零门槛、零数据上交的——纯前端实现，数据只留在本地浏览器。
- **结果**：6 套模板、实时预览、一键导出 PDF，已上线可直接使用：[myresume12138.netlify.app](https://myresume12138.netlify.app/)

### [Fantacy Todo List](https://github.com/Feng-chengyi/fantacy-todo-list) — Windows 桌面日历待办

- **问题**：待办工具越做越重，打开成本高、还要忍受广告和数据收集，反而降低了记录意愿。
- **判断**：桌面端待办应该轻、快、安静——本地数据、无广告、无遥测，再用一只 2D 桌宠陪伴降低打开的心理成本。
- **结果**：Windows 桌面日历待办应用，内置 2D 桌宠陪伴，数据完全本地化。

## 开源日志

> 由 GitHub Actions 每日自动同步（我作为作者的外部仓库 PR 状态），报告的 issue 与评论参与手动保留。

<!-- OSS-LOG:START -->
| 日期 | 仓库 & PR/Issue | 状态 | 贡献 |
| --- | --- | --- | --- |
| 2026-12-13 | [vibrantlabsai/ragas PR #3243](https://github.com/vibrantlabsai/ragas/pull/3243) | 🔍 Review 中 | 修复 RankingMetric.get_correlation 长度不等静默截断，补长度/非空校验与测试 |
| 2026-12-13 | [vibrantlabsai/ragas issue #3242](https://github.com/vibrantlabsai/ragas/issues/3242) | 已报告 | 自行审计发现并报告 RankingMetric.get_correlation 静默截断、可能报出假满分 |
| 2026-12-13 | [vibrantlabsai/ragas PR #3226](https://github.com/vibrantlabsai/ragas/pull/3226) | 评论参与 | 补充 MSELoss 双空列表边界（除零 / 静默返回 0.0），获 PR 作者认可 |
| 2026-12-13 | [wasp-lang/open-saas PR #792](https://github.com/wasp-lang/open-saas/pull/792) | 🔍 Review 中 | 新增 Styling & Theming 文档（Tailwind、cn()、暗色模式、字体） |
| 2026-08-25 | [Hisn00w/ASu-skills PR #78](https://github.com/Hisn00w/ASu-skills/pull/78) | ✅ 已合并 | feat: 新增 TraeWork 插件打包与安装支持 |
| 2025-02-03 | [firstcontributions/first-contributions PR #93878](https://github.com/firstcontributions/first-contributions/pull/93878) | ✅ 已合并 | Update Contributors.md |
<!-- OSS-LOG:END -->

## 技术背景

| 方向 | 内容 |
| --- | --- |
| 后端开发 | Java / Spring Boot / MyBatis / MySQL / Redis / Docker |
| AI 应用 | 大模型应用开发 / Agent 工作流 / 检索与知识工程 / AI 效果评估 |
| 产品能力 | 需求拆解 / 业务规则设计 / 异常与兜底 / 指标体系 |

## 正在寻找

**AI 产品经理 / B 端产品助理**方向的机会，偏好粤港澳大湾区。欢迎交流 AI 产品、Agent 应用与效果评估——尤其是「怎么让 AI 产品值得信任」这个问题。
