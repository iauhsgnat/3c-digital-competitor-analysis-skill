# Changelog

本文件记录 `3c-digital-competitor-analysis-skill` 的重要版本演进。

---

## v21 架构瘦身、脚本修复与确定性词云渲染（2026-12-12）

### 代码与脚本优化
- **修复多语评分解析 Bug (`scripts/audit_review_corpus.py`)**：优先识别分母在前的评分表达（如 Amazon 日本站 `5つ星のうち4.5`、韩文 `5개 중 2.5`、中文 `5星中的4.5`），避免把低星评论误判为 5.0 星。
- **扩展自然语言日期与明示来源国解析 (`scripts/audit_review_corpus.py`, `scripts/browser_review_capture.js`)**：支持英文、德文、法文、西文、意文、日文、韩文自然语言日期，并在 Amazon DOM 抓到 `Reviewed in ...` / `Rezension aus ...` / `日本でレビュー済み` 时自动提取 `review_origin_country` 与 `country_basis = platform_explicit`。
- **统一去重合并与准入过滤 (`scripts/audit_review_corpus.py`, `scripts/build_review_terms.py`, `scripts/normalize_review_export.py`)**：抽取共享函数 `merge_duplicates` 与 `is_eligible_row`，消除跨脚本逻辑漂移；支持 `--deduplicate` 先合并重复抓取的真实元数据再回填缺省字段，并对 `--metadata` 别名解析和未知键提示；词频校验兼容空白与拉丁语系大小写归一化，新增 `aspect_summary` 与跨 SKU 等权聚合 `balanced_multi_sku`。
- **升级竞品表格检查器 (`scripts/inspect_3c_matrix.py`)**：支持多 Sheet `.xlsx` 检查、自动识别“产品为列”与“产品为行”两种常见导出布局（`--orientation auto|columns|rows`）、改用词边界正则覆盖 6 大 3C 品类（修复单字母 `"w"` 误命中音箱的问题）、保留同名重复字段冲突、指定 `--out` 时 stdout 输出精简摘要。
- **新增确定性 HTML 词云渲染器 (`scripts/render_wordcloud_html.py`)**：零依赖将 `wordcloud-data.json` 渲染为无重叠、响应式、打印友好的正负双词云与主题/词频证据表，自动遵守 `word_cloud_gate` 门槛。
- **清洗与安全细节加固**：补充淘宝/拼多多常见默认好评过滤；修复 `extract_record_list` 外层嵌套对象污染上下文的问题；修复 `overseas_feedback_adapters.py` 未闭合 `[quote]` 吞掉正文的问题；扩展 `browser_review_capture.js` URL 白名单以保留 Amazon 分页与筛选参数。
- **测试与 CI**：新增 `tests/test_inspect_3c_matrix.py` 与多语/词云/平衡权重回归用例，总测试数增至 **48 项（40 Python + 8 Node.js）**，新增 `requirements.txt` 与 GitHub Actions CI（`.github/workflows/test.yml`）。

### 指令与仓库体验优化
- **修复入口冲突 (`agents/openai.yaml`)**：将旧版 `last-resort login recovery` 同步为 `user-assisted login before commercial API fallback`。
- **重构精简 `SKILL.md` 并落实 SSOT**：主指令从 24.2 KB 精简至 ~9.8 KB，加入中英文双语触发词、统一 `A1/A2/B1/B2/C/D` 证据阶梯、按任务类型的渐进加载路由表与完整 6 步脚本速查；清理 `references/` 中的跨文件重复段落与作者本地环境残留。
- **统一完整报告模板与评审口径**：收敛为唯一四章式完整报告结构；用具体的 5 模块结构要求替代模糊的“第二章 20% 篇幅占比”；支持在 Intake 阶段一次性确认已配置 API 用户的获取策略偏好。
- **升级样板与文档结构**：清理 `examples/japan-5000mah-magnetic-powerbank-analysis.html` 中的旧版数据缺口/采集计划区块；将版本日志迁出至本文件并重写 `README.md`；压缩 `assets/skill-avatar.png`（1.7 MB -> 382 KB）。

---

## v20 数据获取顺序与 API 备选（2026-11-06）

- 新增 `references/data-acquisition-fallback.md`，统一数据获取三步顺序：**Agent 自主获取 -> 必须请求用户协助登录/验证 -> 商业 API 备选**。
- 收录 GUAIKEI、SocialDataX、LinkFox、Canopy、ClawEC 五个候选服务的公开文档核验信息、登录/Cookie 边界与费用授权护栏。
- 明确登录请求与 API 提醒在对话中完成，完整升级台账留在内部 `work/`，不进入最终报告。

## v19 竞争策略与营销模型（2026-11-04）

- 新增 `references/strategy-frameworks.md`，整合 STP、4P、AISAS、5A、AIPL、GROW 2.0、FAST 与 AARRR 的 3C 适配规则、数据前提与报告落位。
- 明确产品定义与市场进入默认检查 STP 与 4P，传播研究按问题选用单一主路径框架，模型结论直接归入四章正文，不新增模型教程章节。

## v18 海外评价采集与精简报告（2026-11-04）

- 新增 `references/overseas-review-collection-playbook.md`（覆盖 Amazon 全球、欧美/亚太/印度电商、主流社媒与垂直论坛）与 `scripts/overseas_feedback_adapters.py`（支持 YouTube、Reddit、Discourse 导出解析与引用清理）。
- `browser_review_capture.js` 新增 `amazon_dom` 模式；词云增加站点国家与评价来源国分组、零售商转载重叠组标识。
- 新增 `references/report-editorial-standard.md`，确立结果优先、删除采集过程/缺口说明、去模板套话以及 `work/` 与 `delivery/` 分离交付标准。

## v17 评价采集与词云优化（2026-11-04）

- 新增 `references/china-review-collection-playbook.md` 与 `references/bundled-review-adapters.md`，内置改编自 BrowserAct（MIT）的只读页面采集器 `scripts/browser_review_capture.js`。
- 新增 `scripts/normalize_review_export.py` 与 `scripts/build_review_terms.py`，形成 `规范化 -> 完整性审计 -> 显式原文编码 -> 独立评论词频` 闭环。
