# 海外电商、社媒与论坛评价采集手册

用于欧洲、亚太、印度等目标市场的 3C 竞品用户反馈。中国平台继续使用 `china-review-collection-playbook.md`；通用来源/分页/审计使用 `review-collection-source-routing.md`。本手册的地区清单是按目标市场选源的候选目录，不是市场份额排名，也不代表每个平台已完成实采。

获取顺序以 `data-acquisition-fallback.md` 为准：自主获取 -> 必须请求用户协助登录/验证 -> 商业 API 备选。该顺序适用于电商、社媒和论坛；现有商业 Key、套餐和试用额度不跳过登录协助。

## 选择渠道与自主获取顺序

1. 明确目标国家/地区、品类、品牌与完整型号；按当地官方型号、EAN/GTIN/UPC、容量/功率/代际核对，区分区域版本、进口版和翻新/二手。不能仅靠相似产品名合并。
2. 从下面目录选当地实际销售该型号的电商，再选相关本地社媒/论坛。完整报告优先争取不同类型的独立来源；有缺口时记录覆盖，不把候选平台全部视为已访问。
3. 先读公开原文、公开 Review 标记、正常加载到页面的数据，再用可渲染浏览器；检查非商业评价 Skill/MCP、不新增费用的平台官方接口、已有导出和会话。可用样本先逐批保存。
4. 必要信息仍缺时，必须请求用户允许并协助登录/验证，给出目标链接和可用交接方式并等待答复。复用国内手册的同会话核验与断点续跑；无交互环境也不能略过请求。
5. 用户拒绝、确认无法交接或登录后仍无法获取时，再提示匹配的商业 API。每条路线记录能力及实际状态；没有答复不算拒绝，付费调用另按服务、范围和预算授权。

采集统一分成 `ecommerce_review`（商品买家评价）、`social_experience`（明确亲身体验）和 `social_comment`（讨论/回复）。论坛同样使用后两类并记录 `channel_family = forum`。卖家评分、公司服务评价、App 商店评分不替代具体硬件商品评价。

## 电商候选目录

下列官网链接供发现真实商品页；除专门注明的文档外，状态均为 `route_only`。当次任务必须核对运营国家、可见评价入口、商品身份与分页。相同品牌的不同国家站点分别保存。

### Amazon：跨地区基础源

