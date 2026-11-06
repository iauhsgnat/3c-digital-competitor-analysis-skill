# Review Collection And Source Routing

Use this reference before collecting, importing, or analyzing customer reviews. Its purpose is to build a sufficiently broad, auditable review corpus for 3C competitor analysis without confusing rating totals, platform summaries, search snippets, or a few visible top reviews with the underlying review population.

For China ecommerce/social execution, read `china-review-collection-playbook.md`; for included helpers, read `bundled-review-adapters.md`. Apply `data-acquisition-fallback.md`: autonomous noncommercial collection and existing exports/sessions first; request user login/verification when necessary evidence is still missing; commercial providers only after the assistance outcome. An anonymous HTTP failure, JS shell, unavailable browser or missing API key describes that route only, not platform-wide unavailability.

For overseas execution, read `overseas-review-collection-playbook.md`: Amazon, Europe/APAC/India storefronts, Facebook, Instagram, TikTok, YouTube and forums. Separate storefront and review-origin country, keep local language, handle retailer syndication and forum reply/quote scope. The normalizer supports YouTube/Reddit/Discourse exports through `scripts/overseas_feedback_adapters.py`.

Collection manifests, attempt ledgers, audit tables, stop reasons and gap plans below are internal work records. Apply `report-editorial-standard.md` to the final report: results, compact source/sample scope and material qualifications only.

## Non-Negotiable Rules

- Freeze the exact product identity before collecting: marketplace, country, listing ID, parent/child relationship, variant, seller/store, bundle, and local product alias.
- Keep `displayed rating/review totals` separate from `retrieved review records`. They can use different units and scopes.
- A source saying it returns "reviews" does not prove that it returns review-level text, stable review IDs, all pages, or the full listing history. Inspect its schema and pagination behavior first.
- Never call a corpus complete merely because a tool returned no more rows. Record the provider cap, inaccessible partitions, pagination state, and stop reason.
- Preserve original-language text. Translate only into a separate field after deduplication.
- Collect only public or user-authorized data, respect source terms and rate limits, and never place API keys, cookies, auth headers, or reviewer profile data in the report.
- Search snippets, marketplace AI summaries, "customers say" summaries, and unsourced keyword lists are discovery aids only. They are not review records and must not enter word-cloud frequencies.

## Source Ladder

Grades describe evidence, not execution order. Commercial APIs and managed paid collectors are third-stage options even when already installed, funded or offering a free trial. A usable existing export or cache can be reused before new collection.

| Grade | Source Type | Allowed Use | Main Limitation |
|---|---|---|---|
| A1 | User-owned seller/vendor export or authorized first-party account API | Review records or official topic/return insights within the authorized account scope | Usually limited to the user's own catalog and account permissions |
| A2 | Public marketplace review page or documented first-party public endpoint | Directly observed review text, rating, date, variant, and visible metadata | Anti-bot controls, visibility limits, locale effects, and incomplete pagination |
| B1 | Documented commercial review API or licensed marketplace dataset | Structured review-level collection with explicit endpoint, pagination, filters, and provider cap | Third-party coverage/model, paid calls, and provider-specific caps |
| B2 | Managed/community scraper or browser automation package | Supplementary collection after schema, pagination, and runtime behavior are validated | Actor quality and anonymous-session visibility vary by run |
| C | Manual/browser sample, professional review site, forum, or social discussion | Qualitative issue discovery and verbatim examples | Not representative of marketplace buyers |
| D | Search snippets, copied summaries, AI-generated synthesis without raw links/IDs | Discovery only | Must not support counts, rates, or word clouds |

Source grade and corpus completeness are different. An A2 public page can still be a limited sample; a B1 API can provide broader coverage but remains a third-party source.

## LinkFox Routing

