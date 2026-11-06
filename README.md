# 3C Digital Competitor Analysis Skill 说明书

这是一个面向 **3C 数码 / 消费电子产品竞品分析** 的 Codex Skill。从实际 3C 电商竞品分析与海外市场经验中提炼工作流，统一比较产品参数、价格、平台销量、排名、SKU 策略、主图/卖点、评论风险、渠道、合规要求和市场差异。

适用场景包括：充电宝、蓝牙音箱、耳机、充电器、数据线、扩展坞、手机配件、小型智能硬件等产品的国内外竞品分析，尤其适合 Amazon EU/US、中国电商、Shopee、TikTok Shop、Tokopedia、跨境选品、产品定义、价格带定位、Listing 卖点规划和本地市场进入策略。

## v20 数据获取顺序与 API 备选（2026-11-06）

新增 [数据获取顺序与 API 备选](references/data-acquisition-fallback.md)，统一适用于参数、价格、销量、历史趋势、评价、社媒、达人和受众信息。

1. **Agent 自主获取。** 先试公开页面、页面已加载数据、渲染浏览器、非商业采集工具、适用且不新增费用的平台官方接口、已有会话和导出，保存实际取得的资料。
2. **请求用户协助登录或验证。** 必要信息仍缺时，必须给出具体请求、目标链接和交接方式，等待用户答复。同意后核验同一会话并续采；没有回复不能当作拒绝。
3. **提示商业 API。** 用户拒绝、确认无法交接，或登录后仍无法获取时，按缺失字段推荐适合的服务。说明覆盖、凭证、分页与费用；调用遵守用户已授权的服务、范围和预算。

自主获取未满足任务时，第二步必须执行。已有商业 Key、套餐、积分或免费试用不能跳过登录协助。用户拒绝登录后继续下一方案，但不自动购买、充值或消耗积分。已有材料满足任务时无需再登录。用户对当前任务已作出的选择沿用；明确调整获取顺序时按新指令处理。

