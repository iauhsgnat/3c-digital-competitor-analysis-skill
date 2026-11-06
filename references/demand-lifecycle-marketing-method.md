# Global Demand, Lifecycle, Audience And Marketing Method

Use this reference whenever a 3C competitor report asks for sales, price-band demand, lifecycle trends, review clouds, audience demographics, positioning, launch communications, or KOL/KOC analysis. The method is global: country-specific tools are adapters, not separate methodologies.

For positioning, journey or growth decisions, read `strategy-frameworks.md`. It defines STP/4P checks and when to use AISAS, 5A, AIPL, GROW 2.0, FAST or AARRR. Reuse the evidence gathered here; model selection does not change source quality or metric definitions.

For every missing-data route, follow `data-acquisition-fallback.md`: autonomous collection first, then a required user-login/verification assistance request if necessary information is still unavailable, then commercial API proposals after the user's refusal, confirmed unavailable handoff or unsuccessful login. Evidence grades do not set the execution order. Existing provider keys and trial credits do not skip the assistance step.

## Non-Negotiable Rule

Never invent a number, fill a missing series with intuition, or present an estimator as actual sales. Every quantitative output must retain product and variant identity; country, platform, currency, and period; source URL/export and collection date; metric definition; sample size and coverage; method and confidence; and a reproducible calculation path. Record unavailable/incomparable fields in internal evidence. Apply `report-editorial-standard.md` to final outputs: omit unsupported analysis, use short markers only in necessary cells, and retain material decision conditions without acquisition-failure explanations.

## 1. Universal Evidence Ladder

| Tier | Meaning | Examples | Allowed Output |
|---|---|---|---|
| A1 | Actual first-party transactions | seller/vendor export, retailer POS, settlement | observed units/revenue |
| A2 | Platform actual sold records | eBay Product Research; period-defined sold count | observed platform units within stated coverage |
| B1 | Retail panel or marketplace model | NIQ/GfK, Circana, Nint | provider-labeled estimated sell-out/sales |
| B2 | Rank/listing estimator | Amazon BSR model; Keepa history | low/base/high estimate, never exact fact |
| C | Public demand proxy | rank, review growth, stock-outs, search interest | demand index or trend only |
| D | Unsupported claim | copied claim, undated screenshot, AI summary | exclude from conclusions |

Do not add A1/A2 values to B1/B2 estimates unless overlap, variant mapping, period, returns, and channel coverage are known. Report platform coverage instead of calling a partial sum “market sales.”

## 2. Global Source Map

- **NIQ/GfK**: multi-country retail and e-tail sell-out for technology/durables. Use for broader online/offline trends when licensed.
- **GWI or equivalent consumer panels**: category buyers, purchase behavior, attitudes, age, and gender.
- **Similarweb**: website/competitive-set visitor demographics and traffic. Label as `site visitors`, never `buyers`.
- **Google Trends**: normalized search interest, not sales or market share.

| Platform / Market | Preferred Evidence | Fallback | Critical Limitation |
|---|---|---|---|
| Amazon global | own Seller/Vendor data; licensed panel | BSR estimator + Keepa + review velocity | competitor units are modeled |
| Japan Amazon/Rakuten/Yahoo | Nint export | Amazon BSR model; public rank/price/review/stock | covered platforms are not total Japan |
| eBay | Product Research/Terapeak | completed listings | eBay only |
| Shopee/Lazada/Tokopedia | own analytics; period-defined sold count | rank/review/stock snapshots | seller center is exact only for own store |
| TikTok Shop | own Shop analytics | sold count, affiliate/creative activity | content evidence is not competitor GMV |
| Tmall/JD/Douyin | own backend or licensed EC data | public sold/review/rank | counters may be cumulative/variant-combined |
| Retail/offline | retailer POS or panel | availability/price checks | availability is not sell-out |

If a country lacks a suitable provider, use the global fallback and reduce confidence. Local sources change; definitions and quality gates do not.

### Installed Ecommerce Adapter Routing

