# 3C Digital Competitor Analysis Skill 说明书

这是一个面向 **3C 数码 / 消费电子产品竞品分析** 的 Codex Skill。它不是泛泛的「竞品分析模板」，而是从真实 3C 电商竞品表和市场进入报告中蒸馏出来的工作流：把产品参数、价格、平台销量、排名、SKU 策略、主图/卖点、评论风险、平台渠道、合规要求和市场差异放在同一张可比较的证据网里。

适用场景包括：充电宝、蓝牙音箱、耳机、充电器、数据线、扩展坞、手机配件、小型智能硬件等产品的国内外竞品分析，尤其适合 Amazon EU/US、中国电商、Shopee、TikTok Shop、Tokopedia、跨境选品、产品定义、价格带定位、Listing 卖点规划和本地市场进入策略。

## 这个 Skill 解决什么问题

3C 竞品分析有一个典型误区：只做 SWOT，或者只抄一张参数表。真实的产品决策需要回答更具体的问题：

- 哪些参数是「入场券」，哪些才是「差异化」？
- 高销量产品到底是靠品牌、价格、SKU 数量、参数、主图，还是平台排名在赢？
- 同一个价格带里，竞品牺牲了什么，又强化了什么？
- 这个卖点适合写进 Listing、做进产品，还是只是营销噪音？
- 国内市场有效的功能，在欧洲/美国是否仍然成立？
- 在印尼、东南亚等市场，Shopee、TikTok Shop、Tokopedia 分别承担什么渠道角色？
- 用户评论里的本地语言关键词，应该怎样翻译成产品卖点和广告话术？
- 目标价是否可行，应该锚定谁、避开谁、用什么证据支撑？
- 进入一个市场前，KOL、合规、本地售后和上市节奏应该怎么排？
- 哪些字段缺失会影响判断，下一步应该补什么证据？

这个 skill 的目标是让 Codex 在分析 3C 数码产品时，自动采用「电商指标 + 技术参数 + 用户价值 + 市场证据」的联合框架，而不是套用 SaaS 或互联网产品的竞品分析话术。

## 蒸馏来源

本 skill 的行业结构来自真实 3C 跨境竞品表格和实际海外市场分析经验，覆盖充电配件、便携音频、欧洲电商场景，以及印尼市场进入型分析场景。

其中，真实 3C 跨境竞品表格呈现出这类分析的典型结构：

- 产品按列展开，字段按行展开
- 同时包含平台数据和产品规格
- 以欧洲市场、Amazon/ASIN、DE 示例销量为主要分析语境
- 字段覆盖 RRP、到手价、listing 月销、ASIN 月销、小类排名、SKU 数量、品牌、型号、尺寸重量、核心规格、功能卖点、配件和售后信息

其中，充电宝相关样例强化了容量、功率、端口、屏幕、Qi2/无线充、内置线、体积重量等分析维度；蓝牙音箱相关样例强化了功率、续航、蓝牙、连接方式、防水、材质、配件、备件周期等维度。

实际印尼市场分析经验把 skill 从「竞品矩阵」进一步扩展到「市场进入型竞品分析」。它补充了市场概览、平台格局、价格带、竞品参数、评论痛点、用户场景、本地化话术、渠道/KOL、合规要求和上市节奏等结构。

这些原始材料不会被包含在仓库里；它们只作为字段体系、分析流程和输出模板的设计依据。

## 参考和融合的公开 Skills

本 skill 参考了以下公开项目的思想，但已经重新收敛为 3C 数码行业专用方法：