| 服务 | 候选用途 | 入口 |
|---|---|---|
| GUAIKEI 社媒助手（GUAIKE） | 社媒内容、互动和评论；具体接口待核对 | [官网](https://www.guaikei.com/) · [控制台](https://www.guaikei.com/user/dashboard) |
| SocialDataX 社媒数据助手 | 社媒内容、账号、评论及文档明确支持的字段 | [控制台](https://socialdatax.com/dashboard/overview) · [公开文档](https://socialdatax.com/api-docs/) |
| LinkFox 跨境电商 AI 运营助手 | 商品、供应商、销量估算、类目统计及目录实际支持的评价能力 | [官网](https://www.linkfox.com/) · [Skill 入口](https://skill.linkfox.com/) |
| Canopy Amazon Data API | Amazon 商品、价格、评价及提供商销量估算 | [官网](https://www.canopyapi.co/) · [评价文档](https://www.canopyapi.co/amazon-reviews-api) |
| ClawEC 跨境电商工作台 | Amazon、TikTok、Ozon、Shopee 等公开目录中的数据工具 | [官网](https://www.clawec.com/) · [开放平台](https://www.clawec.com/open) |

目录保留官网线索、文档核验和真实试采的区别。此次未登录这些服务后台、创建 Key、调用业务数据或付费；没有把服务安装到用户环境。平台覆盖、具体字段、费用与分页按当前文档和实际响应核对。

Canopy 部分评价接口涉及目标站点登录 Cookie；商业 API 不保证免登录。用户允许本地登录读取，也不自动允许向第三方传递会话信息。评价继续按原文、ID、分页、样本范围和去重规则审计，销量估算保留提供商口径。

登录请求与 API 提醒在对话中给出。报告保持结果、来源和必要决策条件，不增加失败过程、登录台账或服务推介。早期版本说明涉及获取顺序时，以本节及新手册为准。

## v19 竞争策略与营销模型（2026-11-04）

新增 [竞争策略与营销模型](references/strategy-frameworks.md)，用于确定目标需求、选择竞品、比较商业打法，并把评价和传播证据转成产品与上市建议。

| 模型 | 何时使用 | 分析内容 |
|---|---|---|
| STP：细分、选择、定位 | 产品定义、定位和市场进入 | 目标需求、竞品范围、价格锚点与定位依据 |
| 4P：产品、价格、渠道、推广 | 产品与市场策略 | 产品取舍、成交价格、渠道服务与传播承诺是否一致 |
| AISAS：注意、兴趣、搜索、行动、分享 | 搜索、评价、上市与 KOL 内容研究 | 购买疑虑、比较信息、证明和购买入口 |
| 5A：认知、吸引、询问、行动、拥护 | 品牌信任与口碑研究 | 用户向谁求证、哪些证据建立信任、推荐依据 |
| AIPL：认知、兴趣、购买、忠诚 | 人群分层与运营 | 各阶段内容、触点和行动；有行为数据再分析迁移 |
| GROW 2.0：渗透、复购、价格、新品 | 品牌增长和产品组合 | 增长方向、价格升级、新品增量及旧款替代 |
| FAST：人群规模、关系加深、高价值人群、活跃 | 有合适的人群或会员数据 | 消费者资产与会员经营 |
| AARRR：获客、激活、留存、推荐、收入 | 智能硬件、App、订阅、独立站 | 首次有效使用、后续使用及经营结果 |

产品定义和市场进入任务默认做 STP、4P 检查。传播研究优先用 AISAS，求证与推荐研究可用 5A，人群运营可用 AIPL；同一任务选择一个主路径框架。局部参数、价格或词云任务保持原范围。

公开内容能支持竞品动作、购买信息和体验比较。阶段转化、复购、留存、会员活跃及增长贡献需要对应的人群、行为或交易数据；播放量、粉丝数、好评和销量不能相互替代。GROW 固定采用 2.0 的四项口径，新品效果与其他因素的重叠单独处理。

报告继续使用现有四章结构。正文呈现目标需求、竞品差异、判断依据和行动；不增加模型教程、调用记录、空表或重复分析。用户评价、正负词云和原文证据保留原有要求。中文直接写清对象、比较和建议，删去模板转折、抽象口号和重复总结。

方法参考 AQA 的 STP 指南、Amazon Ads 的 4P 说明、电通 AISAS、科特勒 5A、阿里云 AIPL、天猫与贝恩 FAST/GROW 2.0，以及 Dave McClure 的 AARRR。各项来源链接、版本与 3C 适配说明见 [模型手册的方法来源](references/strategy-frameworks.md#9-方法来源)。本次新增方法说明及调用规则，未改动采集脚本。

## v18 海外评价采集与精简报告（2026-11-04）

在 v17 国内采集能力基础上，新增 [海外评价采集手册](references/overseas-review-collection-playbook.md)，完整保留国内平台能力。

| 覆盖范围 | 已纳入的重点候选 |
|---|---|
| Amazon | 欧洲主要国家站、日本、澳大利亚、新加坡、印度；美国等作为独立市场对照 |
| 欧洲电商 | MediaMarkt/Saturn/MediaWorld、Fnac/Darty、Boulanger、Cdiscount、bol、Coolblue、Currys、Argos、Allegro、Alza、eMAG、Digitec/Galaxus、北欧当地零售商 |
| 亚太电商 | 日本楽天/Yahoo Shopping/Yodobashi/Bic Camera；韩国 Coupang/Naver/11st/Gmarket；东南亚 Shopee/Lazada/Tokopedia/TikTok Shop；澳新 JB Hi-Fi/Harvey Norman/The Good Guys/PB Tech/Noel Leeming；港台地区补充渠道 |
| 印度电商 | Amazon.in、Flipkart、Croma、Reliance Digital、Vijay Sales |
| 社媒 | Facebook、Instagram、TikTok、YouTube；官方内容、用户体验与观众评论分别处理 |
| 论坛 | Reddit、XDA、Head-Fi、Audio Science Review、AVForums/AVS Forum、ComputerBase/Hardwareluxx，以及欧洲、亚太、印度本地数码/优惠社区 |

目录用于按目标市场发现评价来源，不是市场份额排名；每次报告需核对目标型号、当地销售版本、可见评价入口和实际可采数量。明确区分 `route_only`（待验证路线）、`docs_verified`（文档核验）和 `sample_verified`（真实试采通过）。

这次同时更新了工具：

- 增加 `amazon_dom` 读取模式，提取当前可见评价 ID、原文、评分、日期和明示验证标记；页面 AI 总结不进入词频。
- 增加 YouTube 官方评论线程/回复、Reddit Listing、Discourse 论坛导出解析；保留父回复关系，跳过已删除内容和未展开占位，剔除 HTML、Markdown、BBCode 引用，兼容小数时间戳。它们解析已取得的导出文件；实际获取路线见海外手册。
- 词云按产品、平台、人群、站点国家及明示评价来源国分组；来源国未知就保留未知，不把英语评论当作某国买家。
- 记录零售商转载来源、原始评价 ID 与转载重叠组，避免把多平台展示量相加当独立用户。星级、点赞和论坛投票使用不同字段。
- YouTube 补齐官方公开评论 API 的分页和回复执行步骤；Facebook/Instagram/TikTok 补齐公开浏览器、现有工具、账号授权和第三方来源边界。获取顺序按 v20 执行，登录后支持断点恢复。

来源与适配细节见 [海外手册](references/overseas-review-collection-playbook.md) 和 [内置适配器说明](references/bundled-review-adapters.md)。36 项离线回归测试通过（29 项 Python、7 项 Node），覆盖读取、规范化、审计、去重、国家分组与词频链路。`tests/` 中合成样本仅用于测试，不能作为报告中的用户证据。尚未在所有国家平台进行账号或付费端到端实采。

### 最终报告更直接

新增 [报告整洁性与表达规范](references/report-editorial-standard.md)，并同步修正主流程、四章模板、评价标准和数据工具路由：

- 正文只保留结论、关键数据、竞品对比和产品/营销动作。来源链接、日期、单位、样本口径、估算标签及重大决策边界继续保留。
- 采集步骤、接口状态、登录尝试、失败原因、数据缺口清单和采集计划放在内部 `work/`；不进入正文、附录、折叠区或隐藏 HTML。
- 数据不足时删去无结论的分析项；必要对比单元格使用简短未核实标记。不得补造数字、词云，也不得隐藏影响建议的证据限制。
- 评论证据充分时，独立评价章节、正负词云、主题矩阵、原文和产品动作继续保留，精简重复文字。
- 删去“不是……而是……”“不仅……更……”等模板句和泛化套话，避免同一结论反复总结。
- 默认仅交付一份最终报告及必要静态资源。原始数据、审计、断点、编码表和草稿保留在内部目录，不随报告默认打包；用户明确需要时可另行提供。

## v17 评价采集与词云优化（2026-11-04）

这次针对“评价页面抓取失败，最后只有数据缺口”的实际问题补充了可执行能力：

- 新增拼多多、淘宝/天猫、京东、抖音电商、小红书、微博、抖音内容区的采集手册，说明商品/帖子 ID 核对、懒加载、评论容器、二级回复、虚拟列表和断点续采。
- 明确自主获取优先：先查公开原文、已加载数据、渲染浏览器、非商业 Skill/MCP、已有导出和会话。必要信息仍缺时必须请求用户协助登录/验证；获得同意后核验会话并恢复断点，商业 API 在后续阶段评估。
- 内置从 BrowserAct 公开 Skill 改编的淘宝评价、小红书评论、公开电商评价读取模式。具体实现、锁定版本和 MIT 许可见 [内置适配器说明](references/bundled-review-adapters.md) 与 [许可原文](third_party/browseract-LICENSE.txt)。只打包评价读取所需部分，没有捆绑发布、互动或完整第三方浏览器服务。
- 修复评价语料审计：遍历多个数据分支与回复、不再误取用户对象的 ID、保留有意义中文短评、优先保留重复抓取中的完整版本、阻止无来源/混合人群直接生成统计词云。
- 新增规范化与词频脚本。每个词必须在对应真实原文中出现，按独立评论计数，保留否定词，分买家评价、社媒亲身体验、讨论评论呈现。

截图中的 `HTTP 200 空壳`、`302 登录跳转`、`缺少 productId`、`网络 000` 和 `没有 API Key` 在新版中对应不同恢复路径。它们不能单独支持“平台关闭评价”或“所有来源都被封锁”的结论。

这些能力依赖运行 Agent 的实际工具：浏览器脚本需要浏览器执行权限；外部 MCP/API 需要真实连接或凭证。只有文档核验的来源会标为 `docs_verified`，真实试采通过后才标 `sample_verified`。本次脚本使用合成测试样本验证，未宣称已在这些平台账号下完成批量实采。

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

分析以电商指标、技术参数、用户价值和市场证据为基础。产品定义与市场进入任务加入 STP、4P 检查；具备 App、订阅或独立站业务时，再按实际行为调用增长模型。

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
| [coreyhaines31/marketingskills - competitor-profiling](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling) | 统一竞品档案、事实优先、原始资料留存 | 转化为字段标准化、证据等级与内部缺口台账 |
| [coreyhaines31/marketingskills - competitors](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitors) | 对比页、替代方案、battle card | 转化为 3C 产品的竞品战卡和「如何竞争」建议 |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | 竞争格局、feature matrix、pricing landscape | 转化为价格带、功能簇、产品机会和战略威胁判断 |
| [hoolulu/deep-research](https://github.com/hoolulu/deep-research) | 中文深度调研、多语言资料整合、行业研究 | 转化为国内外资料并行、市场差异和证据链意识 |
| [Ericyoung-183/alpha-insights](https://github.com/Ericyoung-183/alpha-insights) | 分阶段商业分析、证据分级、洞察到报告的链路 | 转化为「Intake -> Normalize -> Matrix -> Analyze -> Synthesize」流程 |
| [firecrawl/cli](https://github.com/firecrawl/cli) | 搜索、抓取、网页结构化采集 | 转化为后续抓取竞品官网、Listing、评论和参数页的建议路径 |
| [ScrapeGraphAI/just-scrape](https://github.com/ScrapeGraphAI/just-scrape) | 结构化网页抓取 | 转化为补齐价格、参数、库存、促销、评论等字段的采集思路 |

上述早期项目只作为分析方法参考。v17 内置浏览器评价读取器另行改编了 BrowserAct（MIT）的部分实现，并随包保留版权与许可，详见内置适配器说明。MediaCrawler 的公开说明限制商业使用，因此没有将其代码或执行依赖捆入本商业竞品分析 Skill；未确认许可的项目只做来源选型参考。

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

这些工具需要 LinkFox API Key，并可能消耗积分。内部证据台账记录工具、提供商、站点、查询参数、日期范围、调用日期、原始响应、积分成本和置信度；报告仅显示来源、期间、指标口径及必要估算标记。不同提供商对同一 ASIN/渠道/周期的估算只能做敏感性对比，不能相加。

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

这些来源都是可替换的数据适配器。无论使用商业提供商、平台导出还是浏览器采集，都经过同一条链路：`商品身份冻结 -> 评价总量口径 -> 来源/分页验证 -> 分层采集 -> 跨页跨源去重 -> 完整性与偏差审计 -> 词云和主题分析`。没有真实原始记录时不生成评价数据；必要信息仍缺时，按 v20 顺序请求用户协助，再评估商业方案。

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
│   ├── data-acquisition-fallback.md
│   ├── strategy-frameworks.md
│   ├── ecommerce-search-sales-tool-routing.md
│   ├── market-entry-method.md
│   ├── output-templates.md
│   ├── review-collection-source-routing.md
│   ├── china-review-collection-playbook.md
│   ├── overseas-review-collection-playbook.md
│   ├── bundled-review-adapters.md
│   ├── review-intelligence-standard.md
│   ├── report-editorial-standard.md
│   └── report-production-standard.md
├── third_party/
│   └── browseract-LICENSE.txt
├── tests/
│   ├── test_review_pipeline.py
│   └── test_browser_review_capture.cjs
└── scripts/
    ├── audit_review_corpus.py
    ├── browser_review_capture.js
    ├── normalize_review_export.py
    ├── overseas_feedback_adapters.py
    ├── build_review_terms.py
    └── inspect_3c_matrix.py
```

### `SKILL.md`

Skill 主入口。定义什么时候应该触发这个 skill，以及 Codex 应该如何执行 3C 竞品分析。

核心流程：

1. Intake：确认品类、市场、平台、目标用户和决策目的
2. Normalize Evidence：把表格和网页证据转成统一字段
3. Route Data Tools：按自主获取、用户协助登录、商业 API 的顺序选择适配器；核对市场、指标、成本和证据等级
4. Build Market Lens：建立国家/平台/渠道/合规的市场层；策略任务用 STP 核对目标需求与竞品范围
5. Build Matrix：建立 3C 竞品矩阵
6. Analyze：先审计评价语料，再比较价格、参数、销量和体验；用 4P 检查产品、价格、渠道与推广是否协调
7. Demand/Lifecycle/Marketing：区分实销、估算与代理指标，分析生命周期、定位、受众和上市内容；按问题及数据条件选用路径或增长模型
8. Synthesize：按任务输出最终结论、机会点、价格可行性和渠道策略；证据缺口与采集计划留在内部

做完整海外市场进入报告时，skill 会优先采用这条证据链：

```text
市场与目标需求 -> 平台/渠道格局 -> 品类与品牌集中度 -> 竞品范围与矩阵 -> 价格带 ->
评论痛点/用户场景 -> 我方定位与产品取舍 -> 价格/渠道/推广检查 -> 本地化话术与上市动作
```

网页报告、可打印报告和完整市场进入报告采用四章式阅读结构：

```text
封面与目录 -> 第一章 市场概览 -> 第二章 品类与竞品 ->
第三章 产品卖点与差异化 -> 第四章 市场进入策略 -> 最终进入决策
```

每一张关键表都要求说明国家/渠道、采集周期、单位、来源和证据等级，并把「观察到的事实」「估算」「建议」「待验证」分开。没有可靠来源的市场份额、月销量、差评率、受众比例或预算比例不会被伪装成事实；排名、评论增速、网站访客和创作者粉丝也不会被改写成销量或购买者画像。

存在可用评论语料时，用户评价与价格、参数、销量并列为核心章节。完整报告必须提供正向购买触发词云、负向痛点词云、主题情感矩阵、竞品差异、原文证据和产品/Listing/服务动作；评论部分原则上不少于第二章分析内容的 20%。

## 用户评价与词云

词云展示逐条评论中反复出现的购买动机和使用痛点，与样本口径、主题情感表和原文证据配套使用，不能脱离数据单独得出结论。

### 先把评价收集完整

- 先核对商品 ID、父子体/变体、国家站点、店铺和评论总量口径，再采集文本。
- 先尝试公开原文、已加载数据、渲染浏览器、非商业工具和已有会话/导出。必要原文仍缺时必须请求用户协助登录/验证；其拒绝、确认无法交接或登录后仍失败，再提示商业 API。LinkFox 或其他工具实际返回评价级文本、稳定 ID 和分页状态后才能作为语料来源。
- 同时覆盖 1–2 星、3 星、4–5 星，近期与有用/置顶排序，以及主要时间段、变体和本地语言；只抓差评可以发现问题，但不能计算自然差评率。
- 记录每一页的页码/游标、筛选条件、返回条数、新增去重条数、费用、原始文件和停止原因。来源上限、登录墙、预算结束和真实翻到底必须区分。
- 对跨页、跨来源和翻译后的重复评价先去重。评价 ID 优先；没有 ID 时才用原文、评分、日期、变体和站点生成可复核哈希。
- 运行 `scripts/audit_review_corpus.py` 后，按 `census_like / broad_stratified / directional / limited / unusable` 标记完整性，再决定能否输出词云。

完整报告在取得审计合格、满足编码与样本阈值的逐条原文后，必须同时呈现以下内容。仅有汇总主题导出时，可以引用为提供商主题洞察，不能补成逐条原文或独立评论词频。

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
- 每张词云用简短图注标注市场、平台/人群、期间、有效/编码样本量、语言和权重方法，必要时注明探索性或筛选偏差，并提供可读的关键词明细表。完整词典、停用词版本和采集审计留在内部。

### 样本边界

| 去重并编码后的评论数 | 可使用方式 |
|---|---|
| 少于 20 条 | 仅保留有决策价值的少量样本观察和原文，或省略无结论的词云区；不输出统计词云。 |
| 20–49 条 | 可做探索性词云，明确标注样本有限，不用于强结论。 |
| 50–99 条 | 可用于方向性判断，并与参数、价格和销量等证据交叉验证。 |
| 100 条及以上 | 较大的方向性语料；是否稳健还需核对来源、时间、星级、变体与筛选覆盖，不能单凭数量判断。 |

词云中的“大词”只代表在已采集语料中的相对高频，不等于销量、市场份额或全体消费者的偏好。数据不足时不补写统计结论；采集缺口和下一步计划保存在内部，报告只保留必要结果状态和决策限制。

### 采集与词频工具

[国内采集执行手册](references/china-review-collection-playbook.md) 和 [海外采集执行手册](references/overseas-review-collection-playbook.md) 说明各市场入口与失败恢复；[内置适配器说明](references/bundled-review-adapters.md) 提供实际调用与规范化/词频编码格式。

```bash
python scripts/normalize_review_export.py raw-batches.json --metadata verified-metadata.json --out normalized.jsonl
python scripts/audit_review_corpus.py normalized.jsonl --stop-reason target_reached --out review-audit.json
python scripts/build_review_terms.py normalized.jsonl --codes coded-terms.json --out wordcloud-data.json
```

先保存真实原文，再逐条编码短语；`coded-terms.json` 里的词必须确实出现在原文。买家评价、社媒体验、讨论评论各自有独立分母和词云；国内反馈不能充当日本等海外市场的当地买家样本。`broad_stratified` 需要分析人员复核采样结构，脚本采用保守等级；`census_like` 另外要求末页证据引用。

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

输出模板。规定分析报告、市场概览、竞品矩阵、价格/spec map、评论痛点、价格可行性、卖点话术、市场进入策略、洞察卡片、battle card 和产品机会 memo 的结构。缺口台账、评价完整性审计属于内部工作模板，不默认进入最终报告。

每条结论应说明：

- 证据是什么
- 用户价值是什么
- 产品含义是什么
- 定价/Listing/研发/供应链/渠道/合规下一步该做什么

### `references/market-entry-method.md`

市场进入型竞品分析方法。用于国家/地区市场、平台渠道、本地化卖点、KOL矩阵、合规和上市节奏相关任务。

### `references/strategy-frameworks.md`

竞争策略与营销模型的使用手册。说明各模型的任务入口、证据要求、3C 适配和报告位置，附公开方法来源。

- STP 用于目标需求、竞品选择与定位；4P 检查产品、价格、渠道和推广之间的关系。
- AISAS、5A、AIPL 共用官网、上市、达人和评价记录，按问题选择一个主框架。
- GROW 2.0 区分渗透、复购、价格和新品机会，检查 SKU 结构、促销、旧款替代和因素重叠。
- FAST 要求人群/会员口径；AARRR 要求符合实际业务的激活事件、留存队列和交易口径。
- 公开资料用于有依据的动作与体验比较。量化指标必须有来源、人群、期间、事件定义和分母。
- 模型结论归入现有四章，保留独立评价分析和词云，不为模型新增重复章节。

### `references/demand-lifecycle-marketing-method.md`

全球通用的数据与营销情报方法。它规定：

- 如何按 A1/A2/B1/B2/C/D 区分实销、平台实售、第三方估算、排名模型和公开代理指标
- 如何在 Amazon、eBay、Shopee、TikTok Shop、日韩/中国平台及线下零售间映射数据源
- 如何用统一字段做价格带销量、生命周期量价趋势、评论主题与词云
- 如何严格区分实际购买者、品类购买者、网站访客、品牌粉丝和创作者受众
- 如何按可复核时间窗采集官网定位、上市传播节奏以及 KOL/KOC 内容样本
- 如何复用这些记录做购买路径和增长分析，并区分内容意图、可见动作和实际结果
- 数据不足时内部记录缺口与采集方案，正文保留必要口径及重大限制，不得补写数字

### `references/ecommerce-search-sales-tool-routing.md`

电商搜索、销量查询、预测和导出工具的统一路由。它规定：

- 如何把 LinkFoxSkill CLI 和各个第三方 Skill 作为 3C 分析的数据适配器
- Amazon、淘宝/天猫、1688 应该按什么顺序发现商品、核实 Listing、查询销量和补充时间序列
- ClawEC、Canopy、Jungle Scout、SellerSprite、EarlyData、店雷达等字段分别属于实销、公开计数、第三方估算还是代理指标
- 如何记录 API/Skill 来源、查询参数、原始响应、积分成本、缓存和重叠渠道
- 为什么同一 ASIN 的多个估算不能相加，以及如何把差异转成敏感性区间
- 什么时候允许做销量预测，如何记录历史/工具不足，避免无依据的预测结果

### `references/data-acquisition-fallback.md`

数据获取和用户协助的统一规则，包含五个 API 服务的官网、后台、公开文档、候选字段及核验状态。

- 自主获取失败后必须请求用户协助登录/验证，提供可执行入口；无交互环境仍需给出会话接续或导出方案。
- 区分同意、待回复、拒绝、确认无法交接和登录后失败，不把沉默当拒绝，不反复索要已拒绝的同范围授权。
- 用户拒绝后继续 API 选型，先提示最匹配的服务、字段和费用。登录、会话转交与费用分别按实际授权执行。
- API 返回仍需经过身份核对、原文检查、分页、去重和语料审计。接口候选、文档支持和真实调用结果分别记录。
- 登录和 API 提醒在对话中给出；完整过程保留在内部，报告只展示结果。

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

### `references/report-editorial-standard.md`

最终报告的内容与语言检查标准。要求结果优先、来源简注、结论不重复，删除过程、失败原因、空章节和套话；将审计与缺口资料留在内部，保留影响决策的限制。适用于网页、PDF、演示型报告和决策摘要。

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

早期日本 5000mAh 超薄磁吸充电宝网页示例，仅供参考章节、产品矩阵和来源组织方式。它保留了旧版的数据缺口及采集计划写法，已被 v18 的整洁性规范替代；新报告不得照搬这些过程区块。示例中的历史数据不作为当前市场结论。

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

需要定位与上市分析时：

```text
用 $3c-digital-competitor-analysis 分析日本超薄磁吸充电宝。
先判断目标需求和竞品范围，再比较产品、价格、渠道与推广。
结合用户评价、搜索问题和测评内容，给出定位、卖点和上市建议。
报告保留来源与关键数据，语言直接，同一结论只解释一次。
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
- 内部数据缺口清单（用户明确要求时另行提供）
- 国内外市场差异分析

## 设计立场

这个 Skill 为产品经理、跨境运营、硬件规划和市场研究提供统一的比较口径与决策依据。

好的 3C 分析应该能回答：市场为什么买、竞品为什么赢、参数为什么重要、我们应该做什么。