The LinkFoxSkill discovery and installation flow comes from the official [LinkfoxSkill CLI guide](https://skill.linkfox.com/cli/install.md). LinkFox's catalog currently advertises an Amazon product-detail capability that includes product information such as price and comments/reviews, but that wording alone does not establish review-level text coverage or deep pagination.

When looking for a LinkFox review adapter:

1. Search the current LinkFox catalog rather than assuming a fixed Skill name.
2. Inspect the candidate `SKILL.md`, request schema, response example, provider name, cost, supported marketplaces, page/cursor parameters, and maximum result count.
3. Accept it as a corpus source only if a live or documented response exposes review-level text plus a stable review ID or a reproducible fallback key.
4. Record `source_skill`, underlying provider, endpoint, parameters, run ID, cost, page/cursor, raw response path, and collection timestamp.
5. If it returns only `rating`, `review_count`, an aggregate topic, or a short visible sample, use those fields only for listing context and continue to another review source.
6. Never infer that a LinkFox sales or category-statistics Skill can also supply reviews unless its own current schema explicitly does so.

## Amazon Source Route

Use public original text/markup, rendered browsers, noncommercial tools, eligible no-new-cost platform APIs and existing exports/sessions first. When necessary review text remains missing, explicitly request user-assisted login/verification and wait for the answer. After refusal, a confirmed unavailable handoff or unsuccessful authorized login, propose suitable commercial sources under `data-acquisition-fallback.md`. The following entries are a capability catalog; their numbers do not override that order.

1. **Identity and denominator**: verify the exact ASIN, parent/child scope, locale, visible rating count, text-review count if separately shown, rating histogram, and review-page URL.
2. **User-owned account insight**: Amazon's official [Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api) can provide review/return insights for authorized sellers and vendors. Treat it as first-party topic evidence for the authorized catalog, not as a public competitor review-text API. Verify current marketplace, language, refresh, and role limits at runtime.
3. **Canopy through `$amazon-data`**: Canopy documents Amazon review text, media, filters and pagination. The [reviews API](https://www.canopyapi.co/amazon-reviews-api) currently describes signed-in marketplace-cookie requirements for paginated reviews and US top reviews, plus a typical exposed-list cap. Verify current docs, plan, cap and fields. Use it at the commercial stage only; user refusal of platform login may leave cookie-dependent routes unsuitable. Separate third-party session-transfer consent from local-login consent.
4. **Rainforest API**: use documented `type=reviews` or `type=critical_reviews` requests and preserve `page`, `max_page`, `next_page_token`, position, and credit cost. Follow the provider's current [review parameters](https://docs.trajectdata.com/rainforestapi/product-data-api/parameters/common) and [pagination rules](https://docs.trajectdata.com/rainforestapi/product-data-api/pagination).
5. **Bright Data**: prefer a pre-built Amazon dataset/scraper over a custom collector when available. Preserve asynchronous job/snapshot IDs, trigger parameters, status polls, output schema, and raw export. The workflow is adapted from the official MIT-licensed [Bright Data skills repository](https://github.com/brightdata/skills).
6. **Apify/community actors**: use only after validating the actor's current schema, marketplace support, page depth, session requirements, price, and recent successful runs. Community actors such as the [Scrape Badger Amazon Reviews Scraper](https://apify.com/scrape.badger/amazon-reviews-scraper) advertise star/verified/sort filters and pagination, but behavior is not an Amazon guarantee. Some anonymous collectors expose only a small inline top-review sample, so a successful run can still be severely visibility-biased.
7. **Public page/browser fallback**: collect the visible review sample with URL, screenshot/page snapshot, sort mode, filters, locale, and timestamp. Label it `limited visible sample`; do not imply source exhaustion.

Do not add records from several providers and report the sum as independent reviews. Deduplicate across providers and retain a source-overlap ledger.

## Global Marketplace Route

For Rakuten, Yahoo Shopping, Shopee, Lazada, TikTok Shop, Tokopedia, Taobao, Tmall, JD, eBay, Walmart, Best Buy, regional retailer sites, and other channels:

1. Try public original text, normal page-loaded data and allowed rendered-browser collection; save usable records before further attempts.
2. Check noncommercial review tools, user-authorized existing exports, eligible no-new-cost platform APIs and existing sessions for original records and pagination. Save useful batches.
3. When necessary evidence remains missing, save a checkpoint, provide the target link and request user permission/help for login or verification. Wait for the answer; no interactive browser still requires offering a workable login/export handoff. If allowed, verify the same session and resume.
4. After refusal, confirmed unavailable handoff or unsuccessful authorized login, propose matching commercial sources from `data-acquisition-fallback.md`, including GUAIKEI/SocialDataX for documented social fields or LinkFox/Canopy/ClawEC for their documented ecommerce fields. Obtain any missing scope/cost authorization. If only counters remain available, retain them as context and omit unsupported clouds; keep escalation records out of the report.
5. Do not transfer one marketplace's sample to another marketplace or country. Global reviews, translated reviews, cross-border listings, and syndicated retailer reviews require explicit flags.

The global method is stable even when providers change: `identity -> denominator -> source validation -> paginated collection -> deduplication -> completeness audit -> balanced analysis`.

## Collection Design

### 1. Freeze Scope

Create a collection manifest before calls begin:

| Field | Required Value |
|---|---|
| Product | brand, model, listing ID, parent/child, variant |
| Market | marketplace, country, locale/language |
| Time | target review period and collection timestamp |
| Source | platform/provider, endpoint/Skill, source grade |
| Sampling | target unique reviews per SKU, star/sort/time/variant strata |
| Cost | planned calls/credits and approval state |

### 2. Capture Denominators Separately

Record all visible counters in their original wording:

- displayed rating total;
- displayed text-review total, if separately available;
- rating histogram and its denominator;
- parent-listing versus child-variant scope;
- global versus local-market review scope;
- provider-exposed maximum and observed source cap.

Only calculate `retrieval_coverage = unique usable reviews / displayed text-review total` when numerator and denominator describe the same listing/variant, marketplace, country, period, and unit. Otherwise leave coverage blank and document the mismatch internally.

### 3. Use Balanced Strata

When full source exhaustion is unavailable, sample across:

- star bands: 1-2 for failure/pain discovery, 3 for diagnostic trade-offs, 4-5 for purchase triggers;
- sort modes: recent and helpful/top, when both are available;
- time: recent launch/refresh window plus older lifecycle periods;
- variant: color, capacity, generation, bundle, and seller where they can change the experience;
- language/country: local-market reviews separated from global or translated reviews;
- competitor: balanced per-SKU caps or normalized mentions per 100 coded reviews.

Oversampling low-star reviews is useful for risk discovery, but the resulting sample cannot estimate the natural negative-review rate unless known sampling weights restore the source distribution.

Suggested planning targets, subject to source availability and cost:

- quick scan: at least 50 unique usable reviews per SKU;
- standard report: 100-300 unique usable reviews per SKU;
- deep study: continue to verified source exhaustion or provider cap.

These are analysis targets, not permission to invent or duplicate records. The word-cloud thresholds in `review-intelligence-standard.md` still apply.

## Pagination And Resume Protocol

For every request/page, keep a ledger:

| Request | Page/Cursor | Sort/Filter | Returned | New Unique | Status | Cost | Raw Path |
|---|---|---|---:|---:|---|---:|---|

- Continue while the source reports a next page/cursor and the page adds new review IDs, unless the approved target or cost boundary is reached.
- For asynchronous providers, store job/snapshot ID and resume polling/fetching the same job. Do not silently restart and double-charge.
- Do not silently change ASIN, locale, sort mode, rating filter, postal code, page size, or provider after an empty/failed response.
- Record one explicit stop reason: `source_exhausted`, `target_reached`, `source_cap`, `budget_cap`, `auth_wall`, `waiting_for_user_login`, `browser_unavailable`, `rate_limited`, `stalled`, `blocked`, `error`, or `unknown`. If necessary evidence is still missing after autonomous routes, request and wait for user-assisted login/verification before commercial escalation. Record user decisions separately from the collection stop reason.
- `source_exhausted` requires a documented terminal state such as `has_next_page = false`, no next cursor, or the platform's last page, plus zero new unique IDs on any validation retry. A provider cap is `source_cap`, not source exhaustion.

## Required Review-Level Fields

Keep these fields when the source exposes them:

- `review_id`, `review_permalink`, `review_title`, `review_text_original`, `feedback_type`, `product_key`, `product_match_status`;
- `review_rating`, `review_date_raw`, `review_date_iso`;
- `marketplace`, `country_or_region`, `review_language`, `global_review_flag`;
- `target_market`, `review_origin_country`, `country_basis`, `channel_family`, `original_source`, `original_review_id`, `syndication_group_id`;
- `listing_id`, `parent_listing_id`, `content_id`, `parent_comment_id`, `review_variant`, `seller_or_store`, `experience_status`, `author_role`, `disclosure_status`;
- `verified_purchase_flag`, `vine_or_incentivized_flag`, `helpful_votes`, `media_count`;
- `source_skill`, `source_provider`, `source_url_or_endpoint`, `source_grade`;
- `review_page_or_cursor`, `review_sort_mode`, `review_rating_filter`, `review_verified_filter`;
- `query_run_id`, `collection_date`, `raw_response_path`, `paid_call_cost`.

Reviewer names, profile URLs, avatars, and other personal identifiers are not required for competitor analysis. Drop or hash them unless the user has a documented research need and lawful basis.

## Deduplication And Provenance

1. Prefer the platform's stable `review_id`, namespaced by marketplace and listing/parent scope.
2. If no ID exists, hash normalized original text plus rating, date, variant, marketplace, and listing ID.
3. Deduplicate before translation, tokenization, sentiment coding, and word-cloud construction.
4. Preserve `duplicate_source_count`, all contributing providers/pages, and one canonical raw record.
5. Keep edited/updated reviews as one review with version history when the same stable ID is present.
6. Separate exact duplicates from near-duplicate templated or syndicated reviews; do not auto-delete near duplicates without a documented rule.

## Completeness And Bias Audit

Before analysis, write the internal audit:

- raw rows, rows with meaningful text, unique usable reviews, duplicates, and duplicate rate;
- displayed denominator and whether it is comparable;
- attempted/successful pages, observed cursors, provider cap, and stop reason;
- coverage by SKU, star band, time, variant, language/country, source, sort mode, and verified status;
- missing rates for review ID, text, rating, date, variant, source, and page/cursor;
- cross-provider overlap and any inaccessible partitions;
- one completeness label: `census_like`, `broad_stratified`, `directional`, `limited`, or `unusable`.

Minimum interpretation:

- `census_like`: same-scope denominator is known, retrieval is near-complete, terminal pagination is proven, and no major partition is inaccessible;
- `broad_stratified`: at least 100 unique usable records with documented coverage across material star/time/variant strata;
- `directional`: at least 50 unique usable records but one or more material strata/periods are thin;
- `limited`: 20-49 usable records or a strong source/sort/star/variant bias;
- `unusable`: fewer than 20 usable records or provenance/text quality is inadequate for statistical display.

Always name relevant bias:

- helpful/top sort -> visibility/helpfulness bias;
- recent sort -> recency bias;
- critical-only or low-star filter -> issue-discovery sample, not negative-rate evidence;
- verified-only -> verified-purchase subset, not all reviewers;
- anonymous/no-login page -> possible inline/top-review cap;
- global reviews -> possible cross-market contamination;
- parent ASIN/listing -> possible variant mixing;
- review/rating total -> possible unit mismatch with retrieved text reviews;
- platform summary -> algorithmic aggregation, not a review corpus.

Run `scripts/audit_review_corpus.py` on CSV, TSV, JSON, or JSONL exports before building word clouds. v2 verifies provenance, separates populations, retains meaningful short Chinese reviews, and requires `--terminal-evidence` before a `census_like` result. It does not auto-award `broad_stratified`: an analyst must inspect material strata. A global pooled count cannot establish per-SKU sufficiency.

## Paid Calls, Credentials, And Raw Evidence

- Confirm marketplace, IDs, date range, filters, target rows, expected calls, and current provider price before paid collection.
- Check required environment variables without printing values.
- Reuse exact-parameter caches and resume existing asynchronous jobs.
- Save the unmodified response/export, a normalized table, the pagination ledger, and the audit output.
- Store credentials outside the Skill and report package.
- If collection is blocked or unaffordable, record the exact gap and next authorized method internally. Ask a concise action question only when user help is necessary; do not generate synthetic reviews or put a failure log into the final report.

## Quality Gate

Reject or revise the review corpus if any of the following is true:

- review counts are present but no review-level text or topic export exists;
- only snippets, platform AI summaries, or unsourced keywords feed the word cloud;
- the source cap, page/cursor state, sort/filter state, or stop reason is missing;
- duplicate reviews from multiple pages/providers are counted more than once;
- a critical-only, helpful-only, recent-only, verified-only, or anonymous visible sample is presented as representative;
- parent/child, variant, country, language, or global-review scope is unresolved;
- retrieval coverage is calculated against a non-comparable rating/review denominator;
- a paid/provider result lacks endpoint, parameters, run date, raw path, and cost;
- fewer than 20 usable unique reviews are displayed as a statistical word cloud;
- missing data is filled with generated, paraphrased, or inferred review text.
