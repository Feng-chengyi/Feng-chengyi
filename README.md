<p>
  <img src="assets/banner.svg" alt="Feng — Building AI applications that ship" width="100%" />
</p>

我是 Feng，计算机本科出身，写过服务 30 多家银行的支付系统，也做过企业 AI 知识库。现在两条线一起走：**AI 应用开发**和 **AI 产品**。说到底是同一件事——把大模型接进真实业务系统，做成能演示、能评测、出了问题能讲清为什么的东西。

比起追某个具体的技术栈，我更关心 AI 产品怎么变得可信：答不上来的时候诚实说不知道，答得上来的时候拿得出处。

| 在做 | 在学 | 在找 |
| --- | --- | --- |
| AgentForge —— 一个带评测门禁和工具风控的 Agent Harness，正在搭 | Agent 编排、RAG 全链路、LLM 评测，逐日推进中 | AI 应用开发 / AI 产品机会，偏好粤港澳大湾区 |

## 做过的东西

**[PayKnow AI 知付助手](https://github.com/Feng-chengyi/payknow-ai)** —— 面向银行支付运营的企业知识库助手。
回答带引用出处、可以点开核对原文；置信度低时转人工，不硬编答案。45 条评测用例真跑全过；后端是 Spring Boot，带角色权限和审计日志，网页端可以填自己的 API 直接试。[在线试试](https://payknow-ai.netlify.app/)

**[MyResume](https://github.com/Feng-chengyi/MyResume)** —— 本地优先的在线简历工具。
不用注册，编辑和导出都在浏览器本地完成，数据不上传；分享链接是不可猜测的短链，7 天过期、可即时销毁。后来把本地版做成 AI agent skill 上架 [Agensi](https://www.agensi.io/skills/myresume-clean-local-resume-your-data-never-leaves)，定价 $4.99。[在线试试](https://myresume12138.netlify.app/)

**[Fantacy Todo List](https://github.com/Feng-chengyi/fantacy-todo-list)** —— Electron + React + TypeScript 桌面待办应用。
本地文件存储，零遥测，带一只桌宠。已发布 v3.2.0 Windows 安装包。

另外打过一场 Kaggle 提示词攻击检测，公开榜第 2 名；平时给开源项目读代码、找静默错误、提 PR——下面是日志。

## 我在意的事

**01 · 诚实比流畅重要。** AI 答不上来时说「不知道」，比编一个听起来很对的答案重要得多。低置信转人工、引用可核查，都是为这件事付的工程成本。

**02 · 评测先于功能。** 没有度量就没有迭代，只剩感觉。先有评测集，再谈优化；分数涨了也要问是真涨还是过拟合。

**03 · 好产品是删出来的。** 每多一个功能，都要有人为它付出理解成本。删不掉的，才是核心。

## 开源日志

<!-- OSS-LOG:START -->
| 日期 | 仓库 & PR/Issue | 状态 | 贡献 |
| --- | --- | --- | --- |
| 2027-01-02 | [GoogleCloudPlatform/knowledge-compiler PR #79](https://github.com/GoogleCloudPlatform/knowledge-compiler/pull/79) | 🔍 Review 中 | fix(wikiskill_eval): reject duplicate eval case ids instead of silently overwriting results |
| 2026-12-31 | [StanislavV01/pdfctx PR #34](https://github.com/StanislavV01/pdfctx/pull/34) | 🔍 Review 中 | fix(metrics): parse negative amounts written as $-1,577 |
| 2026-12-28 | [mirabase/mirabase PR #659](https://github.com/mirabase/mirabase/pull/659) | 🔍 Review 中 | fix(retrieval-policy): parse MIRABASE_RERANK_MIN_SCORE as a whole string |
| 2026-12-19 | [MayuriBarmade/OpenSOC-Toolkit PR #4](https://github.com/MayuriBarmade/OpenSOC-Toolkit/pull/4) | 🔍 Review 中 | test(ioc): expand normalization boundary tests (IPv6, mixed-case domains, malformed input) |
| 2026-12-16 | [vercel-labs/ui issue #2291](https://github.com/vercel-labs/ui/issues/2291) | ✅ 已采纳修复 | 报告自发现的 emoji 模糊匹配高亮拆半 bug，维护者 shadcn 当日修复关闭 |
| 2026-12-13 | [vibrantlabsai/ragas PR #3243](https://github.com/vibrantlabsai/ragas/pull/3243) | 🔍 Review 中 | 修复 RankingMetric.get_correlation 长度不等静默截断，补长度/非空校验与测试 |
| 2026-12-13 | [vibrantlabsai/ragas issue #3242](https://github.com/vibrantlabsai/ragas/issues/3242) | 已报告 | 自行审计发现并报告 RankingMetric.get_correlation 静默截断、可能报出假满分 |
| 2026-12-13 | [vibrantlabsai/ragas PR #3226](https://github.com/vibrantlabsai/ragas/pull/3226) | 评论参与 | 补充 MSELoss 双空列表边界（除零 / 静默返回 0.0），获 PR 作者认可 |
| 2026-12-13 | [wasp-lang/open-saas PR #792](https://github.com/wasp-lang/open-saas/pull/792) | 🔍 Review 中 | 新增 Styling & Theming 文档（Tailwind、cn()、暗色模式、字体） |
| 2026-08-25 | [Hisn00w/ASu-skills PR #78](https://github.com/Hisn00w/ASu-skills/pull/78) | ✅ 已合并 | feat: 新增 TraeWork 插件打包与安装支持 |
| 2025-02-03 | [firstcontributions/first-contributions PR #93878](https://github.com/firstcontributions/first-contributions/pull/93878) | ✅ 已合并 | Update Contributors.md |
<!-- OSS-LOG:END -->

---

正在寻找 AI 应用开发 / AI 产品方向的机会，偏好粤港澳大湾区。欢迎交流，尤其是「怎么让 AI 产品值得信任」这个问题。
