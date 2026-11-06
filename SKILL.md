---
name: 3c-digital-competitor-analysis
description: Analyze 3C and consumer-electronics competitors for product planning and GTM decisions. Use for domestic or global competitor reports, traceable sales and lifecycle analysis, specs and pricing matrices, customer reviews and word clouds, positioning and launch/KOL research. Covers Amazon, European/APAC/Indian ecommerce, China platforms, Facebook, Instagram, TikTok, YouTube and forums. Includes autonomous collection, required user-login assistance when needed, commercial-API fallback, original-feedback parsing and source audits.
---

# 3C Digital Competitor Analysis

Use this skill to turn 3C/consumer-electronics competitor data into a decision-ready analysis for product planning, positioning, pricing, listing strategy, and local market entry. It is optimized for spreadsheets and reports shaped like the user's power-bank, Bluetooth-speaker, and Indonesia market examples: competitors as columns, attributes as rows, ecommerce metrics mixed with technical specs, and market reports that connect category data to launch strategy.

## Operating Principles

- Keep competitors comparable. Normalize all products into the same field set before drawing conclusions.
- Separate facts, inference, and recommendations. Every major claim needs a source, confidence level, or clear note that it is inferred.
- Treat pricing, traffic, rankings, and review sentiment as volatile snapshots. Include collection date, marketplace, country, and source.
- For 3C products, do not stop at generic SWOT. Explain how specs change customer value, cost position, compliance risk, listing conversion, and product roadmap choices.
- Preserve local-market context. EU, US, China, Japan, and other markets can differ in certification, plug/charging standards, warranty/spare-parts obligations, and channel behavior.
- Treat marketplaces as strategy inputs, not just sources. Shopee, TikTok Shop, Tokopedia, Amazon, JD/Tmall, and offline retail can reward different pricing, content, trust signals, and promotion rhythms.
- Translate technical specs into user-perceived benefits. For example, explain DSP as "less distortion / clearer sound / deeper bass" instead of leaving it as a chip name.
- Treat review intelligence as a core analytical pillar, equal to price, specifications, and sales. When a usable corpus exists, give it a standalone section with positive/negative word clouds, aspect sentiment, competitor comparison, original-language evidence, and decision implications.
- Audit review collection coverage before analysis; a partial, traceable sample can support an exploratory cloud. Follow `references/review-collection-source-routing.md`; distinguish counters, original records and summaries; preserve pagination, source caps, deduplication, stop reasons and bias. Do not demand a full census before using real feedback.
- For market-entry work, follow the evidence chain: market attractiveness -> platform/channel structure -> category/brand concentration -> competitor matrix -> review pain points -> own-product fit -> price feasibility -> localized claims -> launch plan.
- For a complete market-entry deliverable, use a report narrative rather than a loose dashboard: cover -> contents -> market overview -> category/competitor analysis -> own-product differentiation -> market-entry plan -> closing decision.
- Give every major table a scope note: country, channel, collection period, unit, source, and whether a value is observed, estimated, or recommended.
- Do not manufacture category size, market share, monthly sales, review-rate, or budget-allocation precision. Keep gaps and collection plans in internal evidence; omit unsupported analysis from the final report and retain only decision-relevant qualifications.
- Never label an estimator, rank, review count, site visitor, follower, or creator audience as actual sales or buyer demographics. Preserve source type and metric population.
- Use one global methodology with country/platform adapters. Local sources may change, but definitions, provenance fields, confidence rules, and quality gates do not.
- Use STP to define the relevant market and competitor set, then use 4P to check product, price, channel and promotion consistency. Select additional frameworks by the decision and available evidence; follow `references/strategy-frameworks.md`.
- Treat installed ecommerce Skills as collection adapters only. Route each query through `references/ecommerce-search-sales-tool-routing.md`, retain provider definitions and paid-call costs, and let this Skill's evidence rules override any adapter examples or unsupported claims.
- Follow `references/report-editorial-standard.md` for every final report. Show results, comparisons and actions with compact source/scope notes. Keep collection logs, failures, login attempts, audits and gap plans outside reader-facing files. Preserve material uncertainty; use direct language without formulaic contrasts or repeated summaries.

