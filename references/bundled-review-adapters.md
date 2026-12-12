# 内置评价采集适配器

本 Skill 将评价读取能力内置在 `scripts/browser_review_capture.js`，并提供 `scripts/overseas_feedback_adapters.py` 解析已取得的海外结构化导出。无需把不相关 Skill 全部加载到上下文。页面读取需要宿主浏览器执行能力；解析导出只需 Python 标准库。仅安装本 Skill 不会自动获得登录、MCP、API Key 或付费接口。

## 来源与本地文件

| 内置模式 | 参考的外部 Skill/脚本 | 本地改编 |
|---|---|---|
| `taobao_dom` | [BrowserAct 淘宝评价 Skill](https://github.com/browser-act/skills/tree/2d0b1ed802c357abf44e7bc7302ceb62a5ac915b/solutions/ecommerce/taobao-product-reviews) | 评价区懒加载、已购规格和正文抽取；去掉昵称采集及整张卡片文本兜底，保留可覆写选择器 |
| `xhs_state` | [BrowserAct 小红书详情/评论 Skill](https://github.com/browser-act/skills/tree/2d0b1ed802c357abf44e7bc7302ceb62a5ac915b/solutions/social-listening/xiaohongshu-note-detail) | 读取页面已加载的评论与回复、游标状态；去掉昵称、头像、用户 ID 和 IP 地域；校验输入与大整数 ID |
| `public_jsonld` / `dom` | [BrowserAct 通用电商评价 Skill](https://github.com/browser-act/skills/tree/2d0b1ed802c357abf44e7bc7302ceb62a5ac915b/solutions/ecommerce/ecommerce-reviews) | 读取公开 Review 标记或按当次 DOM 选择器采集；JSON-LD 标为内嵌样本，页码缺失不认定结束 |
| `amazon_dom` | 同上 BrowserAct 通用电商评价实现 | 读取当前页面实际可见的评论 ID、正文、评分、日期、变体、明示验证标记及日期文案中的明示来源国（如 `Reviewed in Germany on...` / `日本でレビュー済み`）；缺失标记保留未知，不读取账户资料 |
| 海外结构化导出解析 | [YouTube 官方线程](https://developers.google.com/youtube/v3/docs/commentThreads/list)和[回复](https://developers.google.com/youtube/v3/docs/comments/list)、[Reddit API](https://www.reddit.com/dev/api/)、[Discourse API](https://docs.discourse.org/) | 自行编写的解析器；区分 thread/comment/video ID，保留回复关系，跳过删除/占位节点，剔除论坛 HTML、Markdown 和 BBCode 引用；只解析已有导出，不发起网络请求 |

上游锁定提交：`2d0b1ed802c357abf44e7bc7302ceb62a5ac915b`；核验日期：2026-11-04；许可：[MIT 原文](../third_party/browseract-LICENSE.txt)，版权所有 BrowserAct。上游实现的部分逻辑已改编，原项目的登录优先、反爬/多会话建议及“未找到下一页即结束”等流程未纳入。获取顺序按 `data-acquisition-fallback.md` 执行：自主获取 -> 必须请求用户协助登录/验证 -> 商业 API 备选。

这里只内置评价读取所需部分，未捆绑 BrowserAct CLI 的完整浏览器管理、发布、互动或验证码能力。京东、拼多多、抖音、微博没有因此自动获得专用已验证接口；它们使用 `dom` 模式及平台手册，或连接文档已验证的第三方工具。

## 怎么执行

1. 按国内或海外手册查找公开页面及非商业读取工具，打开精确商品/帖子目标。自主路径仍无法取得必要信息时，必须请求用户允许并协助登录/验证；等待答复后按 `data-acquisition-fallback.md` 继续。现有商业适配器和试用额度不能跳过该请求。
2. 按宿主浏览器工具要求读取脚本并把它作为函数运行，例如 Playwright 的 `page.evaluate(function_source, config)`。不同宿主传参方式以实际 schema 为准。不要把浏览器 JS 交给 PowerShell 的 `eval`，不要沿用上游 Bash 命令替换语法。
3. 配置中的商品和渠道元数据必须来自当次核验；`product_match_status` 缺省为 `unverified`，不能为凑样本自动设为 `exact`。
4. 输出 `records` 每批立即保存；将返回的延续游标只用于下一步读取。证据台账去除令牌和密钥，报告只引用干净链接。
5. 真实滚动/点击下一页由浏览器工具完成；脚本只读取。DOM 模式不会自动穿过 iframe 或 shadow root，必须先选择正确浏览器上下文。
6. 先核对数条原文，再扩批。`sample_captured` 只代表取到了样本；`terminal_state_proven` 始终为 false，需要额外的末页证据。

以下配置是结构示例，必须替换成真实目标和当次选择器，不是评价数据：

```json
{
  "mode": "dom",
  "marketplace": "JD",
  "country_or_region": "CN",
  "product_key": "已核对的完整型号",
  "product_match_status": "exact",
  "feedback_type": "ecommerce_review",
  "listing_id": "真实商品SKU",
  "scope_selector": "当次真实评价容器选择器",
  "card_selector": "当次真实评价卡片选择器",
  "body_selector": "当次真实评价正文选择器",
  "page_or_cursor": "1",
  "snapshot_path": "本批次保存的页面快照路径"
}
```

`taobao_dom` 有从上游提炼的选择器候选，但布局变化需覆盖；`xhs_state` 要求真实 `content_id` 和该笔记已正常加载；`public_jsonld` 可能只有几条，不是分页数据源。

Amazon 页面可用 `mode=amazon_dom`。Facebook/Instagram/TikTok/YouTube 或论坛的可见页面使用 `dom`，选择器必须当次观察；未内置未经验证的通用私有接口。链接清理会保留 YouTube `v/lc` 和 Facebook 帖子/评论身份参数，移除追踪和敏感参数。

YouTube 原始 `commentThreadListResponse` / `commentListResponse`、Reddit Listing 和 Discourse `post_stream` 可直接交给规范化脚本。回复导出缺 `videoId` 时用已经核对的 `content_id` 元数据补齐。Discourse 必须补真实论坛站点，不把所有论坛当一个平台；HTML 引用块（含归属标题）、原始 Markdown 引用行及 BBCode 引用块会剔除，仍需抽样复核平台特殊格式。未修改的原始批次保留在内部，`quote_handling` 记录清理方式。Meta/第三方导出需要确认评论原文字段映射，不能把错误响应的 `message` 当评论。

## 导出、审计、词频与词云渲染

```bash
python scripts/normalize_review_export.py work/raw-batches.json --metadata work/verified-metadata.json --deduplicate --out work/normalized.jsonl
python scripts/audit_review_corpus.py work/normalized.jsonl --stop-reason target_reached --out work/review-audit.json
python scripts/build_review_terms.py work/normalized.jsonl --codes work/coded-terms.json --stop-reason target_reached --out work/wordcloud-data.json
python scripts/render_wordcloud_html.py work/wordcloud-data.json --translations work/translations.json --period "2026-01~2026-10" --out work/wordclouds.html
```

`verified-metadata.json` 仅补充已确认的渠道、产品、语料类型、来源 URL 等字段（支持常见字段别名映射，未知键会在输出中提示），不覆盖原记录里的真实值；开启 `--deduplicate` 时会先合并同键重复抓取的真实元数据，再回填缺省元数据。社媒正文需要先核对亲身体验、作者角色与合作标记。评论级字段为未知时保持空值。

`coded-terms.json` 是 Agent 逐条阅读真实原文后生成的编码，格式如下；条目里的 `record_key` 来自规范化输出，`terms` 可以为空，表示已经编码但没有可用产品短语：

```json
[
  {
    "record_key": "规范化文件中的真实record_key",
    "terms": [{"term": "原文中确实存在的短语", "polarity": "negative", "aspect": "heat"}]
  }
]
```

词频脚本逐条检查短语确实出现在对应原文（兼容空白归一化与拉丁语系大小写归一化），按评论去重、按产品/平台/语料类型/国家分组，并自动输出 `aspect_summary`（各维度正/中/负独立提及数）与 `balanced_multi_sku`（同范围跨 SKU 等权均值）。随后可用 `scripts/render_wordcloud_html.py` 确定性生成无重叠、移动端与打印兼容的正负双词云及配套明细表；未通过 `word_cloud_gate` 或 `coded_n < 20` 时自动拦截统计词云输出。

以上规范化、审计和编码文件保存在内部工作目录。最终报告按 `report-editorial-standard.md` 只展示有用的评价结果、简短样本注释和来源，不展示采集日志、失败原因或完整审计表。

海外词频还按 `country_or_region` 和 `review_origin_country` 分组。前者是站点/渠道国家，后者只有平台明示或可靠原文自述才填写。未知来源地保留 unknown；不得把英语评论自动归入美国、英国或印度。已知转载用 `original_source + original_review_id` 在同一范围内去重；跨站分组保留 `syndication_group_id`，综合视图另行消除重叠。