Read `ecommerce-search-sales-tool-routing.md` before using an installed ecommerce search or sales Skill. That reference maps Amazon, Taobao/Tmall, 1688, multi-engine search, forecasting, and export adapters to this evidence ladder. It also documents the official [LinkfoxSkill CLI installation source](https://skill.linkfox.com/cli/install.md), required credentials, paid-call gates, provider overlap, and known package limitations.

Installed adapters do not upgrade their own evidence. A direct Amazon/Tmall Listing observation can support a visible page fact, while ClawEC `sales`, Canopy estimates, Jungle Scout estimates, SellerSprite category statistics, EarlyData `biz30day`, and DianLeiDa metrics retain their provider labels and documented/undocumented definitions. One provider's estimate cannot validate another merely because both return similar numbers.

## 3. Competitor Sales And Price-Band Demand

1. Freeze exact model, listing ID, variants, bundle status, launch date, seller, country, and platform.
2. Choose a common monthly or weekly period. Never mix cumulative sold count with monthly sales.
3. Collect actual data first; keep estimates and proxies separate.
4. For modeled sales, retain provider, model/version, category, BSR inputs, run date, and historical coverage.
5. Use low/base/high ranges with a compact interval definition in the report and full assumptions internally. Do not invent a range around a point estimate without a defensible basis.
6. Reconcile color/size variants, bundles, shared listings, returns, and duplicate channels.
7. Aggregate only comparable rows and show included/excluded channel coverage.
8. Calculate price-band unit/revenue share only from a common-source dataset.

Minimum output:

| Product | Platform | Period | Actual Units | Estimate Low/Base/High | Method | Coverage | Confidence |
|---|---|---|---:|---:|---|---|---|

If units are unavailable, show current rank, rank trend, review velocity, stock state, promotion frequency, and search trend as a `Demand Index`, not sales.

### Amazon Adapter

Use exact ASIN and browse category. Verify the live Listing first, then combine current/historical BSR, one primary marketplace/category estimator, Keepa price/rank history when available, review velocity, stock/Buy Box state, and one second checkpoint for sensitivity. The installed `$amazon-product-scraper`, `$amazon-product-search`, `$amazon-data`, `$linkfox-junglescout-sales-estimates`, and `$linkfox-sellersprite-market-statistics` adapters cover different parts of this route. Their sales fields must remain separate by provider and overlap group; none turns competitor demand into first-party Amazon truth.

### China Ecommerce And 1688 Adapter

Use `$tmall-hot-trend` and `$taobao-product-research` for visible page facts, `$get-tb-month-sale` for the exact EarlyData `biz30day` field, and `$linkfox-dld-product-search` for DianLeiDa 1688 sourcing and 7/30-day marketplace intelligence. Preserve the original counter name, rolling/cumulative status, variant coverage, item/offer ID, query date, and provider. Never add 1688 supplier demand to Taobao/Tmall consumer demand as one market total.

### Japan Adapter

1. Nint product exports for Amazon Japan, Rakuten, and Yahoo, retaining Nint’s estimate label.
2. Amazon Japan ASIN estimates from BSR tools plus Keepa history.
3. Rakuten/Yahoo price, rank, review, campaign, and stock snapshots as directional evidence.
4. NIQ/GfK when national online+offline sell-out is required.

Never sum Nint and another estimator for the same channel.

## 4. Lifecycle Price-Volume Analysis

- Mature product: at least 12 months, preferably 18-24 months, weekly/daily.
- New launch: all available weeks plus `insufficient history`; do not force a mature-stage label before 8-12 weeks.

Required series: street/list price, promotion, actual or estimated units (otherwise demand index), review count/rating, stock/seller/Buy Box, and launch/refresh/campaign/recall/successor events.

- **Launch**: first availability, distribution build, review base forming, high communication density.
- **Growth**: sustained demand and review-velocity growth without only deeper discounts.
- **Mature**: stable demand/price corridor, recurring promotions, slower review acceleration.
- **Decline**: persistent deterioration, deeper discounts, withdrawal, or successor substitution.

Include `lifecycle_confidence` and supporting signals. A promotion spike is an event, not a stage.

## 5. Review Corpus And Word Cloud

Store review ID, product/listing ID, URL, date, rating, original text, language, separate translation, verified flag when exposed, variant, helpful votes, and collection method. Deduplicate syndicated/repeated reviews and use comparable platform/time windows.

For authorized Amazon sellers/vendors, the Customer Feedback API supplies ASIN/browse-node topics and monthly trends in supported markets including Japan. Access-controlled own-brand tools cannot be represented as public competitor coverage.

1. Remove duplicates, spam and boilerplate. Route informative shipping/delivery-only comments to channel/service analysis with a separate scope and denominator; keep product-experience clouds focused on product evidence.
2. Preserve original text and code 3C aspects: size/weight, speed, heat, battery, magnet, compatibility, material, reliability, safety, packaging, service, price/value.
3. Report mention count, share of coded reviews, sentiment split, rating impact, and short evidence excerpts.
4. Compare purchase triggers with failure modes.
5. For a complete report, render positive and negative word clouds as required visual evidence, supported by the quantitative tables below. Follow `review-intelligence-standard.md` for weighting, thresholds, layout, and accessibility.

Every word cloud must have a compact caption naming usable/coded n, market/platform/population, period, language and unique-review weighting, plus material sampling limitations. Store the stop-word list/version, token rule and full translation/grouping audit internally. Font size is not proof without an aspect table. When evidence is insufficient, include only useful small-sample original observations or omit the unsupported cloud; collection plans do not enter the final report.

## 6. Positioning And Official Message Priority

Brand pages show intended positioning, not independent performance proof. Capture in visual order:

1. exact product name and slogan/hero line;
2. above-the-fold claims;
3. section headings and proof points;
4. repeated claims across product page, press release, packaging, ads, and official social;
5. target scenario/implied user;
6. caveats, compatibility, certification, and test conditions.

Code claims as portability, charging performance, convenience, design/material, safety/thermal, compatibility, capacity/endurance, service/trust, or price/promotion. Compare common table stakes, disproportionately owned differentiators, and proof strength. Use `official slogan` only for verbatim official lines; otherwise use `hero copy` or `analyst summary`.

## 7. Buyer And Audience Demographics

Every age/gender output must identify its population:

- `actual_buyers`: CRM/order survey or verified purchase panel;
- `category_buyers`: country/category consumer panel;
- `site_visitors`: Similarweb or equivalent;
- `brand_followers`: official analytics or modeled follower data;
- `creator_audience`: platform export, TikTok Creator Marketplace, Modash, HypeAuditor, or equivalent.

Never convert visitors, followers, or creator audiences into buyer shares. Include country, platform, period, sample/model, age bins, unknown share, and confidence. Public-profile inference is modeled, not self-reported buyer data.

## 8. Launch Communication Timeline

Use a reproducible `T-30` to `T+60` window around first local sale, expanding for long preheat. Collect official newsroom, site/event page, marketplace store, official social/video accounts, available ad libraries, retailer campaigns, and launch coverage.

Retain URL/post ID, timestamp/time zone, account, market, organic/paid/earned status, format, CTA, claim codes, offer, availability, and engagement snapshot date. Deleted/inaccessible posts are `not observed`, not `did not exist`. Report teaser, reveal, first-sale, sustain, refresh, and promotion density. Search-index-only timelines are incomplete samples.

## 9. KOL/KOC Content Analysis

Define market, language, platforms, aliases, and date window. Separate sponsored/affiliate, gifted, organic review, media/retailer, and unknown disclosure. Deduplicate reposts and cross-posts. APIs/licensed tools support broad studies; manual search is a discovery sample, not a census.

Creator types: charging/electrical testing; smartphone/Apple ecosystem; general tech; travel/commuting/EDC; lifestyle/fashion/carry; deals/ecommerce; news/media/retailer; KOC/user diary.

Content codes: thin/light; speed test; heat/safety; magnet/fit; battery/capacity; compatibility; design/color/material; price/deal; comparison; unboxing; long-term use; complaint; service/warranty.

Output `share of posts` and, when available on a comparable basis, `share of views/engagement`, with `n`, window and disclosure scope. Keep missing/private-content details internally; retain a brief material sample qualification when needed. Do not infer paid collaboration from positive tone.

## 10. Quality Gate

- Missing necessary information has autonomous-route evidence and a user-login assistance decision before commercial escalation. Awaiting an answer does not mean refusal; login refusal does not authorize API spending. Provider suggestions remain in the conversation, outside the result report.
- No proxy is labeled actual sales; no partial sum is national total.
- No provider field with undocumented methodology is silently renamed to monthly sales.
- No overlapping Canopy, Jungle Scout, SellerSprite, ClawEC, EarlyData, or DianLeiDa rows are added together.
- Every credentialed/paid adapter result retains redacted query parameters, raw-response path, provider, run date, cost, and overlap group.
- No audience estimate is labeled buyer demographics.
- Every percentage has numerator, denominator, period, and source.
- Every lifecycle stage has time-series evidence and confidence.
- Every complete report with a usable corpus has positive/negative clouds, a documented corpus, an aspect table, and product implications.
- Official claims remain separate from independent performance evidence.
- KOL/KOC shares come from a defined, deduplicated sample.
- Content intent, observed actions and measured customer outcomes remain distinct. Stage migration requires linked populations, event definitions, periods and denominators; views, reviews and sales cannot be assembled into a cross-platform conversion funnel.
- GROW 2.0 retains version and overlapping factors. FAST needs audience/member data; AARRR needs business-specific activation, retention cohorts and transaction definitions. Public observations support hypotheses, not invented growth attribution.
- Material evidence limitations remain as concise decision conditions. Gap inventories, collection plans, access failures and full audit records stay outside the final report.

## Public Method Sources

- [Amazon sales estimation overview](https://sell.amazon.com/blog/amazon-sales-estimator)
- [Jungle Scout Sales Estimator](https://www.junglescout.com/estimator/)
- [Jungle Scout historical trends](https://support.junglescout.com/hc/en-us/articles/4413674924311-Historical-Trends-Graph-on-the-Product-Listing-page)
- [Keepa history documentation](https://keepaapi.readthedocs.io/en/latest/product_history.html)
- [eBay Product Research](https://www.ebay.com/help/selling/selling-tools/terapeak?id=4853)
- [Nint EC intelligence](https://www.nint.jp/ec/)
- [NIQ/GfK technology and durables](https://nielseniq.com/global/en/products/gfk-boutique/)
- [Amazon Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api-v2024-06-01-use-case-guide)
- [Similarweb website demographics](https://support.similarweb.com/hc/en-us/articles/115005835169-Website-Demographics)
- [GWI global consumer data](https://www.gwi.com/data)
- [TikTok Audience Insights](https://ads.tiktok.com/help/article/audience-insights?lang=en)
- [TikTok Top Ads](https://ads.us.tiktok.com/help/article/about-top-ads-insight-in-tiktok-one?lang=en)
- [Modash demographic methodology](https://help.modash.io/en/articles/13715083-understanding-audience-demographics-and-insights)