## Strategy Framework Selection

Read `references/strategy-frameworks.md` for product-positioning, market-entry, GTM, customer-journey or growth decisions. Use STP and 4P as core analytical checks; keep narrow price/spec/review requests scoped to the user's question.

- Prefer AISAS for public-source search, comparison, review and launch-content research. Use 5A for trust and advocacy questions, or AIPL for audience operations with defined stage rules. Select one primary journey framework and reuse the evidence.
- Use GROW 2.0 for growth and product-portfolio questions. Treat its factors as hypotheses unless transaction and customer data support measurement; new-product effects can overlap other growth factors.
- Use FAST only with suitable audience/member data, and AARRR for app-connected hardware, subscriptions, DTC or other measurable usage/customer flows. Define activation and retention for the actual business.
- Preserve model version, population, country, channel, period, event rules and denominators. Public touchpoint observations support content/path analysis, not measured customer transitions or causal attribution.
- Keep framework-selection notes internal. In reports, show supported comparisons and actions within the existing chapters; preserve the standalone review section and word clouds when supported.

## Data Acquisition Order

Read `references/data-acquisition-fallback.md` before sourcing missing product, price, sales, history, review, social or audience data. Apply this order per data scope: autonomous collection -> user-assisted login/verification -> commercial API fallback.

- First try suitable public pages, rendered browsers, noncommercial tools, existing sessions, eligible no-new-cost platform APIs and existing exports/caches. Save usable evidence and the actual route outcomes.
- When necessary information remains unavailable, explicitly request the user's permission and help to log in/verify, then wait for their answer. This request is required even when the current environment lacks an interactive browser: offer the real target URL and a workable session/export option. Do not treat silence as refusal.
- If the user declines, confirms they cannot complete the handoff, or an authorized login attempt still fails, propose suitable API sources with links, supported fields, access conditions and cost. Existing keys, subscriptions or trial credits do not bypass the login-assistance step. Respect an explicit task-specific change of order and previously recorded decisions for the same scope.
- The candidate catalog covers GUAIKEI, SocialDataX, LinkFox, Canopy and ClawEC. Check actual docs and schema; a candidate is not an installed tool or a verified data result. User refusal of login is not authorization to buy, recharge or consume API credits. Use paid calls only within the user's authorized service, scope and budget.
- Keep requests and API suggestions in the conversation, and the escalation record in internal work files. Reports retain sourced results, necessary scope and material decision conditions.

## Review Acquisition And Recovery

For China feedback, read `references/china-review-collection-playbook.md`. For Amazon, European/APAC/Indian ecommerce, Facebook, Instagram, TikTok, YouTube or forums, read `references/overseas-review-collection-playbook.md`. When using included readers, read `references/bundled-review-adapters.md`; it covers Amazon, Taobao, Xiaohongshu, public markup and overseas structured exports.

- Try public original text, publicly loaded structured data, rendered pages, noncommercial review tools, eligible no-new-cost platform APIs, existing exports and sessions first. Commercial provider calls follow the Data Acquisition Order above, including trial credits; do not invent endpoints or credentials.
- Diagnose the actual failure: 200/empty shell -> browser rendering; missing product ID -> verify the real detail page; login redirect -> alternate public/authorized routes first; missing API key -> tool unavailable. None alone proves that all platform reviews are inaccessible.
- After suitable independent routes fail or are unavailable and necessary review evidence remains missing, request user-assisted login/verification before proposing commercial collection. Save a checkpoint, provide a usable login entry, wait for the user's decision, verify the same session after login and resume. Follow `references/data-acquisition-fallback.md` for refusals, no-browser handoffs and subsequent API options.
- Save batches before scrolling virtual lists; separate ecommerce reviews, firsthand social experiences and discussion comments. Keep a per-platform attempt ledger and original evidence. Never replace missing review text with summaries or search snippets.
- Normalize exports with `scripts/normalize_review_export.py`, audit each product/platform/population with `scripts/audit_review_corpus.py`, then count explicitly coded original phrases with `scripts/build_review_terms.py`. Retain short informative Chinese feedback and negation. Do not pool social comments into buyer-review rates.
- For overseas work, separate storefront country, explicit review-origin country and target market. Preserve unknown origin; do not infer buyers' location from language or the creator's audience. Keep syndicated reviews linked across retailers and count only verified independent evidence in a combined view.

