# Review Intelligence And Word-Cloud Standard

Use this reference for every complete 3C competitor report that has access to review text, review-topic exports, or a review spreadsheet. Review intelligence is a core decision layer, equal in status to price, specifications, and sales evidence.

Aggregate topic exports alone support labeled provider topic insights, not a review-level corpus or this standard's unique-review word clouds. The full cloud section below applies only to audited original records meeting the coding/sample gates. Do not manufacture review rows from aggregate topics.

Before using this standard, follow `review-collection-source-routing.md` and run `scripts/audit_review_corpus.py` on the review-level export. A high review count on a Listing does not prove that the retrieved corpus is broad or representative.

Use `report-editorial-standard.md` for final presentation. Full collection audits, stop reasons, access failures and collection plans are internal records, not report sections. Keep the sample scope and material limitations needed to interpret results.

For China platforms, also follow `china-review-collection-playbook.md` and `bundled-review-adapters.md`. Apply `data-acquisition-fallback.md`: autonomous collection first, required user-login/verification request when necessary evidence remains missing, then commercial-provider options after refusal, a confirmed unavailable handoff or unsuccessful authorized login. Separate `ecommerce_review`, `social_experience` and `social_comment` into their own denominators and clouds. A partial, traceable corpus may support exploratory analysis; full retrieval is not a prerequisite.

For overseas ecommerce, social and forum feedback, also follow `overseas-review-collection-playbook.md`. Keep storefront country and explicitly known review-origin country separate, retain unknowns, and identify syndicated retailer reviews. Do not pool different country scopes in a local-market cloud or treat English as a country label. Forum quoted text, deleted replies, API placeholder nodes and engagement scores are not fresh reviews or star ratings.

## Mandatory Weight In A Full Report

When a usable review corpus exists:

- Give review intelligence its own numbered section in the competitor-analysis chapter.
- Allocate at least 20% of Chapter 2 analytical content to review evidence. Do not reduce it to one paragraph, a few quote cards, or a footnote below the spec matrix.
- Include at least one review-backed finding in the executive summary.
- Use review evidence in product requirements, selling-point pillars, listing content, risk controls, and launch validation.
- Do not let a word cloud replace quantitative review analysis. The required output is `visual word cloud + aspect/sentiment table + verbatim evidence + product implication`.

If usable review text is unavailable, keep the gap and collection plan internally and omit the empty review/word-cloud section from the final report. If the user explicitly requested a key review judgment, give only its brief unverified status; do not invent findings or explain the collection failure.

## Required Review Section

A complete report must contain these five blocks in order:

1. **Corpus And Sampling**
   - compact caption: platforms/population, market, products, period, language, usable/coded n and source;
   - a short exploratory/filtered-sample label when needed; verified-purchase or geographic scope when material;
   - keep the full displayed-denominator, raw/dedup/coded counts, provider, pagination, source cap, stop reason, coverage, exclusions, translation method and confidence audit in internal evidence. Do not precede the findings with a collection narrative.
2. **Positive And Negative Word Clouds**
   - two clearly separated clouds by default: purchase triggers and pain points;
   - preserve meaningful local-language phrases and show Chinese translations.
3. **Aspect-Sentiment Matrix**
   - mention count, unique-review share, positive/neutral/negative split, rating impact, and products affected.
4. **Competitor Review Comparison**
   - top praise, top complaints, distinctive issue, severity, review velocity, and opportunity for the target product;
   - add per-competitor mini clouds when sample sizes are sufficient.
5. **Decision Translation**
   - convert review evidence into product requirements, claims/proof, listing content, FAQ/service actions, and validation tests.

## Corpus Thresholds

Use deduplicated reviews with meaningful text:

- `n < 20`: no statistical word cloud. Show only useful original-evidence observations labeled as a small sample, or omit the unsupported section. No collection-plan placeholder in the final report.
- `n = 20-49`: exploratory cloud; do not compare percentages between products unless sampling is balanced.
- `n = 50-99`: usable directional cloud and aspect comparison.
- `n >= 100`: larger directional corpus; a robust claim also requires independently checked source, time, star and variant coverage. Sample size alone is insufficient.

