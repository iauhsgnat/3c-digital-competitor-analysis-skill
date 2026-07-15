# Review Collection And Source Routing

Use this reference before collecting, importing, or analyzing customer reviews. Its purpose is to build a sufficiently broad, auditable review corpus for 3C competitor analysis without confusing rating totals, platform summaries, search snippets, or a few visible top reviews with the underlying review population.

## Non-Negotiable Rules

- Freeze the exact product identity before collecting: marketplace, country, listing ID, parent/child relationship, variant, seller/store, bundle, and local product alias.
- Keep `displayed rating/review totals` separate from `retrieved review records`. They can use different units and scopes.
- A source saying it returns "reviews" does not prove that it returns review-level text, stable review IDs, all pages, or the full listing history. Inspect its schema and pagination behavior first.
- Never call a corpus complete merely because a tool returned no more rows. Record the provider cap, inaccessible partitions, pagination state, and stop reason.
- Preserve original-language text. Translate only into a separate field after deduplication.
- Collect only public or user-authorized data, respect source terms and rate limits, and never place API keys, cookies, auth headers, or reviewer profile data in the report.
- Search snippets, marketplace AI summaries, "customers say" summaries, and unsourced keyword lists are discovery aids only. They are not review records and must not enter word-cloud frequencies.

## Source Ladder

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

Use the first available route that fits the user's access and the research purpose:

1. **Identity and denominator**: verify the exact ASIN, parent/child scope, locale, visible rating count, text-review count if separately shown, rating histogram, and review-page URL.
2. **User-owned account insight**: Amazon's official [Customer Feedback API](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api) can provide review/return insights for authorized sellers and vendors. Treat it as first-party topic evidence for the authorized catalog, not as a public competitor review-text API. Verify current marketplace, language, refresh, and role limits at runtime.
3. **Canopy through `$amazon-data`**: Canopy documents paginated Amazon review records, review text/media fields, and rating/verified/keyword filters. Its current public page describes a provider cap of up to 500 reviews per ASIN; verify the live [reviews API](https://www.canopyapi.co/amazon-reviews-api), [OpenAPI schema](https://rest.canopyapi.co/), plan, cap, and pagination before each project.
4. **Rainforest API**: use documented `type=reviews` or `type=critical_reviews` requests and preserve `page`, `max_page`, `next_page_token`, position, and credit cost. Follow the provider's current [review parameters](https://docs.trajectdata.com/rainforestapi/product-data-api/parameters/common) and [pagination rules](https://docs.trajectdata.com/rainforestapi/product-data-api/pagination).
5. **Bright Data**: prefer a pre-built Amazon dataset/scraper over a custom collector when available. Preserve asynchronous job/snapshot IDs, trigger parameters, status polls, output schema, and raw export. The workflow is adapted from the official MIT-licensed [Bright Data skills repository](https://github.com/brightdata/skills).
6. **Apify/community actors**: use only after validating the actor's current schema, marketplace support, page depth, session requirements, price, and recent successful runs. Community actors such as the [Scrape Badger Amazon Reviews Scraper](https://apify.com/scrape.badger/amazon-reviews-scraper) advertise star/verified/sort filters and pagination, but behavior is not an Amazon guarantee. Some anonymous collectors expose only a small inline top-review sample, so a successful run can still be severely visibility-biased.
7. **Public page/browser fallback**: collect the visible review sample with URL, screenshot/page snapshot, sort mode, filters, locale, and timestamp. Label it `limited visible sample`; do not imply source exhaustion.

Do not add records from several providers and report the sum as independent reviews. Deduplicate across providers and retain a source-overlap ledger.

## Global Marketplace Route

For Rakuten, Yahoo Shopping, Shopee, Lazada, TikTok Shop, Tokopedia, Taobao, Tmall, JD, eBay, Walmart, Best Buy, regional retailer sites, and other channels:

1. Prefer user-owned platform exports or documented platform APIs when the user has legitimate access.
2. Otherwise use a named licensed data provider or pre-built platform scraper that returns review-level records and explicit pagination.
3. Use public pages/browser automation only when allowed and record the visible scope, locale, login state, sort/filter state, and page limit.
4. If only aggregate rating/review counts are available, preserve them as listing context and leave the review corpus as a visible data gap.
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

Only calculate `retrieval_coverage = unique usable reviews / displayed text-review total` when numerator and denominator describe the same listing/variant, marketplace, country, period, and unit. Otherwise leave coverage blank and explain why.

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
- Record one explicit stop reason: `source_exhausted`, `target_reached`, `source_cap`, `budget_cap`, `auth_wall`, `blocked`, `error`, or `unknown`.
- `source_exhausted` requires a documented terminal state such as `has_next_page = false`, no next cursor, or the platform's last page, plus zero new unique IDs on any validation retry. A provider cap is `source_cap`, not source exhaustion.

## Required Review-Level Fields

Keep these fields when the source exposes them:

- `review_id`, `review_permalink`, `review_title`, `review_text_original`;
- `review_rating`, `review_date_raw`, `review_date_iso`;
- `marketplace`, `country_or_region`, `review_language`, `global_review_flag`;
- `listing_id`, `parent_listing_id`, `review_variant`, `seller_or_store`;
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

Before analysis, report:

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

Run `scripts/audit_review_corpus.py` on CSV, TSV, JSON, or JSONL exports before building word clouds.

## Paid Calls, Credentials, And Raw Evidence

- Confirm marketplace, IDs, date range, filters, target rows, expected calls, and current provider price before paid collection.
- Check required environment variables without printing values.
- Reuse exact-parameter caches and resume existing asynchronous jobs.
- Save the unmodified response/export, a normalized table, the pagination ledger, and the audit output.
- Store credentials outside the Skill and report package.
- If collection is blocked or unaffordable, show the exact gap and the next authorized method instead of generating synthetic reviews.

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