## Quick Workflow

1. **Intake**
   - Identify category, target market, platform, target customer, and decision purpose.
   - If files are provided, inspect them first. Do not ask for information already present.
   - Ask only for missing critical context: own product concept, target price band, target market, or must-win competitors.

2. **Normalize Evidence**
   - For Excel/CSV matrices, use `scripts/inspect_3c_matrix.py` to extract products, metrics, and field coverage.
   - Load `references/field-taxonomy.md` to map messy source labels into standard fields.
   - When live ecommerce search or sales data is needed, load `references/ecommerce-search-sales-tool-routing.md` before choosing an installed adapter.
   - When reviews, ratings, customer pain points, or word clouds are needed, load `references/review-collection-source-routing.md` before collecting or importing review data.
   - Record source, marketplace, country, date, sample period, estimate method, and confidence for each data family.
   - Follow `references/data-acquisition-fallback.md` for missing data. Record autonomous attempts and the user's login-assistance decision before commercial-provider escalation.

3. **Build The Market Lens**
   - Capture country/region size, ecommerce penetration, category growth, platform share, online/offline split, and relevant compliance or service obligations.
   - For marketplace-heavy markets, compare platform roles: search-driven conversion, content commerce, official mall trust, live selling, brand flagship, discount events, and review mechanics.
   - Establish whether the market is enterable before recommending product moves: look for low concentration, white-label share, visible competitor pain points, platform growth, or underserved price/spec gaps.
   - Mark whether the analysis is a product-definition report, listing report, launch-entry report, or quick competitor scan.
   - For strategic work, use STP to form evidence-backed need/scenario segments, select the target and explain competitor inclusion. Respect user-selected competitors; add a substitute only when it changes the decision. Distinguish intended positioning from user-perceived positioning.

4. **Build The 3C Competitor Matrix**
   - Required internal fields: product, brand, SKU/model, marketplace ID, market/country, price, sales/traction, ranking, core specs, differentiators, missing/uncertain fields. The final matrix uses decision-relevant comparable rows; no dedicated gap inventory.
   - Category-specific rows: use the relevant field pack in `references/field-taxonomy.md`.
   - Preserve original units, then add normalized units when useful, such as grams, mm, Wh, W, hours, IP rating, Bluetooth version.

5. **Analyze**
   - Segment products by price band, power/performance tier, form factor, use case, and brand position.
   - Compare sales/ranking against specs and price to find what the market appears to reward.
   - Identify feature clusters, table-stakes specs, meaningful differentiators, over-served features, and obvious gaps.
   - For review-level text, first audit IDs, pagination, source caps, duplicates, star/sort/time/variant/language coverage and stop reason; then build supported word clouds, aspect/sentiment comparisons and product implications. Aggregate topic exports can support separately labeled provider insights, but cannot become original-review rows or unique-review word-cloud frequencies.
   - For international work, compare domestic and overseas signals instead of assuming one market transfers directly.
   - Define 2-4 selling-point pillars by joining four facts: user pain point, competitor weakness, own-product advantage, and channel-ready proof.
   - Test target price feasibility against nearby anchors: direct same-price competitor, premium alternative, cheaper value competitor, and white-label floor.
   - Check 4P consistency: connect the product trade-off, normal/deal price, channel/service promise and promoted proof. Link review themes to the affected decision; keep content-effect and growth claims within the available evidence.
   - If entering a local market, include channel allocation, KOL/content approach, compliance checklist, launch pricing, and milestone plan.