| 来源 | 借鉴内容 | 在本 Skill 中的转化 |
|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 竞品画像、竞品对比页、客户研究、定价分析、广告创意分析 | 转化为 3C 产品的竞品矩阵、价格/spec map、卖点拆解、Battle Card |
| [coreyhaines31/marketingskills - competitor-profiling](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling) | 统一竞品档案、事实优先、原始资料留存 | 转化为字段标准化、证据等级、数据缺口报告 |
| [coreyhaines31/marketingskills - competitors](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitors) | 对比页、替代方案、battle card | 转化为 3C 产品的竞品战卡和「如何竞争」建议 |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 竞争格局、feature matrix、pricing landscape | 转化为价格带、功能簇、产品机会和战略威胁判断 |
| [hoolulu/deep-research](https://github.com/hoolulu/deep-research) | 中文深度调研、多语言资料整合、行业研究 | 转化为国内外资料并行、市场差异和证据链意识 |
| [Ericyoung-183/alpha-insights](https://github.com/Ericyoung-183/alpha-insights) | 分阶段商业分析、证据分级、洞察到报告的链路 | 转化为「Intake -> Normalize -> Matrix -> Analyze -> Synthesize」流程 |
| [firecrawl/cli](https://github.com/firecrawl/cli) | 搜索、抓取、网页结构化采集 | 转化为后续抓取竞品官网、Listing、评论和参数页的建议路径 |
| [ScrapeGraphAI/just-scrape](https://github.com/ScrapeGraphAI/just-scrape) | 结构化网页抓取 | 转化为补齐价格、参数、库存、促销、评论等字段的采集思路 |

本仓库不复制这些项目的实现代码；只吸收它们的分析方法，并结合真实 3C 表格样例重新组织成一个独立 skill。

## 电商搜索与销量工具来源

为了让竞品分析从“提出采集方案”进一步升级为“能够按平台选择数据工具”，本 Skill 新增了电商搜索与销量工具路由。外部工具只作为数据采集适配器，不能替代本 Skill 的 3C 字段体系、证据等级、销量口径、生命周期判断和报告结构。

其中，LinkFox 相关数据查询能力来自官方 [LinkfoxSkill CLI 安装指引](https://skill.linkfox.com/cli/install.md)。官方流程为：

```bash
npm install -g linkfoxskill
linkfoxskill --version
linkfoxskill agentlist
linkfoxskill init --agents <支持的 Agent 枚举>
```

初始化前必须通过 `linkfoxskill agentlist` 确认当前支持的 Agent 枚举；不能假设 `codex` 一定已被官方 CLI 支持。若没有对应枚举，可以使用已经安装在 Codex 个人 Skill 目录中的本地适配器。

当前纳入路由的 LinkFox 工具包括：

| 来源工具 | 用途 | 在本 Skill 中的数据定位 |
|---|---|---|
| `linkfox-dld-product-search` | 1688 商品、供应商、批发/代发价格、7/30 日订单和销量指标 | 店雷达提供的第三方市场情报；销售额字段保持“估算”标签 |
| `linkfox-junglescout-sales-estimates` | Amazon ASIN 日销量估算与最近价格 | B2 第三方模型估算，不是 Amazon 后台实销 |
| `linkfox-sellersprite-market-statistics` | Amazon 类目节点、头部 Listing 和新品聚合统计 | B2 类目模型，不直接等于全类目实销或国家市场规模 |

这些工具需要 LinkFox API Key，并可能消耗积分。报告必须记录工具、提供商、站点、查询参数、日期范围、调用日期、原始响应、积分成本和置信度；不同提供商对同一 ASIN/渠道/周期的估算只能做敏感性对比，不能相加。

同时纳入路由的其他本地 Skill 包括 Amazon Listing 抓取、ClawEC Amazon 搜品、Canopy Amazon 数据、淘宝/天猫页面采集、EarlyData 近 30 天指标、淘宝商品调研、多搜索引擎、选品模板、销量预测和电商数据导出。部分包只包含方法说明或输出模板，缺少可执行脚本；Skill 会明确标注能力状态，不会声称已执行不存在的程序。

## 评价采集能力来源与边界

本 Skill 现在把“评价采集完整性”放在词云之前。它不再看到 Listing 上有几千条评价就默认已经拿到几千条文本，也不会把少量置顶评价、搜索摘要或平台生成的“用户都在说”当成评价语料。

评价采集路由参考以下公开文档和工具能力，并统一改造成平台无关的审计流程：

| 来源 | 可借鉴能力 | 在本 Skill 中的边界 |
|---|---|---|
| [LinkfoxSkill CLI 指引](https://skill.linkfox.com/cli/install.md) 与 [LinkFox Skill 目录](https://skill.linkfox.com/) | 发现和安装当前可用的电商数据 Skill | 商品详情里出现“评论”等字段不代表能够返回完整评论文本；必须先核对 Skill 的输出字段、分页、上限、提供商和成本 |
| [Amazon Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api) | 已授权卖家/供应商目录的官方评论主题与退货洞察 | 属于账号授权范围的一手洞察，不是公开竞品评论全文接口 |
| [Canopy Amazon Reviews API](https://www.canopyapi.co/amazon-reviews-api) 与 [OpenAPI](https://rest.canopyapi.co/) | Amazon 评价级文本、分页、星级/已验证/关键词筛选 | 第三方 API；当前页面描述的每 ASIN 上限、字段、站点和套餐必须在每次项目中复核 |
| [Rainforest API 评论参数](https://docs.trajectdata.com/rainforestapi/product-data-api/parameters/common) 与 [分页规则](https://docs.trajectdata.com/rainforestapi/product-data-api/pagination) | 评论请求、页码/游标、位置和分页状态 | 第三方付费接口；每页成本、最大页数和下一页状态需要进入采集台账 |
| [Bright Data Skills](https://github.com/brightdata/skills) | 优先使用成熟数据集/平台采集器、异步任务触发/轮询/结果下载、任务续跑 | 借鉴其 MIT 许可公开工作流，不复制付费数据；必须保存任务/快照 ID 和原始导出 |
| [Apify Amazon Reviews Scraper 示例](https://apify.com/scrape.badger/amazon-reviews-scraper) | 批量 ASIN、星级、已验证、排序和分页等采集设计 | 社区 Actor 的能力不是平台承诺；匿名会话可能只暴露少量内嵌置顶评价，必须按实际运行结果降级 |

这些来源都是可替换的数据适配器。无论最终使用 LinkFox、Canopy、Rainforest、Bright Data、Apify、平台导出还是浏览器采集，都必须经过同一条链路：`商品身份冻结 -> 评价总量口径 -> 来源/分页验证 -> 分层采集 -> 跨页跨源去重 -> 完整性与偏差审计 -> 词云和主题分析`。没有真实调用和原始记录时，Skill 只会给出采集方案，不会生成评价数据。

## Skill 组成

```text
3c-digital-competitor-analysis/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── examples/
│   └── japan-5000mah-magnetic-powerbank-analysis.html
├── references/
│   ├── field-taxonomy.md
│   ├── demand-lifecycle-marketing-method.md
│   ├── ecommerce-search-sales-tool-routing.md
│   ├── market-entry-method.md
│   ├── output-templates.md
│   ├── review-collection-source-routing.md
│   ├── review-intelligence-standard.md
│   └── report-production-standard.md
└── scripts/
    ├── audit_review_corpus.py
    └── inspect_3c_matrix.py
```

### `SKILL.md`

Skill 主入口。定义什么时候应该触发这个 skill，以及 Codex 应该如何执行 3C 竞品分析。

核心流程：

1. Intake：确认品类、市场、平台、目标用户和决策目的
2. Normalize Evidence：把表格和网页证据转成统一字段
3. Route Data Tools：按市场、平台、指标、成本和证据等级选择搜索、销量与评价采集适配器
4. Build Market Lens：建立国家/平台/渠道/合规的市场层
5. Build Matrix：建立 3C 竞品矩阵
6. Analyze：先审计评价语料的分页、去重、覆盖和偏差，再做价格带、参数层级、销量/排名、评论痛点、卖点和缺口分析
7. Demand/Lifecycle/Marketing：区分实销、估算与代理指标，分析生命周期、评论、定位、受众、上市传播与 KOL/KOC
8. Synthesize：输出结论、机会点、battle card、价格可行性、渠道策略和下一步证据需求

做完整海外市场进入报告时，skill 会优先采用这条证据链：

```text
市场吸引力 -> 平台/渠道格局 -> 品类与品牌集中度 -> TOP竞品矩阵 -> 价格带 ->
评论痛点/用户场景 -> 我方产品适配 -> 卖点支柱 -> 本地化话术 -> 渠道/KOL/合规/上市计划
```

当用户需要网页报告、可打印报告或完整市场进入报告时，skill 会采用四章式阅读结构，而不是把内容拆成零散看板：

```text
封面与目录 -> 第一章 市场概览 -> 第二章 品类与竞品 ->
第三章 产品卖点与差异化 -> 第四章 市场进入策略 -> 最终进入决策
```

每一张关键表都要求说明国家/渠道、采集周期、单位、来源和证据等级，并把「观察到的事实」「估算」「建议」「待验证」分开。没有可靠来源的市场份额、月销量、差评率、受众比例或预算比例不会被伪装成事实；排名、评论增速、网站访客和创作者粉丝也不会被改写成销量或购买者画像。

当存在可用评论语料时，用户评价不再是辅助段落，而是与价格、参数、销量并列的核心章节。完整报告必须提供正向购买触发词云、负向痛点词云、主题情感矩阵、竞品差异、原文证据和产品/Listing/服务动作；评论部分原则上不少于第二章分析内容的 20%。

## 用户评价与词云

词云不是装饰图，而是把逐条评论中反复出现的购买动机和使用痛点快速呈现出来的证据入口。它必须与评论样本、主题情感表和原文证据一起阅读，不能脱离数据单独得出结论。

### 先把评价收集完整

- 先核对商品 ID、父子体/变体、国家站点、店铺和评论总量口径，再采集文本。
- 优先使用卖家/平台导出或具有评价级文本、稳定 ID 和分页状态的 API/采集器；LinkFox 或其他 Skill 只有实际返回这些字段后才能作为语料来源。
- 同时覆盖 1–2 星、3 星、4–5 星，近期与有用/置顶排序，以及主要时间段、变体和本地语言；只抓差评可以发现问题，但不能计算自然差评率。
- 记录每一页的页码/游标、筛选条件、返回条数、新增去重条数、费用、原始文件和停止原因。来源上限、登录墙、预算结束和真实翻到底必须区分。
- 对跨页、跨来源和翻译后的重复评价先去重。评价 ID 优先；没有 ID 时才用原文、评分、日期、变体和站点生成可复核哈希。
- 运行 `scripts/audit_review_corpus.py` 后，按 `census_like / broad_stratified / directional / limited / unusable` 标记完整性，再决定能否输出词云。

完整报告在取得可用评论文本或可复核的评论主题导出后，必须同时呈现：

- **正向购买触发词云**：用户愿意购买、复购或推荐的原因，例如便携、续航、音质、充电速度、外观或易用性。
- **负向痛点词云**：影响满意度、退货、差评或售后风险的原因，例如发热、连接不稳、容量感知不足、做工、噪音或兼容性。
- **主题情感矩阵**：说明每个高频主题的提及占比、正负倾向、对应竞品，以及可落地的产品、Listing、内容或服务动作。
- **竞品词云对比**：在相同平台和时间窗口内比较各 SKU 的高频主题，识别共同门槛、可被强化的差异点和需规避的风险。

### 词云如何保证可比与可追溯

- 一条评论对同一词或短语最多计一次，避免长评把某个词重复堆高。
- 保留有产品语义的本地语言短语，并在旁边提供中文释义；不把机翻后的中文词直接当作原始分析证据。
- 剔除品牌名、型号名、平台套话、无实际产品信息的物流表达，并记录同义词归并和停用词规则。
- 字号只反映可说明的提及频率或提及占比，不由主观判断调整；正向与负向词云分开计算和展示。
- 多 SKU 比较时按单 SKU 的提及占比做平衡，避免评论量最大的 SKU 支配全部结果。
- 每张词云必须标注市场、平台、采集周期、去重后样本量、评论语言、权重方法和词典/停用词版本，并提供可读的关键词明细表。

### 样本边界

| 去重并编码后的评论数 | 可使用方式 |
|---|---|
| 少于 20 条 | 只呈现“有限关键词信号”和原文摘录，不输出带统计暗示的词云。 |
| 20–49 条 | 可做探索性词云，明确标注样本有限，不用于强结论。 |
| 50–99 条 | 可用于方向性判断，并与参数、价格和销量等证据交叉验证。 |
| 100 条及以上 | 可作为较稳健的评论洞察输入，仍需保留样本和规则说明。 |

词云中的“大词”只代表在已采集语料中的相对高频，不等于销量、市场份额或全体消费者的偏好。数据不足时，报告会明确说明缺口与下一步采集计划，而不是补写看似精确的评论结论。

### `references/field-taxonomy.md`

字段标准化体系。解决不同表格里字段叫法不一致的问题。

例如：

- `EU RRP` -> `list_price`
- `EU 到手价` -> `street_price`
- `EU listing月销（以DE为例）` -> `listing_monthly_sales`
- `EU ASIN月销（以DE为例）` -> `asin_monthly_sales`
- `SKU数量` -> `sku_count`
- `EU 小类排名` -> `category_rank`
- `battery capability` -> `capacity`
- `Number of Outlets` -> `ports`
- `Speaker maximum output power` -> `output_power`
- `Water Resistance Level` -> `water_resistance`

这个文件也包含品类字段包：

- 充电宝 / 充电配件
- 蓝牙音箱 / 便携音频
- 耳机 / 头戴设备
- 数据线 / 充电器 / 扩展坞

新版还补充了本地市场进入字段：

- 平台份额、访问量、平台角色、渠道优先级、预算占比
- 差评率、差评原因、好评/差评关键词、本地语言短语
- 价格带、价格锚点、卖点支柱、本地化话术
- TKDN、SNI、Postel、产品标签、本地保修和上市阶段
- 实销/估算销量、估算区间、BSR/排名历史、价格/促销/库存/评论增速
- 生命周期阶段与置信度、品牌官方 slogan/hero copy、传播时间线
- 购买者/品类购买者/网站访客/品牌粉丝/创作者受众的严格人群区分
- KOL/KOC 类型、披露状态、内容方向、帖子数与曝光/互动占比

### `references/output-templates.md`

输出模板。规定分析报告、市场概览、竞品矩阵、价格/spec map、评论痛点地图、价格可行性、卖点话术、市场进入策略、洞察卡片、battle card、产品机会 memo、数据缺口报告应该怎么写。

它的重点不是排版，而是让每条结论都能落到：

- 证据是什么
- 用户价值是什么
- 产品含义是什么
- 定价/Listing/研发/供应链/渠道/合规下一步该做什么

### `references/market-entry-method.md`

市场进入型竞品分析方法。用于国家/地区市场、平台渠道、本地化卖点、KOL矩阵、合规和上市节奏相关任务。

### `references/demand-lifecycle-marketing-method.md`

全球通用的数据与营销情报方法。它规定：

- 如何按 A1/A2/B1/B2/C/D 区分实销、平台实售、第三方估算、排名模型和公开代理指标
- 如何在 Amazon、eBay、Shopee、TikTok Shop、日韩/中国平台及线下零售间映射数据源
- 如何用统一字段做价格带销量、生命周期量价趋势、评论主题与词云
- 如何严格区分实际购买者、品类购买者、网站访客、品牌粉丝和创作者受众
- 如何按可复核时间窗采集官网定位、上市传播节奏以及 KOL/KOC 内容样本
- 数据不足时必须显示缺口、覆盖范围和下一步采集方案，不得补写数字

### `references/ecommerce-search-sales-tool-routing.md`

电商搜索、销量查询、预测和导出工具的统一路由。它规定：

- 如何把 LinkFoxSkill CLI 和各个第三方 Skill 作为 3C 分析的数据适配器
- Amazon、淘宝/天猫、1688 应该按什么顺序发现商品、核实 Listing、查询销量和补充时间序列
- ClawEC、Canopy、Jungle Scout、SellerSprite、EarlyData、店雷达等字段分别属于实销、公开计数、第三方估算还是代理指标
- 如何记录 API/Skill 来源、查询参数、原始响应、积分成本、缓存和重叠渠道
- 为什么同一 ASIN 的多个估算不能相加，以及如何把差异转成敏感性区间
- 什么时候允许做销量预测，什么时候必须显示“历史不足”或“当前包缺少执行脚本”

### `references/report-production-standard.md`

完整报告的生产标准。用于网页报告、可打印 HTML、PDF-ready 页面和市场进入型分析。

它规定：

- 封面、目录、四章报告、章节结论与最终进入决策的固定读者流
- 市场、竞品、卖点、定价与进入策略在同一份报告中的正确顺序
- 数据表的来源范围、置信度与「事实/建议/待验证」标注规则
- 移动端表格、打印样式、章节分页、页脚和无障碍阅读要求
- 合规、进口商、本地服务、评价积累必须进入上市计划，而不能只写在脚注里

### `references/review-intelligence-standard.md`

用户评价与词云的强制生产标准。它规定评论章节权重、样本阈值、语料完整性前置门槛、逐评论去重、原语言短语、正负双词云、跨 SKU 平衡权重、主题情感表、移动端与无障碍要求，以及如何把评论证据转成产品、内容、售后和验证动作。

### `references/review-collection-source-routing.md`

全球通用的评价采集路由。它规定 LinkFox 评价能力的验收边界、Amazon 和其他平台的来源优先级、分页与异步任务续跑、星级/排序/时间/变体/语言分层、跨来源去重、停止原因、付费调用、隐私边界，以及怎样判断“全量近似、广泛分层、方向性、有限或不可用”。

### `scripts/inspect_3c_matrix.py`

一个保守的表格检查脚本，用于读取 `.xlsx` / `.csv` / `.tsv` 的 3C 竞品矩阵。

它会输出：

- 文件数量
- 猜测品类
- 识别到的平台
- 产品数量
- 字段频率
- 每个产品的字段和值
- 缺失字段

示例：

```bash
python scripts/inspect_3c_matrix.py "power-bank-competitors.xlsx" "speaker-competitors.xlsx" --out analysis.json
```

脚本不会替代分析，只负责把表格结构稳定抽出来，帮助 Codex 避免漏字段、混淆字段或把标题行当数据。

### `scripts/audit_review_corpus.py`

评价语料完整性审计脚本。支持 `.csv`、`.tsv`、`.json` 和 `.jsonl`，会输出原始/有效/去重数量、重复率、字段缺失、星级/排序/时间/变体/语言/来源覆盖、页码或游标覆盖、采集停止原因、已知偏差、完整性等级和词云准入结果。

示例：

```bash
python scripts/audit_review_corpus.py reviews.jsonl --displayed-total 1200 --denominator-comparable --source-cap 500 --stop-reason source_cap --out review-audit.json
```

只有当展示总量与采集记录属于同一商品/变体、平台、国家、周期和计量单位时，才能加 `--denominator-comparable` 并计算覆盖率。脚本不会把“平台显示的评分人数”自动当成“可抓取文本评价总数”。

### `examples/japan-5000mah-magnetic-powerbank-analysis.html`

日本 5000mAh 超薄磁吸充电宝的报告型网页示例。它展示了如何同时处理产品矩阵、价格锚点、销量数据缺口、生命周期、评论语料限制、官网定位、受众边界、官方传播与 KOL/KOC 采样，并把“尚未获得的数据”保留为可执行的采集计划，而不是补写数字。

## 证据等级

本 skill 使用 A/B/C/D 四级证据标准：

- A：官方产品页、平台 Listing、卖家后台/平台导出、认证数据库、一手电商数据
- B：可信第三方工具、专业评测站、稳定交叉验证的电商估算
- C：单一抓取页面、用户评论样本、论坛/社媒评论、推断值
- D：无来源声明、过期资料、复制粘贴的二手内容、没有来源的 AI 总结

关键结论不能建立在 D 级证据上。价格、销量、排名这类波动数据必须标注市场、平台、国家和日期。

## 推荐使用方式

如果你给 Codex 一个 3C 竞品表，可以这样说：

```text
Use $3c-digital-competitor-analysis to analyze this Amazon Europe power bank competitor matrix.
Focus on price bands, spec gaps, SKU strategy, and product opportunity.
```

中文也可以：

```text
用 $3c-digital-competitor-analysis 分析这份欧洲充电宝竞品表。
重点看价格带、容量/功率组合、销量排名、卖点缺口和我们下一代产品机会。
```

## 适合产出的内容

- 3C 竞品分析报告
- Amazon / 跨境电商品类竞品矩阵
- 价格带与参数地图
- 产品机会 memo
- 竞品 battle card
- Listing 卖点建议
- 本地化广告/详情页话术
- Shopee / TikTok Shop / Tokopedia 渠道策略
- KOL/KOC 内容矩阵
- 合规与本地售后清单
- 上市时间线和里程碑
- 数据缺口清单
- 国内外市场差异分析

## 设计立场

这个 skill 的核心不是「把表格读出来」，而是让 3C 竞品分析变得更像产品经理、跨境运营、硬件规划和市场研究之间的共同语言。

好的 3C 分析应该能回答：市场为什么买、竞品为什么赢、参数为什么重要、我们应该做什么。
