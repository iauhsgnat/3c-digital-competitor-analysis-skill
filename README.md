# 3C Digital Competitor Analysis Skill

<p align="center">
  <img src="assets/skill-avatar.png" alt="3C Digital Competitor Analysis Skill" width="140" />
</p>

面向 **3C 数码 / 消费电子产品竞品分析** 的跨平台 Agent Skill（兼容 OpenAI Codex、Claude Code、Antigravity、Cursor 等支持 `SKILL.md` 的 Agent）。

把零散的竞品表格、电商 Listing、价格/销量数据、用户评论和海外市场信息，转化为**可追溯、去套话、可直接支撑产品定义与 GTM 决策**的竞品分析报告。

适用产品：充电宝、充电器/氮化镓、数据线、扩展坞、蓝牙音箱、TWS/头戴耳机、手机配件及小型智能硬件。  
适用市场：中国电商（京东/天猫/淘宝/拼多多/抖音）、Amazon 欧美日印澳新、Shopee / Lazada / Tokopedia / TikTok Shop 及海外垂直社区。

---

## 核心特性

- **标准化 3C 字段与双向表格解析**：支持“产品为列”的竞品矩阵和“产品为行”的电商导出表（`.xlsx` 多 Sheet / `.csv` / `.tsv`），自动识别 6 大 3C 品类。
- **严格事实护栏（A1–D 证据阶梯）**：严格区分实销、平台公开计数、第三方估算与代理指标；绝不编造市场规模、月销或差评率。
- **清晰的数据获取顺序**：默认执行 `Agent 自主获取 -> 请求用户协助登录/验证 -> 商业 API 备选`；已配置 API Key 的用户也可在任务开始时显式选择 API 优先模式。
- **端到端评价语料审计与确定性词云**：支持 Amazon / 淘宝 / 小红书 / JSON-LD 浏览器只读采集与 YouTube / Reddit / Discourse 导出解析；内置去重、多语星级/日期/来源国解析、完整性门槛审计、跨 SKU 平衡词频及无重叠 HTML 双词云渲染。
- **结果导向的洁净报告**：`work/` 留存原始数据、审计台账和缺口清单，`delivery/` 仅交付最终四章式报告（封面 -> 目录 -> 市场概览 -> 品类与竞品 -> 产品卖点与差异化 -> 市场进入策略 -> 最终决策）。

---

## 快速安装

### 方式 1：作为本地 Skill 安装（通用）

将本仓库克隆或解压到对应 Agent 的 skills 目录：

- **Antigravity**：`.agents/skills/3c-digital-competitor-analysis/`（项目级）或 `~/.gemini/config/skills/3c-digital-competitor-analysis/`（全局）
- **Codex**：`~/.codex/skills/3c-digital-competitor-analysis/`
- **Claude Code**：`.claude/skills/3c-digital-competitor-analysis/`

```bash
git clone https://github.com/iauhsgnat/3c-digital-competitor-analysis-skill.git 3c-digital-competitor-analysis
```

### 可选 Python 依赖

所有评价规范化、审计、词频与词云渲染脚本均仅依赖 **Python 3 标准库**。仅当需要用 `scripts/inspect_3c_matrix.py` 直接读取 `.xlsx` 文件时安装：

```bash
pip install -r requirements.txt
```

---

## 30 秒上手

直接向 Agent 发起任务（支持中英文）：

```text
用 3c-digital-competitor-analysis 分析这份欧洲充电宝竞品表 competitors.xlsx。
重点看价格带、容量/功率组合、卖点缺口和我们下一代 5000mAh 超薄磁吸新品的定价与差异化机会。
```

```text
用 3c-digital-competitor-analysis 做一份日本超薄磁吸充电宝市场进入报告。
覆盖市场概览、竞品矩阵、价格带、用户评论正负词云、三大卖点支柱、本地化话术与合规上市计划。
```

```text
Use 3c-digital-competitor-analysis to build a battle card comparing Anker Nano MagGo Slim vs Xiaomi UltraThin 5000 in Japan.
```

---

## 内置脚本与执行流水线

| 脚本 | 作用 |
|---|---|
| `scripts/inspect_3c_matrix.py` | 解析多 Sheet `.xlsx` / `.csv` / `.tsv`，自动识别行/列布局、映射 3C 标准字段、检测缺失与重复字段 |
| `scripts/browser_review_capture.js` | 只读浏览器页面采集器（支持 `amazon_dom` / `taobao_dom` / `xhs_state` / `public_jsonld` / 通用 `dom`），不读取 Cookie 或私密用户信息 |
| `scripts/overseas_feedback_adapters.py` | 解析 YouTube 官方评论线程/回复、Reddit Listing、Discourse 导出并剔除引用块 |
| `scripts/normalize_review_export.py` | 统一字段、生成稳定 `record_key`、支持元数据别名映射与 `--deduplicate` 合并 |
| `scripts/audit_review_corpus.py` | 审计去重率、字段缺失、多语评分/日期/来源国覆盖、采集偏差与词云准入门槛（`n >= 20`） |
| `scripts/build_review_terms.py` | 核验显式编码短语均出自真实原文，按独立评论计数，输出 `aspect_summary` 与跨 SKU 等权 `balanced_multi_sku` |
| `scripts/render_wordcloud_html.py` | 将 `wordcloud-data.json` 确定性渲染为响应式、打印友好的正负双词云与证据表 HTML |