6. **Build Demand, Lifecycle And Marketing Evidence**
   - Read `references/demand-lifecycle-marketing-method.md` whenever the request includes sales, price-band volume, lifecycle, reviews/word clouds, audience demographics, slogans, launch communications, or KOL/KOC.
   - Read `references/ecommerce-search-sales-tool-routing.md` whenever the task requires current product search, Amazon/Alibaba/1688 data, competitor sales estimates, category-node statistics, price-volume history, forecasting, or ecommerce export.
   - Read `references/review-collection-source-routing.md` whenever collecting reviews from LinkFox, Canopy, Rainforest, Bright Data, Apify, marketplace pages, platform exports, or any other external adapter. Do not assume that a field labeled `reviews` contains a complete review corpus.
   - Prefer exact listing IDs and one primary sales source per channel. Use additional providers as sensitivity checks, never as additive sales.
   - Before credentialed or paid calls, apply the acquisition-order gate, reuse valid caches, confirm scope and applicable service/budget authorization, check required environment variables without exposing values, and disclose likely call count/cost. Do not retry paid calls by silently changing parameters.
   - Keep actual sales, modeled estimates, and demand proxies in separate fields. Use low/base/high ranges for competitor estimates and show channel coverage.
   - Classify lifecycle only from time-series evidence. If history is too short, record the missing window internally and do not force a stage. Use a brief unclassified status only when this is a requested key decision.
   - Run `scripts/audit_review_corpus.py` on review exports before statistical review analysis. A source is complete only when same-scope denominator/pagination evidence supports that claim; otherwise label it broad, directional, limited, or unusable and name the bias.
   - For complete reports with a usable review corpus, read `references/review-intelligence-standard.md`. Review content must occupy at least 20% of Chapter 2 analysis and include a visual dual-polarity word cloud, aspect frequency/sentiment, supported rating impact, compact sample scope, original-language evidence and decision translation. Keep full collection audits internal.
   - If fewer than 20 usable reviews exist, do not fabricate a statistical cloud. Include only useful, explicitly small-sample observations with original evidence, or omit the unsupported cloud section; keep collection plans internal.
   - Treat official claims as intended positioning. Compare message order, repeated themes, proof strength, and caveats.
   - Label demographics as buyers, category buyers, site visitors, brand followers, or creator audiences. Never merge these populations.
   - Build launch and creator samples with explicit aliases, date windows, platforms, disclosure status, and deduplication rules.
   - Select the relevant journey or growth framework using `references/strategy-frameworks.md`. Reuse the launch, creator and review records; distinguish observed actions, intended roles and measured outcomes.

7. **Synthesize Outputs**
   - Use `references/output-templates.md` for the structure and `references/report-editorial-standard.md` for final editing and delivery boundaries.
   - For report-style webpages or export-ready reports, use `references/report-production-standard.md` and select the four-chapter report layout unless the user asks for a shorter memo.
   - Default delivery is one final result report: executive decision, supported market/competitor comparisons, price/spec analysis, review findings and word clouds when supported, product opportunities, localized claims and launch actions relevant to the request. Do not produce every template as a separate deliverable.
   - Keep raw evidence, full source ledger, review audits, checkpoints, drafts and gap/collection plans in an internal work directory outside the final delivery directory. Retain source links, essential scope notes and material qualifications in the report.
   - Include concrete product-planning implications: target price, must-have specs, avoid-list, claims/proof, channel priorities and compliance conditions. Remove process explanations, empty sections, repeated conclusions and AI-style filler before delivery.

## Evidence Standards

Use source grades:

- **A**: Official product page, platform listing page, seller backend/export, certification database, first-party marketplace data.
- **B**: Reputable third-party tools, established review/media sites, consistent cross-source ecommerce estimates.
- **C**: Single scraped page, user review sample, forum/social comments, inferred estimates.
- **D**: Unsourced claims, stale pages, copied marketplace content, AI-generated summaries without source links. Do not use D-grade evidence as a key conclusion.