| 目标地区 | 国家站点候选 | 核验和采集 |
|---|---|---|
| 欧洲 | [英国](https://www.amazon.co.uk/)、[德国](https://www.amazon.de/)、[法国](https://www.amazon.fr/)、[意大利](https://www.amazon.it/)、[西班牙](https://www.amazon.es/)，按目标扩展其他当地站点 | 同站 ASIN、父子体、卖家、当地版本；从商品页评价区及实际“全部评价”入口进入 |
| 亚太 | [日本](https://www.amazon.co.jp/)、[澳大利亚](https://www.amazon.com.au/)、[新加坡](https://www.amazon.sg/) | 国家域名不等于所有评价均来自当地；分离 global reviews / translated reviews |
| 印度 | [Amazon India](https://www.amazon.in/) | 版本/卖家/容量与当地保修；区分 Ratings 总人数和 Reviews 文本数 |
| 补充对照 | [美国](https://www.amazon.com/)等其他真实销售站点 | 只能作为跨市场对照，不能补入目标国家分母 |

Amazon 执行路线：

1. 公开商品页能看到原文时，使用 `browser_review_capture.js` 的 `amazon_dom`；可见片段标为 inline sample。页面 AI 总结与星级总数不进入原文词频。
2. 从真实页面进入完整评价列表，记录最近/有用排序、星级筛选、变体与评论显示国家。跨国评价和 Vine/激励标记分别留存。
3. 列表要求登录时，先保存公开样本并核对已有会话/导出和非商业路径；必要原文仍不足时必须请求用户登录/验证。其拒绝、确认无法交接或登录后仍失败，再提示 Canopy/Rainforest 等商业候选；接口的 Cookie 要求和费用另行核对。
4. [Canopy 评价文档](https://www.canopyapi.co/amazon-reviews-api) 当前区分 top reviews 与分页列表，并说明某些站点/端点还有 cookie 依赖；不能宣传成所有站点均免登录、无限量。按当前套餐/文档核对。
5. [Rainforest 评论参数](https://docs.trajectdata.com/rainforestapi/product-data-api/parameters/common) 提供评论请求，实际站点、页码、筛选、费用与返回上限要再次验收。同一 ASIN 多来源先去重。
6. [Amazon Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api) 是授权 Sellers/Vendors 的主题洞察能力，不是任意竞品评论全文接口；站点与语言限制按当前官方文档执行。

### 欧洲：补充当地平台

| 国家/子区域 | 重点候选入口 | 主键与评价边界 |
|---|---|---|
| 德国/奥地利及当地国家站 | [MediaMarkt](https://www.mediamarkt.de/)、[Saturn](https://www.saturn.de/)，意大利对应 [MediaWorld](https://www.mediaworld.it/) | 国家站 SKU + EAN；同集团不等于评论独立，检查转载来源 |
| 法国 | [Fnac](https://www.fnac.com/)、[Darty](https://www.darty.com/)、[Boulanger](https://www.boulanger.com/)、[Cdiscount](https://www.cdiscount.com/) | 商品 fiche/SKU、EAN、marketplace 卖家；区分商品和配送/服务评价 |
| 荷兰/比利时 | [bol](https://www.bol.com/)、[Coolblue](https://www.coolblue.nl/)及当地站 | 商品 ID/EAN、当地语言版本；店铺评价不混入商品体验 |
| 英国 | [Currys](https://www.currys.co.uk/)、[Argos](https://www.argos.co.uk/) | 具体型号、产品代码与评论来源；有些组件由第三方托管 |
| 波兰及中东欧目标国家 | [Allegro](https://allegro.pl/)、[Alza](https://www.alza.cz/)、[eMAG](https://www.emag.ro/)的当地站 | offer ID 与 catalog product ID 不同；卖家评分与 catalog 商品评价分开 |
| 瑞士/德语区补充 | [Digitec](https://www.digitec.ch/)、[Galaxus](https://www.galaxus.ch/)及当地站 | 商品 ID/EAN；Q&A、社区讨论与评价分开 |
| 北欧补充 | [Elkjøp](https://www.elkjop.no/)、[Elgiganten](https://www.elgiganten.se/)等目标国家站 | 本地货号、语言与实际销售版本；不由品牌覆盖范围推断评价国别 |

通用动作：真实商品页 -> 评分链接/Reviews/Avis/Bewertungen 等当次可见入口 -> 同意与本任务有关的必要显示设置 -> 查看排序/星级/变体 -> 每批保存 -> 下一页/加载更多。不要代替用户选择未经授权的追踪同意；可拒绝非必要追踪时优先使用该选项。

若页面正常加载 Bazaarvoice、PowerReviews、Yotpo、Judge.me、Reevoo 等组件，先读取可见内容/公开 Review 标记；只有站点公开文档或适用授权支持时才使用对应数据接口，不能把页面中的展示标识当作任意客户的访问权限。

### 亚太：按国家选源

| 国家/子区域 | 重点候选入口 | 主键与评价边界 |
|---|---|---|
| 日本 | [楽天市場](https://www.rakuten.co.jp/)、[Yahoo!ショッピング](https://shopping.yahoo.co.jp/)、[Yodobashi](https://www.yodobashi.com/)、[Bic Camera](https://www.biccamera.com/) | 楽天 `shop:item`、Yahoo 店铺商品代码、零售商商品 ID/JAN；店铺 review 与商品 review 分离 |
| 韩国 | [Coupang](https://www.coupang.com/)、[Naver Shopping](https://shopping.naver.com/)、[11st](https://www.11st.co.kr/)、[Gmarket](https://www.gmarket.co.kr/) | catalog、item、vendor item 层级核对；只保存当次确认的映射，韩文短评保留 |
| 东南亚：新/马/泰/越/菲/印尼 | [Shopee](https://shopee.com/)与 [Lazada](https://www.lazada.com/)的目标国家站；[Tokopedia](https://www.tokopedia.com/)用于印尼；TikTok Shop 按当前支持国家核验 | Shopee 常需 shop+item；Lazada item+SKU+seller；不能把一个国家的接口/商品 ID 直接套到另一个国家 |
| 澳大利亚 | Amazon AU、[JB Hi-Fi](https://www.jbhifi.com.au/)、[Harvey Norman](https://www.harveynorman.com.au/)、[The Good Guys](https://www.thegoodguys.com.au/) | 本地 SKU/GTIN、澳洲版本；注意跨零售商评论转载 |
| 新西兰 | [PB Tech](https://www.pbtech.co.nz/)、[Noel Leeming](https://www.noelleeming.co.nz/) | 本地商品代码、实际文本评价入口；不能用澳洲样本冒充新西兰 |
| 港台地区补充 | [HKTVmall](https://www.hktvmall.com/)、[Fortress](https://www.fortress.com.hk/)、[momo](https://www.momoshop.com.tw/)、[PChome](https://24h.pchome.com.tw/)及当地 Shopee | 区域版本、货源与保修不同；每个地区独立统计 |

运营区域依据可先查 [Shopee 官方帮助](https://help.shopee.ph/portal/4/article/84454) 和 [Lazada 官方介绍](https://www.lazada.com/en/about/)。例如 Lazada 的国家站需要逐一核对；不要默认它在日本、韩国或印度也有当地同款交易样本。

日本 API 注意：[Rakuten 商品搜索官方文档](https://webservice.rakuten.co.jp/documentation/ichiba-item-search) 的评分/评论数不代表提供评论全文；未确认当前官方文档的旧 Review endpoint 不纳入可执行路径。

Tokopedia/TikTok Shop 的共享店铺、共享商品与迁移评论需记录 overlap group；入口不同不代表独立买家语料。参考当前 [TikTok Shop by Tokopedia 条款](https://sf16-draftcdn-sg.ibytedtos.com/obj/ies-hotsoon-draft-sg/magellan_ecommerce/tts_id_term_of_sale.html)，运行时再次核对平台结构。

### 印度

| 平台 | 采集路径 | 必须区分 |
|---|---|---|
| Amazon.in | 上面的 Amazon 路线 | 印度本地评论 vs 全球评论、Ratings vs 文本 Reviews |
| [Flipkart](https://www.flipkart.com/) | 核对真实 `pid` 与商品/规格 -> Ratings & Reviews -> 实际可见排序/星级 -> 逐页或加载更多 | 商品、卖家、履约标签不是同一种指标；不要仅从 star count 推断原文数 |
| [Croma](https://www.croma.com/) | 商品 ID/完整型号 -> 评论组件 -> 正文/日期/评分 -> 批次保存 | 价格/可售受 pincode 影响；为任务选择的地区要留档，不能收集用户私人地址 |
| [Reliance Digital](https://www.reliancedigital.in/)、[Vijay Sales](https://www.vijaysales.com/) | 当地具体 SKU -> 原文入口/嵌入组件 -> 渲染/分页 | 若只有评分、品牌文案或无评论组件，记该入口未取得文本，继续其他平台 |

英文、Hindi、Hinglish、Tamil 等分别保留原文与语言标签；没有可靠语种识别时标 unknown，不强行译成英语后统计。不能用印度裔海外评论替代印度境内样本。

## 海外社媒

所有社媒先发现真实型号相关内容，再读取原帖和评论；官方预热/广告素材属于传播分析，不直接进入用户体验语料。适配器查询只用于定位，实际原文、帖子/评论 ID 与时间必须保留。

| 平台 | 自主获取路线 | 分页、回复与局限 |
|---|---|---|
| Facebook | 公开 Page/帖子/Reel、非商业浏览器/MCP、适用且不新增费用的 Meta API/已有导出 -> 请求登录验证 -> 商业服务候选 | 记录 Page/post/comment ID、评论排序（Relevant/Newest/All 实际可用值）；展开回复。Page 帖子数/评论计数不是评论全文；私人群组不作为公开源 |
| Instagram | 原帖/Reel URL/shortcode、可见评论、非商业工具/已有授权导出 -> 请求登录验证 -> 商业服务候选 | 正文、置顶评论、普通评论、子回复分别记录。专业账号 API 权限不是任意竞品媒体的批量读取权；无 comment 不代表无反馈 |
| TikTok | 真实视频 URL/video ID -> 可见评论和回复、非商业适配器/已有导出 -> 请求登录验证 -> 商业服务候选 | 与中国抖音分开。记录排序、地区可达性、回复上限；公开视频评论和 TikTok Shop 商品评价分别定类 |
| YouTube | 公开视频评论区；已有 API Key 时用下方官方 Data API 路线，不要求用户登录 YouTube | 顶层评论与回复分别分页；视频字幕/博主口播不是观众评论，未经转写不能编写 |

导出到统一字段时，先确认拿到的确实是评论数组：Facebook Graph 评论对象通常将 `message` 映射为 `review_text_original`、`id` 映射为 `review_id`、`created_time` 映射为 `review_date`；Instagram 评论文本/时间按实际 `text/timestamp` 字段核对，父帖 ID 另记 `content_id`。API 错误对象里的 `message`、帖子正文、作者简介不是评论对象。对第三方 TikTok/Meta 输出先检查当次 schema，保留原批次再映射，不固定猜一套字段通吃所有服务。

### YouTube 官方 API：可自主执行的公开评论路径

当已存在可用的 Google 项目 API Key 时，按 [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list) 请求指定 `videoId`，使用 `part=snippet`、`textFormat=plainText`、`maxResults` 不超过 100，按 `nextPageToken` 翻页。可分别采集 `order=time` 与 `relevance`，保留排序偏差和调用额度。

线程内嵌回复不保证完整。根据 `totalReplyCount`，按 [comments.list](https://developers.google.com/youtube/v3/docs/comments/list) 的 `parentId` 另取回复并翻页；同一回复跨两种返回重复时按 comment ID 去重。不要将 thread ID、video ID 或作者 channel ID 当作 comment ID。

Agent 可以自行用当前工具请求这些已记录的官方端点；使用环境变量保存 Key，保存的 URL/参数去除 Key。每批原始响应和请求参数留档，再运行 `normalize_review_export.py`，脚本已支持官方评论线程结构。Key 缺失时记该路线不可用，继续公开浏览器/已有适配器；不是立即要求用户创建 Key 或登录。`commentsDisabled`、视频删除/地区受限、quotaExceeded 分别记录，不能统称抓取失败。

### Meta 与 TikTok 的可用工具边界

- [Meta 官方 Instagram API 集合](https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api) 用于有权限的专业账号与媒体评论管理；区分自有/授权账号和竞品账号。官方文档若限流或不可读，保留证据状态，不猜权限。
- [TikTok Research Tools 说明](https://developers.tiktok.com/products/research-api/) 与 [FAQ](https://developers.tiktok.com/docs/en/research-api-faq) 有资格/用途限制，普通商业竞品调研不默认可以使用研究 API；TikTok 登录并不自动赋予研究接口权限。
- 可选第三方文档入口：[Apify Facebook Comments](https://apify.com/apify/facebook-comments-scraper)、[Instagram Comments](https://apify.com/apify/instagram-comment-scraper)、[TikTok Comments](https://apify.com/clockworks/tiktok-comments-scraper)。这些是第三方、按实际方案计费的数据适配器；核验 input schema、原文/ID/回复字段、source cap、缓存时间、费用和适用权限后，先试采再扩批。不照抄其“无限制”宣传，也不将开发者服务视为平台官方 API。
- GUAIKEI、SocialDataX 的平台/接口候选和核验状态见 `data-acquisition-fallback.md`。本节所有商业来源均在自主获取及用户协助登录有结果后提示，按已授权服务、范围和预算执行。
- 复核了 BrowserAct 的 Instagram 评论、Facebook Page、YouTube 评论 Skills；它们分别依赖登录内部分页、帖子数据或付费模板，不将其原始“缺 Key 停止”“先登录”和“完全不受地区限制”等文案内置为本 Skill 的要求。通用 DOM 读取和本手册路由优先。

## 论坛和垂直社区

按品类与本地语言选择；每个论坛仍要当次核验可达性、板块相关度、使用规则与原帖是否有真实体验。以下是发现入口，不代表评论已经取得。

| 场景 | 候选论坛/社区 | 采集重点 |
|---|---|---|
| 全球综合/品牌/型号 | [Reddit](https://www.reddit.com/)、品牌官方支持社区 | 型号相关讨论串，原帖与楼中楼；品牌回复单独排除 |
| 手机、配件与充电 | [XDA](https://xdaforums.com/)、实际品牌论坛 | 型号/手机系统/固件/配件组合，复现条件与长期使用反馈 |
| 耳机、音箱和音频 | [Head-Fi](https://www.head-fi.org/)、[Audio Science Review](https://www.audiosciencereview.com/forum/)、[AVForums](https://www.avforums.com/)、[AVS Forum](https://www.avsforum.com/) | 测量、编辑测评、厂商回应和用户体验分开；不把专业测量写成消费者投票 |
| 德语区/欧洲本地 | [ComputerBase](https://www.computerbase.de/forum/)、[Hardwareluxx](https://www.hardwareluxx.de/community/)、[HotUKDeals](https://www.hotukdeals.com/)、[Dealabs](https://www.dealabs.com/)、[mydealz](https://www.mydealz.de/) | 德/法/英本地型号；促销串的问价、比价、优惠不等于买后体验 |
| 亚太本地 | [HardwareZone](https://forums.hardwarezone.com.sg/)、[Lowyat](https://forum.lowyat.net/)、[Kaskus](https://www.kaskus.co.id/)、[Pantip](https://pantip.com/)、[Mobile01](https://www.mobile01.com/)、[PTT](https://www.ptt.cc/)、[OzBargain](https://www.ozbargain.com.au/) | 只选目标市场/产品相关板块；地区论坛也可能有海外用户，不能强行认定购买地 |
| 印度本地 | [TechEnclave](https://techenclave.com/)、[OnlyTech](https://onlytech.com/community/)、[DesiDime](https://www.desidime.com/)、相关 Reddit 子社区 | 本地渠道、价格版本、售后；促销讨论和实际体验分开 |

执行：中性型号关键词搜索 -> 原始讨论串 -> 保存主题 ID、每楼/评论 ID、父回复 ID、原文和日期 -> 展开折叠回复、按串内分页 -> 每批去重。引用别人的内容不算新的亲身经历；去掉引用块后保留作者自述，保留引用来源关联。内置解析器处理 Reddit Markdown 引用行、Discourse HTML 引用/归属块与原始 BBCode 引用，仍须抽样复核特殊格式；未经修改的原始批次继续留档。

Reddit 参考 [API 文档](https://www.reddit.com/dev/api/) 与 [当前数据访问说明](https://support.reddithelp.com/hc/en-us/articles/14945211791892)：API/OAuth、商业用途与批准范围需要适用授权；不能把“URL 加 .json”当作永久匿名或商业授权。`more` 节点是尚未展开的回复占位，不是评论原文。没有获准接口时，使用平台允许的公开查看或适用许可数据源，保留可取得的有限证据。

Discourse 论坛参考 [官方 API 文档](https://docs.discourse.org/)；只有站点实际公开/授权时读取 JSON。`post_stream.posts` 可能只是部分帖子，需与 `post_stream.stream` 中的 ID 对照；不能只因一个批次结束就声称全串完整。XenForo/其他论坛用真实页面的主题/楼层 ID 与可见分页，不猜私有接口。

## 跨市场、跨语言与转载去重

- `country_or_region` 表示采集站点/渠道范围；`review_origin_country` 表示平台明确给出的评价原始国家。两者独立。`target_market` 记录分析目标，`country_basis` 记录依据：`platform_label / author_statement / unknown`。语言、IP 代理出口、发布时间、创作者粉丝地域不能替代购买地。
- Amazon global reviews、跨语言自动翻译和其他站点转载，记录 `global_review_flag`、原语言与翻译状态；未知购买地可以做“该站点可见反馈”，不能写成该国买家占比。
- [Bazaarvoice 官方转载说明](https://docs.bazaarvoice.com/articles/ratings-reviews/syndication) 表明同条反馈可显示在不同品牌/零售商网站。记录 syndication/source 标签、原始 review ID、源站与 `syndication_group_id`；有明确映射才合并，不能把不同站点显示量相加当独立消费者。
- 只凭相似文本不能判定刷评、重复用户或跨站转载；先标候选重叠，再复核原 ID、日期、产品和来源。不要合并真实不同用户的通用短评。
- 本地语言原文作为计数主键，中文译文另列。印度 Hinglish/混合语、日韩短句、德语复合词与否定短语分别处理；没有可靠分词器时先人工编码可核对短语，不用空格词频假装完成全部语种分析。
- 词云按 `产品 × 平台 × 语料类型 × 采集站点国家 × 明示评价来源国` 分开；跨渠道综合图需要独立说明平衡权重和去重。不要由全球社媒讨论推出本地销量、年龄性别或满意率。

## 原始输出、恢复与验收

以下采集台账、失败状态、断点与完整审计保存在内部 `work/`，不放进最终报告或默认交付包。报告按 `report-editorial-standard.md` 只展示有依据的结果、简短样本口径、来源和影响决策的限制；数据不足时不写“为什么没抓到”的章节。

每条记录保留原文、评论/主题/父回复 ID、确切型号、来源 URL、原始批次文件、采集日期、排序/过滤、国家/语种依据、转载标记。每批同时记获取数、新增数、下一页/游标、顶层和回复覆盖、来源上限与费用。原生 API 的分页 token 不放进公开报告；Key/cookies 不进归档包。

无登录可读页面使用 `public_jsonld / amazon_dom / dom`；结构化导出使用 `normalize_review_export.py`；按群组运行审计与 `build_review_terms.py`。具体浏览器模式见 `bundled-review-adapters.md`。

验收顺序：原文/ID 匹配 -> 型号/区域版本 -> 原始证据 -> 人群与来源国 -> 顶层/回复分页 -> 转载/重复 -> 编码与词云。必要原文不足且自主路径已试或不可用时，必须请求登录/验证，记录用户选择并按同会话续采；商业 API 依 `data-acquisition-fallback.md` 在后续阶段提示和授权。

资料核验日期：2026-11-04。本文将官网候选、公开文档能力与账号实采分开记录；未进行以上所有国家平台的登录或付费端到端实测，不把文档支持等同运行成功。
