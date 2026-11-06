# Ecommerce Search And Sales Tool Routing

Use this reference whenever a 3C competitor task requires live product discovery, marketplace listing capture, competitor sales estimates, category statistics, China-platform sales signals, sourcing data, time-series forecasting, or ecommerce data export.

For review-level collection, pagination, deduplication, and corpus completeness, also load `review-collection-source-routing.md`. This file chooses ecommerce adapters; it does not by itself establish that a returned review sample is complete.

For Europe/APAC/India storefront choice, Amazon public-review routes, overseas social/YouTube/forum feedback and country/syndication scope, read `overseas-review-collection-playbook.md`. For China, read `china-review-collection-playbook.md`. Candidate directories are not proof of live access or raw review availability.

## Non-Negotiable Rule

Treat every external Skill as a data adapter, not as the analytical authority. The `3c-digital-competitor-analysis` evidence ladder, field taxonomy, comparability rules, and report quality gates always take precedence. Never copy a tool's sample numbers, generic BSR ranges, or marketing claims into a report.

Read `data-acquisition-fallback.md` before choosing a data route. Required order: autonomous noncommercial collection and existing exports/caches -> request user-assisted login/verification when necessary data is still missing -> commercial-provider proposals after the user's refusal, confirmed unavailable handoff or unsuccessful authorized login. Wait for the login-assistance answer; silence is not refusal. Provider keys, subscriptions and trial credits do not skip this order. Source quality grades are independent of acquisition priority.

The fallback catalog covers GUAIKEI, SocialDataX, LinkFox, Canopy and ClawEC, with official entry links, verification status and field-specific limits. Mention the best-fitting 1-2 candidates in the conversation after the login-assistance step. Catalog inclusion does not install tools, authorize a purchase or confirm a working endpoint.

## LinkFoxSkill CLI Source