When sources conflict, prefer newer official/platform data for specs and price, but use review/community data for experienced quality issues.
For third-party ecommerce tools, record provider, endpoint or source page, metric definition, query parameters, run date, variant coverage, raw-response path, cost, and overlap group. If the provider does not document a field such as `sales`, downgrade it to B2/C and preserve the original label.

## When To Read References

- Read `references/data-acquisition-fallback.md` before sourcing missing data or suggesting a commercial provider. It defines autonomous collection, required user-login requests, refusal/pending handling, provider capabilities and cost/credential gates.
- Read `references/strategy-frameworks.md` for STP/4P strategy checks and for choosing AISAS, 5A, AIPL, GROW 2.0, FAST or AARRR in positioning, GTM, journey and growth tasks. It defines data conditions, 3C adaptations, source references and report placement.
- Read `references/field-taxonomy.md` whenever building or normalizing a 3C product matrix.
- Read `references/output-templates.md` whenever creating a report, spreadsheet plan, battle card, or recommendation memo.
- Read `references/market-entry-method.md` whenever creating a market-entry report, country-specific launch strategy, localized selling-point system, or channel/KOL/compliance plan.
- Read `references/report-production-standard.md` whenever creating a complete market-entry report, a report-style HTML page, a printable webpage, or a PDF-ready analysis.
- Read `references/report-editorial-standard.md` for every final report or decision memo; it governs result-only content, concise Chinese, source notes, internal evidence separation and final-file delivery.
- Read `references/demand-lifecycle-marketing-method.md` whenever sales, price-band demand, lifecycle, reviews/word clouds, audience demographics, positioning/slogans, launch communication, or KOL/KOC evidence is requested.
- Read `references/ecommerce-search-sales-tool-routing.md` whenever using installed search, Amazon, Taobao/Tmall, 1688, sales-estimate, category-statistics, forecasting, or ecommerce-export Skills. It includes the official LinkFoxSkill CLI source, adapter routing, credential/cost gates, and reconciliation rules.
- Read `references/review-collection-source-routing.md` before collecting or importing reviews. It contains the LinkFox discovery boundary, global platform/provider routing, Amazon adapters, pagination/resume protocol, sampling strata, review-level provenance fields, deduplication, and completeness/bias gates.
- Read `references/china-review-collection-playbook.md` for Pinduoduo, Taobao/Tmall, JD, Douyin commerce, Xiaohongshu, Weibo and Douyin social feedback, public-first collection, login recovery and failure diagnosis.
- Read `references/overseas-review-collection-playbook.md` for Amazon and European/APAC/Indian ecommerce, Facebook/Instagram/TikTok/YouTube and forums. It includes regional source selection, YouTube official API pagination, account-access boundaries, market/language checks, syndication and country-aware word clouds.
- Read `references/bundled-review-adapters.md` when using the bundled DOM/page-state/public-markup extractors, normalizing exports, or building traceable word-cloud frequencies.
- Read `references/review-intelligence-standard.md` for every full report with review text/topic data, any request for review mining or word clouds, and any report where customer feedback should influence product, listing, service, or GTM decisions.

The historical HTML in `examples/` predates the current editorial standard. Use it only for report layout, never for current data or its old process/gap sections.

## Script

Run the inspector when the user provides a competitor spreadsheet:

```bash
python scripts/inspect_3c_matrix.py path/to/file.xlsx --out analysis.json
```

The script is intentionally conservative: it extracts matrix structure, standardizes common 3C field names, flags missing values, and suggests category-specific field packs. Use its output as evidence scaffolding, not as final analysis.

Audit any collected review export before word-cloud or sentiment analysis:

```bash
python scripts/audit_review_corpus.py reviews.csv --displayed-total 1250 --denominator-comparable --stop-reason source_cap --out review-audit.json
```

The audit script accepts CSV, TSV, JSON, and JSONL. It detects duplicate reviews, missing fields, coverage across stars/sorts/variants/languages/sources, retrieval limits, and common sampling bias. Its completeness label is a gate for analysis, not proof that the source represents every buyer.