For competitor comparisons, keep the same period and platform mix. If one SKU has far more reviews, either cap each SKU to the same documented sample size or normalize mentions per 100 coded reviews. Show raw and normalized values separately.

Sample size alone is not sufficient. A 500-row corpus containing the same 10 reviews from repeated pages, only one-star reviews, or only a platform's inline top reviews remains limited. Apply the stricter of the sample-size threshold and the completeness/bias label from `review-collection-source-routing.md`.

## Corpus Acceptance Gate

Before tokenization or sentiment coding:

1. Verify exact listing/SKU and parent-child/variant scope.
2. Separate displayed rating/review counters from retrieved review records.
3. Confirm review-level original text and stable IDs or a documented fallback hash.
4. Deduplicate across pages, providers, translations, and repeated exports.
5. Audit coverage by star band, sort mode, period, variant, language/country, source, and verified status.
6. Record page/cursor state, provider/source cap, raw response path, paid-call cost, and one explicit stop reason.
7. Name selection bias, especially helpful/top-only, recent-only, critical-only, verified-only, global-review, parent-listing, anonymous-session, and source-cap bias.
8. Reject snippets, platform AI summaries, generated paraphrases, and unsourced keyword lists as corpus rows.

Use `negative_review_rate` only when the sample preserves or validly reweights the source's natural rating distribution. A low-star oversample can support issue discovery and severity analysis, but not the population negative rate.

For social feedback, record exact-model matching, parent post/comment IDs, firsthand/question/hearsay status and author/disclosure role. A discussion cloud is valid when labeled as discussion; it does not establish buyer satisfaction, failure rate or verified-purchase demographics. Exclude brand/seller posts from consumer clouds. Exclude uncertain-model matches from per-product quantitative comparisons.

## Token And Aspect Rules

- Count a word or phrase at most once per review for frequency weighting. Repetition inside one review must not inflate the cloud.
- Preserve meaningful multiword phrases such as `baterai awet`, `suara pecah`, `bass kencang`, `mudah dibawa`, `cepat panas`, or their equivalents in the target language.
- Merge spelling variants and true synonyms through a visible dictionary; do not merge concepts with different product implications.
- Remove brand names, product names, marketplace boilerplate, shipping-only language, generic category terms, and documented stop words.
- Keep the original-language token as the analytical key. Add Chinese translation separately; do not replace the original corpus before counting.
- Separate product-quality comments from logistics, seller service, authenticity, and packaging. They may require different owners and actions.
- Keep informative short Chinese phrases; remove known platform default reviews and generic praise separately. Preserve negation and contrast: do not merge `发热` and `不发热` or `能充` and `不能充`.
- For deterministic counts, explicitly code literal original-language phrases against normalized `record_key` values and run `scripts/build_review_terms.py`. Review-level sentiment and aspect sentiment can differ; do not generate phrases from star ratings. Keep the original text and coding table available for inspection.

Recommended 3C aspects:

- sound/performance or charging performance;
- battery/endurance/capacity;
- heat/safety/reliability;
- size/weight/portability;
- material/build/durability;
- connection/compatibility/magnet/fit;
- controls/app/usability;
- price/value;
- packaging/accessories;
- seller/service/warranty/authenticity.

## Word-Cloud Weighting

Default weight is unique-review mention frequency, not raw token count:

```text
mention_share(term) = unique coded reviews mentioning term / coded reviews
display_weight(term) = sqrt(mention_share(term) / max_mention_share)
```

Use separate scales for positive and negative clouds so pain points remain visible even when positive reviews are more numerous. Do not use sentiment intensity, star rating, or business severity as hidden multipliers. If an alternative weight is used, show the formula beside the cloud.

For a balanced multi-competitor aggregate cloud:

```text
balanced_share(term) = mean(per-SKU unique-review mention share)
```

This prevents the product with the largest review count from visually dominating the category cloud.

## Visual Presentation Requirements

For HTML, webpage, slide, or PDF-ready reports:

- Render a real word-cloud composition, not a comma-separated keyword list or same-size tags.
- Use font size to encode the documented frequency weight. Keep letter spacing at 0.
- Recommended range: 14-44px for desktop and 12-30px for mobile, with no text overlap or clipping.
- Use semantic polarity colors: restrained positive palette and clearly distinct caution/negative palette. Do not encode frequency with color alone.
- Use up to 20-35 meaningful terms after cleaning; fewer are valid when evidence supports fewer. Never pad the cloud with invented phrases. Show additional supported detail in the aspect table.
- Keep terms horizontal where possible; use at most two orientations and never sacrifice readability for decoration.
- Preserve local-language phrases. Provide Chinese translation by adjacent legend, tooltip, or a paired top-terms table.
- Add a compact caption with usable/coded `n`, market, platform/population, period, language and unique-review weighting. Add a short sample/balance qualification if material. Keep stop reason, stop-word version, full dictionary and collection details internally.
- Provide an accessible text/table equivalent. The word cloud must not be the only place where evidence appears.
- On mobile, scale or reflow the cloud without overlapping neighboring content. Verify the longest phrase fits.

Preferred layout:

```text
Review corpus and confidence
┌──────────────────────────┬──────────────────────────┐
│ Positive purchase cloud  │ Negative pain-point cloud│
└──────────────────────────┴──────────────────────────┘
Aspect × sentiment × competitor matrix
Representative original-language evidence
Product / listing / service implications
```

## Evidence Tables

### Internal Collection And Completeness Audit

Required in the work directory before analysis, not in the final report or a default appendix:

| Product/SKU | Source | Displayed Denominator | Raw Rows | Unique Usable | Duplicate Rate | Star/Sort/Time/Variant Coverage | Source Cap | Stop Reason | Completeness | Named Bias |
|---|---|---:|---:|---:|---:|---|---:|---|---|---|

### Aspect-Sentiment Matrix

| Aspect | Unique Mentions | Share Of Coded Reviews | Positive | Neutral | Negative | Rating Impact | Main Products |
|---|---:|---:|---:|---:|---:|---:|---|

### Reader-Facing Top Terms And Original Evidence

Show a concise selection with review source links; retain the full term audit and record-key mapping internally.

| Original Term/Phrase | Chinese Meaning | Polarity | Unique Reviews | Mention Share | Products | Example Review ID |
|---|---|---|---:|---:|---|---|

### Decision Translation

| Review Evidence | User Need/Risk | Product Requirement | Proof/Test | Listing/Content Action | Owner |
|---|---|---|---|---|---|

## Quality Gate

Reject or revise the report if:

- review analysis is shorter or less prominent than a minor feature subsection despite adequate corpus;
- a word cloud has no completed internal collection/completeness audit or lacks a compact reader-facing sample note;
- Listing review/rating counts, snippets, platform AI summaries, or aggregate topics are treated as review-level text;
- pagination, source cap, sort/filter state, stop reason or cross-provider deduplication is missing from the internal audit;
- a helpful/top-only, recent-only, critical-only, verified-only, anonymous-session, global-review, or parent-listing sample is presented as representative without a warning;
- the cloud has no corpus note, sample size, period, or weighting definition;
- raw token count allows one long review or one high-volume SKU to dominate;
- positive and negative terms are mixed without polarity encoding;
- translated tokens replace original-language evidence;
- term sizes are decorative or manually chosen;
- a statistical cloud is shown for fewer than 20 usable reviews;
- percentages lack denominators or unequal SKU samples are compared as if balanced;
- user complaints do not produce concrete product, content, service, or test implications;
- the word cloud is present but no accessible table carries the same evidence.
- access failures, collection plans, empty gap sections or full process audits displace review findings in the final report.