The LinkFox adapters in this routing guide originate from the official [LinkfoxSkill installation guide](https://skill.linkfox.com/cli/install.md).

Official setup sequence:

```bash
npm install -g linkfoxskill
linkfoxskill --version
linkfoxskill agentlist
linkfoxskill init --agents <supported-agent-enum>
```

Run `linkfoxskill agentlist` before initialization because the supported agent enum can change. Do not assume that `codex` is supported unless the command lists it. If Codex is not listed, use the locally installed LinkFox Skill folders and their scripts directly rather than inventing an agent value.

The integrated LinkFox adapters are:

- `$linkfox-dld-product-search`: 1688 product, supplier, price, order, unit, and estimated-revenue data.
- `$linkfox-junglescout-sales-estimates`: Amazon ASIN daily modeled unit estimates and last-known price.
- `$linkfox-sellersprite-market-statistics`: Amazon category-node aggregate statistics.

They require `LINKFOX_AGENT_API_KEY` or `LINKFOXAGENT_API_KEY`. They consume credits and must not be called repeatedly without cost awareness.

## Adapter Inventory

| Installed Skill | Role In The 3C Workflow | Metric Class | Default Evidence Treatment | Dependency / Cost |
|---|---|---|---|---|
| `$multi-search-engine` | Discover official pages, listings, launch posts, local aliases, PDFs, and provider pages | Search discovery | C until the underlying page is opened | No API key; search-engine access varies |
| `$product-compare` | Organize a comparison or purchase-decision view | Synthesis template | Not a data source | None |
| `$amazon-product-scraper` | Capture visible Amazon Listing identity, price, rating, review count, BSR, bullets, specs, variants, seller, and date | Observed page snapshot | A for directly observed Listing facts; C if extraction cannot be independently located | Browser/session; anti-bot risk |
| `$amazon-product-search` | Search Amazon through ClawEC across supported regions | Third-party search result | Product discovery; opaque `sales` field is B2/C until methodology is documented | `CLAWEC_API_KEY` |
| `$amazon-data` | Canopy product, search, paginated review, offer, stock, and sales-estimate endpoints | Third-party API | B1/B2 by field; review records require corpus audit and current cap/pagination verification | `CANOPY_API_KEY`; provider plan may apply |
| `$linkfox-junglescout-sales-estimates` | Daily ASIN sales-estimate and price series | Provider model | B2 modeled estimate, never Amazon transaction truth | LinkFox key; 63.75 credits per documented call |
| `$linkfox-sellersprite-market-statistics` | Category-node market statistics, head-listing and new-product aggregates | Provider aggregate model | B2; not national market size or Amazon actual sell-out | LinkFox key; 15 credits per documented call |
| `$tmall-hot-trend` | Read public Tmall flagship/listing price, promotion, review, and displayed-sales fields | Observed public counter | A/C snapshot with exact original field label and period | Interactive browser may be required |
| `$get-tb-month-sale` | Query EarlyData `biz30day` for a Taobao/Tmall item | Third-party 30-day metric | B2/C because method transparency is limited | Network access to EarlyData |
| `$taobao-product-research` | Search Taobao and export visible product, price, sales-label, review, shop, image, and link data | Observed public page extract | A/C snapshot; counter period and variant coverage must remain explicit | Node.js, Playwright, ExcelJS, Axios; login required |
| `$linkfox-dld-product-search` | Search 1688 products and suppliers with 7/30-day metrics | Third-party marketplace intelligence | B2; `estimatedSalesAmount` remains explicitly estimated | LinkFox key; 9 credits per documented call |
| `$ecommerce-product-picker` | Rank candidate products after evidence collection | Decision template | No numeric evidence from its built-in examples or generic ranges | Uses other data adapters |
| `$sales-forecast` | Forecast a continuous historical series | Model method | Forecast, not observed demand; current WorkBuddy package lacks the referenced scripts | Requires a validated implementation and at least 30 comparable observations |
| `$ecommerce-data-export` | Define spreadsheet/PDF output expectations | Output template | Not a data source; current package has no standalone exporter | Use an available verified spreadsheet/PDF workflow |

Provider costs and availability can change. Record the cost shown at call time and do not assume the table is a permanent tariff.

## Universal Query Sequence

Steps below organize identity and evidence. Commercial adapters named in any step remain gated by `data-acquisition-fallback.md`; use public search and existing session/data paths first, then request user assistance when they are insufficient.

1. **Freeze identity**: record brand, exact model, listing ID/ASIN/item ID, parent-child/variant structure, bundle, seller, marketplace, country, and target period.
2. **Discover**: use search engines and marketplace search adapters to find official pages, live listings, category nodes, local names, and candidate IDs.
3. **Verify the Listing**: open the underlying marketplace page and capture visible facts with URL and collection timestamp.
4. **Choose one primary sales source per channel**: prefer A1/A2; otherwise use one named B1/B2 provider as the primary estimate and a second source only as a sensitivity check.
5. **Collect history**: use a common daily, weekly, or monthly period for price and sales/demand. Preserve promotion, stock, review, and event context.
6. **Collect reviews**: follow `review-collection-source-routing.md`, preserve review-level provenance and pagination, run `scripts/audit_review_corpus.py`, then apply `review-intelligence-standard.md`.
7. **Reconcile**: map variants, remove duplicate listings/channels, identify overlapping estimators, and retain disagreements instead of averaging them away.
8. **Export an audit trail**: keep raw response or page snapshot, normalized table, query parameters, formulas, source ledger, and unresolved gaps.

## Amazon Route

Apply the acquisition order first. The commercial adapters below become options only after the user-login assistance step has a recorded outcome, unless the user explicitly changes that order:

1. Use public search to locate exact ASINs, then `$amazon-product-scraper` or the available browser to verify variant identity, price, review count, BSR, seller and claims. Reuse valid existing exports and sessions.
2. If necessary data remains missing, request and wait for user-assisted login/verification. Verify the same session and resume if allowed; record a refusal, confirmed unavailable handoff or unsuccessful login attempt before commercial escalation.
3. At the commercial stage, consider ClawEC `$amazon-product-search` or Canopy `$amazon-data` for documented fields within authorized scope and budget. Treat ClawEC `sales` as an opaque provider metric until documented. For Canopy reviews, verify endpoint, marketplace, session-cookie requirements, pagination, filters, plan and cap; returned rows are not the Listing's total. A local-login grant does not authorize sending cookies to a provider.
4. Use `$linkfox-junglescout-sales-estimates` for date-level ASIN estimates when trend/lifecycle analysis justifies the paid call.
5. Use `$linkfox-sellersprite-market-statistics` only after the category node is verified and category-level context is needed.

Do not add Canopy, Jungle Scout, SellerSprite, and ClawEC estimates together. For the same ASIN/channel/period, select one primary estimate and show others as a variance band or sensitivity comparison.

## Taobao, Tmall And 1688 Route

Follow the same autonomous -> required login-assistance request -> commercial-provider order. A tool's installed status does not exempt EarlyData, LinkFox or another credit-based provider from that gate.

1. Use `$tmall-hot-trend` or `$taobao-product-research` to verify visible titles, shops, prices, promotions, variants, review counts, and displayed sales labels.
2. Use `$get-tb-month-sale` only for the exact item ID and preserve the provider field `biz30day`, rolling period, query date, and EarlyData label.
3. Use `$linkfox-dld-product-search` for 1688 sourcing, supplier, wholesale/dropship price, and provider-reported 7/30-day metrics.
4. Never sum 1688 supplier demand with Taobao/Tmall consumer demand as one market total.

Public counters may be cumulative, rolling, campaign-specific, or variant-combined. If the platform does not expose the definition, preserve the original wording and use `metric_definition_status = undocumented`.

## Paid Call And Credential Gate

Before a paid or credentialed call:

1. For commercial providers, verify the same-scope autonomous attempt and user-login assistance outcome under `data-acquisition-fallback.md`. If assistance is awaiting a reply, continue other independent work; do not start commercial data calls. An existing task-specific authorization or explicit change of order applies within its scope.
2. Confirm the exact question, marketplace, IDs, date range, and expected number of calls.
3. Check whether the required environment variable exists without printing its value.
4. Tell the user the provider, fields, likely calls/credits and budget limit. Obtain service/scope/cost authorization if not already given; login refusal does not supply that authorization. Do not purchase, recharge or subscribe without the corresponding request.
5. Reuse a valid same-parameter cache when the source Skill supports it.
6. Do not automatically retry a paid call with changed keywords, nodes, dates, postal codes, pages, or ASINs after failure/empty results.

Never include API keys, cookies, auth headers, or logged-in session data in reports, raw exports, screenshots, or source ledgers.

## Forecast Gate

Forecast only when all conditions are met:

- at least 30 observations, with 52+ weekly or 12+ monthly observations preferred;
- one consistent metric definition, provider, marketplace, currency, and variant scope;
- missing periods and promotions explicitly encoded;
- no silent substitution of BSR, reviews, search interest, or sample template values for missing sales;
- holdout/backtest metrics when enough history exists;
- output P10/P50/P90 or an equivalent interval, never a single false-precision point.

The locally supplied `$sales-forecast` package currently lacks its referenced implementation scripts. Do not claim a Chronos-2 run until a complete implementation is installed and validated.

## Required Provenance Fields

For every adapter result, retain:

- `source_skill`
- `source_provider`
- `source_url_or_endpoint`
- `tool_version`
- `query_parameters_redacted`
- `query_run_id`
- `collection_date`
- `collection_period`
- `provider_metric_name`
- `provider_metric_definition`
- `metric_definition_status`
- `marketplace` and `country_or_region`
- `product_or_node_identity`
- `variant_coverage`
- `raw_response_path`
- `paid_call_cost`
- `source_grade`
- `confidence_level`
- `overlap_group_id`

## Quality Gate

- Necessary missing data triggers a concrete user-login/verification request after autonomous collection; commercial proposals/calls have the preceding outcome recorded. No reply is not refusal, and login refusal is not billing approval.
- Search snippets are not cited as product or sales evidence.
- Every sales number identifies actual, observed public counter, provider estimate, forecast, or proxy.
- Different estimators for the same channel are compared, not summed.
- Category-node statistics are not called national market size.
- Public Taobao/Tmall/1688 counters retain their original period and variant meaning.
- Forecasts never hide missing history or package limitations.
- Every paid call is purposeful, cost-aware, and traceable.
- Missing credentials or inaccessible sources become internal data-gap records, never invented values. Final reports follow `report-editorial-standard.md`: omit unsupported analysis and failure explanations; retain only necessary comparison markers and material decision conditions.
- A field labeled `reviews` is not accepted as a corpus until review-level text, IDs/fallback keys, page/cursor state, source cap, deduplication, and stop reason pass `review-collection-source-routing.md`.