端到端命令示例：

```bash
# 1. 检查竞品矩阵表
python scripts/inspect_3c_matrix.py competitors.xlsx --out work/matrix.json

# 2. 规范化并去重原始评价导出
python scripts/normalize_review_export.py work/raw-batches.json --metadata work/verified-metadata.json --deduplicate --out work/normalized.jsonl

# 3. 审计语料完整性与偏差
python scripts/audit_review_corpus.py work/normalized.jsonl --displayed-total 1200 --denominator-comparable --stop-reason source_cap --out work/review-audit.json

# 4. 计算显式编码词频、主题情感汇总与多 SKU 平衡权重
python scripts/build_review_terms.py work/normalized.jsonl --codes work/coded-terms.json --stop-reason source_cap --out work/wordcloud-data.json

# 5. 渲染正负双词云与证据表 HTML
python scripts/render_wordcloud_html.py work/wordcloud-data.json --translations work/translations.json --period "2026-01~2026-10" --standalone --out work/wordclouds.html
```

---

## 目录结构

```text
3c-digital-competitor-analysis-skill/
├── SKILL.md                          # 主入口（核心铁律、证据阶梯、按任务渐进路由、脚本速查）
├── CHANGELOG.md                      # 完整版本变更记录（v17–v21）
├── requirements.txt                  # 可选依赖（仅 .xlsx 解析需要 openpyxl）
├── agents/openai.yaml                # Codex UI 元数据与默认提示词
├── assets/skill-avatar.png           # Skill 图标
├── examples/
│   └── japan-5000mah-magnetic-powerbank-analysis.html   # 四章式结果报告 HTML 版式样板
├── references/                       # 按需加载的领域参考手册（14 份）
│   ├── field-taxonomy.md             # 3C 标准字段与品类字段包
│   ├── data-acquisition-fallback.md  # 自主获取 -> 协助登录 -> 商业 API 备选规则
│   ├── ecommerce-search-sales-tool-routing.md   # 电商搜索/销量工具路由与口径核对
│   ├── demand-lifecycle-marketing-method.md     # 全球销量、生命周期、人群与传播方法
│   ├── strategy-frameworks.md        # STP / 4P / AISAS / 5A / AIPL / GROW 2.0 / FAST / AARRR
│   ├── market-entry-method.md        # 国家/地区市场进入分析方法
│   ├── review-collection-source-routing.md      # 全球评价采集来源路由与审计规范
│   ├── china-review-collection-playbook.md      # 国内电商与社媒评价采集手册
│   ├── overseas-review-collection-playbook.md   # 海外电商、社媒与论坛评价采集手册
│   ├── bundled-review-adapters.md    # 内置浏览器适配器与词云工具说明
│   ├── review-intelligence-standard.md          # 评价分析模块与词云生产标准
│   ├── output-templates.md           # 四章式报告与短报告/战卡模板
│   ├── report-production-standard.md # 网页/打印版报告排版与质量门槛
│   └── report-editorial-standard.md  # 结果优先、去套话与 work/delivery 分离规范
├── scripts/                          # 7 个可执行工具脚本（6 Python + 1 JS）
├── tests/                            # 48 项离线回归测试（40 Python + 8 Node.js）
├── third_party/browseract-LICENSE.txt # BrowserAct MIT 许可声明
└── .github/workflows/test.yml        # GitHub Actions 自动化测试
```

---

## 运行测试

```bash
python -m unittest discover -s tests -v
node --test tests/test_browser_review_capture.cjs
```

`tests/` 中的合成样本仅用于离线回归验证，绝不作为市场或消费者证据。

---

## 证据等级速查

| 等级 | 含义 | 示例 |
|---|---|---|
| **A1** | 一手交易或授权账号数据 | 卖家后台导出、零售 POS、授权 SP-API 洞察 |
| **A2** | 直接观察到的官方/公开平台事实 | 官网规格页、实时 Listing 价格/参数、公开评价原文 |
| **B1** | 授权零售监测或文档完备商业数据 API | NIQ/GfK、Circana、Nint、文档核验的评价/商品 API |
| **B2** | 排名/Listing 估算模型或已校验采集器 | Amazon BSR 销量模型、Keepa 历史、Jungle Scout / SellerSprite |
| **C** | 公开需求代理指标或定性社区样本 | 小类排名、评论增速、搜索趋势、论坛/社媒讨论 |
| **D** | 无来源、过期、搬运或无出处 AI 总结 | 仅作线索发现，禁止支撑核心结论 |

---

## 致谢与版本记录

- 浏览器只读采集逻辑部分改编自 [BrowserAct](https://github.com/browser-act/skills)（MIT 许可，见 `third_party/browseract-LICENSE.txt`）。
- 完整演进历史（v17–v21）请查看 [CHANGELOG.md](CHANGELOG.md)。
